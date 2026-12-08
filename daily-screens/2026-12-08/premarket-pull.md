# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AKAM** | 107.2200 | +1.05% | 99 | 10,727 | 4,167 | +0.64% | BELOW | MARKET_BETA | 08:19:49 | 16 | 2 | 08:19:49 | — | Global Trading Session |
| **ALVO** | 3.5600 | -1.40% | 6 | 21 | 2,444 | -0.84% | BELOW | NO_MOVE | 08:18:00 | 18 | 2 | 08:18:00 | — | Global Trading Session |
| **AMC** | 3.2600 | -0.00% | 30 | 98 | 95,535 | +0.00% | BELOW | NO_MOVE | 08:20:01 | 16 | 2 | 08:20:01 | — | Global Trading Session |
| **BAH** | 105.7100 | +0.55% | 20 | 2,126 | 2,523 | +0.20% | BELOW | NO_MOVE | 08:18:43 | 17 | 2 | 08:18:43 | — | Global Trading Session |
| **DFTX** | 34.6200 | +0.20% | 1 | 35 | 218 | +0.78% | BELOW | NO_MOVE | 08:14:43 | 21 | 2 | 08:14:43 | — | Global Trading Session |
| **DOCU** | 87.9600 | +0.33% | 10 | 882 | 8,422 | -0.04% | BELOW | NO_MOVE | 08:19:43 | 16 | 2 | 08:19:43 | — | Global Trading Session |
| **ETON** | 61.5400 | -0.37% | 2 | 123 | 3,075 | -0.20% | BELOW | NO_MOVE | 08:09:45 | 26 | 2 | 08:09:45 | — | Global Trading Session |
| **NP** | 27.7500 | — | 0 | — | — | +0.00% | NO_PRINT | NO_MOVE | — | — | — | — | — | Global Trading Session |
| **PBLS** | 36.5600 | +0.38% | 32 | 1,174 | 40 | +0.38% | BELOW | NO_MOVE | 07:53:32 | 42 | 2 | 07:53:32 | — | Global Trading Session |
| **PD** | 16.8800 | -0.65% | 1 | 17 | 173 | -0.65% | BELOW | NO_MOVE | 07:45:37 | 54 | 2 | 07:45:37 | — | Global Trading Session |
| **RBLX** | 64.5000 | -0.37% | 1 | 64 | 22,908 | -0.31% | BELOW | NO_MOVE | 08:19:04 | 17 | 2 | 08:19:04 | — | Global Trading Session |
| **S** | 32.2200 | +0.03% | 5 | 161 | 79,793 | +0.00% | BELOW | NO_MOVE | 08:18:24 | 17 | 2 | 08:18:24 | — | Global Trading Session |

_Widest absolute gap on any source: 1.40% against a 4.00% trigger - a 2.85x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 17 min, max 54 min._
_Tape waves: wave 1 at 08:35:56 ET (12 names); wave 2 at 08:39:36 ET (1 names)_

_12 of 12 symbols priced._
