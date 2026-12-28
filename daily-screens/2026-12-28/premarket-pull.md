# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ABVX** | 79.4100 | — | 0 | — | — | +0.22% | NO_PRINT | NO_MOVE | — | — | — | — | — | Global Trading Session |
| **ALM** | 9.3500 | — | 0 | — | — | +4.60% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **ALOY** | 4.6200 | — | 0 | — | — | +6.93% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **BHF** | 28.4300 | — | 0 | — | — | -1.51% | NO_PRINT | MARKET_BETA | — | — | — | — | — | Global Trading Session |
| **BRUN** | 4.9600 | — | 0 | — | — | -6.80% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **CRWV** | 57.0500 | — | 0 | — | — | -4.10% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **ERAS** | 19.6100 | — | 0 | — | — | -1.63% | NO_PRINT | NO_MOVE | — | — | — | — | — | Global Trading Session |
| **HYMC** | 17.1100 | — | 0 | — | — | -2.40% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **MDXG** | 3.3700 | — | 0 | — | — | -0.30% | NO_PRINT | NO_MOVE | — | — | — | — | — | Global Trading Session |
| **NUAI** | 5.6300 | — | 0 | — | — | -3.02% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **SHAZ** | 31.7300 | — | 0 | — | — | -4.79% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |
| **UUUU** | 6.7500 | — | 0 | — | — | +7.85% | NO_PRINT | IDIOSYNCRATIC | — | — | — | — | — | Global Trading Session |

_Tape waves: wave 1 at 08:40:19 ET (12 names); wave 2 at 08:49:26 ET (0 names)_

_12 of 12 symbols priced._
