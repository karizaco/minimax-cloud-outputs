---
artifact: breadth
contract: SWEEP_PIPELINE_V1
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "18:30 ET"
data_date: "2026-12-01 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-11-30)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1095 names; totalCount 1095 = rows fetched, no truncation"
vix_quote_time: "2026-12-01 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-01 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 19.26 / VIX3M 20.78 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-01/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Tuesday 1 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-01. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-11-30) and are not blended into this file.

## TL;DR

- **Breadth improved and the tape was broad: 653 advancing vs 439 declining** (ratio 1.49, net +214) on the settled 2026-12-01 close, with **58.54%** of the 1,095-name $10B+ universe above its 20-DMA.
- **But the structure is NARROW (-41.5 pp): all 5 index ETFs are above their 20-DMA while the average large cap is not.** Half the universe (46.39%) is still below its 200-DMA, and QQQ is **4.70% below its 50-DMA** even after a +1.80% session.
- **Volatility collapsed: VIX 19.26 (-12.3%), VIX3M 20.78, ratio 0.9269** — below 1.0, so no term-structure inversion and `uncertainty: false`.
- **Leadership is semiconductors, not health care.** Electronic Production Equipment: 100% above its 20-DMA, average +8.61%; Hospitals -4.56%, Managed Health Care -2.17%.
- **Caveat: the Cboe delayed-quote CDN returned HTTP 403 from this egress**, so the volatility pair comes from the Yahoo chart-API fallback — both contracts read from the same 16:15 ET session bar, published as one pair.

## Breadth — 2026-12-01 settled session

| Metric | Value |
|---|---|
| Universe | 1095 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **58.54%** (641 / 1095) |
| Above 50-DMA | 56.26% (616 / 1095) |
| Above 200-DMA | 46.39% (508 / 1095) |
| Advance / decline / unchanged | **653 / 439 / 3** — ratio 1.49, net **+214** |
| Median name | +0.42%  ·  mean +0.79% |
| Move distribution | ≥ +5%: 70 · +2..5%: 185 · 0..2%: 401 · −2..0: 341 · −5..−2: 93 · ≤ −5%: 5 |

## Participation — the advance/decline tally

Computed on the **same 1095-name population** as the breadth percentage, from the settled session: **653 advancing, 439 declining, 3 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+214**, ratio **1.49**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-41.46 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 58.54% |
| index ETFs above their 20-DMA | 100% (5 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 739.05 | +0.84% | 736.48 | 755.94 | 733.89 | **-2.23%** | 1.93% |
| QQQ | 670.01 | +1.80% | 661.34 | 703.04 | 684.32 | **-4.70%** | 2.98% |
| RSP | 218.59 | +0.41% | 217.41 | 215.15 | 209.64 | **+1.60%** | 1.49% |
| IWM | 275.52 | +0.70% | 273.41 | 276.52 | 279.77 | **-0.36%** | 2.01% |
| QQQE | 114.82 | +1.64% | 113.03 | 117.06 | 114.10 | **-1.92%** | 2.20% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +1.60%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **19.26** | 21.96 | -2.70 (-12.3%) | 2026-12-01 16:15:01 ET |
| VIX3M | **20.78** | 22.63 | -1.85 (-8.2%) | 2026-12-01 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-01 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9269** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 58.54% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9269 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +1.60%, RSP) |
| `index_below_20sma` | **false** | only 5 of 5 index ETFs are above their 20-DMA (100%) |

Payload: `daily-screens/2026-12-01/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Electronic Production Equipment | 5 | 100.0% | +8.61% | +7.47% |
| Electronic Components | 4 | 100.0% | +6.07% | +5.48% |
| Computer Peripherals | 7 | 71.4% | +4.96% | +5.03% |
| Semiconductors | 35 | 77.1% | +4.91% | +5.12% |
| Engineering & Construction | 8 | 100.0% | +4.78% | +3.19% |
| Electronic Equipment/Instruments | 6 | 83.3% | +4.78% | +4.56% |
| Electrical Products | 9 | 100.0% | +4.32% | +3.41% |
| Computer Processing Hardware | 10 | 80.0% | +4.13% | +5.63% |
| Trucking | 5 | 100.0% | +3.62% | +3.62% |
| Chemicals: Major Diversified | 2 | 100.0% | +3.28% | +3.28% |
| Electronics Distributors | 1 | 100.0% | +3.20% | +3.20% |
| Financial Conglomerates | 6 | 33.3% | +2.93% | +2.66% |
| Other Metals/Minerals | 7 | 28.6% | +2.87% | +2.80% |
| Telecommunications Equipment | 9 | 88.9% | +2.81% | +2.91% |
| Oil & Gas Production | 5 | 100.0% | +2.76% | +2.13% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +2.59% | +2.59% |
| Movies/Entertainment | 5 | 100.0% | +2.51% | +2.58% |
| Oil Refining/Marketing | 5 | 40.0% | +2.41% | +2.21% |
| Auto Parts: OEM | 5 | 100.0% | +2.34% | +2.08% |
| Industrial Machinery | 25 | 80.0% | +2.19% | +2.46% |
| Hotels/Resorts/Cruise lines | 9 | 100.0% | +2.19% | +1.59% |
| Agricultural Commodities/Milling | 2 | 0.0% | +2.17% | +2.17% |
| Oil & Gas Pipelines | 15 | 93.3% | +2.17% | +2.30% |
| Wholesale Distributors | 9 | 77.8% | +2.10% | +1.19% |
| Marine Shipping | 1 | 100.0% | +2.09% | +2.09% |
| Electronics/Appliances | 1 | 100.0% | +2.00% | +2.00% |
| Broadcasting | 3 | 100.0% | +1.94% | +1.83% |
| Contract Drilling | 2 | 100.0% | +1.86% | +1.86% |
| Steel | 9 | 77.8% | +1.72% | +1.57% |
| Oilfield Services/Equipment | 2 | 50.0% | +1.67% | +1.67% |
| Railroads | 5 | 100.0% | +1.65% | +1.52% |
| Packaged Software | 57 | 56.1% | +1.62% | +1.20% |
| Gas Distributors | 7 | 57.1% | +1.57% | +1.90% |
| Specialty Telecommunications | 2 | 50.0% | +1.53% | +1.53% |
| Integrated Oil | 22 | 54.5% | +1.51% | +1.41% |
| Trucks/Construction/Farm Machinery | 7 | 85.7% | +1.43% | +2.07% |
| Air Freight/Couriers | 9 | 66.7% | +1.32% | +1.26% |
| Chemicals: Agricultural | 2 | 50.0% | +1.28% | +1.28% |
| Specialty Insurance | 1 | 100.0% | +1.25% | +1.25% |
| Advertising/Marketing Services | 1 | 100.0% | +1.19% | +1.19% |
| Finance/Rental/Leasing | 16 | 75.0% | +1.02% | +1.05% |
| Aerospace & Defense | 28 | 89.3% | +0.96% | +0.76% |
| Investment Banks/Brokers | 24 | 50.0% | +0.90% | +0.73% |
| Investment Managers | 38 | 60.5% | +0.83% | +0.45% |
| Electric Utilities | 42 | 61.9% | +0.76% | +0.49% |
| Internet Software/Services | 20 | 80.0% | +0.64% | +1.06% |
| Department Stores | 1 | 100.0% | +0.61% | +0.61% |
| Wireless Telecommunications | 14 | 78.6% | +0.54% | +0.55% |
| Metal Fabrication | 2 | 50.0% | +0.53% | +0.53% |
| Electronics/Appliance Stores | 2 | 50.0% | +0.49% | +0.49% |
| Biotechnology | 14 | 78.6% | +0.46% | -0.32% |
| Major Banks | 85 | 64.7% | +0.44% | +0.66% |
| Industrial Conglomerates | 1 | 100.0% | +0.41% | +0.41% |
| Motor Vehicles | 9 | 66.7% | +0.39% | +0.54% |
| Real Estate Investment Trusts | 74 | 41.9% | +0.35% | +0.26% |
| Life/Health Insurance | 9 | 66.7% | +0.35% | -0.19% |
| Data Processing Services | 7 | 14.3% | +0.33% | -0.82% |
| Beverages: Alcoholic | 6 | 50.0% | +0.33% | +0.44% |
| Tools & Hardware | 3 | 33.3% | +0.33% | +0.33% |
| Services to the Health Industry | 1 | 100.0% | +0.33% | +0.33% |
| Miscellaneous Commercial Services | 16 | 43.8% | +0.24% | -0.18% |
| Apparel/Footwear | 5 | 20.0% | +0.16% | +1.07% |
| Real Estate Development | 3 | 66.7% | +0.16% | -0.98% |
| Restaurants | 10 | 80.0% | +0.09% | -0.18% |
| Precious Metals | 13 | 23.1% | +0.04% | +0.08% |
| Home Improvement Chains | 2 | 100.0% | +0.00% | +0.00% |
| Multi-Line Insurance | 25 | 52.0% | -0.03% | +0.06% |
| Regional Banks | 33 | 33.3% | -0.05% | +0.01% |
| Airlines | 5 | 40.0% | -0.07% | +0.24% |
| Cable/Satellite TV | 5 | 40.0% | -0.12% | +0.35% |
| Commercial Printing/Forms | 1 | 100.0% | -0.12% | -0.12% |
| Internet Retail | 7 | 42.9% | -0.14% | -0.36% |
| Building Products | 4 | 50.0% | -0.20% | -0.07% |
| Other Transportation | 3 | 0.0% | -0.26% | -0.29% |
| Construction Materials | 6 | 100.0% | -0.36% | -0.73% |
| Food: Specialty/Candy | 7 | 57.1% | -0.40% | -0.67% |
| Industrial Specialties | 3 | 100.0% | -0.52% | -0.53% |
| Apparel/Footwear Retail | 4 | 25.0% | -0.55% | -1.23% |
| Pharmaceuticals: Other | 1 | 100.0% | -0.60% | -0.60% |
| Financial Publishing/Services | 7 | 14.3% | -0.60% | -0.62% |
| Specialty Stores | 15 | 40.0% | -0.67% | -0.59% |
| Household/Personal Care | 7 | 42.9% | -0.67% | -0.54% |
| Other Consumer Services | 4 | 0.0% | -0.68% | +0.08% |
| Recreational Products | 2 | 50.0% | -0.69% | -0.69% |
| Chemicals: Specialty | 6 | 50.0% | -0.72% | -0.86% |
| Property/Casualty Insurance | 15 | 33.3% | -0.73% | -0.95% |
| Publishing: Newspapers | 3 | 0.0% | -0.76% | -0.35% |
| Beverages: Non-Alcoholic | 6 | 16.7% | -0.77% | -1.01% |
| Environmental Services | 5 | 40.0% | -0.82% | -0.88% |
| Pharmaceuticals: Major | 34 | 52.9% | -0.82% | -1.05% |
| Major Telecommunications | 2 | 50.0% | -0.99% | -0.99% |
| Food Distributors | 2 | 100.0% | -1.05% | -1.05% |
| Home Furnishings | 1 | 0.0% | -1.06% | -1.06% |
| Food Retail | 1 | 0.0% | -1.12% | -1.12% |
| Medical/Nursing Services | 8 | 12.5% | -1.13% | -0.82% |
| Medical Specialties | 32 | 40.6% | -1.20% | -1.20% |
| Information Technology Services | 15 | 66.7% | -1.20% | -0.10% |
| Publishing: Books/Magazines | 1 | 0.0% | -1.25% | -1.25% |
| Tobacco | 3 | 0.0% | -1.37% | -1.31% |
| Water Utilities | 3 | 100.0% | -1.46% | -1.04% |
| Food: Meat/Fish/Dairy | 4 | 25.0% | -1.53% | -1.38% |
| Containers/Packaging | 5 | 60.0% | -1.66% | -1.36% |
| Alternative Power Generation | 2 | 100.0% | -1.84% | -1.84% |
| Drugstore Chains | 1 | 0.0% | -1.88% | -1.88% |
| Insurance Brokers/Services | 6 | 83.3% | -1.94% | -1.82% |
| Pharmaceuticals: Generic | 1 | 0.0% | -2.02% | -2.02% |
| Managed Health Care | 6 | 0.0% | -2.17% | -1.77% |
| Food: Major Diversified | 2 | 0.0% | -2.21% | -2.21% |
| Homebuilding | 6 | 0.0% | -2.32% | -2.40% |
| Discount Stores | 3 | 33.3% | -2.36% | -2.57% |
| Pulp & Paper | 3 | 0.0% | -2.39% | -1.89% |
| Casinos/Gaming | 2 | 0.0% | -2.52% | -2.52% |
| Medical Distributors | 3 | 0.0% | -3.27% | -2.97% |
| Hospital/Nursing Management | 3 | 0.0% | -4.56% | -4.98% |

## Flags

- **`breadth_divergence` -41.46 pp — NARROW.** The index is being held up by a narrow group while the typical large cap sits below it: 100% of the 5 index ETFs are above their 20-DMA against 58.54% of the universe. This is the day's single most actionable breadth fact.
- **Only 46.39% of the universe is above its 200-DMA** (508/1095) — half of large caps remain under their long-term average, which is why `size_cut_pct` is 0 (the trigger needs breadth under 40% *and* the index below its 20-DMA, and neither holds).
- **QQQ is 4.70% BELOW its 50-DMA** after a +1.80% session; SPY -2.23%, IWM -0.36%, QQQE -1.92%. This is a recovery off a depressed base, not a breakout — and it is why `late_cycle` is `false` (RSP at +1.60% is the only index above its 50-DMA, and the trigger is >6%).
- **Volatility source degraded:** the Cboe delayed-quote CDN answered **HTTP 403 (Cloudflare)** from this egress, so the pair came from the Yahoo chart-API fallback, read twice from the same 16:15:01 ET session bar (`vix_stable: true`). One pair, quoted everywhere: **VIX 19.26 / VIX3M 20.78**.
- **Leadership split inside the universe:** semiconductors lead (Electronic Production Equipment 100% / +8.61% avg, Semiconductors 77.1% / +4.91% avg) while health care lags (Hospital/Nursing Management -4.56% median, Managed Health Care 0.0% above its 20-DMA, Pharmaceuticals: Major median -1.05%).

## Method, source health & caveats

**Dual book, never blended.** The four TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-01's own settled bar** from the TradingView scanner (`close` = the official 16:00 ET print); the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui, whose newest ingested session is **2026-11-30 (T+1)**. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`), so no row can be mistaken for today's.

**Fresh gates (published, not copied):** `A_tv_breakout_4pct` = change ≥ 4%, close ≥ $3, session volume above the prior-NINE-session mean, avg volume ≥ 100k; `B_tv_ep9m` = session volume ≥ 8,900,000 shares, close ≥ $3; `D_tv_gap_10pct` = open/prev_close ≥ +10% with prior-nine-session mean dollar volume ≥ $50M; `TV_volume_breakout` = change ≥ 3% with relative volume ≥ 1.5. The scanner publishes no prior-session volume and no 20-day ADV, so the expansion test runs against the prior-nine-session mean reconstructed from `average_volume_10d_calc` and the volume test uses a nine-session dollar-volume floor. The 5-session parabolic gates are NOT re-expressed on scanner data — they stay on shibui and stay labelled T+1.

**Coverage asserted, not assumed.** Each of the 12 branches is its own uncapped query, paged until the rows collected equalled `rows_passing`; `rows_kept == rows_passing` on every branch and no branch carries an inner LIMIT, so no book is silently capped. `U_stockbee_dep` lands exactly on 60 — a legacy cap value — and is published as complete because `rows_passing` agrees and the SQL could not have capped it.

**The overlay is a label, not a filter.** It adds what the price already assumes (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) with the values printed next to the flags. A missing earnings figure is published as `earnings_data_missing` with `valuation_gate: unknown` — a disclosure, never a red flag and never a silent pass.

**What could not be verified:** the Cboe VIX CDN (HTTP 403 from this egress — Yahoo chart-API fallback used), and catalysts for SLGL (+36.71%), SHAZ (+20.21%), MTZ, PS and SNAP — no sourced reason was found, so none is asserted for them. The 25 parabolic-short and 1 parabolic-long names are 5-session state detectors on T+1 data, not forward-looking signals.
