import json
import sys

history = {}
peak = 0


def trade(batch):
    global peak
    seq = batch["seq"]
    hour = seq - warmup
    account = batch["account"]
    cash = int(account["cash_quote_units"])
    equity = int(account["equity_quote_units"])
    peak = max(peak, equity)
    drawdown = 1 - equity / peak
    held = {p["symbol"]: int(p["qty"]) for p in account["positions"]}
    bars = {b["symbol"]: b for b in batch["bars"]}
    for symbol, bar in bars.items():
        history[symbol].append(int(bar["c"]))
    if hour < 0 or hour == 71:
        return []

    if hour % 6 and drawdown < 0.12:
        return []
    targets = dict.fromkeys(bars, 0.0)
    risk = max(0, min(1, (0.14 - drawdown) / 0.10))
    rising = 0
    ranked = []
    for symbol in bars:
        prices = history[symbol][-17:]
        returns = [b / a - 1 for a, b in zip(prices, prices[1:])]
        vol = (sum(r*r for r in returns) / max(1, len(returns))) ** 0.5
        fast = prices[-1] / prices[max(0, len(prices)-5)] - 1
        slow = prices[-1] / prices[0] - 1
        rising += slow > 0.004
        score = (0.55 * fast + slow) / max(0.004, vol)
        if symbol in held:
            score += 0.45
        ranked.append((score, symbol, vol))
    # Hold less capital in isolated rallies. Require a stronger new signal
    # than the signal needed to keep an existing position.
    breadth = rising / max(1, len(bars))
    risk *= 0.25 + 0.75 * min(1, breadth / 0.70)
    for score, symbol, vol in sorted(ranked, reverse=True)[:5]:
        if hour == 0:
            targets[symbol] = 0.035
        elif score > (0 if symbol in held else 1.6) and (breadth >= 0.4 or symbol in held):
            depth = 1 / sum(1 / max(1, int(d)) for d in bars[symbol]["c_depth"])
            targets[symbol] = min(0.001 * depth / equity,
                                  risk * min(0.19, 0.0016 / max(vol, 0.001)))
    orders = []
    for symbol, target in sorted(targets.items(), key=lambda pair: -pair[1]):
        qty = held.get(symbol, 0)
        value = qty * history[symbol][-1] * quote // scales[symbol]
        gap = int(equity * target) - value
        if target and qty and abs(gap) < equity * 0.06:
            continue
        if gap > 0:
            amount = min(gap, cash * 998 // 1000)
            if amount < 10_000_000:
                continue
            cash -= amount
            order = dict(side="buy", notional_quote_units=str(amount), max_slippage_bps=100)
        elif value and gap < 0:
            sell = qty if not target else qty * (-gap) // value
            order = dict(side="sell", qty=str(sell), max_slippage_bps=500)
        else:
            continue
        order.update(symbol=symbol, client_id=f"h{seq}-{symbol}")
        orders.append(order)
    return orders


for line in sys.stdin:
    message = json.loads(line)
    if message["type"] == "hello":
        warmup = message.get("warmup_bars", 0)
        quote = 10 ** message["capital"]["quote_scale"]
        scales = {s["symbol"]: 10 ** (s["qty_scale"] + s["price_scale"])
                  for s in message["symbols"]}
        history = {s: [] for s in scales}
    elif message["type"] == "batch":
        print(json.dumps(dict(type="reply", seq=message["seq"], orders=trade(message))), flush=True)
    else:
        break
