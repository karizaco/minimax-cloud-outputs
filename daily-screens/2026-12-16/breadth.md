---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-16 18:30 ET (fire slot 18:30:01 ET)"
data_date: "2026-12-16 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-15)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1063 names; totalCount 1063 = rows fetched, no truncation"
vix_quote_time: "2026-12-16 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-16 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 23.77 / VIX3M 24.51 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-16/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Wednesday 16 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · end-of-day sweep and breadth · Cboe VIX CDN 403, Yahoo fallback used**

Settled close of 2026-12-16. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-15) and are not blended into this file.

## TL;DR

- **Breadth is weak and the index is weaker.** Only **24.55%** of the 1,063-name large-cap universe closed above its 20-DMA (27.85% above the 50-DMA, 36.03% above the 200-DMA), and **0 of 5** index ETFs are above theirs — SPY is 6.44% below its 50-DMA, QQQ 6.22%. The size cut is **ON**.
- **Participation was fine.** 593 advancing vs 465 declining (ratio 1.28, net +128), median name +0.18%, mean +0.67%. This is a rally *inside* a downtrend, carried by a handful of AI, semiconductor and single-catalyst names — not a broad advance.
- **Volatility eased but did not go quiet.** VIX 23.77 / VIX3M 24.51 = **0.9698**, so uncertainty stays **false** (the flag fires above 1.0) even with VIX near 24 and every index below its 20-DMA.
- **Divergence is BROAD (+24.55 pp):** the average large cap is materially healthier than the index — participation is broader than the headline, and the index's own posture is the weak leg.

## Breadth — 2026-12-16 settled session

| Metric | Value |
|---|---|
| Universe | 1063 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **24.55%** (261 / 1063) |
| Above 50-DMA | 27.85% (296 / 1063) |
| Above 200-DMA | 36.03% (383 / 1063) |
| Advance / decline / unchanged | **593 / 465 / 5** — ratio 1.28, net **+128** |
| Median name | +0.18%  ·  mean +0.67% |
| Move distribution | ≥ +5%: 63 · +2..5%: 123 · 0..2%: 412 · −2..0: 382 · −5..−2: 74 · ≤ −5%: 9 |

## Participation — the advance/decline tally

Computed on the **same 1063-name population** as the breadth percentage, from the settled session: **593 advancing, 465 declining, 5 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+128**, ratio **1.28**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+24.55 pp** |
| band | **BROAD** |
| large-cap % above 20-DMA | 24.55% |
| index ETFs above their 20-DMA | 0% (0 of 5) |

A **BROAD** divergence: the average large cap is materially healthier than the index - participation is broader than the headline index, and the index's own posture is the weak leg. It is NOT a megacap-led advance.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 696.15 | +1.10% | 718.06 | 744.09 | 735.48 | **-6.44%** | 1.86% |
| QQQ | 638.94 | +1.98% | 646.30 | 681.33 | 686.51 | **-6.22%** | 2.69% |
| RSP | 208.96 | +0.73% | 214.78 | 216.13 | 210.27 | **-3.32%** | 1.54% |
| IWM | 258.54 | +0.77% | 268.14 | 273.56 | 280.03 | **-5.49%** | 1.94% |
| QQQE | 110.41 | +1.67% | 111.52 | 115.08 | 114.59 | **-4.06%** | 2.06% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -3.32%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **23.77** | 25.4 | -1.63 (-6.4%) | 2026-12-16 16:15:01 ET |
| VIX3M | **24.51** | 25.83 | -1.32 (-5.1%) | 2026-12-16 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-16 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9698** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **50** | size cut is ON - the index is below its 20-DMA and breadth 24.55% is UNDER the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9698 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -3.32%, RSP) |
| `index_below_20sma` | **true** | only 0 of 5 index ETFs are above their 20-DMA (0%) |

Payload: `daily-screens/2026-12-16/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Computer Peripherals | 7 | 85.7% | +8.70% | +11.06% |
| Electronic Production Equipment | 4 | 75.0% | +8.42% | +8.43% |
| Electronic Components | 4 | 50.0% | +7.45% | +6.06% |
| Electronics Distributors | 1 | 100.0% | +7.08% | +7.08% |
| Semiconductors | 35 | 48.6% | +6.57% | +6.67% |
| Electrical Products | 9 | 44.4% | +4.46% | +2.91% |
| Electronic Equipment/Instruments | 5 | 40.0% | +4.25% | +4.09% |
| Computer Processing Hardware | 10 | 30.0% | +3.80% | +3.70% |
| Telecommunications Equipment | 8 | 50.0% | +3.03% | +1.12% |
| Financial Publishing/Services | 6 | 0.0% | +2.80% | +1.96% |
| Industrial Machinery | 25 | 28.0% | +2.36% | +0.87% |
| Oilfield Services/Equipment | 2 | 0.0% | +2.34% | +2.34% |
| Engineering & Construction | 8 | 50.0% | +2.31% | +2.40% |
| Discount Stores | 3 | 66.7% | +2.26% | +3.04% |
| Services to the Health Industry | 1 | 100.0% | +2.18% | +2.18% |
| Electronics/Appliance Stores | 2 | 0.0% | +1.82% | +1.82% |
| Medical Specialties | 30 | 46.7% | +1.81% | +1.32% |
| Apparel/Footwear Retail | 4 | 25.0% | +1.78% | +1.89% |
| Food Retail | 1 | 0.0% | +1.77% | +1.77% |
| Hospital/Nursing Management | 3 | 100.0% | +1.54% | +1.81% |
| Recreational Products | 2 | 50.0% | +1.54% | +1.54% |
| Chemicals: Major Diversified | 2 | 50.0% | +1.53% | +1.53% |
| Packaged Software | 58 | 44.8% | +1.50% | +0.82% |
| Oil Refining/Marketing | 5 | 0.0% | +1.45% | +1.92% |
| Miscellaneous Commercial Services | 16 | 43.8% | +1.31% | +0.72% |
| Managed Health Care | 6 | 33.3% | +1.08% | +0.67% |
| Data Processing Services | 8 | 25.0% | +1.05% | +0.95% |
| Contract Drilling | 2 | 0.0% | +1.01% | +1.01% |
| Publishing: Newspapers | 3 | 33.3% | +1.00% | +0.43% |
| Biotechnology | 16 | 43.8% | +1.00% | +0.49% |
| Finance/Rental/Leasing | 15 | 13.3% | +0.94% | +0.90% |
| Specialty Stores | 15 | 20.0% | +0.81% | +0.34% |
| Alternative Power Generation | 3 | 100.0% | +0.79% | +0.79% |
| Tools & Hardware | 3 | 0.0% | +0.69% | +0.46% |
| Steel | 8 | 12.5% | +0.66% | +0.30% |
| Beverages: Non-Alcoholic | 6 | 16.7% | +0.64% | +0.29% |
| Medical/Nursing Services | 7 | 57.1% | +0.58% | +0.14% |
| Pharmaceuticals: Major | 34 | 29.4% | +0.50% | -0.63% |
| Apparel/Footwear | 3 | 0.0% | +0.46% | +0.04% |
| Internet Software/Services | 18 | 33.3% | +0.43% | +0.91% |
| Commercial Printing/Forms | 1 | 100.0% | +0.39% | +0.39% |
| Investment Managers | 33 | 6.1% | +0.37% | +0.23% |
| Pharmaceuticals: Generic | 1 | 0.0% | +0.36% | +0.36% |
| Metal Fabrication | 2 | 50.0% | +0.34% | +0.34% |
| Life/Health Insurance | 9 | 0.0% | +0.33% | +0.37% |
| Major Banks | 85 | 11.8% | +0.32% | +0.26% |
| Other Metals/Minerals | 7 | 42.9% | +0.29% | +0.67% |
| Gas Distributors | 6 | 16.7% | +0.27% | +0.01% |
| Investment Trusts/Mutual Funds | 2 | 0.0% | +0.27% | +0.27% |
| Oil & Gas Pipelines | 15 | 0.0% | +0.25% | +0.26% |
| Industrial Conglomerates | 1 | 0.0% | +0.22% | +0.22% |
| Real Estate Development | 3 | 0.0% | +0.19% | +0.58% |
| Regional Banks | 28 | 7.1% | +0.19% | +0.03% |
| Hotels/Resorts/Cruise lines | 9 | 33.3% | +0.19% | -0.38% |
| Environmental Services | 5 | 0.0% | +0.15% | +0.36% |
| Pharmaceuticals: Other | 1 | 0.0% | +0.11% | +0.11% |
| Multi-Line Insurance | 24 | 8.3% | +0.09% | +0.12% |
| Insurance Brokers/Services | 6 | 0.0% | +0.08% | -0.17% |
| Real Estate Investment Trusts | 66 | 27.3% | +0.03% | -0.14% |
| Trucks/Construction/Farm Machinery | 5 | 0.0% | +0.02% | -0.45% |
| Integrated Oil | 22 | 4.5% | -0.01% | -0.13% |
| Air Freight/Couriers | 9 | 11.1% | -0.04% | +0.49% |
| Electric Utilities | 42 | 19.0% | -0.06% | -0.01% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | -0.09% | +0.12% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.13% | -0.13% |
| Property/Casualty Insurance | 15 | 0.0% | -0.16% | -0.19% |
| Wholesale Distributors | 9 | 11.1% | -0.21% | -0.15% |
| Wireless Telecommunications | 14 | 50.0% | -0.22% | -0.16% |
| Internet Retail | 8 | 50.0% | -0.23% | -0.10% |
| Publishing: Books/Magazines | 1 | 0.0% | -0.24% | -0.24% |
| Auto Parts: OEM | 4 | 0.0% | -0.24% | +0.22% |
| Investment Banks/Brokers | 24 | 4.2% | -0.27% | -0.21% |
| Electronics/Appliances | 1 | 100.0% | -0.28% | -0.28% |
| Other Consumer Services | 3 | 33.3% | -0.29% | -0.29% |
| Other Transportation | 3 | 0.0% | -0.31% | -1.03% |
| Containers/Packaging | 5 | 0.0% | -0.33% | -0.43% |
| Specialty Insurance | 1 | 0.0% | -0.36% | -0.36% |
| Chemicals: Specialty | 6 | 16.7% | -0.42% | -0.12% |
| Major Telecommunications | 2 | 50.0% | -0.45% | -0.45% |
| Household/Personal Care | 7 | 0.0% | -0.47% | -0.52% |
| Medical Distributors | 3 | 0.0% | -0.54% | -0.65% |
| Tobacco | 3 | 0.0% | -0.54% | -1.22% |
| Oil & Gas Production | 4 | 0.0% | -0.54% | -0.30% |
| Home Improvement Chains | 2 | 0.0% | -0.56% | -0.56% |
| Cable/Satellite TV | 5 | 60.0% | -0.58% | -0.65% |
| Food Distributors | 2 | 0.0% | -0.60% | -0.60% |
| Movies/Entertainment | 5 | 80.0% | -0.61% | -0.10% |
| Information Technology Services | 15 | 46.7% | -0.63% | -0.56% |
| Construction Materials | 6 | 33.3% | -0.65% | -0.65% |
| Water Utilities | 3 | 0.0% | -0.66% | -1.36% |
| Industrial Specialties | 3 | 0.0% | -0.70% | -0.79% |
| Broadcasting | 3 | 66.7% | -0.73% | -0.55% |
| Trucking | 4 | 0.0% | -0.77% | -0.69% |
| Aerospace & Defense | 28 | 39.3% | -0.78% | -0.14% |
| Precious Metals | 13 | 23.1% | -1.01% | -1.18% |
| Department Stores | 1 | 0.0% | -1.05% | -1.05% |
| Chemicals: Agricultural | 2 | 0.0% | -1.10% | -1.10% |
| Homebuilding | 6 | 0.0% | -1.27% | -1.27% |
| Railroads | 5 | 0.0% | -1.30% | -1.35% |
| Food: Major Diversified | 2 | 0.0% | -1.33% | -1.33% |
| Beverages: Alcoholic | 6 | 0.0% | -1.34% | -1.41% |
| Pulp & Paper | 3 | 0.0% | -1.36% | -1.43% |
| Specialty Telecommunications | 1 | 100.0% | -1.37% | -1.37% |
| Restaurants | 10 | 10.0% | -1.38% | -1.44% |
| Building Products | 4 | 0.0% | -1.42% | -1.49% |
| Drugstore Chains | 1 | 0.0% | -1.45% | -1.45% |
| Food: Specialty/Candy | 7 | 0.0% | -1.88% | -1.66% |
| Motor Vehicles | 9 | 0.0% | -2.05% | -1.62% |
| Airlines | 5 | 20.0% | -2.28% | -2.35% |
| Casinos/Gaming | 4 | 50.0% | -2.63% | -2.56% |
| Advertising/Marketing Services | 1 | 0.0% | -2.92% | -2.92% |
| Home Furnishings | 1 | 0.0% | -3.05% | -3.05% |
| Financial Conglomerates | 7 | 0.0% | -3.36% | -3.12% |

## Flags

- **Size cut ON** — index below its 20-DMA and breadth 24.55% is under the 40% trigger. Size position down, not up.
- **0 of 5 index ETFs above their 20-DMA.** SPY −6.44% vs its 50-DMA is the extreme; RSP −3.32% is the mildest. Every index is under water on the 20- and the 50-DMA.
- **A VIX near 24 is not a quiet tape.** The 0.9698 ratio keeps uncertainty false, but volatility is elevated while breadth sits at a quarter of the universe.
- **BROAD divergence (+24.55 pp)** — the average large cap beats the index ETFs; the index is the weak leg, not the average name.
- **VIX source is a fallback.** The Cboe delayed-quote CDN answered HTTP 403 from this egress; the pair came from the Yahoo chart API with both symbols read from the same session bar (1 pull, identical).

## Method, source health & caveats

- **Two sessions, never blended.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-16's own settled bar** from the TradingView scanner (457 names); the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) ran on shibui's newest ingested session, **2026-12-15** (T+1, 696 names). Every row publishes data_as_of and source (fresh / t1 / fresh+t1); a carried row is stale, not a signal.
- **Coverage is asserted, not assumed.** Each of the 12 branches was fetched as its own uncapped query and paged until rows collected = rows passing — **12/12 complete, no per-branch LIMIT**. 809 distinct candidates after dedup and merge with the fresh book.
- **One volatility pair, everywhere.** VIX 23.77 / VIX3M 24.51 from a single source (Yahoo chart API, after the Cboe CDN returned HTTP 403), both symbols from the same 16:15:01 ET session bar; the 0.9698 ratio drives uncertainty in every section of this document.
- **Breadth is the settled close, not T+1.** 1,063 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) from the TradingView scanner, close = the official 16:00 ET print, totalCount 1,063 = rows fetched. The intraday counterpart is cron #10's breadth-snapshot.md (14:00 ET) — different quote times and a different population, so the two are expected to differ.
- **The overlay is a label, not a filter.** 364 of 561 checked names fail at least one red flag, 124 pass, 73 unknown (no trailing earnings — disclosed, never counted as a flag). Nothing is dropped for tripping a rule; the extension label is published on every row and Tier-A splits 0 fresh / 4 extended.
