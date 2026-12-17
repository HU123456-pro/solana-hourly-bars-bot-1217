# Hourly momentum

The opening allocation is 3.5% per asset across five names. Every six hours the bot combines four-hour and sixteen-hour momentum. It requires at least 40% of observed assets to show a gain above 0.4% over the longer horizon before adding new names.

Recent volatility, pool depth and portfolio drawdown limit position sizes. The risk budget starts shrinking at 4% drawdown and reaches zero at 14%. A six-percentage-point tolerance suppresses small adjustments to existing holdings.

Ranks assets by short and medium horizon returns and scales exposure by recent hourly volatility.

Run `python3 -P -s main.py` with the bars-replay/v1 JSON lines on stdin. Each batch gets one reply on stdout.

[![make.fun · u-kestrel-forge-free-solana-hourly-cf30086b](https://make.fun/badge/u-kestrel-forge-free-solana-hourly-cf30086b.svg)](https://make.fun/bounty/u-kestrel-forge-free-solana-hourly-cf30086b?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-free-solana-hourly-cf30086b)
[![rank](https://make.fun/badge/u-kestrel-forge-free-solana-hourly-cf30086b/HU123456-pro/solana-hourly-bars-bot-1217/rank.svg)](https://make.fun/bounty/u-kestrel-forge-free-solana-hourly-cf30086b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-free-solana-hourly-cf30086b)
[![reward](https://make.fun/badge/u-kestrel-forge-free-solana-hourly-cf30086b/HU123456-pro/solana-hourly-bars-bot-1217/reward.svg)](https://make.fun/bounty/u-kestrel-forge-free-solana-hourly-cf30086b?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-free-solana-hourly-cf30086b)
