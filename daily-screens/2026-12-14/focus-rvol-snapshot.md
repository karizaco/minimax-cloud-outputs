---
date: 2026-12-14
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-14
focus_dir_date: 2026-12-10
screen_data_date: 2026-12-09
lag_sessions: 2
universe_source: focus_plus_wider
universe_size: 1537
wider_universe_source: focus+master+17(2026-12-10)+17(2026-12-11)
wider_universe_size: 1525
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
status: degraded_stale_focus_list
upstream: /workspace/daily-screens/2026-12-10/focus.md
names_unpriced: 325
published_rows: 122
selectivity: broad_tape
universe_median_rvol: 0.9472
universe_p90_rvol: 2.139
universe_share_ge_1_5_pct: 23.18
universe_crossings: 192
---

# Focus RVOL snapshot - 2026-12-14 09:45 ET (cron #07)

## TL;DR
- **1212 of 1537** names scored (12 focus + 1525 wider union); **122 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 122 published** (96 Liquid); **85 near misses**; **21 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **23.18% of the 1212 scored names cleared the 1.5x bar** (median 0.9472x, p90 2.139x) and there were **192 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: PRM (ACCELERATING), BMRN (ACCELERATING), OBE (ACCELERATING), PLX (ACCELERATING), MGA (ACCELERATING), RXST (ACCELERATING), IQMX (ACCELERATING), LNC (ACCELERATING), BVN (ACCELERATING), PSQL (ACCELERATING), USAR (DECELERATING), BDTX (DECELERATING), BA (DECELERATING), TROX (DECELERATING), BMY (DECELERATING), XPRO (DECELERATING), SVV (DECELERATING), ECX (DECELERATING), XLAB (DECELERATING), LEGN (DECELERATING), ORKA (DECELERATING).** **10 are still building and 11 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **38 building vs 36 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster is STALE by 2 trading sessions** - it comes from the 2026-12-10 sweep (screen data_date 2026-12-09); the 2026-12-11 sweep published no focus list upstream, so the roster has not turned over since. Read the roster as the momentum leaders of 12-10, not of today.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- **where the focus list came from**: `daily-screens/2026-12-10/focus.md` (the newest upstream focus list; the 2026-12-11 sweep published no focus list upstream)
- **the three dates**: `fire_date` 2026-12-14 | `focus_dir_date` 2026-12-10 | `screen_data_date` 2026-12-09 (read from the sweep's own `Screen data_date:` header, not inferred from the folder name) | **`lag_sessions` = 2** trading sessions between the sweep's screen date and this fire
- focus roster: 12 names
- wider union: 1525 names from focus+master+17(2026-12-10)+17(2026-12-11)
- scored: 1212; unscored: 325; published rows: 122
- **the scored universe's distribution** (the context for every count below): median 0.9472x, p75 1.4465x, p90 2.139x, p99 7.7861x; 30.2% at or above 1.275x, **23.18% at or above 1.5x**, 11.96% at or above 2x, 4.37% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VKTX | 39.23 | 0.088 | 1.5482 | 1.1060 | 0.0360 | ACCELERATING | 4.4702 | recomputed_same_feed | 4.7211 | 5.68 | RVOL Required | WATCH | 58231 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MARA | 4.71 | 0.141 | 1.1583 | 1.0231 | 0.0781 | ACCELERATING | 1.1061 | recomputed_same_feed | 1.0982 | -0.68 | Liquid | WATCH | 1113869 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FRVO | 12.68 | 0.0542 | 1.1020 | 1.3009 | 0.0318 | DECELERATING | 0.4120 | recomputed_same_feed | 0.4635 | 12.51 | Liquid | WATCH | 14145 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CIFR | 6.82 | 0.0917 | 1.0423 | 0.8617 | 0.0425 | ACCELERATING | 1.7828 | recomputed_same_feed | 1.7679 | -0.80 | Liquid | WATCH | 457497 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CLSK | 4.68 | 0.086 | 0.9745 | 1.0522 | 0.0584 | DECELERATING | 0.9073 | recomputed_same_feed | 0.8553 | -5.72 | Liquid | WATCH | 204781 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BTDR | 3.00 | 0.0844 | 0.8757 | 1.2349 | 0.0704 | DECELERATING | 0.2635 | recomputed_same_feed | 0.2575 | -2.27 | Liquid | WATCH | 206521 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVAV | 134.44 | 0.0601 | 0.4995 | 0.3807 | 0.0296 | ACCELERATING | 0.4090 | recomputed_same_feed | 0.4141 | 1.25 | Liquid | WATCH | 10307 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NAVN | 32.47 | 0.0459 | 0.4907 | 0.4520 | 0.0264 | STABLE | 1.0060 | recomputed_same_feed | 1.1562 | 14.91 | Liquid | WATCH | 10886 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHWY | 27.09 | 0.0383 | 0.3744 | 0.3859 | 0.0235 | STABLE | 2.3781 | recomputed_same_feed | 2.5397 | 6.91 | Liquid | WATCH | 21077 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MOD | 253.60 | 0.0493 | 0.2364 | 0.1850 | 0.0276 | ACCELERATING | 0.3384 | recomputed_same_feed | 0.3566 | 5.36 | Liquid | WATCH | 49967 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MBX | 82.09 | 0.0145 | 0.0889 | 0.0337 | 0.0038 | ACCELERATING | 2.7829 | recomputed_same_feed | 3.0809 | 10.71 | Liquid | WATCH | 922 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DNTH | 101.60 | 0.00673 | 0.0658 | 0.0381 | 0.0021 | STABLE | 2.3605 | recomputed_same_feed | 2.5303 | 7.17 | Liquid | WATCH | 0 | not_subtracted | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XLAB | 2.66 | 5.47 | 53.5700 | 60.0688 | 4.0355 | DECELERATING | 0.1219 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1960157 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ORKA | 118.01 | 0.997 | 29.6468 | 51.2995 | 0.6370 | DECELERATING | 0.9384 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 287589 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LEGN | 16.22 | 0.6 | 21.8861 | 31.4313 | 0.3816 | DECELERATING | 1.4023 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 532409 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BMY | 54.99 | 0.664 | 19.8091 | 22.7325 | 0.4302 | DECELERATING | 0.4837 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2034998 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KODK | 8.90 | 1 | 19.1797 | 23.1826 | 0.7598 | DECELERATING | 6.2810 | recomputed_same_feed | 6.3690 | 1.40 | RVOL Required | WATCH | 298302 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XPRO | 10.70 | 0.489 | 17.2409 | 20.5597 | 0.2909 | DECELERATING | 1.2359 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 11957 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IQMX | 11.15 | 1.51 | 15.0937 | 13.3702 | 0.8319 | ACCELERATING | 1.0530 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 122037 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PRM | 31.91 | 0.341 | 14.3452 | 8.6495 | 0.1448 | ACCELERATING | 0.3611 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 10566 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LNC | 37.12 | 0.281 | 11.9381 | 10.7561 | 0.1271 | ACCELERATING | 1.1490 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 27804 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ECX | 0.96 | 0.805 | 9.4756 | 15.5235 | 0.6313 | DECELERATING | 1.4398 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 63491 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SVV | 10.00 | 0.0988 | 9.0644 | 12.9424 | 0.0848 | DECELERATING | 0.8564 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 15996 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BA | 151.85 | 0.525 | 8.9095 | 11.0071 | 0.3539 | DECELERATING | 1.0981 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 621088 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RXST | 6.66 | 0.231 | 7.7861 | 6.0303 | 0.1080 | ACCELERATING | 0.5480 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3021 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PSQL | 5.86 | 0.774 | 7.2325 | 6.6107 | 0.4458 | ACCELERATING | 0.2883 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 62299 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BMRN | 69.44 | 0.19 | 6.7326 | 1.0808 | 0.0163 | ACCELERATING | 0.6825 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 988 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MGA | 62.96 | 0.212 | 6.4520 | 4.5751 | 0.0587 | ACCELERATING | 0.8479 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 304 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OBE | 7.91 | 0.468 | 6.4105 | 1.1100 | 0.0486 | ACCELERATING | 1.4988 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1066 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MICC | 20.40 | 0.283 | 5.7861 | 2.5233 | 0.0759 | ACCELERATING | 6.9238 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 5904 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BVN | 20.53 | 0.144 | 5.6635 | 4.6720 | 0.0643 | ACCELERATING | 0.7029 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 14218 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TTI | 5.10 | 0.124 | 5.5979 | 10.2720 | 0.1119 | DECELERATING | 1.9626 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 649 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 5.57 | 0.672 | 5.4795 | 6.5744 | 0.4552 | DECELERATING | 0.5652 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 4306462 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TROX | 1.78 | 0.138 | 4.6786 | 6.7922 | 0.1071 | DECELERATING | 0.3343 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PLX | 3.41 | 0.242 | 4.6528 | 1.2769 | 0.0454 | ACCELERATING | 0.3371 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 914 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BDTX | 1.21 | 0.0912 | 4.5918 | 5.7006 | 0.0671 | DECELERATING | 0.3810 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 9563 | measured_from_nasdaq | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PFSI | 61.74 | 0.207 | 4.4367 | 5.7693 | 0.1989 | DECELERATING | 2.1162 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-14 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1537
- focus roster size: 12
- wider universe size: 1525
- scored: 1212; unpriced: 325; published rows: 122
- Required count: 26 (of 122 published)
- Liquid count: 96
- NEAR MISS count: 85 (38 building, 36 fading)
- UNADJUSTED rows: 0 - every published row's RVOL is measured on regular-session bars that exclude pre-market by construction, so no row is bucketed on an unadjusted volume
- pre-market volume unmeasured: 26 of 122 published rows (no measurable pre-market volume; their `pm_vol_source` reads `not_subtracted` and `pm_share_pct` is `n/a`) - their RVOL is unaffected, only their pre-market SHARE is missing
- alert count: 21 (10 building, 11 fading)
- crossings: 21 published; **192 across all 1212 scored names**
- universe distribution: median 0.9472x, p90 2.139x; 23.18% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

**Prior-reading provenance: 118 of the 122 published rows carry a RECOMPUTED prior-session reading (`prev_session_rvol_source: recomputed_same_feed`), computed on this run's feed and this run's TradingView denominator; 4 rows are `unavailable` (RENT, ACHC, TBN, ACTG - fewer than 10 usable prior sessions for the baseline) and no alert is emitted for them.** Every one of the 21 crossings below is a RECOMPUTED prior reading, not a published one. The published cross-check is `n/a` for all 21: none of them was carried in the previous session's published CSV, because that set is the previous session's focus roster plus its top-25 wider table and near-miss band - a name that only started moving today cannot be in it. That is exactly the case the recompute exists for.

- **PRM** - 14.3452x now vs 0.3611x on the prior session (recomputed_same_feed), close 31.91 - RVOL building 8.6495x -> 14.3452x, accumulation
- **BMRN** - 6.7326x now vs 0.6825x on the prior session (recomputed_same_feed), close 69.44 - RVOL building 1.0808x -> 6.7326x, accumulation
- **OBE** - 6.4105x now vs 1.4988x on the prior session (recomputed_same_feed), close 7.91 - RVOL building 1.1100x -> 6.4105x, accumulation
- **PLX** - 4.6528x now vs 0.3371x on the prior session (recomputed_same_feed), close 3.41 - RVOL building 1.2769x -> 4.6528x, accumulation
- **MGA** - 6.4520x now vs 0.8479x on the prior session (recomputed_same_feed), close 62.96 - RVOL building 4.5751x -> 6.4520x, accumulation
- **RXST** - 7.7861x now vs 0.5480x on the prior session (recomputed_same_feed), close 6.66 - RVOL building 6.0303x -> 7.7861x, accumulation
- **IQMX** - 15.0937x now vs 1.0530x on the prior session (recomputed_same_feed), close 11.15 - RVOL building 13.3702x -> 15.0937x, accumulation
- **LNC** - 11.9381x now vs 1.1490x on the prior session (recomputed_same_feed), close 37.12 - RVOL building 10.7561x -> 11.9381x, accumulation
- **BVN** - 5.6635x now vs 0.7029x on the prior session (recomputed_same_feed), close 20.53 - RVOL building 4.6720x -> 5.6635x, accumulation
- **PSQL** - 7.2325x now vs 0.2883x on the prior session (recomputed_same_feed), close 5.86 - RVOL building 6.6107x -> 7.2325x, accumulation
- **USAR** - 5.4795x now vs 0.5652x on the prior session (recomputed_same_feed), close 5.57 - RVOL fading 6.5744x -> 5.4795x, distribution
- **BDTX** - 4.5918x now vs 0.3810x on the prior session (recomputed_same_feed), close 1.21 - RVOL fading 5.7006x -> 4.5918x, distribution
- **BA** - 8.9095x now vs 1.0981x on the prior session (recomputed_same_feed), close 151.85 - RVOL fading 11.0071x -> 8.9095x, distribution
- **TROX** - 4.6786x now vs 0.3343x on the prior session (recomputed_same_feed), close 1.78 - RVOL fading 6.7922x -> 4.6786x, distribution
- **BMY** - 19.8091x now vs 0.4837x on the prior session (recomputed_same_feed), close 54.99 - RVOL fading 22.7325x -> 19.8091x, distribution
- **XPRO** - 17.2409x now vs 1.2359x on the prior session (recomputed_same_feed), close 10.70 - RVOL fading 20.5597x -> 17.2409x, distribution
- **SVV** - 9.0644x now vs 0.8564x on the prior session (recomputed_same_feed), close 10.00 - RVOL fading 12.9424x -> 9.0644x, distribution
- **ECX** - 9.4756x now vs 1.4398x on the prior session (recomputed_same_feed), close 0.96 - RVOL fading 15.5235x -> 9.4756x, distribution
- **XLAB** - 53.5700x now vs 0.1219x on the prior session (recomputed_same_feed), close 2.66 - RVOL fading 60.0688x -> 53.5700x, distribution
- **LEGN** - 21.8861x now vs 1.4023x on the prior session (recomputed_same_feed), close 16.22 - RVOL fading 31.4313x -> 21.8861x, distribution
- **ORKA** - 29.6468x now vs 0.9384x on the prior session (recomputed_same_feed), close 118.01 - RVOL fading 51.2995x -> 29.6468x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 38 building against 36 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| IAG | 1.3051 | 1.4202 | 0.4483 | ACCELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MKSI | 1.4527 | 0.8922 | 0.6109 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JKHY | 1.4896 | 1.4002 | 0.6763 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| YUM | 1.2883 | 1.8394 | 0.4757 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RXO | 1.4293 | 0.9031 | 0.7805 | ACCELERATING | 2.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LNG | 1.3586 | 1.4229 | 0.7779 | ACCELERATING | 3.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NCLD | 1.3537 | 1.0405 | 0.7829 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HWM | 1.4778 | 1.7846 | 0.9209 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KYN | 1.3052 | 3.2107 | 0.8805 | ACCELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FN | 1.4395 | 1.1069 | 1.0429 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WDC | 1.3862 | 0.7421 | 1.0036 | ACCELERATING | 11.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRO | 1.4415 | 1.3755 | 1.0991 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COP | 1.4936 | 1.9262 | 1.1644 | ACCELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COTY | 1.4930 | 2.4089 | 1.1898 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DKNG | 1.4554 | 0.5309 | 1.1571 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MPC | 1.3973 | 1.2686 | 1.0997 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RPM | 1.3229 | 0.3020 | 1.0268 | ACCELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PUMP | 1.4168 | 1.6029 | 1.1288 | ACCELERATING | 0.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HSAI | 1.3905 | 0.4173 | 1.1049 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BROS | 1.4285 | 2.9183 | 1.1653 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VOXR | 1.4977 | 0.7065 | 1.2687 | ACCELERATING | 3.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HOS | 1.3929 | 4.0045 | 1.1663 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPCX | 1.4443 | 0.6798 | 1.2219 | ACCELERATING | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WRBY | 1.3828 | 0.8196 | 1.1649 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NEXA | 1.3187 | 3.7021 | 1.1036 | ACCELERATING | 19.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NOV | 1.4490 | 1.5738 | 1.2355 | ACCELERATING | 0.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TSAT | 1.4372 | 0.2656 | 1.2291 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONON | 1.3542 | 0.5737 | 1.1684 | ACCELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAOI | 1.4821 | 0.7585 | 1.3056 | ACCELERATING | 12.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SECZ | 1.3718 | 1.2705 | 1.1965 | ACCELERATING | 14.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSCO | 1.3718 | 0.6797 | 1.2109 | ACCELERATING | 8.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BYND | 1.2915 | 1.3216 | 1.1359 | ACCELERATING | 14.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OUST | 1.3420 | 0.8396 | 1.2309 | ACCELERATING | 10.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BKNG | 1.4303 | 0.8542 | 1.3296 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MU | 1.2820 | 1.2831 | 1.2099 | ACCELERATING | 19.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FSCO | 1.3092 | 1.8874 | 1.2428 | ACCELERATING | 13.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HYMC | 1.4816 | 0.8010 | 1.4181 | ACCELERATING | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HSHP | 1.3335 | 0.3968 | 1.2705 | ACCELERATING | 8.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGNX | 1.4324 | 1.3398 | 1.3836 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UAL | 1.3555 | 3.4491 | 1.3215 | STABLE | 6.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GOOGL | 1.2802 | 2.0661 | 1.2519 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DNUT | 1.3560 | 1.6075 | 1.3309 | STABLE | 13.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PENG | 1.3006 | 0.9133 | 1.2792 | STABLE | 20.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACTG | 1.3252 | n/a | 1.3059 | STABLE | 8.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GPRK | 1.3876 | 1.9598 | 1.3764 | STABLE | 9.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NOK | 1.3595 | 0.9459 | 1.3506 | STABLE | 22.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMR | 1.3826 | 0.9246 | 1.3775 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HL | 1.4058 | 1.1877 | 1.4340 | STABLE | 6.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KTOS | 1.4858 | 1.2005 | 1.5341 | STABLE | 13.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OIS | 1.4756 | 1.9530 | 1.5301 | DECELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DIS | 1.3118 | 0.7010 | 1.3718 | DECELERATING | 3.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COHR | 1.2943 | 0.8123 | 1.3677 | DECELERATING | 20.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BKSY | 1.4465 | 0.9424 | 1.5257 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OKLO | 1.3521 | 0.9712 | 1.4581 | DECELERATING | 10.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LI | 1.2952 | 2.7216 | 1.4144 | DECELERATING | 14.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PSI | 1.4344 | 0.8379 | 1.5641 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXT | 1.3755 | 0.5759 | 1.5144 | DECELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DYN | 1.4468 | 1.2086 | 1.6060 | DECELERATING | 3.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INIO | 1.3247 | 2.0678 | 1.5088 | DECELERATING | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WY | 1.2932 | 1.7375 | 1.5022 | DECELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CORZ | 1.4632 | 0.9086 | 1.7030 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAVA | 1.2842 | 1.1574 | 1.5306 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VDE | 1.3927 | 1.8755 | 1.6608 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KSS | 1.2956 | 0.5347 | 1.5771 | DECELERATING | 11.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TBN | 1.3596 | n/a | 1.6493 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHEL | 1.2870 | 2.0677 | 1.5977 | DECELERATING | 23.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FND | 1.3958 | 2.2398 | 1.7200 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OKE | 1.3746 | 2.1022 | 1.7222 | DECELERATING | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHOO | 1.4531 | 0.3937 | 1.8009 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VG | 1.3089 | 2.2423 | 1.6668 | DECELERATING | 7.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TS | 1.3781 | 2.6799 | 1.7757 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLO | 1.2845 | 0.5292 | 1.6826 | DECELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IMXI | 1.2839 | 0.7816 | 1.7057 | DECELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SSL | 1.4784 | 3.6381 | 1.9798 | DECELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KLAR | 1.3039 | 0.5968 | 1.8354 | DECELERATING | 16.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MTDR | 1.2815 | 1.4942 | 1.8133 | DECELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VOR | 1.4538 | 0.7288 | 2.0681 | DECELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UEC | 1.4861 | 1.3295 | 2.1143 | DECELERATING | 9.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACHC | 1.4470 | n/a | 2.1558 | DECELERATING | 11.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRAB | 1.4552 | 1.0592 | 2.1690 | DECELERATING | 5.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RIG | 1.4549 | 1.7621 | 2.1965 | DECELERATING | 17.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VCYT | 1.4453 | 0.6396 | 2.3519 | DECELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TMDX | 1.3788 | 0.7742 | 2.4759 | DECELERATING | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RENT | 1.4972 | n/a | 2.8357 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| METC | 1.3291 | 0.6566 | 2.6725 | DECELERATING | 24.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous sweep's roster: **0 entered**, **0 left**, **12 stayed**. The previous session's published roster carries the same 12 names, so the two agree.

- entered: none
- left: none
- stayed: AVAV, BTDR, CHWY, CIFR, CLSK, DNTH, FRVO, MARA, MBX, MOD, NAVN, VKTX


The roster did not turn over, and it is still recomputed rather than read from the previous session's published CSV: only 12 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 432.9s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1212 of 1537 candidates
- unpriced names: 325 of 1537 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 122 published rows - measured_from_nasdaq 96, not_subtracted 26; 26 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **The focus list is STALE: `lag_sessions` = 2.** The newest upstream focus list is `daily-screens/2026-12-10/focus.md` (its own `Screen data_date:` is 2026-12-09); the 2026-12-11 sweep published no focus list or master list upstream, so the roster and the sweep's candidate list are both two sessions behind this fire. The ROSTER is therefore stale, but the wider union is not: cron #17's mover boards for the actual previous session (2026-12-11) are on disk and were unioned in.
- **The wider union mixes two board sets** - `focus` and `master` from the 2026-12-10 sweep folder (the newest sweep published) plus cron #17's `2026-12-11` mover boards (the true previous session). Friday's `2026-12-10` boards were excluded to avoid sweeping in a third, staler session's names.
- **325 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
