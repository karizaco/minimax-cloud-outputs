# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 8.7700 | -2.05% | 20 | 172 | 46,760 | -0.91% | BELOW | IDIOSYNCRATIC | 08:18:00 | 19 | 2 | 08:18:00 | — | Pre-Market |
| **ANT** | 110.7600 | -3.52% | 612 | 65,398 | 3,464,071 | -2.85% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:20:00 | 17 | 2 | 08:20:00 | — | Pre-Market |
| **BE** | 227.2200 | -3.99% | 6 | 1,309 | 1,073,507 | -3.18% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:21:01 | 16 | 2 | 08:21:01 | — | Pre-Market |
| **BTDR** | 3.9400 | -2.28% | 3 | 12 | 336,352 | -2.03% | BORDERLINE_INTRADAY | CRYPTO_BETA | 08:20:18 | 16 | 2 | 08:20:18 | — | Pre-Market |
| **CBIO** | 21.4500 | -2.37% | 7 | 147 | 214 | -1.07% | BELOW | IDIOSYNCRATIC | 08:17:14 | 19 | 2 | 08:17:14 | — | Pre-Market |
| **LIND** | 40.3600 | -0.25% | 1 | 40 | 69 | -0.27% | BELOW | NO_MOVE | 07:51:51 | 44 | 2 | 07:51:51 | — | Pre-Market |
| **RXRX** | 3.3300 | -2.38% | 2 | 6 | 361,587 | -2.10% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:21:02 | 16 | 4 | 08:19:02, 08:20:00, 08:21:02 | — | Pre-Market |
| **SHAZ** | 25.9900 | -4.73% | 2 | 50 | 89,835 | -3.04% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:21:31 | 15 | 2 | 08:21:31 | — | Pre-Market |
| **SLGL** | 265.0000 | +0.29% | 1 | 266 | 1,526 | -1.59% | BELOW | SECTOR_BETA | 08:20:05 | 16 | 2 | 08:20:05 | — | Pre-Market |
| **SMMT** | 23.4800 | +0.34% | 5 | 118 | 173,422 | +0.51% | BORDERLINE_INTRADAY | NO_MOVE | 08:20:19 | 15 | 2 | 08:20:19 | — | Pre-Market |
| **VSAT** | 76.6700 | -2.95% | 1 | 74 | 1,207 | -1.66% | BELOW | IDIOSYNCRATIC | 08:17:24 | 19 | 2 | 08:17:24 | — | Pre-Market |
| **VVVV** | 17.8700 | — | 0 | — | — | +0.00% | NO_PRINT | NO_MOVE | — | — | — | — | — | Pre-Market |

_Widest absolute gap on any source: 4.73% against a 4.00% trigger - a 0.85x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 16 min, max 44 min._
_Tape waves: wave 1 at 08:35:50 ET (12 names); wave 2 at 08:36:47 ET (8 names)_

_12 of 12 symbols priced._
