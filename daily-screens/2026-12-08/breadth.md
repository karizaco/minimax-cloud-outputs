---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-08 18:30:01 ET"
data_date: "2026-12-08 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-07)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1081 names; totalCount 1081 = rows fetched, no truncation"
vix_quote_time: "2026-12-08 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-08 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 21.83 / VIX3M 22.82 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-08/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Tuesday 08 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-08. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-07) and are not blended into this file.

## TL;DR

- **Breadth did not confirm the index.** **48.66%** of the 1,081-name large-cap universe closed above its own 20-DMA (49.49% above the 50-DMA, 46.62% above the 200-DMA) and the tape was negative - **468 advancing / 605 declining / 8 unchanged, a ratio of 0.77 and a net -137**, median name **-0.24%** - while the index ETFs were mixed (SPY +0.45%, QQQ +0.86%, IWM -0.35%, RSP +0.00%). The average large cap was slightly red on a green cap-weighted index.
- **Divergence +8.66 pp - MATCHED.** Only **2 of 5** index ETFs are above their own 20-DMA (40%) against 48.66% of the broad universe, well inside the +/-15 pp band: the index posture is representative of the typical large cap. Neither a megacap-led advance nor a broad-market collapse.
- **The caveat: the volatility pair is a fallback print.** VIX **21.83** / VIX3M **22.82** (ratio 0.9566, `uncertainty: false`) was served by the **Yahoo chart API** because the Cboe delayed-quote CDN answered **HTTP 403** from this egress; both symbols come from the same session bar (16:15:01 ET). VIX fell 6.1% on the day, but the index itself sits **below** its 20-DMA (2 of 5) - calmer vol is not a green light on posture.

## Breadth — 2026-12-08 settled session

| Metric | Value |
|---|---|
| Universe | 1081 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **48.66%** (526 / 1081) |
| Above 50-DMA | 49.49% (535 / 1081) |
| Above 200-DMA | 46.62% (504 / 1081) |
| Advance / decline / unchanged | **468 / 605 / 8** — ratio 0.77, net **-137** |
| Median name | -0.24%  ·  mean +0.03% |
| Move distribution | ≥ +5%: 28 · +2..5%: 82 · 0..2%: 366 · −2..0: 511 · −5..−2: 86 · ≤ −5%: 8 |

## Participation — the advance/decline tally

Computed on the **same 1081-name population** as the breadth percentage, from the settled session: **468 advancing, 605 declining, 8 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-137**, ratio **0.77**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+8.66 pp** |
| band | **MATCHED** |
| large-cap % above 20-DMA | 48.66% |
| index ETFs above their 20-DMA | 40% (2 of 5) |

A **MATCHED** divergence: the average large cap and the index ETFs are in the same posture - the index's own position is representative of the typical large cap, with a divergence of +8.66 pp (the band flips at +/-15 pp).

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 724.36 | +0.45% | 731.96 | 752.06 | 735.02 | **-3.68%** | 1.72% |
| QQQ | 649.73 | +0.86% | 657.69 | 694.55 | 685.65 | **-6.45%** | 2.71% |
| RSP | 217.78 | +0.00% | 217.33 | 215.95 | 210.04 | **+0.85%** | 1.34% |
| IWM | 270.49 | -0.35% | 272.43 | 275.69 | 280.04 | **-1.89%** | 1.81% |
| QQQE | 113.13 | +0.85% | 112.87 | 116.36 | 114.38 | **-2.78%** | 1.96% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +0.85%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **21.83** | 23.26 | -1.43 (-6.1%) | 2026-12-08 16:15:01 ET |
| VIX3M | **22.82** | 23.8 | -0.98 (-4.1%) | 2026-12-08 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-08 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9566** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 48.66% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9566 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +0.85%, RSP) |
| `index_below_20sma` | **true** | only 2 of 5 index ETFs are above their 20-DMA (40%) |

Payload: `daily-screens/2026-12-08/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Cable/Satellite TV | 5 | 60.0% | +5.02% | +2.57% |
| Information Technology Services | 15 | 80.0% | +3.43% | +2.70% |
| Specialty Telecommunications | 2 | 0.0% | +3.24% | +3.24% |
| Department Stores | 1 | 100.0% | +2.85% | +2.85% |
| Packaged Software | 58 | 56.9% | +2.69% | +2.57% |
| Marine Shipping | 1 | 100.0% | +2.28% | +2.28% |
| Data Processing Services | 8 | 62.5% | +1.87% | +0.70% |
| Internet Retail | 7 | 57.1% | +1.77% | +0.89% |
| Investment Banks/Brokers | 24 | 45.8% | +1.57% | +0.62% |
| Hotels/Resorts/Cruise lines | 9 | 100.0% | +1.38% | +1.36% |
| Publishing: Newspapers | 3 | 100.0% | +1.35% | +1.74% |
| Casinos/Gaming | 4 | 50.0% | +1.23% | +1.23% |
| Recreational Products | 2 | 50.0% | +1.22% | +1.22% |
| Computer Processing Hardware | 10 | 70.0% | +1.19% | -0.06% |
| n/a | 1 | 0.0% | +1.13% | +1.13% |
| Aerospace & Defense | 28 | 78.6% | +1.07% | +1.11% |
| Computer Peripherals | 7 | 57.1% | +1.00% | +0.82% |
| Oilfield Services/Equipment | 2 | 0.0% | +0.95% | +0.95% |
| Oil & Gas Pipelines | 15 | 86.7% | +0.94% | +0.85% |
| Telecommunications Equipment | 9 | 88.9% | +0.88% | +1.05% |
| Containers/Packaging | 6 | 50.0% | +0.85% | -0.56% |
| Medical Distributors | 3 | 66.7% | +0.82% | +0.51% |
| Other Metals/Minerals | 7 | 57.1% | +0.81% | +0.51% |
| Financial Publishing/Services | 6 | 66.7% | +0.69% | +0.60% |
| Pharmaceuticals: Generic | 1 | 0.0% | +0.64% | +0.64% |
| Electrical Products | 9 | 44.4% | +0.63% | +0.25% |
| Real Estate Development | 3 | 100.0% | +0.61% | +0.37% |
| Oil & Gas Production | 5 | 40.0% | +0.61% | +0.54% |
| Internet Software/Services | 18 | 66.7% | +0.57% | +0.76% |
| Steel | 9 | 66.7% | +0.57% | -0.10% |
| Electronic Components | 4 | 0.0% | +0.56% | +0.54% |
| Advertising/Marketing Services | 1 | 100.0% | +0.51% | +0.51% |
| Alternative Power Generation | 3 | 66.7% | +0.48% | -0.02% |
| Broadcasting | 3 | 66.7% | +0.48% | +1.76% |
| Specialty Insurance | 1 | 0.0% | +0.42% | +0.42% |
| Publishing: Books/Magazines | 1 | 100.0% | +0.41% | +0.41% |
| Services to the Health Industry | 1 | 100.0% | +0.36% | +0.36% |
| Finance/Rental/Leasing | 15 | 53.3% | +0.30% | +0.43% |
| Insurance Brokers/Services | 6 | 83.3% | +0.24% | +0.16% |
| Industrial Conglomerates | 1 | 100.0% | +0.21% | +0.21% |
| Apparel/Footwear | 5 | 0.0% | +0.19% | +0.42% |
| Contract Drilling | 3 | 33.3% | +0.19% | +1.01% |
| Movies/Entertainment | 5 | 100.0% | +0.18% | +0.10% |
| Integrated Oil | 22 | 40.9% | +0.17% | +0.36% |
| Auto Parts: OEM | 6 | 83.3% | +0.14% | +0.03% |
| Miscellaneous Commercial Services | 16 | 56.2% | +0.09% | -0.18% |
| Major Telecommunications | 2 | 50.0% | +0.04% | +0.04% |
| Industrial Machinery | 26 | 50.0% | +0.02% | -0.38% |
| Gas Distributors | 7 | 57.1% | +0.01% | -0.33% |
| Property/Casualty Insurance | 15 | 20.0% | -0.04% | +0.03% |
| Metal Fabrication | 2 | 50.0% | -0.09% | -0.09% |
| Trucking | 4 | 50.0% | -0.09% | -0.14% |
| Electronic Production Equipment | 4 | 25.0% | -0.14% | +0.23% |
| Household/Personal Care | 7 | 85.7% | -0.14% | -0.25% |
| Electronic Equipment/Instruments | 6 | 33.3% | -0.16% | -0.52% |
| Investment Managers | 33 | 30.3% | -0.17% | +0.34% |
| Pharmaceuticals: Major | 34 | 91.2% | -0.28% | -0.39% |
| Wireless Telecommunications | 14 | 42.9% | -0.29% | -0.33% |
| Multi-Line Insurance | 24 | 20.8% | -0.30% | -0.29% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | -0.30% | +0.20% |
| Restaurants | 10 | 100.0% | -0.35% | -0.21% |
| Discount Stores | 3 | 66.7% | -0.36% | -0.18% |
| Electronics Distributors | 1 | 0.0% | -0.38% | -0.38% |
| Real Estate Investment Trusts | 66 | 65.2% | -0.39% | -0.33% |
| Life/Health Insurance | 9 | 0.0% | -0.42% | -0.32% |
| Medical/Nursing Services | 8 | 50.0% | -0.43% | -0.15% |
| Tobacco | 3 | 66.7% | -0.45% | -0.34% |
| Specialty Stores | 15 | 33.3% | -0.46% | -0.06% |
| Chemicals: Major Diversified | 2 | 100.0% | -0.46% | -0.46% |
| Regional Banks | 29 | 20.7% | -0.47% | -0.40% |
| Apparel/Footwear Retail | 4 | 0.0% | -0.50% | -0.68% |
| Environmental Services | 5 | 20.0% | -0.52% | -0.42% |
| Food Distributors | 2 | 100.0% | -0.55% | -0.55% |
| Drugstore Chains | 1 | 0.0% | -0.55% | -0.55% |
| Medical Specialties | 30 | 63.3% | -0.55% | -0.47% |
| Precious Metals | 14 | 85.7% | -0.61% | -1.07% |
| Wholesale Distributors | 9 | 55.6% | -0.63% | -0.28% |
| Beverages: Non-Alcoholic | 6 | 50.0% | -0.65% | -0.20% |
| Major Banks | 85 | 17.6% | -0.65% | -0.66% |
| Semiconductors | 34 | 8.8% | -0.72% | -0.43% |
| Trucks/Construction/Farm Machinery | 6 | 50.0% | -0.75% | -0.86% |
| Food: Specialty/Candy | 7 | 71.4% | -0.78% | -0.40% |
| Construction Materials | 6 | 33.3% | -0.78% | -0.86% |
| Engineering & Construction | 8 | 50.0% | -0.82% | -0.17% |
| Biotechnology | 16 | 81.2% | -0.82% | -0.61% |
| Air Freight/Couriers | 9 | 55.6% | -0.83% | -0.49% |
| Airlines | 5 | 20.0% | -0.84% | -0.92% |
| Commercial Printing/Forms | 1 | 100.0% | -0.86% | -0.86% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.88% | -0.88% |
| Electric Utilities | 42 | 47.6% | -0.88% | -0.98% |
| Beverages: Alcoholic | 6 | 50.0% | -0.88% | -0.55% |
| Managed Health Care | 6 | 16.7% | -0.92% | -1.14% |
| Home Furnishings | 1 | 100.0% | -0.95% | -0.95% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | -0.98% | -0.98% |
| Electronics/Appliance Stores | 2 | 0.0% | -1.02% | -1.02% |
| Chemicals: Specialty | 6 | 16.7% | -1.13% | -1.01% |
| Financial Conglomerates | 6 | 0.0% | -1.14% | -1.21% |
| Food Retail | 1 | 100.0% | -1.15% | -1.15% |
| Home Improvement Chains | 2 | 0.0% | -1.18% | -1.18% |
| Other Consumer Services | 5 | 40.0% | -1.34% | -1.45% |
| Building Products | 4 | 50.0% | -1.35% | -1.39% |
| Food: Major Diversified | 2 | 50.0% | -1.38% | -1.38% |
| Industrial Specialties | 3 | 33.3% | -1.47% | -1.54% |
| Tools & Hardware | 3 | 0.0% | -1.50% | -1.24% |
| Chemicals: Agricultural | 2 | 0.0% | -1.53% | -1.53% |
| Water Utilities | 3 | 66.7% | -1.57% | -1.19% |
| Oil Refining/Marketing | 5 | 0.0% | -1.63% | -1.35% |
| Pulp & Paper | 3 | 0.0% | -1.68% | -0.66% |
| Other Transportation | 3 | 0.0% | -1.81% | -2.32% |
| Railroads | 5 | 20.0% | -1.84% | -1.74% |
| Motor Vehicles | 9 | 22.2% | -1.99% | -1.61% |
| Hospital/Nursing Management | 3 | 0.0% | -2.25% | -1.95% |
| Homebuilding | 6 | 0.0% | -3.32% | -2.85% |
| Electronics/Appliances | 1 | 100.0% | -3.51% | -3.51% |
| Pharmaceuticals: Other | 1 | 100.0% | -4.64% | -4.64% |

## Flags

- **`LAES` - the print and the screen row are different sessions.** Its 5-session move was **+113.79%** on 2026-12-07 while the 2026-12-08 close was **-21.24% to 2.93** on 56.8M shares; ATR% **14.70** is the 99.9th percentile of the large-cap set. The two numbers are never blended.
- **`CHTR` - +11.48% to 178.39**, the largest single-name move in the book, with RSI **77.1** and 24.1% above its own 20-DMA. The close is real and the extension is real; both are published.
- **`SENS` - +27.16% to 12.08 on 2.41M shares**, a **$662M** market cap: outside the $10B+ breadth universe, so it appears in the sweep but in **none** of the percentages in this file.
- **`SEZL` - -6.25% to 149.31** and **`WGS` - -3.51% to 62.70**: both are Focus rows carried from the **2026-12-07** screen session, so their screen metrics describe the previous session.
- **`MOD` - +8.20% to 204.57 with trailing P/E 77.4**; **`NUAI` - negative free cash flow (-5.0%)**; **`WGS` - negative free cash flow (-5.2%)** and no trailing P/E. Per-name valuation flags, published on the rows.

## Method, source health & caveats

**Run method.** The end-of-day breadth read is computed from the **cron day's settled close**: the TradingView america scanner, read post-close, with `close` = the official 16:00 ET print, filtered to `exchange in_range [NYSE,NASDAQ,AMEX]`, `type in_range [stock, dr]`, `market_cap_basic > $10B` - **1,081 names, `totalCount` 1,081 = rows fetched**, no truncation. The sweep in `daily-sweep.md` runs on a **dual book**: the 4 TRIGGER branches (4% breakout, EP9M, 10% gap, volume breakout) on **2026-12-08's own settled bar** via the scanner (**3,736 names, `totalCount` 3,736 = rows fetched**), and the 8 multi-session CONTEXT branches on shibui's newest ingested session, **2026-12-07** (T+1). Every published row carries `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`).

**The volatility pair.** ONE VIX/VIX3M pair is used everywhere in this document: **VIX 21.83 / VIX3M 22.82**, quoted at **2026-12-08 16:15:01 ET**, ratio **0.9566**, `vix_stable: true`. The primary source is the Cboe delayed-quote CDN; it answered **HTTP 403** from this egress (Cloudflare interstitial - first observed 2026-11-19, reproduced 2026-11-25), so the pair was served by the **Yahoo chart API** fallback with **both symbols read from the same session bar**. The published `source` names the source that actually served the numbers.

**Coverage.** All 12 shibui branches returned `rows_kept == rows_passing` (981 screened rows -> 902 distinct candidates); no branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200), so no book is silently truncated.

**Populations differ - do not read them as one series.** The breadth universe is **1,081 names** (TradingView, $10B+ by `market_cap_basic`); the shibui T+1 cross-check is **893 names** (large-cap proxy, `valuation.market_cap`) and reads **54.42% above the 20-DMA on 2026-12-07**; the fresh book's universe is **3,736 names** ($300M+). Three populations, two sessions, one document - each number carries its own date and population.

**Caveats.** (1) The screen metrics in `daily-sweep.md` are **T+1 (2026-12-07)** while the breadth read and the same-day prints are **2026-12-08** - they are never blended. (2) The T+1 cross-check's index-ETF reading (20% above the 20-DMA on 2026-12-07) and the TradingView reading (40% on 2026-12-08) describe **different sessions**. (3) The volatility pair was pulled **once** (`pulls: 1`) - `stable: true` here means the two symbols agreed on one bar, not that the print was confirmed by a second pull. (4) The book is a state detector: the median name had already moved **-2.69%** on its own screen session, and Tier-A is **0 fresh / 6 extended**. (5) 21 names in the setup cohort print `+1000000000.0% already moved` - that is the pipeline's **sentinel for a branch row with no screen-session change recorded**, not a real move; read those rows' moves as absent. (6) The platform **stalled this fire before its first tool call**: `stall_min: 0` - this artifact is a live read, not a reconstruction.
