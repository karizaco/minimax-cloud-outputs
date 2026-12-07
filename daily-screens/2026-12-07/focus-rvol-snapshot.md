---
date: 2026-12-07
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-07
focus_dir_date: 2026-12-04
screen_data_date: 2026-12-03
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1521
wider_universe_source: focus+master+17
wider_universe_size: 1509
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
upstream: /workspace/daily-screens/2026-12-04/focus.md
names_unpriced: 265
published_rows: 120
selectivity: broad_tape
universe_median_rvol: 0.8645
universe_p90_rvol: 1.7664
universe_share_ge_1_5_pct: 16.8
universe_crossings: 148
---

# Focus RVOL snapshot - 2026-12-07 09:45 ET (cron #07)

## TL;DR
- **1256 of 1521** names scored (12 focus + 1509 wider union); **120 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 30 of 120 published** (90 Liquid); **84 near misses**; **17 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **16.8% of the 1256 scored names cleared the 1.5x bar** (median 0.8645x, p90 1.7664x) and there were **148 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: NTHI (ACCELERATING), REXC (ACCELERATING), BKV (ACCELERATING), CHRW (ACCELERATING), AUGO (ACCELERATING), ETON (ACCELERATING), BLLN (ACCELERATING), ELAN (ACCELERATING), TETH (ACCELERATING), LIME (ACCELERATING), BTC (ACCELERATING), GSM (ACCELERATING), RBLX (ACCELERATING), IONQ (STABLE), RARE (DECELERATING), TSL (DECELERATING), MOD (DECELERATING).** **13 are still building and 3 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **45 building vs 25 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1509 names from focus+master+17
- scored: 1256; unscored: 265; published rows: 120
- **the scored universe's distribution** (the context for every count below): median 0.8645x, p75 1.2242x, p90 1.7664x, p99 5.8117x; 23.49% at or above 1.275x, **16.8% at or above 1.5x**, 7.4% at or above 2x, 3.5% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QNT | 51.03 | 0.32 | 3.0586 | 2.7559 | 0.2028 | ACCELERATING | 2.0336 | recomputed_same_feed | 2.4387 | 20.02 | RVOL Required | WATCH | 294138 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IONQ | 32.26 | 0.349 | 2.0824 | 2.0870 | 0.2530 | STABLE | 1.3553 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3937764 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LSCC | 142.32 | 0.127 | 1.9962 | 2.1283 | 0.0711 | DECELERATING | 1.6055 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 43174 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NTSK | 36.17 | 0.177 | 1.6544 | 2.0377 | 0.1255 | DECELERATING | 2.1043 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 229478 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RGTI | 11.22 | 0.216 | 1.5082 | 1.5559 | 0.1471 | STABLE | 1.7801 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1558420 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QLYS | 241.88 | 0.0729 | 1.2838 | 1.3654 | 0.0495 | DECELERATING | 1.0094 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 11819 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SAIL | 25.90 | 0.0814 | 1.1727 | 1.3960 | 0.0575 | DECELERATING | 2.6750 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 104096 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 3.68 | 0.345 | 1.1678 | 0.9913 | 0.2435 | ACCELERATING | 0.6071 | recomputed_same_feed | 0.6630 | 9.56 | Liquid | WATCH | 7702059 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARQQ | 24.70 | 0.198 | 1.1175 | 0.9703 | 0.1211 | ACCELERATING | 1.4888 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 92113 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBRK | 117.82 | 0.0902 | 0.7415 | 0.8395 | 0.0577 | DECELERATING | 0.8786 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 58215 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BIIB | 297.03 | 0.0494 | 0.5336 | 0.3220 | 0.0192 | ACCELERATING | 1.9054 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 2911 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ZS | 286.79 | 0.0325 | 0.2290 | 0.2054 | 0.0190 | STABLE | 0.4356 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 32162 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NTHI | 2.58 | 15.1 | 162.7433 | 91.6489 | 5.4789 | ACCELERATING | 0.5815 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1299585 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OCS | 9.28 | 6.02 | 149.2267 | 239.2834 | 5.9875 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 5409825 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REXC | 11.94 | 1.68 | 29.3171 | 0.5231 | 0.0174 | ACCELERATING | 0.4699 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MOD | 197.33 | 1.33 | 18.5209 | 23.2390 | 0.8492 | DECELERATING | 0.4038 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 856650 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BKV | 13.57 | 0.791 | 17.1547 | 10.5202 | 0.3224 | ACCELERATING | 0.4178 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 17966 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARXS | 50.48 | 0.22 | 10.5024 | 15.6855 | 0.1663 | DECELERATING | 4.2819 | recomputed_same_feed | 4.2197 | 2.07 | RVOL Required | WATCH | 11130 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VRSK | 206.56 | 0.309 | 7.6123 | 10.2627 | 0.2803 | DECELERATING | 3.4436 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 886 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHRW | 147.49 | 0.141 | 7.2834 | 0.9122 | 0.0086 | ACCELERATING | 0.7272 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 199 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OCGN | 1.04 | 0.406 | 6.3529 | 12.3657 | 0.3756 | DECELERATING | 2.0570 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1583363 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RARE | 18.40 | 0.236 | 6.3172 | 7.8278 | 0.1754 | DECELERATING | 0.9528 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 156093 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBLX | 66.11 | 0.47 | 6.1948 | 5.9987 | 0.2745 | ACCELERATING | 0.7747 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 651580 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SILC | 45.62 | 0.725 | 6.1092 | 6.0900 | 0.4248 | STABLE | 4.2698 | recomputed_same_feed | 5.1265 | 20.84 | RVOL Required | WATCH | 68518 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ETON | 66.30 | 0.442 | 5.9211 | 2.3621 | 0.1186 | ACCELERATING | 0.5705 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 13088 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MGNI | 30.42 | 0.251 | 5.8117 | 6.3071 | 0.1685 | DECELERATING | 1.9437 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 12861 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GSM | 2.48 | 0.189 | 5.5818 | 5.2094 | 0.0911 | ACCELERATING | 0.4125 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3078 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HNRG | 9.39 | 0.257 | 5.5767 | 5.6807 | 0.1394 | DECELERATING | 1.6334 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 10451 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CAN | 2.20 | 0.912 | 5.3773 | 6.8148 | 0.6954 | DECELERATING | 3.6060 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 59595 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TETH | 7.27 | 0.345 | 5.2302 | 3.8072 | 0.1042 | ACCELERATING | 0.9723 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AUGO | 72.14 | 0.279 | 5.1054 | 1.1936 | 0.0364 | ACCELERATING | 1.0677 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 5968 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ELAN | 27.33 | 0.0787 | 5.0139 | 2.6961 | 0.0174 | ACCELERATING | 0.6080 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1926 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TSL | 13.37 | 0.333 | 4.9914 | 7.2875 | 0.2250 | DECELERATING | 1.0479 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LIME | 19.60 | 0.205 | 4.9528 | 4.0483 | 0.0971 | ACCELERATING | 0.3641 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 20658 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EVER | 29.86 | 0.244 | 4.6402 | 7.0539 | 0.2206 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BLLN | 99.85 | 0.236 | 4.5620 | 1.4958 | 0.0400 | ACCELERATING | 0.5065 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1901 | measured_from_nasdaq | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BTC | 20.59 | 0.609 | 4.5169 | 3.8267 | 0.3690 | ACCELERATING | 0.7788 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-07 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1521
- focus roster size: 12
- wider universe size: 1509
- scored: 1256; unpriced: 265; published rows: 120
- Required count: 30 (of 120 published)
- Liquid count: 90
- NEAR MISS count: 84 (45 building, 25 fading)
- alert count: 17 (13 building, 3 fading)
- crossings: 17 published; **148 across all 1256 scored names**
- universe distribution: median 0.8645x, p90 1.7664x; 16.8% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **NTHI** - 162.7433x now vs 0.5815x on the prior session (recomputed_same_feed), close 2.58 - RVOL building 91.6489x -> 162.7433x, accumulation
- **REXC** - 29.3171x now vs 0.4699x on the prior session (recomputed_same_feed), close 11.94 - RVOL building 0.5231x -> 29.3171x, accumulation
- **BKV** - 17.1547x now vs 0.4178x on the prior session (recomputed_same_feed), close 13.57 - RVOL building 10.5202x -> 17.1547x, accumulation
- **CHRW** - 7.2834x now vs 0.7272x on the prior session (recomputed_same_feed), close 147.49 - RVOL building 0.9122x -> 7.2834x, accumulation
- **AUGO** - 5.1054x now vs 1.0677x on the prior session (recomputed_same_feed), close 72.14 - RVOL building 1.1936x -> 5.1054x, accumulation
- **ETON** - 5.9211x now vs 0.5705x on the prior session (recomputed_same_feed), close 66.30 - RVOL building 2.3621x -> 5.9211x, accumulation
- **BLLN** - 4.5620x now vs 0.5065x on the prior session (recomputed_same_feed), close 99.85 - RVOL building 1.4958x -> 4.5620x, accumulation
- **ELAN** - 5.0139x now vs 0.6080x on the prior session (recomputed_same_feed), close 27.33 - RVOL building 2.6961x -> 5.0139x, accumulation
- **TETH** - 5.2302x now vs 0.9723x on the prior session (recomputed_same_feed), close 7.27 - RVOL building 3.8072x -> 5.2302x, accumulation
- **LIME** - 4.9528x now vs 0.3641x on the prior session (recomputed_same_feed), close 19.60 - RVOL building 4.0483x -> 4.9528x, accumulation
- **BTC** - 4.5169x now vs 0.7788x on the prior session (recomputed_same_feed), close 20.59 - RVOL building 3.8267x -> 4.5169x, accumulation
- **GSM** - 5.5818x now vs 0.4125x on the prior session (recomputed_same_feed), close 2.48 - RVOL building 5.2094x -> 5.5818x, accumulation
- **RBLX** - 6.1948x now vs 0.7747x on the prior session (recomputed_same_feed), close 66.11 - RVOL building 5.9987x -> 6.1948x, accumulation
- **IONQ** - 2.0824x now vs 1.3553x on the prior session (recomputed_same_feed), close 32.26 - RVOL flat 2.0870x -> 2.0824x
- **RARE** - 6.3172x now vs 0.9528x on the prior session (recomputed_same_feed), close 18.40 - RVOL fading 7.8278x -> 6.3172x, distribution
- **TSL** - 4.9914x now vs 1.0479x on the prior session (recomputed_same_feed), close 13.37 - RVOL fading 7.2875x -> 4.9914x, distribution
- **MOD** - 18.5209x now vs 0.4038x on the prior session (recomputed_same_feed), close 197.33 - RVOL fading 23.2390x -> 18.5209x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 45 building against 25 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| YSS | 1.3070 | 2.0025 | 0.0751 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SFIX | 1.2994 | 0.6434 | 0.0690 | ACCELERATING | 4.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RXT | 1.4543 | 0.5047 | 0.4986 | ACCELERATING | 4.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QTUP | 1.3470 | 0.6904 | 0.4896 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XMAX | 1.4700 | 0.7080 | 0.6276 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PD | 1.3755 | 4.5165 | 0.5892 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLVT | 1.2842 | 0.8688 | 0.5459 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EME | 1.4892 | 0.9862 | 0.7601 | ACCELERATING | 8.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LIT | 1.3216 | 0.8207 | 0.6038 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARQT | 1.3561 | 0.7741 | 0.6706 | ACCELERATING | 0.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OBIO | 1.3829 | 1.3610 | 0.7040 | ACCELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IXN | 1.3913 | 0.3180 | 0.7496 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMPL | 1.3894 | 0.4650 | 0.7937 | ACCELERATING | 17.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OWL | 1.3716 | 1.5876 | 0.7818 | ACCELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTU | 1.2898 | 0.4793 | 0.7104 | ACCELERATING | 2.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PSQL | 1.2945 | 2.8250 | 0.7535 | ACCELERATING | 9.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSCO | 1.2853 | 0.5292 | 0.7526 | ACCELERATING | 6.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NAKA | 1.4933 | n/a | 0.9818 | ACCELERATING | 20.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KMI | 1.4888 | 0.9214 | 0.9876 | ACCELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| REMX | 1.3054 | 1.0848 | 0.8525 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTD | 1.3196 | 8.7234 | 0.9193 | ACCELERATING | 11.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PWR | 1.2852 | 1.9686 | 0.8895 | ACCELERATING | 7.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APP | 1.4645 | 0.8330 | 1.0689 | ACCELERATING | 8.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTEQ | 1.3859 | 2.3562 | 1.0127 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVAV | 1.2801 | 1.0493 | 0.9216 | ACCELERATING | 10.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CDNS | 1.3135 | 1.0540 | 0.9616 | ACCELERATING | 5.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OCUL | 1.3848 | 0.2577 | 1.0474 | ACCELERATING | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BSOL | 1.3966 | 0.9822 | 1.0795 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KHC | 1.4582 | 1.0447 | 1.1664 | ACCELERATING | 3.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SATL | 1.3246 | 0.9610 | 1.0363 | ACCELERATING | 20.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AXTI | 1.3039 | 0.9238 | 1.0221 | ACCELERATING | 15.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HNGE | 1.3333 | 1.0878 | 1.0544 | ACCELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EROC | 1.3797 | 1.7855 | 1.1132 | ACCELERATING | 9.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VELO | 1.3621 | 1.0992 | 1.1588 | ACCELERATING | 8.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OKLO | 1.3664 | 0.8626 | 1.1740 | ACCELERATING | 18.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MWH | 1.4623 | 0.1642 | 1.2769 | ACCELERATING | 10.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LRCX | 1.3175 | 1.0051 | 1.1326 | ACCELERATING | 12.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VIAV | 1.4255 | 0.8457 | 1.2593 | ACCELERATING | 8.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGLD | 1.2842 | 1.4192 | 1.1337 | ACCELERATING | 6.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXDR | 1.4358 | 1.1126 | 1.2890 | ACCELERATING | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UMAC | 1.2759 | 1.5998 | 1.1340 | ACCELERATING | 11.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FAC | 1.2932 | 0.7941 | 1.2082 | ACCELERATING | 13.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NRR | 1.3001 | 1.2002 | 1.2200 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRCL | 1.3261 | 1.0871 | 1.2487 | ACCELERATING | 26.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LKFT | 1.4118 | 5.4963 | 1.3407 | ACCELERATING | 11.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CONY | 1.3271 | 1.1971 | 1.2780 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XEL | 1.4391 | 1.7979 | 1.3982 | STABLE | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHTR | 1.4023 | 0.7346 | 1.3690 | STABLE | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FTAI | 1.3392 | 0.6641 | 1.3086 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WULF | 1.3527 | 0.8977 | 1.3251 | STABLE | 11.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAPL | 1.3828 | 1.2031 | 1.3582 | STABLE | 7.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RDW | 1.2792 | 0.7014 | 1.2580 | STABLE | 16.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CCCC | 1.2944 | 0.5745 | 1.2740 | STABLE | 0.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DDD | 1.4927 | 0.7942 | 1.4918 | STABLE | 14.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ORCL | 1.4173 | 2.7435 | 1.4200 | STABLE | 21.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BXMT | 1.3817 | 5.2121 | 1.3934 | STABLE | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SNDK | 1.3391 | 1.4169 | 1.3702 | STABLE | 25.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETHB | 1.3425 | 1.3295 | 1.3799 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QBTS | 1.4872 | 1.1769 | 1.5350 | STABLE | 28.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AI | 1.2893 | 2.5002 | 1.3395 | DECELERATING | 15.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OSPN | 1.4238 | 0.6997 | 1.4924 | DECELERATING | 10.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QLYS | 1.2838 | 1.0094 | 1.3654 | DECELERATING | 20.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BMNR | 1.4824 | 1.4056 | 1.5877 | DECELERATING | 28.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRO | 1.2900 | 0.8070 | 1.4231 | DECELERATING | 24.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IOT | 1.3837 | 3.0217 | 1.5222 | DECELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NETG | 1.2898 | 0.9731 | 1.4390 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVLT | 1.3574 | 2.3344 | 1.5189 | DECELERATING | 8.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OPTX | 1.3683 | 0.3838 | 1.5426 | DECELERATING | 7.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CGNX | 1.4087 | 1.2234 | 1.5874 | DECELERATING | 7.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AKAM | 1.4287 | 2.8291 | 1.6534 | DECELERATING | 20.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OPRT | 1.2771 | n/a | 1.5314 | DECELERATING | 32.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BOT | 1.2836 | 0.5758 | 1.5529 | DECELERATING | 5.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRPT | 1.4022 | 2.7277 | 1.6723 | DECELERATING | 19.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KO | 1.3854 | 2.1076 | 1.6839 | DECELERATING | 37.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GMAB | 1.3138 | 0.4326 | 1.6141 | DECELERATING | 8.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ODD | 1.4338 | n/a | 1.7436 | DECELERATING | 39.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IAM | 1.3661 | 1.2272 | 1.6908 | DECELERATING | 22.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMDY | 1.4953 | 1.1148 | 1.8366 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXG | 1.3901 | 1.4578 | 1.7550 | DECELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHRN | 1.4792 | 1.3487 | 1.8559 | DECELERATING | 7.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BFLY | 1.3458 | 0.6845 | 1.7521 | DECELERATING | 3.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMSC | 1.4043 | 1.4377 | 1.8284 | DECELERATING | 16.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VMET | 1.4482 | 0.8898 | 2.2418 | DECELERATING | 6.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CARS | 1.3034 | 0.5731 | 2.4221 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **10 entered**, **122 left**, **2 stayed**.

- entered: ARQQ, BIIB, IONQ, LSCC, NTSK, QLYS, RBRK, RGTI, SAIL, ZS
- left: AAON, ACCV, ADTN, AKAM, ALVO, AMSC, AMZN, ANVS, ARGX, ARXS, ASML, ASUR, AVT, BAC, BITI, BMNR, BNC, BRZE, BXMT, CAL, CD, CENX, CHKP, CHPT, CHRN, CIBR, CLF, CONY, CRM, CSIQ, DEI, DLX, DOCU, DRAM, DTIL, DUOL, DXCM, ECO, EGY, EIKN, EWY, FAC, FRNM, FUN, GDDY, GDS, GFS, GIS, GTLB, GWRE, HRB, HTFL, HUT, JBS, KEY, KR, LASR, LDOS, LE, LKFT, LSTR, MAIR, MBGL, MBX, MDXG, MIRM, MRNX, MTSI, NCNO, NRG, NUVB, NVDS, NVT, NWL, ON, PATH, PBLS, PCT, PGNY, PLXS, PSIX, PTRN, QFIN, QTWO, QUBT, QUIT, RELX, RGLD, RIVN, RSI, S, SARO, SCTX, SGML, SHAZ, SIL, SILC, SKM, SLDP, SLVP, SMMT, SNDK, SNOW, SPT, STTK, SWBI, SWMR, TTAN, TTD, TTEC, TXG, TYRA, UMAC, USAR, VNCE, VRT, WCBR, WLTH, WSBC, XE, XRPC, XTND
- stayed: LAES, QNT

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 2 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 258.2s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1256 of 1521 candidates
- unpriced names: 265 of 1521 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 120 published rows - measured_from_nasdaq 101, not_subtracted 19; 19 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **265 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
