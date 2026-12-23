---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-23 14:00:02 ET"
data_date: "2026-12-22"
live_date: "2026-12-23"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 889 names"
vix_quote_time: "2026-12-23 13:51:46 ET (Yahoo chart API, 5m bar stamped 13:46:46 - the last COMPLETED bar at the 14:00:02 ET fire clock; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 15.89 / VIX3M 19.37 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-23/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 2
---
_contract: breadth-artifact-v1 · data_date 2026-12-22 · universe 889 names · breadth 46.79% (pctile 29.4 · NORMAL) · divergence -13.21 pp (MATCHED) · AD 522/362/5_

# Breadth & Regime Snapshot — Wednesday, 23 December 2026 (intraday, cron #10)

**DEGRADED 2 - intraday breadth & regime snapshot - Cboe volatility feed blocked and the fallback pair could not be confirmed by a second feed**

Intraday breadth read, fired **2026-12-23 14:00:02 ET**. The breadth numbers describe the **settled 2026-12-22 close** (shibui is T+1); the tape and the volatility pair describe the **live 2026-12-23 session**. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge market-recap for the live quotes (cross-checked against CNBC by the bridge itself, 33 of 33 agree), the Yahoo chart API for the volatility pair. Not a replay - the fire was dispatched on schedule (stall_min: 0).

## TL;DR

- **Breadth edged up but stays below its own median: 46.79% of the 889 large caps sit above their own 20-DMA on the settled 2026-12-22 session - the 29.4th percentile, NORMAL - with the 50-DMA split at 43.64% (percentile 22.5, NORMAL).** The settled advance/decline tally was **522 advancing / 362 declining / 5 unchanged**, ratio **1.442**, net **+160** - and the ten-session net is **positive at +40** with the ADL slope at **+35.52 net advances per session** - the first positive slope since 2026-12-09, after eight straight negative sessions. **3 of 5** index ETFs are above their own 20-DMA but **0 of 5** are above their own 50-DMA.
- **The divergence is MATCHED at -13.21 pp (48.9th percentile) - and it is one ETF away from being NARROW.** The large-cap universe rose from 46.01% to 46.79% above its own 20-DMA while the five index ETFs held at 3 of 5, so the spread barely moved from **-13.99 pp** to **-13.21 pp**. The band has flipped five times in five sessions (+27.00 / -23.67 / -37.14 / -13.99 / -13.21 pp), and **RSP is live above its own 20-DMA right now** - if it settles there, the index share goes to 4 of 5 and the divergence collapses to **-33.21 pp (NARROW)**.
- **The caveat that changes how to read it: today's live tape is a one-name Nvidia melt-up, and none of it is in the settled numbers.** At 14:02 ET the S&P 500 is **+0.59%** and the Nasdaq Composite **+0.84%**, but the Russell 2000 is only **+0.23%** and **SPY +0.58% vs RSP +0.55%**, **QQQ +0.86% vs QQQE +0.52%** - a cap-weight-led tape with small caps left behind. Nvidia alone is **+3.04%** while Micron is **-0.34%** and Intel **-0.07%**. Volatility is easing hard, not inverting: VIX **15.89** vs VIX3M **19.37** (ratio 0.82, VIX -8.47% on the session), so the regime uncertainty flag reads **false** - but the pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress) and it closed 13:51:46 ET, ~8 min before the fire clock.

## Breadth — 2026-12-22 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 889 |
| Above 20-DMA | 416 (46.79%) |
| Below 20-DMA | 473 (53.21%) |
| Above 50-DMA | 388 (43.64%) |
| Index ETFs above their own 20-DMA | 3 of 5 (60.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 522 advancing / 362 declining / 5 unchanged (A/D ratio 1.442) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **889 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-09 | 478 | 407 | 4 | +71 | 1413 | 47.2 |
| 2026-12-10 | 60 | 829 | 0 | -769 | 644 | -32.77 |
| 2026-12-11 | 455 | 429 | 5 | +26 | 670 | -71.39 |
| 2026-12-14 | 270 | 616 | 3 | -346 | 324 | -128.81 |
| 2026-12-15 | 175 | 713 | 1 | -538 | -214 | -198.54 |
| 2026-12-16 | 508 | 378 | 3 | +130 | -84 | -223.71 |
| 2026-12-17 | 724 | 163 | 2 | +561 | 477 | -194.33 |
| 2026-12-18 | 690 | 196 | 3 | +494 | 971 | -119.99 |
| 2026-12-21 | 569 | 318 | 2 | +251 | 1222 | -47.33 |
| 2026-12-22 | 522 | 362 | 5 | +160 | 1382 | 35.52 |

**A/D ratio 1.442 today** (522 advancing / 362 declining). Over the last 10 sessions the net advances total **+40** and the ADL slope is **+35.52 net advances per session** (10-session A/D ratio 1.009). The ADL is cumulative from 2026-09-28, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-12-08 → 2026-12-22). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 46.79% | — | — |
| `breadth_pctile_1y` | 29.4 | — | NORMAL |
| `breadth_pct_50dma` | 43.64% | — | — |
| `breadth_pctile_1y_50dma` | 22.5 | — | NORMAL |
| `index_etfs_above_20dma` | 3 of 5 | 58.0 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -13.21 pp | MATCHED | 48.9 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-16 | +27.00 |
| 2026-12-17 | -23.67 |
| 2026-12-18 | -37.14 |
| 2026-12-21 | -13.99 |
| 2026-12-22 | -13.21 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 265.58 | 268.55 | 272.62 | -2.58% | -1.52 |
| QQQ | 669.19 | 652.72 | 675.13 | -0.88% | -0.49 |
| QQQE | 114.20 | 112.62 | 114.56 | -0.32% | -0.23 |
| RSP | 214.52 | 215.26 | 216.30 | -0.82% | -0.77 |
| SPY | 728.70 | 720.49 | 740.07 | -1.54% | -1.33 |

## Live tape — 2026-12-23

Live quotes as of **2026-12-23 14:01:58 ET** (bridge market-recap get_quotes, every symbol cross-checked inside the call against CNBC - 23/23 ETFs and indices and 10/10 megacaps agree, 0 disagreements). This is a **live mid-session print**: every instrument carries `market_state: open`. The volatility pair below is a separate, pinned print (see the Volatility section).

| Instrument | Role | Last | Chg % | Day range (low - high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 732.94 | +0.58% | 726.95 - 733.07 | 16,625,652 |
| QQQ | Nasdaq-100 | 674.95 | +0.86% | 666.39 - 675.04 | 18,804,806 |
| RSP | S&P 500 equal-weight | 215.69 | +0.55% | 214.61 - 215.78 | 3,328,206 |
| QQQE | Nasdaq-100 equal-weight | 114.79 | +0.52% | 113.85 - 114.79 | 73,397 |
| IWM | Russell 2000 | 266.53 | +0.36% | 264.57 - 266.69 | 8,534,290 |
| DIA | Dow Jones | 499.68 | +0.51% | 497.18 - 499.82 | 873,270 |
| SMH | VanEck Semiconductor | 446.51 | +0.60% | 436.99 - 446.75 | 3,224,035 |
| | | | | | |
| XLK | Technology | 165.92 | +0.72% | 163.25 - 165.93 | 3,674,191 |
| XLC | Communication services | 116.57 | +0.29% | 115.97 - 116.81 | 1,960,794 |
| XLE | Energy | 61.63 | +0.29% | 60.89 - 61.72 | 13,435,327 |
| XLI | Industrials | 168.16 | +1.03% | 166.52 - 168.23 | 3,881,356 |
| XLY | Consumer discretionary | 118.31 | +0.19% | 117.54 - 118.37 | 2,956,750 |
| XLRE | Real estate | 44.60 | +0.81% | 44.30 - 44.65 | 3,630,355 |
| XLF | Financials | 55.52 | +0.50% | 55.30 - 55.56 | 10,563,154 |
| XLB | Materials | 49.27 | +0.79% | 48.88 - 49.36 | 4,290,191 |
| XLU | Utilities | 43.31 | +0.51% | 43.16 - 43.43 | 7,790,658 |
| XLV | Health care | 179.81 | +0.71% | 178.88 - 180.11 | 4,926,811 |
| XLP | Consumer staples | 88.37 | +0.47% | 88.16 - 88.51 | 4,689,143 |
| XBI | SPDR S&P Biotech | 156.79 | +0.83% | 154.28 - 156.91 | 4,042,101 |
| | | | | | |
| ^GSPC | S&P 500 index | 7,361.59 | +0.59% | 7,301.82 - 7,362.87 | - |
| ^IXIC | Nasdaq Composite | 24,953.10 | +0.84% | 24,659.30 - 24,954.39 | - |
| ^DJI | Dow Jones Industrial Average | 50,039.63 | +0.52% | 49,794.08 - 50,053.99 | - |
| ^RUT | Russell 2000 index | 2,682.96 | +0.23% | 2,669.77 - 2,687.00 | - |

All 11 SPDR sectors are higher - the sector breadth of the tape is not in dispute. The leaders are **XLI +1.03%** (industrials), **XLRE +0.81%**, **XLB +0.79%**, **XLK +0.72%** and **XLV +0.71%**; the laggards are still positive (**XLY +0.19%**, **XLC +0.29%**, **XLE +0.29%**). The SPDR S&P Biotech ETF **XBI +0.83%** is a 12th line in the table, not one of the 11 sectors.

**The tape in one line: a chip-led melt-up in the megacaps that is NOT the same thing as broad participation.** The S&P 500 is **+0.59%** at 7,361.59, the Nasdaq Composite **+0.84%**, the Dow **+0.52%** and the Russell 2000 only **+0.23%**. Cap weight leads: **SPY +0.58% against RSP +0.55%** and **QQQ +0.86% against QQQE +0.52%** - the Nasdaq-100 line is the widest cap-weight gap of the six proxies.

**The chip complex is the whole story.** Nvidia is **+3.04%** at 139.03 - the biggest single-name driver of the index - and Broadcom **+1.75%**, after Tuesday's export-control selloff (NVDA -4.6%, S&P Global's downgrade of Nvidia to AA-). Micron **-0.34%** and Intel **-0.07%** did not join it. The rest of the megacaps were flat to soft: **GOOGL -0.37%**, **AMZN -0.16%**, **META -0.07%**, **MSFT +0.02%**. The index gain is narrow inside the index, even though the sector count is 11 of 11 green.

**The two other live events are outside the large-cap index.** Rare-earth miners are the day's biggest movers on China's reported export-curb plans: **USA Rare Earth +21.42%**, **Almonty +13.53%**, **MP Materials +9.38%**, with **Seabridge Gold +11.04%**. **Anthropic +10.01%** rebounded after losing 11% across Monday and Tuesday. The macro driver was **hotter-than-expected November PCE**, which the market read as a strong economy and absorbed - it reinforced bets on further Fed hikes in early 2027 rather than triggering a sell-off. Press read the same session earlier: the AP has the S&P 500 up 0.1% at 11:30 ET and Reuters has it up 0.10% at 10:30 ET, so the tape **firmed through the afternoon** and the live read above is roughly half a point stronger than the midday prints.

## Volatility — single pair, live

| Measure | Value |
|---|---|
| VIX | 15.89 |
| VIX3M | 19.37 |
| VIX / VIX3M | 0.82 |
| Prior settle | VIX 17.36 (-8.47%), VIX3M 20.09 (-3.58%) |
| Quote time | 2026-12-23 13:51:46 ET (5-minute bar stamped 13:46:46 ET, closed) |
| Source | Yahoo chart API (^VIX / ^VIX3M) - FALLBACK, the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress |
| Print mode | regular hours — live print (Yahoo 5m bar pinned to the fire clock; it is the latest bar the feed carries for that session) |
| Stability | `vix_stable: true` - but this flag comes from the Yahoo fallback path, which reads ONE bar; the Cboe two-pull agreement test never ran (both Cboe fetches returned null) |

One pair, used everywhere in this document. The curve is **not inverted** (0.82 < 1), so the regime `uncertainty` flag is **false**. Volatility is *falling* into the holiday close - VIX **-8.47%** on the session from the prior settle - and both legs are down on the session (VIX -8.47%, VIX3M -3.58%). Both symbols were read from the **same** 5-minute bar, so the pair is one moment, not two. Two caveats: the print closed **13:51:46 ET**, ~8 min before the 14:00:02 ET fire clock, and the Cboe cross-check was unavailable from this egress, so the pair could not be confirmed against a second feed.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **RSP is the marginal name in the `3 of 5 index ETFs above their own 20-DMA` count.** Its settled close 214.52 sits **0.34% BELOW** its own 20-DMA (215.26), and it is one of the two names holding the count at 3. But its **live** price is **215.69** - **+0.20%** against that same 20-DMA - it has already crossed back above it intraday. If RSP settles above its 20-DMA, the index-ETF share goes to 4 of 5 = 80.0% and the divergence collapses from **-13.21 pp (MATCHED)** to **-33.21 pp (NARROW)**. The band, not the level, is decided by one ETF.
- **All five index ETFs are now BELOW their own 50-DMA** (0 of 5, against 2 of 5 on the 2026-12-21 session) - SPY -1.54%, QQQ -0.88%, QQQE -0.32%, RSP -0.82%, IWM -2.58%. QQQE was **+0.93% above** its 50-DMA one session ago and is now under it: the medium-term trend has not turned up with the bounce.
- **QQQ is +2.52% above its own 20-DMA (669.19 vs 652.72) while still -0.88% below its 50-DMA** - the rebound is a 20-DMA repair, not a trend change. The live +0.86% adds to it, so QQQ is the most extended name in the group.
- **IWM -2.58% below its 50-DMA (265.58 vs 272.62), the widest gap of the five** - and live only **+0.36%**, the weakest of the six proxies. Small caps are not participating in the chip-led melt-up; that is the live-side echo of a divergence that is still negative.
- **MU -0.34% and INTC -0.07% against NVDA +3.04%** - the chip move is one-name, not a sector move. SMH is +0.60% while its largest holding carries it; a memory-led read of the chip complex would be wrong.
- **GOOGL -0.37%, AMZN -0.16%, META -0.07%, MSFT +0.02%** - four megacaps at or below flat in a session the index prints +0.59%. The index gain is narrower than the index level suggests.

## Method, source health & caveats

- **Settled layer (shibui over the MCP-over-HTTP bridge):** universe NYSE/NASDAQ/AMEX, market cap > $10B, from the latest valuation row on or before **2026-12-22** -> **889 names**. The universe is **not frozen** - it moved 891 (last fire) -> **889** as the valuation rows refreshed, and the whole series is rebuilt on the current universe.
- **Universe drift re-anchors history, so yesterday's published numbers are restated.** On the current 889 -name universe the 2026-12-21 session reads breadth **46.01%** and divergence **-13.99 pp**, against the 46.13% / -13.87 pp published in the 2026-12-22 artifact. Today's rebuild is the authoritative one; the delta is disclosed, not reconciled away.
- **Percentile window:** 262 sessions, 2025-12-08 -> 2026-12-22; percentiles are expanding against the history of the window itself.
- **Advance/decline:** a LAG() self-join over stock_quotes on the **same** indicator-joined large-cap population - 522 + 362 + 5 = 889 = the published universe, so the denominators match. The ADL is a level from **2026-09-28** - the base date moves with the universe (it read 2026-09-25 in the last fire), so the ADL LEVEL is not comparable across fires; the 10-session slope is the rate.
- **Live layer:** bridge market-recap get_quotes for 23 ETF/index symbols and 10 megacaps - **33 of 33 agree** with the bridge's own CNBC cross-check (0 disagreements, tolerance 0.5%). The top-movers list came from the same bridge's top_movers screener.
- **Volatility:** the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress, so the pair came from the Yahoo chart API - both symbols from the **same** 5-minute bar (stamped 13:46:46 ET, closed 13:51:46 ET), pinned to the fire day and the fire clock. **2 degraded sources**: the blocked Cboe feed, and the absence of an independent second volatility feed to confirm the fallback pair.
- **Settled-vs-live split:** the breadth numbers are the 2026-12-22 settled close; the tape and the volatility pair are the live 2026-12-23 session (tape pulled 14:01:58 ET, the volatility print closed 13:51:46 ET). They are never blended.
- **atr_extensions** is populated for all five index ETFs (no empty map), and late_cycle is a computed value, not a default.
- **Not a replay:** the fire was dispatched on schedule (stall_min: 0, fire clock 14:00:02 ET). End-of-day counterpart: daily-screens/2026-12-23/breadth.md (cron #09, 18:30 ET).
