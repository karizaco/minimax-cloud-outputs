---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-15 14:00:00 ET"
data_date: "2026-12-14"
live_date: "2026-12-15"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 874 names"
vix_quote_time: "2026-12-15 13:50:31 ET (close of the 13:45:31-stamped 5-minute bar, the last COMPLETED bar at the 14:00:00 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 25.22 / VIX3M 25.68 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-15/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-14 · universe 874 names · breadth 27.92% (pctile 9.6 · BELOW_NORMAL) · divergence +27.92 pp (BROAD) · AD 266/605/3_

# Breadth & Regime Snapshot — Tuesday, 15 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth snapshot · Cboe volatility CDN blocked, pair from Yahoo**

**Intraday breadth read, fired 2026-12-15 14:00:00 ET.** The breadth numbers describe the **2026-12-14 settled close** (shibui is T+1) - a broad, sharp down session that took breadth lower still - while the tape and the volatility pair describe the **2026-12-15 session**, which is sliding on rate-sensitive cyclicals while megacap tech trades mixed. Source of record: shibui over the MCP-over-HTTP bridge for the settled layer, the bridge `market-recap` for the live quotes (cross-checked against CNBC by the bridge itself), and Yahoo chart API for the volatility pair (the Cboe delayed-quote CDN answers HTTP 403 from this egress).

## TL;DR

- **Breadth broke lower: 27.92% of the 874 large caps sit above their own 20-DMA on the settled 2026-12-14 session - the 9.6th percentile, BELOW_NORMAL - with the 50-DMA split at 37.64% (percentile 15.7, BELOW_NORMAL).** The settled advance/decline tally was **266 advancing / 605 declining / 3 unchanged**, ratio **0.44**, net **-339**, and the ADL slope steepened to **-128.08 net advances per session** over the last 10 sessions. Breadth has fallen from **31.67%** on 12-11 to **27.92%** on 12-14, and **0 of 5** index ETFs are above their own 20-DMA.
- **The divergence reads BROAD at +27.92 pp (78.5th percentile) - but that is the denominator talking, not healthy participation.** All five index ETFs sit below their own 20-DMA (SPY -6.70%, QQQ -7.95% from their 50-DMAs), so the large-cap universe scores `broad` only because the cap-weighted index is the weakest thing on the board. The spread has narrowed from +31.24 pp on 12-11 to +27.92 pp now (-3.32 pp), after touching MATCHED -3.59 pp on 12-09 - and with breadth in the bottom decile, `BROAD` here means `less bad than the index`, not `broad`.
- **The caveat that changes how to read it: this is a rates-and-energy slide with megacap dispersion, not a clean risk-off.** The tape at 14:00 ET has the Dow **-1.32%** and the S&P 500 **-0.78%** against the Nasdaq Composite **-0.25%**; the weak end is energy **-1.80%**, materials **-1.59%**, financials **-1.29%** and industrials **-1.26%**, while real estate **+0.46%** and utilities **+0.14%** hold up. Cap weight is NOT the weak leg (RSP **-0.78%** vs SPY **-0.77%**, **-0.01 pp**; QQQE **-0.13%** vs QQQ **-0.14%**, **+0.01 pp**). Volatility is rising but not inverting: VIX **25.22** vs VIX3M **25.68** (ratio 0.9821), so the regime `uncertainty` flag reads **false**. The pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress), the settled layer describes Monday, and the live layer is a session still in progress.

## Breadth — 2026-12-14 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 874 |
| Above 20-DMA | 244 (27.92%) |
| Below 20-DMA | 630 (72.08%) |
| Above 50-DMA | 329 (37.64%) |
| Index ETFs above their own 20-DMA | 0 of 5 (0.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 266 advancing / 605 declining / 3 unchanged (A/D ratio 0.44) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **874 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-12-01 | 479 | 393 | 2 | +86 | 892 | 118.02 |
| 2026-12-02 | 574 | 296 | 4 | +278 | 1170 | 186.16 |
| 2026-12-03 | 456 | 411 | 7 | +45 | 1215 | 239.42 |
| 2026-12-04 | 466 | 403 | 5 | +63 | 1278 | 237.02 |
| 2026-12-07 | 255 | 614 | 5 | -359 | 919 | 159.34 |
| 2026-12-08 | 432 | 437 | 5 | -5 | 914 | 98.83 |
| 2026-12-09 | 469 | 401 | 4 | +68 | 982 | 43.87 |
| 2026-12-10 | 58 | 816 | 0 | -758 | 224 | -34.39 |
| 2026-12-11 | 447 | 422 | 5 | +25 | 249 | -72.07 |
| 2026-12-14 | 266 | 605 | 3 | -339 | -90 | -128.08 |

**A/D ratio 0.44 today** (266 advancing / 605 declining). Over the last 10 sessions the net advances total **-896** and the ADL slope is **-128.08 net advances per session** (10-session A/D ratio 0.813). The ADL is cumulative from 2026-09-18, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (261 sessions, 2025-12-01 → 2026-12-14). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 27.92% | — | — |
| `breadth_pctile_1y` | 9.6 | — | BELOW_NORMAL |
| `breadth_pct_50dma` | 37.64% | — | — |
| `breadth_pctile_1y_50dma` | 15.7 | — | BELOW_NORMAL |
| `index_etfs_above_20dma` | 0 of 5 | 15.3 | BELOW_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +27.92 pp | BROAD | 78.5 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-08 | +11.72 |
| 2026-12-09 | -3.59 |
| 2026-12-10 | +29.63 |
| 2026-12-11 | +31.24 |
| 2026-12-14 | +27.92 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 260.92 | 269.49 | 274.55 | -4.97% | -2.97 |
| QQQ | 631.80 | 648.96 | 686.34 | -7.95% | -4.6 |
| QQQE | 109.61 | 111.84 | 115.61 | -5.19% | -3.77 |
| RSP | 210.23 | 215.70 | 216.27 | -2.79% | -2.67 |
| SPY | 697.43 | 722.45 | 747.47 | -6.70% | -5.97 |

## Live tape — 2026-12-15

Live quotes stamped **2026-12-15T19:00:42.779Z** (14:00 ET) with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself: **23 of 24** index and ETF symbols `agree`, **0** `disagree`, **1** `unavailable` (ES=F has no CNBC counterpart) and **10 of 10** megacaps agree. These are intraday prints of a session still in progress; the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 6,929.80 | -0.78% | 1,726,322,000 | index level |
| ^IXIC | Nasdaq Composite | 23,250.68 | -0.25% | 5,647,010,000 | index level |
| ^DJI | Dow Jones Industrial Average | 47,858.16 | -1.32% | 335,070,668 | index level |
| ^RUT | Russell 2000 index | 2,604.93 | -0.60% | - | **quote stamped 13:45:35 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 692.09 | -0.77% | 35,392,367 | cap-weighted |
| RSP | S&P 500 | 208.58 | -0.78% | 6,570,187 | equal-weight |
| QQQ | Nasdaq-100 | 630.89 | -0.14% | 23,479,037 | cap-weighted |
| QQQE | Nasdaq-100 | 109.47 | -0.13% | 135,323 | equal-weight |
| IWM | Russell 2000 | 258.62 | -0.48% | 16,211,807 | cap-weighted |
| DIA | Dow Jones | 478.98 | -1.30% | 2,028,521 | cap-weighted |
| ES=F | S&P 500 future | 6,990.00 | -0.91% | 1,682,421 | **no CNBC cross-check; quote stamped 13:50:39 ET** |
| | | | | | |
| SMH | VanEck Semiconductor | 414.52 | -0.09% | 4,375,785 | semis |
| XLK | Technology | 153.10 | -0.06% | 6,957,113 | sector |
| XLC | Communication services | 108.59 | -0.24% | 2,917,266 | sector |
| XLE | Energy | 57.23 | -1.80% | 22,457,574 | sector |
| XLI | Industrials | 160.10 | -1.26% | 5,018,828 | sector |
| XLY | Consumer discretionary | 114.31 | -0.97% | 3,700,296 | sector |
| XLRE | Real estate | 43.74 | +0.46% | 4,029,690 | sector |
| XLF | Financials | 52.97 | -1.29% | 39,891,413 | sector |
| XLB | Materials | 48.32 | -1.59% | 6,485,290 | sector |
| XLU | Utilities | 42.21 | +0.14% | 14,829,421 | sector |
| XLV | Health care | 176.20 | -1.23% | 9,156,623 | sector |
| XLP | Consumer staples | 88.14 | -1.03% | 8,243,485 | sector |
| XBI | SPDR S&P Biotech | 155.86 | -0.02% | 5,643,611 | sector |
| | | | | | |
| MU | Micron | 762.89 | +3.14% | 26,464,582 | mega cap |
| AVGO | Broadcom | 352.99 | +1.40% | 13,326,644 | mega cap |
| TSLA | Tesla | 366.40 | +1.06% | 21,703,185 | mega cap |
| META | Meta Platforms | 666.09 | +1.05% | 6,599,519 | mega cap |
| AMZN | Amazon | 253.72 | +0.18% | 15,849,954 | mega cap |
| INTC | Intel | 51.77 | -0.16% | 47,381,673 | mega cap |
| GOOGL | Alphabet | 263.87 | -1.02% | 12,671,486 | mega cap |
| AAPL | Apple | 328.53 | -1.24% | 18,703,485 | mega cap |
| MSFT | Microsoft | 421.83 | -1.48% | 13,610,217 | mega cap |
| NVDA | Nvidia | 120.44 | -2.57% | 181,647,031 | mega cap |

**This is a rate-driven slide, and the leadership tells you where the pressure comes from.** Energy **-1.80%** is the worst sector on the board, materials **-1.59%** next, then financials **-1.29%** and industrials **-1.26%** - a classic higher-rate, higher-cost-of-capital tape, and the two defensive lines are the only greens (real estate **+0.46%**, utilities **+0.14%**). WTI is **-2.35%** at $75.70 while the 10-year yield eases 3.2 bp to **4.827%**, and AP reported at 13:38 ET that banks are among the heaviest weights as elevated rates raise loan-default and borrowing-cost worries. Energy falling while energy is the worst sector is the oil-led leg of the same rate story, not a demand collapse.

**Megacap tech is dispersing hard, in both directions.** Micron **+3.14%** and Broadcom **+1.40%** are up, Nvidia **-2.57%** is down and semis (SMH) sit at **-0.09%** - AP noted Oracle **+11.2%** on a beat and faster AI capacity, and Cloudflare **+11.3%** on an $8.6bn AI deal, at the same time as Nvidia was reported down 2.2%. The megacap line is therefore mixed rather than uniformly weak: Apple **-1.24%** and Microsoft **-1.48%** are soft with the rest of the tape, Alphabet **-1.02%** is down, and Meta **+1.05%** and Tesla **+1.06%** are green. The 2026-12-15 tape is a market being repriced on AI-profit and rate expectations, not one being sold indiscriminately.

**Cap weight is not the weak leg.** RSP **-0.78%** against SPY **-0.77%** is **-0.01 pp**, and QQQE **-0.13%** against QQQ **-0.14%** is **+0.01 pp** - the equal-weight S&P is not materially healthier or sicker than the cap-weighted one, so this is a broad, rate-led slide rather than a megacap unwind. The Nasdaq Composite at **-0.25%** is holding up against the Dow at **-1.32%** because of the chip dispersion, not because the market has found a bid.

## Volatility — single pair, live

**One pair, used everywhere in this document: VIX 25.22 / VIX3M 25.68.**

| Field | Value |
|---|---|
| `vix` | 25.22 |
| `vix3m` | 25.68 |
| `vix_quote_time` | 2026-12-15 13:50:31 ET |
| Source | Yahoo chart API (^VIX / ^VIX3M) - the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress |
| Pair construction | both symbols read from the **same** 5-minute bar (the 13:45:31-stamped bar, the last COMPLETED bar at the 14:00:00 ET fire clock) |
| Print type | regular hours — live print (Yahoo 5m bar pinned to the fire clock; it is the latest bar the feed carries for that session) |
| Prior close | VIX 24.58 / VIX3M 25.13 (VIX **+2.60%**, VIX3M **+2.19%**) |
| VIX/VIX3M ratio | 0.9821 - **below 1.0**, so the regime `uncertainty` flag reads **false** |

Volatility is **rising** but **not inverting**: the front month is 25.22 against a 25.68 three-month, a ratio of 0.9821 against a regime trigger of 1.0. The curve is still in contango on a ratio basis even with both legs up on the session, which is the signature of a market repricing near-term risk rather than panicking. The pair is a Yahoo fallback - the Cboe CDN is blocked from this egress - and both symbols were read from one shared bar, so the pair is one moment, not two.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 50 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **^RUT - quote stamped 13:45:35 ET, about 15 minutes older than the rest of the tape.** The Russell 2000 print of **-0.60%** is the stalest number in the table; the IWM ETF at **-0.48%** (stamped 14:00:39 ET) is the fresher read on small caps.
- **ES=F - no CNBC cross-check and a 13:50:39 ET stamp.** The bridge reports the futures print as `unavailable` against its own CNBC comparator, so **-0.91%** carries no independent verification in this run; the cash index (^GSPC, stamped 14:00:40 ET) is the verified reference.
- **QQQE - the volume print is thin.** QQQE shows 135,323 shares against the SPY leg's 35,392,367, so its -0.13% move is a real but low-liquidity quote; the QQQ and SPY lines, not the equal-weight legs, are where the cap-weight read should be taken.

## Method, source health & caveats

| Source | Query / URL | Status |
|---|---|---|
| shibui (settled breadth, A/D, ADL, index-ETF positioning) | `mcp_bridge.py shibui stock_data_query` via the MCP-over-HTTP bridge | ok |
| market-recap (live quotes and snapshot) | `mcp_bridge.py market-recap get_quotes` + `market_snapshot` | ok - 23/24 index and ETF symbols agree with the bridge CNBC cross-check, 0 disagree, 1 unavailable (ES=F); 10/10 megacaps agree |
| Volatility pair | Yahoo chart API ^VIX and ^VIX3M, one shared 5m bar pinned to 2026-12-15 14:00:00 ET | **failed (HTTP 403) at the Cboe delayed-quote CDN** - Yahoo fallback served the pair |
| MCP availability probe | `probe_mcp.py` | catalog_ok total=176 finance_tools=0 (no finance MCP is registered; the bridge packs tradier, marketdata-app and market-recap answer) |
| Market context | AP via web_search and web_fetch, story stamped 13:38 ET (figures 13:32 ET) | ok |

- **Universe and its drift.** 874 names - NYSE/NASDAQ/AMEX, market cap above $10B, the cap floor applied to the latest `valuation` row. The universe is **not frozen**: it was **881** names at the 2026-12-14 fire and is **874** now, a drift of **-7** names. The advance/decline tally and the breadth percentage use the **same** indicator-joined population, so advancing + declining + unchanged (266 + 605 + 3) equals the published universe count of 874.
- **Settled versus live.** The breadth layer describes the **2026-12-14 settled close** (shibui is T+1); the tape and the volatility pair describe the **2026-12-15 session in progress**. The two are never blended - the end-of-day counterpart for this session is `daily-screens/2026-12-15/breadth.md` (cron #09, 18:30 ET).
- **Percentile windows.** Percentiles rank the current level against the trailing 1-year distribution of the same series (261 sessions, 2025-12-01 to 2026-12-14); the CSV carries the last 30 sessions with expanding percentile columns.
- **`atr_extensions` is populated.** All five index-ETF rows are present (SPY -6.70%, QQQ -7.95%, QQQE -5.19%, RSP -2.79%, IWM -4.97% from their 50-DMAs), so `late_cycle` was computed rather than defaulted.
- **Degradation.** One source was degraded: the Cboe delayed-quote CDN answered HTTP 403 and the volatility pair came from the Yahoo fallback. `degraded_sources: 1`.
