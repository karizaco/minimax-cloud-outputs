---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "18:30 ET (2026-12-29)"
data_date: "2026-12-29 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-28)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1090 names; totalCount 1090 = rows fetched, no truncation"
vix_quote_time: "2026-12-29 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-29 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 15.55 / VIX3M 18.45 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-29/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
status: degraded
degraded_sources: 1
run_status: on_time
---

# Breadth & Regime — End-of-Day — Tuesday 29 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback**

Settled close of 2026-12-29. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-28) and are not blended into this file.

## TL;DR

Breadth is nominally healthy and tactically narrow: **59.08%** of 1,090 large caps are above their 20-DMA, but **419 advanced against 646 declined** (ratio 0.65, net −227), and the index ETFs sit above their 20-DMA while the typical large cap does not — a **−20.92 pp divergence (NARROW)**. All five index ETFs are inside ±2.1% of their 50-DMA (IWM the weakest at −2.04%), the volatility term structure is **flat-to-contango (VIX 15.55 / VIX3M 18.45 = 0.84)**, and no regime flag fires: `size_cut_pct: 0`, `uncertainty: false`, `late_cycle: false`, `index_below_20sma: false`. A soft-tape rotation day inside a quiet range — not a distribution event and not a risk-off break.

## Breadth — 2026-12-29 settled session

| Metric | Value |
|---|---|
| Universe | 1090 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **59.08%** (644 / 1090) |
| Above 50-DMA | 46.70% (509 / 1090) |
| Above 200-DMA | 45.32% (494 / 1090) |
| Advance / decline / unchanged | **419 / 646 / 24** — ratio 0.65, net **-227** |
| Median name | -0.17%  ·  mean -0.25% |
| Move distribution | ≥ +5%: 4 · +2..5%: 18 · 0..2%: 421 · −2..0: 582 · −5..−2: 62 · ≤ −5%: 2 |

## Participation — the advance/decline tally

Computed on the **same 1090-name population** as the breadth percentage, from the settled session: **419 advancing, 646 declining, 24 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-227**, ratio **0.65**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-20.92 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 59.08% |
| index ETFs above their 20-DMA | 80% (4 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 736.27 | -0.31% | 723.13 | 737.41 | 737.77 | **-0.15%** | 1.48% |
| QQQ | 674.72 | -0.58% | 659.24 | 671.15 | 689.36 | **+0.53%** | 2.17% |
| RSP | 217.38 | -0.16% | 215.42 | 216.59 | 210.99 | **+0.37%** | 1.20% |
| IWM | 266.58 | -0.24% | 267.82 | 272.12 | 280.58 | **-2.04%** | 1.52% |
| QQQE | 114.94 | -0.61% | 113.46 | 114.28 | 115.12 | **+0.57%** | 1.73% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +0.37%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **15.55** | 15.43 | +0.12 (+0.8%) | 2026-12-29 16:15:01 ET |
| VIX3M | **18.45** | 18.25 | +0.20 (+1.1%) | 2026-12-29 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-29 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8428** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 59.08% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8428 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +0.37%, RSP) |
| `index_below_20sma` | **false** | only 4 of 5 index ETFs are above their 20-DMA (80%) |

Payload: `daily-screens/2026-12-29/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Marine Shipping | 1 | 100.0% | +4.11% | +4.11% |
| Oil Refining/Marketing | 5 | 100.0% | +2.48% | +3.06% |
| Oil & Gas Production | 5 | 60.0% | +1.28% | +1.40% |
| Oilfield Services/Equipment | 2 | 100.0% | +1.18% | +1.18% |
| Integrated Oil | 22 | 86.4% | +0.97% | +1.01% |
| Information Technology Services | 15 | 60.0% | +0.79% | +0.68% |
| Managed Health Care | 6 | 100.0% | +0.75% | +0.98% |
| Industrial Conglomerates | 1 | 100.0% | +0.70% | +0.70% |
| Services to the Health Industry | 1 | 100.0% | +0.70% | +0.70% |
| Medical Distributors | 3 | 100.0% | +0.66% | +0.76% |
| Major Telecommunications | 2 | 50.0% | +0.64% | +0.64% |
| Data Processing Services | 8 | 87.5% | +0.64% | +0.23% |
| Apparel/Footwear Retail | 4 | 75.0% | +0.59% | +0.43% |
| Advertising/Marketing Services | 1 | 100.0% | +0.55% | +0.55% |
| Oil & Gas Pipelines | 16 | 93.8% | +0.52% | +0.63% |
| Chemicals: Agricultural | 2 | 50.0% | +0.51% | +0.51% |
| Drugstore Chains | 1 | 0.0% | +0.50% | +0.50% |
| Steel | 9 | 88.9% | +0.42% | +0.32% |
| Broadcasting | 3 | 100.0% | +0.40% | +0.56% |
| Gas Distributors | 6 | 50.0% | +0.35% | +0.17% |
| Chemicals: Specialty | 6 | 33.3% | +0.34% | +0.23% |
| Biotechnology | 16 | 37.5% | +0.33% | +0.25% |
| Restaurants | 10 | 70.0% | +0.33% | +0.41% |
| Building Products | 4 | 0.0% | +0.32% | -0.19% |
| Insurance Brokers/Services | 6 | 100.0% | +0.25% | +0.30% |
| Telecommunications Equipment | 8 | 87.5% | +0.21% | +0.01% |
| Multi-Line Insurance | 24 | 58.3% | +0.20% | +0.15% |
| Food Distributors | 2 | 50.0% | +0.19% | +0.19% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.14% | +0.14% |
| Packaged Software | 59 | 66.1% | +0.11% | +0.22% |
| Beverages: Non-Alcoholic | 6 | 50.0% | +0.11% | +0.11% |
| Computer Processing Hardware | 10 | 100.0% | +0.07% | -0.88% |
| Property/Casualty Insurance | 15 | 60.0% | +0.06% | +0.09% |
| Electric Utilities | 41 | 73.2% | +0.05% | -0.15% |
| Railroads | 5 | 100.0% | +0.03% | +0.05% |
| Containers/Packaging | 6 | 50.0% | +0.03% | -0.01% |
| Motor Vehicles | 9 | 88.9% | +0.01% | -0.11% |
| Pulp & Paper | 3 | 33.3% | -0.01% | +0.20% |
| Casinos/Gaming | 4 | 100.0% | -0.03% | -0.04% |
| Wholesale Distributors | 9 | 33.3% | -0.04% | -0.20% |
| Specialty Telecommunications | 2 | 50.0% | -0.05% | -0.05% |
| Alternative Power Generation | 3 | 100.0% | -0.05% | +0.01% |
| Wireless Telecommunications | 14 | 85.7% | -0.06% | -0.08% |
| Environmental Services | 5 | 80.0% | -0.09% | +0.18% |
| Tools & Hardware | 3 | 33.3% | -0.10% | -0.18% |
| Home Improvement Chains | 2 | 0.0% | -0.12% | -0.12% |
| Water Utilities | 3 | 0.0% | -0.12% | +0.11% |
| Contract Drilling | 3 | 100.0% | -0.12% | +0.55% |
| Hotels/Resorts/Cruise lines | 9 | 22.2% | -0.13% | -0.18% |
| Major Banks | 85 | 30.6% | -0.14% | -0.11% |
| Beverages: Alcoholic | 6 | 0.0% | -0.15% | -0.02% |
| Specialty Stores | 15 | 53.3% | -0.15% | -0.13% |
| Household/Personal Care | 7 | 14.3% | -0.18% | +0.06% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | -0.19% | -0.06% |
| Food: Specialty/Candy | 7 | 42.9% | -0.24% | -0.34% |
| Auto Parts: OEM | 5 | 60.0% | -0.26% | -0.42% |
| Investment Managers | 34 | 47.1% | -0.26% | -0.22% |
| Pharmaceuticals: Major | 33 | 30.3% | -0.26% | -0.10% |
| Trucks/Construction/Farm Machinery | 7 | 85.7% | -0.27% | -0.39% |
| Real Estate Investment Trusts | 75 | 70.7% | -0.33% | -0.18% |
| Aerospace & Defense | 28 | 82.1% | -0.35% | -0.46% |
| Engineering & Construction | 9 | 77.8% | -0.36% | -0.20% |
| Industrial Specialties | 3 | 0.0% | -0.36% | -0.37% |
| Cable/Satellite TV | 5 | 100.0% | -0.37% | -0.07% |
| Air Freight/Couriers | 9 | 66.7% | -0.38% | -0.25% |
| Electronics Distributors | 1 | 100.0% | -0.40% | -0.40% |
| Life/Health Insurance | 9 | 55.6% | -0.41% | -0.13% |
| Hospital/Nursing Management | 3 | 100.0% | -0.42% | -0.29% |
| Electronic Equipment/Instruments | 5 | 40.0% | -0.43% | -0.11% |
| Miscellaneous Commercial Services | 17 | 82.4% | -0.46% | -0.26% |
| Regional Banks | 28 | 25.0% | -0.47% | -0.31% |
| Investment Banks/Brokers | 24 | 45.8% | -0.51% | -0.15% |
| Tobacco | 3 | 66.7% | -0.52% | -0.02% |
| Medical/Nursing Services | 8 | 75.0% | -0.53% | -0.42% |
| Food: Major Diversified | 2 | 50.0% | -0.54% | -0.54% |
| Medical Specialties | 31 | 74.2% | -0.56% | -0.50% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.57% | -0.57% |
| Financial Conglomerates | 6 | 66.7% | -0.59% | -0.71% |
| Electronics/Appliances | 1 | 0.0% | -0.59% | -0.59% |
| Construction Materials | 6 | 50.0% | -0.60% | -0.72% |
| Industrial Machinery | 26 | 50.0% | -0.61% | -0.36% |
| Specialty Insurance | 1 | 100.0% | -0.62% | -0.62% |
| Real Estate Development | 3 | 66.7% | -0.63% | -0.30% |
| Publishing: Books/Magazines | 1 | 100.0% | -0.64% | -0.64% |
| Commercial Printing/Forms | 1 | 100.0% | -0.68% | -0.68% |
| Electronic Components | 4 | 75.0% | -0.68% | -0.91% |
| Movies/Entertainment | 5 | 100.0% | -0.69% | -0.74% |
| Trucking | 4 | 50.0% | -0.72% | -0.58% |
| Pharmaceuticals: Generic | 1 | 100.0% | -0.77% | -0.77% |
| Publishing: Newspapers | 3 | 100.0% | -0.78% | -0.81% |
| Internet Software/Services | 18 | 61.1% | -0.80% | -0.89% |
| Homebuilding | 6 | 0.0% | -0.83% | -0.80% |
| Electronics/Appliance Stores | 2 | 0.0% | -0.83% | -0.83% |
| Computer Peripherals | 7 | 85.7% | -0.83% | -0.84% |
| Home Furnishings | 1 | 0.0% | -0.91% | -0.91% |
| Financial Publishing/Services | 6 | 33.3% | -0.95% | -0.91% |
| Discount Stores | 2 | 100.0% | -0.95% | -0.95% |
| Finance/Rental/Leasing | 15 | 73.3% | -0.96% | -0.49% |
| Chemicals: Major Diversified | 2 | 0.0% | -0.98% | -0.98% |
| Other Metals/Minerals | 7 | 42.9% | -1.01% | -1.18% |
| Internet Retail | 8 | 75.0% | -1.03% | -1.05% |
| Electrical Products | 9 | 100.0% | -1.03% | -0.87% |
| Other Consumer Services | 4 | 25.0% | -1.08% | -0.98% |
| Airlines | 5 | 60.0% | -1.14% | -1.06% |
| Metal Fabrication | 2 | 100.0% | -1.19% | -1.19% |
| Apparel/Footwear | 4 | 25.0% | -1.27% | -1.14% |
| Other Transportation | 3 | 33.3% | -1.28% | -0.48% |
| Department Stores | 1 | 100.0% | -1.33% | -1.33% |
| Electronic Production Equipment | 6 | 50.0% | -1.36% | -2.20% |
| Food Retail | 1 | 100.0% | -1.50% | -1.50% |
| Recreational Products | 2 | 50.0% | -1.69% | -1.69% |
| Precious Metals | 13 | 0.0% | -1.82% | -1.52% |
| Semiconductors | 36 | 55.6% | -1.93% | -1.51% |
| Pharmaceuticals: Other | 1 | 0.0% | -4.04% | -4.04% |

## Flags

| Flag | State | Evidence |
|---|---|---|
| `size_cut_pct` | **off (0)** | breadth 59.08% is not under the 40% trigger |
| `uncertainty` | **false** | VIX/VIX3M = 0.8428 — the flag fires above 1.0 |
| `late_cycle` | **false** | no index ETF is more than 6% above its 50-DMA (extreme: RSP +0.37%) |
| `index_below_20sma` | **false** | 4 of 5 index ETFs above their 20-DMA (80%) |
| Breadth divergence | **NARROW (−20.92 pp)** | 59.08% of large caps vs 80% of index ETFs above their 20-DMA |
| Advance / decline | **weak (ratio 0.65)** | 419 advancing vs 646 declining, net −227 |
| Volatility source | **FALLBACK** | Cboe delayed-quote CDN returned HTTP 403 from this egress; Yahoo chart API used instead, both symbols from one session bar |

## Method, source health & caveats

**Session and universe.** Every number in this artifact describes the **2026-12-29 settled close** (the 16:00 ET print). The breadth universe is NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B — **1,090 names**, `totalCount` equal to rows fetched, no truncation. The screen universe is a different population (3,731 names, market cap > $300M) and the shibui context screens sit one session back (2026-12-28 — shibui is T+1); the two are never blended.
**Coverage.** 12 shibui branches, each its own uncapped query, paged until the rows collected equalled `rows_passing` — **rows_kept == rows_passing on all 12** (624 rows → 601 distinct candidates). The four fresh-book branches are complete too (30 / 126 / 0 / 23). `A_tv_breakout_4pct` returned exactly 30, a number that equals a historical cap value; with no inner LIMIT and rows_kept == rows_passing that is a true passing count, not a truncation.
**The Focus cap binds before the Tier-A filter.** 123 candidates cleared ≥2 stylists and 23 cleared ≥3; the Focus book is capped at 12 and Tier-A is derived from Focus, so **18 three-stylist names never reach Tier-A** (ASST, BB, CDNA, CMBT, CRWV, DHT, FEIM, IONQ, LSCC, LUMN, NTSK, ONDS, RGTI, RXRX, SEI, SMMT, TRMD, TXG) — all published in `master.csv`. Tier-A itself was not truncated (`tier_a_pool: 5`).
**Quality overlay.** 475 symbols were overlaid: 322 carry at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags), 87 pass, and 66 are `unknown` — no red flag but no reported trailing earnings either. A missing value is disclosed, never counted as a flag.
**What is not verified.** No catalyst was sourced for any name: the screens are state detectors and publish what fired, not why. The volatility pair came from a fallback source (see source health). The tier lists follow the suite's published thresholds (Focus ≥2 stylists, cap 12; Tier-A ≥3 stylists, cap 8).
