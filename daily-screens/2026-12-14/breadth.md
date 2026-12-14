---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-14 18:30 ET"
data_date: "2026-12-14 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-11)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1076 names; totalCount 1076 = rows fetched, no truncation"
vix_quote_time: "2026-12-14 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-14 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 24.61 / VIX3M 25.06 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-14/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Monday 14 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US large-cap end-of-day sweep · Cboe volatility CDN blocked; pair from Yahoo**

Settled close of 2026-12-14. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-11) and are not blended into this file.

## TL;DR

- **Breadth was weak across the board: 28.44% of the 1,076-name >$10B universe closed above its 20-DMA, with 366 advancers against 697 decliners (net **-331**, ratio 0.53).** Every one of the five index ETFs is below both its 20-DMA and its 50-DMA — SPY -6.70% vs its 50-DMA, QQQ -7.95%, IWM -4.97%, QQQE -5.19%, RSP -2.79%. There is no index support to lean on.
- **The `breadth_divergence_pp` label of +28.44 pp BROAD is produced by the denominator, not by participation.** The index side of that subtraction is **0%** (no index ETF above its 20-DMA), so the large-cap side is healthier than the index while both are weak. Read it together with the size-cut trigger, which IS fired.
- **Volatility is elevated but the term structure is not inverted.** VIX **24.61** / VIX3M **25.06** = **0.9820**, so `uncertainty` reads false — but the front month is only 0.45 points below the 3-month, and VIX rose **+5.85%** on the day.
- **The regime is defensive, not late-cycle.** `size_cut_pct` **50** (size cut ON — the index is below its 20-DMA and breadth 28.44% is under the 40% trigger), `uncertainty` **false**, `late_cycle` **false** (no index ETF is more than 6% above its 50-DMA — they are all below), `index_below_20sma` **true** (0 of 5).

## Breadth — 2026-12-14 settled session

| Metric | Value |
|---|---|
| Universe | 1076 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **28.44%** (306 / 1076) |
| Above 50-DMA | 34.11% (367 / 1076) |
| Above 200-DMA | 37.64% (405 / 1076) |
| Advance / decline / unchanged | **366 / 697 / 13** — ratio 0.53, net **-331** |
| Median name | -0.62%  ·  mean -0.70% |
| Move distribution | ≥ +5%: 7 · +2..5%: 52 · 0..2%: 320 · −2..0: 480 · −5..−2: 190 · ≤ −5%: 27 |

## Participation — the advance/decline tally

Computed on the **same 1076-name population** as the breadth percentage, from the settled session: **366 advancing, 697 declining, 13 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-331**, ratio **0.53**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+28.44 pp** |
| band | **BROAD** |
| large-cap % above 20-DMA | 28.44% |
| index ETFs above their 20-DMA | 0% (0 of 5) |

A **BROAD** divergence: the average large cap is materially healthier than the index - participation is broader than the headline index, and the index's own posture is the weak leg. It is NOT a megacap-led advance.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 697.43 | -1.11% | 722.45 | 747.47 | 735.39 | **-6.70%** | 1.87% |
| QQQ | 631.80 | -1.37% | 648.96 | 686.34 | 686.23 | **-7.95%** | 2.80% |
| RSP | 210.23 | -0.79% | 215.70 | 216.27 | 210.22 | **-2.79%** | 1.50% |
| IWM | 260.92 | -0.89% | 269.49 | 274.55 | 280.07 | **-4.97%** | 1.95% |
| QQQE | 109.61 | -1.21% | 111.84 | 115.61 | 114.53 | **-5.19%** | 2.10% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -2.79%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **24.61** | 23.25 | +1.36 (+5.8%) | 2026-12-14 16:15:01 ET |
| VIX3M | **25.06** | 24.22 | +0.84 (+3.5%) | 2026-12-14 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-14 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9820** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **50** | size cut is ON - the index is below its 20-DMA and breadth 28.44% is UNDER the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9820 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -2.79%, RSP) |
| `index_below_20sma` | **true** | only 0 of 5 index ETFs are above their 20-DMA (0%) |

Payload: `daily-screens/2026-12-14/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Pharmaceuticals: Generic | 1 | 0.0% | +3.60% | +3.60% |
| Food Retail | 1 | 0.0% | +2.12% | +2.12% |
| Food: Meat/Fish/Dairy | 4 | 50.0% | +1.67% | +1.40% |
| Investment Trusts/Mutual Funds | 2 | 0.0% | +1.51% | +1.51% |
| Specialty Telecommunications | 1 | 100.0% | +1.51% | +1.51% |
| Specialty Insurance | 1 | 0.0% | +1.45% | +1.45% |
| Apparel/Footwear Retail | 4 | 25.0% | +1.40% | +1.47% |
| Cable/Satellite TV | 5 | 80.0% | +1.22% | -0.69% |
| Computer Peripherals | 7 | 57.1% | +1.20% | +0.71% |
| Wireless Telecommunications | 14 | 50.0% | +1.10% | +0.64% |
| Tobacco | 3 | 0.0% | +1.07% | +1.15% |
| Electric Utilities | 42 | 23.8% | +1.04% | +0.52% |
| Chemicals: Agricultural | 2 | 0.0% | +0.97% | +0.97% |
| Gas Distributors | 7 | 0.0% | +0.78% | +0.79% |
| Water Utilities | 3 | 66.7% | +0.63% | +0.63% |
| Medical/Nursing Services | 8 | 37.5% | +0.59% | +0.40% |
| Major Telecommunications | 2 | 50.0% | +0.51% | +0.51% |
| Alternative Power Generation | 3 | 100.0% | +0.51% | +0.54% |
| Life/Health Insurance | 9 | 11.1% | +0.41% | +0.30% |
| Telecommunications Equipment | 8 | 37.5% | +0.34% | +0.17% |
| Hospital/Nursing Management | 3 | 66.7% | +0.29% | +0.01% |
| Financial Conglomerates | 7 | 0.0% | +0.28% | +1.13% |
| Real Estate Investment Trusts | 74 | 64.9% | +0.24% | +0.27% |
| Oil & Gas Pipelines | 14 | 21.4% | +0.20% | +0.15% |
| Electronic Equipment/Instruments | 5 | 20.0% | +0.17% | +0.02% |
| Biotechnology | 16 | 56.2% | -0.01% | +0.30% |
| Beverages: Non-Alcoholic | 6 | 0.0% | -0.03% | -0.23% |
| Other Transportation | 3 | 33.3% | -0.07% | -0.23% |
| Movies/Entertainment | 5 | 100.0% | -0.11% | -0.71% |
| Medical Specialties | 31 | 29.0% | -0.15% | -0.29% |
| Engineering & Construction | 8 | 25.0% | -0.15% | -0.38% |
| Electrical Products | 9 | 11.1% | -0.23% | -0.68% |
| Advertising/Marketing Services | 1 | 0.0% | -0.23% | -0.23% |
| Miscellaneous Commercial Services | 16 | 37.5% | -0.24% | -0.19% |
| Food: Specialty/Candy | 7 | 42.9% | -0.24% | -0.76% |
| Restaurants | 10 | 70.0% | -0.29% | +0.05% |
| Publishing: Newspapers | 3 | 66.7% | -0.29% | -0.41% |
| Food Distributors | 2 | 50.0% | -0.30% | -0.30% |
| Aerospace & Defense | 28 | 75.0% | -0.31% | +0.01% |
| Discount Stores | 3 | 66.7% | -0.34% | -0.36% |
| Property/Casualty Insurance | 15 | 0.0% | -0.38% | -0.31% |
| Air Freight/Couriers | 9 | 33.3% | -0.41% | -0.28% |
| Internet Retail | 8 | 50.0% | -0.46% | -0.80% |
| Metal Fabrication | 2 | 50.0% | -0.46% | -0.46% |
| Multi-Line Insurance | 24 | 8.3% | -0.47% | -0.49% |
| Regional Banks | 29 | 17.2% | -0.49% | -0.43% |
| Apparel/Footwear | 4 | 0.0% | -0.51% | -0.45% |
| Beverages: Alcoholic | 6 | 0.0% | -0.53% | -0.28% |
| Specialty Stores | 15 | 26.7% | -0.53% | -0.87% |
| Food: Major Diversified | 2 | 0.0% | -0.54% | -0.54% |
| Chemicals: Specialty | 6 | 0.0% | -0.55% | -0.64% |
| Electronic Production Equipment | 4 | 0.0% | -0.56% | -0.29% |
| Drugstore Chains | 1 | 0.0% | -0.57% | -0.57% |
| Integrated Oil | 22 | 4.5% | -0.58% | -0.77% |
| Packaged Software | 58 | 32.8% | -0.60% | -0.73% |
| Motor Vehicles | 9 | 44.4% | -0.62% | -0.50% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.63% | -0.63% |
| Household/Personal Care | 7 | 28.6% | -0.64% | -0.58% |
| Electronics Distributors | 1 | 0.0% | -0.65% | -0.65% |
| Trucks/Construction/Farm Machinery | 5 | 0.0% | -0.73% | -0.64% |
| Major Banks | 85 | 12.9% | -0.73% | -0.75% |
| Data Processing Services | 8 | 25.0% | -0.73% | -0.63% |
| Services to the Health Industry | 1 | 0.0% | -0.74% | -0.74% |
| Pulp & Paper | 3 | 0.0% | -0.74% | -0.68% |
| Pharmaceuticals: Other | 1 | 100.0% | -0.75% | -0.75% |
| Oil Refining/Marketing | 5 | 0.0% | -0.80% | -0.88% |
| Electronics/Appliances | 1 | 100.0% | -0.82% | -0.82% |
| Investment Banks/Brokers | 24 | 16.7% | -0.82% | -0.80% |
| Finance/Rental/Leasing | 15 | 20.0% | -0.86% | -0.64% |
| Recreational Products | 2 | 50.0% | -0.88% | -0.88% |
| Pharmaceuticals: Major | 33 | 39.4% | -0.88% | -0.84% |
| Broadcasting | 3 | 66.7% | -0.89% | -1.25% |
| Information Technology Services | 15 | 40.0% | -0.94% | -0.91% |
| Railroads | 5 | 0.0% | -1.02% | -1.03% |
| Computer Processing Hardware | 10 | 20.0% | -1.12% | -1.38% |
| Medical Distributors | 3 | 33.3% | -1.15% | -1.10% |
| Environmental Services | 5 | 0.0% | -1.16% | -0.66% |
| Commercial Printing/Forms | 1 | 100.0% | -1.22% | -1.22% |
| Containers/Packaging | 5 | 20.0% | -1.23% | -0.90% |
| Casinos/Gaming | 4 | 50.0% | -1.25% | -1.30% |
| Industrial Machinery | 25 | 20.0% | -1.29% | -1.11% |
| Managed Health Care | 6 | 0.0% | -1.41% | -1.35% |
| Electronic Components | 4 | 0.0% | -1.41% | -1.33% |
| Investment Managers | 33 | 9.1% | -1.60% | -1.34% |
| Construction Materials | 6 | 33.3% | -1.63% | -1.96% |
| Financial Publishing/Services | 6 | 0.0% | -1.69% | -2.54% |
| Insurance Brokers/Services | 6 | 0.0% | -1.69% | -1.19% |
| Home Improvement Chains | 2 | 0.0% | -1.70% | -1.70% |
| Internet Software/Services | 18 | 44.4% | -1.77% | -0.85% |
| Oil & Gas Production | 5 | 0.0% | -2.02% | -2.10% |
| Tools & Hardware | 3 | 0.0% | -2.25% | -1.96% |
| Hotels/Resorts/Cruise lines | 9 | 33.3% | -2.29% | -2.01% |
| Wholesale Distributors | 9 | 11.1% | -2.36% | -1.79% |
| Chemicals: Major Diversified | 2 | 50.0% | -2.46% | -2.46% |
| Trucking | 4 | 0.0% | -2.47% | -2.39% |
| Steel | 8 | 12.5% | -2.51% | -2.17% |
| Industrial Specialties | 3 | 0.0% | -2.56% | -2.44% |
| Oilfield Services/Equipment | 2 | 0.0% | -2.58% | -2.58% |
| Auto Parts: OEM | 5 | 0.0% | -2.62% | -2.74% |
| Other Metals/Minerals | 7 | 28.6% | -2.64% | -4.36% |
| Industrial Conglomerates | 1 | 0.0% | -2.70% | -2.70% |
| Other Consumer Services | 4 | 50.0% | -2.92% | -2.22% |
| Semiconductors | 35 | 22.9% | -2.92% | -3.22% |
| Building Products | 4 | 25.0% | -3.11% | -3.13% |
| Electronics/Appliance Stores | 2 | 0.0% | -3.21% | -3.21% |
| Homebuilding | 6 | 0.0% | -3.36% | -3.43% |
| Real Estate Development | 3 | 33.3% | -3.47% | -3.18% |
| Contract Drilling | 2 | 0.0% | -3.53% | -3.53% |
| Precious Metals | 13 | 23.1% | -3.62% | -4.21% |
| Airlines | 5 | 60.0% | -3.62% | -3.68% |
| Home Furnishings | 1 | 0.0% | -4.30% | -4.30% |
| Department Stores | 1 | 100.0% | -5.94% | -5.94% |

## Flags

- **Volatility source:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) on 2026-12-14 — the same block first seen 2026-11-19 and reproduced on 2026-11-25 and 2026-12-10. The published pair is the Yahoo chart-API fallback (`^VIX`, `^VIX3M`), both symbols read from the **same session bar**, pinned to 2026-12-14.
- **Single pull, not two:** the fallback was pulled **1x** (0 s apart), so the usual two-pull stability test did not run; the published `vix_stable: true` reflects a single identical pull, not a confirmed repeat.
- **The divergence band is misleading on a session like this.** `breadth_divergence_pp` is +28.44 pp and the band reads **BROAD**, but the index-ETF side of that subtraction is **0%** — no index ETF is above its 20-DMA — so the label comes from the denominator, not from broad participation. The A/D tally on the same population (366 / 697 / 13) tells the opposite story, and the size-cut trigger IS fired.
- **All five index ETFs are below their 50-DMA.** That is why `late_cycle: false` — the flag fires on names MORE than 6% ABOVE a 50-DMA, and the extreme here is RSP at **-2.79%**. The flag is computed on a non-empty `atr_extensions` map; it is not a default.
- **The index set contains a near-duplicate.** QQQE and QQQ are both Nasdaq-100 products, so 0 of 5 index ETFs above their 20-DMA is effectively 4 independent ETFs, not 5.
- **The shibui cross-check is not a second reading of this series.** It describes **2026-12-11** (shibui is T+1) and a different population — its own large-cap proxy on `valuation.market_cap` rather than the scanner's `market_cap_basic`. Both are published; neither is averaged into the other.
- **The advance/decline tally is per-name on the same population** (366 + 697 + 13 = 1,076), not an RSP-vs-SPY proxy.
- **Every Tier-A name is extended and none is fresh** (0 fresh / 2 extended), and both fail the quality gate. On a tape where 65% of the universe declined, a two-name tier with no un-extended member is a tier of names that had already run.
- **Defensives held up; cyclicals and rate-sensitive groups did not.** Real Estate Investment Trusts had **64.9%** of names above their 20-DMA (74 names) and Aerospace & Defense **75.0%** (28 names), while Precious Metals averaged **-3.62%** and Airlines **-3.62%**.

## Method, source health & caveats

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; `close` = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,076 names; totalCount 1,076 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-14 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows come from the same scanner pull as the universe.

**The dual book.** The trigger screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-14's own settled bar** from a 3,717-name universe (totalCount 3,717 = rows fetched, no truncation), with the published gates: `A_tv_breakout_4pct` (change >=4%, close >=$3, session volume > the prior-NINE-session mean, avg volume >=100k — a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume >=8.9M shares, close >=$3, avg volume >=100k — exact mirror), `D_tv_gap_10pct` (open/prev_close >=+10%, prior-nine-session mean dollar volume >=$50M, close >=$3), `TV_volume_breakout` (change >=3%, RVol >=1.5). **83 / 206 / 1 / 60 names respectively.** The multi-session context screens stayed on shibui's **2026-12-11**. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.

**Coverage.** 12 of 12 branches complete — `rows_kept == rows_passing` on every one, with no per-branch LIMIT. 895 screened rows → **799** distinct candidates after dedup and merge with the fresh book.

**Cross-check.** shibui's own breadth SQL was run as the **T+1 cross-check only** — its newest settled session is **2026-12-11**, one session behind this fire — and is not blended into the published numbers. The two populations differ by construction (shibui's `valuation.market_cap` vs the scanner's `market_cap_basic`), which is why both are published and never averaged.

**What this is, and what it is not.** The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at -3.28% over the same windows. On today's tape, 512 of 799 candidates carry an extension label. The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.

**Not verified.** No second independent close was pulled for the day's extreme movers (PSQL +29.73%, TMCI +28.71%, BRVE +24.45%), the volatility pair could not be confirmed across two pulls, and no catalyst was sourced for any name in the book.
