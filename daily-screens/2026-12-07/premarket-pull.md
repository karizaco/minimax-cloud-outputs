# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ARQQ** | 23.9200 | +2.38% | 100 | 2,449 | 72,536 | +1.80% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:22:02 | 16 | 2 | 08:22:02 | — | Global Trading Session |
| **BIIB** | 301.5400 | +0.48% | 4 | 1,212 | 1,471 | +0.48% | BELOW | NO_MOVE | 08:20:47 | 15 | 2 | 08:20:47 | — | Global Trading Session |
| **IONQ** | 30.9900 | +3.96% | 300 | 9,665 | 3,340,025 | +3.29% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:22:01 | 16 | 2 | 08:22:01 | — | Global Trading Session |
| **LAES** | 3.3700 | +8.61% | 17 | 62 | 6,670,530 | +7.68% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:22:02 | 16 | 4 | 08:21:00, 08:22:02 | — | Global Trading Session |
| **LSCC** | 144.0300 | -0.03% | 100 | 14,399 | 33,412 | -0.71% | BELOW | NO_MOVE | 08:17:01 | 19 | 2 | 08:17:01 | — | Global Trading Session |
| **NTSK** | 36.9100 | +1.60% | 50 | 1,875 | 100,857 | +1.00% | BELOW | IDIOSYNCRATIC | 08:20:01 | 16 | 2 | 08:20:01 | — | Global Trading Session |
| **QLYS** | 243.8100 | +1.78% | 1 | 248 | 9,842 | +0.90% | BELOW | IDIOSYNCRATIC | 08:19:17 | 17 | 2 | 08:19:17 | — | Global Trading Session |
| **QNT** | 51.5200 | +2.02% | 2 | 105 | 236,608 | +1.90% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:22:04 | 16 | 2 | 08:22:04 | — | Global Trading Session |
| **RBRK** | 122.6500 | -0.52% | 24 | 2,928 | 47,313 | -0.73% | BELOW | NO_MOVE | 08:19:02 | 17 | 2 | 08:19:02 | — | Global Trading Session |
| **RGTI** | 10.6800 | +2.71% | 50 | 548 | 1,171,947 | +2.34% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:21:00 | 17 | 2 | 08:21:00 | — | Global Trading Session |
| **SAIL** | 26.2700 | +3.65% | 1 | 27 | 81,457 | +3.54% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:21:03 | 17 | 4 | 08:20:18, 08:21:03 | — | Global Trading Session |
| **ZS** | 296.9400 | +1.05% | 4 | 1,200 | 24,040 | +0.60% | BELOW | IDIOSYNCRATIC | 08:19:09 | 17 | 2 | 08:19:09 | — | Global Trading Session |

_Widest absolute gap on any source: 8.61% against a 4.00% trigger - a 0.46x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 17 min, max 19 min._
_Tape waves: wave 1 at 08:36:06 ET (12 names); wave 2 at 08:38:10 ET (6 names)_

_12 of 12 symbols priced._
