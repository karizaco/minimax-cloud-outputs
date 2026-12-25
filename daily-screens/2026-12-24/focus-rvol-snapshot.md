---
date: 2026-12-24
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-24
focus_dir_date: 2026-12-23
screen_data_date: 2026-12-22
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1041
wider_universe_source: focus+master+17
wider_universe_size: 1029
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
upstream: /workspace/daily-screens/2026-12-23/focus.md
names_unpriced: 197
published_rows: 57
selectivity: elevated
universe_median_rvol: 0.4662
universe_p90_rvol: 1.1345
universe_share_ge_1_5_pct: 4.98
universe_crossings: 24
---

# Focus RVOL snapshot - 2026-12-24 09:45 ET (cron #07)

## TL;DR
- **844 of 1041** names scored (12 focus + 1029 wider union); **57 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 27 of 57 published** (30 Liquid); **21 near misses**; **14 alerts** (provable crossings).
- **The tape today: `elevated`.** Only 4.98% of the 844 scored names cleared the 1.5x bar (median 0.4662x, p90 1.1345x) - the bar is selective today. 
- **Alerts: ASYS (ACCELERATING), TNGX (ACCELERATING), CVNA (ACCELERATING), XMAX (ACCELERATING), CYPH (ACCELERATING), HOOD (ACCELERATING), DJT (ACCELERATING), WYFI (ACCELERATING), ANF (DECELERATING), SHMD (DECELERATING), APPS (DECELERATING), AGEN (DECELERATING), TH (DECELERATING), XIFR (DECELERATING).** **8 are still building and 6 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **9 building vs 8 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1029 names from focus+master+17
- scored: 844; unscored: 197; published rows: 57
- **the scored universe's distribution** (the context for every count below): median 0.4662x, p75 0.6945x, p90 1.1345x, p99 3.2441x; 7.46% at or above 1.275x, **4.98% at or above 1.5x**, 2.25% at or above 2x, 1.18% at or above 3x - selectivity: **elevated**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MP | 37.67 | 0.24 | 1.9107 | 1.9618 | 0.1523 | DECELERATING | 4.2201 | recomputed_same_feed | 7.4599 | 62.61 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 5.45 | 0.261 | 1.6601 | 1.8621 | 0.1905 | DECELERATING | 3.0040 | recomputed_same_feed | 4.6812 | 62.31 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UUUU | 6.49 | 0.15 | 1.4114 | 1.8314 | 0.1141 | DECELERATING | 4.2830 | recomputed_same_feed | 5.6106 | 37.85 | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ASST | 11.72 | 0.166 | 1.1969 | 1.0849 | 0.1065 | ACCELERATING | 1.1023 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANT | 158.07 | 0.122 | 1.0633 | 1.1632 | 0.0841 | DECELERATING | 1.0687 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MSTR | 63.97 | 0.157 | 1.0183 | 0.8975 | 0.1007 | ACCELERATING | 1.3158 | recomputed_same_feed | 1.3913 | 8.10 | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NVDA | 142.12 | 0.0825 | 0.5282 | 0.5049 | 0.0567 | STABLE | 0.6796 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VSNT | 41.64 | 0.0116 | 0.5044 | 0.4998 | 0.0056 | STABLE | 1.2521 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BAND | 43.15 | 0.0214 | 0.4914 | 0.3366 | 0.0086 | ACCELERATING | 1.2848 | recomputed_same_feed | 1.4501 | 12.66 | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DHT | 23.96 | 0.03 | 0.4180 | 0.3990 | 0.0194 | STABLE | 0.6729 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PEPG | 4.87 | 0.023 | 0.3432 | 0.2251 | 0.0092 | ACCELERATING | 0.3273 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLO | 4.97 | 0.0135 | 0.2309 | 0.2033 | 0.0070 | STABLE | 1.3236 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XIFR | 10.78 | 2.5 | 110.9568 | 160.1498 | 1.9860 | DECELERATING | 0.1103 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WYFI | 7.55 | 0.598 | 7.4990 | 7.4294 | 0.3617 | ACCELERATING | 0.6264 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TNGX | 27.12 | 0.217 | 6.3132 | 4.0306 | 0.0874 | ACCELERATING | 0.9126 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TH | 13.41 | 0.142 | 6.0813 | 8.5412 | 0.1280 | DECELERATING | 0.2358 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REXC | 12.60 | 0.303 | 5.1266 | 4.2770 | 0.1548 | ACCELERATING | 4.8025 | recomputed_same_feed | 7.9488 | 81.00 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MYRG | 317.72 | 0.285 | 4.7652 | 5.5668 | 0.2519 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MSGK | 336.95 | 0.142 | 4.1152 | 2.3805 | 0.0628 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ASYS | 13.41 | 0.247 | 3.6561 | 0.1536 | 0.0055 | ACCELERATING | 0.1780 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SA | 24.73 | 0.205 | 3.2441 | 4.8979 | 0.1739 | DECELERATING | 7.2053 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SDCI | 23.08 | 0.0988 | 3.2359 | 4.3367 | 0.0870 | DECELERATING | 2.2171 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XRX | 1.47 | 0.329 | 2.8783 | 1.3946 | 0.1065 | ACCELERATING | 4.2230 | recomputed_same_feed | 12.4911 | 25.40 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHMD | 2.75 | 0.271 | 2.7512 | 3.0605 | 0.1677 | DECELERATING | 0.4193 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| STK | 39.53 | 0.47 | 2.3654 | 0.0125 | 0.0013 | ACCELERATING | 3.7829 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XMAX | 5.58 | 0.0831 | 2.3342 | 1.1230 | 0.0198 | ACCELERATING | 1.3428 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HOOD | 76.38 | 0.242 | 2.3283 | 1.9648 | 0.1431 | ACCELERATING | 0.8639 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| APPS | 8.49 | 0.136 | 2.1885 | 3.0834 | 0.1015 | DECELERATING | 0.8368 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CVNA | 81.12 | 0.0887 | 2.1074 | 0.7888 | 0.0202 | ACCELERATING | 0.3549 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AREC | 1.65 | 0.126 | 2.0992 | 2.1227 | 0.0666 | STABLE | 4.5647 | recomputed_same_feed | 5.4769 | 24.59 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PSIX | 39.02 | 0.104 | 2.0370 | 0.1462 | 0.0044 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALOY | 4.62 | 0.172 | 1.8810 | 2.1285 | 0.1232 | DECELERATING | 4.9896 | recomputed_same_feed | 6.2264 | 37.82 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AGEN | 5.94 | 0.11 | 1.8774 | 3.3118 | 0.0975 | DECELERATING | 0.2872 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SSTK | 2.82 | 0.0669 | 1.8759 | 1.3521 | 0.0270 | ACCELERATING | 2.4850 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DJT | 2.09 | 0.182 | 1.8704 | 1.7445 | 0.1128 | ACCELERATING | 0.8023 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CYPH | 12.62 | 0.295 | 1.8638 | 1.3582 | 0.1435 | ACCELERATING | 1.0216 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANF | 192.00 | 0.0872 | 1.8610 | 2.0360 | 0.0588 | DECELERATING | 0.6357 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-24 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1041
- focus roster size: 12
- wider universe size: 1029
- scored: 844; unpriced: 197; published rows: 57
- Required count: 27 (of 57 published)
- Liquid count: 30
- NEAR MISS count: 21 (9 building, 8 fading)
- alert count: 14 (8 building, 6 fading)
- crossings: 14 published; **24 across all 844 scored names**
- universe distribution: median 0.4662x, p90 1.1345x; 4.98% of the scored universe at or above 1.5x (selectivity: elevated)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **ASYS** - 3.6561x now vs 0.1780x on the prior session (recomputed_same_feed), close 13.41 - RVOL building 0.1536x -> 3.6561x, accumulation
- **TNGX** - 6.3132x now vs 0.9126x on the prior session (recomputed_same_feed), close 27.12 - RVOL building 4.0306x -> 6.3132x, accumulation
- **CVNA** - 2.1074x now vs 0.3549x on the prior session (recomputed_same_feed), close 81.12 - RVOL building 0.7888x -> 2.1074x, accumulation
- **XMAX** - 2.3342x now vs 1.3428x on the prior session (recomputed_same_feed), close 5.58 - RVOL building 1.1230x -> 2.3342x, accumulation
- **CYPH** - 1.8638x now vs 1.0216x on the prior session (recomputed_same_feed), close 12.62 - RVOL building 1.3582x -> 1.8638x, accumulation
- **HOOD** - 2.3283x now vs 0.8639x on the prior session (recomputed_same_feed), close 76.38 - RVOL building 1.9648x -> 2.3283x, accumulation
- **DJT** - 1.8704x now vs 0.8023x on the prior session (recomputed_same_feed), close 2.09 - RVOL building 1.7445x -> 1.8704x, accumulation
- **WYFI** - 7.4990x now vs 0.6264x on the prior session (recomputed_same_feed), close 7.55 - RVOL building 7.4294x -> 7.4990x, accumulation
- **ANF** - 1.8610x now vs 0.6357x on the prior session (recomputed_same_feed), close 192.00 - RVOL fading 2.0360x -> 1.8610x, distribution
- **SHMD** - 2.7512x now vs 0.4193x on the prior session (recomputed_same_feed), close 2.75 - RVOL fading 3.0605x -> 2.7512x, distribution
- **APPS** - 2.1885x now vs 0.8368x on the prior session (recomputed_same_feed), close 8.49 - RVOL fading 3.0834x -> 2.1885x, distribution
- **AGEN** - 1.8774x now vs 0.2872x on the prior session (recomputed_same_feed), close 5.94 - RVOL fading 3.3118x -> 1.8774x, distribution
- **TH** - 6.0813x now vs 0.2358x on the prior session (recomputed_same_feed), close 13.41 - RVOL fading 8.5412x -> 6.0813x, distribution
- **XIFR** - 110.9568x now vs 0.1103x on the prior session (recomputed_same_feed), close 10.78 - RVOL fading 160.1498x -> 110.9568x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 9 building against 8 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| AFRM | 1.2849 | 0.4028 | 0.2950 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABX | 1.3656 | 2.6948 | 0.3869 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHOP | 1.3781 | 0.4755 | 0.5715 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NAMS | 1.3594 | 2.7168 | 0.6528 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RELY | 1.4105 | 0.6935 | 0.7492 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TSLA | 1.3903 | 0.5346 | 0.8211 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EOSE | 1.3317 | 1.2168 | 0.8610 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTGO | 1.2883 | 0.7129 | 0.8771 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRRR | 1.4741 | 0.4559 | 1.1586 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| METC | 1.2841 | 2.0805 | 1.2443 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABCL | 1.2971 | 0.8860 | 1.2625 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLI | 1.4206 | 2.3313 | 1.3953 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HSLV | 1.4847 | 1.8081 | 1.5319 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FOSL | 1.2914 | 0.1853 | 1.4477 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CTGO | 1.3956 | 0.4968 | 1.5679 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANTU | 1.3029 | 1.1934 | 1.4957 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TMQ | 1.4386 | 5.3370 | 1.7182 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UUUU | 1.4114 | 4.2830 | 1.8314 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RWT | 1.3475 | 1.4596 | 2.0371 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| REA | 1.4180 | 3.4186 | 2.1833 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GFUZ | 1.3951 | 1.5548 | 2.3193 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **7 entered**, **55 left**, **5 stayed**.

- entered: ANT, ASST, DHT, FLO, NVDA, PEPG, VSNT
- left: AIIO, AIOT, ALM, ALOY, ANGI, AREC, ARRY, ASTS, BABA, BITO, BKKT, CARS, CDNA, CHWY, CMPS, CNR, CODI, COMP, CRML, DDD, DDL, DUOT, ESLT, FLTW, GBTC, GRML, IA, IBIT, MDXG, MLYS, NAT, NB, NG, NUAI, ONDS, PRLD, QMCO, RBLX, RCI, REXC, RIVN, SGRY, TMQ, TRDA, TREX, TTEC, U, UAMY, VCYT, VECO, VIST, WKC, XE, XRX, ZCSH
- stayed: BAND, MP, MSTR, USAR, UUUU

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 5 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 160.3s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 844 of 1041 candidates
- unpriced names: 197 of 1041 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 57 published rows - not_subtracted 57; 57 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **197 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
- **This run was reconstructed ~11 hours after the scheduled 09:45 ET fire** (the conversation was resumed in place at ~20:51 ET on the same day). The window, the bars and every number are the 09:45 ET session exactly as the fire would have seen them - only the wall-clock execution was late. The pre-market share could not be measured on a late run, so it reads `not_subtracted` / `n/a` rather than a wrong number.
