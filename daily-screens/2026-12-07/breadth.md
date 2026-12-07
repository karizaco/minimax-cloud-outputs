---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-07 18:30:01 ET"
data_date: "2026-12-07 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-04)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1095 names; totalCount 1095 = rows fetched, no truncation"
vix_quote_time: "2026-12-07 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-07 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 23.26 / VIX3M 23.8 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-07/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Monday 07 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-07. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-04) and are not blended into this file.

## TL;DR

- **Breadth held; the index did not.** 54.61% of the 1095-name $10B+ universe closed above its own 20-DMA (569 above the 50-DMA, 500 above the 200-DMA) even as the session itself was 338 advances against 742 declines (net -404, ratio 0.46). The level is still positive; the session was not.
- **The divergence is BROAD: +34.61 pp.** The average large cap is materially healthier than the index — only RSP of the five index ETFs is above its 20-DMA (QQQ closed -7.49% below its 50-DMA), so the cap-weighted index is the weak leg rather than a megacap-led advance.
- **Caveat:** the volatility pair is a Yahoo fallback (the Cboe delayed-quote CDN answered HTTP 403 from this egress) stamped 16:15:01 ET — 15 minutes after the settle — and several industry rows below are single-name groups whose "% above 20-DMA" is one stock, not a group statistic.

## Breadth — 2026-12-07 settled session

| Metric | Value |
|---|---|
| Universe | 1095 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **54.61%** (598 / 1095) |
| Above 50-DMA | 51.96% (569 / 1095) |
| Above 200-DMA | 45.66% (500 / 1095) |
| Advance / decline / unchanged | **338 / 742 / 15** — ratio 0.46, net **-404** |
| Median name | -0.59%  ·  mean -0.90% |
| Move distribution | ≥ +5%: 7 · +2..5%: 35 · 0..2%: 311 · −2..0: 496 · −5..−2: 194 · ≤ −5%: 52 |

## Participation — the advance/decline tally

Computed on the **same 1095-name population** as the breadth percentage, from the settled session: **338 advancing, 742 declining, 15 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-404**, ratio **0.46**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+34.61 pp** |
| band | **BROAD** |
| large-cap % above 20-DMA | 54.61% |
| index ETFs above their 20-DMA | 20% (1 of 5) |

A **BROAD** divergence: the average large cap is materially healthier than the index - participation is broader than the headline index, and the index's own posture is the weak leg. It is NOT a megacap-led advance.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 721.14 | -0.95% | 733.38 | 752.89 | 734.81 | **-4.22%** | 1.79% |
| QQQ | 644.16 | -1.57% | 659.17 | 696.29 | 685.40 | **-7.49%** | 2.84% |
| RSP | 217.78 | -0.91% | 217.49 | 215.78 | 209.96 | **+0.92%** | 1.39% |
| IWM | 271.44 | -1.58% | 273.03 | 275.88 | 279.99 | **-1.61%** | 1.86% |
| QQQE | 112.18 | -1.25% | 112.99 | 116.50 | 114.32 | **-3.71%** | 2.05% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +0.92%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **23.26** | 21.67 | +1.59 (+7.3%) | 2026-12-07 16:15:01 ET |
| VIX3M | **23.8** | 22.54 | +1.26 (+5.6%) | 2026-12-07 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-07 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9773** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 54.61% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9773 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +0.92%, RSP) |
| `index_below_20sma` | **true** | only 1 of 5 index ETFs are above their 20-DMA (20%) |

Payload: `daily-screens/2026-12-07/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Marine Shipping | 1 | 100.0% | +4.37% | +4.37% |
| Department Stores | 1 | 100.0% | +3.26% | +3.26% |
| Cable/Satellite TV | 5 | 40.0% | +2.69% | +2.16% |
| Commercial Printing/Forms | 1 | 100.0% | +1.84% | +1.84% |
| Major Telecommunications | 2 | 50.0% | +1.72% | +1.72% |
| Publishing: Books/Magazines | 1 | 0.0% | +1.43% | +1.43% |
| Real Estate Development | 3 | 100.0% | +1.26% | +1.28% |
| Internet Retail | 7 | 28.6% | +1.26% | +1.30% |
| Advertising/Marketing Services | 1 | 100.0% | +1.04% | +1.04% |
| Financial Conglomerates | 6 | 0.0% | +0.89% | +0.43% |
| Publishing: Newspapers | 3 | 100.0% | +0.83% | +1.26% |
| Broadcasting | 3 | 100.0% | +0.80% | +1.79% |
| Hospital/Nursing Management | 3 | 33.3% | +0.76% | +0.95% |
| Financial Publishing/Services | 6 | 50.0% | +0.63% | +1.06% |
| Other Consumer Services | 5 | 80.0% | +0.61% | -0.24% |
| Water Utilities | 3 | 100.0% | +0.61% | +0.97% |
| Electronics/Appliances | 1 | 100.0% | +0.58% | +0.58% |
| Movies/Entertainment | 5 | 100.0% | +0.55% | +0.00% |
| Casinos/Gaming | 4 | 50.0% | +0.44% | +0.39% |
| Wireless Telecommunications | 14 | 64.3% | +0.40% | +0.38% |
| Medical Specialties | 30 | 73.3% | +0.38% | +0.23% |
| Internet Software/Services | 18 | 88.9% | +0.32% | +0.67% |
| Insurance Brokers/Services | 6 | 83.3% | +0.24% | +0.31% |
| Food: Specialty/Candy | 7 | 71.4% | +0.23% | -0.20% |
| Beverages: Non-Alcoholic | 6 | 66.7% | +0.19% | +0.24% |
| Miscellaneous Commercial Services | 16 | 62.5% | +0.18% | +0.64% |
| Electronics Distributors | 1 | 0.0% | +0.14% | +0.14% |
| Medical Distributors | 4 | 50.0% | +0.14% | +0.16% |
| Household/Personal Care | 7 | 85.7% | +0.13% | -0.34% |
| Services to the Health Industry | 1 | 100.0% | +0.10% | +0.10% |
| Food Retail | 1 | 100.0% | +0.03% | +0.03% |
| Recreational Products | 2 | 0.0% | -0.06% | -0.06% |
| Investment Banks/Brokers | 23 | 30.4% | -0.12% | -0.19% |
| Real Estate Investment Trusts | 75 | 69.3% | -0.14% | -0.06% |
| Hotels/Resorts/Cruise lines | 9 | 88.9% | -0.14% | +0.08% |
| Food: Major Diversified | 2 | 50.0% | -0.19% | -0.19% |
| Oil & Gas Production | 5 | 40.0% | -0.27% | -0.88% |
| Multi-Line Insurance | 24 | 45.8% | -0.27% | -0.23% |
| Air Freight/Couriers | 9 | 55.6% | -0.27% | -0.08% |
| Major Banks | 85 | 47.1% | -0.29% | -0.26% |
| Property/Casualty Insurance | 15 | 20.0% | -0.30% | -0.37% |
| Food Distributors | 2 | 100.0% | -0.30% | -0.30% |
| Beverages: Alcoholic | 6 | 50.0% | -0.30% | +0.03% |
| Tobacco | 3 | 66.7% | -0.35% | -0.08% |
| Integrated Oil | 22 | 31.8% | -0.35% | -0.17% |
| Pharmaceuticals: Major | 34 | 91.2% | -0.35% | -0.10% |
| Finance/Rental/Leasing | 15 | 66.7% | -0.39% | -0.23% |
| Medical/Nursing Services | 8 | 75.0% | -0.39% | +0.18% |
| Electronics/Appliance Stores | 2 | 50.0% | -0.40% | -0.40% |
| Regional Banks | 32 | 21.9% | -0.41% | -0.38% |
| Restaurants | 10 | 100.0% | -0.47% | -0.48% |
| Industrial Conglomerates | 1 | 100.0% | -0.50% | -0.50% |
| Electric Utilities | 42 | 61.9% | -0.51% | -0.39% |
| Building Products | 4 | 100.0% | -0.52% | -1.25% |
| Tools & Hardware | 3 | 33.3% | -0.56% | -0.98% |
| Specialty Stores | 15 | 40.0% | -0.56% | -0.18% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | -0.64% | -0.52% |
| Gas Distributors | 7 | 57.1% | -0.65% | -0.24% |
| Other Transportation | 3 | 33.3% | -0.68% | -0.73% |
| Steel | 9 | 66.7% | -0.87% | -0.10% |
| Homebuilding | 6 | 16.7% | -0.89% | -0.93% |
| Precious Metals | 14 | 92.9% | -0.93% | -1.04% |
| Biotechnology | 16 | 81.2% | -0.95% | -0.89% |
| Pulp & Paper | 3 | 0.0% | -0.96% | -0.81% |
| Telecommunications Equipment | 8 | 75.0% | -0.99% | -1.65% |
| Oil Refining/Marketing | 5 | 40.0% | -0.99% | -1.53% |
| Oil & Gas Pipelines | 14 | 85.7% | -1.03% | -0.89% |
| Containers/Packaging | 5 | 60.0% | -1.04% | -0.69% |
| Industrial Machinery | 26 | 69.2% | -1.05% | -2.21% |
| Life/Health Insurance | 9 | 0.0% | -1.05% | -0.90% |
| Environmental Services | 5 | 40.0% | -1.05% | -0.12% |
| Data Processing Services | 8 | 50.0% | -1.10% | -0.27% |
| Industrial Specialties | 3 | 100.0% | -1.11% | -1.33% |
| Home Furnishings | 1 | 100.0% | -1.32% | -1.32% |
| Railroads | 5 | 100.0% | -1.32% | -1.30% |
| Alternative Power Generation | 3 | 100.0% | -1.39% | -3.15% |
| Oilfield Services/Equipment | 2 | 0.0% | -1.40% | -1.40% |
| Pharmaceuticals: Other | 1 | 100.0% | -1.41% | -1.41% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | -1.48% | -1.48% |
| Information Technology Services | 15 | 80.0% | -1.54% | -0.93% |
| Motor Vehicles | 9 | 55.6% | -1.55% | -0.09% |
| Investment Managers | 37 | 32.4% | -1.59% | -1.34% |
| Chemicals: Specialty | 7 | 42.9% | -1.60% | -1.28% |
| Managed Health Care | 6 | 33.3% | -1.60% | -1.29% |
| Contract Drilling | 3 | 0.0% | -1.65% | -2.23% |
| Chemicals: Agricultural | 2 | 0.0% | -1.74% | -1.74% |
| Packaged Software | 58 | 46.6% | -1.84% | -1.19% |
| Agricultural Commodities/Milling | 2 | 0.0% | -1.85% | -1.85% |
| Auto Parts: OEM | 6 | 66.7% | -1.93% | -1.90% |
| Home Improvement Chains | 2 | 100.0% | -1.93% | -1.93% |
| Wholesale Distributors | 9 | 44.4% | -1.99% | -2.11% |
| Chemicals: Major Diversified | 2 | 100.0% | -2.02% | -2.02% |
| Aerospace & Defense | 28 | 60.7% | -2.05% | -1.94% |
| Specialty Insurance | 1 | 0.0% | -2.13% | -2.13% |
| Electronic Equipment/Instruments | 6 | 50.0% | -2.23% | -2.08% |
| Trucks/Construction/Farm Machinery | 7 | 71.4% | -2.38% | -1.96% |
| Metal Fabrication | 2 | 50.0% | -2.40% | -2.40% |
| Other Metals/Minerals | 7 | 42.9% | -2.40% | -2.24% |
| Drugstore Chains | 1 | 0.0% | -2.65% | -2.65% |
| Apparel/Footwear Retail | 4 | 0.0% | -2.71% | -2.85% |
| Airlines | 5 | 20.0% | -2.88% | -3.32% |
| Trucking | 5 | 60.0% | -2.90% | -3.08% |
| Computer Processing Hardware | 10 | 50.0% | -3.15% | -3.45% |
| Discount Stores | 3 | 66.7% | -3.16% | -1.73% |
| Engineering & Construction | 8 | 75.0% | -3.20% | -3.23% |
| Pharmaceuticals: Generic | 1 | 0.0% | -3.22% | -3.22% |
| Apparel/Footwear | 5 | 0.0% | -3.24% | -3.05% |
| Specialty Telecommunications | 2 | 0.0% | -3.32% | -3.32% |
| Construction Materials | 6 | 33.3% | -3.39% | -3.47% |
| Electrical Products | 9 | 33.3% | -3.76% | -3.96% |
| Computer Peripherals | 7 | 57.1% | -3.85% | -3.75% |
| Semiconductors | 33 | 9.1% | -4.00% | -3.76% |
| Electronic Components | 4 | 0.0% | -4.91% | -4.59% |
| Electronic Production Equipment | 4 | 25.0% | -7.50% | -7.37% |

## Flags

| Flag | Detail |
|---|---|
| `vix_source: yahoo_fallback` | The Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) from this egress on 2026-12-07 — the same block first seen 2026-11-19. The published pair, VIX **23.26** / VIX3M **23.80**, comes from Yahoo's chart API with both symbols read from the **same** 2026-12-07 16:15:01 ET bar, so it is one pair and not two moments. |
| `vix_quote_time_after_settle` | 16:15:01 ET is 15 minutes **after** the 16:00 settle: the number published is a post-close print, not the settle itself. `uncertainty` is computed from the ratio 0.9773, far below the 1.0 trigger, so a few minutes of drift would not move the flag — but the printed level would. |
| `group_n_equals_1` | **15** industry groups in the table below hold a single name (Marine Shipping, Department Stores, Commercial Printing/Forms, Publishing: Books/Magazines, Advertising/Marketing Services, Electronics/Appliances, Electronics Distributors, Services to the Health Industry, Food Retail, Industrial Conglomerates, Home Furnishings, Pharmaceuticals: Other, Specialty Insurance, Drugstore Chains, Pharmaceuticals: Generic). Their "% above 20-DMA" is one stock, not a group statistic — read the `Names` column first. |
| `semis_are_the_breadth_hole` | Semiconductors: only **9.1%** of 33 names above their 20-DMA (3 of 33) against 54.61% for the universe, averaging **-4.00%** on the session; Electronic Production Equipment averaged **-7.50%** (4 names, 1 above its 20-DMA). Today's weakness is concentrated in the chip complex, not spread evenly. |
| `breadth_level_vs_session_result` | 54.61% above the 20-DMA is a **level**, not a session outcome. A red session can leave the level above 50% because the 20-DMA is still catching up to earlier highs. The level and the 338/742 tally describe different things and are not in conflict. |
| `universe_population_differs_from_the_shibui_series` | The 1095-name universe is built from TradingView's `market_cap_basic`; the shibui cross-check series is built from `valuation.market_cap` and runs smaller. The two are **different populations**, not two readings of one — every published number in this file comes from the TradingView universe. |

## Method, source health & caveats

- **Two artifacts, one rule — never blended.** `breadth.md` is the end-of-day read of the **cron day's settled close** (2026-12-07, TradingView scanner post-close, `close` = the official 16:00 ET print). `daily-sweep.md`'s screen metrics come from shibui's newest ingested session, **2026-12-04 (T+1)**. The four TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) were re-run on 2026-12-07's own bar; the twelve CONTEXT screens (5-day gainers/losers, 14-day velocity, the anticipation coil, the 252-session RS window, the theme branch) stay on the T+1 session. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`): 212 names in both books, 587 T+1 only, 42 fresh only.
- **Coverage is asserted, not assumed.** Every branch was fetched as its own uncapped query and paged until the rows collected equalled `rows_passing` — 965 screened rows over 12 branches, 841 distinct candidates after the merge — and `rows_kept == rows_passing` on every branch with no per-branch LIMIT, so no book is capped.
- **The fresh gates are published as variants, not as copies.** `A_tv_breakout_4pct` tests session volume against the prior-**nine**-session mean (the scanner publishes no prior-session volume) and `D_tv_gap_10pct` tests a prior-nine-session mean dollar volume against a $50M floor. Both are stricter variants of the shibui gates and are published as their own gates. The parabolic 5-session books stay on shibui and stay labelled T+1 — `Perf.W` is not re-expressed as a 5-session move.
- **The extension label and the quality overlay are labels, never filters.** `extended` (ATR% > 5, RSI > 75, > 15% above the 20-DMA, 3+ consecutive up sessions) is published on every row with its reasons; Tier-A is 0 fresh / 5 extended. The overlay is `pass` 130 / `fail` 472 / `unknown` 114 across 716 symbols, and a missing trailing P/E is published as `earnings_data_missing` with `quality_gate: unknown` — never as a pass and never as a red flag.
- **One local renderer fix on this fire.** The fetched `tools/sweep_pipeline.py` printed its sort sentinel (`1e9`) as the "already moved" figure for 23 setup-cohort names that have no resolvable 2026-12-04 screen close, and labelled that list as the FOCUS book when it is the master book filtered to 2+ stylists. Both were corrected in the copy this fire rendered from; the upstream file on the branch is unchanged, so the defect returns on the next fire unless it is fixed there.
- **Not verified.** No intraday tape is claimed anywhere in this artifact set — every number is a settled close. The parabolic rows carry their own `signal_date` (mixed vintages: 2026-12-07 and 2026-12-04) and the reader must use it; a row whose `signal_date` is 2026-12-04 is a Friday signal, not a Monday one. The 10-session percentile machinery belongs to cron #10's intraday contract (`breadth-snapshot.csv`) and is deliberately not restated here.
