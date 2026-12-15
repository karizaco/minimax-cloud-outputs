---
date: 2026-12-15
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-15
focus_dir_date: 2026-12-14
screen_data_date: 2026-12-11
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1384
wider_universe_source: focus+master+17(2026-12-14)
wider_universe_size: 1372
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
upstream: /workspace/daily-screens/2026-12-14/focus.md
names_unpriced: 274
published_rows: 97
selectivity: broad_tape
universe_median_rvol: 0.7411
universe_p90_rvol: 1.8761
universe_share_ge_1_5_pct: 15.23
universe_crossings: 90
---

# Focus RVOL snapshot - 2026-12-15 09:45 ET (cron #07)

## TL;DR
- **1110 of 1384** names scored (12 focus + 1372 wider union); **97 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 97 published** (71 Liquid); **64 near misses**; **14 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **15.23% of the 1110 scored names cleared the 1.5x bar** (median 0.7411x, p90 1.8761x) and there were **90 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: UTI (ACCELERATING), VIRT (ACCELERATING), PFE (ACCELERATING), SEZL (ACCELERATING), UAA (ACCELERATING), HSAI (STABLE), RZLV (DECELERATING), ABVX (DECELERATING), BHP (DECELERATING), RLAY (DECELERATING), SSTK (DECELERATING), ERAS (DECELERATING), KOD (DECELERATING), PLAY (DECELERATING).** **5 are still building and 8 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **33 building vs 24 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1372 names from focus+master+17(2026-12-14)
- scored: 1110; unscored: 274; published rows: 97
- **the scored universe's distribution** (the context for every count below): median 0.7411x, p75 1.1593x, p90 1.8761x, p99 5.9358x; 20.99% at or above 1.275x, **15.23% at or above 1.5x**, 8.29% at or above 2x, 3.96% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEZL | 150.89 | 0.153 | 1.7952 | 0.5740 | 0.0285 | ACCELERATING | 0.4806 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1216 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BBNX | 21.90 | 0.0327 | 1.4150 | 1.9160 | 0.0272 | DECELERATING | 1.3766 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 10954 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHOP | 169.53 | 0.0681 | 1.4113 | 1.0987 | 0.0319 | ACCELERATING | 3.2529 | recomputed_same_feed | n/a | n/a | Liquid | NEAR MISS | 28843 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LSCC | 156.86 | 0.0633 | 1.0908 | 1.0812 | 0.0342 | STABLE | 1.5916 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 47018 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IQMX | 11.69 | 0.154 | 1.0288 | 0.9536 | 0.0848 | ACCELERATING | 9.6831 | recomputed_same_feed | 15.0937 | 55.88 | Liquid | WATCH | 27743 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ULCC | 8.85 | 0.0283 | 0.9694 | 1.1806 | 0.0181 | DECELERATING | 2.6488 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 2584 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| JBLU | 3.56 | 0.0412 | 0.8106 | 0.5781 | 0.0163 | ACCELERATING | 0.9477 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 60272 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CAL | 9.18 | 0.0162 | 0.4224 | 0.2935 | 0.0063 | ACCELERATING | 0.7598 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 0 | not_subtracted | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARQT | 32.22 | 0.0126 | 0.2875 | 0.1748 | 0.0039 | ACCELERATING | 2.7038 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 613 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SFIX | 3.09 | 0.038 | 0.2783 | 0.3200 | 0.0170 | STABLE | 1.5960 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 5221 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RYTM | 127.37 | 3.95 | 58.4707 | 67.4354 | 3.2345 | DECELERATING | 9.1609 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 4101315 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ELVA | 3.02 | 1.89 | 32.1717 | 25.1237 | 0.9301 | ACCELERATING | 2.8950 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 122045 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KOD | 125.87 | 1.17 | 28.6334 | 33.8843 | 0.6843 | DECELERATING | 0.9361 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 175849 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PYXS | 2.05 | 0.301 | 15.9542 | 34.7046 | 0.2398 | DECELERATING | 1.7922 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 180933 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PLAY | 5.32 | 0.468 | 15.8589 | 22.1661 | 0.3201 | DECELERATING | 1.4510 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 269151 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RLAY | 22.19 | 0.364 | 12.0711 | 14.1834 | 0.1927 | DECELERATING | 1.3971 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 58357 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ERAS | 18.04 | 0.33 | 10.2380 | 14.3322 | 0.2421 | DECELERATING | 0.8364 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 451566 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| IMNM | 14.19 | 0.254 | 9.9741 | 6.8784 | 0.1159 | ACCELERATING | 2.6881 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 2892 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KODK | 9.01 | 0.809 | 9.3152 | 9.7279 | 0.6045 | DECELERATING | 10.6553 | recomputed_same_feed | 19.1797 | 83.90 | RVOL Required | WATCH | 523686 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| KYTX | 4.14 | 0.464 | 6.6810 | 9.7529 | 0.3281 | DECELERATING | 4.9396 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 182889 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BRUN | 2.97 | 0.518 | 6.5927 | 5.4633 | 0.2625 | ACCELERATING | 1.6042 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 195546 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ABVX | 75.75 | 0.303 | 5.9358 | 6.8398 | 0.1765 | DECELERATING | 0.8773 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 68076 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HSAI | 14.39 | 0.508 | 5.5660 | 5.5160 | 0.3085 | STABLE | 1.3457 | recomputed_same_feed | 1.3905 | 3.33 | RVOL Required | ALERT | 49031 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ORCL | 107.53 | 0.686 | 5.3564 | 6.0713 | 0.4559 | DECELERATING | 1.5267 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 8145309 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ADNT | 13.56 | 0.0993 | 4.9195 | 7.9795 | 0.0916 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 2217 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VIRT | 52.26 | 0.0831 | 4.8872 | 3.2398 | 0.0261 | ACCELERATING | 0.5836 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 0 | not_subtracted | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PFE | 27.06 | 0.451 | 4.8687 | 3.5351 | 0.2254 | ACCELERATING | 1.1768 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1317743 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ATER | 1.84 | 0.317 | 4.5952 | 4.7595 | 0.1459 | DECELERATING | 1.6473 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 23531 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UAA | 3.95 | 0.0949 | 4.4386 | 4.3041 | 0.0375 | ACCELERATING | 1.1636 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 37809 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| EIX | 63.79 | 0.106 | 4.3533 | 5.4008 | 0.0755 | DECELERATING | 2.4875 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 428 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| UTI | 26.17 | 0.146 | 4.2781 | 1.7927 | 0.0337 | ACCELERATING | 1.2624 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 4519 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BHP | 71.12 | 0.309 | 4.2294 | 5.4061 | 0.2810 | DECELERATING | 1.3306 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 600472 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CLNE | 1.12 | 0.104 | 3.8388 | 2.9753 | 0.0513 | ACCELERATING | 2.0572 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 5197 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RZLV | 1.34 | 0.464 | 3.8322 | 4.2146 | 0.3235 | DECELERATING | 0.6371 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 954275 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SSTK | 2.41 | 0.0899 | 3.7993 | 7.2055 | 0.0559 | DECELERATING | 0.5541 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 6758 | measured_from_nasdaq | 2026-12-15 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1384
- focus roster size: 12
- wider universe size: 1372
- scored: 1110; unpriced: 274; published rows: 97
- Required count: 26 (of 97 published)
- Liquid count: 71
- NEAR MISS count: 64 (33 building, 24 fading)
- alert count: 14 (5 building, 8 fading)
- crossings: 14 published; **90 across all 1110 scored names**
- universe distribution: median 0.7411x, p90 1.8761x; 15.23% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **UTI** - 4.2781x now vs 1.2624x on the prior session (recomputed_same_feed), close 26.17 - RVOL building 1.7927x -> 4.2781x, accumulation
- **VIRT** - 4.8872x now vs 0.5836x on the prior session (recomputed_same_feed), close 52.26 - RVOL building 3.2398x -> 4.8872x, accumulation
- **PFE** - 4.8687x now vs 1.1768x on the prior session (recomputed_same_feed), close 27.06 - RVOL building 3.5351x -> 4.8687x, accumulation
- **SEZL** - 1.7952x now vs 0.4806x on the prior session (recomputed_same_feed), close 150.89 - RVOL building 0.5740x -> 1.7952x, accumulation
- **UAA** - 4.4386x now vs 1.1636x on the prior session (recomputed_same_feed), close 3.95 - RVOL building 4.3041x -> 4.4386x, accumulation
- **HSAI** - 5.5660x now vs 1.3457x on the prior session (recomputed_same_feed), close 14.39 - RVOL flat 5.5160x -> 5.5660x
- **RZLV** - 3.8322x now vs 0.6371x on the prior session (recomputed_same_feed), close 1.34 - RVOL fading 4.2146x -> 3.8322x, distribution
- **ABVX** - 5.9358x now vs 0.8773x on the prior session (recomputed_same_feed), close 75.75 - RVOL fading 6.8398x -> 5.9358x, distribution
- **BHP** - 4.2294x now vs 1.3306x on the prior session (recomputed_same_feed), close 71.12 - RVOL fading 5.4061x -> 4.2294x, distribution
- **RLAY** - 12.0711x now vs 1.3971x on the prior session (recomputed_same_feed), close 22.19 - RVOL fading 14.1834x -> 12.0711x, distribution
- **SSTK** - 3.7993x now vs 0.5541x on the prior session (recomputed_same_feed), close 2.41 - RVOL fading 7.2055x -> 3.7993x, distribution
- **ERAS** - 10.2380x now vs 0.8364x on the prior session (recomputed_same_feed), close 18.04 - RVOL fading 14.3322x -> 10.2380x, distribution
- **KOD** - 28.6334x now vs 0.9361x on the prior session (recomputed_same_feed), close 125.87 - RVOL fading 33.8843x -> 28.6334x, distribution
- **PLAY** - 15.8589x now vs 1.4510x on the prior session (recomputed_same_feed), close 5.32 - RVOL fading 22.1661x -> 15.8589x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 33 building against 24 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| WRBY | 1.3935 | 1.4751 | 0.0602 | ACCELERATING | 0.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MGA | 1.3148 | 6.2266 | 0.2115 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JILL | 1.3525 | 0.7383 | 0.4149 | ACCELERATING | 3.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WGO | 1.4769 | 1.0122 | 0.5543 | ACCELERATING | 0.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ROCK | 1.3840 | 1.3109 | 0.5453 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GEMI | 1.4807 | 2.2942 | 0.8171 | ACCELERATING | 6.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVDA | 1.3348 | 0.6735 | 0.6764 | ACCELERATING | 12.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLUG | 1.3618 | 0.9627 | 0.7243 | ACCELERATING | 8.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHA | 1.4176 | 0.6049 | 0.7823 | ACCELERATING | 11.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTST | 1.3906 | 1.6436 | 0.8299 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CCOI | 1.2970 | 1.0138 | 0.7556 | ACCELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSAT | 1.2884 | 0.9001 | 0.7480 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AUR | 1.3665 | 1.1655 | 0.8308 | ACCELERATING | 4.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NKTR | 1.2889 | 3.1015 | 0.7807 | ACCELERATING | 8.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CGEM | 1.3491 | 1.7586 | 0.8791 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANTY | 1.3068 | 0.6325 | 0.8397 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RYAAY | 1.3609 | 1.1091 | 0.9525 | ACCELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AKAM | 1.3705 | 0.6555 | 0.9944 | ACCELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KHC | 1.2982 | 1.4320 | 0.9250 | ACCELERATING | 1.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SLS | 1.3150 | 3.5458 | 0.9692 | ACCELERATING | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GIS | 1.4567 | 1.1457 | 1.1342 | ACCELERATING | 8.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SHOP | 1.4113 | 3.2529 | 1.0987 | ACCELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PATH | 1.4217 | 0.4663 | 1.1263 | ACCELERATING | 16.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FLO | 1.3745 | 1.3123 | 1.1115 | ACCELERATING | 14.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CBRS | 1.3659 | 0.3698 | 1.1082 | ACCELERATING | 8.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RH | 1.3324 | 2.9678 | 1.0903 | ACCELERATING | 8.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| OTEX | 1.3709 | n/a | 1.1439 | ACCELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KLIC | 1.3799 | 1.2753 | 1.1575 | ACCELERATING | 11.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BMY | 1.3802 | 15.7539 | 1.1888 | ACCELERATING | 6.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CWH | 1.3197 | 1.2738 | 1.1524 | ACCELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| USAR | 1.3408 | 4.8456 | 1.2193 | ACCELERATING | 19.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BA | 1.4152 | 8.4062 | 1.3150 | ACCELERATING | 8.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NXH | 1.4148 | 0.4170 | 1.3210 | ACCELERATING | 6.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSX | 1.3253 | 1.0682 | 1.2895 | STABLE | 2.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMC | 1.4503 | 1.6251 | 1.4207 | STABLE | 9.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TEVA | 1.4734 | 2.1561 | 1.4444 | STABLE | 5.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TIGO | 1.4797 | 1.3886 | 1.4626 | STABLE | 0.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BEPC | 1.4897 | 1.5791 | 1.4758 | STABLE | 1.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LI | 1.4685 | 1.2710 | 1.4639 | STABLE | 7.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NVTS | 1.3725 | 1.1223 | 1.4082 | STABLE | 15.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DIS | 1.3662 | 1.3981 | 1.4850 | DECELERATING | 9.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRWV | 1.3992 | 1.2349 | 1.5235 | DECELERATING | 25.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MICC | 1.4526 | 4.8440 | 1.5822 | DECELERATING | 6.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TTAN | 1.2985 | 0.7019 | 1.4459 | DECELERATING | 4.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HQ | 1.3029 | 3.7922 | 1.4628 | DECELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TROX | 1.3746 | 5.0304 | 1.5559 | DECELERATING | 2.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADBE | 1.3096 | 0.7058 | 1.5062 | DECELERATING | 34.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRSP | 1.3508 | 2.7415 | 1.5480 | DECELERATING | 21.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CAMT | 1.3783 | 0.7370 | 1.6319 | DECELERATING | 25.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TLK | 1.3747 | 2.4512 | 1.6492 | DECELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PHAT | 1.4233 | 0.9285 | 1.7025 | DECELERATING | 1.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CRGY | 1.3301 | 1.9271 | 1.6094 | DECELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANRO | 1.4700 | 0.7916 | 1.7664 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ANET | 1.3909 | 1.7589 | 1.7052 | DECELERATING | 3.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ERO | 1.4096 | 2.0454 | 1.8176 | DECELERATING | 8.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CVX | 1.4669 | 0.9370 | 1.8980 | DECELERATING | 29.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NTLA | 1.3591 | 1.2057 | 1.8469 | DECELERATING | 15.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BBNX | 1.4150 | 1.3766 | 1.9160 | DECELERATING | 17.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ESRT | 1.4450 | 1.5024 | 1.9539 | DECELERATING | 8.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FHN | 1.4113 | 1.2060 | 1.9501 | DECELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| KURA | 1.4787 | 10.5638 | 2.0548 | DECELERATING | 4.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CSHR | 1.3189 | 1.8279 | 1.9048 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DDOG | 1.4718 | 1.6502 | 2.0653 | DECELERATING | 39.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XEL | 1.3538 | 1.1311 | 2.0424 | DECELERATING | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **9 entered**, **121 left**, **1 stayed**.

- entered: ARQT, BBNX, CAL, JBLU, LSCC, SEZL, SFIX, SHOP, ULCC
- left: AAOI, ACHC, ACTG, AVAV, BA, BDTX, BKNG, BKSY, BMRN, BMY, BROS, BTDR, BVN, BYND, CAVA, CHWY, CIFR, CLSK, COHR, COP, CORZ, COTY, CSCO, DIS, DKNG, DNTH, DNUT, DYN, ECX, FLO, FN, FND, FRO, FRVO, FSCO, GOOGL, GPRK, GRAB, HL, HOS, HSAI, HSHP, HWM, HYMC, IAG, IMXI, INIO, JKHY, KLAR, KODK, KSS, KTOS, KYN, LEGN, LI, LNC, LNG, MARA, MBX, METC, MGA, MICC, MKSI, MOD, MPC, MTDR, MU, NAVN, NCLD, NEXA, NOK, NOV, NXT, OBE, OIS, OKE, OKLO, ONON, ORKA, OUST, PENG, PFSI, PLX, PRM, PSI, PSQL, PUMP, RENT, RGNX, RIG, RPM, RXO, RXST, SECZ, SHEL, SHOO, SMR, SPCX, SSL, SVV, TBN, TMDX, TROX, TS, TSAT, TTI, UAL, UEC, USAR, VCYT, VDE, VG, VKTX, VOR, VOXR, WDC, WRBY, WY, XLAB, XPRO, YUM
- stayed: IQMX

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 1 of 10 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 378.4s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1110 of 1384 candidates
- unpriced names: 274 of 1384 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 97 published rows - measured_from_nasdaq 88, not_subtracted 9; 9 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **2 of the 12 focus-roster names could not be priced** - TRLN and VSEC had no usable regular-session window, so they are ABSENT from the focus table above (not zero, not a daily proxy). The focus table carries 10 of the 12 roster names.
- **274 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
