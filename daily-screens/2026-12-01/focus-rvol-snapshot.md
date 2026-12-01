---
date: 2026-12-01
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-01
focus_dir_date: 2026-11-30
screen_data_date: 2026-11-27
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1392
wider_universe_source: focus+master+17
wider_universe_size: 1380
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
upstream: /workspace/daily-screens/2026-11-30/focus.md
names_unpriced: 211
published_rows: 117
selectivity: broad_tape
universe_median_rvol: 0.8348
universe_p90_rvol: 1.9132
universe_share_ge_1_5_pct: 17.36
universe_crossings: 137
---

# Focus RVOL snapshot - 2026-12-01 09:45 ET (cron #07)

## TL;DR
- **1181 of 1392** names scored (12 focus + 1380 wider union); **117 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 117 published** (91 Liquid); **82 near misses**; **8 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **17.36% of the 1181 scored names cleared the 1.5x bar** (median 0.8348x, p90 1.9132x) and there were **137 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: RELY (ACCELERATING), VTRS (ACCELERATING), CBRS (DECELERATING), BULL (DECELERATING), CCC (DECELERATING), RLMD (DECELERATING), OCUL (DECELERATING), REPL (DECELERATING).** **2 are still building and 6 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **37 building vs 37 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1380 names from focus+master+17
- scored: 1181; unscored: 211; published rows: 117
- **the scored universe's distribution** (the context for every count below): median 0.8348x, p75 1.2624x, p90 1.9132x, p99 7.1594x; 24.3% at or above 1.275x, **17.36% at or above 1.5x**, 8.64% at or above 2x, 4.4% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SNDK | 87.62 | 0.176 | 7.7266 | 7.2314 | 0.1090 | ACCELERATING | 11.1973 | recomputed_same_feed | 11.6554 | 4.09 | RVOL Required | WATCH | 7447506 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NVDA | 157.41 | 0.215 | 1.2831 | 0.7210 | 0.0835 | ACCELERATING | 0.5220 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 21544450 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RIG | 5.28 | 0.0562 | 1.2685 | 1.3232 | 0.0286 | DECELERATING | 1.0858 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 457057 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UUUU | 6.22 | 0.131 | 1.2394 | 1.4197 | 0.0976 | DECELERATING | 1.0262 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 386316 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HLF | 17.86 | 0.0545 | 0.9288 | 0.9790 | 0.0385 | DECELERATING | 1.3017 | recomputed_same_feed | 1.3186 | 3.71 | Liquid | WATCH | 14783 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IREN | 15.92 | 0.15 | 0.8935 | 0.9540 | 0.1044 | DECELERATING | 1.0551 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 5942565 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| INTC | 60.56 | 0.0933 | 0.8236 | 0.8493 | 0.0613 | STABLE | 0.7592 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 3628310 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SPCX | 139.99 | 0.126 | 0.7326 | 0.7137 | 0.0838 | STABLE | 1.1031 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 3507417 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRWV | 49.38 | 0.106 | 0.6139 | 0.6257 | 0.0695 | STABLE | 1.0097 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 2097564 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VERA | 34.96 | 0.0413 | 0.4951 | 0.3269 | 0.0189 | ACCELERATING | 0.9199 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 3714 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FUTU | 92.11 | 0.0607 | 0.4377 | 0.4264 | 0.0396 | STABLE | 0.6206 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 16618 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RBRK | 98.96 | 0.934 | 14.6188 | 14.6789 | 0.5051 | DECELERATING | 1.5452 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1313592 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ZBIO | 26.37 | 0.458 | 12.6330 | 21.6956 | 0.4496 | DECELERATING | 1.9615 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 150173 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QTTB | 10.43 | 0.466 | 12.1601 | 20.7504 | 0.4450 | DECELERATING | 2.1992 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 126294 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SR | 85.63 | 0.309 | 11.6579 | 9.2195 | 0.1660 | ACCELERATING | n/a | unavailable | 9.5049 | 44.46 | RVOL Required | WATCH | 24042 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TARA | 3.17 | 0.613 | 11.0180 | 13.3316 | 0.5962 | DECELERATING | 17.5923 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 905961 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ABTC | 5.43 | 1.57 | 10.0255 | 9.9359 | 0.8876 | ACCELERATING | 2.9551 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 92748 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MWH | 26.79 | 0.458 | 9.4318 | 11.9722 | 0.2703 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 287588 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LFTO | 23.70 | 0.586 | 9.1202 | 10.6571 | 0.3740 | DECELERATING | 3.0563 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 18157 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KRSA | 45.21 | 0.427 | 8.8789 | 20.9900 | 0.3920 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 109664 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNC | 1.14 | 0.964 | 7.9897 | 3.3344 | 0.2017 | ACCELERATING | 1.7367 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 65518 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IMUX | 10.01 | 0.8 | 7.7281 | 6.0244 | 0.4097 | ACCELERATING | 2.6655 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 52612 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CBRS | 122.63 | 0.815 | 7.1594 | 8.4583 | 0.5466 | DECELERATING | 0.4979 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3797945 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BEP | 32.59 | 0.345 | 6.7467 | 12.2304 | 0.1621 | DECELERATING | 2.9625 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 982 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REPL | 25.02 | 0.365 | 6.6607 | 12.2997 | 0.3003 | DECELERATING | 0.6227 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 523654 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RELY | 24.01 | 0.216 | 6.5047 | 5.0985 | 0.1070 | ACCELERATING | 1.2618 | recomputed_same_feed | 1.3817 | 9.50 | RVOL Required | ALERT | 105785 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ADRX | 15.20 | 0.443 | 6.1479 | 11.3681 | 0.4043 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 144343 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VTRS | 20.31 | 0.17 | 5.9211 | 4.6426 | 0.0799 | ACCELERATING | 1.0645 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 563952 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RLMD | 3.17 | 0.41 | 5.8611 | 8.5671 | 0.4057 | DECELERATING | 0.1299 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 690090 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OCUL | 6.13 | 0.251 | 5.4551 | 8.6621 | 0.2335 | DECELERATING | 0.8753 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 659049 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CADL | 2.42 | 0.65 | 5.4322 | 5.6118 | 0.4923 | DECELERATING | 5.0213 | recomputed_same_feed | 14.2576 | 183.94 | RVOL Required | WATCH | 517603 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CCC | 7.72 | 0.575 | 5.3141 | 7.8831 | 0.5654 | DECELERATING | 0.1808 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 9997676 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TVTX | 55.61 | 0.154 | 4.8990 | 8.2021 | 0.1500 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 183174 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UTHR | 543.65 | 0.108 | 4.8858 | 3.4681 | 0.0435 | ACCELERATING | n/a | unavailable | 4.7498 | 11.90 | RVOL Required | WATCH | 388 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BULL | 4.36 | 0.359 | 4.7189 | 6.9219 | 0.3276 | DECELERATING | 0.6095 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1296071 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MLTX | 13.90 | 0.338 | 4.6383 | 7.3753 | 0.1766 | DECELERATING | 2.0840 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 65003 | measured_from_nasdaq | 2026-12-01 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1392
- focus roster size: 12
- wider universe size: 1380
- scored: 1181; unpriced: 211; published rows: 117
- Required count: 26 (of 117 published)
- Liquid count: 91
- NEAR MISS count: 82 (37 building, 37 fading)
- alert count: 8 (2 building, 6 fading)
- crossings: 8 published; **137 across all 1181 scored names**
- universe distribution: median 0.8348x, p90 1.9132x; 17.36% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **RELY** - 6.5047x now vs 1.2618x on the prior session (recomputed_same_feed), close 24.01 - RVOL building 5.0985x -> 6.5047x, accumulation
- **VTRS** - 5.9211x now vs 1.0645x on the prior session (recomputed_same_feed), close 20.31 - RVOL building 4.6426x -> 5.9211x, accumulation
- **CBRS** - 7.1594x now vs 0.4979x on the prior session (recomputed_same_feed), close 122.63 - RVOL fading 8.4583x -> 7.1594x, distribution
- **BULL** - 4.7189x now vs 0.6095x on the prior session (recomputed_same_feed), close 4.36 - RVOL fading 6.9219x -> 4.7189x, distribution
- **CCC** - 5.3141x now vs 0.1808x on the prior session (recomputed_same_feed), close 7.72 - RVOL fading 7.8831x -> 5.3141x, distribution
- **RLMD** - 5.8611x now vs 0.1299x on the prior session (recomputed_same_feed), close 3.17 - RVOL fading 8.5671x -> 5.8611x, distribution
- **OCUL** - 5.4551x now vs 0.8753x on the prior session (recomputed_same_feed), close 6.13 - RVOL fading 8.6621x -> 5.4551x, distribution
- **REPL** - 6.6607x now vs 0.6227x on the prior session (recomputed_same_feed), close 25.02 - RVOL fading 12.2997x -> 6.6607x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 37 building against 37 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| ATER | 1.2998 | n/a | 0.0130 | ACCELERATING | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BHF | 1.4766 | n/a | 0.3176 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CORT | 1.3354 | 1.0206 | 0.2562 | ACCELERATING | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EUV | 1.4225 | 1.0342 | 0.5752 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MNR | 1.3978 | 2.1119 | 0.5770 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MGNI | 1.3637 | 1.0062 | 0.5886 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BSTZ | 1.3997 | 1.3447 | 0.6369 | ACCELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LIND | 1.3941 | 61.0964 | 0.6964 | ACCELERATING | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COCO | 1.4445 | n/a | 0.7589 | ACCELERATING | 4.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALEC | 1.4228 | 0.2574 | 0.7705 | ACCELERATING | 12.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVDA | 1.2831 | 0.5220 | 0.7210 | ACCELERATING | 21.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BW | 1.4088 | 0.7934 | 0.8877 | ACCELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTU | 1.3193 | 0.8163 | 0.8771 | ACCELERATING | 14.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SUI | 1.3136 | 3.3892 | 0.9454 | ACCELERATING | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GEN | 1.2814 | 0.9634 | 0.9166 | ACCELERATING | 1.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BMRN | 1.3818 | 0.3232 | 1.0367 | ACCELERATING | 4.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLNK | 1.4706 | 0.3848 | 1.1548 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NET | 1.3065 | 1.0623 | 1.0217 | ACCELERATING | 15.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ATI | 1.3889 | 1.1446 | 1.1141 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HAL | 1.4002 | 0.7134 | 1.1486 | ACCELERATING | 3.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BBAI | 1.3317 | 0.8823 | 1.0944 | ACCELERATING | 12.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BIRK | 1.4788 | 1.6855 | 1.2540 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KR | 1.4606 | 0.7220 | 1.2531 | ACCELERATING | 5.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JBS | 1.4673 | 1.0367 | 1.2630 | ACCELERATING | 7.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMMT | 1.4099 | 8.5370 | 1.2259 | ACCELERATING | 15.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QBTS | 1.3414 | 1.0743 | 1.1594 | ACCELERATING | 18.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COLM | 1.3959 | 1.4736 | 1.2246 | ACCELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSCC | 1.3841 | 1.2916 | 1.2241 | ACCELERATING | 5.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GPGI | 1.3764 | n/a | 1.2401 | ACCELERATING | 26.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VYLR | 1.2924 | 1.2498 | 1.1565 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVLT | 1.3841 | 0.7935 | 1.2501 | ACCELERATING | 26.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EDN | 1.4496 | 1.3774 | 1.3295 | ACCELERATING | 17.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OWL | 1.4262 | 0.5681 | 1.3084 | ACCELERATING | 5.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAR | 1.4631 | 0.8442 | 1.3496 | ACCELERATING | 24.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVS | 1.3054 | 2.7805 | 1.2141 | ACCELERATING | 9.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SERV | 1.4102 | 4.4447 | 1.3510 | ACCELERATING | 20.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRCL | 1.4348 | 0.7448 | 1.3775 | ACCELERATING | 27.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AIRO | 1.3540 | 1.1609 | 1.3136 | STABLE | 18.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COIN | 1.4579 | 0.9070 | 1.4338 | STABLE | 27.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EOSE | 1.4709 | 0.7374 | 1.4550 | STABLE | 19.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARWR | 1.2818 | 0.7690 | 1.2708 | STABLE | 3.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AZTA | 1.3487 | 3.0295 | 1.3597 | STABLE | 8.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MSTR | 1.3806 | 0.9497 | 1.4014 | STABLE | 28.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COP | 1.4237 | 0.9519 | 1.4546 | STABLE | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PTC | 1.4131 | 0.9797 | 1.4616 | STABLE | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CDE | 1.2916 | 1.1903 | 1.3477 | DECELERATING | 23.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CNQ | 1.3211 | 0.7049 | 1.3879 | DECELERATING | 4.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADTN | 1.3392 | 1.2696 | 1.4163 | DECELERATING | 29.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| W | 1.2845 | 1.7132 | 1.3764 | DECELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMZN | 1.3156 | 0.6867 | 1.4154 | DECELERATING | 23.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHOP | 1.3932 | 3.0736 | 1.4949 | DECELERATING | 15.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRMD | 1.2790 | 1.0740 | 1.3952 | DECELERATING | 18.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MAA | 1.3262 | 2.4862 | 1.4438 | DECELERATING | 26.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ROIV | 1.3563 | 0.8940 | 1.4790 | DECELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELMT | 1.2827 | 0.7126 | 1.4324 | DECELERATING | 29.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TNXP | 1.2824 | 0.9168 | 1.4338 | DECELERATING | 10.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLB | 1.3487 | 1.4280 | 1.5026 | DECELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WYFI | 1.3172 | 1.0662 | 1.4885 | DECELERATING | 13.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLSK | 1.3043 | 0.8840 | 1.4894 | DECELERATING | 21.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EROC | 1.3787 | 1.5999 | 1.5954 | DECELERATING | 22.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FSLR | 1.4278 | 0.6768 | 1.6505 | DECELERATING | 16.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LULU | 1.4728 | 1.7255 | 1.7272 | DECELERATING | 19.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSCO | 1.3986 | 0.8002 | 1.6871 | DECELERATING | 32.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FENC | 1.2916 | 1.4402 | 1.5805 | DECELERATING | 3.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAG | 1.4304 | 0.7696 | 1.7372 | DECELERATING | 6.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UNFI | 1.3399 | n/a | 1.6549 | DECELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KGC | 1.3424 | 1.3183 | 1.6849 | DECELERATING | 39.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CDW | 1.4913 | n/a | 1.8417 | DECELERATING | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FOSL | 1.2846 | 0.6622 | 1.6496 | DECELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PURR | 1.3981 | 0.3770 | 1.8225 | DECELERATING | 23.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PFE | 1.4149 | 0.8491 | 1.8825 | DECELERATING | 35.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVI | 1.3253 | 0.4511 | 1.7991 | DECELERATING | 4.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FISV | 1.3665 | 0.4212 | 1.8596 | DECELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSAT | 1.2995 | 1.9285 | 1.8008 | DECELERATING | 11.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DOCU | 1.3781 | 2.4690 | 1.9432 | DECELERATING | 4.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DDOG | 1.3051 | 0.7840 | 1.8850 | DECELERATING | 30.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NEE | 1.4974 | 0.5942 | 2.0836 | DECELERATING | 32.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MIR | 1.2914 | 0.9687 | 1.9517 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MDT | 1.3913 | 0.6026 | 2.1292 | DECELERATING | 40.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTEC | 1.4390 | 1.5275 | 2.1781 | DECELERATING | 5.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSGP | 1.4776 | 0.8852 | 2.2981 | DECELERATING | 3.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WIX | 1.3454 | 0.8199 | 2.4054 | DECELERATING | 42.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **9 entered**, **128 left**, **2 stayed**.

- entered: CRWV, FUTU, INTC, IREN, NVDA, RIG, SPCX, UUUU, VERA
- left: AADX, ACCV, ACMR, ADEA, ADTN, AGI, ALLT, ALVO, AMH, AMOD, ARQQ, ARRY, ASTS, ATEX, AU, AVEX, AZN, BB, BOT, BST, BSTZ, BTDR, BXSL, CADL, CAI, CAR, CCCC, CENX, CHTR, CMPS, CNXT, CORZ, CRVS, CSHR, DPRO, EG, ELS, ENPH, ENTG, EPRX, EQX, EWY, FBIN, FCN, FINV, FND, GDXJ, GDYN, GMAB, GPCR, HMC, HPQ, INIO, INO, IPX, ITW, JBIO, JBL, JOBY, KDK, KEEL, KEYS, KGC, KNTK, KOID, LAES, LFST, LI, LIFE, LIME, LQDA, LSCC, LYG, M, MA, MAA, MCHP, MIRM, MKSI, MTCH, NDAQ, NLY, PAR, PBF, PGNY, PWP, PYPD, QMCO, QXO, REG, RELY, RH, RING, ROCK, SBLK, SBRA, SCZM, SERV, SHAZ, SHLS, SKHY, SLB, SMMT, SOXX, SPG, SR, ST, SUI, SWMR, T, TEM, TRIP, TTEC, ULCC, URI, USAS, UTHR, VCYT, VLY, VPG, W, WDC, WM, WPM, WTRG, XCEM, XP, YPF
- stayed: HLF, SNDK

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 2 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 294.6s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1181 of 1392 candidates
- unpriced names: 211 of 1392 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 117 published rows - measured_from_nasdaq 112, not_subtracted 5; 5 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **211 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
