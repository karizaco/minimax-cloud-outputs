---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-10 14:00:00 ET"
data_date: "2026-12-09"
live_date: "2026-12-10"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 893 names"
vix_quote_time: "2026-12-10 13:51:16 ET (close of the 13:46:16-stamped 5-minute bar, the last COMPLETED bar at the 14:00:00 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 26.07 / VIX3M 25.89 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-10/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: true
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-09 · universe 893 names · breadth 56.77% (pctile 50.4 · NORMAL) · divergence -3.23 pp (MATCHED) · AD 482/407/4_

# Breadth & Regime Snapshot — Thursday, 10 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth snapshot · Cboe volatility CDN blocked; pair from Yahoo**

**Intraday breadth read, fired 2026-12-10 14:00:00 ET.** The breadth numbers describe the **2026-12-09 settled close** (shibui is T+1); the tape and the volatility pair describe the **2026-12-10 session**. Source of record: shibui over the MCP bridge for the settled layer, the bridge's market-recap for the live quotes, and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN is 403 from this egress).

## TL;DR

- **Breadth is mid-pack on the settled session, and the live tape is a broad risk-off selloff.** **56.77%** of the **893** large caps sit above their own 20-DMA on the settled 2026-12-09 session - the **50.4th percentile** (NORMAL) - with the 50-DMA split at **56.33%** (percentile 46.2, NORMAL). The settled advance/decline tally was **482 advancing / 407 declining / 4 unchanged**, ratio **1.184**, net **+75**. The 10-session net is **+1129** with an ADL slope of **+46.68 net advances per session**, so the 10-day broadening intact. But the live tape at 14:01 ET has every index down more than 2.4% (S&P 500 **-2.54%**, Nasdaq **-2.68%**, Dow **-2.73%**), led by semis (SMH **-4.25%**).
- **The divergence is MATCHED at -3.23 pp (51.9th percentile) - the two legs agree, and that is not a bullish statement.** The index ETFs are **3 of 5** above their own 20-DMA (only RSP is above its own 50-DMA; SPY is -3.53% and QQQ -5.65% from theirs), so the average large cap and the index are at the same posture - neither is the weak leg, and the spread has swung 71 pp in five sessions (NARROW on 12-03, BROAD on 12-07, MATCHED now).
- **The caveat that changes how to read it: the volatility term structure has inverted.** VIX **26.07** is now **above** VIX3M **25.89** (ratio 1.0070), so the regime `uncertainty` flag reads **true** where yesterday's fire read **false**. The front leg is **+25.88%** on the session against **+16.73%** for the 3-month. And the settled breadth layer is **one session stale** - it describes a mildly positive 2026-12-09 session, not the -2.5% tape in progress.

## Breadth — 2026-12-09 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 893 |
| Above 20-DMA | 507 (56.77%) |
| Below 20-DMA | 386 (43.23%) |
| Above 50-DMA | 503 (56.33%) |
| Index ETFs above their own 20-DMA | 3 of 5 (60.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 482 advancing / 407 declining / 4 unchanged (A/D ratio 1.184) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **893 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-25 | 682 | 205 | 6 | +477 | -45 | -176.1 |
| 2026-11-27 | 736 | 154 | 3 | +582 | 537 | -76.53 |
| 2026-11-30 | 383 | 507 | 3 | -124 | 413 | 31.08 |
| 2026-12-01 | 493 | 398 | 2 | +95 | 508 | 122.24 |
| 2026-12-02 | 588 | 301 | 4 | +287 | 795 | 191.95 |
| 2026-12-03 | 470 | 416 | 7 | +54 | 849 | 247.23 |
| 2026-12-04 | 473 | 414 | 6 | +59 | 908 | 245.11 |
| 2026-12-07 | 258 | 630 | 5 | -372 | 536 | 165.19 |
| 2026-12-08 | 442 | 446 | 5 | -4 | 532 | 103.05 |
| 2026-12-09 | 482 | 407 | 4 | +75 | 607 | 46.68 |

**A/D ratio 1.184 today** (482 advancing / 407 declining). Over the last 10 sessions the net advances total **+1129** and the ADL slope is **+46.68 net advances per session** (10-session A/D ratio 1.291). The ADL is cumulative from 2026-09-15, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-11-24 → 2026-12-09). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 56.77% | — | — |
| `breadth_pctile_1y` | 50.4 | — | NORMAL |
| `breadth_pct_50dma` | 56.33% | — | — |
| `breadth_pctile_1y_50dma` | 46.2 | — | NORMAL |
| `index_etfs_above_20dma` | 3 of 5 | 55.7 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -3.23 pp | MATCHED | 51.9 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-03 | -36.39 |
| 2026-12-04 | +4.39 |
| 2026-12-07 | +34.31 |
| 2026-12-08 | +11.96 |
| 2026-12-09 | -3.23 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 272.44 | 272.03 | 275.56 | -1.13% | -0.68 |
| QQQ | 653.69 | 656.64 | 692.87 | -5.65% | -3.34 |
| QQQE | 113.96 | 112.81 | 116.23 | -1.96% | -1.44 |
| RSP | 218.26 | 217.20 | 216.12 | +0.99% | 0.95 |
| SPY | 724.75 | 730.70 | 751.28 | -3.53% | -3.19 |

## Live tape — 2026-12-10

Live quotes stamped **14:00:48-14:01:05 ET** with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself: 33 of 34 symbols `agree`, 1 `unavailable` (ES=F has no CNBC counterpart) and 0 disagreements. These are intraday prints of a session still in progress; the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 7,073.93 | -2.54% | 1,660,369,000 | index level |
| ^IXIC | Nasdaq Composite | 23,418.71 | -2.68% | 5,445,782,000 | index level |
| ^DJI | Dow Jones Industrial Average | 49,351.39 | -2.73% | 338,936,386 | index level |
| ^RUT | Russell 2000 index | 2,663.00 | -2.63% | - | **quote stamped 13:45:55 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 706.36 | -2.54% | 38,038,240 | cap-weighted |
| RSP | S&P 500 | 212.93 | -2.44% | 7,611,975 | equal-weight |
| QQQ | Nasdaq-100 | 635.37 | -2.80% | 36,636,559 | cap-weighted |
| QQQE | Nasdaq-100 | 110.58 | -2.97% | 145,876 | equal-weight |
| IWM | Russell 2000 | 265.21 | -2.65% | 20,846,772 | cap-weighted |
| DIA | Dow Jones | 493.76 | -2.73% | 2,741,856 | cap-weighted |
| ES=F | S&P 500 future | 7,083.00 | -2.50% | 1,454,351 | **no CNBC cross-check; quote stamped 13:50:58 ET** |
| | | | | | |
| SMH | VanEck Semiconductor | 417.24 | -4.25% | 5,567,926 | semis |
| XLK | Technology | 155.15 | -3.56% | 10,480,117 | sector |
| XLC | Communication services | 109.51 | -1.64% | 4,415,309 | sector |
| XLE | Energy | 61.80 | -1.63% | 20,611,320 | sector |
| XLI | Industrials | 163.38 | -3.08% | 9,924,016 | sector |
| XLY | Consumer discretionary | 114.30 | -2.06% | 4,840,057 | sector |
| XLRE | Real estate | 43.65 | -1.26% | 3,949,080 | sector |
| XLF | Financials | 54.93 | -2.26% | 28,020,864 | sector |
| XLB | Materials | 50.05 | -3.35% | 12,209,431 | sector |
| XLU | Utilities | 43.10 | -1.42% | 12,401,748 | sector |
| XLV | Health care | 180.31 | -1.90% | 5,527,280 | sector |
| XLP | Consumer staples | 89.92 | -1.60% | 15,921,715 | sector |
| XBI | SPDR S&P Biotech | 156.76 | -2.34% | 4,958,100 | sector |
| | | | | | |
| MSFT | Microsoft | 444.01 | -3.03% | 11,317,728 | mega cap |
| META | Meta Platforms | 645.92 | -0.81% | 8,460,593 | mega cap |
| AMZN | Amazon | 250.25 | -2.84% | 17,504,914 | mega cap |
| AAPL | Apple | 343.42 | -2.51% | 17,197,515 | mega cap |
| NVDA | Nvidia | 126.44 | -4.80% | 174,701,779 | mega cap |
| GOOGL | Alphabet | 272.55 | -3.54% | 18,105,424 | mega cap |
| AVGO | Broadcom | 325.90 | +3.01% | 33,988,097 | mega cap |
| INTC | Intel | 53.83 | -6.47% | 53,106,314 | mega cap |
| MU | Micron | 720.29 | -2.54% | 33,295,463 | mega cap |
| TSLA | Tesla | 346.82 | -0.63% | 20,867,293 | mega cap |

**The live leg is a broad, risk-off selloff with a mild equal-weight edge.** Every index is red by more than 2.4%: the S&P 500 -2.54%, the Nasdaq Composite -2.68% and the Dow -2.73%. The equal-weight RSP is **-2.44%**, **+0.10 pp** against SPY (-2.54%), and the equal-weight QQQE is **-2.97%**, **-0.17 pp** against QQQ (-2.80%) - so the small-cap leg (IWM -2.65%) and the equal-weight Nasdaq leg are the weaker ones, and the cap-weighted mega-caps are carrying a slightly better tape than the average stock on the index leg.

**The damage is concentrated in semiconductors and technology.** SMH is **-4.25%** - the worst line in the table - with XLK **-3.56%**, XLB **-3.35%** and XLI **-3.08%** behind it, and the mega-cap table explains it: INTC **-6.47%** and NVDA **-4.80%**. The defensives held up comparatively - XLRE **-1.26%**, XLU **-1.42%**, XLP **-1.60%**, XLE **-1.63%** - which is the signature of a de-risking tape rather than a growth scare. AVGO **+3.01%** is the only green mega-cap, and META **-0.81%** and TSLA **-0.63%** are the mildest decliners in that table.

**Overnight reference (the `market_snapshot` group, same source).**

| Instrument | Last | Chg % |
|---|---|---|
| ^N225 | 59,814.04 | +0.77% |
| ^HSI | 22,424.43 | -0.57% |
| 000001.SS | 3,652.71 | +0.36% |
| ^FTSE | 10,877.32 | -0.92% |
| ^GDAXI | 25,605.05 | -1.43% |
| ^TNX | 4.92 | -0.28% |
| DX-Y.NYB | 105.51 | +0.82% |
| CL=F | 82.00 | -0.01% |
| GC=F | 3,744.30 | -1.51% |
| BTC-USD | 47,376.44 | -6.05% |

## Volatility — single pair, live

**One pair, one moment: VIX 26.07 / VIX3M 25.89**, quote time **2026-12-10 13:51:16 ET** - the close of the 13:46:16-stamped 5-minute bar, the last **completed** bar at the 14:00:00 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 26.07 | 25.89 |
| Prior session close | 20.71 | 22.18 |
| Change | +25.88% | +16.73% |

**VIX / VIX3M = 1.0070 - above 1.0, so the regime `uncertainty` flag reads **true** for the first time in this series.** That is a real regime change, not a rounding artifact: the front term has climbed **+25.88%** on the session to **26.07** while the 3-month leg is up only **+16.73%** to **25.89**, so the **term structure has inverted** - the front is now **0.18 points** above the 3-month, against 1.47 points below at the prior close (20.71/22.18, ratio 0.9337). Yesterday's fire read the same rule as **false**; the flag flips on this session's move, and it is the front leg doing it.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN - that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a **source-level block** and the run's one degraded source. The print is a **live** regular-hours quote, and the two-pull stability check (`vix_stable`) reads **true**. The same pair, at the same quote time, is used everywhere in this document - no second volatility reading appears anywhere else in the artifact.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | true | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The volatility term structure has inverted and the regime flag flips with it.** VIX **26.07** is now **above** VIX3M **25.89** (ratio 1.0070), so `uncertainty` reads **true** where yesterday's fire read **false**. The move is front-loaded: the front leg is **+25.88%** on the session against **+16.73%** for the 3-month. This is the one flag in this artifact that changes how the whole tape should be read, and it is driven by a live intraday print that can invert back before the close.
- **The Russell 2000 index quote is stale and is flagged, not smoothed.** `^RUT` came back stamped **13:45:55 ET** while every other quote in the table is stamped 14:00:48-14:01:05 ET, so its **-2.63%** is a quarter-hour-old print. It does not contradict the live IWM ETF (-2.65%), but the ETF is the live line.
- **ES=F has no independent cross-check and is a 10-minute-old print.** The bridge reports its CNBC comparison as `unavailable` (a future has no CNBC quote counterpart) and the quote is stamped **13:50:58 ET**, so the futures leg of the tape (-2.50%) is a **single-source, stale** number while every other symbol in the table is corroborated and live.
- **QQQE is far too thin to carry a fifth of the index leg.** Its session volume at the quote time is **145,876** shares against SPY's **38,038,240** - and QQQE is one of the five identifiers that set the index side of `breadth_divergence`. Its individual print is real; its weight in the divergence is not proportionate to its liquidity.
- **The settled session and the live tape describe opposite tapes.** The settled 2026-12-09 session was mildly **positive** on participation - **482 advancing / 407 declining** (net +75) at **56.77%** above the 20-DMA - while the live 2026-12-10 tape is **-2.5% to -2.7% across every index**. The settled layer is one session stale; it does not describe the session now in progress, and the divergence number below is a **yesterday** posture comparison, not a live one.
- **BROAD/MATCHED here does not mean the breadth was good - it means the two legs agree.** The settled 2026-12-09 session itself was **482 advancing against 407 declining** (net +75), so the **-3.23 pp MATCHED** spread compares two *postures* (the average large cap against the index's own 20-DMA); it is not a claim that the session was a broad advance or a broad decline.
- **The divergence whipsawed ~71 pp in five sessions and its percentile says it is a reading, not a regime.** It went **-36.39 pp (NARROW)** on 2026-12-03 to **+34.31 pp (BROAD)** on 2026-12-07 to **-3.23 pp (MATCHED)** on 2026-12-09. Its own 1-year percentile is **51.9** - a coin flip - and the driver is the index leg moving between 1 and 5 of 5 above their own 20-DMA from session to session. One session is thin ground for a positioning change.
- **The universe drifted, and the rebuild re-anchors the history with it.** The universe is **893 names** today against **894** in the 2026-12-09 fire: the market-cap floor is applied to the latest `valuation` rows, so the count moves as those rows refresh - and a rebuild moves earlier published numbers with it. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.
- **Two mega-cap names carry the whole technology leg.** INTC's **-6.47%** on 53,106,314 shares and NVDA's **-4.80%** on 174,701,779 shares are the two largest decliners in the mega-cap table and the main reason SMH is -4.25% and XLK is -3.56%. AVGO **+3.01%** is the only green mega-cap - an idiosyncratic exception, not evidence about the semiconductor group.

## Method, source health & caveats

**Sources tried, in the contract order.**

| Source | Status | Note |
|---|---|---|
| `market-recap` bridge - `get_quotes` (34 symbols, 1 batched call) | ok | quotes stamped 14:00:48-14:01:05 ET, `market_state: open`; the bridge's own CNBC cross-check reports `agrees` on 33 of 34 (ES=F: `unavailable`), 0 disagreements |
| `market-recap` bridge - `market_snapshot` | ok | as_of 19:01:25Z; overnight indices, ^TNX, DXY, WTI, gold, BTC |
| shibui via the same bridge - `stock_data_query` | ok | settled breadth series, A/D series, index-ETF positioning, ATR extensions |
| Yahoo chart API - ^VIX / ^VIX3M 5-minute bars | ok | the volatility pair, pinned to the fire day and the fire clock, both symbols from one shared bar |
| Cboe delayed-quote CDN - `_VIX.json` / `_VIX3M.json` | **failed: HTTP 403** (Cloudflare) | source-level block from this egress; the pair came from Yahoo instead - **degraded source 1 of 1** |
| `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` - no finance MCP is registered in this runtime; the bridge carries the market data |
| `window_check.sh` | ok | window open, `stall_min: 0` - the fire ran on time, nothing was blocked |

**The settled/live split is the spine of this artifact.** Every breadth, advance/decline, percentile and index-positioning number describes the **settled 2026-12-09** session (shibui is T+1, so the newest ingested session is the last completed session before the cron day - Wednesday's close). Every price in the live tape and the volatility pair belongs to the **live 2026-12-10** session at the 14:01 ET snapshot. The two layers are never blended.

**The universe is not frozen, and a rebuild moves the history with it.** The universe is **893 names** (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves as the vendor `valuation` rows refresh. Rebuilding the same sessions today moves earlier published numbers - the **2026-12-08** session now reads **893 names / 51.96% / +11.96 pp**, where the 2026-12-09 fire published **894 names / 52.13% / +12.13 pp** for that same session. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.

**The end-of-day counterpart for the same settled session already corroborates the direction.** Cron #09's `daily-screens/2026-12-09/breadth.md` reads the same 2026-12-09 session off the TradingView scanner with a **1,084-name** universe: **55.17%** above its 20-DMA, divergence **MATCHED -4.83 pp**, and a session tally of **618 advances against 461 declines**. This artifact reads the same session off shibui with an **893-name** universe: **56.77%**, **MATCHED -3.23 pp**, and **482 / 407**. The levels agree to about a point and a half and the bands agree exactly, from two different populations and two different market-cap sources - but they are two readings, and the counts differ because the populations differ. Today's 18:30 ET counterpart for the cron day itself is `daily-screens/2026-12-10/breadth.md`.

**Windows.** The breadth percentile is ranked against the trailing series of **262 sessions** (2025-11-24 -> 2026-12-09, 380-day lookback); the ADL is cumulative from **2026-09-15** (a level, +607 net advances) and the slope is the rate over the last 10 sessions. The CSV carries the trailing 30 sessions with exactly one `is_data_date=yes` row.

**The ATR-extension column is really a distance-from-the-50-DMA.** The engine computes the 252-day ATR average inside a CTE that is already filtered to one date, so it degenerates to the 14-day ATR and the published extension is the **distance from the 50-DMA** (the ATR multiple column is against the 14-day ATR). The `late_cycle` flag was therefore computed rather than defaulted, and the `atr_extensions` map is non-empty (5 of 5 index ETFs).

**No live advance/decline tally exists on any reachable feed.** The advance/decline figures in this artifact are the **settled 2026-12-09** tally computed from shibui's own closes over the same indicator-joined large-cap population as the breadth percentage (advancing + declining + unchanged = 893 = the published universe of 893). There is no live A/D feed, so the live tape section carries no participation count and does not imply one.
