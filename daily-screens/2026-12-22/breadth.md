---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-22 18:30 ET"
data_date: "2026-12-22 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-21)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1088 names; totalCount 1088 = rows fetched, no truncation"
vix_quote_time: "2026-12-22 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-22 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 17.35 / VIX3M 20.13 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-22/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Tuesday 22 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

Settled close of 2026-12-22. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-21) and are not blended into this file.

## TL;DR

- **The four-day winning streak is over, and the index held up better than the average stock.** The S&P 500 **-0.42%** to 7,318.07, the Nasdaq Composite **-1.08%** to 24,745.98, the Dow **-0.04%** to 49,781.23 and the Russell 2000 **-0.70%** to 2,676.88 (AP / portfolio-terminal, 2026-12-22). The cause is the House's **Export Controls Modernization Act of 2026** (passed 331-0 on Monday evening): the Philadelphia Semiconductor Index fell **-4.57%**, Nvidia extended losses after a S&P Global Ratings cut to AA-, and the S&P's information-technology sector lost 2.6%.
- **Participation was still positive.** 602 advancing / 470 declining / 16 unchanged on the same 1,088 names (ratio 1.28, net **+132**), median +0.14%, mean -0.11%. A day can have a positive up/down tally and still be a NARROW trend tape.
- **The trend remains unrepaired.** Only **44.76%** (487 / 1,088) of the $10B+ universe is above its own 20-DMA (39.98% above the 50-DMA, 42.37% above the 200-DMA), and the divergence is **-15.24 pp, NARROW** — a shade better than Monday's -16.26 pp, the band has not flipped. Every one of the five index ETFs is **below its 50-DMA** (IWM -2.58%, SPY -1.54%, QQQ -0.88%, RSP -0.82%, QQQE -0.32%).
- **Volatility ticked up, not up a lot.** VIX **17.35** (+2.06% from 17.00) and VIX3M **20.13** (+1.2%), ratio **0.8619** → `uncertainty: false` (the flag fires above 1.0). Both symbols came from the same 16:15:01 ET session bar.
- **Regime: every flag off, but for a weak reason.** `size_cut_pct: 0` (breadth 44.76% is not under the 40% trigger), `uncertainty: false`, `late_cycle: false` (no index ETF is > 6% above its 50-DMA; the extreme is RSP at **-0.82%** — every one is below), `index_below_20sma: false` (3 of 5 index ETFs above their 20-DMA).
- **Leadership was bitcoin and energy against chips.** Strategy **+6.09%** with STRD +8.18% / STRK +6.43% as bitcoin cleared $48,000; EXE +4.96%, RRC +4.59%, EQT +4.42% in gas. Against that: CDNS -13.86%, SNPS -10.68%, COHR -12.62%, and Semiconductors averaged **-4.05%**.

## Breadth — 2026-12-22 settled session

| Metric | Value |
|---|---|
| Universe | 1088 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **44.76%** (487 / 1088) |
| Above 50-DMA | 39.98% (435 / 1088) |
| Above 200-DMA | 42.37% (461 / 1088) |
| Advance / decline / unchanged | **602 / 470 / 16** — ratio 1.28, net **+132** |
| Median name | +0.14%  ·  mean -0.11% |
| Move distribution | ≥ +5%: 4 · +2..5%: 50 · 0..2%: 564 · −2..0: 368 · −5..−2: 69 · ≤ −5%: 33 |

## Participation — the advance/decline tally

Computed on the **same 1088-name population** as the breadth percentage, from the settled session: **602 advancing, 470 declining, 16 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+132**, ratio **1.28**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-15.24 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 44.76% |
| index ETFs above their 20-DMA | 60% (3 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 728.70 | -0.38% | 720.49 | 740.07 | 736.43 | **-1.54%** | 1.74% |
| QQQ | 669.19 | -1.30% | 652.73 | 675.13 | 687.84 | **-0.88%** | 2.53% |
| RSP | 214.52 | -0.13% | 215.26 | 216.30 | 210.55 | **-0.82%** | 1.41% |
| IWM | 265.58 | -0.75% | 268.55 | 272.62 | 280.24 | **-2.58%** | 1.78% |
| QQQE | 114.20 | -1.35% | 112.62 | 114.56 | 114.83 | **-0.32%** | 2.01% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -0.82%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **17.35** | 17.0 | +0.35 (+2.1%) | 2026-12-22 16:15:01 ET |
| VIX3M | **20.13** | 19.89 | +0.24 (+1.2%) | 2026-12-22 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-22 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8619** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 44.76% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8619 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -0.82%, RSP) |
| `index_below_20sma` | **false** | only 3 of 5 index ETFs are above their 20-DMA (60%) |

Payload: `daily-screens/2026-12-22/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Marine Shipping | 1 | 100.0% | +4.26% | +4.26% |
| Financial Conglomerates | 6 | 66.7% | +3.97% | +3.91% |
| Pharmaceuticals: Generic | 1 | 100.0% | +2.92% | +2.92% |
| Real Estate Development | 3 | 66.7% | +2.85% | +2.32% |
| Oil & Gas Production | 5 | 40.0% | +2.59% | +2.17% |
| Medical Distributors | 3 | 100.0% | +2.20% | +2.00% |
| Integrated Oil | 22 | 59.1% | +2.19% | +1.96% |
| Hospital/Nursing Management | 3 | 100.0% | +1.93% | +1.64% |
| Department Stores | 1 | 100.0% | +1.81% | +1.81% |
| Advertising/Marketing Services | 1 | 0.0% | +1.78% | +1.78% |
| Broadcasting | 3 | 100.0% | +1.69% | +1.88% |
| Oil Refining/Marketing | 5 | 100.0% | +1.31% | +1.31% |
| Food Retail | 1 | 100.0% | +1.25% | +1.25% |
| Movies/Entertainment | 5 | 100.0% | +1.15% | +1.09% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +1.14% | +0.84% |
| Discount Stores | 2 | 50.0% | +1.06% | +1.06% |
| Financial Publishing/Services | 6 | 33.3% | +1.01% | +1.03% |
| Data Processing Services | 8 | 50.0% | +0.99% | +0.94% |
| Commercial Printing/Forms | 1 | 100.0% | +0.99% | +0.99% |
| Recreational Products | 2 | 0.0% | +0.95% | +0.95% |
| Food: Specialty/Candy | 7 | 14.3% | +0.92% | +1.16% |
| Tobacco | 3 | 0.0% | +0.91% | +0.97% |
| Electronics/Appliance Stores | 2 | 0.0% | +0.90% | +0.90% |
| Air Freight/Couriers | 9 | 44.4% | +0.84% | +0.74% |
| Environmental Services | 5 | 0.0% | +0.84% | +0.96% |
| Restaurants | 10 | 60.0% | +0.82% | +0.77% |
| Construction Materials | 6 | 33.3% | +0.82% | +0.18% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.80% | +0.80% |
| Pharmaceuticals: Other | 1 | 0.0% | +0.75% | +0.75% |
| Cable/Satellite TV | 5 | 100.0% | +0.67% | +0.44% |
| Railroads | 5 | 0.0% | +0.66% | +0.75% |
| Home Improvement Chains | 2 | 0.0% | +0.66% | +0.66% |
| Other Consumer Services | 4 | 75.0% | +0.64% | +1.03% |
| Food: Major Diversified | 2 | 0.0% | +0.63% | +0.63% |
| Agricultural Commodities/Milling | 2 | 0.0% | +0.57% | +0.57% |
| Property/Casualty Insurance | 15 | 13.3% | +0.56% | +1.05% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | +0.55% | +0.43% |
| Trucks/Construction/Farm Machinery | 6 | 50.0% | +0.55% | +0.77% |
| Oilfield Services/Equipment | 2 | 50.0% | +0.55% | +0.55% |
| Oil & Gas Pipelines | 15 | 86.7% | +0.54% | +0.48% |
| Wireless Telecommunications | 14 | 78.6% | +0.53% | +0.46% |
| Tools & Hardware | 3 | 0.0% | +0.51% | +0.59% |
| Real Estate Investment Trusts | 74 | 56.8% | +0.48% | +0.43% |
| Publishing: Newspapers | 3 | 100.0% | +0.48% | +0.42% |
| Gas Distributors | 6 | 33.3% | +0.45% | +0.46% |
| Internet Retail | 8 | 75.0% | +0.45% | +0.85% |
| Electric Utilities | 42 | 26.2% | +0.44% | +0.61% |
| Food Distributors | 2 | 0.0% | +0.43% | +0.43% |
| Steel | 9 | 77.8% | +0.42% | +0.97% |
| Services to the Health Industry | 1 | 100.0% | +0.42% | +0.42% |
| Containers/Packaging | 5 | 0.0% | +0.41% | +0.03% |
| Alternative Power Generation | 3 | 100.0% | +0.40% | -0.15% |
| Multi-Line Insurance | 24 | 12.5% | +0.39% | +0.37% |
| Internet Software/Services | 19 | 68.4% | +0.38% | +0.67% |
| Homebuilding | 6 | 0.0% | +0.36% | +0.25% |
| Apparel/Footwear | 4 | 0.0% | +0.32% | +0.06% |
| Water Utilities | 3 | 0.0% | +0.32% | +1.15% |
| Specialty Stores | 15 | 33.3% | +0.32% | +0.46% |
| Miscellaneous Commercial Services | 17 | 70.6% | +0.27% | +0.34% |
| Industrial Specialties | 3 | 0.0% | +0.25% | +0.32% |
| Other Transportation | 3 | 0.0% | +0.22% | +0.00% |
| Regional Banks | 28 | 17.9% | +0.20% | +0.16% |
| Medical Specialties | 31 | 64.5% | +0.18% | +0.12% |
| Insurance Brokers/Services | 6 | 0.0% | +0.17% | +0.22% |
| Trucking | 4 | 0.0% | +0.15% | +0.07% |
| Information Technology Services | 15 | 53.3% | +0.15% | -0.15% |
| Auto Parts: OEM | 4 | 25.0% | +0.13% | +0.13% |
| Investment Banks/Brokers | 24 | 37.5% | +0.12% | +0.20% |
| Finance/Rental/Leasing | 15 | 73.3% | +0.08% | +0.12% |
| Drugstore Chains | 1 | 0.0% | +0.08% | +0.08% |
| Major Telecommunications | 2 | 50.0% | +0.06% | +0.06% |
| Pharmaceuticals: Major | 34 | 26.5% | +0.05% | +0.27% |
| Building Products | 4 | 0.0% | +0.02% | +0.08% |
| Beverages: Alcoholic | 6 | 0.0% | +0.01% | +0.04% |
| Chemicals: Specialty | 6 | 16.7% | -0.03% | -0.11% |
| Household/Personal Care | 7 | 14.3% | -0.08% | +0.21% |
| Apparel/Footwear Retail | 4 | 0.0% | -0.11% | -0.21% |
| Chemicals: Agricultural | 2 | 50.0% | -0.13% | -0.13% |
| Major Banks | 85 | 11.8% | -0.15% | -0.20% |
| Pulp & Paper | 3 | 0.0% | -0.16% | -0.13% |
| Investment Managers | 34 | 29.4% | -0.20% | -0.04% |
| Industrial Conglomerates | 1 | 0.0% | -0.21% | -0.21% |
| Metal Fabrication | 2 | 50.0% | -0.25% | -0.25% |
| Contract Drilling | 3 | 66.7% | -0.26% | -0.69% |
| Life/Health Insurance | 9 | 11.1% | -0.29% | -0.10% |
| Specialty Insurance | 1 | 0.0% | -0.31% | -0.31% |
| Medical/Nursing Services | 8 | 62.5% | -0.31% | -0.10% |
| Casinos/Gaming | 4 | 75.0% | -0.36% | +0.00% |
| Motor Vehicles | 9 | 88.9% | -0.40% | +0.16% |
| Biotechnology | 16 | 37.5% | -0.47% | -0.67% |
| Hotels/Resorts/Cruise lines | 9 | 33.3% | -0.50% | -0.18% |
| Aerospace & Defense | 29 | 79.3% | -0.64% | -0.25% |
| Precious Metals | 13 | 7.7% | -0.67% | -0.40% |
| Telecommunications Equipment | 8 | 75.0% | -0.83% | -0.21% |
| Wholesale Distributors | 9 | 22.2% | -0.83% | -0.52% |
| Managed Health Care | 6 | 66.7% | -0.92% | -0.62% |
| Airlines | 5 | 60.0% | -0.99% | -1.41% |
| Engineering & Construction | 8 | 75.0% | -1.00% | -0.48% |
| Packaged Software | 61 | 59.0% | -1.10% | +0.00% |
| Industrial Machinery | 26 | 38.5% | -1.19% | -0.33% |
| Home Furnishings | 1 | 0.0% | -1.24% | -1.24% |
| Other Metals/Minerals | 7 | 42.9% | -1.59% | -1.02% |
| Chemicals: Major Diversified | 2 | 50.0% | -1.61% | -1.61% |
| Computer Processing Hardware | 10 | 100.0% | -1.81% | -1.24% |
| Electronics Distributors | 1 | 100.0% | -1.82% | -1.82% |
| Computer Peripherals | 7 | 85.7% | -1.97% | -1.89% |
| Electronic Equipment/Instruments | 5 | 60.0% | -2.12% | -1.40% |
| Electrical Products | 9 | 77.8% | -2.71% | -2.25% |
| Electronic Components | 4 | 75.0% | -3.73% | -2.91% |
| Semiconductors | 36 | 69.4% | -4.05% | -4.05% |
| Electronic Production Equipment | 5 | 60.0% | -4.51% | -3.41% |
| Specialty Telecommunications | 2 | 100.0% | -4.60% | -4.60% |
| Electronics/Appliances | 1 | 0.0% | -6.95% | -6.95% |

## Flags

- **NARROW divergence (-15.24 pp)** — only 44.76% of the 1,088-name $10B+ universe is above its 20-DMA while the index fell less than the average stock. Better than Monday's -16.26 pp, but the band has not flipped.
- **Every index ETF is BELOW its 50-DMA:** SPY -1.54%, IWM -2.58%, QQQ -0.88%, RSP -0.82%, QQQE -0.32%. `late_cycle` is false only because nothing is MORE than 6% above its 50-DMA — the index posture is uniformly weak.
- **Tier-A is 0 fresh / 4 extended**, and three of the four closed red today (ONDS -8.54%, ASTS -8.25%, XE -5.29%). ASTS had already moved +16.75% on its screen session and ONDS +38.44% over five sessions; RBLX is carried (`t1`, 2026-12-21) and carried rows measured -6.79% at T+5 against -2.06% for fresh ones.
- **The 10% gap branch is EMPTY on the cron-day bar:** `D_tv_gap_10pct` passed **0** names (against 27 4%-breakouts, 165 EP9M names and 29 volume breakouts). Verified complete (rows_passing == rows_kept == 0), not truncated — on an export-control shock day, no name opened +10% with a $50M prior-nine-session dollar-volume floor behind it.
- **A single industry carried the drawdown:** Semiconductors averaged **-4.05%** across 36 names and Electronic Production Equipment -4.51%, against a market median of +0.14%. The index loss was concentrated, not broad.
- **Volatility source fallback:** the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart API (^VIX / ^VIX3M), both symbols from the same 16:15:01 ET session bar, 1 pull, `vix_stable: true`.
- **Universe:** 1,088 names — NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B; `totalCount` 1,088 = rows fetched, no truncation. This is a $10B+ universe, **not** the S&P 500.
- **Cross-reference:** the intraday counterpart is `daily-screens/2026-12-22/breadth-snapshot.md` (cron #10, 14:00 ET). Different quote times and a different universe rule — the two files are meant to differ, and the intraday read is not overwritten by this one.

## Method, source health & caveats

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on the **2026-12-22 settled bar** from the TradingView scanner, where `close` is the official 16:00 ET print. The CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-21**. Every row publishes `data_as_of` + `source`; the two are never blended.
- **Coverage asserted.** 12/12 T+1 branches were fetched as their own uncapped query and paged to completion — `rows_kept == rows_passing` on every branch (823 rows) → **710 distinct candidates** (201 fresh / 682 in the T+1 book / 173 in both). The four fresh branches returned 27 / 165 / 0 / 29 names. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200).
- **Same-day prints.** The bridge `market-recap get_quotes` batch supplies today's official close for every book name, and that print is the close the tables use. A stale print would carry its own date, so it is visible rather than silently presented as today's move.
- **The valuation overlay is a label, not a filter.** 545 symbols → 109 `pass` / 365 `fail` / 71 `unknown`; nothing is dropped from the book for tripping a flag, and a missing earnings line is disclosed as `unknown`, never as a silent pass.
- **Per-stylist files** are split on the BUCKET name and written under the SLUG (`stockbee`, `qullamaggie`, `jeff_sun` → `jeff-sun.md`, `hernandez` → `ariel-hernandez.md`, `peoplewish`); all five files carry rows.
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
- **The breadth numbers are the cron day's settled close** (TradingView scanner post-close), while the screen metrics in the same document describe the previous session. The shibui T+1 breadth read is kept as a cross-check, not as the published number — the populations differ (1,088 TV names vs shibui's large-cap proxy).
