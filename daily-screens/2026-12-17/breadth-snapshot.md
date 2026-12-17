---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-17 14:00:01 ET"
data_date: "2026-12-16"
live_date: "2026-12-17"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 875 names"
vix_quote_time: "2026-12-17 13:51:01 ET (close of the 13:46:01-stamped 5-minute bar - the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 20.50 / VIX3M 22.35 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-17/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-16 · universe 875 names · breadth 26.86% (pctile 9.9 · BELOW_NORMAL) · divergence +26.86 pp (BROAD) · AD 498/374/3_

# Breadth & Regime Snapshot — Thursday, 17 December 2026 (intraday, cron #10)

**Intraday breadth read, fired 2026-12-17 14:00:01 ET.** The breadth numbers describe the **settled 2026-12-16 close** (shibui is T+1) - a session whose participation was still deteriorating at the edge - while the tape and the volatility pair describe the **2026-12-17 session**, which is rallying hard in semiconductors. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge `market-recap` for the live quotes (cross-checked against CNBC by the bridge itself), and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN answers HTTP 403 from this egress). Not a replay - the fire was dispatched on schedule (`stall_min: 0`).

## TL;DR

- **Breadth improved but stayed broken: 26.86% of the 875 large caps sit above their own 20-DMA on the settled 2026-12-16 session - the 9.9th percentile, BELOW_NORMAL - with the 50-DMA split at 31.77% (percentile 9.9, BELOW_NORMAL).** The settled advance/decline tally was **498 advancing / 374 declining / 3 unchanged**, ratio **1.332**, net **+124** - the first positive session since 2026-12-09 - but the ten-session net is still **-1662** with an ADL slope of **-220.99 net advances per session**, the worst of the window. **0 of 5** index ETFs are above their own 20-DMA.
- **The divergence reads BROAD at +26.86 pp (77.1th percentile) - and that is the denominator talking, not healthy participation.** All five index ETFs sit below their own 20-DMA, so the large-cap universe scores `broad` only because the cap-weighted index is the weakest thing on the board; the number is arithmetically identical to the breadth level. The spread has narrowed from +31.43 pp on 12-11 to +28.11 on 12-14 to +22.86 on 12-15 and back to **+26.86** now, and with breadth in the bottom decile, `BROAD` here means *less bad than the index*, not *broad*.
- **The caveat that changes how to read it: the live tape is a violent, cap-weight-led chip melt-up, and none of it is in the breadth numbers yet.** At 14:01 ET the S&P 500 is **+2.85%** and the Nasdaq Composite **+3.82%**, semiconductors **+7.17%** and tech **+5.11%**, but the equal-weight side lags (RSP **+1.47%** vs SPY **+2.91%**, a 1.44 pp cap-weighted premium) and the defensives are flat (staples +0.04%, health care +0.50%). Volatility is easing, not inverting: VIX **20.50** vs VIX3M **22.35** (ratio 0.9172), so the regime `uncertainty` flag reads **false** - but the pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress) and its print closed 13:51:01 ET, ~9 min before the fire clock on a session where VIX is down 13.68%.

## Breadth — 2026-12-16 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 875 |
| Above 20-DMA | 235 (26.86%) |
| Below 20-DMA | 640 (73.14%) |
| Above 50-DMA | 278 (31.77%) |
| Index ETFs above their own 20-DMA | 0 of 5 (0.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 498 advancing / 374 declining / 3 unchanged (A/D ratio 1.332) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **875 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-03 | 459 | 409 | 7 | +50 | 998 | 239.65 |
| 2026-12-04 | 466 | 404 | 5 | +62 | 1060 | 237.44 |
| 2026-12-07 | 254 | 616 | 5 | -362 | 698 | 159.53 |
| 2026-12-08 | 432 | 438 | 5 | -6 | 692 | 99.04 |
| 2026-12-09 | 471 | 400 | 4 | +71 | 763 | 44.1 |
| 2026-12-10 | 58 | 817 | 0 | -759 | 4 | -34.18 |
| 2026-12-11 | 449 | 421 | 5 | +28 | 32 | -71.77 |
| 2026-12-14 | 266 | 606 | 3 | -340 | -308 | -127.82 |
| 2026-12-15 | 172 | 702 | 1 | -530 | -838 | -196.16 |
| 2026-12-16 | 498 | 374 | 3 | +124 | -714 | -220.99 |

**A/D ratio 1.332 today** (498 advancing / 374 declining). Over the last 10 sessions the net advances total **-1662** and the ADL slope is **-220.99 net advances per session** (10-session A/D ratio 0.68). The ADL is cumulative from 2026-09-22, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-12-02 → 2026-12-16). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 26.86% | — | — |
| `breadth_pctile_1y` | 9.9 | — | BELOW_NORMAL |
| `breadth_pct_50dma` | 31.77% | — | — |
| `breadth_pctile_1y_50dma` | 9.9 | — | BELOW_NORMAL |
| `index_etfs_above_20dma` | 0 of 5 | 16.0 | BELOW_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +26.86 pp | BROAD | 77.1 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-10 | +29.71 |
| 2026-12-11 | +31.43 |
| 2026-12-14 | +28.11 |
| 2026-12-15 | +22.86 |
| 2026-12-16 | +26.86 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 258.54 | 268.14 | 273.56 | -5.49% | -3.26 |
| QQQ | 638.94 | 646.30 | 681.33 | -6.22% | -3.56 |
| QQQE | 110.41 | 111.52 | 115.08 | -4.06% | -2.92 |
| RSP | 208.96 | 214.78 | 216.13 | -3.32% | -3.15 |
| SPY | 696.15 | 718.06 | 744.09 | -6.44% | -5.69 |

## Live tape — 2026-12-17

**Live quotes via the bridge's `market-recap` (`get_quotes`) and `market_snapshot`, pulled 2026-12-17 14:00:57-14:01:00 ET.** Yahoo-sourced and cross-checked inside the call against CNBC - the tape is a **live mid-session print** (every instrument carries `market_state: open`), not a settled close. Three batched calls: 23 instruments, 14 names, and the VIX pair; the two symbols the second batch could not resolve were `VIX`/`VIX3M` (the bridge wants the `^`-prefixed forms - they were pulled separately in the third batch).

| Instrument | Role | Last | Chg % | Day range (low - high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 716.39 | +2.91% | 704.87 - 717.85 | 42,658,049 |
| QQQ | Nasdaq-100 | 664.28 | +3.97% | 650.19 - 665.61 | 33,111,482 |
| RSP | S&P 500 equal-weight | 212.03 | +1.47% | 209.63 - 212.38 | 6,615,725 |
| QQQE | Nasdaq-100 equal-weight | 113.96 | +3.22% | 112.04 - 114.05 | 167,487 |
| IWM | Russell 2000 | 264.41 | +2.27% | 260.26 - 264.75 | 17,646,047 |
| DIA | Dow Jones | 488.93 | +1.98% | 481.73 - 489.74 | 1,709,523 |
| | | | | | |
| SMH | VanEck Semiconductor | 463.30 | +7.17% | 447.86 - 465.43 | 8,266,033 |
| XLK | Technology | 164.54 | +5.11% | 160.53 - 164.92 | 7,749,271 |
| XLC | Communication services | 111.12 | +2.13% | 109.28 - 111.30 | 3,327,297 |
| XLE | Energy | 58.51 | +2.32% | 57.71 - 58.65 | 16,647,177 |
| XLI | Industrials | 163.24 | +1.95% | 161.19 - 163.59 | 5,181,561 |
| XLY | Consumer discretionary | 115.06 | +1.53% | 113.81 - 115.38 | 3,870,249 |
| XLRE | Real estate | 44.09 | +0.75% | 43.53 - 44.19 | 3,803,096 |
| XLF | Financials | 54.09 | +1.72% | 53.34 - 54.20 | 22,998,790 |
| XLB | Materials | 48.33 | +0.80% | 47.90 - 48.44 | 6,632,776 |
| XLU | Utilities | 42.53 | +1.37% | 41.98 - 42.55 | 13,242,841 |
| XLV | Health care | 177.22 | +0.50% | 175.98 - 177.76 | 6,343,057 |
| XLP | Consumer staples | 87.75 | +0.04% | 87.03 - 87.92 | 8,318,543 |
| XBI | SPDR S&P Biotech | 161.34 | +3.09% | 158.50 - 161.83 | 3,854,121 |
| | | | | | |
| ^GSPC | S&P 500 index | 7,172.85 | +2.85% | 7,055.47 - 7,186.72 | - |
| ^IXIC | Nasdaq Composite | 24,345.00 | +3.82% | 23,860.51 - 24,387.11 | - |
| ^DJI | Dow Jones Industrial Average | 48,831.29 | +1.91% | 48,154.67 - 48,927.23 | - |
| ^RUT | Russell 2000 index | 2,665.19 | +2.24% | 2,620.11 - 2,667.65 | - |

**The tape in one line: a violent chip-led melt-up in which the index is carried by a handful of names and the average stock does not follow.** The S&P 500 is **+2.85%** at 7,172.85 and the Nasdaq Composite **+3.82%** at 24,344.998, the Dow **+1.91%** (nearly 900 points) and the Russell 2000 **+2.24%**. Cap weight is leading by a wide margin: SPY **+2.91%** against RSP **+1.47%** - a **1.44 pp** cap-weighted premium - and QQQ **+3.97%** against QQQE **+3.22%** (**0.75 pp**).

**The leadership is entirely AI silicon.** SMH is **+7.17%** and XLK **+5.11%**, with NVDA **+11.26%** and AMD **+9.92%**, MRVL **+9.47%**, INTC **+8.25%**, AVGO **+6.48%**, TSM **+6.36%**, SNDK **+5.46%** and MU **+4.11%**; GOOGL **+4.98%**, META **+4.12%**, MSFT **+4.16%**, TSLA **+3.54%**, AMZN **+3.49%**. **AAPL is the outlier at +0.66%** - the only mega-cap of the group that barely moved. The defensives stayed put (staples **+0.04%**, health care **+0.50%**, real estate **+0.75%**, materials **+0.80%**), which is what a pure risk-on session looks like: nothing was sold to fund it.

**Cross-asset and overnight** (bridge `market_snapshot`, same pull, 14:01:00 ET):

| Instrument | Level | Chg |
|---|---|---|
| Nikkei 225 | 59,765.960 | +2.99% |
| Hang Seng | 21,872.670 | -2.06% |
| Shanghai Composite | 3,616.042 | -0.46% |
| FTSE 100 | 10,596.250 | +0.95% |
| DAX | 25,175.510 | +1.42% |
| S&P 500 future (live) | 7,245.250 | +3.02% |
| US 10-year yield | 4.98 | +1.72% |
| US Dollar Index (DXY) | 106.17 | -0.42% |
| WTI crude | 80.57 | +3.37% |
| Gold | 3,726.900 | +2.42% |
| Bitcoin | 46,128.880 | +4.88% |

**Overnight risk appetite was already there, and the chip bid broadened it.** Asia was mixed (Nikkei **+2.99%**, Shanghai **-0.46%**, Hang Seng **-2.06%**) while Europe was firm (FTSE **+0.95%**, DAX **+1.42%**). The 10-year yield rose to **4.979%** (**+1.72%**), the dollar slipped **-0.42%** to 106.169, WTI rose **+3.37%** to 80.57, gold **+2.42%** and Bitcoin **+4.88%** - a broad risk-on tape, not a one-stock squeeze. The S&P 500 futures quote (7,245.25, +3.02%) is a live futures print, not a settlement, so it is context and not a published close.

## Volatility — single pair, live

**One pair, one source, one moment.** VIX **20.50** / VIX3M **22.35**, quoted **2026-12-17 13:51:01 ET** - the close of the 13:46:01-stamped 5-minute bar, the last COMPLETED bar the feed carried for this session at the 14:00:01 ET fire clock. Both symbols come from the SAME bar: ^VIX trades overnight and carries far more stamps than ^VIX3M, so a per-symbol last-bar-before-the-clock read would mix two moments, and a pair that mixes two moments is not a pair.

| | Value | Prior close | Change |
|---|---|---|---|
| **VIX** | **20.50** | 23.75 | -13.68% |
| **VIX3M** | **22.35** | 24.45 | -8.59% |
| **VIX / VIX3M** | **0.9172** | - | front month **below** the 3-month - normal term structure |

**The ratio is below 1.0, so `uncertainty` is OFF - and it was ON at the last fire.** The front month now sits **1.85 points below** the three-month after both legs fell hard on an index-led session (VIX **-13.68%**, VIX3M **-8.59%**). The event-risk premium has been compressed out of the front of the curve: this is the normal, non-inverted shape. The pair is a **live mid-session print** - the feed's 13:46:01 bar was the latest bar it carried for 2026-12-17 when it was pulled at the fire clock, so nothing here is a reconstruction. The Cboe delayed-quote CDN (the venue's own feed, the primary source for this routine) answered **HTTP 403 (Cloudflare)** from this egress, so this pair is the Yahoo chart-API fallback; an independent read of the same pair through the bridge's quote feed at 13:46:16 ET returned VIX 20.51 and VIX3M 22.35 - within 0.01 on the front leg - and the bridge's internal CNBC cross-check agreed (difference -0.05%). The `source` string in `_regime-intraday.json` names the fallback.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 50 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The settled breadth is one session stale and today's tape is not in it - and the tape runs the other way.** The breadth layer describes the settled **2026-12-16** session: **26.86%** of the 875 large caps above their own 20-DMA, the 9.9th percentile. Today's live session is **+2.91%** on SPY. A melt-up of that size prints into tomorrow's settled breadth, not into today's artifact - do not read the 26.86% as a live reading.
- **The `BROAD` divergence band is the denominator talking, not healthy participation.** All five index ETFs sit below their own 20-DMA (0 of 5) and below their own 50-DMA (0 of 5), so the large-cap universe scores `broad` only because the cap-weighted index is the weakest thing on the board; the **+26.86 pp** figure is arithmetically identical to the breadth level. `BROAD` here means *less bad than the index*, not *broad*.
- **The live tape is cap-weight led - the 1.44 pp SPY-vs-RSP gap is the live analogue of that same weakness.** SPY **+2.91%** against RSP **+1.47%** and QQQ **+3.97%** against QQQE **+3.22%**. The average large cap is not participating in the index's best day of the month.
- **QQQE is far too thin to read as an equal-weight Nasdaq.** Its volume is **167,487 shares** against QQQ's **33,111,482** - a factor of **198**. Its **+3.22%** is not the same signal as QQQ's **+3.97%**; the equal-weight reads in this document are RSP and IWM.
- **One better A/D session does not repair the participation trend.** The settled 2026-12-16 tally was **498 advancing / 374 declining / 3 unchanged**, ratio **1.332**, net **+124** - the first positive session since 2026-12-09. But the ten-session net is still **-1,662** and the ADL slope **-220.99 net advances per session**, the worst of the window. The level is the story, not the day.
- **The universe moved again: 875 names**, against 870 in the previous fire. The filter is unchanged (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves because the market-cap floor is applied to the latest `valuation` row. The drift is disclosed, not smoothed away - and it also re-anchors history: today's rebuild of the **2026-12-15** session reads **22.86%** and **172 / 702 / 1**, against the previous fire's published **22.76%** and **171 / 698 / 1** for that same session.
- **The volatility pair is one feed's fallback, not the venue's print.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) for every User-Agent from this egress - the one degraded source of this run. The pair comes from Yahoo's chart API with both symbols read from the same 5-minute bar, and it is used everywhere in this document.
- **NVDA's +11.26% is a single-name event, not breadth.** It is the largest single contributor to the index advance, and it is the reason the Nasdaq's **+3.82%** runs well ahead of the Dow's **+1.91%**. It is context, and no published breadth number in this artifact is derived from it.
- **The settled index positioning is broken in both directions, which is what makes today's bounce ambiguous.** SPY settled at **696.15**, **3.05%** below its own 20-DMA (718.06) and **6.44%** below its 50-DMA (744.09); QQQ is **6.22%** below its 50-DMA and IWM **5.49%**. Every one of the five is below both averages, so `late_cycle` is genuinely false and `size_cut_pct` reads **50**.

## Method, source health & caveats

### Method

- **Two layers, never blended.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-16** session from shibui (T+1, so the newest ingested session is one session behind the 14:00:01 ET fire on 2026-12-17). The tape and the volatility pair are the **live 2026-12-17 session**, mid-session. The front matter carries both dates (`data_date` / `live_date`) and no number in this artifact mixes the two.
- **The universe is the contract's, not a new one:** NYSE/NASDAQ/AMEX, market cap > $10B taken from the latest `valuation` row, **875 names**. It is not frozen - the count moves as valuation rows refresh (870 at the previous fire). The advance/decline tally uses the **same** indicator-joined population as the breadth percentage, so 498 + 374 + 3 = 875, the published universe count.
- **Percentile windows.** The level percentiles are ranks against the trailing **262-session** distribution of the same series (2025-12-02 to 2026-12-16); the ADL window is 60 sessions and the ADL is cumulative from **2026-09-22** (a level, currently **-714**), with the published slope (**-220.99 net advances per session**) as the rate over 10 sessions.
- **`atr_extensions` is non-empty** - all five index ETFs are carried, read from the `ticker` key the SQL actually emits, so `late_cycle` is computable rather than vacuously false. All five are BELOW their own 50-DMA (-3.32% to -6.44%), so `late_cycle` is genuinely false today.
- **One number per field, one source per field.** Prices and the tape come from the bridge's `market-recap` (cross-checked inside the call against CNBC); the breadth, A/D and index-ETF rows come from shibui; the volatility pair comes from Yahoo's chart API after the Cboe CDN blocked it. Where two feeds could serve the same field, one was chosen and named here.

### Source health

| Source | What it served | Status |
|---|---|---|
| shibui `stock_data_query` over the MCP-over-HTTP bridge | the settled breadth series, the A/D tally, the index-ETF positioning (newest ingested session **2026-12-16**, T+1) | **ok** (lag disclosed, not blended) |
| bridge `market-recap` `get_quotes` | the tape - 37 instruments across three batched calls, plus the VIX/VIX3M pair cross-check | **ok** |
| bridge `market-recap` `market_snapshot` | the cross-asset block (Asia, Europe, futures, yields, FX, commodities, crypto) | **ok** |
| Yahoo chart API (`^VIX` / `^VIX3M`) | the volatility pair, both symbols from the same 5-minute bar closed 2026-12-17 13:51:01 ET | **ok** - *fallback* |
| Cboe delayed-quote CDN | the primary volatility source | **failed: HTTP 403 (Cloudflare)** - the Yahoo fallback served the pair |
| web search (Reuters via Sacramento Bee, Investopedia, ABC/AP, Market Sunrise, Day Trading Toolkit) | the day's catalysts only - the Anthropic chip-financing headline, the Lutnick export-curb testimony, the Moderna/Merck trial read, the Micron print after the close, the ECB/BoE decisions and Friday's quad-witching; no published number comes from it | **ok** |

**Degraded sources: 1** - the Cboe delayed-quote CDN (HTTP 403). The volatility pair was published from the Yahoo fallback instead, and the `source` string in `_regime-intraday.json` names it.

### MCP availability probe

`catalog_ok total=178 finance_tools=0` - no finance MCP is registered on this runtime, so the MCP-over-HTTP bridge is the data path (`bridge_ok packs=tradier,marketdata-app,market-recap`). The absent `mcp__*` tools are **not** an error and are not counted in the degraded-source tally.

### What happened on the tape (context, not a published number)

- **Nvidia led a second straight chip rebound, and the headline was capital, not product.** NVDA rose **+11.26%** to 137.16 after a Bloomberg report that Anthropic is lining up financing from Apollo, Blackstone and Goldman Sachs to buy **$17 billion** of Nvidia chips. The stock had closed 50% below its early-October record on Tuesday, so this is a sharp bounce inside a still-broken trend rather than a new high. All three indexes and Nvidia were set for their biggest one-day jump since 23 November, when Jensen Huang was reinstated as CEO.
- **The chip complex ran in front of Nvidia this time.** AMD **+9.92%**, MRVL **+9.47%**, INTC **+8.25%**, AVGO **+6.48%**, TSM **+6.36%**, SNDK **+5.46%**, MU **+4.11%**; SMH **+7.17%** and the semiconductor index roughly +7%. Arm Holdings was reported up about 11%, and memory names Western Digital and Seagate both more than 8% after double-digit gains on Wednesday.
- **The second catalyst was trade policy, and it was a headwind that did not bite.** Commerce Secretary Howard Lutnick defended the export curbs on high-end Nvidia chips to the Senate Banking Committee, and the tape rose anyway - the market read the testimony as no tighter than feared.
- **One single-name event lifted health care.** Moderna's experimental cancer vaccine, used with Merck's Keytruda, improved disease-free survival in a mid-stage bladder-cancer trial; Moderna was reported up about 26%. The sector ETF's **+0.50%** shows how little of that reached the average health-care name.
- **The week ahead is the real test.** The European Central Bank was expected to raise its deposit rate to 2.75% and the Bank of England to decide between a hold at 4% and a rise; weekly jobless claims came at 8:30 ET; **Micron reports after the close** (about $61.8 billion of revenue expected, the clearest read on AI memory demand) and Nike follows. Friday is quarterly options expiration with S&P 500 and Nasdaq-100 index changes taking effect Monday, so index funds trade the closing auction.
