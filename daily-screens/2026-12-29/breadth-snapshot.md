---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-29 14:00:00 ET"
data_date: "2026-12-28"
live_date: "2026-12-29"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 892 names"
vix_quote_time: "2026-12-29 13:51:31 ET (Yahoo chart API 5m bar, pinned to the fire clock — Cboe delayed-quote CDN 403 from this egress)"
vix_pair: "VIX 15.97 / VIX3M 18.67 — single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-29/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 0
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-28 · universe 892 names · breadth 65.25% (pctile 86.2 · ABOVE_NORMAL) · divergence -14.75 pp (MATCHED) · AD 394/491/7_

# Breadth & Regime Snapshot — Tuesday, 29 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth, intraday 14:00 ET · Cboe volatility feed 403, Yahoo fallback**

Intraday read fired **2026-12-29 14:00:00 ET**. The settled breadth layer is the **2026-12-28** close (shibui is T+1 and today's bar has not landed yet); the tape and the volatility pair below are the **live 2026-12-29 session**. Source of record for prices: the MCP bridge's `market-recap` — every symbol cross-checked against CNBC inside the same response and all `agree`.

## TL;DR

- **Breadth did what it did:** **65.25%** of the 892 large caps closed 2026-12-28 above their own 20-DMA — the **86.2 percentile** of its own trailing 260-session history (**ABOVE_NORMAL**), up from 22.98% on 2026-12-15.
- **The one divergence that matters:** **-14.75 pp (MATCHED)** — the large-cap universe's 65.25% sits *below* the index ETFs' 80.0%, i.e. participation is a touch narrower than the index, and it is **0.25 pp from the NARROW line**.
- **The caveat that changes how to read it:** the settled numbers are **2026-12-28**, not today. Today's live tape is mildly the other way — equal weight (RSP -0.32%) is **9 bp ahead** of cap weight (SPY -0.41%).

## Breadth — 2026-12-28 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 892 |
| Above 20-DMA | 582 (65.25%) |
| Below 20-DMA | 310 (34.75%) |
| Above 50-DMA | 465 (52.13%) |
| Index ETFs above their own 20-DMA | 4 of 5 (80.0%) |
| Index ETFs above their own 50-DMA | 4 of 5 (80.0%) |
| Advance/decline — settled session | 394 advancing / 491 declining / 7 unchanged (A/D ratio 0.802) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **892 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-14 | 273 | 616 | 3 | -343 | 812 | -129.63 |
| 2026-12-15 | 177 | 714 | 1 | -537 | 275 | -198.69 |
| 2026-12-16 | 510 | 379 | 3 | +131 | 406 | -223.27 |
| 2026-12-17 | 727 | 163 | 2 | +564 | 970 | -193.46 |
| 2026-12-18 | 691 | 198 | 3 | +493 | 1463 | -118.84 |
| 2026-12-21 | 571 | 319 | 2 | +252 | 1715 | -45.96 |
| 2026-12-22 | 524 | 363 | 5 | +161 | 1876 | 36.98 |
| 2026-12-23 | 692 | 200 | 0 | +492 | 2368 | 150.82 |
| 2026-12-24 | 745 | 142 | 5 | +603 | 2971 | 240.37 |
| 2026-12-28 | 394 | 491 | 7 | -97 | 2874 | 304.3 |

**A/D ratio 0.802 today** (394 advancing / 491 declining). Over the last 10 sessions the net advances total **+1719** and the ADL slope is **+304.30 net advances per session** (10-session A/D ratio 1.479). The ADL is cumulative from 2026-10-01, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (260 sessions, 2025-12-15 → 2026-12-28). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 65.25% | — | — |
| `breadth_pctile_1y` | 86.2 | — | ABOVE_NORMAL |
| `breadth_pct_50dma` | 52.13% | — | — |
| `breadth_pctile_1y_50dma` | 34.6 | — | NORMAL |
| `index_etfs_above_20dma` | 4 of 5 | 68.1 | NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | -14.75 pp | MATCHED | 46.2 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-21 | -13.92 |
| 2026-12-22 | -13.03 |
| 2026-12-23 | -26.41 |
| 2026-12-24 | -15.43 |
| 2026-12-28 | -14.75 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 267.21 | 268.17 | 272.20 | -1.83% | -1.08 |
| QQQ | 678.67 | 658.41 | 671.86 | +1.01% | 0.56 |
| QQQE | 115.64 | 113.36 | 114.33 | +1.15% | 0.81 |
| RSP | 217.72 | 215.44 | 216.52 | +0.55% | 0.52 |
| SPY | 738.58 | 722.96 | 737.95 | +0.09% | 0.07 |

## Live tape — 2026-12-29

| Instrument | Last | Chg % |
|---|---|---|
| S&P 500 (^GSPC) | 7,387.24 | -0.43% |
| SPY | 735.58 | -0.41% |
| RSP (S&P 500 equal weight) | 217.03 | -0.32% |
| QQQ | 674.92 | -0.55% |
| QQQE (Nasdaq-100 equal weight) | 114.86 | -0.48% |
| IWM | 266.13 | -0.41% |
| DIA | 503.42 | -0.13% |
| SMH (semiconductors) | 444.32 | -1.64% |

**Equal-weight vs cap-weight spread: RSP -0.32% vs SPY -0.41% — equal weight is 9 bp AHEAD.** On the live tape the average stock is not the weak leg; on the settled 2026-12-28 breadth it is (divergence -14.75 pp). The two layers are published separately and are not blended.

**Sector rotation — 11 SPDR sectors, live:**

| Sector ETF | Chg % |
|---|---|
| XLE Energy | +1.20% |
| XLV Health Care | +0.08% |
| XLB Materials | -0.07% |
| XLF Financials | -0.14% |
| XLU Utilities | -0.26% |
| XLY Cons. Discretionary | -0.27% |
| XLP Cons. Staples | -0.30% |
| XLI Industrials | -0.45% |
| XLK Technology | -0.62% |
| XLRE Real Estate | -0.70% |
| XLC Comm. Services | -0.86% |

Energy is the only sector in the green and the widest mover in the table; semiconductors (SMH -1.64%) are the weakest line and are 1.02 pp weaker than the tech sector they sit inside. No catalyst was sourced for either move in this run, so both are published as price facts only.

**Cross-asset tape:** ES=F -0.50% · US 10Y 5.064 (+0.56%) · DXY 106.772 (+0.35%) · WTI 78.95 (-1.18%) · Gold 3,558.40 (-1.24%) · BTC 47,907.90 (-2.16%). Asia was firm overnight (Nikkei +1.35%, Hang Seng +0.50%).

## Volatility — single pair, live

| Volatility | Value |
|---|---|
| `vix` | 15.97 |
| `vix3m` | 18.67 |
| VIX/VIX3M ratio | 0.855 |
| Quote time | 2026-12-29 13:51:31 ET |
| Prior close | VIX 15.43 / VIX3M 18.28 |
| Change vs prior close | VIX +3.50% / VIX3M +2.13% |
| Print mode | live print — the latest bar the feed carries for the 2026-12-29 session |
| Source | Yahoo chart API (^VIX / ^VIX3M), one shared 5-minute bar pinned to the fire day and clock; the Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress |

One pair, used everywhere in this document. **VIX/VIX3M = 0.855 is below 1.0**, so the regime's `uncertainty` flag is false — the front end of the curve is not inverted. Both symbols were read from the SAME bar (a pair that mixes two moments is not a pair), and the bar used is the last **closed** one: a 5-minute bar stamped 13:55 covers [13:55, 14:00) and closes at 14:00:00 ET.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 0 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | false | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- `vix` / `vix3m` — the Cboe delayed-quote CDN is **HTTP 403** from this egress, so the pair is the Yahoo 5-minute fallback, quoted **13:51:31 ET**, i.e. 8.5 minutes before the 14:00:00 ET fire. Treat the volatility level as a delayed print, not a live tick.
- `XLE` +1.20% — the tape's only advancing sector and the widest mover in the table (16.6M shares against ~3M for most sectors). No catalyst was sourced in this run, so the move is published as a price fact only.
- `SMH` -1.64% vs `XLK` -0.62% — semiconductors sit 1.02 pp below the tech sector they are inside of. Published as a spread; no catalyst was sourced in this run.
- `SPY` — the index positioning table (close, 20-DMA, 50-DMA, ATR multiple) is read from the **settled 2026-12-28** series, while the tape above is the live 2026-12-29 session. The two are never blended into one number.

## Method, source health & caveats

- **Settled layer — shibui via the MCP bridge** (6 queries, all `ok`): `NYSE/NASDAQ/AMEX, market cap > $10B`, **892 names**. The universe is **not frozen** — the $10B floor rides the latest `valuation` row, so the count moves as those rows refresh (905 names in early November, 892 today). Breadth, the 50-DMA split, the index-ETF split, the advance/decline tally and the ADL all come from one indicator-joined population, so advancing + declining + unchanged = 892.
- **Percentile window:** 260 settled sessions, 2025-12-15 → 2026-12-28. The percentile is expanding (each session ranked against every session before it in the window).
- **Partial holiday session excluded (in-run repair):** shibui carries a **58-name partial bar for 2026-12-25** (NYSE holiday) against 892 on every real session. A partial bar is not a session — it poisoned the percentile population (74.14% "breadth" on 58 names) and left a null divergence that crashed the renderer. The fetched helper was patched in-run to drop sessions below half the series median; the dropped session is disclosed here rather than silently dropped.
- **Volatility source:** Cboe delayed-quote CDN (`_VIX.json` / `_VIX3M.json`) — **failed, HTTP 403** (Cloudflare interstitial) from this egress. Fallback: Yahoo chart API, `^VIX` and `^VIX3M` from the same 5-minute bar pinned to the fire day and the fire clock. This is the one degraded source in this run (`degraded_sources: 1`).
- **Live tape source:** the MCP bridge's `market-recap` — `get_quotes` (18 symbols; every symbol carries an in-response CNBC cross-check, all `agrees`) and `market_snapshot` (indices, futures, yields, FX, crypto). Timestamps 2026-12-29 19:01:4x UTC = **14:01 ET**, `market_state: open`. Index levels are published as the cash index (`^GSPC`) and the ETF proxies; the CNBC cash print is not comparable with the ETF closes, so the ETF close is the tape of record.
- **Settled vs live:** `data_date` **2026-12-28** — the newest session shibui has settled; today's 2026-12-29 bar has not landed yet (shibui is T+1). `live_date` **2026-12-29**.
- **Regime payload:** `_regime-intraday.json`, flat schema v2, all eight keys present. `atr_extensions` carries all five index ETFs (SPY +0.09%, RSP +0.55%, QQQ +1.01%, QQQE +1.15%, IWM -1.83% from their own 50-DMAs) — an empty map there would mean `late_cycle` could never fire, so it is asserted non-empty before publication.
- **End-of-day counterpart:** `daily-screens/2026-12-29/breadth.md` (cron #09, 18:30 ET) is the settled read of the SAME session. Its VIX quote time and breadth universe will differ from this intraday read by construction — the two are meant to disagree.
