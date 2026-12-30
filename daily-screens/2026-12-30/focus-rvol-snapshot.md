---
date: 2026-12-30
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-30
focus_dir_date: 2026-12-29
screen_data_date: 2026-12-28
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 871
wider_universe_source: focus+master+17
wider_universe_size: 859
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
upstream: /workspace/daily-screens/2026-12-29/focus.md
names_unpriced: 179
published_rows: 68
selectivity: broad_tape
universe_median_rvol: 0.6302
universe_p90_rvol: 1.5872
universe_share_ge_1_5_pct: 12.14
universe_crossings: 56
---

# Focus RVOL snapshot - 2026-12-30 09:45 ET (cron #07)

## TL;DR
- **692 of 871** names scored (12 focus + 859 wider union); **68 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 28 of 68 published** (40 Liquid); **33 near misses**; **18 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **12.14% of the 692 scored names cleared the 1.5x bar** (median 0.6302x, p90 1.5872x) and there were **56 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: RCI (ACCELERATING), MITK (ACCELERATING), PD (ACCELERATING), ABUS (ACCELERATING), RBRK (ACCELERATING), OKTA (ACCELERATING), S (ACCELERATING), VNET (ACCELERATING), BB (ACCELERATING), AVXL (ACCELERATING), GEN (STABLE), ALLT (DECELERATING), JBLU (DECELERATING), NFE (DECELERATING), XRPN (DECELERATING), SHAZ (DECELERATING), FRMI (DECELERATING), SMDS (DECELERATING).** **10 are still building and 7 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **19 building vs 12 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 859 names from focus+master+17
- scored: 692; unscored: 179; published rows: 68
- **the scored universe's distribution** (the context for every count below): median 0.6302x, p75 1.0174x, p90 1.5872x, p99 4.7028x; 16.91% at or above 1.275x, **12.14% at or above 1.5x**, 6.07% at or above 2x, 2.6% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRML | 3.90 | 0.526 | 3.2144 | 3.2135 | 0.3496 | STABLE | 3.4114 | recomputed_same_feed | 4.4251 | 29.92 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| YOU | 61.61 | 0.112 | 2.6138 | 1.1632 | 0.0282 | ACCELERATING | 11.3072 | recomputed_same_feed | 11.4701 | 7.52 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 6.80 | 0.383 | 2.1513 | 2.3844 | 0.2882 | DECELERATING | 1.8868 | recomputed_same_feed | 2.2360 | 18.67 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WHR | 20.02 | 0.0348 | 1.3455 | 1.0655 | 0.0161 | ACCELERATING | 0.5305 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALOY | 5.15 | 0.145 | 1.2162 | 1.5310 | 0.1167 | DECELERATING | 2.0266 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UAMY | 3.02 | 0.106 | 0.9224 | 1.0068 | 0.0747 | DECELERATING | 1.7327 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNDK | 87.36 | 0.143 | 0.7461 | 0.7217 | 0.0957 | STABLE | 0.7573 | recomputed_same_feed | 0.7322 | -3.25 | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UUUU | 6.55 | 0.0854 | 0.7039 | 0.7321 | 0.0539 | STABLE | 1.1867 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANT | 152.43 | 0.0764 | 0.6203 | 0.6243 | 0.0491 | STABLE | 0.5385 | recomputed_same_feed | 0.5202 | -3.38 | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CIFR | 6.68 | 0.0686 | 0.5194 | 0.6279 | 0.0438 | DECELERATING | 0.7463 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BSP | 43.23 | 0.0304 | 0.4072 | 0.4916 | 0.0194 | DECELERATING | 1.0773 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALLT | 10.81 | 0.777 | 11.8523 | 12.7274 | 0.4523 | DECELERATING | 1.0962 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AVXL | 0.53 | 0.556 | 9.1171 | 8.9146 | 0.3414 | ACCELERATING | 1.4207 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FRMI | 2.00 | 0.496 | 8.9328 | 10.7256 | 0.3717 | DECELERATING | 0.7490 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ABUS | 2.98 | 0.177 | 7.6133 | 6.2176 | 0.1081 | ACCELERATING | 0.4216 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XPOF | 4.79 | 0.169 | 6.7615 | 8.4897 | 0.0771 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SMDS | 10.68 | 0.337 | 6.2109 | 8.5811 | 0.3112 | DECELERATING | 1.1199 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| S | 39.49 | 0.383 | 4.9855 | 4.1756 | 0.1877 | ACCELERATING | 1.0626 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OKTA | 260.30 | 0.431 | 4.7028 | 3.8424 | 0.2349 | ACCELERATING | 1.3137 | recomputed_same_feed | 1.3528 | 2.86 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHAZ | 31.17 | 0.566 | 4.5782 | 6.2396 | 0.4618 | DECELERATING | 0.9049 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EDHL | 8.01 | 0.678 | 4.3016 | 0.7269 | 0.0757 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XRPN | 7.95 | 0.324 | 4.1993 | 5.8555 | 0.2752 | DECELERATING | 0.3855 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NFE | 6.19 | 0.287 | 3.9026 | 5.5357 | 0.1943 | DECELERATING | 1.4799 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RBRK | 162.40 | 0.26 | 3.7931 | 2.7760 | 0.1191 | ACCELERATING | 0.9514 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UP | 1.83 | 0.192 | 3.2118 | 4.6206 | 0.0817 | DECELERATING | 2.0093 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBLU | 3.40 | 0.172 | 3.1952 | 4.7858 | 0.1426 | DECELERATING | 0.9298 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MITK | 19.33 | 0.208 | 3.1838 | 1.6038 | 0.0722 | ACCELERATING | 0.4642 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JMKE | 18.52 | 0.0874 | 3.0365 | 5.4328 | 0.0799 | DECELERATING | 1.8120 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BB | 14.04 | 0.368 | 2.9804 | 2.6361 | 0.1651 | ACCELERATING | 0.4964 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CTY | 21.90 | 0.0813 | 2.9572 | 1.0910 | 0.0087 | ACCELERATING | 2.7700 | recomputed_same_feed | 2.5819 | -1.93 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PD | 17.49 | 0.0715 | 2.9481 | 1.5384 | 0.0200 | ACCELERATING | 1.4318 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RCI | 39.01 | 0.0899 | 2.9156 | 0.1575 | 0.0023 | ACCELERATING | 1.1906 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GNK | 25.85 | 0.0823 | 2.8139 | 0.9018 | 0.0199 | ACCELERATING | 2.6698 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VNET | 1.88 | 0.136 | 2.7941 | 2.0938 | 0.0502 | ACCELERATING | 0.2661 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XTND | 2.40 | 0.166 | 2.6930 | 1.9434 | 0.0626 | ACCELERATING | 1.5101 | recomputed_same_feed | 1.4858 | 2.87 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GEN | 34.58 | 0.0906 | 2.6725 | 2.6409 | 0.0470 | STABLE | 0.5828 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-30 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 871
- focus roster size: 12
- wider universe size: 859
- scored: 692; unpriced: 179; published rows: 68
- Required count: 28 (of 68 published)
- Liquid count: 40
- NEAR MISS count: 33 (19 building, 12 fading)
- alert count: 18 (10 building, 7 fading)
- crossings: 18 published; **56 across all 692 scored names**
- universe distribution: median 0.6302x, p90 1.5872x; 12.14% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **RCI** - 2.9156x now vs 1.1906x on the prior session (recomputed_same_feed), close 39.01 - RVOL building 0.1575x -> 2.9156x, accumulation
- **MITK** - 3.1838x now vs 0.4642x on the prior session (recomputed_same_feed), close 19.33 - RVOL building 1.6038x -> 3.1838x, accumulation
- **PD** - 2.9481x now vs 1.4318x on the prior session (recomputed_same_feed), close 17.49 - RVOL building 1.5384x -> 2.9481x, accumulation
- **ABUS** - 7.6133x now vs 0.4216x on the prior session (recomputed_same_feed), close 2.98 - RVOL building 6.2176x -> 7.6133x, accumulation
- **RBRK** - 3.7931x now vs 0.9514x on the prior session (recomputed_same_feed), close 162.40 - RVOL building 2.7760x -> 3.7931x, accumulation
- **OKTA** - 4.7028x now vs 1.3137x on the prior session (recomputed_same_feed), close 260.30 - RVOL building 3.8424x -> 4.7028x, accumulation
- **S** - 4.9855x now vs 1.0626x on the prior session (recomputed_same_feed), close 39.49 - RVOL building 4.1756x -> 4.9855x, accumulation
- **VNET** - 2.7941x now vs 0.2661x on the prior session (recomputed_same_feed), close 1.88 - RVOL building 2.0938x -> 2.7941x, accumulation
- **BB** - 2.9804x now vs 0.4964x on the prior session (recomputed_same_feed), close 14.04 - RVOL building 2.6361x -> 2.9804x, accumulation
- **AVXL** - 9.1171x now vs 1.4207x on the prior session (recomputed_same_feed), close 0.53 - RVOL building 8.9146x -> 9.1171x, accumulation
- **GEN** - 2.6725x now vs 0.5828x on the prior session (recomputed_same_feed), close 34.58 - RVOL flat 2.6409x -> 2.6725x
- **ALLT** - 11.8523x now vs 1.0962x on the prior session (recomputed_same_feed), close 10.81 - RVOL fading 12.7274x -> 11.8523x, distribution
- **JBLU** - 3.1952x now vs 0.9298x on the prior session (recomputed_same_feed), close 3.40 - RVOL fading 4.7858x -> 3.1952x, distribution
- **NFE** - 3.9026x now vs 1.4799x on the prior session (recomputed_same_feed), close 6.19 - RVOL fading 5.5357x -> 3.9026x, distribution
- **XRPN** - 4.1993x now vs 0.3855x on the prior session (recomputed_same_feed), close 7.95 - RVOL fading 5.8555x -> 4.1993x, distribution
- **SHAZ** - 4.5782x now vs 0.9049x on the prior session (recomputed_same_feed), close 31.17 - RVOL fading 6.2396x -> 4.5782x, distribution
- **FRMI** - 8.9328x now vs 0.7490x on the prior session (recomputed_same_feed), close 2.00 - RVOL fading 10.7256x -> 8.9328x, distribution
- **SMDS** - 6.2109x now vs 1.1199x on the prior session (recomputed_same_feed), close 10.68 - RVOL fading 8.5811x -> 6.2109x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 19 building against 12 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| AMPL | 1.4679 | 0.6591 | 0.3805 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BWET | 1.3237 | n/a | 0.4847 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVLT | 1.4750 | 1.4258 | 0.8344 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DDOG | 1.3653 | 0.4236 | 0.7766 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTE | 1.4453 | 0.9638 | 0.8595 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FUBO | 1.3217 | 1.3044 | 0.7878 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLUG | 1.4566 | 1.5865 | 0.9312 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIGR | 1.3530 | 0.4944 | 0.9115 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MITT | 1.3415 | 1.7327 | 0.9184 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NESR | 1.3279 | n/a | 0.9095 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NMAX | 1.4148 | 0.7745 | 1.0260 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLTR | 1.3721 | 0.5860 | 1.0171 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CDZI | 1.4799 | 1.3590 | 1.1298 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TRMD | 1.4986 | 0.9131 | 1.1605 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STUB | 1.4735 | 1.1621 | 1.1883 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WHR | 1.3455 | 0.5305 | 1.0655 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UMAC | 1.2920 | 1.1239 | 1.0808 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLAY | 1.3859 | 0.5834 | 1.3063 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRRR | 1.3185 | 1.5371 | 1.2521 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PSEC | 1.3759 | 0.7204 | 1.3484 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GPRO | 1.2762 | 3.7475 | 1.2549 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TLS | 1.4530 | 1.7722 | 1.6111 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ITUB | 1.4918 | 0.7342 | 1.6615 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DLTR | 1.4927 | 0.8102 | 1.7132 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HIVE | 1.4672 | 1.2433 | 1.6938 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PBR | 1.2930 | 1.2919 | 1.5439 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LEGN | 1.3828 | 0.8235 | 1.6864 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UTI | 1.2936 | 5.1446 | 1.6666 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGTI | 1.4086 | 2.2208 | 1.8224 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QMCO | 1.3494 | 0.6786 | 1.8969 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EXTR | 1.4422 | 0.3234 | 2.0396 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SGHT | 1.3594 | 1.7112 | 1.9815 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MDLN | 1.4472 | 0.8871 | 2.4053 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **6 entered**, **53 left**, **5 stayed**.

- entered: ALOY, BSP, CIFR, UAMY, UUUU, WHR
- left: AGLT, ALMU, ARQQ, BTE, CADL, CDZI, CMBT, CMRC, CNQ, CTY, DHT, DSX, ECO, ENVX, EOSE, FIRY, GCTS, GFUZ, GILT, GLBE, GLXY, GRML, INFQ, IONQ, IREN, ITRG, LCID, LZM, MSTR, NB, NIO, NLST, NNE, NVA, NVDA, OKTA, ONDS, PSNY, QMCO, RCAT, RERE, REXC, RGTI, SERV, SWMR, TII, TSHA, UTI, WGMI, XIFR, XPEV, XRX, XTND
- stayed: ANT, CRML, SNDK, USAR, YOU

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 5 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 138.3s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 692 of 871 candidates
- unpriced names: 179 of 871 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 68 published rows - not_subtracted 68; 68 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **179 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
