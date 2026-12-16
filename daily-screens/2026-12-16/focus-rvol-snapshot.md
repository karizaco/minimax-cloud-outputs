---
date: 2026-12-16
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-16
focus_dir_date: 2026-12-15
screen_data_date: 2026-12-14
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1239
wider_universe_source: focus+master+17(2026-12-15)
wider_universe_size: 1227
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
upstream: /workspace/daily-screens/2026-12-15/focus.md
names_unpriced: 234
published_rows: 114
selectivity: broad_tape
universe_median_rvol: 0.9516
universe_p90_rvol: 2.14
universe_share_ge_1_5_pct: 21.49
universe_crossings: 141
---

# Focus RVOL snapshot - 2026-12-16 09:45 ET (cron #07)

## TL;DR
- **1005 of 1239** names scored (12 focus + 1227 wider union); **114 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 29 of 114 published** (85 Liquid); **78 near misses**; **18 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **21.49% of the 1005 scored names cleared the 1.5x bar** (median 0.9516x, p90 2.14x) and there were **141 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: ELMT (ACCELERATING), FOSL (ACCELERATING), IMMR (ACCELERATING), IXC (ACCELERATING), BL (ACCELERATING), ORKA (ACCELERATING), LAES (DECELERATING), FLG (DECELERATING), ANNX (DECELERATING), FRVO (DECELERATING), GGAL (DECELERATING), NVR (DECELERATING), IQMX (DECELERATING), FLEX (DECELERATING), EXK (DECELERATING), GRAL (DECELERATING), PRAX (DECELERATING), XENE (DECELERATING).** **6 are still building and 12 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **23 building vs 45 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1227 names from focus+master+17
- scored: 1005; unscored: 234; published rows: 114
- **the scored universe's distribution** (the context for every count below): median 0.9516x, p75 1.3908x, p90 2.14x, p99 7.0562x; 29.25% at or above 1.275x, **21.49% at or above 1.5x**, 11.84% at or above 2x, 4.58% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CTRI | 22.19 | 0.174 | 11.4732 | 10.2708 | 0.1048 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 307655 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ORKA | 110.66 | 0.566 | 6.0508 | 5.6604 | 0.3029 | ACCELERATING | 0.6445 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 185242 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IQMX | 12.30 | 0.351 | 2.5994 | 4.0268 | 0.3193 | DECELERATING | 0.8478 | recomputed_same_feed | 1.0288 | 21.34 | RVOL Required | ALERT | 278687 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 3.07 | 0.446 | 1.6976 | 1.7568 | 0.3510 | DECELERATING | 0.9867 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 12451209 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KODK | 8.99 | 0.163 | 1.2189 | 1.2344 | 0.1218 | STABLE | 7.8303 | recomputed_same_feed | 9.3152 | 23.42 | Liquid | WATCH | 60357 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RPD | 18.96 | 0.0795 | 1.2069 | 0.9090 | 0.0345 | ACCELERATING | 0.8473 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 4686 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IRD | 6.24 | 0.0439 | 1.1994 | 1.3717 | 0.0208 | DECELERATING | 0.6720 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 10800 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LQDA | 67.46 | 0.0349 | 1.1298 | 0.8088 | 0.0120 | ACCELERATING | 1.9608 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 1079 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XE | 8.86 | 0.0861 | 1.1046 | 1.0547 | 0.0488 | STABLE | 0.9626 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 131759 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VCYT | 33.08 | 0.025 | 0.7750 | 0.7354 | 0.0119 | STABLE | 0.6642 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 450 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PRCT | 28.89 | 0.0313 | 0.7345 | 1.1211 | 0.0276 | DECELERATING | 1.5727 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 415 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The focus roster is 12 names; **11 were priced and published above**. **DMRA** had no usable regular-session bars in the fetched window (`no_session_bars`), so it is UNPRICED - it is excluded from every count and never shown as a zero.

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XENE | 53.24 | 2.03 | 111.0761 | 255.2980 | 1.5338 | DECELERATING | 0.6363 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1112025 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PRAX | 360.60 | 1.31 | 37.0738 | 65.9523 | 0.8690 | DECELERATING | 1.3332 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 90121 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBL | 269.53 | 0.773 | 30.5470 | 40.4167 | 0.5410 | DECELERATING | 1.8528 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 525269 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANNX | 1.39 | 1.23 | 26.4010 | 27.2974 | 0.6502 | DECELERATING | 0.3848 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2249218 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EXK | 7.63 | 1.52 | 23.2744 | 25.2584 | 0.8171 | DECELERATING | 0.5758 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3023505 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRAL | 93.50 | 0.393 | 13.6583 | 20.1336 | 0.2856 | DECELERATING | 0.3581 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 73758 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ELMT | 19.51 | 0.291 | 7.7316 | 2.8989 | 0.0677 | ACCELERATING | 0.8338 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8484 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FRVO | 16.07 | 0.376 | 7.5195 | 8.5019 | 0.2262 | DECELERATING | 1.2521 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 651621 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GGAL | 30.52 | 0.29 | 7.2078 | 8.2136 | 0.1773 | DECELERATING | 1.3530 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 51872 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BL | 24.28 | 0.216 | 7.0562 | 5.4397 | 0.1166 | ACCELERATING | 1.4857 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6716 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BBAR | 9.60 | 0.388 | 6.4782 | 11.4493 | 0.3372 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 15515 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CNK | 36.43 | 0.128 | 6.0247 | 2.9396 | 0.0394 | ACCELERATING | 2.9308 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 2294 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IMMR | 7.77 | 0.485 | 5.8672 | 3.6657 | 0.0993 | ACCELERATING | 0.7875 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3774 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DFH | 6.95 | 0.228 | 5.8483 | 8.5743 | 0.2037 | DECELERATING | 2.0027 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 4513 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IRDM | 48.67 | 0.221 | 5.7887 | 4.5937 | 0.1117 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 26510 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TMC | 1.93 | 0.52 | 5.7039 | 6.1928 | 0.3737 | DECELERATING | 1.9754 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 854768 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AOS | 59.63 | 0.135 | 5.3626 | 3.4711 | 0.0451 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 105 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FOSL | 8.61 | 0.241 | 5.3331 | 2.0263 | 0.0662 | ACCELERATING | 0.3422 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 265 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EGG | 12.69 | 0.557 | 5.2521 | 2.0430 | 0.1067 | ACCELERATING | 2.0046 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 4276 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IXC | 51.35 | 0.457 | 4.9579 | 3.2728 | 0.1715 | ACCELERATING | 1.3053 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLG | 9.41 | 0.132 | 4.5357 | 5.2360 | 0.0676 | DECELERATING | 1.1030 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 44613 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WOLF | 20.99 | 0.265 | 4.5108 | 4.8362 | 0.1919 | DECELERATING | 2.0116 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 163796 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LIFE | 39.38 | 0.14 | 4.4380 | 8.0528 | 0.0969 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 49365 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLEX | 80.03 | 0.19 | 4.3534 | 6.0055 | 0.1333 | DECELERATING | 0.7512 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 60638 | measured_from_nasdaq | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NVR | 4915.61 | 0.101 | 4.0431 | 5.1230 | 0.0539 | DECELERATING | 0.9151 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-16 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1239
- focus roster size: 12
- wider universe size: 1227
- scored: 1005; unpriced: 234; published rows: 114
- Required count: 29 (of 114 published)
- Liquid count: 85
- NEAR MISS count: 78 (23 building, 45 fading)
- alert count: 18 (6 building, 12 fading)
- crossings: 18 published; **141 across all 1005 scored names**
- universe distribution: median 0.9516x, p90 2.14x; 21.49% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **ELMT** - 7.7316x now vs 0.8338x on the prior session (recomputed_same_feed), close 19.51 - RVOL building 2.8989x -> 7.7316x, accumulation
- **FOSL** - 5.3331x now vs 0.3422x on the prior session (recomputed_same_feed), close 8.61 - RVOL building 2.0263x -> 5.3331x, accumulation
- **IMMR** - 5.8672x now vs 0.7875x on the prior session (recomputed_same_feed), close 7.77 - RVOL building 3.6657x -> 5.8672x, accumulation
- **IXC** - 4.9579x now vs 1.3053x on the prior session (recomputed_same_feed), close 51.35 - RVOL building 3.2728x -> 4.9579x, accumulation
- **BL** - 7.0562x now vs 1.4857x on the prior session (recomputed_same_feed), close 24.28 - RVOL building 5.4397x -> 7.0562x, accumulation
- **ORKA** - 6.0508x now vs 0.6445x on the prior session (recomputed_same_feed), close 110.66 - RVOL building 5.6604x -> 6.0508x, accumulation
- **LAES** - 1.6976x now vs 0.9867x on the prior session (recomputed_same_feed), close 3.07 - RVOL fading 1.7568x -> 1.6976x, distribution
- **FLG** - 4.5357x now vs 1.1030x on the prior session (recomputed_same_feed), close 9.41 - RVOL fading 5.2360x -> 4.5357x, distribution
- **ANNX** - 26.4010x now vs 0.3848x on the prior session (recomputed_same_feed), close 1.39 - RVOL fading 27.2974x -> 26.4010x, distribution
- **FRVO** - 7.5195x now vs 1.2521x on the prior session (recomputed_same_feed), close 16.07 - RVOL fading 8.5019x -> 7.5195x, distribution
- **GGAL** - 7.2078x now vs 1.3530x on the prior session (recomputed_same_feed), close 30.52 - RVOL fading 8.2136x -> 7.2078x, distribution
- **NVR** - 4.0431x now vs 0.9151x on the prior session (recomputed_same_feed), close 4915.61 - RVOL fading 5.1230x -> 4.0431x, distribution
- **IQMX** - 2.5994x now vs 0.8478x on the prior session (recomputed_same_feed), close 12.30 - RVOL fading 4.0268x -> 2.5994x, distribution
- **FLEX** - 4.3534x now vs 0.7512x on the prior session (recomputed_same_feed), close 80.03 - RVOL fading 6.0055x -> 4.3534x, distribution
- **EXK** - 23.2744x now vs 0.5758x on the prior session (recomputed_same_feed), close 7.63 - RVOL fading 25.2584x -> 23.2744x, distribution
- **GRAL** - 13.6583x now vs 0.3581x on the prior session (recomputed_same_feed), close 93.50 - RVOL fading 20.1336x -> 13.6583x, distribution
- **PRAX** - 37.0738x now vs 1.3332x on the prior session (recomputed_same_feed), close 360.60 - RVOL fading 65.9523x -> 37.0738x, distribution
- **XENE** - 111.0761x now vs 0.6363x on the prior session (recomputed_same_feed), close 53.24 - RVOL fading 255.2980x -> 111.0761x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 23 building against 45 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| DUOT | 1.4803 | 0.8725 | 0.3976 | ACCELERATING | 4.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HBM | 1.4795 | 0.4108 | 0.6230 | ACCELERATING | 4.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BBWI | 1.4041 | 0.4918 | 0.6097 | ACCELERATING | 4.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| YSS | 1.3452 | 0.7951 | 0.7738 | ACCELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLBE | 1.4803 | 0.7991 | 1.0251 | ACCELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HAL | 1.4221 | 0.8251 | 0.9841 | ACCELERATING | 5.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSCC | 1.3398 | 1.0596 | 0.9160 | ACCELERATING | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SKYD | 1.4787 | 1.8771 | 1.0888 | ACCELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLNG | 1.3908 | 3.8009 | 1.0869 | ACCELERATING | 3.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VUZI | 1.3816 | 0.1904 | 1.0957 | ACCELERATING | 5.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MKSI | 1.3392 | 1.1724 | 1.0850 | ACCELERATING | 15.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SOUN | 1.3626 | 1.0253 | 1.1118 | ACCELERATING | 13.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMC | 1.4373 | 1.3939 | 1.2426 | ACCELERATING | 11.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FUN | 1.4771 | 0.6227 | 1.3365 | ACCELERATING | 6.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APTV | 1.3089 | 0.4581 | 1.1725 | ACCELERATING | 5.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COP | 1.2880 | 1.2622 | 1.1594 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORLY | 1.2785 | 0.7628 | 1.1645 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BETA | 1.2942 | 0.3680 | 1.2061 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BKR | 1.3723 | 1.1456 | 1.2922 | ACCELERATING | 3.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAPL | 1.4829 | 0.9912 | 1.4073 | ACCELERATING | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MTSI | 1.3914 | 0.6948 | 1.3180 | ACCELERATING | 14.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLUG | 1.3927 | 1.3964 | 1.3206 | ACCELERATING | 14.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRDO | 1.3063 | 0.7098 | 1.2520 | ACCELERATING | 25.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FMC | 1.3676 | 1.0618 | 1.3247 | STABLE | 0.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WMT | 1.2914 | 0.8670 | 1.2618 | STABLE | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APA | 1.3503 | 0.6699 | 1.3289 | STABLE | 9.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PZZA | 1.3728 | 0.6592 | 1.3684 | STABLE | 8.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JPM | 1.4174 | 2.1617 | 1.4212 | STABLE | 9.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PANL | 1.4397 | 1.4788 | 1.4503 | STABLE | 14.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVO | 1.3880 | 0.6081 | 1.4033 | STABLE | 26.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENPH | 1.3324 | 1.0835 | 1.3498 | STABLE | 19.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SBUX | 1.3216 | 1.1042 | 1.3442 | STABLE | 3.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CD | 1.3611 | n/a | 1.4077 | STABLE | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SOFI | 1.2957 | 0.9331 | 1.3468 | DECELERATING | 22.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHRW | 1.3028 | n/a | 1.3568 | DECELERATING | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANVS | 1.3192 | 0.1763 | 1.3925 | DECELERATING | 6.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SCHW | 1.2931 | 0.9767 | 1.3754 | DECELERATING | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETN | 1.4322 | 1.2748 | 1.5252 | DECELERATING | 8.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAOI | 1.3950 | 1.2183 | 1.4917 | DECELERATING | 29.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMCI | 1.4636 | 0.8960 | 1.5847 | DECELERATING | 15.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VYX | 1.3953 | 1.7541 | 1.5190 | DECELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSCO | 1.4108 | 0.7712 | 1.5371 | DECELERATING | 26.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SVRA | 1.4940 | 0.3097 | 1.6236 | DECELERATING | 6.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DK | 1.3691 | 0.9453 | 1.5242 | DECELERATING | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FCEL | 1.2791 | 0.9905 | 1.4346 | DECELERATING | 23.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AXTI | 1.4834 | 0.6568 | 1.6426 | DECELERATING | 19.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORCL | 1.4192 | 4.6919 | 1.5874 | DECELERATING | 24.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRDN | 1.3551 | 2.0929 | 1.5330 | DECELERATING | 6.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LMT | 1.3620 | 0.6984 | 1.5406 | DECELERATING | 8.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GIS | 1.3825 | 1.4597 | 1.5679 | DECELERATING | 12.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SAN | 1.4298 | 1.3265 | 1.6171 | DECELERATING | 20.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLW | 1.4260 | 1.3704 | 1.6239 | DECELERATING | 19.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGNC | 1.3155 | 0.5855 | 1.5151 | DECELERATING | 9.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MITK | 1.3811 | 1.6955 | 1.6177 | DECELERATING | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WFC | 1.3846 | 0.7393 | 1.6263 | DECELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ASX | 1.4187 | 1.1433 | 1.6753 | DECELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KLAC | 1.3950 | 0.8812 | 1.6767 | DECELERATING | 19.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WULF | 1.4407 | 1.6949 | 1.7315 | DECELERATING | 18.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHOP | 1.3377 | 1.3316 | 1.6383 | DECELERATING | 3.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OCSL | 1.3282 | 1.3026 | 1.6322 | DECELERATING | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GTLB | 1.2991 | 0.3894 | 1.6049 | DECELERATING | 38.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HUBS | 1.4812 | 0.6041 | 1.7872 | DECELERATING | 23.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLAY | 1.4050 | 12.1006 | 1.7195 | DECELERATING | 15.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEY | 1.2764 | 2.0328 | 1.6411 | DECELERATING | 0.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAR | 1.3148 | 1.2835 | 1.6894 | DECELERATING | 24.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIS | 1.3032 | 0.5470 | 1.6848 | DECELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACMR | 1.4272 | 0.7446 | 1.8375 | DECELERATING | 22.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HAFN | 1.2804 | 1.2195 | 1.6918 | DECELERATING | 30.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MNDY | 1.4877 | 0.7683 | 1.9250 | DECELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PUSA | 1.3511 | 1.0868 | 1.8015 | DECELERATING | 8.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| G | 1.3985 | 0.8043 | 1.9011 | DECELERATING | 0.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CGEM | 1.4104 | 1.2538 | 1.9493 | DECELERATING | 8.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VRDN | 1.3638 | 1.8585 | 1.9784 | DECELERATING | 34.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ECG | 1.3358 | 1.1736 | 2.0565 | DECELERATING | 11.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XEL | 1.2766 | 1.2934 | 2.0407 | DECELERATING | 28.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SEI | 1.4121 | 0.4578 | 2.1845 | DECELERATING | 17.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SCTX | 1.4503 | n/a | 2.3488 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CCCC | 1.4924 | 1.6182 | 3.3757 | DECELERATING | 4.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **9 entered**, **95 left**, **2 stayed**.

- entered: CTRI, IRD, LAES, LQDA, ORKA, PRCT, RPD, VCYT, XE
- left: ABVX, ADBE, ADNT, AKAM, AMC, ANET, ANRO, ANTY, ARQT, ATER, AUR, BA, BBNX, BEPC, BHP, BMY, BRUN, CAL, CAMT, CBRS, CCOI, CGEM, CHA, CLNE, CRGY, CRSP, CRWV, CSHR, CSX, CVX, CWH, DDOG, DIS, EIX, ELVA, ERAS, ERO, ESRT, FHN, FLO, GEMI, GIS, HQ, HSAI, IMNM, JBLU, JILL, KHC, KLIC, KOD, KURA, KYTX, LI, LSCC, MGA, MICC, NKTR, NTLA, NTST, NVDA, NVTS, NXH, ORCL, OTEX, PATH, PFE, PHAT, PLAY, PLUG, PYXS, RH, RLAY, ROCK, RYAAY, RYTM, RZLV, SEZL, SFIX, SHOP, SLS, SSTK, TEVA, TIGO, TLK, TROX, TTAN, UAA, ULCC, USAR, UTI, VIRT, VSAT, WGO, WRBY, XEL
- stayed: IQMX, KODK

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 2 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 274.9s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1005 of 1239 candidates
- unpriced names: 234 of 1239 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 114 published rows - measured_from_nasdaq 111, not_subtracted 3; 3 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **234 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
