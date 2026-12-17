# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ABVX** | 76.0100 | +1.32% | 2 | 154 | 6,778 | +0.97% | BELOW | MARKET_BETA | 08:07:55 | 32 | 2 | 08:07:55 | — | Global Trading Session |
| **FSLY** | 19.6800 | +1.93% | 40 | 802 | 75,541 | +1.63% | BELOW | MARKET_BETA | 08:22:45 | 17 | 2 | 08:22:45 | — | Global Trading Session |
| **INFQ** | 8.7400 | +4.68% | 500 | 4,575 | 259,256 | +3.89% | FLAGGED | SECTOR_BETA | 08:24:31 | 18 | 2 | 08:24:31 | — | Global Trading Session |
| **LMND** | 40.1500 | +2.46% | 1 | 41 | 6,635 | +1.22% | BELOW | MARKET_BETA | 08:25:49 | 17 | 2 | 08:25:49 | — | Global Trading Session |
| **NET** | 348.5100 | +2.58% | 24 | 8,580 | 50,981 | +2.56% | BELOW | SECTOR_BETA | 08:27:04 | 16 | 4 | 08:25:10, 08:27:04 | — | Global Trading Session |
| **NUAI** | 4.6700 | +1.71% | 4,301 | 20,430 | 196,058 | +1.69% | BORDERLINE_INTRADAY | MARKET_BETA | 08:22:19 | 17 | 2 | 08:22:19 | — | Global Trading Session |
| **ORCL** | 112.4200 | +3.18% | 8 | 928 | 1,196,589 | +3.16% | BELOW | SECTOR_BETA | 08:26:06 | 17 | 2 | 08:26:06 | — | Global Trading Session |
| **QNT** | 54.0100 | +4.07% | 2 | 112 | 77,565 | +4.61% | BORDERLINE_THIN | SECTOR_BETA | 08:27:02 | 16 | 3 | 08:26:04, 08:27:02 | — | Global Trading Session |
| **RBRK** | 113.4800 | +2.90% | 10 | 1,168 | 19,878 | +2.01% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:27:12 | 16 | 2 | 08:27:12 | — | Global Trading Session |
| **RGTI** | 10.4200 | +3.36% | 20 | 215 | 447,519 | +2.88% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:26:03 | 18 | 2 | 08:26:03 | — | Global Trading Session |
| **RLAY** | 23.5600 | +1.38% | 30 | 717 | 3,287 | +0.21% | BELOW | MARKET_BETA | 08:24:23 | 16 | 3 | 08:20:37, 08:24:23 | — | Global Trading Session |
| **WOLF** | 21.6400 | +4.07% | 800 | 18,016 | 97,883 | +3.79% | FLAGGED | SECTOR_BETA | 08:27:42 | 16 | 2 | 08:27:42 | — | Global Trading Session |

_Widest absolute gap on any source: 4.68% against a 4.00% trigger - a 0.85x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 17 min, max 32 min._
_Tape waves: wave 1 at 08:40:15 ET (12 names); wave 2 at 08:44:03 ET (8 names)_

_12 of 12 symbols priced._
