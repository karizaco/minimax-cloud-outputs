# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AVAV** | 135.8200 | -0.53% | 1 | 135 | 8,746 | -0.46% | BELOW | NO_MOVE | 08:19:23 | 17 | 2 | 08:19:23 | — | Global Trading Session |
| **BTDR** | 2.9700 | -1.18% | 333 | 977 | 164,333 | -0.34% | BELOW | CRYPTO_BETA | 08:20:08 | 16 | 2 | 08:20:08 | — | Global Trading Session |
| **CHWY** | 26.7200 | +0.67% | 8 | 215 | 4,942 | +0.97% | BELOW | NO_MOVE | 08:18:45 | 17 | 2 | 08:18:45 | — | Global Trading Session |
| **CIFR** | 6.6200 | +0.00% | 5 | 33 | 219,252 | -0.15% | BELOW | NO_MOVE | 08:21:02 | 15 | 4 | 08:18:09, 08:20:36, 08:21:02 | — | Global Trading Session |
| **CLSK** | 4.5850 | +0.11% | 330 | 1,515 | 93,207 | +0.67% | BELOW | NO_MOVE | 08:20:08 | 16 | 2 | 08:20:08 | — | Global Trading Session |
| **DNTH** | 100.7100 | +2.00% | 1 | 103 | 82 | +0.00% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:20:53 | 15 | 3 | 07:37:39, 08:20:53 | — | Global Trading Session |
| **FRVO** | 12.0700 | +0.00% | 13 | 157 | 8,750 | -0.58% | BORDERLINE_INTRADAY | NO_MOVE | 08:20:01 | 16 | 2 | 08:20:01 | — | Global Trading Session |
| **MARA** | 4.6400 | -1.94% | 1 | 5 | 948,763 | -1.51% | BELOW | CRYPTO_BETA | 08:34:03 | 16 | 4 | 08:32:00, 08:33:18, 08:34:03 | — | Global Trading Session |
| **MBX** | 78.9100 | +1.99% | 5 | 402 | 148 | +1.99% | BELOW | IDIOSYNCRATIC | 08:08:26 | 28 | 2 | 08:08:26 | — | Global Trading Session |
| **MOD** | 253.0000 | +0.11% | 100 | 25,328 | 32,656 | +0.19% | BELOW | NO_MOVE | 08:20:22 | 16 | 4 | 08:17:18, 08:20:22 | — | Global Trading Session |
| **NAVN** | 32.2100 | +1.49% | 100 | 3,269 | 4,470 | +1.06% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:10:08 | 26 | 2 | 08:10:08 | — | Global Trading Session |
| **VKTX** | 38.1500 | +0.66% | 5 | 192 | 32,653 | +1.49% | BELOW | SECTOR_BETA | 08:21:20 | 15 | 3 | 08:19:08, 08:21:20 | — | Global Trading Session |

_Widest absolute gap on any source: 2.00% against a 4.00% trigger - a 2.00x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 16 min, max 28 min._
_Tape waves: wave 1 at 08:36:26 ET (12 names); wave 2 at 08:37:57 ET (1 names); wave 2 at 08:38:25 ET (1 names); wave 2 at 08:49:45 ET (1 names)_

_12 of 12 symbols priced._
