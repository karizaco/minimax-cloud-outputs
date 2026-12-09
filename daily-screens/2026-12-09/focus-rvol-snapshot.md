---
date: 2026-12-09
contract: focus-rvol-alert-v2
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-09
focus_dir_date: 2026-12-08
screen_data_date: 2026-12-07
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1358
wider_universe_source: focus+master+17
wider_universe_size: 1346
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
upstream: /workspace/daily-screens/2026-12-08/focus.md
names_unpriced: 272
published_rows: 95
selectivity: broad_tape
universe_median_rvol: 0.688
universe_p90_rvol: 1.8306
universe_share_ge_1_5_pct: 14.92
universe_crossings: 125
---

# Focus RVOL snapshot - 2026-12-09 09:45 ET (cron #07)

## TL;DR
- **1086 of 1358** names scored (12 focus + 1346 wider union); **95 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 30 of 95 published** (65 Liquid); **58 near misses**; **25 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **14.92% of the 1086 scored names cleared the 1.5x bar** (median 0.688x, p90 1.8306x) and there were **125 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: ECG (ACCELERATING), CRTO (ACCELERATING), PDSB (ACCELERATING), WOOF (ACCELERATING), BWAY (ACCELERATING), SNPS (DECELERATING), GNLX (DECELERATING), CYH (DECELERATING), NDAQ (DECELERATING), ATEN (DECELERATING), DT (DECELERATING), SENS (DECELERATING), LULU (DECELERATING), AVAV (DECELERATING), NAVN (DECELERATING), CGNT (DECELERATING), CHWY (DECELERATING), MWH (DECELERATING), DNTH (DECELERATING), KVYO (DECELERATING), MOD (DECELERATING), ARXS (DECELERATING), MAMA (DECELERATING), IVA (DECELERATING), MBX (DECELERATING).** **5 are still building and 20 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **39 building vs 14 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1346 names from focus+master+17
- scored: 1086; unscored: 272; published rows: 95
- **the scored universe's distribution** (the context for every count below): median 0.688x, p75 1.1039x, p90 1.8306x, p99 14.0744x; 20.26% at or above 1.275x, **14.92% at or above 1.5x**, 8.01% at or above 2x, 4.05% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MOD | 252.82 | 2.85 | 25.3966 | 33.7476 | 2.2691 | DECELERATING | 0.5665 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6269129 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SENS | 11.50 | 0.334 | 4.9456 | 6.9548 | 0.1904 | DECELERATING | 0.2554 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 30154 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRTO | 24.34 | 0.116 | 4.2761 | 1.9500 | 0.0294 | ACCELERATING | 1.0594 | recomputed_same_feed | 1.4953 | 41.14 | RVOL Required | ALERT | 1502 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SMWB | 8.52 | 0.111 | 1.8306 | 1.8065 | 0.0571 | STABLE | 1.5222 | recomputed_same_feed | 1.3552 | 8.98 | RVOL Required | WATCH | 2483 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHTR | 179.18 | 0.0727 | 1.5874 | 1.8469 | 0.0405 | DECELERATING | 4.7715 | recomputed_same_feed | 5.2231 | 9.46 | RVOL Required | WATCH | 6399 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OOMA | 22.45 | 0.0692 | 1.0605 | 1.4734 | 0.0554 | DECELERATING | 1.4746 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 3191 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBLX | 69.12 | 0.0779 | 0.8867 | 1.2064 | 0.0624 | DECELERATING | 0.5644 | recomputed_same_feed | 0.5795 | 10.11 | Liquid | WATCH | 262761 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SEZL | 146.65 | 0.0566 | 0.6334 | 0.2959 | 0.0157 | ACCELERATING | 1.8953 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 833 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NUAI | 5.74 | 0.0614 | 0.5547 | 0.5781 | 0.0365 | STABLE | 1.1529 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 72771 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 3.00 | 0.103 | 0.3592 | 0.3024 | 0.0708 | ACCELERATING | 0.4304 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 2420142 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CELH | 35.01 | 0.0182 | 0.3458 | 0.4007 | 0.0118 | DECELERATING | 0.8642 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 13148 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WGS | 63.22 | 0.011 | 0.1493 | 0.0263 | 0.0011 | ACCELERATING | 0.2651 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 136 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAMA | 8.80 | 3.06 | 134.6855 | 153.8611 | 2.0678 | DECELERATING | 0.6437 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 70355 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MBX | 67.97 | 2.97 | 89.2886 | 138.1792 | 2.3708 | DECELERATING | 0.6555 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 980826 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IVA | 0.41 | 4.53 | 85.5732 | 118.4692 | 3.4092 | DECELERATING | 0.4084 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 17626142 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARXS | 56.34 | 1.85 | 60.0014 | 68.6286 | 1.3169 | DECELERATING | 1.2671 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 435636 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WOOF | 1.83 | 1.11 | 29.4845 | 28.7869 | 0.4522 | ACCELERATING | 0.6574 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 228030 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVAV | 130.88 | 1.38 | 21.0345 | 23.7285 | 0.9260 | DECELERATING | 0.5456 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 263688 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NAVN | 33.71 | 0.806 | 20.9456 | 23.8255 | 0.5238 | DECELERATING | 0.7058 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 279362 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHWY | 25.41 | 0.92 | 18.4174 | 23.0967 | 0.6072 | DECELERATING | 1.2222 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2271140 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GNLX | 1.90 | 0.77 | 17.2890 | 18.3911 | 0.4092 | DECELERATING | 0.5908 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 23394 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MWH | 27.86 | 0.937 | 16.8714 | 21.6046 | 0.6174 | DECELERATING | 0.3298 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 743450 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LULU | 93.65 | 0.819 | 14.0744 | 16.4265 | 0.5793 | DECELERATING | 1.3246 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 776560 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FFAI | 0.11 | 3.6 | 13.2949 | 13.3021 | 3.3572 | STABLE | 1.5687 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 129163648 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KVYO | 23.64 | 0.499 | 13.0599 | 20.7645 | 0.4942 | DECELERATING | 0.5583 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2297635 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CGNT | 7.91 | 0.408 | 10.2846 | 14.3991 | 0.3655 | DECELERATING | 1.4014 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 37164 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CYH | 1.22 | 0.359 | 9.2361 | 10.4313 | 0.2155 | DECELERATING | 1.2449 | recomputed_same_feed | 1.3533 | 13.58 | RVOL Required | ALERT | 18727 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DNTH | 92.75 | 0.514 | 7.8189 | 12.6470 | 0.3637 | DECELERATING | 0.2805 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 276026 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SAIL | 24.55 | 0.656 | 7.6152 | 10.1854 | 0.5215 | DECELERATING | 6.3257 | recomputed_same_feed | 8.7291 | 38.02 | RVOL Required | WATCH | 3791721 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNPS | 440.55 | 0.354 | 6.4144 | 6.5221 | 0.2096 | DECELERATING | 0.8969 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 126442 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SKYY | 155.46 | 0.187 | 4.7579 | 8.5669 | 0.1652 | DECELERATING | 1.5424 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DT | 48.98 | 0.129 | 4.3417 | 6.2993 | 0.1136 | DECELERATING | 1.0568 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 409233 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NDAQ | 116.93 | 0.18 | 4.3330 | 5.5952 | 0.1478 | DECELERATING | 1.0409 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 391207 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PDSB | 0.72 | 0.387 | 4.3039 | 3.2364 | 0.1714 | ACCELERATING | 0.7442 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 199910 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BWAY | 9.19 | 0.386 | 4.1748 | 3.6978 | 0.2086 | ACCELERATING | 1.0128 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6919 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ATEN | 37.33 | 0.275 | 4.1069 | 5.5912 | 0.1708 | DECELERATING | 1.1867 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 135817 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ECG | 83.85 | 0.193 | 4.0200 | 0.8881 | 0.0296 | ACCELERATING | 0.6829 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6025 | measured_from_nasdaq | 2026-12-09 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1358
- focus roster size: 12
- wider universe size: 1346
- scored: 1086; unpriced: 272; published rows: 95
- Required count: 30 (of 95 published)
- Liquid count: 65
- NEAR MISS count: 58 (39 building, 14 fading)
- alert count: 25 (5 building, 20 fading)
- crossings: 25 published; **125 across all 1086 scored names**
- universe distribution: median 0.688x, p90 1.8306x; 14.92% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **ECG** - 4.0200x now vs 0.6829x on the prior session (recomputed_same_feed), close 83.85 - RVOL building 0.8881x -> 4.0200x, accumulation
- **CRTO** - 4.2761x now vs 1.0594x on the prior session (recomputed_same_feed), close 24.34 - RVOL building 1.9500x -> 4.2761x, accumulation
- **PDSB** - 4.3039x now vs 0.7442x on the prior session (recomputed_same_feed), close 0.72 - RVOL building 3.2364x -> 4.3039x, accumulation
- **WOOF** - 29.4845x now vs 0.6574x on the prior session (recomputed_same_feed), close 1.83 - RVOL building 28.7869x -> 29.4845x, accumulation
- **BWAY** - 4.1748x now vs 1.0128x on the prior session (recomputed_same_feed), close 9.19 - RVOL building 3.6978x -> 4.1748x, accumulation
- **SNPS** - 6.4144x now vs 0.8969x on the prior session (recomputed_same_feed), close 440.55 - RVOL fading 6.5221x -> 6.4144x, distribution
- **GNLX** - 17.2890x now vs 0.5908x on the prior session (recomputed_same_feed), close 1.90 - RVOL fading 18.3911x -> 17.2890x, distribution
- **CYH** - 9.2361x now vs 1.2449x on the prior session (recomputed_same_feed), close 1.22 - RVOL fading 10.4313x -> 9.2361x, distribution
- **NDAQ** - 4.3330x now vs 1.0409x on the prior session (recomputed_same_feed), close 116.93 - RVOL fading 5.5952x -> 4.3330x, distribution
- **ATEN** - 4.1069x now vs 1.1867x on the prior session (recomputed_same_feed), close 37.33 - RVOL fading 5.5912x -> 4.1069x, distribution
- **DT** - 4.3417x now vs 1.0568x on the prior session (recomputed_same_feed), close 48.98 - RVOL fading 6.2993x -> 4.3417x, distribution
- **SENS** - 4.9456x now vs 0.2554x on the prior session (recomputed_same_feed), close 11.50 - RVOL fading 6.9548x -> 4.9456x, distribution
- **LULU** - 14.0744x now vs 1.3246x on the prior session (recomputed_same_feed), close 93.65 - RVOL fading 16.4265x -> 14.0744x, distribution
- **AVAV** - 21.0345x now vs 0.5456x on the prior session (recomputed_same_feed), close 130.88 - RVOL fading 23.7285x -> 21.0345x, distribution
- **NAVN** - 20.9456x now vs 0.7058x on the prior session (recomputed_same_feed), close 33.71 - RVOL fading 23.8255x -> 20.9456x, distribution
- **CGNT** - 10.2846x now vs 1.4014x on the prior session (recomputed_same_feed), close 7.91 - RVOL fading 14.3991x -> 10.2846x, distribution
- **CHWY** - 18.4174x now vs 1.2222x on the prior session (recomputed_same_feed), close 25.41 - RVOL fading 23.0967x -> 18.4174x, distribution
- **MWH** - 16.8714x now vs 0.3298x on the prior session (recomputed_same_feed), close 27.86 - RVOL fading 21.6046x -> 16.8714x, distribution
- **DNTH** - 7.8189x now vs 0.2805x on the prior session (recomputed_same_feed), close 92.75 - RVOL fading 12.6470x -> 7.8189x, distribution
- **KVYO** - 13.0599x now vs 0.5583x on the prior session (recomputed_same_feed), close 23.64 - RVOL fading 20.7645x -> 13.0599x, distribution
- **MOD** - 25.3966x now vs 0.5665x on the prior session (recomputed_same_feed), close 252.82 - RVOL fading 33.7476x -> 25.3966x, distribution
- **ARXS** - 60.0014x now vs 1.2671x on the prior session (recomputed_same_feed), close 56.34 - RVOL fading 68.6286x -> 60.0014x, distribution
- **MAMA** - 134.6855x now vs 0.6437x on the prior session (recomputed_same_feed), close 8.80 - RVOL fading 153.8611x -> 134.6855x, distribution
- **IVA** - 85.5732x now vs 0.4084x on the prior session (recomputed_same_feed), close 0.41 - RVOL fading 118.4692x -> 85.5732x, distribution
- **MBX** - 89.2886x now vs 0.6555x on the prior session (recomputed_same_feed), close 67.97 - RVOL fading 138.1792x -> 89.2886x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 39 building against 14 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| BRKR | 1.4673 | 0.3752 | 0.0545 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LW | 1.2928 | 0.6949 | 0.3069 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALMR | 1.4040 | 0.1476 | 0.4256 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DBI | 1.3755 | 10.2024 | 0.5052 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HUBS | 1.4358 | 0.6978 | 0.5677 | ACCELERATING | 8.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ILMN | 1.3365 | 0.9958 | 0.4841 | ACCELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MPLX | 1.3361 | 0.2894 | 0.4931 | ACCELERATING | 1.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LX | 1.3871 | 1.0616 | 0.6046 | ACCELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IONS | 1.4154 | 1.0467 | 0.7507 | ACCELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CWH | 1.4162 | 1.8368 | 0.8023 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AKAM | 1.3471 | 1.4822 | 0.7511 | ACCELERATING | 3.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MTZ | 1.4030 | 0.7479 | 0.8112 | ACCELERATING | 5.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SNDK | 1.3828 | 0.6437 | 0.8164 | ACCELERATING | 19.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BHF | 1.4416 | 1.1479 | 0.9635 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAR | 1.4872 | 0.8844 | 1.0614 | ACCELERATING | 9.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FROG | 1.3373 | 1.0938 | 0.9177 | ACCELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACB | 1.4253 | 1.1455 | 1.0188 | ACCELERATING | 19.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LPG | 1.4457 | 1.6744 | 1.0493 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APPS | 1.3852 | 0.6050 | 0.9937 | ACCELERATING | 4.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EXTR | 1.4911 | 0.4097 | 1.1100 | ACCELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TOL | 1.3238 | 14.0003 | 0.9454 | ACCELERATING | 7.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRML | 1.3648 | 1.7244 | 1.0147 | ACCELERATING | 8.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ASST | 1.3777 | 0.5813 | 1.0362 | ACCELERATING | 25.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PR | 1.3701 | 0.8678 | 1.0297 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SN | 1.2916 | 0.9912 | 0.9935 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GT | 1.3228 | 0.3774 | 1.0254 | ACCELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LEU | 1.4625 | 1.6684 | 1.1772 | ACCELERATING | 12.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PD | 1.3043 | 1.1219 | 1.0234 | ACCELERATING | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CMPS | 1.4241 | 0.4291 | 1.1680 | ACCELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONDS | 1.3386 | 0.8779 | 1.0917 | ACCELERATING | 17.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NAT | 1.3771 | 1.1946 | 1.1390 | ACCELERATING | 14.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MU | 1.4608 | 0.6186 | 1.2370 | ACCELERATING | 21.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VICI | 1.3285 | 0.5306 | 1.1159 | ACCELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COIN | 1.3614 | 0.5404 | 1.1677 | ACCELERATING | 21.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UAMY | 1.4319 | 1.1908 | 1.2764 | ACCELERATING | 15.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MUU | 1.4919 | 0.6813 | 1.3393 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAI | 1.4823 | 0.7694 | 1.3366 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMRX | 1.2807 | 0.8241 | 1.1444 | ACCELERATING | 8.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRDA | 1.4780 | 1.5107 | 1.3920 | ACCELERATING | 8.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WU | 1.3324 | 0.3725 | 1.2895 | STABLE | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRCL | 1.3281 | 0.4864 | 1.2962 | STABLE | 21.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PHG | 1.3324 | 2.0775 | 1.3254 | STABLE | 28.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMCI | 1.3067 | 0.6729 | 1.3141 | STABLE | 18.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORCL | 1.3119 | 0.9494 | 1.3427 | STABLE | 27.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CIFR | 1.2899 | 0.7101 | 1.4534 | DECELERATING | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVX | 1.4968 | 0.6288 | 1.6766 | DECELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NNE | 1.2799 | 0.8801 | 1.4718 | DECELERATING | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LRMR | 1.3038 | 0.4497 | 1.5392 | DECELERATING | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CMBT | 1.4628 | 1.2476 | 1.7295 | DECELERATING | 23.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EXFY | 1.2891 | 4.4505 | 1.5807 | DECELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGNC | 1.4679 | 0.9975 | 1.7837 | DECELERATING | 23.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DBX | 1.2900 | 1.0740 | 1.6704 | DECELERATING | 25.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WFC | 1.2754 | 1.2054 | 1.6833 | DECELERATING | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MOMO | 1.4037 | 1.7921 | 1.8373 | DECELERATING | 0.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZIP | 1.3987 | 1.3349 | 1.8996 | DECELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WCBR | 1.4796 | 0.9393 | 2.0173 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MCHP | 1.4655 | 0.7831 | 2.1833 | DECELERATING | 40.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VENU | 1.4214 | 0.5709 | 2.9537 | DECELERATING | 6.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **8 entered**, **78 left**, **4 stayed**.

- entered: CELH, LAES, MOD, NUAI, OOMA, SENS, SEZL, WGS
- left: AAMI, AD, AGCO, AKAM, ALMS, ALOY, ALVO, AMC, APP, ASO, BAH, BHF, BHVN, BKV, BLDR, BLLN, BRVE, BWLP, CAKE, CHKP, CMCSA, COGT, CRL, CSIQ, CYH, CYTK, DDS, DFTX, DOCU, ETHB, ETON, FG, FLYW, FSK, HBAN, HE, HOG, IMUX, INSW, IP, LB, LCID, LEVI, LIME, LYFT, MAT, MGNX, MMYT, NNOX, NTAP, PBLS, PD, PRZO, QDEL, QNBC, RGNX, RH, RPAY, RUN, S, SAIL, SDA, SDGR, STEM, STNE, T, TRDA, UBER, UROY, USDE, UWMC, VERX, VZ, WHR, XE, XTND, ZBIO, ZIP
- stayed: CHTR, CRTO, RBLX, SMWB

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 4 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- **Tier ordering:** the tiers rank the MEASUREMENT, not the outcome. Measured over 53 sessions (2026-09-16 -> 2026-11-30), entered at the same session's close and scored against SPY over the identical window, this book's own tiers ranked the OTHER way round at T+5: **NEAR MISS +1.73% (60.5% winners) > WATCH -1.70% > ALERT -1.40%** (803 / 192 / 132 name-events). ALERT is the smallest and noisiest tier, not the best one - read a name's level together with its **rvol_trend** (ACCELERATING was better at T+5: +0.82% vs +0.57%; DECELERATING better at T+1: +0.67% vs -0.04%).
- scored by `tools/focus_rvol_score.py` in 310.8s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1086 of 1358 candidates
- unpriced names: 272 of 1358 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 95 published rows - measured_from_nasdaq 89, not_subtracted 6; 6 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **272 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
