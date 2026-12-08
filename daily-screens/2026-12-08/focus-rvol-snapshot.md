---
date: 2026-12-08
contract: focus-rvol-alert-v2
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-08
focus_dir_date: 2026-12-07
screen_data_date: 2026-12-04
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1571
wider_universe_source: focus+master+17
wider_universe_size: 1559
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
upstream: /workspace/daily-screens/2026-12-07/focus.md
names_unpriced: 388
published_rows: 82
selectivity: broad_tape
universe_median_rvol: 0.6022
universe_p90_rvol: 1.5947
universe_share_ge_1_5_pct: 11.83
universe_crossings: 81
---

# Focus RVOL snapshot - 2026-12-08 09:45 ET (cron #07)

## TL;DR
- **1183 of 1571** names scored (12 focus + 1559 wider union); **82 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 82 published** (56 Liquid); **46 near misses**; **14 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **11.83% of the 1183 scored names cleared the 1.5x bar** (median 0.6022x, p90 1.5947x) and there were **81 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: MGNX (ACCELERATING), CYTK (ACCELERATING), CHTR (ACCELERATING), CMCSA (ACCELERATING), SAIL (ACCELERATING), T (ACCELERATING), AKAM (ACCELERATING), LYFT (DECELERATING), UWMC (DECELERATING), DDS (DECELERATING), COGT (DECELERATING), VERX (DECELERATING), IMUX (DECELERATING), LB (DECELERATING).** **7 are still building and 7 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **22 building vs 18 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1559 names from focus+master+17
- scored: 1183; unscored: 388; published rows: 82
- **the scored universe's distribution** (the context for every count below): median 0.6022x, p75 0.9605x, p90 1.5947x, p99 5.0459x; 15.72% at or above 1.275x, **11.83% at or above 1.5x**, 5.83% at or above 2x, 2.54% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AKAM | 111.54 | 0.124 | 1.6182 | 1.5532 | 0.0695 | ACCELERATING | 1.4281 | recomputed_same_feed | 1.4287 | 0.04 | RVOL Required | ALERT | 117568 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ETON | 59.87 | 0.107 | 1.2148 | 1.6346 | 0.0729 | DECELERATING | 4.6735 | recomputed_same_feed | 5.9211 | 26.70 | Liquid | WATCH | 5871 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| S | 33.30 | 0.102 | 1.0733 | 0.9451 | 0.0528 | ACCELERATING | 2.3551 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 105442 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BAH | 108.67 | 0.0419 | 0.8541 | 0.8535 | 0.0227 | STABLE | 2.2300 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 3793 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PD | 17.27 | 0.0389 | 0.7780 | 0.3316 | 0.0072 | ACCELERATING | 1.3809 | recomputed_same_feed | 1.3755 | 4.85 | Liquid | WATCH | 0 | not_subtracted | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALVO | 3.32 | 0.118 | 0.7338 | 0.6142 | 0.0588 | ACCELERATING | 1.3790 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 4831 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PBLS | 35.92 | 0.0172 | 0.5874 | 0.1963 | 0.0036 | ACCELERATING | 6.2155 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 807 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBLX | 66.40 | 0.0592 | 0.5795 | 0.3874 | 0.0242 | ACCELERATING | 5.7287 | recomputed_same_feed | 6.1948 | 13.28 | Liquid | WATCH | 38254 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DOCU | 89.75 | 0.0537 | 0.5747 | 0.8042 | 0.0397 | DECELERATING | 1.6881 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 16293 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AMC | 3.24 | 0.0442 | 0.3524 | 0.2573 | 0.0220 | ACCELERATING | 1.1050 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 120958 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DFTX | 34.00 | 0.0184 | 0.2980 | 0.4204 | 0.0123 | DECELERATING | 0.7246 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 411 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IMUX | 1.29 | 9.46 | 84.5685 | 114.9613 | 7.5840 | DECELERATING | 0.5208 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 7743994 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LIME | 16.30 | 3.89 | 75.7774 | 107.5338 | 3.0185 | DECELERATING | 3.4896 | recomputed_same_feed | 4.9528 | 41.93 | RVOL Required | WATCH | 439949 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LB | 80.04 | 1.38 | 48.6234 | 91.6043 | 1.2804 | DECELERATING | 0.8401 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 654454 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| COGT | 25.16 | 1.4 | 16.4646 | 18.9646 | 0.9182 | DECELERATING | 0.1530 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1523168 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ASO | 57.17 | 0.554 | 15.1976 | 20.5254 | 0.3970 | DECELERATING | 1.8909 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 377411 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RPAY | 3.65 | 0.631 | 14.5699 | 8.4945 | 0.2578 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 1175 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SDA | 0.27 | 2 | 13.3950 | 18.2337 | 1.9660 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 44691 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CYTK | 54.74 | 0.423 | 9.7239 | 7.1954 | 0.2032 | ACCELERATING | 0.6523 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 24876 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SAIL | 25.91 | 0.563 | 8.7291 | 8.4265 | 0.3246 | ACCELERATING | 1.0532 | recomputed_same_feed | 1.1727 | 11.35 | RVOL Required | ALERT | 766118 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PRZO | 0.25 | 2.51 | 8.6512 | 3.3048 | 0.7964 | ACCELERATING | 2.1641 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 105345 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BKV | 11.83 | 0.665 | 7.6416 | 8.2320 | 0.3491 | DECELERATING | 15.5920 | recomputed_same_feed | 17.1547 | 138.76 | RVOL Required | WATCH | 405703 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHTR | 174.68 | 0.185 | 5.2231 | 4.6085 | 0.0818 | ACCELERATING | 1.3373 | recomputed_same_feed | 1.4023 | 4.86 | RVOL Required | ALERT | 18002 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AGCO | 99.30 | 0.0675 | 5.0459 | 5.4101 | 0.0536 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 5139 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CMCSA | 26.94 | 0.25 | 4.7138 | 4.1577 | 0.1262 | ACCELERATING | 1.1124 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 944498 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XTND | 2.33 | 0.387 | 4.6493 | 6.0085 | 0.2147 | DECELERATING | 2.9282 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 117338 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| T | 22.09 | 0.207 | 4.1538 | 4.0079 | 0.1185 | ACCELERATING | 1.2471 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1230699 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MGNX | 1.88 | 0.102 | 4.0627 | 0.5555 | 0.0074 | ACCELERATING | 1.4873 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 496 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BRVE | 27.63 | 0.132 | 3.8611 | 0.5832 | 0.0059 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BHVN | 14.67 | 0.198 | 3.8343 | 3.0665 | 0.1007 | ACCELERATING | 1.6966 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 22913 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UWMC | 1.03 | 0.191 | 3.5139 | 3.7997 | 0.0828 | DECELERATING | 0.9425 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 137589 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRL | 337.25 | 0.199 | 3.5092 | 6.3993 | 0.1451 | DECELERATING | 2.0527 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 24772 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DDS | 501.19 | 0.11 | 3.4396 | 4.0314 | 0.0717 | DECELERATING | 0.5454 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QDEL | 9.43 | 0.0969 | 3.2551 | 0.8564 | 0.0162 | ACCELERATING | 2.0153 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 500 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VERX | 18.30 | 0.104 | 3.2532 | 7.4046 | 0.0955 | DECELERATING | 0.9156 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8156 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LYFT | 16.02 | 0.13 | 3.2294 | 3.3826 | 0.0789 | DECELERATING | 1.0266 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 366128 | measured_from_nasdaq | 2026-12-08 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1571
- focus roster size: 12
- wider universe size: 1559
- scored: 1183; unpriced: 388; published rows: 82
- Required count: 26 (of 82 published)
- Liquid count: 56
- NEAR MISS count: 46 (22 building, 18 fading)
- alert count: 14 (7 building, 7 fading)
- crossings: 14 published; **81 across all 1183 scored names**
- universe distribution: median 0.6022x, p90 1.5947x; 11.83% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **MGNX** - 4.0627x now vs 1.4873x on the prior session (recomputed_same_feed), close 1.88 - RVOL building 0.5555x -> 4.0627x, accumulation
- **CYTK** - 9.7239x now vs 0.6523x on the prior session (recomputed_same_feed), close 54.74 - RVOL building 7.1954x -> 9.7239x, accumulation
- **CHTR** - 5.2231x now vs 1.3373x on the prior session (recomputed_same_feed), close 174.68 - RVOL building 4.6085x -> 5.2231x, accumulation
- **CMCSA** - 4.7138x now vs 1.1124x on the prior session (recomputed_same_feed), close 26.94 - RVOL building 4.1577x -> 4.7138x, accumulation
- **SAIL** - 8.7291x now vs 1.0532x on the prior session (recomputed_same_feed), close 25.91 - RVOL building 8.4265x -> 8.7291x, accumulation
- **T** - 4.1538x now vs 1.2471x on the prior session (recomputed_same_feed), close 22.09 - RVOL building 4.0079x -> 4.1538x, accumulation
- **AKAM** - 1.6182x now vs 1.4281x on the prior session (recomputed_same_feed), close 111.54 - RVOL building 1.5532x -> 1.6182x, accumulation
- **LYFT** - 3.2294x now vs 1.0266x on the prior session (recomputed_same_feed), close 16.02 - RVOL fading 3.3826x -> 3.2294x, distribution
- **UWMC** - 3.5139x now vs 0.9425x on the prior session (recomputed_same_feed), close 1.03 - RVOL fading 3.7997x -> 3.5139x, distribution
- **DDS** - 3.4396x now vs 0.5454x on the prior session (recomputed_same_feed), close 501.19 - RVOL fading 4.0314x -> 3.4396x, distribution
- **COGT** - 16.4646x now vs 0.1530x on the prior session (recomputed_same_feed), close 25.16 - RVOL fading 18.9646x -> 16.4646x, distribution
- **VERX** - 3.2532x now vs 0.9156x on the prior session (recomputed_same_feed), close 18.30 - RVOL fading 7.4046x -> 3.2532x, distribution
- **IMUX** - 84.5685x now vs 0.5208x on the prior session (recomputed_same_feed), close 1.29 - RVOL fading 114.9613x -> 84.5685x, distribution
- **LB** - 48.6234x now vs 0.8401x on the prior session (recomputed_same_feed), close 80.04 - RVOL fading 91.6043x -> 48.6234x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 22 building against 18 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| FG | 1.4496 | 0.4711 | 0.1679 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QNBC | 1.3356 | 1.6514 | 0.0689 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WHR | 1.4096 | 1.2334 | 0.4801 | ACCELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAMI | 1.4474 | 1.6193 | 0.7068 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BLLN | 1.4890 | n/a | 0.7599 | ACCELERATING | 6.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMWB | 1.3552 | 0.7658 | 0.7413 | ACCELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLYW | 1.3210 | 1.8429 | 0.7248 | ACCELERATING | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LEVI | 1.3052 | 0.9702 | 0.7323 | ACCELERATING | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALOY | 1.3204 | 1.1324 | 0.7749 | ACCELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHKP | 1.2807 | 2.0099 | 0.7365 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UROY | 1.4129 | 1.1357 | 0.8850 | ACCELERATING | 4.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STNE | 1.3369 | 0.3660 | 0.8332 | ACCELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NNOX | 1.3668 | 0.2686 | 0.8888 | ACCELERATING | 25.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAKE | 1.4115 | 1.0087 | 0.9823 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSIQ | 1.3682 | 1.0142 | 0.9912 | ACCELERATING | 14.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BHF | 1.3368 | 24.9754 | 1.0586 | ACCELERATING | 3.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VZ | 1.2981 | 1.5262 | 1.0907 | ACCELERATING | 5.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MMYT | 1.3375 | 0.3328 | 1.1345 | ACCELERATING | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HBAN | 1.3958 | 0.6899 | 1.2154 | ACCELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MAT | 1.3128 | 0.4191 | 1.2094 | ACCELERATING | 10.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGNX | 1.4140 | 0.7122 | 1.3391 | ACCELERATING | 2.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FSK | 1.4722 | 1.2447 | 1.3993 | ACCELERATING | 2.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APP | 1.2845 | 1.3736 | 1.2491 | STABLE | 13.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HE | 1.3487 | 0.6296 | 1.3310 | STABLE | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HOG | 1.3387 | 1.4775 | 1.3310 | STABLE | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETHB | 1.4628 | 1.1047 | 1.4630 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LCID | 1.4024 | 1.3001 | 1.4117 | STABLE | 23.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AD | 1.2936 | n/a | 1.3400 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INSW | 1.3844 | 1.6880 | 1.4410 | DECELERATING | 17.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UBER | 1.3386 | 0.8599 | 1.4088 | DECELERATING | 14.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRTO | 1.4953 | 0.5748 | 1.5680 | DECELERATING | 0.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZBIO | 1.3588 | 0.3580 | 1.4615 | DECELERATING | 25.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XE | 1.3439 | 1.3451 | 1.4726 | DECELERATING | 19.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RH | 1.3474 | 1.2182 | 1.5160 | DECELERATING | 15.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USDE | 1.2780 | 0.8313 | 1.5143 | DECELERATING | 35.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RUN | 1.3085 | 1.3000 | 1.5493 | DECELERATING | 22.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BWLP | 1.3448 | 0.6469 | 1.6339 | DECELERATING | 19.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BLDR | 1.3521 | 0.5779 | 1.6516 | DECELERATING | 3.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTAP | 1.2782 | 0.6597 | 1.6626 | DECELERATING | 24.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IP | 1.3766 | 4.2843 | 1.8950 | DECELERATING | 6.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SDGR | 1.4480 | 1.7969 | 2.0031 | DECELERATING | 20.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZIP | 1.3139 | 0.7308 | 1.8770 | DECELERATING | 32.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALMS | 1.3932 | 0.9812 | 1.9878 | DECELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CYH | 1.3533 | 0.5628 | 2.2135 | DECELERATING | 1.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRDA | 1.3883 | 1.1758 | 2.2745 | DECELERATING | 42.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STEM | 1.3302 | 0.3491 | 3.3912 | DECELERATING | 40.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **7 entered**, **116 left**, **4 stayed**.

- entered: ALVO, AMC, BAH, DFTX, DOCU, PBLS, S
- left: AAPL, AI, AMDY, AMPL, AMSC, APP, ARQQ, ARQT, ARXS, AUGO, AVAV, AXTI, BFLY, BIIB, BKV, BLLN, BMNR, BOT, BSOL, BTC, BTU, BXMT, CAN, CARS, CCCC, CDNS, CGNX, CHRN, CHRW, CHTR, CLVT, CONY, CRCL, CSCO, CVLT, DDD, ELAN, EME, EROC, ETHB, EVER, FAC, FRO, FRPT, FTAI, GMAB, GSM, HNGE, HNRG, IAM, IONQ, IOT, IXN, KHC, KMI, KO, LAES, LIME, LIT, LKFT, LRCX, LSCC, MGNI, MOD, MWH, NAKA, NETG, NRR, NTHI, NTSK, NXDR, NXG, OBIO, OCGN, OCS, OCUL, ODD, OKLO, OPRT, OPTX, ORCL, OSPN, OWL, PSQL, PWR, QBTS, QLYS, QNT, QTUP, RARE, RBRK, RDW, REMX, REXC, RGLD, RGTI, RXT, SAIL, SATL, SFIX, SILC, SNDK, TETH, TSL, TTD, TTEQ, UMAC, VELO, VIAV, VMET, VRSK, WULF, XEL, XMAX, YSS, ZS
- stayed: AKAM, ETON, PD, RBLX

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 4 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- **Tier ordering:** the tiers rank the MEASUREMENT, not the outcome. Measured over 53 sessions (2026-09-16 -> 2026-11-30), entered at the same session's close and scored against SPY over the identical window, this book's own tiers ranked the OTHER way round at T+5: **NEAR MISS +1.73% (60.5% winners) > WATCH -1.70% > ALERT -1.40%** (803 / 192 / 132 name-events). ALERT is the smallest and noisiest tier, not the best one - read a name's level together with its **rvol_trend** (ACCELERATING was better at T+5: +0.82% vs +0.57%; DECELERATING better at T+1: +0.67% vs -0.04%).
- scored by `tools/focus_rvol_score.py` in 257.7s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1183 of 1571 candidates
- unpriced names: 388 of 1571 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 82 published rows - measured_from_nasdaq 74, not_subtracted 8; 8 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **388 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
