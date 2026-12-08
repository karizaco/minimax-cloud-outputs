---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-08 14:00:01 ET"
data_date: "2026-12-07"
live_date: "2026-12-08"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 893 names"
vix_quote_time: "2026-12-08 13:51:01 ET (close of the 13:46:01-stamped 5-minute bar, the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 21.82 / VIX3M 22.93 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-08/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-07 · universe 893 names · breadth 54.42% (pctile 39.6 · NORMAL) · divergence +34.42 pp (BROAD) · AD 257/631/5_

# Breadth & Regime Snapshot — Tuesday, 08 December 2026 (intraday, cron #10)

**Intraday breadth read - 2026-12-08, snapshot at 14:00:01 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-07** session (shibui is T+1, so the newest ingested session is the last completed session before the cron day - Monday's close). The tape and the volatility pair are the **live 2026-12-08** session - quotes stamped 14:01:25-14:01:36 ET with the market open, and a 5-minute volatility bar closing at 2026-12-08 13:51:01 ET. The two layers are never blended. Source of record for the tape: the `market-recap` MCP-over-HTTP bridge; for the volatility pair: Yahoo chart API (the Cboe delayed-quote CDN answered HTTP 403 from this egress); for the settled breadth series: shibui over the same bridge.

## TL;DR

- **Breadth broke lower on the settled session.** **54.42%** of the **893** large caps sit above their own 20-DMA on the settled 2026-12-07 session - the **39.6th percentile** (NORMAL), down from 64.61% on 2026-12-04 - and the settled advance/decline tally was **257 advancing / 631 declining / 5 unchanged**, ratio **0.407**, net **-374**. The 10-session net is still **+1951** with an ADL slope of **+165.87 net advances per session**, so one down session has not broken the 10-day broadening.
- **The divergence blew out to +34.42 pp, BROAD (85.8th percentile), from +4.61 pp (MATCHED) on 2026-12-04.** The index leg slid to **1 of 5** above their own 20-DMA (SPY -4.22%, QQQ -7.49% from their own 50-DMAs), so **the average large cap is healthier than the index - the cap-weighted index is the weak leg**, not the other way round.
- **Read it against a live tape that is re-concentrating into that same weak leg.** At 14:01 ET 2026-12-08 the S&P 500 is **+0.36%** and the Nasdaq Composite **+0.66%**, but the equal-weight RSP is **-0.03%** (-0.39 pp against SPY) and IWM is **-0.41%**, with the green concentrated in XLK +1.14% and XLC +1.76% while XLB -1.04%, XLU -0.86% and XBI -2.22% lag; VIX is **21.82** (-6.19% on the session). The settled level is **one session stale**, and the tape is a cap-weighted bounce into the leg the settled divergence calls weak - not a broad recovery.

## Breadth — 2026-12-07 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 893 |
| Above 20-DMA | 486 (54.42%) |
| Below 20-DMA | 407 (45.58%) |
| Above 50-DMA | 513 (57.45%) |
| Index ETFs above their own 20-DMA | 1 of 5 (20.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 257 advancing / 631 declining / 5 unchanged (A/D ratio 0.407) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **893 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-23 | 756 | 132 | 4 | +624 | -1060 | -279.05 |
| 2026-11-24 | 577 | 312 | 4 | +265 | -795 | -258.76 |
| 2026-11-25 | 682 | 205 | 6 | +477 | -318 | -176.15 |
| 2026-11-27 | 737 | 153 | 3 | +584 | 266 | -76.57 |
| 2026-11-30 | 385 | 505 | 3 | -120 | 146 | 31.25 |
| 2026-12-01 | 494 | 397 | 2 | +97 | 243 | 122.65 |
| 2026-12-02 | 587 | 302 | 4 | +285 | 528 | 192.53 |
| 2026-12-03 | 469 | 417 | 7 | +52 | 580 | 247.96 |
| 2026-12-04 | 474 | 413 | 6 | +61 | 641 | 245.96 |
| 2026-12-07 | 257 | 631 | 5 | -374 | 267 | 165.87 |

**A/D ratio 0.407 today** (257 advancing / 631 declining). Over the last 10 sessions the net advances total **+1951** and the ADL slope is **+165.87 net advances per session** (10-session A/D ratio 1.563). The ADL is cumulative from 2026-09-11, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (260 sessions, 2025-11-24 → 2026-12-07). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 54.42% | — | — |
| `breadth_pctile_1y` | 39.6 | — | NORMAL |
| `breadth_pct_50dma` | 57.45% | — | — |
| `breadth_pctile_1y_50dma` | 49.6 | — | NORMAL |
| `index_etfs_above_20dma` | 1 of 5 | 29.6 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +34.42 pp | BROAD | 85.8 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-01 | -43.34 |
| 2026-12-02 | -36.06 |
| 2026-12-03 | -36.28 |
| 2026-12-04 | +4.61 |
| 2026-12-07 | +34.42 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 271.44 | 273.03 | 275.88 | -1.61% | -0.97 |
| QQQ | 644.16 | 659.17 | 696.29 | -7.49% | -4.46 |
| QQQE | 112.18 | 112.99 | 116.50 | -3.71% | -2.75 |
| RSP | 217.78 | 217.49 | 215.78 | +0.92% | 0.89 |
| SPY | 721.14 | 733.37 | 752.89 | -4.22% | -3.84 |

## Live tape — 2026-12-08

Live quotes stamped **14:01:25-14:01:36 ET** with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself: 33 of 34 symbols `agree`, 1 `unavailable` (ES=F has no CNBC counterpart) and 0 disagreements. These are intraday prints of a session still in progress; the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 7,248.36 | +0.36% | 1,552,501,000 | index level |
| ^IXIC | Nasdaq Composite | 23,982.50 | +0.66% | 5,124,913,000 | index level |
| ^DJI | Dow Jones Industrial Average | 50,591.03 | +0.34% | 301,356,729 | index level |
| ^RUT | Russell 2000 index | 2,711.96 | -0.49% | - | **quote stamped 13:46:30 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 723.74 | +0.36% | 17,666,593 | cap-weighted |
| RSP | S&P 500 | 217.72 | -0.03% | 3,824,403 | equal-weight |
| QQQ | Nasdaq-100 | 648.62 | +0.69% | 21,303,506 | cap-weighted |
| QQQE | Nasdaq-100 | 112.86 | +0.61% | 107,262 | equal-weight |
| IWM | Russell 2000 | 270.32 | -0.41% | 13,008,078 | cap-weighted |
| DIA | Dow Jones | 506.13 | +0.34% | 1,091,924 | cap-weighted |
| ES=F | S&P 500 future | 7,254.25 | +0.32% | 961,331 | **no CNBC cross-check; quote stamped 13:51:31 ET** |
| | | | | | |
| SMH | VanEck Semiconductor | 423.55 | +0.05% | 3,920,062 | semis |
| XLK | Technology | 159.02 | +1.14% | 5,241,930 | sector |
| XLC | Communication services | 111.84 | +1.76% | 5,901,911 | sector |
| XLE | Energy | 62.70 | +0.34% | 12,317,758 | sector |
| XLI | Industrials | 166.31 | -0.36% | 4,546,130 | sector |
| XLY | Consumer discretionary | 116.86 | -0.40% | 4,322,761 | sector |
| XLRE | Real estate | 44.05 | -0.33% | 4,428,011 | sector |
| XLF | Financials | 56.20 | -0.10% | 23,396,917 | sector |
| XLB | Materials | 51.18 | -1.04% | 10,731,522 | sector |
| XLU | Utilities | 43.78 | -0.86% | 16,495,413 | sector |
| XLV | Health care | 185.65 | +0.17% | 6,220,844 | sector |
| XLP | Consumer staples | 92.10 | -0.38% | 7,105,444 | sector |
| XBI | SPDR S&P Biotech | 158.02 | -2.22% | 4,577,397 | sector |
| | | | | | |
| MSFT | Microsoft | 473.17 | +3.18% | 12,369,907 | mega cap |
| META | Meta Platforms | 664.98 | +2.21% | 11,374,245 | mega cap |
| AMZN | Amazon | 259.75 | +1.76% | 16,467,267 | mega cap |
| AAPL | Apple | 352.37 | +0.83% | 14,419,515 | mega cap |
| NVDA | Nvidia | 130.91 | +0.03% | 151,929,395 | mega cap |
| GOOGL | Alphabet | 286.62 | -0.39% | 13,417,416 | mega cap |
| AVGO | Broadcom | 308.29 | -0.62% | 8,714,914 | mega cap |
| INTC | Intel | 55.02 | -1.12% | 42,300,407 | mega cap |
| MU | Micron | 669.85 | -1.22% | 16,896,334 | mega cap |
| TSLA | Tesla | 359.61 | -2.31% | 25,400,974 | mega cap |

**The live spread is a cap-weighted bounce, not a broad one.** RSP (-0.03%) is **-0.39 pp** against SPY (+0.36%), and QQQE (+0.61%) is **-0.08 pp** against QQQ (+0.69%), so the equal-weight leg is flat while the cap-weighted index is green. Leadership is narrow at the top: technology (XLK +1.14%) and communication services (XLC +1.76%) carry the tape on MSFT +3.18%, META +2.21% and AMZN +1.76%, while materials (XLB -1.04%), utilities (XLU -0.86%) and biotech (XBI -2.22%) are the weak sectors and the small-cap leg is red (IWM -0.41%).

**Overnight reference (the `market_snapshot` group, same source).**

| Instrument | Last | Chg % |
|---|---|---|
| ^N225 | 60,012.33 | +0.65% |
| ^HSI | 22,552.78 | +1.26% |
| 000001.SS | 3,639.59 | +0.58% |
| ^FTSE | 10,951.74 | -0.23% |
| ^GDAXI | 25,758.99 | -0.16% |
| ^TNX | 4.99 | -0.38% |
| DX-Y.NYB | 104.74 | +0.09% |
| CL=F | 81.96 | +0.45% |
| GC=F | 3,793.40 | +0.23% |
| BTC-USD | 47,618.34 | +0.46% |

## Volatility — single pair, live

**One pair, one moment: VIX 21.82 / VIX3M 22.93**, quote time **2026-12-08 13:51:01 ET** - the close of the 13:46:01-stamped 5-minute bar, the last **completed** bar at the 14:00:01 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 21.82 | 22.93 |
| Prior session close | 23.26 | 23.81 |
| Change | -6.19% | -3.70% |

**VIX / VIX3M = 0.9516** - below 1.0, so the regime `uncertainty` flag reads **false**. That is a *level* read, not a stability read: the front term sits **1.11 points** below the 3-month (it was 0.55 points below at 23.26/23.81, ratio 0.9769), so the pair sits close to the inversion threshold, and the front leg is already **-6.19%** on the session against -3.70% for the 3-month leg - the front is falling faster than the back.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN - that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a **source-level block** and the run's one degraded source. The print is a **live** regular-hours quote, and the two-pull stability check (`vix_stable`) reads **true**. The same pair, at the same quote time, is used everywhere in this document - no second volatility reading appears anywhere else in the artifact.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The Russell 2000 index quote is stale and is flagged, not smoothed.** `^RUT` came back stamped **13:46:30 ET** while every other quote in the table is stamped 14:01:25-14:01:36 ET, so its **-0.49%** is a quarter-hour-old print. It does not contradict the live IWM ETF (-0.41%), but the ETF is the live line.
- **ES=F has no independent cross-check and is a 10-minute-old print.** The bridge reports its CNBC comparison as `unavailable` (a future has no CNBC quote counterpart) and the quote is stamped **13:51:31 ET**, so the futures leg of the tape (+0.32%) is a **single-source, stale** number while every other symbol in the table is corroborated and live.
- **QQQE is far too thin to carry a fifth of the index leg.** Its session volume at the quote time is **107,262** shares against SPY's **17,666,593** - and QQQE is one of the five identifiers that set the index side of `breadth_divergence`. Its individual print is real; its weight in the divergence is not proportionate to its liquidity.
- **One of the five index identifiers is doing all the work on the index leg.** RSP is the **only** one of the five above both its own 20-DMA (+0.92% from the 50-DMA) and its 50-DMA, while SPY is -4.22% and QQQ -7.49% below their own 50-DMAs. The index leg also mixes two equal-weight identifiers (RSP, QQQE) with three cap-weighted ones, so part of today's **+34.42 pp** is a mix effect, not a clean concentration read.
- **BROAD does not mean the breadth was good - it means the index leg is weaker.** The settled 2026-12-07 session itself was **257 advancing against 631 declining** (net -374), so the **+34.42 pp BROAD** spread compares two *postures* (the average large cap against the index's own 20-DMA); it is not a claim that the session was a broad advance. Reading it as "breadth is healthy" inverts the metric.
- **The divergence whipsawed ~71 pp in three sessions and its percentile says it is a reading, not a regime.** It went **-36.28 pp (NARROW)** on 2026-12-03 to **+4.61 pp (MATCHED)** on 2026-12-04 to **+34.42 pp (BROAD)** on 2026-12-07. Its own 1-year percentile is **85.8**, and the driver is the index leg sliding from 3 of 5 to **1 of 5** above their own 20-DMA in a single session. One session is thin ground for a positioning change.
- **The universe drifted, and the rebuild re-anchors the history with it.** The universe is **893 names** today against **894** in the 2026-12-07 fire (and 896 for 2026-12-04): the market-cap floor is applied to the latest `valuation` rows, so the count moves as those rows refresh - and a rebuild moves earlier published numbers with it. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.
- **One name dominates the tape's leadership.** MSFT's **+3.18%** on 12,369,907 shares is the largest single move in the mega-cap table and the main reason XLK and XLC are green; TSLA's **-2.31%** is the largest decliner. Both are idiosyncratic prints inside a mixed session - neither is evidence about the average large cap.

## Method, source health & caveats

**Sources tried, in the contract order.**

| Source | Status | Note |
|---|---|---|
| `market-recap` bridge - `get_quotes` (34 symbols, 2 batched calls) | ok | quotes stamped 14:01:25-14:01:36 ET, `market_state: open`; the bridge's own CNBC cross-check reports `agrees` on 33 of 34 (ES=F: `unavailable`), 0 disagreements |
| `market-recap` bridge - `market_snapshot` | ok | as_of 19:01:43Z; overnight indices, ^TNX, DXY, WTI, gold, BTC |
| shibui via the same bridge - `stock_data_query` | ok | settled breadth series, A/D series, index-ETF positioning, ATR extensions |
| Yahoo chart API - ^VIX / ^VIX3M 5-minute bars | ok | the volatility pair, pinned to the fire day and the fire clock, both symbols from one shared bar |
| Cboe delayed-quote CDN - `_VIX.json` / `_VIX3M.json` | **failed: HTTP 403** (Cloudflare) | source-level block from this egress; the pair came from Yahoo instead - **degraded source 1 of 1** |
| `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` - no finance MCP is registered in this runtime; the bridge carries the market data |
| `window_check.sh` | ok | window open, `stall_min: 0` - the fire ran on time, nothing was blocked |

**The settled/live split is the spine of this artifact.** Every breadth, advance/decline, percentile and index-positioning number describes the **settled 2026-12-07** session (shibui is T+1, so the newest ingested session is the last completed session before the cron day - Monday's close). Every price in the live tape and the volatility pair belongs to the **live 2026-12-08** session at the 14:01 ET snapshot. The two layers are never blended.

**The universe is not frozen, and a rebuild moves the history with it.** The universe is **893 names** (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves as the vendor `valuation` rows refresh. Rebuilding the same sessions today moves earlier published numbers - the **2026-12-04** session now reads **893 names / 64.61% / +4.61 pp**, where the 2026-12-07 fire published **894 names / 64.43% / +4.43 pp** for that same session. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.

**The end-of-day counterpart for the same settled session already corroborates the direction.** Cron #09's `daily-screens/2026-12-07/breadth.md` reads the same 2026-12-07 session off the TradingView scanner with a **1,095-name** universe: **54.61%** above its 20-DMA, divergence **BROAD +34.61 pp**, and a session tally of **338 advances against 742 declines** (net -404). This artifact reads the same session off shibui with an **893-name** universe: **54.42%**, **BROAD +34.42 pp**, and **257 / 631** (net -374). The levels agree to a fifth of a point and the bands agree exactly, from two different populations and two different market-cap sources - but they are two readings, and the counts differ because the populations differ. Today's 18:30 ET counterpart for the cron day itself is `daily-screens/2026-12-08/breadth.md`.

**Windows.** The breadth percentile is ranked against the trailing series of **260 sessions** (2025-11-24 -> 2026-12-07, 380-day lookback); the ADL is cumulative from **2026-09-11** (a level, +267 net advances) and the slope is the rate over the last 10 sessions. The CSV carries the trailing 30 sessions with exactly one `is_data_date=yes` row.

**The ATR-extension column is really a distance-from-the-50-DMA.** The engine computes the 252-day ATR average inside a CTE that is already filtered to one date, so it degenerates to the 14-day ATR and the published extension is the **distance from the 50-DMA** (the ATR multiple column is against the 14-day ATR). The `late_cycle` flag is computed from the same five index identifiers and is **false** because none of the five is more than 6% above its own 50-DMA - RSP (+0.92%) is the only one above. The extension map is non-empty, so the flag was computed rather than defaulted.
