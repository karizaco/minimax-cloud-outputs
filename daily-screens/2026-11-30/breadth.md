---
artifact: breadth
contract: SWEEP_PIPELINE_V1
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-11-30 18:30:00 ET"
data_date: "2026-11-30 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-11-27)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1092 names; totalCount 1092 = rows fetched, no truncation"
vix_quote_time: "2026-11-30 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-11-30 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 21.96 / VIX3M 22.63 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-11-30/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Monday 30 November 2026 (cron #09, 18:30 ET)

Settled close of 2026-11-30. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-11-27) and are not blended into this file.

## TL;DR

- **Breadth level: mid-range, not healthy.** **52.93%** of the 1,092-name large-cap universe closed above its 20-DMA (578/1092), 52.47% above the 50-DMA, 45.15% above the 200-DMA — above half on the short window and below half on the long one, which is a market that is neither extending nor repairing.
- **The one that matters: the index rose and participation fell.** SPY +0.63% / QQQ +1.10% on **519 advancing vs 568 declining** (net **-49**, ratio 0.91) — and the equal-weight RSP closed **-0.31%** on the same session. Divergence is **+12.93 pp, MATCHED**, right on the edge of the ±15 pp band that separates BROAD from NARROW.
- **Caveat: the volatility flag is off, the volatility level is not.** The single pair **VIX 21.96 / VIX3M 22.63** gives a ratio of **0.9704**, below the 1.0 that fires `uncertainty` — but 21.96 is an elevated level, and it is only lower because the pair fell 7.8% on the session (23.81 → 21.96). Meanwhile only **2 of 5** index ETFs are above their 20-DMA, and **QQQ sits 6.57% below its 50-DMA** while posting a +1.10% day.

## Breadth — 2026-11-30 settled session

| Metric | Value |
|---|---|
| Universe | 1092 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **52.93%** (578 / 1092) |
| Above 50-DMA | 52.47% (573 / 1092) |
| Above 200-DMA | 45.15% (493 / 1092) |
| Advance / decline / unchanged | **519 / 568 / 5** — ratio 0.91, net **-49** |
| Median name | -0.08%  ·  mean +0.21% |
| Move distribution | ≥ +5%: 45 · +2..5%: 124 · 0..2%: 355 · −2..0: 444 · −5..−2: 117 · ≤ −5%: 7 |

## Participation — the advance/decline tally

Computed on the **same 1092-name population** as the breadth percentage, from the settled session: **519 advancing, 568 declining, 5 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-49**, ratio **0.91**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+12.93 pp** |
| band | **MATCHED** |
| large-cap % above 20-DMA | 52.93% |
| index ETFs above their 20-DMA | 40% (2 of 5) |

A **MATCHED** divergence: the average large cap and the index ETFs are in the same posture - the index's own position is representative of the typical large cap, with a divergence of +12.93 pp (the band flips at +/-15 pp).

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 732.92 | +0.63% | 737.14 | 756.63 | 733.60 | **-3.13%** | 2.02% |
| QQQ | 658.15 | +1.10% | 661.90 | 704.47 | 683.98 | **-6.57%** | 3.11% |
| RSP | 217.70 | -0.31% | 217.48 | 215.03 | 209.56 | **+1.24%** | 1.56% |
| IWM | 273.60 | -0.07% | 273.59 | 276.72 | 279.70 | **-1.13%** | 2.05% |
| QQQE | 112.97 | +0.42% | 113.09 | 117.18 | 114.04 | **-3.59%** | 2.27% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +1.24%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **21.96** | 23.81 | -1.85 (-7.8%) | 2026-11-30 16:15:01 ET |
| VIX3M | **22.63** | 23.82 | -1.19 (-5.0%) | 2026-11-30 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-11-30 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9704** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 52.93% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9704 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +1.24%, RSP) |
| `index_below_20sma` | **true** | only 2 of 5 index ETFs are above their 20-DMA (40%) |

Payload: `daily-screens/2026-11-30/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Electronic Production Equipment | 4 | 50.0% | +9.27% | +7.00% |
| Electronic Components | 5 | 40.0% | +5.27% | +4.87% |
| Specialty Telecommunications | 2 | 50.0% | +4.86% | +4.86% |
| Alternative Power Generation | 2 | 100.0% | +4.63% | +4.63% |
| Computer Peripherals | 7 | 57.1% | +3.86% | +4.62% |
| Electrical Products | 9 | 44.4% | +3.27% | +2.49% |
| Pharmaceuticals: Other | 1 | 100.0% | +3.10% | +3.10% |
| Telecommunications Equipment | 9 | 88.9% | +3.03% | +1.12% |
| Semiconductors | 33 | 45.5% | +2.97% | +2.93% |
| Oil Refining/Marketing | 5 | 0.0% | +2.24% | +2.79% |
| Electronic Equipment/Instruments | 6 | 66.7% | +1.85% | +2.00% |
| Electronics Distributors | 1 | 100.0% | +1.75% | +1.75% |
| Computer Processing Hardware | 9 | 33.3% | +1.60% | +0.60% |
| Marine Shipping | 1 | 100.0% | +1.57% | +1.57% |
| Other Metals/Minerals | 7 | 14.3% | +1.51% | +1.39% |
| Industrial Machinery | 25 | 72.0% | +1.35% | +0.65% |
| Trucking | 5 | 60.0% | +1.34% | +1.19% |
| Movies/Entertainment | 3 | 100.0% | +1.29% | +1.06% |
| Recreational Products | 2 | 50.0% | +1.23% | +1.23% |
| Metal Fabrication | 2 | 100.0% | +1.23% | +1.23% |
| Aerospace & Defense | 28 | 78.6% | +1.18% | +0.80% |
| Integrated Oil | 22 | 22.7% | +1.16% | +1.27% |
| Packaged Software | 56 | 46.4% | +1.06% | -0.10% |
| Internet Software/Services | 20 | 80.0% | +1.03% | +0.53% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.98% | +0.98% |
| Managed Health Care | 6 | 0.0% | +0.97% | +1.11% |
| Oil & Gas Pipelines | 14 | 64.3% | +0.91% | +0.91% |
| Engineering & Construction | 9 | 77.8% | +0.59% | +1.26% |
| Major Banks | 85 | 51.8% | +0.58% | +0.69% |
| Investment Banks/Brokers | 25 | 48.0% | +0.57% | +0.74% |
| Other Consumer Services | 4 | 25.0% | +0.56% | +0.60% |
| Oilfield Services/Equipment | 2 | 50.0% | +0.55% | +0.55% |
| Broadcasting | 3 | 100.0% | +0.50% | +1.21% |
| Auto Parts: OEM | 5 | 80.0% | +0.48% | +0.29% |
| Oil & Gas Production | 5 | 100.0% | +0.47% | +0.34% |
| Pharmaceuticals: Generic | 1 | 0.0% | +0.45% | +0.45% |
| Chemicals: Major Diversified | 2 | 100.0% | +0.39% | +0.39% |
| Finance/Rental/Leasing | 16 | 56.2% | +0.36% | +0.30% |
| Investment Managers | 38 | 57.9% | +0.34% | +0.49% |
| Steel | 8 | 25.0% | +0.27% | +0.60% |
| Contract Drilling | 2 | 0.0% | +0.24% | +0.24% |
| Commercial Printing/Forms | 1 | 100.0% | +0.22% | +0.22% |
| Gas Distributors | 6 | 50.0% | +0.14% | -0.32% |
| Regional Banks | 34 | 32.4% | +0.10% | +0.32% |
| Biotechnology | 14 | 78.6% | +0.03% | +0.12% |
| Hotels/Resorts/Cruise lines | 9 | 44.4% | +0.02% | -0.19% |
| Pharmaceuticals: Major | 37 | 73.0% | +0.01% | +0.06% |
| Information Technology Services | 15 | 60.0% | -0.00% | -0.92% |
| Life/Health Insurance | 9 | 66.7% | -0.01% | +0.28% |
| Electric Utilities | 41 | 46.3% | -0.02% | -0.51% |
| Drugstore Chains | 1 | 0.0% | -0.07% | -0.07% |
| Trucks/Construction/Farm Machinery | 7 | 100.0% | -0.10% | -0.08% |
| Services to the Health Industry | 1 | 100.0% | -0.11% | -0.11% |
| Railroads | 5 | 80.0% | -0.12% | -0.15% |
| Wireless Telecommunications | 14 | 78.6% | -0.12% | -0.23% |
| Data Processing Services | 7 | 14.3% | -0.13% | -0.25% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | -0.15% | -0.80% |
| Air Freight/Couriers | 9 | 44.4% | -0.15% | -0.16% |
| Household/Personal Care | 7 | 57.1% | -0.29% | -1.06% |
| Department Stores | 1 | 100.0% | -0.31% | -0.31% |
| Discount Stores | 3 | 66.7% | -0.34% | -0.63% |
| Medical Specialties | 32 | 62.5% | -0.35% | -0.70% |
| Wholesale Distributors | 10 | 40.0% | -0.48% | -0.90% |
| Real Estate Investment Trusts | 75 | 34.7% | -0.52% | -0.51% |
| Internet Retail | 7 | 42.9% | -0.54% | +0.12% |
| Electronics/Appliances | 1 | 100.0% | -0.54% | -0.54% |
| Industrial Conglomerates | 1 | 100.0% | -0.62% | -0.62% |
| Multi-Line Insurance | 25 | 64.0% | -0.63% | -0.65% |
| Motor Vehicles | 9 | 44.4% | -0.65% | -0.16% |
| Containers/Packaging | 5 | 100.0% | -0.66% | -0.80% |
| Construction Materials | 6 | 83.3% | -0.67% | -0.98% |
| Chemicals: Agricultural | 1 | 0.0% | -0.69% | -0.69% |
| Water Utilities | 3 | 100.0% | -0.70% | -0.80% |
| Restaurants | 10 | 100.0% | -0.72% | -0.46% |
| Medical Distributors | 3 | 100.0% | -0.73% | -0.72% |
| Tools & Hardware | 3 | 33.3% | -0.74% | -0.71% |
| Environmental Services | 5 | 60.0% | -0.75% | -0.60% |
| Chemicals: Specialty | 6 | 50.0% | -0.77% | -0.65% |
| Financial Conglomerates | 6 | 0.0% | -0.81% | -0.70% |
| Industrial Specialties | 3 | 100.0% | -0.84% | -0.97% |
| Home Improvement Chains | 2 | 100.0% | -0.90% | -0.90% |
| Cable/Satellite TV | 5 | 40.0% | -0.91% | -1.84% |
| Medical/Nursing Services | 8 | 25.0% | -0.94% | -1.08% |
| Major Telecommunications | 2 | 50.0% | -0.95% | -0.95% |
| Tobacco | 3 | 33.3% | -1.00% | -0.60% |
| Property/Casualty Insurance | 15 | 53.3% | -1.12% | -1.19% |
| Financial Publishing/Services | 7 | 0.0% | -1.12% | -0.55% |
| Precious Metals | 13 | 23.1% | -1.15% | -1.23% |
| Airlines | 5 | 40.0% | -1.22% | -1.20% |
| Beverages: Non-Alcoholic | 6 | 16.7% | -1.25% | -1.20% |
| Food: Specialty/Candy | 7 | 71.4% | -1.34% | -1.67% |
| Miscellaneous Commercial Services | 16 | 56.2% | -1.36% | -1.18% |
| Food Distributors | 2 | 100.0% | -1.38% | -1.38% |
| Publishing: Newspapers | 3 | 33.3% | -1.43% | -1.75% |
| Insurance Brokers/Services | 6 | 100.0% | -1.50% | -1.63% |
| Agricultural Commodities/Milling | 2 | 0.0% | -1.68% | -1.68% |
| Other Transportation | 3 | 33.3% | -1.68% | -1.49% |
| Real Estate Development | 3 | 66.7% | -1.81% | -1.94% |
| Advertising/Marketing Services | 1 | 100.0% | -1.88% | -1.88% |
| Beverages: Alcoholic | 6 | 33.3% | -1.95% | -1.38% |
| Pulp & Paper | 3 | 33.3% | -2.04% | -2.06% |
| Specialty Insurance | 1 | 100.0% | -2.08% | -2.08% |
| Building Products | 4 | 75.0% | -2.09% | -1.12% |
| Electronics/Appliance Stores | 2 | 50.0% | -2.15% | -2.15% |
| Specialty Stores | 15 | 46.7% | -2.20% | -1.83% |
| Hospital/Nursing Management | 3 | 33.3% | -2.35% | -2.06% |
| Home Furnishings | 1 | 100.0% | -2.42% | -2.42% |
| Apparel/Footwear Retail | 4 | 50.0% | -2.54% | -3.46% |
| Publishing: Books/Magazines | 1 | 0.0% | -3.12% | -3.12% |
| Apparel/Footwear | 5 | 20.0% | -3.12% | -2.81% |
| Food Retail | 1 | 0.0% | -3.32% | -3.32% |
| Homebuilding | 6 | 33.3% | -3.54% | -3.16% |
| Casinos/Gaming | 2 | 0.0% | -3.65% | -3.65% |
| Food: Major Diversified | 2 | 50.0% | -4.19% | -4.19% |

## Flags

- **RSP -0.31% vs SPY +0.63%** — the equal-weight index closed DOWN on a session when the cap-weighted index closed UP. That gap is the day's concentration; it is a fact about the tape, not a data disagreement.
- **A/D net -49 against a rising index** — 519 advancing vs 568 declining on the *same* 1,092-name population that reads 52.93% above its 20-DMA. The two are not in conflict (one is a 20-DMA level, the other is today's flow), but a reader who takes the breadth level as "healthy participation" will misread the session.
- **QQQ -6.57% below its 50-DMA** (SPY -3.13%, QQQE -3.59%, IWM -1.13%, RSP +1.24%) while closing +1.10% on the day — the index is bouncing off a stretched-down 50-DMA, not extending upward. This is why `index_below_20sma` is true.
- **VIX 21.96 with the term structure in contango** — the ratio 0.9704 keeps `uncertainty` false, but the level is the elevated part; the pair fell 7.8% (23.81 → 21.96) and VIX3M fell 5.0% (23.82 → 22.63), i.e. the whole curve eased together.
- **Universe drift against cron #10's intraday file** — this read's universe is **1,092 names** (TradingView `market_cap_basic` > $10B, type stock+dr, session 2026-11-30); `breadth-snapshot.md` carries **884 names** (shibui `valuation.market_cap` > $10B, session **2026-11-27**). Different population *and* different session — its 54.86% breadth and A/D net **+573** are not a contradiction of this file's 52.93% and **-49**. Do not read them as a same-session pair.
- **Cboe delayed-quote CDN HTTP 403** (Cloudflare interstitial) from this egress — the published volatility pair was served by the **Yahoo chart-API fallback**, both symbols read from the SAME session bar. The printed quote time 16:15:01 ET is therefore the fallback's bar stamp, not a Cboe settle stamp; the pair was pulled once and was internally identical (`vix_stable: true`).

## Method, source health & caveats

**Dual book.** The **TRIGGER** screens (4% breakout, EP9M, 10% gap, volume breakout) run on the cron day's own settled bar — **2026-11-30**, TradingView scanner, 3,760-name universe, `totalCount` 3,760 = rows fetched. The multi-session **CONTEXT** screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window, the theme → group funnel) run on shibui's newest ingested session — **2026-11-27**, because shibui is T+1 — and stay labelled T+1. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended, and the `source` split is 310 `fresh+t1` / 382 `t1` / 181 `fresh`.

**Coverage assertion.** All **11** shibui branches were fetched as one uncapped query each and paged until `rows_kept == rows_passing` — **699 screened rows → 873 distinct candidates**. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200). A count that lands on a cap is only a cap if the SQL could have produced one.

**Breadth universe.** NYSE/NASDAQ/AMEX, type stock+dr, `market_cap_basic` > $10B — **1,092 names** (`totalCount` 1,092 = rows fetched, no truncation). The screen book's universe is a *different* population (TradingView, mcap > $300M, 3,760 names); the two counts are not comparable and are never mixed in one denominator.

**Volatility — one pair, used everywhere.** **VIX 21.96 / VIX3M 22.63**, quote time **2026-11-30 16:15:01 ET**. The Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart-API fallback with **both symbols read from the same session bar** (1 pull, identical). `uncertainty` fires only above a ratio of **1.0**; the ratio here is **0.9704**. No second pair is quoted anywhere in these files.

**Regime.** Flat schema v2 in `_regime.json` — all eight keys present, `atr_extensions` **non-empty** for all five index ETFs, so `late_cycle` was genuinely computed: `size_cut_pct` **0**, `uncertainty` **false**, `late_cycle` **false**, `index_below_20sma` **true** (2 of 5 index ETFs above their 20-DMA).

**Caveats.** The **screen** metrics describe **2026-11-27**; the **breadth** numbers and the volatility pair describe the settled close of **2026-11-30**. Cron #10's `breadth-snapshot.md` is the 14:00 ET intraday read of a **different session** (data_date 2026-11-27) on a **different population** (884 names) — the two files are meant to sit side by side, and are **not** a same-session comparison.
