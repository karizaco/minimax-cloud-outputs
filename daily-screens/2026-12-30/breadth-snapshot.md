---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-30 14:00:00 ET"
data_date: "2026-12-29"
live_date: "2026-12-30"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 889 names"
vix_quote_time: "2026-12-30 14:00:00 ET (Yahoo chart API ^VIX/^VIX3M, one shared 5m bar stamped 13:55 ET and closed at the fire clock, pinned to the fire day - Cboe delayed-quote CDN 403 from this egress)"
vix_pair: "VIX 17.07 / VIX3M 19.34 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-30/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
status: degraded
run_status: on_time
---
_contract: breadth-artifact-v1 · data_date 2026-12-29 · universe 889 names · breadth 62.32% (pctile 70.5 · NORMAL) · divergence -17.68 pp (NARROW) · AD 348/530/11_

# Breadth & Regime Snapshot — Wednesday, 30 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth, intraday 14:00 ET · Cboe volatility feed 403, Yahoo fallback**
- **What changed since the previous artifact:** the settled breadth level slipped from 65.25% to **62.32%** and its 1-year percentile from 86.2 to **70.5** (band ABOVE_NORMAL -> **NORMAL**); the divergence flipped from -14.75 pp MATCHED to **-17.68 pp NARROW**; the universe moved 892 -> **889 names**; the settled A/D tally went 394/491 -> **348/530**.
- **The one number that carries the story:** the **divergence at -17.68 pp (NARROW)** - the index is now **2.68 pp past** the -15 pp line that separates MATCHED from NARROW.
- **The one deviation that changes how to read it:** the **Fed's December 8-9 FOMC minutes were released at 14:00:00 ET, the exact minute of this fire** - this tape is a post-release print, and the minutes' content was **not** sourced in this run. The volatility pair is also a **Yahoo fallback** (the Cboe CDN answered HTTP 403), quoted 2026-12-30 14:00:00 ET.
- **Where the long detail is:** the full 30-session series is in breadth-snapshot.csv; every metric with its provenance is in breadth-snapshot.json; the regime flags are in _regime-intraday.json.

Intraday read fired **2026-12-30 14:00:00 ET**. The settled breadth layer is the **2026-12-29** close (shibui is T+1 and today's bar has not landed yet); the tape and the volatility pair below are the **live 2026-12-30 session**, pulled at 14:04 ET. **The Fed's December 8-9 FOMC minutes were scheduled for release at 2:00 p.m. ET today - the exact minute of this fire - so this tape is a post-release print.** Source of record for the tape: the MCP bridge's market-recap (33 of 33 symbols agree with its own CNBC cross-check); for the volatility pair: the Yahoo chart API fallback, the Cboe CDN being HTTP 403 from this egress.

## TL;DR

- **Breadth cooled off its high and the percentile band slipped with it: **62.32%** of the 889 large caps closed 2026-12-29 above their own 20-DMA - the **70.5th percentile** of its own trailing 261 sessions (**NORMAL**, down from 65.25% / 86.2th percentile / ABOVE_NORMAL on the prior session) - with the 50-DMA split at 50.84% (percentile 29.9, NORMAL). The settled tally was **348 advancing / 530 declining / 11 unchanged**, ratio **0.657**, net **-182** - the weakest A/D in the run's 10-session window, though the 10-session net stays positive at **+1869** with an ADL slope of **+313.98 net advances per session**.
- **The divergence crossed the line and the band flipped: **-17.68 pp (NARROW, 43.7th percentile)**, from -14.75 pp (MATCHED) the prior session - the index is now measurably healthier than the average large cap, **2.68 pp past** the -15 pp line. **4 of 5** index ETFs sit above their own 20-DMA but only **3 of 5** above their own 50-DMA, and SPY is **-0.15%** from its own 50-DMA - the index's posture is the weak leg, not the average stock's.
- **The caveat that changes how to read it: the Fed minutes were released at 14:00:00 ET - the exact minute of this fire - and this tape is four minutes after that release.** Reuters had the S&P 500 down 0.64% at 12:03 p.m. ET and it is **-1.00%** at 14:04 ET, so the session weakened into the release; **this run did not source the minutes' content**, so the move is published without attribution. The settled breadth numbers describe 2026-12-29 and carry none of today's tape.

## Breadth — 2026-12-29 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 889 |
| Above 20-DMA | 554 (62.32%) |
| Below 20-DMA | 335 (37.68%) |
| Above 50-DMA | 452 (50.84%) |
| Index ETFs above their own 20-DMA | 4 of 5 (80.0%) |
| Index ETFs above their own 50-DMA | 3 of 5 (60.0%) |
| Advance/decline — settled session | 348 advancing / 530 declining / 11 unchanged (A/D ratio 0.657) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **889 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-15 | 174 | 714 | 1 | -540 | 54 | -199.11 |
| 2026-12-16 | 507 | 379 | 3 | +128 | 182 | -224.21 |
| 2026-12-17 | 724 | 163 | 2 | +561 | 743 | -194.92 |
| 2026-12-18 | 689 | 197 | 3 | +492 | 1235 | -120.66 |
| 2026-12-21 | 569 | 318 | 2 | +251 | 1486 | -47.97 |
| 2026-12-22 | 523 | 361 | 5 | +162 | 1648 | 34.98 |
| 2026-12-23 | 690 | 199 | 0 | +491 | 2139 | 148.87 |
| 2026-12-24 | 745 | 139 | 5 | +606 | 2745 | 238.99 |
| 2026-12-28 | 391 | 491 | 7 | -100 | 2645 | 303.32 |
| 2026-12-29 | 348 | 530 | 11 | -182 | 2463 | 313.98 |

**A/D ratio 0.657 today** (348 advancing / 530 declining). Over the last 10 sessions the net advances total **+1869** and the ADL slope is **+313.98 net advances per session** (10-session A/D ratio 1.535). The ADL is cumulative from 2026-10-02, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (261 sessions, 2025-12-15 → 2026-12-29). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 62.32% | — | — |
| `breadth_pctile_1y` | 70.5 | — | NORMAL |
| `breadth_pct_50dma` | 50.84% | — | — |
| `breadth_pctile_1y_50dma` | 29.9 | — | NORMAL |
| `index_etfs_above_20dma` | 4 of 5 | 68.2 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -17.68 pp | NARROW | 43.7 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-22 | -13.21 |
| 2026-12-23 | -26.57 |
| 2026-12-24 | -15.55 |
| 2026-12-28 | -14.76 |
| 2026-12-29 | -17.68 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 266.58 | 267.82 | 272.12 | -2.04% | -1.2 |
| QQQ | 674.72 | 659.24 | 671.15 | +0.53% | 0.29 |
| QQQE | 114.94 | 113.46 | 114.28 | +0.57% | 0.4 |
| RSP | 217.38 | 215.42 | 216.59 | +0.37% | 0.34 |
| SPY | 736.27 | 723.13 | 737.41 | -0.15% | -0.13 |

## Live tape — 2026-12-30

Live quotes at **2026-12-30 14:04 ET** (bridge market-recap get_quotes; every symbol carries an in-response cross-check against CNBC and **33 of 33 agree**, 0 disagreements). Every instrument carries market_state: open - these are mid-session prints, not settled closes. The volatility pair below is a separate, pinned print.

| Instrument | Role | Last | Chg % | Day range (low - high) |
|---|---|---|---|---|
| SPY | S&P 500 | 728.84 | -1.01% | 728.58 - 736.98 |
| QQQ | Nasdaq-100 | 667.81 | -1.02% | 667.49 - 677.92 |
| RSP | S&P 500 equal-weight | 215.43 | -0.90% | 215.23 - 217.67 |
| QQQE | Nasdaq-100 equal-weight | 114.03 | -0.80% | 114.00 - 115.47 |
| IWM | Russell 2000 | 262.26 | -1.62% | 262.04 - 266.83 |
| DIA | Dow Jones | 498.90 | -0.97% | 498.72 - 504.18 |
| SMH | VanEck Semiconductor | 436.56 | -1.68% | 436.27 - 447.67 |
| | | | | |
| ^GSPC | S&P 500 index | 7,319.28 | -1.00% | 7,316.97 - 7,401.70 |
| ^IXIC | Nasdaq Composite | 24,644.05 | -1.17% | 24,635.20 - 24,999.65 |
| ^DJI | Dow Jones Industrial Average | 49,965.09 | -0.97% | 49,939.51 - 50,495.69 |
| ^RUT | Russell 2000 index | 2,643.71 | -1.59% | 2,642.19 - 2,685.65 |

**Equal weight is ahead of cap weight on the tape - the opposite of the settled read.** **RSP -0.90% against SPY -1.01%** (+11 bp for equal weight) and **QQQE -0.80% against QQQ -1.02%** (+22 bp). The small-cap line is the laggard either way: **IWM -1.62%** against a **-1.00%** S&P 500.

**Sector rotation - 11 SPDR sectors plus biotech, live:**

| Sector ETF | Chg % |
|---|---|
| XLV Health Care | -0.44% |
| XLE Energy | -0.76% |
| XLI Industrials | -0.86% |
| XLY Cons. Discretionary | -0.86% |
| XLK Technology | -0.87% |
| XLF Financials | -0.87% |
| XLRE Real Estate | -1.05% |
| XLP Cons. Staples | -1.07% |
| XLU Utilities | -1.26% |
| XLB Materials | -1.27% |
| XLC Comm. Services | -1.51% |
| XBI Biotech | -1.51% |

**Every one of the 11 sectors is lower, and the dispersion is narrow.** Health Care is the best of them at **-0.44%** and Communication Services and Biotech the worst at **-1.51%** - a -1.07 pp spread across the group, which is what a broad, low-conviction de-risk looks like rather than a sector rotation. **Semiconductors are the weak leg of tech**: **SMH -1.68% against XLK -0.87%**, -81 bp below the sector they sit inside.

**The megacaps:**

| Name | Role | Last | Chg % |
|---|---|---|---|
| NVDA | Nvidia | 136.05 | -2.90% |
| META | Meta Platforms | 701.58 | -2.84% |
| MU | Micron | 698.50 | -1.94% |
| GOOGL | Alphabet | 280.75 | -1.68% |
| INTC | Intel | 56.55 | -1.65% |
| AAPL | Apple | 338.50 | -1.43% |
| AVGO | Broadcom | 392.70 | -1.33% |
| AMZN | Amazon | 270.96 | -1.11% |
| MSFT | Microsoft | 459.36 | -0.54% |
| TSLA | Tesla | 383.47 | -0.20% |

**Nvidia is the worst megacap at -2.90%**, and the damage is concentrated in the AI complex rather than spread evenly: Meta -2.84%, Micron -1.94%, Intel -1.65% and Broadcom -1.33% are all down more than the tape, while Microsoft is the outlier at -0.54% and Tesla is nearly flat at -0.20%. No catalyst was sourced in this run for the AI complex's weakness, so these are published as price facts only.

**Cross-asset tape** (bridge market_snapshot, as_of 2026-12-30T19:09:54.331Z):

| Instrument | Level | Chg |
|---|---|---|
| S&P 500 future | 7,392.250 | -0.84% |
| US 10-year yield | 5.062 | -0.04% |
| US dollar index | 106.942 | +0.13% |
| WTI crude | 76.980 | -2.47% |
| Gold | 3,528.600 | -1.00% |
| Bitcoin | 48,243.320 | +0.44% |

Asia was firm overnight against the US close - **Nikkei +0.50%**, **Hang Seng +1.52%**, **Shanghai +0.84%** - and the S&P 500 future is **-0.84%**, in line with the cash index. Crude is the outlier on the downside at **-2.47%** while the dollar is *+0.13%** and the 10-year yield sits at **5.062%**.

**Widest movers on the US screen** (this screen carries no market-cap floor): gainers **RGC** +14.38%, **AVPT** +14.37%, **BB** +12.05%, **RBRK** +10.41%; losers **MAAS** -12.23%, **AGLT** -10.88%, **USAR** -9.83%, **PLBL** -8.67%.

**Software and security rallied against the chip complex on the same tape** - **AVPT +14.37%**, **RBRK +10.41%**, **S +9.13%**, **NTSK +7.93%**, **OKTA +6.34%** - while **SMH** printed -1.68%. The bitcoin miners fell hard with the rest of the risk complex (**HUT -7.74%**, **WULF -7.45%**, **CIFR -7.23%**) even though bitcoin itself was up +0.44%. No catalyst was sourced for either leg, so both are published as price facts only.

## Volatility — single pair, live

| Volatility | Value |
|---|---|
| vix | 17.07 |
| vix3m | 19.34 |
| VIX / VIX3M ratio | 0.883 |
| Quote time | 2026-12-30 14:00:00 ET |
| Prior close | VIX 15.55 (+9.77%), VIX3M 18.45 (+4.82%) |
| Print mode | pinned print - the last COMPLETED 5-minute bar at the 14:00:00 ET fire clock (stamped 13:55 ET, closed 14:00:00 ET); the run itself was ON TIME (stall_min 0), so this is the fire-clock print, not a delayed replay |
| Source | Yahoo chart API (^VIX / ^VIX3M) - FALLBACK: the Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress; both symbols read from the SAME 5-minute bar stamped 13:55 ET that closed at 14:00:00 ET, pinned to the fire day and the fire clock, and cross-checked against the same series' 1-minute bars |

One pair, used everywhere in this document. **VIX/VIX3M = 0.883 is below 1.0**, so the regime's uncertainty flag is false - the front end of the curve is not inverted. Both symbols were read from the **same** 5-minute bar (a pair that mixes two moments is not a pair): the bar stamped 13:55 ET, closed 14:00:00 ET - the last **closed** bar at the 14:00:00 ET fire clock. The Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress, so this is the Yahoo chart API fallback; the bridge's own market-recap carried ^VIX at 17.04 and ^VIX3M at 19.34 (as_of 13:55:46 ET) - the same moment, agreeing to 0.2% on VIX and to the cent on VIX3M. The pair was also cross-checked against the same series' 1-minute bars, whose last bar at or before the fire clock reads 17.07 / 19.34.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **Fed minutes land at 14:00:00 ET - the exact minute of this fire.** The December 8-9 FOMC minutes were scheduled for release at 2:00 p.m. ET on Wednesday 30 December, and this tape was pulled at 14:04 ET, four minutes **after** the release. Reuters had the S&P 500 down 0.64% at 12:03 p.m. ET and it is **-1.00%** at 14:04 ET, so the session weakened into and through the release - but **this run did not source the minutes' content**, so no attribution is made here. Read the live tape as a post-release print, not a pre-event one.
- **vix / vix3m** - the Cboe delayed-quote CDN is **HTTP 403** from this egress, so the pair is the Yahoo 5-minute fallback, pinned to the fire clock: the bar stamped 13:55 ET, closed **2026-12-30 14:00:00 ET**. VIX is up **+9.77%** on the session - a genuine vol bid into the minutes.
- **NVDA -2.90%** - the worst megacap on the tape and the proximate cause of the AI complex's weakness (Meta -2.84%, Micron -1.94%, Intel -1.65%). Published as a price fact; no catalyst was sourced in this run.
- **SPY** - the index positioning table (close, 20-DMA, 50-DMA, ATR multiple) is read from the **settled 2026-12-29** series, while the tape above is the live 2026-12-30 session. The two are never blended into one number.
- **Universe drift** - the large-cap universe moved **892 -> 889 names** against yesterday's artifact. The $10B market-cap floor rides the latest valuation row, so the count is not frozen; the day-over-day comparison in this file compares two different populations.
- **RSP vs SPY** - the settled breadth divergence is **-17.68 pp (NARROW)**, i.e. the index is healthier than the average large cap, while the live tape has equal weight **+11 bp ahead** of cap weight. Both are true on their own session and neither is blended into the other.

## Method, source health & caveats

- **Settled layer - shibui via the MCP-over-HTTP bridge** (all queries ok): NYSE/NASDAQ/AMEX, market cap > $10B, **889 names** on the **2026-12-29** settled session. The universe is **not frozen** - the $10B floor rides the latest valuation row, so the count moves as those rows refresh (892 names in yesterday's artifact). Breadth, the 50-DMA split, the index-ETF split, the advance/decline tally and the ADL all come from one indicator-joined population, so advancing + declining + unchanged = 889.
- **Percentile window:** 261 settled sessions, 2025-12-15 -> 2026-12-29. The percentile is expanding - each session is ranked against every session before it in the window.
- **Partial holiday session excluded (in-run repair):** shibui carries a **562-quote partial bar for 2026-12-25** (NYSE was shut) against ~10,380 on every real session. A partial bar is not a session - it poisons the percentile population and leaves a null divergence that crashes the renderer. The fetched helper was patched in-run to drop sessions whose joined large-cap count falls below half the series median; the dropped session is disclosed here rather than silently dropped.
- **Volatility source:** Cboe delayed-quote CDN (_VIX.json / _VIX3M.json) - **failed, HTTP 403** (Cloudflare interstitial) from this egress. Fallback: Yahoo chart API, ^VIX and ^VIX3M from the same 5-minute bar pinned to the fire day and the fire clock. Independently corroborated by the bridge's market-recap (^VIX 17.04, ^VIX3M 19.34 at 13:55:46 ET). **This is the one degraded source in this run (degraded_sources: 1).**
- **Live tape source:** the MCP-over-HTTP bridge's market-recap - get_quotes (23 ETF/index symbols plus 10 megacaps; **33 of 33 agree** with the bridge's own CNBC cross-check, 0 disagreements) and market_snapshot (cross-asset, Asia). Timestamps 2026-12-30 19:04 UTC = **14:04 ET**, market_state: open. Index levels are published as the cash index and the ETF proxies; the CNBC cash print is not comparable with the ETF closes, so the ETF print is the tape of record.
- **Settled vs live:** data_date **2026-12-29** - the newest session shibui has settled; today's 2026-12-30 bar has not landed yet (shibui is T+1). live_date **2026-12-30**. The two layers are published in separate sections and are never blended.
- **Regime payload:** _regime-intraday.json, flat schema v2, all eight keys present. atr_extensions carries all five index ETFs (SPY -0.15%, RSP +0.37%, QQQ +0.53%, QQQE +0.57%, IWM -2.04% from their own 50-DMAs) - an empty map there would mean late_cycle could never fire, so it is asserted non-empty before publication.
- **End-of-day counterpart:** daily-screens/2026-12-30/breadth.md (cron #09, 18:30 ET) is the settled read of the SAME session. Its VIX quote time and breadth universe will differ from this intraday read by construction - the two are meant to disagree.
