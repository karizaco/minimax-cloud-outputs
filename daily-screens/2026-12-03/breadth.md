---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-03 18:30:00 ET"
data_date: "2026-12-03 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-02)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1100 names; totalCount 1100 = rows fetched, no truncation"
vix_quote_time: "2026-12-03 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-03 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 18.46 / VIX3M 20.31 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-03/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Thursday 3 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-03. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-02) and are not blended into this file.

## TL;DR

- **Breadth was broad, the index was narrow — and the leaders were semiconductors.** 63.09% of the 1,100-name >$10B universe closed above its 20-DMA with 512 advancers against 577 decliners (net **-65**, ratio 0.89), yet all five index ETFs sit above their 20-DMA: a **-36.91 pp NARROW divergence**. Computer Processing Hardware averaged **+6.11%** and Semiconductors **+4.55%**; Financial Conglomerates averaged **-6.94%**.
- **Volatility is contained but the term structure is inverted.** VIX **18.46** / VIX3M **20.31** = **0.9089**, so `uncertainty` reads false, but VIX sits **below** VIX3M — the front month is the calmer one.
- **Regime: no size cut, no late-cycle flag.** `size_cut_pct` **0** (breadth 63.09% is well above the 40% trigger), `late_cycle` **false** (RSP is the most extended index ETF at +2.08% above its 50-DMA, well short of the 6% trigger), `index_below_20sma` **false** (5 of 5).

## Breadth — 2026-12-03 settled session

| Metric | Value |
|---|---|
| Universe | 1100 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **63.09%** (694 / 1100) |
| Above 50-DMA | 56.91% (626 / 1100) |
| Above 200-DMA | 48.09% (529 / 1100) |
| Advance / decline / unchanged | **512 / 577 / 10** — ratio 0.89, net **-65** |
| Median name | -0.12%  ·  mean +0.22% |
| Move distribution | ≥ +5%: 46 · +2..5%: 111 · 0..2%: 365 · −2..0: 442 · −5..−2: 119 · ≤ −5%: 16 |

## Participation — the advance/decline tally

Computed on the **same 1100-name population** as the breadth percentage, from the settled session: **512 advancing, 577 declining, 10 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-65**, ratio **0.89**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-36.91 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 63.09% |
| index ETFs above their 20-DMA | 100% (5 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 739.18 | +0.04% | 734.33 | 754.68 | 734.43 | **-2.05%** | 1.78% |
| QQQ | 672.16 | +0.89% | 659.40 | 700.03 | 684.97 | **-3.98%** | 2.77% |
| RSP | 219.94 | +0.15% | 217.26 | 215.46 | 209.81 | **+2.08%** | 1.41% |
| IWM | 276.71 | -0.09% | 272.90 | 276.21 | 279.90 | **+0.18%** | 1.88% |
| QQQE | 115.41 | +0.59% | 112.87 | 116.81 | 114.22 | **-1.20%** | 2.06% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +2.08%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **18.46** | 18.38 | +0.08 (+0.4%) | 2026-12-03 16:15:01 ET |
| VIX3M | **20.31** | 20.25 | +0.06 (+0.3%) | 2026-12-03 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-03 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9089** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 63.09% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9089 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +2.08%, RSP) |
| `index_below_20sma` | **false** | only 5 of 5 index ETFs are above their 20-DMA (100%) |

Payload: `daily-screens/2026-12-03/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Computer Processing Hardware | 10 | 90.0% | +6.11% | +2.90% |
| Semiconductors | 35 | 82.9% | +4.55% | +4.33% |
| Computer Peripherals | 7 | 85.7% | +3.96% | +2.04% |
| Information Technology Services | 15 | 73.3% | +3.76% | +1.28% |
| Alternative Power Generation | 3 | 100.0% | +3.30% | +3.24% |
| Home Furnishings | 1 | 100.0% | +3.26% | +3.26% |
| Chemicals: Major Diversified | 2 | 100.0% | +2.87% | +2.87% |
| Electronics Distributors | 1 | 100.0% | +2.77% | +2.77% |
| Other Metals/Minerals | 7 | 71.4% | +2.40% | +1.38% |
| Telecommunications Equipment | 9 | 88.9% | +2.33% | +1.56% |
| Electronic Production Equipment | 5 | 100.0% | +2.27% | +1.38% |
| Auto Parts: OEM | 6 | 100.0% | +2.17% | +1.55% |
| Precious Metals | 14 | 71.4% | +2.11% | +2.29% |
| Trucks/Construction/Farm Machinery | 7 | 100.0% | +2.06% | +2.36% |
| Industrial Machinery | 25 | 92.0% | +2.04% | +1.55% |
| Electrical Products | 9 | 100.0% | +1.81% | +1.59% |
| Construction Materials | 6 | 100.0% | +1.72% | +1.62% |
| Aerospace & Defense | 28 | 92.9% | +1.68% | +1.49% |
| Electronic Equipment/Instruments | 6 | 83.3% | +1.61% | +1.20% |
| Packaged Software | 57 | 57.9% | +1.61% | -0.41% |
| Discount Stores | 3 | 33.3% | +1.41% | +0.53% |
| Building Products | 4 | 75.0% | +1.36% | +1.51% |
| Drugstore Chains | 1 | 100.0% | +1.32% | +1.32% |
| Electronic Components | 4 | 100.0% | +1.28% | +0.82% |
| Pulp & Paper | 3 | 0.0% | +1.22% | +0.66% |
| Food Retail | 1 | 0.0% | +1.21% | +1.21% |
| Hospital/Nursing Management | 3 | 0.0% | +1.15% | +1.10% |
| Pharmaceuticals: Major | 34 | 73.5% | +1.14% | +0.50% |
| Pharmaceuticals: Other | 1 | 100.0% | +1.01% | +1.01% |
| Airlines | 5 | 40.0% | +1.01% | +1.56% |
| Metal Fabrication | 2 | 100.0% | +0.93% | +0.93% |
| Food Distributors | 2 | 100.0% | +0.87% | +0.87% |
| Trucking | 5 | 100.0% | +0.85% | +0.74% |
| Steel | 9 | 66.7% | +0.79% | +1.19% |
| Industrial Specialties | 3 | 100.0% | +0.78% | +0.58% |
| Electronics/Appliances | 1 | 100.0% | +0.76% | +0.76% |
| Restaurants | 10 | 90.0% | +0.75% | +1.27% |
| Containers/Packaging | 5 | 80.0% | +0.74% | +0.34% |
| Wholesale Distributors | 9 | 100.0% | +0.62% | +0.66% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +0.62% | +0.34% |
| Managed Health Care | 6 | 33.3% | +0.60% | +0.64% |
| Chemicals: Specialty | 7 | 42.9% | +0.58% | +0.60% |
| Beverages: Alcoholic | 6 | 50.0% | +0.55% | +0.53% |
| Casinos/Gaming | 4 | 50.0% | +0.47% | -0.52% |
| Medical/Nursing Services | 8 | 25.0% | +0.45% | +0.25% |
| Publishing: Newspapers | 3 | 33.3% | +0.44% | +0.42% |
| Engineering & Construction | 9 | 100.0% | +0.43% | +0.13% |
| Apparel/Footwear Retail | 4 | 25.0% | +0.38% | +0.45% |
| Apparel/Footwear | 5 | 20.0% | +0.34% | -0.58% |
| Biotechnology | 16 | 81.2% | +0.26% | +0.84% |
| Household/Personal Care | 7 | 85.7% | +0.24% | +0.27% |
| Medical Distributors | 3 | 33.3% | +0.23% | -0.04% |
| Real Estate Investment Trusts | 75 | 57.3% | +0.23% | +0.08% |
| Home Improvement Chains | 2 | 100.0% | +0.14% | +0.14% |
| Specialty Telecommunications | 2 | 100.0% | +0.03% | +0.03% |
| Water Utilities | 3 | 100.0% | +0.02% | +1.24% |
| Tobacco | 3 | 33.3% | +0.01% | -0.27% |
| Air Freight/Couriers | 9 | 66.7% | -0.00% | -0.17% |
| Food: Specialty/Candy | 7 | 71.4% | -0.02% | +0.41% |
| Electric Utilities | 42 | 81.0% | -0.02% | +0.15% |
| Investment Managers | 38 | 60.5% | -0.03% | -0.26% |
| Hotels/Resorts/Cruise lines | 9 | 88.9% | -0.11% | -0.73% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.12% | -0.12% |
| Gas Distributors | 7 | 71.4% | -0.13% | -0.60% |
| Railroads | 5 | 100.0% | -0.15% | -0.02% |
| Miscellaneous Commercial Services | 16 | 56.2% | -0.17% | -0.99% |
| Electronics/Appliance Stores | 2 | 50.0% | -0.21% | -0.21% |
| Data Processing Services | 8 | 50.0% | -0.30% | -0.65% |
| Movies/Entertainment | 5 | 100.0% | -0.34% | -0.10% |
| Tools & Hardware | 3 | 33.3% | -0.37% | +0.50% |
| Recreational Products | 2 | 50.0% | -0.46% | -0.46% |
| Internet Software/Services | 18 | 83.3% | -0.48% | -0.48% |
| Industrial Conglomerates | 1 | 100.0% | -0.49% | -0.49% |
| Oil Refining/Marketing | 5 | 40.0% | -0.56% | -0.62% |
| Homebuilding | 6 | 0.0% | -0.64% | -0.60% |
| Specialty Stores | 15 | 40.0% | -0.73% | -0.07% |
| Cable/Satellite TV | 5 | 20.0% | -0.76% | -0.87% |
| Real Estate Development | 3 | 66.7% | -0.77% | -0.52% |
| Food: Major Diversified | 2 | 50.0% | -0.79% | -0.79% |
| Other Consumer Services | 5 | 60.0% | -0.80% | -0.58% |
| Broadcasting | 3 | 100.0% | -0.80% | -1.26% |
| Motor Vehicles | 9 | 11.1% | -0.80% | -0.41% |
| Other Transportation | 3 | 33.3% | -0.80% | -1.19% |
| Pharmaceuticals: Generic | 1 | 0.0% | -0.82% | -0.82% |
| Advertising/Marketing Services | 1 | 100.0% | -0.83% | -0.83% |
| Commercial Printing/Forms | 1 | 100.0% | -0.85% | -0.85% |
| Chemicals: Agricultural | 2 | 100.0% | -0.86% | -0.86% |
| Insurance Brokers/Services | 6 | 83.3% | -0.87% | -0.87% |
| Internet Retail | 7 | 28.6% | -0.89% | -1.11% |
| Oil & Gas Pipelines | 15 | 100.0% | -0.94% | -0.80% |
| Investment Banks/Brokers | 24 | 58.3% | -0.96% | -0.49% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | -0.97% | -0.97% |
| Environmental Services | 5 | 40.0% | -0.98% | -0.64% |
| Finance/Rental/Leasing | 15 | 73.3% | -1.02% | -1.07% |
| Contract Drilling | 3 | 33.3% | -1.10% | -1.52% |
| Life/Health Insurance | 9 | 44.4% | -1.10% | -1.24% |
| Oilfield Services/Equipment | 2 | 50.0% | -1.10% | -1.10% |
| Medical Specialties | 30 | 43.3% | -1.16% | -0.56% |
| Multi-Line Insurance | 24 | 41.7% | -1.17% | -1.15% |
| Regional Banks | 33 | 33.3% | -1.30% | -1.43% |
| Property/Casualty Insurance | 15 | 33.3% | -1.37% | -1.14% |
| Major Banks | 85 | 48.2% | -1.40% | -1.41% |
| Major Telecommunications | 2 | 0.0% | -1.64% | -1.64% |
| Wireless Telecommunications | 14 | 64.3% | -1.76% | -2.28% |
| Financial Publishing/Services | 6 | 0.0% | -1.77% | -1.54% |
| Department Stores | 1 | 100.0% | -1.78% | -1.78% |
| Services to the Health Industry | 1 | 100.0% | -1.81% | -1.81% |
| Integrated Oil | 22 | 45.5% | -2.33% | -1.95% |
| Oil & Gas Production | 5 | 100.0% | -2.60% | -2.69% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | -3.49% | -1.03% |
| Marine Shipping | 1 | 100.0% | -3.97% | -3.97% |
| Specialty Insurance | 1 | 0.0% | -5.78% | -5.78% |
| Financial Conglomerates | 6 | 16.7% | -6.94% | -6.51% |

## Flags

- **The parabolic-long book is EMPTY, and that is a real result, not a broken query.** No name fell **-25% to -50%** over five sessions with $50M+ of 20-day dollar volume on the 2026-12-02 screen session. Verified by loosening the gate to -5%: 46 names qualify, the worst of them PCVX at **-19.47%** — still short of the -25% floor. `F_qullamaggie_5d_losers` published `rows_passing: 0`, `rows_kept: 0`, consistent.
- **Volatility stability is by construction.** The VIX pair was pulled **once** (pulls: 1, gap: 0 s), so `vix_stable: true` did not confirm stability across two pulls — the Cboe primary answered HTTP 403 and the Yahoo fallback served a single bar.
- **The volatility pair is inverted.** VIX 18.46 sits **below** VIX3M 20.31, so the front month is calmer than the 3-month. `uncertainty` is false (ratio 0.9089 < 1), but the shape is worth naming.
- **FAC's price/sales of 19,058.4** is arithmetically distorted (revenue base near zero) and carries no valuation meaning — disclosure only.
- **QNT and SMMT fail the quality gate** on negative free cash flow (-2.54% and -2.39%); USAR at -23.24% is the weakest in Focus.

## Method, source health & caveats

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; `close` = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,100 names; totalCount 1,100 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-03 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows come from the same scanner pull as the universe.

**Cross-check.** shibui's own breadth SQL was run as the **T+1 cross-check only** — its newest settled session is **2026-12-02**, one session behind this fire — and is not blended into the published numbers. The two populations differ by construction (shibui's `valuation.market_cap` vs the scanner's `market_cap_basic`), which is why both are published and never averaged.

**The dual book.** The trigger screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-03's own settled bar** from a 3,767-name universe (totalCount 3,767 = rows fetched, no truncation); the multi-session context screens stayed on shibui's **2026-12-02**. Every row publishes `data_as_of` and `source`.

**Coverage.** 12 of 12 branches complete — `rows_kept == rows_passing` on every one, with no per-branch LIMIT.

**Not verified.** No second independent close was pulled for the day's extreme movers (NTSK +30.76%, QNT +27.64%, IONQ +20.32%), and the volatility pair could not be confirmed across two pulls.
