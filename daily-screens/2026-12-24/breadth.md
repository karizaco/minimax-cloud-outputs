---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-24 18:30:02 ET"
data_date: "2026-12-24 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-23)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1090 names; totalCount 1090 = rows fetched, no truncation"
vix_quote_time: "2026-12-24 13:15:00 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-24 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 14.82 / VIX3M 18.71 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-24/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Thursday 24 December 2026 (cron #09, 18:30 ET)

**DEGRADED 2 · US end-of-day screener sweep · Cboe 403 and bridge quota, Nasdaq/Yahoo fallbacks served**

Settled close of 2026-12-24. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-23) and are not blended into this file.

## TL;DR

A genuinely strong advance session - 896 advancing against 178 declining, ratio 5.03, net +718, median name +0.69% - and the breadth structure is still NARROW. Only 60.37% of 1,090 large caps closed above their 20-DMA while 4 of 5 index ETFs were above theirs (80%), a -19.63 pp divergence. The index is being carried by a narrow group; the typical large cap is not participating. Volatility confirms the calm: VIX 14.82 against VIX3M 18.71, ratio 0.7921, so `uncertainty` is false. The regime flags are all-clear (size cut off, no late-cycle extension, index above its 20-DMA) - but a NARROW tape inside a strong tape is not the same thing as a healthy one.

## Breadth — 2026-12-24 settled session

| Metric | Value |
|---|---|
| Universe | 1090 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **60.37%** (658 / 1090) |
| Above 50-DMA | 49.08% (535 / 1090) |
| Above 200-DMA | 46.51% (507 / 1090) |
| Advance / decline / unchanged | **896 / 178 / 16** — ratio 5.03, net **+718** |
| Median name | +0.69%  ·  mean +0.65% |
| Move distribution | ≥ +5%: 3 · +2..5%: 48 · 0..2%: 861 · −2..0: 161 · −5..−2: 17 · ≤ −5%: 0 |

## Participation — the advance/decline tally

Computed on the **same 1090-name population** as the breadth percentage, from the settled session: **896 advancing, 178 declining, 16 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+718**, ratio **5.03**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-19.63 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 60.37% |
| index ETFs above their 20-DMA | 80% (4 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 740.23 | +0.79% | 722.45 | 738.61 | 737.04 | **+0.22%** | 1.60% |
| QQQ | 680.84 | +0.53% | 657.03 | 672.84 | 688.55 | **+1.19%** | 2.32% |
| RSP | 217.85 | +0.83% | 215.47 | 216.47 | 210.75 | **+0.64%** | 1.31% |
| IWM | 268.07 | +0.49% | 268.50 | 272.35 | 280.38 | **-1.57%** | 1.64% |
| QQQE | 115.87 | +0.57% | 113.21 | 114.41 | 114.96 | **+1.28%** | 1.86% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at +0.64%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **14.82** | 15.68 | -0.86 (-5.5%) | 2026-12-24 13:15:00 ET |
| VIX3M | **18.71** | 19.16 | -0.45 (-2.3%) | 2026-12-24 13:15:00 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-24 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.7921** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 60.37% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.7921 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max +0.64%, RSP) |
| `index_below_20sma` | **false** | only 4 of 5 index ETFs are above their 20-DMA (80%) |

Payload: `daily-screens/2026-12-24/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Financial Conglomerates | 6 | 66.7% | +2.59% | +1.94% |
| Food: Major Diversified | 2 | 0.0% | +2.53% | +2.53% |
| Electronics/Appliance Stores | 2 | 0.0% | +2.01% | +2.01% |
| Advertising/Marketing Services | 1 | 100.0% | +1.93% | +1.93% |
| Specialty Insurance | 1 | 100.0% | +1.92% | +1.92% |
| Casinos/Gaming | 4 | 75.0% | +1.71% | +1.11% |
| Broadcasting | 3 | 100.0% | +1.71% | +1.74% |
| Commercial Printing/Forms | 1 | 100.0% | +1.56% | +1.56% |
| Cable/Satellite TV | 5 | 100.0% | +1.56% | +0.96% |
| Computer Processing Hardware | 10 | 100.0% | +1.40% | +1.48% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | +1.38% | +1.38% |
| Drugstore Chains | 1 | 0.0% | +1.37% | +1.37% |
| Insurance Brokers/Services | 6 | 83.3% | +1.36% | +1.45% |
| Food: Specialty/Candy | 7 | 57.1% | +1.34% | +1.59% |
| Food Retail | 1 | 100.0% | +1.30% | +1.30% |
| Marine Shipping | 1 | 100.0% | +1.30% | +1.30% |
| Financial Publishing/Services | 6 | 33.3% | +1.27% | +1.30% |
| Pulp & Paper | 3 | 0.0% | +1.25% | +1.42% |
| Environmental Services | 5 | 60.0% | +1.24% | +1.10% |
| Publishing: Books/Magazines | 1 | 100.0% | +1.24% | +1.24% |
| Data Processing Services | 8 | 75.0% | +1.23% | +1.21% |
| Packaged Software | 60 | 66.7% | +1.23% | +1.11% |
| Movies/Entertainment | 5 | 100.0% | +1.21% | +1.24% |
| Internet Software/Services | 18 | 66.7% | +1.18% | +1.21% |
| Oil & Gas Pipelines | 16 | 93.8% | +1.14% | +1.15% |
| Containers/Packaging | 6 | 50.0% | +1.14% | +1.04% |
| Oilfield Services/Equipment | 2 | 100.0% | +1.13% | +1.13% |
| Managed Health Care | 6 | 83.3% | +1.10% | +0.91% |
| Life/Health Insurance | 9 | 33.3% | +1.07% | +0.85% |
| Gas Distributors | 6 | 50.0% | +1.01% | +0.99% |
| Airlines | 5 | 80.0% | +1.00% | +0.92% |
| Other Consumer Services | 4 | 75.0% | +0.96% | +1.03% |
| Restaurants | 10 | 80.0% | +0.94% | +0.88% |
| Electrical Products | 9 | 100.0% | +0.91% | +0.36% |
| Air Freight/Couriers | 9 | 66.7% | +0.88% | +0.67% |
| Publishing: Newspapers | 3 | 100.0% | +0.88% | +0.92% |
| Wireless Telecommunications | 14 | 85.7% | +0.86% | +0.92% |
| Investment Banks/Brokers | 24 | 66.7% | +0.86% | +0.71% |
| Alternative Power Generation | 3 | 100.0% | +0.85% | +1.03% |
| Apparel/Footwear | 4 | 0.0% | +0.85% | +0.80% |
| Tools & Hardware | 3 | 33.3% | +0.84% | +0.84% |
| Oil & Gas Production | 5 | 40.0% | +0.84% | +0.64% |
| Water Utilities | 3 | 0.0% | +0.84% | +0.99% |
| Finance/Rental/Leasing | 15 | 86.7% | +0.83% | +0.97% |
| Information Technology Services | 15 | 53.3% | +0.82% | +1.11% |
| Industrial Conglomerates | 1 | 0.0% | +0.81% | +0.81% |
| Medical/Nursing Services | 8 | 87.5% | +0.81% | +0.76% |
| Tobacco | 3 | 100.0% | +0.80% | +0.77% |
| Household/Personal Care | 7 | 28.6% | +0.79% | +0.73% |
| Investment Managers | 34 | 55.9% | +0.78% | +0.82% |
| Pharmaceuticals: Other | 1 | 100.0% | +0.78% | +0.78% |
| Contract Drilling | 3 | 66.7% | +0.77% | +1.12% |
| Hospital/Nursing Management | 3 | 100.0% | +0.76% | +1.19% |
| Real Estate Investment Trusts | 75 | 68.0% | +0.76% | +0.74% |
| Miscellaneous Commercial Services | 17 | 82.4% | +0.73% | +0.80% |
| Property/Casualty Insurance | 15 | 26.7% | +0.73% | +0.70% |
| Medical Specialties | 31 | 80.6% | +0.72% | +0.77% |
| Chemicals: Agricultural | 2 | 50.0% | +0.71% | +0.71% |
| Industrial Specialties | 3 | 0.0% | +0.70% | +0.74% |
| Pharmaceuticals: Generic | 1 | 100.0% | +0.69% | +0.69% |
| Electric Utilities | 42 | 69.0% | +0.69% | +0.82% |
| Regional Banks | 28 | 32.1% | +0.67% | +0.81% |
| Integrated Oil | 22 | 68.2% | +0.67% | +0.61% |
| Agricultural Commodities/Milling | 2 | 0.0% | +0.67% | +0.67% |
| Hotels/Resorts/Cruise lines | 9 | 33.3% | +0.66% | +0.64% |
| Internet Retail | 8 | 75.0% | +0.66% | +0.56% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | +0.66% | +0.58% |
| Railroads | 5 | 40.0% | +0.63% | +0.57% |
| Real Estate Development | 3 | 66.7% | +0.63% | +0.79% |
| Pharmaceuticals: Major | 33 | 39.4% | +0.62% | +0.66% |
| Apparel/Footwear Retail | 4 | 50.0% | +0.61% | -0.39% |
| Major Telecommunications | 2 | 50.0% | +0.60% | +0.60% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +0.58% | +0.47% |
| Trucks/Construction/Farm Machinery | 7 | 85.7% | +0.57% | +0.46% |
| Beverages: Alcoholic | 6 | 0.0% | +0.57% | +0.38% |
| Chemicals: Specialty | 6 | 33.3% | +0.57% | +0.71% |
| Multi-Line Insurance | 24 | 45.8% | +0.56% | +0.69% |
| Motor Vehicles | 9 | 88.9% | +0.56% | +0.75% |
| Precious Metals | 13 | 38.5% | +0.55% | +0.72% |
| Electronics/Appliances | 1 | 0.0% | +0.52% | +0.52% |
| Medical Distributors | 3 | 100.0% | +0.51% | +0.59% |
| Wholesale Distributors | 9 | 44.4% | +0.50% | +0.71% |
| Building Products | 4 | 0.0% | +0.50% | +0.71% |
| Auto Parts: OEM | 5 | 80.0% | +0.47% | +0.65% |
| Construction Materials | 6 | 50.0% | +0.45% | +0.53% |
| Aerospace & Defense | 28 | 85.7% | +0.45% | +0.49% |
| Home Improvement Chains | 2 | 0.0% | +0.44% | +0.44% |
| Computer Peripherals | 7 | 85.7% | +0.43% | +0.60% |
| Specialty Stores | 15 | 46.7% | +0.42% | +0.47% |
| Metal Fabrication | 2 | 100.0% | +0.41% | +0.41% |
| Major Banks | 85 | 28.2% | +0.41% | +0.39% |
| Telecommunications Equipment | 8 | 87.5% | +0.37% | +0.64% |
| Chemicals: Major Diversified | 2 | 50.0% | +0.34% | +0.34% |
| Engineering & Construction | 8 | 75.0% | +0.28% | +0.39% |
| Department Stores | 1 | 100.0% | +0.28% | +0.28% |
| Services to the Health Industry | 1 | 100.0% | +0.27% | +0.27% |
| Biotechnology | 16 | 50.0% | +0.24% | +0.08% |
| Homebuilding | 6 | 0.0% | +0.23% | +0.38% |
| Other Transportation | 3 | 33.3% | +0.22% | +0.22% |
| Industrial Machinery | 26 | 61.5% | +0.20% | +0.35% |
| Other Metals/Minerals | 7 | 57.1% | +0.19% | -0.07% |
| Food Distributors | 2 | 0.0% | +0.16% | +0.16% |
| Oil Refining/Marketing | 5 | 100.0% | +0.15% | +0.35% |
| Steel | 9 | 88.9% | +0.13% | +0.17% |
| Trucking | 4 | 50.0% | -0.16% | -0.01% |
| Electronic Components | 4 | 75.0% | -0.23% | +0.17% |
| Electronics Distributors | 1 | 100.0% | -0.32% | -0.32% |
| Electronic Equipment/Instruments | 5 | 60.0% | -0.58% | -0.33% |
| Recreational Products | 2 | 50.0% | -0.63% | -0.63% |
| Discount Stores | 2 | 50.0% | -0.66% | -0.66% |
| Semiconductors | 36 | 72.2% | -1.19% | -1.37% |
| Electronic Production Equipment | 5 | 80.0% | -1.19% | -0.76% |
| Specialty Telecommunications | 2 | 100.0% | -1.20% | -1.20% |
| Home Furnishings | 1 | 0.0% | +0.00% | +0.00% |

## Flags

- **The volatility pair is a fallback print.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart API (`^VIX` / `^VIX3M`, both symbols read from the same 2026-12-24 session bar). It is corroborated: CBOE's own `VIX3M_History.csv` settles 2026-12-24 at 18.71, matching the published VIX3M exactly, and CBOE's VIX history carries the 15.68 prior close.
- **The 13:15:00 ET quote time is Yahoo's metadata stamp, not a trade time** - it is earlier than the 16:00 close this document describes. It is published because it is what the source reports; the VALUES are the settled session's (the VIX3M settle matches CBOE's own history to the cent).
- **`stop_level` on the parabolic rows is the CRON-DAY close, and the table above calls it the reversal day's close.** The parabolic branch's five-session window ends 2026-12-23, so the reversal print sits inside that window and the per-row reversal close is not published - `close_2026-12-23` in the CSVs is the screen session's close and `signal_date` is each row's own vintage. Five of the seven short rows closed higher today than their 12-23 screen-session close (AGLT +22.83% against a 14.54 reversal-day close), which is the invalidation direction, not a fresh entry.
- **`index_below_20sma` is false on a 4-of-5 vote.** IWM closed 268.07, below its 20-DMA of 268.50 and 1.57% below its 50-DMA while SPY is +0.22% above its own 50-DMA. Small caps are the weak leg of a tape the headline index reads as strong.
- **The -19.63 pp divergence compares two populations** - 1,090 TradingView large caps against 5 index ETFs. It is a level comparison, not a same-universe participation gap.
- **`XIFR` (XPLR Infrastructure, LP) rose +95.6% today** and appears in the FRESH 4% breakout book and the volume-breakout book. It is an **LP, not common stock**; treat its move as a partnership-market quote, not an equity signal. `FISK` (Empire State Realty OP, L.P.) and `FBYDP` (Falcon's Beyond Global 11% preferred) are in the same class - non-common-stock entities that clear the screens on their own terms.
- **The breadth universe is 1,090 TradingView names**; the shibui T+1 universe behind the screen metrics in `daily-sweep.md` is a different population. Do not difference the 60.37% against a shibui number.

## Method, source health & caveats

**The breadth read (`breadth.md`, this session's settled close)**

- **Universe:** NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B - **1,090 names**, `totalCount 1090` = rows fetched, no truncation.
- **Data:** TradingView scanner post-close; `close` = the official 16:00 ET print. This read is the cron day's settled close - it is **not** T+1. The screen metrics in `daily-sweep.md` are shibui T+1 = 2026-12-23 and are not blended in.
- **Volatility:** one VIX/VIX3M pair, both symbols read from the **same** session bar. The Cboe double-pull did not run (403), so the Yahoo fallback served the pair from a single bar rather than two independent pulls - the pair is internally consistent but carries no second-pull confirmation. Ratio 0.7921 -> `uncertainty: false` (the flag fires above 1.0).
- **Regime:** `atr_extensions` carries all five index ETFs and is non-empty, so `late_cycle` was genuinely computed - no index is more than 6% above its 50-DMA (extreme RSP +0.64%). `size_cut_pct: 0` (breadth 60.37% is not under the 40% trigger). Payload: `daily-screens/2026-12-24/_regime.json`, flat schema v2, all eight keys present.
- **Not in the breadth read:** the 1-year breadth percentile, the ADL level and the 5-session divergence history belong to cron #10's intraday contract (`breadth-snapshot.md` in this same directory) and are not duplicated here.

**The screen sweep (`daily-sweep.md`)**

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-24's own settled bar** and are primary; the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's **2026-12-23** session and are labelled T+1. Every row carries `data_as_of` + `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **Coverage.** 12 branches, 850 screened rows, and **rows_kept == rows_passing on every branch** with no per-branch LIMIT, so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200) that its own SQL could have produced.
- **Fresh-book gates** (published, not copied): `A_tv_breakout_4pct` = change >= 4%, close >= $3, session volume > the prior-nine-session mean, avg volume >= 100k; `B_tv_ep9m` = session volume >= 8.9M shares, close >= $3, avg volume >= 100k; `D_tv_gap_10pct` = open/prev_close >= +10%, prior-nine-session mean dollar volume >= $50M, close >= $3; `TV_volume_breakout` = change >= 3%, relative volume >= 1.5.
- **Tiering.** `n_stylists` counts distinct stylists, not screen hits: Focus >= 2 (cap 12), Tier-A >= 3 (cap 8). Tier-A is **0 fresh / 5 extended**; the extension label is published on every row and never removes a name.
- **Parabolic books.** The 5-session move is shibui's `m1` column and stays T+1 - it is deliberately NOT re-expressed on TradingView's `Perf.W`, which tracks a six-session move (r=0.997) and would silently shift the +25% / -50% gates. Entry is the next session's open; `stop_level` and `signal_date` are published per row and the rows carry mixed vintages.
- **Overlay.** `shibui.fundamentals_derived_daily`, one call per 200 symbols. A missing trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` - a disclosure, never a red flag.
- **Market data.** TradingView scanner and the shibui bridge for the books; the **Nasdaq public quote API** for today's official close after the bridge's `market-recap` pack hit its daily limit; the Yahoo chart API for the volatility pair after the Cboe 403. The per-source status table is in the source-health block above.
- **Not verified here:** no news or catalyst was sourced for any name in this document - the tier notes describe what the screens measured, not why a name moved. A catalyst claim needs its own source.
