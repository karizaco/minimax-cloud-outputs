# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGLT | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| ALAB | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| BGIN | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| BRUN | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| CMPS | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| CRDO | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| GLXY | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| PENG | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| QMCO | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| UNIT | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| WOLF | — | — | — | — | — | — | — | — | — | — | — | — | — | — |
| XXI | — | — | — | — | — | — | — | — | — | — | — | — | — | — |

_Tape waves: wave 1 at 08:53:10 ET (0 names)_

_0 of 12 symbols priced; 12 missing_
