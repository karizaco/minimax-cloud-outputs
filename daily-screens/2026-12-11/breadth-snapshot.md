---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-11 14:00:00 ET"
data_date: "2026-12-10"
live_date: "2026-12-11"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 879 names"
vix_quote_time: "2026-12-11 13:51:46 ET (close of the 13:46:46-stamped 5-minute bar, the last COMPLETED bar at the 14:00:00 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 22.75 / VIX3M 23.78 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-11/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-10 · universe 879 names · breadth 29.92% (pctile 13.4 · BELOW_NORMAL) · divergence +29.92 pp (BROAD) · AD 59/820/0_

# Breadth & Regime Snapshot — Friday, 11 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth snapshot · Cboe volatility CDN blocked; pair from Yahoo**

**Intraday breadth read, fired 2026-12-11 14:00:00 ET.** The breadth numbers describe the **2026-12-10 settled close** (shibui is T+1) - a broad risk-off collapse - while the tape and the volatility pair describe the **2026-12-11 session**, a sharp narrow bounce. Source of record: shibui over the MCP bridge for the settled layer, the bridge's market-recap for the live quotes, and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN is 403 from this egress).

## TL;DR

- **The settled session was a broad risk-off collapse, and the live tape is a sharp narrow bounce.** **29.92%** of the **879** large caps sit above their own 20-DMA on the settled 2026-12-10 session - the **13.4th percentile** (BELOW_NORMAL) - with the 50-DMA split at **42.21%** (percentile 18.0, BELOW_NORMAL). The settled advance/decline tally was **59 advancing / 820 declining / 0 unchanged**, ratio **0.072**, net **-761** - and the ADL slope has flipped to **-33.81 net advances per session**. But the live tape at 14:01 ET is green across every index (S&P 500 **+0.76%**, Nasdaq **+1.32%**, Dow **+0.22%**), led by semis (SMH **+3.64%**).
- **The divergence is BROAD at +29.92 pp (83.1th percentile) - but that is the denominator talking, not participation.** The index ETFs are **0 of 5** above their own 20-DMA and **0 of 5** above their own 50-DMA (SPY -6.21%, QQQ -8.42% from theirs), so the large-cap universe reads "broad" by construction - the index is the weakest thing on the board, not a healthy average stock. The spread has swung 38 pp in five sessions (MATCHED -3.23 pp on 12-09, BROAD +29.92 pp now).
- **The caveat that changes how to read it: the bounce is narrow, and the settled layer is one session stale.** RSP **+0.55%** lags SPY **+0.77%** by 0.22 pp and IWM **+0.26%** barely moves, while the sector line is carried by three mega-caps (AVGO **+9.21%**, MU **+7.04%**, INTC **+3.08%**). Volatility is **collapsing into the bounce**: VIX **22.75** is down **13.33%** to below VIX3M **23.78** (ratio 0.9567), so the regime `uncertainty` flag reads **false** again after yesterday's inversion. And the breadth layer describes a crash session, not the session in progress.

## Breadth — 2026-12-10 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 879 |
| Above 20-DMA | 263 (29.92%) |
| Below 20-DMA | 616 (70.08%) |
| Above 50-DMA | 371 (42.21%) |
| Index ETFs above their own 20-DMA | 0 of 5 (0.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 59 advancing / 820 declining / 0 unchanged (A/D ratio 0.072) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **879 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-27 | 722 | 154 | 3 | +568 | 843 | -75.43 |
| 2026-11-30 | 376 | 500 | 3 | -124 | 719 | 29.87 |
| 2026-12-01 | 481 | 396 | 2 | +85 | 804 | 118.89 |
| 2026-12-02 | 578 | 297 | 4 | +281 | 1085 | 187.13 |
| 2026-12-03 | 461 | 411 | 7 | +50 | 1135 | 240.88 |
| 2026-12-04 | 469 | 404 | 6 | +65 | 1200 | 238.76 |
| 2026-12-07 | 256 | 618 | 5 | -362 | 838 | 160.67 |
| 2026-12-08 | 435 | 439 | 5 | -4 | 834 | 99.93 |
| 2026-12-09 | 471 | 404 | 4 | +67 | 901 | 44.87 |
| 2026-12-10 | 59 | 820 | 0 | -761 | 140 | -33.81 |

**A/D ratio 0.072 today** (59 advancing / 820 declining). Over the last 10 sessions the net advances total **-135** and the ADL slope is **-33.81 net advances per session** (10-session A/D ratio 0.97). The ADL is cumulative from 2026-09-16, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (261 sessions, 2025-11-26 → 2026-12-10). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 29.92% | — | — |
| `breadth_pctile_1y` | 13.4 | — | BELOW_NORMAL |
| `breadth_pct_50dma` | 42.21% | — | — |
| `breadth_pctile_1y_50dma` | 18.0 | — | BELOW_NORMAL |
| `index_etfs_above_20dma` | 0 of 5 | 14.6 | BELOW_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +29.92 pp | BROAD | 83.1 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-04 | +4.51 |
| 2026-12-07 | +34.27 |
| 2026-12-08 | +11.99 |
| 2026-12-09 | -3.23 |
| 2026-12-10 | +29.92 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 264.13 | 271.08 | 275.28 | -4.05% | -2.43 |
| QQQ | 632.60 | 653.75 | 690.73 | -8.42% | -4.93 |
| QQQE | 110.23 | 112.43 | 116.04 | -5.00% | -3.67 |
| RSP | 212.25 | 216.68 | 216.21 | -1.83% | -1.75 |
| SPY | 703.50 | 727.88 | 750.09 | -6.21% | -5.59 |

## Live tape — 2026-12-11

Live quotes stamped **14:01:14-14:01:31 ET** with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself: **33 of 34** symbols `agree`, 1 `unavailable` (ES=F has no CNBC counterpart) and **0 disagreements**. These are intraday prints of a session still in progress; the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 7,100.01 | +0.76% | 1,634,079,000 | index level |
| ^IXIC | Nasdaq Composite | 23,643.43 | +1.32% | 4,687,081,000 | index level |
| ^DJI | Dow Jones Industrial Average | 49,256.68 | +0.22% | 319,571,263 | index level |
| ^RUT | Russell 2000 index | 2,663.13 | +0.38% | - | **quote stamped 13:46:20 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 708.90 | +0.77% | 33,634,608 | cap-weighted |
| RSP | S&P 500 | 213.42 | +0.55% | 5,820,689 | equal-weight |
| QQQ | Nasdaq-100 | 642.63 | +1.59% | 32,807,207 | cap-weighted |
| QQQE | Nasdaq-100 | 111.61 | +1.25% | 114,739 | equal-weight |
| IWM | Russell 2000 | 264.81 | +0.26% | 18,795,676 | cap-weighted |
| DIA | Dow Jones | 492.93 | +0.27% | 1,723,866 | cap-weighted |
| ES=F | S&P 500 future | 7,114.50 | +0.87% | 1,550,667 | **no CNBC cross-check; quote stamped 13:51:20 ET** |
| | | | | | |
| SMH | VanEck Semiconductor | 428.53 | +3.64% | 6,918,512 | semis |
| XLK | Technology | 156.71 | +1.63% | 8,421,596 | sector |
| XLC | Communication services | 111.25 | +1.57% | 4,248,498 | sector |
| XLE | Energy | 59.37 | -3.91% | 40,264,211 | sector |
| XLI | Industrials | 164.44 | +1.22% | 4,730,196 | sector |
| XLY | Consumer discretionary | 115.99 | +1.43% | 4,478,344 | sector |
| XLRE | Real estate | 43.92 | +1.28% | 5,828,899 | sector |
| XLF | Financials | 54.63 | -0.07% | 24,355,952 | sector |
| XLB | Materials | 50.32 | +1.15% | 8,304,598 | sector |
| XLU | Utilities | 42.34 | -1.27% | 14,493,328 | sector |
| XLV | Health care | 180.26 | +0.35% | 6,801,368 | sector |
| XLP | Consumer staples | 90.14 | +0.25% | 9,075,682 | sector |
| XBI | SPDR S&P Biotech | 156.91 | +0.27% | 3,681,844 | sector |
| | | | | | |
| MSFT | Microsoft | 441.07 | -0.12% | 9,101,106 | mega cap |
| META | Meta Platforms | 682.82 | +5.16% | 12,648,844 | mega cap |
| AMZN | Amazon | 252.56 | +1.07% | 15,983,711 | mega cap |
| AAPL | Apple | 340.85 | -0.17% | 15,741,128 | mega cap |
| NVDA | Nvidia | 127.92 | +1.87% | 171,735,679 | mega cap |
| GOOGL | Alphabet | 267.73 | -1.56% | 24,934,765 | mega cap |
| AVGO | Broadcom | 352.38 | +9.21% | 31,208,124 | mega cap |
| INTC | Intel | 54.92 | +3.08% | 45,081,930 | mega cap |
| MU | Micron | 759.75 | +7.04% | 31,402,522 | mega cap |
| TSLA | Tesla | 351.10 | +0.93% | 19,235,268 | mega cap |

**The live leg is a sharp relief bounce, and it is narrow.** Every index is green but the gains are concentrated: the S&P 500 +0.76%, the Nasdaq Composite +1.32% and the Dow +0.22%. The cap-weighted SPY is **+0.77%** against the equal-weight RSP **+0.55%** - **-0.22 pp** the other way - and the Nasdaq pair splits the same way, QQQ **+1.59%** versus QQQE **+1.25%** (**-0.34 pp**). Small caps barely participate at all: IWM **+0.26%**, DIA **+0.27%**. So the tape is a mega-cap/semi-led bounce after yesterday's crash, not a breadth repair.

**Semiconductors are doing the work.** SMH is **+3.64%** - the best line in the table by a wide margin - with XLK **+1.63%**, XLC **+1.57%**, XLY **+1.43%** and XLRE **+1.28%** behind it, and the mega-cap table explains it: AVGO **+9.21%**, MU **+7.04%**, META **+5.16%**, INTC **+3.08%**, NVDA **+1.87%**. Those are the same names that led yesterday's selloff, so this is the sharpest-beta leg bouncing hardest. The names that did not bounce are as telling: GOOGL **-1.56%**, MSFT **-0.12%**, AAPL **-0.17%**.

**Energy is the clear outlier, on the other side of the tape.** XLE is **-3.91%** - the only sector more than 2% down - and the overnight snapshot carries the reason: WTI (CL=F) **-5.59%** at **77.33**. Utilities (XLU **-1.27%**) and financials (XLF **-0.07%**) are flat-to-down - the two classic defensives are not being bought, which says this is a risk-on bounce in growth, not a defensive rotation.

**Overnight reference (the `market_snapshot` group, same source, as_of 19:01:38Z).**

| Instrument | Last | Chg % |
|---|---|---|
| ^N225 | 57,564.61 | -3.76% |
| ^HSI | 22,227.41 | -0.96% |
| 000001.SS | 3,629.10 | -0.16% |
| ^FTSE | 10,790.92 | -0.79% |
| ^GDAXI | 25,315.60 | -1.13% |
| ^TNX | 4.89 | -0.77% |
| DX-Y.NYB | 105.54 | -0.12% |
| CL=F | 77.33 | -5.59% |
| GC=F | 3,746.70 | +0.02% |
| BTC-USD | 46,813.81 | -0.13% |

## Volatility — single pair, live

**One pair, one moment: VIX 22.75 / VIX3M 23.78**, quote time **2026-12-11 13:51:46 ET** - the close of the 13:46:46-stamped 5-minute bar, the last **completed** bar at the 14:00:00 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 22.75 | 23.78 |
| Prior session close | 26.25 | 25.82 |
| Change | -13.33% | -7.90% |

**VIX / VIX3M = 0.9567 - back below 1.0, so the regime `uncertainty` flag reads **false** again.** Yesterday's fire read the same rule as **true** (VIX 26.07 above VIX3M 25.89, ratio 1.0070) and the settled 2026-12-10 close printed the same inversion (26.23 / 25.83, ratio 1.0155). The front leg has now fallen **-13.33%** to **22.75** while the 3-month leg is down **-7.90%** to **23.78** - the front is **1.03 points below** the 3-month again, against **0.43 points above** at the prior close. Volatility is **collapsing into the bounce**, and the term structure has normalised with it.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN - that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a **source-level block** and this run's one degraded source. The print is a **live** regular-hours quote, and the two-pull stability check (`vix_stable`) reads **true**. The same pair, at the same quote time, is used everywhere in this document - no second volatility reading appears anywhere else in the artifact.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 50 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The BROAD divergence label is an artifact of the denominator, not a healthy tape.** It reads **+29.92 pp** only because the index-ETF side of the subtraction is **0%** - **0 of 5** index ETFs are above their own 20-DMA on the settled 2026-12-10 session. On a session when every index ETF is under its 20-day mean, the large-cap universe reads "broad" by construction. The A/D tally on the same population (**59 advancing against 820 declining**) tells the opposite story, and the level itself is **29.92%** - the **13.4th percentile**, **BELOW_NORMAL**. Cron #09's end-of-day read of the same session reached the same conclusion from a different population.
- **The bounce is narrow, so the relief is not a breadth repair.** RSP **+0.55%** versus SPY **+0.77%** (-0.22 pp), QQQE **+1.25%** versus QQQ **+1.59%** (-0.34 pp), IWM **+0.26%** and DIA **+0.27%** - the equal-weight and small-cap legs are not joining the rally, and the 2026-12-10 session left **0 of 5** index ETFs above their own 20-DMA. The market is repricing the crash, not broadening.
- **The Russell 2000 index quote is stale and is flagged, not smoothed.** `^RUT` came back stamped **13:46:20 ET** while every other quote in the table is stamped 14:01:14-14:01:31 ET, so its **+0.38%** is a quarter-hour-old print. It does not contradict the live IWM ETF (+0.26%), but the ETF is the live line.
- **ES=F has no independent cross-check and is a 10-minute-old print.** The bridge reports its CNBC comparison as `unavailable` (a future has no CNBC quote counterpart) and the quote is stamped **13:51:20 ET**, so the futures leg of the tape (+0.87%) is a **single-source, stale** number while every other symbol in the table is corroborated and live.
- **QQQE is far too thin to carry a fifth of the index leg.** Its session volume at the quote time is **114,739** shares against SPY's **33,634,608** - and QQQE is one of the five identifiers that set the index side of `breadth_divergence`. Its individual print is real; its weight in the divergence is not proportionate to its liquidity.
- **The settled session and the live tape describe opposite sessions.** The settled 2026-12-10 session was a **broad risk-off collapse** - **59 advancing / 820 declining**, ratio **0.072**, net **-761** at **29.92%%** above the 20-DMA - while the live 2026-12-11 tape is **+0.8% to +1.3%** across the indexes. The settled layer is one session stale; it does not describe the session now in progress, and the divergence number above is a **2026-12-10** posture comparison, not a live one.
- **The ADL slope has turned negative while the 10-session net still looks calm.** The cumulative ADL is **+140** net advances from **2026-09-16** (a level), but the **rate** over the last 10 sessions is now **-33.81 net advances per session** - down from **+44.87** on the 2026-12-10 session's own series row - and the 10-session net has flipped to **-135**. The breadth deterioration is recent and steep; the level has not caught up.
- **The universe drifted, and the rebuild re-anchors the history with it.** The universe is **879 names** today against the **893** published in the 2026-12-10 fire: the market-cap floor is applied to the latest `valuation` rows, so the count moves as those rows refresh - and a rebuild moves earlier published numbers with it. The **2026-12-09** session still reads **56.77%%** above its 20-DMA in both rebuilds, so the 14 names that left the universe were all below their own 20-DMA. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.
- **Two semiconductor names carry the whole bounce.** AVGO **+9.21%** and MU **+7.04%** are the two strongest lines in the mega-cap table and the main reason SMH is **+3.64%** and XLK **+1.63%**. INTC **+3.08%** is third. The sector line is a three-name story, and the equal-weight indexes do not confirm it.
- **Zero unchanged names on the settled session.** The advance/decline split is **59 / 820 / 0** - every one of the 879 large caps moved, which is why the ratio reads **0.072**. A ratio that extreme is a print to be treated as one session, not as a regime.

## Method, source health & caveats

**Sources tried, in the contract order.**

| Source | Status | Note |
|---|---|---|
| `market-recap` bridge - `get_quotes` (34 symbols, 2 batched calls) | ok | quotes stamped 14:01:14-14:01:31 ET, `market_state: open`; the bridge's own CNBC cross-check reports `agrees` on 33 of 34 (ES=F: `unavailable`), 0 disagreements |
| `market-recap` bridge - `market_snapshot` | ok | as_of 19:01:38Z; overnight indices, ^TNX, DXY, WTI, gold, BTC |
| shibui via the same bridge - `stock_data_query` | ok | settled breadth series, A/D series, index-ETF positioning, ATR extensions |
| Yahoo chart API - ^VIX / ^VIX3M 5-minute bars | ok | the volatility pair, pinned to the fire day and the fire clock, both symbols from one shared bar |
| Cboe delayed-quote CDN - `_VIX.json` / `_VIX3M.json` | **failed: HTTP 403** (Cloudflare) | source-level block from this egress; the pair came from Yahoo instead - **degraded source 1 of 1** |
| `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` - no finance MCP is registered in this runtime; the bridge carries the market data |
| `window_check.sh` | ok | window open, `stall_min: 0` - the fire ran on time, nothing was blocked |

**The settled/live split is the spine of this artifact.** Every breadth, advance/decline, percentile and index-positioning number describes the **settled 2026-12-10** session (shibui is T+1, so the newest ingested session is the last completed session before the cron day - Thursday's close). Every price in the live tape and the volatility pair belongs to the **live 2026-12-11** session at the 14:01 ET snapshot. The two layers are never blended.

**The universe is not frozen, and a rebuild moves the history with it.** The universe is **879 names** (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves as the vendor `valuation` rows refresh. Rebuilding the same sessions today moves earlier published numbers - the **2026-12-09** session reads **879 names / 56.77% / -3.23 pp** today, where the 2026-12-10 fire published **893 names / 56.77% / -3.23 pp** for that same session. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.

**The end-of-day counterpart for the same settled session corroborates the direction.** Cron #09's `daily-screens/2026-12-10/breadth.md` reads the same 2026-12-10 session off the TradingView scanner with a **1,076-name** universe: **30.58%** above its 20-DMA, divergence **BROAD +30.58 pp**, and a session tally of **99 advances against 973 declines**. This artifact reads the same session off shibui with an **879-name** universe: **29.92%**, **BROAD +29.92 pp**, and **59 / 820**. The levels agree to about a point and a half and the bands agree exactly, from two different populations and two different market-cap sources - but they are two readings, and the counts differ because the populations differ. Today's 18:30 ET counterpart for the cron day itself is `daily-screens/2026-12-11/breadth.md`.

**Windows.** The breadth percentile is ranked against the trailing series of **261 sessions** (2025-11-26 -> 2026-12-10, 380-day lookback); the ADL is cumulative from **2026-09-16** (a level, +140 net advances) and the slope is the rate over the last 10 sessions. The CSV carries the trailing 30 sessions with exactly one `is_data_date=yes` row.

**The ATR-extension column is really a distance-from-the-50-DMA.** The engine computes the 252-day ATR average inside a CTE that is already filtered to one date, so it degenerates to the 14-day ATR and the published extension is the **distance from the 50-DMA** (the ATR multiple column is against the 14-day ATR). The `late_cycle` flag was therefore computed rather than defaulted, and the `atr_extensions` map is non-empty (5 of 5 index ETFs) - and every one of them is **below** its own 50-DMA (SPY -6.21%, QQQ -8.42%, QQQE -5.00%, IWM -4.05%, RSP -1.83%).

**No live advance/decline tally exists on any reachable feed.** The advance/decline figures in this artifact are the **settled 2026-12-10** tally computed from shibui's own closes over the same indicator-joined large-cap population as the breadth percentage (advancing + declining + unchanged = 879 = the published universe of 879). There is no live A/D feed, so the live tape section carries no participation count and does not imply one.
