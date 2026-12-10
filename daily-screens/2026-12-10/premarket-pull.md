# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **APP** | 437.0000 | -0.08% | 32 | 13,973 | 51,198 | +3.50% | BELOW | NO_MOVE | 09:30:00 | 33 | 2 | 09:30:00 | — | U.S. Trading Session |
| **CHTR** | 182.0700 | -0.84% | 34 | 6,138 | 4,293 | -0.01% | BELOW | MARKET_BETA | 09:30:00 | 33 | 2 | 09:30:00 | — | U.S. Trading Session |
| **EXTR** | 29.0800 | -1.03% | 25 | 720 | 259 | -1.86% | BORDERLINE_INTRADAY | NO_MOVE | 09:28:35 | 34 | 2 | 09:28:35 | — | U.S. Trading Session |
| **FRHC** | 179.1900 | -6.24% | 0 | — | 1 | -4.91% | BORDERLINE_THIN | IDIOSYNCRATIC | 09:29:17 | 36 | 2 | 09:29:17 | — | U.S. Trading Session |
| **FSLY** | 19.5200 | +0.36% | 63 | 1,234 | 35,309 | -0.46% | BORDERLINE_INTRADAY | NO_MOVE | 09:30:00 | 33 | 2 | 09:30:00 | — | U.S. Trading Session |
| **FTNT** | 175.8100 | +2.20% | 468 | 84,086 | 62,147 | +0.83% | BELOW | IDIOSYNCRATIC | 09:30:00 | 35 | 2 | 09:30:00 | — | U.S. Trading Session |
| **LUMN** | 4.6600 | -1.93% | 11 | 50 | 29,132 | -4.18% | BORDERLINE_TAPE_ONLY | NO_MOVE | 09:28:30 | 35 | 2 | 09:28:30 | — | U.S. Trading Session |
| **OC** | 136.9900 | -1.37% | 1 | 135 | 257 | -2.21% | BELOW | MARKET_BETA | 09:28:30 | 35 | 2 | 09:28:30 | — | U.S. Trading Session |
| **QNST** | 22.4500 | -0.07% | 1 | 22 | 1,525 | -0.67% | BELOW | NO_MOVE | 09:29:10 | 34 | 2 | 09:29:10 | — | U.S. Trading Session |
| **RPD** | 16.8500 | +0.89% | 28 | 476 | 15,530 | +0.14% | BELOW | IDIOSYNCRATIC | 09:29:15 | 34 | 2 | 09:29:15 | — | U.S. Trading Session |
| **SAIL** | 23.9400 | +1.21% | 76 | 1,841 | 33,052 | +0.83% | BELOW | IDIOSYNCRATIC | 09:30:00 | 33 | 2 | 09:30:00 | — | U.S. Trading Session |
| **UNFI** | 55.6000 | -0.22% | 100 | 5,548 | 643 | +0.18% | BELOW | NO_MOVE | 08:52:40 | 72 | 2 | 08:52:40 | — | U.S. Trading Session |

_Widest absolute gap on any source: 6.24% against a 4.00% trigger - a 0.64x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 34 min, max 72 min._
_Tape waves: wave 1 at 10:03:16 ET (12 names); wave 2 at 10:04:48 ET (3 names)_

_12 of 12 symbols priced._
