# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CELH** | 35.1000 | +0.22% | 100 | 3,518 | 7,738 | +0.09% | BELOW | NO_MOVE | 08:20:32 | 16 | 2 | 08:20:32 | — | Global Trading Session |
| **CHTR** | 178.3900 | -0.03% | 0 | — | 4,043 | -0.77% | BELOW | NO_MOVE | 08:20:26 | 16 | 3 | 08:19:37, 08:20:26 | — | Global Trading Session |
| **CRTO** | 24.3000 | -1.24% | 100 | 2,400 | 963 | -1.24% | BELOW | IDIOSYNCRATIC | 08:17:27 | 19 | 2 | 08:17:27 | — | Global Trading Session |
| **LAES** | 2.9300 | -1.02% | 28 | 81 | 1,558,434 | -1.36% | BORDERLINE_INTRADAY | MARKET_BETA | 08:21:02 | 15 | 3 | 08:20:01, 08:21:02 | — | Global Trading Session |
| **MOD** | 204.5700 | +23.92% | 12 | 3,042 | 3,808,876 | +23.75% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:25:01 | 15 | 4 | 08:23:01, 08:24:01, 08:25:01 | — | Global Trading Session |
| **NUAI** | 5.6300 | -1.42% | 100 | 555 | 58,902 | -0.89% | BELOW | IDIOSYNCRATIC | 08:18:15 | 18 | 2 | 08:18:15 | — | Global Trading Session |
| **OOMA** | 22.7100 | -0.75% | 5 | 113 | 27 | -3.48% | BELOW | NO_MOVE | 08:03:46 | 32 | 2 | 08:03:46 | — | Global Trading Session |
| **RBLX** | 68.4300 | -1.83% | 1 | 67 | 250,346 | -1.47% | BELOW | SECTOR_BETA | 08:19:05 | 17 | 2 | 08:19:05 | — | Global Trading Session |
| **SENS** | 12.0800 | -2.32% | 100 | 1,180 | 18,782 | -6.21% | BORDERLINE_TAPE_ONLY | IDIOSYNCRATIC | 08:20:36 | 20 | 4 | 08:14:02, 08:20:36 | — | Global Trading Session |
| **SEZL** | 149.3100 | -1.69% | 100 | 14,678 | 445 | -0.41% | BELOW | SECTOR_BETA | 08:18:38 | 18 | 2 | 08:18:38 | — | Global Trading Session |
| **SMWB** | 8.4700 | -0.83% | 1 | 8 | 1,607 | -0.83% | BELOW | NO_MOVE | 07:56:50 | 39 | 2 | 07:56:50 | — | Global Trading Session |
| **WGS** | 62.7000 | +0.88% | 26 | 1,644 | 143 | +0.48% | BORDERLINE_INTRADAY | NO_MOVE | 07:53:24 | 43 | 2 | 07:53:24 | — | Global Trading Session |

_Widest absolute gap on any source: 23.92% against a 4.00% trigger - a 0.17x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 18 min, max 43 min._
_Tape waves: wave 1 at 08:36:20 ET (12 names); wave 2 at 08:37:38 ET (2 names); wave 2 at 08:40:05 ET (2 names)_

_12 of 12 symbols priced._
