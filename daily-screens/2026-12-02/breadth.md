---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-02 18:30:00 ET"
data_date: "2026-12-02 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-01)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1102 names; totalCount 1102 = rows fetched, no truncation"
vix_quote_time: "2026-12-02 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-02 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 18.38 / VIX3M 20.25 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-02/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Wednesday 2 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-02. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-01) and are not blended into this file.

## TL;DR

- **Breadth was broad, the index was narrow.** 65.79% of the 1,102-name >$10B universe closed above its 20-DMA and 730 names advanced against 361 declining (net +369, ratio 2.02), yet all five index ETFs sit above their 20-DMA — a **-34.21 pp NARROW divergence**: the average large cap is healthier than the cap-weighted index, which QQQ carries while sitting 5.01% below its 50-DMA.
- **Volatility eased.** One settled pair: **VIX 18.38 / VIX3M 20.25**, ratio **0.9077** (the uncertainty flag fires above 1.0) — VIX down 4.6% from 19.26, and no index ETF is more than 6% above its 50-DMA (extreme RSP +2.01%), so late_cycle is false.
- **Health care led, semis lagged.** Biotechnology averaged +3.29% with 87.5% of names above their 20-DMA; Semiconductors averaged -2.94% and MongoDB printed -19.4%. The volatility pair came from the Yahoo chart API because the Cboe delayed-quote CDN answered HTTP 403 from this egress.

## Breadth — 2026-12-02 settled session

| Metric | Value |
|---|---|
| Universe | 1102 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **65.79%** (725 / 1102) |
| Above 50-DMA | 58.89% (649 / 1102) |
| Above 200-DMA | 48.55% (535 / 1102) |
| Advance / decline / unchanged | **730 / 361 / 11** — ratio 2.02, net **+369** |
| Median name | +0.53%  ·  mean +0.50% |
| Move distribution | ≥ +5%: 11 · +2..5%: 149 · 0..2%: 581 · −2..0: 286 · −5..−2: 69 · ≤ −5%: 6 |

## Participation — the advance/decline tally

Computed on the **same 1102-name population** as the breadth percentage, from the settled session: **730 advancing, 361 declining, 11 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+369**, ratio **2.02**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-34.21 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 65.79% |
| index ETFs above their 20-DMA | 100% (5 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 738.86 | -0.03% | 735.71 | 755.25 | 734.17 | **-2.17%** | 1.84% |
| QQQ | 666.26 | -0.56% | 660.39 | 701.41 | 684.64 | **-5.01%** | 2.87% |
| RSP | 219.62 | +0.47% | 217.43 | 215.29 | 209.73 | **+2.01%** | 1.45% |
| IWM | 276.97 | +0.53% | 273.27 | 276.31 | 279.84 | **+0.24%** | 1.93% |
| QQQE | 114.73 | -0.08% | 112.97 | 116.92 | 114.16 | **-1.88%** | 2.11% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +2.01%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **18.38** | 19.26 | -0.88 (-4.6%) | 2026-12-02 16:15:01 ET |
| VIX3M | **20.25** | 20.78 | -0.53 (-2.6%) | 2026-12-02 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-02 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9077** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 65.79% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9077 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +2.01%, RSP) |
| `index_below_20sma` | **false** | only 5 of 5 index ETFs are above their 20-DMA (100%) |

Payload: `daily-screens/2026-12-02/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Electronics/Appliances | 1 | 100.0% | +6.50% | +6.50% |
| Drugstore Chains | 1 | 100.0% | +3.95% | +3.95% |
| Pharmaceuticals: Other | 1 | 100.0% | +3.51% | +3.51% |
| Biotechnology | 16 | 87.5% | +3.29% | +2.34% |
| Tobacco | 3 | 66.7% | +2.32% | +2.25% |
| Alternative Power Generation | 3 | 100.0% | +2.31% | +1.16% |
| Pharmaceuticals: Major | 35 | 74.3% | +2.28% | +2.12% |
| Managed Health Care | 6 | 16.7% | +2.20% | +1.70% |
| Services to the Health Industry | 1 | 100.0% | +2.11% | +2.11% |
| Miscellaneous Commercial Services | 16 | 68.8% | +1.91% | +1.46% |
| Pharmaceuticals: Generic | 1 | 0.0% | +1.88% | +1.88% |
| Specialty Telecommunications | 2 | 100.0% | +1.84% | +1.84% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +1.82% | +2.13% |
| Financial Publishing/Services | 7 | 42.9% | +1.80% | +2.08% |
| Other Transportation | 3 | 33.3% | +1.79% | +1.74% |
| Computer Processing Hardware | 10 | 70.0% | +1.76% | -0.07% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | +1.74% | +1.84% |
| Insurance Brokers/Services | 6 | 100.0% | +1.73% | +1.46% |
| Other Consumer Services | 4 | 50.0% | +1.73% | +1.52% |
| Engineering & Construction | 8 | 100.0% | +1.70% | +1.63% |
| Food: Major Diversified | 2 | 50.0% | +1.68% | +1.68% |
| Chemicals: Agricultural | 2 | 100.0% | +1.67% | +1.67% |
| Information Technology Services | 15 | 73.3% | +1.65% | +1.15% |
| Advertising/Marketing Services | 1 | 100.0% | +1.59% | +1.59% |
| Oil & Gas Pipelines | 15 | 100.0% | +1.59% | +1.39% |
| Beverages: Alcoholic | 6 | 50.0% | +1.56% | +1.60% |
| Other Metals/Minerals | 7 | 57.1% | +1.47% | +1.28% |
| Household/Personal Care | 7 | 85.7% | +1.40% | +1.34% |
| Commercial Printing/Forms | 1 | 100.0% | +1.39% | +1.39% |
| Food Distributors | 2 | 100.0% | +1.30% | +1.30% |
| Medical Distributors | 3 | 33.3% | +1.23% | +1.32% |
| Medical/Nursing Services | 8 | 25.0% | +1.20% | +1.01% |
| Precious Metals | 14 | 42.9% | +1.18% | +1.19% |
| Air Freight/Couriers | 9 | 77.8% | +1.16% | +0.46% |
| Restaurants | 10 | 100.0% | +1.14% | +0.87% |
| Gas Distributors | 7 | 71.4% | +1.05% | +1.10% |
| Building Products | 4 | 75.0% | +1.02% | +0.94% |
| Medical Specialties | 32 | 53.1% | +1.01% | +1.05% |
| Electric Utilities | 42 | 81.0% | +0.99% | +1.07% |
| Aerospace & Defense | 28 | 92.9% | +0.99% | +0.93% |
| Publishing: Newspapers | 3 | 33.3% | +0.98% | +0.91% |
| Data Processing Services | 7 | 57.1% | +0.97% | +1.50% |
| Food Retail | 1 | 0.0% | +0.95% | +0.95% |
| Railroads | 5 | 100.0% | +0.93% | +1.04% |
| Recreational Products | 2 | 50.0% | +0.93% | +0.93% |
| Finance/Rental/Leasing | 16 | 81.2% | +0.90% | +1.02% |
| Multi-Line Insurance | 25 | 68.0% | +0.85% | +0.69% |
| Home Furnishings | 1 | 100.0% | +0.85% | +0.85% |
| Water Utilities | 3 | 100.0% | +0.72% | +1.29% |
| Cable/Satellite TV | 5 | 60.0% | +0.70% | +0.80% |
| Wireless Telecommunications | 14 | 71.4% | +0.68% | +1.38% |
| Movies/Entertainment | 5 | 100.0% | +0.66% | +0.75% |
| Property/Casualty Insurance | 15 | 46.7% | +0.64% | +0.66% |
| Integrated Oil | 22 | 77.3% | +0.61% | +0.86% |
| Oil & Gas Production | 5 | 100.0% | +0.61% | +0.49% |
| Industrial Conglomerates | 1 | 100.0% | +0.58% | +0.58% |
| Real Estate Investment Trusts | 75 | 52.0% | +0.56% | +0.62% |
| Investment Banks/Brokers | 24 | 66.7% | +0.51% | +0.37% |
| Regional Banks | 33 | 48.5% | +0.42% | +0.33% |
| Environmental Services | 5 | 40.0% | +0.39% | +0.38% |
| Oil Refining/Marketing | 5 | 40.0% | +0.38% | +0.78% |
| Specialty Insurance | 1 | 100.0% | +0.38% | +0.38% |
| Packaged Software | 57 | 57.9% | +0.38% | +0.75% |
| Metal Fabrication | 2 | 50.0% | +0.36% | +0.36% |
| Food: Specialty/Candy | 7 | 71.4% | +0.34% | +0.49% |
| Life/Health Insurance | 9 | 66.7% | +0.34% | +0.12% |
| Major Banks | 85 | 64.7% | +0.28% | +0.31% |
| Electronics/Appliance Stores | 2 | 50.0% | +0.27% | +0.27% |
| Industrial Specialties | 3 | 100.0% | +0.26% | +0.48% |
| Internet Software/Services | 20 | 85.0% | +0.24% | +0.69% |
| Broadcasting | 3 | 100.0% | +0.23% | -0.09% |
| Electrical Products | 9 | 88.9% | +0.22% | -0.16% |
| Industrial Machinery | 25 | 88.0% | +0.20% | +0.01% |
| Chemicals: Major Diversified | 2 | 100.0% | +0.17% | +0.17% |
| Auto Parts: OEM | 6 | 83.3% | +0.11% | -0.71% |
| Home Improvement Chains | 2 | 100.0% | +0.10% | +0.10% |
| Investment Managers | 38 | 65.8% | +0.09% | +0.08% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.07% | +0.07% |
| Trucking | 5 | 100.0% | +0.04% | +0.18% |
| Tools & Hardware | 3 | 33.3% | +0.01% | +0.29% |
| Hotels/Resorts/Cruise lines | 9 | 100.0% | +0.01% | -0.11% |
| Discount Stores | 3 | 33.3% | -0.02% | -0.83% |
| Real Estate Development | 3 | 66.7% | -0.05% | -0.32% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.10% | -0.10% |
| Chemicals: Specialty | 6 | 50.0% | -0.10% | +0.12% |
| Major Telecommunications | 2 | 0.0% | -0.10% | -0.10% |
| Wholesale Distributors | 9 | 55.6% | -0.17% | -0.25% |
| Internet Retail | 7 | 42.9% | -0.26% | -0.00% |
| Apparel/Footwear | 5 | 20.0% | -0.26% | +0.02% |
| Specialty Stores | 15 | 53.3% | -0.28% | -0.40% |
| Electronics Distributors | 1 | 100.0% | -0.28% | -0.28% |
| Financial Conglomerates | 6 | 33.3% | -0.36% | -0.20% |
| Containers/Packaging | 5 | 40.0% | -0.39% | -0.80% |
| Airlines | 5 | 40.0% | -0.41% | -0.18% |
| Homebuilding | 6 | 0.0% | -0.66% | -0.65% |
| Oilfield Services/Equipment | 2 | 100.0% | -0.71% | -0.71% |
| Steel | 9 | 55.6% | -0.93% | -0.99% |
| Telecommunications Equipment | 9 | 77.8% | -0.96% | -0.42% |
| Construction Materials | 6 | 83.3% | -0.96% | -0.96% |
| Trucks/Construction/Farm Machinery | 7 | 85.7% | -1.00% | -1.17% |
| Marine Shipping | 1 | 100.0% | -1.17% | -1.17% |
| Contract Drilling | 3 | 66.7% | -1.34% | -0.65% |
| Hospital/Nursing Management | 3 | 0.0% | -1.37% | -1.09% |
| Electronic Equipment/Instruments | 6 | 83.3% | -1.55% | -1.70% |
| Electronic Production Equipment | 5 | 100.0% | -1.56% | -1.98% |
| Electronic Components | 4 | 100.0% | -1.57% | -1.90% |
| Apparel/Footwear Retail | 4 | 25.0% | -1.72% | -1.68% |
| Pulp & Paper | 3 | 0.0% | -1.77% | -1.93% |
| Motor Vehicles | 9 | 22.2% | -1.91% | -1.44% |
| Department Stores | 1 | 100.0% | -2.05% | -2.05% |
| Computer Peripherals | 7 | 57.1% | -2.25% | -2.74% |
| Casinos/Gaming | 2 | 0.0% | -2.58% | -2.58% |
| Semiconductors | 35 | 57.1% | -2.94% | -2.89% |

## Flags

- **FAC** — the overlay's price/sales of **16,670.9** is arithmetically distorted (a revenue base near zero); the ratio carries no valuation meaning and is published as a disclosure only.
- **MDB -19.38%** — the largest single-session move in the 1,102-name universe, from a name that carries no other flag; flagged as a suspect print. It was not confirmed against a second independent close in this run.
- **Volatility stability is by construction** — the pair was pulled **once** (pulls: 1, gap: 0 s), so vix_stable: true did not confirm stability across two pulls.

## Method, source health & caveats

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; close = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,102 names; totalCount 1,102 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-02 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows are from the same scanner pull as the universe.

**Cross-check.** shibui's own breadth SQL was run as the T+1 cross-check only — its newest settled session is **2026-12-01**, one session behind this fire — and is not blended into the published numbers. Its index rows agree with the scanner's direction (QQQE -1.92%, QQQ -4.70%, IWM -0.36%).

**Not verified.** No second independent close was pulled for the day's extreme movers, and the volatility pair could not be confirmed across two pulls.
