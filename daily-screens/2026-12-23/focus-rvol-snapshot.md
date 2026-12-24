---
date: 2026-12-23
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-23
focus_dir_date: 2026-12-22
screen_data_date: 2026-12-21
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1206
wider_universe_source: focus+master+17
wider_universe_size: 1194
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
upstream: /workspace/daily-screens/2026-12-22/focus.md
names_unpriced: 265
published_rows: 60
selectivity: broad_tape
universe_median_rvol: 0.5393
universe_p90_rvol: 1.4388
universe_share_ge_1_5_pct: 9.35
universe_crossings: 52
---

# Focus RVOL snapshot - 2026-12-23 09:45 ET (cron #07)

## TL;DR
- **941 of 1206** names scored (12 focus + 1194 wider union); **60 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 25 of 60 published** (35 Liquid); **25 near misses**; **11 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **9.35% of the 941 scored names cleared the 1.5x bar** (median 0.5393x, p90 1.4388x) and there were **52 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: ALOY (ACCELERATING), SGRY (STABLE), IA (STABLE), FLTW (DECELERATING), ZCSH (DECELERATING), AREC (DECELERATING), MDXG (DECELERATING), TRDA (DECELERATING), NUAI (DECELERATING), GRML (DECELERATING), CMPS (DECELERATING).** **1 are still building and 8 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **13 building vs 11 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1194 names from focus+master+17
- scored: 941; unscored: 265; published rows: 60
- **the scored universe's distribution** (the context for every count below): median 0.5393x, p75 0.8263x, p90 1.4388x, p99 7.8934x; 12.01% at or above 1.275x, **9.35% at or above 1.5x**, 6.06% at or above 2x, 3.4% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ONDS | 4.93 | 0.154 | 1.2851 | 1.3840 | 0.1122 | DECELERATING | 1.5954 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RIVN | 13.31 | 0.0671 | 0.7903 | 0.6106 | 0.0292 | ACCELERATING | 0.8731 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ASTS | 30.86 | 0.0991 | 0.7159 | 0.6704 | 0.0630 | STABLE | 1.1842 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| U | 51.75 | 0.0628 | 0.6381 | 0.6947 | 0.0431 | DECELERATING | 0.8715 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XE | 10.23 | 0.0631 | 0.5722 | 0.3137 | 0.0233 | ACCELERATING | 0.8839 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| COMP | 10.40 | 0.0133 | 0.4836 | 0.4033 | 0.0053 | ACCELERATING | 1.0998 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBLX | 76.69 | 0.035 | 0.4713 | 0.5070 | 0.0234 | STABLE | 0.8781 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MLYS | 13.34 | 0.042 | 0.3112 | 0.1138 | 0.0108 | ACCELERATING | 0.6607 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QMCO | 18.90 | 0.0174 | 0.2815 | 0.2656 | 0.0085 | STABLE | 0.8506 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHWY | 26.92 | 0.0207 | 0.2297 | 0.1625 | 0.0089 | ACCELERATING | 0.2127 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CARS | 16.98 | 0.0079 | 0.0746 | 0.0166 | 0.0014 | ACCELERATING | 0.3841 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AIIO | 8.78 | 3.53 | 44.8876 | 62.4522 | 3.3575 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MDXG | 3.54 | 0.376 | 13.8341 | 16.2439 | 0.2721 | DECELERATING | 0.7823 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NUAI | 5.95 | 1.23 | 13.5791 | 18.0463 | 0.9301 | DECELERATING | 0.4809 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XRX | 1.29 | 0.464 | 12.4911 | 17.2096 | 0.3255 | DECELERATING | 16.9308 | recomputed_same_feed | 24.1186 | 42.75 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DDL | 2.13 | 1.4 | 10.6947 | 18.4051 | 1.1621 | DECELERATING | 2.4309 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CMPS | 11.38 | 0.726 | 9.0850 | 16.8135 | 0.6422 | DECELERATING | 0.6634 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRML | 4.30 | 1.11 | 8.8805 | 13.5414 | 0.8976 | DECELERATING | 0.7761 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRML | 3.09 | 1.33 | 8.7139 | 9.5825 | 0.8636 | DECELERATING | 1.6858 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REXC | 13.49 | 0.497 | 7.9488 | 10.5732 | 0.3142 | DECELERATING | 2.7072 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DUOT | 2.97 | 0.518 | 7.8934 | 9.5135 | 0.3298 | DECELERATING | 1.5494 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TRDA | 3.55 | 0.236 | 7.7812 | 10.6533 | 0.1773 | DECELERATING | 1.4555 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MP | 42.88 | 0.738 | 7.4599 | 9.5197 | 0.5129 | DECELERATING | 4.9553 | recomputed_same_feed | 6.6666 | 40.02 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SGRY | 27.50 | 0.474 | 6.6531 | 6.6117 | 0.1569 | STABLE | 0.0860 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TMQ | 1.41 | 0.355 | 6.5952 | 8.9589 | 0.2557 | DECELERATING | 1.9819 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TTEC | 4.36 | 0.405 | 6.4697 | 0.6219 | 0.0284 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ZCSH | 18.45 | 0.853 | 6.2931 | 7.2822 | 0.5908 | DECELERATING | 0.2711 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALOY | 4.58 | 0.523 | 6.2264 | 5.8515 | 0.3037 | ACCELERATING | 1.2109 | recomputed_same_feed | 1.3449 | 11.07 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UUUU | 6.77 | 0.5 | 5.6106 | 4.8611 | 0.2635 | ACCELERATING | 1.5277 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AREC | 1.77 | 0.277 | 5.4769 | 7.2119 | 0.1695 | DECELERATING | 1.2155 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALM | 9.33 | 0.249 | 5.3141 | 4.7581 | 0.1239 | ACCELERATING | 1.5686 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLTW | 77.60 | 2.27 | 5.2863 | 6.0701 | 2.2399 | DECELERATING | 0.0880 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NB | 2.71 | 0.42 | 5.2786 | 5.5382 | 0.2979 | DECELERATING | 2.1551 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UAMY | 2.97 | 0.468 | 5.2337 | 6.6889 | 0.3393 | DECELERATING | 3.3276 | recomputed_same_feed | 4.4679 | 38.35 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 6.46 | 0.788 | 4.6812 | 4.4500 | 0.4895 | ACCELERATING | 1.5267 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IA | 24.81 | 0.303 | 4.2224 | 4.1824 | 0.1828 | STABLE | 0.7503 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-23 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1206
- focus roster size: 12
- wider universe size: 1194
- scored: 941; unpriced: 265; published rows: 60
- Required count: 25 (of 60 published)
- Liquid count: 35
- NEAR MISS count: 25 (13 building, 11 fading)
- alert count: 11 (1 building, 8 fading)
- crossings: 11 published; **52 across all 941 scored names**
- universe distribution: median 0.5393x, p90 1.4388x; 9.35% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **ALOY** - 6.2264x now vs 1.2109x on the prior session (recomputed_same_feed), close 4.58 - RVOL building 5.8515x -> 6.2264x, accumulation
- **SGRY** - 6.6531x now vs 0.0860x on the prior session (recomputed_same_feed), close 27.50 - RVOL flat 6.6117x -> 6.6531x
- **IA** - 4.2224x now vs 0.7503x on the prior session (recomputed_same_feed), close 24.81 - RVOL flat 4.1824x -> 4.2224x
- **FLTW** - 5.2863x now vs 0.0880x on the prior session (recomputed_same_feed), close 77.60 - RVOL fading 6.0701x -> 5.2863x, distribution
- **ZCSH** - 6.2931x now vs 0.2711x on the prior session (recomputed_same_feed), close 18.45 - RVOL fading 7.2822x -> 6.2931x, distribution
- **AREC** - 5.4769x now vs 1.2155x on the prior session (recomputed_same_feed), close 1.77 - RVOL fading 7.2119x -> 5.4769x, distribution
- **MDXG** - 13.8341x now vs 0.7823x on the prior session (recomputed_same_feed), close 3.54 - RVOL fading 16.2439x -> 13.8341x, distribution
- **TRDA** - 7.7812x now vs 1.4555x on the prior session (recomputed_same_feed), close 3.55 - RVOL fading 10.6533x -> 7.7812x, distribution
- **NUAI** - 13.5791x now vs 0.4809x on the prior session (recomputed_same_feed), close 5.95 - RVOL fading 18.0463x -> 13.5791x, distribution
- **GRML** - 8.8805x now vs 0.7761x on the prior session (recomputed_same_feed), close 4.30 - RVOL fading 13.5414x -> 8.8805x, distribution
- **CMPS** - 9.0850x now vs 0.6634x on the prior session (recomputed_same_feed), close 11.38 - RVOL fading 16.8135x -> 9.0850x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 13 building against 11 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| WKC | 1.4515 | 0.7469 | 0.0846 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CNR | 1.3451 | 0.4979 | 0.2821 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RCI | 1.3853 | 2.5969 | 0.3476 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BAND | 1.4501 | n/a | 0.6583 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NG | 1.3922 | 0.3757 | 0.6179 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TREX | 1.4388 | 1.0347 | 0.7225 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CDNA | 1.4878 | 0.6541 | 1.1366 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARRY | 1.3704 | 0.4949 | 1.0609 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ESLT | 1.2914 | 1.3619 | 1.0161 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANGI | 1.2832 | 0.3637 | 1.0194 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BITO | 1.4946 | 0.9368 | 1.3858 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GBTC | 1.2777 | 0.6491 | 1.2101 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MSTR | 1.3913 | 0.7365 | 1.3393 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IBIT | 1.3152 | 0.7588 | 1.3280 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BABA | 1.4190 | 1.2338 | 1.5101 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONDS | 1.2851 | 1.5954 | 1.3840 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DDD | 1.4397 | 0.6627 | 1.5725 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NAT | 1.4345 | 0.6646 | 1.5923 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VCYT | 1.3372 | 1.8796 | 1.5981 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VIST | 1.4809 | 1.2544 | 1.7983 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VECO | 1.3089 | 4.0194 | 1.6550 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PRLD | 1.4284 | n/a | 1.7907 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BKKT | 1.2906 | 0.9479 | 1.7281 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AIOT | 1.3281 | 4.6737 | 1.7739 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CODI | 1.4020 | 1.1042 | 2.2361 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **11 entered**, **87 left**, **0 stayed**.

- entered: ASTS, CARS, CHWY, COMP, MLYS, ONDS, QMCO, RBLX, RIVN, U, XE
- left: AGNT, ALOY, AMD, AMPX, ANGX, ANT, ARQQ, BBWI, BEPC, BIOA, BLZE, BTDR, BTE, BTG, CAG, CAMT, CHKP, CHPT, CHRN, CLS, CRDO, DJT, ELDN, ELF, ELPC, ENVX, EOSE, FLO, FLY, FN, FTH, IDMO, IMRX, INFY, JOBY, KBH, KKR, KYMR, LAC, LAES, LEGN, LITE, LRCX, LSCC, LUNR, LYNX, MCHP, MDA, MP, MPWR, MUX, NVDS, NVT, NXE, OMER, OSPN, PAYO, PAYS, PDBC, PDYN, PEPG, PFLT, PGEN, PGY, PLTR, QNT, RDW, RGTI, RKLB, ROIV, RZLT, SATL, SGML, SMR, SMWB, STRL, TAC, TER, TM, TRMD, TTAN, UAMY, VICR, VOYG, VSNT, XRX, XTND
- stayed: none

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 0 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 187.1s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 941 of 1206 candidates
- unpriced names: 265 of 1206 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 60 published rows - not_subtracted 60; 60 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **265 candidates could not be priced** - no usable session window in the fetched series. They are excluded from every count rather than published as a zero or a daily proxy. The breakdown is 235 `no_session_bars`, 24 `insufficient_baseline` and 6 `implausible_tv_denominator`.
- **One focus-roster name was unpriced: BLSM** (`no_session_bars`). It is absent from the Focus table rather than published with a substitute value - the roster is 12 names, 11 are priced.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share could not be measured for ANY published row, so it is published as `n/a` rather than guessed.** Both sanctioned routes came up empty after the open: Yahoo's pre-open bars carry volume 0, and Nasdaq's pre-session counter had no row for these names. Cron #08's published `pre-market-gapper.csv` does carry a measured pre-market volume for 10 of the 11 focus-roster names, but that file is the SUBTRACTION source for a feed that includes pre-market, while this run's session bars exclude pre-market by construction - so the share is left unmeasured rather than mixed from a source the metric does not define.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
