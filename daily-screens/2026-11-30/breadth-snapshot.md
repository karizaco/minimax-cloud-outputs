---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-11-30 14:00:01 ET"
data_date: "2026-11-27"
live_date: "2026-11-30"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 884 names"
vix_quote_time: "2026-11-30 13:46:31 ET (Yahoo chart API ^VIX/^VIX3M, 5-minute bar — the last bar the feed carries for this session; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 22.23 / VIX3M 22.83 — single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-11-30/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-11-27 · universe 884 names · breadth 54.86% (pctile 42.7 · NORMAL) · divergence +34.86 pp (BROAD) · AD 727/154/3_

# Breadth & Regime Snapshot — Monday, 30 November 2026 (intraday, cron #10)

**Intraday breadth read — 2026-11-30, snapshot at 14:00:01 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the *settled* **2026-11-27** session (shibui is T+1, so the newest ingested session is one session behind the cron day). The tape and the volatility pair are the **live 2026-11-30 session**, mid-session, roughly two and a half hours into regular trading. The two layers are never blended. Source of record for prices: the MCP-over-HTTP bridge's `market-recap`; for the settled breadth series: shibui over the same bridge. Not a replay — the fire was dispatched on schedule (`stall_min: 0`).

## TL;DR

- **Breadth repaired hard on the settled 2026-11-27 session, but the rate of repair is still negative.** **54.86%** of the 884 large caps sit above their own 20-DMA — the **42.7th percentile** (NORMAL) — up from 44.12% on 2026-11-25 and 16.76% on 2026-11-20; the 50-DMA split is **58.26%** (55.3rd percentile). The settled advance/decline tally was **727 advancing / 154 declining / 3 unchanged**, ratio **4.721**, net **+573**. But the ten-session net is still **-213** with an ADL slope of **-75.07 net advances per session** and a 10-session A/D ratio of **0.953**: one strong session has not repaired the participation trend.
- **The divergence is the number that changes position sizing: +34.86 pp, BROAD (85.1st percentile) — it has narrowed 9.26 pp off the 2026-11-25 peak of +44.12 pp but is still 18.1 pp above the 2026-11-20 reading of +16.76 pp.** With only **1 of 5** index ETFs (RSP) above its own 20-DMA, the index remains the weak leg and the average large cap the healthy one. Today's live tape runs the *other* way — **SPY +0.68%** against **RSP -0.11%** (a **0.79 pp** cap-weighted premium) with **IWM -0.02%** — and that index-led tape is precisely what compresses this spread.
- **Read the breadth layer as one session stale and the tape as live.** The settled numbers describe **2026-11-27** (shibui is T+1), so Monday's session has not entered the breadth series at all. Volatility says the same thing: VIX **22.23** against VIX3M **22.83** = **0.9737**, the front month *below* the three-month, so `uncertainty` is now **OFF** (it was ON at the last fire) — a normal term structure on an index-led session. Regime: `size_cut_pct` **0** (the index is below its 20-DMA, but breadth at 54.86% is above the 40% trigger), `uncertainty` **false**, `late_cycle` **false**, `index_below_20sma` **true**.

## Breadth — 2026-11-27 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 884 |
| Above 20-DMA | 485 (54.86%) |
| Below 20-DMA | 399 (45.14%) |
| Above 50-DMA | 515 (58.26%) |
| Index ETFs above their own 20-DMA | 1 of 5 (20.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 727 advancing / 154 declining / 3 unchanged (A/D ratio 4.721) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **884 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-13 | 531 | 344 | 8 | +187 | -58 | 14.22 |
| 2026-11-16 | 235 | 643 | 5 | -408 | -466 | 0.49 |
| 2026-11-17 | 163 | 718 | 1 | -555 | -1021 | -50.81 |
| 2026-11-18 | 382 | 497 | 3 | -115 | -1136 | -73.14 |
| 2026-11-19 | 78 | 801 | 3 | -723 | -1859 | -158.13 |
| 2026-11-20 | 175 | 704 | 4 | -529 | -2388 | -263.93 |
| 2026-11-23 | 748 | 132 | 4 | +616 | -1772 | -274.65 |
| 2026-11-24 | 576 | 304 | 4 | +272 | -1500 | -254.19 |
| 2026-11-25 | 673 | 204 | 7 | +469 | -1031 | -172.86 |
| 2026-11-27 | 727 | 154 | 3 | +573 | -458 | -75.07 |

**A/D ratio 4.721 today** (727 advancing / 154 declining). Over the last 10 sessions the net advances total **-213** and the ADL slope is **-75.07 net advances per session** (10-session A/D ratio 0.953). The ADL is cumulative from 2026-09-02, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-11-12 → 2026-11-27). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 54.86% | — | — |
| `breadth_pctile_1y` | 42.7 | — | NORMAL |
| `breadth_pct_50dma` | 58.26% | — | — |
| `breadth_pctile_1y_50dma` | 55.3 | — | NORMAL |
| `index_etfs_above_20dma` | 1 of 5 | 31.7 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +34.86 pp | BROAD | 85.1 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-11-20 | +16.76 |
| 2026-11-23 | +29.19 |
| 2026-11-24 | +36.20 |
| 2026-11-25 | +44.12 |
| 2026-11-27 | +34.86 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 273.79 | 273.88 | 276.93 | -1.13% | -0.69 |
| QQQ | 650.99 | 663.51 | 705.73 | -7.76% | -4.76 |
| QQQE | 112.50 | 113.25 | 117.28 | -4.07% | -3.08 |
| RSP | 218.38 | 217.51 | 214.93 | +1.61% | 1.55 |
| SPY | 728.32 | 738.28 | 757.20 | -3.81% | -3.54 |

## Live tape — 2026-11-30

Live quotes via the bridge's `market-recap` (`get_quotes`), Yahoo-sourced and cross-checked inside the same call against a second quote source — **42/43 `agrees`**, and the one exception (`^VIX3M`) is a *second-source check that was unavailable*, not a disagreement. Snapshot **2026-11-30 19:01–19:03 UTC (14:01–14:03 ET)**, mid-session: every instrument carries `market_state: open`. These are live prints, not settled closes.

| Instrument | Role | Last | Chg % | Day range (low – high) | Volume |
|---|---|---|---|---|---|
| SPY | S&P 500 | 733.26 | +0.68% | 728.83 – 735.27 | 22,874,837 |
| QQQ | Nasdaq-100 | 659.13 | +1.25% | 653.39 – 661.74 | 28,187,016 |
| RSP | S&P 500 equal-weight | 218.13 | -0.11% | 217.10 – 219.00 | 5,920,083 |
| QQQE | Nasdaq-100 equal-weight | 113.24 | +0.66% | 112.46 – 113.48 | 58,347 |
| IWM | Russell 2000 | 273.75 | -0.02% | 272.28 – 275.33 | 12,119,981 |
| DIA | Dow Jones | 508.53 | +0.18% | 507.00 – 510.08 | 1,356,973 |
| | | | | | |
| SMH | VanEck Semiconductor | 450.88 | +2.46% | 444.07 – 454.56 | 7,148,155 |
| XLK | Technology | 162.54 | +1.49% | 160.98 – 163.37 | 5,940,018 |
| XLC | Communication services | 108.99 | +1.40% | 107.23 – 109.35 | 2,561,849 |
| XLE | Energy | 62.40 | +1.18% | 62.20 – 62.68 | 13,755,182 |
| XLI | Industrials | 166.71 | +0.69% | 165.57 – 167.24 | 4,945,648 |
| XLY | Consumer discretionary | 120.43 | +0.38% | 119.59 – 120.94 | 3,634,032 |
| XLRE | Real estate | 44.18 | +0.09% | 43.79 – 44.26 | 3,253,535 |
| XLF | Financials | 57.00 | -0.28% | 56.80 – 57.31 | 23,041,583 |
| XLB | Materials | 52.06 | -0.16% | 51.83 – 52.20 | 5,292,803 |
| XLU | Utilities | 43.52 | -0.49% | 43.34 – 43.88 | 8,674,759 |
| XLV | Health care | 183.00 | -0.65% | 182.16 – 185.06 | 5,737,415 |
| XLP | Consumer staples | 91.28 | -1.51% | 90.88 – 92.73 | 10,555,711 |
| XBI | SPDR S&P Biotech | 158.18 | -0.20% | 157.06 – 161.38 | 4,527,116 |
| | | | | | |
| ^GSPC | S&P 500 index | 7,349.60 | +0.71% | 7,304.94 – 7,368.68 | — |
| ^IXIC | Nasdaq Composite | 24,443.00 | +1.30% | 24,238.25 – 24,523.42 | — |
| ^DJI | Dow Jones Industrial Average | 50,913.29 | +0.27% | 50,754.22 – 51,073.18 | — |
| ^RUT | Russell 2000 index | 2,752.26 | +0.07% | 2,738.27 – 2,765.75 | — |
| | | | | | |
| GOOGL | Alphabet | 291.92 | +6.17% | 278.40 – 293.03 | 28,421,493 |
| MU | Micron | 697.65 | +7.84% | 669.84 – 703.50 | 24,715,539 |
| AVGO | Broadcom | 328.20 | +5.08% | 318.84 – 329.81 | 12,217,381 |
| SNDK | SanDisk | 89.43 | +4.77% | 87.17 – 94.51 | 97,049,304 |
| MRVL | Marvell | 146.29 | +4.09% | 141.78 – 148.22 | 16,908,325 |
| TSM | TSMC ADR | 365.27 | +3.38% | 362.80 – 369.69 | 9,950,234 |
| TSLA | Tesla | 412.71 | +3.18% | 404.11 – 417.00 | 27,458,216 |
| INTC | Intel | 58.91 | +2.63% | 57.52 – 59.57 | 54,091,094 |
| AMD | Advanced Micro Devices | 430.93 | +1.50% | 426.47 – 437.32 | 15,213,449 |
| NVDA | Nvidia | 150.68 | +0.13% | 146.88 – 152.17 | 147,147,890 |
| AMZN | Amazon | 257.43 | +1.30% | 255.63 – 258.84 | 19,086,923 |
| META | Meta Platforms | 631.62 | +0.42% | 621.80 – 641.82 | 9,103,820 |
| MSFT | Microsoft | 488.27 | -0.93% | 486.26 – 495.87 | 13,942,240 |
| AAPL | Apple | 355.15 | -0.95% | 352.21 – 359.44 | 19,045,728 |

**The tape in one line: an AI-led index advance with the average stock left behind — the exact opposite of the settled breadth underneath it.** The S&P 500 is **+0.71%** at 7,349.60 and the Nasdaq Composite **+1.30%** at 24,442.998, but the equal-weight S&P 500 (RSP) is **-0.11%** and the Russell 2000 (IWM) is **-0.02%**. The cap-weighted index leads the equal-weight by **0.79 pp**; the Dow is **+0.27%**. Leadership is concentrated: **GOOGL +6.17%**, **MU +7.84%**, **AVGO +5.08%**, **SNDK +4.77%**, **MRVL +4.09%**, **TSM +3.38%**, **TSLA +3.18%**, **INTC +2.63%**, **SMH +2.46%**, **AMD +1.50%**.

**The average stock did not follow, and the defensives were sold.** Consumer staples are **-1.51%**, health care **-0.65%**, utilities **-0.49%**, financials **-0.28%** and materials **-0.16%**, while technology (**+1.49%**) and communication services (**+1.40%**) carried the index. This is a rotation back into growth: the same tape that lifted the index is the tape that keeps the average large cap from participating.

**Nvidia again is the laggard of its own complex.** NVDA is **+0.13%** on a day SMH rose **2.46%**, MU **7.84%**, AVGO **5.08%** and MRVL **4.09%** — a third session running in which the chip complex rallies around Nvidia rather than through it. AAPL (**-0.95%**) and MSFT (**-0.93%**) are also down, which is why the Dow gained only 0.27% while the Nasdaq gained 1.30%.

**Cross-asset and overnight** (bridge `market_snapshot`, same pull):

| Instrument | Level | Chg |
|---|---|---|
| Nikkei 225 | 60,070.750 | +2.32% |
| Hang Seng | 22,902.430 | +0.92% |
| Shanghai Composite | 3,674.492 | +1.89% |
| FTSE 100 | 10,695.160 | -0.03% |
| DAX | 25,373.680 | -0.27% |
| S&P 500 future (live) | 7,365.000 | +0.78% |
| US 10-year yield | 4.94 | +0.04% |
| US Dollar Index (DXY) | 104.43 | +0.40% |
| WTI crude | 82.84 | -0.29% |
| Gold | 3,660.800 | -0.21% |
| Bitcoin | 58,202.990 | -2.92% |

**Overnight risk appetite confirmed the AI-led bid, but only the AI part of it.** Asia was up across the board (Nikkei **+2.32%**, Shanghai **+1.89%**, Hang Seng **+0.92%**) while Europe was flat-to-lower (FTSE **-0.03%**, DAX **-0.27%**). The 10-year yield was flat at **4.938%** (+0.04%), the dollar firmed **0.40%** to 104.432, gold slipped **-0.21%** and WTI **-0.29%** — no flight to safety, but no broad risk-on either: Bitcoin fell **-2.92%**. The S&P 500 futures quote (**7,365, +0.78%**) is a live futures print, not a settlement, so it is context and not a published close.

## Volatility — single pair, live

**One pair, one source, one moment.** VIX **22.23** / VIX3M **22.83**, quoted **2026-11-30 13:46:31 ET**, both symbols read from the **same** 5-minute bar of the same session — the last bar the Yahoo feed carried for that session at the 14:00:01 ET fire clock.

| | Value | Prior close | Change |
|---|---|---|---|
| **VIX** | **22.23** | 23.81 | -6.64% |
| **VIX3M** | **22.83** | 23.93 | -4.60% |
| **VIX / VIX3M** | **0.9737** | — | front month **below** the 3-month — normal term structure |

**The ratio is below 1.0, so `uncertainty` is OFF — and that is a change from the last fire.** The front month now sits **0.60 points below** the three-month after both legs fell on an index-led session (VIX -6.64%, VIX3M -4.60%). The near-term event-risk premium has been compressed out of the front of the curve; this is the normal, non-inverted shape. The pair is the **live print** for this session — the 13:46:31 bar is the latest bar the feed carried for 2026-11-30 when it was pulled at the fire clock, so this is a live mid-session volatility read, not a reconstruction. The Cboe delayed-quote CDN (the venue's own feed, the primary source for this routine) answered **HTTP 403** from this egress, so this pair is the Yahoo chart-API fallback; an independent read of the same pair from the bridge's quote feed at 13:48 ET agreed to within 0.02 on both legs, and the `source` string in `_regime-intraday.json` names the fallback.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The average stock did not participate in today's tape, and that is the one number that contradicts the settled layer.** The settled 2026-11-27 breadth was strong (**727 advancing / 154 declining**) while today's live tape is index-led (**SPY +0.68%** against **RSP -0.11%**, **IWM -0.02%**). These are different sessions and different layers; the settled count does not describe 2026-11-30, and no live advance/decline figure is published for 2026-11-30.
- **The `BROAD` divergence band rests on a single index ETF.** Only **RSP** is above its own 20-DMA (1 of 5), and RSP is also the only one of the five above its own 50-DMA (**+1.61%**); SPY sits **-3.81%** below its 50-DMA, QQQ **-7.76%**, QQQE **-4.07%** and IWM **-1.13%**. The index leg of the spread is therefore one ETF, and if RSP's own 20-DMA is crossed the whole `BROAD` reading changes shape.
- **QQQE is far too thin to read as an equal-weight Nasdaq.** Its volume is **58,347 shares** against QQQ's **28,187,016** — a factor of 483. Its **+0.66%** is not the same signal as QQQ's **+1.25%**; the equal-weight reads in this document are RSP and IWM.
- **The universe moved again: 884 names**, against 881 in the previous fire and 875 on the 2026-11-24 settled session. The filter is unchanged (NYSE/NASDAQ/AMEX, market cap > $10B); the count moves because the market-cap floor is applied to the latest `valuation` row. The drift is disclosed, not smoothed away — and it also re-anchors history: today's rebuild of the **2026-11-25** session reads **44.12%** and **673 / 204 / 7**, against the previous fire's published **44.15%** and **670 / 204 / 7** for that same session.
- **The volatility pair is one feed's fallback, not the venue's print.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) for every User-Agent from this egress — the one degraded source of this run. The pair comes from Yahoo's chart API with both symbols read from the same 5-minute bar, and it is used everywhere in this document.
- **GOOGL's +6.17% is a single-name event, not breadth.** It is the largest single contributor to the index advance (it added roughly $197B of market value on the day and reached a session high of 293.03), which is why the Nasdaq's **+1.30%** runs well ahead of the Dow's **+0.27%**. It is context, and no published breadth number in this artifact is derived from it.
- **The 10-session participation rate is still negative, despite the settled session's strong tally.** The settled 2026-11-27 session printed **+573 net advances**, but the 10-session net is **-213** and the ADL slope is **-75.07 net advances per session**, with the 10-session A/D ratio at **0.953**. One strong session does not repair the trend of participation.

## Method, source health & caveats

### Method

- **Two layers, never blended.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-11-27** session from shibui (T+1, so the newest ingested session is one session behind the 14:00:01 ET fire on 2026-11-30). The tape and the volatility pair are the **live 2026-11-30 session**, mid-session. The front matter carries both dates (`data_date` / `live_date`) and no number in this artifact mixes the two.
- **The universe is the contract's, not a new one:** NYSE/NASDAQ/AMEX, market cap > $10B taken from the latest `valuation` row, **884 names**. It is not frozen — the count moves as valuation rows refresh (875 on the 2026-11-24 session, 884 on 2026-11-27). The advance/decline tally uses the **same** indicator-joined population as the breadth percentage, so 727 + 154 + 3 = 884, the published universe count.
- **Percentile windows.** The level percentiles are ranks against the trailing **262-session** distribution of the same series (2025-11-12 → 2026-11-27); the ADL window is 60 sessions and the ADL is cumulative from **2026-09-02** (a level, currently **-458**), with the published slope (**-75.07 net advances per session**) as the rate over 10 sessions.
- **`atr_extensions` is non-empty** — all five index ETFs are carried, read from the `ticker` key the SQL actually emits, so `late_cycle` is computable rather than vacuously false. Only RSP is above its own 50-DMA (**+1.61%**, ATR multiple 1.55); the other four are below it, so `late_cycle` is genuinely false today.
- **One number per field, one source per field.** Prices and the tape come from the bridge's `market-recap` (cross-checked inside the call against a second quote source); the breadth, A/D and index-ETF rows come from shibui; the volatility pair comes from Yahoo's chart API. Where two feeds could serve the same field, one was chosen and named here.

### Source health

| Source | What it served | Status |
|---|---|---|
| shibui `stock_data_query` over the MCP-over-HTTP bridge | the settled breadth series, the A/D tally, the index-ETF positioning (newest ingested session **2026-11-27**, T+1) | **ok** (lag disclosed, not blended) |
| bridge `market-recap` `get_quotes` | the tape — 43 instruments across two batched calls (42 `agrees` against the call's internal second-source cross-check; 1 `unavailable` cross-check on `^VIX3M`, not a disagreement) | **ok** |
| bridge `market-recap` `market_snapshot` | the cross-asset block (Asia, Europe, futures, yields, FX, commodities, crypto) | **ok** |
| Yahoo chart API (`^VIX` / `^VIX3M`) | the volatility pair, both symbols from the same 5-minute bar stamped 2026-11-30 13:46:31 ET | **ok** — *fallback* |
| Cboe delayed-quote CDN | the primary volatility source | **failed: HTTP 403 (Cloudflare)** — the Yahoo fallback served the pair |
| web search (Reuters, Investing.com, Benzinga, Yahoo Finance, Stockamaze, Oppenheimer) | the day's catalysts only — the AI-led rotation, Alphabet's move, the memory/storage bid, the Nvidia lag, the week ahead; no published number comes from it | **ok** |

**Degraded sources: 1** — the Cboe delayed-quote CDN (HTTP 403). The volatility pair was published from the Yahoo fallback instead, and the `source` string in `_regime-intraday.json` names it.

### MCP availability probe

`catalog_ok total=138 finance_tools=0` — no finance MCP is registered on this runtime, so the MCP-over-HTTP bridge is the data path. The absent `mcp__*` tools are **not** an error and are not counted in the degraded-source tally.

### What happened on the tape (context, not a published number)

- **The AI rebound rolled on into the last trading day of November.** Last week the S&P 500 gained **5.6%** (its best week since April 2025), the Nasdaq **6.7%** and the Dow **5.5%**, after the prior week's 8.6% decline. Monday extended it: the S&P 500 **+0.71%**, the Nasdaq Composite **+1.30%**, with all three major indices still headed for November losses.
- **Alphabet was the day's leader among the megacaps (+6.17%)**, on a confluence of AI-specific catalysts: a bullish valuation case after Google Cloud revenue more than doubled (to $30.71B in Q3, +103%) on a $561B backlog, a leadership narrative from the DeepMind CEO, and a bounce off the 52-week low near $262 set the previous week. It is now up 9.7% in five sessions from its 20 November close. A separate tailwind: Elon Musk wrote on 28 November that "Google has expressed interest in renting more compute from us".
- **Memory, storage and connectivity carried the chip complex again — without Nvidia.** Micron **+7.84%** (next results 17 December), SanDisk **+4.77%**, Broadcom **+5.08%** (named Morgan Stanley's top chip pick over Nvidia), Marvell **+4.09%**, TSMC ADR **+3.38%**, Intel **+2.63%**, AMD **+1.50%**; SMH **+2.46%**. Nvidia rose only **+0.13%**, a third session running in which the sector rallies around it rather than through it, with Jensen Huang's Congressional hearings this week and continued Washington scrutiny of Nvidia's export position in the background.
- **The rotation was a growth rotation, not a market-wide bid.** Consumer staples **-1.51%** and health care **-0.65%** were sold while technology and communication services led; Anthropic rallied ~12% and cybersecurity names rose on their own catalysts. Small caps did not participate (IWM **-0.02%**).
- **The week ahead is heavy.** Marvell reports, and the monthly non-farm payrolls report lands on Friday with the Fed's path in view; the MSCI index review and month-end rebalancing follow. The Nasdaq futures quote (7,365, +0.78%) is a live print, not a settlement.
