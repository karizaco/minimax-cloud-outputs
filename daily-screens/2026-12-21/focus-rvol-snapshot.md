---
date: 2026-12-21
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-21
focus_dir_date: 2026-12-18
screen_data_date: 2026-12-17
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1658
wider_universe_source: focus+master+17
wider_universe_size: 1646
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
upstream: /workspace/daily-screens/2026-12-18/focus.md
names_unpriced: 289
published_rows: 148
selectivity: broad_tape
universe_median_rvol: 0.9163
universe_p90_rvol: 2.1349
universe_share_ge_1_5_pct: 21.99
universe_crossings: 153
---

# Focus RVOL snapshot - 2026-12-21 09:45 ET (cron #07)

## TL;DR
- **1369 of 1658** names scored (12 focus + 1646 wider union); **148 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 30 of 148 published** (118 Liquid); **114 near misses**; **16 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **21.99% of the 1369 scored names cleared the 1.5x bar** (median 0.9163x, p90 2.1349x) and there were **153 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: TROO (ACCELERATING), XXI (ACCELERATING), MSOS (ACCELERATING), BRUN (ACCELERATING), TRLV (ACCELERATING), ALAB (ACCELERATING), NNE (ACCELERATING), OKLO (ACCELERATING), RCAT (DECELERATING), ASTS (DECELERATING), TSAT (DECELERATING), WRD (DECELERATING), BLDP (DECELERATING), XE (DECELERATING), VKTX (DECELERATING), INIO (DECELERATING).** **8 are still building and 8 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **57 building vs 41 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1646 names from focus+master+17
- scored: 1369; unscored: 289; published rows: 148
- **the scored universe's distribution** (the context for every count below): median 0.9163x, p75 1.4071x, p90 2.1349x, p99 5.1387x; 30.31% at or above 1.275x, **21.99% at or above 1.5x**, 12.49% at or above 2x, 4.02% at or above 3x - selectivity: **broad_tape**

## Focus table

- **focus roster: 12 names - 11 priced, 1 unpriced (BGIN): BGIN had no regular-session bars in the fetched window (no_session_bars). It is reported here and excluded from every count rather than published as a zero.**

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGLT | 14.88 | 0.368 | 4.4809 | 4.1444 | 0.2112 | ACCELERATING | 1.5179 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CMPS | 11.40 | 0.177 | 2.3737 | 2.7434 | 0.0952 | DECELERATING | 2.3935 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ALAB | 220.12 | 0.201 | 1.9889 | 1.8987 | 0.1239 | ACCELERATING | 1.4768 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XXI | 4.27 | 0.114 | 1.9554 | 1.1540 | 0.0396 | ACCELERATING | 0.7264 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BRUN | 4.26 | 0.131 | 1.5017 | 1.0101 | 0.0463 | ACCELERATING | 1.0920 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| QMCO | 19.26 | 0.0882 | 1.4419 | 2.0579 | 0.0639 | DECELERATING | 1.7988 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRDO | 98.91 | 0.153 | 1.3529 | 1.3380 | 0.0991 | STABLE | 0.9390 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PENG | 42.57 | 0.0698 | 1.2642 | 1.4032 | 0.0527 | DECELERATING | 1.5929 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GLXY | 10.81 | 0.0831 | 0.9501 | 0.6620 | 0.0394 | ACCELERATING | 1.2226 | recomputed_same_feed | 1.2778 | 4.58 | Liquid | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UNIT | 4.69 | 0.0207 | 0.7624 | 0.4211 | 0.0072 | ACCELERATING | 2.4815 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WOLF | 29.59 | 0.0992 | 0.5043 | 0.5590 | 0.0749 | DECELERATING | 1.1151 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TROO | 0.91 | 6.06 | 54.2468 | 45.0145 | 3.2513 | ACCELERATING | 1.1410 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MLYS | 13.05 | 1.43 | 29.6667 | 34.1153 | 1.0388 | DECELERATING | 1.9462 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MSOS | 2.50 | 0.265 | 11.6098 | 11.0583 | 0.1400 | ACCELERATING | 0.1311 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| XE | 10.88 | 0.736 | 10.9552 | 14.8636 | 0.5555 | DECELERATING | 0.5443 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ASTS | 34.23 | 1.03 | 10.5602 | 11.4793 | 0.7194 | DECELERATING | 1.0969 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TSAT | 51.41 | 0.465 | 10.1454 | 11.2749 | 0.2889 | DECELERATING | 0.4905 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VKTX | 30.79 | 0.608 | 9.0274 | 12.9479 | 0.4451 | DECELERATING | 1.2977 | recomputed_same_feed | 1.3675 | 5.38 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IMAX | 47.90 | 0.171 | 7.6301 | 8.2679 | 0.1090 | DECELERATING | 5.6654 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| INIO | 15.81 | 0.184 | 7.1849 | 12.5066 | 0.1644 | DECELERATING | 1.4153 | recomputed_same_feed | 1.4152 | -0.00 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RFIL | 8.93 | 0.583 | 6.4836 | 8.6665 | 0.3053 | DECELERATING | n/a | unavailable | 1.4375 | 10.98 | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| WRD | 3.13 | 0.666 | 5.7468 | 7.3335 | 0.6434 | DECELERATING | 0.5862 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IE | 5.61 | 0.246 | 5.5247 | 7.5198 | 0.2364 | DECELERATING | 4.1197 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BLDP | 1.15 | 0.425 | 5.4846 | 7.7720 | 0.3380 | DECELERATING | 0.5583 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NWCL | 3.35 | 0.432 | 5.2515 | 5.3163 | 0.3273 | DECELERATING | 1.5302 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| COCO | 57.31 | 0.175 | 5.1387 | 3.7370 | 0.0572 | ACCELERATING | 2.6541 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RCAT | 2.84 | 0.468 | 4.8034 | 4.9181 | 0.3266 | DECELERATING | 1.2691 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NNE | 8.49 | 0.356 | 4.7049 | 4.6191 | 0.2273 | ACCELERATING | 1.3959 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ONDS | 5.29 | 0.448 | 4.6154 | 5.5373 | 0.3415 | DECELERATING | 2.3220 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OSPN | 27.72 | 0.228 | 4.5454 | 5.0385 | 0.1429 | DECELERATING | 1.7727 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CMC | 57.19 | 0.137 | 4.4802 | 0.1554 | 0.0035 | ACCELERATING | 7.8904 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OKLO | 23.14 | 0.448 | 4.4560 | 4.4032 | 0.2607 | ACCELERATING | 0.9865 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SPIR | 8.74 | 0.244 | 4.3700 | 4.7806 | 0.1880 | DECELERATING | 2.0883 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SLVR | 34.77 | 0.431 | 4.1701 | 1.9480 | 0.1261 | ACCELERATING | 1.5063 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TRLV | 8.47 | 0.086 | 4.1209 | 3.9559 | 0.0444 | ACCELERATING | 0.9857 | recomputed_same_feed | 1.2853 | 33.23 | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| TWST | 136.71 | 0.194 | 4.0650 | 5.9634 | 0.1464 | DECELERATING | 2.4406 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-21 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1658
- focus roster size: 12
- wider universe size: 1646
- scored: 1369; unpriced: 289; published rows: 148
- Required count: 30 (of 148 published)
- Liquid count: 118
- NEAR MISS count: 114 (57 building, 41 fading)
- alert count: 16 (8 building, 8 fading)
- crossings: 16 published; **153 across all 1369 scored names**
- UNADJUSTED rows: **0** - the session-volume source is Yahoo regular-session bars (includePrePost=false), so pre-market prints are excluded from the session volume BY CONSTRUCTION and nothing needs adjusting; `pm_vol` is 0 and the pre-market share is `n/a` because the pre-session counters had no row for these names.
- universe distribution: median 0.9163x, p90 2.1349x; 21.99% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **TROO** - 54.2468x now vs 1.1410x on the prior session (recomputed_same_feed), close 0.91 - RVOL building 45.0145x -> 54.2468x, accumulation
- **XXI** - 1.9554x now vs 0.7264x on the prior session (recomputed_same_feed), close 4.27 - RVOL building 1.1540x -> 1.9554x, accumulation
- **MSOS** - 11.6098x now vs 0.1311x on the prior session (recomputed_same_feed), close 2.50 - RVOL building 11.0583x -> 11.6098x, accumulation
- **BRUN** - 1.5017x now vs 1.0920x on the prior session (recomputed_same_feed), close 4.26 - RVOL building 1.0101x -> 1.5017x, accumulation
- **TRLV** - 4.1209x now vs 0.9857x on the prior session (recomputed_same_feed), close 8.47 - RVOL building 3.9559x -> 4.1209x, accumulation
- **ALAB** - 1.9889x now vs 1.4768x on the prior session (recomputed_same_feed), close 220.12 - RVOL building 1.8987x -> 1.9889x, accumulation
- **NNE** - 4.7049x now vs 1.3959x on the prior session (recomputed_same_feed), close 8.49 - RVOL building 4.6191x -> 4.7049x, accumulation
- **OKLO** - 4.4560x now vs 0.9865x on the prior session (recomputed_same_feed), close 23.14 - RVOL building 4.4032x -> 4.4560x, accumulation
- **RCAT** - 4.8034x now vs 1.2691x on the prior session (recomputed_same_feed), close 2.84 - RVOL fading 4.9181x -> 4.8034x, distribution
- **ASTS** - 10.5602x now vs 1.0969x on the prior session (recomputed_same_feed), close 34.23 - RVOL fading 11.4793x -> 10.5602x, distribution
- **TSAT** - 10.1454x now vs 0.4905x on the prior session (recomputed_same_feed), close 51.41 - RVOL fading 11.2749x -> 10.1454x, distribution
- **WRD** - 5.7468x now vs 0.5862x on the prior session (recomputed_same_feed), close 3.13 - RVOL fading 7.3335x -> 5.7468x, distribution
- **BLDP** - 5.4846x now vs 0.5583x on the prior session (recomputed_same_feed), close 1.15 - RVOL fading 7.7720x -> 5.4846x, distribution
- **XE** - 10.9552x now vs 0.5443x on the prior session (recomputed_same_feed), close 10.88 - RVOL fading 14.8636x -> 10.9552x, distribution
- **VKTX** - 9.0274x now vs 1.2977x on the prior session (recomputed_same_feed), close 30.79 - RVOL fading 12.9479x -> 9.0274x, distribution
- **INIO** - 7.1849x now vs 1.4153x on the prior session (recomputed_same_feed), close 15.81 - RVOL fading 12.5066x -> 7.1849x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 57 building against 41 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| ACRS | 1.4584 | 3.4786 | 0.2574 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHTR | 1.4303 | 2.5023 | 0.4868 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SWBI | 1.4772 | 0.5248 | 0.5584 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSPD | 1.3269 | 1.2312 | 0.4488 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UI | 1.2866 | n/a | 0.4447 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GO | 1.4618 | 5.6282 | 0.7464 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| INO | 1.3931 | 0.3836 | 0.7317 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BBWI | 1.3290 | 1.9782 | 0.6810 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LYFT | 1.4048 | 0.5813 | 0.7852 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NESR | 1.4053 | 1.9198 | 0.7931 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTNX | 1.3895 | 3.6658 | 0.7809 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SYM | 1.4030 | 0.6865 | 0.8015 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WY | 1.3771 | 4.0021 | 0.8096 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAP | 1.4673 | 4.7103 | 0.9005 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRAL | 1.4111 | 0.7439 | 0.9005 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CIFR | 1.4940 | 1.1134 | 0.9913 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRPN | 1.3428 | 2.4335 | 0.8511 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QLYS | 1.4331 | 4.2292 | 0.9707 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RKT | 1.4739 | 0.9457 | 1.0329 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WVE | 1.3100 | 3.0731 | 0.8933 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADEA | 1.3367 | 2.7526 | 0.9406 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NCLH | 1.3015 | 2.8605 | 0.9095 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| O | 1.4372 | 3.6777 | 1.0593 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QUIT | 1.3378 | 2.3455 | 0.9669 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TCPC | 1.2793 | 0.7925 | 0.9216 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DAN | 1.3675 | 4.1855 | 1.0101 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LASR | 1.3731 | 2.3876 | 1.0332 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OBDC | 1.4632 | 0.9619 | 1.1271 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BOT | 1.3375 | 2.6212 | 1.0063 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMKR | 1.3426 | 1.5627 | 1.0182 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXH | 1.4018 | 3.1759 | 1.0808 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AM | 1.4347 | 5.0857 | 1.1245 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| F | 1.2982 | 2.3185 | 1.0380 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| STUB | 1.3290 | 1.2723 | 1.0696 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MDXG | 1.4484 | 2.8271 | 1.1903 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GRND | 1.3258 | 5.2720 | 1.0885 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SDGR | 1.3420 | 1.4471 | 1.1154 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RAL | 1.4292 | 3.9968 | 1.2104 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FWDI | 1.4071 | 1.3777 | 1.1943 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SBLK | 1.4990 | 1.1376 | 1.2880 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IEP | 1.2908 | 0.9234 | 1.0810 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SECZ | 1.3554 | 0.8729 | 1.1486 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DJT | 1.3187 | 1.4019 | 1.1141 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ERIC | 1.4946 | 1.5500 | 1.3008 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JBLU | 1.3300 | 0.9973 | 1.1377 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ACHC | 1.3894 | 3.6539 | 1.2185 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRM | 1.3176 | 1.6665 | 1.1598 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FPS | 1.4465 | 0.4372 | 1.3019 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RITM | 1.2972 | 2.4030 | 1.1547 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PURR | 1.3113 | 1.3668 | 1.1783 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MSTR | 1.3306 | 0.9974 | 1.2222 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APH | 1.3181 | 2.5751 | 1.2105 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GEMI | 1.4347 | 1.1963 | 1.3492 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DAL | 1.4586 | 2.4488 | 1.3816 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SA | 1.3107 | 0.8783 | 1.2484 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PAYO | 1.3808 | 1.5401 | 1.3198 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAR | 1.3865 | 0.9115 | 1.3268 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IPSC | 1.3902 | 3.5953 | 1.3406 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONB | 1.4604 | 5.4773 | 1.4211 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MARA | 1.4675 | 0.9695 | 1.4482 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRDO | 1.3529 | 0.9390 | 1.3380 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSAT | 1.3804 | 0.9867 | 1.3746 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMSC | 1.3739 | 1.4839 | 1.3696 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABCL | 1.4379 | 1.1798 | 1.4353 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETHB | 1.3693 | 0.7052 | 1.3722 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MXL | 1.4114 | 1.5215 | 1.4196 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XYZ | 1.3146 | 4.3656 | 1.3239 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OTIS | 1.3045 | 5.3186 | 1.3181 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ENPH | 1.3918 | 2.5048 | 1.4240 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ASML | 1.4786 | 1.2216 | 1.5167 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NBIS | 1.3276 | 0.7705 | 1.3667 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CLNE | 1.4255 | 2.5283 | 1.4718 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QNST | 1.3736 | 1.9378 | 1.4205 | STABLE | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALMR | 1.3350 | 2.4463 | 1.3854 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DLO | 1.3797 | 1.4918 | 1.4414 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GGAL | 1.4545 | 0.8063 | 1.5203 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PRGS | 1.3937 | 10.8049 | 1.4639 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LMND | 1.4136 | 1.3199 | 1.5243 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NFLX | 1.4644 | 1.6760 | 1.5785 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NIO | 1.2756 | 0.5869 | 1.3947 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SIVR | 1.4710 | 1.3718 | 1.5953 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TLN | 1.3559 | 2.1147 | 1.4938 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PANW | 1.3564 | 1.9812 | 1.5161 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BB | 1.3328 | 5.5296 | 1.4995 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SOFI | 1.3913 | 1.1397 | 1.5837 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| C | 1.4751 | 3.9963 | 1.6989 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EH | 1.3907 | 0.8552 | 1.6205 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTAN | 1.4149 | 1.6943 | 1.6450 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALNT | 1.4595 | 3.3398 | 1.6914 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UEC | 1.4321 | 0.8743 | 1.6784 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HIMX | 1.3662 | 1.0407 | 1.6337 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IESC | 1.4014 | 1.1194 | 1.6751 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GILT | 1.3160 | 0.7478 | 1.5937 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XRPZ | 1.3424 | 0.3623 | 1.6317 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CNH | 1.3431 | 2.6748 | 1.6329 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OKTA | 1.4312 | 1.5889 | 1.7277 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WGS | 1.3320 | 0.7935 | 1.6295 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IHAK | 1.3714 | 1.4786 | 1.6788 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SRV | 1.3341 | 1.3133 | 1.6508 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BRVE | 1.3394 | 1.4375 | 1.6708 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ONTO | 1.3902 | 1.6869 | 1.7272 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APP | 1.4265 | 1.8301 | 1.7662 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZIM | 1.3788 | 0.2619 | 1.7300 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ETON | 1.3992 | 1.1504 | 1.8273 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ZETA | 1.3331 | 1.2018 | 1.7736 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AUR | 1.4991 | 1.5754 | 1.9687 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HLN | 1.3741 | 0.9839 | 1.9171 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AVEX | 1.4321 | 0.9351 | 1.9852 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SPCE | 1.3871 | 2.2677 | 1.9893 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| QMCO | 1.4419 | 1.7988 | 2.0579 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PCT | 1.4725 | 1.1570 | 2.1784 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RUM | 1.3989 | 1.9828 | 2.1376 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HRZN | 1.4833 | 0.7732 | 2.4148 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NANO | 1.4465 | 0.4409 | 2.5234 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **10 entered**, **153 left**, **1 stayed**.

- entered: AGLT, ALAB, BRUN, CMPS, CRDO, PENG, QMCO, UNIT, WOLF, XXI
- left: AADX, AAL, ACN, AEHR, AGNC, AGX, ALKS, ALT, AMD, ARKO, ARLO, ARTY, AVBP, AVGO, AVO, BB, BKKT, BMY, BTGO, BW, CADL, CBRS, CCL, CELH, CENX, CHAT, CRCL, CVI, CYTK, DGXX, DJT, DMRA, DRVN, ECHO, ECO, ENB, ENVX, EWT, EXK, EXTR, FIG, FINV, FIS, FIX, FLNC, FLO, FLUT, FRVO, FSLR, FUBO, FWDI, GOOGL, GOOGN, GRNY, GROY, GRRR, HPQ, IBRX, ICHR, INIO, INTC, IOT, IVV, JBL, JILL, JTEK, KDK, KEY, KMI, KN, KOD, LFTO, LIFE, LMND, LPTH, LRMR, LVS, MDLN, META, MGNI, MIAX, MNKD, MNST, MP, MX, NAUT, NG, NLST, NP, NXE, OKE, ONC, ORKA, PATH, PFE, PM, PMT, PTEN, PUMP, PWP, QDEL, QNC, QNT, QTTB, RDW, RFIL, RGTI, RSPT, RUN, RVLV, RXT, RZLT, SBET, SBSW, SCTX, SCZM, SDGR, SHAZ, SHMD, SHOP, SMR, SNPS, SOXQ, SPYG, STIM, STM, SYY, TDIV, TMC, TMQ, TRLV, TRMD, TSEM, TXG, U, UAMY, UBER, UPB, URNM, VELO, VICI, VICR, VKTX, VONG, VOOG, VUZI, VZLA, WBI, WGMI, WGO, WYFI, XENE, ZETA
- stayed: GLXY

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 1 of 11 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 261.6s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1369 of 1658 candidates
- unpriced names: 289 of 1658 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 148 published rows - not_subtracted 148; 148 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **289 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
