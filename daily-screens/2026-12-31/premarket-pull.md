# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ALLT** | 10.9000 | +0.44% | 0 | — | 3,987 | — | BELOW | NO_MOVE | 08:59:00 | 167 | 2 | 08:59:00 | — | — |
| **ARQQ** | 22.7300 | -2.96% | 0 | — | 48,561 | — | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 09:28:00 | 138 | 2 | 09:28:00 | — | — |
| **FEIM** | 96.2900 | — | 0 | — | — | — | NO_PRINT | NO_MOVE | — | — | 4 | — | — | — |
| **IONQ** | 33.9200 | -0.18% | 0 | — | 910,947 | — | BELOW | NO_MOVE | 09:14:00 | 152 | 2 | 09:14:00 | — | — |
| **NGL** | 16.8900 | — | 0 | — | — | — | NO_PRINT | NO_MOVE | — | — | 4 | — | — | — |
| **OKTA** | 254.0500 | -0.02% | 0 | — | 70,534 | — | BELOW | NO_MOVE | 09:29:00 | 137 | 2 | 09:29:00 | — | — |
| **QMCO** | 22.9600 | +1.25% | 0 | — | 6,987 | — | BELOW | IDIOSYNCRATIC | 09:17:00 | 149 | 2 | 09:17:00 | — | — |
| **RPD** | 23.9000 | +1.13% | 0 | — | 25,442 | — | BORDERLINE_INTRADAY | NO_MOVE | 09:18:00 | 148 | 2 | 09:18:00 | — | — |
| **RXRX** | 2.9300 | -1.36% | 0 | — | 162,556 | — | BELOW | SECTOR_BETA | 09:29:00 | 137 | 2 | 09:29:00 | — | — |
| **S** | 39.4100 | +0.74% | 0 | — | 334,448 | — | BELOW | NO_MOVE | 09:14:00 | 152 | 2 | 09:14:00 | — | — |
| **USAR** | 6.6300 | +0.30% | 0 | — | 2,346,675 | — | BELOW | NO_MOVE | 09:29:00 | 137 | 2 | 09:29:00 | — | — |
| **UTI** | 27.7600 | +0.14% | 0 | — | 464 | — | BELOW | NO_MOVE | 08:47:00 | 179 | 2 | 08:47:00 | — | — |

_Widest absolute gap on any source: 2.96% against a 4.00% trigger - a 1.35x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 149 min, max 179 min._
_Tape waves: wave 1 at 11:46:00 ET (12 names)_

_12 of 12 symbols priced._
