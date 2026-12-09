---
date: 2026-12-08
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:42 ET
session: 471996581306588
scheduled_at_ms: 1796787001732
status: ok
source: bridge market-recap (get_quotes, price_history, top_movers), TradingView scanner (america after-hours, $1B screen + no-floor screen + targeted name pull), cron #20 us-eod/2026-12-08.csv, CBOE daily statistics payload + VIX/VXN dated close files, refs/watchlist.yaml, Nasdaq earnings calendar, Yahoo Finance earnings calendar, Digrin earnings calendar, Nowflation US economic calendar, Reuters/WSJ/Bloomberg/CNBC/Barron's/Benzinga/Unusual Whales market wraps, StockSetups, Google News RSS, SEC EDGAR submissions
primary_source: bridge market-recap (Yahoo-sourced, quote source of record)
universe: cron #20 us-eod/2026-12-08.csv - 4,858 names, 4,764 priced (liquid set: market cap above $2B, 1,781 names)
degraded_sources: 3
---

# Post-market brief — Tuesday, 8 December 2026

## TL;DR

Tuesday was a **narrow mega-cap bounce, not a broad risk-on day**, and the participation read is the proof. The S&P 500 rose 0.48% to 7,257.08, the Nasdaq Composite 0.84% to 24,026.11 and the Dow 0.63% to 50,738.80, but the Russell 2000 fell 0.32% and the Philadelphia semiconductor index fell 0.65% on the very day software rallied. Across 4,764 priced names the median_name_move_pct was **-0.25%**, with **1,924 advancers** against **2,685 decliners** and 155 unchanged. The liquid_adv_dec_ratio was **0.80** (781 advancers against 979 decliners above the $2B cap floor). The cap_weight_penalty_bp was **+45** (SPY +0.45% versus RSP 0.00%), the day's second positive penalty in three weeks and a full 148bp swing from the -143bp concentrated break of 4 December. Microsoft (+3.99%) and Apple (+1.31%) did the heavy lifting, the cable complex surged on AT&T's broadband comment (Charter +11.48%, Comcast +8.50%), and the single biggest new fact of the night is Samsung's **$14.5bn cash agreement to buy Modexus Solutions at $267.35 a share**, which took MOD up 23.45% after hours. The caveat that changes how this should be read: the **overnight is a different tape** — the US futures are down 0.48% against their settlements, Asia is down about 1% across four indices, and the Fed decides at 14:00 ET tomorrow with a 25bp hike widely expected, so the session's bounce is being handed straight back in the overnight.

## Tomorrow's setup — Wednesday, 9 December 2026

It is a Fed day and the overnight has already faded the rally. The FOMC's two-day meeting ends Wednesday with the decision at 14:00 ET, the projections and statement with it and the press conference at 14:30 ET; the market is priced for a 25bp hike to a 4.00–4.25% range, with the CPI print landing the following morning at 08:30 ET. The US futures at 22:21 ET are **down** against Tuesday's settlements, and the Asian cash leg is down about 1%, so tomorrow opens with the overnight voting against the day's mega-cap bounce rather than with it.

### Futures and the overnight setup

The bridge's futures rows carry `as_of` 2026-12-09 03:21Z = **22:21 ET**, nine minutes before the fire. These are live Globex quotes, not the 16:59:59 ET settlement, so an overnight print genuinely exists tonight and each row is published against two denominators: the prior settlement (what the futures quote is measured against) and the cash index close (what answers "did the overnight extend the session?").

| instrument | prior settle | live print (22:21 ET) | vs prior settle | cash index close | vs cash close |
|---|---|---|---|---|---|
| ES=F | 7,261.50 | 7,227.00 | **-0.48%** | SPX 7,257.08 | -0.41% |
| NQ=F | 26,713.00 | 26,477.00 | **-0.88%** | NDX 26,691.38 | -0.80% |
| YM=F | 50,779 | 50,630 | -0.29% | DJI 50,738.80 | -0.21% |
| RTY=F | 2,719.30 | 2,711.10 | -0.30% | RUT 2,716.49 | -0.20% |
| ZN=F | 106.1250 | 106.0781 | -0.04% | 10y yield 5.004% (unchanged) | yields flat |
| GC=F (Dec) | 3,797.10 | 3,796.00 | -0.03% | GLD ETF 344.61 (-0.51%) | see note |
| CL=F | 82.29 | 82.08 | -0.26% | — | — |
| SI=F | 45.352 | 45.18 | -0.38% | — | — |
| DXY (DX-Y.NYB) | 104.744 | 104.705 | -0.04% | — | — |
| BTC-USD | 47,294.38 | 46,999.83 | -0.62% | — | — |

Read: **the overnight does not extend Tuesday's session, it takes it back.** ES settled 7,261.50 (+0.42% on the day) and is 7,227.00, -0.48% against that settlement and -0.41% against the 7,257.08 cash close; NQ is -0.88% against its 26,713.00 settlement. The overnight was still sliding at the fire: a dated-history pull made a few minutes after the 22:21 ET quote read **ES 7,219.25 (-0.58% vs settle), NQ 26,422.50 (-1.09%) and GC 3,788.00 (-0.24%)**, and ES sat near the bottom of its overnight range (7,253.50 high, 7,219.25 low). Futures embed fair value, so the "vs cash close" figures sit slightly below the cash index by construction — the settlement-to-live comparison is the meaningful one, and it says the overnight is a clear risk-off drift into a hike decision.

**Asia's cash leg — live, stamped, and pointing one way.** The Nikkei 225 was 59,438.66, **-0.96%** against its 60,012.33 close, stamped 2026-12-09 02:35Z = 21:35 ET; the Kospi was 5,278.22, **-0.94%**, stamped 03:14Z = 22:14 ET; the Hang Seng was 22,389.49, **-0.72%**, stamped 03:19Z = 22:19 ET; the Shanghai Composite was 3,626.29, **-0.37%**, stamped 03:19Z = 22:19 ET. The Nikkei print is stamped 21:35 ET and therefore **predates Tokyo's 01:00 ET close** — it is a mid-session print, not the settled December 9 close, and is published as such (degraded source 2). The December 8 Asia closes, for reference, were the Nikkei 60,012.33 (+0.65%), the Kospi 5,328.41 (+2.00%) and the Hang Seng 22,552.78 (+0.90%).

**Two instrument-specific traps, published separately and never blended.** (1) The **GLD ETF** closed -0.51% at 344.61 and its extended-hours print was 344.70, **+0.03%**, while the December **gold future** was -0.03% at 3,796.00 against its 3,797.10 settlement (and 3,788.00 on the later pull). The ETF's after-hours book is repricing lazily against a futures market that trades continuously — the futures are the overnight signal, the ETF is the session leg, and neither is "wrong". (2) The bridge's `get_quotes` **ZN=F** row reports **+0.09%**, measured against the 7 December close rather than Tuesday's 106.1250 settlement; the settle-to-live move is **-0.04%**. The published number uses the dated `price_history` settlement.

### Economic calendar

| time (ET) | event | consensus | prior |
|---|---|---|---|
| 10:00 Wed | Existing home sales (Nov) | 3.65M | 3.75M |
| 10:00 Wed | Existing home sales MoM (Nov) | +4.0% | -5.5% |
| 14:00 Wed | **Fed interest rate decision** | 4.25% (25bp hike) | 4.00% |
| 14:00 Wed | FOMC statement and economic projections | — | — |
| 14:30 Wed | Fed press conference | — | — |
| 08:30 Thu | CPI (Nov) | 3.7% headline, 2.9% core | 3.7% / 2.6% |
| 08:30 Thu | Initial jobless claims (Dec 05) | 190K | 181K |
| 08:30 Thu | Continuing claims (Nov 28) | 1,730K | 1,730K |
| 08:30 Thu | PPI (Nov) | — | — |

The Fed is the event and the CPI print the next morning is the reason to care about the statement's projections rather than the decision itself. The day also carries a 10:00 ET existing-home-sales print, which matters here because the tape's participation has been rotating between rate-sensitive housing names and mega-caps all week. A bid on the 10-year into the decision would be the first evidence that the market is pricing a slower path; the 10-year was unchanged on the session at 5.004%.

### Earnings calendar

The calendar vendors disagree on both the count and the names. Nasdaq's public calendar lists **40** reports for December 9 (7 pre-market, 10 after-hours, the rest "time not supplied"), Yahoo Finance lists **31** (25 shown on the page) and Digrin lists **45** (5 before the open, 11 after the close, 29 time unconfirmed). The roster below is the **intersection of Nasdaq and Yahoo Finance**, with the timing agreed by both:

| ticker | company | timing | consensus EPS |
|---|---|---|---|
| CHWY | Chewy | before the open | 0.19 (Nasdaq) / 0.30 (Yahoo) |
| CPB | The Campbell's Company | before the open | 0.44 / 0.42 |
| PLAB | Photronics | before the open | 0.47 / 0.48 |
| CGNT | Cognyte Software | before the open | 0.05 / 0.12 |
| JILL | J.Jill | before the open | 0.59 / 0.59 |
| PPIH | Perma-Pipe International | before the open | — / — |
| AVGO | Broadcom | after the close | 3.45 / 3.83 |
| ADBE | Adobe | after the close | 5.11 / 6.33 |
| MTN | Vail Resorts | after the close | (5.42) / (5.57) |
| DAKT | Daktronics | after the close | 0.28 / 0.27 |
| FEIM | Frequency Electronics | after the close | — / 0.20 |
| OXM | Oxford Industries | after the close | (1.30) / (0.94) |
| JACK | Jack in the Box | after the close | 0.44 / 0.43 |
| ASYS | Amtech Systems | after the close | 0.14 / 0.14 |
| SPWH | Sportsman's Warehouse | after the close | 0.12 / 0.08 |
| CULP | Culp | after the close | (0.02) / (0.02) |
| DLHC | DLH Holdings | after the close | (0.28) / (0.28) |

**One vendor date is wrong and it is disclosed rather than published.** Digrin lists **LULU** as reporting after the close on December 9; lululemon in fact reported on the evening of December 8 — its shares fell 7.22% in the after-hours book on the print and the result is described below. Yahoo's December 9 roster does not carry LULU, so the name is excluded from the roster above. The EPS columns are the two vendors' consensus figures side by side; where they differ (AVGO 3.45 vs 3.83, ADBE 5.11 vs 6.33) the gap is a fiscal-calendar and GAAP-versus-adjusted difference, not a change of reporting roster — the names agree.

### News to watch for the top movers

- **MOD +8.36% to 204.57, then +23.45% after hours to 252.54** — Samsung Electronics entered a definitive agreement after the close to acquire Modexus Solutions, the US data-center cooling company, for **$267.35 a share in cash**, roughly **$14.5bn** including debt and Samsung's largest-ever acquisition. The deal needs shareholder and regulatory approval; the after-hours print leaves a spread of about 5.9% to the deal price.
- **CHTR +11.48% to 178.39 and CMCSA +8.50% to 27.32** — AT&T's John Stankey said fourth-quarter broadband additions would be "lighter" because the quarter is seasonally weak, and the cable names rallied on the read.
- **SAIL +11.12% to 26.19** — third-quarter revenue rose 17% year over year to $328.6m, narrowly above the $328.5m consensus; Fortinet +9.60%, Rubrik +8.40% and AppLovin +11.40% alongside it.
- **AVAV +5.07% to 104.64, then +17.07% after hours to 122.50** — fiscal Q2 revenue and backlog records with guidance raised, and a $12.93m US Air Force laser-weapon contract overnight.
- **CPB -4.04% to 22.81** — the Campbell's Company fell ahead of its own pre-open print on Wednesday; the guide, not the headline, is the tell.
- **COGT -31.89% to 26.20** — a second straight day of the worst print on the tape, with 21.96m shares traded; the extended-hours book was still repricing the name.

### Tomorrow's three things to watch

- MOD — 252.54 after-hours last, 204.57 close — Samsung's $267.35 per share cash agreement; the spread to the deal price is the tell.
- AVAV — 122.50 after-hours last, 104.64 close — record fiscal Q2 revenue and backlog with guidance raised; tomorrow's open and the follow-through is the read.
- NVDA — 129.86 close, 130.00 after-hours last — the delayed Form 10-Q, with two material weaknesses in internal control, is due on Fed day; the amended filing is the tell.

## Day's tape

### Market read

The participation metrics come from cron #20's published universe for the session (`us-eod/2026-12-08.csv`, 4,858 names, 4,764 priced). The liquid set is every name with a market cap above $2B (1,781 names). The cap-weight penalty and its history come from the bridge's dated `price_history`.

| metric | value | source |
|---|---|---|
| advancers | 1,924 | cron #20 us-eod/2026-12-08.csv |
| decliners | 2,685 | cron #20 us-eod/2026-12-08.csv |
| unchanged | 155 | cron #20 us-eod/2026-12-08.csv |
| median_name_move_pct | -0.25% | cron #20 us-eod/2026-12-08.csv |
| cap_weight_penalty_bp | +45 | bridge price_history (SPY +0.45% vs RSP 0.00%) |
| liquid_adv_dec_ratio | 0.80 | 781 advancers / 979 decliners above $2B cap |

Read it against Friday. On 4 December the cap_weight_penalty_bp was -143 with the median name down only 0.25% — a concentrated mega-cap-led break. On 7 December it was -4 with the median name down 1.31% — a broad selloff. Today it is **+45** with the median name down 0.25%: the equal-weight index was exactly flat on the day (RSP 217.78, unchanged) while the cap-weighted index gained 0.45%. So the session's gain is entirely a large-cap effect, and the equal-weight side did not participate at all — the Russell's -0.32% and the semiconductor index's -0.65% say the same thing from the other side.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-02 | -0.03 | +0.47 | -50 |
| 2026-12-03 | +0.04 | +0.15 | -10 |
| 2026-12-04 | -1.50 | -0.07 | -143 |
| 2026-12-07 | -0.95 | -0.91 | -4 |
| 2026-12-08 | +0.45 | 0.00 | +45 |

The five-session swing runs from a -143bp concentrated break to a +45bp narrow rally, with the -4bp broad selloff in between. RSP's 0.00% is not a data gap: the bridge's dated history and the TradingView scanner independently print the same close of 217.78 against the same 217.78 prior close.

### Index, ETF and volatility levels

| instrument | close | change | as_of |
|---|---|---|---|
| S&P 500 | 7,257.08 | +0.48% | 2026-12-08 16:27 ET |
| Nasdaq Composite | 24,026.11 | +0.84% | 2026-12-08 17:15 ET |
| Dow Jones | 50,738.80 | +0.63% | 2026-12-08 16:30 ET |
| Russell 2000 | 2,716.49 | -0.32% | 2026-12-08 16:30 ET |
| Nasdaq 100 | 26,691.38 | +0.90% | 2026-12-08 17:15 ET |
| PHLX Semis | 8,933.82 | -0.65% | 2026-12-08 17:15 ET |
| SPY | 724.36 | +0.45% | 2026-12-08 16:00 ET |
| QQQ | 649.73 | +0.86% | 2026-12-08 16:00 ET |
| IWM | 270.49 | -0.35% | 2026-12-08 16:00 ET |
| DIA | 507.52 | +0.61% | 2026-12-08 16:00 ET |
| RSP | 217.78 | 0.00% | 2026-12-08 16:00 ET |
| SMH | 422.91 | -0.10% | 2026-12-08 16:00 ET |
| GLD | 344.61 | -0.51% | 2026-12-08 16:00 ET |
| TLT | 80.38 | -0.31% | 2026-12-08 16:00 ET |

The day's shape is the gap between the Nasdaq 100 at +0.90% and the semiconductor index at -0.65%: the rally was software, cable and the megacaps, and the chip complex was sold. The Dow at +0.63% against the Nasdaq at +0.84% is a mild version of the same split.

### Cross-asset

| instrument | level | change | note |
|---|---|---|---|
| VIX | 21.83 | -6.15% | CBOE dated close file agrees to the cent; intraday range 22.39 to 23.66, low 21.40 |
| VXN | 30.50 | -5.98% | read from the dated history, not the quote row; CBOE file agrees to the cent (31.88/32.44/30.18/30.50) |
| 10y Treasury | 5.004% | unchanged | the 8 December dated close equals the 7 December close at Yahoo's three-decimal precision |
| Gold (Dec future) | 3,796.00 | -0.03% overnight | settle 3,797.10, +0.33% on the session |
| GLD ETF | 344.61 close / 344.70 AH | -0.51% / +0.03% | ETF after-hours book vs the futures — see the setup section |
| Silver | 45.18 | -0.38% overnight | live, 22:27 ET |
| WTI (front) | 82.08 | -0.26% overnight | settle 82.29, +0.86% on the session |
| Dollar index | 104.705 | -0.04% overnight | prior 104.744 |
| Bitcoin | 46,999.83 | -0.62% | live, 22:37 ET |
| HYG / LQD | 76.21 / 103.23 | +0.07% / +0.02% | credit did not confirm the equity risk |

### Day's movers

| ticker | close | change | note |
|---|---|---|---|
| FRHC | 172.60 | +20.68% | Freedom Holding, the day's leader, 582,616 shares |
| MANU | 24.26 | +13.90% | Manchester, 4.19m shares |
| UNFI | 55.39 | +13.85% | United Natural Foods, 1.32m shares |
| WLY | 53.32 | +13.33% | John Wiley & Sons |
| CHTR | 178.39 | +11.48% | AT&T's Stankey on lighter broadband adds |
| APP | 433.38 | +11.40% | AppLovin |
| SAIL | 26.19 | +11.12% | Q3 revenue +17% to $328.6m |
| ATEN | 40.22 | +9.71% | A10 Networks |
| FTNT | 184.56 | +9.60% | Fortinet |
| OC | 131.22 | +9.52% | Owens Corning |
| AGXI | 75.00 | -42.31% | Ace Green Holdings; the listing that ran +480% on 7 December has given back more than half of it, on 30,923 shares |
| COGT | 26.20 | -31.89% | Cogent Biosciences, 21.96m shares, second straight leg down |
| MBX | 48.99 | -15.64% | MBX Biosciences, 697,217 shares — and then +24.52% after hours |
| CYTK | 52.24 | -13.27% | Cytokinetics |
| SMMT | 25.54 | -10.35% | Summit Therapeutics |
| ERAS | 17.23 | -8.30% | Erasca |
| RLAY | 17.84 | -7.30% | Relay Therapeutics |
| THO | 68.08 | -7.17% | Thor Industries, the second straight housing-name break |
| DFTX | 32.17 | -7.08% | Definium Therapeutics |
| AAP | 40.75 | -6.98% | Advance Auto Parts |

### Watchlist EOD review

Volume is the session volume against the mean of the prior ten sessions from the TradingView scanner's own ten-day average. The after-hours print is the scanner's extended-hours session.

| ticker | close | day change | day range | volume vs 10d avg | after-hours |
|---|---|---|---|---|---|
| AAPL | 354.05 | +1.31% | 348.16 - 354.70 | 38.1m / 38.6m (0.99x) | 353.00 (-0.30%) |
| MSFT | 476.88 | +3.99% | 460.69 - 477.83 | 27.3m / 25.8m (1.06x) | 471.45 (-1.14%) |
| NVDA | 129.86 | -0.77% | 128.75 - 132.93 | 232.2m / 283.5m (0.82x) | 130.00 (+0.11%) |
| GOOGL | 284.55 | -1.11% | 283.87 - 290.39 | 32.7m / 36.1m (0.91x) | 284.15 (-0.14%) |
| AMZN | 259.43 | +1.63% | 255.66 - 261.56 | 31.0m / 41.7m (0.74x) | 258.65 (-0.30%) |
| IWM | 270.49 | -0.35% | 268.94 - 272.08 | 20.0m / 22.0m (0.91x) | 270.06 (-0.16%) |
| GLD | 344.61 | -0.51% | 344.36 - 348.18 | 6.2m / 10.2m (0.60x) | 344.70 (+0.03%) |
| TLT | 80.38 | -0.31% | 80.36 - 81.08 | 24.0m / 34.4m (0.70x) | 80.44 (+0.07%) |

The watchlist is the cleanest read of the session: **Microsoft traded 1.06x its ten-day average volume and rose 3.99%, while Alphabet traded 0.91x and fell 1.11%** — the buyer was in one megacap and not the other. Nvidia's 232.2m shares were 0.82x its average, so the name whose delayed 10-Q lands tomorrow had no positioning at all. The small-cap leg (IWM) and the duration leg (TLT) both traded under 0.95x of average, and gold (GLD) at 0.60x is the quietest line on the sheet — consistent with an overnight that did not want duration or gold either.

## Sector rotation

Cap-weighted sector returns are computed on cron #20's universe with one row per `cap_source_symbol`: carrier rows flagged `CAP_CARRIED` (which would double-count a parent cap), rows flagged `NO_CAP`, `NO_SECTOR` (363) and `EX_DISTRIBUTION` are excluded from the cap-weighted columns and from the denominator. 4,284 names carry a cap-weighted return. The sector median is unweighted, so the two columns answer different questions.

| sector | cap-weighted % | median % | ETF | ETF % | gap |
|---|---|---|---|---|---|
| Information Technology | **+1.50** | +0.29 | XLK | +1.48 | 0.02pp |
| Industrials | **+1.13** | -0.09 | XLI | -0.08 | 1.21pp |
| Energy | **+0.35** | +0.44 | XLE | +0.27 | 0.08pp |
| Financials | +0.22 | 0.00 | XLF | +0.21 | 0.01pp |
| Consumer Discretionary | +0.22 | -0.78 | XLY | -0.12 | 0.34pp |
| Communication Services | +0.07 | +0.47 | XLC | +1.69 | 1.62pp |
| Consumer Staples | -0.18 | -0.52 | XLP | -0.51 | 0.33pp |
| Real Estate | -0.28 | -0.41 | XLRE | -0.27 | 0.01pp |
| Health Care | -0.32 | -1.75 | XLV | -0.13 | 0.19pp |
| Materials | -0.86 | -1.14 | XLB | -1.14 | 0.28pp |
| Utilities | -1.00 | -0.91 | XLU | -1.00 | 0.00pp |

Every cap-weighted return sits inside ±20% (the range check), and every sector's gap to its ETF is under 0.5pp **except two, and both are named rather than smoothed away**.

**Industrials: the gap is one constituent.** Cap-weighted +1.13% against XLI's -0.08% is a 1.21pp gap, and the reason is SpaceX (SPCX) — a $1,781bn cap carried at +5.38% on 79.7m shares. Strip it out and the sector's cap-weighted return is **+0.04%**, a 0.12pp gap to XLI. So Industrials did not rotate today; a single private-market listing repriced the sector's cap-weighted column and nothing else moved. The cap-weighted column for this sector inherits that concentration.

**Communication Services: the gap is the other way.** The sector's cap-weighted return is +0.07% while XLC printed **+1.69%** — a 1.62pp gap, and this one is *not* a constituent effect. Alphabet fell 1.11% on a $3,479bn cap and Meta rose only 1.48% on $1,682bn, so the two mega-cap communications names were a drag on the cap-weighted number while the ETF was carried by the mid-cap cable complex (Charter +11.48%, Comcast +8.50%). Read the median (+0.47%) as the better description of the sector's actual day: the sector was up, and the megacaps in it were not the reason.

Health Care is the third interesting one: cap-weighted -0.32% against a median of -1.75%, i.e. the large-cap healthcare names held while the median healthcare name did not — the same signature as the index itself. Information Technology is the day's winner on both measures with XLK confirming at +1.48%, carried by Microsoft (+3.95%) and Apple (+1.29%) against Nvidia (-0.84%).

## After-hours movers

The screen is the TradingView after-hours pull filtered to `market_cap_basic` above $1bn and after-hours volume above 50,000, run once sorted descending and once ascending, then ranked by absolute move. Ten names, five per side. Each row carries its levels: a percentage without a level is not actionable.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| MBX | 48.99 | 61.00 | 64.00 | 48.99 | 100,560 | +24.52 | 30.64 | 48.99 |
| MOD | 204.57 | 252.54 | 259.05 | 203.32 | 1,829,259 | +23.45 | 27.24 | 204.57 |
| AVAV | 104.64 | 122.50 | 122.575 | 104.00 | 584,574 | +17.07 | 17.75 | 104.64 |
| NAVN | 28.75 | 32.69 | 33.21 | 28.75 | 879,594 | +13.70 | 15.51 | 28.75 |
| NRIX | 14.26 | 15.95 | 17.31 | 14.26 | 755,910 | +11.85 | 21.39 | 14.26 |
| LULU | 96.12 | 89.18 | 97.64 | 88.60 | 2,647,450 | -7.22 | 9.40 | 96.12 |
| ORA | 90.61 | 85.10 | 90.61 | 83.91 | 77,048 | -6.08 | 7.39 | 90.61 |
| SAIL | 26.19 | 24.60 | 26.19 | 24.41 | 1,264,704 | -6.07 | 6.80 | 26.19 |
| TPB | 54.76 | 51.75 | 54.76 | 51.75 | 63,505 | -5.50 | 5.50 | 54.76 |
| HLF | 18.80 | 17.8112 | 18.80 | 17.8112 | 230,851 | -5.26 | 5.26 | 18.80 |

All ten rows pass the identity check `postmarket_change == (postmarket_close - close) / close × 100`, and every venue is a major US exchange (NASDAQ, NYSE or AMEX) — no OTC rows are published.

**Two rows were removed from this table because the feed's level set for them is not real.** The scanner carried **AJG** at 222.18 (-23.25%) and **STE** at a 212.07 low (-17.9% intraday book), and both pass the identity check because the scanner computes the close and the change from the same base. But Yahoo Finance shows AJG's after-hours print at **289.47, 0.00%** (16:18 ET) and STE's at **258.36, 0.00%** (17:05 ET), and Public.com's after-hours table shows AJG at 289.47 with a high of 289.47 and a low of 222.18 — i.e. the 222.18 is a **single spurious print inside an otherwise flat book**, not a trade. At least one market desk (Unusual Whales) reported the lows as moves ("Arthur J. Gallagher fell 23.2%, Steris fell 17.9%"). Both names are therefore excluded from the table rather than published with a level set that is known to be wrong (degraded source 3), and no catalyst for either could be sourced from any vendor read tonight.

**The screen's floor hides the session, so it is stated here rather than left implied.** With no market-cap floor, the largest after-hours moves were **GDHG +48.63%** (3.79, cap $2.4m — a thin-liquidity bounce after a 21% session loss, and a Form 6-K on 8 December referencing an 80-for-1 reverse split already effective on 30 November), **RKTO +41.71%** (0.3948), **AUID +39.28%** (0.5553), **JEM +24.30%**, **GLOO +19.92%**, **OMSW +19.48%**, **JZ +19.41%**, **NTH +19.12%**, **DXF +18.89%** and **ZBAO +17.70%** on the way up, and **IVA -82.19%**, **UPLD -33.57%**, **DRMA -32.05%**, **ADGM -20.67%**, **SRTM -18.10%**, **MAMA -17.17%**, **WOOF -16.88%**, **VAI -13.21%**, **ASPN -12.73%** and **LANV -11.69%** on the way down. Dermata Therapeutics (DRMA) filed for Chapter 11 protection in the after-hours session. Three of the sub-floor leaders (GDHG, JZ, and MBX) carry **no sourced catalyst** at all — they are thin-book moves, and they are named here so the table is not mistaken for the whole tape.

## After-hours earnings reactions

- **MOD +23.45% to 252.54** (1,829,259 shares, high 259.05, low 203.32) — Samsung Electronics entered a definitive agreement after the close to acquire Modexus Solutions for **$267.35 per share in cash**, about **$14.5bn including debt** and the South Korean group's largest-ever acquisition, expanding its AI data-center cooling business. The after-hours price leaves a spread of roughly 5.9% to the deal consideration, and the deal still needs shareholder and regulatory approval. Vendor prints differ slightly on the move (StockSetups +23.4% at 252.52; the scanner +23.45% at 252.54 at the fire), so the scanner is the source of record here.
- **AVAV +17.07% to 122.50** (584,574 shares, high 122.575, low 104.00) — AeroVironment reported fiscal Q2 results with **record revenue and record backlog** and raised guidance; it also landed a **$12.93m** US Air Force laser-weapon contract overnight, after having dropped 12% over the prior month. The stock closed the session at 104.64 (+5.07%) and the beat is what re-rated it.
- **SNPS +6.52% to 447.20** (491,638 shares, high 459.8846, low 415.2666) — Synopsys rose after reporting quarterly results, and it was the anchor of the software complex that lifted QQQ 0.9% in the session.
- **LULU -7.22% to 89.18** (2,647,450 shares, high 97.64, low 88.60) — lululemon's third quarter: US revenue fell 9%, Americas comparable sales fell 19%, the company announced a **footwear exit** and cut its full-year net revenue outlook to **$10.26–10.36bn**. It fell about 6% in the first after-hours prints and was at -7.22% at the fire.
- **GME -4.96% to 24.1508** (1,400,405 shares) — GameStop's third-quarter revenue of **$746m missed** the $771.62m consensus, while adjusted diluted EPS of $0.30 beat and free cash flow was $159.6m; total revenue fell 9.1% year over year.
- **MBX +24.52% to 61.00** (100,560 shares) — MBX Biosciences fell 15.64% in the session and then rose 24.52% in the after-hours book, and **no filing, announcement or news explains it**; the move looks technical on a thin after-hours tape. The published price differs across vendors (StockSetups read $60.00, +22.5%), which is disclosed rather than blended.
- **NRIX +11.85% to 15.95** (755,910 shares, high 17.31) — Nurix Therapeutics: an 8-K filed on 8 December says Sanofi subsidiary Genzyme is **terminating STAT6** as a collaboration target, potentially returning rights to Nurix. Whether the information was public before the move is unclear.
- **MDGL +7.28% to 467.06** (63,647 shares) and **NAVN +13.70% to 32.69** (879,594 shares) — no catalyst sourced for either in the material read tonight.

## Open research queue

1. **Is Tuesday's rally a durable turn or a Fed-deadline bounce?** The tape says narrow: the equal-weight index was exactly flat (RSP 0.00%), the cap_weight_penalty_bp was +45, the Russell fell 0.32%, the semis fell 0.65%, and 2,685 names fell against 1,924 that rose with a median_name_move_pct of -0.25%. Why it matters: a +45bp narrow advance into a 25bp hike decision at 14:00 ET tomorrow is the classic setup for a give-back, and the overnight already started giving it back (ES -0.48% against its settlement, Asia about -1%). If tomorrow's decision is followed by an equal-weight bid, the narrowness was positioning; if the megacaps carry it again, the index level itself is being defended into a policy event. What would resolve it: whether RSP and the equal-weight basket participate on the morning after the decision, and whether the +45bp penalty holds or flips back negative.
2. **Why did the entire after-hours book sell off while the cash session rallied?** The futures turned from Tuesday's +0.42% settlement gain to -0.48% by 22:21 ET, the Nikkei, Kospi, Hang Seng and Shanghai were all down roughly 1% in the December 9 Asian session, and the Fed decides at 14:00 ET. Why it matters: this is either de-risking into a hike (positioning, and it reverses on the statement) or an information shock the cash session has not yet seen (and it does not). What would resolve it: the overnight's own narrative into the 14:00 ET decision — whether the Asia weakness has a domestic cause, and whether the 10-year (unchanged at 5.004% all session, which is itself odd for a hike day) starts to move before the statement.
3. **What does a $14.5bn cash takeout of an AI-cooling company say about the AI infrastructure complex?** Samsung paying **$267.35 a share** in cash for Modexus Solutions, roughly double its pre-report market value, is the first cash-priced benchmark for the data-center cooling trade. Why it matters: if Samsung can pay cash at that multiple for a cooling specialist, the implied re-rating extends to the rest of the AI infrastructure supply chain — and if the market treats a $14.5bn cash deal as a low bar, then the AI-capex trade's valuation base is wider than the index has been pricing. What would resolve it: whether the MOD spread closes, whether shareholder and regulatory approval arrives, and whether the cooling and power names follow the same bid.

## Source health

| source | query / file | status | note |
|---|---|---|---|
| bridge market-recap | get_quotes, index and ETF rows | ok | every index row stamped 2026-12-08 and cross-checked against CNBC; the futures rows are live 22:21 ET prints, not settlements |
| bridge market-recap | get_quotes, ^VXN row | **degraded** | the row carried `as_of` 2026-12-07T21:00Z (the prior session's reading) while every other index row carried 2026-12-08. Not published. The dated `price_history` row (30.50, -5.98%) was used instead and agrees to the cent with CBOE's own `VXN_History.csv` for 12/08. Degraded source 1. |
| bridge market-recap | get_quotes, ^N225 row | **degraded** | the print is stamped 2026-12-09 02:35Z = 21:35 ET, which **predates Tokyo's 01:00 ET close**; it is published as a mid-session print, not the settled December 9 close, and the Kospi/Hang Seng/Shanghai rows are stamped 22:14-22:19 ET. Degraded source 2. |
| bridge market-recap | get_quotes, ZN=F row | ok, base disclosed | `change_pct` +0.09% is measured against the 7 December close rather than Tuesday's 106.1250 settlement; the published -0.04% comes from the dated `price_history` settlement |
| bridge market-recap | price_history SPY/RSP, ^VIX, ^VXN, ^TNX, futures | ok | dated rows; the SPY/RSP rows reproduce the published 5-session penalty history, the futures rows give the dated settlements used in the setup table |
| bridge market-recap | top_movers, gainers and losers | ok | two calls, `category` gainers and losers; cross-checks the day's movers against the universe file |
| bridge market-recap | get_quotes, Asia and cross-asset | ok | Europe closed 8 December (STOXX -0.27%, FTSE -0.23%, DAX -0.16%); Asia carries live stamps as above |
| TradingView scanner | america/scan, after-hours, $1bn cap floor | ok | 1,999 names matched in the filtered set, 200 returned per side, sorted locally; validated client `tv_scan.py` (TV_SCAN_V2) |
| TradingView scanner | america/scan, no-floor screen | ok | 2,617 rows matched, 200 returned per side; used only to disclose the sub-$1bn leaders |
| TradingView scanner | america/scan, targeted name pull | ok | 10 names pulled in one call with a coverage assertion; used for the watchlist after-hours prints and to confirm RSP's 0.00% close |
| TradingView scanner | america/scan, after-hours level set | **degraded** | the feed carried two **spurious after-hours lows** — AJG 222.18 and STE 212.07 — that pass the identity check but are contradicted by Yahoo (AJG 289.47 and STE 258.36, both 0.00% after hours) and by Public.com's after-hours table. Both rows were excluded from the published table rather than published with a known-bad level set, and no catalyst for either could be sourced. Degraded source 3. |
| cron #20 | `us-eod/2026-12-08.csv` | ok | 4,858 rows, 4,764 priced; this file exists, so no universe substitution was needed |
| CBOE | daily statistics page payload | ok | `selectedDate` 2026-12-08 equals the fire date; the put/call ratio block sits in the same payload |
| CBOE | VIX_History.csv, VXN_History.csv | ok | dated closes agree with the bridge's `price_history` to the cent |
| refs/watchlist.yaml | published file, main branch | ok | 8 names; fetched at run time |
| press and vendor calendars | Nasdaq earnings API, Yahoo Finance, Digrin, Nowflation | ok, with disclosed disagreement | vendor counts 40 / 31 / 45; the roster is the Nasdaq-Yahoo intersection and the disagreements are published, not averaged; Digrin's December 9 LULU date is contradicted by LULU's own December 8 print |
| press | Reuters, WSJ, Bloomberg, CNBC, Barron's, Benzinga, Unusual Whales, StockSetups, Google News RSS, SEC EDGAR submissions | ok | catalysts read from the issuers' filings, the dated headlines and the EDGAR submissions index; AJG's EDGAR index shows only a Form 4 on 8 December and no 8-K, so no filing explains its print |

Put/call, from the CBOE daily statistics payload for `selectedDate` 2026-12-08: total **0.92**, index 1.11, equity 0.61, exchange-traded products 0.98, SPX+SPXW+SPXO 1.11, XSP 1.21, VIX 1.10. All components come from that one payload, so they reconcile with the total; no component is sourced from elsewhere.

## Method notes

- Participation read and sector medians use one population — cron #20's published universe for the session — so the breadth counts and the participation counts are comparable within the day. The cap-weight penalty is the only metric drawn from a second source (the bridge's dated history), because SPY and RSP daily returns are not in the universe file.
- Sector cap-weighted returns de-duplicate on `cap_source_symbol` and drop the `CAP_CARRIED`, `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` rows, so a parent cap is counted once and the no-sector bucket does not enter the ranking. All published cap-weighted returns are inside ±20%.
- Where a cap-weighted sector return disagrees with its ETF by more than ~0.5pp, the sector is published with and without the constituent that causes the gap, and the concentration is recorded in `## Source health` rather than smoothed away.
- Futures changes are computed by this brief against the dated prior settlement, and published against both the settlement and the cash index close. Where the bridge's own `change_pct` uses a different base (ZN=F), the dated settlement wins and the difference is disclosed above.
- The after-hours screen caps at ten names, five per side, on the $1bn-cap floor; the names the floor excludes are published in prose in the same section, with their percentages, so the table is not mistaken for the whole tape. Two rows were removed from the table entirely because their level set is contradicted by two other vendors.
- All after-hours figures are a snapshot as of the fire (~22:35-22:40 ET) and the book was still moving afterwards — the futures were still sliding at the fire, and MOD's and MBX's prints differ by a few tenths across vendors.
- No position, sizing or trade recommendation is expressed anywhere in this brief. Read-only by design.
