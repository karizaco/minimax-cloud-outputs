---
date: 2026-12-22
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:45
session: 476953699860549
scheduled_at_ms: 1797996601392
status: ok
source: MCP bridge market-recap (get_quotes, price_history) - TradingView scanner - CBOE daily statistics - CBOE VIX/VXN history files - cron #20 us-eod/2026-12-22.csv - refs/watchlist.yaml - web_search/web_fetch
primary_source: MCP bridge market-recap (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-22.csv - 4,862 names, 4,753 priced
degraded_sources: 3
---

# Post-market brief — Tuesday, 22 December 2026

**DEGRADED 3 · chip-export bill split the tape · index down but equal-weight up**

## TL;DR

The House passed the Export Controls Modernization Act 331-0 on Monday and China's Commerce
Ministry answered within hours by promising countermeasures, and the tape split cleanly in two:
the Philadelphia Semiconductor Index fell **4.57%** while the S&P 500 closed at **7,318.07,
-0.42%**. Rare earths were the hedge — MP Materials +13.95% on 4.9x relative volume, USA Rare
Earth +7.31%. Participation was negative but not disorderly: **2,014 advancers against 2,546
decliners** and 193 unchanged, with **median_name_move_pct at -0.157%** across the 4,753 priced
names in cron #20's universe, and **liquid_adv_dec_ratio at 0.993** (862 versus 868 above the
$2B market-cap floor). The size factor flipped for the first time this week:
**cap_weight_penalty_bp at -25** (SPY -0.38% versus RSP -0.13%), because the damage sat in
mega-cap semis rather than spreading across the market. Volatility did not follow price — VIX
closed **17.35, +2.06%**, the Nasdaq volatility index **23.72, +4.49%**, and the CBOE total
put/call ratio was **0.89** for the 22 December session. The overnight is extending the session,
not reversing it: ES -0.27% and NQ -0.56% against their 22 December settlements.

## Tomorrow's setup — Wednesday, 23 December 2026

### Futures and the overnight setup

The futures quotes are fresh — every row stamped 22:21 ET, nine minutes before the fire — so this
is the live overnight, not a stale settlement. They are published against **two** denominators,
because they answer different questions.

| contract | last | vs 22 Dec settlement | vs 22 Dec cash close | as of (ET) |
|---|---|---|---|---|
| ES=F | 7,363.25 | **-0.27%** (settle 7,383.50) | +0.62% (SPX 7,318.07) | 22:21 |
| NQ=F | 27,658.75 | **-0.56%** (settle 27,814.50) | +0.47% (NDX 27,528.26) | 22:21 |
| YM=F | 50,141.00 | **-0.07%** (settle 50,174.00) | +0.72% (DJI 49,781.23) | 22:21 |
| RTY=F | 2,693.00 | **-0.14%** (settle 2,696.80) | +0.60% (RUT 2,676.87) | 22:20 |
| ZN=F | 105.9219 | **-0.06%** (settle 105.9844) | n/a | 22:21 |

**Judge the overnight on the settlement column.** The cash-close column is a different number and
it is not a disagreement: the ES futures sat **+65.4 points (0.89%)** above the S&P 500 cash close
at the 22 December settlement, and +65.6 points above it at the 21 December settlement. That gap
is interest carry — the 10-year yield closed at **5.011%** — and it is stable across both
sessions, so the ES-vs-SPX comparison carries roughly 0.9 points of carry that has nothing to do
with overnight risk. Strip it out and the overnight is simply the session's down move extending
by another 0.27% in the S&P and 0.56% in the Nasdaq. Same arithmetic on NQ: +286.2 points
(1.04%) of carry against the NDX cash close.

The overnight has a second leg, and it is Asia's — the half that looks calmer.

| index | level | change | as of (ET) |
|---|---|---|---|
| Nikkei 225 | 60,341.97 | -1.10% | 21:35, 22 Dec |
| Kospi | 5,202.99 | +0.57% | 22:13, 22 Dec |
| Hang Seng | 22,763.96 | +2.40% | 22:18, 22 Dec |

These are live prints and they are stamped. The Nikkei is the one that matters for tomorrow's
semis: it was down 1.10% at 21:35 ET, so the chip-export shock is not being read as a US-only
problem in Tokyo, while the Hang Seng is up 2.40%. Europe's 22 December closes were firm —
FTSE 100 +1.10% to 10,802.32, DAX +1.87% to 25,939.93 — which is the mirror image of the US tape:
Europe bought defensives and the US sold chips.

### Economic calendar

Wednesday 23 December, from Morningstar's market calendar. Its page renders its clock in UTC;
the 13:30 and 15:00 rows convert cleanly to the standard 08:30 ET and 10:00 ET slots, while the
EIA and MBA rows did not convert cleanly and are therefore shown without a time.

| release | period | when (ET) |
|---|---|---|
| PCE price index, and core PCE | Nov | 08:30 |
| Personal income and personal spending | Nov | 08:30 |
| GDP, third estimate | Q3 | 08:30 |
| Durable goods, and ex-transportation | Nov | 08:30 |
| New home sales | Nov | 10:00 |
| EIA crude oil inventories | week of 19 Dec | afternoon (time not resolved) |
| EIA natural gas inventories | week of 19 Dec | afternoon (time not resolved) |
| MBA mortgage applications | week of 19 Dec | time not resolved |

Core PCE is the day's real event: it is the rate input the bond market has been waiting for
after a week in which the 10-year yield barely moved (5.011%, +0.02%). The third GDP estimate and
the durable-goods ex-transportation line are the secondary prints.

### Earnings calendar

The 23 December roster is thin — it is the thin week before Christmas. Published as the
**intersection of two vendors** (stockevents.app and bigearnings.ai), with the disagreement
disclosed rather than one vendor being preferred silently.

| ticker | company | when (ET) | EPS estimate | revenue estimate |
|---|---|---|---|---|
| JOB | GEE Group | during market hours | -0.90 | 34.3M |
| BLIN | Bridgeline Digital | after the close | 0.01 | 5.0M |
| RIBT | RiceBran Technologies | before the open | -0.40 | 7.8M |
| CVM | Cel-Sci | before the open | n/a | n/a |

Vendors disagree on the count: bigearnings.ai lists 23 companies for the day and stockevents.app
lists a comparable roster, but their intersections differ by listing venue. Two entries worth
flagging: bigearnings.ai placed **Micron Technology** on 23 December, while Micron's own investor
relations release confirms its fiscal first-quarter call was **17 December** — that entry is
excluded. Limoneira is placed on 22 December by bigearnings.ai and on 23 December by
stockevents.app, so it is not carried in the roster. A third vendor's calendar returned an empty
list for the date and is not used.

### News to watch for the top movers

- **MP Materials (40.83, +13.95%)** — China's Commerce Ministry promised countermeasures against
  Washington's chip bill, and the market bought the rare-earth chain as the hedge. MP traded 4.9x
  its average volume. The company is still at more than 400x forward earnings, so the multiple is
  the risk, not the policy.
- **AXT Inc (34.58, -15.04%)** — specialty wafers for optical and wireless chips; it was the
  session's worst large-cap name, and it rose +0.81% after hours. Watch whether the
  export-control text bites on equipment or on wafer supply.
- **Cadence Design Systems (277.70, -13.86%)** — chip-design software, the most expensive casualty
  in the group; it bounced +0.52% after hours. The bill's landing is the tell, not the day's close.

### Tomorrow's three things to watch

- **CDNS** — 277.71 close, 277.71 gap-fill, 279.15 after-hours — the export-control bill still
  awaits the President's signature, and the design-software complex carries the day's worst losses.
- **USAR** — 5.58 close, 5.58 gap-fill, 5.60 after-hours — China's countermeasures target the
  supply chain the bill created, and the rare-earth chain is where that trade is priced.
- **JOB** — 7.13 close, 7.13 gap-fill — reports during market hours on 23 December, EPS estimate
  -0.90 on 34.3M revenue; the guidance is the tell.

## Day's tape

### Market read

The participation read comes from one population: cron #20's 22 December universe (4,862 names,
4,753 priced). The liquid set is the names with market cap at or above $2B (1,769 names).

| metric | value | note |
|---|---|---|
| advancers | 2,014 | closing higher |
| decliners | 2,546 | closing lower |
| unchanged | 193 | closing flat |
| median_name_move_pct | -0.157 | median move across 4,753 priced names |
| cap_weight_penalty_bp | -25 | SPY -0.38% vs RSP -0.13%; negative = equal-weight outperformed |
| liquid_adv_dec_ratio | 0.993 | 862 advancers vs 868 decliners above $2B |

Two readings matter together. The median name fell 0.16% while the cap-weighted index fell
0.38%, so the market's damage was concentrated, not broad: the equal-weight book lost half as
much as the cap-weighted one, and the liquid set was essentially a coin flip (0.993). That is a
policy shock landing on a handful of mega-caps, not a de-risking cycle.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-16 | +1.101 | +0.733 | +37 |
| 2026-12-17 | +3.302 | +1.728 | +157 |
| 2026-12-18 | +1.147 | +1.162 | -1 |
| 2026-12-21 | +0.562 | -0.116 | +68 |
| 2026-12-22 | -0.380 | -0.126 | -25 |

Four straight sessions of cap-weight leadership (+37, +157, -1, +68) and then a flip to -25. The
sign change is the story: the week's gains had been narrow and mega-cap-led, and the policy shock
reversed exactly that concentration.

### Index, ETF and volatility levels

| instrument | close | change | day range | source |
|---|---|---|---|---|
| S&P 500 | 7,318.07 | -0.42% | 7,277.36 - 7,322.54 | dated history |
| Nasdaq Composite | 24,745.98 | -1.08% | 24,559.45 - 24,793.60 | dated history |
| Dow Jones | 49,781.23 | -0.04% | 49,585.40 - 49,907.04 | dated history |
| Russell 2000 | 2,676.87 | -0.70% | 2,668.72 - 2,692.13 | dated history |
| Nasdaq 100 | 27,528.26 | -1.33% | 27,290.38 - 27,551.22 | dated history |
| Philadelphia Semiconductor | 9,662.63 | -4.57% | 9,494.75 - 9,685.11 | dated history |
| VIX | 17.35 | +2.06% | 17.08 - 18.22 | dated history, CBOE cross-check |
| VXN | 23.72 | +4.49% | 23.58 - 24.93 | dated history, CBOE cross-check |
| SPY | 728.70 | -0.38% | 724.55 - 729.05 | dated history |
| QQQ | 669.19 | -1.30% | 663.36 - 670.27 | dated history |
| IWM | 265.58 | -0.75% | 264.78 - 267.22 | dated history |
| RSP | 214.52 | -0.13% | 213.68 - 215.04 | dated history |
| DIA | 497.12 | -0.05% | 495.16 - 498.28 | dated history |
| SMH | 443.85 | -4.74% | 437.59 - 445.25 | dated history |
| GLD | 329.68 | -0.49% | 328.35 - 331.67 | dated history |
| TLT | 79.88 | -0.13% | 79.79 - 80.10 | dated history |

The two volatility indices disagree about how much of this was risk: VIX +2.06% is noise, while
VXN +4.49% says the Nasdaq's own options book repriced. Both closes come from the dated history
series and both were cross-checked against CBOE's own dated close files, which agree to the cent
(17.35 and 23.72).

### Cross-asset

| asset | level | change | note |
|---|---|---|---|
| Gold future (Dec) | 3,617.60 | +0.29% overnight | vs 3,607.30 settlement, 22:21 ET |
| GLD (session) | 329.68 | -0.49% | after-hours print 329.999, +0.10% |
| 10-year Treasury yield | 5.011% | +0.02% | ^TNX, 22 Dec close |
| Crude future | 84.05 | -0.34% overnight | vs 84.34 settlement |
| Bitcoin | 47,011.85 | -2.00% | 22:31 ET |
| Dollar index | 106.215 | +0.10% | 22:23 ET |
| FTSE 100 | 10,802.32 | +1.10% | 22 Dec close |
| DAX | 25,939.93 | +1.87% | 22 Dec close |
| Nikkei 225 | 60,341.97 | -1.10% | live, 21:35 ET |
| Kospi | 5,202.99 | +0.57% | live, 22:13 ET |
| Hang Seng | 22,763.96 | +2.40% | live, 22:18 ET |

Gold is published twice on purpose: the ETF's after-hours print (+0.10%) is a thin book repricing
lazily while the December future traded continuously (+0.29% against its settlement). The future
is the overnight signal; the ETF is the session leg. Neither is wrong and they are not blended.

### Day's movers

| ticker | name | change | close | rel. volume | sector |
|---|---|---|---|---|---|
| MP | MP Materials | +13.95% | 40.83 | 4.92 | Materials |
| USAR | USA Rare Earth | +7.31% | 5.58 | 2.72 | Materials |
| TREX | Trex | +6.18% | 51.55 | 1.39 | Industrials |
| MSTR | Strategy | +6.09% | 61.51 | 1.16 | Information Technology |
| KBR | KBR | +5.87% | 37.88 | 1.64 | Industrials |
| EXE | Expand Energy | +4.96% | 85.89 | 1.04 | Energy |
| AXTI | AXT | -15.04% | 34.58 | 1.10 | Information Technology |
| CDNS | Cadence Design Systems | -13.86% | 277.70 | 1.78 | Information Technology |
| COHR | Coherent | -12.62% | 248.60 | 1.42 | Information Technology |
| LEGN | Legend Biotech | -12.14% | 17.16 | 2.05 | Health Care |
| SNPS | Synopsys | -10.69% | 422.10 | 1.51 | Information Technology |
| IONQ | IonQ | -9.74% | 32.70 | 0.91 | Information Technology |

Universe: names at or above $2B market cap, ex-distribution rows excluded. Five of the six worst
names are semis or semiconductor equipment, and the day traded on the export-control vote rather
than on any single company's news.

### Watchlist EOD review

The published watchlist (refs/watchlist.yaml, 8 names) — price, day change, day range, volume
against average, and the after-hours print.

| ticker | close | day change | day range | volume vs average | after-hours |
|---|---|---|---|---|---|
| AAPL | 341.50 | -0.15% | 340.70 - 345.60 | 32.5M, 0.71x | 341.01 (-0.16%) |
| MSFT | 458.90 | +0.02% | 455.40 - 462.60 | 18.2M, 0.63x | 458.32 (-0.13%) |
| NVDA | 134.90 | -4.60% | 133.90 - 136.40 | 203.1M, 0.57x | 135.88 (+0.71%) |
| GOOGL | 289.90 | -0.10% | 286.70 - 290.20 | 22.0M, 0.59x | 292.12 (+0.76%) |
| AMZN | 272.80 | +1.19% | 269.90 - 273.00 | 39.9M, 0.90x | 273.30 (+0.17%) |
| IWM | 265.58 | -0.75% | 264.78 - 267.22 | n/a | 265.85 (+0.10%) |
| GLD | 329.68 | -0.49% | 328.35 - 331.67 | n/a | 330.00 (+0.10%) |
| TLT | 79.88 | -0.13% | 79.79 - 80.10 | n/a | 79.77 (-0.14%) |

Nvidia took the rating downgrade — S&P Global Ratings cut it to AA- — on top of the export bill,
and it is the one watchlist name with real damage. Volume ran at 0.57x its average, which says
the selling was not panic; in the after-hours book Nvidia was +0.71%, and Alphabet +0.76%. The
volume-versus-average column is n/a for the three ETFs because cron #20's universe covers common
stock only.

## Sector rotation

Cap-weighted and median returns per GICS sector, from cron #20's 22 December universe. Share
classes are de-duplicated on cap_source_symbol, the carrier rows (CAP_CARRIED) are dropped in
favour of the primary listing, and NO_CAP, NO_SECTOR and EX_DISTRIBUTION rows are excluded from
the cap-weighted columns — 505 Information Technology names and 181 Energy names carry the
published weights.

| sector | cap-weighted % | median % | sector ETF | ETF % | gap |
|---|---|---|---|---|---|
| Energy | +1.443 | +1.006 | XLE | +1.49 | -0.05 |
| Consumer Staples | +0.862 | +0.114 | XLP | +0.80 | +0.06 |
| Real Estate | +0.678 | +0.665 | XLRE | +0.68 | 0.00 |
| Information Technology | -2.344 | -1.613 | XLK | -2.28 | -0.06 |
| Industrials | -0.476 | -0.408 | XLI | -0.19 | -0.29 |
| Materials | +0.088 | -0.356 | XLB | +0.08 | +0.01 |

Top three: Energy, Consumer Staples, Real Estate. Bottom three: Information Technology,
Industrials, Materials. Every cap-weighted sector return sits inside +/-20% and every
cap-weighted-to-ETF gap is under 0.5 percentage points, so no sector row is being carried by one
constituent. Health Care is worth a note even though it is mid-table on the cap-weighted
measure: its median name fell 1.03% against a +0.074% cap-weighted return, so the damage there
was in the mid-cap names rather than the mega-caps.

## After-hours movers

The screen is the contract's screen: names above $1B market cap with more than 50,000 after-hours
shares, pulled from the TradingView scanner, sorted by absolute move. Every row carries the full
level set.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| SA | 21.52 | 22.90 | 22.90 | 21.48 | 76,315 | +6.41% | 6.60% | 21.52 |
| AIP | 19.44 | 20.66 | 20.66 | 19.44 | 63,093 | +6.28% | 6.28% | 19.44 |
| SNX | 238.41 | 250.00 | 250.00 | 238.37 | 157,516 | +4.86% | 4.88% | 238.41 |
| HIW | 28.73 | 30.00 | 30.00 | 28.73 | 272,872 | +4.42% | 4.42% | 28.73 |
| GENB | 12.25 | 12.73 | 12.73 | 12.00 | 58,462 | +3.92% | 5.96% | 12.25 |
| HUBG | 20.54 | 18.49 | 20.54 | 17.90 | 166,668 | -9.98% | 12.85% | 20.54 |
| SPNT | 25.50 | 23.20 | 25.50 | 23.20 | 254,891 | -9.02% | 9.02% | 25.50 |
| LIFE | 45.90 | 43.309 | 45.90 | 43.309 | 233,070 | -5.65% | 5.64% | 45.90 |
| RPM | 100.93 | 96.8377 | 100.93 | 96.8377 | 212,192 | -4.06% | 4.05% | 100.93 |
| SONO | 20.57 | 19.75 | 21.00 | 19.75 | 577,196 | -3.99% | 6.08% | 20.57 |

Every row passed the identity check (postmarket_change equals (postmarket_close - close) / close
times 100) and every row traded on a major US venue. The gap fills at the prior close in every
case because the 16:00 close traded through the after-hours session. TD Synnex at +4.86% is the
session's only large-cap after-hours gainer with a catalyst behind it (fiscal Q4 results and the
AI hardware distribution channel); Seabridge Gold's +6.41% is a gold-price read, not a company
story. Hub Group -9.98% and SiriusPoint -9.02% are the night's real damage.

**This table is not the whole after-hours tape.** The screen carries a $1B market-cap floor, and
the night's actual leaderboard sits below it: HTCR +117.8% on 17.8M shares, JDZG +26.2%,
NCPL +21.8%, ZBAO +18.8%, XRX +18.4%, MDXG +10.3%. A separate 17:41 ET vendor snapshot printed
CYPH +12.92% and CUE +7.73% at that hour — both below the screen's floor — and its session table
agrees with this one on the names that are published here (SPNT -9.02%, HUBG -9.98%, RPM -4.05%,
SA, SNX, HIW). The after-hours tape keeps moving after the fire; these are the scanner's prints
as of the snapshot window.

## After-hours earnings reactions

Only one company in the session's tape reported after the close.

- **KB Home (38.70 close, +2.65% in the session, 37.41 after-hours, -3.33%)** — the only
  earnings-flagged name on the 22 December after-hours tape. EPS estimate 1.21 on 1.56B revenue.
  It rose 2.53x its average volume into the print and then gave back the whole move and more
  after hours, which is a guide reaction, not a headline reaction. The after-hours range was wide
  (35.50 - 38.70), so the book never settled.
- **Paychex (109.50 close, +1.86%, 109.40 after-hours, -0.09%)** — reported before the open on
  22 December with an EPS estimate of 1.28 on 1.62B revenue; the session reaction was +1.86% on
  2.24x relative volume, and the after-hours book barely moved.
- The rest of the after-hours tape is not earnings-driven. On the 22 December after-hours screen,
  10 of the top 20 movers by absolute size carried no earnings flag at all, and the vendors
  agree on that.

## Open research queue

1. **Is -25bp the start of a mega-cap-led de-risking, or a one-day policy shock?** It matters
   because four straight sessions of cap-weight leadership (+37, +157, -1, +68) just ended, and
   the export bill is a policy the market can reprice as soon as it is signed or softened. It
   would be resolved by tomorrow's cap-weighted-versus-equal-weight split: if the penalty stays
   negative while semis gap down again, the damage is being priced as a durable margin shock
   rather than a headline.
2. **How wide should the ES-SPX basis be, and does the March roll distort the overnight read?**
   It matters because every overnight number in this brief rests on the futures-versus-cash
   comparison, and the +65 point (0.89%) carry is at the wide end. It would be resolved by
   tracking the daily ES settlement against the SPX close against the 10-year yield, and by
   checking whether the 21 December series discontinuity (a 150-point step) was the contract roll.
3. **Which side of the rare-earth chain actually owns the margin?** It matters because MP is now
   at more than 400x forward earnings on a policy promise, and the China countermeasures are
   still only a threat. It would be resolved by magnet price disclosures and by USA Rare Earth's
   own production ramp, which its recent dilutive offering has pushed back.

## Source health

| source | what was used | status |
|---|---|---|
| MCP bridge market-recap get_quotes | indices, ETFs, futures, FX, crypto, Asia and Europe | degraded — the index rows for the S&P 500, Dow and Russell carried a stale previous_close (18 December levels against 22 December prices), so every published index change is taken from price_history instead |
| MCP bridge market-recap price_history | dated closes for indices, ETFs, volatility indices, SPY/RSP series, ES/NQ settlements | ok |
| TradingView scanner (america/scan) | after-hours screen above $1B market cap, both directions, 200 of 2,093 rows each | ok |
| TradingView scanner (america/scan), no cap floor | small-cap after-hours leaderboard | ok — 50 of 2,728 rows |
| CBOE daily statistics page | total put/call 0.89, index 1.04, ETP 0.94, equity 0.57, VIX 0.85, SPX group 1.07, XSP 0.93 | ok — payload carries selectedDate 2026-12-22 and prevTradingDay 2026-12-22, both equal to the fire date |
| CBOE VIX_History.csv and VXN_History.csv | 22 December closes 17.35 and 23.72 | ok — cross-checks the dated history to the cent |
| cron #20 us-eod/2026-12-22.csv | universe, participation read, sector rotation, day movers, watchlist EOD | ok — 4,862 rows, 4,753 priced |
| refs/watchlist.yaml (minimax-cloud-outputs) | the 8 watchlist names | ok |
| Morningstar market calendar | 23 December release roster | ok — the page renders its clock in UTC; the EIA and MBA rows did not convert cleanly and carry no time |
| Yahoo Finance economic calendar | 23 December releases | degraded — the page could not be read (web_fetch "file load failed"), so the release times are single-sourced |
| stockevents.app and bigearnings.ai | 23 December earnings roster | degraded — bigearnings.ai placed Micron Technology on 23 December, which its own investor relations release contradicts (17 December); the roster is the intersection of the two vendors with that entry excluded |
| Reuters (via MarketScreener), Yahoo Finance, Silicon Sideline, InsiderFinance | the export-control vote, the rare-earth reaction, the session's biggest fallers, the 17:41 ET after-hours cross-check | ok |
| probe_mcp.py | catalog probe | ok — catalog_ok total=178 finance_tools=0, no financial MCP registered; the bridge is the market-data path |

No financial MCP is registered on this runtime and none is needed: the MCP-over-HTTP bridge is
reachable and answered every call. Nothing was fabricated to fill a gap; where a field was not
read it is published as n/a.

## Method notes

- **Every index change in this brief comes from the dated history series, not from the quote
  row.** The quote rows for the S&P 500, Dow and Russell carried a stale previous_close from
  18 December while their price fields were current, which would have printed the Dow as +0.42%
  instead of -0.04% and the S&P as +0.23% instead of -0.42%. Both volatility indices are read from
  the dated history and cross-checked against CBOE's own dated close files.
- **The overnight is published against two denominators because the futures' carry is large.** The
  ES-SPX basis was +65.4 points at the 22 December settlement and +65.6 at the 21 December one, so
  the futures-versus-cash-close comparison is roughly 0.9 points of interest carry plus the
  overnight move. The settlement comparison is the one that describes the overnight.
- **The Asia leg is live and stamped.** The Nikkei reading is from 21:35 ET, the Kospi from 22:13
  ET and the Hang Seng from 22:18 ET, and an unstamped live number is not published.
- **The after-hours movers table is the contract's screen, not the session's leaderboard.** The
  $1B market-cap floor hides the biggest moves of the night; those names are listed in
  ## After-hours movers and the screen floor is stated there.
- **The sector table excludes the rows that would corrupt it**: carrier rows (a second share class
  carrying the parent's market cap), names with no market cap, names with no sector, and
  ex-distribution rows. Names in the no-sector bucket are not ranked as a sector.
- **The after-hours prints are the scanner's snapshot as of the fire window and keep moving.** A
  second vendor at 17:41 ET agrees on every published name; where its numbers differ materially
  it is named rather than blended.
- **The participation population is unchanged from cron #20's file**, so today's counts are
  comparable with the prior session's published breadth.
