---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-28 14:00:01 ET"
data_date: "2026-12-24"
live_date: "2026-12-28"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 892 names"
vix_quote_time: "2026-12-28 14:00:00 ET (Yahoo chart API, 5m bar stamped 13:55:00 ET - the last COMPLETED bar at the 14:00:01 ET fire clock; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 15.71 / VIX3M 18.52 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-28/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 3
---
_contract: breadth-artifact-v1 · data_date 2026-12-24 · universe 892 names · breadth 64.46% (pctile 79.8 · NORMAL) · divergence -15.54 pp (NARROW) · AD 746/141/5_

# Breadth & Regime Snapshot — Monday, 28 December 2026 (intraday, cron #10)

**DEGRADED 3 · intraday breadth & regime snapshot · Cboe volatility feed blocked, Yahoo fallback bar off-grid, bridge second-source check disagreed**

## TL;DR

- **Breadth improved sharply but the index is still ahead of the average stock: 64.46% of the 892 large caps are above their own 20-DMA on the settled 2026-12-24 session - the 79.8 percentile, NORMAL - up from 53.36% the day before.** The 50-DMA split is 53.14% (percentile 36.1, NORMAL). The settled advance/decline tally was **746 advancing / 141 declining / 5 unchanged** - a ratio of **5.291** and a net of **+605**, with the ten-session net at **+1,837** and the ADL slope at **+239.51 net advances per session**, the steepest in the published window. **4 of 5** index ETFs are above their own 20-DMA and **4 of 5** above their own 50-DMA.
- **The divergence stays NARROW but it is now a hair from flipping: -15.54 pp (percentile 46.4).** That is inside the NARROW band, but the -15 pp threshold is only **0.54 pp** away, and the mechanism is visible: the large-cap universe rose 11.10 pp in one session while the index ETFs' own 20-DMA share did not move at all - it has been 4 of 5 for five straight sessions (-37.06 / -14.15 / -13.25 / -26.64 / -15.54 pp). NARROW means the **index is healthier than the average large cap** - the cap-weighted index is carried by its biggest names while the median stock is not participating.
- **The caveat that changes how to read it: the settled session is the 2026-12-24 CHRISTMAS-EVE HALF SESSION, and the live tape is down while breadth reads strong.** The NYSE shut at 13:00 ET on 2026-12-24, so the settled layer measures a 3.5-hour tape at roughly **1.94B shares against 4.4-6.1B on the full sessions** around it, and its 20-DMA crosses are computed against thinner closes. Nothing in that settled number is a full session's breadth. Separately, the volatility pair is a **Yahoo fallback** (the Cboe CDN answered HTTP 403 from this egress) and the **+11.10 pp** one-session breadth jump is a half-session artifact that a full session would not have produced at this magnitude - treat the level as provisional until a full session confirms it.

## Breadth — 2026-12-24 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 892 |
| Above 20-DMA | 575 (64.46%) |
| Below 20-DMA | 317 (35.54%) |
| Above 50-DMA | 474 (53.14%) |
| Index ETFs above their own 20-DMA | 4 of 5 (80.0%) |
| Index ETFs above their own 50-DMA | 4 of 5 (80.0%) |
| Advance/decline — settled session | 746 advancing / 141 declining / 5 unchanged (A/D ratio 5.291) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **892 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-11 | 458 | 429 | 5 | +29 | 1275 | -71.81 |
| 2026-12-14 | 271 | 618 | 3 | -347 | 928 | -129.5 |
| 2026-12-15 | 176 | 715 | 1 | -539 | 389 | -199.37 |
| 2026-12-16 | 509 | 380 | 3 | +129 | 518 | -224.48 |
| 2026-12-17 | 727 | 163 | 2 | +564 | 1082 | -194.84 |
| 2026-12-18 | 690 | 199 | 3 | +491 | 1573 | -120.3 |
| 2026-12-21 | 571 | 319 | 2 | +252 | 1825 | -47.48 |
| 2026-12-22 | 524 | 363 | 5 | +161 | 1986 | 35.43 |
| 2026-12-23 | 692 | 200 | 0 | +492 | 2478 | 149.49 |
| 2026-12-24 | 746 | 141 | 5 | +605 | 3083 | 239.51 |

**A/D ratio 5.291 today** (746 advancing / 141 declining). Over the last 10 sessions the net advances total **+1837** and the ADL slope is **+239.51 net advances per session** (10-session A/D ratio 1.521). The ADL is cumulative from 2026-09-30, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (263 sessions, 2025-12-09 → 2026-12-24). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 64.46% | — | — |
| `breadth_pctile_1y` | 79.8 | — | NORMAL |
| `breadth_pct_50dma` | 53.14% | — | — |
| `breadth_pctile_1y_50dma` | 36.1 | — | NORMAL |
| `index_etfs_above_20dma` | 4 of 5 | 66.9 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -15.54 pp | NARROW | 46.4 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-18 | -37.06 |
| 2026-12-21 | -14.15 |
| 2026-12-22 | -13.25 |
| 2026-12-23 | -26.64 |
| 2026-12-24 | -15.54 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 268.07 | 268.50 | 272.35 | -1.57% | -0.93 |
| QQQ | 680.84 | 657.03 | 672.84 | +1.19% | 0.66 |
| QQQE | 115.87 | 113.21 | 114.41 | +1.28% | 0.9 |
| RSP | 217.85 | 215.47 | 216.47 | +0.64% | 0.6 |
| SPY | 740.23 | 722.45 | 738.61 | +0.22% | 0.19 |

## Live tape — 2026-12-28

Live quotes via the bridge's `market-recap` (`get_quotes`), Yahoo-sourced and cross-checked inside the same call against a second quote source — **37/37 `agrees`**, zero disagreements and zero unavailable. Snapshot **2026-12-28 19:01:45 UTC (14:01:45 ET)**, mid-session: every instrument carries `market_state: open`. These are live prints, not settled closes.

| Index | Level | Chg % |
|---|---|---|
| S&P 500 | 7,410.65 | -0.27% |
| Nasdaq Composite | 25,047.89 | -0.55% |
| Dow Jones Industrial Average | 50,491.28 | -0.09% |
| Russell 2000 | 2,689.76 | -0.43% |

| Instrument | Role | Last | Chg % | Day range (low – high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 737.91 | -0.31% | 734.78 – 738.56 | 17,338,379 |
| QQQ | Nasdaq-100 | 677.19 | -0.54% | 672.19 – 677.91 | 17,409,781 |
| RSP | S&P 500 equal-weight | 217.55 | -0.14% | 217.01 – 217.88 | 4,499,771 |
| QQQE | Nasdaq-100 equal-weight | 115.37 | -0.43% | 114.87 – 115.51 | 62,538 |
| IWM | Russell 2000 | 267.07 | -0.37% | 266.60 – 268.25 | 7,822,973 |
| DIA | Dow Jones | 504.18 | -0.07% | 502.33 – 504.62 | 733,620 |
| | | | | | |
| SMH | VanEck Semiconductor | 446.78 | -0.42% | 440.56 – 447.86 | 4,197,292 |
| | | | | | |
| XLK | Technology | 166.64 | -0.55% | 165.27 – 166.83 | 3,596,918 |
| XLC | Communication services | 117.21 | -0.69% | 116.51 – 117.45 | 1,866,342 |
| XLE | Energy | 62.20 | +0.19% | 62.10 – 62.51 | 9,877,782 |
| XLI | Industrials | 169.54 | -0.07% | 169.19 – 169.81 | 2,709,411 |
| XLY | Consumer discretionary | 118.49 | -0.44% | 117.95 – 118.65 | 1,992,760 |
| XLRE | Real estate | 45.17 | +0.01% | 45.13 – 45.28 | 2,398,402 |
| XLF | Financials | 56.01 | -0.17% | 55.88 – 56.09 | 8,857,023 |
| XLB | Materials | 49.80 | +0.15% | 49.51 – 49.85 | 4,288,139 |
| XLU | Utilities | 43.66 | -0.06% | 43.58 – 43.84 | 4,618,819 |
| XLV | Health care | 181.54 | +0.04% | 180.95 – 181.91 | 3,148,867 |
| XLP | Consumer staples | 89.44 | +0.48% | 89.02 – 89.59 | 4,259,992 |
| XBI | SPDR S&P Biotech | 155.18 | -1.25% | 155.09 – 157.21 | 3,572,019 |
| | | | | | |
| GOOGL | Alphabet | 290.46 | -0.84% | 287.11 – 291.09 | 9,781,042 |
| MU | Micron | 743.00 | -2.24% | 725.32 – 747.08 | 17,141,765 |
| AVGO | Broadcom | 400.19 | +0.45% | 393.62 – 401.38 | 7,827,463 |
| TSLA | Tesla | 384.51 | -2.29% | 379.78 – 391.25 | 14,811,252 |
| INTC | Intel | 57.38 | +0.53% | 55.91 – 57.56 | 38,565,882 |
| NVDA | Nvidia | 140.44 | -0.98% | 137.71 – 140.93 | 86,931,681 |
| AMZN | Amazon | 274.12 | -0.03% | 271.91 – 274.95 | 11,152,242 |
| META | Meta Platforms | 730.95 | -0.81% | 722.00 – 733.00 | 5,717,176 |
| MSFT | Microsoft | 464.99 | -0.35% | 461.62 – 467.08 | 5,365,754 |
| AAPL | Apple | 344.39 | -0.37% | 342.71 – 347.99 | 10,993,981 |
| MRVL | Marvell | 159.33 | -0.80% | 155.76 – 160.87 | 5,811,347 |
| TSM | TSMC ADR | 345.10 | -0.86% | 341.38 – 345.54 | 5,450,041 |
| AMD | Advanced Micro Devices | 474.78 | -1.31% | 467.79 – 476.07 | 8,253,814 |

**The tape in one line: the AI-and-semiconductor complex is being sold while the average stock holds up — the first crack in the narrow leadership the settled breadth describes.** The **Nasdaq Composite -0.55%** and the **Nasdaq-100 -0.54%** lead the declines while the **Dow is only -0.09%** and the **S&P 500 -0.27%**. The chips are the worst of it: **SMH -0.42%**, **MU -2.24%**, **AMD -1.31%**, **TSM -0.86%**, **MRVL -0.80%**, **NVDA -0.98%**, with **TSLA -2.29%** and **GOOGL -0.84%** also dragging. Against that, the **equal-weight S&P 500 is -0.14% against SPY's -0.31%** — equal weight is holding up better than cap weight for the second straight session, and the **Nasdaq-100 equal-weight is -0.43% against QQQ's -0.54%**. Defensive sectors carry the index: **XLP +0.48%**, **XLE +0.19%**, **XLB +0.15%**, **XLV +0.04%**, **XLRE +0.01%** are green while **XLK -0.55%** and **XLC -0.69%** are the worst sectors. **XBI -1.25%** is the single worst ETF on the board — biotech is being hit with the risk complex.

**The driver is China's retaliation risk, and it cuts both ways.** President Trump said on Sunday he would let the **Export Controls Modernization Act of 2026** become law without his signature, tightening limits on advanced AI chip exports to China — which weighs on the semis and dampened the AI trade (Reuters, 11:59 ET: Dow -0.17%, S&P -0.43%, Nasdaq -0.79%). Beijing has threatened to answer with curbs on critical minerals, and that trade is being priced in the other direction: **USAR +12.77%** and **CRML +24.82%** on the screen's own read, with **MP +2.39%** giving back most of an early pop. A second, separate headline — **US strikes on Cuba's capital** — added the geopolitical risk premium to the same tape. The two headlines together are why the index is soft while the average stock is not.

**Movers on the day** (US-listed names above $2B market cap on NYSE/NASDAQ/AMEX — a wider screen than the $10B breadth universe; 2,057 names qualify): **CRML +24.82%** (Critical Metals, the rare-earth retaliation trade), **NLST +13.11%** (Netlist, the day's top gainer on a screen of 2,057 names), **USAR +12.77%**, **ADBT +8.31%**, **BOOT +7.27%**, **PLBL +4.68%**, **ANF +4.51%**, **AVEX +4.35%**, **DLTR +3.79%**, **MZTI +3.67%**, **KSS +3.62%**. Laggards: **AGLT -11.87%**, **MAAS -11.46%**, **MRNA -8.51%**, **WRBY -7.85%**, **BIO.B -7.30%**, **CBRS -7.29%**, **QNT -6.80%**. Two of those have reasons: **MRNA** fell 8% *despite* positive mRNA-3927 propionic-acidemia data (investors parsed the release and de-risked into year-end), and the quantum/AI complex (**CBRS -7.29%**, **QNT -6.80%**) sold with the chip complex. **CRML is below the $2B screen on the scan's cap filter** and is named from a targeted pull of the rare-earth names, so its +24.82% is the one mover figure here that is not on the same screen as the rest.

## Volatility — single pair, live

| Measure | Value |
|---|---|
| VIX | 15.71 |
| VIX3M | 18.52 |
| VIX / VIX3M | 0.848 |
| Prior settle | VIX 14.82 (+6.01%), VIX3M 18.70 (-0.96%) |
| Quote time | 2026-12-28 14:00:00 ET (5-minute bar stamped 13:55:00 ET, closed 14:00:00 ET) |
| Source | Yahoo chart API (^VIX / ^VIX3M) — FALLBACK, the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress |
| Print mode | regular hours — live print (Yahoo 5m bar pinned to the fire clock; it is the latest bar the feed carries for that session) |
| Stability | vix_stable: true - two independent pulls of the pinned bar agreed exactly |

One pair, used everywhere in this document. The curve is **not inverted** (0.848 < 1), so the regime uncertainty flag is **false**. Volatility is **up** on the session — the front month **+6.01%** to 15.71 while VIX3M is **-0.96%** to 18.52, so the front end is selling off against a calm back end and the curve is flattening hard, which is the same two-headline tape the equities are trading. Both symbols were read from the **same** on-grid 5-minute bar, so the pair is one moment, not two, and the quote time is the instant that bar **closed** (14:00:00 ET), not the stamp it was labelled with. One caveat: the Cboe cross-check was unavailable from this egress, so the pair rests on a single feed; a second opinion from the bridge's `market-recap` put ^VIX at 15.67 and ^VIX3M at 18.48 at 13:49 ET, within a few hundredths of the published pair, but its CNBC second-source check disagreed on ^VIX (15.79) and was unavailable for ^VIX3M.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The settled session is a half session (Christmas Eve), and the breadth jump lives in it.** The NYSE closed at 13:00 ET on 2026-12-24, and the settled layer's aggregate volume was **1,940,567,208 shares against 4,440,827,998 on 2026-12-22 and 6,079,981,043 on 2026-12-16** - roughly 40% of a normal session. The 20-DMA crosses on that thin tape are what produced the **+11.10 pp** jump from 53.36% to 64.46%: of the 892 names, **107 crossed above their 20-DMA and only 8 crossed below** (468 stayed above, 309 stayed below), taking the count from 476 to 575. A half session's closes are a smaller sample of the day's price discovery, so the level is real but its persistence is unproven.
- **IWM is the marginal name in the '4 of 5 index ETFs above their own 20-DMA' count.** Its 2026-12-24 close of **268.07 sits 0.16% BELOW its own 20-DMA (268.4955)** - a margin of less than half a point, and IWM is also the only one of the five below its 50-DMA (-1.57%). **RSP, by contrast, is 1.10% above its own 20-DMA**, so RSP is NOT the deciding name this time. Because the divergence is computed against the index ETFs' share, **IWM**'s 0.16% is what holds the reading at -15.54 pp instead of MATCHED.
- **The divergence band is decided by 0.54 pp.** At **-15.54 pp** the reading sits just inside NARROW; the NARROW threshold is **-15.0 pp**. One index ETF flipping to 5 of 5 would take the divergence to **-35.54 pp** and a flip to 3 of 5 would take it to **+4.46 pp (MATCHED)** - so the band label is on a knife edge, and the two neighbouring sessions (-26.64 and -13.25 pp) were on opposite sides of it.
- **The volatility pair is a Yahoo fallback whose bar the helper's own selector mis-picked.** The Cboe delayed-quote CDN answered **HTTP 403 (Cloudflare)** from this egress for every User-Agent, so the pair came from Yahoo's chart API. The helper's fallback selector chose an **off-grid bar stamped 13:50:31** (the live feed also carries an irregular trailing bar at the pull instant), while the last COMPLETED on-grid 5-minute bar at the 14:00:01 ET fire clock is the one stamped **13:55:00** - it closes at 14:00:00 ET. The published pair is therefore the Agent's own pinned pull (**VIX 15.71 / VIX3M 18.52**), not the helper's automated selection, and two independent pulls of that bar agreed exactly. The helper's own pick would have published **15.69 / 18.48** with a quote time of 13:55:31 ET - a quote that did not exist at the fire clock.
- **The bridge's second-source check disagreed on the volatility pair.** The bridge's own ^VIX quote of **15.67** (13:49 ET) agrees with the published 15.71 to within a few hundredths, but the CNBC check inside that same call printed **15.79** against the bridge's 15.67 - a **0.76%** gap, outside the feed's own 0.5% tolerance - and **^VIX3M had no second source at all** (unavailable). So the published pair is confirmed in level by an independent feed but **not** corroborated by the bridge's own cross-check, and the VIX3M leg has one source.
- **The ADL level is not comparable with the prior fire's.** The A/D window's first session moves with the settled date, so the base moved from **2026-09-29 to 2026-09-30** and the cumulative is rebased: the same 2026-12-23 session reads **ADL 2,055** in the 2026-12-24 artifact and **ADL 2,478** here, a **+423** difference that is pure rebasing, not market movement. The per-session nets are identical and are the comparable series; the ADL level across fires is not.
- **shibui carries a phantom 2026-12-25 session.** It holds **657 rows dated 2026-12-25** - a market holiday - with **volume 0** and closes **byte-identical to 2026-12-24 (657 of 657 match)**. Left alone it would have become the settled session and published a fake breadth read; the helper's index-ETF guard caught it (it demanded 5 ETF rows for 2026-12-25 and got 0), and the settled date was pinned to **2026-12-24**. Worth noting the guard is what stopped this, not the data.
- **Four names carry a NULL 50-DMA in the vendor data and the split counts them as below.** **ANT, BIP, LAMR and SYY** have fewer than 50 sessions of history in shibui (25, 24, 20 and 20 rows), so their `sma_50` column is NULL and the published 50-DMA split treats them as **below** their own 50-DMA. On their available partial averages **three of the four are in fact above** it, which is why an independent recomputation reads **477 above (53.48%)** against the published **474 (53.14%)** - a 3-name difference, not a data error. The 20-DMA split has no such gap: **575 above, 0 mismatches** across all 892 names.

## Method, source health & caveats

- **Settled layer (shibui over the MCP-over-HTTP bridge):** universe NYSE/NASDAQ/AMEX, market cap > $10B, from the latest valuation row on or before **2026-12-24** -> **892 names**. The universe is **not frozen** - it moved 893 (last fire) -> **892** as the valuation rows refreshed, and the whole series is rebuilt on the current universe, so the prior fire's 2026-12-23 session reads breadth 53.36% and divergence -26.64 pp here against the 53.42% / -26.58 pp it published. Today's rebuild is the authoritative one.
- **Independent recomputation of the breadth numbers.** Both headline splits were re-derived from raw closes rather than the vendor's indicator columns, as single-row aggregate queries (no paging, so no row loss): the 20-DMA split was recomputed for **all 892 names** from their own close series (**575 above = 64.46%, 0 mismatches** against the published column) and the 50-DMA split the same way (**474 above = 53.14%**, 0 mismatches among the 888 names with a full 50 bars; the four short-history names are flagged separately). The 20-DMA jump was decomposed name by name: of 892 names present in both sessions, **107 crossed above and 8 crossed below**, taking the count from 476 to 575.
- **Percentile window:** 263 sessions, 2025-12-09 -> 2026-12-24; percentiles are expanding against the history of the window itself.
- **Advance/decline:** a LAG() self-join over stock_quotes on the **same** indicator-joined large-cap population - 746 + 141 + 5 = **892** = the published universe, so the denominators match. The ADL is a level from **2026-09-30** (cumulative 3,083.0); the 10-session slope is the rate over a full 10-session window (2026-12-11 -> 2026-12-24).
- **Live layer:** the bridge's own quote pack (market-recap) served **37 of 37** instruments with **37/37 agreeing** against its second source - no fallbacks were needed on the tape, and every instrument carries market_state: open. The movers screen is the TradingView scanner over NYSE/NASDAQ/AMEX, type=stock, market cap > $2B (**2,057 names qualify**), sorted by change in both directions; the rare-earth names were pulled separately by ticker because CRML sits below the $2B cap filter.
- **Volatility:** the Cboe delayed-quote CDN answered **HTTP 403 (Cloudflare)** from this egress, so the pair came from the Yahoo chart API, read from the **same on-grid 5-minute bar stamped 13:55:00 ET** (closing 14:00:00 ET, the last COMPLETED bar at the 14:00:01 ET fire clock), pinned by the Agent. Two independent pulls of that bar agreed exactly. The bridge's independent ^VIX print (15.67 at 13:49 ET) is within a few hundredths of the published pair, but the CNBC check inside that call disagreed (15.79) and ^VIX3M had no second source. **3 degraded sources**: the blocked Cboe feed, the Yahoo fallback's off-grid bar selection, and the bridge's failed second-source check.
- **Settled-vs-live split:** the breadth numbers are the **2026-12-24** settled close - a **half session** (NYSE shut at 13:00 ET for the Christmas Eve holiday; the market was shut all day 2026-12-25, which is why shibui's 2026-12-25 rows are a stale copy of 2026-12-24 with zero volume). The tape is the **2026-12-28** session, live and mid-session. The volatility print belongs to the 2026-12-28 session. They are never blended.
- **MCP availability:** no finance MCP is registered in this runtime - the shibui and market-recap packs are reached directly over the HTTP bridge. The Nasdaq rung is unreachable from this egress (known) and was not used.
- **atr_extensions** is populated for all five index ETFs (no empty map), and late_cycle is a computed value, not a default. **Not a replay:** the fire was dispatched on schedule (stall_min: 0, fire clock 14:00:01 ET). End-of-day counterpart: daily-screens/2026-12-28/breadth.md (cron #09, 18:30 ET).
