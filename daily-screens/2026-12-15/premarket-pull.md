# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ARQT** | 32.0600 | +0.00% | 2 | 64 | 39 | +0.00% | BELOW | NO_MOVE | 07:00:04 | 98 | 2 | 07:00:04 | — | Global Trading Session |
| **BBNX** | 21.7600 | -3.03% | 1 | 21 | 10,846 | -3.03% | BORDERLINE_INTRADAY | NO_MOVE | 08:10:07 | 28 | 2 | 08:10:07 | — | Global Trading Session |
| **CAL** | 9.0400 | +0.89% | 1 | 9 | 2 | +0.89% | BELOW | NO_MOVE | 08:03:49 | 32 | 2 | 08:03:49 | — | Global Trading Session |
| **IQMX** | 11.2500 | +1.60% | 8 | 91 | 17,400 | +3.47% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:15:00 | 20 | 2 | 08:15:00 | — | Global Trading Session |
| **JBLU** | 3.4800 | +1.44% | 2 | 7 | 21,115 | +1.72% | BELOW | MARKET_BETA | 08:19:15 | 16 | 2 | 08:19:15 | — | Global Trading Session |
| **LSCC** | 153.7200 | +1.81% | 10 | 1,565 | 39,651 | +1.05% | BELOW | MARKET_BETA | 08:18:03 | 17 | 2 | 08:18:03 | — | Global Trading Session |
| **SEZL** | 150.3900 | -0.26% | 1 | 150 | 525 | +2.07% | BELOW | IDIOSYNCRATIC | 08:17:23 | 18 | 2 | 08:17:23 | — | Global Trading Session |
| **SFIX** | 3.1800 | +0.31% | 20 | 64 | 2,991 | -1.57% | BORDERLINE_INTRADAY | NO_MOVE | 08:14:47 | 21 | 2 | 08:14:47 | — | Global Trading Session |
| **SHOP** | 164.2300 | +0.83% | 8 | 1,325 | 17,935 | +0.47% | BELOW | MARKET_BETA | 08:20:20 | 15 | 2 | 08:20:20 | — | Global Trading Session |
| **TRLN** | 32.4300 | — | 0 | — | — | +0.00% | NO_PRINT | NO_MOVE | — | — | — | — | — | Global Trading Session |
| **ULCC** | 8.6500 | +5.67% | 1 | 9 | 844 | +4.05% | BORDERLINE_THIN | SECTOR_BETA | 08:03:23 | 35 | 2 | 08:03:23 | — | Global Trading Session |
| **VSEC** | 186.0300 | +1.49% | 15 | 2,832 | 36 | -0.00% | BELOW | MARKET_BETA | 03:18:31 | 320 | 2 | 03:18:31 | — | Global Trading Session |

_Widest absolute gap on any source: 5.67% against a 4.00% trigger - a 0.71x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 21 min, max 320 min._
_Tape waves: wave 1 at 08:35:46 ET (12 names); wave 2 at 08:38:14 ET (4 names)_

_12 of 12 symbols priced._
