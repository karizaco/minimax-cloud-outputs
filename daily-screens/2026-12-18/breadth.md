---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-18 18:30 ET"
data_date: "2026-12-18 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-17)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1082 names; totalCount 1082 = rows fetched, no truncation"
vix_quote_time: "2026-12-18 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-18 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 17.39 / VIX3M 20.29 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-18/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Friday 18 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

Settled close of 2026-12-18. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-17) and are not blended into this file.

## TL;DR

- **A broad up-day on a still-narrow tape.** The S&P 500 +1.46% to 7,301.33 and the Nasdaq composite +1.92% to 24,888.18 (AP, 2026-12-18), yet only **41.31%** (447 / 1,082) of the $10B+ universe is above its own 20-DMA and the divergence is **-38.69 pp, NARROW** — the typical large cap is materially weaker than the index.
- **Participation was real.** 809 advancing / 265 declining / 8 unchanged on the same 1,082 names (ratio 3.05, net **+544**), median +0.75%, mean +0.94%. A day can have broad up-tape and still be a NARROW trend tape.
- **Volatility collapsed.** VIX **17.39** (-14.67% from 20.38) and VIX3M **20.29**, ratio **0.8571** → `uncertainty: false` (the flag fires above 1.0). Both symbols came from the same 16:15:01 ET session bar.
- **Regime: every flag off.** `size_cut_pct: 0` (breadth 41.31% is not under the 40% trigger and the index is not below its 20-DMA — both are required), `uncertainty: false`, `late_cycle: false` (no index ETF is > 6% above its 50-DMA; the extreme is RSP at **-0.55%**), `index_below_20sma: false` (4 of 5 index ETFs above their 20-DMA).
- **Leadership was quantum and AI hardware, not the market.** Computer Processing Hardware 80% above its 20-DMA at a +4.65% average; Semiconductors 97.2% above but only +0.31% on the day (MU -6.22%); Homebuilding -2.24% and Pharmaceuticals: Major -0.47% were the weakest groups.

## Breadth — 2026-12-18 settled session

| Metric | Value |
|---|---|
| Universe | 1082 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **41.31%** (447 / 1082) |
| Above 50-DMA | 38.26% (414 / 1082) |
| Above 200-DMA | 40.76% (441 / 1082) |
| Advance / decline / unchanged | **809 / 265 / 8** — ratio 3.05, net **+544** |
| Median name | +0.75%  ·  mean +0.94% |
| Move distribution | ≥ +5%: 33 · +2..5%: 178 · 0..2%: 606 · −2..0: 235 · −5..−2: 26 · ≤ −5%: 4 |

## Participation — the advance/decline tally

Computed on the **same 1082-name population** as the breadth percentage, from the settled session: **809 advancing, 265 declining, 8 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+544**, ratio **3.05**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-38.69 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 41.31% |
| index ETFs above their 20-DMA | 80% (4 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 727.39 | +1.15% | 718.09 | 742.00 | 735.88 | **-1.97%** | 1.88% |
| QQQ | 677.90 | +1.57% | 648.34 | 678.13 | 687.14 | **-0.03%** | 2.62% |
| RSP | 215.04 | +1.16% | 214.81 | 216.24 | 210.39 | **-0.55%** | 1.53% |
| IWM | 266.81 | +0.71% | 268.01 | 273.09 | 280.09 | **-2.30%** | 1.90% |
| QQQE | 115.85 | +1.51% | 111.93 | 114.82 | 114.71 | **+0.90%** | 2.04% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -0.55%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **17.39** | 20.38 | -2.99 (-14.7%) | 2026-12-18 16:15:01 ET |
| VIX3M | **20.29** | 22.01 | -1.72 (-7.8%) | 2026-12-18 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-18 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8571** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 41.31% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8571 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -0.55%, RSP) |
| `index_below_20sma` | **false** | only 4 of 5 index ETFs are above their 20-DMA (80%) |

Payload: `daily-screens/2026-12-18/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Marine Shipping | 1 | 100.0% | +5.72% | +5.72% |
| Specialty Telecommunications | 2 | 100.0% | +4.68% | +4.68% |
| Computer Processing Hardware | 10 | 80.0% | +4.65% | +2.46% |
| Contract Drilling | 3 | 66.7% | +3.57% | +3.25% |
| Home Furnishings | 1 | 0.0% | +2.86% | +2.86% |
| Motor Vehicles | 9 | 55.6% | +2.78% | +2.13% |
| Food Distributors | 2 | 0.0% | +2.77% | +2.77% |
| Packaged Software | 61 | 59.0% | +2.77% | +2.20% |
| Information Technology Services | 15 | 46.7% | +2.63% | +2.13% |
| Cable/Satellite TV | 5 | 100.0% | +2.62% | +2.14% |
| Electronics Distributors | 1 | 100.0% | +2.27% | +2.27% |
| Data Processing Services | 8 | 50.0% | +2.22% | +1.89% |
| Oilfield Services/Equipment | 2 | 50.0% | +2.20% | +2.20% |
| Industrial Conglomerates | 1 | 0.0% | +2.08% | +2.08% |
| Aerospace & Defense | 29 | 69.0% | +2.07% | +1.72% |
| Food Retail | 1 | 100.0% | +2.05% | +2.05% |
| Restaurants | 10 | 50.0% | +2.04% | +1.66% |
| Oil & Gas Pipelines | 15 | 60.0% | +1.96% | +2.07% |
| Oil Refining/Marketing | 5 | 40.0% | +1.91% | +1.93% |
| Steel | 8 | 50.0% | +1.91% | +1.71% |
| Alternative Power Generation | 3 | 100.0% | +1.90% | +0.96% |
| Wireless Telecommunications | 14 | 71.4% | +1.89% | +1.63% |
| Telecommunications Equipment | 8 | 75.0% | +1.88% | +2.43% |
| Chemicals: Agricultural | 2 | 0.0% | +1.88% | +1.88% |
| Hotels/Resorts/Cruise lines | 9 | 33.3% | +1.85% | +1.05% |
| Electronics/Appliances | 1 | 100.0% | +1.84% | +1.84% |
| Electronics/Appliance Stores | 2 | 0.0% | +1.80% | +1.80% |
| Integrated Oil | 22 | 13.6% | +1.78% | +2.00% |
| Internet Retail | 8 | 62.5% | +1.69% | +1.68% |
| Medical Distributors | 3 | 0.0% | +1.64% | +1.46% |
| Internet Software/Services | 18 | 61.1% | +1.63% | +1.10% |
| Finance/Rental/Leasing | 15 | 46.7% | +1.58% | +1.36% |
| Hospital/Nursing Management | 3 | 100.0% | +1.57% | +1.36% |
| Oil & Gas Production | 5 | 0.0% | +1.57% | +2.02% |
| Industrial Specialties | 3 | 0.0% | +1.56% | +1.69% |
| Other Transportation | 3 | 33.3% | +1.47% | +1.53% |
| Discount Stores | 3 | 66.7% | +1.46% | +1.37% |
| Movies/Entertainment | 5 | 100.0% | +1.46% | +1.30% |
| Other Consumer Services | 3 | 66.7% | +1.44% | +0.55% |
| Apparel/Footwear Retail | 4 | 25.0% | +1.43% | +1.41% |
| Department Stores | 1 | 100.0% | +1.41% | +1.41% |
| Insurance Brokers/Services | 6 | 0.0% | +1.34% | +1.29% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +1.31% | +0.88% |
| Electrical Products | 9 | 100.0% | +1.25% | +1.55% |
| Pharmaceuticals: Generic | 1 | 100.0% | +1.22% | +1.22% |
| Specialty Stores | 15 | 26.7% | +1.18% | +1.38% |
| Airlines | 5 | 60.0% | +1.13% | +1.54% |
| Railroads | 5 | 0.0% | +1.08% | +1.13% |
| Financial Publishing/Services | 6 | 16.7% | +1.04% | +0.96% |
| Tools & Hardware | 3 | 0.0% | +0.98% | +0.71% |
| Medical/Nursing Services | 8 | 75.0% | +0.97% | +1.04% |
| Investment Managers | 34 | 35.3% | +0.96% | +0.92% |
| Investment Banks/Brokers | 24 | 50.0% | +0.96% | +0.98% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.95% | +0.95% |
| Drugstore Chains | 1 | 0.0% | +0.95% | +0.95% |
| Miscellaneous Commercial Services | 16 | 62.5% | +0.92% | +0.44% |
| Home Improvement Chains | 2 | 0.0% | +0.91% | +0.91% |
| Electronic Components | 4 | 100.0% | +0.90% | +1.05% |
| Household/Personal Care | 7 | 14.3% | +0.89% | +0.70% |
| Wholesale Distributors | 9 | 33.3% | +0.88% | +0.62% |
| Property/Casualty Insurance | 15 | 13.3% | +0.84% | +0.73% |
| Major Telecommunications | 2 | 50.0% | +0.81% | +0.81% |
| Food: Specialty/Candy | 7 | 14.3% | +0.81% | +0.78% |
| Industrial Machinery | 26 | 50.0% | +0.78% | +0.71% |
| Auto Parts: OEM | 5 | 40.0% | +0.75% | +0.85% |
| Casinos/Gaming | 4 | 75.0% | +0.72% | +0.59% |
| Trucking | 4 | 0.0% | +0.70% | +0.69% |
| Advertising/Marketing Services | 1 | 0.0% | +0.69% | +0.69% |
| Environmental Services | 5 | 0.0% | +0.67% | +0.51% |
| Chemicals: Major Diversified | 2 | 100.0% | +0.66% | +0.66% |
| Engineering & Construction | 8 | 62.5% | +0.65% | +0.85% |
| Computer Peripherals | 7 | 85.7% | +0.62% | +2.97% |
| Life/Health Insurance | 9 | 0.0% | +0.59% | +0.72% |
| Pulp & Paper | 3 | 0.0% | +0.57% | +0.56% |
| Electronic Equipment/Instruments | 6 | 83.3% | +0.56% | +0.77% |
| Multi-Line Insurance | 24 | 8.3% | +0.55% | +0.50% |
| Trucks/Construction/Farm Machinery | 5 | 20.0% | +0.50% | +0.34% |
| Broadcasting | 3 | 66.7% | +0.50% | +0.33% |
| Tobacco | 3 | 0.0% | +0.50% | +0.83% |
| Construction Materials | 6 | 16.7% | +0.43% | +0.39% |
| Major Banks | 85 | 16.5% | +0.40% | +0.29% |
| Electric Utilities | 42 | 23.8% | +0.39% | +0.36% |
| Containers/Packaging | 6 | 16.7% | +0.38% | +0.51% |
| Regional Banks | 28 | 14.3% | +0.36% | +0.32% |
| Semiconductors | 36 | 97.2% | +0.31% | +0.94% |
| Medical Specialties | 31 | 58.1% | +0.28% | +0.24% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | +0.28% | -0.02% |
| Beverages: Alcoholic | 6 | 0.0% | +0.26% | +0.50% |
| Air Freight/Couriers | 9 | 22.2% | +0.25% | +0.50% |
| Specialty Insurance | 1 | 0.0% | +0.24% | +0.24% |
| Real Estate Development | 3 | 0.0% | +0.23% | +0.13% |
| Managed Health Care | 6 | 33.3% | +0.23% | +0.29% |
| Other Metals/Minerals | 7 | 57.1% | +0.22% | -0.03% |
| Financial Conglomerates | 6 | 16.7% | +0.21% | +0.27% |
| Gas Distributors | 6 | 33.3% | +0.20% | +0.06% |
| Services to the Health Industry | 1 | 100.0% | +0.18% | +0.18% |
| Metal Fabrication | 2 | 100.0% | +0.14% | +0.14% |
| Chemicals: Specialty | 6 | 16.7% | +0.09% | +0.28% |
| Publishing: Newspapers | 3 | 66.7% | +0.08% | +0.08% |
| Electronic Production Equipment | 5 | 100.0% | +0.02% | +0.78% |
| Precious Metals | 13 | 30.8% | +0.01% | -0.20% |
| Real Estate Investment Trusts | 68 | 36.8% | -0.02% | -0.14% |
| Biotechnology | 16 | 56.2% | -0.20% | +0.00% |
| Commercial Printing/Forms | 1 | 0.0% | -0.20% | -0.20% |
| Water Utilities | 3 | 0.0% | -0.25% | +0.09% |
| Pharmaceuticals: Major | 34 | 32.4% | -0.47% | -0.23% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.65% | -0.65% |
| Apparel/Footwear | 4 | 0.0% | -0.67% | -0.07% |
| Recreational Products | 2 | 0.0% | -0.97% | -0.97% |
| Publishing: Books/Magazines | 1 | 0.0% | -1.32% | -1.32% |
| Food: Major Diversified | 2 | 0.0% | -1.43% | -1.43% |
| Building Products | 4 | 0.0% | -1.97% | +0.11% |
| Homebuilding | 6 | 0.0% | -2.24% | -2.23% |
| Pharmaceuticals: Other | 1 | 0.0% | -3.36% | -3.36% |

## Flags

- **NARROW divergence (-38.69 pp)** — only 41.31% of the 1,082-name $10B+ universe is above its 20-DMA while the index is up 1-2%. Participation confirms the up-day; it does not confirm the trend.
- **Every index ETF is at or below its 50-DMA except QQQE:** SPY -1.97%, IWM -2.30%, RSP -0.55%, QQQ -0.03%, QQQE +0.90%. `late_cycle` is false only because nothing is MORE than 6% above its 50-DMA — the intermediate trend is unrepaired.
- **Tier-A is 0 fresh / 2 extended.** ALAB had already moved +14.66% on its screen session and WOLF +36.69%; both are carried (`t1`, 2026-12-17) and carried rows measured -6.79% at T+5 against -2.06% for fresh ones.
- **The gap branch is empty on the cron-day bar:** `D_tv_gap_10pct` passed 0 names and `D_qullamaggie_ep_smallmid` passed 0 rows — no 10%+ gap-up name cleared the $50M prior-nine-session dollar-volume floor today. Both are verified complete (rows_passing == rows_kept == 0), not truncated.
- **Volatility source fallback:** the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart API (^VIX / ^VIX3M), both symbols from the same 16:15:01 ET session bar, one pull, `vix_stable: true`.
- **Universe:** 1,082 names — NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B; `totalCount` 1,082 = rows fetched, no truncation. This is a $10B+ universe, **not** the S&P 500.
- **Cross-reference:** the intraday counterpart is `daily-screens/2026-12-18/breadth-snapshot.md` (cron #10, 14:00 ET). Different quote times and a different universe rule — the two files are meant to differ, and the intraday read is not overwritten by this one.

## Method, source health & caveats

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on the **2026-12-18 settled bar** from the TradingView scanner, where `close` is the official 16:00 ET print. The CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-17**. Every row publishes `data_as_of` + `source`; the two are never blended.
- **Coverage asserted.** 12/12 branches were fetched as their own uncapped query and paged to completion — `rows_kept == rows_passing` on every branch (1,203 rows) → **1,236 distinct candidates**. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200).
- **Same-day prints.** The bridge `market-recap get_quotes` batch supplies today's official close for every book name, and that print is the close the tables use. A stale print would carry its own date, so it is visible rather than silently presented as today's move.
- **The valuation overlay is a label, not a filter.** 775 symbols → 159 `pass` / 519 `fail` / 97 `unknown`; nothing is dropped from the book for tripping a flag, and a missing earnings line is disclosed as `unknown`, never as a silent pass.
- **Per-stylist files** are split on the BUCKET name and written under the SLUG (`stockbee`, `qullamaggie`, `jeff_sun` → `jeff-sun.md`, `hernandez` → `ariel-hernandez.md`, `peoplewish`); every one of the five files has at least one row.
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
- **The breadth numbers are the cron day's settled close** (TradingView scanner post-close), while the screen metrics in the same document describe the previous session. The shibui T+1 breadth read is kept as a cross-check, not as the published number — the populations differ (1,082 TV names vs shibui's large-cap proxy).
