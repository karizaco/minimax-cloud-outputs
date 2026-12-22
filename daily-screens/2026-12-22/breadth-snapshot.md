---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-22 14:00:01 ET"
data_date: "2026-12-21"
live_date: "2026-12-22"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 891 names"
vix_quote_time: "2026-12-22 13:52:01 ET (Yahoo chart API, 5m bar stamped 13:47:01 - the last COMPLETED bar at the 14:00:01 ET fire clock; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 17.09 / VIX3M 19.99 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-22/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 2
---
_contract: breadth-artifact-v1 · data_date 2026-12-21 · universe 891 names · breadth 46.13% (pctile 27.2 · NORMAL) · divergence -13.87 pp (MATCHED) · AD 570/319/2_

# Breadth & Regime Snapshot — Tuesday, 22 December 2026 (intraday, cron #10)

**DEGRADED 2 - intraday breadth & regime snapshot - Cboe volatility feed blocked and the fallback pair could not be confirmed by two agreeing feeds**

Intraday breadth read, fired **2026-12-22 14:00:01 ET**. The breadth numbers describe the **settled 2026-12-21 close** (shibui is T+1); the tape and the volatility pair describe the **live 2026-12-22 session**. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge market-recap for the live quotes (cross-checked against CNBC by the bridge itself), Yahoo chart API for the volatility pair. Not a replay - the fire was dispatched on schedule (stall_min: 0).

## TL;DR

- **Breadth keeps repairing but stays below its own median: 46.13% of the 891 large caps sit above their own 20-DMA on the settled 2026-12-21 session - the 27.2nd percentile, NORMAL - with the 50-DMA split at 44.44% (percentile 23.4, NORMAL).** The settled advance/decline tally was **570 advancing / 319 declining / 2 unchanged**, ratio **1.787**, net **+251** - a third constructive session in a row - but the ten-session net is still **-110** with an ADL slope of **-46.52 net advances per session**. **3 of 5** index ETFs are above their own 20-DMA and only **2 of 5** above their own 50-DMA.
- **The divergence improved NARROW to MATCHED at -13.87 pp (47.5th percentile) - the spread is closing again.** The large-cap universe rose from 43.10% to 46.13% above its own 20-DMA while the five index ETFs held at 3 of 5 above theirs, so the spread narrowed from **-37.01 pp** to **-13.87 pp** after two BROAD sessions (+23.12 / +27.16 pp) and two NARROW ones (-23.41 / -37.01 pp). The band has flipped four times in five sessions, so the level is the story and the band is not yet a regime.
- **The caveat that changes how to read it: today's live tape is a chip-specific regulatory shock, not a breadth event, and none of it is in the settled numbers.** At 14:01 ET the S&P 500 is **-0.47%** and the Nasdaq 100 **-1.44%**, but the equal-weight RSP is **-0.22%** (ahead of SPY **-0.46%**) and **9 of 11** SPDR sectors are higher, with SMH **-4.88%** the outlier after Congress cleared the AI-chip export bill. Volatility is not inverting: VIX **17.09** vs VIX3M **19.99** (ratio 0.855), so the regime uncertainty flag reads **false** - but the pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress), it closed 13:52:01 ET ~8 min before the fire clock, and the second live feed disagreed with its own CNBC cross-check.

## Breadth — 2026-12-21 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 891 |
| Above 20-DMA | 411 (46.13%) |
| Below 20-DMA | 480 (53.87%) |
| Above 50-DMA | 396 (44.44%) |
| Index ETFs above their own 20-DMA | 3 of 5 (60.0%) |
| Index ETFs above their own 50-DMA | 2 of 5 (40.0%) |
| Advance/decline — settled session | 570 advancing / 319 declining / 2 unchanged (A/D ratio 1.787) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **891 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-08 | 444 | 442 | 5 | +2 | 1017 | 102.63 |
| 2026-12-09 | 480 | 407 | 4 | +73 | 1090 | 46.5 |
| 2026-12-10 | 60 | 831 | 0 | -771 | 319 | -33.45 |
| 2026-12-11 | 459 | 427 | 5 | +32 | 351 | -71.67 |
| 2026-12-14 | 270 | 618 | 3 | -348 | 3 | -128.8 |
| 2026-12-15 | 176 | 714 | 1 | -538 | -535 | -198.1 |
| 2026-12-16 | 510 | 378 | 3 | +132 | -403 | -223.1 |
| 2026-12-17 | 724 | 165 | 2 | +559 | 156 | -193.58 |
| 2026-12-18 | 693 | 195 | 3 | +498 | 654 | -119.1 |
| 2026-12-21 | 570 | 319 | 2 | +251 | 905 | -46.52 |

**A/D ratio 1.787 today** (570 advancing / 319 declining). Over the last 10 sessions the net advances total **-110** and the ADL slope is **-46.52 net advances per session** (10-session A/D ratio 0.976). The ADL is cumulative from 2026-09-25, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (261 sessions, 2025-12-08 → 2026-12-21). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 46.13% | — | — |
| `breadth_pctile_1y` | 27.2 | — | NORMAL |
| `breadth_pct_50dma` | 44.44% | — | — |
| `breadth_pctile_1y_50dma` | 23.4 | — | NORMAL |
| `index_etfs_above_20dma` | 3 of 5 | 57.9 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -13.87 pp | MATCHED | 47.5 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-15 | +23.12 |
| 2026-12-16 | +27.16 |
| 2026-12-17 | -23.41 |
| 2026-12-18 | -37.01 |
| 2026-12-21 | -13.87 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 267.59 | 268.56 | 272.86 | -1.93% | -1.14 |
| QQQ | 677.99 | 651.82 | 676.67 | +0.20% | 0.11 |
| QQQE | 115.76 | 112.44 | 114.70 | +0.93% | 0.66 |
| RSP | 214.79 | 215.18 | 216.27 | -0.68% | -0.65 |
| SPY | 731.48 | 720.17 | 741.06 | -1.29% | -1.13 |

## Live tape — 2026-12-22

Live quotes as of **2026-12-22 ~14:01 ET** (bridge market-recap get_quotes, cross-checked against CNBC by the bridge; 18/18 index-ETF symbols agree). The Russell 2000 index level carried a 13:46 ET stamp - see Flags.

| Index | Last | Chg |
|---|---|---|
| S&P 500 (^GSPC) | 7,314.27 | -0.47% |
| Nasdaq 100 (^NDX) | 27,496.09 | -1.44% |
| Russell 2000 (^RUT) | 2,679.72 | -0.28% |
| Dow (^DJI) | 49,758.67 | -0.08% |

| ETF (live) | Last | Chg |
|---|---|---|
| SPY | 728.10 | -0.46% |
| RSP (equal weight) | 214.31 | -0.22% |
| QQQ | 668.07 | -1.46% |
| QQQE (equal weight) | 114.03 | -1.49% |
| IWM | 265.80 | -0.67% |
| DIA | 496.91 | -0.09% |
| SMH (semis) | 443.18 | -4.88% |

Sector rotation (11 SPDR sectors, live): **XLE +1.48%**, **XLC +0.77%**, XLP +0.69%, XLRE +0.56%, XLV +0.47%, XLU +0.39%, XLY +0.37%, XLF +0.26%, XLB +0.25%, XLI -0.23%, XLK -2.40%.

**The tape is sector-concentrated, not cap-weight led.** The equal-weight RSP (-0.22%) is ahead of SPY (-0.46%) and 9 of the 11 SPDR sectors are higher; the drawdown is one industry, semiconductors, not a mega-cap unwind. The driver is the chip-export bill: press reported (CNBC, via the StockTitan live blog updated 13:14 ET) that Congress cleared a bill restricting AI-chip sales to China overnight, and the chip complex repriced hard - **NVDA -4.15%** (also on a credit-rating cut), **AMD -6.14%**, **CDNS -11.84%**, **SNPS -9.65%**, **MU -3.55%**, **TSM -3.46%**, **AVGO -3.05%**, **COHR -12.92%**, with **AXTI -14.10%** the worst large loser. The other end of the tape is rare earths on the same policy story: **MP +16.22%** and **USAR +8.85%**. Macro was mixed - WTI **+2.78%** to $83.94, 10-year **5.011%**, gold **-0.77%**, DXY **-0.03%**, S&P futures **-0.43%**. The RSP-versus-SPY spread is a cap-weight participation proxy, not an advance/decline tally - the only A/D tally in this document is the settled 2026-12-21 one.

## Volatility — single pair, live

| Measure | Value |
|---|---|
| VIX | 17.09 |
| VIX3M | 19.99 |
| VIX / VIX3M | 0.855 |
| Prior settle | VIX 17.01 (+0.47%), VIX3M 19.84 (+0.76%) |
| Quote time | 2026-12-22 13:52:01 ET (13:47:01-stamped 5-minute bar, closed) |
| Source | Yahoo chart API (^VIX / ^VIX3M) - fallback, Cboe delayed-quote CDN HTTP 403 |
| Print mode | live print (the feed carries no later bar for that session at the fire clock) |
| Stability | `vix_stable: true` (two fetches of the pair agreed) |

One pair, used everywhere in this document. The curve is **not inverted** (0.855), so the regime uncertainty flag is **false**. Both symbols were read from the **same** 5-minute bar, so the pair is one moment. The print closed ~8 min before the 14:00:01 ET fire clock, and the Cboe cross-check was unavailable from this egress - the pair could not be confirmed against the exchange's own feed (see Flags).

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **RSP - the marginal name in the "3 of 5 index ETFs above their own 20-DMA" count.** Its settled close 214.79 sits **0.18% BELOW** its own 20-DMA (215.18); if RSP takes that back the count goes to 4 of 5 and the divergence compresses from **-13.87 pp** to about **-3.87 pp** - still MATCHED, but the band would be decided by a hair.
- **SPY - 1.29% BELOW its own 50-DMA (731.48 vs 741.06) while only 2 of 5 index ETFs are above their own 50-DMA.** That is the leg that keeps the divergence inside MATCHED rather than BROAD: the broad universe is repairing faster than the cap-weighted index's medium-term posture.
- **SMH -4.88% against XLK -2.40%** - the technology sector print understates the semiconductor drawdown by **2.5 pp**. XLK is not a representative read of today's tape tech internals.
- **VIX - the volatility feed could not be confirmed by two agreeing feeds.** The published pair is the Yahoo 5-minute bar (17.09 / 19.99, closed 13:52:01 ET). The bridge's own ^VIX quote reported a **disagreement** with its CNBC cross-check (bridge 17.12 at a 13:46 ET stamp vs CNBC 17.27 - 1.1% apart), and the Cboe CDN answered **HTTP 403**, so no third print exists to arbitrate. The 0.855 ratio is insensitive to a 0.2-point VIX difference, but the pair is a fallback print, not a confirmed exchange print.
- **^RUT - the Russell 2000 index level carried a 13:46:35 ET stamp** against 14:01 ET for every other index quote, so the -0.28% index move is ~15 min older than the SPY/QQQ rows above it; the live IWM ETF quote (-0.67%, 14:00:45 ET) is the current one.
- **MP +16.22% is arithmetically real, not distorted** - the CNBC cross-check puts it at the same 41.64 against a 35.91 prior close, and the movers screen independently printed +16.01% eight seconds earlier.

## Method, source health & caveats

- **Settled layer (shibui over the MCP-over-HTTP bridge):** universe NYSE/NASDAQ/AMEX, market cap > $10B, from the latest valuation row on or before 2026-12-21 -> **891 names**. The universe is **not frozen** - it was **891** at the last fire and **891** today, so the count did not move, and the whole series is rebuilt on the current universe.
- **Percentile window:** 261 sessions, 2025-12-08 -> 2026-12-21; percentiles are expanding against the history of the window itself.
- **Advance/decline:** a LAG() self-join over stock_quotes on the **same** indicator-joined large-cap population - 570 + 319 + 2 = 891 = the published universe, so the denominators match. The ADL is a level from **2026-09-25**; the 10-session slope is the rate.
- **Live layer:** bridge market-recap get_quotes for 18 ETF symbols (18/18 agree with the bridge CNBC cross-check), 5 index symbols and 8 chip names; bridge market-recap top_movers for the gainer/loser screen; press read for the catalyst (CNBC via the StockTitan live blog, updated 13:14 ET).
- **Volatility:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress, so the pair came from the Yahoo chart API - both symbols from the **same** 5-minute bar, pinned to the fire day and the fire clock; `vix_stable: true` on two agreeing fetches. **Degraded source 1 of 2: the Cboe CDN block.**
- **Degraded source 2 of 2: the volatility cross-check disagreement** - the bridge reported its own ^VIX quote as `disagrees` against CNBC (17.12 vs 17.27). No third feed (Cboe) was reachable to arbitrate, so the pair is published as a single Yahoo print with its cross-check status disclosed rather than as a confirmed exchange print.
- **Settled-vs-live split:** the breadth numbers are the 2026-12-21 settled close; the tape and the volatility pair are the live 2026-12-22 session. They are never blended.
- **atr_extensions** is populated for all five index ETFs (no empty map), and late_cycle is a computed value, not a default.
- **Not a replay:** the fire was dispatched on schedule (stall_min: 0). End-of-day counterpart: daily-screens/2026-12-22/breadth.md (cron #09, 18:30 ET).
