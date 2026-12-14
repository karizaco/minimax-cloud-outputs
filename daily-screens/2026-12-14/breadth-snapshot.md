---
artifact: breadth-snapshot
contract: breadth-artifact-v1
cron: "#10 stock-screener-breadth-snapshot"
fire_time_et: "2026-12-14 14:00:00 ET"
data_date: "2026-12-11"
live_date: "2026-12-14"
breadth_universe: "NYSE/NASDAQ/AMEX, market cap > $10B, 881 names"
vix_quote_time: "2026-12-14 13:51:01 ET (close of the 13:46:01-stamped 5-minute bar, the last COMPLETED bar at the 14:00:00 ET fire clock; Yahoo chart API - the Cboe delayed-quote CDN answered HTTP 403 from this egress)"
vix_pair: "VIX 23.41 / VIX3M 24.37 - single pair, used everywhere in this document"
cross_reference: "end-of-day counterpart: daily-screens/2026-12-14/breadth.md (cron #09, 18:30 ET)"
size_cut_pct: 50
uncertainty: false
late_cycle: false
degraded_sources: 1
---
_contract: breadth-artifact-v1 · data_date 2026-12-11 · universe 881 names · breadth 31.67% (pctile 15.0 · BELOW_NORMAL) · divergence +31.67 pp (BROAD) · AD 453/423/5_

# Breadth & Regime Snapshot — Monday, 14 December 2026 (intraday, cron #10)

**DEGRADED 1 · US large-cap breadth snapshot · Cboe volatility CDN blocked; pair from Yahoo**

**Intraday breadth read, fired 2026-12-14 14:00:00 ET.** The breadth numbers describe the **2026-12-11 settled close** (shibui is T+1) - a mildly positive session that did not repair breadth - while the tape and the volatility pair describe the **2026-12-14 session**, where a green open faded to flat-to-red and utilities led. Source of record: shibui over the MCP bridge for the settled layer, the bridge's market-recap for the live quotes, and Yahoo's chart API for the volatility pair (the Cboe delayed-quote CDN is 403 from this egress).

## TL;DR

- **Breadth is still broken at the bottom of its range, and Friday did not fix it.** **31.67%** of the **881** large caps sit above their own 20-DMA on the settled 2026-12-11 session - the **15.0th percentile** (BELOW_NORMAL) - with the 50-DMA split at **42.45%** (percentile 20.0, BELOW_NORMAL). The settled advance/decline tally was **453 advancing / 423 declining / 5 unchanged**, ratio **1.071**, net **+30** - a mild day that lifted breadth only from **29.85%** to **31.67%**, while the ADL slope worsened again to **-71.75 net advances per session** and **0 of 5** index ETFs sit above their own 20-DMA. The live tape at 14:01 ET has given back its green open (S&P 500 **-0.35%**, Nasdaq **-0.20%**, Dow **-0.39%**).
- **The divergence is BROAD at +31.67 pp (84.2th percentile) - but that is the denominator talking, not participation.** The index ETFs are **0 of 5** above their own 20-DMA and **0 of 5** above their own 50-DMA (SPY -5.83%, QQQ -6.99% from theirs), so the large-cap universe reads "broad" by construction - the index is the weakest thing on the board, not a healthy average stock. The spread has narrowed from +34.26 pp on 12-07 to +31.67 pp now (-2.59 pp), after touching MATCHED -3.47 pp on 12-09, and reads BROAD +31.67 pp now).
- **The caveat that changes how to read it: the live tape is a defensive rotation after a failed bounce, and the settled layer is one session stale.** Utilities lead at **+1.44%** with real estate **+0.61%** and discretionary **+0.64%** the only other green sectors, while communication services **-1.32%** and semis (SMH) **-0.77%** lag - but cap weight is not the weak leg (RSP **-0.13%** versus SPY **-0.30%**, **+0.17 pp**). Volatility has normalised rather than exploded: VIX **23.41** is **+0.69%** against VIX3M **24.37** (ratio 0.9606), so the regime `uncertainty` flag reads **false**. The pair is a Yahoo fallback (the Cboe CDN is HTTP 403 from this egress), and the breadth layer describes Friday, not the session in progress.

## Breadth — 2026-12-11 settled session (shibui)

| Metric | Value |
|---|---|
| Universe | NYSE/NASDAQ/AMEX, market cap > $10B |
| Names in universe | 881 |
| Above 20-DMA | 279 (31.67%) |
| Below 20-DMA | 602 (68.33%) |
| Above 50-DMA | 374 (42.45%) |
| Index ETFs above their own 20-DMA | 0 of 5 (0.0%) |
| Index ETFs above their own 50-DMA | 0 of 5 (0.0%) |
| Advance/decline — settled session | 453 advancing / 423 declining / 5 unchanged (A/D ratio 1.071) |

The universe is **not frozen** — the market-cap floor is applied to the latest `valuation` row, so the count moves as those rows refresh. Today's universe: **881 names**.

## Participation — advance/decline and the 10-session ADL

| Date | Advancing | Declining | Unchanged | Net | ADL (cumulative) | ADL slope (10d) |
|---|---|---|---|---|---|---|
| 2026-11-30 | 377 | 501 | 3 | -124 | 480 | 30.17 |
| 2026-12-01 | 485 | 394 | 2 | +91 | 571 | 119.62 |
| 2026-12-02 | 580 | 297 | 4 | +283 | 854 | 188.27 |
| 2026-12-03 | 461 | 413 | 7 | +48 | 902 | 242.44 |
| 2026-12-04 | 469 | 407 | 5 | +62 | 964 | 240.24 |
| 2026-12-07 | 256 | 620 | 5 | -364 | 600 | 161.75 |
| 2026-12-08 | 435 | 441 | 5 | -6 | 594 | 100.55 |
| 2026-12-09 | 475 | 402 | 4 | +73 | 667 | 45.18 |
| 2026-12-10 | 58 | 823 | 0 | -765 | -98 | -33.9 |
| 2026-12-11 | 453 | 423 | 5 | +30 | -68 | -71.75 |

**A/D ratio 1.071 today** (453 advancing / 423 declining). Over the last 10 sessions the net advances total **-672** and the ADL slope is **-71.75 net advances per session** (10-session A/D ratio 0.858). The ADL is cumulative from 2026-09-17, so it is a LEVEL; the slope is the rate.

## Breadth percentile — where today's level sits in its own history

Percentiles are against the trailing 1-year distribution of the same series (260 sessions, 2025-12-01 → 2026-12-11). A level without a percentile is a number without a context.

| Metric | Value | Percentile | Band |
|---|---|---|---|
| `breadth_pct` | 31.67% | — | — |
| `breadth_pctile_1y` | 15.0 | — | BELOW_NORMAL |
| `breadth_pct_50dma` | 42.45% | — | — |
| `breadth_pctile_1y_50dma` | 20.0 | — | BELOW_NORMAL |
| `index_etfs_above_20dma` | 0 of 5 | 15.0 | BELOW_NORMAL |

## Breadth divergence — broad market versus index ETFs

| Metric | Value | Band | 1-year percentile |
|---|---|---|---|
| `breadth_divergence` | +31.67 pp | BROAD | 84.2 |

`breadth_divergence` = the large-cap universe's share above its own 20-DMA minus the index ETFs' share above their own 20-DMA. **BROAD** means the average large cap is materially healthier than the index; **NARROW** means the index is healthier than the average large cap — the cap-weighted index is carried by its biggest names while the average stock is not participating; **MATCHED** means they agree.

| Date | Divergence (pp) |
|---|---|
| 2026-12-07 | +34.26 |
| 2026-12-08 | +11.76 |
| 2026-12-09 | -3.47 |
| 2026-12-10 | +29.85 |
| 2026-12-11 | +31.67 |

## Index positioning — distance from the 50-DMA

| Symbol | Close | 20-DMA | 50-DMA | Distance from 50-DMA | ATR multiple |
|---|---|---|---|---|---|
| IWM | 263.25 | 270.32 | 274.97 | -4.26% | -2.55 |
| QQQ | 640.57 | 651.37 | 688.70 | -6.99% | -4.07 |
| QQQE | 110.95 | 112.15 | 115.84 | -4.22% | -3.08 |
| RSP | 211.91 | 216.24 | 216.26 | -2.01% | -1.92 |
| SPY | 705.29 | 725.29 | 748.92 | -5.83% | -5.22 |

## Live tape — 2026-12-14

Live quotes stamped **14:01:04-14:01:08 ET** with the market **open** - this session is **not settled**. Source of record: the `market-recap` MCP-over-HTTP bridge (Yahoo-sourced), cross-checked against CNBC by the bridge itself: **33 of 34** symbols `agree`, 1 `unavailable` (ES=F has no CNBC counterpart) and **0 disagreements**. These are intraday prints of a session still in progress; the day ranges and volumes below run to the quote time only.

| Instrument | Role | Last | Chg % | Volume | Note |
|---|---|---|---|---|---|
| ^GSPC | S&P 500 index | 7,041.49 | -0.35% | 1,763,752,000 | index level |
| ^IXIC | Nasdaq Composite | 23,540.90 | -0.20% | 4,916,715,000 | index level |
| ^DJI | Dow Jones Industrial Average | 48,800.60 | -0.39% | 333,349,349 | index level |
| ^RUT | Russell 2000 index | 2,636.16 | -0.38% | - | **quote stamped 13:46:05 ET - 15 min stale, see Flags** |
| | | | | | |
| SPY | S&P 500 | 703.20 | -0.30% | 27,608,965 | cap-weighted |
| RSP | S&P 500 | 211.65 | -0.13% | 6,550,483 | equal-weight |
| QQQ | Nasdaq-100 | 638.98 | -0.25% | 25,617,676 | cap-weighted |
| QQQE | Nasdaq-100 | 110.62 | -0.30% | 129,927 | equal-weight |
| IWM | Russell 2000 | 262.47 | -0.30% | 15,334,300 | cap-weighted |
| DIA | Dow Jones | 488.37 | -0.38% | 1,408,178 | cap-weighted |
| ES=F | S&P 500 future | 7,109.75 | -0.32% | 1,720,854 | **no CNBC cross-check; quote stamped 13:51:04 ET** |
| | | | | | |
| SMH | VanEck Semiconductor | 423.73 | -0.77% | 6,502,501 | semis |
| XLK | Technology | 155.37 | -0.45% | 6,743,929 | sector |
| XLC | Communication services | 109.52 | -1.32% | 4,395,455 | sector |
| XLE | Energy | 58.64 | -0.31% | 25,066,038 | sector |
| XLI | Industrials | 163.43 | -0.06% | 4,930,174 | sector |
| XLY | Consumer discretionary | 116.01 | +0.64% | 3,875,228 | sector |
| XLRE | Real estate | 43.84 | +0.61% | 4,739,352 | sector |
| XLF | Financials | 54.01 | -0.55% | 25,628,815 | sector |
| XLB | Materials | 49.49 | -0.74% | 7,310,626 | sector |
| XLU | Utilities | 42.41 | +1.44% | 16,345,674 | sector |
| XLV | Health care | 178.67 | -0.44% | 8,853,355 | sector |
| XLP | Consumer staples | 89.17 | -0.12% | 8,442,055 | sector |
| XBI | SPDR S&P Biotech | 155.96 | -0.24% | 4,293,850 | sector |
| | | | | | |
| TSLA | Tesla | 366.74 | +5.03% | 29,621,124 | mega cap |
| MU | Micron | 775.41 | +2.47% | 29,166,950 | mega cap |
| AMZN | Amazon | 254.46 | +0.82% | 19,671,100 | mega cap |
| AVGO | Broadcom | 353.55 | +0.78% | 20,288,738 | mega cap |
| GOOGL | Alphabet | 269.20 | +0.13% | 19,434,170 | mega cap |
| NVDA | Nvidia | 126.12 | -1.11% | 138,716,967 | mega cap |
| AAPL | Apple | 333.92 | -1.40% | 24,555,543 | mega cap |
| MSFT | Microsoft | 432.31 | -1.73% | 13,621,267 | mega cap |
| INTC | Intel | 53.20 | -2.66% | 52,207,518 | mega cap |
| META | Meta Platforms | 663.64 | -3.37% | 10,892,963 | mega cap |

**The bounce that opened this session has faded to flat-to-red.** The tape was green on the open - Reuters had the Dow +0.25%, the S&P 500 +0.66% and the Nasdaq Composite +1.07% at 10:17 ET as megacaps and chip stocks tried to recoup last week's AI-funding-driven selloff (last week: Dow -3.5%, S&P 500 -3.2%, Nasdaq Composite -2.5%). By the 14:01 ET pull the same indexes are **-0.35%**, **-0.20%** and **-0.39%** - SPY **-0.30%**, QQQ **-0.25%**, IWM **-0.30%**, DIA **-0.38%**. The green open was given back; this is a failed bounce, not a continuation.

**What replaced it is a defensive rotation.** Only three sector lines are green: utilities **+1.44%** - the strongest line on the board - real estate **+0.61%** and consumer discretionary **+0.64%**. The weak end is communication services **-1.32%**, materials **-0.74%**, semis (SMH) **-0.77%**, financials **-0.55%** and technology (XLK) **-0.45%**. Money moved out of the beta that led the open rally and into the classics that pay you to wait - which is the opposite of what a genuine risk-on repair looks like.

**Cap weight is not the weak leg, which matters.** RSP **-0.13%** against SPY **-0.30%** is **+0.17 pp** - the equal-weight S&P is holding up slightly better than the cap-weighted one - and QQQE **-0.30%** against QQQ **-0.25%** is **-0.05 pp**. So the fade is a rotation inside the market rather than a mega-cap collapse, and the megacap line is mixed rather than uniformly weak: TSLA **+5.03%**, MU **+2.47%**, AMZN **+0.82%**, AVGO **+0.78%**, GOOGL **+0.13%** against META **-3.37%**, INTC **-2.66%**, MSFT **-1.73%**, AAPL **-1.40%**, NVDA **-1.11%**.

**The two big single-name stories are idiosyncratic, not breadth.** TSLA **+5.03%** is recovering from last week's plunge of more than 14% after the EV maker scrapped a proposed merger with SpaceX, and the chip bid (MU, AVGO) is the AI-capex trade recovering. META **-3.37%** is the drag: a global Instagram, Facebook and WhatsApp outage this morning (Meta said it was an internal technical issue, not a cyberattack) plus Google's redesigned Gemini agent competing directly with Meta's consumer agent. Neither is a market-wide signal, and both are inside the settled layer's numbers being compared against.

**Overnight reference (the `market_snapshot` group, same source, as_of 19:01:09Z).**

| Instrument | Last | Chg % |
|---|---|---|
| ^N225 | 58,683.56 | +1.94% |
| ^HSI | 22,332.37 | +0.47% |
| 000001.SS | 3,632.59 | +0.10% |
| ^FTSE | 10,757.71 | -0.31% |
| ^GDAXI | 25,358.32 | +0.17% |
| ^TNX | 4.86 | -0.57% |
| DX-Y.NYB | 105.91 | +0.39% |
| CL=F | 78.26 | +1.37% |
| GC=F | 3,689.60 | -1.45% |
| BTC-USD | 46,715.80 | -1.82% |

## Volatility — single pair, live

**One pair, one moment: VIX 23.41 / VIX3M 24.37**, quote time **2026-12-14 13:51:01 ET** - the close of the 13:46:01-stamped 5-minute bar, the last **completed** bar at the 14:00:00 ET fire clock. Both symbols are read from that **same** bar (a pair that mixes two moments is not a pair).

| Field | VIX | VIX3M |
|---|---|---|
| Level | 23.41 | 24.37 |
| Prior session close | 23.25 | 24.49 |
| Change | +0.69% | -0.49% |

**VIX / VIX3M = 0.9606 - the front leg is back below the 3-month leg, so the regime `uncertainty` flag reads **false**.** The front end rose **+0.69%** to **23.41** while the 3-month leg fell **-0.49%** to **24.37** - a **0.96 point** front-to-back gap, against **-1.24 points** at the prior close, when the front leg was still above the back leg. So the curve has normalised: this is the unwind of last week's inversion, not a fresh volatility shock - even though the tape itself is going sideways to lower.

**Source and mode.** The pair comes from **Yahoo's chart API** (^VIX / ^VIX3M, 5-minute bars), **not** the Cboe delayed-quote CDN - that CDN answered **HTTP 403** (Cloudflare interstitial) from this egress, which is a **source-level block** and this run's one degraded source. The print is a **live** regular-hours quote (the feed carries no later bar for this session than the pinned one), and the two-pull stability check (`vix_stable`) reads **true**. The same pair, at the same quote time, is used everywhere in this document - no second volatility reading appears anywhere else in the artifact.

## Regime

| Flag | Value | Rule |
|---|---|---|
| `size_cut_pct` | 50 | size cut triggers only when the index is below its 20-DMA **and** breadth < 40% |
| `uncertainty` | false | VIX/VIX3M > 1.0 |
| `late_cycle` | false | any index ETF more than 6% above its own 50-DMA |
| `index_below_20sma` | true | fewer than 3 of the 5 index ETFs above their own 20-DMA |

## Flags

- **The BROAD divergence label is an artifact of the denominator, not a healthy tape.** It reads **+31.67 pp** only because the index-ETF side of the subtraction is **0%** - **0 of 5** index ETFs are above their own 20-DMA on the settled 2026-12-11 session, and 0 of 5 above their own 50-DMA. On a session when every index ETF is under its 20-day mean, the large-cap universe reads "broad" by construction. The A/D tally on the same population (**453 advancing against 423 declining**) tells the opposite story, and the level itself is **31.67%** - the **15.0th percentile**, **BELOW_NORMAL**.
- **Friday was a mild session that did not repair breadth.** The settled 2026-12-11 tally was **453 advancing / 423 declining / 5 unchanged**, ratio **1.071**, net **+30** - and yet breadth only moved from **29.85%** (12-10) to **31.67%**, still in the **15.0th percentile** with every index ETF below its own 20-DMA. A flat tape is not a repair.
- **The ADL slope has deteriorated further while the day itself was positive.** The cumulative ADL is **-68** net advances from **2026-09-17** (a level), the 10-session net is **-672** and the 10-session ratio **0.858**, and the **rate** - the OLS slope - is **-71.75 net advances per session**, the worst of the last ten sessions (12-09 read **+45.18**, 12-10 **-33.90**). The breadth deterioration is a trend, and Friday's small positive net did not change it.
- **The universe drifted, and the rebuild re-anchors history with it.** The universe is **881 names** today against the **879** published in the 2026-12-11 fire: the market-cap floor is applied to the latest `valuation` rows, so the count moves as those rows refresh - and a rebuild moves earlier published numbers with it. The **ADL level** is the visible casualty: it now prints **-68** for 2026-12-11 against the **+140** published for 2026-12-10 in the 12-11 fire, because the cumulative series is recomputed over the current population. The **daily net advances** are essentially unchanged (12-10: **-765** today vs **-761** published; 12-09: **+73** vs **+67**). Today's rebuild is the one published and the delta is disclosed rather than reconciled away.
- **META's -3.37% is an outage-and-competition story, not a breadth signal.** The global Instagram, Facebook and WhatsApp outage this morning (Meta: internal technical issue, not a cyberattack) and Google's redesigned Gemini consumer agent are company-specific; the same line is why XLC is the weakest sector at **-1.32%**. Do not read the communication-services line as a market signal.
- **INTC's -2.66% is the largest mega-cap decliner and this run has no sourced cause for it.** Nothing in the feeds consulted for this artifact explains the move, so it is published as a price without a catalyst rather than with an invented one. It is the second-largest drag in the mega-cap table and should be treated as unverified.
- **The Russell 2000 index quote is stale and is flagged, not smoothed.** `^RUT` came back stamped **13:46:05 ET** while every other quote in the table is stamped 14:01:04-14:01:08 ET, so its **-0.38%** is a quarter-hour-old print. It does not contradict the live IWM ETF (-0.30%), but the ETF is the live line.
- **ES=F has no independent cross-check and is a ten-minute-old print.** The bridge reports its CNBC comparison as `unavailable` (a future has no CNBC quote counterpart) and the quote is stamped **13:51:04 ET**, so the futures leg of the tape (-0.32%) is a **single-source, stale** number while every other symbol in the table is corroborated and live.
- **QQQE is far too thin to carry a fifth of the index leg.** Its session volume at the quote time is **129,927** shares against SPY's **27,608,965** - and QQQE is one of the five identifiers that set the index side of `breadth_divergence`. Its individual print is real; its weight in the divergence is not proportionate to its liquidity.
- **The Friday end-of-day counterpart for the settled session does not exist.** Cron #09 publishes `daily-screens/<date>/breadth.md` at 18:30 ET; the 2026-12-10 directory carries one and the **2026-12-11 directory does not**, so the session this artifact describes has no settled close read to compare against. The available cross-check is cron #09's **2026-12-10** end-of-day read: **30.58%** above the 20-DMA on **1,076** names against this rebuild's **29.85%** on **881** names for the same session - the same conclusion from a different population and a different market-cap source, **0.73 pp** apart.
- **The settled session and the live tape describe different sessions.** The settled 2026-12-11 session was a mildly positive, non-repairing day (net **+30**, breadth **31.67%**), while the live 2026-12-14 tape is **-0.30%** to **-0.39%** across the indexes after giving back a green open. The settled layer is one session stale; it does not describe the session in progress, and the divergence number above is a **2026-12-11** posture comparison, not a live one.

## Method, source health & caveats

**Sources and status.** `shibui` over the MCP-over-HTTP bridge - **ok** (settled closes, indicators and the `valuation` market-cap filter for the universe); `market-recap get_quotes` x2 via the bridge - **ok** (34 symbols, retrieved 19:01:04-19:01:08Z, CNBC cross-check 33 agree / 1 unavailable / 0 disagree); `market-recap market_snapshot` - **ok** (as_of 19:01:09Z); Yahoo chart API - **ok** (volatility pair, 5-minute bars); Cboe delayed-quote CDN - **failed: HTTP 403 (Cloudflare interstitial)**, the one degraded source, with Yahoo as the documented fallback; `web_search` - **ok** (catalyst context only, for the TSLA and META lines). The bridge availability probe reports **catalog_ok total=138 finance_tools=0** with the bridge itself **ok** (packs: tradier, marketdata-app, market-recap).
**Universe.** NYSE/NASDAQ/AMEX, market cap > $10B, market cap taken from the latest `valuation` row - **881 names**. The universe is **not frozen** (879 in the 2026-12-11 fire, 881 today): the count moves as those rows refresh, and a rebuild re-anchors the published history with it - disclosed, not reconciled. The venue list and the $10B floor are unchanged, so the series stays comparable.
**The settled layer is 2026-12-11; the live layer is 2026-12-14.** shibui is T+1, so the newest settled session available at the 14:00 ET fire is the **2026-12-11** close - one session behind the tape. The two are reported separately and never blended. The A/D figures are the **settled 2026-12-11** tally computed from shibui's own closes over the same indicator-joined large-cap population as the breadth percentage (advancing + declining + unchanged = 881 = the published universe of 881). There is no live A/D feed, so the live tape section carries no participation count and does not imply one.
**Windows.** The breadth percentile is ranked against the trailing series of **260 sessions** (2025-12-01 -> 2026-12-11, 380-day lookback); the ADL is cumulative from **2026-09-17** (a level, -68 net advances) and the slope is the rate over the last 10 sessions. The CSV carries the trailing 30 sessions with exactly one `is_data_date=yes` row.
**The ATR-extension column is really a distance from the 50-DMA.** The engine computes the 252-day ATR average inside a CTE already filtered to one date, so it degenerates to the 14-day ATR and the published extension is the **distance from the 50-DMA** (the ATR multiple column is against the 14-day ATR). The `late_cycle` flag was therefore computed rather than defaulted, and the `atr_extensions` map is non-empty (5 of 5 index ETFs) - and every one of them is **below** its own 50-DMA (SPY -5.83%, QQQ -6.99%, QQQE -4.22%, IWM -4.26%, RSP -2.01%).
**No live advance/decline tally exists on any reachable feed.** The counts in this artifact are the settled 2026-12-11 tally described above; no live A/D figure is published, and the live tape section deliberately carries no participation count.
