---
date: 2026-12-28
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-28
focus_dir_date: 2026-12-24
screen_data_date: 2026-12-23
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 783
wider_universe_source: focus+master+17
wider_universe_size: 771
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
upstream: /workspace/daily-screens/2026-12-24/focus.md
names_unpriced: 147
published_rows: 70
selectivity: broad_tape
universe_median_rvol: 0.6892
universe_p90_rvol: 1.6266
universe_share_ge_1_5_pct: 11.79
universe_crossings: 47
contract: focus-rvol-alert-v2
---

# Focus RVOL snapshot - 2026-12-28 09:45 ET (cron #07)

**OK · cron #07 focus-rvol 09:45 ET · broad tape, 11.79% of names above 1.5x**

## TL;DR
- **636 of 783** names scored (12 focus + 771 wider union); **70 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 28 of 70 published** (42 Liquid); **33 near misses**; **12 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **11.79% of the 636 scored names cleared the 1.5x bar** (median 0.6892x, p90 1.6266x) and there were **47 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: CGNT (ACCELERATING), WTTR (ACCELERATING), BILI (ACCELERATING), NCLH (ACCELERATING), RCAT (ACCELERATING), KSS (ACCELERATING), UUUU (DECELERATING), EGG (DECELERATING), XRP (DECELERATING), BULZ (DECELERATING), CHGG (DECELERATING), CHWY (DECELERATING).** **6 are still building and 6 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **12 building vs 18 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 771 names from focus+master+17
- scored: 636; unscored: 147; published rows: 70
- **the scored universe's distribution** (the context for every count below): median 0.6892x, p75 1.0199x, p90 1.6266x, p99 4.5711x; 16.98% at or above 1.275x, **11.79% at or above 1.5x**, 6.45% at or above 2x, 2.99% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ALM | 9.17 | 0.202 | 3.2735 | 4.4946 | 0.1530 | DECELERATING | 1.7247 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALOY | 4.51 | 0.295 | 2.9647 | 3.1723 | 0.2029 | DECELERATING | 1.9585 | recomputed_same_feed | 1.8810 | -3.96 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UUUU | 7.17 | 0.27 | 2.3744 | 2.4493 | 0.1699 | DECELERATING | 1.4535 | recomputed_same_feed | 1.4114 | -2.89 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HYMC | 16.87 | 0.0843 | 1.1311 | 1.3994 | 0.0641 | DECELERATING | 0.7579 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHAZ | 31.23 | 0.104 | 0.9957 | 0.8473 | 0.0534 | ACCELERATING | 0.8086 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRWV | 56.00 | 0.12 | 0.8808 | 1.0332 | 0.0834 | DECELERATING | 0.6515 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BRUN | 4.91 | 0.0492 | 0.5582 | 0.6896 | 0.0289 | DECELERATING | 0.4225 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ABVX | 80.24 | 0.0453 | 0.5093 | 0.4454 | 0.0273 | ACCELERATING | 0.3140 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NUAI | 5.46 | 0.0723 | 0.4322 | 0.3077 | 0.0350 | ACCELERATING | 0.6877 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MDXG | 3.33 | 0.0178 | 0.3239 | 0.3321 | 0.0128 | STABLE | 1.0498 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BHF | 27.85 | 0.0204 | 0.2852 | 0.2857 | 0.0128 | STABLE | 0.2428 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ERAS | 19.38 | 0.00794 | 0.1769 | 0.0756 | 0.0022 | ACCELERATING | 1.0089 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NUCL | 2.70 | 0.285 | 9.8127 | 16.0582 | 0.1632 | DECELERATING | 4.0416 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AREC | 1.86 | 0.568 | 8.4799 | 12.4612 | 0.4550 | DECELERATING | 2.8358 | recomputed_same_feed | 2.0992 | -25.97 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UNG | 9.10 | 0.745 | 5.9364 | 5.8464 | 0.6007 | ACCELERATING | 1.5270 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHGG | 0.55 | 0.411 | 5.5817 | 6.7006 | 0.3003 | DECELERATING | 0.2711 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRML | 3.06 | 0.813 | 5.5531 | 5.8044 | 0.5654 | DECELERATING | 1.7871 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CHWY | 26.85 | 0.328 | 5.3995 | 8.7335 | 0.3214 | DECELERATING | 0.2263 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BILI | 12.70 | 0.677 | 4.5711 | 3.6632 | 0.3859 | ACCELERATING | 0.8555 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GOVX | 2.75 | 0.159 | 4.2314 | 5.0738 | 0.1430 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RCAT | 2.70 | 0.485 | 4.1339 | 3.6566 | 0.2862 | ACCELERATING | 0.6727 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| USAR | 6.36 | 0.682 | 4.0887 | 4.5516 | 0.5013 | DECELERATING | 1.6425 | recomputed_same_feed | 1.6601 | 1.07 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CGNT | 8.57 | 0.197 | 3.8678 | 0.8438 | 0.0286 | ACCELERATING | 0.6517 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BULZ | 20.76 | 0.757 | 3.8049 | 4.8382 | 0.7010 | DECELERATING | 1.3417 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BEP | 34.58 | 0.106 | 3.7715 | 11.6558 | 0.1011 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EGG | 13.14 | 0.66 | 3.5397 | 3.7897 | 0.3228 | DECELERATING | 0.7881 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TEO | 11.27 | 0.201 | 3.0678 | 7.3657 | 0.1372 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ATER | 1.92 | 0.232 | 3.0248 | 4.0098 | 0.1367 | DECELERATING | 1.6202 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XRX | 1.40 | 0.419 | 3.0242 | 3.5306 | 0.2859 | DECELERATING | 2.9429 | recomputed_same_feed | 2.8783 | -2.19 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MP | 41.42 | 0.401 | 3.0101 | 3.7402 | 0.3110 | DECELERATING | 1.9179 | recomputed_same_feed | 1.9107 | -0.38 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REXC | 13.05 | 0.242 | 2.9100 | 3.3633 | 0.1604 | DECELERATING | 5.2520 | recomputed_same_feed | 5.1266 | -2.39 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XRP | 8.52 | 0.236 | 2.8270 | 3.6714 | 0.2006 | DECELERATING | 0.9906 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WTTR | 17.03 | 0.0685 | 2.8260 | 0.7817 | 0.0125 | ACCELERATING | 0.5722 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NCLH | 17.48 | 0.179 | 2.7708 | 1.9036 | 0.0722 | ACCELERATING | 0.5133 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RLMD | 3.34 | 0.122 | 2.4094 | 0.7630 | 0.0249 | ACCELERATING | 5.8719 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NB | 2.54 | 0.237 | 2.3630 | 2.9294 | 0.1965 | DECELERATING | 1.5968 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KSS | 23.17 | 0.103 | 2.3462 | 2.2758 | 0.0540 | ACCELERATING | 0.5328 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-28 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 783
- focus roster size: 12
- wider universe size: 771
- scored: 636; unpriced: 147; published rows: 70
- Required count: 28 (of 70 published)
- Liquid count: 42
- NEAR MISS count: 33 (12 building, 18 fading)
- alert count: 12 (6 building, 6 fading)
- crossings: 12 published; **47 across all 636 scored names**
- universe distribution: median 0.6892x, p90 1.6266x; 11.79% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **CGNT** - 3.8678x now vs 0.6517x on the prior session (recomputed_same_feed), close 8.57 - RVOL building 0.8438x -> 3.8678x, accumulation
- **WTTR** - 2.8260x now vs 0.5722x on the prior session (recomputed_same_feed), close 17.03 - RVOL building 0.7817x -> 2.8260x, accumulation
- **BILI** - 4.5711x now vs 0.8555x on the prior session (recomputed_same_feed), close 12.70 - RVOL building 3.6632x -> 4.5711x, accumulation
- **NCLH** - 2.7708x now vs 0.5133x on the prior session (recomputed_same_feed), close 17.48 - RVOL building 1.9036x -> 2.7708x, accumulation
- **RCAT** - 4.1339x now vs 0.6727x on the prior session (recomputed_same_feed), close 2.70 - RVOL building 3.6566x -> 4.1339x, accumulation
- **KSS** - 2.3462x now vs 0.5328x on the prior session (recomputed_same_feed), close 23.17 - RVOL building 2.2758x -> 2.3462x, accumulation
- **UUUU** - 2.3744x now vs 1.4535x on the prior session (recomputed_same_feed), close 7.17 - RVOL fading 2.4493x -> 2.3744x, distribution
- **EGG** - 3.5397x now vs 0.7881x on the prior session (recomputed_same_feed), close 13.14 - RVOL fading 3.7897x -> 3.5397x, distribution
- **XRP** - 2.8270x now vs 0.9906x on the prior session (recomputed_same_feed), close 8.52 - RVOL fading 3.6714x -> 2.8270x, distribution
- **BULZ** - 3.8049x now vs 1.3417x on the prior session (recomputed_same_feed), close 20.76 - RVOL fading 4.8382x -> 3.8049x, distribution
- **CHGG** - 5.5817x now vs 0.2711x on the prior session (recomputed_same_feed), close 0.55 - RVOL fading 6.7006x -> 5.5817x, distribution
- **CHWY** - 5.3995x now vs 0.2263x on the prior session (recomputed_same_feed), close 26.85 - RVOL fading 8.7335x -> 5.3995x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 12 building against 18 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| TVTX | 1.4682 | 0.7662 | 0.3062 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HMC | 1.3651 | 1.8909 | 0.8189 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QFIN | 1.4797 | 1.0800 | 0.9426 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STRL | 1.2940 | 0.8178 | 0.9017 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RDDT | 1.3208 | 0.3182 | 0.9690 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGX | 1.3216 | 0.4016 | 1.0181 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETHE | 1.3075 | 1.5826 | 1.0751 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LUNR | 1.2968 | 0.6901 | 1.0712 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SG | 1.3262 | 0.2915 | 1.1032 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GNRC | 1.4510 | 3.8424 | 1.2495 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FIG | 1.3739 | 0.6028 | 1.2014 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LADR | 1.4605 | 0.6443 | 1.2970 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RXRX | 1.3295 | 0.9516 | 1.3401 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WETO | 1.4471 | 2.5232 | 1.4587 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANTC | 1.4026 | 1.3465 | 1.4384 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AGNC | 1.3227 | 0.5665 | 1.3767 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PONY | 1.4558 | 1.0076 | 1.5358 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GENB | 1.4983 | 1.0110 | 1.5937 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RPD | 1.3531 | 0.8420 | 1.4517 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| COIN | 1.4168 | 1.1563 | 1.5218 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLS | 1.3155 | 0.5220 | 1.4509 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JOBY | 1.4353 | 0.8972 | 1.5878 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RDWR | 1.4701 | 0.4742 | 1.6325 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETOR | 1.2780 | 2.1416 | 1.5210 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UEC | 1.2898 | 0.5614 | 1.5350 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BITB | 1.3630 | 0.8950 | 1.6316 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RDW | 1.2896 | 0.7448 | 1.5613 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLUG | 1.3620 | 0.9348 | 1.6625 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XRPZ | 1.3126 | 1.1769 | 1.6149 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MU | 1.4018 | 0.5992 | 1.7101 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SMCI | 1.4995 | 0.6809 | 1.9596 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELMT | 1.3447 | 1.1984 | 1.8342 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GMRS | 1.3188 | 5.1206 | 3.0550 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **10 entered**, **55 left**, **2 stayed**.

- entered: ABVX, ALM, BHF, BRUN, CRWV, ERAS, HYMC, MDXG, NUAI, SHAZ
- left: ABCL, ABX, AFRM, AGEN, ANF, ANT, ANTU, APPS, AREC, ASST, ASYS, BAND, BTGO, CTGO, CVNA, CYPH, DHT, DJT, EOSE, FLO, FOSL, GFUZ, GRRR, HOOD, HSLV, METC, MP, MSGK, MSTR, MYRG, NAMS, NVDA, PEPG, PSIX, REA, RELY, REXC, RWT, SA, SDCI, SHMD, SHOP, SLI, SSTK, STK, TH, TMQ, TNGX, TSLA, USAR, VSNT, WYFI, XIFR, XMAX, XRX
- stayed: ALOY, UUUU

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 2 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 121.1s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction
- **Tier ordering:** the tiers rank the MEASUREMENT, not the outcome. Over 53 sessions (2026-09-16 -> 2026-11-30), entered at the same session's close and scored against SPY over the identical window, this book's own tiers ranked the OTHER way round at T+5: NEAR MISS +1.73% (60.5% winners) > WATCH -1.70% > ALERT -1.40% (803 / 192 / 132 name-events). The trend column earns its place too: ACCELERATING was better at T+5 (+0.82% vs +0.57%) and DECELERATING better at T+1 (+0.67% vs -0.04%).

## Source health
- TradingView scanner (the denominator): ONE pull, used for BOTH sides of every crossing. The scorer's own market-wide paged pull was DISCARDED this run - its pages were not disjoint (1 name came back on two pages) and their union held 20,207 of a `totalCount` of 20,208, so the denominator set was incomplete. The universe ticker list is KNOWN, so the denominators were re-pulled with the validated client's targeted form (`in_range` over the 783-name universe, ONE call): 783 rows, `totalCount` 783, coverage 783/783, no overlap and no truncation. The scoring was re-run against that pull, so every published number carries the asserted denominator set
- Nasdaq pre-market counter (`/api/quote/{SYM}/extended-trading?assetclass=stocks&markettype=pre`): **failed - HTTP 403 Forbidden** from this egress (probed directly with urllib and a plain `Mozilla/5.0` UA; `/api/quote/{SYM}/info` answers 200, so the block is on the extended-trading endpoint, not on Nasdaq). The pre-market SHARE is therefore `n/a` for every published row. The RVOL metric itself is unaffected: the session volume comes from Yahoo's regular-session bars, which exclude pre-market by construction
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 636 of 783 candidates
- unpriced names: 147 of 783 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 70 published rows - not_subtracted 70; 70 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **147 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound. This run's weekday count was 2 and the TRADING-session count is **1**: 2026-12-25 (Friday) was Christmas and the NYSE was closed, so 2026-12-24 is the only session between the sweep's 2026-12-23 screen date and this 2026-12-28 fire (no 2026-12-25 board or screen directory exists upstream). `lag_sessions: 1` is published on that corrected basis.
- **The market-wide TradingView pull was discarded and replaced** (see Source health): the paged pull's pages were not disjoint and one name of 20,208 never came back. The targeted pull over the 783-name universe asserted full coverage, so no published row rests on an incomplete denominator set.
