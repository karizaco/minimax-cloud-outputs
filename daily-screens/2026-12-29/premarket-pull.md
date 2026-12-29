# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 15.8600 | +1.83% | 479,535 | 7,744,490 | 479,535 | +1.58% | BELOW | IDIOSYNCRATIC | 08:51:38 | 1 | 2 | 08:51:38 | 15.98 | Global Trading Session |
| **ANT** | 154.1600 | +0.95% | 3,005,804 | 467,793,277 | 3,005,804 | +0.98% | BELOW | SECTOR_BETA | 08:52:09 | 0 | 2 | 08:52:09 | 154.81 | Global Trading Session |
| **CMRC** | 4.1200 | -0.24% | 326 | 1,340 | 326 | -0.24% | BELOW | NO_MOVE | 09:00:02 | 0 | 2 | 09:00:02 | 4.11 | Global Trading Session |
| **GLXY** | 10.6500 | -0.47% | 19,975 | 211,735 | 19,975 | -0.47% | BELOW | NO_MOVE | 08:47:27 | 5 | 2 | 08:47:27 | 10.52 | Global Trading Session |
| **IREN** | 13.9700 | +0.36% | 4,284,915 | 60,074,508 | 4,284,915 | +0.35% | BELOW | NO_MOVE | 08:52:12 | 0 | 2 | 08:52:12 | 13.99 | Global Trading Session |
| **MSTR** | 63.6000 | -1.10% | 1,479,880 | 93,084,452 | 1,479,880 | -1.07% | BELOW | SECTOR_BETA | 08:52:11 | 0 | 2 | 08:52:11 | 64.30 | Global Trading Session |
| **NVDA** | 141.8500 | -0.03% | 6,028,000 | 854,830,680 | 6,028,000 | -0.01% | BELOW | NO_MOVE | 08:52:24 | 0 | 2 | 08:52:24 | 141.88 | Global Trading Session |
| **ONDS** | 4.9400 | +1.22% | 1,503,103 | 7,515,515 | 1,503,103 | +1.42% | BELOW | IDIOSYNCRATIC | 08:52:28 | 0 | 2 | 08:52:28 | 4.95 | Global Trading Session |
| **QMCO** | 20.2400 | +0.99% | 7,693 | 157,245 | 7,693 | +1.11% | BELOW | IDIOSYNCRATIC | 08:42:51 | 10 | 2 | 08:42:51 | 20.25 | Global Trading Session |
| **SNDK** | 87.7000 | -1.82% | 3,747,908 | 322,694,879 | 3,747,908 | -1.79% | BELOW | SECTOR_BETA | 08:52:27 | 0 | 2 | 08:52:17, 08:52:27 | 87.94 | Global Trading Session |
| **USAR** | 6.8900 | +2.90% | 5,107,674 | 36,213,409 | 5,107,674 | +2.90% | BELOW | IDIOSYNCRATIC | 09:00:18 | 0 | 2 | 09:00:12, 09:00:18 | 6.98 | Global Trading Session |
| **XIFR** | 10.7400 | +0.00% | 9,144 | 98,207 | 9,144 | +0.00% | BELOW | NO_MOVE | 08:47:59 | 5 | 2 | 08:47:59 | 10.74 | Global Trading Session |

_Widest absolute gap on any source: 2.90% against a 4.00% trigger - a 1.38x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 0 min, max 10 min._
_Tape waves: wave 1 at 08:52:33 ET (12 names); wave 2 at 08:54:48 ET (2 names); wave 2 at 09:00:20 ET (2 names)_

_12 of 12 symbols priced._
