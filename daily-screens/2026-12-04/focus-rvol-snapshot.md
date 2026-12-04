---
date: 2026-12-04
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-04
focus_dir_date: 2026-12-03
screen_data_date: 2026-12-02
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1641
wider_universe_source: focus+master+17
wider_universe_size: 1629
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
upstream: /workspace/daily-screens/2026-12-03/focus.md
names_unpriced: 323
published_rows: 124
selectivity: broad_tape
universe_median_rvol: 0.7771
universe_p90_rvol: 1.7745
universe_share_ge_1_5_pct: 13.73
universe_crossings: 91
---

# Focus RVOL snapshot - 2026-12-04 09:45 ET (cron #07)

## TL;DR
- **1318 of 1641** names scored (12 focus + 1629 wider union); **124 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 27 of 124 published** (97 Liquid); **89 near misses**; **12 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **13.73% of the 1318 scored names cleared the 1.5x bar** (median 0.7771x, p90 1.7745x) and there were **91 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: CHPT (ACCELERATING), MIRM (ACCELERATING), NUVB (ACCELERATING), WLTH (ACCELERATING), DEI (ACCELERATING), TTAN (DECELERATING), LKFT (DECELERATING), TTD (DECELERATING), NRG (DECELERATING), SWBI (DECELERATING), ALVO (DECELERATING), VNCE (DECELERATING).** **5 are still building and 7 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **52 building vs 29 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1629 names from focus+master+17
- scored: 1318; unscored: 323; published rows: 124
- **the scored universe's distribution** (the context for every count below): median 0.7771x, p75 1.1677x, p90 1.7745x, p99 5.9991x; 20.49% at or above 1.275x, **13.73% at or above 1.5x**, 7.36% at or above 2x, 2.96% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PTRN | 21.48 | 0.966 | 25.5163 | 31.4155 | 0.6980 | DECELERATING | 1.5704 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 394637 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QNT | 57.44 | 0.251 | 2.4387 | 2.1339 | 0.1560 | ACCELERATING | 9.1637 | recomputed_same_feed | 11.4965 | 25.57 | RVOL Required | WATCH | 294621 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 7.60 | 0.131 | 1.0635 | 0.7704 | 0.0581 | ACCELERATING | 1.4074 | recomputed_same_feed | 1.3413 | -4.67 | Liquid | WATCH | 378131 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARGX | 1208.67 | 0.127 | 1.0104 | 0.9338 | 0.0741 | ACCELERATING | 1.2316 | recomputed_same_feed | 1.3080 | 6.20 | Liquid | WATCH | 1132 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GTLB | 56.01 | 0.0729 | 0.9140 | 0.8833 | 0.0483 | STABLE | 0.6148 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 16542 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FAC | 4.78 | 0.0777 | 0.8164 | 1.0793 | 0.0574 | DECELERATING | 1.8318 | recomputed_same_feed | 2.0281 | 10.92 | Liquid | WATCH | 12760 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LAES | 3.45 | 0.204 | 0.6630 | 0.5515 | 0.1423 | ACCELERATING | 7.0521 | recomputed_same_feed | 9.4534 | 34.50 | Liquid | WATCH | 5685451 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SMMT | 28.55 | 0.0939 | 0.6268 | 0.4321 | 0.0455 | ACCELERATING | 0.6049 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 138987 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NWL | 6.85 | 0.026 | 0.4493 | 0.4104 | 0.0143 | STABLE | 0.8352 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 3282 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PBLS | 40.09 | 0.00543 | 0.1890 | 0.0968 | 0.0014 | ACCELERATING | 1.6691 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHPT | 12.30 | 3.48 | 49.0128 | 32.4757 | 1.4302 | ACCELERATING | 0.8765 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 449449 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALVO | 4.17 | 1.84 | 21.9270 | 30.9561 | 1.2156 | DECELERATING | 0.2637 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 922524 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SWBI | 16.18 | 1.05 | 20.7692 | 26.2312 | 0.7947 | DECELERATING | 0.8994 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 104094 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DOCU | 91.11 | 0.782 | 19.3388 | 17.1938 | 0.4183 | ACCELERATING | 2.3792 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 227614 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NRG | 99.13 | 0.368 | 11.7993 | 16.8980 | 0.2496 | DECELERATING | 1.1157 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 343288 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PATH | 10.32 | 0.275 | 10.7017 | 11.1184 | 0.1724 | DECELERATING | 1.9070 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1616193 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| S | 30.80 | 0.604 | 9.7352 | 10.3825 | 0.3532 | DECELERATING | 3.3794 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 1218727 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TTD | 16.03 | 0.581 | 9.3257 | 13.6293 | 0.4465 | DECELERATING | 0.8501 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 4038945 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANVS | 1.41 | 0.565 | 6.9584 | 5.6382 | 0.2486 | ACCELERATING | 1.7205 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 228664 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LKFT | 38.96 | 0.596 | 6.4154 | 7.8001 | 0.4514 | DECELERATING | 0.9424 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 5720 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VNCE | 10.61 | 0.598 | 6.3835 | 16.2959 | 0.5879 | DECELERATING | 1.1543 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 23257 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NUVB | 5.53 | 0.194 | 6.0143 | 2.4213 | 0.0358 | ACCELERATING | 0.7765 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 8910 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GWRE | 147.40 | 0.205 | 5.9991 | 7.1799 | 0.1160 | DECELERATING | 7.0355 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 26216 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AKAM | 107.43 | 0.363 | 5.6342 | 3.3539 | 0.1207 | ACCELERATING | 3.3790 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 108578 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HRB | 50.08 | 0.14 | 5.4857 | 4.9260 | 0.0705 | ACCELERATING | 3.0382 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 2851 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BXMT | 11.16 | 0.166 | 5.2503 | 3.8153 | 0.0741 | ACCELERATING | 1.6530 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 3016 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHKP | 179.60 | 0.234 | 5.2479 | 6.9436 | 0.1662 | DECELERATING | 2.6236 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 4534 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SILC | 40.81 | 0.513 | 5.1265 | 4.0806 | 0.2550 | ACCELERATING | 10.3706 | recomputed_same_feed | 14.6971 | 41.72 | RVOL Required | WATCH | 36990 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DEI | 8.96 | 0.118 | 4.4326 | 3.7874 | 0.0604 | ACCELERATING | 0.7995 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 23050 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TTAN | 76.50 | 0.109 | 4.3078 | 5.4864 | 0.0733 | DECELERATING | 1.2372 | recomputed_same_feed | 1.3942 | 12.55 | RVOL Required | ALERT | 11686 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARXS | 56.92 | 0.0696 | 4.2197 | 2.1383 | 0.0218 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 262 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WLTH | 10.68 | 0.127 | 4.2080 | 2.7253 | 0.0471 | ACCELERATING | 0.9241 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 3637 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MIRM | 108.23 | 0.192 | 3.9630 | 0.1944 | 0.0052 | ACCELERATING | 0.3476 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 843 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DUOL | 165.74 | 0.205 | 3.8825 | 0.6422 | 0.0198 | ACCELERATING | 1.7673 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 6064 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SWMR | 8.14 | 0.312 | 3.7715 | 3.6784 | 0.2119 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 58067 | measured_from_nasdaq | 2026-12-04 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1641
- focus roster size: 12
- wider universe size: 1629
- scored: 1318; unpriced: 323; published rows: 124
- Required count: 27 (of 124 published)
- Liquid count: 97
- NEAR MISS count: 89 (52 building, 29 fading)
- alert count: 12 (5 building, 7 fading)
- crossings: 12 published; **91 across all 1318 scored names**
- universe distribution: median 0.7771x, p90 1.7745x; 13.73% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **CHPT** - 49.0128x now vs 0.8765x on the prior session (recomputed_same_feed), close 12.30 - RVOL building 32.4757x -> 49.0128x, accumulation
- **MIRM** - 3.9630x now vs 0.3476x on the prior session (recomputed_same_feed), close 108.23 - RVOL building 0.1944x -> 3.9630x, accumulation
- **NUVB** - 6.0143x now vs 0.7765x on the prior session (recomputed_same_feed), close 5.53 - RVOL building 2.4213x -> 6.0143x, accumulation
- **WLTH** - 4.2080x now vs 0.9241x on the prior session (recomputed_same_feed), close 10.68 - RVOL building 2.7253x -> 4.2080x, accumulation
- **DEI** - 4.4326x now vs 0.7995x on the prior session (recomputed_same_feed), close 8.96 - RVOL building 3.7874x -> 4.4326x, accumulation
- **TTAN** - 4.3078x now vs 1.2372x on the prior session (recomputed_same_feed), close 76.50 - RVOL fading 5.4864x -> 4.3078x, distribution
- **LKFT** - 6.4154x now vs 0.9424x on the prior session (recomputed_same_feed), close 38.96 - RVOL fading 7.8001x -> 6.4154x, distribution
- **TTD** - 9.3257x now vs 0.8501x on the prior session (recomputed_same_feed), close 16.03 - RVOL fading 13.6293x -> 9.3257x, distribution
- **NRG** - 11.7993x now vs 1.1157x on the prior session (recomputed_same_feed), close 99.13 - RVOL fading 16.8980x -> 11.7993x, distribution
- **SWBI** - 20.7692x now vs 0.8994x on the prior session (recomputed_same_feed), close 16.18 - RVOL fading 26.2312x -> 20.7692x, distribution
- **ALVO** - 21.9270x now vs 0.2637x on the prior session (recomputed_same_feed), close 4.17 - RVOL fading 30.9561x -> 21.9270x, distribution
- **VNCE** - 6.3835x now vs 1.1543x on the prior session (recomputed_same_feed), close 10.61 - RVOL fading 16.2959x -> 6.3835x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 52 building against 29 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| ACCV | 1.4559 | 0.8815 | 0.0418 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PCT | 1.4014 | 0.6274 | 0.2202 | ACCELERATING | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LDOS | 1.4666 | 1.8119 | 0.5199 | ACCELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MBX | 1.3527 | 0.7256 | 0.4372 | ACCELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QUIT | 1.3151 | n/a | 0.4126 | ACCELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVT | 1.3643 | 0.3584 | 0.5837 | ACCELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMSC | 1.3798 | 1.5388 | 0.6484 | ACCELERATING | 10.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SCTX | 1.2970 | n/a | 0.5680 | ACCELERATING | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LE | 1.3323 | 16.0749 | 0.6462 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ECO | 1.3888 | 0.7872 | 0.7189 | ACCELERATING | 14.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TXG | 1.4195 | 1.3459 | 0.7691 | ACCELERATING | 4.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAON | 1.3501 | 0.3803 | 0.7292 | ACCELERATING | 5.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UMAC | 1.4386 | 1.4121 | 0.8345 | ACCELERATING | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMZN | 1.3903 | 0.9134 | 0.8071 | ACCELERATING | 15.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NCNO | 1.3364 | 3.1815 | 0.7607 | ACCELERATING | 4.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPT | 1.3344 | 1.4366 | 0.7754 | ACCELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QFIN | 1.4282 | 0.7652 | 0.8768 | ACCELERATING | 5.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAL | 1.4317 | 1.6884 | 0.8943 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ASUR | 1.4693 | 1.2539 | 0.9326 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PGNY | 1.2945 | 0.5491 | 0.7768 | ACCELERATING | 7.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KR | 1.3641 | 3.8392 | 0.8556 | ACCELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLF | 1.4935 | 0.9706 | 1.0514 | ACCELERATING | 4.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RSI | 1.4137 | 4.4395 | 0.9807 | ACCELERATING | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHRN | 1.3319 | 1.7384 | 0.9235 | ACCELERATING | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADTN | 1.3427 | 4.6001 | 0.9397 | ACCELERATING | 10.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MRNX | 1.3294 | 0.9226 | 0.9370 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GDDY | 1.3290 | 3.7312 | 0.9485 | ACCELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DXCM | 1.3156 | 9.2601 | 0.9603 | ACCELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVDS | 1.3076 | 0.3480 | 0.9707 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CENX | 1.4914 | 0.6793 | 1.1803 | ACCELERATING | 5.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MBGL | 1.3191 | 1.0905 | 1.0083 | ACCELERATING | 0.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VRT | 1.3668 | 0.5466 | 1.0584 | ACCELERATING | 11.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLDP | 1.3144 | 1.1052 | 1.0241 | ACCELERATING | 23.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSTR | 1.3057 | n/a | 1.0656 | ACCELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLXS | 1.3974 | 0.9263 | 1.1694 | ACCELERATING | 25.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRM | 1.3555 | 6.5385 | 1.1477 | ACCELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BAC | 1.3757 | 2.0664 | 1.1816 | ACCELERATING | 6.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BRZE | 1.3034 | 0.7626 | 1.1167 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HTFL | 1.3633 | 0.4445 | 1.2168 | ACCELERATING | 2.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CONY | 1.3478 | 5.1015 | 1.2074 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RELX | 1.4035 | 0.9396 | 1.2641 | ACCELERATING | 21.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SIL | 1.3417 | 1.1272 | 1.2087 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DRAM | 1.3065 | 0.9392 | 1.1747 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CIBR | 1.2832 | 4.1740 | 1.1536 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SNOW | 1.3723 | 6.9957 | 1.2488 | ACCELERATING | 10.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RIVN | 1.4025 | 0.9890 | 1.3016 | ACCELERATING | 20.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FUN | 1.4653 | 0.6463 | 1.3680 | ACCELERATING | 30.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STTK | 1.4134 | n/a | 1.3161 | ACCELERATING | 28.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MTSI | 1.3166 | 0.5676 | 1.2221 | ACCELERATING | 7.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BITI | 1.4409 | 3.8951 | 1.3492 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SGML | 1.3707 | 1.2919 | 1.3107 | ACCELERATING | 1.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TYRA | 1.2783 | 0.8194 | 1.2248 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BNC | 1.2875 | 2.0326 | 1.2588 | STABLE | 35.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHAZ | 1.4085 | 1.0179 | 1.4007 | STABLE | 22.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XRPC | 1.3640 | 4.0997 | 1.3564 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QUBT | 1.3038 | 5.0473 | 1.3183 | STABLE | 31.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DLX | 1.2948 | 6.4956 | 1.3169 | STABLE | 7.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XTND | 1.2842 | 0.5930 | 1.3275 | STABLE | 12.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SNDK | 1.4476 | 1.6479 | 1.4932 | STABLE | 34.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HUT | 1.3749 | 1.5751 | 1.4229 | STABLE | 13.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GIS | 1.3934 | 1.5115 | 1.4467 | DECELERATING | 17.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MAIR | 1.3304 | 0.4226 | 1.4198 | DECELERATING | 7.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PSIX | 1.3070 | 0.2044 | 1.3972 | DECELERATING | 25.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BMNR | 1.3713 | 3.0993 | 1.4859 | DECELERATING | 36.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLVP | 1.3323 | 0.8109 | 1.4675 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GFS | 1.3976 | 1.6161 | 1.5393 | DECELERATING | 26.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CD | 1.3488 | 1.4464 | 1.4910 | DECELERATING | 31.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WCBR | 1.4601 | 2.2683 | 1.6218 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ASML | 1.4809 | 1.0805 | 1.6452 | DECELERATING | 33.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XE | 1.2847 | 0.9508 | 1.4522 | DECELERATING | 29.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GDS | 1.4157 | 0.4129 | 1.5838 | DECELERATING | 21.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGLD | 1.3178 | 1.1497 | 1.4941 | DECELERATING | 31.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVT | 1.2759 | n/a | 1.4692 | DECELERATING | 8.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SARO | 1.3768 | 0.7204 | 1.6310 | DECELERATING | 6.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QTWO | 1.3303 | 0.6927 | 1.5977 | DECELERATING | 5.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LASR | 1.3629 | 1.5808 | 1.6364 | DECELERATING | 7.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SKM | 1.4078 | 0.4025 | 1.7269 | DECELERATING | 47.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTEC | 1.4001 | 2.2374 | 1.7360 | DECELERATING | 24.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EWY | 1.4557 | 0.9147 | 1.8394 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WSBC | 1.2927 | 3.8708 | 1.7047 | DECELERATING | 9.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JBS | 1.4603 | 0.8133 | 1.9139 | DECELERATING | 14.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EIKN | 1.4728 | n/a | 1.9281 | DECELERATING | 39.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EGY | 1.3566 | 0.9019 | 1.8467 | DECELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSIQ | 1.3878 | 2.3644 | 1.8875 | DECELERATING | 14.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ON | 1.4601 | 0.7183 | 2.1846 | DECELERATING | 36.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KEY | 1.2993 | 1.6351 | 2.1010 | DECELERATING | 27.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MDXG | 1.3350 | 2.3704 | 2.2297 | DECELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FRNM | 1.2812 | 0.3643 | 2.5582 | DECELERATING | 34.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DTIL | 1.4208 | 0.9567 | 2.8835 | DECELERATING | 40.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **5 entered**, **87 left**, **5 stayed**.

- entered: GTLB, NWL, PBLS, PTRN, SMMT
- left: ABTC, ACDC, AEHR, AFRM, ALGM, ALT, ARQQ, ATEN, B, BBW, BE, BKNG, BLBD, BOX, BTDR, BULL, BWXT, CBRS, CELH, CERT, CGNX, COHU, DAN, DCH, DISK, DLX, ETD, F, FCEL, FIG, FIVE, FIVN, FRVO, GRFS, HL, HRL, HUT, IDXX, IMRX, IRWD, JMKE, KGS, KRMN, LAR, LAW, LIME, LSCC, LYFT, MMYT, MTZ, NEOG, NIO, NTAP, NTSK, OGG, PAYC, PRCT, PTEN, PWR, QNC, QSR, QTUP, RMBS, SILC, SLI, SLS, SNDK, SNOW, SSMR, SSRM, STRO, TASK, TCOM, TTAN, TXG, TXN, UMAC, UNF, URGN, USAS, VNDA, VRDN, VSTS, VSXY, WFC, WPP, ZCSH
- stayed: ARGX, FAC, LAES, QNT, USAR

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 5 of 10 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 285.3s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1318 of 1641 candidates
- unpriced names: 323 of 1641 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 124 published rows - measured_from_nasdaq 111, not_subtracted 13; 13 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **323 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
