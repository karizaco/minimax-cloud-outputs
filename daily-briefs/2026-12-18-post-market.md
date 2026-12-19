---
date: 2026-12-18
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:31-22:52
session: 475536087552141
scheduled_at_ms: 1797651001076
status: ok
source: MCP bridge market-recap (get_quotes, price_history) for every index, ETF and futures close; TradingView scanner (america/scan, futures/scan) for the after-hours tape and the post-close futures indications; cron #20 us-eod/2026-12-18.csv for the EOD universe; CBOE daily statistics and dated VIX/VXN/SPX close files; refs/watchlist.yaml; Yahoo Finance chart API for the dividend-adjusted ETF return series; web_search for catalysts, both earnings calendars and the economic calendar
primary_source: MCP bridge market-recap (keyless, Yahoo-sourced) for every index, ETF and futures close
universe: cron #20 us-eod/2026-12-18.csv - 4,869 rows, 4,766 of them priced (a $2B market-cap floor applies only to the liquid set, which is 1,766 names)
degraded_sources: 2
---

# Post-market brief — Friday, 18 December 2026

**DEGRADED 2 · US post-market brief 18 Dec · three-day melt-up, Micron -6.2% on a soft guide**

## TL;DR

Friday extended the three-day rally to its best stretch since April: the S&P 500 closed **+1.46% at 7,301.33**, the Nasdaq Composite **+1.92% at 24,888.18** and the Dow **+1.23% (+601 points)**, and the S&P finished within **6.6% of its record high** after sitting nearly 12% below it earlier in the week. Participation was broad by count — **advancers 2,944** against **decliners 1,691** of 4,766 priced names, a `median_name_move_pct` of **+0.50%** and a `liquid_adv_dec_ratio` of **2.37** (1,228 up / 519 down above a $2B floor) — but the median name gained only a third of what the index gained, and the `cap_weight_penalty_bp` of **+32 bp** says why: SPY's total return **+1.48%** against RSP's **+1.16%**. That is a third of Thursday's +157 bp, so the tape narrowed but stayed mega-cap-led, with Anthropic's **+12.78%** on a $2.05tn cap the single largest contributor (+0.99pp of Information Technology's +2.73%). Two names defined the edges: **Micron -6.22%** as the street read its guide as soft, and **Praxis -13.08%** after the regulator published a rejection letter. Futures have no overnight print to find on a Friday — the CME week closed at 17:00 ET and Globex reopens Sunday 18:00 ET — so Monday's setup is the Nasdaq-100 reconstitution: Anthropic joins the index before Monday's open against roughly $12.7bn of estimated index-fund buying.

## Tomorrow's setup — Monday, 21 December 2026

Saturday 19 and Sunday 20 December are not sessions. The next trading session is **Monday 21 December**, and this section is written for that session.

### Futures and the overnight setup

**There is no overnight print yet, and there cannot be one tonight.** The CME equity-index session closed for the week at 17:00 ET Friday; Globex does not reopen until **Sunday 18:00 ET**, which is the first chance for an overnight move into Monday's cash open. Every futures figure below is Friday's settlement, not an overnight setup, and the post-close column is the TradingView futures scanner's **feed stamp, not a trade**.

| contract | Friday settlement (16:59:59 ET) | vs prior settle | vs cash index close | cash close | post-close indicative | stamp (ET) |
|---|---|---|---|---|---|---|
| ES (S&P 500 future) | 7,373.00 | **+1.55%** | **+0.98%** | 7,301.33 | 7,372.00 | 22:20 |
| NQ (Nasdaq-100 future) | 28,126.00 | **+1.66%** | **+1.08%** | 27,826.76 | 28,118.25 | 22:20 |
| YM (Dow future) | 50,017 | **+1.32%** | **+0.89%** | 49,574.63 | 50,003 | 19:26 |
| RTY (Russell 2000 future) | 2,709.10 | **+0.74%** | **+0.82%** | 2,687.17 | 2,707.40 | 22:20 |
| ZN (10-year Treasury future) | 106.2030 | -0.04% | n/a (bond future) | n/a | n/a | n/a |

Two denominators, two answers, and the second one is the one that matters: against its own settlement ES is +1.55%, against the cash index close it is +0.98%. **The futures basis persists.** Friday's settlement of 7,373.00 sat 71.67 points (+0.98%) above the 16:00 cash close of 7,301.33, after Thursday's settlement sat 64.15 points (+0.89%) above its cash close — the same unreconciled gap this brief has been carrying since 17 December, and it widened by roughly 9bp on Friday rather than closing.

One further wrinkle in the futures series itself: the bridge's quote row carries ES's prior reference as the **7,260.75 prior settlement**, while its dated history series carries the prior session's close as **7,196.25** — a 64-point disagreement inside the same feed, and 7,196.25 is almost exactly Friday's prior cash index close (7,196.60). The settlement, not the series close, is used above; which contract month the continuous series represents is still unconfirmed and is the top item of the open research queue.

**Asia printed Friday, before Friday's US session, and will not print again until Monday morning.** The Nikkei 225 closed **+1.20% at 60,482.35** (stamped 06:45Z = 01:45 ET) and the Kospi **-0.06% at 5,150.48** (stamped 11:05Z = 06:05 ET) — both already inside Friday's US cash close, so neither is an overnight leg into Monday. The weekend's macro carry is the Bank of Japan, which **raised its policy rate 25bp to 1.5% in a 7-2 vote** on Friday, a 31-year high, with two members dissenting for a hold and the statement explicitly keeping further tightening live. The yen closed the week at **161.78 per dollar**, marginally weaker on the day despite the hike.

**Gold's ETF and its future disagreed into the close, and both numbers are published separately.** The February gold future settled at **3,675.10**, **-1.59%** against its 3,734.60 prior settlement, with spot gold down about 1.1% at 3,655.27 in the Reuters midday print and a second straight weekly loss booked on hawkish Fed signals and a firm dollar. The GLD ETF closed **-1.53% at 333.99** but its own after-hours print was **+0.27% at 334.90** — a thin evening book that did not mark the underlying's move. The futures are the signal; the ETF's extended-hours print is not.

### Economic calendar — Monday, 21 December

| Time (ET) | Release | Note |
|---|---|---|
| 03:30 | Hong Kong CPI (November) | Asia opens first; a fresh inflation print before the US session |
| 06:00 | UK CBI Distributive Trades (December) | second-tier UK activity read |
| 08:30 | US Chicago Fed National Activity Index (November) | the only US data of the day; the prior reading was -0.06 |
| 10:00 | Eurozone Consumer Confidence, flash (December) | flash estimate, prior -16.9 |
| 11:30 | US 3-Month and 6-Month Bill Auctions | front-end supply |
| 19:30 | RBA Meeting Minutes | the Reserve Bank's own account of its last move |

Monday is a thin day and the weight sits behind it: **US Consumer Confidence and the Richmond Fed print Tuesday**, and **Wednesday carries GDP, personal income and outlays, durable goods and new home sales** in one morning. The week ends early — **Friday 25 December is a full US market holiday** — so this is a four-session week with the heaviest data in it on Wednesday.

### Earnings calendar — Monday, 21 December

- **After the close:** **RFIL** (RF Industries) — the only name two independent calendars agree reports on Monday. Q4 FY2026 consensus is **EPS $0.20 on revenue $24.80m**, against $0.19 and $23.96m reported in Q3.
- **Before the open:** **EBF** (Ennis) — listed by one calendar only, at a $0.40 forecast.
- **The vendors disagree on the count.** Yahoo's Monday board shows 18 earnings, most of them overseas listings, and its own page places Paychex before the open on Monday; EarningsWhispers counts **one** company on Monday and puts Paychex on Tuesday; Investing.com lists two. The roster published here is the intersection — RFIL after the close — with the disagreement disclosed rather than resolved by preference.

No watchlist name reports Monday. **PAYX** (Paychex) and **KBH** (KB Home) are the week's large caps, both on Tuesday, and neither is on the watchlist.

### News to watch for the top movers

- **RGTI +17.42%** (Rigetti Computing, $13.21) — the quantum complex ran without a fresh company release: the National Security Agency's 3 December call for faster adoption of post-quantum cryptography kept working through the sector, and Rigetti's UK unit won a government contract worth up to £8.5m over two years earlier this month.
- **QNT +16.24%** (Quantinuum, $67.70) — Quantinuum agreed to invest **$40m in photonics maker Monarch Quantum** via a senior secured convertible note, with an option to add $20m, funding the Quantum Light Engines that feed its Apollo system (2029 target) and Lumos (early 2030s). It sits on the same National Security Agency catalyst.
- **JOBY +12.84%** (Joby Aviation, $3.78) — Joby completed the **first piloted operational all-electric air-taxi flight between two Dubai vertiports**, Dubai International and Dubai Marina, with the Roads and Transport Authority; commercial passenger operations are targeted for later in 2027, pending final GCAA and FAA approvals.
- **ANT +12.78%** (Anthropic, $155.10) — Anthropic closed **above a $2tn market cap for the first time** after a six-day rally, and joins the Nasdaq-100 before Monday's open; JPMorgan estimates index funds must buy roughly **$12.7bn** of the stock (another published estimate puts the mechanical demand at $18.7bn). Separately, Anthropic is reportedly in talks with Goldman Sachs, Apollo and Blackstone to raise about **$17bn of debt to buy Nvidia chips** — the first transaction under Nvidia's $500bn AI infrastructure financing platform. Morgan Stanley's $175 price target anchors the consensus.
- **PRAX -13.08%** (Praxis Precision Medicines, $314.20) — the FDA published a **Complete Response Letter rejecting relutrigine**, citing insufficient evidence of effectiveness, a biased trial design and flawed statistical analysis. Praxis had disclosed the rejection on Tuesday and sat in a quiet period; the ulixacaltamide review continues, and Needham calls the drop a buying opportunity.
- **MU -6.22%** (Micron, $806.40) — Micron beat and guided above consensus (FQ1 revenue $63.61bn vs $62.16bn, EPS $39.93 vs $38.44; FQ2 guide $68.0bn and $43.50 against $67.4bn and $42.21), and the stock fell anyway: Bernstein called the results soft from export controls and consumer, and called the HBM outlook "underwhelming". Memory sold off; the rest of the tape did not.
- **APP +9.25%** (AppLovin, $491.70) — no company news at all; AppLovin rose with the ad-tech and AI complex (The Trade Desk +5.32%) on a Zacks note reading "encouraging signs of life" in AI names.
- **CCL +6.51%** (Carnival, $31.25) — CEO Josh Weinstein said customers are planning vacations and booking cruises further in advance; DRI +5.99% came with no company news sourced in this run.

### Tomorrow's three things to watch

- ANT — 153.91 after-hours print, 155.07 prior close — joins the Nasdaq-100 before Monday's open, and roughly $12.7bn of estimated index-fund buying lands against a $2.05tn cap; the closing auction is the level that matters.
- RFIL — 9.07 after-hours print, 8.79 prior close — reports after the close on Monday with a $0.20 EPS and $24.80m revenue consensus; the guide is the tell after a +5.65% run into the print.
- QNT — 67.00 after-hours print, 67.70 prior close — the $40m Monarch Quantum note and the National Security Agency's post-quantum call carried the quantum group; Monday's test is whether a four-name surge holds without a fresh catalyst.

## Day's tape

### Market read

One population — cron #20's EOD universe for 18 December, 4,869 rows of which **4,766 carry a priced change**.

| metric | value | basis |
|---|---|---|
| advancers | **2,944** | names closing higher, of 4,766 priced |
| decliners | **1,691** | names closing lower |
| unchanged | **131** | names closing flat |
| median_name_move_pct | **+0.50%** | median of the universe's `change_pct` (mean +0.90%, p25 -0.52%, p75 +2.09%) |
| cap_weight_penalty_bp | **+32 bp** | SPY total return +1.48% vs RSP +1.16% (bridge dated history, dividend-adjusted SPY) |
| liquid_adv_dec_ratio | **2.37** | 1,228 advancers / 519 decliners with `market_cap` at or above $2B (1,766 names) |

The count and the magnitude tell different stories, and both belong in the brief. Nearly three names rose for every one that fell, and the average name was up 0.90% — but the **median name gained 0.50% against the index's 1.46%**, so the distribution is fat on the right: a quarter of names gained more than 2.09%. This was breadth by count, concentration by size, and the +32 bp penalty is the size side of that.

**The dividend is why the penalty reads +32 bp and not -2 bp.** SPY went ex a **$2.337 distribution on 18 December**, so its raw close-to-close price return (+1.15%) is not comparable with RSP's (+1.16%, no distribution due). On a like-for-like total-return basis SPY returned **+1.48%** against RSP's +1.16%, a penalty of **+32 bp** — and the Yahoo adjusted-close series confirms it: the four earlier sessions in the window are unchanged by any distribution, and only today's SPY figure moves. Publishing the raw price pair would have printed a -2 bp penalty and claimed the equal-weight index beat the S&P on a day the S&P rose 1.46%.

**Universe caveat:** cron #20's own settle markers on this file read **4,754 CONFIRMED / 13 UNCONFIRMED / 102 NO_BAR** closes. The participation read is settled for roughly 99.7% of the universe and provisional for the rest.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-14 | -1.11 | -0.79 | -32 |
| 2026-12-15 | -1.27 | -1.33 | +6 |
| 2026-12-16 | +1.10 | +0.73 | +37 |
| 2026-12-17 | +3.30 | +1.73 | +157 |
| 2026-12-18 | +1.48 | +1.16 | +32 |

The sign still flips with leadership rather than with regime: -32 bp on a down day, then +37, then +157 on Thursday's melt-up, then +32 on Friday. **Friday is a third of Thursday's penalty**, and the sequence is the more informative part — the market has spent three sessions concentrating, and the concentration is fading faster than the index is rising. Equal-weight is still participating (RSP +1.16%), so this is a narrowing rally rather than a false one.

### Index, ETF and volatility levels

| instrument | close | day % | day range | as_of (ET) |
|---|---|---|---|---|
| S&P 500 | 7,301.33 | **+1.46%** | 7,181.06 - 7,317.13 | 16:40 |
| Nasdaq Composite | 24,888.18 | **+1.92%** | 24,312.74 - 24,897.03 | 17:15 |
| Dow Jones Industrial Average | 49,574.63 | **+1.23%** | 49,019.63 - 49,850.11 | 16:40 |
| Nasdaq-100 | 27,826.76 | **+1.53%** | 27,245.53 - 27,838.79 | 17:15 |
| Russell 2000 | 2,687.17 | **+0.72%** | 2,654.67 - 2,702.07 | 16:32 |
| Philadelphia Semiconductor | 10,194.41 | **+0.14%** | 9,844.50 - 10,210.64 | 17:15 |
| SPY | 727.39 | +1.48% total (+1.15% price) | 714.70 - 728.45 | 16:00 |
| QQQ | 677.90 | +1.57% | 663.34 - 677.90 | 16:00 |
| IWM | 266.81 | +0.71% | 263.77 - 268.25 | 16:00 |
| RSP | 215.04 | +1.16% | 212.76 - 216.50 | 16:00 |
| GLD | 333.99 | -1.53% | 332.19 - 335.51 | 16:00 |
| TLT | 80.34 | -0.30% price (+0.11% total) | 80.20 - 80.41 | 16:00 |
| VIX | 17.39 | **-14.67%** | 17.15 - 21.19 | 16:15 |
| VXN | 23.53 | **-13.21%** | 22.70 - 27.09 | 16:15 |

**The volatility collapse is the story underneath the index.** VIX fell 14.67% to 17.39 and the Nasdaq's volatility index fell 13.21% to 23.53 — both read from the dated history and cross-checked to the cent against CBOE's own dated close files, because a quote row for a volatility index can carry the prior session's reading. A 15% one-day drop in the VIX on a day the index rose 1.46% is the market buying the rally rather than hedging it.

**The semiconductor index barely moved, and that is the day's tell.** The Philadelphia Semiconductor index rose only 0.14% on a day the Nasdaq rose 1.92%, because **Micron's -6.22%** offset a broad chip bid — the same name whose guide the street called underwhelming. SMH +0.50% and SOXX -0.03% tell the same story: the chip trade went sideways on the memory name while the index rallied on everything else.

### Cross-asset

| instrument | level | day | note |
|---|---|---|---|
| 10-year Treasury yield | 4.979% | +0.8bp | range 4.975 - 4.993; the hawkish-Fed read that hit gold |
| 30-year Treasury yield | 5.372% | +0.8bp | 5.364 - 5.385 |
| 5-year Treasury yield | 4.818% | +1.3bp | 4.805 - 4.833 |
| 13-week bill yield | 4.290% | +1.0bp | front end unmoved by the equity rally |
| Dollar index | 106.441 | +0.14% | 105.812 - 106.474 |
| EUR/USD | 1.0671 | -0.56% | 1.0667 - 1.0748 |
| USD/JPY | 161.78 | +0.20% | 160.774 - 161.874; weaker yen despite the 1.5% BOJ |
| Gold, February future | 3,675.10 | -1.59% vs the 3,734.60 settlement | second straight weekly loss |
| WTI crude | 81.05 | +0.17% | 79.85 - 81.53 |
| Nikkei 225 | 60,482.35 | +1.20% | stamped 01:45 ET Friday — before the US session |
| Kospi | 5,150.48 | -0.06% | stamped 06:05 ET Friday |

The cross-asset picture is a modest dollar bid and a front end that did not rally with equities — the 13-week bill yield rose 1bp on a +1.46% index day — which is what a hawkish-Fed, no-cut-near-term read looks like. Gold's second weekly decline under the same pressure is the tell in the other direction.

### Day's movers

Liquid set (cron #20 universe, `market_cap` at or above $2B), closes and moves from that file; sectors are its GICS taxonomy.

**Gainers**

| ticker | close | day % | sector | note |
|---|---|---|---|---|
| RGTI | 13.21 | **+17.42%** | Information Technology | quantum complex, no fresh company news |
| QNT | 67.70 | **+16.24%** | Information Technology | $40m Monarch Quantum note |
| JOBY | 3.78 | **+12.84%** | Industrials | first piloted Dubai vertiport-to-vertiport flight |
| ANT | 155.10 | **+12.78%** | Information Technology | first close above a $2tn cap |
| FLY | 21.27 | **+12.24%** | Industrials | Firefly Aerospace, same space complex |
| QBTS | 10.42 | +11.80% | Information Technology | D-Wave Quantum, same catalyst |
| IONQ | 36.72 | +11.10% | Information Technology | IonQ, same catalyst; India institute MoU |
| ONDS | 4.68 | +10.90% | Information Technology | Ondas Holdings |
| RBRK | 131.30 | +9.78% | Information Technology | Rubrik, no company news sourced |
| APP | 491.70 | +9.25% | Communication Services | AppLovin, no company news |
| LUMN | 5.30 | +9.73% | Communication Services | Lumen, no company news sourced |
| CCL | 31.25 | +6.51% | Consumer Discretionary | CEO on forward bookings |
| DRI | 245.37 | +5.99% | Consumer Discretionary | no company news sourced |
| TSLA | 393.30 | +4.60% | Consumer Discretionary | Tesla, part of the index-adjacent bid |

**Losers**

| ticker | close | day % | sector | note |
|---|---|---|---|---|
| PRAX | 314.20 | **-13.08%** | Health Care | FDA complete response letter on relutrigine |
| KOD | 121.10 | **-9.90%** | Health Care | Kodiak Sciences; no fresh company release sourced |
| BRVE | 37.07 | -7.14% | Health Care | no company news sourced |
| NKE | 31.75 | **-6.78%** | Consumer Discretionary | FQ2 EPS $0.37 vs $0.53; lowest close since August 2013 |
| RCUS | 16.05 | -6.63% | Health Care | no company news sourced |
| MU | 806.40 | **-6.22%** | Information Technology | beat and guide, stock down |
| RHP | 125.40 | -6.21% | Real Estate | no company news sourced |
| SLS | 10.81 | -5.67% | Health Care | no company news sourced |
| CELC | 59.78 | -5.44% | Health Care | no company news sourced |
| IBRX | 3.77 | -5.16% | Health Care | no company news sourced |
| AAOI | 35.40 | -4.94% | Information Technology | no company news sourced |
| XXI | 4.66 | -4.90% | Financials | Twenty One Capital; prior close superseded in the file |

**Health Care is where the day's damage sat**: five of the universe's twelve worst liquid names are healthcare, two of them on regulatory news. Micron's -6.22% is the single largest cap-weighted drag in Information Technology, and Nike's -6.78% came on the worst two-day consumer print of the quarter with management now freezing hiring and travel.

### Watchlist EOD review

Closes, ranges and relative volume are cron #20's settled numbers for the five equities; IWM, GLD and TLT are index proxies outside that universe and are quoted from the bridge at 16:00 ET, with their relative volume computed against the bridge's own 20-session average. The after-hours column is the TradingView scanner's 22:35 ET snapshot, measured against the scanner's own 16:00 close.

| ticker | close | day % | day range | volume | rel vol | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 337.80 | +2.77% | 326.30 - 338.60 | 130.03M | 2.98 | 338.63 (+0.26%) |
| MSFT | 452.10 | +2.94% | 441.80 - 453.80 | 61.01M | 2.17 | 454.42 (+0.50%) |
| NVDA | 141.20 | +2.47% | 134.60 - 141.70 | 345.27M | 0.98 | 141.77 (+0.39%) |
| GOOGL | 282.50 | +0.93% | 276.00 - 283.30 | 56.38M | 1.54 | 284.31 (+0.64%) |
| AMZN | 264.40 | +1.93% | 258.90 - 266.70 | 79.11M | 1.80 | 266.17 (+0.68%) |
| IWM | 266.81 | +0.71% | 263.77 - 268.25 | 36.89M | 1.37 | 267.29 (+0.18%) |
| GLD | 333.99 | -1.53% | 332.19 - 335.51 | 9.56M | 0.91 | 334.90 (+0.27%) |
| TLT | 80.34 | -0.30% | 80.20 - 80.41 | 31.38M | 0.79 | 80.41 (+0.09%) |

The watchlist tracked the tape and then split from it: the five mega-caps closed higher by 0.93% to 2.94% on heavy volume for Apple (2.98x its average) and Microsoft (2.17x), and every one of them was still higher in the after-hours book. **Gold is the outlier**: GLD closed -1.53% and its after-hours print was +0.27%, which does not mark the -1.59% move in the February future — a thin evening ETF book repricing lazily while the future traded continuously. TLT carries its own distribution today, so its -0.30% price return is a +0.11% total return.

## Sector rotation

Cap-weighted returns are computed on one row per `cap_source_symbol` after dropping the `CAP_CARRIED`, `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` flags — **4,286 of the 4,766 priced names carry a usable cap** (90%), 24 of those carry no sector and are excluded from the ranking, leaving 4,262 names across 11 GICS sectors. Every cap-weighted return is inside the ±20% sanity band.

| sector | cap-weighted % | median name % | names | sector ETF | ETF % | gap (pp) |
|---|---|---|---|---|---|---|
| Information Technology | **+2.73%** | +1.96% | 500 | XLK | +1.69% | **+1.03** |
| Energy | **+2.26%** | +2.12% | 181 | XLE | +2.32% | -0.06 |
| Consumer Discretionary | **+2.18%** | +1.10% | 387 | XLY | +2.00% | +0.18 |
| Utilities | **+0.64%** | +0.09% | 79 | XLU | +0.59% | +0.05 |
| Real Estate | **+0.04%** | -0.18% | 183 | XLRE | +0.20% | -0.16 |
| Health Care | **+0.01%** | -0.39% | 827 | XLV | +0.13% | -0.12 |

Only top 3 and bottom 3 are published; the middle is narrow — Industrials +1.37% (SPCX +0.24pp), Consumer Staples +1.33% (WMT +0.34pp), Financials +1.16% (BRK-B +0.22pp), Materials +1.08% (NUE +0.21pp) and Communication Services +1.61% (GOOGL +0.45pp, META +0.31pp, APP +0.21pp).

**Information Technology's +1.03pp gap over its own ETF is one name.** Anthropic's +12.78% on a $2.05tn cap contributed **+0.99pp** of the sector's +2.73%; **ex-Anthropic the sector returns +1.88%**, within a fifth of a point of XLK's +1.69%. That is an index-inclusion repricing, not a sector rotation, and it is the same trade that becomes Monday's flow.

**Health Care is the mirror image of the day's leadership.** Its cap-weighted +0.01% sits *below* its -0.39% median because the largest weight (LLY, -0.75%) fell; ex-LLY the sector returns +0.14%. The sector's breadth was bad and its large-cap line was no better, and the day's regulatory and clinical prints (PRAX, KOD) sat in the middle of it.

**Energy is the only clean sector of the day.** Its +2.26% cap-weighted print lands 0.06pp from its ETF, the whole sector participated (median +2.12%), and XOM's +2.80% on a $635bn cap contributed +0.62pp without carrying it. Consumer Discretionary is the same story one step weaker: +2.18% against a +1.10% median, with TSLA's +4.60% contributing +0.91pp and the sector ex-Tesla returning +1.59%.

## After-hours movers

The TradingView scanner screen, snapshot as of 22:35 ET: US stocks and DRs above $1B of market cap with more than 50,000 after-hours shares, sorted by the extended-hours change in both directions, then ranked by absolute move, capped at 5 gainers and 5 losers. Every row passed the identity check (`postmarket_change` = (after-hours last - 16:00 close) / close) and every 16:00 close was confirmed against the bridge's regular-session close for the same symbol; every print above ±3% was cross-checked against the primary listing.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| MT | 57.81 | 60.9100 | 60.9100 | 57.8100 | 173,245 | **+5.36%** | 5.36% | 57.81 |
| BLSH | 24.21 | 25.4000 | 25.4000 | 24.1600 | 524,840 | **+4.92%** | 5.12% | 24.21 |
| ASST | 9.40 | 9.8569 | 9.8569 | 9.4000 | 3,897,540 | **+4.86%** | 4.86% | 9.40 |
| XXI | 4.66 | 4.8800 | 4.8800 | 4.6100 | 948,239 | **+4.72%** | 5.79% | 4.66 |
| ARWR | 44.77 | 46.7500 | 46.7500 | 44.7670 | 2,623,655 | **+4.42%** | 4.43% | 44.77 |
| MOH | 217.99 | 208.3660 | 217.9900 | 208.3660 | 297,392 | **-4.41%** | 4.41% | 217.99 |
| OLN | 14.01 | 13.4300 | 14.1000 | 13.4300 | 2,233,835 | **-4.14%** | 4.78% | 14.01 |
| NN | 10.15 | 9.7900 | 10.6700 | 9.7900 | 1,365,653 | **-3.55%** | 8.67% | 10.15 |
| TU | 9.79 | 9.4503 | 9.8400 | 9.4503 | 2,263,769 | **-3.47%** | 3.98% | 9.79 |
| TOP | 12.12 | 11.7000 | 12.1200 | 11.4900 | 166,847 | **-3.47%** | 5.20% | 12.12 |

`gap_fill_level` is the 16:00 close where the after-hours range brackets it and the after-hours midpoint otherwise. Every row here brackets the close, so every fill level is the prior close; a gap back to the prior close is the level that matters for each of these names.

**The table is the screen, not the session.** The $1B market-cap floor is the contract's screen and it hides the night's real extremes: with the floor lifted, the largest after-hours gainer was **TROO +55.16%** and **ATPC +46.28%**, with RNAZ +20.00%, INUV +15.24% and MODD +12.33% following; the largest losers were **JUNS -40.00%**, **BDRX -33.48%** and **ZDGE -31.53%**, with ZJYL -21.54% and SORN -21.40% behind them. Over-the-counter rows were excluded from the published table, and the session's leaders on filings rather than prints — Jupiter Neurosciences on share issuance for its Vibes Therapeutics acquisition, Agape ATP on withdrawing a shelf registration.

**One vendor's 18:30 ET snapshot disagreed with the 22:35 ET tape on the large caps.** An early after-hours board showed Globe Life **+9.27%** to 151.23 and M&T Bank **+8.19%** to 204.30; by the 22:35 ET scanner snapshot both had settled flat on their closes with single-print ranges. The scanner's print is the source of record and the earlier figures are quoted, not blended.

## After-hours earnings reactions

- **No S&P 500 company reported after Friday's close.** Two independent after-hours boards agree the bell brought no major quarterly results, so there is no EPS or revenue reaction to publish from the session's own prints.
- **MU -0.26% after hours** (last 804.30, range 801.60 - 806.85, 9.37m shares) — Micron's after-hours print was mild next to the -6.22% regular session; an early board had it at -0.57% near 801.79 shortly after the bell, and the scanner's 22:35 ET print is the source of record. The reaction to the guide is already in the cash close, not in the evening book.
- **NKE +0.27% after hours** (last 31.84, range 31.75 - 31.87, 14.95m shares) — Nike stabilised after a -6.78% session and a fiscal Q2 profit of $543m ($0.37 a share) against $792m ($0.53) a year earlier; management is now limiting hiring and travel in the second half of fiscal 2027 and reiterated a revenue decline of about $4bn for the year. The specific guidance line was not sourced in this run, so no catalyst is asserted beyond what the company said publicly.
- **ANT -0.75% after hours** (last 153.91, range 152.66 - 158.64, 234.2m shares) — the largest after-hours volume on the board by two orders of magnitude, and a mild fade from a +12.78% cash session. The trade that matters is Monday's index flow, not Friday's evening book.
- **The rest of the session's tape was filing-driven, not earnings-driven** — the pattern that produced JUNS -40.00% and ATPC +46.28% in the small-cap screen, while the mega-caps sat flat.

## Open research queue

1. **Should `cap_weight_penalty_bp` be computed on total returns?** SPY's $2.337 distribution went ex on 18 December, and the contract's formula — the raw `daily_return_pct` pair from the bridge's dated history — printed **-2 bp** today while the dividend-adjusted comparison printed **+32 bp**. That is a sign flip on the fleet's headline breadth metric, caused entirely by a cash distribution. It matters because the sign of this metric is read as "did the mega-caps lead", and on any ex-distribution day the raw series says the opposite. It would be resolved by a standing rule to use dividend-adjusted ETF returns for both legs, and by re-deriving the history table across the 21 September and 18 December ex-dates to see how many prior readings were distorted the same way.
2. **Is the futures basis a structural feature of this feed or a real basis, and which contract month is it?** The bridge's quote row carries ES's prior reference as the 7,260.75 prior settlement while its dated history series carries the prior session's close as 7,196.25 — 64 points apart, with the series value almost exactly the prior cash index close. On top of that, Friday's settlement sat +0.98% above the cash close after +0.89% the day before, so the gap is widening rather than closing. It matters because the overnight's sign flips with the denominator, and Monday is the first session with a live Globex print to test it against. It would be resolved by the CME settlement file for 17-18 December together with the December and March contract closes.
3. **Is the quantum complex's move a catalyst trade or a momentum bid?** Rigetti +17.42%, Quantinuum +16.24%, D-Wave +11.80% and IonQ +11.10% in one session, on a National Security Agency statement dated **3 December** and one company-specific note (Quantinuum's $40m Monarch Quantum investment). Two of the four had no fresh company news at all. It matters because the group is now the market's second-largest concentrated bet after Anthropic, and the catalyst behind it is two weeks old. It would be resolved by relative volume and short-interest data in the group and by whether the names hold the gap into Monday's open without a new headline.

## Source health

| source | query | status | note |
|---|---|---|---|
| MCP bridge, pack `market-recap` | probe_mcp.py | ok | `catalog_ok total=178 finance_tools=0` — no financial MCP registered; the bridge is the quote source of record |
| MCP bridge `get_quotes` | 26 symbols (indices, ETFs, sector ETFs), 5 futures and 9 cross-asset legs, then 50 single names in three batches | ok | every index row carried `as_of` 2026-12-18 (indices 16:32-17:15 ET, ETFs 16:00 ET, futures 16:59:59 ET settlement); no stale prior close was found in any index or volatility row |
| MCP bridge `price_history` | SPY, RSP, ^VIX, ^VXN, ^GSPC, ^RUT, the eight watchlist names and four futures contracts, 2026-11-20 to 2026-12-18 | ok | source for the 5-session cap-weight history, the volatility closes, the watchlist volume averages and the futures settlement series |
| TradingView america scanner | after-hours screen, >$1B cap, >50k AH volume | ok | HTTP 200, 2,363 names in the contract screen; two sorted pages (200 rows each) pulled, 199 and 195 rows kept after venue and identity filters |
| TradingView america scanner | same screen with the market-cap floor lifted | ok | HTTP 200, 3,629 names — used only to disclose the leaders the floor hides |
| TradingView america scanner | 37 named tickers (movers, index changes, earnings names) in one `in_range` call | ok | HTTP 200, 37 rows; used for after-hours prints on specific names and for the watchlist |
| TradingView futures scanner | CME_MINI:ES1!, NQ1!, YM1!, RTY1! and EUREX:FDAX1! | ok | `update_time` 22:20 ET (19:26 ET for YM) — a post-close feed stamp, not a trade print |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily | **stale session** | HTTP 200, but the payload's `selectedDate` is **2026-12-17**, not the fire date — Friday's session statistics were not published by the 22:47 ET fetch. Total put/call **0.73** (7,049,621 puts / 9,690,524 calls), index 0.81, equity 0.58, ETP 0.75, SPX+SPXW+SPXO 0.92, XSP 0.87, VIX 0.35 — all from the one payload, and all for the **17 December** session |
| CBOE dated index history | VIX_History.csv, VXN_History.csv, SPX_History.csv | ok | VIX 17.39, VXN 23.53 and SPX 7,301.33 agree to the cent with the bridge's dated history and the cash index close |
| Yahoo Finance chart API | SPY, RSP, TLT, GLD, IWM with `events=div` | ok | the dividend events behind SPY's $2.337 and TLT's $0.326 distributions, and the adjusted-close series used to confirm SPY's +1.48% total return on a day whose raw price return was +1.15% |
| cron #20 `us-eod/2026-12-18.csv` | outputs repo, `main` | ok | HTTP 200, 4,869 rows / 4,766 priced — the universe for the participation read and the sector rotation. The file's own settle markers read 4,754 CONFIRMED / 13 UNCONFIRMED / 102 NO_BAR, which is disclosed in `### Market read` but degrades no published number |
| `refs/watchlist.yaml` | outputs repo, `main` | ok | HTTP 200, 8 names |
| Web | Reuters, CNBC, Investing.com, Yahoo Finance, Benzinga/Longbridge, GuruFocus, Globe and Mail, TradingView, WSJ, AP, EarningsWhispers, Econoday, Zacks, TradingView News, a rolling US macro calendar | ok | catalysts, both earnings calendars, the economic calendar and the weekend macro carry |

**Sub-$1B after-hours movers disclosed (hidden by the contract's screen):** TROO +55.16%, ATPC +46.28%, RNAZ +20.00%, INUV +15.24%, MODD +12.33%, SBMT +12.27%, HSDT +11.81%, MENS +11.11%, CSTE +10.04%, ONCY +9.42% on the way up; JUNS -40.00%, BDRX -33.48%, ZDGE -31.53%, ZJYL -21.54%, SORN -21.40%, WFF -21.39%, HEPS -19.92%, EJH -14.50%, HCAI -14.17%, PDC -14.12%, FFTT -12.61% on the way down. The published after-hours table is a $1B-cap screen, not the whole tape. A reverse-split artifact in the same screen — Jupiter Neurosciences printed a +219.7% regular-session move on its settled file — is a share-count discontinuity, not an economic gain, and no split-affected name is published as a day mover.

**Vendor differences disclosed, not blended.** An 18:30 ET after-hours board showed Globe Life +9.27% and M&T Bank +8.19% where the 22:35 ET scanner showed both flat; Micron read -0.57% shortly after the bell against -0.26% on the scanner; the bridge's quote rows differ from the settled universe file on a handful of names (JOBY +12.50% against +12.84%, ACHR +9.19% against +9.59%, RBRK +9.67% against +9.78%, DRI +5.99% against +5.82%, NKE -6.65% against -6.78%), and Twenty One Capital's prior close is flagged superseded in that file. In each case the published figure is the one from the source of record for that field and the other is quoted here.

**One CBOE component read is not published:** the OEX put/call ratio renders as 11.00 in the page payload, so it is left out rather than published from a rendering that disagrees with itself. The totals above are taken from the raw payload and reconcile with the volume block.

**Rows excluded from published tables:** over-the-counter venues were excluded from the after-hours screen, one row of the exchange field `CBOE` was excluded with them (its move was -0.37%, immaterial), and rows flagged `CAP_CARRIED` (a share class carrying its parent's cap), `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` were dropped from the cap-weighted sector columns.

## Method notes

- **Universe.** Cron #20's `us-eod/2026-12-18.csv` — 4,869 rows, 4,766 priced. The participation read uses all 4,766; the liquid set is `market_cap` >= $2B (1,766 names).
- **Sector rotation.** Cap-weighted returns use one row per `cap_source_symbol` after dropping `CAP_CARRIED`, `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` rows, leaving 4,286 names with a usable cap of which 24 carry no sector; 4,262 names are classified across 11 GICS sectors. All cap-weighted returns were asserted inside ±20%. The `NO_SECTOR` bucket is excluded from the ranking and is not a sector.
- **`cap_weight_penalty_bp`** = (SPY total return - RSP `daily_return_pct`) x 100, rounded to the nearest basis point, with SPY taken on a dividend-adjusted basis because 18 December was its ex-distribution date; the four earlier sessions in the window had no distribution, so their figures are identical on either basis. Positive means the cap-weighted index outperformed the equal-weight index.
- **Volatility indices** were read from the dated history and cross-checked against CBOE's own dated close files, because a quote row for a volatility index can carry the prior session's row.
- **After-hours.** The TradingView scanner snapshot is as of 22:35 ET. The 16:00 close is settled; the extended-hours print is not, and it keeps moving after the fire. Every published row passed the internal identity check and every prior close was confirmed against the bridge's regular-session close.
- **Futures.** Published against the prior settlement and against the cash index close, with the unreconciled basis stated rather than smoothed over. On a Friday there is no overnight print: the CME equity-index week closed at 17:00 ET and reopens Sunday 18:00 ET, and the post-close prints are feed stamps.
- **Asia.** Friday's own closes, each stamped, and explicitly not an overnight leg — Asia does not trade again until Monday morning.
- **Put/call.** The total and its splits are published from one CBOE payload **with its session date attached**; the session the payload carries is 17 December, not the fire date, and that is disclosed above and counted as a degraded source.
- Read-only by design: no trades, no positions, no portfolio commentary.
