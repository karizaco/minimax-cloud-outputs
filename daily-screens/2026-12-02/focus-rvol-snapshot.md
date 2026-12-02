---
date: 2026-12-02
cron: 07-stock-screener-focus-rvol-09:45
fire_time_et: "09:45"
fire_date: 2026-12-02
focus_dir_date: 2026-12-01
screen_data_date: 2026-11-30
lag_sessions: 1
universe_source: focus_plus_wider
universe_size: 1634
wider_universe_source: focus+master+17
wider_universe_size: 1622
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
upstream: /workspace/daily-screens/2026-12-01/focus.md
names_unpriced: 314
published_rows: 94
selectivity: broad_tape
universe_median_rvol: 0.6459
universe_p90_rvol: 1.7007
universe_share_ge_1_5_pct: 11.44
universe_crossings: 110
---

# Focus RVOL snapshot - 2026-12-02 09:45 ET (cron #07)

## TL;DR
- **1320 of 1634** names scored (12 focus + 1622 wider union); **94 rows published** (the focus roster, the top 25 of the wider union, and every name in the near-miss band).
- **Required: 26 of 94 published** (68 Liquid); **61 near misses**; **19 alerts** (provable crossings).
- **The tape today: `broad_tape`.** **11.44% of the 1320 scored names cleared the 1.5x bar** (median 0.6459x, p90 1.7007x) and there were **110 crossings** across the whole scored set - the bar is a DESCRIPTION of a broad move, not a selection of it. 
- **Alerts: NP (ACCELERATING), OKTA (ACCELERATING), NAK (ACCELERATING), FAC (ACCELERATING), NCNO (ACCELERATING), MDB (ACCELERATING), SMMT (ACCELERATING), M (ACCELERATING), NWL (ACCELERATING), CRNC (DECELERATING), GRFS (DECELERATING), HGV (DECELERATING), ARGX (DECELERATING), CVNA (DECELERATING), STUB (DECELERATING), RKT (DECELERATING), PCG (DECELERATING), GTLB (DECELERATING), SIG (DECELERATING).** **9 are still building and 10 are already fading** between the earlier snapshot and the fire; the near-miss watch list is **34 building vs 22 fading**.
- **Every prior reading is RECOMPUTED on the same feed and the SAME TradingView denominator as today's reading**, so both sides of each crossing are one scale. The TV denominator is a rolling average and moves between fetches, so a published prior value is a cross-check, never the baseline.
- **The focus roster alone is a momentum screen on the previous session's data and structurally misses the day's movers**; the wider union is what carries them.

## Universe
- focus roster: 12 names
- wider union: 1622 names from focus+master+17
- scored: 1320; unscored: 314; published rows: 94
- **the scored universe's distribution** (the context for every count below): median 0.6459x, p75 0.9919x, p90 1.7007x, p99 10.8562x; 16.06% at or above 1.275x, **11.44% at or above 1.5x**, 7.27% at or above 2x, 3.86% at or above 3x - selectivity: **broad_tape**

## Focus table

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SMMT | 26.60 | 0.283 | 1.8137 | 1.2887 | 0.1345 | ACCELERATING | 1.2887 | recomputed_same_feed | 1.4099 | 9.52 | RVOL Required | ALERT | 327332 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SHAZ | 25.54 | 0.125 | 1.1835 | 1.1690 | 0.0777 | STABLE | 1.7689 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 120678 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| AGLT | 8.90 | 0.171 | 1.1724 | 1.3427 | 0.1126 | DECELERATING | 2.1116 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 61453 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BE | 219.57 | 0.181 | 0.9919 | 1.0284 | 0.1195 | STABLE | 3.7151 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 1405364 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| VSAT | 75.75 | 0.0318 | 0.8030 | 0.7312 | 0.0173 | ACCELERATING | 1.2194 | recomputed_same_feed | 1.2995 | 6.40 | Liquid | WATCH | 4831 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RXRX | 3.34 | 0.0639 | 0.7866 | 0.6551 | 0.0331 | ACCELERATING | 0.9440 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 446820 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LIND | 40.39 | 0.111 | 0.5196 | 0.3085 | 0.0423 | ACCELERATING | 1.0816 | recomputed_same_feed | 1.3941 | 28.89 | Liquid | WATCH | 693 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BTDR | 3.93 | 0.0512 | 0.4646 | 0.6159 | 0.0400 | DECELERATING | 1.5802 | recomputed_same_feed | n/a | n/a | Liquid | WATCH | 436430 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

## Wider universe

The top 25 of the wider union by `rvol_now`.

| symbol | close | rvol_intraday_live | rvol_now | rvol_prev | rvol_at_09_38 | rvol_trend | prev_session_rvol | prev_session_rvol_source | prev_session_rvol_published | denominator_drift_pct | bucket | tier | pm_vol | pm_vol_source | data timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GTLB | 55.03 | 1.04 | 37.4648 | 44.7311 | 0.7419 | DECELERATING | 1.2311 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 819315 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| DNTH | 90.95 | 0.794 | 24.1182 | 25.5352 | 0.3790 | DECELERATING | n/a | unavailable | n/a | n/a | RVOL Required | WATCH | 107938 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NP | 25.94 | 0.825 | 21.8690 | 16.8832 | 0.4038 | ACCELERATING | 0.5045 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 10269 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| LFTO | 25.35 | 1.65 | 20.0078 | 22.7624 | 1.0722 | DECELERATING | 7.1954 | recomputed_same_feed | 9.1202 | 26.75 | RVOL Required | WATCH | 878122 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SIG | 102.15 | 0.631 | 18.6747 | 31.4863 | 0.5184 | DECELERATING | 0.8241 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 383969 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ADT | 9.94 | 0.682 | 16.3087 | 23.9314 | 0.5593 | DECELERATING | 2.8574 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 9617185 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| MDB | 286.33 | 1.05 | 15.4689 | 14.5393 | 0.5879 | ACCELERATING | 1.0151 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 229240 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| PCG | 14.56 | 0.53 | 12.9259 | 20.0815 | 0.4993 | DECELERATING | 0.5585 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 10483661 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BBOT | 1.53 | 0.739 | 12.5722 | 7.9173 | 0.2730 | ACCELERATING | 3.9438 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 37884 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| RKT | 15.91 | 0.405 | 12.1766 | 17.9308 | 0.2796 | DECELERATING | 0.7592 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 5088866 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NWL | 6.58 | 0.458 | 11.7178 | 11.6441 | 0.2788 | ACCELERATING | 1.0728 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 170800 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| M | 22.12 | 0.492 | 11.1407 | 10.7955 | 0.2387 | ACCELERATING | 0.4909 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1005662 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| OKTA | 201.74 | 0.774 | 10.9219 | 6.8082 | 0.2596 | ACCELERATING | 1.1250 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 358321 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NAK | 0.32 | 1.06 | 10.8562 | 7.0990 | 0.4869 | ACCELERATING | 0.4166 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1274921 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| HGV | 44.75 | 0.231 | 10.6383 | 13.0087 | 0.1628 | DECELERATING | 0.6167 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 87961 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| ARGX | 1150.94 | 0.829 | 9.5834 | 12.0311 | 0.5788 | DECELERATING | 0.5984 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 82681 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| FAC | 4.71 | 0.624 | 9.3709 | 6.9284 | 0.2767 | ACCELERATING | 1.0709 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 20948 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRFS | 7.32 | 0.299 | 8.8951 | 10.6343 | 0.2218 | DECELERATING | 0.8460 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 82130 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CRNC | 7.25 | 0.436 | 8.5690 | 9.4186 | 0.3051 | DECELERATING | 0.4778 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 29980 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| NCNO | 21.61 | 0.168 | 7.9266 | 6.5331 | 0.0937 | ACCELERATING | 0.6318 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 7007 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| STUB | 5.09 | 0.306 | 7.6871 | 12.7883 | 0.2883 | DECELERATING | 0.5834 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 1603215 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| SNDK | 88.30 | 0.149 | 6.5358 | 6.7398 | 0.1016 | DECELERATING | 7.6503 | recomputed_same_feed | 7.7266 | 1.00 | RVOL Required | WATCH | 7095749 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| GRND | 14.77 | 0.223 | 6.1240 | 0.1230 | 0.0027 | ACCELERATING | 2.1911 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 0 | not_subtracted | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| BOX | 47.33 | 0.274 | 5.8910 | 5.0421 | 0.1214 | ACCELERATING | 1.5030 | recomputed_same_feed | n/a | n/a | RVOL Required | WATCH | 33311 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |
| CVNA | 73.71 | 0.375 | 5.6718 | 9.2347 | 0.3598 | DECELERATING | 0.6521 | recomputed_same_feed | n/a | n/a | RVOL Required | ALERT | 2793894 | measured_from_nasdaq | 2026-12-02 09:45 ET (last completed 5m bar, stamped 09:40; volume window 09:30-09:45 ET) |

### Counts
- universe size: 1634
- focus roster size: 12
- wider universe size: 1622
- scored: 1320; unpriced: 314; published rows: 94
- Required count: 26 (of 94 published)
- Liquid count: 68
- NEAR MISS count: 61 (34 building, 22 fading)
- alert count: 19 (9 building, 10 fading)
- crossings: 19 published; **110 across all 1320 scored names**
- universe distribution: median 0.6459x, p90 1.7007x; 11.44% of the scored universe at or above 1.5x (selectivity: broad_tape)

## Alerts

A name is listed only if the crossing is PROVEN: `prev_session_rvol` below 1.5x and `rvol_now` at or above it, both sides on the same feed and the same denominator. Ordered by the trend delta (the earlier cross-check snapshot -> the fire), so the names still BUILDING come first.

- **NP** - 21.8690x now vs 0.5045x on the prior session (recomputed_same_feed), close 25.94 - RVOL building 16.8832x -> 21.8690x, accumulation
- **OKTA** - 10.9219x now vs 1.1250x on the prior session (recomputed_same_feed), close 201.74 - RVOL building 6.8082x -> 10.9219x, accumulation
- **NAK** - 10.8562x now vs 0.4166x on the prior session (recomputed_same_feed), close 0.32 - RVOL building 7.0990x -> 10.8562x, accumulation
- **FAC** - 9.3709x now vs 1.0709x on the prior session (recomputed_same_feed), close 4.71 - RVOL building 6.9284x -> 9.3709x, accumulation
- **NCNO** - 7.9266x now vs 0.6318x on the prior session (recomputed_same_feed), close 21.61 - RVOL building 6.5331x -> 7.9266x, accumulation
- **MDB** - 15.4689x now vs 1.0151x on the prior session (recomputed_same_feed), close 286.33 - RVOL building 14.5393x -> 15.4689x, accumulation
- **SMMT** - 1.8137x now vs 1.2887x on the prior session (recomputed_same_feed), close 26.60 - RVOL building 1.2887x -> 1.8137x, accumulation
- **M** - 11.1407x now vs 0.4909x on the prior session (recomputed_same_feed), close 22.12 - RVOL building 10.7955x -> 11.1407x, accumulation
- **NWL** - 11.7178x now vs 1.0728x on the prior session (recomputed_same_feed), close 6.58 - RVOL building 11.6441x -> 11.7178x, accumulation
- **CRNC** - 8.5690x now vs 0.4778x on the prior session (recomputed_same_feed), close 7.25 - RVOL fading 9.4186x -> 8.5690x, distribution
- **GRFS** - 8.8951x now vs 0.8460x on the prior session (recomputed_same_feed), close 7.32 - RVOL fading 10.6343x -> 8.8951x, distribution
- **HGV** - 10.6383x now vs 0.6167x on the prior session (recomputed_same_feed), close 44.75 - RVOL fading 13.0087x -> 10.6383x, distribution
- **ARGX** - 9.5834x now vs 0.5984x on the prior session (recomputed_same_feed), close 1150.94 - RVOL fading 12.0311x -> 9.5834x, distribution
- **CVNA** - 5.6718x now vs 0.6521x on the prior session (recomputed_same_feed), close 73.71 - RVOL fading 9.2347x -> 5.6718x, distribution
- **STUB** - 7.6871x now vs 0.5834x on the prior session (recomputed_same_feed), close 5.09 - RVOL fading 12.7883x -> 7.6871x, distribution
- **RKT** - 12.1766x now vs 0.7592x on the prior session (recomputed_same_feed), close 15.91 - RVOL fading 17.9308x -> 12.1766x, distribution
- **PCG** - 12.9259x now vs 0.5585x on the prior session (recomputed_same_feed), close 14.56 - RVOL fading 20.0815x -> 12.9259x, distribution
- **GTLB** - 37.4648x now vs 1.2311x on the prior session (recomputed_same_feed), close 55.03 - RVOL fading 44.7311x -> 37.4648x, distribution
- **SIG** - 18.6747x now vs 0.8241x on the prior session (recomputed_same_feed), close 102.15 - RVOL fading 31.4863x -> 18.6747x, distribution

## Near misses

Names between 1.275x and 1.5x - the tradable edge. Each would become an ALERT if `rvol_now` reaches 1.5x while `prev_session_rvol` stays below 1.5x. **Ordered by the trend delta, so the names that are BUILDING come first** - today's split is 34 building against 22 fading, and the fading ones were a watch list in name only.

| symbol | rvol_now | prev_session_rvol | rvol_prev | rvol_trend | pm_share_pct | what would turn it into an alert |
|---|---|---|---|---|---|---|
| MOH | 1.4029 | 0.9454 | 0.1743 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LII | 1.4877 | 2.5809 | 0.4640 | ACCELERATING | 1.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HONA | 1.3877 | 0.8600 | 0.4207 | ACCELERATING | 0.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DRH | 1.4667 | 0.7465 | 0.5499 | ACCELERATING | 0.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DAVA | 1.3151 | 0.5799 | 0.4029 | ACCELERATING | 2.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| RGEN | 1.3728 | 1.0793 | 0.5777 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| JBHT | 1.3022 | 0.7319 | 0.5499 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NN | 1.4655 | 0.6618 | 0.7276 | ACCELERATING | 0.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CORT | 1.3539 | 1.6919 | 0.6450 | ACCELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| FENC | 1.3239 | 1.4141 | 0.6571 | ACCELERATING | 1.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VSXY | 1.4874 | 1.4727 | 0.8314 | ACCELERATING | 3.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ARRY | 1.4851 | 0.7172 | 0.8528 | ACCELERATING | 1.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TLRY | 1.2883 | 1.4476 | 0.6898 | ACCELERATING | 7.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NESR | 1.3517 | 0.5565 | 0.7764 | ACCELERATING | 16.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| POET | 1.4860 | 0.5846 | 0.9274 | ACCELERATING | 16.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PR | 1.3128 | 0.9695 | 0.7588 | ACCELERATING | 0.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SG | 1.4438 | 1.1789 | 0.9011 | ACCELERATING | 0.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ASPI | 1.3983 | 1.0600 | 0.9303 | ACCELERATING | 5.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| HLN | 1.3894 | 1.5769 | 0.9245 | ACCELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| UNCY | 1.4402 | 0.3459 | 0.9952 | ACCELERATING | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EMR | 1.4164 | 0.5272 | 0.9870 | ACCELERATING | 1.7 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AMPX | 1.3551 | 0.9616 | 0.9905 | ACCELERATING | 13.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALM | 1.4488 | 0.6148 | 1.0891 | ACCELERATING | 7.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| APP | 1.3089 | 0.9159 | 0.9574 | ACCELERATING | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XRAY | 1.3528 | 0.4780 | 1.0614 | ACCELERATING | 6.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| NCLH | 1.4209 | 2.4759 | 1.1504 | ACCELERATING | 7.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| BCSF | 1.3546 | 1.3762 | 1.1162 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LSCC | 1.2909 | 1.2768 | 1.0553 | ACCELERATING | 4.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| XPEV | 1.3669 | 0.8138 | 1.1334 | ACCELERATING | 20.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LITE | 1.3269 | 0.8222 | 1.1042 | ACCELERATING | 23.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALNT | 1.4013 | 0.8228 | 1.2048 | ACCELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABSI | 1.4987 | 0.8255 | 1.3393 | ACCELERATING | 4.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| TEAM | 1.3038 | 0.7998 | 1.1803 | ACCELERATING | 6.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MSFT | 1.2900 | 1.5222 | 1.1904 | ACCELERATING | 8.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| VOYG | 1.2838 | 1.4212 | 1.2393 | STABLE | 11.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELVR | 1.3130 | 0.5985 | 1.2783 | STABLE | 26.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AAL | 1.3561 | 2.2483 | 1.3558 | STABLE | 9.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CELH | 1.3213 | 2.7669 | 1.3210 | STABLE | 12.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PALI | 1.4732 | n/a | 1.5074 | STABLE | 7.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ELF | 1.4755 | 0.8460 | 1.5272 | DECELERATING | 3.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GILD | 1.3539 | 0.6366 | 1.4379 | DECELERATING | 10.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ABTC | 1.4702 | 6.2560 | 1.5561 | DECELERATING | 13.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| EBAY | 1.4852 | 0.9971 | 1.6065 | DECELERATING | 2.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PRLD | 1.2876 | 0.5125 | 1.4112 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GO | 1.4577 | 0.6066 | 1.6155 | DECELERATING | 2.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| AFRM | 1.4896 | 0.9740 | 1.6793 | DECELERATING | 3.1 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| IAM | 1.4325 | 1.9012 | 1.6322 | DECELERATING | 4.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| REMX | 1.3074 | 0.5781 | 1.5219 | DECELERATING | n/a | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ADMA | 1.3869 | 1.0572 | 1.6493 | DECELERATING | 4.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CHPT | 1.3042 | 1.0876 | 1.6063 | DECELERATING | 4.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| LNG | 1.4520 | 1.6084 | 1.7626 | DECELERATING | 2.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GILT | 1.4289 | 0.4258 | 1.7577 | DECELERATING | 31.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| WLK | 1.3276 | 1.1629 | 1.6802 | DECELERATING | 6.9 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| MNPR | 1.2921 | 1.8565 | 1.7155 | DECELERATING | 34.8 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| ALMR | 1.3279 | 2.2664 | 1.8215 | DECELERATING | 2.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| SANM | 1.3560 | 0.5351 | 1.8893 | DECELERATING | 39.0 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| GLAS | 1.3288 | 6.4198 | 1.8841 | DECELERATING | 24.5 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| DBVT | 1.3926 | 3.7381 | 2.0998 | DECELERATING | 30.4 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PLTK | 1.4984 | 1.1802 | 2.3798 | DECELERATING | 2.6 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| PRQR | 1.4079 | 0.4462 | 2.3503 | DECELERATING | 26.3 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |
| CTVA | 1.3842 | 0.7339 | 2.5968 | DECELERATING | 42.2 | rvol_now reaching 1.5x with prev_session_rvol below 1.5x |

## Universe change

The focus roster against the previous session's published roster: **5 entered**, **114 left**, **3 stayed**.

- entered: AGLT, BE, BTDR, RXRX, SHAZ
- left: ABTC, ADRX, ADTN, AIRO, ALEC, AMZN, ARWR, ATER, ATI, AZTA, BBAI, BEP, BHF, BIRK, BMRN, BSTZ, BTU, BULL, BW, CADL, CAG, CBRS, CCC, CDE, CDW, CLSK, CNQ, COCO, COIN, COLM, COP, CORT, CRCL, CRWV, CSCO, CSGP, CVI, CVLT, DDOG, DOCU, EDN, ELMT, EOSE, EROC, EUV, FENC, FISV, FOSL, FSLR, FUTU, GEN, GLNK, GPGI, HAL, HLF, IMUX, INTC, IREN, JBS, KGC, KR, KRSA, LFTO, LSCC, LULU, MAA, MDT, MGNI, MIR, MLTX, MNR, MSTR, MWH, NEE, NET, NVDA, NVS, OCUL, OWL, PFE, PTC, PURR, QBTS, QNC, QTTB, RBRK, RELY, REPL, RIG, RLMD, ROIV, SERV, SHOP, SLB, SNDK, SPCX, SR, SUI, TARA, TNXP, TRMD, TTEC, TVTX, UNFI, USAR, UTHR, UUUU, VERA, VTRS, VYLR, W, WIX, WYFI, ZBIO
- stayed: LIND, SMMT, VSAT

This turnover is why the prior reading is recomputed rather than read from the previous session's published CSV: only 3 of 8 roster names were in that file, so a published baseline would be `n/a` on nearly every row and the alert tier would be silently dead again.

## Method
- scored by `tools/focus_rvol_score.py` in 321.7s
- window volume: Yahoo 5m bars, 09:30/09:35/09:40 stamps, the last COMPLETED bar
- prior-10 same-window baseline: the same Yahoo series
- prior-10 full-day volume: Yahoo 1d bars (median ratio 1.0000 vs Nasdaq consolidated, max deviation 0.32%)
- denominator: TV `average_volume_10d_calc`, ONE pull used for BOTH sides of every crossing
- the previous session's reading is recomputed on that same denominator; the published value is carried as a cross-check with its drift
- **one vintage per artifact**: the whole run is one process, so every published number comes from the same bytes. The pre-market pass fetches the same window again with includePrePost=true, and the session volume in THAT response is compared with the bulk pass's - a drift over 2% publishes the share as `n/a` rather than mixing vintages
- pre-market: `pm_vol` is MEASURED for the published rows (the bars before 09:30 on the includePrePost response) and is not subtracted from the session volume - the session bars exclude pre-market by construction

## Source health
- TradingView scanner (the denominator): one pull, no truncation and no coverage problem reported - one denominator set used for BOTH sides of every crossing
- Yahoo chart API (session volume, close, baselines): healthy; the engine scored 1320 of 1634 candidates
- unpriced names: 314 of 1634 candidates had no usable session window (`no_session_bars`); they are reported as unpriced, never as a zero
- pre-market share: 94 published rows - measured_from_nasdaq 86, not_subtracted 8; 8 row(s) carried NO measurable pre-market volume (Yahoo's pre-open bars carry volume 0 and Nasdaq's pre-session counter had no row for them), so their `pm_vol_source` reads `not_subtracted` and their `pm_share_pct` is `n/a` rather than a wrong number

## Degradation / caveats
- **314 candidates could not be priced** - no regular-session bars in the fetched window. They are excluded from every count rather than published as a zero or a daily proxy.
- **The universe is a CANDIDATE SET, not the market.** It is unioned from the previous session's published files (the focus roster, the sweep's master list and cron #17's mover boards). A name that was in none of them cannot appear here.
- **The wider table shows the TOP 25, not every name above the bar.** On a broad tape the counts above give the full picture; the table is the screen, the counts are the context.
- **`rvol_tod_normalised` is a MORNING metric** - how hot a name is against its OWN norm at 09:45. It is not a full-day relative volume and it is not comparable with cron #09's completed-session `rvol_<date>` (call that `rvol_session_eod`).
- **`rvol_intraday_live` is reference only** - mechanically tiny at 09:45, never used for bucketing.
- **`rvol_trend` is the earlier-snapshot delta** (`rvol_now` - `rvol_prev`); the session-over-session delta is carried as `rvol_vs_prev_session`.
- **The TV denominator is a rolling average** and moves ~2% every 15 minutes, so a name sitting within ~2% of the bar can flip on the denominator alone.
- **The pre-market share is measured only on the fire's OWN day.** Nasdaq's pre-session counter is the source (Yahoo's extended-hours bars carry volume 0 - measured 2026-11-13, on the live session and on history), and a REPLAY cannot measure it at all: the endpoint serves TODAY's pre-market, which is a different session. On a replay the rows read `pm_vol_source: not_subtracted` and the share is `n/a` rather than a wrong number.
- **`lag_sessions` is a WEEKDAY count** between the sweep's own `Screen data_date:` and this fire - a venue holiday inside the gap would add one, so it is an upper bound.
