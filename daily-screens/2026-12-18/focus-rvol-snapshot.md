---
date: 2026-12-18
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-18
focus_dir_date: 2026-12-17
screen_data_date: 2026-12-16
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1955
wider_universe_source: focus+master+17
wider_universe_size: 1943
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
pm_source_status: not_subtracted
cross_check_source: same_series_truncated
status: ok
upstream: /workspace/daily-screens/2026-12-17/focus.md
names_unpriced: 467
published_rows: 154
selectivity: broad_tape
universe_median_rvol: 1.2937
universe_p90_rvol: 3.794
universe_share_ge_1_5_pct: 42.88
universe_crossings: 406
---

# Focus RVOL snapshot - 2026-12-18 09:45 ET (cron #07)

## TL;DR
- **1488 of 1955** names scored (12 focus + 1943 wider union); **154 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band). **11 of the 12 focus names priced - WOR had no session bars and is reported as unpriced, not as a zero.**
- **Required: 28 of 154 published** (126 Liquid); **118 near misses**; **14 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **42.88% of the 1488 scored names cleared the 1.5x bar** (median 1.2937x, p90 3.794x) and there were **406 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: AADX (ACCELERATING), BB (ACCELERATING), CCL (DECELERATING), MNST (DECELERATING), MNKD (DECELERATING), KN (DECELERATING), WGO (DECELERATING), DGXX (DECELERATING), VICI (DECELERATING), SYY (DECELERATING), PM (DECELERATING), KMI (DECELERATING), OKE (DECELERATING), ARKO (DECELERATING).** **2 are still building and 12 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **36 building vs 76 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names - **11 priced, 1 unpriced (WOR)**: WOR had no regular-session bars in the fetched window, so it is reported here and excluded from every count rather than published as a zero
- wider union: 1943 names from focus+master+17
- scored: 1488; unscored: 467; published rows: 154
- **the scored universe's distribution** (the context for every count below): median 1.2937x, p75 2.3115x, p90 3.794x, p99 8.8943x; 50.81% at or above 1.275x, **42.88% at or above 1.5x**, 30.65% at or above 2x, 15.79% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TXG | 72.43 | 0.103 | 2.7438 | 3.0871 | 0.0612 | DECELERATING | 4.2623 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHAZ | 32.39 | 0.202 | 1.8427 | 1.3469 | 0.0995 | ACCELERATING | 1.8186 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ICHR | 32.78 | 0.108 | 1.6904 | 1.8737 | 0.0772 | DECELERATING | 4.2799 | recomputed_same_feed | 5.1158 | 19.53 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALKS | 69.16 | 0.077 | 1.2497 | 2.0086 | 0.0710 | DECELERATING | 1.1762 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLNC | 6.22 | 0.111 | 1.2360 | 1.2160 | 0.0772 | STABLE | 2.3362 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FRVO | 18.19 | 0.0591 | 0.8836 | 1.0655 | 0.0405 | DECELERATING | 2.5251 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBL | 316.69 | 0.0801 | 0.8762 | 0.8277 | 0.0521 | STABLE | 2.6330 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CBRS | 144.29 | 0.113 | 0.8454 | 0.9189 | 0.0698 | DECELERATING | 1.7907 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EXK | 8.18 | 0.0732 | 0.5791 | 0.4202 | 0.0280 | ACCELERATING | 1.0472 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XENE | 55.99 | 0.0595 | 0.4930 | 0.5862 | 0.0507 | DECELERATING | 0.9057 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ORKA | 116.82 | 0.0494 | 0.4487 | 0.6995 | 0.0441 | DECELERATING | 0.3196 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ARKO | 3.23 | 0.43 | 23.2241 | 36.0763 | 0.4065 | DECELERATING | 1.3187 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DGXX | 2.57 | 2.16 | 22.4156 | 26.5711 | 1.5571 | DECELERATING | 1.4004 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVO | 11.45 | 0.352 | 16.7979 | 20.9169 | 0.3231 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GOOGN | 41.19 | 0.395 | 13.8565 | 11.4735 | 0.2009 | ACCELERATING | 4.8534 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WGO | 22.19 | 0.281 | 13.5868 | 17.5676 | 0.2343 | DECELERATING | 1.3218 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UPB | 2.13 | 0.224 | 12.0207 | 11.0994 | 0.1308 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NP | 29.61 | 0.507 | 11.9714 | 20.2345 | 0.5042 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WBI | 30.70 | 0.225 | 11.3856 | 1.7476 | 0.0224 | ACCELERATING | 2.9663 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SYY | 77.12 | 0.268 | 11.0311 | 16.5465 | 0.2347 | DECELERATING | 1.2726 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LVS | 35.27 | 0.255 | 9.5821 | 15.0687 | 0.2409 | DECELERATING | 2.3983 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARTY | 56.89 | 0.796 | 9.4833 | 14.9044 | 0.6274 | DECELERATING | 2.3553 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VICI | 23.65 | 0.407 | 9.4702 | 13.6404 | 0.3986 | DECELERATING | 1.2601 | recomputed_same_feed | 1.3022 | 9.38 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EXTR | 33.71 | 0.251 | 9.4108 | 7.2851 | 0.1145 | ACCELERATING | 3.5060 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PWP | 7.91 | 0.333 | 9.1436 | 11.7682 | 0.2054 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FINV | 3.21 | 0.282 | 9.1026 | 15.2022 | 0.2710 | DECELERATING | 2.1255 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OKE | 89.24 | 0.278 | 8.8943 | 18.7776 | 0.2641 | DECELERATING | 0.5984 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PM | 180.12 | 0.211 | 8.1117 | 14.0770 | 0.1939 | DECELERATING | 1.3023 | recomputed_same_feed | 1.3956 | 8.79 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CCL | 30.30 | 0.464 | 8.1100 | 10.4951 | 0.3209 | DECELERATING | 0.8170 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KN | 35.23 | 0.147 | 7.9378 | 11.5120 | 0.1291 | DECELERATING | 0.4894 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KMI | 32.26 | 0.238 | 7.6916 | 15.1685 | 0.2224 | DECELERATING | 0.9303 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BB | 13.28 | 0.722 | 7.6239 | 4.1119 | 0.2338 | ACCELERATING | 0.9087 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ECHO | 101.02 | 0.284 | 7.5874 | 12.6134 | 0.2223 | DECELERATING | 1.9318 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MNST | 43.92 | 0.27 | 7.5174 | 10.5738 | 0.2479 | DECELERATING | 0.7637 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AADX | 8.12 | 0.308 | 7.3078 | 0.5207 | 0.0141 | ACCELERATING | 1.1012 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MNKD | 4.38 | 0.237 | 6.9723 | 10.0761 | 0.2239 | DECELERATING | 0.6126 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-18 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1955
- focus roster size: 12
- wider universe size: 1943
- scored: 1488; unpriced: 467; published rows: 154
- Required count: 28 (of 154 published)
- Liquid count: 126
- NEAR MISS count: 118 (36 building, 76 fading)
- alert count: 14 (2 building, 12 fading)
- crossings: 14 published; **406 across all 1488 scored names**
- universe distribution: median 1.2937x, p90 3.794x; 42.88% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **AADX** - 7.3078x now vs 1.1012x on the prior session (recomputed_same_feed), close 8.12 - RVOL building 0.5207x -> 7.3078x, accumulation
- **BB** - 7.6239x now vs 0.9087x on the prior session (recomputed_same_feed), close 13.28 - RVOL building 4.1119x -> 7.6239x, accumulation
- **CCL** - 8.1100x now vs 0.8170x on the prior session (recomputed_same_feed), close 30.30 - RVOL fading 10.4951x -> 8.1100x, distribution
- **MNST** - 7.5174x now vs 0.7637x on the prior session (recomputed_same_feed), close 43.92 - RVOL fading 10.5738x -> 7.5174x, distribution
- **MNKD** - 6.9723x now vs 0.6126x on the prior session (recomputed_same_feed), close 4.38 - RVOL fading 10.0761x -> 6.9723x, distribution
- **KN** - 7.9378x now vs 0.4894x on the prior session (recomputed_same_feed), close 35.23 - RVOL fading 11.5120x -> 7.9378x, distribution
- **WGO** - 13.5868x now vs 1.3218x on the prior session (recomputed_same_feed), close 22.19 - RVOL fading 17.5676x -> 13.5868x, distribution
- **DGXX** - 22.4156x now vs 1.4004x on the prior session (recomputed_same_feed), close 2.57 - RVOL fading 26.5711x -> 22.4156x, distribution
- **VICI** - 9.4702x now vs 1.2601x on the prior session (recomputed_same_feed), close 23.65 - RVOL fading 13.6404x -> 9.4702x, distribution
- **SYY** - 11.0311x now vs 1.2726x on the prior session (recomputed_same_feed), close 77.12 - RVOL fading 16.5465x -> 11.0311x, distribution
- **PM** - 8.1117x now vs 1.3023x on the prior session (recomputed_same_feed), close 180.12 - RVOL fading 14.0770x -> 8.1117x, distribution
- **KMI** - 7.6916x now vs 0.9303x on the prior session (recomputed_same_feed), close 32.26 - RVOL fading 15.1685x -> 7.6916x, distribution
- **OKE** - 8.8943x now vs 0.5984x on the prior session (recomputed_same_feed), close 89.24 - RVOL fading 18.7776x -> 8.8943x, distribution
- **ARKO** - 23.2241x now vs 1.3187x on the prior session (recomputed_same_feed), close 3.23 - RVOL fading 36.0763x -> 23.2241x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 36 building against 76 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| AVBP | 1.3930 | 0.7753 | 0.2196 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARLO | 1.3817 | 0.5545 | 0.3126 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RSPT | 1.4932 | 1.4449 | 0.5125 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STIM | 1.4421 | 0.4027 | 0.4672 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LIFE | 1.4436 | 1.3130 | 0.5549 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DRVN | 1.2985 | 0.8391 | 0.4989 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRNY | 1.4988 | 1.7024 | 0.7594 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VKTX | 1.3675 | 0.5780 | 0.6622 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JILL | 1.4557 | 2.6494 | 0.7766 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QNC | 1.3912 | 0.2839 | 0.7198 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WGMI | 1.4339 | 1.3487 | 0.7777 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KDK | 1.3827 | 0.9065 | 0.7531 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MIAX | 1.4058 | 11.2146 | 0.7949 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHMD | 1.3576 | 1.9918 | 0.7817 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JTEK | 1.4454 | 0.6630 | 0.9106 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QTTB | 1.2806 | 0.8484 | 0.8431 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SBSW | 1.2945 | 1.2034 | 0.8778 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPYG | 1.2900 | 2.2238 | 0.8897 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RFIL | 1.4375 | 2.3588 | 1.0679 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ECO | 1.3992 | 0.8370 | 1.0378 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UAMY | 1.4059 | 1.0048 | 1.0682 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BKKT | 1.4230 | 2.0452 | 1.1156 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VOOG | 1.4800 | 1.0556 | 1.1760 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RVLV | 1.3507 | 1.9085 | 1.0547 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGTI | 1.3331 | 1.2075 | 1.0385 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FUBO | 1.2872 | 1.1025 | 1.0406 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NAUT | 1.3503 | 1.5219 | 1.1041 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVI | 1.4672 | 1.6570 | 1.2438 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRRR | 1.3286 | 1.1911 | 1.1084 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NLST | 1.4773 | 1.5124 | 1.2782 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENB | 1.4104 | 1.1375 | 1.2561 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WYFI | 1.4340 | 0.8481 | 1.3011 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LFTO | 1.2884 | 0.2793 | 1.1589 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRMD | 1.4709 | 1.1217 | 1.3755 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QNT | 1.3808 | 1.1099 | 1.3062 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SCZM | 1.3625 | 1.1900 | 1.3025 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AEHR | 1.3474 | 1.2434 | 1.3266 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SOXQ | 1.2883 | 1.5814 | 1.2737 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMD | 1.4320 | 1.4820 | 1.4179 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IVV | 1.4080 | 2.4175 | 1.4351 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMR | 1.4331 | 1.2710 | 1.4753 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BW | 1.3340 | 1.3605 | 1.3795 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FWDI | 1.3525 | 0.8588 | 1.4172 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLXY | 1.2778 | 2.0844 | 1.3431 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAL | 1.3781 | 1.3999 | 1.4534 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TMC | 1.3909 | 2.1331 | 1.4773 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONC | 1.3665 | 0.1849 | 1.4696 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DJT | 1.3989 | 1.3142 | 1.5110 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RDW | 1.3253 | 2.1706 | 1.4427 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLO | 1.4712 | 1.4434 | 1.5906 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRCL | 1.3699 | 1.1025 | 1.4935 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENVX | 1.2978 | 0.8661 | 1.4219 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACN | 1.4617 | 8.3785 | 1.5895 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SCTX | 1.4332 | 1.6494 | 1.5790 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLUT | 1.4711 | 0.8500 | 1.6227 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MX | 1.3851 | 4.8685 | 1.5647 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVGO | 1.3918 | 0.8174 | 1.5735 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TMQ | 1.2954 | 1.0885 | 1.4876 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXE | 1.4375 | 1.0602 | 1.6317 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHOP | 1.3429 | 1.9998 | 1.5449 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIG | 1.2917 | 0.7162 | 1.5061 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MP | 1.4828 | 1.2590 | 1.7007 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FSLR | 1.3667 | 2.0440 | 1.5856 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GOOGL | 1.4298 | 0.8412 | 1.6493 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VELO | 1.4927 | 3.3197 | 1.7410 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STM | 1.4462 | 1.8132 | 1.7131 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EWT | 1.4410 | 2.0438 | 1.7297 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INTC | 1.4154 | 1.5697 | 1.7124 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SNPS | 1.3336 | 0.5436 | 1.6373 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QDEL | 1.3448 | 0.4571 | 1.6503 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NG | 1.3646 | 0.7936 | 1.6837 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CENX | 1.4713 | 4.0537 | 1.7956 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LMND | 1.4071 | 1.8048 | 1.7373 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RUN | 1.4592 | 1.2117 | 1.8031 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGX | 1.3349 | 1.2745 | 1.6801 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GROY | 1.3547 | 1.1717 | 1.7082 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CELH | 1.3364 | 0.6831 | 1.6944 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TSEM | 1.2871 | 1.3400 | 1.6498 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIX | 1.2754 | 3.6729 | 1.6396 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LPTH | 1.3949 | 1.0538 | 1.7682 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VZLA | 1.3410 | 0.7791 | 1.7270 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IBRX | 1.3134 | 1.1883 | 1.7145 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGNC | 1.4202 | 1.2497 | 1.8229 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTGO | 1.3106 | 0.9639 | 1.7206 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZETA | 1.2887 | 1.2718 | 1.7281 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VUZI | 1.3031 | 0.9496 | 1.7565 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PATH | 1.3199 | 0.7060 | 1.7795 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHAT | 1.3537 | 1.4108 | 1.8159 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IOT | 1.4189 | 0.8951 | 1.8822 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SBET | 1.4432 | 0.9556 | 1.9306 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VICR | 1.3343 | 1.5804 | 1.8619 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RZLT | 1.2904 | 5.9172 | 1.8191 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TDIV | 1.3253 | 0.5714 | 1.8740 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| META | 1.3753 | 0.9769 | 1.9304 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SDGR | 1.4495 | 0.6775 | 2.0109 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PMT | 1.2937 | 1.0811 | 1.8594 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PFE | 1.4877 | 0.8437 | 2.0663 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KOD | 1.3930 | 3.6281 | 1.9945 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALT | 1.4974 | 1.4369 | 2.1119 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LRMR | 1.4929 | 0.9881 | 2.1141 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| U | 1.4205 | 0.5817 | 2.0525 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RXT | 1.4128 | 2.9165 | 2.0697 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HPQ | 1.3911 | 0.7002 | 2.0628 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MGNI | 1.4625 | 0.9517 | 2.1358 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BMY | 1.4175 | 0.6532 | 2.1010 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UBER | 1.4154 | 1.9144 | 2.1349 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CADL | 1.3215 | 0.7827 | 2.0928 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEY | 1.3379 | 1.1644 | 2.1253 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CYTK | 1.4476 | 1.5768 | 2.3298 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| URNM | 1.4431 | 0.5885 | 2.3426 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIS | 1.3223 | 0.7566 | 2.3320 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INIO | 1.4152 | 1.3413 | 2.4327 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VONG | 1.4424 | 3.2910 | 2.4994 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PTEN | 1.4563 | 0.9097 | 2.5701 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DMRA | 1.4411 | 19.3478 | 2.5763 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRLV | 1.2853 | 0.4762 | 2.4381 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MDLN | 1.4695 | 3.4183 | 2.6908 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PUMP | 1.3254 | 0.9639 | 2.7365 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **10 entered**, **137 left**, **1 stayed**.

- entered: ALKS, CBRS, EXK, FLNC, FRVO, JBL, ORKA, SHAZ, TXG, XENE
- left: A, AAL, ABCL, ABVX, ACI, ACN, AEIS, AG, ALAB, AMAT, AMD, AMPX, AMSC, AMZN, ARRY, AVT, AVTX, BETA, BLDP, BLMN, BP, BRKR, BRSL, BW, CGON, CHAT, CHPY, CMG, COHU, CRDO, CRWD, CRWV, CWK, CXW, DFH, DFTX, DJT, DSP, ELF, EQPT, ETHW, FDS, FISN, FLO, FLTW, FRMI, FRNM, FSLY, GGB, GILD, GLOB, GRAL, GTE, GTLB, HRB, HSAI, IAM, IGM, INFQ, INIO, INSM, JBIO, JCI, JOBY, KEEL, KMX, KYMR, LEN, LEU, LIFE, LMND, MARA, MRK, MRNA, MRP, MRVI, MSFT, NET, NNBR, NRGV, NTLA, NTNX, NUAI, OKLO, ON, OPEN, ORC, ORCL, PAY, PBLS, PM, PROK, PUSA, PVLA, Q, QCOM, QLYS, QNST, QNT, QTEC, RBRK, RGTI, RLAY, RPD, RSPT, SEDG, SEI, SFM, SHOE, SLB, SLVR, SMH, SNDK, SRRK, SSTK, STLD, SVRA, SYRE, TE, TEM, TFC, TGLS, TJX, TOST, TSEM, UPBD, UUUU, VICI, VLY, VNCE, VRDN, VSH, VSTS, WGMI, WOLF, XE, ZIP
- stayed: ICHR

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 1 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 309.1s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1488 of 1955 candidates
- unpriced names: 467 of 1955 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 154 published rows - not_subtracted 154; 154 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **WOR is on the focus roster and could not be priced** - no regular-session bars in the fetched window, so it has no row in the focus table and no reading in the alert or near-miss tiers. It is not a zero and it is not a miss.
- **467 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
