---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-07 14:00:01 ET"
data_date: "2026-12-04"
live_date: "2026-12-07"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 894 names"
vix_quote_time: "2026-12-07 13:53:31 ET (close of the 13:48:31-stamped 5-minute bar, the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 23.58 / VIX3M 23.96 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-07/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-04 · universe 894 names · breadth 64.43% (pctile 76.7 · NORMAL) · divergence +4.43 pp (MATCHED) · AD 475/413/6_

# Breadth & Regime Snapshot — Monday, 07 December 2026 (intraday, cron #10)

**Intraday breadth read - 2026-12-07, snapshot at 14:00:01 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-04** session (shibui is T+1, so the newest ingested session is the last completed session before the cron day - Friday's close). The tape and the volatility pair are the **live 2026-12-07** session - quotes stamped 14:01:03-14:01:10 ET with the market open, and a 5-minute volatility bar closing at 2026-12-07 13:53:31 ET. The two layers are never blended. Source of record for the tape: the `market-recap` MCP-over-HTTP bridge; for the volatility pair: Yahoo chart API (the Cboe delayed-quote CDN answered HTTP 403 from this egress); for the settled breadth series: shibui over the same bridge.

## TL;DR

- **Breadth improved and the index leg did not - that is the whole story.** **64.43%** of the **894** large caps sit above their own 20-DMA on the settled 2026-12-04 session - the **76.7th percentile** (NORMAL), up from 63.73% on 2026-12-03 - and the settled advance/decline tally was **475 advancing / 413 declining / 6 unchanged**, ratio **1.15**, net **+62**. The 10-session net is **+1778** with an ADL slope of **+245.12 net advances per session**, so the broad market is still broadening.
- **The divergence flipped sign: +4.43 pp, MATCHED** (56.1th percentile), from **-36.58 pp (NARROW)** on 2026-12-03. The index leg dropped from 5 of 5 above its own 20-DMA to **3 of 5** (SPY and QQQ fell below theirs) while the broad universe rose, so **the average large cap is now healthier than the index** - the mega-cap leg is the weak leg, the mirror image of last week.
- **Read it against a live tape that is selling that same leg again.** At 14:01 ET 2026-12-07 the S&P 500 is **-1.17%**, the Nasdaq Composite **-1.72%**, SMH **-4.08%**, NVDA **-6.59%**, MU **-7.47%** and TSLA **-10.95%**, while the equal-weight RSP is only **-0.80%** (+0.30 pp against SPY), communication services is the one green sector (XLC +2.05%, META +4.12%) and VIX is **23.58** (+8.91% on the session). The settled breadth level is **one session stale** and the tape is **confirming** the divergence's direction, not contradicting it.

## Breadth — 2026-12-04 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 894 |
| Above 20-DMA | 576 (64.43%) |
| Below 20-DMA | 318 (35.57%) |
| Above 50-DMA | 542 (60.63%) |
| Index ETFs above their own 20-DMA | 3 of 5 (60.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 475 advancing / 413 declining / 6 unchanged (A/D ratio 1.15) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **894 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-20 | 174 | 716 | 3 | -542 | -1400 | -270.26 |
| 2026-11-23 | 757 | 132 | 4 | +625 | -775 | -280.82 |
| 2026-11-24 | 577 | 313 | 4 | +264 | -511 | -260.28 |
| 2026-11-25 | 683 | 205 | 6 | +478 | -33 | -177.36 |
| 2026-11-27 | 738 | 153 | 3 | +585 | 552 | -77.48 |
| 2026-11-30 | 383 | 508 | 3 | -125 | 427 | 30.39 |
| 2026-12-01 | 494 | 398 | 2 | +96 | 523 | 121.88 |
| 2026-12-02 | 587 | 303 | 4 | +284 | 807 | 191.87 |
| 2026-12-03 | 469 | 418 | 7 | +51 | 858 | 247.16 |
| 2026-12-04 | 475 | 413 | 6 | +62 | 920 | 245.12 |

**A/D ratio 1.15 today** (475 advancing / 413 declining). Over the last 10 sessions the net advances total **+1778** and the ADL slope is **+245.12 net advances per session** (10-session A/D ratio 1.5). The ADL is cumulative from 2026-09-10, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-11-19 → 2026-12-04). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 64.43% | — | — |
| `breadth_pctile_1y` | 76.7 | — | NORMAL |
| `breadth_pct_50dma` | 60.63% | — | — |
| `breadth_pctile_1y_50dma` | 65.3 | — | NORMAL |
| `index_etfs_above_20dma` | 3 of 5 | 55.7 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +4.43 pp | MATCHED | 56.1 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-11-30 | +13.02 |
| 2026-12-01 | -43.62 |
| 2026-12-02 | -36.35 |
| 2026-12-03 | -36.58 |
| 2026-12-04 | +4.43 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 275.80 | 273.15 | 276.09 | -0.10% | -0.06 |
| QQQ | 654.41 | 659.77 | 698.30 | -6.28% | -3.77 |
| QQQE | 113.60 | 112.98 | 116.67 | -2.63% | -1.96 |
| RSP | 219.78 | 217.41 | 215.65 | +1.91% | 1.84 |
| SPY | 728.08 | 734.08 | 753.89 | -3.42% | -3.13 |

## Live tape — 2026-12-07

Live quotes stamped **14:01:03-14:01:10 ET** with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself: 33 of 34 symbols `agree`, 1 `unavailable` (ES=F has no CNBC counterpart) and 0 disagreements. These are intraday prints of a session still in progress, and the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 7,211.80 | -1.17% | 1,698,210,000 | index level |
| ^IXIC | Nasdaq Composite | 23,771.91 | -1.72% | 5,196,871,000 | index level |
| ^DJI | Dow Jones Industrial Average | 50,376.85 | -0.76% | 383,922,068 | index level |
| ^RUT | Russell 2000 index | 2,733.85 | -1.41% | - | **quote stamped 13:46:00 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 720.05 | -1.10% | 21,635,500 | cap-weighted |
| RSP | S&P 500 | 218.03 | -0.80% | 8,018,990 | equal-weight |
| QQQ | Nasdaq-100 | 642.80 | -1.77% | 25,912,758 | cap-weighted |
| QQQE | Nasdaq-100 | 112.11 | -1.31% | 106,320 | equal-weight |
| IWM | Russell 2000 | 271.71 | -1.48% | 11,857,421 | cap-weighted |
| DIA | Dow Jones | 504.07 | -0.69% | 1,326,043 | cap-weighted |
| ES=F | S&P 500 future | 7,225.25 | -1.09% | 1,198,047 | **no CNBC cross-check; quote stamped 13:51:05 ET** |
| | | | | | |
| SMH | VanEck Semiconductor | 422.79 | -4.08% | 5,271,707 | semis |
| XLK | Technology | 156.65 | -2.59% | 7,190,794 | sector |
| XLC | Communication services | 110.25 | +2.05% | 5,105,839 | sector |
| XLE | Energy | 62.88 | -0.05% | 16,708,382 | sector |
| XLI | Industrials | 166.85 | -2.22% | 5,755,200 | sector |
| XLY | Consumer discretionary | 117.38 | -2.14% | 5,938,147 | sector |
| XLRE | Real estate | 44.31 | -0.10% | 4,593,790 | sector |
| XLF | Financials | 56.30 | -0.27% | 18,513,763 | sector |
| XLB | Materials | 51.82 | -1.46% | 7,139,627 | sector |
| XLU | Utilities | 44.02 | -0.89% | 10,869,507 | sector |
| XLV | Health care | 184.87 | -0.28% | 7,866,776 | sector |
| XLP | Consumer staples | 92.43 | -0.21% | 6,941,182 | sector |
| XBI | SPDR S&P Biotech | 160.53 | -2.40% | 4,727,855 | sector |
| | | | | | |
| NVDA | Nvidia | 129.66 | -6.59% | 243,368,148 | mega cap |
| AVGO | Broadcom | 309.65 | -2.37% | 12,091,608 | mega cap |
| MU | Micron | 672.76 | -7.47% | 22,354,883 | mega cap |
| INTC | Intel | 55.19 | -5.68% | 51,649,972 | mega cap |
| MSFT | Microsoft | 452.35 | +0.52% | 10,624,691 | mega cap |
| TSLA | Tesla | 365.69 | -10.95% | 54,034,749 | mega cap |
| GOOGL | Alphabet | 288.70 | +1.24% | 15,284,535 | mega cap |
| AMZN | Amazon | 254.96 | +0.17% | 16,630,956 | mega cap |
| AAPL | Apple | 347.68 | +0.52% | 15,486,470 | mega cap |
| META | Meta Platforms | 651.50 | +4.12% | 9,953,394 | mega cap |

**The live spread is a repeat of the settled theme, and it hits the same leg.** RSP (-0.80%) is **+0.30 pp** against SPY (-1.10%), and QQQE (-1.31%) is **+0.46 pp** against QQQ (-1.77%). The pressure is concentrated in the semiconductor and mega-cap complex (SMH -4.08%, MU -7.47%, NVDA -6.59%, INTC -5.68%, TSLA -10.95%), while communication services is the one sector in the green (XLC +2.05%, META +4.12%, GOOGL +1.24%) and the defensives are flat rather than bid (XLV -0.28%, XLP -0.21%, XLF -0.27%). That is a **leadership shock in the cap-weighted complex, not a broad liquidation** - and it is the live tape, not the settled breadth layer.

**Overnight reference (the `market_snapshot` group, same source).**

| Instrument | Last | Chg % |
|---|---|---|
| ^N225 | 59,623.36 | -0.54% |
| ^HSI | 22,351.86 | +0.36% |
| 000001.SS | 3,600.62 | -0.50% |
| ^FTSE | 10,976.93 | +0.01% |
| ^GDAXI | 25,799.36 | -0.45% |
| ^TNX | 5.02 | -0.12% |
| DX-Y.NYB | 104.60 | -0.28% |
| CL=F | 82.10 | -1.26% |
| GC=F | 3,786.30 | +0.08% |
| BTC-USD | 47,524.17 | +2.43% |

## Volatility — single pair, live

**One pair, one moment: VIX 23.58 / VIX3M 23.96**, quote time **2026-12-07 13:53:31 ET** - the close of the 13:48:31-stamped 5-minute bar, the last **completed** bar at the 14:00:01 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 23.58 | 23.96 |
| Prior session close | 21.65 | 22.47 |
| Change | +8.91% | +6.63% |

**VIX / VIX3M = 0.9841** - below 1.0, so the regime `uncertainty` flag reads **false**. That is a *level* read, not a stability read: the front term is only **0.38 points** below the 3-month (it was 0.82 points below at 21.65/22.47, ratio 0.9635), the pair has flattened further toward the inversion threshold, and the front leg is already **+8.91%** on the session against +6.63% for the 3-month leg.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN - that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a **source-level block** and the run's one degraded source. The print is a **live** regular-hours quote, and the two-pull stability check (`vix_stable`) reads **true**. The same pair, at the same quote time, is used everywhere in this document - no second volatility reading appears anywhere else in the artifact.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The Russell 2000 index quote is stale and is flagged, not smoothed.** `^RUT` came back stamped **13:46:00 ET** while every other quote in the table is stamped 14:01:03-14:01:10 ET, so its **-1.41%** is a quarter-hour-old print. It does not contradict the live IWM ETF (**-1.48%**), but the ETF is the live line.
- **ES=F has no independent cross-check and is a 10-minute-old print.** The bridge reports its CNBC comparison as `unavailable` (a future has no CNBC quote counterpart) and the quote is stamped **13:51:05 ET**, so the futures leg of the tape (-1.09%) is a **single-source, stale** number while every other symbol in the table is corroborated and live.
- **QQQE is far too thin to carry a third of the index leg.** Its session volume at the quote time is **106,320** shares against SPY's **21,635,500** - and QQQE is one of the five identifiers that set the index side of `breadth_divergence`, and one of the three that is still above its own 20-DMA. Its individual print is real; its weight in the divergence is not proportionate to its liquidity.
- **The index leg mixes two equal-weight indices with three cap-weighted ones.** SPY, QQQ and IWM are cap-weighted; **RSP** and **QQQE** are equal-weight. The divergence subtracts the average of all five, and on this session the equal-weight pair is doing the work: RSP (+1.91% vs its own 50-DMA) and QQQE (-2.63%) are 2 of the 3 ETFs still above their 20-DMA. Part of today's **+4.43 pp** is that mix effect, not a clean concentration read.
- **The divergence flipped sign in a single session and its percentile says it is a middling reading, not a regime call.** It went from **-36.58 pp (NARROW)** on 2026-12-03 to **+4.43 pp (MATCHED)** on 2026-12-04, and its own 1-year percentile is only **56.1**. The driver is the index leg dropping from 5 of 5 above its own 20-DMA to **3 of 5** (SPY and QQQ fell below theirs) while the broad universe rose - so the flip says the average large cap is now healthier than the index, and one session is thin ground for a positioning change.
- **The universe drifted, and the rebuild re-anchors the history with it.** The universe is **894 names** today against **896** in the 2026-12-04 fire (and 895 for 2026-12-02): the market-cap floor is applied to the latest `valuation` rows, so the count moves as those rows refresh - and a rebuild moves earlier published numbers with it. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.
- **One name dominates the tape's headline.** TSLA's **-10.95%** on 54,034,749 shares is the largest single move in the mega-cap table and MU's **-7.47%** is next. Both are idiosyncratic prints inside a complex-wide move (SMH -4.08%); neither is evidence about the average large cap.

## Method, source health & caveats

**Sources tried, in the contract order.**

| Source | Status | Note |
|---|---|---|
| `market-recap` bridge - `get_quotes` (34 symbols, 2 batched calls) | ok | quotes stamped 14:01:03-14:01:10 ET, `market_state: open`; the bridge own CNBC cross-check reports `agrees` on 33 of 34 (ES=F: `unavailable`), 0 disagreements |
| `market-recap` bridge - `market_snapshot` | ok | as_of 19:01:12Z; overnight indices, ^TNX, DXY, WTI, gold, BTC |
| shibui via the same bridge - `stock_data_query` | ok | settled breadth series, A/D series, index-ETF positioning, ATR extensions |
| Yahoo chart API - ^VIX / ^VIX3M 5-minute bars | ok | the volatility pair, pinned to the fire day and the fire clock, both symbols from one shared bar |
| Cboe delayed-quote CDN - `_VIX.json` / `_VIX3M.json` | **failed: HTTP 403** (Cloudflare) | source-level block from this egress; the pair came from Yahoo instead - **degraded source 1 of 1** |
| `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` - no finance MCP is registered in this runtime; the bridge carries the market data |
| `window_check.sh` | ok | window open, `stall_min: 0` - the fire ran on time, nothing was blocked |

**The settled/live split is the spine of this artifact.** Every breadth, advance/decline, percentile and index-positioning number describes the **settled 2026-12-04** session (shibui is T+1, so the newest ingested session is the last completed session before the cron day - Friday's close). Every price in the live tape and the volatility pair belongs to the **live 2026-12-07** session at the 14:01 ET snapshot. The two layers are never blended.

**The universe is not frozen, and a rebuild moves the history with it.** The universe is **894 names** (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves as the vendor `valuation` rows refresh. Rebuilding the same sessions today moves earlier published numbers - the **2026-12-03** session now reads **894 names / 63.42% / -36.58 pp**, where the 2026-12-04 fire published **896 names / 63.73% / -36.27 pp** for that same session. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.

**The end-of-day counterpart is a different population, by construction.** Cron #09's `daily-screens/2026-12-07/breadth.md` reads the same 2026-12-04 session off the TradingView scanner with a **1,099-name** universe (63.15% above its 20-DMA), against this artifact's shibui **894-name** universe (64.43%). The two are not two readings of one series - the market-cap sources differ - so a reader comparing them should compare bands and direction, not the levels.

**Windows.** The breadth percentile is ranked against the trailing series of **262 sessions** (2025-11-19 -> 2026-12-04, 380-day lookback); the ADL is cumulative from **2026-09-10** (a level, +920 net advances) and the slope is the rate over the last 10 sessions. The CSV carries the trailing 30 sessions with exactly one `is_data_date=yes` row.

**The ATR-extension column is really a distance-from-the-50-DMA.** The engine computes the 252-day ATR average inside a CTE that is already filtered to one date, so it degenerates to the 14-day ATR and the published extension is the **distance from the 50-DMA** (the ATR multiple column is against the 14-day ATR). The `late_cycle` flag is computed from the same five index identifiers and is **false** because none of the five is more than 6% above its own 50-DMA - RSP (+1.91%) is the only one above, and QQQ (-6.28%), SPY (-3.42%) and IWM (-0.10%) are below it.
