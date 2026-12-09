---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-09 14:00:01 ET"
data_date: "2026-12-08"
live_date: "2026-12-09"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 894 names"
vix_quote_time: "2026-12-09 13:55:46 ET (Yahoo chart API - last completed 5m bar before the fire clock; the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 21.40 / VIX3M 22.44 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-09/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-08 · universe 894 names · breadth 52.13% (pctile 36.0 · NORMAL) · divergence +12.13 pp (MATCHED) · AD 444/445/5_

# Breadth & Regime Snapshot — Wednesday, 09 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth snapshot · Cboe volatility CDN blocked; pair recovered from Yahoo**

**Intraday breadth read, fired 2026-12-09 14:00:01 ET.** The breadth numbers describe the **2026-12-08 settled close** (shibui is T+1); the tape and the volatility pair describe the **2026-12-09 session**. Source of record: shibui over the MCP bridge for the settled layer, the bridge's market-recap for the live quotes, and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN is 403 from this egress).

## TL;DR

- **Breadth is mid-pack, not a washout and not a blow-off** - 52.13% of the 894-name large-cap universe above its own 20-DMA (1-year percentile 36.0, NORMAL) on the 2026-12-08 settled session, with the 50-DMA split at 56.71% (percentile 48.3, NORMAL).
- **The divergence has snapped back to matched** - +12.13 pp (band MATCHED, 1-year percentile 60.9) after swinging from -36.13 pp (NARROW) on 2026-12-03 to +34.59 pp (BROAD) on 2026-12-07: the average large cap and the index ETFs now agree, so neither side of the tape is the clear weak leg.
- **The caveat that changes how to read it** - the settled session was flat on the day (444 advancing / 445 declining, A/D ratio 0.998) even though the 10-session net is +1325 and the ADL slope is +103.66 net advances per session, and the live tape at 14:04 ET had SPY -0.43% against RSP -0.31%: one flat session inside a strong participation trend, not a turn.

## Breadth — 2026-12-08 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 894 |
| Above 20-DMA | 466 (52.13%) |
| Below 20-DMA | 428 (47.87%) |
| Above 50-DMA | 507 (56.71%) |
| Index ETFs above their own 20-DMA | 2 of 5 (40.0%) |
| Index ETFs above their own 50-DMA | 1 of 5 (20.0%) |
| Advance/decline — settled session | 444 advancing / 445 declining / 5 unchanged (A/D ratio 0.998) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **894 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-24 | 577 | 313 | 4 | +264 | -845 | -259.27 |
| 2026-11-25 | 683 | 205 | 6 | +478 | -367 | -176.3 |
| 2026-11-27 | 738 | 153 | 3 | +585 | 218 | -76.33 |
| 2026-11-30 | 384 | 507 | 3 | -123 | 95 | 31.53 |
| 2026-12-01 | 494 | 398 | 2 | +96 | 191 | 122.88 |
| 2026-12-02 | 588 | 302 | 4 | +286 | 477 | 192.73 |
| 2026-12-03 | 471 | 416 | 7 | +55 | 532 | 248.08 |
| 2026-12-04 | 474 | 414 | 6 | +60 | 592 | 245.95 |
| 2026-12-07 | 257 | 632 | 5 | -375 | 217 | 165.82 |
| 2026-12-08 | 444 | 445 | 5 | -1 | 216 | 103.66 |

**A/D ratio 0.998 today** (444 advancing / 445 declining). Over the last 10 sessions the net advances total **+1325** and the ADL slope is **+103.66 net advances per session** (10-session A/D ratio 1.35). The ADL is cumulative from 2026-09-14, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (261 sessions, 2025-11-24 → 2026-12-08). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 52.13% | — | — |
| `breadth_pctile_1y` | 36.0 | — | NORMAL |
| `breadth_pct_50dma` | 56.71% | — | — |
| `breadth_pctile_1y_50dma` | 48.3 | — | NORMAL |
| `index_etfs_above_20dma` | 2 of 5 | 44.1 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +12.13 pp | MATCHED | 60.9 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-02 | -35.91 |
| 2026-12-03 | -36.13 |
| 2026-12-04 | +4.65 |
| 2026-12-07 | +34.59 |
| 2026-12-08 | +12.13 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 270.49 | 272.43 | 275.69 | -1.89% | -1.13 |
| QQQ | 649.73 | 657.69 | 694.55 | -6.45% | -3.83 |
| QQQE | 113.13 | 112.87 | 116.36 | -2.78% | -2.05 |
| RSP | 217.78 | 217.33 | 215.95 | +0.85% | 0.82 |
| SPY | 724.36 | 731.96 | 752.06 | -3.68% | -3.34 |

## Live tape — 2026-12-09

Live tape snapshot - 2026-12-09 14:04 ET (the MCP bridge market-recap batch quote pull; the session was open).

| Instrument | Last | Change % | Session high | Session low |
|---|---|---|---|---|
| SPY | 721.22 | -0.43 | 727.62 | 720.21 |
| RSP | 217.10 | -0.31 | 219.44 | 216.76 |
| QQQ | 650.01 | +0.04 | 655.39 | 646.49 |
| QQQE | 113.47 | +0.30 | 114.26 | 113.02 |
| IWM | 269.93 | -0.21 | 273.32 | 269.31 |
| SMH | 429.35 | **+1.52** | 434.28 | 421.76 |

| Sector SPDR | Change % | | Sector SPDR | Change % |
|---|---|---|---|---|
| XLK (tech) | +0.13 | | XLU (utilities) | -0.78 |
| XLI (industrials) | **+0.35** | | XLRE (real estate) | -0.57 |
| XLB (materials) | +0.12 | | XLC (comm. services) | -0.66 |
| XLE (energy) | -0.02 | | XLY (cons. disc.) | -0.67 |
| XLF (financials) | -0.43 | | XLP (cons. staples) | **-1.47** |
| XLV (health care) | -0.84 | | | |

| Cross-asset | Level | Change % |
|---|---|---|
| S&P 500 (^GSPC) | 7224.07 | -0.45 |
| US 10-year yield (^TNX) | 4.975 | -2.9 bp |
| S&P 500 futures (ES=F) | 7253.25 | -0.11 |
| WTI crude (CL=F) | 82.35 | +0.07 |
| Gold (GC=F) | 3806.30 | +0.24 |
| Bitcoin (BTC-USD) | 50283.05 | +6.32 |

**Participation read on the tape:** RSP (equal weight) -0.31% against SPY (cap weight) -0.43% - the average large cap is holding up **0.12 pp better** than the index, and semiconductors are the day's clear leader (SMH +1.52%) while staples (XLP -1.47%) and health care (XLV -0.84%) carry the damage.

## Volatility — single pair, live

**VIX 21.40 / VIX3M 22.44 - one pair, used everywhere in this document.** Ratio **0.95** (below 1.0, so the regime's uncertainty flag reads false).

| Instrument | Last | Previous close | Change % |
|---|---|---|---|
| VIX | 21.40 | 21.83 | -1.97 |
| VIX3M | 22.44 | 22.75 | -1.36 |

**Quote time: 2026-12-09 13:55:46 ET** - the instant the last COMPLETED 5-minute bar before the 14:00:01 ET fire clock closed (the bar stamped 13:50:46). A 5-minute bar stamped at T covers [T, T+5min), so the bar stamped at the fire clock was still forming and was not used.

**Source: Yahoo's chart API** (^VIX and ^VIX3M read from the SAME bar, so the pair cannot mix two moments) - the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare interstitial) for its VIX and VIX3M quote files from this egress, so the CDN's last_trade_time could not be used and the bar's own close instant is the quote time. The pair is the **fire-clock print**: it was the latest completed bar in the feed when it was selected, and the pull ran about 14 minutes after the 14:00:01 ET dispatch, so later completed bars now exist in the feed - the published pair is deliberately the print that existed at the fire, not the one at pull time. Two further pulls of the same rule returned VIX 21.39 / VIX3M 22.43 and VIX 21.37 / VIX3M 22.43, so the pair is stable to within 0.03 on the VIX leg and 0.01 on the VIX3M leg.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The VIX leg moved 0.03 across three pulls of the same pin rule** (21.37 / 21.39 / 21.40; VIX3M 22.43 / 22.43 / 22.44). The pin is a completed bar rather than a tick and Yahoo's 5-minute bar stamps shift between requests, so the published VIX carries roughly +/-0.03 of noise.
- **The volatility pair and the live tape are two different instants.** The pair is pinned to the fire clock (13:55:46 ET) while the tape quotes were pulled at 14:04 ET - about 8 minutes later. The two must not be read as one synchronised snapshot.
- **QQQE is a thin print.** 61,317 shares traded at 14:03 ET against QQQ's 20.5m, so its +0.30% carries a wide spread; treat it as an approximate Nasdaq-100 equal-weight reading rather than a precise one.

## Method, source health & caveats

**Sources tried, and their status**

| Source | Used for | Status |
|---|---|---|
| MCP bridge - shibui stock_data_query | settled breadth, A/D tally, index-ETF positioning | ok |
| MCP bridge - market-recap get_quotes + market_snapshot | live tape, cross-asset levels | ok |
| Cboe delayed-quote CDN (VIX / VIX3M quote files) | volatility pair | **failed: HTTP 403 (Cloudflare)** - fell through to the Yahoo chart API |
| Yahoo chart API (^VIX, ^VIX3M, 5-minute bars) | volatility pair (pinned to the fire clock) | ok |
| Yahoo chart API (^VIX, ^VIX3M, 5-minute bars) | two further independent re-pulls of the pinned bar | ok - pair stable to within 0.03 |
| MCP availability probe | catalog | catalog_ok total=138 finance_tools=0 - no financial MCP registered, so the MCP-over-HTTP bridge is the source of record |

**Universe** - NYSE/NASDAQ/AMEX, market cap > $10B, **894 names**. The universe is NOT frozen: the cap floor is applied to the latest valuation row, so the count moves as those rows refresh (it ran 902-909 across four November sessions and is 894 today).

**Settled vs live** - the breadth numbers describe the **2026-12-08 settled session** (shibui is T+1, so --date 2026-12-08 was passed, not the fire date); the tape and the volatility pair describe the **2026-12-09 session**. The two are never blended into one number.

**One volatility pair everywhere** - the pair was pulled once, pinned to the fire clock, and then supplied to the helper as its vix-json override so the front matter, the volatility section, the regime payload and the JSON all carry the same two numbers. The helper's own re-pull would otherwise have re-selected a later completed bar and left two different readings in one artifact.

**Percentile windows** - the breadth percentile is the rank of the settled level inside the trailing 1-year distribution of the same series (**261 sessions, 2025-11-24 to 2026-12-08**); the divergence percentile uses the same window. The A/D tally is a LAG() self-join over the *same* indicator-joined large-cap population as the breadth percentage, so advancing + declining + unchanged equals the published universe count (444 + 445 + 5 = 894).

**atr_extensions** - non-empty, five index ETFs (SPY, RSP, QQQ, QQQE, IWM). The SQL emits the index identifier as ticker, so the consumer must read ticker (or symbol/etf); an empty map would have shipped late_cycle = false as a computed flag when it was never computed. Note also that extension_pct is the **distance from the 50-DMA**, not an ATR extension.

**Degraded sources: 1** - the Cboe delayed-quote CDN (HTTP 403). The volatility pair was recovered from Yahoo's chart API, so the regime's uncertainty flag is computed rather than defaulted to false on a missing VIX.
