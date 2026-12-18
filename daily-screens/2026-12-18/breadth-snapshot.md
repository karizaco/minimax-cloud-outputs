---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-18 14:00:01 ET"
data_date: "2026-12-17"
live_date: "2026-12-18"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 884 names"
vix_quote_time: "2026-12-18 13:50:46 ET (close of the 13:45:46-stamped 5-minute bar - the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 17.99 / VIX3M 20.68 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-18/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-17 · universe 884 names · breadth 36.09% (pctile 17.6 · BELOW_NORMAL) · divergence -23.91 pp (NARROW) · AD 719/163/2_

# Breadth & Regime Snapshot — Friday, 18 December 2026 (intraday, cron #10)

**Intraday breadth read, fired 2026-12-18 14:00:01 ET.** The breadth numbers describe the **settled 2026-12-17 close** (shibui is T+1) - a strong up session in which participation finally broadened - while the tape and the volatility pair describe the **2026-12-18 session**, which is grinding higher on megacaps and consumer with semiconductors stalled by Micron's demand warning. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge `market-recap` for the live quotes (cross-checked against CNBC by the bridge itself), and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN answers HTTP 403 from this egress). Not a replay - the fire was dispatched on schedule (`stall_min: 0`).

## TL;DR

- **Breadth improved sharply but stays broken: 36.09% of the 884 large caps sit above their own 20-DMA on the settled 2026-12-17 session - the 17.6th percentile, BELOW_NORMAL - with the 50-DMA split at 37.22% (percentile 16.4, BELOW_NORMAL).** The settled advance/decline tally was **719 advancing / 163 declining / 2 unchanged**, ratio **4.411**, net **+556** - by far the strongest session of the window - but the ten-session net is still **-1155** with an ADL slope of **-192.12 net advances per session**. **3 of 5** index ETFs are above their own 20-DMA and **0 of 5** are above their own 50-DMA.
- **The divergence flipped BROAD to NARROW at -23.91 pp (40.5th percentile) - the index is now healthier than the average large cap, which is the opposite of the last fire's read.** The large-cap universe rose to 36.09% above its own 20-DMA while the five index ETFs jumped from 0 of 5 to **3 of 5** above theirs on Thursday's chip-led +3% melt-up, so the spread collapsed from **+26.84 pp** to **-23.91 pp**. Narrowness here is a denominator effect - the cap-weighted index is recovering faster than the average stock, not that participation has fallen apart.
- **The caveat that changes how to read it: today's live tape is BROADER than the settled numbers, and none of it is in them yet.** At 14:01 ET the S&P 500 is **+1.42%** and the Nasdaq Composite **+1.56%**, but **RSP +1.36% exactly matches SPY +1.36%** and QQQE **+1.56%** is ahead of QQQ **+1.37%** - live participation is not cap-weight led. Semis are the exception: SMH **+0.26%** with **Micron -5.69%** on its demand warning, against megacap strength (Apple **+2.79%**, Microsoft **+2.38%**, Tesla **+3.53%**). Volatility is easing, not inverting: VIX **17.99** vs VIX3M **20.68** (ratio 0.8699), so the regime `uncertainty` flag reads **false** - but the pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress) and its print closed 13:50:46 ET, ~9 min before the fire clock.

## Breadth — 2026-12-17 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 884 |
| Above 20-DMA | 319 (36.09%) |
| Below 20-DMA | 565 (63.91%) |
| Above 50-DMA | 329 (37.22%) |
| Index ETFs above their own 20-DMA | 3 of 5 (60.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 719 advancing / 163 declining / 2 unchanged (A/D ratio 4.411) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **884 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-04 | 468 | 409 | 6 | +59 | 1407 | 241.38 |
| 2026-12-07 | 259 | 619 | 5 | -360 | 1047 | 162.72 |
| 2026-12-08 | 439 | 439 | 5 | +0 | 1047 | 101.86 |
| 2026-12-09 | 476 | 403 | 4 | +73 | 1120 | 46.48 |
| 2026-12-10 | 58 | 825 | 0 | -767 | 353 | -32.85 |
| 2026-12-11 | 454 | 424 | 5 | +30 | 383 | -71.03 |
| 2026-12-14 | 268 | 612 | 3 | -344 | 39 | -127.64 |
| 2026-12-15 | 176 | 706 | 1 | -530 | -491 | -196.32 |
| 2026-12-16 | 504 | 376 | 3 | +128 | -363 | -221.12 |
| 2026-12-17 | 719 | 163 | 2 | +556 | 193 | -192.12 |

**A/D ratio 4.411 today** (719 advancing / 163 declining). Over the last 10 sessions the net advances total **-1155** and the ADL slope is **-192.12 net advances per session** (10-session A/D ratio 0.768). The ADL is cumulative from 2026-09-23, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-12-03 → 2026-12-17). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 36.09% | — | — |
| `breadth_pctile_1y` | 17.6 | — | BELOW_NORMAL |
| `breadth_pct_50dma` | 37.22% | — | — |
| `breadth_pctile_1y_50dma` | 16.4 | — | BELOW_NORMAL |
| `index_etfs_above_20dma` | 3 of 5 | 57.3 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -23.91 pp | NARROW | 40.5 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-11 | +31.48 |
| 2026-12-14 | +28.09 |
| 2026-12-15 | +22.88 |
| 2026-12-16 | +26.84 |
| 2026-12-17 | -23.91 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 264.92 | 267.88 | 273.31 | -3.07% | -1.82 |
| QQQ | 667.39 | 646.70 | 679.53 | -1.79% | -1.02 |
| QQQE | 114.13 | 111.63 | 114.93 | -0.69% | -0.5 |
| RSP | 212.57 | 214.64 | 216.17 | -1.67% | -1.58 |
| SPY | 719.14 | 717.51 | 742.93 | -3.20% | -2.82 |

## Live tape — 2026-12-18

**Live quotes via the bridge's `market-recap` (`get_quotes` and `market_snapshot`), pulled 2026-12-18 14:01:00-14:01:30 ET.** Yahoo-sourced and cross-checked inside the call against CNBC - the tape is a **live mid-session print** (every instrument carries `market_state: open`), not a settled close. Three batched quote calls plus one market-snapshot call; the VIX pair was pulled in its own batch because the bridge wants the `^`-prefixed forms.

| Instrument | Role | Last | Chg % | Day range (low - high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 726.57 | +1.36% | 714.70 - 728.45 | 51,313,314 |
| QQQ | Nasdaq-100 | 676.56 | +1.37% | 663.34 - 676.98 | 37,944,018 |
| RSP | S&P 500 equal-weight | 215.46 | +1.36% | 212.76 - 216.50 | 5,547,881 |
| QQQE | Nasdaq-100 equal-weight | 115.91 | +1.56% | 113.94 - 116.09 | 169,143 |
| IWM | Russell 2000 | 266.93 | +0.76% | 263.77 - 268.25 | 22,135,721 |
| DIA | Dow Jones | 495.69 | +1.35% | 489.39 - 497.79 | 2,926,458 |
| | | | | | |
| SMH | VanEck Semiconductor | 469.48 | +0.26% | 453.92 - 469.92 | 6,039,735 |
| XLK | Technology | 167.81 | +1.41% | 164.34 - 168.09 | 6,861,403 |
| XLC | Communication services | 113.77 | +2.38% | 111.52 - 113.93 | 3,610,862 |
| XLE | Energy | 59.95 | +2.15% | 58.98 - 60.18 | 24,061,907 |
| XLI | Industrials | 166.29 | +1.62% | 163.71 - 166.98 | 5,888,965 |
| XLY | Consumer discretionary | 117.84 | +2.15% | 115.30 - 118.33 | 4,904,507 |
| XLRE | Real estate | 44.57 | +0.81% | 44.18 - 44.83 | 5,080,360 |
| XLF | Financials | 54.99 | +1.37% | 54.38 - 55.27 | 24,848,003 |
| XLB | Materials | 49.11 | +1.32% | 48.33 - 49.30 | 6,069,156 |
| XLU | Utilities | 42.96 | +0.56% | 42.62 - 43.14 | 13,187,195 |
| XLV | Health care | 178.12 | +0.18% | 175.96 - 179.33 | 7,573,261 |
| XLP | Consumer staples | 89.25 | +1.40% | 88.22 - 89.83 | 11,900,130 |
| XBI | SPDR S&P Biotech | 158.85 | -1.04% | 158.30 - 160.17 | 6,715,599 |
| | | | | | |
| ^GSPC | S&P 500 index | 7,298.69 | +1.42% | 7,181.06 - 7,317.13 | - |
| ^IXIC | Nasdaq Composite | 24,800.14 | +1.56% | 24,312.74 - 24,832.31 | - |
| ^DJI | Dow Jones Industrial Average | 49,641.61 | +1.36% | 49,019.63 - 49,850.11 | - |
| ^RUT | Russell 2000 index | 2,688.29 | +0.77% | 2,654.67 - 2,702.07 | - |

**The tape in one line: a broad, megacap-and-discretionary-led session in which the equal-weight index matches the cap-weighted one - but semiconductors are stalled.** The S&P 500 is **+1.42%** at 7,298.69 and the Nasdaq Composite **+1.56%** at 24,800.14, the Dow **+1.36%** (about 640 points) and the Russell 2000 **+0.77%**. Cap weight is NOT leading today: **SPY +1.36% against RSP +1.36%** - an exact match - and **QQQ +1.37% against QQQE +1.56%** (QQQE actually ahead by 0.19 pp). Small caps lag (IWM **+0.76%**), which is the one participation crack in the tape.

**The chip complex is where the leadership went.** SMH is only **+0.26%** and XLK **+1.41%**: **Micron 810.90, -5.69%**, after Thursday's earnings beat came with a demand warning (US export controls, China weakness, tighter data-centre rules). The rest of the group is mixed but not weak - **AMD +1.55%**, **NVDA +1.03%**, **AVGO +0.43%**, **TSM +0.10%**, **INTC -0.21%**. The megacaps that are NOT memory did the work: **AAPL +2.79%**, **MSFT +2.38%**, **TSLA +3.53%**, **AMZN +2.68%**, **META +1.43%**, **GOOGL +0.77%**. **Health care is the laggard at +0.18%** (XLV) and biotech is outright down (**XBI -1.04%**); energy and communication services lead the sectors (**XLE +2.15%**, **XLC +2.38%**, **XLY +2.15%**).

**Top movers are a quantum-computing complex, not a market move.** The bridge's mover list is dominated by quantum and adjacent names: **QNT +14.70%** (Quantinuum), **IQMX +14.59%** (IQM Quantum), **RGTI +14.31%** (Rigetti), **IONQ +9.86%**, **QBTS +8.96%** (D-Wave), **CORZ +7.92%** (Core Scientific), plus **LEGN +12.51%** (Legend Biotech) and **ATEN +9.38%** (A10 Networks). These are single-name events with no weight in any published breadth number in this artifact.

**Cross-asset and overnight** (bridge `market_snapshot`, same pull, 14:01:08 ET):

| Instrument | Level | Chg |
|---|---|---|
| Nikkei 225 | 60,482.350 | +1.20% |
| Hang Seng | 22,006.640 | +0.23% |
| Shanghai Composite | 3,619.740 | -0.07% |
| FTSE 100 | 10,684.840 | +0.84% |
| DAX | 25,464.880 | +1.15% |
| S&P 500 future (live) | 7,362.500 | +1.40% |
| US 10-year yield | 4.98 | +0.20% |
| US Dollar Index (DXY) | 106.30 | +0.24% |
| WTI crude | 81.17 | +0.32% |
| Gold | 3,674.500 | -1.61% |
| Bitcoin | 45,804.660 | +2.31% |

**Asia was firm (Nikkei **+1.20%**, Hang Seng **+0.23%**, Shanghai **-0.07%**) and Europe stronger (FTSE **+0.84%**, DAX **+1.15%**), with the 10-year yield at **4.981%** (+0.20%), the dollar **+0.24%** at 106.301, WTI **+0.32%** at 81.17, gold **-1.61%** at 3,674.50 and Bitcoin **+2.31%** at 45,804.66. The S&P 500 futures quote (7,362.50, +1.40%) is a live futures print, not a settlement, so it is context and not a published close.

## Volatility — single pair, live

**One pair, one source, one moment.** VIX **17.99** / VIX3M **20.68**, quoted **2026-12-18 13:50:46 ET** - the close of the 13:45:46-stamped 5-minute bar, the last COMPLETED bar the feed carried for this session at the 14:00:01 ET fire clock. Both symbols come from the SAME bar: ^VIX trades overnight and carries ~128 stamps on a session against ~53 for ^VIX3M, so a per-symbol last-bar-before-the-clock read would mix two moments, and a pair that mixes two moments is not a pair.

| | Value | Prior close | Change |
|---|---|---|---|
| **VIX** | **17.99** | 20.39 | -11.77% |
| **VIX3M** | **20.68** | 21.97 | -5.87% |
| **VIX / VIX3M** | **0.8699** | - | front month **below** the 3-month - normal term structure |

**The ratio is well below 1.0, so `uncertainty` is OFF - and it was OFF at the last fire too.** The front month sits **2.69 points below** the three-month after both legs fell on an index-led session (VIX **-11.77%**, VIX3M **-5.87%**). Volatility is being **paid to own** the index, not for insurance against it. The pair is a **live mid-session print**: the feed's 13:45:46 bar was the latest COMPLETED bar it carried for 2026-12-18 when it was pulled, so nothing here is a reconstruction. The Cboe delayed-quote CDN (the venue's own feed and this routine's primary source) answered **HTTP 403 (Cloudflare)** from this egress, so this pair is the Yahoo chart-API fallback; the `source` string in `_regime-intraday.json` names it.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The divergence band flipped BROAD to NARROW in one session, and that is the story of the settled layer.** It reads **-23.91 pp (NARROW, 40.5th percentile)** against **+26.84 pp (BROAD)** in the previous fire. The arithmetic: the large-cap universe rose to **36.09%** above its own 20-DMA while the five index ETFs jumped from **0 of 5 to 3 of 5** above theirs (SPY, QQQ, QQQE) on Thursday's chip-led +3% melt-up. So the index is now HEALTHIER than the average large cap - the cap-weighted index is recovering faster than the average stock is. The band change is a denominator effect, not a collapse in participation.
- **Today's live tape runs the OTHER way, and it is not in the settled numbers.** RSP **+1.36%** equals SPY **+1.36%**, and QQQE **+1.56%** is ahead of QQQ **+1.37%** - live participation is broader than the cap-weighted headline. A melt-up of that size prints into TOMORROW's settled breadth (the 2026-12-18 session), not into this artifact's 36.09%.
- **One excellent A/D session does not repair the participation trend.** The settled 2026-12-17 tally was **719 advancing / 163 declining / 2 unchanged**, ratio **4.411**, net **+556** - by far the strongest session of the window. But the ten-session net is still **-1,155** and the ADL slope **-192.12 net advances per session**. The level is the story, not the day.
- **The ADL LEVEL is not comparable with the previous fire - the base date slid.** The ADL window is 60 sessions and it rolled from **2026-09-22** to **2026-09-23**, so the cumulative ADL reads **+193** today against **-714** in the 2026-12-17 artifact. The base moved, not the market. Compare the SLOPE (-192.12 vs -220.99 net advances per session), which is window-consistent.
- **The universe moved again: 884 names**, against 875 in the previous fire. The filter is unchanged (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves because the market-cap floor is applied to the latest `valuation` row. The drift is disclosed, not smoothed away - and it also re-anchors history: today's rebuild of the **2026-12-16** session reads **26.84%** and **504 / 376 / 3** on **883** names, against the previous fire's published **26.86%** and **498 / 374 / 3** on **875** names for that same session.
- **QQQE is far too thin to read as an equal-weight Nasdaq.** Its volume is **169,143 shares** against QQQ's **37,944,018** - a factor of **224**. Its **+1.56%** is not the same signal as QQQ's **+1.37%**; the equal-weight reads in this document are RSP and IWM.
- **The volatility pair is one feed's fallback, not the venue's print.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) for every User-Agent from this egress - the one degraded source of this run. The pair comes from Yahoo's chart API with both symbols read from the same 5-minute bar, and it is used everywhere in this document.
- **The bridge's own CNBC cross-check disagreed with the pair by -0.78%, outside its 0.5% tolerance.** The bridge's `^VIX` print (17.99, as of 13:46:01 ET) matches the published 17.99 exactly, but its CNBC second value read **17.85** at 14:01:01 ET. The published pair stays the Yahoo pinned bar - one source, one moment - but the disagreement is flagged rather than smoothed away.
- **The tape's change percentages are on the quote feed's basis, and the quote feed's prior close sits 0.32% below shibui's settled 2026-12-17 SPY close** (716.803 vs 719.14). On shibui's basis the session's SPY gain is **+1.03%**, not the **+1.36%** the quote feed publishes. The live layer publishes the quote feed's basis, one source per field, and the difference is disclosed here.
- **Every one of the five index ETFs is below its own 50-DMA** (-0.69% to -3.20%), so `late_cycle` is genuinely false, while **3 of 5 are above their own 20-DMA** so `index_below_20sma` reads false and `size_cut_pct` reads **0** (the size cut needs BOTH the index below its 20-DMA and breadth under 40%).

## Method, source health & caveats

### Method

- **Two layers, never blended.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-17** session from shibui (T+1, so the newest ingested session is one session behind the 14:00:01 ET fire on 2026-12-18). The tape and the volatility pair are the **live 2026-12-18 session**, mid-session. The front matter carries both dates (`data_date` / `live_date`) and no number in this artifact mixes the two.
- **The universe is the contract's, not a new one:** NYSE/NASDAQ/AMEX, market cap > $10B taken from the latest `valuation` row, **884 names**. It is not frozen - the count moves as valuation rows refresh (875 at the previous fire). The advance/decline tally uses the **same** indicator-joined population as the breadth percentage, so 719 + 163 + 2 = 884, the published universe count.
- **Percentile windows.** The level percentiles are ranks against the trailing distribution of the same series (**262 sessions, 2025-12-03 to 2026-12-17**); the ADL window is 60 sessions and the ADL is cumulative from **2026-09-23** (a level, currently **+193**), with the published slope (**-192.12 net advances per session**) as the rate over 10 sessions.
- **`atr_extensions` is non-empty** - all five index ETFs are carried, read from the `ticker` key the SQL actually emits, so `late_cycle` is computable rather than vacuously false. All five are BELOW their own 50-DMA (-0.69% to -3.20%), so `late_cycle` is genuinely false today.
- **One number per field, one source per field.** Prices and the tape come from the bridge's `market-recap` (cross-checked inside the call against CNBC); the breadth, A/D and index-ETF rows come from shibui; the volatility pair comes from Yahoo's chart API after the Cboe CDN blocked it. Where two feeds could serve the same field, one was chosen and named here.

### Source health

| Source | What it served | Status |
|---|---|---|
| shibui `stock_data_query` over the MCP-over-HTTP bridge | the settled breadth series, the A/D tally, the index-ETF positioning (newest ingested session **2026-12-17**, T+1) | **ok** (lag disclosed, not blended) |
| bridge `market-recap` `get_quotes` | the tape - 37 instruments across three batched calls, plus the VIX/VIX3M cross-check | **ok** (one CNBC cross-check disagreement, flagged) |
| bridge `market-recap` `market_snapshot` | the cross-asset block (Asia, Europe, futures, yields, FX, commodities, crypto) | **ok** |
| bridge `market-recap` `top_movers` | the day's mover list for context only - no published number comes from it | **ok** |
| Yahoo chart API (`^VIX` / `^VIX3M`) | the volatility pair, both symbols from the same 5-minute bar closed 2026-12-18 13:50:46 ET | **ok** - *fallback* |
| Cboe delayed-quote CDN | the primary volatility source | **failed: HTTP 403 (Cloudflare)** - the Yahoo fallback served the pair |
| web search (Reuters, AP, AFP, Barron's, FXStreet, Day Trading Toolkit) | the day's catalysts only - Micron's demand warning, the quad witching and index rebalancing at the close, the BoJ hike and the BoE hold, next week's PCE; no published number comes from it | **ok** |

**Degraded sources: 1** - the Cboe delayed-quote CDN (HTTP 403). The volatility pair was published from the Yahoo fallback instead, and the `source` string in `_regime-intraday.json` names it.

### MCP availability probe

`catalog_ok total=178 finance_tools=0` - no finance MCP is registered on this runtime, so the MCP-over-HTTP bridge is the data path (`bridge_ok packs=tradier,marketdata-app,market-recap`). The absent `mcp__*` tools are **not** an error and are not counted in the degraded-source tally.

### What happened on the tape (context, not a published number)

- **Micron's demand warning replaced yesterday's chip melt-up as the day's driver.** Micron beat first-quarter profit and revenue estimates but flagged headwinds from US export controls, weakness in China and stricter data-centre regulations; it is **-5.69%** in this pull after being down more than 10% intraday, and the broader semiconductor index is roughly flat. The chip rally did not die - NVDA and AMD are positive - but the *AI memory* leg is where the damage is.
- **The rest of the tape is megacap and consumer.** Apple **+2.79%**, Microsoft **+2.38%**, Tesla **+3.53%**, Amazon **+2.68%** - the S&P 500 information technology index reversed its losses to gain about 1.3%, and consumer discretionary and financials both propped the indices up. Nike also declined on a China sales slump.
- **This is the third straight session of more than 1% gains and the best three-day stretch since April 2025**, when markets rallied after tariff and Fed criticism was softened. The S&P 500 is back within about 7% of its all-time high after falling nearly 12% below it earlier in the week, and it is still roughly 8% under its October 6 record.
- **The week ahead is thin and one event dominates it.** Friday 2026-12-18 is a **quadruple witching** day - stock, index and index-future options plus single-stock futures all expire, and S&P 500 and Nasdaq-100 index changes take effect Monday, so index funds trade the closing auction. Next week has only three full sessions, with **November PCE on Wednesday 2026-12-23** (core expected +3.3% y/y) the pivotal print for the 2027 Fed outlook, after the Fed hiked 25bp in December and the ECB followed on Thursday; the BoJ hiked for the third time this year and the BoE held.
