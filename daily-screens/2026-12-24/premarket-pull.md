# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ANT** | 152.9100 | +1.32% | 0 | — | 2,461,576 | — | BELOW | SECTOR_BETA | 08:56:49 | 0 | 2 | 08:56:48, 08:56:49 | — | — |
| **ASST** | 11.3200 | +5.12% | 0 | — | 431,358 | — | BORDERLINE_THIN | IDIOSYNCRATIC | 08:58:13 | 0 | 2 | 08:58:12, 08:58:13 | — | — |
| **BAND** | 43.2500 | +0.25% | 0 | — | 100 | — | BELOW | NO_MOVE | 08:56:49 | 0 | 2 | 08:56:48, 08:56:49 | — | — |
| **DHT** | 23.5800 | +0.38% | 0 | — | 1,600 | — | BELOW | NO_MOVE | 08:56:49 | 0 | 2 | 08:56:48, 08:56:49 | — | — |
| **FLO** | 4.9900 | +0.00% | 0 | — | 2,404 | — | BELOW | NO_MOVE | 08:56:49 | 0 | 2 | 08:56:48, 08:56:49 | — | — |
| **MP** | 40.0800 | -4.94% | 0 | — | 497,106 | — | BORDERLINE_THIN | IDIOSYNCRATIC | 08:58:13 | 0 | 2 | 08:58:12, 08:58:13 | — | — |
| **MSTR** | 61.4100 | +4.62% | 0 | — | 772,852 | — | BORDERLINE_THIN | IDIOSYNCRATIC | 08:58:13 | 0 | 2 | 08:58:12, 08:58:13 | — | — |
| **NVDA** | 140.8100 | -0.64% | 0 | — | 2,171,155 | — | BELOW | NO_MOVE | 08:56:49 | 0 | 2 | 08:56:49 | — | — |
| **PEPG** | 4.6400 | +3.45% | 0 | — | 414 | — | BELOW | IDIOSYNCRATIC | 08:58:13 | 0 | 2 | 08:58:12, 08:58:13 | — | — |
| **USAR** | 5.8200 | -8.53% | 0 | — | 2,316,642 | — | BORDERLINE_THIN | IDIOSYNCRATIC | 08:58:13 | 0 | 2 | 08:58:12, 08:58:13 | — | — |
| **UUUU** | 6.5500 | -5.34% | 0 | — | 438,618 | — | BORDERLINE_THIN | IDIOSYNCRATIC | 08:58:13 | 0 | 2 | 08:58:12, 08:58:13 | — | — |
| **VSNT** | 41.2000 | -0.61% | 0 | — | 1,518 | — | BELOW | NO_MOVE | 08:56:49 | 0 | 2 | 08:56:49 | — | — |

_Widest absolute gap on any source: 8.53% against a 4.00% trigger - a 0.47x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 0 min, max 0 min._
_Tape waves: wave 1 at 08:56:49 ET (12 names); wave 2 at 08:58:13 ET (6 names)_

_12 of 12 symbols priced._
