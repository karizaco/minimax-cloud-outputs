---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-01 14:00:01 ET"
data_date: "2026-11-30"
live_date: "2026-12-01"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 888 names"
vix_quote_time: "2026-12-01 13:46:01 ET (Yahoo chart API ^VIX/^VIX3M, 5-minute bar - the last bar the feed carries for this session; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 19.45 / VIX3M 20.92 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-01/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-11-30 · universe 888 names · breadth 53.49% (pctile 39.6 · NORMAL) · divergence +13.49 pp (MATCHED) · AD 380/504/4_

# Breadth & Regime Snapshot — Tuesday, 01 December 2026 (intraday, cron #10)

**Intraday breadth read - 2026-12-01, snapshot at 14:00:01 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the *settled* **2026-11-30** session (shibui is T+1, so the newest ingested session is one session behind the cron day). The tape and the volatility pair are the **live 2026-12-01 session**, mid-session, roughly two and a half hours into regular trading. The two layers are never blended. Source of record for prices: the MCP-over-HTTP bridge's `market-recap`; for the settled breadth series: shibui over the same bridge. Not a replay - the fire was dispatched on schedule (`stall_min: 0`).

## TL;DR

- **Breadth slipped back on the settled 2026-11-30 session, and the participation tape turned negative with it.** **53.49%** of the 888 large caps sit above their own 20-DMA - the **39.6th percentile** (NORMAL) - down from 54.62% on 2026-11-27; the 50-DMA split is **58.45%** (54.6th percentile). The settled advance/decline tally was **380 advancing / 504 declining / 4 unchanged**, ratio **0.754**, net **-124** - a distribution session right after a **731/154** advance day. The ten-session net is still **-530**, but the ADL slope turned **positive at +30.93 net advances per session** (from **-75.72**), the first positive slope since 2026-11-13.
- **The divergence is the number that changes position sizing: +13.49 pp, MATCHED (60.0th percentile) - it has collapsed 21.13 pp off the 2026-11-27 reading of +34.62 pp, and about 20 pp of that collapse is the denominator, not the numerator.** The broad market gave up only **1.13 pp** of its own breadth, while the index-ETF leg went from **1 of 5** above its own 20-DMA to **2 of 5** as IWM crossed above. Today's live tape is broadly participated (**SPY +0.83%** against **RSP +0.45%**, a cap-weighted premium of only **0.38 pp** versus **0.79 pp** at the last fire, with **IWM +0.88%**), which is the direction that keeps the index leg improving.
- **Read the breadth layer as one session stale and the tape as live - and do not read the volatility crush as an all-clear.** The settled numbers describe **2026-11-30** (shibui is T+1), so Monday's session has not entered the breadth series at all. Volatility says the same thing: VIX **19.45** against VIX3M **20.92** = **0.9297**, the front month *below* the three-month, so `uncertainty` is **OFF** - the second consecutive fire in this shape, and the front month is **2.78 points** below the 2026-11-30 fire's 22.23 after a **11.31%** collapse today. That vol crush landed into a **+13 bp** move in the 10-year yield to **5.054%** and a **+4.71%** surge in WTI to **86.28** - oil and rates shocked higher while volatility fell, which is the one thing on this sheet that could turn out to be wrong.

## Breadth — 2026-11-30 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 888 |
| Above 20-DMA | 475 (53.49%) |
| Below 20-DMA | 413 (46.51%) |
| Above 50-DMA | 519 (58.45%) |
| Index ETFs above their own 20-DMA | 2 of 5 (40.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 380 advancing / 504 declining / 4 unchanged (A/D ratio 0.754) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **888 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-16 | 233 | 649 | 5 | -416 | -818 | -0.35 |
| 2026-11-17 | 165 | 720 | 1 | -555 | -1373 | -52.25 |
| 2026-11-18 | 386 | 497 | 3 | -111 | -1484 | -74.91 |
| 2026-11-19 | 79 | 804 | 3 | -725 | -2209 | -160.62 |
| 2026-11-20 | 174 | 709 | 4 | -535 | -2744 | -266.85 |
| 2026-11-23 | 752 | 132 | 4 | +620 | -2124 | -277.15 |
| 2026-11-24 | 576 | 308 | 4 | +268 | -1856 | -256.48 |
| 2026-11-25 | 676 | 205 | 7 | +471 | -1385 | -174.44 |
| 2026-11-27 | 731 | 154 | 3 | +577 | -808 | -75.72 |
| 2026-11-30 | 380 | 504 | 4 | -124 | -932 | 30.93 |

**A/D ratio 0.754 today** (380 advancing / 504 declining). Over the last 10 sessions the net advances total **-530** and the ADL slope is **+30.93 net advances per session** (10-session A/D ratio 0.887). The ADL is cumulative from 2026-09-03, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (260 sessions, 2025-11-17 → 2026-11-30). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 53.49% | — | — |
| `breadth_pctile_1y` | 39.6 | — | NORMAL |
| `breadth_pct_50dma` | 58.45% | — | — |
| `breadth_pctile_1y_50dma` | 54.6 | — | NORMAL |
| `index_etfs_above_20dma` | 2 of 5 | 45.4 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +13.49 pp | MATCHED | 60.0 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-11-23 | +29.05 |
| 2026-11-24 | +36.26 |
| 2026-11-25 | +44.14 |
| 2026-11-27 | +34.62 |
| 2026-11-30 | +13.49 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 273.60 | 273.59 | 276.72 | -1.13% | -0.68 |
| QQQ | 658.15 | 661.90 | 704.46 | -6.57% | -4.02 |
| QQQE | 112.97 | 113.09 | 117.18 | -3.59% | -2.71 |
| RSP | 217.70 | 217.48 | 215.03 | +1.24% | 1.2 |
| SPY | 732.92 | 737.14 | 756.63 | -3.13% | -2.9 |

## Live tape — 2026-12-01

Live quotes via the bridge's `market-recap` (`get_quotes`), Yahoo-sourced and cross-checked inside the same call against a second quote source - **38 of the 39 requested instruments cross-checked `agrees`, 0 disagreements**, and the single `unavailable` entry (`^VIX3M`) is a *second-source check that could not be made*, not a conflict between two values. Snapshot **2026-12-01 19:01:19-19:01:25 UTC (14:01:19-14:01:25 ET)**, mid-session: every instrument carries `market_state: open`. These are live prints, not settled closes.

| Instrument | Role | Last | Chg % | Day range (low - high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 739.03 | +0.83% | 733.44 - 739.61 | 20,291,669 |
| QQQ | Nasdaq-100 | 668.50 | +1.57% | 659.50 - 668.79 | 30,687,964 |
| RSP | S&P 500 equal-weight | 218.69 | +0.45% | 217.34 - 219.06 | 5,351,101 |
| QQQE | Nasdaq-100 equal-weight | 114.69 | +1.52% | 113.14 - 114.69 | 106,117 |
| IWM | Russell 2000 | 276.01 | +0.88% | 272.35 - 276.62 | 13,323,067 |
| DIA | Dow Jones | 509.87 | +0.48% | 506.61 - 510.33 | 1,266,242 |
| | | | | | |
| SMH | VanEck Semiconductor | 466.24 | +3.79% | 454.01 - 466.45 | 5,992,753 |
| XLK | Technology | 165.18 | +2.05% | 162.44 - 165.26 | 7,935,063 |
| XLC | Communication services | 110.92 | +1.52% | 109.03 - 111.16 | 5,252,583 |
| XLE | Energy | 63.14 | +1.48% | 62.92 - 63.90 | 18,435,999 |
| XLI | Industrials | 169.99 | +1.82% | 167.32 - 170.01 | 5,197,809 |
| XLY | Consumer discretionary | 121.12 | +0.69% | 119.36 - 121.33 | 7,524,930 |
| XLRE | Real estate | 43.40 | -0.66% | 43.27 - 43.86 | 5,395,625 |
| XLF | Financials | 57.06 | +0.34% | 56.91 - 57.27 | 16,039,343 |
| XLB | Materials | 51.84 | +0.01% | 51.34 - 52.03 | 7,335,068 |
| XLU | Utilities | 43.65 | +0.20% | 43.41 - 43.80 | 9,717,890 |
| XLV | Health care | 181.86 | -0.79% | 181.68 - 184.51 | 8,757,118 |
| XLP | Consumer staples | 90.26 | -1.04% | 90.22 - 91.30 | 13,217,149 |
| XBI | SPDR S&P Biotech | 160.76 | +0.31% | 158.31 - 161.68 | 3,794,627 |
| | | | | | |
| ^GSPC | S&P 500 index | 7,406.37 | +0.84% | 7350.23 - 7411.48 | - |
| ^IXIC | Nasdaq Composite | 24,778.68 | +1.22% | 24491.31 - 24793.27 | - |
| ^DJI | Dow Jones Industrial Average | 51,025.13 | +0.40% | 50703.33 - 51070.89 | - |
| ^RUT | Russell 2000 index | 2,773.13 | +0.80% | 2740.97 - 2778.13 | - |
| | | | | | |
| GOOGL | Alphabet | 300.37 | +1.77% | 294.55 - 301.68 | 20,832,673 |
| MU | Micron | 724.72 | +4.96% | 686.64 - 725.32 | 23,994,568 |
| AVGO | Broadcom | 345.25 | +6.46% | 330.00 - 345.66 | 12,811,835 |
| SNDK | SanDisk | 91.11 | +1.42% | 85.26 - 91.25 | 97,995,587 |
| MRVL | Marvell | 154.06 | +6.30% | 146.79 - 154.36 | 26,355,135 |
| TSM | TSMC ADR | 378.73 | +3.66% | 367.98 - 379.18 | 8,930,741 |
| TSLA | Tesla | 422.42 | +2.10% | 413.13 - 425.66 | 22,484,109 |
| INTC | Intel | 62.27 | +5.19% | 59.64 - 62.50 | 60,743,333 |
| AMD | Advanced Micro Devices | 461.39 | +7.86% | 434.77 - 463.10 | 19,673,637 |
| NVDA | Nvidia | 156.34 | +2.49% | 155.57 - 159.98 | 159,910,320 |
| AMZN | Amazon | 260.20 | +0.57% | 251.15 - 261.99 | 33,481,548 |
| META | Meta Platforms | 651.86 | +2.90% | 631.79 - 652.46 | 7,693,657 |
| MSFT | Microsoft | 475.76 | -2.35% | 471.96 - 484.80 | 20,109,656 |
| AAPL | Apple | 350.55 | -0.97% | 348.45 - 351.72 | 16,272,102 |

**The tape in one line: a semiconductor-led melt-up that is far less concentrated than the tape this read replaced.** The S&P 500 is **+0.83%** at 7,406.37 and the Nasdaq Composite **+1.22%** at 24,778.678, but the equal-weight S&P 500 (RSP) is **+0.45%** and the Russell 2000 (IWM) is **+0.88%**, so the cap-weighted premium over the equal-weight is only **0.38 pp** (SPY minus RSP) - against **0.79 pp** on the 2026-11-30 fire - and small caps are actually **ahead** of the S&P by **0.05 pp**. The Dow is **+0.48%**.

**Leadership is semiconductors, and it is decisive.** SMH is **+3.79%** - the strongest instrument on the sheet - with **AMD +7.86%**, **AVGO +6.46%**, **MRVL +6.30%**, **INTC +5.19%**, **MU +4.96%**, **TSM +3.66%** and **NVDA +2.49%**. The equal-weight Nasdaq (QQQE, **+1.52%**) is within **0.05 pp** of QQQ (**+1.57%**), which is the cleanest evidence on the sheet that this is not another megacap-only advance.

**The defensives were sold again, and staples and health care led the downside.** Consumer staples are **-1.04%**, health care **-0.79%** and real estate **-0.66%**, while materials (**+0.01%**) and utilities (**+0.20%**) barely moved. Financials (**+0.34%**) lagged the index, so this is a growth-and-energy rotation, not a broad risk-on.

**Microsoft is the one real drag.** MSFT is **-2.35%** on a session when the Nasdaq Composite is **+1.22%** and semiconductors are up 4-8%; AAPL is **-0.97%**. This run verified no news cause for either move, so the drag is reported as an unexplained tape observation and no catalyst is asserted.

**Cross-asset and overnight** (bridge `market_snapshot`, same pull, as_of 19:01:30 UTC):

| Instrument | Level | Chg |
|---|---|---|
| Nikkei 225 | 60,355.85 | +0.47% |
| Hang Seng | 22,800.89 | -0.44% |
| Shanghai Composite | 3,653.22 | -0.58% |
| FTSE 100 | 10,785.39 | +0.84% |
| DAX | 25,558.80 | +0.73% |
| S&P 500 future (live) | 7,412.75 | +0.84% |
| US 10-year yield | 5.054 | +2.66% |
| US Dollar Index (DXY) | 104.68 | +0.28% |
| WTI crude | 86.280 | +4.71% |
| Gold | 3,635.00 | -0.84% |
| Bitcoin | 60,740.87 | +2.01% |

**The cross-asset picture is the interesting part: rates and oil both shocked higher while volatility collapsed.** The 10-year yield is **5.054%**, up **13 bp** from 4.923%, and WTI is **+4.71%** at **86.28** - an energy shock that shows up in the tape as energy (**XLE +1.48%**) leading while staples and health care are sold. Gold is **-0.84%** and the dollar **+0.28%**, so this is not a flight to safety. The S&P 500 futures quote (**7,412.75, +0.84%**) is a live futures print, not a settlement, so it is context and not a published close.

## Volatility — single pair, live

**One pair, one source, one moment.** VIX **19.45** / VIX3M **20.92**, quoted **2026-12-01 13:46:01 ET**, both symbols read from the **same** 5-minute bar of the same session - the last bar the Yahoo feed carried for 2026-12-01 at the 14:00:01 ET fire clock.

| | Value | Prior close | Change |
|---|---|---|---|
| **VIX** | **19.45** | 21.93 | -11.31% |
| **VIX3M** | **20.92** | 22.65 | -7.64% |
| **VIX / VIX3M** | **0.9297** | - | front month **below** the 3-month - normal term structure |

**The ratio is below 1.0, so `uncertainty` is OFF, and the front month has just been crushed.** VIX fell **11.31%** to 19.45 while VIX3M fell **7.64%** to 20.92 - a **1.47 point** gap between the legs, with the front month **1.47 points** below the three-month. The near-term event-risk premium has been pulled out of the front of the curve: this is the normal, non-inverted shape. It is also the second consecutive fire with the pair in this shape - the 2026-11-30 fire published VIX 22.23 / VIX3M 22.83 - so the front month has given back a further **2.78 points** in two sessions. The pair is the **live print** for this session: the 13:46:01 bar is the latest bar the feed carried for 2026-12-01 when it was pulled at the fire clock, so this is a live mid-session volatility read, not a reconstruction. The Cboe delayed-quote CDN (the venue's own feed, the primary source for this routine) answered **HTTP 403** from this egress, so this pair is the Yahoo chart-API fallback; an independent read of the same pair from the bridge quote feed at 13:46 ET gave VIX **19.46** and VIX3M **20.93** - within **0.01** on both legs - and the `source` string in `_regime-intraday.json` names the fallback.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **IWM's 20-DMA crossing - the entire ETF-leg repair - is 0.008 points wide, and it is carrying the headline.** IWM closed at **273.60** against a 20-DMA of **273.592** (0.0029% above it). That single crossing is what moved the index-ETF leg from **1 of 5** to **2 of 5** and, with it, about **20 pp** of the divergence's 21.13 pp collapse. Read the divergence as MATCHED, but weight the ETF leg accordingly: on a normal-size crossing the spread would still be near BROAD.
- **The universe drifted from 884 to 888 names, and that re-anchored the published history, not just today's count.** Today's rebuild of the already-published 2026-11-27 session reads **54.62%** / **731 advancing / 154 declining** and a divergence of **+34.62 pp**, against the **54.86%** / **727-154-3** and **+34.86 pp** published on 2026-11-30 for the same session. The published 2026-11-30 artifact was not wrong; the market-cap floor is applied to the latest `valuation` row, and those rows refresh. The delta is disclosed here, not reconciled away - the series is not re-based to hide it.
- **MSFT is -2.35% on a day the Nasdaq Composite is +1.22% and semiconductors are up 4-8%, and this run verified no news cause for it.** AAPL is -0.97% on the same tape. The drag is reported as an unexplained observation; no catalyst is asserted for either name because none was sourced. It matters because a 2.35% Microsoft drag is roughly a third of the Nasdaq's headline move.
- **The live tape is bouncing off a depressed base, not breaking out.** QQQ closed at **658.15** against a 50-DMA of **704.46** (-6.57%), SPY **732.92** against **756.63** (-3.13%), and QQQE -3.59%. Today's **+1.57%** in QQQ is a move back toward the mean from well below it, so the live strength and the still-negative `late_cycle` reading are the same fact seen twice.
- **The volatility pair's second-source check was unavailable for `^VIX3M` - not a disagreement, but not a confirmation either.** The Cboe delayed-quote CDN (the venue's own feed) answered **HTTP 403** from this egress, so the pair is the Yahoo chart-API fallback; the bridge's quote feed agreed to within 0.01 on both legs but its CNBC cross-check could not be made for one symbol.

## Method, source health & caveats

### Method

- **Two layers, never blended.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-11-30** session from shibui (T+1, so the newest ingested session is one session behind the 14:00:01 ET fire on 2026-12-01). The tape and the volatility pair are the **live 2026-12-01 session**. `data_date` and `live_date` are separate front-matter fields for exactly this reason.
- **The universe is not frozen:** NYSE/NASDAQ/AMEX, market cap > $10B, applied to the latest `valuation` row. Today's count is **888 names**, up from 884 at the last fire; the rebuild delta in the already-published 2026-11-27 session is disclosed in Flags, not reconciled away.
- **Percentile windows:** the 1-year percentile is the inclusive rank of the level in its own trailing distribution (260 sessions, 2025-11-17 to 2026-11-30); the divergence percentile uses the same window. The ADL is a **level** cumulative from **2026-09-03**; the slope is the **rate** over the last 10 sessions and needs a full window.
- **The advance/decline tally uses the same population as the breadth percentage** (the indicator-joined large-cap set): 380 + 504 + 4 = **888** names, matching the published universe exactly.
- **`atr_extensions` note:** the skill's SQL emits the index identifier in a column named `ticker`, not `symbol`, and its `atr_252d_avg` window is degenerate over a date-filtered CTE, so `extension_pct` is distance from the **50-DMA** rather than a true ATR extension. Both are disclosed rather than silently trusted; the map is non-empty (5 of 5 index ETFs), so `late_cycle` was computed rather than defaulted.

### Source health

| Source | Use | Status |
|---|---|---|
| shibui over the MCP bridge (`stock_data_query`) | settled breadth series, 50-DMA split, A/D tally, index-ETF positioning | ok - 260 sessions, paged and row-count-asserted |
| bridge `market-recap` `get_quotes` | live tape (39 instruments, 2 calls) | ok - 38/39 cross-checked `agrees`, 0 disagreements, 1 second-source check unavailable |
| bridge `market-recap` `market_snapshot` | cross-asset and overnight context | ok - 12 instruments |
| Cboe delayed-quote CDN (`_VIX` / `_VIX3M`) | primary volatility pair | **failed - HTTP 403** (Cloudflare) from this egress |
| Yahoo chart API (`^VIX` / `^VIX3M`, 5-minute bar) | volatility pair fallback | ok - both symbols from the **same** bar, pinned to the fire day and clock |
| MCP availability probe | catalog check | `catalog_ok total=138 finance_tools=0` - no finance MCP registered; the bridge is the quote path |

**Degraded sources: 1** (the Cboe CDN block). Every other source resolved; nothing was published from memory and no figure was fabricated. The volatility pair's independent bridge read agreed to within 0.01 on both legs.
