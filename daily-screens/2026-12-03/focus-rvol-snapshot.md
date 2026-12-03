---
date: 2026-12-03
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-03
focus_dir_date: 2026-12-02
screen_data_date: 2026-12-01
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1390
wider_universe_source: focus+master+17
wider_universe_size: 1378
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
upstream: /workspace/daily-screens/2026-12-02/focus.md
names_unpriced: 251
published_rows: 92
selectivity: broad_tape
universe_median_rvol: 0.7723
universe_p90_rvol: 2.401
universe_share_ge_1_5_pct: 19.58
universe_crossings: 164
---

# Focus RVOL snapshot - 2026-12-03 09:45 ET (cron #07)

## TL;DR
- **1139 of 1390** names scored (12 focus + 1378 wider union); **92 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 28 of 92 published** (64 Liquid); **57 near misses**; **19 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **19.58% of the 1139 scored names cleared the 1.5x bar** (median 0.7723x, p90 2.401x) and there were **164 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: RMBS (ACCELERATING), URGN (ACCELERATING), ATEN (ACCELERATING), ZCSH (ACCELERATING), ABTC (ACCELERATING), NTSK (ACCELERATING), QTUP (ACCELERATING), LAES (ACCELERATING), HUT (DECELERATING), LSCC (DECELERATING), ARQQ (DECELERATING), HRL (DECELERATING), QNT (DECELERATING), SILC (DECELERATING), VSXY (DECELERATING), DCH (DECELERATING), QNC (DECELERATING), BLBD (DECELERATING), JMKE (DECELERATING).** **8 are still building and 11 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **20 building vs 26 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1378 names from focus+master+17
- scored: 1139; unscored: 251; published rows: 92
- **the scored universe's distribution** (the context for every count below): median 0.7723x, p75 1.2589x, p90 2.401x, p99 15.1051x; 24.58% at or above 1.275x, **19.58% at or above 1.5x**, 12.82% at or above 2x, 7.37% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABTC | 4.53 | 0.617 | 3.5774 | 2.7633 | 0.2624 | ACCELERATING | 1.2845 | recomputed_same_feed | 1.4702 | 14.64 | RVOL Required | ALERT | 247498 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FAC | 4.70 | 0.207 | 2.0281 | 2.6733 | 0.1450 | DECELERATING | 7.9657 | recomputed_same_feed | 9.3709 | 17.64 | RVOL Required | WATCH | 12535 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HUT | 66.06 | 0.129 | 1.5543 | 1.6273 | 0.0798 | DECELERATING | 1.0180 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 285126 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FCEL | 11.01 | 0.123 | 1.1981 | 1.2319 | 0.0693 | STABLE | 1.6180 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 167922 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MTZ | 197.23 | 0.0457 | 1.1033 | 0.7825 | 0.0172 | ACCELERATING | 1.6702 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 7674 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CBRS | 122.66 | 0.102 | 0.6860 | 0.6494 | 0.0602 | STABLE | 0.6653 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 372075 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FRVO | 11.99 | 0.0512 | 0.6689 | 0.4977 | 0.0205 | ACCELERATING | 1.5864 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 51045 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BE | 228.15 | 0.119 | 0.6219 | 0.7144 | 0.0869 | DECELERATING | 1.0175 | recomputed_same_feed | 0.9919 | 2.48 | Liquid | WATCH | 1204616 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AEHR | 55.40 | 0.106 | 0.5865 | 0.6353 | 0.0752 | STABLE | 0.6697 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 104847 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SLS | 16.14 | 0.0804 | 0.4401 | 0.2882 | 0.0374 | ACCELERATING | 0.2814 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 150074 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BLBD | 43.87 | 2.47 | 92.3407 | 109.1843 | 1.4879 | DECELERATING | 1.3121 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 175454 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JMKE | 18.99 | 2.59 | 61.6542 | 123.8256 | 2.5605 | DECELERATING | 0.7713 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6810623 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRFS | 6.95 | 2.44 | 58.4722 | 83.2870 | 2.3874 | DECELERATING | 4.7743 | recomputed_same_feed | 8.8951 | 86.31 | RVOL Required | WATCH | 3628525 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VSXY | 76.19 | 1.21 | 29.3108 | 40.9474 | 0.8512 | DECELERATING | 1.2894 | recomputed_same_feed | 1.4874 | 23.90 | RVOL Required | ALERT | 959195 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| URGN | 31.84 | 0.422 | 18.5829 | 14.7733 | 0.1689 | ACCELERATING | 0.1808 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 115652 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LSCC | 142.99 | 0.591 | 18.3984 | 19.5878 | 0.3314 | DECELERATING | 1.1917 | recomputed_same_feed | 1.2909 | 8.33 | RVOL Required | ALERT | 330324 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QTUP | 11.24 | 1.85 | 17.2252 | 17.0281 | 1.1493 | ACCELERATING | 0.2579 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BBW | 18.80 | 1.08 | 16.9872 | 13.9690 | 0.4959 | ACCELERATING | 3.4157 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 169061 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNC | 1.66 | 2.36 | 16.2302 | 32.8564 | 1.7848 | DECELERATING | 0.6816 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1726623 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RMBS | 87.01 | 0.714 | 16.1522 | 11.5310 | 0.3479 | ACCELERATING | 0.5140 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 252462 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARQQ | 22.97 | 2.14 | 15.7811 | 17.2680 | 1.6373 | DECELERATING | 0.3393 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1324559 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HRL | 19.09 | 0.504 | 15.1051 | 16.9053 | 0.2965 | DECELERATING | 0.7201 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1162154 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SILC | 35.94 | 0.932 | 14.6971 | 20.3836 | 0.6632 | DECELERATING | 0.1477 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 96849 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DCH | 4.30 | 0.403 | 13.8386 | 29.0649 | 0.3945 | DECELERATING | 0.5273 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 100 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNT | 47.17 | 0.785 | 11.4965 | 13.8761 | 0.6039 | DECELERATING | 0.3461 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 868663 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UNF | 208.20 | 0.356 | 11.1983 | 5.4564 | 0.0806 | ACCELERATING | 5.4207 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 9476 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNDK | 97.02 | 0.244 | 10.6711 | 11.2147 | 0.1691 | DECELERATING | 6.4094 | recomputed_same_feed | 6.5358 | 1.97 | RVOL Required | WATCH | 11264336 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BOX | 48.90 | 0.625 | 10.4309 | 20.0757 | 0.6086 | DECELERATING | 4.8538 | recomputed_same_feed | 5.8910 | 29.75 | RVOL Required | WATCH | 1812130 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ATEN | 34.94 | 0.477 | 9.5345 | 7.5760 | 0.2355 | ACCELERATING | 0.5317 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 156789 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 3.66 | 2.16 | 9.4534 | 9.2845 | 1.7980 | ACCELERATING | 0.5483 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 55995411 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FIVE | 222.44 | 0.415 | 8.9997 | 10.5547 | 0.2444 | DECELERATING | 1.9973 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 75869 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ZCSH | 22.83 | 1.07 | 8.0348 | 6.3036 | 0.6248 | ACCELERATING | 0.6354 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NTSK | 35.22 | 0.57 | 7.8090 | 7.3214 | 0.2873 | ACCELERATING | 0.8085 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 597432 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DLX | 20.83 | 0.284 | 7.7046 | 6.4523 | 0.1628 | ACCELERATING | 2.6385 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 5437 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNOW | 291.92 | 0.597 | 7.5786 | 7.9880 | 0.3993 | DECELERATING | 1.8945 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1003531 | measured_from_nasdaq | 2026-12-03 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1390
- focus roster size: 12
- wider universe size: 1378
- scored: 1139; unpriced: 251; published rows: 92
- Required count: 28 (of 92 published)
- Liquid count: 64
- NEAR MISS count: 57 (20 building, 26 fading)
- alert count: 19 (8 building, 11 fading)
- crossings: 19 published; **164 across all 1139 scored names**
- universe distribution: median 0.7723x, p90 2.401x; 19.58% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **RMBS** - 16.1522x now vs 0.5140x on the prior session (recomputed_same_feed), close 87.01 - RVOL building 11.5310x -> 16.1522x, accumulation
- **URGN** - 18.5829x now vs 0.1808x on the prior session (recomputed_same_feed), close 31.84 - RVOL building 14.7733x -> 18.5829x, accumulation
- **ATEN** - 9.5345x now vs 0.5317x on the prior session (recomputed_same_feed), close 34.94 - RVOL building 7.5760x -> 9.5345x, accumulation
- **ZCSH** - 8.0348x now vs 0.6354x on the prior session (recomputed_same_feed), close 22.83 - RVOL building 6.3036x -> 8.0348x, accumulation
- **ABTC** - 3.5774x now vs 1.2845x on the prior session (recomputed_same_feed), close 4.53 - RVOL building 2.7633x -> 3.5774x, accumulation
- **NTSK** - 7.8090x now vs 0.8085x on the prior session (recomputed_same_feed), close 35.22 - RVOL building 7.3214x -> 7.8090x, accumulation
- **QTUP** - 17.2252x now vs 0.2579x on the prior session (recomputed_same_feed), close 11.24 - RVOL building 17.0281x -> 17.2252x, accumulation
- **LAES** - 9.4534x now vs 0.5483x on the prior session (recomputed_same_feed), close 3.66 - RVOL building 9.2845x -> 9.4534x, accumulation
- **HUT** - 1.5543x now vs 1.0180x on the prior session (recomputed_same_feed), close 66.06 - RVOL fading 1.6273x -> 1.5543x, distribution
- **LSCC** - 18.3984x now vs 1.1917x on the prior session (recomputed_same_feed), close 142.99 - RVOL fading 19.5878x -> 18.3984x, distribution
- **ARQQ** - 15.7811x now vs 0.3393x on the prior session (recomputed_same_feed), close 22.97 - RVOL fading 17.2680x -> 15.7811x, distribution
- **HRL** - 15.1051x now vs 0.7201x on the prior session (recomputed_same_feed), close 19.09 - RVOL fading 16.9053x -> 15.1051x, distribution
- **QNT** - 11.4965x now vs 0.3461x on the prior session (recomputed_same_feed), close 47.17 - RVOL fading 13.8761x -> 11.4965x, distribution
- **SILC** - 14.6971x now vs 0.1477x on the prior session (recomputed_same_feed), close 35.94 - RVOL fading 20.3836x -> 14.6971x, distribution
- **VSXY** - 29.3108x now vs 1.2894x on the prior session (recomputed_same_feed), close 76.19 - RVOL fading 40.9474x -> 29.3108x, distribution
- **DCH** - 13.8386x now vs 0.5273x on the prior session (recomputed_same_feed), close 4.30 - RVOL fading 29.0649x -> 13.8386x, distribution
- **QNC** - 16.2302x now vs 0.6816x on the prior session (recomputed_same_feed), close 1.66 - RVOL fading 32.8564x -> 16.2302x, distribution
- **BLBD** - 92.3407x now vs 1.3121x on the prior session (recomputed_same_feed), close 43.87 - RVOL fading 109.1843x -> 92.3407x, distribution
- **JMKE** - 61.6542x now vs 0.7713x on the prior session (recomputed_same_feed), close 18.99 - RVOL fading 123.8256x -> 61.6542x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 20 building against 26 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| PRCT | 1.3813 | 1.8614 | 0.2605 | ACCELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NEOG | 1.4297 | n/a | 0.5837 | ACCELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DISK | 1.3711 | 0.9054 | 0.5874 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSTS | 1.3304 | 4.9558 | 0.6546 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CGNX | 1.4397 | 0.6615 | 0.7771 | ACCELERATING | 2.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KGS | 1.3718 | 0.2852 | 0.7483 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LIME | 1.4242 | 0.2246 | 0.8247 | ACCELERATING | 1.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WPP | 1.4953 | 0.8419 | 0.9779 | ACCELERATING | 12.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| B | 1.3497 | 0.9168 | 0.8452 | ACCELERATING | 25.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIG | 1.3587 | 0.8529 | 0.8650 | ACCELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STRO | 1.4037 | n/a | 0.9623 | ACCELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIVN | 1.3617 | 1.1483 | 0.9838 | ACCELERATING | 10.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SSRM | 1.3321 | 0.5217 | 0.9601 | ACCELERATING | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BKNG | 1.3246 | 0.5607 | 1.0153 | ACCELERATING | 2.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LAW | 1.4162 | 1.4277 | 1.1162 | ACCELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTAN | 1.3942 | 1.0972 | 1.1093 | ACCELERATING | 0.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BULL | 1.3701 | 0.6023 | 1.1579 | ACCELERATING | 21.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CERT | 1.3146 | 2.5715 | 1.1505 | ACCELERATING | 5.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LAR | 1.3404 | 1.6782 | 1.1998 | ACCELERATING | 9.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LYFT | 1.4115 | 0.6456 | 1.3433 | ACCELERATING | 5.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DAN | 1.4965 | n/a | 1.4492 | STABLE | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BWXT | 1.4301 | 0.9840 | 1.3924 | STABLE | 6.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| F | 1.4196 | 1.3063 | 1.3856 | STABLE | 17.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TCOM | 1.3012 | 3.1584 | 1.2673 | STABLE | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AFRM | 1.3994 | 1.4082 | 1.3672 | STABLE | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARGX | 1.3080 | 7.5837 | 1.2921 | STABLE | 9.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PTEN | 1.4207 | 0.5713 | 1.4197 | STABLE | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTAP | 1.4851 | 4.1849 | 1.4877 | STABLE | 20.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAR | 1.3413 | 1.0964 | 1.3551 | STABLE | 23.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COHU | 1.4164 | 0.6455 | 1.4450 | STABLE | 13.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WFC | 1.4432 | 1.8904 | 1.4778 | STABLE | 10.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PWR | 1.2822 | 1.2341 | 1.3332 | DECELERATING | 6.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TXG | 1.3240 | 0.5562 | 1.3970 | DECELERATING | 2.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETD | 1.3746 | 0.2732 | 1.4496 | DECELERATING | 1.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLI | 1.3421 | 1.1338 | 1.4177 | DECELERATING | 14.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HL | 1.2938 | 1.0054 | 1.3726 | DECELERATING | 25.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALT | 1.3615 | 0.4345 | 1.4494 | DECELERATING | 19.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SSMR | 1.3490 | 0.4443 | 1.4399 | DECELERATING | 7.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UMAC | 1.2787 | 2.7263 | 1.3705 | DECELERATING | 21.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAS | 1.3947 | 1.3013 | 1.5364 | DECELERATING | 25.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTDR | 1.3877 | 0.4695 | 1.5354 | DECELERATING | 27.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NIO | 1.4847 | 0.8757 | 1.6917 | DECELERATING | 24.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KRMN | 1.2893 | 0.8452 | 1.5135 | DECELERATING | 5.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CELH | 1.4211 | 1.1123 | 1.6547 | DECELERATING | 15.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IRWD | 1.2795 | 4.5851 | 1.5515 | DECELERATING | 6.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MMYT | 1.3027 | 0.4995 | 1.5982 | DECELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VRDN | 1.3334 | 0.3878 | 1.7118 | DECELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PAYC | 1.3993 | 1.4959 | 1.7873 | DECELERATING | 30.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TXN | 1.3110 | 0.3849 | 1.7029 | DECELERATING | 31.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALGM | 1.4054 | 1.7102 | 1.8377 | DECELERATING | 15.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QSR | 1.3781 | 1.9361 | 1.8190 | DECELERATING | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TASK | 1.3116 | n/a | 1.8642 | DECELERATING | 16.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IMRX | 1.4098 | 0.4043 | 1.9952 | DECELERATING | 17.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IDXX | 1.4906 | 0.3796 | 2.1554 | DECELERATING | 34.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VNDA | 1.4505 | 0.9942 | 2.2499 | DECELERATING | 33.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OGG | 1.4643 | 0.5027 | 2.4164 | DECELERATING | 5.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACDC | 1.3445 | 1.2962 | 2.7347 | DECELERATING | 36.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **7 entered**, **91 left**, **3 stayed**.

- entered: AEHR, CBRS, FCEL, FRVO, HUT, MTZ, SLS
- left: AAL, ABSI, ADMA, ADT, AFRM, AGLT, ALM, ALMR, ALNT, AMPX, APP, ARGX, ARRY, ASPI, BBOT, BCSF, BOX, BTDR, CELH, CHPT, CORT, CRNC, CTVA, CVNA, DAVA, DBVT, DNTH, DRH, EBAY, ELF, ELVR, EMR, FENC, GILD, GILT, GLAS, GO, GRFS, GRND, GTLB, HGV, HLN, HONA, IAM, JBHT, LFTO, LII, LIND, LITE, LNG, LSCC, M, MDB, MNPR, MOH, MSFT, NAK, NCLH, NCNO, NESR, NN, NP, NWL, OKTA, PALI, PCG, PLTK, POET, PR, PRLD, PRQR, REMX, RGEN, RKT, RXRX, SANM, SG, SHAZ, SIG, SMMT, SNDK, STUB, TEAM, TLRY, UNCY, VOYG, VSAT, VSXY, WLK, XPEV, XRAY
- stayed: ABTC, BE, FAC

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 3 of 10 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 246.9s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1139 of 1390 candidates
- unpriced names: 251 of 1390 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 92 published rows - measured_from_nasdaq 89, not_subtracted 3; 3 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **251 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
