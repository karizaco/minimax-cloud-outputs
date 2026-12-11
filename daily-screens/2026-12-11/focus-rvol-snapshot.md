---
date: 2026-12-11
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-11
focus_dir_date: 2026-12-10
screen_data_date: 2026-12-09
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 908
wider_universe_source: focus+master+17
wider_universe_size: 896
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
upstream: /workspace/daily-screens/2026-12-10/focus.md
names_unpriced: 102
published_rows: 84
selectivity: broad_tape
universe_median_rvol: 0.7765
universe_p90_rvol: 2.052
universe_share_ge_1_5_pct: 17.25
universe_crossings: 101
---

# Focus RVOL snapshot - 2026-12-11 09:45 ET (cron #07)

## TL;DR
- **806 of 908** names scored (12 focus + 896 wider union); **84 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 30 of 84 published** (54 Liquid); **47 near misses**; **20 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **17.25% of the 806 scored names cleared the 1.5x bar** (median 0.7765x, p90 2.052x) and there were **101 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: VALE (ACCELERATING), TKC (ACCELERATING), DVN (ACCELERATING), SUN (ACCELERATING), UAL (ACCELERATING), MBX (ACCELERATING), ALK (ACCELERATING), CIFR (ACCELERATING), FLEX (ACCELERATING), DNTH (ACCELERATING), CHWY (DECELERATING), YOU (DECELERATING), HUBG (DECELERATING), PR (DECELERATING), LUV (DECELERATING), LTM (DECELERATING), GME (DECELERATING), ROCK (DECELERATING), HOS (DECELERATING), CORT (DECELERATING).** **10 are still building and 10 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **17 building vs 25 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 896 names from focus+master+17
- scored: 806; unscored: 102; published rows: 84
- **the scored universe's distribution** (the context for every count below): median 0.7765x, p75 1.2187x, p90 2.052x, p99 6.369x; 23.08% at or above 1.275x, **17.25% at or above 1.5x**, 10.55% at or above 2x, 4.84% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VKTX | 40.50 | 0.222 | 4.7211 | 4.7251 | 0.1292 | STABLE | 1.5888 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 135503 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MBX | 82.04 | 0.451 | 3.0809 | 2.7186 | 0.2880 | ACCELERATING | 1.2110 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 210752 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHWY | 25.75 | 0.24 | 2.5397 | 2.6448 | 0.1472 | DECELERATING | 1.1148 | recomputed_same_feed | 1.2940 | 16.11 | RVOL Required | ALERT | 799919 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DNTH | 97.65 | 0.234 | 2.5303 | 2.3811 | 0.1214 | ACCELERATING | 0.6133 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 13897 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CIFR | 7.38 | 0.152 | 1.7679 | 1.5234 | 0.0751 | ACCELERATING | 1.2519 | recomputed_same_feed | 1.3831 | 10.53 | RVOL Required | ALERT | 1641845 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NAVN | 31.39 | 0.121 | 1.1562 | 0.8200 | 0.0555 | ACCELERATING | 3.0950 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 12232 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MARA | 4.93 | 0.134 | 1.0982 | 1.2866 | 0.0968 | DECELERATING | 0.7899 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 1482942 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CLSK | 4.91 | 0.0777 | 0.8553 | 0.7314 | 0.0420 | ACCELERATING | 0.8218 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 460012 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FRVO | 11.66 | 0.0287 | 0.4635 | 0.5079 | 0.0155 | STABLE | 0.8323 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 17748 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVAV | 138.15 | 0.0526 | 0.4141 | 0.3475 | 0.0287 | ACCELERATING | 1.7408 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 14733 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MOD | 253.31 | 0.0779 | 0.3566 | 0.3109 | 0.0487 | STABLE | 0.7302 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 125273 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BTDR | 3.30 | 0.0271 | 0.2575 | 0.2727 | 0.0169 | STABLE | 0.6483 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 106570 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CORT | 75.61 | 0.416 | 17.3163 | 29.2657 | 0.3096 | DECELERATING | 0.7456 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 181704 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SARO | 29.34 | 0.712 | 16.0121 | 25.2234 | 0.7043 | DECELERATING | 8.5033 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 3986764 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GME | 22.22 | 1.08 | 11.0507 | 12.7917 | 0.7838 | DECELERATING | 0.3179 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2208920 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RH | 74.75 | 0.612 | 9.5539 | 13.6995 | 0.4643 | DECELERATING | 2.2928 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 320043 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HBAN | 12.94 | 0.427 | 9.3075 | 7.0632 | 0.1745 | ACCELERATING | 1.9889 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 376832 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TKC | 3.83 | 0.747 | 8.7962 | 6.7679 | 0.3068 | ACCELERATING | 0.5093 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 78395 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SUN | 64.82 | 0.153 | 7.0148 | 6.4332 | 0.0897 | ACCELERATING | 0.7411 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PL | 10.73 | 0.431 | 6.9116 | 8.0451 | 0.3186 | DECELERATING | 2.7339 | recomputed_same_feed | 4.2236 | 54.74 | RVOL Required | WATCH | 1831702 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KODK | 8.52 | 0.244 | 6.3690 | 4.9624 | 0.1303 | ACCELERATING | 3.6107 | recomputed_same_feed | 3.9568 | 9.74 | RVOL Required | WATCH | 40848 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALMS | 3.60 | 0.207 | 6.0440 | 4.1706 | 0.0935 | ACCELERATING | 2.4034 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 3584 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DVN | 40.93 | 0.213 | 5.0302 | 3.9220 | 0.0744 | ACCELERATING | 0.8800 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 32661 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LTM | 51.84 | 0.323 | 4.9820 | 6.6503 | 0.2219 | DECELERATING | 1.4139 | recomputed_same_feed | 1.4082 | -0.40 | RVOL Required | ALERT | 13092 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ROCK | 28.52 | 0.14 | 4.9480 | 6.9143 | 0.1106 | DECELERATING | 0.5097 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 23699 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VSEC | 178.87 | 0.206 | 4.9402 | 4.8365 | 0.1303 | ACCELERATING | 2.7110 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HOS | 5.60 | 0.157 | 4.9224 | 9.4464 | 0.1360 | DECELERATING | 0.9567 | recomputed_same_feed | 1.4513 | 10.60 | RVOL Required | ALERT | 563703 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VALE | 10.13 | 0.438 | 4.7607 | 2.5121 | 0.1425 | ACCELERATING | 0.5521 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 348569 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALK | 37.84 | 0.207 | 4.7599 | 4.4499 | 0.1132 | ACCELERATING | 0.6662 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 38032 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HUBG | 19.97 | 0.0553 | 4.5523 | 5.1100 | 0.0370 | DECELERATING | 0.6568 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8176 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LUV | 43.71 | 0.125 | 4.5396 | 6.0965 | 0.0795 | DECELERATING | 0.9204 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 66299 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MEI | 5.12 | 0.493 | 4.5221 | 3.3411 | 0.1904 | ACCELERATING | 12.2046 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 91003 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LOVE | 6.07 | 0.538 | 4.0915 | 1.9837 | 0.1551 | ACCELERATING | 29.5112 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 37646 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| YOU | 51.56 | 0.125 | 4.0238 | 4.5739 | 0.0622 | DECELERATING | 0.7688 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 810 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UAL | 109.12 | 0.219 | 3.8994 | 3.4473 | 0.1103 | ACCELERATING | 0.8759 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 140449 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLEX | 68.56 | 0.162 | 3.8580 | 3.6416 | 0.0827 | ACCELERATING | 0.3987 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 70217 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PR | 19.80 | 0.109 | 3.8404 | 4.9931 | 0.0612 | DECELERATING | 1.2419 | recomputed_same_feed | 1.4135 | 13.77 | RVOL Required | ALERT | 25599 | measured_from_nasdaq | 2026-12-11 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 908
- focus roster size: 12
- wider universe size: 896
- scored: 806; unpriced: 102; published rows: 84
- Required count: 30 (of 84 published)
- Liquid count: 54
- NEAR MISS count: 47 (17 building, 25 fading)
- alert count: 20 (10 building, 10 fading)
- crossings: 20 published; **101 across all 806 scored names**
- universe distribution: median 0.7765x, p90 2.052x; 17.25% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **VALE** - 4.7607x now vs 0.5521x on the prior session (recomputed_same_feed), close 10.13 - RVOL building 2.5121x -> 4.7607x, accumulation
- **TKC** - 8.7962x now vs 0.5093x on the prior session (recomputed_same_feed), close 3.83 - RVOL building 6.7679x -> 8.7962x, accumulation
- **DVN** - 5.0302x now vs 0.8800x on the prior session (recomputed_same_feed), close 40.93 - RVOL building 3.9220x -> 5.0302x, accumulation
- **SUN** - 7.0148x now vs 0.7411x on the prior session (recomputed_same_feed), close 64.82 - RVOL building 6.4332x -> 7.0148x, accumulation
- **UAL** - 3.8994x now vs 0.8759x on the prior session (recomputed_same_feed), close 109.12 - RVOL building 3.4473x -> 3.8994x, accumulation
- **MBX** - 3.0809x now vs 1.2110x on the prior session (recomputed_same_feed), close 82.04 - RVOL building 2.7186x -> 3.0809x, accumulation
- **ALK** - 4.7599x now vs 0.6662x on the prior session (recomputed_same_feed), close 37.84 - RVOL building 4.4499x -> 4.7599x, accumulation
- **CIFR** - 1.7679x now vs 1.2519x on the prior session (recomputed_same_feed), close 7.38 - RVOL building 1.5234x -> 1.7679x, accumulation
- **FLEX** - 3.8580x now vs 0.3987x on the prior session (recomputed_same_feed), close 68.56 - RVOL building 3.6416x -> 3.8580x, accumulation
- **DNTH** - 2.5303x now vs 0.6133x on the prior session (recomputed_same_feed), close 97.65 - RVOL building 2.3811x -> 2.5303x, accumulation
- **CHWY** - 2.5397x now vs 1.1148x on the prior session (recomputed_same_feed), close 25.75 - RVOL fading 2.6448x -> 2.5397x, distribution
- **YOU** - 4.0238x now vs 0.7688x on the prior session (recomputed_same_feed), close 51.56 - RVOL fading 4.5739x -> 4.0238x, distribution
- **HUBG** - 4.5523x now vs 0.6568x on the prior session (recomputed_same_feed), close 19.97 - RVOL fading 5.1100x -> 4.5523x, distribution
- **PR** - 3.8404x now vs 1.2419x on the prior session (recomputed_same_feed), close 19.80 - RVOL fading 4.9931x -> 3.8404x, distribution
- **LUV** - 4.5396x now vs 0.9204x on the prior session (recomputed_same_feed), close 43.71 - RVOL fading 6.0965x -> 4.5396x, distribution
- **LTM** - 4.9820x now vs 1.4139x on the prior session (recomputed_same_feed), close 51.84 - RVOL fading 6.6503x -> 4.9820x, distribution
- **GME** - 11.0507x now vs 0.3179x on the prior session (recomputed_same_feed), close 22.22 - RVOL fading 12.7917x -> 11.0507x, distribution
- **ROCK** - 4.9480x now vs 0.5097x on the prior session (recomputed_same_feed), close 28.52 - RVOL fading 6.9143x -> 4.9480x, distribution
- **HOS** - 4.9224x now vs 0.9567x on the prior session (recomputed_same_feed), close 5.60 - RVOL fading 9.4464x -> 4.9224x, distribution
- **CORT** - 17.3163x now vs 0.7456x on the prior session (recomputed_same_feed), close 75.61 - RVOL fading 29.2657x -> 17.3163x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 17 building against 25 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| SKYW | 1.3515 | 0.9474 | 0.6632 | ACCELERATING | 13.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LEU | 1.3804 | 0.7602 | 0.7042 | ACCELERATING | 7.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| POWL | 1.3747 | 2.6453 | 0.7977 | ACCELERATING | 6.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INFY | 1.3393 | 0.9537 | 0.8118 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IESC | 1.3664 | 0.6095 | 0.8711 | ACCELERATING | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PBR | 1.4531 | 1.0625 | 0.9816 | ACCELERATING | 10.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HUT | 1.2914 | 0.7033 | 0.8685 | ACCELERATING | 8.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRIP | 1.3105 | 0.5967 | 0.9930 | ACCELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PRCH | 1.3662 | 2.0479 | 1.0545 | ACCELERATING | 5.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RUM | 1.4141 | 0.5694 | 1.1129 | ACCELERATING | 5.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FITB | 1.3712 | 1.1059 | 1.1011 | ACCELERATING | 3.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RIVN | 1.4444 | 2.7016 | 1.2123 | ACCELERATING | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BYND | 1.3962 | 1.0335 | 1.2230 | ACCELERATING | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FHN | 1.3575 | 1.9161 | 1.2150 | ACCELERATING | 4.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AXGN | 1.3499 | 1.2520 | 1.2253 | ACCELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XPEV | 1.3947 | 2.2587 | 1.3158 | ACCELERATING | 14.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VRA | 1.3829 | 22.6670 | 1.3262 | ACCELERATING | 9.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMPL | 1.4013 | 1.0921 | 1.3630 | STABLE | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SITM | 1.4435 | 1.2159 | 1.4250 | STABLE | 14.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RIG | 1.2882 | 0.8268 | 1.2727 | STABLE | 8.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MUX | 1.3926 | 0.4745 | 1.3798 | STABLE | 8.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NET | 1.3292 | 0.9286 | 1.3622 | STABLE | 15.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| C | 1.3046 | 0.7452 | 1.3597 | DECELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PAAS | 1.2860 | 0.7310 | 1.3447 | DECELERATING | 13.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STLA | 1.3526 | 0.7559 | 1.4222 | DECELERATING | 28.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEY | 1.3151 | 0.8393 | 1.3847 | DECELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LCID | 1.4969 | 1.0984 | 1.5754 | DECELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USB | 1.4010 | 0.5500 | 1.4870 | DECELERATING | 14.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRMD | 1.3184 | 0.7638 | 1.4141 | DECELERATING | 16.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVI | 1.4074 | 0.5894 | 1.5169 | DECELERATING | 15.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PAYP | 1.3458 | 0.6860 | 1.4637 | DECELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTLA | 1.3944 | 0.9360 | 1.5155 | DECELERATING | 8.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EYE | 1.4311 | 1.2247 | 1.6026 | DECELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADBT | 1.3018 | n/a | 1.4833 | DECELERATING | 44.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UEC | 1.4247 | 3.6472 | 1.6215 | DECELERATING | 9.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TFPM | 1.4032 | 0.5836 | 1.6649 | DECELERATING | 32.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RBLX | 1.3406 | 0.9664 | 1.6127 | DECELERATING | 27.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSNT | 1.3146 | 0.9701 | 1.5909 | DECELERATING | 5.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UMC | 1.2828 | 0.6175 | 1.5618 | DECELERATING | 11.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TME | 1.3015 | 0.6575 | 1.6387 | DECELERATING | 6.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLF | 1.3856 | 1.1537 | 1.7288 | DECELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SA | 1.3656 | 0.6318 | 1.7880 | DECELERATING | 34.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XERS | 1.4147 | 0.5854 | 1.9349 | DECELERATING | 6.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONTO | 1.3144 | 1.0859 | 1.8749 | DECELERATING | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FMC | 1.3136 | 0.6898 | 1.9701 | DECELERATING | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TWST | 1.3136 | 0.9738 | 1.9904 | DECELERATING | 6.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OLN | 1.2905 | 0.9134 | 2.1626 | DECELERATING | 5.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous SWEEP's focus roster (the 2026-12-10 sweep's own `focus.csv`): **0 entered**, **0 left**, **12 stayed**.

- entered: none
- left: none
- stayed: AVAV, BTDR, CHWY, CIFR, CLSK, DNTH, FRVO, MARA, MBX, MOD, NAVN, VKTX

The two rosters are identical this session, which makes the recompute argument sharper, not weaker: only **2 of today's 12** roster names (CHWY, CIFR) were in the previous session's PUBLISHED snapshot CSV, so a published prior value would be `n/a` on the other 10 rows and the alert tier would be silently dead again. Every prior reading in this artifact is RECOMPUTED on the same feed and the same TradingView denominator as today's reading.

## Method
- scored by `tools/focus_rvol_score.py` in 161.6s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 806 of 908 candidates
- unpriced names: 102 of 908 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 84 published rows - measured_from_nasdaq 82, not_subtracted 2; 2 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **The wider union is NARROWER than usual.** cron #17's 2026-12-10 settled board (`us-stocks-in-play/2026-12-10-candidates.csv`) is not published upstream, so only its OPEN board contributed (303 names) alongside the focus roster (12) and the sweep's master list (743) - 908 candidates against the ~1,350 this union usually holds. A name that moved on 2026-12-10 without appearing on the OPEN board is absent from this screen.
- **102 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
