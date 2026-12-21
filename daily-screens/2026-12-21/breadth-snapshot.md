---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-21 14:00:58 ET"
data_date: "2026-12-18"
live_date: "2026-12-21"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 891 names"
vix_quote_time: "2026-12-21 13:50:00 ET (Yahoo chart API, 5m bar stamped 13:45 - the last COMPLETED bar at the 14:00:58 ET fire clock; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 17.06 / VIX3M 19.87 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-21/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-18 · universe 891 names · breadth 43.10% (pctile 22.8 · NORMAL) · divergence -36.90 pp (NARROW) · AD 692/196/3_

# Breadth & Regime Snapshot — Monday, 21 December 2026 (intraday, cron #10)

**DEGRADED 1 - intraday breadth & regime snapshot - Cboe volatility feed blocked, pair served by the Yahoo fallback**

Intraday breadth read, fired **2026-12-21 14:00:58 ET**. The breadth numbers describe the **settled 2026-12-18 close** (shibui is T+1); the tape and the volatility pair describe the **live 2026-12-21 session**. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge market-recap for the live quotes (cross-checked against CNBC by the bridge itself), Yahoo chart API for the volatility pair and the index levels. Not a replay - the fire was dispatched on schedule (stall_min: 0).

## TL;DR

- **Breadth improved again but the average large cap is still behind: 43.10% of the 891 large caps sit above their own 20-DMA on the settled 2026-12-18 session - the 22.8th percentile, NORMAL - with the 50-DMA split at 43.21% (percentile 22.1, NORMAL).** The settled advance/decline tally was **692 advancing / 196 declining / 3 unchanged**, ratio **3.531**, net **+496** - the second strong session in a row - but the ten-session net is still **-731** with an ADL slope of **-119.30 net advances per session**. **4 of 5** index ETFs are above their own 20-DMA and only **1 of 5** above their own 50-DMA.
- **The divergence widened NARROW to -36.90 pp (18.6th percentile) - the index is now materially healthier than the average large cap, the opposite of the last three sessions.** The large-cap universe rose from 36.09% to 43.10% above its own 20-DMA while the five index ETFs jumped from 3 of 5 to **4 of 5** above theirs, so the spread collapsed from **-23.91 pp** to **-36.90 pp** after three BROAD sessions (+28.17 / +22.90 / +27.16 pp). The cap-weighted index is recovering faster than the average stock is.
- **The caveat that changes how to read it: the live tape today is cap-weight led again, and none of it is in the settled numbers.** At 14:00 ET the S&P 500 is **+0.48%** but the equal-weight RSP is **+0.21%** against SPY **+0.41%**, and QQQE **-0.27%** is behind QQQ **-0.12%**; semiconductors are the weak leg (SMH **-1.73%**) while communication services (**+1.55%**) and energy (**+1.63%**) lead. Volatility is easing, not inverting: VIX **17.06** vs VIX3M **19.87** (ratio 0.858), so the regime uncertainty flag reads **false** - but the pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress) and its print closed 13:50:00 ET, ~11 min before the fire clock.

## Breadth — 2026-12-18 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 891 |
| Above 20-DMA | 384 (43.10%) |
| Below 20-DMA | 507 (56.90%) |
| Above 50-DMA | 385 (43.21%) |
| Index ETFs above their own 20-DMA | 4 of 5 (80.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 692 advancing / 196 declining / 3 unchanged (A/D ratio 3.531) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **891 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-07 | 259 | 627 | 5 | -368 | 1251 | 164.27 |
| 2026-12-08 | 444 | 442 | 5 | +2 | 1253 | 103.13 |
| 2026-12-09 | 480 | 407 | 4 | +73 | 1326 | 46.93 |
| 2026-12-10 | 60 | 831 | 0 | -771 | 555 | -33.24 |
| 2026-12-11 | 458 | 428 | 5 | +30 | 585 | -71.83 |
| 2026-12-14 | 270 | 618 | 3 | -348 | 237 | -129.09 |
| 2026-12-15 | 176 | 714 | 1 | -538 | -301 | -198.5 |
| 2026-12-16 | 510 | 378 | 3 | +132 | -169 | -223.58 |
| 2026-12-17 | 725 | 164 | 2 | +561 | 392 | -193.88 |
| 2026-12-18 | 692 | 196 | 3 | +496 | 888 | -119.3 |

**A/D ratio 3.531 today** (692 advancing / 196 declining). Over the last 10 sessions the net advances total **-731** and the ADL slope is **-119.30 net advances per session** (10-session A/D ratio 0.848). The ADL is cumulative from 2026-09-24, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (263 sessions, 2025-12-03 → 2026-12-18). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 43.10% | — | — |
| `breadth_pctile_1y` | 22.8 | — | NORMAL |
| `breadth_pct_50dma` | 43.21% | — | — |
| `breadth_pctile_1y_50dma` | 22.1 | — | NORMAL |
| `index_etfs_above_20dma` | 4 of 5 | 65.4 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -36.90 pp | NARROW | 18.6 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-14 | +28.17 |
| 2026-12-15 | +22.90 |
| 2026-12-16 | +27.16 |
| 2026-12-17 | -23.41 |
| 2026-12-18 | -36.90 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 266.81 | 268.01 | 273.09 | -2.30% | -1.36 |
| QQQ | 677.90 | 648.34 | 678.13 | -0.03% | -0.02 |
| QQQE | 115.85 | 111.93 | 114.82 | +0.90% | 0.64 |
| RSP | 215.04 | 214.81 | 216.24 | -0.55% | -0.52 |
| SPY | 727.39 | 718.09 | 742.00 | -1.97% | -1.72 |

## Live tape — 2026-12-21

Live quotes as of **2026-12-21 ~14:00 ET** (bridge market-recap get_quotes, cross-checked against CNBC by the bridge; index levels from Yahoo 5-minute bars, last completed bar at the fire clock).

| Index | Last | Chg |
|---|---|---|
| S&P 500 (^GSPC) | 7,337.68 | +0.48% |
| Nasdaq 100 (^NDX) | 27,812.79 | -0.06% |
| Russell 2000 (^RUT) | 2,696.33 | +0.34% |
| Dow (^DJI) | 49,743.54 | +0.30% |

| ETF (live) | Last | Chg |
|---|---|---|
| SPY | 730.36 | +0.41% |
| RSP (equal weight) | 214.67 | +0.21% |
| QQQ | 675.89 | -0.12% |
| QQQE (equal weight) | 115.54 | -0.27% |
| IWM | 267.30 | +0.18% |
| DIA | 496.69 | +0.27% |
| SMH (semis) | 461.23 | -1.73% |

Sector rotation (11 SPDR sectors, live): **XLE +1.63%**, **XLC +1.55%**, XLI +0.59%, XLU +0.53%, XLB +0.38%, XLF +0.34%, XLRE +0.28%, XLV +0.17%, XLY +0.16%, XLK -0.06%, XLP -0.96%.

The tape is **megacap-led, not broad** (the RSP-versus-SPY spread is a cap-weight participation proxy, not an advance/decline tally - the only A/D tally here is the settled 2026-12-18 one): the equal-weight RSP (+0.21%) is half the SPY gain and QQQE (-0.27%) is behind QQQ (-0.12%), while the 11 sectors split 9 up / 2 down. Press reads the same session the same way - Reuters (2026-12-21) has the S&P up ~0.47% on megacap and communication-services leadership (GOOGL +3.2%, META +2.5%, MSFT +2.7%) with the Philadelphia Semiconductor index down 2.4% and consumer staples the only S&P sector lower.

## Volatility — single pair, live

| Measure | Value |
|---|---|
| VIX | 17.06 |
| VIX3M | 19.87 |
| VIX / VIX3M | 0.858 |
| Prior settle | VIX 17.39 (-1.90%), VIX3M 20.20 (-1.63%) |
| Quote time | 2026-12-21 13:50:00 ET (13:45-stamped 5-minute bar, closed) |
| Source | Yahoo chart API (^VIX / ^VIX3M) - fallback, Cboe delayed-quote CDN HTTP 403 |
| Print mode | live print (the feed carries no later bar for that session at the fire clock) |

One pair, used everywhere in this document. The curve is **not inverted** (0.858), so the regime uncertainty flag is **false**; volatility is easing into the holiday week on both legs. Both symbols were read from the **same** 5-minute bar, so the pair is one moment. The print closed ~11 min before the 14:00:58 ET fire clock, and the Cboe cross-check was unavailable from this egress - the pair could not be confirmed against a second feed.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **RSP - the marginal name in the "4 of 5 index ETFs above their 20-DMA" count.** Its settled close 215.04 sits **0.11%** above its own 20-DMA (214.81); if RSP or QQQ gives that back the count falls to 3 of 5 and the divergence compresses from **-36.90 pp** to **-16.90 pp** - still NARROW, but the band would be decided by a hair.
- **SPY - 1.97% BELOW its own 50-DMA (727.39 vs 741.99) while 1.30% above its 20-DMA.** That is why the index-ETF split reads 4 of 5 above the 20-DMA but only 1 of 5 above the 50-DMA: the rebound has not reached the medium-term average for the cap-weighted index.
- **SMH -1.73% against XLK -0.06%** - the technology sector print masks a 1.7pp semiconductor drawdown; XLK is not a representative read of the tape tech internals.
- **IWM - 2.30% below its 50-DMA (266.81 vs 273.09), the widest of the five index ETFs**, and +0.18% live. Small caps are the laggard leg of this recovery - the live-side echo of the NARROW divergence.

## Method, source health & caveats

- **Settled layer (shibui over the MCP-over-HTTP bridge):** universe NYSE/NASDAQ/AMEX, market cap > $10B, from the latest valuation row on or before 2026-12-18 -> **891 names**. The universe is **not frozen** - it moved 884 (last fire) -> **891** as the valuation rows refreshed, and the whole series is rebuilt on the current universe.
- **Percentile window:** 263 sessions, 2025-12-03 -> 2026-12-18; percentiles are expanding against the history of the window itself.
- **Advance/decline:** a LAG() self-join over stock_quotes on the **same** indicator-joined large-cap population - 692 + 196 + 3 = 891 = the published universe, so the denominators match. The ADL is a level from **2026-09-24**; the 10-session slope is the rate.
- **Live layer:** bridge market-recap get_quotes for 18 ETF/index symbols (18/18 agree with the bridge CNBC cross-check) and Yahoo 5-minute bars for the four index levels.
- **Volatility:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress, so the pair came from the Yahoo chart API - both symbols from the **same** 5-minute bar, pinned to the fire day and the fire clock. **1 degraded source.**
- **Settled-vs-live split:** the breadth numbers are the 2026-12-18 settled close; the tape and the volatility pair are the live 2026-12-21 session. They are never blended.
- **atr_extensions** is populated for all five index ETFs (no empty map), and late_cycle is a computed value, not a default.
- **Not a replay:** the fire was dispatched on schedule (stall_min: 0). End-of-day counterpart: daily-screens/2026-12-21/breadth.md (cron #09, 18:30 ET).
