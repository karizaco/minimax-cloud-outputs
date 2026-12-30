---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "18:30 ET (2026-12-30)"
data_date: "2026-12-30 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-29)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1087 names; totalCount 1087 = rows fetched, no truncation"
vix_quote_time: "2026-12-30 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-30 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 16.82 / VIX3M 19.12 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-30/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
status: degraded
degraded_sources: 1
run_status: on_time
---

# Breadth & Regime — End-of-Day — Wednesday 30 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback**

Settled close of 2026-12-30. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-29) and are not blended into this file.

## TL;DR

Breadth broke down today: **47.84%** of 1,087 large caps are above their 20-DMA (down **11.24 pp** from 59.08% yesterday), **227 advanced against 855 declined** (ratio 0.27, net −628), and the divergence widened to **−32.16 pp (NARROW)** — every one of the five index ETFs closed lower (SPY −0.90%, IWM −1.55% the weakest) yet 4 of 5 are still above their 20-DMA, so the index held its ground while the typical large cap lost it. Volatility rose but the term structure stayed in contango (**VIX 16.82 / VIX3M 19.12 = 0.88**, VIX +8.2% on the day), and no regime flag fires: `size_cut_pct: 0`, `uncertainty: false`, `late_cycle: false`, `index_below_20sma: false`. A broad, uniform down tape — not a distribution event by the suite's own thresholds, and not a risk-off break.

## Breadth — 2026-12-30 settled session

| Metric | Value |
|---|---|
| Universe | 1087 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **47.84%** (520 / 1087) |
| Above 50-DMA | 40.94% (445 / 1087) |
| Above 200-DMA | 43.33% (471 / 1087) |
| Advance / decline / unchanged | **227 / 855 / 5** — ratio 0.27, net **-628** |
| Median name | -0.77%  ·  mean -0.67% |
| Move distribution | ≥ +5%: 4 · +2..5%: 30 · 0..2%: 198 · −2..0: 751 · −5..−2: 102 · ≤ −5%: 2 |

## Participation — the advance/decline tally

Computed on the **same 1087-name population** as the breadth percentage, from the settled session: **227 advancing, 855 declining, 5 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-628**, ratio **0.27**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-32.16 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 47.84% |
| index ETFs above their 20-DMA | 80% (4 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 729.61 | -0.90% | 722.66 | 736.67 | 738.07 | **-0.96%** | 1.49% |
| QQQ | 669.63 | -0.75% | 659.22 | 670.18 | 689.71 | **-0.08%** | 2.16% |
| RSP | 215.38 | -0.92% | 215.26 | 216.63 | 211.09 | **-0.58%** | 1.22% |
| IWM | 262.45 | -1.55% | 267.16 | 271.94 | 280.65 | **-3.49%** | 1.58% |
| QQQE | 114.11 | -0.72% | 113.43 | 114.21 | 115.18 | **-0.08%** | 1.74% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -0.58%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **16.82** | 15.55 | +1.27 (+8.2%) | 2026-12-30 16:15:01 ET |
| VIX3M | **19.12** | 18.45 | +0.67 (+3.6%) | 2026-12-30 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-30 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8797** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 47.84% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8797 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -0.58%, RSP) |
| `index_below_20sma` | **false** | only 4 of 5 index ETFs are above their 20-DMA (80%) |

Payload: `daily-screens/2026-12-30/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Airlines | 5 | 100.0% | +1.43% | +1.60% |
| Information Technology Services | 15 | 60.0% | +1.35% | +0.38% |
| Electronics Distributors | 1 | 100.0% | +1.31% | +1.31% |
| Data Processing Services | 8 | 87.5% | +0.71% | -0.05% |
| Computer Peripherals | 7 | 85.7% | +0.69% | +0.55% |
| Advertising/Marketing Services | 1 | 100.0% | +0.53% | +0.53% |
| Packaged Software | 59 | 66.1% | +0.53% | +0.09% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | +0.37% | -0.84% |
| Major Telecommunications | 2 | 50.0% | +0.33% | +0.33% |
| Computer Processing Hardware | 10 | 100.0% | +0.28% | +0.18% |
| Telecommunications Equipment | 8 | 75.0% | +0.21% | +0.22% |
| Commercial Printing/Forms | 1 | 100.0% | +0.21% | +0.21% |
| Hotels/Resorts/Cruise lines | 9 | 22.2% | +0.13% | -0.13% |
| Services to the Health Industry | 1 | 100.0% | +0.12% | +0.12% |
| Motor Vehicles | 9 | 88.9% | +0.03% | +0.01% |
| Electronic Production Equipment | 5 | 40.0% | -0.02% | -1.42% |
| Medical Distributors | 3 | 100.0% | -0.04% | -0.14% |
| Aerospace & Defense | 29 | 82.8% | -0.09% | -0.10% |
| Movies/Entertainment | 5 | 80.0% | -0.17% | -0.42% |
| Restaurants | 10 | 80.0% | -0.22% | -0.28% |
| Property/Casualty Insurance | 15 | 53.3% | -0.22% | -0.22% |
| Financial Conglomerates | 6 | 66.7% | -0.23% | -0.20% |
| Biotechnology | 16 | 31.2% | -0.34% | -0.66% |
| Marine Shipping | 1 | 100.0% | -0.37% | -0.37% |
| Broadcasting | 3 | 100.0% | -0.38% | -0.09% |
| Multi-Line Insurance | 24 | 50.0% | -0.41% | -0.45% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | -0.41% | -0.41% |
| Major Banks | 85 | 21.2% | -0.44% | -0.39% |
| Oil Refining/Marketing | 5 | 100.0% | -0.46% | -0.50% |
| Medical Specialties | 31 | 58.1% | -0.47% | -0.63% |
| Investment Banks/Brokers | 24 | 41.7% | -0.51% | -0.71% |
| Publishing: Newspapers | 3 | 100.0% | -0.52% | -0.32% |
| Tobacco | 3 | 66.7% | -0.53% | -0.64% |
| Wireless Telecommunications | 14 | 85.7% | -0.53% | -0.41% |
| Life/Health Insurance | 9 | 33.3% | -0.53% | -0.66% |
| Food Retail | 1 | 0.0% | -0.54% | -0.54% |
| Oil & Gas Pipelines | 16 | 93.8% | -0.55% | -0.56% |
| Regional Banks | 28 | 17.9% | -0.55% | -0.57% |
| Building Products | 4 | 0.0% | -0.63% | -0.99% |
| Pharmaceuticals: Other | 1 | 0.0% | -0.65% | -0.65% |
| Medical/Nursing Services | 8 | 75.0% | -0.67% | -0.64% |
| Internet Software/Services | 18 | 55.6% | -0.68% | -1.05% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.68% | -0.68% |
| Hospital/Nursing Management | 3 | 100.0% | -0.69% | -0.50% |
| Pharmaceuticals: Major | 33 | 30.3% | -0.70% | -0.75% |
| Other Metals/Minerals | 7 | 28.6% | -0.71% | -0.93% |
| Real Estate Investment Trusts | 75 | 57.3% | -0.72% | -0.67% |
| Alternative Power Generation | 3 | 66.7% | -0.77% | -0.37% |
| Railroads | 5 | 100.0% | -0.77% | -0.78% |
| Publishing: Books/Magazines | 1 | 100.0% | -0.82% | -0.82% |
| Managed Health Care | 6 | 83.3% | -0.82% | -0.77% |
| Miscellaneous Commercial Services | 16 | 62.5% | -0.83% | -0.69% |
| Integrated Oil | 22 | 72.7% | -0.86% | -0.82% |
| Engineering & Construction | 9 | 77.8% | -0.87% | -0.63% |
| Drugstore Chains | 1 | 0.0% | -0.87% | -0.87% |
| Oil & Gas Production | 5 | 60.0% | -0.89% | -1.11% |
| Other Consumer Services | 5 | 20.0% | -0.89% | -0.84% |
| Pharmaceuticals: Generic | 1 | 0.0% | -0.93% | -0.93% |
| Finance/Rental/Leasing | 15 | 53.3% | -0.94% | -1.00% |
| Electric Utilities | 41 | 29.3% | -0.94% | -1.12% |
| Electrical Products | 9 | 88.9% | -0.96% | -1.15% |
| Beverages: Non-Alcoholic | 6 | 16.7% | -0.97% | -1.04% |
| Air Freight/Couriers | 9 | 55.6% | -0.97% | -1.10% |
| Environmental Services | 5 | 60.0% | -0.98% | -1.08% |
| Pulp & Paper | 3 | 0.0% | -0.98% | -0.86% |
| Electronics/Appliance Stores | 2 | 0.0% | -1.00% | -1.00% |
| Investment Managers | 34 | 32.4% | -1.01% | -1.05% |
| Apparel/Footwear Retail | 4 | 50.0% | -1.04% | -0.98% |
| Steel | 9 | 77.8% | -1.07% | -1.21% |
| Water Utilities | 3 | 0.0% | -1.10% | -1.22% |
| Electronics/Appliances | 1 | 0.0% | -1.10% | -1.10% |
| Home Furnishings | 1 | 0.0% | -1.14% | -1.14% |
| Specialty Stores | 15 | 40.0% | -1.14% | -1.10% |
| Gas Distributors | 6 | 33.3% | -1.15% | -1.18% |
| Industrial Conglomerates | 1 | 100.0% | -1.16% | -1.16% |
| Electronic Components | 4 | 75.0% | -1.19% | -1.27% |
| Semiconductors | 36 | 44.4% | -1.20% | -1.22% |
| Oilfield Services/Equipment | 2 | 100.0% | -1.21% | -1.21% |
| Metal Fabrication | 2 | 50.0% | -1.21% | -1.21% |
| Insurance Brokers/Services | 6 | 50.0% | -1.23% | -1.20% |
| Apparel/Footwear | 3 | 33.3% | -1.23% | -0.93% |
| Financial Publishing/Services | 6 | 16.7% | -1.26% | -0.93% |
| Trucking | 4 | 0.0% | -1.27% | -1.28% |
| Auto Parts: OEM | 5 | 0.0% | -1.27% | -1.35% |
| Electronic Equipment/Instruments | 5 | 40.0% | -1.28% | -1.23% |
| Food Distributors | 2 | 0.0% | -1.28% | -1.28% |
| Discount Stores | 2 | 100.0% | -1.29% | -1.29% |
| Recreational Products | 2 | 50.0% | -1.31% | -1.31% |
| Household/Personal Care | 7 | 0.0% | -1.32% | -1.44% |
| Real Estate Development | 3 | 33.3% | -1.32% | -1.62% |
| Internet Retail | 8 | 50.0% | -1.38% | -1.05% |
| Tools & Hardware | 3 | 0.0% | -1.40% | -1.38% |
| Other Transportation | 3 | 0.0% | -1.41% | -1.00% |
| Industrial Machinery | 26 | 30.8% | -1.45% | -1.41% |
| Wholesale Distributors | 9 | 22.2% | -1.50% | -1.06% |
| Beverages: Alcoholic | 6 | 0.0% | -1.51% | -1.56% |
| Casinos/Gaming | 4 | 75.0% | -1.55% | -1.10% |
| Trucks/Construction/Farm Machinery | 6 | 33.3% | -1.63% | -1.66% |
| Chemicals: Major Diversified | 2 | 0.0% | -1.66% | -1.66% |
| Containers/Packaging | 5 | 20.0% | -1.67% | -1.51% |
| Industrial Specialties | 3 | 0.0% | -1.68% | -1.61% |
| Chemicals: Specialty | 6 | 0.0% | -1.76% | -1.48% |
| Precious Metals | 13 | 0.0% | -1.76% | -1.61% |
| Construction Materials | 6 | 50.0% | -1.80% | -1.81% |
| Contract Drilling | 3 | 66.7% | -1.84% | -1.24% |
| Food: Specialty/Candy | 7 | 28.6% | -1.88% | -1.91% |
| Home Improvement Chains | 2 | 0.0% | -1.90% | -1.90% |
| Chemicals: Agricultural | 2 | 0.0% | -2.04% | -2.04% |
| Department Stores | 1 | 0.0% | -2.42% | -2.42% |
| Food: Major Diversified | 2 | 0.0% | -2.63% | -2.63% |
| Specialty Insurance | 1 | 0.0% | -2.70% | -2.70% |
| Homebuilding | 6 | 0.0% | -2.82% | -2.58% |
| Cable/Satellite TV | 5 | 80.0% | -2.88% | -2.21% |
| Specialty Telecommunications | 2 | 50.0% | -3.55% | -3.55% |

## Flags

| Flag | State | Evidence |
|---|---|---|
| `size_cut_pct` | **off (0)** | breadth 47.84% is not under the 40% trigger (was 59.08% yesterday) |
| `uncertainty` | **false** | VIX/VIX3M = 0.8797 — the flag fires above 1.0 |
| `late_cycle` | **false** | no index ETF is more than 6% above its 50-DMA (extreme: RSP −0.58%) |
| `index_below_20sma` | **false** | 4 of 5 index ETFs above their 20-DMA (80%) |
| Breadth divergence | **NARROW (−32.16 pp)** | 47.84% of large caps vs 80% of index ETFs above their 20-DMA |
| Advance / decline | **weak (ratio 0.27)** | 227 advancing vs 855 declining, net −628 |
| Volatility source | **FALLBACK** | Cboe delayed-quote CDN returned HTTP 403 from this egress; Yahoo chart API used instead, both symbols from one session bar |

## Method, source health & caveats

**Session and universe.** Every number in this artifact describes the **2026-12-30 settled close** (the 16:00 ET print). The breadth universe is NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B — **1,087 names**, `totalCount` equal to rows fetched, no truncation. The screen universe is a different population (3,733 names, market cap > $300M) and the shibui context screens sit one session back (2026-12-29 — shibui is T+1); the two are never blended.
**Coverage.** 12 shibui branches, each its own uncapped query, paged until the rows collected equalled `rows_passing` — **rows_kept == rows_passing on all 12** (630 rows → 578 distinct candidates). The four fresh-book branches are complete too (33 / 131 / 0 / 26) against a 3,733-name universe.
**The Focus cap binds before the Tier-A filter.** 111 candidates cleared ≥2 stylists and 17 cleared ≥3; the Focus book is capped at 12 and Tier-A is derived from Focus, so **13 three-stylist names never reach Tier-A** (APP, ASST, BB, CMBT, CRML, FFIV, LUMN, NET, NTSK, RBRK, SMMT, TENB, TXG) — all published in `master.csv`. Tier-A itself was not truncated (`tier_a_pool: 4`).
**Quality overlay.** 493 symbols were overlaid: 331 carry at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags), 79 pass, and 83 are `unknown` — no red flag but no reported trailing earnings either. A missing value is disclosed, never counted as a flag.
**What is not verified.** No catalyst was sourced for any name: the screens are state detectors and publish what fired, not why. The volatility pair came from a fallback source (see source health). The tier lists follow the suite's published thresholds (Focus ≥2 stylists, cap 12; Tier-A ≥3 stylists, cap 8). The long-reversal book has one row (**LAES**) and it is T+1-only, so its reading predates today's −6.76% close.
