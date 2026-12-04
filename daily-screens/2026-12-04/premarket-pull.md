# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ARGX** | 1195.2300 | +0.04% | 4 | 4,783 | 1,088 | +0.32% | BELOW | NO_MOVE | 08:15:49 | 20 | 2 | 08:15:49 | — | Pre-Market |
| **FAC** | 4.8800 | -2.25% | 1 | 5 | 10,170 | -2.61% | BORDERLINE_INTRADAY | NO_MOVE | 08:05:13 | 37 | 2 | 08:05:13 | — | Pre-Market |
| **GTLB** | 54.1400 | -1.26% | 2 | 107 | 11,414 | -0.55% | BELOW | SECTOR_BETA | 08:19:46 | 16 | 2 | 08:19:46 | — | Pre-Market |
| **LAES** | 3.5300 | -6.79% | 187 | 615 | 4,803,881 | -5.67% | FLAGGED | IDIOSYNCRATIC | 08:27:04 | 15 | 4 | 08:25:00, 08:26:03, 08:27:04 | — | Pre-Market |
| **LYCA** | 42.9600 | +4.00% | 1 | 45 | 3 | +4.00% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:26:28 | 16 | 4 | 07:55:51, 08:26:28 | — | Pre-Market |
| **MAAS** | 14.4700 | -6.84% | 2 | 27 | 17 | -4.84% | BORDERLINE_THIN | IDIOSYNCRATIC | 06:47:40 | 115 | 2 | 06:47:40 | — | Pre-Market |
| **NWL** | 6.6800 | +1.05% | 40 | 270 | 254 | -1.14% | BELOW | SECTOR_BETA | 08:12:26 | 23 | 2 | 08:12:26 | — | Pre-Market |
| **PBLS** | 39.4700 | -0.25% | 51 | 2,008 | 53 | -0.25% | BELOW | NO_MOVE | 08:08:21 | 27 | 2 | 08:08:21 | — | Pre-Market |
| **PTRN** | 23.3100 | -3.48% | 174 | 3,915 | 217 | +5.11% | BORDERLINE_TAPE_ONLY | IDIOSYNCRATIC | 07:53:07 | 49 | 2 | 07:53:07 | — | Pre-Market |
| **QNT** | 56.1500 | -4.58% | 1 | 54 | 251,916 | -4.13% | BORDERLINE_THIN | SECTOR_BETA | 08:27:05 | 15 | 3 | 08:26:05, 08:27:05 | — | Pre-Market |
| **SMMT** | 28.3200 | -1.09% | 100 | 2,801 | 110,732 | -1.16% | BORDERLINE_INTRADAY | MARKET_BETA | 08:19:12 | 16 | 2 | 08:19:12 | — | Pre-Market |
| **USAR** | 8.0000 | -4.00% | 60 | 461 | 298,988 | -2.25% | FLAGGED | IDIOSYNCRATIC | 08:26:01 | 16 | 2 | 08:26:01 | — | Pre-Market |

_Widest absolute gap on any source: 6.84% against a 4.00% trigger - a 0.58x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 20 min, max 115 min._
_Tape waves: wave 1 at 08:35:51 ET (12 names); wave 2 at 08:39:23 ET (7 names); wave 2 at 08:42:33 ET (7 names)_

_12 of 12 symbols priced._
