# Pre-market pull

_Cache-safe pre-market prices. The tape is pulled until the cached vintage STOPS CHANGING (min 2, max 4) and the payload with the newest internal timestamp wins, because Nasdaq's extended-trading endpoint is served from a shared HTTP cache that can return hours-old snapshots for the same URL. The published gap comes from the tape's last EXECUTED print; the live quote is published separately; Cboe and TradingView supply independent, explicitly-timestamped cross-checks. `tape_lag_min` is how many minutes the newest print is BEHIND the wall clock - the number that makes staleness visible._

| Ticker | Close | Gap % (tape) | Exec shares | Exec notional | PM volume | Quote % | Verdict | Driver | Tape newest | Lag (min) | Pulls | Vintages | Cboe | Mkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ANT** | 106.4500 | -2.45% | 2 | 208 | 5,915,792 | -2.72% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:21:00 | 16 | 2 | 08:21:00 | — | Pre-Market |
| **CRWV** | 47.9600 | +1.94% | 25 | 1,222 | 1,646,436 | +1.75% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:20:03 | 16 | 3 | 08:19:00, 08:20:03 | — | Pre-Market |
| **FUTU** | 91.3200 | +0.86% | 100 | 9,211 | 13,893 | +1.07% | BELOW | NO_MOVE | 08:17:31 | 18 | 2 | 08:17:31 | — | Pre-Market |
| **HLF** | 17.6800 | -1.58% | 1 | 17 | 13,615 | +0.00% | BELOW | IDIOSYNCRATIC | 08:14:21 | 21 | 2 | 08:14:21 | — | Pre-Market |
| **INTC** | 59.2000 | +1.94% | 10 | 603 | 2,534,251 | +1.74% | BELOW | SECTOR_BETA | 08:19:00 | 16 | 2 | 08:19:00 | — | Pre-Market |
| **IREN** | 14.8900 | +4.46% | 75 | 1,167 | 4,898,557 | +4.03% | FLAGGED | CRYPTO_BETA | 08:21:00 | 16 | 2 | 08:21:00 | — | Pre-Market |
| **NVDA** | 152.5500 | +3.18% | 100 | 15,740 | 17,180,438 | +3.39% | BORDERLINE_INTRADAY | SECTOR_BETA | 08:21:32 | 15 | 4 | 08:19:10, 08:21:13, 08:21:32 | — | Pre-Market |
| **RIG** | 5.0800 | +3.74% | 8,000 | 42,160 | 267,394 | +3.94% | BORDERLINE_INTRADAY | IDIOSYNCRATIC | 08:19:02 | 18 | 2 | 08:19:02 | — | Pre-Market |
| **SNDK** | 89.8300 | +0.96% | 6 | 544 | 5,712,375 | +0.39% | BELOW | NO_MOVE | 08:19:01 | 17 | 3 | 08:18:36, 08:19:01 | — | Pre-Market |
| **SPCX** | 137.9200 | +0.77% | 35 | 4,865 | 2,891,283 | +0.58% | BELOW | NO_MOVE | 08:19:23 | 16 | 2 | 08:19:06, 08:19:23 | — | Pre-Market |
| **UUUU** | 5.9100 | +4.23% | 1 | 6 | 263,163 | +4.04% | BORDERLINE_THIN | IDIOSYNCRATIC | 08:21:10 | 16 | 3 | 08:19:15, 08:21:10 | — | Pre-Market |
| **VERA** | 34.9200 | +0.03% | 2 | 70 | 2,570 | +0.00% | BORDERLINE_INTRADAY | NO_MOVE | 08:14:14 | 22 | 2 | 08:14:14 | — | Pre-Market |

_Widest absolute gap on any source: 4.46% against a 4.00% trigger - a 0.90x margin, so the flag decision is immune to whichever cached vintage a source returns._
_Tape lag (newest print behind the wall clock): median 16 min, max 22 min._
_Tape waves: wave 1 at 08:35:46 ET (12 names); wave 2 at 08:36:48 ET (5 names)_

_12 of 12 symbols priced._
