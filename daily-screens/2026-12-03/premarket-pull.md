# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ABTC** | 5.9300 | -7.67% | 500 | 2,737 | 220,053 | -7.76% | FLAGGED | IDIOSYNCRATIC | 08:21:08 | 16 | 4 | 08:17:32, 08:21:08 | — | Pre-Market |
| **AEHR** | 53.8300 | -1.48% | 10 | 530 | 94,813 | -1.47% | BELOW | MARKET_BETA | 08:20:25 | 15 | 2 | 08:20:25 | — | Pre-Market |
| **BE** | 225.7900 | +0.02% | 40 | 9,034 | 946,988 | +0.49% | BORDERLINE_INTRADAY | NO_MOVE | 08:20:03 | 16 | 4 | 08:19:02, 08:20:03 | — | Pre-Market |
| **CBRS** | 122.2900 | -1.79% | 1 | 120 | 327,613 | -0.96% | BELOW | MARKET_BETA | 08:20:10 | 15 | 3 | 08:19:00, 08:20:10 | — | Pre-Market |
| **DRUG** | 33.1900 | +1.96% | 1 | 34 | 151 | +2.44% | BELOW | IDIOSYNCRATIC | 07:54:08 | 41 | 2 | 07:54:08 | — | Pre-Market |
| **ENTX** | 3.9300 | +0.00% | 100 | 393 | 100 | +0.00% | BORDERLINE_INTRADAY | NO_MOVE | 08:02:20 | 33 | 2 | 08:02:20 | — | Pre-Market |
| **FAC** | 4.6300 | +3.24% | 68 | 325 | 9,388 | +3.02% | BELOW | IDIOSYNCRATIC | 08:00:16 | 37 | 2 | 08:00:16 | — | Pre-Market |
| **FCEL** | 11.0000 | -2.09% | 1 | 11 | 148,304 | -1.59% | BELOW | SECTOR_BETA | 08:20:04 | 17 | 2 | 08:20:04 | — | Pre-Market |
| **FRVO** | 12.3300 | -1.26% | 250 | 3,044 | 40,837 | -1.46% | BELOW | MARKET_BETA | 08:20:26 | 15 | 2 | 08:20:26 | — | Pre-Market |
| **HUT** | 67.9900 | -3.74% | 5 | 327 | 211,573 | -3.72% | BORDERLINE_INTRADAY | CRYPTO_BETA | 08:21:36 | 15 | 4 | 08:20:04, 08:21:36 | — | Pre-Market |
| **MTZ** | 190.3800 | -0.79% | 80 | 15,110 | 6,883 | -0.06% | BELOW | NO_MOVE | 08:03:17 | 32 | 2 | 08:03:17 | — | Pre-Market |
| **SLS** | 16.6700 | -2.46% | 61 | 992 | 115,719 | -2.73% | BELOW | IDIOSYNCRATIC | 08:21:11 | 16 | 2 | 08:21:11 | — | Pre-Market |

_Widest absolute gap on any source: 7.67% against a 4.00% trigger - a 0.52x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 16 min, max 41 min._
_Tape waves: wave 1 at 08:35:45 ET (12 names); wave 2 at 08:37:01 ET (5 names)_

_12 of 12 symbols priced._
