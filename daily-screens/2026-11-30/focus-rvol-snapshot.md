---
date: 2026-11-30
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-11-30
focus_dir_date: 2026-11-27
screen_data_date: 2026-11-25
lag_sessions: 2
universe_source: focus_plus_wider
universe_size: 1944
wider_universe_source: focus+master+17
wider_universe_size: 1932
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
upstream: /workspace/daily-screens/2026-11-27/focus.md
names_unpriced: 365
published_rows: 130
selectivity: broad_tape
universe_median_rvol: 0.7678
universe_p90_rvol: 1.5441
universe_share_ge_1_5_pct: 10.96
universe_crossings: 110
---

# Focus RVOL snapshot - 2026-11-30 09:45 ET (cron #07)

## TL;DR
- **1579 of 1944** names scored (12 focus + 1932 wider union); **130 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 130 published** (104 Liquid); **94 near misses**; **11 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **10.96% of the 1579 scored names cleared the 1.5x bar** (median 0.7678x, p90 1.5441x) and there were **110 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: LFST (ACCELERATING), SUI (ACCELERATING), ST (ACCELERATING), REG (ACCELERATING), CADL (DECELERATING), SHAZ (DECELERATING), SERV (DECELERATING), LIFE (DECELERATING), PGNY (DECELERATING), SMMT (DECELERATING), LAES (DECELERATING).** **4 are still building and 7 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **50 building vs 38 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1932 names from focus+master+17
- scored: 1579; unscored: 365; published rows: 130
- **the scored universe's distribution** (the context for every count below): median 0.7678x, p75 1.078x, p90 1.5441x, p99 4.6391x; 16.91% at or above 1.275x, **10.96% at or above 1.5x**, 5.89% at or above 2x, 2.79% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHTR | 149.05 | 0.0748 | 1.8390 | 2.0560 | 0.0448 | DECELERATING | 2.2209 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1976 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RH | 109.57 | 0.0779 | 1.3948 | 0.6418 | 0.0211 | ACCELERATING | 1.1500 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 1310 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ASTS | 28.79 | 0.143 | 1.1463 | 1.0051 | 0.0797 | ACCELERATING | 1.4065 | recomputed_same_feed | 1.3835 | -1.64 | Liquid | WATCH | 586699 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CAR | 142.81 | 0.0299 | 1.1063 | 1.4530 | 0.0217 | DECELERATING | 2.4750 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 1838 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LI | 12.28 | 0.127 | 1.0668 | 0.9453 | 0.0799 | ACCELERATING | n/a | unavailable | n/a | n/a | Liquid | WATCH | 65992 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BTDR | 3.47 | 0.086 | 0.8518 | 0.7577 | 0.0460 | ACCELERATING | 0.6914 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 122529 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QXO | 12.26 | 0.0445 | 0.8236 | 0.7579 | 0.0223 | ACCELERATING | 0.9351 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 39977 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JOBY | 4.04 | 0.0762 | 0.7728 | 0.7783 | 0.0498 | STABLE | 1.1812 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 529910 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AADX | 8.03 | 0.0323 | 0.6064 | 0.2159 | 0.0075 | ACCELERATING | 1.2294 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 1818 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARRY | 4.33 | 0.0358 | 0.5942 | 0.5788 | 0.0203 | STABLE | 2.2671 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 20639 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| INIO | 13.31 | 0.0231 | 0.4722 | 0.4558 | 0.0115 | STABLE | 0.9100 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 15848 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHLS | 7.31 | 0.0169 | 0.3281 | 0.3396 | 0.0086 | STABLE | 0.4811 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 10259 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LFST | 13.90 | 1.11 | 38.9329 | 34.2191 | 0.5686 | ACCELERATING | 0.6309 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 838669 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 1.85 | 5.12 | 32.3607 | 44.0694 | 4.4581 | DECELERATING | 0.7382 | recomputed_same_feed | 1.4696 | 99.08 | RVOL Required | ALERT | 40403053 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AMOD | 0.69 | 0.819 | 25.2317 | 36.0082 | 0.8013 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 928754 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KNTK | 56.62 | 1.08 | 21.2628 | 30.3193 | 0.8759 | DECELERATING | 4.1514 | recomputed_same_feed | 4.9241 | 19.75 | RVOL Required | WATCH | 876930 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CADL | 2.81 | 2.05 | 14.2576 | 14.7249 | 1.5245 | DECELERATING | 0.1032 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1577876 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARQQ | 15.99 | 1.18 | 11.8598 | 14.7306 | 0.8894 | DECELERATING | 1.8982 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 206785 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNDK | 93.40 | 0.266 | 11.6554 | 12.2332 | 0.1844 | DECELERATING | 9.3842 | recomputed_same_feed | 9.3676 | -0.18 | RVOL Required | WATCH | 11397565 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SMMT | 17.62 | 1.46 | 11.3535 | 19.8058 | 1.2423 | DECELERATING | 0.2066 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8661392 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SR | 84.66 | 0.201 | 9.5049 | 9.7209 | 0.1413 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 10585 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SUI | 118.44 | 0.103 | 6.1145 | 3.4034 | 0.0326 | ACCELERATING | 0.5613 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 868 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LIFE | 31.97 | 0.342 | 5.6263 | 6.8148 | 0.2117 | DECELERATING | 0.3404 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 72123 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REG | 74.46 | 0.147 | 5.5863 | 5.3854 | 0.0855 | ACCELERATING | 0.7102 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6586 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALVO | 3.68 | 0.323 | 4.9762 | 1.6437 | 0.0558 | ACCELERATING | 9.3768 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 17491 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SERV | 2.76 | 0.524 | 4.8167 | 5.6536 | 0.3906 | DECELERATING | 0.9785 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1013061 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRVS | 11.55 | 0.234 | 4.7604 | 5.0267 | 0.1286 | DECELERATING | 2.1748 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 19768 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UTHR | 589.46 | 0.105 | 4.7498 | 5.5210 | 0.0693 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MAA | 116.15 | 0.141 | 4.6391 | 4.3374 | 0.0880 | ACCELERATING | 2.4104 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PGNY | 36.03 | 0.15 | 4.4271 | 5.9763 | 0.1262 | DECELERATING | 0.9605 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2033 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AMH | 32.86 | 0.091 | 4.3962 | 0.2503 | 0.0021 | ACCELERATING | 1.7736 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FINV | 2.68 | 0.173 | 4.3646 | 5.6646 | 0.1452 | DECELERATING | 2.8400 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1640 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| YPF | 33.29 | 0.21 | 4.0478 | 2.6103 | 0.0863 | ACCELERATING | 3.6741 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 61859 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHAZ | 21.89 | 0.356 | 3.9204 | 4.4106 | 0.2281 | DECELERATING | 0.4448 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 496147 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PWP | 12.32 | 0.119 | 3.6516 | 2.9474 | 0.0588 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 1982 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ATEX | 90.88 | 0.231 | 3.6225 | 6.4007 | 0.1746 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 6805 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ST | 39.33 | 0.0564 | 3.5853 | 3.2290 | 0.0271 | ACCELERATING | 0.7552 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 553 | measured_from_nasdaq | 2026-11-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1944
- focus roster size: 12
- wider universe size: 1932
- scored: 1579; unpriced: 365; published rows: 130
- Required count: 26 (of 130 published)
- Liquid count: 104
- NEAR MISS count: 94 (50 building, 38 fading)
- alert count: 11 (4 building, 7 fading)
- crossings: 11 published; **110 across all 1579 scored names**
- universe distribution: median 0.7678x, p90 1.5441x; 10.96% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **LFST** - 38.9329x now vs 0.6309x on the prior session (recomputed_same_feed), close 13.90 - RVOL building 34.2191x -> 38.9329x, accumulation
- **SUI** - 6.1145x now vs 0.5613x on the prior session (recomputed_same_feed), close 118.44 - RVOL building 3.4034x -> 6.1145x, accumulation
- **ST** - 3.5853x now vs 0.7552x on the prior session (recomputed_same_feed), close 39.33 - RVOL building 3.2290x -> 3.5853x, accumulation
- **REG** - 5.5863x now vs 0.7102x on the prior session (recomputed_same_feed), close 74.46 - RVOL building 5.3854x -> 5.5863x, accumulation
- **CADL** - 14.2576x now vs 0.1032x on the prior session (recomputed_same_feed), close 2.81 - RVOL fading 14.7249x -> 14.2576x, distribution
- **SHAZ** - 3.9204x now vs 0.4448x on the prior session (recomputed_same_feed), close 21.89 - RVOL fading 4.4106x -> 3.9204x, distribution
- **SERV** - 4.8167x now vs 0.9785x on the prior session (recomputed_same_feed), close 2.76 - RVOL fading 5.6536x -> 4.8167x, distribution
- **LIFE** - 5.6263x now vs 0.3404x on the prior session (recomputed_same_feed), close 31.97 - RVOL fading 6.8148x -> 5.6263x, distribution
- **PGNY** - 4.4271x now vs 0.9605x on the prior session (recomputed_same_feed), close 36.03 - RVOL fading 5.9763x -> 4.4271x, distribution
- **SMMT** - 11.3535x now vs 0.2066x on the prior session (recomputed_same_feed), close 17.62 - RVOL fading 19.8058x -> 11.3535x, distribution
- **LAES** - 32.3607x now vs 0.7382x on the prior session (recomputed_same_feed), close 1.85 - RVOL fading 44.0694x -> 32.3607x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 50 building against 38 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| EPRX | 1.4258 | 1.1466 | 0.0568 | ACCELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XCEM | 1.2940 | n/a | 0.0856 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELS | 1.2982 | 1.2616 | 0.1733 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PAR | 1.4680 | 1.6221 | 0.3601 | ACCELERATING | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAI | 1.4157 | 1.3164 | 0.6422 | ACCELERATING | 3.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RH | 1.3948 | 1.1500 | 0.6418 | ACCELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FCN | 1.3464 | 0.7146 | 0.6011 | ACCELERATING | 4.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| W | 1.2832 | 1.2879 | 0.6558 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WM | 1.4679 | 0.7393 | 0.9321 | ACCELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RING | 1.4281 | 2.3251 | 0.9031 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LYG | 1.3153 | 0.5046 | 0.8018 | ACCELERATING | 10.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VCYT | 1.3937 | 0.7022 | 0.9245 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IPX | 1.3236 | 1.0156 | 0.8613 | ACCELERATING | 14.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ROCK | 1.2784 | n/a | 0.8170 | ACCELERATING | 16.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADEA | 1.2961 | 0.7065 | 0.8660 | ACCELERATING | 20.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LIME | 1.3363 | 0.7288 | 0.9183 | ACCELERATING | 5.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSHR | 1.3133 | 0.3860 | 0.8958 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ITW | 1.3808 | 0.4985 | 1.0043 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GPCR | 1.2885 | 2.6812 | 0.9185 | ACCELERATING | 10.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NDAQ | 1.3006 | 0.7899 | 0.9393 | ACCELERATING | 2.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TEM | 1.3215 | 0.9731 | 0.9756 | ACCELERATING | 11.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CORZ | 1.4021 | 1.0602 | 1.0645 | ACCELERATING | 12.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEEL | 1.3878 | 1.0273 | 1.0642 | ACCELERATING | 14.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FND | 1.2792 | 0.7716 | 0.9591 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACCV | 1.3783 | 0.4709 | 1.0645 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEYS | 1.3634 | 0.7969 | 1.0612 | ACCELERATING | 17.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VLY | 1.3972 | 0.7813 | 1.1158 | ACCELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALLT | 1.3134 | n/a | 1.0320 | ACCELERATING | 29.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WTRG | 1.3877 | 0.4754 | 1.1334 | ACCELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KGC | 1.3069 | 0.8651 | 1.0530 | ACCELERATING | 8.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGI | 1.3263 | 1.1989 | 1.0762 | ACCELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GDXJ | 1.3765 | 1.2637 | 1.1301 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MTCH | 1.3533 | 0.9638 | 1.1108 | ACCELERATING | 2.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SWMR | 1.3263 | 0.7769 | 1.0933 | ACCELERATING | 8.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DPRO | 1.4020 | 1.6593 | 1.1693 | ACCELERATING | 14.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XP | 1.2833 | 9.6893 | 1.0637 | ACCELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JBL | 1.3404 | 0.9306 | 1.1235 | ACCELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRIP | 1.3664 | 0.9063 | 1.1711 | ACCELERATING | 2.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVEX | 1.4388 | 1.0424 | 1.2500 | ACCELERATING | 6.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MA | 1.3147 | 1.1303 | 1.1294 | ACCELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NLY | 1.4058 | 0.7943 | 1.2375 | ACCELERATING | 3.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GDYN | 1.4069 | 1.4742 | 1.2460 | ACCELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EG | 1.3559 | 0.9983 | 1.2045 | ACCELERATING | 12.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPG | 1.4405 | 0.6818 | 1.3163 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SOXX | 1.2870 | 1.0511 | 1.1869 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSCC | 1.4114 | 0.8660 | 1.3188 | ACCELERATING | 9.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SCZM | 1.4246 | 1.2198 | 1.3433 | ACCELERATING | 22.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HPQ | 1.3205 | 1.5313 | 1.2446 | ACCELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CENX | 1.4852 | 1.1604 | 1.4165 | ACCELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RELY | 1.3817 | 1.4876 | 1.3301 | ACCELERATING | 8.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WDC | 1.3726 | 0.9840 | 1.3326 | STABLE | 18.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SKHY | 1.3071 | 0.9048 | 1.2902 | STABLE | 35.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| URI | 1.3653 | 0.7989 | 1.3793 | STABLE | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LQDA | 1.4271 | 0.9372 | 1.4553 | STABLE | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PYPD | 1.4451 | 1.4812 | 1.4768 | STABLE | 13.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HLF | 1.3186 | 2.3335 | 1.3564 | STABLE | 3.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AZN | 1.3001 | 0.9612 | 1.3560 | DECELERATING | 11.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| T | 1.3747 | 0.8673 | 1.4324 | DECELERATING | 14.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GMAB | 1.3198 | 0.9176 | 1.3839 | DECELERATING | 10.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KOID | 1.4401 | 0.6044 | 1.5048 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENTG | 1.2916 | 0.5138 | 1.3792 | DECELERATING | 4.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MCHP | 1.3958 | 0.7670 | 1.5081 | DECELERATING | 11.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INO | 1.4432 | 0.9164 | 1.5580 | DECELERATING | 22.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WPM | 1.3164 | 1.5066 | 1.4342 | DECELERATING | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BST | 1.3662 | 0.8107 | 1.4872 | DECELERATING | 6.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HMC | 1.4519 | 0.7986 | 1.5860 | DECELERATING | 4.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QMCO | 1.3576 | 0.4330 | 1.5073 | DECELERATING | 11.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PBF | 1.4419 | 1.1042 | 1.6106 | DECELERATING | 4.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BXSL | 1.3313 | 0.6852 | 1.5327 | DECELERATING | 2.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| M | 1.3304 | 0.8215 | 1.5444 | DECELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VPG | 1.2797 | 1.5251 | 1.4992 | DECELERATING | 11.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACMR | 1.4115 | 2.0782 | 1.6437 | DECELERATING | 22.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KDK | 1.4157 | 0.8708 | 1.6516 | DECELERATING | 19.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EWY | 1.2790 | 1.1517 | 1.5223 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BB | 1.3722 | 0.6166 | 1.6427 | DECELERATING | 29.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EQX | 1.3410 | 1.0836 | 1.6168 | DECELERATING | 11.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AU | 1.2911 | 0.7721 | 1.5737 | DECELERATING | 36.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SBLK | 1.3076 | 1.6202 | 1.5933 | DECELERATING | 24.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BOT | 1.4886 | 0.8603 | 1.8390 | DECELERATING | 28.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MKSI | 1.3432 | 0.6304 | 1.6939 | DECELERATING | 30.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADTN | 1.4881 | 0.6809 | 1.8514 | DECELERATING | 14.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLB | 1.4243 | 0.9971 | 1.8429 | DECELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SBRA | 1.3652 | 0.7563 | 1.8118 | DECELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTEC | 1.4921 | 3.3138 | 2.0604 | DECELERATING | 5.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CMPS | 1.3673 | 2.6627 | 1.9566 | DECELERATING | 23.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAS | 1.4683 | 1.8943 | 2.1166 | DECELERATING | 20.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENPH | 1.4215 | 3.4911 | 2.0735 | DECELERATING | 14.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MIRM | 1.3948 | 0.6230 | 2.0818 | DECELERATING | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BSTZ | 1.2898 | 0.7390 | 2.0366 | DECELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JBIO | 1.3263 | 0.3338 | 2.0735 | DECELERATING | 0.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ULCC | 1.4292 | 0.6832 | 2.1859 | DECELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FBIN | 1.4149 | 1.0103 | 2.3286 | DECELERATING | 4.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CNXT | 1.4752 | 1.6289 | 2.5278 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CCCC | 1.3398 | 0.8477 | 3.7237 | DECELERATING | 4.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **11 entered**, **107 left**, **1 stayed**.

- entered: AADX, ARRY, BTDR, CAR, CHTR, INIO, JOBY, LI, QXO, RH, SHLS
- left: AEE, AFYA, AGLT, AIRJ, ALKS, AMTM, ANF, APP, AVBH, BBD, BCAX, BG, BLBD, BZ, CELC, CGGR, COGT, DE, DFTX, DKS, ECHO, EMBC, ERO, EWZS, FDTX, FMTM, FOUR, FRT, FULT, GDX, GDXY, GDYN, GGAL, GLUE, GLXY, GNTX, GOLD, GSK, HPQ, HRI, HURN, IBN, INSM, INTR, IP, IPGP, IQMX, JAKK, JD, KMB, KMX, KNTK, KRG, KRMN, KSS, LAES, LEGN, LZM, METC, MFG, MMED, MOMO, MUX, NAMS, NATL, NDSN, NEXT, OBX, OGG, OVV, PAAS, PAR, PBR, PLUG, RBLX, RBRK, RDY, RELY, RES, SBS, SETM, SHMD, SLV, SN, SNDK, SNEX, STNE, STOK, SUPX, SWX, TFX, TGTX, TMDX, TRLV, TSAT, UEC, USDE, VERA, VNDA, VNET, VPG, VYX, WLDN, WPM, WRD, XNTK, XP
- stayed: ASTS

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 1 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 382.2s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1579 of 1944 candidates
- unpriced names: 365 of 1944 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 130 published rows - measured_from_nasdaq 117, not_subtracted 13; 13 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **365 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
