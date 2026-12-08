# Alternate data research branch of the study (not a Git branch)

Read [registered protocol](PROTOCOL.md). The original proposal remains intact. Alternative public source snapshots cover 2021-01-04 to 2026-09-30; BTC 2,096 raw daily dates, gold 1,491 UTC weekday dates before eight partial holiday days are removed. Initial source audit found no invalid OHLC or duplicate/unordered source timestamps. Seven missing weekdays (gold) and partial holiday sessions require interpretation. No raw data copied into this public repository.

The [GitHub Actions](https://github.com/unbu-man/TSA-Market-Forecasting/actions) workflow runs software checks and the R/Python exploratory experiment in an isolated checkout, if enabled and dependencies/data are available. An artifact is evidence only when the run completes successfully. The authoring runtime itself has no internet DNS and no R installation.
