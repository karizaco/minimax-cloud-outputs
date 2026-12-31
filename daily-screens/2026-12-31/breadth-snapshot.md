---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-31 14:00:01 ET"
data_date: "2026-12-30"
live_date: "2026-12-31"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 884 names"
vix_quote_time: "2026-12-31 13:45:00 ET (Yahoo chart API ^VIX/^VIX3M, one shared 1-minute bar stamped 13:45 ET and closed 13:46 ET, pinned to the fire day and the fire clock - Cboe delayed-quote CDN 403 from this egress)"
vix_pair: "VIX 18.68 / VIX3M 20.15 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-31/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-30 · universe 884 names · breadth 49.32% (pctile 33.6 · NORMAL) · divergence -30.68 pp (NARROW) · AD 141/741/2_

# Breadth & Regime Snapshot — Thursday, 31 December 2026 (intraday, cron #10)

**DEGRADED 1 - US large-cap breadth, intraday 14:00 ET - Cboe volatility feed 403, Yahoo fallback**
- **What changed since the previous artifact:** the settled breadth level broke below half - **49.32%** from **62.32%** - and its 1-year percentile fell from **70.5** to **33.6**; the divergence widened from **-17.68 pp** to **-30.68 pp** (NARROW); the settled A/D tally went **141/741/2** from **348/530/11**; the universe moved 889 -> **884 names**.
- **The one number that carries the story:** the **divergence at -30.68 pp (NARROW)** - **15.68 pp past** the -15 pp line that separates MATCHED from NARROW, and the widest reading in the 5-session window. The index is healthy while the average large cap is not.
- **The one deviation that changes how to read it:** the **volatility pair is a Yahoo fallback** (the Cboe delayed-quote CDN answered **HTTP 403**), quoted **2026-12-31 13:45:00 ET**; and the tape was pulled at **14:01-14:07 ET**, so it is a live mid-session print, not a settled close.
- **Where the long detail is:** the full 30-session series is in breadth-snapshot.csv; every metric with its provenance is in breadth-snapshot.json; the regime flags are in _regime-intraday.json.

## TL;DR

- **Breadth broke below half.** **49.32%** of the **884 names** in the universe were above their own 20-DMA on the **2026-12-30** settled session, down from **62.32%** the session before; the 1-year percentile fell **70.5 -> 33.6** (band NORMAL, but the level is now the lower half of its own year). The 50-DMA split is weaker still: **44.12%** (percentile **22.9**).
- **The divergence is the story: -30.68 pp (NARROW)**, widened from **-17.68 pp** and **15.68 pp past** the -15 pp line. **4 of 5 index ETFs sit above their own 20-DMA while fewer than half the large caps do** - the cap-weighted index is carried by its biggest names and the average stock is not participating. The settled A/D tally reads **141 advancing / 741 declining** (ratio **0.19**, net **-600**) - the 10-session ADL slope is still positive at **+232.42 net advances per session**, so this is a sharp one-session deterioration, not yet a trend break.
- **The caveat that changes how to read it:** the tape is a **fourth straight down day** for the index with **every one of the 11 sectors lower** and **oil +5.5%** on Iran-strike reports - so today's live tape and yesterday's settled breadth are **describing the same de-risking**, and the volatility pair is a **Yahoo fallback** (Cboe CDN HTTP 403), not the Cboe print.

## Breadth — 2026-12-30 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 884 |
| Above 20-DMA | 436 (49.32%) |
| Below 20-DMA | 448 (50.68%) |
| Above 50-DMA | 390 (44.12%) |
| Index ETFs above their own 20-DMA | 4 of 5 (80.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 141 advancing / 741 declining / 2 unchanged (A/D ratio 0.19) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **884 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-16 | 505 | 376 | 3 | +129 | -24 | -222.78 |
| 2026-12-17 | 719 | 163 | 2 | +556 | 532 | -193.79 |
| 2026-12-18 | 687 | 194 | 3 | +493 | 1025 | -119.81 |
| 2026-12-21 | 564 | 318 | 2 | +246 | 1271 | -47.7 |
| 2026-12-22 | 521 | 358 | 5 | +163 | 1434 | 34.9 |
| 2026-12-23 | 687 | 197 | 0 | +490 | 1924 | 148.32 |
| 2026-12-24 | 741 | 138 | 5 | +603 | 2527 | 238.14 |
| 2026-12-28 | 389 | 488 | 7 | -99 | 2428 | 302.11 |
| 2026-12-29 | 347 | 526 | 11 | -179 | 2249 | 312.83 |
| 2026-12-30 | 141 | 741 | 2 | -600 | 1649 | 232.42 |

**A/D ratio 0.19 today** (141 advancing / 741 declining). Over the last 10 sessions the net advances total **+1802** and the ADL slope is **+232.42 net advances per session** (10-session A/D ratio 1.515). The ADL is cumulative from 2026-10-05, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (262 sessions, 2025-12-15 → 2026-12-30). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 49.32% | — | — |
| `breadth_pctile_1y` | 33.6 | — | NORMAL |
| `breadth_pct_50dma` | 44.12% | — | — |
| `breadth_pctile_1y_50dma` | 22.9 | — | NORMAL |
| `index_etfs_above_20dma` | 4 of 5 | 68.3 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -30.68 pp | NARROW | 32.8 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-23 | -26.72 |
| 2026-12-24 | -15.63 |
| 2026-12-28 | -14.73 |
| 2026-12-29 | -17.67 |
| 2026-12-30 | -30.68 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 262.45 | 267.16 | 271.94 | -3.49% | -2.05 |
| QQQ | 669.63 | 659.22 | 670.18 | -0.08% | -0.05 |
| QQQE | 114.11 | 113.43 | 114.21 | -0.08% | -0.06 |
| RSP | 215.38 | 215.26 | 216.63 | -0.58% | -0.54 |
| SPY | 729.61 | 722.66 | 736.67 | -0.96% | -0.82 |

## Live tape — 2026-12-31

Live quotes at **2026-12-31 14:01-14:07 ET** (bridge market-recap get_quotes; every symbol carries an in-response cross-check against CNBC and **50 of 52 agree**, 0 disagreements; **^VIX3M** and **QBTB** have no CNBC second source). Every instrument carries market_state: open - these are mid-session prints, not settled closes. The volatility pair below is a separate, pinned print.

| Instrument | Role | Last | Chg % | Day range (low - high) |
|---|---|---|---|---|
| SPY | S&P 500 | 720.78 | -1.21% | 718.71 - 729.18 |
| QQQ | Nasdaq-100 | 659.34 | -1.54% | 656.97 - 669.53 |
| RSP | S&P 500 equal-weight | 212.69 | -1.25% | 212.19 - 215.10 |
| QQQE | Nasdaq-100 equal-weight | 112.30 | -1.59% | 112.00 - 114.00 |
| IWM | Russell 2000 | 258.95 | -1.33% | 258.08 - 262.24 |
| DIA | Dow Jones | 493.03 | -1.16% | 491.67 - 497.64 |
| SMH | VanEck Semiconductor | 428.52 | -1.97% | 427.43 - 437.60 |
| ^GSPC | S&P 500 index | 7,237.87 | -1.28% | 7,217.92 - 7,322.60 |
| ^IXIC | Nasdaq Composite | 24,364.87 | -1.48% | 24,283.20 - 24,704.32 |
| ^DJI | Dow Jones Industrial Average | 49,374.92 | -1.18% | 49,236.86 - 49,843.87 |
| ^RUT | Russell 2000 index | 2,606.13 | -1.48% | 2,600.33 - 2,638.35 |

**Cap weight is ahead of equal weight on the tape - the same shape as the settled read.** **RSP -1.25% against SPY -1.21%** (-4 bp for equal weight) and **QQQE -1.59% against QQQ -1.54%** (-5 bp). IWM is **-1.33%**. The live tape and the settled divergence now point the same way.

**Sector rotation - 11 SPDR sectors plus biotech, live:**

| Sector ETF | Chg % |
|---|---|
| XLK Technology | -1.79% |
| XLC Comm. Services | -1.16% |
| XLRE Real Estate | -1.29% |
| XLY Cons. Discretionary | -1.19% |
| XLB Materials | -0.43% |
| XLU Utilities | -0.90% |
| XLV Health Care | -0.84% |
| XLF Financials | -1.04% |
| XLP Cons. Staples | -0.52% |
| XLE Energy | -0.10% |
| XBI Biotech | -1.06% |

**All 11 sectors are lower.** Energy is the best of them at **-0.10%** and Technology the worst at **-1.79%** - a 1.69 pp spread. **Semiconductors are the weak leg of tech: SMH -1.97% against XLK -1.79%**, -18 bp below the sector they sit inside.

**The megacaps:**

| Name | Role | Last | Chg % | Volume |
|---|---|---|---|---|
| NVDA | Nvidia | 134.22 | -1.79% | 81,146,340.00 |
| MSFT | Microsoft | 455.08 | -1.53% | 5,398,844.00 |
| AVGO | Broadcom | 386.79 | -1.75% | 6,166,879.00 |
| AMD | Advanced Micro Devices | 462.64 | -2.20% | 8,118,040.00 |
| MU | Micron | 679.33 | -2.71% | 16,494,756.00 |
| INTC | Intel | 55.00 | -2.78% | 27,054,124.00 |
| META | Meta Platforms | 696.47 | -1.24% | 4,250,724.00 |
| AMZN | Amazon | 268.64 | -1.18% | 10,732,434.00 |
| GOOGL | Alphabet | 279.06 | -1.06% | 8,929,926.00 |
| AAPL | Apple | 336.43 | -1.04% | 10,347,016.00 |
| TSLA | Tesla | 387.02 | -0.13% | 13,832,406.00 |
| TSM | Taiwan Semiconductor | 337.77 | -1.06% | 4,574,019.00 |

**Intel -2.78% and Micron -2.71%** are the worst megacaps on the tape, with AMD -2.20% behind them - the damage is concentrated in memory and semis rather than spread evenly. **Apple -1.04%** is the mildest of the megacaps and **Tesla -0.13%** is essentially flat. No catalyst was sourced in this run for the semiconductor weakness, so these are published as price facts only.

**What moved the tape - sourced catalysts:**

| Name | Last | Chg % | Volume | Sourced reason |
|---|---|---|---|---|
| TGB Trekor Metals | 7.18 | +24.09% | 18,591,864 | US refined-copper tariff |
| FCX Freeport-McMoRan | 56.53 | +12.99% | 29,153,693 | US refined-copper tariff |
| HBM Hudbay Minerals | 20.37 | +12.67% | 7,457,075 | US refined-copper tariff |
| SCCO Southern Copper | 147.15 | +5.40% | 1,490,469 | US refined-copper tariff |
| FTAI FTAI Aviation | 179.00 | -7.41% | 693,880 | jet-fuel cost on the oil spike |
| NCLH Norwegian Cruise | 16.95 | -5.65% | 10,054,284 | fuel cost on the oil spike |
| CCL Carnival | 28.77 | -4.81% | 8,591,063 | fuel cost on the oil spike |
| UAL United Airlines | 105.31 | -4.21% | 2,173,717 | fuel cost on the oil spike |
| AAL American Airlines | 11.91 | -3.68% | 27,454,303 | fuel cost on the oil spike |
| SNAP Snap | 5.54 | -6.19% | 17,080,929 | $350M child-safety settlement |
| ANT Anthropic | 144.04 | -6.08% | 78,624,042 | security pivot, SpaceX access dispute |
| RGTI Rigetti Computing | 9.83 | -6.11% | 10,172,485 | no catalyst sourced |

**Two sourced catalysts dominate the tape and they pull in opposite directions.** (1) **The copper complex ripped**: Trump signed a Section 232 proclamation on **30 December** imposing a **15% tariff on refined copper imports from 1 January 2027** (doubling to 30% on 1 January 2028) - **TGB +23.92%**, **FCX +12.69%**, **HBM +12.31%**, **SCCO +5.09%**. (2) **Oil spiked +5.5% to $80.56** (WTI) on a New York Times report that Trump is seriously considering new strikes on Iran, and the fuel-exposed travel names were sold - **NCLH -5.98%**, **CCL -4.81%**, **UAL -4.21%**, **AAL -3.68%**, **FTAI -7.41%** - while the energy producers barely moved (**COP +0.34%**, **EOG -0.15%**, **APA -0.84%**). Also sourced: **SNAP -6.10%** on a ~**$350M** child-safety settlement over eight years, and **ANT -5.98%** after Anthropic's CEO redirected resources to security amid a SpaceX access dispute.

**Cross-asset, from the bridge's market_snapshot:**

| Instrument | Level | Chg % |
|---|---|---|
| ES=F S&P 500 e-mini | 7,285.000 | -1.44% |
| CL=F WTI crude | 80.560 | +5.50% |
| GC=F Gold | 3,590.800 | +1.62% |
| ^TNX US 10-year yield (%) | 5.204 | +2.93% |
| BTC-USD Bitcoin | 49,067.180 | -1.75% |
| ^N225 Nikkei 225 | 61,060.460 | +0.50% |
| ^HSI Hang Seng | 22,773.480 | +1.23% |
| 000001.SS Shanghai Composite | 3,610.972 | +1.36% |
| ^FTSE FTSE 100 | 10,960.290 | +0.11% |
| ^GDAXI DAX | 26,585.060 | +0.35% |

**The 10-year yield rose to 5.204%** (the bridge prints the level in percent) and **gold +1.62%** - a rate-and-hedge bid, with the equity tape down alongside. Asian markets were **up** (Nikkei +0.50%, Hang Seng +1.23%, Shanghai +1.36%), so the selling is a US-session de-risking rather than a global one. Reuters reported the S&P 500 on course for a **fourth straight monthly decline** - the first such run since the index launched in 1957 - and for its weakest year since 2022, with the Fed having raised rates twice this year and signalling more hikes in 2027.

## Volatility — single pair, live

**One pair, used everywhere in this document: VIX 18.68 / VIX3M 20.15.**

| Metric | Value |
|---|---|
| VIX | 18.68 |
| VIX3M | 20.15 |
| VIX / VIX3M ratio | 0.927 |
| Quote time | 2026-12-31 13:45:00 ET |
| VIX session change | +11.00% (prev close 16.82) |
| VIX3M session change | +5.39% (prev close 19.12) |
| Source | Yahoo chart API ^VIX / ^VIX3M (Cboe CDN fallback) |
| Cross-check | bridge market-recap ^VIX / ^VIX3M and the Yahoo 5-minute grid - all three agree to within a cent |
| Print type | live print - the print that existed at the 14:00:01 ET fire clock |

**The volatility bid is real and it is the day's clearest risk signal: VIX is **+11.00%** on the session at 18.68** against a 16.82 prior close.** The term structure is still in **contango** - VIX3M at 20.15 sits **1.47 points above** the front month - so the **VIX/VIX3M ratio of 0.927 stays below 1.0** and the regime's `uncertainty` flag remains **false**. That flag is a term-structure rule, not a stress gauge: it is telling you the front month is not pricing an inverted curve, **not** that volatility is comfortable.

**The pair is a Yahoo fallback and it was read from one shared bar.** The Cboe delayed-quote CDN (cdn.cboe.com/api/global/delayed_quotes/quotes/_VIX.json) answered **HTTP 403** (Cloudflare interstitial) from this egress for both symbols, so the pair comes from Yahoo's **1-minute** series with **both symbols read from ONE shared bar** stamped **2026-12-31 13:45:00 ET**, and it is cross-checked against the bridge's own ^VIX/^VIX3M quote and against Yahoo's 5-minute grid. The volatility feed runs roughly **15 minutes behind the wall clock**, so the newest bar it held at the 14:00:01 ET fire was the one stamped **2026-12-31 13:45:00 ET** - that is the print that existed when this fire was dispatched, not the next session's settle. **This is the one degraded source in this run.**

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The divergence is at its widest in the 5-session window - -30.68 pp (NARROW)**, 15.68 pp past the -15 pp line. The prior five sessions read **-26.72**, **-15.63**, **-14.73**, **-17.67**, **-30.68** pp - the spread is **widening, not closing**. The index's own posture (4 of 5 ETFs above their 20-DMA) is the weak leg that the average stock is not compensating for.
- **The settled A/D tally is the day's sharpest number: 141 advancing / 741 declining / 2 unchanged** (ratio **0.19**, net **-600**) on the **2026-12-30** session, against **348/530/11** the session before. The 10-session net is still **+1802** and the ADL slope still positive at **+232.42**, so this is a one-session break, not a confirmed trend change.
- **VIX +11.00% on the session** - the volatility bid is the sharpest risk signal on the tape, while the VIX/VIX3M ratio of 0.927 stays below 1.0 and the regime's `uncertainty` flag reads **false**. Read the flag as a term-structure statement, not a calm tape.
- **Settled breadth 49.32% vs live tape SPY -1.21%** - the breadth layer describes the **2026-12-30** settled close and the tape describes the live **2026-12-31** session. They are published in separate sections and never blended into one number.
- **Universe drift** - the large-cap universe moved **889 -> 884 names** against the previous artifact. The $10B market-cap floor rides the latest valuation row, so the count is not frozen; the day-over-day comparison in this file compares two different populations.
- **The volatility pair is a Yahoo fallback** (Cboe CDN HTTP 403 from this egress) and the **^VIX3M** leg has **no CNBC second source** in the bridge's cross-check, so that leg rests on the Yahoo 1-minute and 5-minute series agreeing with the bridge's own quote - three readings, all **20.15**.
- **Partial holiday session dropped from the percentile population** - shibui carries a **545**-quote partial bar for **2026-12-25** (NYSE was shut) against ~10,380 on every real session. It is excluded from the percentile window and disclosed here rather than silently dropped.

## Method, source health & caveats

- **Settled layer - shibui via the MCP-over-HTTP bridge** (all queries ok): NYSE/NASDAQ/AMEX, market cap > $10B, **884 names** on the **2026-12-30** settled session. The universe is **not frozen** - the $10B floor rides the latest valuation row, so the count moves as those rows refresh (889 names in the previous artifact). Breadth, the 50-DMA split, the index-ETF split, the advance/decline tally and the ADL all come from one indicator-joined population, so advancing + declining + unchanged = **884**.
- **Settled vs live:** data_date **2026-12-30** - the newest session shibui has settled; today's 2026-12-31 bar has not landed yet (shibui is T+1). live_date **2026-12-31**. The two layers are published in separate sections and are never blended.
- **Percentile window:** 262 settled sessions, **2025-12-15 -> 2026-12-30** (380-day lookback). The percentile is expanding - each session is ranked against every session before it in the window.
- **Partial holiday session excluded (in-run repair):** the helper drops sessions whose joined large-cap count falls below half the series median. **2026-12-25** (NYSE shut, **545** quotes against ~10,380 on a real session) was dropped from the percentile population and from the divergence history. A partial bar is not a session - it poisons the percentile population and leaves a null divergence the renderer cannot format.
- **Volatility source:** Cboe delayed-quote CDN (_VIX.json / _VIX3M.json) - **failed, HTTP 403** (Cloudflare interstitial) from this egress, for both symbols. Fallback: Yahoo chart API, **1-minute** series, **^VIX and ^VIX3M from ONE shared bar** stamped **2026-12-31 13:45:00 ET**, cross-checked against the bridge's market-recap quote and against the Yahoo 5-minute grid's 13:45 bar - all three agree to within a cent, and only the pair above is published. The 1-minute grid is anchor-free and does not re-anchor as the session advances; the 5-minute grid was measured doing exactly that. **This is the one degraded source in this run (degraded_sources: 1).**
- **Live tape source:** the MCP-over-HTTP bridge's market-recap - get_quotes (24 ETF, index and volatility symbols, 10 megacaps, 17 catalyst names; **50 of 52 agree** with the bridge's own CNBC cross-check, 0 disagreements; **^VIX3M** and **QBTB** have no second source), top_movers (gainers and losers) and market_snapshot (cross-asset, Asia). Timestamps **19:01-19:07 UTC = 14:01-14:07 ET**, market_state: open. Index levels are published as the cash index and the ETF proxies; the CNBC cash print is not comparable with the ETF closes, so the ETF print is the tape of record.
- **Regime payload:** _regime-intraday.json, flat schema v2, all eight keys present. atr_extensions carries all five index ETFs (SPY -0.96%, RSP -0.58%, QQQ -0.08%, QQQE -0.08%, IWM -3.49% from their own 50-DMAs) - an empty map there would mean late_cycle could never fire, so it is asserted non-empty before publication. Note that **all five sit below their own 50-DMA**, which is why `late_cycle` reads false.
- **Catalyst sourcing:** the copper names, the travel names, SNAP and ANT are sourced from press (Reuters on the Section 232 refined-copper proclamation signed 30 December; Reuters and Benzinga on the oil spike and the Iran-strike report; Morningstar on the airline and cruise sell-off; the Tickr Lab daily brief on the Snap settlement and the Anthropic security pivot). The **semiconductor weakness** (MU, INTC, AMD) had **no catalyst sourced in this run** and is published as price facts only.
- **End-of-day counterpart:** daily-screens/2026-12-31/breadth.md (cron #09, 18:30 ET) is the settled read of the **same** session. Its VIX quote time, its breadth universe and its volatility print will differ from this intraday read by construction - the two are meant to disagree, and this file is the intraday read.
