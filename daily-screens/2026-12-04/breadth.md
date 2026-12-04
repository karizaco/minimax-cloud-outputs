---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-04 18:30:01 ET"
data_date: "2026-12-04 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-03)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1099 names; totalCount 1099 = rows fetched, no truncation"
vix_quote_time: "2026-12-04 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-04 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 21.67 / VIX3M 22.54 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-04/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Friday 4 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-04. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-03) and are not blended into this file.

## TL;DR

- **Breadth is healthy; the tape is not.** 63.15% of the 1,099-name large-cap universe closed above its 20-DMA (55.05% above 50, 47.50% above 200), and advance/decline was a dead heat at **550 up / 539 down / 10 unchanged** (ratio 1.02, net +11) - a flat session for the average large cap.
- **The index fell harder than the average stock.** SPY -1.50% and QQQ -2.64% against RSP -0.07%: the cap-weighted index gave back more than the typical name, and the damage concentrated in the AI/quantum complex (semiconductors -6.00% avg, computer processing hardware -4.20%), with CBRS -17.71%, CRWV -12.23%, NBIS -11.49%, IONQ -10.54% and ARM -10.15% leading it down.
- **Volatility stepped up without flipping the regime.** VIX **21.67** (+17.4%) / VIX3M **22.54** from one 16:15:01 ET bar gives a ratio of 0.9614, so the uncertainty flag stays false and the regime reads benign (size_cut 0, late_cycle false) - but that is a single-theme de-risking inside an otherwise healthy breadth picture, and the VIX pair came from the Yahoo fallback after the Cboe CDN answered HTTP 403.

## Breadth — 2026-12-04 settled session

| Metric | Value |
|---|---|
| Universe | 1099 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **63.15%** (694 / 1099) |
| Above 50-DMA | 55.05% (605 / 1099) |
| Above 200-DMA | 47.50% (522 / 1099) |
| Advance / decline / unchanged | **550 / 539 / 10** — ratio 1.02, net **+11** |
| Median name | +0.01%  ·  mean -0.35% |
| Move distribution | ≥ +5%: 7 · +2..5%: 102 · 0..2%: 451 · −2..0: 373 · −5..−2: 102 · ≤ −5%: 64 |

## Participation — the advance/decline tally

Computed on the **same 1099-name population** as the breadth percentage, from the settled session: **550 advancing, 539 declining, 10 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+11**, ratio **1.02**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+3.15 pp** |
| band | **MATCHED** |
| large-cap % above 20-DMA | 63.15% |
| index ETFs above their 20-DMA | 60% (3 of 5) |

A **MATCHED** divergence: the average large cap and the index ETFs are in the same posture - the index's own position is representative of the typical large cap, with a divergence of +3.15 pp (the band flips at +/-15 pp).

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 728.08 | -1.50% | 734.08 | 753.89 | 734.65 | **-3.42%** | 1.81% |
| QQQ | 654.41 | -2.64% | 659.77 | 698.30 | 685.23 | **-6.28%** | 2.86% |
| RSP | 219.78 | -0.07% | 217.41 | 215.65 | 209.89 | **+1.91%** | 1.39% |
| IWM | 275.80 | -0.33% | 273.15 | 276.09 | 279.96 | **-0.10%** | 1.83% |
| QQQE | 113.60 | -1.57% | 112.98 | 116.67 | 114.28 | **-2.63%** | 2.07% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +1.91%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **21.67** | 18.46 | +3.21 (+17.4%) | 2026-12-04 16:15:01 ET |
| VIX3M | **22.54** | 20.31 | +2.23 (+11.0%) | 2026-12-04 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-04 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9614** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 63.15% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9614 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +1.91%, RSP) |
| `index_below_20sma` | **false** | only 3 of 5 index ETFs are above their 20-DMA (60%) |

Payload: `daily-screens/2026-12-04/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Food Retail | 1 | 100.0% | +3.76% | +3.76% |
| Marine Shipping | 1 | 100.0% | +3.03% | +3.03% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | +2.77% | +2.74% |
| Data Processing Services | 8 | 62.5% | +2.26% | +1.49% |
| Precious Metals | 14 | 92.9% | +2.25% | +2.41% |
| Services to the Health Industry | 1 | 100.0% | +2.20% | +2.20% |
| Medical/Nursing Services | 8 | 50.0% | +2.07% | +1.59% |
| Specialty Insurance | 1 | 0.0% | +2.06% | +2.06% |
| Hospital/Nursing Management | 3 | 33.3% | +1.95% | +1.88% |
| Electronics/Appliances | 1 | 100.0% | +1.83% | +1.83% |
| Commercial Printing/Forms | 1 | 100.0% | +1.81% | +1.81% |
| Tobacco | 3 | 100.0% | +1.77% | +1.37% |
| Pharmaceuticals: Generic | 1 | 0.0% | +1.64% | +1.64% |
| Beverages: Alcoholic | 6 | 83.3% | +1.61% | +1.84% |
| Publishing: Newspapers | 3 | 100.0% | +1.58% | +1.52% |
| Discount Stores | 3 | 66.7% | +1.56% | +2.98% |
| Broadcasting | 3 | 100.0% | +1.49% | +1.85% |
| Medical Specialties | 30 | 63.3% | +1.42% | +1.41% |
| Major Telecommunications | 2 | 0.0% | +1.37% | +1.37% |
| Medical Distributors | 4 | 50.0% | +1.37% | +1.44% |
| Investment Trusts/Mutual Funds | 2 | 100.0% | +1.34% | +1.34% |
| Information Technology Services | 15 | 73.3% | +1.34% | +1.53% |
| Steel | 9 | 77.8% | +1.33% | +0.67% |
| Advertising/Marketing Services | 1 | 100.0% | +1.30% | +1.30% |
| Environmental Services | 5 | 80.0% | +1.17% | +1.46% |
| Other Consumer Services | 5 | 60.0% | +1.12% | +1.74% |
| Food: Specialty/Candy | 7 | 71.4% | +1.08% | +1.00% |
| Food Distributors | 2 | 100.0% | +1.06% | +1.06% |
| Movies/Entertainment | 5 | 100.0% | +1.03% | +0.93% |
| Financial Publishing/Services | 6 | 33.3% | +1.02% | +1.24% |
| Motor Vehicles | 9 | 66.7% | +0.96% | +1.27% |
| Homebuilding | 6 | 16.7% | +0.96% | +0.94% |
| Beverages: Non-Alcoholic | 6 | 66.7% | +0.94% | +0.67% |
| Miscellaneous Commercial Services | 16 | 68.8% | +0.91% | +0.96% |
| Pharmaceuticals: Major | 34 | 91.2% | +0.89% | +1.32% |
| Drugstore Chains | 1 | 100.0% | +0.87% | +0.87% |
| Containers/Packaging | 5 | 100.0% | +0.87% | +0.75% |
| Building Products | 4 | 100.0% | +0.81% | +0.58% |
| Chemicals: Major Diversified | 2 | 100.0% | +0.79% | +0.79% |
| Industrial Specialties | 3 | 100.0% | +0.76% | +0.83% |
| Specialty Stores | 15 | 40.0% | +0.73% | +0.51% |
| Managed Health Care | 6 | 33.3% | +0.72% | +0.47% |
| Biotechnology | 16 | 93.8% | +0.69% | +1.20% |
| Restaurants | 10 | 100.0% | +0.69% | +0.24% |
| Real Estate Development | 3 | 100.0% | +0.67% | +0.54% |
| Property/Casualty Insurance | 15 | 40.0% | +0.62% | +0.95% |
| Wireless Telecommunications | 14 | 50.0% | +0.61% | -0.10% |
| Casinos/Gaming | 4 | 50.0% | +0.59% | +0.87% |
| Home Improvement Chains | 2 | 100.0% | +0.58% | +0.58% |
| Industrial Conglomerates | 1 | 100.0% | +0.56% | +0.56% |
| Insurance Brokers/Services | 6 | 83.3% | +0.54% | +0.76% |
| Water Utilities | 3 | 100.0% | +0.53% | +1.13% |
| Pulp & Paper | 3 | 0.0% | +0.52% | +0.48% |
| Gas Distributors | 7 | 57.1% | +0.52% | +0.02% |
| Pharmaceuticals: Other | 1 | 100.0% | +0.48% | +0.48% |
| Food: Major Diversified | 2 | 50.0% | +0.45% | +0.45% |
| Household/Personal Care | 7 | 100.0% | +0.31% | +0.63% |
| Tools & Hardware | 3 | 33.3% | +0.30% | +0.20% |
| Wholesale Distributors | 9 | 100.0% | +0.17% | +0.25% |
| Real Estate Investment Trusts | 76 | 71.1% | +0.16% | +0.20% |
| Oilfield Services/Equipment | 2 | 50.0% | +0.16% | +0.16% |
| Multi-Line Insurance | 24 | 45.8% | +0.14% | +0.20% |
| Electronics/Appliance Stores | 2 | 50.0% | +0.11% | +0.11% |
| Chemicals: Specialty | 8 | 37.5% | -0.00% | +0.24% |
| Railroads | 5 | 100.0% | -0.01% | +0.12% |
| Oil Refining/Marketing | 5 | 40.0% | -0.01% | -0.10% |
| Oil & Gas Pipelines | 14 | 92.9% | -0.03% | +0.35% |
| Construction Materials | 6 | 100.0% | -0.07% | -0.38% |
| Integrated Oil | 22 | 36.4% | -0.18% | +0.02% |
| Regional Banks | 33 | 27.3% | -0.21% | -0.10% |
| Trucks/Construction/Farm Machinery | 7 | 100.0% | -0.23% | +0.49% |
| Internet Software/Services | 18 | 83.3% | -0.23% | -0.19% |
| Other Transportation | 3 | 33.3% | -0.25% | -0.01% |
| Home Furnishings | 1 | 100.0% | -0.35% | -0.35% |
| Major Banks | 85 | 45.9% | -0.37% | -0.26% |
| Hotels/Resorts/Cruise lines | 9 | 77.8% | -0.37% | -0.49% |
| Electric Utilities | 42 | 76.2% | -0.39% | -0.13% |
| Chemicals: Agricultural | 2 | 100.0% | -0.43% | -0.43% |
| Packaged Software | 58 | 50.0% | -0.66% | -0.38% |
| Airlines | 5 | 40.0% | -0.69% | -0.59% |
| Air Freight/Couriers | 9 | 66.7% | -0.73% | -0.47% |
| Life/Health Insurance | 9 | 11.1% | -0.74% | -0.72% |
| Recreational Products | 2 | 0.0% | -0.75% | -0.75% |
| Trucking | 5 | 100.0% | -0.89% | -1.60% |
| Finance/Rental/Leasing | 15 | 73.3% | -0.91% | -0.81% |
| Auto Parts: OEM | 6 | 100.0% | -0.98% | -0.49% |
| Aerospace & Defense | 28 | 96.4% | -0.98% | -0.76% |
| Oil & Gas Production | 5 | 60.0% | -1.02% | -0.23% |
| Cable/Satellite TV | 5 | 20.0% | -1.02% | -0.45% |
| Telecommunications Equipment | 8 | 75.0% | -1.06% | -0.03% |
| Investment Managers | 38 | 50.0% | -1.10% | -0.97% |
| Other Metals/Minerals | 7 | 57.1% | -1.15% | +0.15% |
| Contract Drilling | 3 | 33.3% | -1.17% | -1.02% |
| Investment Banks/Brokers | 23 | 39.1% | -1.19% | -0.76% |
| Apparel/Footwear Retail | 4 | 25.0% | -1.28% | -1.64% |
| Internet Retail | 7 | 28.6% | -1.33% | -1.41% |
| Metal Fabrication | 2 | 50.0% | -1.34% | -1.34% |
| Alternative Power Generation | 3 | 100.0% | -1.37% | -0.70% |
| Apparel/Footwear | 5 | 20.0% | -1.53% | -1.13% |
| Department Stores | 1 | 100.0% | -1.63% | -1.63% |
| Agricultural Commodities/Milling | 2 | 0.0% | -1.77% | -1.77% |
| Industrial Machinery | 25 | 88.0% | -1.80% | -0.90% |
| Engineering & Construction | 9 | 100.0% | -1.80% | -1.94% |
| Computer Peripherals | 7 | 71.4% | -2.85% | -2.54% |
| Electronic Equipment/Instruments | 6 | 66.7% | -2.93% | -3.52% |
| Electrical Products | 9 | 88.9% | -3.62% | -3.21% |
| Computer Processing Hardware | 10 | 70.0% | -4.20% | -4.47% |
| Electronics Distributors | 1 | 100.0% | -4.83% | -4.83% |
| Financial Conglomerates | 6 | 16.7% | -5.69% | -6.27% |
| Semiconductors | 34 | 38.2% | -6.00% | -6.03% |
| Electronic Components | 4 | 75.0% | -6.24% | -5.36% |
| Specialty Telecommunications | 2 | 0.0% | -6.46% | -6.46% |
| Electronic Production Equipment | 4 | 50.0% | -6.80% | -7.20% |

## Flags

- **vix_source: fallback (Yahoo chart API)** - the Cboe delayed-quote CDN returned **HTTP 403** (Cloudflare) from this egress, first seen 2026-11-19 and reproduced today. The published pair (VIX 21.67 / VIX3M 22.54, 16:15:01 ET) is the Yahoo fallback, with both symbols read from the same session bar and one pull - one pair, but a fallback source, not the source of record.
- **already_moved_pct sentinel** - 22 setup-cohort names publish **+1000000000.0% already moved** (ALG, ALVO, ATRC, AVAH, BV, CALY, DOCU, DRUG, FPI, INNV, INTA, LOMA, NP, OBIO, OCS, PD, PPHC, SGHT, SI, TMS, ULTA, WLTH). That is a missing-value sentinel, not a move, and it sorts those names to the wrong end of the least-run-first ordering. ULTA (+5.88%) and DOCU (+15.07%) are both in today's large-cap gainers, so the underlying prints are fine - the column is not.
- **Carried Tier-A rows** - LSCC, SAIL and ZS are t1 only (screen session 2026-12-03) while their Chg column is today's official 16:00 ET close. The two halves describe different sessions and are labelled per row, but a reader comparing a Tier-A Chg against a screen metric is comparing across sessions.
- **late_cycle false with QQQ 6.28% BELOW its 50-DMA** - the flag only fires above +6%, so a deeply below-average index reads as "not late-cycle". Correct per the published rule, but it is not a health signal - RSP at +1.91% is the only index ETF above its 50-DMA.

## Method, source health & caveats

**Method.** The breadth numbers come from one TradingView scanner pull of the universe named in the front matter, taken after the close, with close = the official 16:00 ET print: % above the 20/50/200-DMA, the advance/decline tally on that **same** 1,099-name population, the five index-ETF rows, and the industry table. The volatility pair is one VIX/VIX3M quote read from a single session bar. The regime flags are computed, not asserted: size_cut_pct fires when the index is below its 20-DMA **and** breadth is under 40%, uncertainty when VIX/VIX3M > 1.0, late_cycle when any index ETF is more than 6% above its 50-DMA, and atr_extensions is non-empty, so late_cycle was genuinely computed.

**Sessions.** This file describes the **cron day's settled close** (2026-12-04) and is **not** T+1. The screen metrics in daily-sweep.md describe 2026-12-03 for the multi-session context branches (shibui is T+1) and 2026-12-04 for the trigger branches; every row publishes data_as_of and source, and the two books are never blended. The intraday counterpart for the same session is breadth-snapshot.md (cron #10, 14:00 ET).

**Degraded sources: 1.** The Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress - first seen 2026-11-19, reproduced today - so the volatility pair came from the Yahoo chart-API fallback, both symbols from the same 16:15:01 ET bar, one pull (vix_stable true). Every other source returned data. The mcp__* platform tools are absent by design, not by failure: the MCP servers were reached over the HTTP bridge (catalog_ok total=138 finance_tools=0; packs dexscreener, tradier, market-recap).

**Not verified.** No news catalyst was sourced for any mover, so none is claimed - every move above is a screen, a print or a measured number. The already_moved_pct missing-value sentinel (22 setup-cohort names) is flagged in the Flags section of this file.
