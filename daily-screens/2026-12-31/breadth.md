---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "18:30 ET (2026-12-31)"
data_date: "2026-12-31 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-30)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1085 names; totalCount 1085 = rows fetched, no truncation"
vix_quote_time: "2026-12-31 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-31 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 17.69 / VIX3M 19.8 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-31/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
status: degraded
degraded_sources: 1
run_status: on_time
---

# Breadth & Regime — End-of-Day — Thursday 31 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback**

Settled close of 2026-12-31. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-30) and are not blended into this file.

## TL;DR

**39.91%** of 1,085 large caps closed above their 20-DMA (down **7.93 pp** from 47.84%) with **234 advancing against 844 declining** (ratio 0.28, net **−610**) — a broad down tape into the final session of 2026.

The **size cut is ON** (index below its 20-DMA, breadth under the 40% trigger), the divergence band **flipped to MATCHED at −0.09 pp** (from NARROW at −32.16 pp), and the volatility pair is **VIX 17.69 / VIX3M 19.80** (ratio 0.8934 → `uncertainty: false`). SPY −0.85%, QQQ −1.06%, IWM −0.96%, RSP −0.96%.

## Breadth — 2026-12-31 settled session

| Metric | Value |
|---|---|
| Universe | 1085 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **39.91%** (433 / 1085) |
| Above 50-DMA | 35.67% (387 / 1085) |
| Above 200-DMA | 41.11% (446 / 1085) |
| Advance / decline / unchanged | **234 / 844 / 7** — ratio 0.28, net **-610** |
| Median name | -0.70%  ·  mean -0.69% |
| Move distribution | ≥ +5%: 1 · +2..5%: 17 · 0..2%: 223 · −2..0: 724 · −5..−2: 118 · ≤ −5%: 2 |

## Participation — the advance/decline tally

Computed on the **same 1085-name population** as the breadth percentage, from the settled session: **234 advancing, 844 declining, 7 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-610**, ratio **0.28**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-0.09 pp** |
| band | **MATCHED** |
| large-cap % above 20-DMA | 39.91% |
| index ETFs above their 20-DMA | 40% (2 of 5) |

A **MATCHED** divergence: the average large cap and the index ETFs are in the same posture - the index's own position is representative of the typical large cap, with a divergence of -0.09 pp (the band flips at +/-15 pp).

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 723.41 | -0.85% | 721.88 | 735.76 | 738.34 | **-1.68%** | 1.50% |
| QQQ | 662.52 | -1.06% | 659.04 | 669.08 | 690.01 | **-0.98%** | 2.17% |
| RSP | 213.32 | -0.96% | 214.95 | 216.58 | 211.18 | **-1.50%** | 1.25% |
| IWM | 259.94 | -0.96% | 266.31 | 271.62 | 280.70 | **-4.30%** | 1.60% |
| QQQE | 112.92 | -1.05% | 113.34 | 114.10 | 115.24 | **-1.03%** | 1.77% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -1.50%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **17.69** | 16.82 | +0.87 (+5.2%) | 2026-12-31 16:15:01 ET |
| VIX3M | **19.8** | 19.12 | +0.68 (+3.6%) | 2026-12-31 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-31 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8934** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **50** | size cut is ON - the index is below its 20-DMA and breadth 39.91% is UNDER the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8934 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -1.50%, RSP) |
| `index_below_20sma` | **true** | only 2 of 5 index ETFs are above their 20-DMA (40%) |

Payload: `daily-screens/2026-12-31/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Other Metals/Minerals | 7 | 71.4% | +2.61% | +1.78% |
| Agricultural Commodities/Milling | 2 | 100.0% | +2.54% | +2.54% |
| Marine Shipping | 1 | 100.0% | +1.55% | +1.55% |
| Precious Metals | 13 | 0.0% | +1.19% | +1.09% |
| Internet Retail | 8 | 75.0% | +0.61% | +0.62% |
| Oil & Gas Production | 5 | 60.0% | +0.54% | +0.74% |
| Department Stores | 1 | 0.0% | +0.53% | +0.53% |
| Integrated Oil | 22 | 86.4% | +0.48% | +0.54% |
| Oil Refining/Marketing | 5 | 100.0% | +0.39% | +0.23% |
| Air Freight/Couriers | 9 | 66.7% | +0.35% | +0.14% |
| Financial Conglomerates | 6 | 83.3% | +0.31% | +0.10% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | +0.23% | +0.31% |
| Recreational Products | 2 | 50.0% | +0.17% | +0.17% |
| Food: Major Diversified | 2 | 0.0% | +0.12% | +0.12% |
| Casinos/Gaming | 4 | 75.0% | +0.06% | -0.21% |
| Wireless Telecommunications | 14 | 85.7% | +0.05% | -0.03% |
| Motor Vehicles | 9 | 88.9% | +0.03% | -0.16% |
| Regional Banks | 28 | 32.1% | +0.02% | -0.18% |
| Food Retail | 1 | 0.0% | +0.01% | +0.01% |
| Services to the Health Industry | 1 | 100.0% | -0.02% | -0.02% |
| Life/Health Insurance | 9 | 22.2% | -0.03% | -0.28% |
| Drugstore Chains | 1 | 0.0% | -0.08% | -0.08% |
| Pharmaceuticals: Generic | 1 | 0.0% | -0.10% | -0.10% |
| Pharmaceuticals: Other | 1 | 0.0% | -0.12% | -0.12% |
| Food: Specialty/Candy | 7 | 28.6% | -0.12% | +0.22% |
| Property/Casualty Insurance | 15 | 53.3% | -0.14% | -0.39% |
| Apparel/Footwear | 3 | 33.3% | -0.18% | -0.09% |
| Steel | 9 | 77.8% | -0.21% | -0.55% |
| Chemicals: Specialty | 6 | 0.0% | -0.21% | -0.36% |
| Data Processing Services | 8 | 87.5% | -0.23% | -0.37% |
| Managed Health Care | 6 | 83.3% | -0.23% | -0.15% |
| Chemicals: Agricultural | 2 | 0.0% | -0.24% | -0.24% |
| Information Technology Services | 15 | 73.3% | -0.24% | -0.46% |
| Publishing: Books/Magazines | 1 | 100.0% | -0.24% | -0.24% |
| Oilfield Services/Equipment | 2 | 100.0% | -0.24% | -0.24% |
| Specialty Telecommunications | 2 | 50.0% | -0.27% | -0.27% |
| Investment Trusts/Mutual Funds | 2 | 100.0% | -0.30% | -0.30% |
| Contract Drilling | 3 | 66.7% | -0.31% | -0.89% |
| Multi-Line Insurance | 24 | 37.5% | -0.34% | -0.44% |
| Biotechnology | 16 | 31.2% | -0.36% | -0.35% |
| Major Banks | 85 | 15.3% | -0.39% | -0.45% |
| Pharmaceuticals: Major | 33 | 21.2% | -0.39% | -0.37% |
| Beverages: Alcoholic | 6 | 0.0% | -0.40% | -0.50% |
| Real Estate Development | 3 | 0.0% | -0.42% | -0.38% |
| Electronics/Appliance Stores | 2 | 0.0% | -0.43% | -0.43% |
| Environmental Services | 5 | 40.0% | -0.43% | -0.41% |
| Beverages: Non-Alcoholic | 6 | 16.7% | -0.45% | -0.33% |
| Insurance Brokers/Services | 6 | 50.0% | -0.49% | -0.59% |
| Hospital/Nursing Management | 3 | 100.0% | -0.49% | -0.67% |
| Household/Personal Care | 7 | 0.0% | -0.50% | -0.57% |
| Tobacco | 3 | 0.0% | -0.50% | -0.40% |
| Water Utilities | 3 | 0.0% | -0.55% | -0.52% |
| Medical Specialties | 30 | 50.0% | -0.57% | -0.58% |
| Apparel/Footwear Retail | 4 | 50.0% | -0.57% | -0.51% |
| Specialty Insurance | 1 | 0.0% | -0.59% | -0.59% |
| Major Telecommunications | 2 | 50.0% | -0.60% | -0.60% |
| Internet Software/Services | 18 | 50.0% | -0.61% | -0.44% |
| Commercial Printing/Forms | 1 | 100.0% | -0.62% | -0.62% |
| Investment Banks/Brokers | 24 | 33.3% | -0.63% | -0.77% |
| Real Estate Investment Trusts | 74 | 45.9% | -0.64% | -1.08% |
| Electric Utilities | 41 | 26.8% | -0.69% | -0.76% |
| Broadcasting | 3 | 100.0% | -0.75% | -0.85% |
| Financial Publishing/Services | 6 | 16.7% | -0.77% | -0.76% |
| Medical Distributors | 3 | 100.0% | -0.78% | -0.70% |
| Medical/Nursing Services | 8 | 50.0% | -0.81% | -0.63% |
| Building Products | 4 | 0.0% | -0.82% | -1.58% |
| Packaged Software | 60 | 65.0% | -0.84% | -0.73% |
| Other Transportation | 3 | 0.0% | -0.87% | -1.13% |
| Specialty Stores | 15 | 13.3% | -0.87% | -0.92% |
| Restaurants | 10 | 50.0% | -0.89% | -1.09% |
| Miscellaneous Commercial Services | 16 | 62.5% | -0.90% | -0.83% |
| Publishing: Newspapers | 3 | 33.3% | -0.97% | -0.99% |
| Homebuilding | 6 | 0.0% | -1.00% | -1.01% |
| Discount Stores | 2 | 50.0% | -1.04% | -1.04% |
| Railroads | 5 | 40.0% | -1.05% | -0.95% |
| Cable/Satellite TV | 5 | 80.0% | -1.06% | -0.86% |
| Chemicals: Major Diversified | 2 | 0.0% | -1.08% | -1.08% |
| Auto Parts: OEM | 5 | 0.0% | -1.10% | -0.96% |
| Finance/Rental/Leasing | 15 | 33.3% | -1.10% | -0.89% |
| Gas Distributors | 6 | 33.3% | -1.19% | -0.93% |
| Trucking | 4 | 0.0% | -1.20% | -1.32% |
| Other Consumer Services | 5 | 20.0% | -1.21% | -0.99% |
| Metal Fabrication | 2 | 50.0% | -1.24% | -1.24% |
| Wholesale Distributors | 9 | 22.2% | -1.24% | -1.56% |
| Food Distributors | 2 | 0.0% | -1.26% | -1.26% |
| Oil & Gas Pipelines | 16 | 87.5% | -1.29% | -1.46% |
| Trucks/Construction/Farm Machinery | 6 | 33.3% | -1.32% | -1.24% |
| Semiconductors | 35 | 25.7% | -1.35% | -1.33% |
| Investment Managers | 34 | 8.8% | -1.37% | -1.39% |
| Home Improvement Chains | 2 | 0.0% | -1.37% | -1.37% |
| Construction Materials | 6 | 16.7% | -1.41% | -1.35% |
| Industrial Specialties | 3 | 0.0% | -1.43% | -1.52% |
| Engineering & Construction | 9 | 44.4% | -1.44% | -1.49% |
| Industrial Conglomerates | 1 | 0.0% | -1.46% | -1.46% |
| Pulp & Paper | 3 | 0.0% | -1.47% | -1.02% |
| Electronic Production Equipment | 5 | 40.0% | -1.51% | -1.86% |
| Telecommunications Equipment | 8 | 75.0% | -1.51% | -1.36% |
| Electronic Equipment/Instruments | 5 | 20.0% | -1.52% | -1.54% |
| Alternative Power Generation | 3 | 66.7% | -1.57% | -1.36% |
| Computer Processing Hardware | 10 | 100.0% | -1.59% | -1.56% |
| Electronic Components | 4 | 50.0% | -1.65% | -1.98% |
| Tools & Hardware | 3 | 0.0% | -1.66% | -1.30% |
| Containers/Packaging | 5 | 0.0% | -1.67% | -1.52% |
| Electronics Distributors | 1 | 100.0% | -1.71% | -1.71% |
| Aerospace & Defense | 29 | 48.3% | -1.72% | -1.78% |
| Home Furnishings | 1 | 0.0% | -1.78% | -1.78% |
| Electronics/Appliances | 1 | 0.0% | -1.89% | -1.89% |
| Advertising/Marketing Services | 1 | 0.0% | -1.92% | -1.92% |
| Computer Peripherals | 7 | 85.7% | -1.92% | -2.07% |
| Industrial Machinery | 26 | 7.7% | -1.94% | -1.76% |
| Electrical Products | 9 | 22.2% | -2.14% | -2.01% |
| Hotels/Resorts/Cruise lines | 9 | 11.1% | -2.17% | -1.99% |
| Movies/Entertainment | 5 | 40.0% | -2.48% | -2.68% |
| Airlines | 5 | 0.0% | -3.39% | -3.27% |

## Flags

- **Size cut ON** — the index is below its 20-DMA (3 of 5 index ETFs) and breadth 39.91% is under the 40% trigger.
- **`uncertainty: false`** — VIX 17.69 / VIX3M 19.80 = 0.8934; the flag fires above 1.0.
- **`late_cycle: false`** — no index ETF is more than 6% above its 50-DMA (the extreme is RSP at −1.50%); this tape is weak, not extended.
- **VIX +5.17% to 17.69** — the pair came from the **Yahoo chart-API fallback** (the Cboe delayed-quote CDN returned HTTP 403); the quote is the settled-session bar at 2026-12-31 16:15:01 ET.
- **Participation, not leadership, is the story** — 844 of 1,085 names fell; the weakest leg is small caps (IWM −4.30% against its 50-DMA, and only 2 of 5 index ETFs hold their 20-DMA).

## Method, source health & caveats

- **Universe:** TradingView scanner — NYSE/NASDAQ/AMEX, type in {stock, dr}, `market_cap_basic > $10B` — **1,085 names**, and `totalCount` 1,085 equals the rows fetched, so the scan is not truncated.
- **Dates:** the breadth numbers are the **2026-12-31 settled close** (the 16:00 ET print, `market_state: post` from the bridge `market-recap` batch); the SCREEN metrics in `daily-sweep.md` are **shibui T+1 = 2026-12-30** and are never blended into this file.
- **Sources:** TradingView scanner (breadth, index ETFs, industry table) · bridge `market-recap get_quotes` (the official close for the book names) · shibui (the T+1 context screens) · **Yahoo chart API** for the VIX/VIX3M pair, both symbols read from the same session bar.
- **Degraded (1):** the **Cboe delayed-quote CDN returned HTTP 403** (Cloudflare) from this egress — the standing block first seen 2026-11-19 and listed `status: down` in `source-status.json` (2026-12-27) — so the volatility pair was served by the documented Yahoo fallback.
- **Not verified this run:** the Cboe print itself could not be cross-checked against the CDN, so the pair carries a fallback label in the front matter and in the volatility block.
