---
date: 2026-12-10
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-10
focus_dir_date: 2026-12-09
screen_data_date: 2026-12-08
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1346
wider_universe_source: focus+master+17
wider_universe_size: 1334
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
upstream: /workspace/daily-screens/2026-12-09/focus.md
names_unpriced: 243
published_rows: 96
selectivity: broad_tape
universe_median_rvol: 0.7349
universe_p90_rvol: 1.742
universe_share_ge_1_5_pct: 12.96
universe_crossings: 86
---

# Focus RVOL snapshot - 2026-12-10 09:45 ET (cron #07)

## TL;DR
- **1103 of 1346** names scored (12 focus + 1334 wider union); **96 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 28 of 96 published** (68 Liquid); **61 near misses**; **17 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **12.96% of the 1103 scored names cleared the 1.5x bar** (median 0.7349x, p90 1.742x) and there were **86 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: FEIM (ACCELERATING), UROY (ACCELERATING), TTI (ACCELERATING), SYM (ACCELERATING), JBS (ACCELERATING), AVTR (ACCELERATING), GKOS (ACCELERATING), CAMT (ACCELERATING), AVGO (ACCELERATING), LSAK (DECELERATING), KODK (DECELERATING), CIEN (DECELERATING), OWL (DECELERATING), PLBY (DECELERATING), RGEN (DECELERATING), SPWH (DECELERATING), SDA (DECELERATING).** **9 are still building and 8 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **41 building vs 16 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1334 names from focus+master+17
- scored: 1103; unscored: 243; published rows: 96
- **the scored universe's distribution** (the context for every count below): median 0.7349x, p75 1.0898x, p90 1.742x, p99 5.8363x; 18.5% at or above 1.275x, **12.96% at or above 1.5x**, 6.98% at or above 2x, 3.35% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UNFI | 56.16 | 0.0633 | 1.7662 | 1.0364 | 0.0228 | ACCELERATING | 3.3491 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 643 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LUMN | 4.57 | 0.0781 | 1.7502 | 1.4424 | 0.0346 | ACCELERATING | 1.9104 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 29132 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNST | 22.42 | 0.056 | 1.5549 | 0.9399 | 0.0175 | ACCELERATING | 1.9430 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1525 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RPD | 17.00 | 0.102 | 1.3138 | 1.2981 | 0.0585 | STABLE | 1.0991 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 15530 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OC | 134.58 | 0.0289 | 1.1982 | 0.8710 | 0.0102 | ACCELERATING | 2.6957 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 257 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EXTR | 28.77 | 0.0336 | 1.0844 | 0.7170 | 0.0131 | ACCELERATING | 1.4115 | recomputed_same_feed | 1.4911 | 5.65 | Liquid | WATCH | 259 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| APP | 446.77 | 0.0616 | 1.0526 | 0.8291 | 0.0291 | ACCELERATING | 1.9398 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 51198 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FTNT | 178.54 | 0.0548 | 0.6329 | 0.6347 | 0.0337 | STABLE | 0.8621 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 62147 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FSLY | 19.59 | 0.0342 | 0.6242 | 0.8146 | 0.0228 | DECELERATING | 2.4005 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 35309 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHTR | 180.79 | 0.0195 | 0.4259 | 0.6068 | 0.0137 | DECELERATING | 1.5488 | recomputed_same_feed | 1.5874 | 2.49 | Liquid | WATCH | 4293 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SAIL | 24.10 | 0.0324 | 0.2605 | 0.1492 | 0.0127 | ACCELERATING | 6.5812 | recomputed_same_feed | 7.6152 | 15.82 | Liquid | WATCH | 33052 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VRA | 6.07 | 1.41 | 29.2147 | 40.7223 | 1.1732 | DECELERATING | 1.5192 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 225227 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SDA | 0.28 | 7.27 | 28.1559 | 31.7218 | 7.1584 | DECELERATING | 0.0729 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6742824 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FEIM | 78.42 | 0.88 | 21.6129 | 17.8518 | 0.4982 | ACCELERATING | 0.5487 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 33612 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BIOA | 6.39 | 0.548 | 16.8227 | 12.5234 | 0.2542 | ACCELERATING | 1.6075 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 38606 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PLBY | 0.97 | 1.37 | 14.1054 | 16.6091 | 0.8526 | DECELERATING | 0.5838 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 842129 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ADBE | 203.92 | 0.751 | 9.8106 | 13.0442 | 0.5477 | DECELERATING | 1.8893 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 833674 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SYM | 33.11 | 0.562 | 9.4096 | 7.1148 | 0.2720 | ACCELERATING | 0.6528 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 108240 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CIEN | 249.62 | 0.427 | 6.7102 | 8.3558 | 0.3069 | DECELERATING | 0.7402 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 525182 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JILL | 12.28 | 0.334 | 6.5542 | 9.1771 | 0.2723 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 7192 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TTI | 5.74 | 0.121 | 6.2118 | 3.5149 | 0.0406 | ACCELERATING | 0.4448 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1641 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UROY | 1.96 | 0.269 | 6.0514 | 2.7910 | 0.0685 | ACCELERATING | 1.0413 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 35209 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SPWH | 1.44 | 0.625 | 5.8363 | 9.2154 | 0.6130 | DECELERATING | 0.3493 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 10965 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GKOS | 264.27 | 0.156 | 4.8474 | 3.6286 | 0.0587 | ACCELERATING | 0.9035 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 4407 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LSAK | 3.53 | 0.235 | 4.6777 | 5.6113 | 0.1577 | DECELERATING | 0.6512 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3090 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RGEN | 174.35 | 0.242 | 4.6576 | 7.9816 | 0.2311 | DECELERATING | 0.6487 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 72152 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVTR | 13.99 | 0.157 | 4.6202 | 2.6916 | 0.0369 | ACCELERATING | 1.1215 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 19291 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UEC | 5.15 | 0.288 | 4.3515 | 3.9828 | 0.1390 | ACCELERATING | 2.4566 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 349139 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OWL | 8.97 | 0.184 | 4.2533 | 5.9620 | 0.1253 | DECELERATING | 0.4268 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 269406 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BLLN | 94.57 | 0.211 | 4.2476 | 3.8891 | 0.0875 | ACCELERATING | 1.6007 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 9274 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CAMT | 87.01 | 0.342 | 4.2303 | 3.5307 | 0.1883 | ACCELERATING | 0.8994 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 31635 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PL | 12.39 | 0.295 | 4.2236 | 3.5082 | 0.1621 | ACCELERATING | 1.7691 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 428125 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AMBP | 4.32 | 0.178 | 4.0977 | 4.3661 | 0.0986 | DECELERATING | 1.5934 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 6121 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KODK | 8.28 | 0.125 | 3.9568 | 5.3371 | 0.1044 | DECELERATING | 1.4472 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8237 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVGO | 339.89 | 0.403 | 3.8969 | 3.4552 | 0.2523 | ACCELERATING | 0.9924 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2350613 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBS | 12.47 | 0.102 | 3.8833 | 1.8272 | 0.0218 | ACCELERATING | 0.3332 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 69787 | measured_from_nasdaq | 2026-12-10 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1346
- focus roster size: 12
- wider universe size: 1334
- scored: 1103; unpriced: 243; published rows: 96
- Required count: 28 (of 96 published)
- Liquid count: 68
- NEAR MISS count: 61 (41 building, 16 fading)
- alert count: 17 (9 building, 8 fading)
- crossings: 17 published; **86 across all 1103 scored names**
- universe distribution: median 0.7349x, p90 1.742x; 12.96% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **FEIM** - 21.6129x now vs 0.5487x on the prior session (recomputed_same_feed), close 78.42 - RVOL building 17.8518x -> 21.6129x, accumulation
- **UROY** - 6.0514x now vs 1.0413x on the prior session (recomputed_same_feed), close 1.96 - RVOL building 2.7910x -> 6.0514x, accumulation
- **TTI** - 6.2118x now vs 0.4448x on the prior session (recomputed_same_feed), close 5.74 - RVOL building 3.5149x -> 6.2118x, accumulation
- **SYM** - 9.4096x now vs 0.6528x on the prior session (recomputed_same_feed), close 33.11 - RVOL building 7.1148x -> 9.4096x, accumulation
- **JBS** - 3.8833x now vs 0.3332x on the prior session (recomputed_same_feed), close 12.47 - RVOL building 1.8272x -> 3.8833x, accumulation
- **AVTR** - 4.6202x now vs 1.1215x on the prior session (recomputed_same_feed), close 13.99 - RVOL building 2.6916x -> 4.6202x, accumulation
- **GKOS** - 4.8474x now vs 0.9035x on the prior session (recomputed_same_feed), close 264.27 - RVOL building 3.6286x -> 4.8474x, accumulation
- **CAMT** - 4.2303x now vs 0.8994x on the prior session (recomputed_same_feed), close 87.01 - RVOL building 3.5307x -> 4.2303x, accumulation
- **AVGO** - 3.8969x now vs 0.9924x on the prior session (recomputed_same_feed), close 339.89 - RVOL building 3.4552x -> 3.8969x, accumulation
- **LSAK** - 4.6777x now vs 0.6512x on the prior session (recomputed_same_feed), close 3.53 - RVOL fading 5.6113x -> 4.6777x, distribution
- **KODK** - 3.9568x now vs 1.4472x on the prior session (recomputed_same_feed), close 8.28 - RVOL fading 5.3371x -> 3.9568x, distribution
- **CIEN** - 6.7102x now vs 0.7402x on the prior session (recomputed_same_feed), close 249.62 - RVOL fading 8.3558x -> 6.7102x, distribution
- **OWL** - 4.2533x now vs 0.4268x on the prior session (recomputed_same_feed), close 8.97 - RVOL fading 5.9620x -> 4.2533x, distribution
- **PLBY** - 14.1054x now vs 0.5838x on the prior session (recomputed_same_feed), close 0.97 - RVOL fading 16.6091x -> 14.1054x, distribution
- **RGEN** - 4.6576x now vs 0.6487x on the prior session (recomputed_same_feed), close 174.35 - RVOL fading 7.9816x -> 4.6576x, distribution
- **SPWH** - 5.8363x now vs 0.3493x on the prior session (recomputed_same_feed), close 1.44 - RVOL fading 9.2154x -> 5.8363x, distribution
- **SDA** - 28.1559x now vs 0.0729x on the prior session (recomputed_same_feed), close 0.28 - RVOL fading 31.7218x -> 28.1559x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 41 building against 16 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| GSM | 1.4616 | 0.4464 | 0.0135 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BLMN | 1.4348 | 0.4348 | 0.1158 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BATRK | 1.3396 | 1.9093 | 0.0599 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BDN | 1.3463 | 1.1102 | 0.2859 | ACCELERATING | 19.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ROL | 1.2810 | 1.3978 | 0.3248 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INIO | 1.4119 | 0.6073 | 0.5024 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IMAX | 1.4155 | 0.6286 | 0.5790 | ACCELERATING | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPWR | 1.4029 | 6.2081 | 0.5939 | ACCELERATING | 9.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BRBR | 1.3413 | 0.5389 | 0.5675 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KDP | 1.4949 | 1.0971 | 0.7784 | ACCELERATING | 2.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MSTR | 1.3011 | 1.1331 | 0.6390 | ACCELERATING | 16.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INFY | 1.4540 | 0.9222 | 0.8043 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LADR | 1.2871 | 0.7841 | 0.6947 | ACCELERATING | 2.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXH | 1.3630 | 0.3953 | 0.7893 | ACCELERATING | 4.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLAY | 1.4218 | 0.9073 | 0.8771 | ACCELERATING | 8.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KOS | 1.3893 | 0.4299 | 0.8849 | ACCELERATING | 3.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRAL | 1.4782 | 1.0165 | 1.0054 | ACCELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FTAI | 1.3710 | n/a | 0.9583 | ACCELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LCID | 1.2784 | 1.0854 | 0.8759 | ACCELERATING | 10.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMRZ | 1.4252 | 2.0141 | 1.0327 | ACCELERATING | 11.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CTVA | 1.4225 | 0.7413 | 1.0318 | ACCELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IBM | 1.4148 | 1.2116 | 1.0272 | ACCELERATING | 10.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLF | 1.3118 | 1.3492 | 0.9531 | ACCELERATING | 2.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORC | 1.2934 | 0.4763 | 0.9425 | ACCELERATING | 8.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EAT | 1.3400 | n/a | 0.9952 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HBM | 1.4945 | 1.5195 | 1.1547 | ACCELERATING | 4.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORIC | 1.2996 | 0.6956 | 0.9848 | ACCELERATING | 11.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COHR | 1.2869 | 0.7792 | 0.9735 | ACCELERATING | 11.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TOL | 1.3366 | 1.2820 | 1.0265 | ACCELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LYG | 1.4407 | 1.1615 | 1.1358 | ACCELERATING | 15.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXT | 1.3401 | 0.6815 | 1.0710 | ACCELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LTM | 1.4082 | 0.6769 | 1.1509 | ACCELERATING | 12.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PPLT | 1.4150 | 1.2121 | 1.2748 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EQX | 1.2923 | 0.5421 | 1.1539 | ACCELERATING | 13.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMC | 1.3086 | 0.4924 | 1.1804 | ACCELERATING | 9.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| META | 1.3385 | 0.6031 | 1.2407 | ACCELERATING | 23.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMR | 1.3074 | 1.1560 | 1.2119 | ACCELERATING | 20.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CIFR | 1.3831 | 1.2344 | 1.2969 | ACCELERATING | 11.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHWY | 1.2940 | 13.0962 | 1.2198 | ACCELERATING | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BP | 1.3161 | 1.1901 | 1.2499 | ACCELERATING | 23.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPCX | 1.2867 | 1.2104 | 1.2358 | ACCELERATING | 15.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WULF | 1.4449 | 0.6213 | 1.4232 | STABLE | 7.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGLT | 1.4292 | 0.5074 | 1.4076 | STABLE | 16.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RPD | 1.3138 | 1.0991 | 1.2981 | STABLE | 9.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OGC | 1.3532 | 1.5509 | 1.3597 | STABLE | 0.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NKE | 1.2881 | 1.1685 | 1.3496 | DECELERATING | 15.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZSL | 1.4082 | 0.9382 | 1.5061 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KTOS | 1.3302 | 2.7584 | 1.5147 | DECELERATING | 11.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PRGO | 1.4847 | 2.3001 | 1.6748 | DECELERATING | 17.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PR | 1.4135 | 1.5037 | 1.6518 | DECELERATING | 0.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INTA | 1.3136 | 0.4428 | 1.5680 | DECELERATING | 3.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MFG | 1.3411 | 2.0855 | 1.5968 | DECELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVDA | 1.4256 | 1.2086 | 1.6958 | DECELERATING | 17.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZM | 1.4703 | 0.9537 | 1.7819 | DECELERATING | 9.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XTND | 1.2931 | 0.6561 | 1.6092 | DECELERATING | 16.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HOS | 1.4513 | 1.3724 | 1.8431 | DECELERATING | 4.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GDYN | 1.3821 | 1.0880 | 1.7789 | DECELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WRBY | 1.3947 | 0.5470 | 1.8632 | DECELERATING | 11.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DLO | 1.3150 | 2.9378 | 1.9071 | DECELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GNLX | 1.3264 | 14.6544 | 2.0462 | DECELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BITQ | 1.2994 | 0.5486 | 2.1523 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **8 entered**, **92 left**, **3 stayed**.

- entered: APP, FSLY, FTNT, LUMN, OC, QNST, RPD, UNFI
- left: ACB, AGNC, AKAM, ALMR, AMRX, APPS, ARXS, ASST, ATEN, AVAV, BHF, BRKR, BWAY, CAI, CELH, CGNT, CHWY, CIFR, CMBT, CMPS, COIN, CRCL, CRML, CRTO, CVX, CWH, CYH, DBI, DBX, DNTH, DT, ECG, EXFY, FFAI, FROG, GNLX, GT, HUBS, ILMN, IONS, IVA, KVYO, LAES, LEU, LPG, LRMR, LULU, LW, LX, MAMA, MBX, MCHP, MOD, MOMO, MPLX, MTZ, MU, MUU, MWH, NAT, NAVN, NDAQ, NNE, NUAI, ONDS, OOMA, ORCL, PD, PDSB, PHG, PR, RBLX, SENS, SEZL, SKYY, SMCI, SMWB, SN, SNDK, SNPS, TOL, TRDA, UAMY, USAR, VENU, VICI, WCBR, WFC, WGS, WOOF, WU, ZIP
- stayed: CHTR, EXTR, SAIL

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 3 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 231.9s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1103 of 1346 candidates
- unpriced names: 243 of 1346 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 96 published rows - measured_from_nasdaq 89, not_subtracted 7; 7 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **243 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
