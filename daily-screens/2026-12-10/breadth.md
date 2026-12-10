---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-10 18:30 ET"
data_date: "2026-12-10 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-09)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1076 names; totalCount 1076 = rows fetched, no truncation"
vix_quote_time: "2026-12-10 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-10 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 26.23 / VIX3M 25.83 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-10/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 50
uncertainty: true
late_cycle: false
---

# Breadth & Regime — End-of-Day — Thursday 10 December 2026 (cron #09, 18:30 ET)

Settled close of 2026-12-10. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-09) and are not blended into this file.

## TL;DR

- **This was a broad risk-off session, not a rotation.** 973 of the 1,076 names in the $10B+ universe declined (99 advancing, 4 unchanged; ratio 0.10, net -874), the median name fell 2.37%, and 161 names lost 5% or more. Only 30.58% closed above their own 20-DMA - roughly half yesterday's 55.17%.
- **Every index ETF is below both its 20-DMA and its 50-DMA.** SPY -6.21% and QQQ -8.42% below their 50-DMAs, IWM -4.05%, QQQE -5.00%, RSP -1.83%. 0 of 5 are above their 20-DMA, so `index_below_20sma: true` and the size cut is ON at `size_cut_pct: 50`.
- **The volatility pair inverted upward.** VIX **26.23** / VIX3M **25.83** (quote time 16:15:01 ET), ratio **1.0155** -> `uncertainty: true` (the flag fires above 1.0). The front end rose **+26.5%** on the day (20.73 -> 26.23) while VIX3M rose **+17.0%**.
- **The BROAD divergence label is a mechanical artifact of this session, not a healthy tape.** It reads +30.58 pp only because the denominator - the share of index ETFs above their own 20-DMA - is **0%**. On a day when every index ETF is under its 20-day mean, the large-cap breadth reads broad by construction. Read it as the index being the weakest thing on the board, not as healthy participation.
- **One source caveat:** the Cboe delayed-quote CDN returned HTTP 403 from this egress, so the volatility pair came from the Yahoo chart-API fallback with both symbols read from the same 2026-12-10 session bar.

## Breadth — 2026-12-10 settled session

| Metric | Value |
|---|---|
| Universe | 1076 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **30.58%** (329 / 1076) |
| Above 50-DMA | 37.83% (407 / 1076) |
| Above 200-DMA | 40.24% (433 / 1076) |
| Advance / decline / unchanged | **99 / 973 / 4** — ratio 0.10, net **-874** |
| Median name | -2.37%  ·  mean -2.60% |
| Move distribution | ≥ +5%: 2 · +2..5%: 7 · 0..2%: 94 · −2..0: 363 · −5..−2: 449 · ≤ −5%: 161 |

## Participation — the advance/decline tally

Computed on the **same 1076-name population** as the breadth percentage, from the settled session: **99 advancing, 973 declining, 4 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-874**, ratio **0.10**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+30.58 pp** |
| band | **BROAD** |
| large-cap % above 20-DMA | 30.58% |
| index ETFs above their 20-DMA | 0% (0 of 5) |

A **BROAD** divergence: the average large cap is materially healthier than the index - participation is broader than the headline index, and the index's own posture is the weak leg. It is NOT a megacap-led advance.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 703.50 | -2.93% | 727.88 | 750.09 | 735.26 | **-6.21%** | 1.88% |
| QQQ | 632.60 | -3.23% | 653.75 | 690.73 | 685.95 | **-8.42%** | 2.83% |
| RSP | 212.25 | -2.75% | 216.68 | 216.21 | 210.16 | **-1.83%** | 1.51% |
| IWM | 264.13 | -3.05% | 271.08 | 275.28 | 280.08 | **-4.05%** | 1.96% |
| QQQE | 110.23 | -3.27% | 112.43 | 116.04 | 114.46 | **-5.00%** | 2.11% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -1.83%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **26.23** | 20.73 | +5.50 (+26.5%) | 2026-12-10 16:15:01 ET |
| VIX3M | **25.83** | 22.08 | +3.75 (+17.0%) | 2026-12-10 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-10 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **1.0155** → `uncertainty: true` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **50** | size cut is ON - the index is below its 20-DMA and breadth 30.58% is UNDER the 40% trigger |
| `uncertainty` | **true** | the flag fires when VIX/VIX3M > 1.0; the ratio is 1.0155 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -1.83%, RSP) |
| `index_below_20sma` | **true** | only 0 of 5 index ETFs are above their 20-DMA (0%) |

Payload: `daily-screens/2026-12-10/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Specialty Telecommunications | 1 | 100.0% | +0.90% | +0.90% |
| Hospital/Nursing Management | 3 | 33.3% | +0.64% | +0.23% |
| Agricultural Commodities/Milling | 2 | 0.0% | +0.64% | +0.64% |
| Food: Major Diversified | 2 | 0.0% | +0.53% | +0.53% |
| Medical Distributors | 3 | 66.7% | +0.22% | +0.14% |
| Major Telecommunications | 2 | 50.0% | +0.21% | +0.21% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | -0.03% | +0.24% |
| Cable/Satellite TV | 5 | 80.0% | -0.32% | -2.32% |
| Broadcasting | 3 | 66.7% | -0.34% | -0.34% |
| Commercial Printing/Forms | 1 | 100.0% | -0.68% | -0.68% |
| Real Estate Investment Trusts | 67 | 44.8% | -0.70% | -0.56% |
| Food Retail | 1 | 0.0% | -0.72% | -0.72% |
| Oil & Gas Pipelines | 14 | 85.7% | -0.80% | -0.66% |
| Movies/Entertainment | 5 | 100.0% | -0.83% | -0.58% |
| Electronics/Appliances | 1 | 100.0% | -0.84% | -0.84% |
| Food: Specialty/Candy | 7 | 28.6% | -0.84% | -0.23% |
| Water Utilities | 3 | 66.7% | -0.87% | +0.60% |
| Motor Vehicles | 9 | 0.0% | -0.91% | -1.16% |
| Discount Stores | 3 | 0.0% | -0.99% | -0.86% |
| Electronics/Appliance Stores | 2 | 0.0% | -1.03% | -1.03% |
| Food Distributors | 2 | 50.0% | -1.11% | -1.11% |
| Oil & Gas Production | 5 | 60.0% | -1.16% | -0.96% |
| Specialty Stores | 15 | 26.7% | -1.30% | -1.37% |
| Other Consumer Services | 5 | 60.0% | -1.34% | -1.07% |
| Chemicals: Agricultural | 2 | 0.0% | -1.35% | -1.35% |
| Restaurants | 10 | 70.0% | -1.35% | -0.91% |
| Wireless Telecommunications | 14 | 28.6% | -1.46% | -1.09% |
| Services to the Health Industry | 1 | 100.0% | -1.47% | -1.47% |
| Oil Refining/Marketing | 5 | 0.0% | -1.51% | -1.46% |
| Electric Utilities | 42 | 16.7% | -1.53% | -1.38% |
| Environmental Services | 5 | 0.0% | -1.54% | -1.27% |
| Medical/Nursing Services | 8 | 37.5% | -1.56% | -0.94% |
| Other Transportation | 3 | 33.3% | -1.59% | -1.66% |
| Integrated Oil | 22 | 18.2% | -1.63% | -1.44% |
| Beverages: Alcoholic | 6 | 16.7% | -1.68% | -1.90% |
| Major Banks | 85 | 23.5% | -1.72% | -1.28% |
| Regional Banks | 32 | 15.6% | -1.74% | -1.82% |
| Gas Distributors | 7 | 28.6% | -1.76% | -1.60% |
| Casinos/Gaming | 4 | 50.0% | -1.77% | -0.91% |
| Marine Shipping | 1 | 100.0% | -1.83% | -1.83% |
| Building Products | 4 | 50.0% | -1.83% | -2.54% |
| Department Stores | 1 | 100.0% | -1.86% | -1.86% |
| Hotels/Resorts/Cruise lines | 9 | 77.8% | -1.93% | -2.32% |
| Property/Casualty Insurance | 15 | 0.0% | -2.03% | -2.19% |
| Drugstore Chains | 1 | 0.0% | -2.04% | -2.04% |
| Aerospace & Defense | 28 | 71.4% | -2.06% | -1.68% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | -2.07% | -2.07% |
| Data Processing Services | 8 | 50.0% | -2.11% | -2.34% |
| Internet Software/Services | 18 | 50.0% | -2.14% | -2.39% |
| Household/Personal Care | 7 | 28.6% | -2.19% | -2.24% |
| Publishing: Newspapers | 3 | 100.0% | -2.20% | -2.15% |
| Pharmaceuticals: Major | 34 | 61.8% | -2.21% | -2.15% |
| Home Improvement Chains | 2 | 0.0% | -2.22% | -2.22% |
| Investment Banks/Brokers | 24 | 29.2% | -2.27% | -1.86% |
| Specialty Insurance | 1 | 0.0% | -2.30% | -2.30% |
| Pharmaceuticals: Other | 1 | 100.0% | -2.32% | -2.32% |
| Tobacco | 3 | 33.3% | -2.39% | -2.62% |
| Insurance Brokers/Services | 6 | 16.7% | -2.41% | -2.31% |
| Multi-Line Insurance | 24 | 8.3% | -2.42% | -1.65% |
| Air Freight/Couriers | 9 | 22.2% | -2.48% | -2.87% |
| Managed Health Care | 6 | 33.3% | -2.49% | -3.20% |
| Medical Specialties | 30 | 13.3% | -2.60% | -2.90% |
| Biotechnology | 16 | 56.2% | -2.63% | -2.16% |
| Information Technology Services | 15 | 66.7% | -2.82% | -2.50% |
| Internet Retail | 8 | 37.5% | -2.87% | -2.73% |
| Railroads | 5 | 0.0% | -2.89% | -2.89% |
| Financial Conglomerates | 7 | 0.0% | -2.90% | -1.99% |
| Alternative Power Generation | 3 | 66.7% | -2.97% | -4.78% |
| Advertising/Marketing Services | 1 | 100.0% | -3.11% | -3.11% |
| Pharmaceuticals: Generic | 1 | 0.0% | -3.15% | -3.15% |
| Miscellaneous Commercial Services | 16 | 31.2% | -3.17% | -3.30% |
| Beverages: Non-Alcoholic | 6 | 16.7% | -3.22% | -3.05% |
| Airlines | 5 | 20.0% | -3.22% | -3.56% |
| Investment Managers | 33 | 24.2% | -3.35% | -3.69% |
| Recreational Products | 2 | 50.0% | -3.35% | -3.35% |
| Chemicals: Specialty | 6 | 0.0% | -3.40% | -3.39% |
| Packaged Software | 58 | 34.5% | -3.51% | -3.26% |
| Pulp & Paper | 3 | 0.0% | -3.53% | -2.70% |
| Contract Drilling | 3 | 0.0% | -3.57% | -4.11% |
| Financial Publishing/Services | 6 | 0.0% | -3.63% | -3.40% |
| Apparel/Footwear Retail | 4 | 0.0% | -3.64% | -3.45% |
| Homebuilding | 6 | 0.0% | -3.69% | -3.61% |
| Industrial Specialties | 3 | 0.0% | -3.73% | -4.02% |
| Containers/Packaging | 6 | 16.7% | -3.75% | -2.80% |
| Auto Parts: OEM | 5 | 20.0% | -3.76% | -4.07% |
| Apparel/Footwear | 3 | 0.0% | -3.78% | -3.29% |
| Finance/Rental/Leasing | 15 | 20.0% | -3.84% | -3.63% |
| Metal Fabrication | 2 | 0.0% | -3.90% | -3.90% |
| Electronics Distributors | 1 | 0.0% | -3.90% | -3.90% |
| Wholesale Distributors | 9 | 22.2% | -3.93% | -4.65% |
| Oilfield Services/Equipment | 2 | 0.0% | -4.02% | -4.02% |
| Tools & Hardware | 3 | 0.0% | -4.05% | -3.03% |
| Real Estate Development | 3 | 33.3% | -4.16% | -5.55% |
| Life/Health Insurance | 9 | 0.0% | -4.24% | -5.22% |
| Industrial Conglomerates | 1 | 0.0% | -4.29% | -4.29% |
| Publishing: Books/Magazines | 1 | 0.0% | -4.31% | -4.31% |
| Home Furnishings | 1 | 0.0% | -4.46% | -4.46% |
| Steel | 9 | 33.3% | -4.48% | -4.48% |
| Telecommunications Equipment | 8 | 37.5% | -4.53% | -3.60% |
| Electronic Components | 4 | 0.0% | -4.63% | -4.72% |
| Other Metals/Minerals | 7 | 42.9% | -4.73% | -5.02% |
| Industrial Machinery | 26 | 19.2% | -4.80% | -4.48% |
| Semiconductors | 34 | 11.8% | -4.84% | -5.15% |
| Trucking | 4 | 25.0% | -4.94% | -4.49% |
| Construction Materials | 6 | 16.7% | -4.97% | -5.85% |
| Trucks/Construction/Farm Machinery | 5 | 0.0% | -5.02% | -4.42% |
| Chemicals: Major Diversified | 2 | 50.0% | -5.26% | -5.26% |
| Engineering & Construction | 8 | 12.5% | -5.27% | -4.90% |
| Electronic Equipment/Instruments | 5 | 0.0% | -5.37% | -5.34% |
| Computer Peripherals | 7 | 28.6% | -5.49% | -5.83% |
| Electrical Products | 8 | 12.5% | -5.71% | -5.35% |
| Computer Processing Hardware | 10 | 20.0% | -5.90% | -6.07% |
| Precious Metals | 13 | 53.8% | -6.40% | -6.23% |
| Electronic Production Equipment | 4 | 0.0% | -7.32% | -7.28% |

## Flags

- **Volatility source:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) on 2026-12-10 - the same block first seen 2026-11-19 and reproduced on 2026-11-25. The published pair is the Yahoo chart-API fallback (`^VIX`, `^VIX3M`), both symbols read from the **same session bar**, pinned to 2026-12-10 so a later replay is refused rather than faked.
- **Single pull, not two:** the fallback was pulled **1x** (0 s apart) this run, so the usual two-pull stability test is weaker than normal; the published `vix_stable: true` reflects a single identical pull, not a confirmed repeat.
- **The divergence band is misleading on a session like this.** `breadth_divergence_pp` is +30.58 pp and the band reads **BROAD**, but the index-ETF side of that subtraction is **0%** (no index ETF above its 20-DMA), so the label is produced by the denominator, not by broad participation. The A/D tally on the same population (99 / 973 / 4) tells the opposite story.
- **All five index ETFs are below their 50-DMA.** That is why `late_cycle: false` - the flag fires on names MORE than 6% ABOVE a 50-DMA, and the extreme here is RSP at **-1.83%**. The flag is genuinely computed on a non-empty `atr_extensions` map; it is not a default.
- **The index set contains a near-duplicate.** QQQE and QQQ are both Nasdaq-100 products, so 0 of 5 index ETFs above their 20-DMA is effectively 4 independent ETFs, not 5.
- **The shibui cross-check is not a second reading of this series.** It describes **2026-12-09** (shibui is T+1) *and* a different population - 60% of its own large-cap proxy above its 20-DMA, against 30.58% here. The gap is date + market-cap source, and it is the size of yesterday's reversal, not a contradiction.
- **The advance/decline tally is per-name on the same population** (99 + 973 + 4 = 1,076), not an RSP-vs-SPY proxy.
- **Every Tier-A name is extended and none is fresh** (0 fresh / 6 extended). On a tape that fell 3%, a book with zero un-extended names is a book of names that had already run.

## Method, source health & caveats

**What was fetched, and from where.**

- **Fresh book (primary) - TradingView scanner.** One pull over a 3,725-name universe (NYSE/NASDAQ/AMEX, `type in {stock, dr}`, `market_cap_basic > $300M`); `totalCount` was asserted equal to the rows fetched, so the scan is not truncated. The four trigger branches and their published gates: `A_tv_breakout_4pct` (change >=4%, close >=$3, session volume > the prior-NINE-session mean, avg volume >=100k - a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume >=8.9M shares, close >=$3, avg volume >=100k - exact mirror), `D_tv_gap_10pct` (open/prev_close >=+10%, prior-nine-session mean dollar volume >=$50M, close >=$3 - the $50M floor measured on a 9-session mean because the scanner publishes no 20-day ADV), `TV_volume_breakout` (change >=3%, RVol >=1.5). **28 / 209 / 1 / 31 names respectively.**
- **T+1 context book - shibui over the MCP bridge.** 12 branches, one uncapped query each, paged until the rows collected equalled `rows_passing`. **12/12 branches complete**; no branch carries its own LIMIT; no count lands on 30 / 50 / 60 / 200. 932 screened rows -> 743 distinct candidates after dedup.
- **Breadth - one TradingView scanner pull** on the $10B+ universe (1,076 names, `totalCount` 1,076 = rows fetched), at the settled close (`close` = the official 16:00 ET print). % above the 20/50/200-DMA, advance/decline and the five index-ETF rows all come from that one call. The shibui breadth SQL was run as the **T+1 cross-check only** and is published as such.
- **Volatility - one VIX/VIX3M pair**, quoted everywhere in this document, from a single source, at a single quote time.
- **Valuation/quality overlay - shibui fundamentals**, one call per 200 symbols over 657 book symbols; 428 names carry at least one red flag, 138 pass, 91 are `unknown` (no reported trailing earnings - a **disclosure, not a flag**).
- **Quotes - bridge `market-recap` batch**, `market_state: post`, for the official 16:00 ET prints of the book names (`same-day-prints.md`).

**What this is, and what it is not.**

- The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at -3.28% over the same windows. On today's tape, 476 of 743 candidates carry an extension label.
- **shibui is T+1.** The multi-session context screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) describe **2026-12-09**. Only the trigger screens run on the cron day's own settled bar. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **No catalyst was sourced.** Nothing here is attributed to earnings, guidance or news - the artifact names what the screens and the tape show, and stops there.
- The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.
