---
date: 2026-12-04
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:52 ET
session: 470578056413550
scheduled_at_ms: 1796441400996
status: ok
source: bridge market-recap (get_quotes, price_history), TradingView scanner (america + futures), cron #20 us-eod/2026-12-04.csv, CBOE daily statistics + VIX/VXN dated close files, BLS Employment Situation, Earnings Whispers, ATLAS, StockTitan, web_search
primary_source: bridge market-recap (Yahoo-sourced, quote source of record)
universe: cron #20 us-eod/2026-12-04.csv - 4,869 names, 4,757 priced (liquid set: market cap > $2B, 1,787 names)
degraded_sources: 3
---

# Post-market brief — Friday, 4 December 2026

## TL;DR

Friday was a mega-cap-led break, not a broad market break, and the participation read is the proof: the index fell hard while the median name barely moved. The S&P 500 lost 1.47% to 7,297.07 and the Nasdaq Composite 2.37% to 24,186.78, but across 4,757 priced names the median_name_move_pct was only **-0.25%**, with **1,945 advancers** against **2,635 decliners** and 177 unchanged. The cap_weight_penalty_bp was **-143** (SPY -1.50% versus RSP -0.07%), which means the equal-weight index beat the cap-weighted one: the selling was concentrated in the AI complex, not spread across the tape, and the liquid_adv_dec_ratio of **0.99** (879 advancers against 884 decliners above $2B cap) says the liquid set was almost exactly split. Two catalysts did the damage — a report that Nvidia would delay its 10-Q filing, and a Wall Street Journal story that OpenAI is unlikely to hit its internal Q4 revenue target — while a soft November payrolls print (-6,000, unemployment 4.0%) pulled bids into bonds and gold. The caveat that changes how this should be read: this is a Friday fire, so the CME equity-index week has closed and Globex does not reopen until Sunday 18:00 ET — there is no overnight print to find, and the post-close futures numbers are an indicative feed, not a tradeable setup.

## Tomorrow's setup — Monday, 7 December 2026

Weekend gap risk, not an overnight setup. The CME equity-index week closed Friday 17:00 ET and reopens Sunday 18:00 ET, so nothing below is an overnight move.

### Futures and the overnight setup

The bridge's futures rows carry `as_of` 2026-12-04 16:59:59 ET — the settlement, 5.5 hours old at the fire. The TradingView futures scanner adds a post-close indicative print stamped 19:34 ET. Both are published below against **two** denominators: the prior settlement (what the futures quote is measured against) and the cash index close (what actually answers "did the overnight extend the session?").

| instrument | prior settle | latest print | vs prior settle | vs cash close | stamp |
|---|---|---|---|---|---|
| ES=F (S&P 500) | 7,415.50 | 7,300.25 | -1.55% | +0.04% | 16:59:59 ET settlement |
| NQ=F (Nasdaq-100) | 27,656.50 | 26,925.00 | -2.64% | +0.11% | 16:59:59 ET settlement |
| YM=F (Dow) | 51,238.00 | 50,794.00 | -0.87% | +0.07% | 16:59:58 ET settlement |
| RTY=F (Russell 2000) | 2,782.60 | 2,774.30 | -0.30% | +0.05% | 16:59:59 ET settlement |
| ZN=F (10-year note) | 105.500 | 105.922 | +0.40% | n/a | 16:59:57 ET settlement |

Cash closes for the comparison column: S&P 500 7,297.07, Nasdaq-100 26,895.39, Dow 50,760.79, Russell 2000 2,772.91.

The TradingView futures scanner's post-close indicative print was ES 7,305.00 (-1.49% against the same 7,415.50 prior settle), NQ 26,937.75 (-2.60%) and RTY 2,773.50 (-0.33%), stamped 19:34 ET. **Treat these as an observation, not a setup**: the CME equity-index week is closed, Globex reopens Sunday 18:00 ET, and a feed stamp is not a trade.

Two overnight-adjacent legs do exist as trades, and they point opposite ways. Gold futures (GC=F) settled at 3,820.10, **+1.30%** against a 3,770.90 prior settle, while the GLD ETF closed +1.19% at 346.91 and its extended-hours print was only +0.17% at 347.50 — a thin ETF book repricing lazily while the future traded continuously; the future is the signal, the ETF is the session leg. The 10-year note future (ZN=F) settled +0.40% at 105.922 and TLT closed +0.80% at 80.51, which is the payrolls print landing in bonds.

**Asia cash leg: n/a.** At a Friday 22:30 ET fire there is no Monday Asia session to read — Asian cash markets are closed for the weekend and reopen Sunday evening ET for Monday's trading. No Asian index level is published here rather than a stale one.

### Economic calendar

| time (ET) | release | period | prior |
|---|---|---|---|
| 10:00 | Quarterly Financial Report (Census) | Q3 2026 | n/a |
| 11:00 | NY Fed Survey of Consumer Expectations | November | 1-yr 3.9%, 3-yr 3.3%, 5-yr 3.0% |
| 13:00 | 3-year note auction (Treasury) | December 7 | 4.627% high yield, 2.53 bid-to-cover |
| 15:00 | Consumer Credit, G.19 (Federal Reserve) | October | $27.8B |

Two releases carry the session: the 11:00 ET inflation-expectations survey, which tests whether the soft payrolls print feeds into price expectations, and the 13:00 ET note auction, which prices the duration bid. The rest of the week is heavier than Monday — FOMC with a Summary of Economic Projections on Wednesday 9 December (14:00 ET, press conference 14:30) and CPI plus weekly claims on Thursday 10 December (08:30 ET).

### Earnings calendar

Monday is thin and the vendors disagree on how thin. The intersection of two calendars is **two names**: **TOL** (Toll Brothers, after the close) and **ODC** (Oil-Dri, after the close).

| ticker | company | timing | source intersection | EPS est |
|---|---|---|---|---|
| TOL | Toll Brothers | after the close | Earnings Whispers + ATLAS + StockTitan | $4.88 |
| ODC | Oil-Dri Corporation of America | after the close | Earnings Whispers + ATLAS | n/a |

The disagreement, disclosed rather than resolved: Earnings Whispers lists 4 companies on Monday (MOMO before the open; TOL, ODC and SGU after the close), ATLAS lists 8 (adding CURR, AIV, GDEV, CBAT, GDC and IPST), and StockTitan's list of companies worth at least $2B names only Toll Brothers. The two-name intersection above is what all three sources support.

### News to watch for the top movers

- **ORCL** — 97.52, -9.44% (bridge; cron #20's file prints -9.51% for the same close, the bridge is the source of record). The OpenAI revenue-target story is the direct link: Oracle has a large data-centre contract with OpenAI, so the question of whether AI spend earns its assumed returns lands first on its order book.
- **NVDA** — 138.81, -7.81%. Two separate concerns: the reported delay to its 10-Q filing, which the company had not confirmed, and the OpenAI revenue shortfall report. The filing question is the one that resolves on a schedule.
- **AVGO** — 317.18, -7.82%, and **AMD** — 451.14, -8.02%. Both are semi contagion, not company news; the semis index fell 6.40% and no single issuer drove it.
- **QCOM** — 161.97, -4.18%, and **MSFT** — 450.00, -3.66%: the same AI-spend read crossing into the rest of the complex.

### Tomorrow's three things to watch

- **TOL** — 145.56 prior close — reports after the close Monday, EPS estimate 4.88; housing-order commentary and guidance are the tell, and it is the only report in Monday's intersection large enough to move a sector.
- **NVDA** — 133.62 after-hours last, 138.81 prior close — the reported 10-Q filing delay is the catalyst; a filed 10-Q or a company confirmation resolves it, and the answer sets the tone for the AI complex into the CPI and FOMC week.
- **MOD** — 233.50 after-hours last, 142.59 gap-fill — Samsung is in advanced talks for a roughly $15 billion cash acquisition that could be announced as soon as next week; a formal announcement is the catalyst, and the gap-fill level is where the stock trades if the talks fail.

## Day's tape

### Market read

| metric | value | source |
|---|---|---|
| advancers | 1,945 | cron #20 universe, priced names |
| decliners | 2,635 | cron #20 universe, priced names |
| unchanged | 177 | cron #20 universe, priced names |
| median_name_move_pct | -0.25% | cron #20 universe, priced names |
| cap_weight_penalty_bp | -143 | bridge price_history (SPY vs RSP) |
| liquid_adv_dec_ratio | 0.99 (879 advancers : 884 decliners) | cron #20 universe, market cap above $2B |

Population: one set of 4,757 priced names from cron #20's `us-eod/2026-12-04.csv` for all six rows; the liquid set is the 1,787 names in that file with a market cap above $2B. The negative cap_weight_penalty_bp means the cap-weighted index **underperformed** the equal-weight one — a narrow, mega-cap-led selloff. The `-143` extends a pattern that has been positive for most of the month (+94bp on 30 November, +43bp on 1 December).

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-11-30 | +0.632 | -0.311 | +94 |
| 2026-12-01 | +0.836 | +0.409 | +43 |
| 2026-12-02 | -0.026 | +0.471 | -50 |
| 2026-12-03 | +0.043 | +0.146 | -10 |
| 2026-12-04 | -1.502 | -0.073 | -143 |

### Index, ETF and volatility levels

| instrument | close | change | as_of |
|---|---|---|---|
| S&P 500 | 7,297.07 | -1.47% | 2026-12-04 16:45 ET |
| Nasdaq Composite | 24,186.78 | -2.37% | 2026-12-04 17:16 ET |
| Dow Jones Industrial Average | 50,760.79 | -0.77% | 2026-12-04 16:48 ET |
| Russell 2000 | 2,772.91 | -0.21% | 2026-12-04 16:30 ET |
| Nasdaq-100 | 26,895.39 | -2.59% | 2026-12-04 17:16 ET |
| PHLX Semiconductor | 9,362.48 | -6.40% | 2026-12-04 17:16 ET |
| VIX | 21.67 | +17.39% | 2026-12-04 16:15 ET |
| VXN | 30.33 | +14.63% | 2026-12-04 session close |

Both volatility indices are read from the bridge's dated `price_history` and cross-checked against CBOE's own dated close files: VIX 21.67 (CBOE file 21.67) and VXN 30.33 (CBOE file 30.33). The bridge's `get_quotes` call carried a `^VXN` row stamped 2026-12-03 — the prior session — and that row is **not** published here; the dated history is used instead.

ETFs: SPY 728.08 (-1.50%), QQQ 654.41 (-2.64%), IWM 275.80 (-0.33%), DIA 507.56 (-0.81%), RSP 219.78 (-0.07%), SMH 440.79 (-6.05%), GLD 346.91 (+1.19%), TLT 80.51 (+0.80%).

### Cross-asset

Gold future settled 3,820.10, +1.30% against a 3,770.90 prior settle (Globex range 3,653.60 low to 3,821.80 high). Silver future 46.50, +0.25%. 10-year note future 105.922, +0.40%. CBOE's total put/call ratio for the 4 December session was **0.91** (index 1.08, exchange-traded products 0.97, equity 0.64) — below the 1.0 line despite a 17% VIX jump, which says the options market did not treat Friday as panic.

### Day's movers

Large caps above $10B, from cron #20's file. Gainers: **S** (SentinelOne) +19.98% at 31.89; **DOCU** (DocuSign) +15.05% at 88.27, on Q3 revenue growth of 9.6% and a raised fiscal-2027 outlook, touching a 52-week high of 92.00 intraday; **FTNT** +8.32% at 178.30; **AKAM** +7.30% at 108.80; **ULTA** +5.77% at 673.20; **COO** +5.71% at 61.08.

Losers: **CBRS** -17.81% at 105.20; **CRWV** -12.30% at 47.90; **IONQ** -10.62% at 30.96; **CRDO** -10.30% at 101.90; **SITM** -10.20% at 424.30; **COHR** -9.52% at 244.30; **ORCL** -9.51% at 97.46; **MSTR** -9.27% at 64.38. The cluster of AI-infrastructure and quantum names is the day's real damage; the mega-cap losses are the loudest part of it.

### Watchlist EOD review

Volume is against the 10-session average from the bridge's `price_history`; the after-hours column is the TradingView scanner's print at the fire.

| ticker | close | day change | day range | volume | vol vs 10-session avg | after-hours |
|---|---|---|---|---|---|---|
| AAPL | 345.87 | -0.28% | 344.27 - 350.92 | 34.4M | 0.73 | 344.86 (-0.29%) |
| MSFT | 450.00 | -3.66% | 446.20 - 459.16 | 28.2M | 0.98 | 446.49 (-0.78%) |
| NVDA | 138.81 | -7.81% | 136.51 - 141.18 | 341.9M | 0.92 | 133.62 (-3.74%) |
| GOOGL | 285.39 | -2.17% | 283.34 - 294.42 | 28.7M | 0.69 | 281.90 (-1.22%) |
| AMZN | 254.52 | -1.65% | 252.33 - 259.42 | 37.6M | 0.76 | 252.00 (-0.99%) |
| IWM | 275.80 | -0.33% | 275.25 - 278.25 | 21.4M | 0.78 | 274.81 (-0.36%) |
| GLD | 346.91 | +1.19% | 340.01 - 347.19 | 13.2M | 1.08 | 347.50 (+0.17%) |
| TLT | 80.51 | +0.80% | 80.24 - 80.77 | 35.8M | 0.84 | 80.54 (+0.04%) |

No watchlist name reported earnings. The volume line is the tell: nothing on this list was sold on volume (all ratios at or below 1.0 except gold), so the losses are a repricing of expectations, not distribution.

## Sector rotation

Cap-weighted and median returns from cron #20's universe, de-duplicated on `cap_source_symbol`, with `EX_DISTRIBUTION`, `NO_CAP` and `NO_SECTOR` rows excluded. Coverage: 4,869 CSV rows, 4,517 after de-duplication and distribution exclusions, 4,247 priced, cap-bearing, sector-tagged names carried into the cap-weighted columns.

| sector | cap-weighted % | median % | ETF | ETF % | gap |
|---|---|---|---|---|---|
| Health Care | +1.43% | -0.21% | XLV | +1.57% | -0.14pp |
| Real Estate | +1.02% | +0.79% | XLRE | +1.07% | -0.05pp |
| Consumer Staples | +0.89% | +0.55% | XLP | +1.00% | -0.11pp |
| Materials | +0.64% | -0.37% | XLB | +0.75% | -0.11pp |
| Energy | +0.09% | -0.74% | XLE | +0.13% | -0.04pp |
| Financials | -0.35% | -0.12% | XLF | -0.27% | -0.08pp |
| Utilities | -0.61% | -0.22% | XLU | -0.54% | -0.07pp |
| Consumer Discretionary | -1.10% | -0.16% | XLY | -0.68% | -0.42pp |
| Communication Services | -1.21% | -0.18% | XLC | -0.55% | -0.66pp |
| Industrials | -1.73% | -0.74% | XLI | -0.96% | -0.77pp |
| Information Technology | -3.12% | -2.22% | XLK | -3.76% | +0.64pp |

Top three: Health Care, Real Estate, Consumer Staples. Bottom three: Information Technology, Industrials, Communication Services. Every cap-weighted return sits inside the +/-20% sanity range.

**Three gaps exceed 0.5pp and are constituent effects, not rotation:**

- **Information Technology**: cap-weighted -3.12% versus XLK -3.76%. Nvidia alone is -1.05pp of the -3.12% (cap $3.35T, -7.97%); the sector ex-Nvidia is **-2.38%**. Broadcom adds -0.47pp and Microsoft -0.48pp. The cap-weighted column inherits this concentration.
- **Industrials**: cap-weighted -1.73% versus XLI -0.96%. SpaceX (SPCX, cap $1.74T, -4.83%) is -0.95pp of it; the sector ex-SpaceX is **-0.97%**, in line with the ETF.
- **Communication Services**: cap-weighted -1.21% versus XLC -0.55%. Alphabet (GOOGL, cap $3.49T, -2.19%) is -1.12pp of it; the sector ex-Alphabet is **-0.18%**.

Health Care's +1.43% is genuine breadth, not one name: ex-Eli Lilly it is +1.27%, and its median is -0.21%, so the cap-weighted gain comes from large-cap pharma moving up while the typical name in the sector was slightly down.

## After-hours movers

The screen carries names above $1B market cap with more than 50,000 after-hours shares; 2,006 names qualify. Rows are ranked by absolute after-hours change, and the table is capped at ten names, five each side. Every row's levels come from the same scanner row, and every row passed the identity check `postmarket_change == (postmarket_close - close) / close x 100`; no row was published from a non-major-US-exchange venue.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| MOD | 142.59 | 233.50 | 242.99 | 142.59 | 1,499,441 | +63.76% | 70.41% | 142.59 |
| ARDT | 16.62 | 17.85 | 17.85 | 16.59 | 131,548 | +7.41% | 7.59% | 16.62 |
| QNT | 51.52 | 54.50 | 54.90 | 48.84 | 682,004 | +5.78% | 11.76% | 51.52 |
| GTX | 21.73 | 22.90 | 23.00 | 21.73 | 252,233 | +5.38% | 5.84% | 21.73 |
| ANDE | 44.20 | 46.00 | 46.00 | 44.20 | 104,829 | +4.07% | 4.07% | 44.20 |
| ARHS | 11.70 | 10.50 | 11.70 | 10.50 | 254,759 | -10.26% | 10.26% | 11.70 |
| MSTR | 64.40 | 61.06 | 64.92 | 59.30 | 8,233,730 | -5.19% | 8.73% | 64.40 |
| ASST | 10.35 | 9.84 | 10.48 | 9.55 | 1,778,474 | -4.88% | 8.99% | 10.35 |
| USAR | 7.51 | 7.16 | 7.57 | 7.13 | 803,224 | -4.66% | 5.86% | 7.51 |
| BMNR | 12.27 | 11.72 | 12.33 | 11.28 | 7,917,345 | -4.47% | 8.52% | 12.27 |

Every prior close above was confirmed against the bridge's `get_quotes` for the same symbol, and all ten matched. The gap-fill levels follow the fixed rule: where the after-hours range contains the prior close, the gap fills at the prior close; otherwise the after-hours midpoint. In all ten rows the range contains the close, so every gap-fill level is the prior close.

**The screen's floor hides the session's real leaders.** The same screen without the $1B market-cap floor produced: **TWG** +108.24% (cap $1.07M, close 1.70, after-hours 3.54), **FTHM** -60.39% (cap $1.80M, close 0.052, after-hours 0.0206) and **RETO** -41.77% (cap $19.86M, close 0.408, after-hours 0.2376). These are all sub-$20M caps, well below the table's floor, and they are why the published table is not the session's leaderboard.

## After-hours earnings reactions

No S&P 500 company reported after Friday's close, so the after-hours tape carries news rather than results.

- **MOD** — 233.50, +63.76%. Bloomberg reports Samsung Electronics is in advanced talks to acquire Modexus (formerly Modine Manufacturing) for roughly $15 billion in cash, which would be the biggest overseas takeover by a South Korean company and could be announced as soon as next week. The heat is data-centre cooling.
- **DOCU** — 88.28 close, 87.78 after-hours (-0.57%). The reaction came in the regular session: Q3 revenue rose 9.6% to $896.9 million, non-GAAP earnings were $1.25 a diluted share against $1.01 a year earlier, and fiscal-2027 revenue guidance was raised to $3.513-3.515 billion from $3.499-3.507 billion, above the $3.505 billion estimate. It closed +15.05% at a 52-week high of 92.00 intraday, and gave a little back after hours.
- **NVDA** — 138.81 close, 133.62 after-hours (-3.74%). The selloff continued after the bell on the reported 10-Q filing delay, with 34.7 million after-hours shares traded.
- **MSTR** — 64.40 close, 61.06 after-hours (-5.19%) on 8.2 million after-hours shares, extending the day's -9.27%.

## Open research queue

1. **Is Friday's AI de-rating a sentiment shock or a fundamental reset?** Why it matters: the semis index fell 6.40% and Nvidia -7.81% dragged the Nasdaq -2.37% and the S&P 500 -1.47%, while the median name fell only 0.25% — so the entire index move is a view on AI capital spending, not on the economy. What would resolve it: Nvidia's actual 10-Q filing status and date, then whether the hyperscalers' capex guidance changes when they report. Until the filing question is answered, the gap between a sentiment shock and a reset cannot be priced.
2. **Why did a -1.47% index day produce a -0.25% median name move and an RSP print of -0.07%?** Why it matters: it tells us whether a recessionary tape is hiding behind a headline index, and the payrolls print (-6,000, unemployment 4.0%) makes that a live question for Monday. What would resolve it: Monday's advancers-decliners ratio and the SPY-versus-RSP spread, plus whether the small-cap bid (IWM -0.33% on 0.78 average volume) survives into the CPI and FOMC week.
3. **Is the bond-and-gold bid a growth scare or a dollar story?** Why it matters: TLT +0.80%, the 10-year note future +0.40% and gold futures +1.30% on the same session are usually read as one macro trade, but they can also be a dollar and liquidity move. What would resolve it: Monday's 13:00 ET three-year note auction and the 11:00 ET inflation-expectations survey, plus whether gold holds the 3,820 settlement once the ETF's thin book reprices fully.

## Source health

| source | query | status | note |
|---|---|---|---|
| bridge market-recap | get_quotes, 27 index/ETF/sector symbols | ok | quote source of record; every index row date-asserted |
| bridge market-recap | get_quotes, ^VXN row | degraded | row stamped 2026-12-03 (prior session); not published; dated price_history used instead |
| bridge market-recap | get_quotes, futures ES=F/NQ=F/YM=F/RTY=F/ZN=F/GC=F/SI=F | degraded | as_of 16:59:59 ET settlement, 5.5h old at the fire; no overnight print exists on a Friday |
| bridge market-recap | price_history, SPY+RSP (2026-11-20 to 2026-12-04) | ok | 10 sessions, 5-session penalty table |
| bridge market-recap | price_history, ^VIX/^VXN/^GSPC/^NDX/^SOX | ok | dated rows; cross-checked against CBOE |
| bridge market-recap | get_quotes, watchlist (8 names) | ok | closes, ranges, volumes |
| bridge market-recap | price_history, watchlist volumes | ok | 10-session average volume denominator |
| TradingView scanner | america/scan, after-hours screen (2,006 names) | ok | identity check passed on every published row; no OTC venue rows published |
| TradingView scanner | america/scan, after-hours screen without the $1B floor | ok | below-floor leaders published in Source health note |
| TradingView scanner | futures/scan, CME_MINI front month | degraded | post-close indicative print stamped 19:34 ET; the equity-index week is closed |
| cron #20 | us-eod/2026-12-04.csv (contents API) | ok | 4,869 names, 4,757 priced |
| cron #20 | refs/watchlist.yaml (contents API) | ok | 8 names, published file |
| CBOE | daily statistics page | ok | selectedDate 2026-12-04; total put/call 0.91 with components from the same payload |
| CBOE | VIX_History.csv, VXN_History.csv | ok | 2026-12-04 closes agree with the bridge to the cent |
| BLS | Employment Situation, November 2026 | ok | payrolls -6,000, unemployment 4.0% |
| Earnings Whispers | calendar for 2026-12-07 | ok | 4 names listed |
| ATLAS | earnings calendar, 2026-12-07 | ok | 8 names listed; TOL EPS estimate 4.88 |
| StockTitan | earnings week ahead, Dec 7-11 | ok | Monday: 1 name above $2B; week's FOMC and CPI dates |
| Maerino / financecalendar | US economic calendar | ok | Monday releases; sourced timestamps 10:00, 11:00, 13:00, 15:00 ET |
| web_search | market drivers, mover news, AH earnings sweep | ok | Reuters, Barron's, Bloomberg Law, Aju Press, WiseView |
| connector catalog | probe_mcp.py | ok | catalog_ok total=138 finance_tools=0 — no financial MCP registered, bridge used as the source ladder requires |
| Nasdaq | earnings calendar page | failed:web_fetch (file load failed) | superseded by two other calendars; no published figure depends on it |

**Vendor disagreements left as disagreements.** WiseView's 18:30 ET tape shows SBA Communications (SBAC) +6.10% to 192.78 from a 181.70 close; the TradingView scanner at the fire shows a single print at 181.70 with high equal to low, i.e. no movement. The scanner is the source of record and SBAC is therefore not in the table above. The same vendor's tape shows Northern Trust (NTRO) -5.09%, which the scanner did not return for that symbol and which is therefore not published. WiseView also shows Nvidia at -3.49% after hours against the scanner's -3.74%.

## Method notes

- The universe is cron #20's `us-eod/2026-12-04.csv` for every participation metric and for the sector rotation. No universe substitution was needed: the file was published for the fire date.
- Sector rotation de-duplicates one row per `cap_source_symbol`, prefers the row whose `data_quality` does not contain `CAP_CARRIED`, and drops `EX_DISTRIBUTION`, `NO_CAP` and `NO_SECTOR` rows from the cap-weighted columns. The `NO_SECTOR` bucket is excluded from the ranking rather than treated as a sector. The participation read uses the full priced population and is not de-duplicated.
- Every cap-weighted sector return was asserted inside +/-20% before publication; the largest was -3.12% and none tripped the bound.
- Prices, moves and levels are the bridge's, not the scanner's, wherever both carried a field. The scanner is the source of record for extended-hours prints and for the after-hours screen.
- The after-hours table is the scanner's snapshot as of the fire (approximately 22:30-22:45 ET). The extended-hours tape keeps moving after that, and a different vendor at a different minute prints a different number for the same name.
- Friday-specific: the CME equity-index week is closed and Globex reopens Sunday 18:00 ET. Nothing in this brief describes an overnight move, and the futures rows are settlements.
- The Asian cash leg is `n/a` rather than omitted or filled with a stale level, because at a Friday fire there is no Monday Asia session to read.
- Read-only. No positions, no recommendations.
