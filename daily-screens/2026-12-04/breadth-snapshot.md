---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-04 14:00:01 ET"
data_date: "2026-12-03"
live_date: "2026-12-04"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 896 names"
vix_quote_time: "2026-12-04 13:51:31 ET (close of the 13:46:31-stamped 5-minute bar, the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 20.93 / VIX3M 21.94 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-04/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-03 · universe 896 names · breadth 63.73% (pctile 73.7 · NORMAL) · divergence -36.27 pp (NARROW) · AD 471/417/7_

# Breadth & Regime Snapshot — Friday, 04 December 2026 (intraday, cron #10)

**Intraday breadth read - 2026-12-04, snapshot at 14:00:01 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-03** session (shibui is T+1, so the newest ingested session is one session behind the cron day). The tape and the volatility pair are the **live 2026-12-04** session - quotes stamped 14:00:07-14:01:22 ET with the market open, and a 5-minute volatility bar closing at 13:51:31 ET. The two layers are never blended. Source of record for the tape: the `market-recap` MCP-over-HTTP bridge; for the volatility pair: Yahoo chart API (the Cboe delayed-quote CDN answered HTTP 403 from this egress); for the settled breadth series: shibui over the same bridge.

## TL;DR

- **Breadth held near its highs but the advance/decline tally cooled sharply.** **63.73%** of the **896** large caps sit above their own 20-DMA on the settled 2026-12-03 session - the **73.7th percentile** (NORMAL), versus 64.02% on 2026-12-02 - and the settled advance/decline tally was **471 advancing / 417 declining / 7 unchanged**, ratio **1.129**, net **+54** (down from 587/304 and a 1.93 ratio the day before). The 10-session net is still **+991** and the ADL slope is still **+247.92 net advances per session**, so the broadening is intact at the window level even though the last session stopped advancing.
- **The divergence is the number that changes position sizing: -36.27 pp, NARROW** (19.5th percentile). It is a third session in the NARROW band (-35.98 pp on 2026-12-02, -43.35 pp on 2026-12-01); it flipped sign on 2026-12-01 from +13.41 pp on 2026-11-30 and has stayed negative since. **NARROW means the index is healthier than the average large cap** - the index leg is **5 of 5** above its own 20-DMA while the broad universe sits at 63.73%, i.e. the average stock is not participating and the index is carried by its biggest names.
- **Read this against a live tape that is attacking exactly that leg.** At 14:00 ET 2026-12-04 the S&P 500 is **-1.50%**, the Nasdaq Composite **-2.42%** and the semiconductor complex is hit hardest (SMH **-5.35%**, NVDA **-7.72%**, AVGO **-7.78%**) while the equal-weight RSP is only **-0.07%** (+1.40 pp against SPY) and the defensives hold (XLV +1.29%, XLP +0.77%). VIX **20.93** is **+13.44%** on the session. The settled breadth numbers describe **yesterday's close**, not this session: this is a leadership shock in the cap-weighted mega caps, not a broad liquidation, and the NARROW divergence says the average large cap was already the weak leg before the tape opened.

## Breadth — 2026-12-03 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 896 |
| Above 20-DMA | 571 (63.73%) |
| Below 20-DMA | 325 (36.27%) |
| Above 50-DMA | 550 (61.38%) |
| Index ETFs above their own 20-DMA | 5 of 5 (100.0%) |
| Index ETFs above their own 50-DMA | 2 of 5 (40.0%) |
| Advance/decline — settled session | 471 advancing / 417 declining / 7 unchanged (A/D ratio 1.129) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **896 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-19 | 79 | 812 | 2 | -733 | -1212 | -161.25 |
| 2026-11-20 | 175 | 716 | 3 | -541 | -1753 | -268.55 |
| 2026-11-23 | 759 | 132 | 4 | +627 | -1126 | -279.19 |
| 2026-11-24 | 577 | 314 | 4 | +263 | -863 | -258.84 |
| 2026-11-25 | 685 | 204 | 6 | +481 | -382 | -175.96 |
| 2026-11-27 | 739 | 153 | 3 | +586 | 204 | -76.25 |
| 2026-11-30 | 383 | 509 | 3 | -126 | 78 | 31.36 |
| 2026-12-01 | 495 | 398 | 2 | +97 | 175 | 122.62 |
| 2026-12-02 | 587 | 304 | 4 | +283 | 458 | 192.53 |
| 2026-12-03 | 471 | 417 | 7 | +54 | 512 | 247.92 |

**A/D ratio 1.129 today** (471 advancing / 417 declining). Over the last 10 sessions the net advances total **+991** and the ADL slope is **+247.92 net advances per session** (10-session A/D ratio 1.25). The ADL is cumulative from 2026-09-09, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-11-18 → 2026-12-03). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 63.73% | — | — |
| `breadth_pctile_1y` | 73.7 | — | NORMAL |
| `breadth_pct_50dma` | 61.38% | — | — |
| `breadth_pctile_1y_50dma` | 69.8 | — | NORMAL |
| `index_etfs_above_20dma` | 5 of 5 | 100.0 | ABOVE_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -36.27 pp | NARROW | 19.5 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-11-27 | +34.41 |
| 2026-11-30 | +13.41 |
| 2026-12-01 | -43.35 |
| 2026-12-02 | -35.98 |
| 2026-12-03 | -36.27 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 276.71 | 272.90 | 276.21 | +0.18% | 0.11 |
| QQQ | 672.16 | 659.40 | 700.03 | -3.98% | -2.4 |
| QQQE | 115.41 | 112.87 | 116.81 | -1.20% | -0.9 |
| RSP | 219.94 | 217.26 | 215.46 | +2.08% | 2.0 |
| SPY | 739.18 | 734.33 | 754.68 | -2.05% | -1.88 |

## Live tape — 2026-12-04

Live quotes stamped **14:00:07-14:01:22 ET** with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself; every symbol agrees except ES=F, which has no CNBC counterpart. These are intraday prints of a session still in progress, and the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 7,295.26 | -1.50% | 1,676,551,000 | index level |
| ^IXIC | Nasdaq Composite | 24,173.21 | -2.42% | 5,026,494,000 | index level |
| ^DJI | Dow Jones Industrial Average | 50,853.15 | -0.59% | 389,598,039 | index level |
| ^RUT | Russell 2000 index | 2,777.64 | -0.04% | - | **quote stamped 13:46:20 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 728.34 | -1.47% | 27,586,320 | cap-weighted |
| RSP | S&P 500 | 219.79 | -0.07% | 6,645,876 | equal-weight |
| QQQ | Nasdaq-100 | 655.52 | -2.48% | 31,222,502 | cap-weighted |
| QQQE | Nasdaq-100 | 113.90 | -1.31% | 154,881 | equal-weight |
| IWM | Russell 2000 | 276.16 | -0.20% | 13,167,304 | cap-weighted |
| DIA | Dow Jones | 508.59 | -0.61% | 1,110,897 | cap-weighted |
| ES=F | S&P 500 future | 7,310.50 | -1.42% | 1,270,107 | **no CNBC cross-check** |
| | | | | | |
| SMH | VanEck Semiconductor | 444.06 | -5.35% | 6,223,268 | semis |
| XLK | Technology | 161.13 | -3.57% | 7,863,179 | sector |
| XLC | Communication services | 108.01 | -0.57% | 3,103,651 | sector |
| XLE | Energy | 62.66 | -0.27% | 15,209,878 | sector |
| XLI | Industrials | 170.96 | -0.78% | 5,997,199 | sector |
| XLY | Consumer discretionary | 120.02 | -0.63% | 3,631,462 | sector |
| XLRE | Real estate | 44.18 | +0.66% | 3,227,432 | sector |
| XLF | Financials | 56.41 | -0.34% | 19,170,294 | sector |
| XLB | Materials | 52.52 | +0.60% | 7,558,922 | sector |
| XLU | Utilities | 44.43 | -0.49% | 11,630,972 | sector |
| XLV | Health care | 184.87 | +1.29% | 7,339,854 | sector |
| XLP | Consumer staples | 92.41 | +0.77% | 9,864,577 | sector |
| XBI | SPDR S&P Biotech | 164.93 | +0.19% | 4,060,995 | sector |
| | | | | | |
| NVDA | Nvidia | 138.94 | -7.72% | 236,396,785 | mega cap |
| AVGO | Broadcom | 317.31 | -7.78% | 14,355,563 | mega cap |
| MU | Micron | 729.64 | -4.13% | 24,232,175 | mega cap |
| INTC | Intel | 59.67 | -5.38% | 68,696,870 | mega cap |
| MSFT | Microsoft | 448.21 | -4.05% | 15,234,781 | mega cap |
| TSLA | Tesla | 412.33 | -2.93% | 18,855,965 | mega cap |
| GOOGL | Alphabet | 285.47 | -2.14% | 15,775,183 | mega cap |
| AMZN | Amazon | 253.89 | -1.89% | 20,832,069 | mega cap |
| AAPL | Apple | 345.98 | -0.25% | 16,350,758 | mega cap |
| META | Meta Platforms | 627.25 | -0.04% | 8,747,999 | mega cap |

**The live spread is the opposite of the settled divergence.** RSP (-0.07%) is **+1.40 pp** against SPY (-1.47%), and QQQE (-1.31%) is **+1.17 pp** against QQQ (-2.48%). The damage today is concentrated in the cap-weighted mega caps and the semiconductor complex (SMH -5.35%, NVDA -7.72%, AVGO -7.78%), while the equal-weight indices and the defensive sectors hold (XLV +1.29%, XLP +0.77%, XLRE +0.66%). That is a **leadership shock, not a broad liquidation** - and it is the live tape, not the settled breadth layer.

**Overnight reference (the `market_snapshot` group, same source).**

| Instrument | Last | Chg % |
|---|---|---|
| ^N225 | 59,944.73 | -2.70% |
| ^HSI | 22,272.52 | -1.72% |
| 000001.SS | 3,618.69 | -1.34% |
| ^FTSE | 10,976.26 | +0.46% |
| ^GDAXI | 25,917.05 | +0.40% |
| ^TNX | 5.02 | -1.18% |
| DX-Y.NYB | 104.89 | -0.14% |
| CL=F | 83.25 | -1.32% |
| GC=F | 3,789.30 | +0.49% |
| BTC-USD | 48,878.62 | -7.36% |

## Volatility — single pair, live

**One pair, one moment: VIX 20.93 / VIX3M 21.94**, quote time **2026-12-04 13:51:31 ET** - the close of the 13:46:31-stamped 5-minute bar, the last **completed** bar at the 14:00:01 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 20.93 | 21.94 |
| Prior session close | 18.45 | 20.34 |
| Change | +13.44% | +7.87% |

**VIX / VIX3M = 0.9540** - below 1.0, so the regime's `uncertainty` flag reads **false**. That is a *level* read, not a stability read: the front term is only **1.01 points** below the 3-month, the pair has flattened toward the inversion threshold from 18.45/20.34 (ratio 0.9071) yesterday, and the front leg is already **+13.44%** on the session while the 3-month leg is +7.87%.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN - that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a **source-level block** and the run's one degraded source. The print is a **live** regular-hours quote, and the two-pull stability check (`vix_stable`) reads **true**. The same pair, at the same quote time, is used everywhere in this document - no second volatility reading appears anywhere else in the artifact.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The Russell 2000 index quote is stale and is flagged, not smoothed.** `^RUT` came back stamped **13:46:20 ET** while every other quote in the table is stamped 14:00:07-14:01:22 ET, so its **-0.04%** is a quarter-hour-old print and does not agree with the current IWM ETF (**-0.20%**). The ETF is the live line; the index print is stale.
- **ES=F has no independent cross-check.** The bridge reports its CNBC comparison as `unavailable` (a future has no CNBC quote counterpart), so the futures leg of the tape (-1.42%) is a **single-source** number while every other symbol in the table is corroborated.
- **QQQE is too thin to carry a fifth of the index leg.** Its session volume at the quote time is **154,881** shares against SPY's **27,586,320** - and QQQE is one of the five identifiers that set the index side of `breadth_divergence`. Its individual print is real; its weight in the divergence is not proportionate to its liquidity.
- **The index leg mixes two equal-weight indices with three cap-weighted ones.** SPY, QQQ and IWM are cap-weighted; **RSP** and **QQQE** are equal-weight. The divergence subtracts the average of all five, so a genuinely broad market (RSP and QQQE above their own 20-DMAs) pushes the spread **more negative** even when the cap-weighted index is healthy. Part of today's **-36.27 pp** is that mix effect, not a concentration warning.
- **The settled A/D tally cooled hard while the breadth level barely moved.** Advancing fell from **587** (2026-12-02) to **471** on 2026-12-03, declining rose from 304 to **417**, so the ratio dropped from 1.93 to **1.129** while breadth moved only from 64.02% to 63.73%. The 10-session net is still **+991** and the ADL slope is still **+247.92 net advances per session**, so this is one softer session inside a still-broadening 10-day window - but the level's resilience is carried by names that are no longer advancing.

## Method, source health & caveats

**Sources tried, in the contract order.**

| Source | Status | Note |
|---|---|---|
| `market-recap` bridge - `get_quotes` (34 symbols, 2 batched calls) | ok | quotes stamped 14:00:07-14:01:22 ET, `market_state: open`; the bridge own CNBC cross-check reports `agrees` on 33 of 34 (ES=F: `unavailable`) |
| `market-recap` bridge - `market_snapshot` | ok | as_of 19:01:24Z; overnight indices, ^TNX, DXY, WTI, gold, BTC |
| shibui via the same bridge - `stock_data_query` | ok | settled breadth series, A/D series, index-ETF positioning, ATR extensions |
| Yahoo chart API - ^VIX / ^VIX3M 5-minute bars | ok | the volatility pair, pinned to the fire day and the fire clock, both symbols from one shared bar |
| Cboe delayed-quote CDN - `_VIX.json` / `_VIX3M.json` | **failed: HTTP 403** (Cloudflare) | source-level block from this egress; the pair came from Yahoo instead - **degraded source 1 of 1** |
| `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` - no finance MCP is registered in this runtime; the bridge carries the market data |
| `window_check.sh` | ok | window open, `stall_min: 0` - the fire ran on time, nothing was blocked |

**The settled/live split is the spine of this artifact.** Every breadth, advance/decline, percentile and index-positioning number describes the **settled 2026-12-03** session (shibui is T+1, so the newest ingested session is one session behind the cron day). Every price in the live tape and the volatility pair belongs to the **live 2026-12-04** session at the 14:00-14:01 ET snapshot. The two layers are never blended.

**The universe is not frozen, and a rebuild moves the history with it.** The universe is **896 names** (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves as the vendor `valuation` rows refresh. Rebuilding the same sessions tonight moves earlier published numbers: the **2026-12-02** session now reads **895 names / 64.02% / -35.98 pp**, where the 2026-12-03 fire published **896 names / 64.17% / -35.83 pp** for that same session. Today's rebuild is the one published, and the delta is disclosed rather than reconciled away.

**Windows.** The breadth percentile is ranked against the trailing series of **262 sessions** (2025-11-18 -> 2026-12-03, 380-day lookback); the ADL is cumulative from **2026-09-09** (a level, +512 net advances) and the slope is the rate over the last 10 sessions. The CSV carries the trailing 30 sessions with exactly one `is_data_date=yes` row.

**The ATR-extension column is really a distance-from-the-50-DMA.** The engine computes the 252-day ATR average inside a CTE that is already filtered to one date, so it degenerates to the 14-day ATR and the published extension is the **distance from the 50-DMA** (the ATR multiple column is against the 14-day ATR). The `late_cycle` flag is computed from the same five index identifiers and is **false** because none of the five is more than 6% above its own 50-DMA - SPY (-2.05%) and QQQ (-3.98%) are both *below* it.
