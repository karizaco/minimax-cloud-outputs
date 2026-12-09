---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-09 18:30 ET"
data_date: "2026-12-09 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-08)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1084 names; totalCount 1084 = rows fetched, no truncation"
vix_quote_time: "2026-12-09 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-09 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 20.73 / VIX3M 22.08 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-09/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Wednesday 9 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-09. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-08) and are not blended into this file.

## TL;DR

- **Breadth is positive and the regime is clean.** 55.17% of the 1,084 names in the $10B+ universe closed above their own 20-DMA, 618 advancing against 461 declining, median name +0.25%. Every regime flag is **off**: size cut off, uncertainty off, late cycle off, index not below its 20-DMA.
- **Breadth is ahead of the indices, not alongside them.** SPY sits **3.53% below** its 50-DMA and QQQ **5.65% below**, while RSP is the only index ETF above its 50-DMA (+0.99%). The divergence reads **−4.83 pp — MATCHED** (the band flips at ±15 pp), so this is not a distribution warning, but the shape is a recovering tape rather than a trending one.
- **Volatility is calm at the front end and the pair is consistent.** VIX **20.73** / VIX3M **22.08** (quote time 16:15:01 ET), ratio **0.9389** → `uncertainty: false` (the flag fires above 1.0). Both legs fell on the day (VIX −5.0%, VIX3M −3.2%).
- **Nothing is extended.** The largest distance above a 50-DMA is RSP at +0.99%, so `late_cycle: false` was genuinely computed on a non-empty `atr_extensions` map, not defaulted.
- **One source caveat:** the Cboe delayed-quote CDN returned HTTP 403 from this egress, so the volatility pair came from the Yahoo chart-API fallback with both symbols read from the same 2026-12-09 session bar.

## Breadth — 2026-12-09 settled session

| Metric | Value |
|---|---|
| Universe | 1084 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **55.17%** (598 / 1084) |
| Above 50-DMA | 50.92% (552 / 1084) |
| Above 200-DMA | 46.22% (501 / 1084) |
| Advance / decline / unchanged | **618 / 461 / 5** — ratio 1.34, net **+157** |
| Median name | +0.25%  ·  mean +0.49% |
| Move distribution | ≥ +5%: 34 · +2..5%: 149 · 0..2%: 440 · −2..0: 379 · −5..−2: 67 · ≤ −5%: 15 |

## Participation — the advance/decline tally

Computed on the **same 1084-name population** as the breadth percentage, from the settled session: **618 advancing, 461 declining, 5 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+157**, ratio **1.34**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-4.83 pp** |
| band | **MATCHED** |
| large-cap % above 20-DMA | 55.17% |
| index ETFs above their 20-DMA | 60% (3 of 5) |

A **MATCHED** divergence: the average large cap and the index ETFs are in the same posture - the index's own position is representative of the typical large cap, with a divergence of -4.83 pp (the band flips at +/-15 pp).

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 724.75 | +0.05% | 730.70 | 751.28 | 735.21 | **-3.53%** | 1.72% |
| QQQ | 653.69 | +0.61% | 656.64 | 692.87 | 685.88 | **-5.65%** | 2.65% |
| RSP | 218.26 | +0.22% | 217.20 | 216.12 | 210.11 | **+0.99%** | 1.36% |
| IWM | 272.44 | +0.72% | 272.03 | 275.56 | 280.09 | **-1.13%** | 1.80% |
| QQQE | 113.96 | +0.73% | 112.81 | 116.23 | 114.43 | **-1.96%** | 1.94% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +0.99%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **20.73** | 21.83 | -1.10 (-5.0%) | 2026-12-09 16:15:01 ET |
| VIX3M | **22.08** | 22.82 | -0.74 (-3.2%) | 2026-12-09 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-09 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9389** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 55.17% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9389 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +0.99%, RSP) |
| `index_below_20sma` | **false** | only 3 of 5 index ETFs are above their 20-DMA (60%) |

Payload: `daily-screens/2026-12-09/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Pharmaceuticals: Other | 1 | 100.0% | +5.24% | +5.24% |
| Financial Conglomerates | 7 | 0.0% | +4.39% | +4.53% |
| Semiconductors | 34 | 32.4% | +3.47% | +3.47% |
| Internet Retail | 8 | 50.0% | +3.42% | +0.06% |
| Homebuilding | 6 | 33.3% | +3.35% | +3.67% |
| Electronic Components | 4 | 25.0% | +3.05% | +2.86% |
| Precious Metals | 14 | 100.0% | +2.99% | +2.85% |
| Electronic Production Equipment | 4 | 25.0% | +2.92% | +2.92% |
| Recreational Products | 2 | 100.0% | +2.89% | +2.89% |
| Other Metals/Minerals | 7 | 100.0% | +2.70% | +2.05% |
| Wholesale Distributors | 9 | 88.9% | +2.67% | +1.04% |
| Construction Materials | 6 | 66.7% | +2.66% | +3.36% |
| Computer Peripherals | 7 | 85.7% | +2.65% | +2.58% |
| Airlines | 5 | 40.0% | +2.56% | +3.40% |
| Computer Processing Hardware | 10 | 70.0% | +2.51% | +1.95% |
| Electrical Products | 9 | 77.8% | +2.49% | +2.29% |
| Electronics Distributors | 1 | 100.0% | +2.20% | +2.20% |
| Apparel/Footwear | 5 | 0.0% | +2.10% | +2.53% |
| Contract Drilling | 3 | 33.3% | +2.06% | +1.16% |
| Industrial Machinery | 26 | 65.4% | +2.02% | +1.36% |
| Managed Health Care | 6 | 33.3% | +2.01% | +0.97% |
| Engineering & Construction | 8 | 87.5% | +1.90% | +1.80% |
| Aerospace & Defense | 28 | 78.6% | +1.55% | +0.85% |
| Chemicals: Major Diversified | 2 | 100.0% | +1.48% | +1.48% |
| Investment Trusts/Mutual Funds | 2 | 100.0% | +1.38% | +1.38% |
| Home Improvement Chains | 2 | 100.0% | +1.35% | +1.35% |
| Real Estate Development | 3 | 100.0% | +1.27% | +1.18% |
| Home Furnishings | 1 | 100.0% | +1.26% | +1.26% |
| Steel | 9 | 77.8% | +1.21% | +1.32% |
| Trucks/Construction/Farm Machinery | 6 | 100.0% | +1.15% | +1.02% |
| Auto Parts: OEM | 6 | 100.0% | +1.14% | +0.93% |
| Hospital/Nursing Management | 3 | 0.0% | +1.07% | +0.81% |
| Building Products | 4 | 100.0% | +1.00% | +1.00% |
| Electronic Equipment/Instruments | 5 | 40.0% | +1.00% | +1.11% |
| Industrial Specialties | 3 | 100.0% | +1.00% | +1.24% |
| Trucking | 4 | 75.0% | +0.97% | +0.88% |
| Metal Fabrication | 2 | 50.0% | +0.93% | +0.93% |
| Investment Banks/Brokers | 24 | 50.0% | +0.91% | +0.58% |
| Apparel/Footwear Retail | 4 | 0.0% | +0.88% | +0.35% |
| Chemicals: Agricultural | 2 | 0.0% | +0.84% | +0.84% |
| Alternative Power Generation | 3 | 100.0% | +0.77% | +0.37% |
| Other Consumer Services | 5 | 80.0% | +0.73% | +1.44% |
| Containers/Packaging | 6 | 33.3% | +0.72% | -0.03% |
| Finance/Rental/Leasing | 15 | 53.3% | +0.67% | +0.59% |
| Hotels/Resorts/Cruise lines | 9 | 100.0% | +0.67% | +0.44% |
| Industrial Conglomerates | 1 | 100.0% | +0.65% | +0.65% |
| Telecommunications Equipment | 8 | 87.5% | +0.63% | +0.03% |
| Oilfield Services/Equipment | 2 | 50.0% | +0.61% | +0.61% |
| Specialty Telecommunications | 2 | 50.0% | +0.58% | +0.58% |
| Oil Refining/Marketing | 5 | 20.0% | +0.58% | +0.55% |
| Chemicals: Specialty | 6 | 16.7% | +0.55% | +0.00% |
| Drugstore Chains | 1 | 0.0% | +0.54% | +0.54% |
| Integrated Oil | 22 | 50.0% | +0.53% | +0.39% |
| Publishing: Newspapers | 3 | 100.0% | +0.49% | +0.03% |
| Wireless Telecommunications | 14 | 64.3% | +0.45% | +0.16% |
| Specialty Insurance | 1 | 0.0% | +0.44% | +0.44% |
| Environmental Services | 5 | 20.0% | +0.42% | +0.25% |
| Commercial Printing/Forms | 1 | 100.0% | +0.42% | +0.42% |
| Movies/Entertainment | 5 | 100.0% | +0.39% | +0.27% |
| Major Banks | 85 | 38.8% | +0.38% | +0.47% |
| Specialty Stores | 15 | 33.3% | +0.37% | +0.02% |
| Restaurants | 10 | 90.0% | +0.35% | -0.22% |
| Regional Banks | 30 | 26.7% | +0.32% | +0.11% |
| Electric Utilities | 42 | 42.9% | +0.30% | +0.12% |
| Oil & Gas Production | 5 | 60.0% | +0.28% | +0.00% |
| Casinos/Gaming | 4 | 50.0% | +0.16% | +0.13% |
| Real Estate Investment Trusts | 67 | 67.2% | +0.14% | +0.17% |
| Pharmaceuticals: Major | 34 | 91.2% | +0.13% | +0.17% |
| Water Utilities | 3 | 100.0% | +0.13% | -0.21% |
| Cable/Satellite TV | 5 | 60.0% | +0.12% | -0.51% |
| Major Telecommunications | 2 | 50.0% | +0.12% | +0.12% |
| Tools & Hardware | 3 | 0.0% | +0.05% | +0.04% |
| Biotechnology | 16 | 81.2% | +0.05% | +0.22% |
| Broadcasting | 3 | 66.7% | +0.05% | +0.00% |
| Other Transportation | 3 | 33.3% | +0.05% | -0.05% |
| Multi-Line Insurance | 24 | 25.0% | +0.01% | -0.26% |
| Investment Managers | 34 | 47.1% | +0.01% | +0.28% |
| Department Stores | 1 | 100.0% | -0.03% | -0.03% |
| Gas Distributors | 7 | 57.1% | -0.07% | -0.20% |
| Air Freight/Couriers | 9 | 66.7% | -0.10% | -0.30% |
| Data Processing Services | 8 | 62.5% | -0.14% | -0.36% |
| Advertising/Marketing Services | 1 | 100.0% | -0.19% | -0.19% |
| Pulp & Paper | 3 | 0.0% | -0.20% | +0.20% |
| Miscellaneous Commercial Services | 16 | 68.8% | -0.25% | -0.36% |
| Life/Health Insurance | 9 | 0.0% | -0.26% | -0.35% |
| Railroads | 5 | 20.0% | -0.36% | +0.07% |
| Medical/Nursing Services | 8 | 37.5% | -0.41% | -0.11% |
| Oil & Gas Pipelines | 15 | 86.7% | -0.43% | -0.27% |
| Household/Personal Care | 7 | 71.4% | -0.44% | -0.31% |
| Tobacco | 3 | 66.7% | -0.47% | -0.49% |
| Property/Casualty Insurance | 15 | 13.3% | -0.55% | -0.38% |
| Electronics/Appliance Stores | 2 | 0.0% | -0.57% | -0.57% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.60% | -0.60% |
| Internet Software/Services | 18 | 66.7% | -0.62% | -0.47% |
| Services to the Health Industry | 1 | 100.0% | -0.63% | -0.63% |
| Publishing: Books/Magazines | 1 | 0.0% | -0.82% | -0.82% |
| Medical Specialties | 31 | 45.2% | -0.83% | -0.57% |
| Packaged Software | 58 | 53.4% | -0.86% | -0.66% |
| Medical Distributors | 3 | 33.3% | -0.92% | -1.01% |
| Beverages: Alcoholic | 6 | 50.0% | -0.92% | -0.79% |
| Beverages: Non-Alcoholic | 6 | 50.0% | -0.97% | -0.94% |
| Discount Stores | 3 | 33.3% | -1.09% | -1.49% |
| Food: Specialty/Candy | 7 | 57.1% | -1.21% | -1.17% |
| Financial Publishing/Services | 6 | 50.0% | -1.29% | -1.20% |
| Food Distributors | 2 | 100.0% | -1.41% | -1.41% |
| Insurance Brokers/Services | 6 | 66.7% | -1.45% | -1.41% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | -1.94% | -1.98% |
| Motor Vehicles | 9 | 22.2% | -1.98% | -1.15% |
| Food Retail | 1 | 0.0% | -2.00% | -2.00% |
| Pharmaceuticals: Generic | 1 | 0.0% | -2.26% | -2.26% |
| Electronics/Appliances | 1 | 100.0% | -2.36% | -2.36% |
| Food: Major Diversified | 2 | 0.0% | -2.42% | -2.42% |
| Information Technology Services | 15 | 73.3% | -2.55% | -1.10% |
| Marine Shipping | 1 | 100.0% | -5.53% | -5.53% |

## Flags

- **Volatility source:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) on 2026-12-09 — the same block first seen 2026-11-19. The published pair is the Yahoo chart-API fallback (`^VIX`, `^VIX3M`), both symbols read from the **same session bar**, pinned to 2026-12-09 so a later replay is refused rather than faked.
- **Single pull, not two:** the fallback was pulled **1×** (0 s apart) this run, so the usual two-pull stability test is weaker than normal; the published `vix_stable: true` reflects a single identical pull, not a confirmed repeat.
- **Breadth is ahead of the indices.** Four of five index ETFs are below their 50-DMA (QQQ −5.65%, SPY −3.53%, IWM −1.13%, QQQE −1.96%) against 55% of large caps above their 20-DMA. The published band says MATCHED, but a tape where the average large cap leads the index is a tape to watch, not one to dismiss.
- **The index set contains a near-duplicate.** QQQE and QQQ are both Nasdaq-100 products, so the "3 of 5 index ETFs above their 20-DMA" reading is effectively 4 independent ETFs, not 5.
- **The shibui cross-check is not a second reading of this series.** It describes **2026-12-08** (shibui is T+1) *and* a different population — 40% of its own large-cap proxy above its 20-DMA, against 55.17% here. The gap is date + market-cap source, not a contradiction.
- **The advance/decline tally is per-name on the same population** (618 + 461 + 5 = 1,084), not an RSP-vs-SPY proxy.

## Method, source health & caveats

**What was fetched, and from where.**

- **Fresh book (primary) — TradingView scanner.** One pull over a 3,740-name universe (NYSE/NASDAQ/AMEX, `type in {stock, dr}`, `market_cap_basic > $300M`); `totalCount` was asserted equal to the rows fetched, so the scan is not truncated. The four trigger branches and their published gates: `A_tv_breakout_4pct` (change ≥4%, close ≥$3, session volume > the prior-NINE-session mean, avg volume ≥100k — a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume ≥8.9M shares, close ≥$3, avg volume ≥100k — exact mirror), `D_tv_gap_10pct` (open/prev_close ≥+10%, prior-nine-session mean dollar volume ≥$50M, close ≥$3 — the $50M floor measured on a 9-session mean because the scanner publishes no 20-day ADV), `TV_volume_breakout` (change ≥3%, RVol ≥1.5).
- **T+1 context book — shibui over the MCP bridge.** 12 branches, one uncapped query each, paged until the rows collected equalled `rows_passing`. **12/12 branches complete**; no branch carries its own LIMIT; no count lands on 30 / 50 / 60 / 200.
- **Breadth — one TradingView scanner pull** on the $10B+ universe (1,084 names), at the settled close (`close` = the official 16:00 ET print). % above the 20/50/200-DMA, advance/decline and the five index-ETF rows all come from that one call.
- **Volatility — one VIX/VIX3M pair**, quoted everywhere in this document, from a single source, at a single quote time.
- **Valuation/quality overlay — shibui fundamentals**, one call per 200 symbols over 646 book symbols; 419 names carry at least one red flag, 126 pass, 101 are `unknown` (no reported trailing earnings — a **disclosure, not a flag**).
- **Quotes — bridge `market-recap` batch**, `market_state: post`, for the official 16:00 ET prints of the book names (`same-day-prints.md`).

**What this is, and what it is not.**

- The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at −3.28% over the same windows.
- **shibui is T+1.** The multi-session context screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) describe 2026-12-08. Only the trigger screens run on the cron day's own settled bar. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **No catalyst was sourced.** Nothing here is attributed to earnings, guidance or news — the artifact names what the screens and the tape show, and stops there.
- The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.
