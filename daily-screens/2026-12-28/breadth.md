---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-28 18:30:00 ET"
data_date: "2026-12-28 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-24)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1092 names; totalCount 1092 = rows fetched, no truncation"
vix_quote_time: "2026-12-28 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-28 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 15.43 / VIX3M 18.25 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-28/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
status: degraded
degraded_sources: 2
run_status: on_time
---

# Breadth & Regime — End-of-Day — Monday 28 December 2026 (cron #09, 18:30 ET)

**DEGRADED 2 · US end-of-day screener sweep · Cboe 403; shibui holiday bar forced the session back to 2026-12-24**

Settled close of 2026-12-28. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-24) and are not blended into this file.

## TL;DR

A quiet, negative tape under a flat index. **481 advancing against 597 declining** (net -116, ratio 0.81) on 1,092 large caps, and the breadth structure is still **NARROW**: 61.26% closed above their 20-DMA against 4 of 5 index ETFs above theirs (80%), a **-18.74 pp** divergence — the index is held up by a narrow group while the typical large cap sits below it. Volatility rose into it (VIX **15.43**, +4.1% from 14.82, against VIX3M 18.25, ratio 0.8455), so `uncertainty` is still false, but the tape under the index was weaker than the index reads. The regime flags are all-clear — size cut off, no late-cycle extension, the index above its 20-DMA — and 48.44% of large caps are still above their 50-DMA.

## Breadth — 2026-12-28 settled session

| Metric | Value |
|---|---|
| Universe | 1092 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **61.26%** (669 / 1092) |
| Above 50-DMA | 48.44% (529 / 1092) |
| Above 200-DMA | 47.07% (514 / 1092) |
| Advance / decline / unchanged | **481 / 597 / 13** — ratio 0.81, net **-116** |
| Median name | -0.10%  ·  mean -0.17% |
| Move distribution | ≥ +5%: 0 · +2..5%: 26 · 0..2%: 468 · −2..0: 542 · −5..−2: 51 · ≤ −5%: 4 |

## Participation — the advance/decline tally

Computed on the **same 1092-name population** as the breadth percentage, from the settled session: **481 advancing, 597 declining, 13 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **-116**, ratio **0.81**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-18.74 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 61.26% |
| index ETFs above their 20-DMA | 80% (4 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 738.58 | -0.22% | 722.96 | 737.95 | 737.40 | **+0.09%** | 1.55% |
| QQQ | 678.67 | -0.32% | 658.41 | 671.86 | 688.96 | **+1.01%** | 2.25% |
| RSP | 217.72 | -0.06% | 215.44 | 216.52 | 210.87 | **+0.55%** | 1.25% |
| IWM | 267.21 | -0.32% | 268.17 | 272.20 | 280.48 | **-1.83%** | 1.57% |
| QQQE | 115.64 | -0.20% | 113.36 | 114.33 | 115.04 | **+1.15%** | 1.79% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +0.55%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **15.43** | 14.82 | +0.61 (+4.1%) | 2026-12-28 16:15:01 ET |
| VIX3M | **18.25** | 18.71 | -0.46 (-2.5%) | 2026-12-28 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-28 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8455** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 61.26% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8455 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +0.55%, RSP) |
| `index_below_20sma` | **false** | only 4 of 5 index ETFs are above their 20-DMA (80%) |

Payload: `daily-screens/2026-12-28/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Discount Stores | 2 | 100.0% | +3.89% | +3.89% |
| Recreational Products | 2 | 50.0% | +1.65% | +1.65% |
| Marine Shipping | 1 | 100.0% | +1.50% | +1.50% |
| Apparel/Footwear Retail | 4 | 50.0% | +1.46% | +1.20% |
| Agricultural Commodities/Milling | 2 | 50.0% | +1.42% | +1.42% |
| Electronic Production Equipment | 5 | 60.0% | +1.36% | +0.95% |
| Industrial Conglomerates | 1 | 100.0% | +1.25% | +1.25% |
| Electronics Distributors | 1 | 100.0% | +1.13% | +1.13% |
| Electronics/Appliances | 1 | 100.0% | +1.06% | +1.06% |
| Building Products | 4 | 0.0% | +0.98% | +1.20% |
| Electronic Equipment/Instruments | 5 | 60.0% | +0.97% | +0.23% |
| Contract Drilling | 3 | 100.0% | +0.87% | +0.79% |
| Trucking | 4 | 75.0% | +0.79% | +0.71% |
| Apparel/Footwear | 4 | 25.0% | +0.79% | +1.01% |
| Food: Major Diversified | 2 | 50.0% | +0.78% | +0.78% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +0.77% | +0.77% |
| Railroads | 5 | 100.0% | +0.75% | +0.66% |
| Managed Health Care | 6 | 100.0% | +0.71% | +0.75% |
| Food Distributors | 2 | 50.0% | +0.71% | +0.71% |
| Chemicals: Agricultural | 2 | 50.0% | +0.63% | +0.63% |
| Food: Specialty/Candy | 7 | 71.4% | +0.58% | +0.19% |
| Environmental Services | 5 | 60.0% | +0.56% | +0.52% |
| Specialty Insurance | 1 | 100.0% | +0.53% | +0.53% |
| Financial Publishing/Services | 6 | 50.0% | +0.50% | +0.60% |
| Beverages: Non-Alcoholic | 6 | 50.0% | +0.48% | +0.03% |
| Food Retail | 1 | 100.0% | +0.48% | +0.48% |
| Chemicals: Major Diversified | 2 | 50.0% | +0.47% | +0.47% |
| Medical Distributors | 3 | 100.0% | +0.47% | +0.52% |
| Restaurants | 10 | 70.0% | +0.42% | +0.47% |
| Pulp & Paper | 3 | 0.0% | +0.40% | -0.12% |
| Chemicals: Specialty | 6 | 50.0% | +0.40% | +0.29% |
| Tobacco | 3 | 100.0% | +0.40% | +0.29% |
| Semiconductors | 36 | 66.7% | +0.37% | +0.64% |
| Insurance Brokers/Services | 6 | 83.3% | +0.35% | +0.30% |
| Homebuilding | 6 | 0.0% | +0.30% | +0.07% |
| Oil Refining/Marketing | 5 | 100.0% | +0.28% | +0.45% |
| Casinos/Gaming | 4 | 100.0% | +0.28% | +0.17% |
| Electrical Products | 9 | 100.0% | +0.28% | +0.29% |
| Property/Casualty Insurance | 15 | 46.7% | +0.27% | +0.23% |
| Integrated Oil | 22 | 63.6% | +0.22% | +0.54% |
| Cable/Satellite TV | 5 | 100.0% | +0.20% | +0.62% |
| Containers/Packaging | 6 | 50.0% | +0.19% | +0.18% |
| Real Estate Development | 3 | 100.0% | +0.18% | +0.13% |
| Steel | 9 | 88.9% | +0.16% | -0.10% |
| Construction Materials | 6 | 50.0% | +0.15% | +0.18% |
| Real Estate Investment Trusts | 75 | 70.7% | +0.13% | +0.16% |
| Metal Fabrication | 2 | 100.0% | +0.13% | +0.13% |
| Tools & Hardware | 3 | 33.3% | +0.12% | +0.31% |
| Engineering & Construction | 9 | 77.8% | +0.11% | +0.03% |
| Industrial Machinery | 26 | 53.8% | +0.08% | -0.13% |
| Publishing: Newspapers | 3 | 100.0% | +0.08% | -0.23% |
| Services to the Health Industry | 1 | 100.0% | +0.08% | +0.08% |
| Auto Parts: OEM | 5 | 80.0% | +0.08% | +0.28% |
| Oilfield Services/Equipment | 2 | 100.0% | +0.05% | +0.05% |
| Multi-Line Insurance | 24 | 45.8% | +0.03% | +0.04% |
| Air Freight/Couriers | 9 | 66.7% | -0.01% | +0.07% |
| Hospital/Nursing Management | 3 | 100.0% | -0.03% | +0.06% |
| Medical/Nursing Services | 8 | 87.5% | -0.03% | +0.09% |
| Electronic Components | 4 | 75.0% | -0.04% | -0.20% |
| Gas Distributors | 6 | 50.0% | -0.05% | -0.14% |
| Regional Banks | 28 | 35.7% | -0.05% | -0.04% |
| Home Improvement Chains | 2 | 0.0% | -0.05% | -0.05% |
| Other Metals/Minerals | 7 | 57.1% | -0.06% | -0.38% |
| Life/Health Insurance | 9 | 44.4% | -0.06% | +0.58% |
| Electric Utilities | 41 | 80.5% | -0.08% | -0.03% |
| Investment Managers | 34 | 47.1% | -0.10% | -0.07% |
| Miscellaneous Commercial Services | 17 | 82.4% | -0.11% | +0.10% |
| Major Banks | 85 | 29.4% | -0.17% | -0.21% |
| Data Processing Services | 8 | 75.0% | -0.18% | -0.24% |
| Other Transportation | 3 | 33.3% | -0.21% | -0.14% |
| Information Technology Services | 15 | 46.7% | -0.23% | -0.41% |
| Publishing: Books/Magazines | 1 | 100.0% | -0.23% | -0.23% |
| Industrial Specialties | 3 | 0.0% | -0.23% | -0.33% |
| Finance/Rental/Leasing | 15 | 86.7% | -0.24% | -0.16% |
| Trucks/Construction/Farm Machinery | 7 | 71.4% | -0.26% | -0.31% |
| Specialty Stores | 15 | 53.3% | -0.27% | -0.30% |
| Pharmaceuticals: Major | 34 | 38.2% | -0.28% | -0.27% |
| Telecommunications Equipment | 8 | 87.5% | -0.29% | -0.47% |
| Wholesale Distributors | 9 | 44.4% | -0.31% | -0.40% |
| Water Utilities | 3 | 0.0% | -0.32% | -0.11% |
| Medical Specialties | 31 | 80.6% | -0.33% | -0.33% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | -0.35% | -0.30% |
| Electronics/Appliance Stores | 2 | 0.0% | -0.36% | -0.36% |
| Oil & Gas Pipelines | 16 | 87.5% | -0.38% | -0.28% |
| Broadcasting | 3 | 100.0% | -0.40% | -0.39% |
| Hotels/Resorts/Cruise lines | 9 | 22.2% | -0.40% | +0.02% |
| Major Telecommunications | 2 | 50.0% | -0.45% | -0.45% |
| Computer Peripherals | 7 | 85.7% | -0.46% | +0.06% |
| Aerospace & Defense | 28 | 78.6% | -0.52% | -0.29% |
| Home Furnishings | 1 | 0.0% | -0.53% | -0.53% |
| Drugstore Chains | 1 | 0.0% | -0.55% | -0.55% |
| Wireless Telecommunications | 14 | 85.7% | -0.63% | -0.31% |
| Alternative Power Generation | 3 | 100.0% | -0.68% | +0.31% |
| Airlines | 5 | 80.0% | -0.69% | -0.80% |
| Packaged Software | 61 | 70.5% | -0.70% | -0.43% |
| Advertising/Marketing Services | 1 | 100.0% | -0.71% | -0.71% |
| Investment Banks/Brokers | 24 | 54.2% | -0.75% | -0.18% |
| Beverages: Alcoholic | 6 | 0.0% | -0.84% | -0.61% |
| Other Consumer Services | 4 | 75.0% | -0.86% | -1.00% |
| Department Stores | 1 | 100.0% | -0.88% | -0.88% |
| Movies/Entertainment | 5 | 100.0% | -0.91% | -0.93% |
| Internet Software/Services | 18 | 66.7% | -0.97% | -0.92% |
| Internet Retail | 8 | 75.0% | -1.01% | -0.85% |
| Household/Personal Care | 7 | 28.6% | -1.07% | -0.65% |
| Precious Metals | 13 | 23.1% | -1.08% | -0.91% |
| Financial Conglomerates | 6 | 66.7% | -1.08% | -0.83% |
| Commercial Printing/Forms | 1 | 100.0% | -1.19% | -1.19% |
| Oil & Gas Production | 5 | 40.0% | -1.26% | -0.60% |
| Biotechnology | 16 | 37.5% | -1.27% | -0.82% |
| Pharmaceuticals: Generic | 1 | 100.0% | -1.81% | -1.81% |
| Motor Vehicles | 9 | 88.9% | -1.96% | -1.57% |
| Pharmaceuticals: Other | 1 | 100.0% | -2.02% | -2.02% |
| Computer Processing Hardware | 10 | 90.0% | -2.44% | -2.50% |
| Specialty Telecommunications | 2 | 50.0% | -2.61% | -2.61% |

## Flags

- **The volatility pair is a fallback print.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart API (`^VIX` / `^VIX3M`, both symbols read from the same 2026-12-28 session bar). The pair is internally consistent; it carries no second-pull confirmation.
- **The 16:15:01 ET quote time is Yahoo's metadata stamp, not a trade time.** It is published because it is what the source reports; the VALUES are the settled session's.
- **The screen-session anchor was corrected by hand.** shibui's newest ingested date on or before 2026-12-28 is **2026-12-25, a market holiday**, and it carries only 657 symbols against 10,387 on the last real session. The screen metrics in `daily-sweep.md` are therefore anchored on **2026-12-24**, forced explicitly — the `data_date` line in this file's front matter names that session. Fetched on the holiday anchor, seven of the twelve branches returned zero rows.
- **`index_below_20sma` is false on a 4-of-5 vote.** IWM closed 267.21, below its own 20-DMA of 268.17 and 1.83% below its 50-DMA, while SPY is +0.09% above its own 50-DMA. Small caps are the weak leg of a tape the headline index reads as flat.
- **The -18.74 pp divergence compares two populations** — 1,092 TradingView large caps against 5 index ETFs. It is a level comparison, not a same-universe participation gap.
- **`XIFR` (XPLR Infrastructure, LP) is an LP, not common stock.** It is in the Focus book with a +96.91% five-session move and RSI 82.3; treat the print as a partnership-market quote, not an equity signal.
- **Volatility moved against the price tape.** VIX +4.12% on a day the index closed within 0.35% of flat — the hedging bid rose even as the headline did not fall.
- **The breadth universe is 1,092 TradingView names**; the shibui T+1 universe behind the screen metrics in `daily-sweep.md` is a different population. Do not difference the 61.26% against a shibui number.

## Method, source health & caveats

**The screen sweep (`daily-sweep.md`)**

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-28's own settled bar** and are primary; the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's **2026-12-24** session and are labelled T+1. Every row carries `data_as_of` + `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended. 149 fresh names, 520 T+1 names, 569 distinct candidates (100 `fresh+t1`, 420 `t1`, 49 `fresh`).
- **The session anchor had to be corrected by hand.** shibui's `MAX(date)` for `stock_quotes` on or before the cron day returns **2026-12-25** — a Friday the NYSE was shut for Christmas — and that date carries only **657 symbols** against 10,387 on 2026-12-24. Fetched on that anchor, seven of the twelve branches returned **zero rows** (the ones that read a single session bar) while only the long-window branches survived, which looks exactly like a quiet tape. The run was re-fetched with the screen session forced to **2026-12-24**, and every branch then returned a plausible population (21 / 65 / 97 / 0 / 3 / 3 / 1 / 193 / 52 / 27 / 15 / 69). A zero-row branch is a failure signature, not a result — one branch is genuinely zero today (`D_qullamaggie_ep`, the $50M+ 10% gap tier, while its $5M-$50M sibling published 3 names).
- **Coverage.** 12 branches, 546 screened rows, and **rows_kept == rows_passing on every branch** with no per-branch LIMIT, so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200) that its own SQL could have produced.
- **Fresh-book gates** (published, not copied): `A_tv_breakout_4pct` = change >= 4%, close >= $3, session volume > the prior-nine-session mean, avg volume >= 100k; `B_tv_ep9m` = session volume >= 8.9M shares, close >= $3, avg volume >= 100k; `D_tv_gap_10pct` = open/prev_close >= +10%, prior-nine-session mean dollar volume >= $50M, close >= $3; `TV_volume_breakout` = change >= 3%, relative volume >= 1.5.
- **Tiering.** `n_stylists` counts distinct stylists, not screen hits: Focus >= 2 (cap 12), Tier-A >= 3 (cap 8). Tier-A is **0 fresh / 4 extended**; the extension label is published on every row and never removes a name. 295 of 569 candidates carry an extension label.
- **Parabolic books.** The 5-session move is shibui's `m1` column and stays T+1 — it is deliberately NOT re-expressed on TradingView's `Perf.W`, which tracks a six-session move (r=0.997) and would silently shift the +25% / -50% gates. Entry is the next session's open; `stop_level` and `signal_date` are published per row and **the rows carry mixed vintages** — AGLT's five-session move is measured on the 2026-12-24 session, so its trigger was published a session later than the fresh rows (ASST, MP).
- **Overlay.** `shibui.fundamentals_derived_daily`, one call per 200 symbols, 388 symbols covered: 57 `pass`, 280 `fail`, 51 `unknown`. A missing trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` — a disclosure, never a red flag.
- **Market data.** TradingView scanner for the fresh book and the settled breadth; the shibui bridge for the context branches, the CANSLIM growth half, the enrichment and the overlay; the bridge's **market-recap** pack for today's official close on all 15 book names; the Yahoo chart API for the volatility pair after the Cboe 403. The per-source status table is above.
- **Catalysts, and only where they were sourced.** USAR (Reuters, 23 Dec, via Yahoo Finance, 28 Dec): China weighing broad rare-earth export restrictions. MRNA -6.39% (GuruFocus, 28 Dec): propionic acidemia data. ASML +4.28%, the day's best large cap (Investing.com, 28 Dec): relief bounce after the president allowed the MATCH Act semiconductor export-control package to proceed without his signature. DLTR +4.26%, DG +3.52%, TGT +2.24% (Stoxlet, 28 Dec): consumer staples outperformed. **Not sourced for any other name** — the tier notes describe what the screens measured, and a catalyst claim needs its own source.

**The breadth read (`breadth.md`, this session's settled close)**

- **Universe:** NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B — **1,092 names**, `totalCount 1092` = rows fetched, no truncation.
- **Data:** TradingView scanner post-close; `close` = the official 16:00 ET print. This read is the cron day's settled close — it is **not** T+1. The screen metrics above are shibui T+1 = 2026-12-24 and are not blended in.
- **Volatility:** one VIX/VIX3M pair, both symbols read from the **same** session bar. The Cboe double-pull did not run (403), so the Yahoo fallback served the pair from a single bar rather than two independent pulls — the pair is internally consistent but carries no second-pull confirmation. Ratio 0.8455 -> `uncertainty: false` (the flag fires above 1.0).
- **Regime:** `atr_extensions` carries all five index ETFs and is non-empty, so `late_cycle` was genuinely computed — no index is more than 6% above its 50-DMA (extreme RSP +0.55%). `size_cut_pct: 0` (breadth 61.26% is not under the 40% trigger). Payload: `daily-screens/2026-12-28/_regime.json`, flat schema v2, all eight keys present.
- **Not in the breadth read:** the 1-year breadth percentile, the ADL level and the 5-session divergence history belong to cron #10's intraday contract (`breadth-snapshot.md` in this same directory) and are not duplicated here.
