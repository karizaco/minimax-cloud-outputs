---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-02 14:00:00 ET"
data_date: "2026-12-01"
live_date: "2026-12-02"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 891 names"
vix_quote_time: "2026-12-02 14:00:00 ET (close of the 13:55-stamped 5-minute bar, the last COMPLETED bar at the 14:00:00 ET fire clock; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 18.63 / VIX3M 20.54 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-02/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 2
---
_contract: breadth-artifact-v1 · data_date 2026-12-01 · universe 891 names · breadth 56.79% (pctile 51.0 · NORMAL) · divergence -43.21 pp (NARROW) · AD 493/396/2_

# Breadth & Regime Snapshot — Wednesday, 02 December 2026 (intraday, cron #10)

**Intraday breadth read - 2026-12-02, snapshot at 14:00:00 ET.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-01** session (shibui is T+1, so the newest ingested session is one session behind the cron day). The tape and the volatility pair are the **live 2026-12-02 session**, reconstructed at the fire clock from the 13:55-stamped 5-minute bar - the platform blocked this fire for **61 minutes** before the first tool call, so the 14:00:00 ET print was no longer the latest when the turn ran. The two layers are never blended. Source of record for the tape and the volatility pair: the Yahoo chart API's 5-minute bars; for the settled breadth series: shibui over the MCP-over-HTTP bridge.

## TL;DR

- **Breadth improved but the improvement is not broad.** **56.79%** of the **891** large caps sit above their own 20-DMA on the settled 2026-12-01 session - the **51.0th percentile** (NORMAL), up from 53.76% on 2026-11-30 - and the settled advance/decline tally was **493 advancing / 396 declining / 2 unchanged**, ratio **1.245**, net **+97**. The 10-session net is still **-2**, so one good session has not repaired the trend of participation.
- **The divergence is the number that changes position sizing: -43.21 pp, NARROW** (10th percentile) - it flipped **-56.97 pp** in one session, from +13.76 pp on 2026-11-30, and essentially all of that is the denominator: the index ETFs went from **2 of 5** to **5 of 5** above their own 20-DMA as SPY, QQQ and IWM crossed up on 2026-12-01, while the broad universe's own breadth moved barely 3 pp. **NARROW means the cap-weighted index is healthier than the average large cap** - the index is carried by its biggest names while the average stock is not participating. It is also a one-session-old reading.
- **Read the two layers separately, and do not read the volatility crush as an all-clear.** The settled layer describes 2026-12-01, not today; today's tape is the **opposite rotation** - the equal-weight S&P 500 **+0.57%** against the cap-weighted S&P 500 **+0.04%**, QQQ **-0.41%**, SMH **-1.96%**, with defensives bid (health care +1.58%, utilities +1.69%). VIX **18.63** / VIX3M **20.54** = **0.9070** keeps `uncertainty` **off**, but the 10-year is **5.076%**, gold **+1.50%**, and the Fed is expected to hike on 8-9 December - a hawkish-rate tape, not a growth scare.

## Breadth — 2026-12-01 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 891 |
| Above 20-DMA | 506 (56.79%) |
| Below 20-DMA | 385 (43.21%) |
| Above 50-DMA | 524 (58.81%) |
| Index ETFs above their own 20-DMA | 5 of 5 (100.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 493 advancing / 396 declining / 2 unchanged (A/D ratio 1.245) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **891 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-17 | 169 | 719 | 1 | -550 | -1151 | -51.48 |
| 2026-11-18 | 387 | 499 | 3 | -112 | -1263 | -74.09 |
| 2026-11-19 | 79 | 807 | 3 | -728 | -1991 | -160.19 |
| 2026-11-20 | 174 | 712 | 4 | -538 | -2529 | -266.98 |
| 2026-11-23 | 755 | 132 | 4 | +623 | -1906 | -277.36 |
| 2026-11-24 | 577 | 310 | 4 | +267 | -1639 | -256.77 |
| 2026-11-25 | 680 | 204 | 7 | +476 | -1163 | -174.43 |
| 2026-11-27 | 735 | 153 | 3 | +582 | -581 | -75.24 |
| 2026-11-30 | 384 | 503 | 4 | -119 | -700 | 31.99 |
| 2026-12-01 | 493 | 396 | 2 | +97 | -603 | 122.96 |

**A/D ratio 1.245 today** (493 advancing / 396 declining). Over the last 10 sessions the net advances total **-2** and the ADL slope is **+122.96 net advances per session** (10-session A/D ratio 1.0). The ADL is cumulative from 2026-09-04, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (261 sessions, 2025-11-17 → 2026-12-01). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 56.79% | — | — |
| `breadth_pctile_1y` | 51.0 | — | NORMAL |
| `breadth_pct_50dma` | 58.81% | — | — |
| `breadth_pctile_1y_50dma` | 55.9 | — | NORMAL |
| `index_etfs_above_20dma` | 5 of 5 | 100.0 | ABOVE_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -43.21 pp | NARROW | 10.0 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-11-24 | +36.03 |
| 2026-11-25 | +44.00 |
| 2026-11-27 | +34.55 |
| 2026-11-30 | +13.76 |
| 2026-12-01 | -43.21 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 275.52 | 273.41 | 276.52 | -0.36% | -0.22 |
| QQQ | 670.01 | 661.34 | 703.04 | -4.70% | -2.86 |
| QQQE | 114.82 | 113.03 | 117.06 | -1.92% | -1.44 |
| RSP | 218.59 | 217.41 | 215.15 | +1.60% | 1.54 |
| SPY | 739.05 | 736.48 | 755.94 | -2.23% | -2.06 |

## Live tape — 2026-12-02

**One moment, one source.** Every price below is the **13:55-stamped 5-minute bar** of 2026-12-02 - the last **completed** bar at the 14:00:00 ET fire clock - read from the Yahoo chart API. The platform blocked this fire for **61 minutes** before the first tool call, so the live print at 14:00:00 ET was no longer the latest print when the turn ran; the tape is therefore **reconstructed at the fire clock**, not captured live. These are intraday prints of a session still in progress, not settled closes. Day ranges and volumes run **to 13:55 ET only**.

| Instrument | Role | Last | Chg % | Range to 13:55 ET (low - high) | Volume to 13:55 |
|---|---|---|---|---|---|
| SPY | S&P 500 | 739.47 | +0.04% | 736.75 - 741.32 | 105,012,611 |
| QQQ | Nasdaq-100 | 667.23 | -0.41% | 662.01 - 669.61 | 197,078,348 |
| RSP | S&P 500 equal-weight | 219.88 | +0.57% | 218.81 - 220.58 | 6,724,996 |
| QQQE | Nasdaq-100 equal-weight | 115.00 | +0.17% | 114.30 - 115.20 | 139,885 |
| IWM | Russell 2000 | 276.79 | +0.45% | 274.75 - 277.55 | 9,744,692 |
| DIA | Dow Jones | 512.85 | +0.71% | 510.05 - 514.18 | 1,101,817 |
| | | | | | |
| SMH | VanEck Semiconductor | 458.00 | -1.96% | 449.32 - 462.40 | 16,834,137 |
| XLK | Technology | 164.32 | -0.75% | 162.34 - 164.95 | 6,897,450 |
| XLC | Communication services | 110.52 | -0.34% | 109.91 - 111.35 | 2,180,386 |
| XLE | Energy | 63.82 | +1.12% | 63.52 - 64.24 | 15,114,175 |
| XLI | Industrials | 170.77 | +0.44% | 169.75 - 172.24 | 7,849,793 |
| XLY | Consumer discretionary | 121.42 | +0.00% | 120.80 - 121.82 | 5,339,802 |
| XLRE | Real estate | 43.71 | +0.30% | 43.52 - 43.90 | 8,165,631 |
| XLF | Financials | 57.31 | +0.85% | 56.94 - 57.56 | 15,410,765 |
| XLB | Materials | 51.58 | -0.20% | 51.46 - 52.05 | 5,645,712 |
| XLU | Utilities | 44.62 | +1.69% | 43.97 - 44.65 | 12,205,687 |
| XLV | Health care | 183.64 | +1.58% | 181.91 - 184.95 | 8,107,176 |
| XLP | Consumer staples | 91.89 | +1.50% | 90.75 - 91.91 | 10,463,891 |
| XBI | SPDR S&P Biotech | 163.01 | +1.65% | 160.56 - 164.05 | 4,307,752 |
| | | | | | |
| ^GSPC | S&P 500 index | 7,408.94 | +0.05% | 7,381.75 - 7,427.36 | 1,378,936,787 |
| ^IXIC | Nasdaq Composite | 24,702.22 | -0.39% | 24,553.96 - 24,771.30 | 3,801,084,581 |
| ^DJI | Dow Jones Industrial Average | 51,294.49 | +0.68% | 50,952.09 - 51,429.33 | 264,949,867 |
| ^RUT | Russell 2000 index | 2,781.50 | +0.56% | 2,765.11 - 2,786.70 | 0 |
| | | | | | |
| GOOGL | Alphabet | 292.45 | -2.50% | 290.80 - 299.93 | 23,353,631 |
| NVDA | Nvidia | 152.43 | -2.69% | 149.22 - 153.27 | 714,816,167 |
| MU | Micron | 731.14 | -0.12% | 712.92 - 759.72 | 63,447,833 |
| AVGO | Broadcom | 341.13 | -0.36% | 334.93 - 343.88 | 8,722,614 |
| TSLA | Tesla | 424.45 | -0.12% | 415.48 - 425.56 | 62,585,111 |
| INTC | Intel | 61.06 | -2.33% | 58.82 - 61.74 | 86,759,930 |
| AAPL | Apple | 351.34 | +0.04% | 349.46 - 352.30 | 11,775,984 |
| MSFT | Microsoft | 474.10 | -0.31% | 468.07 - 476.18 | 22,717,924 |
| AMZN | Amazon | 261.33 | -0.46% | 260.89 - 267.00 | 39,230,886 |
| META | Meta Platforms | 643.03 | -0.78% | 637.71 - 655.75 | 10,324,319 |

**The tape in one line: the equal-weight market is leading and the megacap complex is being sold - the exact inverse of the settled layer underneath it.** The S&P 500 is **flat (+0.04%)** at 739.47 and the Dow is **+0.71%**, while the equal-weight S&P 500 (RSP) is **+0.57%** and the Russell 2000 (IWM) **+0.45%** - the equal-weight index beats the cap-weighted one by **0.53 pp**. The Nasdaq Composite is **-0.39%** and the Nasdaq-100 (QQQ) **-0.41%**, with the semiconductor ETF (SMH) at **-1.96%**. The leadership is not narrow at all today - it is the megacaps that are being left behind.

**Defensives carried the tape and the chip complex sold off.** Health care **+1.58%**, utilities **+1.69%**, consumer staples **+1.50%**, energy **+1.12%**, financials **+0.85%** and biotech (XBI) **+1.65%**, against technology **-0.75%** and communication services **-0.34%**. In the mega-cap names: **GOOGL -2.50%**, **NVDA -2.69%**, **INTC -2.33%**, while AAPL, MSFT, AMZN and META are all within a percent of flat. This is a rotation out of AI and into defensives, not a market-wide risk-off.

**Cross-asset and overnight** (the same Yahoo 5-minute feed, the same 13:55 stamp):

| Instrument | Level | Chg |
|---|---|---|
| Nikkei 225 | 60,632.73 | +0.06% |
| Hang Seng | 22,663.35 | +0.50% |
| Shanghai Composite | 3,667.76 | +0.14% |
| FTSE 100 | 10,924.10 | +1.20% |
| DAX | 25,801.24 | +0.87% |
| S&P 500 future (live) | 7,419.75 | +0.39% |
| US 10-year yield | 5.076 | +0.44% |
| US Dollar Index (DXY) | 104.85 | +0.17% |
| WTI crude | 86.860 | +0.21% |
| Gold | 3,680.60 | +1.50% |
| Bitcoin | 59,339.42 | -1.22% |

**The rates-and-gold signature is the tell.** Europe was strong (**FTSE +1.20%, **DAX +0.87%**) while Asia was flat (**Nikkei +0.06%, **Hang Seng +0.50%**, **Shanghai +0.14%**). The US 10-year yield sat at **5.076%** (still above 5%), gold was **+1.50%** at 3,681, WTI **+0.21%**, the dollar **++0.17%** and Bitcoin **-1.22%**. Volatility fell and gold rose into a 10-year above 5% with the Fed expected to hike on 8-9 December - that is a hawkish-rate tape, not a growth scare. The S&P 500 future print (7,419.75, +0.39%) is a live futures quote, not a settlement, so it is context only.

## Volatility — single pair, live

**One pair, one source, one moment: VIX 18.63 / VIX3M 20.54, quoted 2026-12-02 14:00:00 ET** (the close of the 13:55-stamped bar) - both symbols read from the **same** 5-minute bar, the last completed bar at the 14:00:00 ET fire clock. This is the single volatility reading used everywhere in this document.

| | Value | Prior close (2026-12-01) | Change |
|---|---|---|---|
| **VIX** | **18.63** | 19.25 | -3.22% |
| **VIX3M** | **20.54** | 20.77 | -1.11% |
| **VIX / VIX3M** | **0.9070** | - | front month **1.91 points below** the 3-month - normal, non-inverted term structure |

**The ratio is 0.9070, so `uncertainty` is OFF** - the front month sits 1.91 points below the three-month, the same non-inverted shape as the last two fires. Both legs fell on the session (**VIX -3.22%**, **VIX3M -1.11%**), so the near-term event premium keeps compressing even as the chip complex sells off and the 10-year holds above 5%. Two honest caveats on this pair: it is a **fallback** (the Cboe delayed-quote CDN, this routine's primary volatility source, answered **HTTP 403** from this egress, so the Yahoo chart-API fallback served it), and it is a **reconstruction** - the platform blocked this fire for 61 minutes, so the 13:55 bar is the print that existed at the fire clock rather than the live print at the time the artifact was written. The `source` string in `_regime-intraday.json` names both facts.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The NARROW divergence is one session old and rests on three 20-DMA crossings.** The spread flipped from **+13.76 pp** on 2026-11-30 to **-43.21 pp** on 2026-12-01 because the index leg went from **2 of 5** to **5 of 5** index ETFs above their own 20-DMA - SPY, QQQ and IWM all crossed up on 2026-12-01 (SPY +0.84%, QQQ +1.80%, IWM +0.70%, against RSP +0.41%). The universe's own breadth moved only 53.76% to 56.79%. That is the NARROW band in the textbook: the cap-weighted index is carried by its biggest names while the average large cap is not participating, and it is a one-session-old reading.
- **The universe drifted again, and it re-anchors history.** **891 names** today against **888** in the 2026-12-01 fire (the filter is unchanged: NYSE/NASDAQ/AMEX, market cap > $10B, applied to the latest `valuation` row). Today's rebuild of the **2026-11-30** session reads **53.76%** and **384 / 503 / 4** with divergence **+13.76 pp**, against the previous fire's published **53.49%** and **380 / 504 / 4** at **+13.49 pp** for that same session. Published as-is, not reconciled away.
- **The participation trend is a recovery, not new breadth.** The 10-session net advances are **-2** - essentially flat - while the ADL slope is **+122.96 net advances per session**. The two are not in conflict: the ADL is a level cumulative from **2026-09-04** (now **-603**) and it bottomed at -2,529 on 2026-11-20 before recovering. A steep positive slope off a crash low is repair, not expansion - today's own tally is **493 advancing / 396 declining / 2 unchanged**, ratio **1.245**.
- **The volatility pair is a fallback and a reconstruction.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) for every User-Agent from this egress, and the platform blocked this fire for 61 minutes before the first tool call, so the pair comes from the Yahoo 5-minute bar pinned to the fire clock rather than from a live venue print. Both facts are disclosed rather than smoothed over.
- **QQQE is far too thin to carry the index leg.** Its volume to 13:55 ET is **139,885** shares against QQQ's **197,078,348** - a factor of **1,409**. Its **+0.17%** is not the same signal as QQQ's **-0.41%**, and it is one of the five names counted in the divergence's index leg. The equal-weight reads in this document are RSP and IWM.
- **The settled layer and the live tape disagree about leadership, and they are different sessions.** The settled 2026-12-01 session was a Nasdaq-led rip (QQQ +1.80% against RSP +0.41%); today's 2026-12-02 tape is the opposite rotation (RSP +0.57% against SPY +0.04%, QQQ -0.41%). No live advance/decline figure is published for 2026-12-02 - none was computed, and the RSP-versus-SPY spread is not a tally.
- **Gold +1.50% with VIX -3.22% and the 10-year at 5.076% is a hawkish-rate tape, not a risk-off tape.** The equity index is flat, the defensive sectors are bid, and the front month of the VIX is below the three-month. Do not read the volatility crush as an all-clear on the rate path.

## Method, source health & caveats

### Method

- **Two layers, never blended.** The breadth, advance/decline, percentile and index-positioning layers describe the **settled 2026-12-01** session from shibui (T+1, so the newest ingested session is one session behind the 14:00:00 ET fire on 2026-12-02). The tape and the volatility pair are the **live 2026-12-02 session**, reconstructed at the fire clock from the 13:55-stamped bar. The front matter carries both dates (`data_date` / `live_date`) and no number in this artifact mixes the two.
- **The universe is the contract's, not a new one:** NYSE/NASDAQ/AMEX, market cap > $10B taken from the latest `valuation` row, **891 names**. It is not frozen - the count moves as valuation rows refresh (888 on the 2026-11-30 session, 891 on 2026-12-01). The advance/decline tally uses the **same** indicator-joined population as the breadth percentage, so 493 + 396 + 2 = 891, the published universe count.
- **Percentile windows.** The level percentiles are ranks against the trailing **261-session** distribution of the same series (2025-11-17 to 2026-12-01); the ADL window is 60 sessions and the ADL is cumulative from **2026-09-04** (a level, currently **-603**), with the published slope (**+122.96 net advances per session**) as the rate over 10 sessions.
- **`atr_extensions` is non-empty** - all five index ETFs are carried, read from the `ticker` key the SQL actually emits, so `late_cycle` is computable rather than vacuously false. Only RSP is above its own 50-DMA (**+1.60%**, ATR multiple 1.54); SPY sits **-2.23%** below its 50-DMA, QQQ **-4.70%**, QQQE **-1.92%** and IWM **-0.36%**, so `late_cycle` is genuinely false today.
- **One number per field, one source per field.** The tape, the cross-asset block and the volatility pair all come from the Yahoo chart API's 5-minute bars at the same 13:55 stamp; the breadth, A/D and index-ETF rows come from shibui; the day context comes from wire copy and contributes **no published number**. Where two feeds could serve the same field, one was chosen and named here.

### Source health

| Source | What it served | Status |
|---|---|---|
| shibui `stock_data_query` over the MCP-over-HTTP bridge | the settled breadth series, the A/D tally, the index-ETF positioning and the ETF 50-DMA extension rows (newest ingested session **2026-12-01**, T+1) | **ok** (lag disclosed, not blended) |
| Yahoo chart API, 5-minute bars | the live tape (33 instruments), the cross-asset block (11 instruments) and the volatility pair - all at the same 13:55-stamped bar | **ok** - *fire-clock reconstruction* |
| MCP availability probe (`probe_mcp.py`) | the catalog check - `catalog_ok total=138 finance_tools=0`, bridge packs `tradier, marketdata-app, market-recap` | **ok** |
| Cboe delayed-quote CDN | the primary volatility source (`_VIX.json` / `_VIX3M.json`) | **failed: HTTP 403 (Cloudflare)** - the Yahoo fallback served the pair |
| Wire copy (Reuters, Bloomberg, Dow Jones) | the day's context only - the AI/semiconductor pullback, Marvell's revenue outlook, Nvidia's China testimony and the 8-9 December Fed meeting | **ok** - no published number comes from it |

**Degraded sources: 2** - (1) the Cboe delayed-quote CDN, which answered HTTP 403 and was replaced by the Yahoo fallback for the volatility pair; (2) the **61-minute platform stall** that blocked this fire before the first tool call, which is why the live layer is a fire-clock reconstruction rather than a live capture. The reply's `errors:` equals this count.
