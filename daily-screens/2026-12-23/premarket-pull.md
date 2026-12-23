# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ASTS** | 30.1200 | -0.53% | 413,039 | 12,374,648 | 413,039 | -0.53% | BELOW | CATALYST | 08:53:58 | 1 | 2 | 08:53:58 | 30.29 | PRE_MKT (CNBC extended-hours quote) |
| **BLSM** | 12.7800 | -0.63% | 450 | 5,715 | 450 | -0.63% | BELOW | NO_MOVE | 08:18:54 | 36 | 2 | 08:18:54 | 12.78 | PRE_MKT (CNBC extended-hours quote) |
| **CARS** | 16.9300 | — | 0 | — | — | +0.24% | NO_PRINT | NO_MOVE | — | — | — | — | 16.93 | PRE_MKT (CNBC extended-hours quote) |
| **CHWY** | 27.1800 | +0.55% | 2,496 | 68,216 | 2,496 | +0.55% | BELOW | MARKET_BETA | 08:50:39 | 4 | 2 | 08:50:39 | 27.18 | PRE_MKT (CNBC extended-hours quote) |
| **COMP** | 10.3900 | -0.39% | 505 | 5,227 | 505 | -0.39% | BELOW | NO_MOVE | 08:44:10 | 10 | 2 | 08:44:10 | 10.39 | PRE_MKT (CNBC extended-hours quote) |
| **MLYS** | 13.1000 | -0.38% | 7,082 | 92,420 | 7,082 | -0.38% | BELOW | CATALYST | 08:48:57 | 5 | 2 | 08:48:57 | 13.00 | PRE_MKT (CNBC extended-hours quote) |
| **ONDS** | 4.7100 | +1.06% | 1,468,335 | 6,989,275 | 1,468,335 | +1.06% | BELOW | IDIOSYNCRATIC | 08:53:46 | 1 | 2 | 08:53:46 | 4.72 | PRE_MKT (CNBC extended-hours quote) |
| **QMCO** | 18.9000 | -0.53% | 2,906 | 54,633 | 2,906 | -0.53% | BELOW | NO_MOVE | 08:33:17 | 21 | 2 | 08:33:17 | 18.86 | PRE_MKT (CNBC extended-hours quote) |
| **RBLX** | 75.4300 | -1.14% | 56,755 | 4,232,220 | 56,755 | -1.14% | BELOW | CATALYST | 08:52:27 | 2 | 2 | 08:52:27 | 75.45 | PRE_MKT (CNBC extended-hours quote) |
| **RIVN** | 13.1400 | -0.23% | 191,791 | 2,514,380 | 191,791 | -0.23% | BELOW | NO_MOVE | 08:54:04 | 0 | 2 | 08:54:04 | 13.17 | PRE_MKT (CNBC extended-hours quote) |
| **U** | 51.5000 | +0.19% | 252,084 | 13,007,534 | 252,084 | +0.19% | BELOW | NO_MOVE | 08:49:49 | 4 | 2 | 08:49:49 | 51.63 | PRE_MKT (CNBC extended-hours quote) |
| **XE** | 9.8400 | -0.61% | 99,972 | 977,726 | 99,972 | -0.61% | BELOW | CATALYST | 08:52:57 | 2 | 2 | 08:52:57 | 9.93 | PRE_MKT (CNBC extended-hours quote) |

_Widest absolute gap on any source: 1.14% against a 4.00% trigger - a 3.51x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 4 min, max 36 min._
_Tape waves: wave 1 at 08:54:11 ET (12 names); wave 2 at 08:54:12 ET (0 names); wave 2 at 08:54:38 ET (7 names)_

_12 of 12 symbols priced._
