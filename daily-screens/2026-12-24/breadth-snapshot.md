---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-24 14:00:02 ET"
data_date: "2026-12-23"
live_date: "2026-12-24"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 893 names"
vix_quote_time: "2026-12-24 13:05:00 ET (Yahoo chart API, 5m bar stamped 13:00:00 - the last COMPLETED bar of the shortened session; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 14.8 / VIX3M 18.7 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-24/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 3
---
_contract: breadth-artifact-v1 · data_date 2026-12-23 · universe 893 names · breadth 53.42% (pctile 41.1 · NORMAL) · divergence -26.58 pp (NARROW) · AD 694/199/0_

# Breadth & Regime Snapshot — Thursday, 24 December 2026 (intraday, cron #10)

**DEGRADED 3 - intraday breadth & regime snapshot - Cboe volatility feed blocked, no second volatility feed to confirm it, and the bridge quote allowance exhausted**

Intraday breadth read, fired **2026-12-24 14:00:02 ET**. The breadth numbers describe the **settled 2026-12-23 close** (shibui is T+1); the tape describes the **2026-12-24 session**, which the NYSE closed early at **13:00 ET** for the Christmas Eve holiday - so the tape is a closed holiday print, not a mid-session one. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer; the TradingView scanner plus the Yahoo chart API for the tape and the volatility pair, because the bridge's own quote pack was over its daily allowance when this fire ran. Not a replay - the fire was dispatched on schedule (stall_min: 0).

## TL;DR

- **Breadth improved materially but is still only mid-pack: 53.42% of the 893 large caps sit above their own 20-DMA on the settled 2026-12-23 session - the 41.1 percentile, NORMAL - with the 50-DMA split at 48.71% (percentile 26.6, NORMAL).** The settled advance/decline tally was **694 advancing / 199 declining / 0 unchanged**, ratio **3.487**, net **+495** - and the ten-session net is **+468** with the ADL slope at **+150.70 net advances per session**, the steepest rise in the published 10-session window. **4 of 5** index ETFs are above their own 20-DMA and **2 of 5** are above their own 50-DMA.
- **The divergence flipped to NARROW at -26.58 pp (36.9 percentile) - exactly as the previous read's flag said it would.** The large-cap universe rose from 46.81% to 53.42% above its own 20-DMA, and **RSP settled above its own 20-DMA**, lifting the index share from 3 of 5 to 4 of 5 (80.0%) while the spread fell from **-13.19 pp** to **-26.58 pp**. NARROW means the **cap-weighted index is healthier than the average large cap** - the index is carried by its biggest names while the median stock is not participating. The band has flipped in four of the last five sessions (-23.61 / -37.11 / -14.09 / -13.19 / -26.58 pp).
- **The caveat that changes how to read it: the live tape is a closed holiday print and none of it is in the settled numbers.** The NYSE shut at 13:00 ET, so this is the session close, not an intraday read. The move was a broad but thin US-China trade-truce rally - all 11 sectors green, **RSP +0.83% against SPY +0.79%** (equal weight ahead of cap weight for once) - yet the chip complex went the other way, **SMH -0.67%, MU -1.41%, INTC -1.60%**, with software carrying the index (**MSFT +1.40%, GOOGL +1.21%**). Volatility keeps easing, not inverting: VIX **14.8** vs VIX3M **18.7** (ratio 0.791), so the regime uncertainty flag reads **false** - but the pair is an unconfirmed Yahoo fallback (the Cboe CDN is HTTP 403) and it is the closing bar of an already-closed session.

## Breadth — 2026-12-23 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 893 |
| Above 20-DMA | 477 (53.42%) |
| Below 20-DMA | 416 (46.58%) |
| Above 50-DMA | 435 (48.71%) |
| Index ETFs above their own 20-DMA | 4 of 5 (80.0%) |
| Index ETFs above their own 50-DMA | 2 of 5 (40.0%) |
| Advance/decline — settled session | 694 advancing / 199 declining / 0 unchanged (A/D ratio 3.487) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **893 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-10 | 59 | 834 | 0 | -775 | 812 | -33.86 |
| 2026-12-11 | 459 | 429 | 5 | +30 | 842 | -72.44 |
| 2026-12-14 | 272 | 618 | 3 | -346 | 496 | -129.97 |
| 2026-12-15 | 177 | 715 | 1 | -538 | -42 | -199.51 |
| 2026-12-16 | 511 | 379 | 3 | +132 | 90 | -224.28 |
| 2026-12-17 | 728 | 163 | 2 | +565 | 655 | -194.34 |
| 2026-12-18 | 691 | 199 | 3 | +492 | 1147 | -119.56 |
| 2026-12-21 | 572 | 319 | 2 | +253 | 1400 | -46.58 |
| 2026-12-22 | 524 | 364 | 5 | +160 | 1560 | 36.41 |
| 2026-12-23 | 694 | 199 | 0 | +495 | 2055 | 150.7 |

**A/D ratio 3.487 today** (694 advancing / 199 declining). Over the last 10 sessions the net advances total **+468** and the ADL slope is **+150.70 net advances per session** (10-session A/D ratio 1.111). The ADL is cumulative from 2026-09-29, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (263 sessions, 2025-12-08 → 2026-12-23). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 53.42% | — | — |
| `breadth_pctile_1y` | 41.1 | — | NORMAL |
| `breadth_pct_50dma` | 48.71% | — | — |
| `breadth_pctile_1y_50dma` | 26.6 | — | NORMAL |
| `index_etfs_above_20dma` | 4 of 5 | 66.5 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -26.58 pp | NARROW | 36.9 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-17 | -23.61 |
| 2026-12-18 | -37.11 |
| 2026-12-21 | -14.09 |
| 2026-12-22 | -13.19 |
| 2026-12-23 | -26.58 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 266.77 | 268.54 | 272.42 | -2.07% | -1.22 |
| QQQ | 677.26 | 654.68 | 673.80 | +0.51% | 0.29 |
| QQQE | 115.21 | 112.90 | 114.46 | +0.66% | 0.46 |
| RSP | 216.06 | 215.37 | 216.35 | -0.13% | -0.13 |
| SPY | 734.44 | 721.27 | 739.20 | -0.64% | -0.56 |

## Live tape — 2026-12-24

The 2026-12-24 session is a **closed** print: the NYSE shut early at **13:00 ET** for the Christmas Eve holiday (it stays shut Friday 25 December), and this fire ran at 14:00:02 ET. So the tape below is the holiday-session **close**, read at the fire clock - not a mid-session quote. Quotes: the TradingView scanner, one targeted pull of 29 symbols (29 of 29 returned); the four index levels from the Yahoo chart API daily bars. SPY and RSP agree to the cent across both feeds (740.23 and 217.85).

| Index | Close | Chg % |
|---|---|---|
| S&P 500 | 7,430.93 | +0.71% |
| Nasdaq Composite | 25,187.15 | +0.63% |
| Dow Jones Industrial Average | 50,539.15 | +0.86% |
| Russell 2000 | 2,701.40 | +0.47% |

| Instrument | Role | Last | Chg % | Day range (low - high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 740.23 | +0.79% | 736.27 - 740.47 | 27,401,939 |
| QQQ | Nasdaq-100 | 680.84 | +0.53% | 678.54 - 683.49 | 18,068,187 |
| RSP | S&P 500 equal-weight | 217.85 | +0.83% | 216.35 - 218.10 | 4,249,587 |
| QQQE | Nasdaq-100 equal-weight | 115.87 | +0.57% | 115.56 - 116.29 | 138,707 |
| IWM | Russell 2000 | 268.07 | +0.49% | 266.73 - 268.88 | 8,303,118 |
| DIA | Dow Jones | 504.53 | +0.87% | 501.62 - 504.79 | 1,248,363 |
| SMH | VanEck Semiconductor | 448.65 | -0.67% | 445.68 - 454.37 | 4,319,374 |
| | | | | | |
| XLK | Technology | 167.56 | +0.45% | 166.79 - 168.28 | 3,581,948 |
| XLC | Communication services | 118.03 | +1.21% | 116.88 - 118.09 | 3,112,608 |
| XLE | Energy | 62.08 | +0.88% | 61.47 - 62.22 | 10,328,188 |
| XLI | Industrials | 169.66 | +0.65% | 168.37 - 169.99 | 2,741,271 |
| XLY | Consumer discretionary | 119.01 | +0.52% | 118.84 - 119.29 | 2,779,140 |
| XLRE | Real estate | 45.17 | +1.19% | 44.68 - 45.19 | 3,002,819 |
| XLF | Financials | 56.10 | +1.04% | 55.66 - 56.10 | 11,895,873 |
| XLB | Materials | 49.73 | +0.85% | 49.32 - 49.76 | 3,972,128 |
| XLU | Utilities | 43.69 | +0.78% | 43.35 - 43.71 | 6,446,602 |
| XLV | Health care | 181.48 | +0.96% | 180.09 - 181.50 | 3,368,938 |
| XLP | Consumer staples | 89.01 | +0.72% | 88.46 - 89.02 | 4,288,575 |
| XBI | SPDR S&P Biotech | 157.14 | +0.00% | 156.50 - 158.53 | 3,148,970 |
| | | | | | |
| NVDA | Nvidia | 141.83 | +0.72% | 139.88 - 143.57 | 114,588,107 |
| MSFT | Microsoft | 466.63 | +1.40% | 462.58 - 466.88 | 7,182,954 |
| GOOGL | Alphabet | 292.91 | +1.21% | 290.90 - 293.52 | 13,164,691 |
| AAPL | Apple | 345.67 | +0.95% | 342.60 - 345.83 | 12,869,980 |
| META | Meta Platforms | 736.89 | +0.91% | 729.51 - 744.64 | 5,356,398 |
| AMZN | Amazon | 274.21 | +0.35% | 273.15 - 275.60 | 13,815,917 |
| TSLA | Tesla | 393.52 | -0.13% | 393.00 - 399.50 | 13,629,347 |
| AVGO | Broadcom | 398.38 | -0.32% | 396.32 - 401.18 | 9,689,576 |
| MU | Micron | 760.19 | -1.41% | 755.28 - 783.35 | 15,413,925 |
| INTC | Intel | 57.07 | -1.60% | 56.53 - 58.18 | 38,320,865 |

**The tape in one line: a broad but thin holiday advance on a US-China trade-truce extension, and the chips were the weak leg of it.** All 11 SPDR sectors closed green, led by **XLC +1.21%**, **XLRE +1.19%** and **XLF +1.04%**, with **XLK** the laggard at **+0.45%** - the semiconductor complex went the other way: **SMH -0.67%**, **MU -1.41%**, **INTC -1.60%** and **AVGO -0.32%**, with **NVDA +0.72%** the only green name in the group. What carried the index was software and platform: **MSFT +1.40%**, **GOOGL +1.21%**, **AAPL +0.95%**, **META +0.91%**.

**Equal weight was slightly ahead of cap weight for the first time this week - the opposite of yesterday's tape.** **RSP +0.83% against SPY +0.79%**, and **QQQE +0.57% against QQQ +0.53%**. The small-cap line is the laggard regardless: **IWM +0.49%** against a **+0.71%** S&P 500. On the index: the **S&P 500 +0.71%** to 7,430.93, the **Nasdaq Composite +0.63%**, the **Dow +0.86%** and the **Russell 2000 +0.47%**.

**The driver was the trade truce, not the chips.** The US and China extended their trade truce by six months, and the press read it as a broad risk-on catalyst: Reuters had Wall Street ending higher on trade optimism and megacap gains, and midday coverage had the S&P 500 up 0.78% with chips recovering on easing trade friction. By the 13:00 close the chip leg had faded and the megacap leg had not - a nuance the headline index level hides. The President also said he would sign a chip bill. Volumes were subdued on the half session (SPY 27.4M shares), so the tape carries less information than a full session's.

**Movers on the day** (US-listed names above $2B market cap - a wider screen than the $10B breadth universe): **AGLT +22.83%** (Agility Robotics, extending on the 16 December Digit 5 order update and Morgan Stanley adding it to its Humanoid 100 list), **MAAS +18.94%**, **LYCA +10.19%**, **ONDS +10.00%**, **GLXY +8.85%**, **IREN +8.62%**, **XE +7.39%**, **MSTR +7.31%**, **GNRC +6.41%** (Piper Sandler said a proposed US rule on foreign-made grid equipment is milder than feared), **USAR +4.73%**. Laggards: **BIO.B -7.30%**, **ATEX -5.45%**, **VSAT -4.63%**, **MXL -4.39%**, **CXW -4.22%**, **GEO -4.14%**.

## Volatility — single pair, live

| Measure | Value |
|---|---|
| VIX | 14.8 |
| VIX3M | 18.7 |
| VIX / VIX3M | 0.791 |
| Prior settle | VIX 15.68 (-5.61%), VIX3M 19.24 (-2.81%) |
| Quote time | 2026-12-24 13:05:00 ET (5-minute bar stamped 13:00:00 ET, closed 13:05:00 ET) |
| Source | Yahoo chart API (^VIX / ^VIX3M) - FALLBACK, the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress |
| Print mode | regular hours — live print (Yahoo 5m bar pinned to the fire clock; it is the latest bar the feed carries for that session) |
| Stability | vix_stable: true - two pulls of the pair agreed |

One pair, used everywhere in this document. The curve is **not inverted** (0.791 < 1), so the regime uncertainty flag is **false**. Volatility keeps easing into the holiday - VIX **-5.61%** on the session from the prior settle, and the front month at 14.8 is a very calm reading. Both symbols were read from the **same** 5-minute bar, so the pair is one moment, not two. Two caveats: the print closed **13:05:00 ET**, which is the last bar of a session that had already shut at 13:00 ET, so this is the holiday-session closing volatility, not a mid-session quote; and the Cboe cross-check was unavailable from this egress (a second attempt on a different egress also failed), so the pair could not be confirmed against an independent feed.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **RSP is the marginal name in the '4 of 5 index ETFs above their own 20-DMA' count.** Its 2026-12-23 close of 216.06 sits **+0.32%** against its own 20-DMA (215.37) - a margin of **32 basis points**. RSP settled above that line, which is exactly what moved the index share from 3 of 5 to 4 of 5 and flipped the divergence from MATCHED (-13.19 pp) to **NARROW (-26.58 pp)**. The band, not the level, is decided by one ETF.
- **QQQ is the most extended name in the group: +3.45% above its own 20-DMA (677.26 vs 654.68)** on the settled session, while still +0.51% below its 50-DMA. That is a 20-DMA repair, not a trend change.
- **IWM is the only index ETF below its own 20-DMA** (266.77 vs 268.54, -0.66%) and the widest gap below its 50-DMA (-2.07%). Small caps are the weak leg of a 4-of-5 index count, and the live tape agrees: IWM +0.49% against a +0.71% S&P 500.
- **The settled advance/decline tally has ZERO unchanged names** - 694 advancing + 199 declining + 0 unchanged = 893, which is the universe count. A session with no flat closes in 893 large caps is unusual; the underlying closes carry more precision than the printed cents, so names that look flat still count as advancing or declining.
- **The volatility pair is an unconfirmed fallback.** It came from the Yahoo chart API because the Cboe delayed-quote CDN answered HTTP 403 from this egress and a retry on a second egress failed as well, so no independent feed corroborated it. It is also the closing print of a session that shut at 13:00 ET, not a mid-session reading.
- **GNRC's close disagrees across sources.** The scanner prints 239.55 (+6.41%) and the press printed 239.48-239.49 intraday, while one aggregator quotes 240.47. The scanner value is the one published here; the spread is a source disagreement, not a resolved number.
- **Volume is not comparable across the two layers.** The live tape is a half session (SPY 27.4M shares); the settled layer's volume sits in full sessions. No volume ratio in this artifact spans the two.

## Method, source health & caveats

- **Settled layer (shibui over the MCP-over-HTTP bridge):** universe NYSE/NASDAQ/AMEX, market cap > $10B, from the latest valuation row on or before **2026-12-23** -> **893 names**. The universe is **not frozen** - it moved 889 (last fire) -> **893** as the valuation rows refreshed, and the whole series is rebuilt on the current universe.
- **Universe drift re-anchors history, so yesterday's published numbers are restated.** On the current 893-name universe the 2026-12-22 session reads breadth **46.81%** and divergence **-13.19 pp**, against the 46.79% / -13.19 pp published in the 2026-12-23 artifact. Today's rebuild is the authoritative one; the delta is disclosed, not reconciled away.
- **Percentile window:** 263 sessions, 2025-12-08 -> 2026-12-23; percentiles are expanding against the history of the window itself.
- **Advance/decline:** a LAG() self-join over stock_quotes on the **same** indicator-joined large-cap population - 694 + 199 + 0 = 893 = the published universe, so the denominators match. The ADL is a level from **2026-09-29** (cumulative 2055.0); the 10-session slope is the rate, and the window is a full 10 sessions (2026-12-10 -> 2026-12-23).
- **Live layer:** the bridge's own quote pack (market-recap) returned **rate_limit_exceeded - daily limit reached for the BYO key tier (200 tool calls/day)**, so the tape was pulled from the **TradingView scanner** instead (one targeted call, 29 of 29 names returned, coverage assertion passed) and the four index levels from the **Yahoo chart API** daily bars. SPY and RSP agree to the cent across both feeds. Fallback used, disclosed.
- **Volatility:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress, so the pair came from the Yahoo chart API - both symbols from the **same** 5-minute bar (stamped 13:00:00 ET, closed 13:05:00 ET), pinned to the fire day and the fire clock. A retry of the Cboe URL on a second egress also failed, so **no independent second volatility feed** could confirm the pair. **3 degraded sources**: the blocked Cboe feed, the missing second volatility feed, and the exhausted bridge quote allowance.
- **Settled-vs-live split:** the breadth numbers are the 2026-12-23 settled close; the tape is the 2026-12-24 session, which the NYSE closed early at **13:00 ET** (Christmas Eve; the market stays shut Friday 25 December). The volatility print is that session's closing bar. They are never blended.
- **MCP availability probe:** catalog_ok total=178 finance_tools=0 - no finance MCP is registered on this runtime; the bridge carries the tradier, marketdata-app and market-recap packs. The Nasdaq rung is unreachable from this egress (known) and was not used.
- **atr_extensions** is populated for all five index ETFs (no empty map), and late_cycle is a computed value, not a default.
- **Not a replay:** the fire was dispatched on schedule (stall_min: 0, fire clock 14:00:02 ET). End-of-day counterpart: daily-screens/2026-12-24/breadth.md (cron #09, 18:30 ET).
