---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-15 18:30 ET"
data_date: "2026-12-15 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-14)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1065 names; totalCount 1065 = rows fetched, no truncation"
vix_quote_time: "2026-12-15 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-15 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 25.4 / VIX3M 25.83 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-15/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Tuesday 15 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US large-cap end-of-day sweep · Cboe volatility CDN blocked; pair from Yahoo**

Settled close of 2026-12-15. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-14) and are not blended into this file.

## TL;DR

- **Breadth was weak across the board: 20.94% of the 1,065-name >$10B universe closed above its 20-DMA, with 193 advancers against 866 decliners (net **-673**, ratio 0.22).** Every one of the five index ETFs is below both its 20-DMA and its 50-DMA — SPY -7.67% vs its 50-DMA, QQQ -8.37%, IWM -6.37%, QQQE -5.84%, RSP -4.05%. There is no index support to lean on.
- **The `breadth_divergence_pp` label of +20.94 pp BROAD is produced by the denominator, not by participation.** The index side of that subtraction is **0%** (no index ETF above its 20-DMA), so the large-cap side is healthier than the index while both are weak. Read it together with the size-cut trigger, which IS fired, and with the per-name A/D tally, which says the opposite of the band.
- **Volatility is elevated and the front month is catching up.** VIX **25.40** / VIX3M **25.83** = **0.9834**, so `uncertainty` reads false — but VIX rose **+3.21%** on the day and the gap to the 3-month is only 0.43 points, so the term structure is close to flat rather than comfortably contango.
- **The regime is defensive, not late-cycle.** `size_cut_pct` **50** (size cut ON — the index is below its 20-DMA and breadth 20.94% is under the 40% trigger), `uncertainty` **false**, `late_cycle` **false** (no index ETF is more than 6% above its 50-DMA — they are all below), `index_below_20sma` **true** (0 of 5).

## Breadth — 2026-12-15 settled session

| Metric | Value |
|---|---|
| Universe | 1065 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **20.94%** (223 / 1065) |
| Above 50-DMA | 27.14% (289 / 1065) |
| Above 200-DMA | 35.12% (374 / 1065) |
| Advance / decline / unchanged | **193 / 866 / 6** — ratio 0.22, net **-673** |
| Median name | -1.27%  ·  mean -1.16% |
| Move distribution | ≥ +5%: 10 · +2..5%: 39 · 0..2%: 150 · −2..0: 556 · −5..−2: 296 · ≤ −5%: 14 |

## Participation — the advance/decline tally

Computed on the **same 1065-name population** as the breadth percentage, from the settled session: **193 advancing, 866 declining, 6 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-673**, ratio **0.22**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **+20.94 pp** |
| band | **BROAD** |
| large-cap % above 20-DMA | 20.94% |
| index ETFs above their 20-DMA | 0% (0 of 5) |

A **BROAD** divergence: the average large cap is materially healthier than the index - participation is broader than the headline index, and the index's own posture is the weak leg. It is NOT a megacap-led advance.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 688.57 | -1.27% | 719.88 | 745.75 | 735.40 | **-7.67%** | 1.90% |
| QQQ | 626.53 | -0.83% | 647.20 | 683.75 | 686.33 | **-8.37%** | 2.77% |
| RSP | 207.44 | -1.33% | 215.12 | 216.20 | 210.23 | **-4.05%** | 1.55% |
| IWM | 256.57 | -1.67% | 268.67 | 274.02 | 280.03 | **-6.37%** | 1.99% |
| QQQE | 108.60 | -0.92% | 111.60 | 115.33 | 114.55 | **-5.84%** | 2.10% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -4.05%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **25.4** | 24.61 | +0.79 (+3.2%) | 2026-12-15 16:15:01 ET |
| VIX3M | **25.83** | 25.06 | +0.77 (+3.1%) | 2026-12-15 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-15 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.9834** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **50** | size cut is ON - the index is below its 20-DMA and breadth 20.94% is UNDER the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.9834 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -4.05%, RSP) |
| `index_below_20sma` | **true** | only 0 of 5 index ETFs are above their 20-DMA (0%) |

Payload: `daily-screens/2026-12-15/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Electronics/Appliances | 1 | 100.0% | +1.70% | +1.70% |
| Department Stores | 1 | 100.0% | +1.59% | +1.59% |
| Specialty Telecommunications | 1 | 100.0% | +1.57% | +1.57% |
| Computer Processing Hardware | 10 | 20.0% | +1.32% | -0.31% |
| Metal Fabrication | 2 | 50.0% | +1.03% | +1.03% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | +1.03% | +0.60% |
| Pharmaceuticals: Generic | 1 | 0.0% | +0.93% | +0.93% |
| Electronic Production Equipment | 4 | 25.0% | +0.73% | -0.05% |
| Oilfield Services/Equipment | 2 | 0.0% | +0.42% | +0.42% |
| Packaged Software | 58 | 37.9% | +0.42% | -0.31% |
| Precious Metals | 13 | 23.1% | +0.41% | +0.30% |
| Alternative Power Generation | 3 | 100.0% | +0.25% | +0.57% |
| Information Technology Services | 15 | 40.0% | +0.16% | -1.50% |
| Services to the Health Industry | 1 | 0.0% | +0.13% | +0.13% |
| Cable/Satellite TV | 5 | 80.0% | -0.03% | +0.26% |
| Beverages: Non-Alcoholic | 6 | 0.0% | -0.06% | +0.22% |
| Managed Health Care | 6 | 33.3% | -0.12% | -1.30% |
| Airlines | 5 | 60.0% | -0.20% | -0.74% |
| Casinos/Gaming | 4 | 75.0% | -0.28% | -1.69% |
| Electronics Distributors | 1 | 0.0% | -0.29% | -0.29% |
| Specialty Insurance | 1 | 0.0% | -0.33% | -0.33% |
| Movies/Entertainment | 5 | 100.0% | -0.35% | -0.26% |
| Chemicals: Major Diversified | 2 | 50.0% | -0.35% | -0.35% |
| Medical Specialties | 30 | 23.3% | -0.40% | -0.17% |
| Semiconductors | 35 | 22.9% | -0.48% | -0.37% |
| Electronics/Appliance Stores | 2 | 0.0% | -0.56% | -0.56% |
| Hospital/Nursing Management | 3 | 33.3% | -0.57% | -1.44% |
| Insurance Brokers/Services | 6 | 0.0% | -0.61% | -1.10% |
| Electric Utilities | 42 | 19.0% | -0.61% | -0.96% |
| Steel | 8 | 12.5% | -0.72% | -0.70% |
| Beverages: Alcoholic | 6 | 0.0% | -0.78% | -0.97% |
| Life/Health Insurance | 9 | 11.1% | -0.78% | -0.05% |
| Engineering & Construction | 8 | 12.5% | -0.78% | -1.09% |
| Electronic Components | 4 | 0.0% | -0.81% | -0.55% |
| Major Telecommunications | 2 | 50.0% | -0.85% | -0.85% |
| Commercial Printing/Forms | 1 | 100.0% | -0.90% | -0.90% |
| Broadcasting | 3 | 66.7% | -0.90% | -0.66% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.93% | -0.93% |
| Medical Distributors | 3 | 33.3% | -0.94% | -1.09% |
| Multi-Line Insurance | 24 | 4.2% | -1.02% | -0.79% |
| Household/Personal Care | 7 | 14.3% | -1.04% | -0.89% |
| Motor Vehicles | 9 | 22.2% | -1.05% | -1.47% |
| Computer Peripherals | 7 | 42.9% | -1.05% | -0.69% |
| Other Metals/Minerals | 7 | 28.6% | -1.08% | -1.05% |
| Environmental Services | 5 | 0.0% | -1.11% | -1.18% |
| Pharmaceuticals: Major | 33 | 36.4% | -1.11% | -1.16% |
| Real Estate Investment Trusts | 72 | 27.8% | -1.12% | -0.93% |
| Chemicals: Agricultural | 2 | 0.0% | -1.15% | -1.15% |
| Biotechnology | 16 | 43.8% | -1.16% | -1.80% |
| Real Estate Development | 3 | 33.3% | -1.17% | -1.36% |
| Investment Managers | 33 | 9.1% | -1.22% | -1.37% |
| Pharmaceuticals: Other | 1 | 0.0% | -1.25% | -1.25% |
| Data Processing Services | 8 | 25.0% | -1.29% | -1.95% |
| Internet Software/Services | 18 | 33.3% | -1.30% | -1.24% |
| Major Banks | 85 | 4.7% | -1.32% | -1.13% |
| Aerospace & Defense | 28 | 46.4% | -1.35% | -1.43% |
| Telecommunications Equipment | 8 | 25.0% | -1.35% | -1.55% |
| Publishing: Newspapers | 3 | 33.3% | -1.37% | -1.35% |
| Gas Distributors | 6 | 0.0% | -1.37% | -1.34% |
| Property/Casualty Insurance | 15 | 0.0% | -1.38% | -1.32% |
| Electrical Products | 8 | 12.5% | -1.38% | -2.07% |
| Industrial Machinery | 25 | 16.0% | -1.39% | -1.75% |
| Auto Parts: OEM | 4 | 0.0% | -1.40% | -0.96% |
| Wireless Telecommunications | 14 | 50.0% | -1.40% | -1.13% |
| Food: Specialty/Candy | 7 | 0.0% | -1.41% | -1.44% |
| Miscellaneous Commercial Services | 16 | 25.0% | -1.46% | -1.73% |
| Apparel/Footwear Retail | 4 | 0.0% | -1.48% | -1.35% |
| Electronic Equipment/Instruments | 5 | 20.0% | -1.49% | -1.62% |
| Investment Banks/Brokers | 24 | 4.2% | -1.50% | -1.11% |
| Railroads | 5 | 0.0% | -1.52% | -1.62% |
| Chemicals: Specialty | 6 | 0.0% | -1.58% | -2.04% |
| Trucks/Construction/Farm Machinery | 5 | 0.0% | -1.59% | -1.39% |
| Medical/Nursing Services | 7 | 28.6% | -1.67% | -1.24% |
| Water Utilities | 3 | 66.7% | -1.75% | -1.89% |
| Restaurants | 10 | 50.0% | -1.76% | -1.54% |
| Industrial Conglomerates | 1 | 0.0% | -1.80% | -1.80% |
| Regional Banks | 28 | 10.7% | -1.81% | -1.41% |
| Tobacco | 3 | 0.0% | -1.82% | -1.67% |
| Oil & Gas Pipelines | 15 | 6.7% | -1.84% | -1.75% |
| Other Transportation | 3 | 33.3% | -1.89% | -0.98% |
| Finance/Rental/Leasing | 15 | 13.3% | -1.92% | -2.08% |
| Discount Stores | 2 | 50.0% | -1.92% | -1.92% |
| Internet Retail | 8 | 50.0% | -1.98% | -1.49% |
| Trucking | 4 | 0.0% | -2.01% | -1.91% |
| Oil Refining/Marketing | 5 | 0.0% | -2.10% | -1.87% |
| Contract Drilling | 2 | 0.0% | -2.16% | -2.16% |
| Tools & Hardware | 3 | 0.0% | -2.25% | -2.04% |
| Hotels/Resorts/Cruise lines | 9 | 11.1% | -2.26% | -2.07% |
| Air Freight/Couriers | 9 | 11.1% | -2.28% | -2.14% |
| Drugstore Chains | 1 | 0.0% | -2.30% | -2.30% |
| Advertising/Marketing Services | 1 | 0.0% | -2.33% | -2.33% |
| Investment Trusts/Mutual Funds | 2 | 0.0% | -2.35% | -2.35% |
| Food Distributors | 2 | 0.0% | -2.44% | -2.44% |
| Construction Materials | 6 | 33.3% | -2.47% | -2.55% |
| Wholesale Distributors | 9 | 0.0% | -2.48% | -1.77% |
| Specialty Stores | 15 | 20.0% | -2.49% | -2.39% |
| Home Furnishings | 1 | 0.0% | -2.53% | -2.53% |
| Oil & Gas Production | 4 | 0.0% | -2.53% | -1.85% |
| Apparel/Footwear | 3 | 0.0% | -2.59% | -2.35% |
| Financial Publishing/Services | 6 | 0.0% | -2.61% | -2.81% |
| Industrial Specialties | 3 | 0.0% | -2.63% | -2.58% |
| Integrated Oil | 22 | 4.5% | -2.63% | -2.59% |
| Building Products | 4 | 0.0% | -2.65% | -2.78% |
| Recreational Products | 2 | 50.0% | -2.70% | -2.70% |
| Food: Major Diversified | 2 | 0.0% | -2.73% | -2.73% |
| Containers/Packaging | 5 | 0.0% | -2.85% | -3.10% |
| Homebuilding | 6 | 0.0% | -3.03% | -2.98% |
| Pulp & Paper | 3 | 0.0% | -3.08% | -2.75% |
| Other Consumer Services | 3 | 33.3% | -3.14% | -3.23% |
| Food Retail | 1 | 0.0% | -3.16% | -3.16% |
| Home Improvement Chains | 2 | 0.0% | -3.22% | -3.22% |
| Financial Conglomerates | 7 | 0.0% | -3.46% | -3.88% |

## Flags

- **Volatility source:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) on 2026-12-15 — the same block first seen 2026-11-19 and reproduced on 2026-11-25, 2026-12-10 and 2026-12-14. The published pair is the Yahoo chart-API fallback (`^VIX`, `^VIX3M`), both symbols read from the **same session bar**, pinned to 2026-12-15.
- **Single pull, not two:** the fallback was pulled **1x** (0 s apart), so the usual two-pull stability test did not run; the published `vix_stable: true` reflects a single identical pull, not a confirmed repeat.
- **The divergence band is misleading on a session like this.** `breadth_divergence_pp` is +20.94 pp and the band reads **BROAD**, but the index-ETF side of that subtraction is **0%** — no index ETF is above its 20-DMA — so the label comes from the denominator, not from broad participation. The A/D tally on the same population (193 / 866 / 6) tells the opposite story, and the size-cut trigger IS fired.
- **All five index ETFs are below their 50-DMA.** That is why `late_cycle: false` — the flag fires on names MORE than 6% ABOVE a 50-DMA, and the extreme here is RSP at **-4.05%**. The flag is computed on a non-empty `atr_extensions` map; it is not a default.
- **The index set contains a near-duplicate.** QQQE and QQQ are both Nasdaq-100 products, so 0 of 5 index ETFs above their 20-DMA is effectively 4 independent ETFs, not 5.
- **The shibui cross-check is not a second reading of this series.** It describes **2026-12-14** (shibui is T+1) and a different population — its own large-cap proxy on `valuation.market_cap` rather than the scanner's `market_cap_basic`. Both are published; neither is averaged into the other.
- **The advance/decline tally is per-name on the same population** (193 + 866 + 6 = 1,065), not an RSP-vs-SPY proxy.
- **The 10% open-gap branch returned ZERO names.** `D_tv_gap_10pct` published 0 of 0 on 2026-12-15 — no name gapped 10% at the open and cleared the $50M prior-nine-session dollar-volume floor. That is a real screen outcome, not a missing pull (`rows_passing: 0` = `rows_kept: 0`), but it means the book carries no fresh gap-up setup today.
- **Every Tier-A name is extended and none is fresh** (0 fresh / 4 extended), and three of the four fail or cannot clear the quality gate. On a tape where 81% of the universe declined, a four-name tier with no un-extended member is a tier of names that had already run.
- **The tape's leadership was narrow and thematic.** NET **+10.27%** and ORCL **+9.86%** led the $10B+ universe, and the decliners were led by Korean financials (SHG -7.91%, WF -7.73%, KB -7.16%) — a move concentrated in Korean financials, and nothing here attributes it to news. Nothing in this artifact attributes either leg to news.

## Method, source health & caveats

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; `close` = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,065 names; totalCount 1,065 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-15 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows come from the same scanner pull as the universe.

**The dual book.** The trigger screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-15's own settled bar** from a 3,712-name universe (totalCount 3,712 = rows fetched, no truncation), with the published gates: `A_tv_breakout_4pct` (change >=4%, close >=$3, session volume > the prior-NINE-session mean, avg volume >=100k — a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume >=8.9M shares, close >=$3, avg volume >=100k — exact mirror), `D_tv_gap_10pct` (open/prev_close >=+10%, prior-nine-session mean dollar volume >=$50M, close >=$3), `TV_volume_breakout` (change >=3%, RVol >=1.5). **70 / 228 / 0 / 48 names respectively.** The multi-session context screens stayed on shibui's **2026-12-14**. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.

**Coverage.** 12 of 12 branches complete — `rows_kept == rows_passing` on every one, with no per-branch LIMIT. 703 screened rows → **659** distinct candidates after dedup and merge with the fresh book (249 `fresh+t1`, 355 `t1`, 55 `fresh`).

**Cross-check.** shibui's own breadth SQL was run as the **T+1 cross-check only** — its newest settled session is **2026-12-14**, one session behind this fire — and is not blended into the published numbers. The two populations differ by construction (shibui's `valuation.market_cap` vs the scanner's `market_cap_basic`), which is why both are published and never averaged.

**What this is, and what it is not.** The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at -3.28% over the same windows. On today's tape, 430 of 659 candidates carry an extension label. The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.

**Not verified.** No second independent close was pulled for the day's extreme movers, the volatility pair could not be confirmed across two pulls, and no catalyst was sourced for any name in the book.
