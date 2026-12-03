---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-03 14:00:01 ET"
data_date: "2026-12-02"
live_date: "2026-12-03"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 896 names"
vix_quote_time: "2026-12-03 13:53:01 ET (close of the 13:48:01-stamped 5-minute bar, the last COMPLETED bar at the 14:00:01 ET fire clock; Yahoo chart API — the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 19.01 / VIX3M 20.69 — single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-03/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-02 · universe 896 names · breadth 64.17% (pctile 76.0 · NORMAL) · divergence -35.83 pp (NARROW) · AD 589/302/5_

# Breadth & Regime Snapshot — Thursday, 03 December 2026 (intraday, cron #10)

**Intraday breadth read — 2026-12-03, snapshot at 14:00:01 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-02** session (shibui is T+1, so the newest ingested session is one session behind the cron day). The tape and the volatility pair are the **live 2026-12-03 session** — quotes stamped 14:01:08–14:02:43 ET with the market open, and a 5-minute volatility bar closing at 13:53:01 ET. The two layers are never blended. Source of record for the tape: the `market-recap` MCP-over-HTTP bridge; for the volatility pair: Yahoo's chart API (the Cboe delayed-quote CDN answered HTTP 403 from this egress); for the settled breadth series: shibui over the same bridge.

## TL;DR

- **Breadth improved for a second session, and the broad market is now the stronger leg.** **64.17%** of the **896** large caps sit above their own 20-DMA on the settled 2026-12-02 session — the **76.0th percentile** (NORMAL), up from **56.81%** on 2026-12-01 (today's rebuild of that session) — and the settled advance/decline tally was **589 advancing / 302 declining / 5 unchanged**, ratio **1.95**, net **+287**. The 10-session net is **+836** and the ADL slope is **+193.20 net advances per session**, so participation is broadening on both the level and the rate.
- **The divergence is the number that changes position sizing: -35.83 pp, NARROW** (19.8th percentile). It narrowed from **-43.19 pp** on 2026-12-01 (today's rebuild of that session; the 2026-12-02 fire published **-43.21 pp**), but the band did not change: the index leg is **5 of 5** above its own 20-DMA while the broad universe sits at **64.17%**. **NARROW means the cap-weighted index is healthier than the average large cap** — the index is carried by its biggest names while the average stock lags — and the reading rests on one crossing event (SPY, QQQ and IWM crossed up on 2026-12-01), so it is two sessions old.
- **Read the two layers separately, and do not read today's tape as breadth.** The settled layer describes 2026-12-02; today's live tape is a **tech-led rotation, not a broadening session**: SMH **+2.12%**, XLK **+1.57%**, XLB **+0.97%**, XLI **+0.92%** against XLC **-1.77%**, XLF **-1.18%**, XLV **-1.15%**, XLE **-0.72%**, with SPY **-0.12%** and RSP **flat** — the equal-weight market is not joining the semiconductor bid. VIX **19.01** / VIX3M **20.69** = **0.9188** keeps `uncertainty` **off**, but the pair is **+3.37%** on the day, gold is **+2.66%**, the 10-year is **5.074%** and a December Fed hike is widely priced.

## Breadth — 2026-12-02 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 896 |
| Above 20-DMA | 575 (64.17%) |
| Below 20-DMA | 321 (35.83%) |
| Above 50-DMA | 548 (61.16%) |
| Index ETFs above their own 20-DMA | 5 of 5 (100.0%) |
| Index ETFs above their own 50-DMA | 2 of 5 (40.0%) |
| Advance/decline — settled session | 589 advancing / 302 declining / 5 unchanged (A/D ratio 1.95) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **896 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-18 | 391 | 500 | 3 | -109 | -965 | -75.33 |
| 2026-11-19 | 79 | 813 | 2 | -734 | -1699 | -162.15 |
| 2026-11-20 | 176 | 716 | 3 | -540 | -2239 | -269.42 |
| 2026-11-23 | 760 | 132 | 4 | +628 | -1611 | -279.58 |
| 2026-11-24 | 579 | 313 | 4 | +266 | -1345 | -258.83 |
| 2026-11-25 | 684 | 206 | 6 | +478 | -867 | -175.92 |
| 2026-11-27 | 738 | 155 | 3 | +583 | -284 | -76.13 |
| 2026-11-30 | 386 | 507 | 3 | -121 | -405 | 31.7 |
| 2026-12-01 | 496 | 398 | 2 | +98 | -307 | 123.14 |
| 2026-12-02 | 589 | 302 | 5 | +287 | -20 | 193.2 |

**A/D ratio 1.95 today** (589 advancing / 302 declining). Over the last 10 sessions the net advances total **+836** and the ADL slope is **+193.20 net advances per session** (10-session A/D ratio 1.207). The ADL is cumulative from 2026-09-08, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-11-17 → 2026-12-02). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 64.17% | — | — |
| `breadth_pctile_1y` | 76.0 | — | NORMAL |
| `breadth_pct_50dma` | 61.16% | — | — |
| `breadth_pctile_1y_50dma` | 69.1 | — | NORMAL |
| `index_etfs_above_20dma` | 5 of 5 | 100.0 | ABOVE_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -35.83 pp | NARROW | 19.8 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-11-25 | +43.86 |
| 2026-11-27 | +34.46 |
| 2026-11-30 | +13.46 |
| 2026-12-01 | -43.19 |
| 2026-12-02 | -35.83 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 276.97 | 273.27 | 276.31 | +0.24% | 0.14 |
| QQQ | 666.26 | 660.39 | 701.41 | -5.01% | -3.03 |
| QQQE | 114.73 | 112.97 | 116.92 | -1.88% | -1.4 |
| RSP | 219.62 | 217.43 | 215.29 | +2.01% | 1.94 |
| SPY | 738.86 | 735.71 | 755.25 | -2.17% | -1.99 |

## Live tape — 2026-12-03

Live quotes at 14:01 ET, market open — this session is **not settled**.

| Instrument | Last | Chg % | Note |
|---|---|---|---|
| S&P 500 (^GSPC) | 7,396.97 | -0.06% | index level |
| SPY | 738.00 | -0.12% | cap-weighted S&P 500 |
| RSP | 219.61 | 0.00% | equal-weight S&P 500 |
| QQQ | 670.55 | +0.64% | Nasdaq-100 |
| QQQE | 115.28 | +0.48% | equal-weight Nasdaq-100, volume 62,402 |
| IWM | 276.29 | -0.25% | Russell 2000 |
| DIA | 511.12 | -0.29% | Dow |
| ES=F | 7,406.75 | -0.11% | S&P 500 future |
| SMH | 465.06 | +2.12% | semiconductors |
| XLK | 166.65 | +1.57% | technology |
| XLB | 52.06 | +0.97% | materials |
| XLI | 172.46 | +0.92% | industrials |
| XLU | 44.67 | +0.38% | utilities |
| XLRE | 43.81 | +0.05% | real estate |
| XLP | 91.55 | -0.14% | staples |
| XLY | 120.69 | -0.56% | consumer discretionary |
| XLE | 63.18 | -0.72% | energy |
| XLV | 181.73 | -1.15% | health care |
| XLF | 56.54 | -1.18% | financials |
| XLC | 108.61 | -1.77% | communication services |
| VIXY | 18.51 | +1.48% | volatility ETF |
| 10-year (^TNX) | 5.074% | -0.002 | yield |
| DXY | 105.05 | +0.21% | dollar index |
| WTI (CL=F) | 84.86 | -2.45% | crude |
| Gold (GC=F) | 3,777.30 | +2.66% | gold |
| Nikkei (^N225) | 61,609.90 | +1.61% | overnight reference |
| Hang Seng (^HSI) | 22,536.62 | -1.16% | overnight reference |


## Volatility — single pair, live

**One pair, one moment: VIX 19.01 / VIX3M 20.69**, quote time **2026-12-03 13:53:01 ET** — the close of the 13:48:01-stamped 5-minute bar, the last **completed** bar at the 14:00:01 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 19.01 | 20.69 |
| Prior session close | 18.39 | 20.24 |
| Change | +3.37% | +2.22% |

**VIX / VIX3M = 0.9188** — below 1.0, so the regime's `uncertainty` flag reads **false**. That is a *level* read, not a stability read: the pair is **rising** while equities are flat, and the front term is only **2.5 points** above the 3-month.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN — that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a source-level block, so the CDN pull is counted as a degraded source. The print is a **live print, not a reconstruction**: this fire was dispatched at 14:00:01 ET with no platform stall (`stall_min: 0`), and the pinned bar is the latest bar the feed carries for the session. `vix_stable: true` — two pulls agreed.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The index leg is the entire divergence, and it rests on one crossing event.** All five index identifiers in the settled leg — **SPY, QQQ, IWM, RSP and QQQE** — are above their own 20-DMA; SPY, QQQ and IWM crossed up on 2026-12-01 and the leg has not changed since. The NARROW band is therefore two sessions old and rests on a single crossing, not on a durable trend.
- **The index leg is not a cap-weighted index — it mixes two equal-weight indices.** SPY, QQQ and IWM are cap-weighted; **RSP** (equal-weight S&P 500) and **QQQE** (equal-weight Nasdaq-100) are not. Because the divergence subtracts the average of all five, a broad market that is *itself* strong (RSP and QQQE above their 20-DMAs) pushes the spread **more negative** even when the cap-weighted index is perfectly healthy. Part of today's -35.83 pp is a mix effect, not a concentration warning.
- **QQQE is far too thin to carry a fifth of the index leg.** Its live volume is **62,402 shares** against QQQ's **25,776,354** — a factor of **413**. Its **+0.48%** is not the same signal as QQQ's **+0.64%**, and it is one of the five names counted in the divergence's index leg.
- **The universe drifted again, and it re-anchors history.** **896 names** today against **891** in the 2026-12-02 fire (the filter is unchanged: NYSE/NASDAQ/AMEX, market cap > $10B, applied to the latest `valuation` row). Today's rebuild of the **2026-12-01** session reads breadth **56.81%** with **496 / 398 / 2** and divergence **-43.19 pp**, against the previous fire's published **56.79%**, **493 / 396 / 2** and **-43.21 pp** for that same session. Published as-is, not reconciled away.
- **The live tape contradicts the settled breadth in direction, not in level.** Settled breadth improved (+7.4 pp of names above their 20-DMA), but today's tape is a **semiconductor-led rotation with the equal-weight market flat** (RSP 0.00% vs SPY -0.12%), so the *next* settled session may not confirm the improvement. Watch RSP and IWM, not QQQ, for confirmation.

## Method, source health & caveats

**Sources tried, in the contract's order.**

| Source | Status | Note |
|---|---|---|
| `market-recap` bridge — `get_quotes` (19 symbols) | ok | quotes stamped 14:01:08–14:02:43 ET, `market_state: open`; QQQE cross-checked against CNBC, agrees |
| `market-recap` bridge — `market_snapshot` | ok | as_of 19:02:15Z; index levels, ^TNX, DXY, WTI, gold, overnight reference |
| shibui via the same bridge — `stock_data_query` | ok | settled breadth, A/D series, index-ETF positioning, ATR extensions |
| Yahoo chart API — ^VIX / ^VIX3M 5-minute bars | ok | the volatility pair, pinned to the fire day and clock |
| Cboe delayed-quote CDN — `_VIX.json` / `_VIX3M.json` | **failed: HTTP 403** (Cloudflare) | source-level block from this egress; the pair came from Yahoo instead — **degraded source 1 of 1** |
| `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` — no finance MCP is registered; the MCP-over-HTTP bridge is the source of record |
| web search (prior-session recap only) | ok | used for 2026-12-02 context (chips sold off on Nvidia export-control testimony; a December Fed hike is widely priced). One search hit describing a **December 3 close** was **not used**: the session was still open at the snapshot and the page carried scenario-style copy, not a settled report. |

**Universe.** NYSE/NASDAQ/AMEX, market cap > $10B, applied to the latest `valuation` row — **896 names** today. The universe is **not frozen**: the count moved 891 → 896 since the 2026-12-02 fire, and the drift re-anchors history, so a rebuilt prior session can print a slightly different level than the one published then.

**Settled vs live.** `data_date` **2026-12-02** is the newest session shibui has ingested (T+1). `live_date` **2026-12-03** is the live tape and the live volatility pair. The two layers are never blended: the breadth, advance/decline, percentile and index-positioning sections describe the settled session; the tape and the volatility pair describe the live session, which was **still open** at the 14:00:01 ET snapshot.

**Windows.** The percentile columns are expanding over the trailing 1-year window (262 sessions, 2025-11-17 → 2026-12-02); the ADL is cumulative from its base date, so it is a LEVEL and the slope is the rate; the slope needs a full 10-session window and is published blank otherwise.

**`atr_extensions`.** The five index identifiers returned a **non-empty** ATR-extension map, so `late_cycle` was computed rather than defaulted to false. The `ATR` multiple column in the index-positioning table is the same quantity.

**Not used.** Yahoo's ^VIX **HTML** page — it carries 25 `regularMarketPrice` occurrences and not one of them is the VIX; the chart API is the only Yahoo surface used here.
