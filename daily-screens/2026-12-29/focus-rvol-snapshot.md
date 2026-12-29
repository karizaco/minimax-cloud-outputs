---
date: 2026-12-29
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-29
focus_dir_date: 2026-12-28
screen_data_date: 2026-12-24
lag_sessions: 2
universe_source: focus_plus_wider
universe_size: 828
wider_universe_source: focus+master+17
wider_universe_size: 816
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
upstream: /workspace/daily-screens/2026-12-28/focus.md
names_unpriced: 157
published_rows: 58
selectivity: broad_tape
universe_median_rvol: 0.6284
universe_p90_rvol: 1.4427
universe_share_ge_1_5_pct: 9.39
universe_crossings: 35
---

# Focus RVOL snapshot - 2026-12-29 09:45 ET (cron #07)

## TL;DR
- **671 of 828** names scored (12 focus + 816 wider union); **58 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 27 of 58 published** (31 Liquid); **23 near misses**; **14 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **9.39% of the 671 scored names cleared the 1.5x bar** (median 0.6284x, p90 1.4427x) and there were **35 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: YOU (ACCELERATING), CADL (ACCELERATING), GILT (ACCELERATING), DSX (ACCELERATING), GFUZ (ACCELERATING), NIO (ACCELERATING), IONQ (ACCELERATING), XPEV (ACCELERATING), ITRG (DECELERATING), RGTI (DECELERATING), PSNY (DECELERATING), CMBT (DECELERATING), NLST (DECELERATING), LZM (DECELERATING).** **8 are still building and 6 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **17 building vs 6 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 816 names from focus+master+17
- scored: 671; unscored: 157; published rows: 58
- **the scored universe's distribution** (the context for every count below): median 0.6284x, p75 0.9532x, p90 1.4427x, p99 4.5128x; 12.82% at or above 1.275x, **9.39% at or above 1.5x**, 5.66% at or above 2x, 2.09% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| USAR | 7.61 | 0.415 | 2.2360 | 2.1846 | 0.2765 | ACCELERATING | 3.5330 | recomputed_same_feed | 4.0887 | 15.73 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AGLT | 15.25 | 0.224 | 1.7407 | 1.8115 | 0.1379 | DECELERATING | 1.6498 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IREN | 14.90 | 0.248 | 1.4427 | 1.2486 | 0.1535 | ACCELERATING | 1.2710 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ONDS | 5.18 | 0.214 | 1.4339 | 1.2029 | 0.1284 | ACCELERATING | 1.9367 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MSTR | 64.24 | 0.133 | 0.8063 | 0.7401 | 0.0885 | ACCELERATING | 1.2328 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNDK | 87.05 | 0.14 | 0.7322 | 0.7335 | 0.0960 | STABLE | 1.0378 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QMCO | 21.25 | 0.0527 | 0.7029 | 0.6830 | 0.0252 | STABLE | 0.7753 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GLXY | 10.90 | 0.0546 | 0.6464 | 0.4638 | 0.0268 | ACCELERATING | 0.7815 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NVDA | 141.77 | 0.0873 | 0.5498 | 0.5144 | 0.0588 | STABLE | 0.6417 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ANT | 156.67 | 0.0647 | 0.5202 | 0.4835 | 0.0388 | STABLE | 0.8607 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CMRC | 4.11 | 0.112 | 0.2691 | 0.0816 | 0.0200 | ACCELERATING | 0.1241 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XIFR | 10.77 | 0.0478 | 0.1914 | 0.0862 | 0.0168 | ACCELERATING | 0.5717 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LZM | 4.24 | 5.83 | 110.7523 | 146.0378 | 5.5373 | DECELERATING | 0.1512 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| YOU | 61.82 | 0.262 | 11.4701 | 8.9708 | 0.1268 | ACCELERATING | 0.7316 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TII | 1.58 | 0.228 | 10.4155 | 12.7300 | 0.1607 | DECELERATING | 6.3337 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GCTS | 1.23 | 1.14 | 8.2805 | 10.9535 | 1.0500 | DECELERATING | 1.8078 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NLST | 6.30 | 0.55 | 7.6587 | 9.1378 | 0.4065 | DECELERATING | 0.6511 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XRX | 1.62 | 0.815 | 5.7856 | 7.2853 | 0.6276 | DECELERATING | 2.3363 | recomputed_same_feed | 3.0242 | 29.44 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRML | 4.89 | 0.758 | 4.7387 | 2.4331 | 0.2886 | ACCELERATING | 4.3963 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UTI | 27.85 | 0.184 | 4.5128 | 7.1849 | 0.1401 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRML | 4.19 | 0.659 | 4.4251 | 4.1455 | 0.4175 | ACCELERATING | 3.6995 | recomputed_same_feed | 5.5531 | 50.08 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GILT | 4.95 | 0.243 | 4.3070 | 2.9495 | 0.1114 | ACCELERATING | 0.9563 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IONQ | 33.42 | 0.652 | 3.8133 | 3.4411 | 0.4018 | ACCELERATING | 1.1545 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DSX | 2.82 | 0.19 | 3.1194 | 1.9196 | 0.0636 | ACCELERATING | 1.1866 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| REXC | 14.08 | 0.283 | 3.0476 | 2.3194 | 0.1294 | ACCELERATING | 2.5539 | recomputed_same_feed | 2.9100 | 13.95 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NIO | 2.66 | 0.313 | 3.0467 | 2.4777 | 0.1762 | ACCELERATING | 1.2492 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PSNY | 2.08 | 0.124 | 2.8846 | 3.3375 | 0.0727 | DECELERATING | 1.1674 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CMBT | 21.33 | 0.25 | 2.8792 | 4.0589 | 0.1980 | DECELERATING | 0.5809 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GFUZ | 6.03 | 0.427 | 2.8381 | 2.0204 | 0.1831 | ACCELERATING | 1.1511 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XPEV | 9.59 | 0.35 | 2.7860 | 2.7064 | 0.2492 | ACCELERATING | 1.0420 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NVA | 3.36 | 0.281 | 2.7738 | 2.8457 | 0.1554 | DECELERATING | 3.4485 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FIRY | 15.22 | 0.108 | 2.7096 | 4.0611 | 0.0906 | DECELERATING | 2.3707 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CTY | 22.52 | 0.0644 | 2.5819 | 0.7401 | 0.0061 | ACCELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ITRG | 1.49 | 0.125 | 2.5728 | 2.6645 | 0.0824 | DECELERATING | 1.0672 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CADL | 2.49 | 0.123 | 2.4502 | 0.3763 | 0.0106 | ACCELERATING | 0.7314 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RERE | 3.62 | 0.258 | 2.3942 | 3.2785 | 0.1480 | DECELERATING | 2.2009 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RGTI | 11.05 | 0.336 | 2.3570 | 2.5043 | 0.2150 | DECELERATING | 1.0080 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-29 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 828
- focus roster size: 12
- wider universe size: 816
- scored: 671; unpriced: 157; published rows: 58
- Required count: 27 (of 58 published)
- Liquid count: 31
- NEAR MISS count: 23 (17 building, 6 fading)
- alert count: 14 (8 building, 6 fading)
- crossings: 14 published; **35 across all 671 scored names**
- universe distribution: median 0.6284x, p90 1.4427x; 9.39% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **YOU** - 11.4701x now vs 0.7316x on the prior session (recomputed_same_feed), close 61.82 - RVOL building 8.9708x -> 11.4701x, accumulation
- **CADL** - 2.4502x now vs 0.7314x on the prior session (recomputed_same_feed), close 2.49 - RVOL building 0.3763x -> 2.4502x, accumulation
- **GILT** - 4.3070x now vs 0.9563x on the prior session (recomputed_same_feed), close 4.95 - RVOL building 2.9495x -> 4.3070x, accumulation
- **DSX** - 3.1194x now vs 1.1866x on the prior session (recomputed_same_feed), close 2.82 - RVOL building 1.9196x -> 3.1194x, accumulation
- **GFUZ** - 2.8381x now vs 1.1511x on the prior session (recomputed_same_feed), close 6.03 - RVOL building 2.0204x -> 2.8381x, accumulation
- **NIO** - 3.0467x now vs 1.2492x on the prior session (recomputed_same_feed), close 2.66 - RVOL building 2.4777x -> 3.0467x, accumulation
- **IONQ** - 3.8133x now vs 1.1545x on the prior session (recomputed_same_feed), close 33.42 - RVOL building 3.4411x -> 3.8133x, accumulation
- **XPEV** - 2.7860x now vs 1.0420x on the prior session (recomputed_same_feed), close 9.59 - RVOL building 2.7064x -> 2.7860x, accumulation
- **ITRG** - 2.5728x now vs 1.0672x on the prior session (recomputed_same_feed), close 1.49 - RVOL fading 2.6645x -> 2.5728x, distribution
- **RGTI** - 2.3570x now vs 1.0080x on the prior session (recomputed_same_feed), close 11.05 - RVOL fading 2.5043x -> 2.3570x, distribution
- **PSNY** - 2.8846x now vs 1.1674x on the prior session (recomputed_same_feed), close 2.08 - RVOL fading 3.3375x -> 2.8846x, distribution
- **CMBT** - 2.8792x now vs 0.5809x on the prior session (recomputed_same_feed), close 21.33 - RVOL fading 4.0589x -> 2.8792x, distribution
- **NLST** - 7.6587x now vs 0.6511x on the prior session (recomputed_same_feed), close 6.30 - RVOL fading 9.1378x -> 7.6587x, distribution
- **LZM** - 110.7523x now vs 0.1512x on the prior session (recomputed_same_feed), close 4.24 - RVOL fading 146.0378x -> 110.7523x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 17 building against 6 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| GLBE | 1.3457 | n/a | 0.1362 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DHT | 1.2927 | 0.7994 | 0.6539 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CNQ | 1.4731 | 0.4933 | 0.9730 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RCAT | 1.3016 | 3.8240 | 0.8547 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TSHA | 1.2852 | 0.6928 | 0.8454 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WGMI | 1.4062 | 0.5944 | 0.9924 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENVX | 1.3992 | 2.0819 | 1.0557 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OKTA | 1.3528 | 0.7199 | 1.0751 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NB | 1.3744 | 2.3000 | 1.0976 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EOSE | 1.4806 | 1.6755 | 1.2143 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NNE | 1.4356 | 1.0301 | 1.1694 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SERV | 1.2761 | 1.0282 | 1.0305 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONDS | 1.4339 | 1.9367 | 1.2029 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IREN | 1.4427 | 1.2710 | 1.2486 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARQQ | 1.3682 | 0.5324 | 1.1766 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CDZI | 1.4102 | 4.7526 | 1.2723 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LCID | 1.3368 | 1.0827 | 1.2506 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INFQ | 1.3443 | 1.0984 | 1.4174 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ECO | 1.4223 | 1.0332 | 1.5001 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALMU | 1.2761 | 3.2837 | 1.4574 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SWMR | 1.4912 | 4.0186 | 1.7225 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BTE | 1.2759 | 0.4600 | 1.5355 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XTND | 1.4858 | 0.7994 | 2.7132 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **11 entered**, **69 left**, **1 stayed**.

- entered: AGLT, ANT, CMRC, GLXY, IREN, MSTR, NVDA, ONDS, QMCO, SNDK, XIFR
- left: ABVX, AGNC, AGX, ALM, ALOY, ANTC, AREC, ATER, BEP, BHF, BILI, BITB, BRUN, BULZ, CGNT, CHGG, CHWY, COIN, CRML, CRWV, EGG, ELMT, ERAS, ETHE, ETOR, FIG, GENB, GMRS, GNRC, GOVX, HMC, HYMC, JOBY, KSS, LADR, LUNR, MDXG, MP, MU, NB, NCLH, NUAI, NUCL, PLUG, PONY, QFIN, RCAT, RDDT, RDW, RDWR, REXC, RLMD, RPD, RXRX, SG, SHAZ, SLS, SMCI, STRL, TEO, TVTX, UEC, UNG, UUUU, WETO, WTTR, XRP, XRPZ, XRX
- stayed: USAR

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 1 of 12 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 129.7s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 671 of 828 candidates
- unpriced names: 157 of 828 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 58 published rows - not_subtracted 58; 58 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **157 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
