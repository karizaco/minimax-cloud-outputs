# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AADX** | 7.4800 | -0.80% | 100 | 742 | 1,052 | -1.20% | BELOW | NO_MOVE | 08:07:03 | 30 | 2 | 08:07:03 | — | Pre-Market |
| **ARRY** | 4.4400 | +0.61% | 1,188 | 5,307 | 2,166 | +1.13% | BELOW | NO_MOVE | 08:20:35 | 16 | 2 | 08:20:35 | — | Pre-Market |
| **ASTS** | 26.8500 | +2.12% | 120 | 3,290 | 442,143 | +1.68% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:23:08 | 15 | 4 | 08:21:20, 08:22:00, 08:23:08 | — | Pre-Market |
| **BTDR** | 3.1000 | +0.97% | 2 | 6 | 92,232 | +1.29% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:20:36 | 16 | 3 | 08:18:49, 08:20:36 | — | Pre-Market |
| **CAR** | 144.5400 | -2.32% | 25 | 3,530 | 576 | -0.89% | BELOW | NO_MOVE | 08:15:17 | 23 | 2 | 08:15:17 | — | Pre-Market |
| **CHTR** | 153.8700 | -0.56% | 1 | 153 | 816 | -0.89% | BELOW | NO_MOVE | 08:00:24 | 36 | 2 | 08:00:24 | — | Pre-Market |
| **INIO** | 13.0200 | +1.77% | 70 | 928 | 15,677 | +1.77% | BORDERLINE_INTRADAY | SECTOR_BETA | 07:59:07 | 38 | 2 | 07:59:07 | — | Pre-Market |
| **JOBY** | 4.0500 | +0.49% | 100 | 407 | 318,922 | +0.00% | BELOW | NO_MOVE | 08:21:01 | 16 | 2 | 08:21:01 | — | Pre-Market |
| **LI** | 12.4200 | +0.48% | 400 | 4,992 | 60,346 | +0.32% | BELOW | NO_MOVE | 08:20:25 | 16 | 2 | 08:20:25 | — | Pre-Market |
| **QXO** | 12.1700 | +0.97% | 12 | 147 | 17,052 | +0.25% | BELOW | MARKET_BETA | 08:18:16 | 19 | 2 | 08:18:16 | — | Pre-Market |
| **RH** | 111.1000 | +0.36% | 2 | 223 | 275 | -0.01% | BELOW | NO_MOVE | 08:20:54 | 16 | 2 | 08:20:54 | — | Pre-Market |
| **SHLS** | 7.4800 | +0.40% | 300 | 2,253 | 6,487 | +0.56% | BELOW | NO_MOVE | 08:04:00 | 33 | 2 | 08:04:00 | — | Pre-Market |

_Widest absolute gap on any source: 2.32% against a 4.00% trigger - a 1.72x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 19 min, max 38 min._
_Tape waves: wave 1 at 08:36:57 ET (12 names); wave 2 at 08:38:33 ET (2 names)_

_12 of 12 symbols priced._
