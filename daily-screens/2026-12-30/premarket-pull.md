# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ALOY** | 5.3400 | +0.19% | 0 | — | 68,393 | -0.84% | BORDERLINE_INTRADAY | NO_MOVE | 08:49:19 | 0 | 2 | 08:49:19 | — | Global Trading Session |
| **ANT** | 150.3400 | +2.13% | 0 | — | 1,651,836 | +1.96% | BELOW | SECTOR_BETA | 08:49:19 | 0 | 2 | 08:49:19 | — | Global Trading Session |
| **API** | 3.8800 | +2.06% | 0 | — | 120 | +7.99% | BORDERLINE_TAPE_ONLY | SECTOR_BETA | 08:49:19 | 0 | 2 | 08:49:19 | — | Global Trading Session |
| **BSP** | 42.6400 | +0.84% | 0 | — | 1,341 | +0.84% | BELOW | NO_MOVE | 08:49:19 | 0 | 2 | 08:49:19 | — | Global Trading Session |
| **CIFR** | 6.8500 | +0.89% | 0 | — | 172,261 | +1.31% | BELOW | NO_MOVE | 08:49:20 | 0 | 2 | 08:49:19, 08:49:20 | — | Global Trading Session |
| **CRML** | 4.1800 | +6.93% | 0 | — | 3,765,322 | +5.25% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:49:20 | 0 | 2 | 08:49:19, 08:49:20 | — | Global Trading Session |
| **SNDK** | 86.5200 | +1.76% | 0 | — | 1,372,756 | +1.73% | BELOW | SECTOR_BETA | 08:49:20 | 0 | 2 | 08:49:20 | — | Global Trading Session |
| **UAMY** | 3.0600 | +1.63% | 0 | — | 137,033 | +3.27% | BELOW | IDIOSYNCRATIC | 08:49:20 | 0 | 2 | 08:49:20 | — | Global Trading Session |
| **USAR** | 7.2400 | +0.16% | 0 | — | 1,718,052 | +0.14% | BELOW | NO_MOVE | 08:49:20 | 0 | 2 | 08:49:20 | — | Global Trading Session |
| **UUUU** | 6.6900 | +0.07% | 0 | — | 234,335 | -0.28% | BELOW | NO_MOVE | 08:49:20 | 0 | 2 | 08:49:20 | — | Global Trading Session |
| **WHR** | 20.4700 | +0.39% | 0 | — | 4,306 | +0.44% | BELOW | NO_MOVE | 08:49:20 | 0 | 2 | 08:49:20 | — | Global Trading Session |
| **YOU** | 59.7600 | +0.62% | 0 | — | 6,801 | +0.10% | BELOW | NO_MOVE | 08:49:20 | 0 | 2 | 08:49:20 | — | Global Trading Session |

_Widest absolute gap on any source: 6.93% against a 4.00% trigger - a 0.58x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 0 min, max 0 min._
_Tape waves: wave 1 at 08:49:21 ET (12 names)_

_12 of 12 symbols priced._
