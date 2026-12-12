# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AVAV** | 139.8400 | -0.52% | 1 | 139 | 11,379 | -0.04% | BELOW | NO_MOVE | 08:19:42 | 16 | 3 | 08:18:19, 08:19:42 | — | Global Trading Session |
| **BTDR** | 3.4200 | +2.63% | 35 | 123 | 92,016 | +2.63% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:17:46 | 20 | 2 | 08:17:46 | — | Global Trading Session |
| **CHWY** | 25.7800 | -3.96% | 100 | 2,476 | 484,468 | -2.39% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:20:23 | 17 | 4 | 08:17:21, 08:18:14, 08:20:23 | — | Global Trading Session |
| **CIFR** | 7.3800 | +3.79% | 2 | 15 | 1,134,927 | +4.33% | BORDERLINE_TAPE_ONLY | IDIOSYNCRATIC | 08:22:27 | 15 | 4 | 08:19:07, 08:20:34, 08:22:27 | — | Global Trading Session |
| **CLSK** | 5.1300 | +1.95% | 1 | 5 | 265,033 | +2.14% | BELOW | SECTOR_BETA | 08:20:27 | 15 | 3 | 08:18:31, 08:20:27 | — | Global Trading Session |
| **DNTH** | 94.4500 | +0.00% | 2 | 189 | 131 | +0.01% | BELOW | NO_MOVE | 07:34:00 | 64 | 2 | 07:34:00 | — | Global Trading Session |
| **FRVO** | 11.8200 | +0.00% | 100 | 1,182 | 13,686 | +0.52% | BELOW | NO_MOVE | 08:13:37 | 22 | 2 | 08:13:37 | — | Global Trading Session |
| **MARA** | 5.0800 | +2.17% | 2,767 | 14,361 | 1,104,898 | +1.97% | BELOW | IDIOSYNCRATIC | 08:22:02 | 16 | 2 | 08:22:02 | — | Global Trading Session |
| **MBX** | 82.9500 | -3.57% | 20 | 1,600 | 35,866 | -4.28% | BORDERLINE_TAPE_ONLY | IDIOSYNCRATIC | 08:21:04 | 17 | 4 | 08:17:16, 08:20:47, 08:21:04 | — | Global Trading Session |
| **MOD** | 253.0000 | -0.22% | 1 | 252 | 13,200 | -0.20% | BELOW | NO_MOVE | 08:17:33 | 18 | 2 | 08:17:33 | — | Global Trading Session |
| **NAVN** | 31.4900 | -0.29% | 10 | 314 | 5,661 | +1.13% | BELOW | NO_MOVE | 08:07:59 | 28 | 2 | 08:07:59 | — | Global Trading Session |
| **VKTX** | 40.3900 | -2.77% | 1,460 | 57,334 | 83,889 | -2.90% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:21:06 | 17 | 4 | 08:19:19, 08:21:06 | — | Global Trading Session |

_Widest absolute gap on any source: 3.96% against a 4.00% trigger - a 1.01x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 17 min, max 64 min._
_Tape waves: wave 1 at 08:35:48 ET (12 names); wave 2 at 08:37:47 ET (7 names)_

_12 of 12 symbols priced._
