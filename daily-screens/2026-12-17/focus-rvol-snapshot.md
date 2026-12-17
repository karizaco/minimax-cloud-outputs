---
date: 2026-12-17
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-17
focus_dir_date: 2026-12-16
screen_data_date: 2026-12-15
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1409
wider_universe_source: focus+master+17
wider_universe_size: 1397
wider_shown: 25
elapsed_minutes: 15
session_fraction: 0.0385
source: Yahoo chart API 5m bars (interval=5m&range=1mo, regular session only) for the session volume, the 09:45 close and the prior-10 same-window baseline; Yahoo chart API 1d bars (range=3mo) for the prior-10 full-day volume; TradingView america scanner average_volume_10d_calc for the denominator (ONE pull, used for BOTH sides of every crossing); Yahoo chart API 5m bars with includePrePost=true for the published rows only, to measure the pre-market share
method: rvol_tod_normalised, time-of-day-normalised intraday RVOL. Today's window is 09:30-09:45 ET - 15 of 390 session minutes - compared with the SAME clock window on the prior 10 eligible sessions, then scaled to full-day units by the prior-10 mean full-day volume divided by TV average_volume_10d_calc. The earlier reading is the same metric over the 09:30-09:35 slot, against the prior-10 mean of that same slot, on the same denominator.
metric_def: rvol_tod_normalised = (cumulative volume 09:30 -> the fire's bar, today) / (mean cumulative volume over 09:30 -> the SAME clock window across the prior 10 sessions) x (mean full-day volume across those prior 10 sessions / TV average_volume_10d_calc); rvol_intraday_live = cumulative session volume to the fire bar / TV average_volume_10d_calc (reference only, never bucketed); rvol_prev = the same formula over the earlier cross-check snapshot's window against the prior-10 mean of that same window; rvol_at_09_38 = the raw cumulative ratio at that earlier snapshot; pm_share_pct = pre-market volume before 09:30 as a percentage of the session volume
bucket_rule: rvol_now >= 1.5 -> RVOL Required, otherwise Liquid
rvol_required_bucket: 1.5
rvol_alert_threshold: 1.5
near_miss_floor: 1.275
alert_rule: An alert fires for a name whose rvol_now is at or above RVOL_ALERT_THRESHOLD (1.5) AND whose prev_session_rvol is below RVOL_ALERT_THRESHOLD (1.5) - that is, the name crossed UP through the alert bar since the previous session's reading of the same metric.
pm_source_status: partial
cross_check_source: same_series_truncated
status: ok
upstream: /workspace/daily-screens/2026-12-16/focus.md
names_unpriced: 282
published_rows: 138
selectivity: broad_tape
universe_median_rvol: 1.0379
universe_p90_rvol: 2.3963
universe_share_ge_1_5_pct: 26.44
universe_crossings: 194
contract: focus-rvol-alert-v2
---

# Focus RVOL snapshot - 2026-12-17 09:45 ET (cron #07)

## TL;DR
- **1127 of 1409** names scored (12 focus + 1397 wider union); **138 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 29 of 138 published** (109 Liquid); **101 near misses**; **12 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **26.44% of the 1127 scored names cleared the 1.5x bar** (median 1.0379x, p90 2.3963x) and there were **194 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: STLD (ACCELERATING), AEIS (DECELERATING), SEDG (DECELERATING), PBLS (DECELERATING), TEM (DECELERATING), ARRY (DECELERATING), TE (DECELERATING), FLTW (DECELERATING), MRK (DECELERATING), MRVI (DECELERATING), MRNA (DECELERATING), SHOE (DECELERATING).** **1 are still building and 11 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **45 building vs 39 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1397 names from focus+master+17
- scored: 1127; unscored: 282; published rows: 138
- **the scored universe's distribution** (the context for every count below): median 1.0379x, p75 1.5604x, p90 2.3963x, p99 8.1136x; 35.4% at or above 1.275x, **26.44% at or above 1.5x**, 14.82% at or above 2x, 5.77% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WOLF | 28.38 | 2.31 | 30.3942 | 29.3970 | 1.5473 | ACCELERATING | 4.0288 | recomputed_same_feed | 4.5108 | 18.80 | RVOL Required | WATCH | 2185284 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FSLY | 20.20 | 0.123 | 2.1028 | 3.2196 | 0.0907 | DECELERATING | 2.1826 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 112425 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ABVX | 77.48 | 0.148 | 2.0932 | 2.5299 | 0.1076 | DECELERATING | 2.3591 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 107585 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LMND | 41.73 | 0.11 | 1.8283 | 1.2608 | 0.0470 | ACCELERATING | 2.4616 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 7658 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RGTI | 11.20 | 0.162 | 1.0609 | 0.8832 | 0.0874 | ACCELERATING | 0.7923 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 539751 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNT | 56.72 | 0.12 | 0.8892 | 0.6084 | 0.0544 | ACCELERATING | 0.8899 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 97934 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| INFQ | 9.39 | 0.102 | 0.8642 | 0.6691 | 0.0581 | ACCELERATING | 0.7364 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 294052 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NUAI | 4.74 | 0.0745 | 0.8293 | 0.7621 | 0.0396 | ACCELERATING | 1.2426 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 231090 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RLAY | 24.05 | 0.0363 | 0.7239 | 0.5808 | 0.0140 | ACCELERATING | 1.5488 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 5181 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ORCL | 118.50 | 0.119 | 0.7236 | 0.7595 | 0.0797 | STABLE | 1.4280 | recomputed_same_feed | 1.4192 | 6.88 | Liquid | WATCH | 1851512 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBRK | 114.71 | 0.059 | 0.7171 | 0.7520 | 0.0401 | STABLE | 0.5727 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 37573 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NET | 362.91 | 0.053 | 0.4727 | 0.4691 | 0.0342 | STABLE | 0.7598 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 61573 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DSP | 9.57 | 1.38 | 27.5893 | 58.8837 | 1.3466 | DECELERATING | 1.9268 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 553961 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRAL | 93.19 | 0.998 | 17.8796 | 16.7881 | 0.5887 | ACCELERATING | 11.5244 | recomputed_same_feed | 13.6583 | 18.88 | RVOL Required | WATCH | 239094 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MRNA | 248.48 | 1.56 | 15.5616 | 21.9002 | 1.3187 | DECELERATING | 0.7511 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6230872 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLTW | 83.39 | 3.03 | 13.2120 | 15.9463 | 2.9104 | DECELERATING | 1.0545 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KMX | 51.66 | 0.269 | 11.6417 | 9.8901 | 0.1034 | ACCELERATING | 2.0557 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LEN | 65.68 | 0.576 | 11.6341 | 14.5087 | 0.3843 | DECELERATING | 1.5138 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 440018 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHOE | 11.90 | 0.233 | 10.9083 | 17.9758 | 0.1823 | DECELERATING | 1.3275 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 5075 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ACN | 214.88 | 0.497 | 9.1617 | 14.5997 | 0.4063 | DECELERATING | 2.2807 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MRK | 137.23 | 0.319 | 9.1039 | 12.3174 | 0.2549 | DECELERATING | 1.0503 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1911944 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MRP | 21.97 | 0.16 | 9.0877 | 10.8543 | 0.1013 | DECELERATING | 2.9920 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 4757 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MRVI | 7.77 | 0.225 | 8.1136 | 14.2058 | 0.2054 | DECELERATING | 0.9349 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 18312 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TE | 0.93 | 0.942 | 7.1237 | 9.4582 | 0.6558 | DECELERATING | 0.6150 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6175135 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SLVR | 34.92 | 0.551 | 7.1216 | 8.3006 | 0.3809 | DECELERATING | 1.6666 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARRY | 3.95 | 0.271 | 6.8571 | 9.1104 | 0.2003 | DECELERATING | 1.1618 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GGB | 4.10 | 0.269 | 6.6014 | 8.8445 | 0.2237 | DECELERATING | 2.4967 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 2025151 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DFH | 6.44 | 0.336 | 6.5282 | 8.5679 | 0.3118 | DECELERATING | 5.0587 | recomputed_same_feed | 5.8483 | 16.37 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| STLD | 200.50 | 0.272 | 6.4938 | 3.4430 | 0.0957 | ACCELERATING | 0.9937 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8027 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FDS | 308.92 | 0.2 | 6.2572 | 4.9310 | 0.1159 | ACCELERATING | 2.1691 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 12041 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PAY | 35.13 | 0.124 | 5.5567 | 6.2721 | 0.0860 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 4392 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBIO | 17.50 | 0.325 | 5.5181 | 0.2702 | 0.0139 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SEDG | 19.58 | 0.237 | 5.4057 | 6.9554 | 0.1865 | DECELERATING | 1.1494 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ICHR | 33.63 | 0.274 | 5.1158 | 4.7433 | 0.1686 | ACCELERATING | 2.6565 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 30915 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TEM | 62.56 | 0.416 | 5.0978 | 7.0304 | 0.3203 | DECELERATING | 0.7770 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 555556 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PBLS | 35.32 | 0.0873 | 5.0456 | 6.9120 | 0.0752 | DECELERATING | 0.7271 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 107 | measured_from_nasdaq | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AEIS | 229.34 | 0.226 | 5.0397 | 5.6954 | 0.1708 | DECELERATING | 1.2355 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-17 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1409
- focus roster size: 12
- wider universe size: 1397
- scored: 1127; unpriced: 282; published rows: 138
- Required count: 29 (of 138 published)
- Liquid count: 109
- NEAR MISS count: 101 (45 building, 39 fading)
- alert count: 12 (1 building, 11 fading)
- crossings: 12 published; **194 across all 1127 scored names**
- universe distribution: median 1.0379x, p90 2.3963x; 26.44% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **STLD** - 6.4938x now vs 0.9937x on the prior session (recomputed_same_feed), close 200.50 - RVOL building 3.4430x -> 6.4938x, accumulation
- **AEIS** - 5.0397x now vs 1.2355x on the prior session (recomputed_same_feed), close 229.34 - RVOL fading 5.6954x -> 5.0397x, distribution
- **SEDG** - 5.4057x now vs 1.1494x on the prior session (recomputed_same_feed), close 19.58 - RVOL fading 6.9554x -> 5.4057x, distribution
- **PBLS** - 5.0456x now vs 0.7271x on the prior session (recomputed_same_feed), close 35.32 - RVOL fading 6.9120x -> 5.0456x, distribution
- **TEM** - 5.0978x now vs 0.7770x on the prior session (recomputed_same_feed), close 62.56 - RVOL fading 7.0304x -> 5.0978x, distribution
- **ARRY** - 6.8571x now vs 1.1618x on the prior session (recomputed_same_feed), close 3.95 - RVOL fading 9.1104x -> 6.8571x, distribution
- **TE** - 7.1237x now vs 0.6150x on the prior session (recomputed_same_feed), close 0.93 - RVOL fading 9.4582x -> 7.1237x, distribution
- **FLTW** - 13.2120x now vs 1.0545x on the prior session (recomputed_same_feed), close 83.39 - RVOL fading 15.9463x -> 13.2120x, distribution
- **MRK** - 9.1039x now vs 1.0503x on the prior session (recomputed_same_feed), close 137.23 - RVOL fading 12.3174x -> 9.1039x, distribution
- **MRVI** - 8.1136x now vs 0.9349x on the prior session (recomputed_same_feed), close 7.77 - RVOL fading 14.2058x -> 8.1136x, distribution
- **MRNA** - 15.5616x now vs 0.7511x on the prior session (recomputed_same_feed), close 248.48 - RVOL fading 21.9002x -> 15.5616x, distribution
- **SHOE** - 10.9083x now vs 1.3275x on the prior session (recomputed_same_feed), close 11.90 - RVOL fading 17.9758x -> 10.9083x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 45 building against 39 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| CXW | 1.3145 | 1.4347 | 0.0424 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QTEC | 1.4649 | 2.0727 | 0.2519 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INSM | 1.4142 | 1.4053 | 0.2020 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FISN | 1.4257 | 0.8087 | 0.2497 | ACCELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZIP | 1.3073 | 1.1928 | 0.1723 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CWK | 1.3424 | n/a | 0.2487 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VNCE | 1.3331 | 0.6899 | 0.2570 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SYRE | 1.4377 | 0.2729 | 0.5600 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSTS | 1.4313 | 0.5878 | 0.6304 | ACCELERATING | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CMG | 1.3841 | 1.0686 | 0.6013 | ACCELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UPBD | 1.2940 | 0.6919 | 0.5408 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRNM | 1.3818 | 0.3096 | 0.6425 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| Q | 1.3721 | 0.4996 | 0.7290 | ACCELERATING | 5.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVTX | 1.2908 | 1.5270 | 0.6677 | ACCELERATING | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| A | 1.2960 | 0.8689 | 0.7579 | ACCELERATING | 1.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SEI | 1.4665 | 1.3953 | 0.9341 | ACCELERATING | 13.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EQPT | 1.3572 | 0.6630 | 0.8306 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SVRA | 1.4099 | 1.5876 | 1.0101 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IGM | 1.2914 | 2.2670 | 0.9056 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TJX | 1.4423 | 1.5360 | 1.0731 | ACCELERATING | 0.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VLY | 1.2798 | 1.1731 | 0.9172 | ACCELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JCI | 1.4387 | 1.3564 | 1.0898 | ACCELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TFC | 1.4666 | 2.6790 | 1.1215 | ACCELERATING | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTNX | 1.2841 | 1.9821 | 0.9615 | ACCELERATING | 2.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TSEM | 1.4130 | 1.6730 | 1.0929 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELF | 1.2898 | 0.8438 | 0.9765 | ACCELERATING | 10.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XE | 1.4035 | 1.0611 | 1.1187 | ACCELERATING | 14.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLO | 1.3911 | 1.3173 | 1.1062 | ACCELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NNBR | 1.2838 | 1.9425 | 1.0009 | ACCELERATING | 18.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RPD | 1.3802 | 1.1960 | 1.1038 | ACCELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INIO | 1.3847 | 1.0068 | 1.1202 | ACCELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHAT | 1.3776 | 1.3710 | 1.1382 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QCOM | 1.3983 | 1.7367 | 1.1905 | ACCELERATING | 11.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ON | 1.3946 | 1.7273 | 1.2077 | ACCELERATING | 7.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PM | 1.3956 | 1.0513 | 1.2103 | ACCELERATING | 7.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DFTX | 1.3425 | 1.6106 | 1.1844 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GILD | 1.3745 | 1.1519 | 1.2178 | ACCELERATING | 5.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RSPT | 1.4633 | 0.8838 | 1.3211 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BETA | 1.3221 | 1.3029 | 1.1931 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UUUU | 1.4197 | 1.6548 | 1.2958 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BP | 1.3450 | 1.0015 | 1.2391 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QLYS | 1.4086 | 1.0530 | 1.3062 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMD | 1.4647 | 1.5060 | 1.3805 | ACCELERATING | 19.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLB | 1.4422 | 1.7390 | 1.3746 | ACCELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VRDN | 1.3896 | 1.3855 | 1.3333 | ACCELERATING | 1.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BRKR | 1.3268 | 1.7235 | 1.2799 | STABLE | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEEL | 1.4682 | 2.4011 | 1.4260 | STABLE | 13.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMZN | 1.2990 | 1.1345 | 1.2603 | STABLE | 19.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HRB | 1.4191 | 1.2019 | 1.3863 | STABLE | 5.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LIFE | 1.3806 | 4.3069 | 1.3512 | STABLE | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MARA | 1.3916 | 1.1661 | 1.3629 | STABLE | 16.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLOB | 1.3011 | 0.6179 | 1.2792 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JOBY | 1.4474 | 1.2432 | 1.4315 | STABLE | 23.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMAT | 1.3066 | 1.4676 | 1.3001 | STABLE | 17.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMPX | 1.4916 | 1.0135 | 1.4914 | STABLE | 22.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTLA | 1.3390 | 2.9592 | 1.3455 | STABLE | 22.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LEU | 1.3354 | 0.5577 | 1.3488 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACI | 1.2965 | 2.0493 | 1.3197 | STABLE | 10.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TGLS | 1.3079 | n/a | 1.3335 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VICI | 1.3022 | 5.1334 | 1.3350 | STABLE | 6.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MSFT | 1.2867 | 1.1868 | 1.3250 | STABLE | 18.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRDO | 1.3705 | 1.3639 | 1.4150 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRMI | 1.4639 | 1.2649 | 1.5153 | DECELERATING | 8.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WGMI | 1.4369 | 0.5614 | 1.4923 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BW | 1.3400 | 0.8670 | 1.3993 | DECELERATING | 20.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVT | 1.3533 | 1.0096 | 1.4226 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AG | 1.3673 | 6.1958 | 1.4427 | DECELERATING | 16.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OPEN | 1.2998 | 1.0029 | 1.3767 | DECELERATING | 20.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BRSL | 1.3160 | 4.6697 | 1.4029 | DECELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OKLO | 1.4024 | 0.9660 | 1.4969 | DECELERATING | 21.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CGON | 1.3781 | 0.2527 | 1.4763 | DECELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DJT | 1.3465 | 0.6725 | 1.4474 | DECELERATING | 32.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COHU | 1.3902 | 1.1071 | 1.4986 | DECELERATING | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KYMR | 1.4427 | 1.7690 | 1.5672 | DECELERATING | 29.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRWV | 1.4094 | 1.0615 | 1.5479 | DECELERATING | 24.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALAB | 1.3086 | 1.2206 | 1.4488 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GTLB | 1.2844 | 1.3979 | 1.4320 | DECELERATING | 6.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SNDK | 1.2994 | 1.2400 | 1.4472 | DECELERATING | 30.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMH | 1.4217 | 1.3385 | 1.5913 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HSAI | 1.4527 | 0.8511 | 1.6389 | DECELERATING | 4.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABCL | 1.4055 | 1.0673 | 1.6159 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRWD | 1.3859 | 0.6790 | 1.6341 | DECELERATING | 35.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SFM | 1.4415 | 1.1111 | 1.6957 | DECELERATING | 11.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IAM | 1.3711 | 2.1979 | 1.6370 | DECELERATING | 12.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAL | 1.3468 | 0.8204 | 1.6386 | DECELERATING | 28.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PUSA | 1.4036 | 1.2556 | 1.7324 | DECELERATING | 7.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHPY | 1.3848 | 1.3001 | 1.7395 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORC | 1.4686 | 1.6437 | 1.8242 | DECELERATING | 6.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETHW | 1.4260 | 0.5210 | 1.8136 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSH | 1.3146 | 1.2689 | 1.7354 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMSC | 1.4694 | 0.8364 | 2.1704 | DECELERATING | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BLMN | 1.3776 | 2.1605 | 2.0965 | DECELERATING | 5.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TOST | 1.4862 | 0.6277 | 2.2448 | DECELERATING | 34.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NRGV | 1.4640 | 0.6471 | 2.2706 | DECELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QNST | 1.4359 | 0.7585 | 2.3178 | DECELERATING | 11.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BLDP | 1.3306 | 2.6459 | 2.2382 | DECELERATING | 28.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PROK | 1.2804 | 3.2328 | 2.2557 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GTE | 1.4346 | n/a | 2.5573 | DECELERATING | 10.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SSTK | 1.3412 | 1.0044 | 2.9385 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SRRK | 1.4778 | 0.7400 | 3.0781 | DECELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PVLA | 1.3887 | 2.5845 | 5.5636 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **10 entered**, **112 left**, **2 stayed**.

- entered: ABVX, FSLY, INFQ, LMND, NET, NUAI, QNT, RBRK, RGTI, RLAY
- left: AAOI, AAPL, ACMR, AGNC, AMC, ANNX, ANVS, AOS, APA, APTV, ASX, AXTI, BBAR, BBWI, BETA, BKR, BL, CCCC, CD, CGEM, CHRW, CNK, COP, CRDO, CSCO, CTRI, DFH, DK, DUOT, ECG, EGG, ELMT, ENPH, ETN, EXK, FCEL, FIS, FLEX, FLG, FLNG, FMC, FOSL, FRVO, FUN, G, GGAL, GIS, GLBE, GLW, GRAL, GRDN, GTLB, HAFN, HAL, HBM, HUBS, IMMR, IQMX, IRD, IRDM, IXC, JBL, JPM, KEY, KLAC, KODK, LAES, LIFE, LMT, LQDA, LSCC, MITK, MKSI, MNDY, MTSI, NVO, NVR, OCSL, ORKA, ORLY, PANL, PLAY, PLUG, PRAX, PRCT, PUSA, PZZA, RPD, SAN, SBUX, SCHW, SCTX, SEI, SHOP, SKYD, SMCI, SOFI, SOUN, SVRA, TMC, USAR, VCYT, VRDN, VUZI, VYX, WFC, WMT, WULF, XE, XEL, XENE, YSS
- stayed: ORCL, WOLF

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 2 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
Tier ordering: the tiers rank the MEASUREMENT, not the outcome. Measured over 53 sessions (2026-09-16 -> 2026-11-30, entered at the same session's close and scored against SPY over the identical window) this book's own tiers came out the OTHER way round at T+5 - NEAR MISS +1.73% (60.5% winners) > WATCH -1.70% > ALERT -1.40% (803 / 192 / 132 name-events) - so ALERT is the SMALLEST and noisiest tier, not the best one. The trend column earns its place beside the level: ACCELERATING was better at T+5 (+0.82% vs +0.57%) and DECELERATING better at T+1 (+0.67% vs -0.04%).
- scored by `tools/focus_rvol_score.py` in 501.2s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1127 of 1409 candidates
- unpriced names: 282 of 1409 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 138 published rows - measured_from_nasdaq 98, not_subtracted 40; 40 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **282 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
