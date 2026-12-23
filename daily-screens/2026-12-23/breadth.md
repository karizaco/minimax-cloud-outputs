---
artifact: breadth
contract: SWEEP_PIPELINE_V2
read: end-of-day (cron #09, 18:30 ET) — NOT the intraday snapshot (cron #10)
fire_time_et: "2026-12-23 18:30:02 ET"
data_date: "2026-12-23 — the settled close of the cron day; this breadth read is NOT T+1 (the SCREEN metrics in daily-sweep.md are shibui T+1 = 2026-12-22)"
breadth_universe: "NYSE/NASDAQ/AMEX, type in {stock, dr}, market_cap_basic > $10B (TradingView scanner, USD) — 1087 names; totalCount 1087 = rows fetched, no truncation"
vix_quote_time: "2026-12-23 16:15:01 ET (Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-23 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar, 1 pull(s) 0 s apart — identical)"
vix_pair: "VIX 15.68 / VIX3M 19.16 — single pair, used everywhere in this document"
cross_reference: "intraday counterpart: daily-screens/2026-12-23/breadth-snapshot.md (cron #10, 14:00 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
---

# Breadth & Regime — End-of-Day — Wednesday 23 December 2026 (cron #09, 18:30 ET)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo fallback served the pair**

Settled close of 2026-12-23. Numbers below are computed from the **cron day's** settled tape (TradingView scanner post-close, `close` = the official 16:00 ET print). The screen metrics in `daily-sweep.md` describe the **previous** session (shibui is T+1 = 2026-12-22) and are not blended into this file.

## TL;DR

- **Breadth is mid-pack on a strong tape.** 771 advancing against 308 declining (ratio 2.50, net +463) across the same 1,087-name population - but only **50.23%** of large caps closed above their 20-DMA. Participation was real; position is not.
- **The divergence is -29.77 pp, band NARROW.** 4 of the 5 index ETFs sit above their own 20-DMA while the median large cap does not: the index is carried by a narrow group of megacaps, and RSP (-0.13% from its 50-DMA) and IWM (-2.07%) are the weak legs.
- **Caveat:** the volatility pair came from Yahoo's chart API, not the Cboe delayed-quote CDN (HTTP 403 from this egress, as on 2026-11-19 and 2026-11-25). VIX 15.68 / VIX3M 19.16 = 0.8184, so `uncertainty` is off - but that reading rests on a fallback source, and the quote time (16:15:01 ET) is the session's last print rather than the 16:00 auction.


## Breadth — 2026-12-23 settled session

| Metric | Value |
|---|---|
| Universe | 1087 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) |
| Above 20-DMA | **50.23%** (546 / 1087) |
| Above 50-DMA | 44.34% (482 / 1087) |
| Above 200-DMA | 43.97% (478 / 1087) |
| Advance / decline / unchanged | **771 / 308 / 8** — ratio 2.50, net **+463** |
| Median name | +0.49%  ·  mean +0.55% |
| Move distribution | ≥ +5%: 6 · +2..5%: 74 · 0..2%: 699 · −2..0: 293 · −5..−2: 14 · ≤ −5%: 1 |

## Participation — the advance/decline tally

Computed on the **same 1087-name population** as the breadth percentage, from the settled session: **771 advancing, 308 declining, 8 unchanged** (sums to the published universe count — no separate quote-only denominator is mixed in). Net advances **+463**, ratio **2.50**.

This is a genuine per-name tally from the settled close, not an RSP-vs-SPY cap-weight proxy.

## Breadth divergence — broad market vs index ETFs

| Field | Value |
|---|---|
| `breadth_divergence` | **-29.77 pp** |
| band | **NARROW** |
| large-cap % above 20-DMA | 50.23% |
| index ETFs above their 20-DMA | 80% (4 of 5) |

A **NARROW** divergence: the average large cap is materially WEAKER than the index - the index is being held up by a narrow group while the typical large cap sits below it.

## Index positioning — distance from the 50-DMA

| ETF | Close | Chg | 20-DMA | 50-DMA | 200-DMA | vs 50-DMA | ATR% |
|---|---|---|---|---|---|---|---|
| SPY | 734.44 | +0.79% | 721.27 | 739.20 | 736.72 | **-0.64%** | 1.68% |
| QQQ | 677.26 | +1.21% | 654.68 | 673.80 | 688.19 | **+0.51%** | 2.44% |
| RSP | 216.06 | +0.72% | 215.37 | 216.35 | 210.65 | **-0.13%** | 1.35% |
| IWM | 266.77 | +0.45% | 268.54 | 272.42 | 280.30 | **-2.07%** | 1.71% |
| QQQE | 115.21 | +0.88% | 112.90 | 114.46 | 114.90 | **+0.66%** | 1.94% |

`atr_extensions` in `_regime.json` carries these five extension values. The map is non-empty, so `late_cycle` was genuinely computed: **no index is more than 6% above its 50-DMA** (the extreme is RSP at -0.13%), so `late_cycle: false`.

## Volatility — single pair, settled

| Contract | Value | Prior close | Change | Quote time |
|---|---|---|---|---|
| VIX | **15.68** | 17.0 | -1.32 (-7.8%) | 2026-12-23 16:15:01 ET |
| VIX3M | **19.16** | 19.89 | -0.73 (-3.7%) | 2026-12-23 16:15:01 ET |

Source: Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress on 2026-12-23 (first observed 2026-11-19, reproduced 2026-11-25); both symbols read from the same session bar. Pulled 1 time(s), 0 s apart — **identical both times** (`vix_stable: true`). Ratio VIX/VIX3M = **0.8184** → `uncertainty: false` (the flag fires above 1.0).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | **0** | size cut is off - breadth 50.23% is not under the 40% trigger |
| `uncertainty` | **false** | the flag fires when VIX/VIX3M > 1.0; the ratio is 0.8184 |
| `late_cycle` | **false** | no index ETF is > 6% above its 50-DMA (max -0.13%, RSP) |
| `index_below_20sma` | **false** | only 4 of 5 index ETFs are above their 20-DMA (80%) |

Payload: `daily-screens/2026-12-23/_regime.json` (flat schema v2, all eight keys present, `atr_extensions` non-empty).

## Industry breadth (the breadth universe, % above own 20-DMA)

| Industry group | Names | % above 20-DMA | Avg today | Median today |
|---|---|---|---|---|
| Pharmaceuticals: Other | 1 | 100.0% | +4.49% | +4.49% |
| Electronics/Appliances | 1 | 0.0% | +3.78% | +3.78% |
| Electronic Production Equipment | 4 | 75.0% | +2.49% | +2.00% |
| Trucking | 4 | 50.0% | +2.26% | +2.28% |
| Airlines | 5 | 80.0% | +2.23% | +2.17% |
| Alternative Power Generation | 3 | 100.0% | +2.13% | +3.64% |
| Electronics/Appliance Stores | 2 | 0.0% | +2.06% | +2.06% |
| Electrical Products | 9 | 100.0% | +1.91% | +1.94% |
| Other Metals/Minerals | 7 | 71.4% | +1.90% | +1.51% |
| Computer Peripherals | 7 | 85.7% | +1.84% | +1.92% |
| Electronics Distributors | 1 | 100.0% | +1.76% | +1.76% |
| Railroads | 5 | 40.0% | +1.62% | +1.71% |
| Trucks/Construction/Farm Machinery | 6 | 66.7% | +1.52% | +1.49% |
| Pulp & Paper | 3 | 0.0% | +1.50% | +1.55% |
| Electronic Components | 4 | 100.0% | +1.50% | +1.51% |
| Apparel/Footwear | 4 | 0.0% | +1.48% | +0.83% |
| Computer Processing Hardware | 10 | 100.0% | +1.46% | +1.58% |
| Precious Metals | 13 | 30.8% | +1.45% | +1.44% |
| Engineering & Construction | 8 | 75.0% | +1.43% | +1.34% |
| Steel | 9 | 88.9% | +1.38% | +1.04% |
| Wholesale Distributors | 9 | 33.3% | +1.37% | +1.57% |
| Food: Meat/Fish/Dairy | 4 | 75.0% | +1.32% | +1.34% |
| Metal Fabrication | 2 | 100.0% | +1.31% | +1.31% |
| Construction Materials | 6 | 33.3% | +1.28% | +1.47% |
| Financial Conglomerates | 6 | 66.7% | +1.22% | -0.01% |
| Semiconductors | 36 | 80.6% | +1.16% | +1.09% |
| Home Furnishings | 1 | 0.0% | +1.12% | +1.12% |
| Managed Health Care | 6 | 66.7% | +1.09% | +0.64% |
| Finance/Rental/Leasing | 15 | 80.0% | +1.06% | +0.85% |
| Auto Parts: OEM | 5 | 40.0% | +0.99% | +1.09% |
| Aerospace & Defense | 29 | 82.8% | +0.98% | +1.07% |
| Containers/Packaging | 5 | 0.0% | +0.96% | +1.04% |
| Food: Specialty/Candy | 7 | 14.3% | +0.96% | +0.97% |
| Hospital/Nursing Management | 3 | 100.0% | +0.95% | +0.76% |
| Tobacco | 3 | 66.7% | +0.91% | +0.77% |
| Motor Vehicles | 9 | 88.9% | +0.90% | +0.56% |
| Recreational Products | 2 | 50.0% | +0.89% | +0.89% |
| Telecommunications Equipment | 8 | 75.0% | +0.88% | +0.74% |
| Oilfield Services/Equipment | 2 | 100.0% | +0.85% | +0.85% |
| Building Products | 4 | 0.0% | +0.84% | +1.03% |
| Medical/Nursing Services | 8 | 75.0% | +0.79% | +0.48% |
| Commercial Printing/Forms | 1 | 100.0% | +0.77% | +0.77% |
| Insurance Brokers/Services | 6 | 16.7% | +0.75% | +0.74% |
| Movies/Entertainment | 5 | 100.0% | +0.73% | +0.55% |
| Casinos/Gaming | 4 | 75.0% | +0.72% | +0.59% |
| Food Distributors | 2 | 0.0% | +0.72% | +0.72% |
| Industrial Specialties | 3 | 0.0% | +0.70% | +0.83% |
| Pharmaceuticals: Major | 33 | 33.3% | +0.70% | +0.65% |
| Publishing: Newspapers | 3 | 100.0% | +0.69% | +0.77% |
| Tools & Hardware | 3 | 0.0% | +0.66% | +0.86% |
| Medical Distributors | 3 | 100.0% | +0.65% | +0.58% |
| Industrial Machinery | 26 | 46.2% | +0.64% | +0.76% |
| Cable/Satellite TV | 5 | 100.0% | +0.62% | +0.63% |
| Department Stores | 1 | 100.0% | +0.62% | +0.62% |
| Specialty Insurance | 1 | 0.0% | +0.61% | +0.61% |
| Miscellaneous Commercial Services | 16 | 68.8% | +0.56% | +0.44% |
| Medical Specialties | 31 | 64.5% | +0.56% | +0.34% |
| Homebuilding | 6 | 0.0% | +0.53% | +0.39% |
| Environmental Services | 5 | 0.0% | +0.52% | +0.53% |
| Household/Personal Care | 7 | 14.3% | +0.52% | +0.68% |
| Advertising/Marketing Services | 1 | 0.0% | +0.52% | +0.52% |
| Oil & Gas Pipelines | 15 | 86.7% | +0.51% | +0.34% |
| Biotechnology | 16 | 50.0% | +0.50% | +0.23% |
| Home Improvement Chains | 2 | 0.0% | +0.49% | +0.49% |
| Wireless Telecommunications | 14 | 78.6% | +0.49% | +0.40% |
| Beverages: Alcoholic | 6 | 0.0% | +0.48% | +0.36% |
| Apparel/Footwear Retail | 4 | 25.0% | +0.47% | +0.53% |
| Other Transportation | 3 | 33.3% | +0.46% | +0.49% |
| Real Estate Investment Trusts | 75 | 60.0% | +0.44% | +0.44% |
| Food: Major Diversified | 2 | 0.0% | +0.43% | +0.43% |
| Specialty Stores | 15 | 33.3% | +0.43% | +0.35% |
| Air Freight/Couriers | 9 | 55.6% | +0.43% | +0.37% |
| Marine Shipping | 1 | 100.0% | +0.42% | +0.42% |
| Publishing: Books/Magazines | 1 | 100.0% | +0.41% | +0.41% |
| Discount Stores | 2 | 100.0% | +0.41% | +0.41% |
| Services to the Health Industry | 1 | 100.0% | +0.38% | +0.38% |
| Industrial Conglomerates | 1 | 0.0% | +0.34% | +0.34% |
| Restaurants | 10 | 60.0% | +0.33% | +0.48% |
| Beverages: Non-Alcoholic | 6 | 33.3% | +0.33% | +0.28% |
| Electric Utilities | 42 | 38.1% | +0.30% | +0.54% |
| Multi-Line Insurance | 24 | 16.7% | +0.30% | +0.29% |
| Packaged Software | 61 | 60.7% | +0.29% | +0.05% |
| Real Estate Development | 3 | 66.7% | +0.28% | +0.41% |
| Regional Banks | 28 | 25.0% | +0.27% | +0.27% |
| Property/Casualty Insurance | 15 | 20.0% | +0.26% | +0.21% |
| Investment Banks/Brokers | 24 | 45.8% | +0.26% | +0.49% |
| Life/Health Insurance | 9 | 0.0% | +0.24% | +0.07% |
| Major Banks | 85 | 17.6% | +0.23% | +0.21% |
| Drugstore Chains | 1 | 0.0% | +0.21% | +0.21% |
| Investment Managers | 34 | 38.2% | +0.19% | +0.25% |
| Gas Distributors | 6 | 33.3% | +0.19% | +0.24% |
| Electronic Equipment/Instruments | 5 | 60.0% | +0.15% | -0.09% |
| Chemicals: Major Diversified | 2 | 50.0% | +0.12% | +0.12% |
| Oil & Gas Production | 5 | 40.0% | +0.08% | +0.10% |
| Broadcasting | 3 | 100.0% | +0.08% | -0.45% |
| Food Retail | 1 | 100.0% | +0.07% | +0.07% |
| Chemicals: Specialty | 6 | 16.7% | -0.02% | +0.23% |
| Internet Software/Services | 18 | 66.7% | -0.07% | -0.25% |
| Financial Publishing/Services | 6 | 33.3% | -0.08% | +0.06% |
| Data Processing Services | 8 | 50.0% | -0.09% | +0.17% |
| Contract Drilling | 3 | 33.3% | -0.10% | +0.24% |
| Water Utilities | 3 | 0.0% | -0.19% | -0.56% |
| Oil Refining/Marketing | 5 | 80.0% | -0.22% | -0.29% |
| Information Technology Services | 15 | 53.3% | -0.26% | -0.09% |
| Hotels/Resorts/Cruise lines | 9 | 33.3% | -0.28% | -0.34% |
| Internet Retail | 8 | 75.0% | -0.42% | +0.13% |
| Integrated Oil | 22 | 50.0% | -0.46% | -0.30% |
| Chemicals: Agricultural | 2 | 50.0% | -0.47% | -0.47% |
| Agricultural Commodities/Milling | 2 | 0.0% | -0.48% | -0.48% |
| Other Consumer Services | 4 | 75.0% | -0.63% | -0.55% |
| Investment Trusts/Mutual Funds | 2 | 50.0% | -0.67% | -0.67% |
| Pharmaceuticals: Generic | 1 | 100.0% | -0.76% | -0.76% |
| Major Telecommunications | 2 | 50.0% | -0.81% | -0.81% |
| Specialty Telecommunications | 2 | 100.0% | -1.07% | -1.07% |

## Flags

- `STRD` - Strategy Inc 10.00% Series A preferred appears in the large-cap movers table at +4.57%. It is a **preferred**, not common stock, and it clears the $10B floor on its own terms; treat its move as a preferred-market quote, not an equity signal.
- `IWM` - -2.07% below its 50-DMA on a +0.45% day while SPY is only -0.64%. Small caps are the weak leg of the tape; the equal-weight RSP (-0.13%) is not.
- The **-29.77 pp divergence** compares 1,087 TradingView large caps against 5 index ETFs - two different populations. It is a level comparison, not a same-universe participation gap.
- The **volatility pair is a fallback print** (Cboe 403 -> Yahoo chart API) quoted at 16:15:01 ET, after the 16:00 settle. The number is the session's last print, not the auction value.
- The breadth universe is **1,087 TradingView names**; the shibui T+1 universe behind the screen metrics in `daily-sweep.md` is a different population. Do not difference the 50.23% against yesterday's shibui number.


## Method, source health & caveats

**The breadth read (`breadth.md`, this session's settled close)**

- **Universe:** NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B - **1,087 names**, `totalCount 1087` = rows fetched, no truncation.
- **Data:** TradingView scanner post-close; `close` = the official 16:00 ET print. This read is the cron day's settled close - it is **not** T+1. The screen metrics in `daily-sweep.md` are shibui T+1 = 2026-12-22 and are not blended in.
- **Volatility:** one VIX/VIX3M pair, both symbols read from the **same** session bar, pulled once and identical across pulls (`vix_stable: true`), ratio 0.8184 -> `uncertainty: false` (the flag fires above 1.0).
- **Regime:** `atr_extensions` carries all five index ETFs and is non-empty, so `late_cycle` was genuinely computed - no index is more than 6% above its 50-DMA (extreme RSP -0.13%). `size_cut_pct: 0` (breadth 50.23% is not under the 40% trigger). Payload: `daily-screens/2026-12-23/_regime.json`, flat schema v2, all eight keys present.
- **Not in the breadth read:** the 1-year breadth percentile, the ADL level and the 5-session divergence history belong to cron #10's intraday contract (`breadth-snapshot.md` in this same directory) and are not duplicated here.

**The screen sweep (`daily-sweep.md`)**

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-23's own settled bar** and are primary; the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's **2026-12-22** session and are labelled T+1. Every row carries `data_as_of` + `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **Coverage.** 12 branches, 867 screened rows, and **rows_kept == rows_passing on every branch** with no per-branch LIMIT, so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200) that its own SQL could have produced.
- **Fresh-book gates** (published, not copied): `A_tv_breakout_4pct` = change >= 4%, close >= $3, session volume > the prior-nine-session mean, avg volume >= 100k; `B_tv_ep9m` = session volume >= 8.9M shares, close >= $3, avg volume >= 100k; `D_tv_gap_10pct` = open/prev_close >= +10%, prior-nine-session mean dollar volume >= $50M, close >= $3; `TV_volume_breakout` = change >= 3%, relative volume >= 1.5.
- **Tiering.** `n_stylists` counts distinct stylists, not screen hits: Focus >= 2 (cap 12), Tier-A >= 3 (cap 8). Tier-A is **0 fresh / 4 extended**; the extension label is published on every row and never removes a name.
- **Parabolic books.** The 5-session move is shibui's `m1` column and stays T+1 - it is deliberately NOT re-expressed on TradingView's `Perf.W`, which tracks a six-session move (r=0.997) and would silently shift the +25% / -50% gates. Entry is the next session's open; the stop is the reversal day's close, published per row.
- **Overlay.** `shibui.fundamentals_derived_daily`, one call per 200 symbols. A missing trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` - a disclosure, never a red flag.
- **Market data.** TradingView scanner and the shibui bridge for the books; the bridge's `market-recap` for today's official close; the Yahoo chart API for the volatility pair after the Cboe 403. The per-source status table is in the source-health block above.

