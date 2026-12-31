---
date: 2026-12-31
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-31
focus_dir_date: 2026-12-30
screen_data_date: 2026-12-29
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1023
wider_universe_source: focus+master+17
wider_universe_size: 1011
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
upstream: /workspace/daily-screens/2026-12-30/focus.md
names_unpriced: 212
published_rows: 73
selectivity: broad_tape
universe_median_rvol: 0.6613
universe_p90_rvol: 1.7546
universe_share_ge_1_5_pct: 13.44
universe_crossings: 68
run_status: late
lag_min: 18
---

# Focus RVOL snapshot - 2026-12-31 09:45 ET (cron #07)

## TL;DR
- **811 of 1023** names scored (12 focus + 1011 wider union); **73 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band). **Published 18 min late** (fire 09:45 ET, board built 10:03 ET) - the metric window is still the 09:45 slot's bars (09:30/09:35/09:40), so this is a reconstruction of that slot, not a live read.
- **Required: 26 of 73 published** (47 Liquid); **39 near misses**; **15 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **13.44% of the 811 scored names cleared the 1.5x bar** (median 0.6613x, p90 1.7546x) and there were **68 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: ODD (ACCELERATING), TROX (ACCELERATING), DC (ACCELERATING), CVNA (ACCELERATING), IE (ACCELERATING), SEV (ACCELERATING), PZZA (ACCELERATING), BUR (ACCELERATING), MSTX (STABLE), ETHB (DECELERATING), KC (DECELERATING), REPL (DECELERATING), MSTP (DECELERATING), CAI (DECELERATING), CCC (DECELERATING).** **8 are still building and 6 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **21 building vs 13 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1011 names from focus+master+17
- scored: 811; unscored: 212; published rows: 73
- **the scored universe's distribution** (the context for every count below): median 0.6613x, p75 1.0508x, p90 1.7546x, p99 3.6834x; 18.25% at or above 1.275x, **13.44% at or above 1.5x**, 7.52% at or above 2x, 1.85% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S | 39.46 | 0.165 | 1.9348 | 2.2069 | 0.1051 | DECELERATING | 4.1124 | recomputed_same_feed | 4.9855 | 29.51 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IONQ | 32.96 | 0.26 | 1.4123 | 1.2216 | 0.1556 | ACCELERATING | 1.6364 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OKTA | 254.28 | 0.124 | 1.1448 | 1.3218 | 0.0906 | DECELERATING | 4.1227 | recomputed_same_feed | 4.7028 | 14.11 | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARQQ | 21.77 | 0.137 | 1.0766 | 1.1994 | 0.0847 | DECELERATING | 1.4675 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RPD | 23.82 | 0.0517 | 0.9746 | 1.3935 | 0.0384 | DECELERATING | 2.5794 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 6.45 | 0.149 | 0.7827 | 0.5912 | 0.0763 | ACCELERATING | 1.4168 | recomputed_same_feed | 2.1513 | 6.84 | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RXRX | 2.85 | 0.0714 | 0.7806 | 0.4541 | 0.0273 | ACCELERATING | 0.8321 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QMCO | 22.94 | 0.0494 | 0.7035 | 0.7607 | 0.0280 | DECELERATING | 1.2610 | recomputed_same_feed | 1.3494 | 6.93 | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALLT | 10.77 | 0.0689 | 0.6581 | 0.7602 | 0.0454 | DECELERATING | 9.7795 | recomputed_same_feed | 11.8523 | 21.20 | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UTI | 27.61 | 0.0175 | 0.2834 | 0.3371 | 0.0123 | DECELERATING | 1.3109 | recomputed_same_feed | 1.2936 | -0.16 | Liquid | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CCC | 7.75 | 0.656 | 12.6474 | 23.3167 | 0.6092 | DECELERATING | 0.2398 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BCI | 17.77 | 0.462 | 12.4608 | 4.4149 | 0.0815 | ACCELERATING | 5.5454 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IE | 6.07 | 0.383 | 5.9069 | 4.8666 | 0.2366 | ACCELERATING | 0.1763 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBRK | 168.70 | 0.425 | 5.1424 | 5.7480 | 0.2791 | DECELERATING | 3.4511 | recomputed_same_feed | 3.7931 | 17.12 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PZZA | 15.92 | 0.188 | 4.9765 | 4.1983 | 0.0934 | ACCELERATING | 0.5622 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PAR | 19.18 | 0.134 | 4.6540 | 5.6770 | 0.1110 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BUR | 3.01 | 0.141 | 3.7925 | 3.2113 | 0.0729 | ACCELERATING | 0.9004 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AIV | 1.30 | 0.0698 | 3.6996 | 5.4104 | 0.0440 | DECELERATING | 2.8374 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SEV | 1.00 | 0.292 | 3.6834 | 2.8185 | 0.1352 | ACCELERATING | 1.0395 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PBT | 32.24 | 0.23 | 3.6360 | 1.9021 | 0.0480 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NRR | 13.88 | 0.672 | 3.5620 | 1.8115 | 0.2706 | ACCELERATING | 1.6505 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MSTP | 4.12 | 0.662 | 3.3919 | 4.1028 | 0.5889 | DECELERATING | 0.7869 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ODD | 10.92 | 0.112 | 3.3771 | 0.1950 | 0.0051 | ACCELERATING | 1.4565 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CAI | 16.67 | 0.0692 | 3.1053 | 3.9216 | 0.0444 | DECELERATING | 0.3480 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DC | 4.16 | 0.218 | 3.0018 | 1.4122 | 0.0739 | ACCELERATING | 0.3780 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TROX | 1.65 | 0.124 | 2.9424 | 0.7200 | 0.0204 | ACCELERATING | 1.0359 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MSTX | 2.57 | 0.576 | 2.8756 | 2.8967 | 0.4529 | STABLE | 0.8749 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DBMF | 30.60 | 0.174 | 2.8438 | 4.7764 | 0.1058 | DECELERATING | 2.0096 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REPL | 22.80 | 0.0816 | 2.8436 | 3.2927 | 0.0655 | DECELERATING | 0.9226 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TMQ | 1.38 | 0.349 | 2.8329 | 3.1677 | 0.2443 | DECELERATING | 2.0368 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ETHB | 21.11 | 0.255 | 2.7812 | 3.0290 | 0.1447 | DECELERATING | 0.9583 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBLU | 3.10 | 0.172 | 2.7762 | 2.0381 | 0.0796 | ACCELERATING | 3.0214 | recomputed_same_feed | 3.1952 | 5.75 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KC | 6.72 | 0.286 | 2.7637 | 3.0333 | 0.2051 | DECELERATING | 0.6245 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EDHL | 8.20 | 0.361 | 2.6698 | 2.8783 | 0.2254 | DECELERATING | 2.6068 | recomputed_same_feed | 4.3016 | 65.01 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CVNA | 76.30 | 0.109 | 2.6227 | 1.3479 | 0.0343 | ACCELERATING | 0.3020 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-31 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1023
- focus roster size: 12
- wider universe size: 1011
- scored: 811; unpriced: 212; published rows: 73
- Required count: 26 (of 73 published)
- Liquid count: 47
- NEAR MISS count: 39 (21 building, 13 fading)
- alert count: 15 (8 building, 6 fading)
- crossings: 15 published; **68 across all 811 scored names**
- universe distribution: median 0.6613x, p90 1.7546x; 13.44% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **ODD** - 3.3771x now vs 1.4565x on the prior session (recomputed_same_feed), close 10.92 - RVOL building 0.1950x -> 3.3771x, accumulation
- **TROX** - 2.9424x now vs 1.0359x on the prior session (recomputed_same_feed), close 1.65 - RVOL building 0.7200x -> 2.9424x, accumulation
- **DC** - 3.0018x now vs 0.3780x on the prior session (recomputed_same_feed), close 4.16 - RVOL building 1.4122x -> 3.0018x, accumulation
- **CVNA** - 2.6227x now vs 0.3020x on the prior session (recomputed_same_feed), close 76.30 - RVOL building 1.3479x -> 2.6227x, accumulation
- **IE** - 5.9069x now vs 0.1763x on the prior session (recomputed_same_feed), close 6.07 - RVOL building 4.8666x -> 5.9069x, accumulation
- **SEV** - 3.6834x now vs 1.0395x on the prior session (recomputed_same_feed), close 1.00 - RVOL building 2.8185x -> 3.6834x, accumulation
- **PZZA** - 4.9765x now vs 0.5622x on the prior session (recomputed_same_feed), close 15.92 - RVOL building 4.1983x -> 4.9765x, accumulation
- **BUR** - 3.7925x now vs 0.9004x on the prior session (recomputed_same_feed), close 3.01 - RVOL building 3.2113x -> 3.7925x, accumulation
- **MSTX** - 2.8756x now vs 0.8749x on the prior session (recomputed_same_feed), close 2.57 - RVOL flat 2.8967x -> 2.8756x
- **ETHB** - 2.7812x now vs 0.9583x on the prior session (recomputed_same_feed), close 21.11 - RVOL fading 3.0290x -> 2.7812x, distribution
- **KC** - 2.7637x now vs 0.6245x on the prior session (recomputed_same_feed), close 6.72 - RVOL fading 3.0333x -> 2.7637x, distribution
- **REPL** - 2.8436x now vs 0.9226x on the prior session (recomputed_same_feed), close 22.80 - RVOL fading 3.2927x -> 2.8436x, distribution
- **MSTP** - 3.3919x now vs 0.7869x on the prior session (recomputed_same_feed), close 4.12 - RVOL fading 4.1028x -> 3.3919x, distribution
- **CAI** - 3.1053x now vs 0.3480x on the prior session (recomputed_same_feed), close 16.67 - RVOL fading 3.9216x -> 3.1053x, distribution
- **CCC** - 12.6474x now vs 0.2398x on the prior session (recomputed_same_feed), close 7.75 - RVOL fading 23.3167x -> 12.6474x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 21 building against 13 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| MDLN | 1.2877 | 1.4858 | 0.5976 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CWH | 1.3747 | 0.2537 | 0.7462 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEEL | 1.3722 | 0.5226 | 0.7660 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABUS | 1.4696 | 7.0558 | 0.8665 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DFTX | 1.4925 | 0.6863 | 0.9970 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VLO | 1.2822 | 0.6067 | 0.7938 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KARD | 1.3785 | 1.1006 | 0.9196 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WING | 1.3000 | 0.3457 | 0.8632 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PBH | 1.4612 | n/a | 1.1532 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLND | 1.4222 | 1.6548 | 1.1317 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETON | 1.3095 | 0.4459 | 1.0273 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BITU | 1.3663 | 0.5923 | 1.1688 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IONQ | 1.4123 | 1.6364 | 1.2216 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UNCY | 1.3277 | 1.5051 | 1.1618 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HACK | 1.3676 | 1.5505 | 1.2161 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NOG | 1.4104 | 1.2735 | 1.2623 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVXL | 1.3898 | 6.4684 | 1.2548 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRCL | 1.3380 | 0.7183 | 1.2201 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SRTY | 1.3501 | 0.7148 | 1.2459 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RKT | 1.4681 | 1.0274 | 1.4042 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BMNR | 1.3511 | 1.1692 | 1.2875 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLAY | 1.5000 | 1.4966 | 1.4826 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLEX | 1.3240 | 0.6171 | 1.3074 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VALE | 1.3415 | 1.0690 | 1.3388 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRNM | 1.2785 | n/a | 1.2794 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QFIN | 1.4064 | 1.0621 | 1.4494 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CENX | 1.3491 | 0.3819 | 1.4743 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OXLC | 1.4506 | 2.9390 | 1.6017 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UPWK | 1.4702 | 1.0693 | 1.6428 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EOLS | 1.3974 | 3.2679 | 1.5970 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VICR | 1.3646 | 0.6823 | 1.5797 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HUT | 1.4761 | 0.7600 | 1.7209 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GEN | 1.3073 | 2.5125 | 1.5629 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STIM | 1.3075 | 1.1967 | 1.6067 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EQX | 1.4428 | 1.2548 | 1.7861 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UNIT | 1.2880 | 1.1210 | 1.6828 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BETR | 1.3334 | 0.7324 | 1.8591 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GEMI | 1.3370 | 1.8609 | 1.9096 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SOPH | 1.4682 | n/a | 2.1566 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **4 entered**, **62 left**, **6 stayed**.

- entered: ARQQ, IONQ, RPD, RXRX
- left: ABUS, ALOY, AMPL, ANT, AVXL, BB, BSP, BWET, CDZI, CIFR, CRML, CTY, CVLT, DDOG, DLTR, EDHL, EXTR, FIGR, FRMI, FUBO, GEN, GNK, GPRO, GRRR, HIVE, ITUB, JBLU, JMKE, LEGN, MDLN, MITK, MITT, NESR, NFE, NMAX, PBR, PD, PLAY, PLTR, PLUG, PSEC, RBRK, RCI, RGTI, SGHT, SHAZ, SMDS, SNDK, STUB, TLS, TRMD, TTE, UAMY, UMAC, UP, UUUU, VNET, WHR, XPOF, XRPN, XTND, YOU
- stayed: ALLT, OKTA, QMCO, S, USAR, UTI

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 6 of 10 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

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
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 811 of 1023 candidates
- unpriced names: 212 of 1023 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 73 published rows - not_subtracted 73; 73 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **This board was published 18 minutes late** (fire 09:45 ET, built 10:03 ET). The scored window is pinned to the fire's own bars (09:30-09:45 ET), so the numbers describe the 09:45 slot and not the tape as it stood when the file was written; the cross-check snapshot is the 09:30-09:35 slot, so the trend leg spans 10 minutes, not 18.
- **212 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
