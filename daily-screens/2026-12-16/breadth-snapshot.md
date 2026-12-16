---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-16 14:00:01 ET"
data_date: "2026-12-15"
live_date: "2026-12-16"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 870 names"
vix_quote_time: "2026-12-16 13:51:31 ET (close of the 13:46:31-stamped 5-minute bar, the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 23.72 / VIX3M 24.53 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-16/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-15 · universe 870 names · breadth 22.76% (pctile 5.7 · BELOW_NORMAL) · divergence +22.76 pp (BROAD) · AD 171/698/1_

# Breadth & Regime Snapshot — Wednesday, 16 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth snapshot · Cboe volatility CDN blocked, pair from Yahoo**

**Intraday breadth read, fired 2026-12-16 14:00:01 ET.** The breadth numbers describe the **2026-12-15 settled close** (shibui is T+1) - a second straight down session that took participation to a bottom-decile reading - while the tape and the volatility pair describe the **2026-12-16 session**, which is rallying hard, led by semiconductors. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge `market-recap` for the live quotes (cross-checked against CNBC by the bridge itself), and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN answers HTTP 403 from this egress).

## TL;DR

- **Breadth broke lower again: 22.76% of the 870 large caps sit above their own 20-DMA on the settled 2026-12-15 session - the 5.7th percentile, BELOW_NORMAL - with the 50-DMA split at 31.15% (percentile 8.4, BELOW_NORMAL).** The settled advance/decline tally was **171 advancing / 698 declining / 1 unchanged**, ratio **0.245**, net **-527**, and the ADL slope deepened to **-195.03 net advances per session** over the last 10 sessions. Breadth has fallen from **27.92%** on 12-14 to **22.76%** on 12-15, and **0 of 5** index ETFs are above their own 20-DMA.
- **The divergence reads BROAD at +22.76 pp (71.8th percentile) - but that is the denominator talking, not healthy participation.** All five index ETFs sit below their own 20-DMA, so the large-cap universe scores `broad` only because the cap-weighted index is the weakest thing on the board; the number is arithmetically identical to the breadth level. The spread has narrowed from +31.26 pp on 12-11 to +28.05 on 12-14 to **+22.76** now, after touching MATCHED -3.68 pp on 12-09 - and with breadth in the bottom decile, `BROAD` here means `less bad than the index`, not `broad`.
- **The caveat that changes how to read it: the live tape is a sharp melt-up that is cap-weight led, and none of it is in the breadth numbers yet.** At 14:01 ET the S&P 500 is **+1.20%** and the Nasdaq 100 **+2.03%**, with semiconductors **+5.11%** and tech **+2.84%**, but the equal-weight side lags (RSP **+0.91%** vs SPY **+1.20%**, QQQE **+1.75%** vs QQQ **+2.03%**) and the defensives are flat (staples +0.01%, consumer discretionary +0.06%). Volatility is easing, not inverting: VIX **23.72** vs VIX3M **24.53** (ratio 0.9670), so the regime `uncertainty` flag reads **false**. The pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress) and its print closed 13:51:31 ET, ~8.5 min before the fire clock on a session where VIX is down 6.5%.

## Breadth — 2026-12-15 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 870 |
| Above 20-DMA | 198 (22.76%) |
| Below 20-DMA | 672 (77.24%) |
| Above 50-DMA | 271 (31.15%) |
| Index ETFs above their own 20-DMA | 0 of 5 (0.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 171 advancing / 698 declining / 1 unchanged (A/D ratio 0.245) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **870 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-02 | 572 | 294 | 4 | +278 | 976 | 185.32 |
| 2026-12-03 | 454 | 409 | 7 | +45 | 1021 | 238.33 |
| 2026-12-04 | 465 | 400 | 5 | +65 | 1086 | 236.1 |
| 2026-12-07 | 255 | 610 | 5 | -355 | 731 | 158.99 |
| 2026-12-08 | 431 | 434 | 5 | -3 | 728 | 99.07 |
| 2026-12-09 | 466 | 400 | 4 | +66 | 794 | 44.58 |
| 2026-12-10 | 58 | 812 | 0 | -754 | 40 | -33.26 |
| 2026-12-11 | 444 | 421 | 5 | +23 | 63 | -70.96 |
| 2026-12-14 | 265 | 602 | 3 | -337 | -274 | -126.81 |
| 2026-12-15 | 171 | 698 | 1 | -527 | -801 | -195.03 |

**A/D ratio 0.245 today** (171 advancing / 698 declining). Over the last 10 sessions the net advances total **-1499** and the ADL slope is **-195.03 net advances per session** (10-session A/D ratio 0.705). The ADL is cumulative from 2026-09-21, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-12-01 → 2026-12-15). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 22.76% | — | — |
| `breadth_pctile_1y` | 5.7 | — | BELOW_NORMAL |
| `breadth_pct_50dma` | 31.15% | — | — |
| `breadth_pctile_1y_50dma` | 8.4 | — | BELOW_NORMAL |
| `index_etfs_above_20dma` | 0 of 5 | 15.6 | BELOW_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +22.76 pp | BROAD | 71.8 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-09 | -3.68 |
| 2026-12-10 | +29.66 |
| 2026-12-11 | +31.26 |
| 2026-12-14 | +28.05 |
| 2026-12-15 | +22.76 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 256.57 | 268.67 | 274.02 | -6.37% | -3.79 |
| QQQ | 626.53 | 647.20 | 683.75 | -8.37% | -4.82 |
| QQQE | 108.60 | 111.60 | 115.33 | -5.84% | -4.22 |
| RSP | 207.44 | 215.12 | 216.20 | -4.05% | -3.86 |
| SPY | 688.57 | 719.88 | 745.75 | -7.67% | -6.81 |

## Live tape — 2026-12-16

**Live tape — quotes pulled at 2026-12-16 14:01:23 ET (bridge `market-recap`, market_state=open, cross-checked against CNBC by the bridge itself).**

| Index / equal-weight | Last | Change |
|---|---|---|
| SPY (S&P 500) | 696.80 | **+1.20%** |
| QQQ (Nasdaq 100) | 639.23 | **+2.03%** |
| RSP (S&P 500 equal weight) | 209.33 | +0.91% |
| QQQE (Nasdaq 100 equal weight) | 110.50 | +1.75% |
| IWM (Russell 2000) | 258.83 | +0.88% |
| DIA (Dow) | 480.48 | +0.61% |

Cap weight is leading: SPY +1.20% vs RSP +0.91% (**-0.29 pp** for the equal-weight side), QQQ +2.03% vs QQQE +1.75% (**-0.28 pp**).

| Sector ETF | Change | | Sector ETF | Change |
|---|---|---|---|---|
| SMH (semis) | **+5.11%** | | XLI (industrials) | +0.76% |
| XLK (tech) | **+2.84%** | | XLF (financials) | +0.75% |
| XLV (health care) | +0.74% | | XLE (energy) | +0.68% |
| XLU (utilities) | +0.47% | | XLC (communication) | +0.46% |
| XLB (materials) | +0.45% | | XLRE (real estate) | +0.44% |
| XLY (consumer disc.) | +0.06% | | XLP (staples) | +0.01% |

**Cross-asset backdrop (same pull):** S&P 500 +1.21%, ES=F +1.34%, US 10-year 4.891% (+5.2 bp), DXY 106.60 (+0.83%), WTI $78.54 (+3.23%), gold $3,657.70 (-2.15%), BTC $43,316 (-2.09%). Overnight was the opposite: FTSE 100 -2.43%, DAX -2.11%, Hang Seng -1.68%, Nikkei -0.28%.

## Volatility — single pair, live

**One pair, used everywhere in this document: VIX 23.72 / VIX3M 24.53.**

| Field | Value |
|---|---|
| Pair | **VIX 23.72 / VIX3M 24.53** (ratio 0.9670) |
| Quote time | 2026-12-16 13:51:31 ET (close of the 13:46:31-stamped 5-minute bar - the last COMPLETED bar at the 14:00:01 ET fire clock) |
| Prior close | VIX 25.38 / VIX3M 25.83 |
| On the session | VIX **-6.54%**, VIX3M **-5.03%** |
| Source | Yahoo chart API (^VIX / ^VIX3M), both symbols read from the SAME bar, pinned to the fire day and the fire clock |
| Why not Cboe | the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) from this egress - see `degraded_sources: 1` |

The term structure is in its **normal** configuration: VIX sits **below** VIX3M (ratio 0.9670, so the regime `uncertainty` flag reads **false**), and the whole curve has come down with the rally. This is the same pair as the one in the front matter and the one in `_regime-intraday.json` - no second volatility reading appears anywhere in this document.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 50 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **VIX / VIX3M - the print may already be stale.** The bar closed at **13:51:31 ET**, about **8.5 minutes before the 14:00:01 ET fire clock**, and VIX is down **-6.54%** on a fast-moving session; the 14:00 print can differ. The pair is internally consistent (both symbols from one shared bar, ratio 0.9670, curve in a normal configuration), so it is not a crossed or inverted quote - it is a late print.
- **`breadth_divergence` +22.76 pp is arithmetically identical to the breadth level (22.76%).** With **0 of 5** index ETFs above their own 20-DMA, the index leg of the spread is exactly 0%, so the divergence adds no independent information today - it is the breadth level minus zero. Read it as "less bad than the index", not as a separate signal.
- **Universe count moved 874 -> 870 names** versus the 2026-12-14 session. The market-cap floor is applied to the latest `valuation` row, so the population drifts as those rows refresh; this is a population change, not a market event, and the two days' breadth percentages are not measured on an identical denominator.
- **The settled layer describes a session that is not today's tape.** Breadth 22.76% and the 171/698 tally are the 2026-12-15 close; the +1.20% SPY / +2.03% QQQ rally in the live tape is 2026-12-16 and is not yet in any breadth number in this document.

## Method, source health & caveats

- **Settled layer (breadth, A/D, divergence, percentiles) - shibui over the MCP-over-HTTP bridge** (`mcp_bridge.py shibui stock_data_query`): 4 paged queries, every one asserting `rows_kept == rows_passing`. `ok`. Data session **2026-12-15** (shibui is T+1 - the newest session it had settled when this fire ran).
- **Live layer (index, equal-weight, sector quotes) - bridge `market-recap get_quotes` / `market_snapshot`, retrieved 2026-12-16 19:01:25 UTC (14:01:25 ET), market_state=open**; the bridge cross-checked every quote against CNBC and reported `agrees` for all 18 symbols. `ok`.
- **Volatility pair - Yahoo chart API (`^VIX` / `^VIX3M`), both symbols from the SAME completed 5-minute bar, pinned to the fire day and the 14:00:01 ET fire clock**. `ok with caveat` (the bar closed 13:51:31 ET).
- **Cboe delayed-quote CDN (`cdn.cboe.com/.../_VIX.json`) - HTTP 403, Cloudflare interstitial, every User-Agent**. `failed:403`. This is the one degraded source in the run (`degraded_sources: 1`); the pair came from the Yahoo fallback, and the published `source` names the feed that actually served the numbers.
- **MCP availability probe**: `catalog_ok total=176 finance_tools=0` - no finance MCP is registered on this runtime, and the bridge reaches the finance servers over plain HTTPS JSON-RPC. Not an error.
- **Universe**: NYSE/NASDAQ/AMEX, market cap > $10B from the latest `valuation` row - **870 names** today, 874 on the 2026-12-14 session. The universe is deliberately not frozen and its count moves as valuation rows refresh.
- **Settled vs live**: `data_date` 2026-12-15 (breadth) and `live_date` 2026-12-16 (tape, volatility) are two different sessions and are never blended into one number.
- **Percentile windows**: expanding, against the trailing 1-year distribution of the same series (262 sessions, 2025-12-01 -> 2026-12-15); the 50-DMA split and the index-ETF count carry their own percentiles.
- **`atr_extensions` is populated** for all five index ETFs (SPY -7.67%, QQQ -8.37%, QQQE -5.84%, RSP -4.05%, IWM -6.37% from their own 50-DMAs), so `late_cycle` was computed over a real set rather than an empty map - all five are BELOW their 50-DMA, hence `late_cycle: false`.
- **Regime**: `size_cut_pct: 50` fires because the index is below its 20-DMA (0 of 5 ETFs above) **and** breadth is under 40%; `uncertainty: false` because VIX/VIX3M = 0.9670 is not above 1.0; `late_cycle: false`.
- **Cross-reference**: the end-of-day counterpart of this intraday read is `daily-screens/2026-12-16/breadth.md` (cron #09, 18:30 ET) - the two are SUPPOSED to differ (different quote times, and historically a different breadth universe).
