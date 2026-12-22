---
date: 2026-12-22
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-22
focus_dir_date: 2026-12-21
screen_data_date: 2026-12-18
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1431
wider_universe_source: focus+master+17
wider_universe_size: 1419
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
upstream: /workspace/daily-screens/2026-12-21/focus.md
names_unpriced: 261
published_rows: 87
selectivity: broad_tape
universe_median_rvol: 0.6722
universe_p90_rvol: 1.6232
universe_share_ge_1_5_pct: 11.79
universe_crossings: 82
---

# Focus RVOL snapshot - 2026-12-22 09:45 ET (cron #07)

## TL;DR
- **1170 of 1431** names scored (12 focus + 1419 wider union); **87 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 87 published** (61 Liquid); **51 near misses**; **13 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **11.79% of the 1170 scored names cleared the 1.5x bar** (median 0.6722x, p90 1.6232x) and there were **82 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: PDBC (ACCELERATING), ELF (ACCELERATING), DJT (ACCELERATING), BBWI (ACCELERATING), PAYO (STABLE), BTDR (DECELERATING), BIOA (DECELERATING), AGNT (DECELERATING), BTG (DECELERATING), CAG (DECELERATING), KKR (DECELERATING), PEPG (DECELERATING), XRX (DECELERATING).** **4 are still building and 8 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **18 building vs 27 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1419 names from focus+master+17
- scored: 1170; unscored: 261; published rows: 87
- **the scored universe's distribution** (the context for every count below): median 0.6722x, p75 1.0174x, p90 1.6232x, p99 4.5734x; 16.15% at or above 1.275x, **11.79% at or above 1.5x**, 5.56% at or above 2x, 2.65% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTDR | 2.97 | 0.145 | 1.6216 | 2.1526 | 0.1234 | DECELERATING | 1.0899 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHPT | 12.77 | 0.102 | 1.2895 | 1.2567 | 0.0619 | STABLE | 1.7027 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LUNR | 10.51 | 0.124 | 1.2036 | 1.3136 | 0.0839 | DECELERATING | 2.4508 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANT | 142.40 | 0.127 | 1.1427 | 1.0934 | 0.0779 | STABLE | 2.1898 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SMR | 2.87 | 0.094 | 1.1118 | 0.8951 | 0.0549 | ACCELERATING | 3.7786 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNT | 65.97 | 0.119 | 1.0224 | 1.0285 | 0.0704 | STABLE | 1.6746 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLY | 21.00 | 0.0592 | 0.9952 | 0.8183 | 0.0326 | ACCELERATING | 2.7988 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JOBY | 3.66 | 0.0827 | 0.9694 | 0.9724 | 0.0579 | STABLE | 2.1058 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RGTI | 12.00 | 0.121 | 0.8872 | 1.0409 | 0.0822 | DECELERATING | 2.0909 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 2.74 | 0.147 | 0.6502 | 0.6311 | 0.1026 | STABLE | 1.0248 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AMPX | 8.35 | 0.0569 | 0.6489 | 0.6152 | 0.0300 | STABLE | 1.5077 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARQQ | 19.43 | 0.0852 | 0.6139 | 0.7692 | 0.0621 | DECELERATING | 1.5782 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XRX | 1.23 | 0.897 | 24.1186 | 33.3299 | 0.6317 | DECELERATING | 0.4581 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TAC | 15.43 | 0.926 | 13.7382 | 16.2933 | 0.9049 | DECELERATING | 18.6907 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PEPG | 5.06 | 0.379 | 10.2010 | 17.7598 | 0.2892 | DECELERATING | 0.8805 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SMWB | 9.14 | 0.359 | 6.9115 | 0.6653 | 0.0173 | ACCELERATING | 2.3698 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MP | 39.25 | 0.659 | 6.6666 | 6.0141 | 0.3241 | ACCELERATING | 1.9647 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PAYO | 7.22 | 0.253 | 6.6296 | 6.5950 | 0.2146 | STABLE | 1.3278 | recomputed_same_feed | 1.3808 | 3.99 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LEGN | 16.61 | 0.386 | 6.4777 | 6.5217 | 0.2083 | STABLE | 1.8774 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FLO | 5.04 | 0.249 | 6.4171 | 6.9581 | 0.1541 | DECELERATING | 2.5314 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ELF | 97.39 | 0.249 | 5.9092 | 4.7581 | 0.1297 | ACCELERATING | 1.0035 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AGNT | 2.64 | 0.127 | 5.3981 | 6.8294 | 0.1071 | DECELERATING | 1.4508 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PAYS | 16.70 | 0.185 | 4.7689 | 4.1444 | 0.1043 | ACCELERATING | 2.0910 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KKR | 93.32 | 0.167 | 4.6528 | 7.8815 | 0.1571 | DECELERATING | 0.4859 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VOYG | 22.24 | 0.165 | 4.5734 | 6.2007 | 0.1361 | DECELERATING | 1.7892 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BIOA | 5.47 | 0.284 | 4.5663 | 5.5821 | 0.1780 | DECELERATING | 0.9010 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UAMY | 2.45 | 0.4 | 4.4679 | 4.3561 | 0.2210 | ACCELERATING | 1.9307 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VSNT | 40.72 | 0.0797 | 4.3817 | 5.0160 | 0.0449 | DECELERATING | 1.5547 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BTG | 4.84 | 0.219 | 4.3545 | 6.2088 | 0.2005 | DECELERATING | 0.8692 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CAG | 13.09 | 0.117 | 4.2785 | 6.2561 | 0.1092 | DECELERATING | 1.2886 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PDBC | 10.90 | 0.123 | 4.2745 | 1.7540 | 0.0261 | ACCELERATING | 0.8372 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DJT | 2.65 | 0.511 | 4.0038 | 2.9121 | 0.2660 | ACCELERATING | 1.3011 | recomputed_same_feed | 1.3187 | 1.43 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IMRX | 2.83 | 0.237 | 3.9514 | 5.9520 | 0.1425 | DECELERATING | 2.4706 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EOSE | 1.45 | 0.325 | 3.8601 | 4.9300 | 0.2752 | DECELERATING | 1.9254 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OMER | 15.38 | 0.136 | 3.7577 | 3.6032 | 0.0867 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TM | 221.14 | 0.296 | 3.7038 | 5.1193 | 0.2647 | DECELERATING | 1.6386 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BBWI | 13.98 | 0.101 | 3.3834 | 3.0333 | 0.0448 | ACCELERATING | 1.2768 | recomputed_same_feed | 1.3290 | 8.09 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-22 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1431
- focus roster size: 12
- wider universe size: 1419
- scored: 1170; unpriced: 261; published rows: 87
- Required count: 26 (of 87 published)
- Liquid count: 61
- NEAR MISS count: 51 (18 building, 27 fading)
- alert count: 13 (4 building, 8 fading)
- crossings: 13 published; **82 across all 1170 scored names**
- universe distribution: median 0.6722x, p90 1.6232x; 11.79% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **PDBC** - 4.2745x now vs 0.8372x on the prior session (recomputed_same_feed), close 10.90 - RVOL building 1.7540x -> 4.2745x, accumulation
- **ELF** - 5.9092x now vs 1.0035x on the prior session (recomputed_same_feed), close 97.39 - RVOL building 4.7581x -> 5.9092x, accumulation
- **DJT** - 4.0038x now vs 1.3011x on the prior session (recomputed_same_feed), close 2.65 - RVOL building 2.9121x -> 4.0038x, accumulation
- **BBWI** - 3.3834x now vs 1.2768x on the prior session (recomputed_same_feed), close 13.98 - RVOL building 3.0333x -> 3.3834x, accumulation
- **PAYO** - 6.6296x now vs 1.3278x on the prior session (recomputed_same_feed), close 7.22 - RVOL flat 6.5950x -> 6.6296x
- **BTDR** - 1.6216x now vs 1.0899x on the prior session (recomputed_same_feed), close 2.97 - RVOL fading 2.1526x -> 1.6216x, distribution
- **BIOA** - 4.5663x now vs 0.9010x on the prior session (recomputed_same_feed), close 5.47 - RVOL fading 5.5821x -> 4.5663x, distribution
- **AGNT** - 5.3981x now vs 1.4508x on the prior session (recomputed_same_feed), close 2.64 - RVOL fading 6.8294x -> 5.3981x, distribution
- **BTG** - 4.3545x now vs 0.8692x on the prior session (recomputed_same_feed), close 4.84 - RVOL fading 6.2088x -> 4.3545x, distribution
- **CAG** - 4.2785x now vs 1.2886x on the prior session (recomputed_same_feed), close 13.09 - RVOL fading 6.2561x -> 4.2785x, distribution
- **KKR** - 4.6528x now vs 0.4859x on the prior session (recomputed_same_feed), close 93.32 - RVOL fading 7.8815x -> 4.6528x, distribution
- **PEPG** - 10.2010x now vs 0.8805x on the prior session (recomputed_same_feed), close 5.06 - RVOL fading 17.7598x -> 10.2010x, distribution
- **XRX** - 24.1186x now vs 0.4581x on the prior session (recomputed_same_feed), close 1.23 - RVOL fading 33.3299x -> 24.1186x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 18 building against 27 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| BEPC | 1.3677 | 0.6923 | 0.2981 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XTND | 1.2903 | 0.7389 | 0.5080 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SGML | 1.3329 | 1.1011 | 0.5699 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ROIV | 1.4166 | 0.6874 | 0.8882 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANGX | 1.2811 | 3.5688 | 0.7663 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IDMO | 1.3859 | 0.4874 | 0.9011 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHRN | 1.3070 | 1.9499 | 0.8531 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PGEN | 1.3959 | 1.5973 | 1.0338 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTAN | 1.2944 | 1.3679 | 0.9466 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXE | 1.4644 | 3.5315 | 1.1413 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MDA | 1.2895 | 2.7877 | 0.9971 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MCHP | 1.3766 | 0.9642 | 1.0919 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PFLT | 1.3518 | 1.1491 | 1.0809 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KYMR | 1.2939 | 1.1204 | 1.0374 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELPC | 1.2905 | 1.8273 | 1.0343 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FTH | 1.3560 | 0.4124 | 1.1997 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PGY | 1.4777 | 1.4734 | 1.3679 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RZLT | 1.4736 | 1.0477 | 1.3731 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHPT | 1.2895 | 1.7027 | 1.2567 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FN | 1.4116 | 1.7549 | 1.3851 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KBH | 1.4729 | 1.9954 | 1.4732 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMD | 1.2982 | 0.9453 | 1.3077 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RDW | 1.3350 | 2.8990 | 1.3490 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALOY | 1.3449 | 1.5281 | 1.3675 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RKLB | 1.3152 | 1.9433 | 1.3733 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TER | 1.4714 | 1.1530 | 1.5406 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLS | 1.3813 | 1.0554 | 1.4542 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRDO | 1.3196 | 1.4034 | 1.3933 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LRCX | 1.3987 | 0.9704 | 1.4832 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OSPN | 1.3368 | 4.2261 | 1.4610 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVDS | 1.4173 | 1.3756 | 1.6159 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MUX | 1.3848 | 3.7319 | 1.5850 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSCC | 1.2923 | 1.1495 | 1.5173 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENVX | 1.4613 | 2.1903 | 1.6939 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LAC | 1.4048 | 1.9822 | 1.6382 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELDN | 1.3139 | 1.7222 | 1.5525 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLTR | 1.3640 | 2.0016 | 1.6188 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SATL | 1.3831 | 1.9456 | 1.6488 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAMT | 1.4822 | 1.6401 | 1.7527 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRMD | 1.4481 | 1.0540 | 1.7194 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LITE | 1.3851 | 0.9165 | 1.6729 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVT | 1.3049 | 0.6250 | 1.6599 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MPWR | 1.4269 | 1.1152 | 1.7867 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STRL | 1.4572 | 1.1494 | 1.8253 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VICR | 1.4443 | 1.9807 | 1.8460 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PDYN | 1.4111 | 2.5888 | 1.9519 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INFY | 1.2932 | 0.8440 | 1.8417 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTE | 1.3168 | 0.7622 | 1.8770 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LYNX | 1.4756 | 1.7279 | 2.2177 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHKP | 1.4273 | 0.8141 | 2.3792 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BLZE | 1.4439 | 1.0955 | 2.6654 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **12 entered**, **148 left**, **0 stayed**.

- entered: AMPX, ANT, ARQQ, BTDR, CHPT, FLY, JOBY, LAES, LUNR, QNT, RGTI, SMR
- left: AAP, ABCL, ACHC, ACRS, ADEA, AGLT, ALAB, ALMR, ALNT, AM, AMKR, AMSC, APH, APP, ASML, ASTS, AUR, AVEX, BB, BBWI, BLDP, BOT, BRUN, BRVE, C, CHTR, CIFR, CLNE, CMC, CMPS, CNH, COCO, CRDO, CRM, DAL, DAN, DJT, DLO, EH, ENPH, ERIC, ETHB, ETON, F, FPS, FWDI, GEMI, GGAL, GILT, GLXY, GO, GRAL, GRND, GRPN, HIMX, HLN, HRZN, IE, IEP, IESC, IHAK, IMAX, INIO, INO, IPSC, JBLU, LASR, LMND, LSPD, LYFT, MARA, MDXG, MLYS, MSOS, MSTR, MXL, NANO, NBIS, NCLH, NESR, NFLX, NIO, NNE, NTNX, NWCL, NXH, O, OBDC, OKLO, OKTA, ONB, ONDS, ONTO, OSPN, OTIS, PANW, PAYO, PCT, PENG, PRGS, PURR, QLYS, QMCO, QNST, QUIT, RAL, RCAT, RFIL, RITM, RKT, RUM, SA, SBLK, SDGR, SECZ, SIVR, SLVR, SOFI, SPCE, SPIR, SRV, STUB, SWBI, SYM, TCPC, TLN, TRLV, TROO, TSAT, TTAN, TWST, UEC, UI, UNIT, USAR, VKTX, VSAT, WGS, WOLF, WRD, WVE, WY, XE, XRPZ, XXI, XYZ, ZETA, ZIM
- stayed: none

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 0 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 226.6s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1170 of 1431 candidates
- unpriced names: 261 of 1431 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 87 published rows - not_subtracted 87; 87 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **261 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
