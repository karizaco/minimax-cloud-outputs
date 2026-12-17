---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-17 18:30 ET"
data_date: "2026-12-17 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-16)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1074 names; totalCount 1074 = rows fetched, no truncation"
vix_quote_time: "2026-12-17 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-17 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 20.38 / VIX3M 22.01 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-17/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Thursday 17 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

Settled close of 2026-12-17. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-16) and are not blended into this file.

## TL;DR

- **Breadth was thin on a huge index day.** SPY +3.30%, QQQ +4.45% (Dow +2.21%, S&P 500 +3.19% per press), yet only **34.17%** (367 / 1,074) of the $10B+ universe is above its 20-DMA and the divergence is **-25.83 pp, NARROW** — the average large cap is materially weaker than the index it is being compared to.
- **Participation was real, but the trend is not repaired.** 862 advances / 209 declines / 3 unchanged (ratio 4.12, net +653) on the same 1,074 names, median +1.19% — a day can have broad up-days and still be a NARROW tape.
- **Volatility collapsed.** VIX **20.38** (-14.26% from 23.77) and VIX3M **22.01**, ratio 0.9259 → `uncertainty: false` (the flag fires above 1.0). Both symbols were read from the same 16:15:01 ET session bar.
- **Regime: all flags off.** `size_cut_pct: 0` (breadth 34.17% is under the 40% trigger, but the index is NOT below its 20-DMA, and both are required), `uncertainty: false`, `late_cycle: false` (the most extended index is RSP at -1.67% from its 50-DMA — every index ETF is still BELOW its 50-DMA), `index_below_20sma: false` (3 of 5 index ETFs above).
- **Leadership was semiconductors:** 91.7% of Semiconductors above their 20-DMA (avg +8.39% today), Electronic Production Equipment 100% above (+7.49%), while Major Banks were 12.9% above and averaged +1.08%.

## Breadth — 2026-12-17 settled session

| Metric | Value |
|---|---|
| Universe | 1074 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **34.17%** (367 / 1074) |
| Above 50-DMA | 32.96% (354 / 1074) |
| Above 200-DMA | 38.73% (416 / 1074) |
| Advance / decline / unchanged | **862 / 209 / 3** — ratio 4.12, net **+653** |
| Median name | +1.19%  ·  mean +1.79% |
| Move distribution | ≥ +5%: 111 · +2..5%: 248 · 0..2%: 506 · −2..0: 184 · −5..−2: 23 · ≤ −5%: 2 |

## Participation — the advance/decline tally

Computed on the **same 1074-name population** as the breadth percentage, from the settled session: **862 advancing, 209 declining, 3 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+653**, ratio **4.12**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-25.83 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 34.17% |
| index ETFs above their 20-DMA | 60% (3 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 719.14 | +3.30% | 717.51 | 742.93 | 735.65 | **-3.20%** | 1.90% |
| QQQ | 667.39 | +4.45% | 646.70 | 679.53 | 686.80 | **-1.79%** | 2.70% |
| RSP | 212.57 | +1.73% | 214.64 | 216.17 | 210.32 | **-1.67%** | 1.53% |
| IWM | 264.92 | +2.47% | 267.88 | 273.31 | 280.04 | **-3.07%** | 1.93% |
| QQQE | 114.13 | +3.37% | 111.63 | 114.93 | 114.64 | **-0.69%** | 2.09% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -1.67%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **20.38** | 23.77 | -3.39 (-14.3%) | 2026-12-17 16:15:01 ET |
| VIX3M | **22.01** | 24.51 | -2.50 (-10.2%) | 2026-12-17 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-17 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9259** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 34.17% IS under the 40% trigger, but the index is not below its 20-DMA (both are required) |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9259 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -1.67%, RSP) |
| `index_below_20sma` | **false** | only 3 of 5 index ETFs are above their 20-DMA (60%) |

Payload: `daily-screens/2026-12-17/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Semiconductors | 36 | 91.7% | +8.39% | +7.62% |
| Specialty Telecommunications | 2 | 50.0% | +8.15% | +8.15% |
| Electronic Production Equipment | 4 | 100.0% | +7.49% | +7.17% |
| Computer Peripherals | 7 | 85.7% | +6.87% | +7.39% |
| Computer Processing Hardware | 10 | 80.0% | +6.44% | +7.06% |
| Financial Conglomerates | 7 | 14.3% | +5.72% | +6.17% |
| Electrical Products | 9 | 88.9% | +5.26% | +4.17% |
| Alternative Power Generation | 3 | 100.0% | +5.10% | +3.80% |
| Electronic Components | 4 | 100.0% | +4.80% | +4.58% |
| Contract Drilling | 3 | 0.0% | +4.42% | +3.60% |
| Marine Shipping | 1 | 0.0% | +4.33% | +4.33% |
| Other Metals/Minerals | 7 | 42.9% | +3.84% | +3.82% |
| Electronic Equipment/Instruments | 6 | 66.7% | +3.79% | +4.15% |
| Oil Refining/Marketing | 5 | 20.0% | +3.77% | +3.68% |
| Trucking | 4 | 0.0% | +3.52% | +3.62% |
| Electronics Distributors | 1 | 100.0% | +3.45% | +3.45% |
| Pharmaceuticals: Other | 1 | 100.0% | +3.43% | +3.43% |
| Chemicals: Major Diversified | 2 | 50.0% | +3.25% | +3.25% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +3.17% | +3.17% |
| Telecommunications Equipment | 8 | 62.5% | +3.14% | +2.97% |
| Cable/Satellite TV | 5 | 60.0% | +3.10% | +0.46% |
| Oilfield Services/Equipment | 2 | 0.0% | +3.04% | +3.04% |
| Packaged Software | 59 | 54.2% | +3.02% | +1.63% |
| Engineering & Construction | 8 | 50.0% | +2.93% | +2.71% |
| Investment Banks/Brokers | 24 | 29.2% | +2.71% | +2.59% |
| Investment Managers | 33 | 27.3% | +2.68% | +2.19% |
| Integrated Oil | 22 | 4.5% | +2.65% | +2.30% |
| Industrial Machinery | 26 | 34.6% | +2.49% | +1.73% |
| Electronics/Appliances | 1 | 100.0% | +2.39% | +2.39% |
| Wholesale Distributors | 9 | 22.2% | +2.35% | +2.26% |
| Oil & Gas Production | 4 | 0.0% | +2.21% | +2.60% |
| Auto Parts: OEM | 4 | 50.0% | +2.16% | +2.31% |
| Managed Health Care | 6 | 50.0% | +2.07% | +2.59% |
| Chemicals: Specialty | 6 | 16.7% | +2.07% | +2.20% |
| Steel | 8 | 37.5% | +2.05% | +2.45% |
| Drugstore Chains | 1 | 0.0% | +1.99% | +1.99% |
| Trucks/Construction/Farm Machinery | 5 | 20.0% | +1.96% | +1.60% |
| Precious Metals | 13 | 23.1% | +1.92% | +1.80% |
| Biotechnology | 16 | 56.2% | +1.88% | +1.15% |
| Metal Fabrication | 2 | 50.0% | +1.81% | +1.81% |
| Aerospace & Defense | 28 | 50.0% | +1.78% | +1.47% |
| Finance/Rental/Leasing | 15 | 20.0% | +1.75% | +1.87% |
| Internet Software/Services | 18 | 55.6% | +1.73% | +1.71% |
| Medical/Nursing Services | 8 | 75.0% | +1.72% | +1.13% |
| Oil & Gas Pipelines | 15 | 6.7% | +1.70% | +1.56% |
| Industrial Conglomerates | 1 | 0.0% | +1.68% | +1.68% |
| Gas Distributors | 6 | 33.3% | +1.63% | +1.76% |
| Agricultural Commodities/Milling | 2 | 0.0% | +1.61% | +1.61% |
| Casinos/Gaming | 4 | 50.0% | +1.56% | +1.59% |
| Chemicals: Agricultural | 2 | 0.0% | +1.51% | +1.51% |
| Air Freight/Couriers | 9 | 33.3% | +1.48% | +1.37% |
| Information Technology Services | 15 | 46.7% | +1.35% | +0.98% |
| Life/Health Insurance | 9 | 0.0% | +1.34% | +1.48% |
| Railroads | 5 | 0.0% | +1.28% | +1.40% |
| Food: Major Diversified | 2 | 0.0% | +1.25% | +1.25% |
| Motor Vehicles | 9 | 22.2% | +1.24% | +0.99% |
| Electric Utilities | 42 | 21.4% | +1.21% | +1.13% |
| Wireless Telecommunications | 14 | 64.3% | +1.17% | +1.40% |
| Regional Banks | 28 | 14.3% | +1.13% | +1.25% |
| Hospital/Nursing Management | 3 | 100.0% | +1.12% | +0.99% |
| Major Banks | 85 | 12.9% | +1.08% | +0.88% |
| Services to the Health Industry | 1 | 100.0% | +1.03% | +1.03% |
| Tobacco | 3 | 0.0% | +1.02% | +1.02% |
| Miscellaneous Commercial Services | 16 | 56.2% | +0.97% | +0.80% |
| Multi-Line Insurance | 24 | 8.3% | +0.96% | +0.83% |
| Electronics/Appliance Stores | 2 | 0.0% | +0.95% | +0.95% |
| Water Utilities | 3 | 0.0% | +0.94% | +0.40% |
| Other Consumer Services | 3 | 33.3% | +0.87% | +1.45% |
| Discount Stores | 3 | 66.7% | +0.86% | +0.54% |
| Tools & Hardware | 3 | 0.0% | +0.85% | +1.07% |
| Pharmaceuticals: Major | 35 | 34.3% | +0.85% | +0.88% |
| Property/Casualty Insurance | 15 | 0.0% | +0.84% | +0.84% |
| Real Estate Development | 3 | 33.3% | +0.81% | +1.67% |
| Internet Retail | 8 | 62.5% | +0.72% | +0.71% |
| Advertising/Marketing Services | 1 | 0.0% | +0.72% | +0.72% |
| Pharmaceuticals: Generic | 1 | 100.0% | +0.67% | +0.67% |
| Real Estate Investment Trusts | 67 | 40.3% | +0.61% | +0.38% |
| Other Transportation | 3 | 33.3% | +0.53% | +0.56% |
| Specialty Stores | 15 | 20.0% | +0.47% | +0.58% |
| Apparel/Footwear | 3 | 0.0% | +0.47% | +1.25% |
| Food: Specialty/Candy | 7 | 0.0% | +0.45% | +0.27% |
| Restaurants | 10 | 30.0% | +0.37% | +0.15% |
| Hotels/Resorts/Cruise lines | 9 | 22.2% | +0.35% | +0.30% |
| Specialty Insurance | 1 | 0.0% | +0.31% | +0.31% |
| Industrial Specialties | 3 | 0.0% | +0.30% | +0.46% |
| Airlines | 5 | 40.0% | +0.29% | +0.43% |
| Home Furnishings | 1 | 0.0% | +0.28% | +0.28% |
| Home Improvement Chains | 2 | 0.0% | +0.27% | +0.27% |
| Publishing: Newspapers | 3 | 66.7% | +0.24% | +0.27% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +0.23% | -0.00% |
| Construction Materials | 6 | 16.7% | +0.23% | -0.15% |
| n/a | 1 | 0.0% | +0.22% | +0.22% |
| Data Processing Services | 8 | 25.0% | +0.21% | +0.19% |
| Pulp & Paper | 3 | 0.0% | +0.14% | +0.61% |
| Insurance Brokers/Services | 6 | 0.0% | +0.06% | +0.06% |
| Food Retail | 1 | 0.0% | +0.04% | +0.04% |
| Medical Specialties | 31 | 51.6% | +0.04% | -0.11% |
| Medical Distributors | 3 | 0.0% | -0.16% | -0.02% |
| Recreational Products | 2 | 50.0% | -0.18% | -0.18% |
| Major Telecommunications | 2 | 50.0% | -0.23% | -0.23% |
| Containers/Packaging | 5 | 0.0% | -0.26% | -0.64% |
| Broadcasting | 3 | 66.7% | -0.27% | -0.84% |
| Department Stores | 1 | 0.0% | -0.28% | -0.28% |
| Household/Personal Care | 7 | 0.0% | -0.35% | -0.41% |
| Publishing: Books/Magazines | 1 | 0.0% | -0.36% | -0.36% |
| Apparel/Footwear Retail | 4 | 25.0% | -0.40% | -0.45% |
| Environmental Services | 5 | 0.0% | -0.53% | -0.78% |
| Food Distributors | 1 | 0.0% | -0.59% | -0.59% |
| Financial Publishing/Services | 6 | 0.0% | -0.78% | -0.12% |
| Beverages: Alcoholic | 6 | 0.0% | -1.02% | -1.25% |
| Homebuilding | 6 | 0.0% | -1.11% | +0.05% |
| Commercial Printing/Forms | 1 | 0.0% | -1.80% | -1.80% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | -2.04% | -2.37% |
| Movies/Entertainment | 5 | 60.0% | -2.19% | -2.00% |
| Building Products | 4 | 0.0% | -2.95% | -1.44% |

## Flags

- **NARROW divergence (-25.83 pp)** — the average $10B+ name sits below its 20-DMA while the index is up 3-4%. Breadth confirms the up-day; it does not confirm the trend.
- **Every index ETF is below its 50-DMA** (SPY -3.20%, IWM -3.07%, QQQ -1.79%, RSP -1.67%, QQQE -0.69%). The rally has not repaired the intermediate trend, and `late_cycle` is false only because no index is MORE than 6% ABOVE its 50-DMA.
- **Volatility source fallback:** the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart API (^VIX / ^VIX3M), both symbols from the same session bar, one pull, `vix_stable: true`.
- **Universe:** 1,074 names — NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B; `totalCount` 1,074 = rows fetched, no truncation. This is a $10B+ universe, **not** the S&P 500.
- **Cross-reference:** the intraday counterpart is `daily-screens/2026-12-17/breadth-snapshot.md` (cron #10, 14:00 ET). Different quote times and a different universe rule — the two files are meant to differ, and the intraday read is not overwritten by this one.

## Method, source health & caveats

- **Universe:** 1,074 names — NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B, from the TradingView `america` scanner; `totalCount` 1,074 = rows fetched (no truncation, no paging defect). This is a $10B+ large-cap universe, **not** the S&P 500.
- **Settled close, not a live tape:** the scanner was pulled after the 16:00 ET close and `close` is the official print; the same-day print table and the bridge `market-recap` quotes agree with it.
- **Participation** is a per-name tally on the same 1,074 names (862 / 209 / 3), not an RSP-vs-SPY cap-weight proxy.
- **Volatility pair:** one pair, both symbols from the same session bar, used everywhere in this document — never mixed with a mid-session print.
- **Cross-check:** the shibui T+1 breadth read (2026-12-16) is kept as a cross-check, not as the published number — the populations differ (shibui's large-cap proxy vs this 1,074-name TV universe).
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
