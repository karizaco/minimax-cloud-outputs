# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CTRI** | 22.1600 | +0.04% | 100 | 2,217 | 100 | +0.04% | BELOW | NO_MOVE | 08:03:04 | 32 | 2 | 08:03:04 | — | Global Trading Session |
| **DMRA** | 32.3900 | +1.51% | 1 | 33 | 26 | +1.51% | BELOW | MARKET_BETA | 07:29:52 | 84 | 2 | 07:29:52 | — | Global Trading Session |
| **IQMX** | 12.3000 | +1.71% | 1 | 13 | 273,641 | +1.61% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:19:45 | 16 | 3 | 08:18:03, 08:19:45 | — | Global Trading Session |
| **IRD** | 6.2100 | -1.93% | 78 | 475 | 5,564 | +0.64% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:33:08 | 18 | 2 | 08:33:08 | — | Global Trading Session |
| **KODK** | 8.9000 | +1.57% | 11 | 99 | 42,948 | +3.03% | BELOW | MARKET_BETA | 08:20:00 | 16 | 2 | 08:20:00 | — | Global Trading Session |
| **LAES** | 4.0000 | -26.53% | 10 | 29 | 9,350,809 | -27.00% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:38:01 | 16 | 2 | 08:38:01, 08:38:20 | — | Global Trading Session |
| **LQDA** | 67.7600 | -0.01% | 1 | 68 | 537 | -0.01% | BELOW | SECTOR_BETA | 08:08:30 | 27 | 2 | 08:08:30 | — | Global Trading Session |
| **ORKA** | 105.2900 | -1.27% | 60 | 6,237 | 23,157 | -0.21% | BELOW | SECTOR_BETA | 08:17:09 | 18 | 2 | 08:17:09 | — | Global Trading Session |
| **PRCT** | 29.5800 | -1.12% | 49 | 1,433 | 160 | -3.65% | BORDERLINE_INTRADAY | NO_MOVE | 08:03:24 | 32 | 2 | 08:03:24 | — | Global Trading Session |
| **RPD** | 18.5800 | +1.43% | 50 | 942 | 1,966 | +1.45% | BELOW | MARKET_BETA | 08:20:17 | 15 | 3 | 08:02:33, 08:20:17 | — | Global Trading Session |
| **VCYT** | 33.2300 | +0.75% | 30 | 1,004 | 100 | +0.72% | BELOW | NO_MOVE | 08:19:22 | 16 | 3 | 07:45:11, 08:19:22 | — | Global Trading Session |
| **XE** | 8.6400 | +4.05% | 1 | 9 | 111,401 | +4.75% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:37:09 | 17 | 4 | 08:36:00, 08:37:09 | — | Global Trading Session |

_Widest absolute gap on any source: 26.53% against a 4.00% trigger - a 0.15x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 18 min, max 84 min._
_Tape waves: wave 1 at 08:35:46 ET (12 names); wave 2 at 08:38:08 ET (4 names); wave 2 at 08:38:55 ET (4 names); wave 2 at 08:51:18 ET (4 names); wave 2 at 08:53:47 ET (3 names)_

_12 of 12 symbols priced._
