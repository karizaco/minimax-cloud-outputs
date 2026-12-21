---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-21 18:30 ET"
data_date: "2026-12-21 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-18)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1086 names; totalCount 1086 = rows fetched, no truncation"
vix_quote_time: "2026-12-21 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-21 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 17.0 / VIX3M 19.89 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-21/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Monday 21 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

Settled close of 2026-12-21. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-18) and are not blended into this file.

## TL;DR

- **A fourth straight index gain on a still-narrow tape.** The S&P 500 +0.66% to 7,349.16 and the Nasdaq Composite +0.52% to 25,017.28 (AP, 2026-12-21), yet only **43.74%** (475 / 1,086) of the $10B+ universe is above its own 20-DMA and the divergence is **-16.26 pp, NARROW**. Better than Friday's -38.69 pp, still negative: the index is carried by a narrow group.
- **Participation was real.** 677 advancing / 399 declining / 10 unchanged on the same 1,086 names (ratio 1.70, net **+278**), median +0.32%, mean +0.43%. A day can have a broad up-tape and still be a NARROW trend tape.
- **Volatility eased.** VIX **17.0** (-2.24% from 17.39) and VIX3M **19.89**, ratio **0.8547** → `uncertainty: false` (the flag fires above 1.0). Both symbols came from the same 16:15:01 ET session bar.
- **Regime: every flag off.** `size_cut_pct: 0` (breadth 43.74% is not under the 40% trigger and the index is not below its 20-DMA — both are required), `uncertainty: false`, `late_cycle: false` (no index ETF is > 6% above its 50-DMA; the extreme is RSP at **-0.68%**), `index_below_20sma: false` (3 of 5 index ETFs above their 20-DMA).
- **Leadership was energy and communication services; chips lagged.** Oil & Gas Pipelines +1.39% average, Aerospace & Defense +1.73%, Motor Vehicles +5.24% — while Semiconductors averaged **-0.77%** (ALAB -6.70%) despite sitting 91.7% above their 20-DMA.

## Breadth — 2026-12-21 settled session

| Metric | Value |
|---|---|
| Universe | 1086 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **43.74%** (475 / 1086) |
| Above 50-DMA | 40.15% (436 / 1086) |
| Above 200-DMA | 41.80% (454 / 1086) |
| Advance / decline / unchanged | **677 / 399 / 10** — ratio 1.70, net **+278** |
| Median name | +0.32%  ·  mean +0.43% |
| Move distribution | ≥ +5%: 17 · +2..5%: 107 · 0..2%: 563 · −2..0: 344 · −5..−2: 50 · ≤ −5%: 5 |

## Participation — the advance/decline tally

Computed on the **same 1086-name population** as the breadth percentage, from the settled session: **677 advancing, 399 declining, 10 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+278**, ratio **1.70**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-16.26 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 43.74% |
| index ETFs above their 20-DMA | 60% (3 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 731.48 | +0.56% | 720.17 | 741.06 | 736.18 | **-1.29%** | 1.79% |
| QQQ | 677.99 | +0.01% | 651.82 | 676.67 | 687.53 | **+0.20%** | 2.53% |
| RSP | 214.79 | -0.12% | 215.18 | 216.27 | 210.47 | **-0.68%** | 1.47% |
| IWM | 267.59 | +0.29% | 268.56 | 272.86 | 280.18 | **-1.93%** | 1.83% |
| QQQE | 115.76 | -0.08% | 112.44 | 114.70 | 114.77 | **+0.93%** | 1.98% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -0.68%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **17.0** | 17.39 | -0.39 (-2.2%) | 2026-12-21 16:15:01 ET |
| VIX3M | **19.89** | 20.29 | -0.40 (-2.0%) | 2026-12-21 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-21 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8547** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 43.74% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8547 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -0.68%, RSP) |
| `index_below_20sma` | **false** | only 3 of 5 index ETFs are above their 20-DMA (60%) |

Payload: `daily-screens/2026-12-21/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Specialty Telecommunications | 2 | 100.0% | +7.65% | +7.65% |
| Motor Vehicles | 9 | 88.9% | +5.24% | +5.40% |
| Broadcasting | 3 | 100.0% | +4.00% | +4.87% |
| Publishing: Newspapers | 3 | 100.0% | +2.82% | +2.36% |
| Commercial Printing/Forms | 1 | 100.0% | +2.68% | +2.68% |
| Internet Software/Services | 19 | 73.7% | +1.87% | +1.96% |
| Managed Health Care | 6 | 50.0% | +1.78% | +2.03% |
| Contract Drilling | 3 | 66.7% | +1.73% | +1.86% |
| Aerospace & Defense | 29 | 82.8% | +1.73% | +1.48% |
| Internet Retail | 8 | 75.0% | +1.69% | +1.64% |
| Specialty Insurance | 1 | 0.0% | +1.60% | +1.60% |
| Financial Conglomerates | 6 | 16.7% | +1.60% | +1.69% |
| Chemicals: Agricultural | 2 | 50.0% | +1.57% | +1.57% |
| Marine Shipping | 1 | 100.0% | +1.51% | +1.51% |
| Hospital/Nursing Management | 3 | 100.0% | +1.41% | +1.48% |
| Advertising/Marketing Services | 1 | 0.0% | +1.40% | +1.40% |
| Movies/Entertainment | 5 | 100.0% | +1.40% | +1.07% |
| Oil & Gas Pipelines | 15 | 86.7% | +1.39% | +1.60% |
| Steel | 8 | 62.5% | +1.33% | +1.17% |
| Oilfield Services/Equipment | 2 | 50.0% | +1.33% | +1.33% |
| Chemicals: Specialty | 6 | 16.7% | +1.20% | +0.97% |
| Integrated Oil | 22 | 22.7% | +1.20% | +1.42% |
| Trucks/Construction/Farm Machinery | 6 | 33.3% | +1.12% | +1.14% |
| Oil Refining/Marketing | 5 | 80.0% | +1.11% | +0.86% |
| Construction Materials | 6 | 33.3% | +1.11% | +1.23% |
| Information Technology Services | 15 | 46.7% | +1.06% | +0.87% |
| Railroads | 5 | 0.0% | +0.98% | +1.23% |
| Miscellaneous Commercial Services | 16 | 68.8% | +0.94% | +1.14% |
| Investment Managers | 34 | 38.2% | +0.93% | +0.64% |
| Casinos/Gaming | 4 | 75.0% | +0.92% | +0.91% |
| Computer Processing Hardware | 10 | 90.0% | +0.81% | +0.35% |
| Oil & Gas Production | 5 | 0.0% | +0.78% | +0.75% |
| Telecommunications Equipment | 8 | 75.0% | +0.75% | +0.43% |
| Engineering & Construction | 8 | 75.0% | +0.72% | +0.60% |
| Airlines | 5 | 40.0% | +0.72% | +0.69% |
| Auto Parts: OEM | 4 | 25.0% | +0.70% | +0.45% |
| Medical Specialties | 31 | 61.3% | +0.69% | +0.59% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.67% | +0.67% |
| Life/Health Insurance | 9 | 11.1% | +0.63% | +0.68% |
| Computer Peripherals | 7 | 85.7% | +0.61% | +0.17% |
| Multi-Line Insurance | 24 | 8.3% | +0.54% | +0.62% |
| Air Freight/Couriers | 9 | 33.3% | +0.53% | +0.56% |
| Gas Distributors | 6 | 33.3% | +0.53% | +0.50% |
| Major Telecommunications | 2 | 50.0% | +0.51% | +0.51% |
| Electric Utilities | 42 | 21.4% | +0.41% | +0.25% |
| Investment Banks/Brokers | 24 | 37.5% | +0.40% | +0.12% |
| Metal Fabrication | 2 | 50.0% | +0.40% | +0.40% |
| Wireless Telecommunications | 14 | 78.6% | +0.38% | +0.17% |
| Other Consumer Services | 4 | 75.0% | +0.35% | +0.22% |
| Other Metals/Minerals | 7 | 71.4% | +0.34% | +1.26% |
| Regional Banks | 28 | 21.4% | +0.34% | +0.31% |
| Food: Major Diversified | 2 | 0.0% | +0.34% | +0.34% |
| Major Banks | 85 | 14.1% | +0.32% | +0.24% |
| Precious Metals | 13 | 15.4% | +0.31% | +0.38% |
| Real Estate Investment Trusts | 74 | 45.9% | +0.27% | +0.15% |
| Tools & Hardware | 3 | 0.0% | +0.27% | +0.30% |
| Department Stores | 1 | 100.0% | +0.26% | +0.26% |
| Building Products | 4 | 0.0% | +0.26% | +0.40% |
| Finance/Rental/Leasing | 15 | 53.3% | +0.26% | +0.32% |
| Property/Casualty Insurance | 15 | 13.3% | +0.25% | +0.27% |
| Insurance Brokers/Services | 6 | 0.0% | +0.25% | +0.10% |
| Real Estate Development | 3 | 33.3% | +0.25% | +0.52% |
| Medical/Nursing Services | 8 | 75.0% | +0.24% | +0.10% |
| Industrial Machinery | 26 | 50.0% | +0.23% | +0.52% |
| Packaged Software | 61 | 59.0% | +0.20% | -0.02% |
| Financial Publishing/Services | 6 | 16.7% | +0.17% | +0.75% |
| Trucking | 4 | 25.0% | +0.17% | +0.16% |
| Electronics/Appliances | 1 | 100.0% | +0.13% | +0.13% |
| Pharmaceuticals: Major | 34 | 35.3% | +0.13% | +0.02% |
| Drugstore Chains | 1 | 0.0% | +0.13% | +0.13% |
| Electronic Components | 4 | 100.0% | +0.11% | +0.24% |
| Other Transportation | 3 | 0.0% | +0.11% | -0.15% |
| Medical Distributors | 3 | 0.0% | +0.08% | +0.01% |
| Alternative Power Generation | 3 | 100.0% | +0.07% | +0.86% |
| Containers/Packaging | 5 | 0.0% | +0.06% | +0.07% |
| Agricultural Commodities/Milling | 2 | 0.0% | +0.01% | +0.01% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | -0.01% | -0.09% |
| Wholesale Distributors | 9 | 22.2% | -0.04% | -0.24% |
| Electrical Products | 9 | 100.0% | -0.05% | +0.51% |
| Industrial Conglomerates | 1 | 0.0% | -0.11% | -0.11% |
| Biotechnology | 16 | 50.0% | -0.16% | -0.11% |
| Pulp & Paper | 3 | 0.0% | -0.17% | -0.59% |
| Industrial Specialties | 3 | 0.0% | -0.18% | -0.32% |
| Tobacco | 3 | 0.0% | -0.18% | -0.14% |
| Electronic Production Equipment | 5 | 100.0% | -0.23% | -0.48% |
| Data Processing Services | 8 | 37.5% | -0.25% | -0.14% |
| Pharmaceuticals: Generic | 1 | 100.0% | -0.30% | -0.30% |
| Electronic Equipment/Instruments | 5 | 80.0% | -0.32% | -0.12% |
| Water Utilities | 3 | 0.0% | -0.39% | -1.29% |
| Apparel/Footwear | 4 | 0.0% | -0.40% | -0.41% |
| Specialty Stores | 15 | 33.3% | -0.48% | -0.29% |
| Environmental Services | 5 | 0.0% | -0.52% | -0.06% |
| Restaurants | 10 | 50.0% | -0.53% | -0.53% |
| Hotels/Resorts/Cruise lines | 9 | 22.2% | -0.53% | -0.46% |
| Chemicals: Major Diversified | 2 | 50.0% | -0.75% | -0.75% |
| Pharmaceuticals: Other | 1 | 0.0% | -0.76% | -0.76% |
| Semiconductors | 36 | 91.7% | -0.77% | -0.69% |
| Home Furnishings | 1 | 0.0% | -0.86% | -0.86% |
| Beverages: Alcoholic | 6 | 0.0% | -0.86% | -0.73% |
| Cable/Satellite TV | 5 | 100.0% | -1.02% | +0.08% |
| Apparel/Footwear Retail | 4 | 0.0% | -1.05% | -1.62% |
| Household/Personal Care | 7 | 0.0% | -1.22% | -0.70% |
| Home Improvement Chains | 2 | 0.0% | -1.28% | -1.28% |
| Services to the Health Industry | 1 | 100.0% | -1.28% | -1.28% |
| Homebuilding | 6 | 0.0% | -1.33% | -1.45% |
| Electronics Distributors | 1 | 100.0% | -1.36% | -1.36% |
| Food: Specialty/Candy | 7 | 0.0% | -1.38% | -0.82% |
| Food Distributors | 2 | 0.0% | -1.41% | -1.41% |
| Beverages: Non-Alcoholic | 6 | 33.3% | -1.63% | -1.78% |
| Food Retail | 1 | 0.0% | -1.99% | -1.99% |
| Recreational Products | 2 | 50.0% | -2.63% | -2.63% |
| Discount Stores | 2 | 50.0% | -2.65% | -2.65% |
| Electronics/Appliance Stores | 2 | 0.0% | -4.70% | -4.70% |

## Flags

- **NARROW divergence (-16.26 pp)** — only 43.74% of the 1,086-name $10B+ universe is above its 20-DMA while the index gained. It improved from -38.69 pp on 2026-12-18, but the band has not flipped.
- **The intermediate trend is unrepaired.** Every index ETF is at or below its 50-DMA except QQQE: SPY -1.29%, IWM -1.93%, RSP -0.68%, QQQ +0.20%, QQQE +0.93%. `late_cycle` is false only because nothing is MORE than 6% above its 50-DMA.
- **Tier-A is 0 fresh / 4 extended.** ANT had already moved +12.78% on its screen session and RGTI +28.63% over five sessions; LAES and QNT are carried (`t1`, 2026-12-18) and carried rows measured -6.79% at T+5 against -2.06% for fresh ones.
- **The gap branch is nearly empty on the cron-day bar:** `D_tv_gap_10pct` passed only **3** names (against 105 4%-breakouts and 196 EP9M names) — almost no 10%+ gap-up name cleared the $50M prior-nine-session dollar-volume floor. Verified complete (rows_passing == rows_kept == 3), not truncated.
- **Volatility source fallback:** the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart API (^VIX / ^VIX3M), both symbols from the same 16:15:01 ET session bar, one pull, `vix_stable: true`.
- **Universe:** 1,086 names — NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B; `totalCount` 1,086 = rows fetched, no truncation. This is a $10B+ universe, **not** the S&P 500.
- **Cross-reference:** the intraday counterpart is `daily-screens/2026-12-21/breadth-snapshot.md` (cron #10, 14:00 ET). Different quote times and a different universe rule — the two files are meant to differ, and the intraday read is not overwritten by this one.

## Method, source health & caveats

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on the **2026-12-21 settled bar** from the TradingView scanner, where `close` is the official 16:00 ET print. The CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-18**. Every row publishes `data_as_of` + `source`; the two are never blended.
- **Coverage asserted.** 12/12 branches were fetched as their own uncapped query and paged to completion — `rows_kept == rows_passing` on every branch (1,249 rows) → **992 distinct candidates**. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200).
- **Same-day prints.** The bridge `market-recap get_quotes` batch supplies today's official close for every book name, and that print is the close the tables use. A stale print would carry its own date, so it is visible rather than silently presented as today's move.
- **The valuation overlay is a label, not a filter.** 811 symbols → 206 `pass` / 502 `fail` / 103 `unknown`; nothing is dropped from the book for tripping a flag, and a missing earnings line is disclosed as `unknown`, never as a silent pass.
- **Per-stylist files** are split on the BUCKET name and written under the SLUG (`stockbee`, `qullamaggie`, `jeff_sun` → `jeff-sun.md`, `hernandez` → `ariel-hernandez.md`, `peoplewish`); all five files carry rows (678 / 107 / 158 / 95 / 285 table rows).
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
- **The breadth numbers are the cron day's settled close** (TradingView scanner post-close), while the screen metrics in the same document describe the previous session. The shibui T+1 breadth read is kept as a cross-check, not as the published number — the populations differ (1,086 TV names vs shibui's large-cap proxy).
