---
date: 2026-12-01
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:55
session: 469520016392395
scheduled_at_ms: 1796182200989
status: ok
source: MCP bridge market-recap (get_quotes, price_history) - TradingView scanner - cron #20 us-eod/2026-12-01.csv - CBOE daily statistics + dated volatility files - refs/watchlist.yaml - Treasury auction schedule - web_search
primary_source: MCP bridge market-recap (quote source of record)
universe: cron #20 us-eod/2026-12-01.csv - 4,898 names, 4,850 priced
degraded_sources: 1
---

# Post-market brief — Tuesday, 1 December 2026

## TL;DR

The index was green and the median stock was almost exactly flat, so the tape is narrow again: the S&P 500 closed +0.81% at 7,404.20 and the Nasdaq Composite +1.31%, yet across cron #20's 4,850-name EOD universe **median_name_move_pct was +0.11%** with **advancers** 2,534 against **decliners** 2,149, and the equal-weight index (RSP) rose +0.41% against the cap-weighted SPY proxy's +0.84% — a **cap_weight_penalty_bp of +43**. In the liquid set (1,794 names above $2B) **liquid_adv_dec_ratio was 1.38** (1,031 advancers, 747 decliners), so participation was actually healthy underneath a leadership-driven index. The leadership was semiconductors and AI infrastructure: the Philadelphia Semiconductor index closed +4.71%, SMH +3.99%, and Cerebras +17.29% on a multiyear agreement with the leader of that complex. The overnight does NOT extend the session: at 22:20 ET the ES future was 7,389.75, -0.34% against its settlement and -0.20% against the cash close, and the NQ future 27,312, -0.91% against its settlement and -0.77% against the Nasdaq 100 close — the semiconductor complex gave back the day's gain after hours, with Credo -9.74% and Marvell -5.13% on guidance. The live Asia cash leg is still up (Nikkei +1.66%, Kospi +1.02% on 2 December stamps). Caveat: one bridge quote row came back stale (^VXN carried 2026-11-27); the published VXN is the dated close from `price_history`, cross-checked against CBOE's own file.

## Tomorrow's setup — Wednesday, 2 December 2026

### Futures and the overnight setup

Every futures row was date-checked. The freshest quote is stamped 22:20:51 ET — nine minutes before the 22:30 fire — so the post-18:00 ET Globex session **is** in the data and this is a real overnight, not a stale settlement. Each future is published against **both** its prior settlement and the cash index close, because only the cash-close comparison answers "did the overnight extend the session's move?".

| contract | last | vs prior settle | vs cash index close | as_of (ET) |
|---|---|---|---|---|
| ES=F | 7,389.75 | -0.34% (settle 7,415.25) | **-0.20%** (S&P 500 7,404.20) | 22:20:51 |
| NQ=F | 27,312 | -0.91% (settle 27,563.25) | **-0.77%** (Nasdaq 100 27,523.77) | 22:20:54 |
| YM=F | 51,004 | +0.05% (settle 50,980) | +0.13% (Dow 50,935.33) | 22:20:41 |
| RTY=F | 2,767.30 | -0.14% (settle 2,771.10) | +0.05% (Russell 2000 2,766.06) | 22:20:52 |
| ZN=F | 105.5938 | -0.22% (settle 105.8281) | n/a | 22:20:51 |
| GC=F | 3,598.70 | -0.80% (settle 3,627.70) | n/a | 22:21:27 |
| CL=F | 86.52 | +0.13% (settle 86.41) | n/a | 22:21:18 |

**The overnight fades the session's leader rather than extending it.** On the cash-close comparison the ES future is -0.20% and the NQ future -0.77%, so the semiconductor bid that carried the cash session (SOX +4.71%) is not being carried into the open. That fade is earnings-driven, not macro: the two after-hours losers in the complex are Credo (-9.74%, fiscal Q3 revenue guided to 645-655M against a consensus slightly above it, and adjusted gross margin to 65-67% against 67.5% modelled) and Marvell (-5.13% after closing +6.03%, having guided the next quarter to 3.9B — above the street — and set a 2031 adjusted EPS target above 35 on the pending Lumentum acquisition). A market that sold a guide that was above consensus is a market paying for perfection in the AI complex, not one repricing the macro.

**The overnight has two legs — the Asia cash leg is still up, and it is stamped:**

| Asian index | last | change | as_of (ET) | prior session |
|---|---|---|---|---|
| Nikkei 225 | 61,357.52 | +1.66% | 21:35 | 60,355.85 (+0.47% on 1 December) |
| Kospi | 5,338.69 | +1.02% | 22:24 | 5,284.58 (+1.21% on 1 December) |
| Hang Seng | 22,524.63 | -1.21% | 22:29 | 22,800.89 (-0.44% on 1 December) |
| Shanghai Composite | 3,658.07 | +0.13% | 22:29 | 3,653.22 (-0.58% on 1 December) |

Both numbers are stamped because a live Asian index is a moving print: Reuters read the Kospi **more than 3%** higher in early trade on 2 December, and a second live read put the Nikkei +2.85%, while the bridge's own stamps at 21:35 and 22:24 ET show +1.66% and +1.02% — the Asian leg gave most of its early gain back while the US futures were fading.

**Do not blend the ETF's after-hours print with the futures.** GLD closed -0.46% at 330.62 and its extended-hours print at the fire was 328.87 (-0.53%), while the December gold future is 3,598.70, -0.80% against the 3,627.70 settlement. The ETF's after-hours book is thin and repricing lazily while the futures trade continuously — treat the **futures** as the overnight signal and the ETF as the session leg.

**Rates are the constraint on the whole AI trade.** The 10-year Treasury yield closed Tuesday around 5.056% (CNBC, dated 1 December), up 13bp on the day and back above 5% for the first time since 20 November, with a 25bp December Fed hike widely expected at the 9 December meeting and roughly 42bp of tightening priced by January (ING via CNBC). The 10-year future is -0.22%, and long-duration AI multiples rising into a 5% risk-free rate is the tension the whole tape is holding.

**Oil is the day's other macro surprise.** WTI settled +4.87% at 86.41 after mounting tanker attacks in the Persian Gulf renewed supply-risk premium, while OPEC+ deferred its 2027 quota decisions into next year (Bloomberg via TT, 1 December). Brent for February settled +4.2% at 94.24. The oil future is +0.13% more overnight at 86.52.

### Economic calendar

| time (ET) | release | forecast | prior |
|---|---|---|---|
| 08:15 | ADP National Employment Report (November) | +80K | +86K |
| 10:30 | EIA weekly petroleum status report | n/a | n/a |
| 13:00 | Treasury 17-week bill auction | n/a | n/a |

Three notes on the calendar itself. First, the vendors **disagree on the ADP forecast**: Yahoo Finance and 1trader both carry +80K against +86K prior, and Intelwire carries "about 80,000", while Finance Greater lists the prior (+86K) with no forecast at all. The table above carries the sourced +80K consensus. Second, the ADP print is a rehearsal for Friday's November jobs report (consensus +90,000 payrolls, unemployment steady at 4.1%, average hourly earnings +0.3% m/m, per Intelwire). Third, **there is no coupon Treasury auction tomorrow** — the Treasury's own tentative schedule puts the 3-year note on 7 December, the 10-year on 8 December and the 30-year on 10 December, with only the 17-week bill on 2 December; a vendor calendar that lists a "$44B 7-year auction" for 2 December conflicts with the Treasury's schedule and is not treated as a tomorrow event (see `## Source health`).

### Earnings calendar

Published as the intersection of four vendors — EarningsWhispers, ATLAS, Hyperstocks and OpenCapital — i.e. only names at least three of the four carry, and only with a sourced consensus EPS. The vendors' estimates are on different bases: for Salesforce, OpenCapital carries 3.45 and ATLAS 2.41; for Snowflake, OpenCapital 0.60 and ATLAS -0.32 (a GAAP-versus-adjusted difference, not a disagreement about the business); for Netskope, OpenCapital -0.03 and ATLAS -0.21.

| ticker | when | consensus EPS | revenue forecast | basis note |
|---|---|---|---|---|
| CRM | after the close | 3.45 | 11.5B | ATLAS carries 2.41 |
| SNOW | after the close | 0.60 | 1.7B | ATLAS carries -0.32 |
| FIVE | after the close | 1.21 | 1.2B | |
| AEO | after the close | 0.50 | 1.47B | |
| NTSK | after the close | -0.03 | 228.2M | ATLAS carries -0.21 |
| BLBD | after the close | 1.42 | 549.3M | |
| DSGX | after the close | 0.61 | 217.4M | |
| AI | after the close | -0.21 | 53.1M | ATLAS carries -0.58 |
| PHR | after the close | 0.12 | 128.4M | |
| MEI | after the close | -0.23 | 257.7M | |
| AOUT | after the close | 0.37 | 59.0M | |
| TLYS | after the close | 0.09 | 149.3M | |
| M | before the open | -0.17 | 4.7B | |
| SIG | before the open | 0.85 | 1.4B | |
| CBRL | before the open | -0.03 | 816.5M | |
| DCI | before the open | 0.97 | 1.0B | |
| BMO | before the open | 2.66 | 7.1B | |
| BNS | before the open | 1.54 | 7.4B | |
| VFS | before the open | -0.36 | 1.23B | |
| CXM | before the open | 0.11 | 215.5M | |

The counts disagree and the tail disagrees with the core: EarningsWhispers 34 (16 before the open, 18 after), EarningsToday 45, EarningShark 44, Seeking Alpha 32, ATLAS 31, Hyperstocks 26. Names outside the core appear in only one or two vendors and are not published here. Two vendor date errors are excluded: Credo and NetApp are listed by some vendors for 2 December but both **reported on 1 December** (their after-hours prints are in the movers table below), so they are not tomorrow's events.

### News to watch for the top movers

- **BE +18.09%, close 227.22** — a Texas permit filing shows SpaceX could use roughly 4.3GW of Bloom fuel cells to power a data centre at Starbase for its planned orbital constellation; analysts put the opportunity near 15B of sales. What to watch: whether a named contract follows, and whether the after-hours fade to 225.02 (-0.97%) becomes a full give-back.
- **CBRS +17.29%, close 116.77** — a multiyear agreement with the leader of the AI complex to combine its Dynamo inference software with the Wafer Scale Engine for agent-based inference. What to watch: the after-hours book, which was not among the leaders despite the session's move.
- **HUT +15.21%, close 64.92** — an 18-year, 7.2B lease with a developer of frontier models, plus the company's first in-house data-centre build-out. What to watch: the after-hours print; a lease with a counterparty of this profile is a financing question as much as a demand one.
- **FRVO +17.70%, close 11.97** — UBS initiated coverage with a buy rating and an 18 price target, on AI-driven power optimism spilling into geothermal. What to watch: the close was 11.88 in one report and 11.97 on the bridge; treat the broker's target as opinion, not a catalyst.
- **SMMT +15.04%, close 23.48** — a second-day extension of the Phase III HARMONi-3 squamous-cohort readout, in which the combination delivered a statistically significant progression-free-survival improvement over the established comparator. What to watch: the squamous cohort is only part of the study.
- **PCVX -23.12%, close 50.00** — the Phase 2 infant data for the 31-valent pneumococcal candidate missed the IgG seroresponder benchmark on four shared serotypes against the established comparator, even as it met thresholds on 14 shared serotypes and 11 unique ones. What to watch: whether the coverage story can survive the shortfall on the shared serotypes; on 9.3x relative volume the market has already said it cannot.
- **RBRK -13.60%, close 100.85** — third-quarter revenue rose 32% to 461.5M and every guided metric was beaten, but the fourth-quarter revenue guide midpoint of 457M is about 1% **below** the third quarter's revenue, a rare sequential dip for a company valued on acceleration.
- **NIO -7.27%, close 2.68** — beat on both earnings and revenue (adjusted 0.33 per share against a loss of 0.03 expected) but guided a weak fourth quarter on deliveries and revenue.
- **CPRT -5.38%, close 30.23** — first-quarter EPS 0.37 against 0.41 expected and revenue 1.21B against 1.22B expected.
- **The chip complex did the moving** — AMD +8.40%, DELL +7.49%, ANET +7.46%, GLW +8.81%, MU +5.96%, INTC +5.64%, AVGO +5.41%, LITE +5.38%, STX +5.33%, WDC +4.85% — while the two megacaps that dominate the cap-weighted index went the other way: MSFT -2.41% and AAPL -0.79% with no sourced catalyst.

### Tomorrow's three things to watch

- CRM — 194.49 close, 195.95 after-hours last — reports fiscal third-quarter results after the close on Wednesday, with consensus at 3.45 of adjusted earnings on 11.5B of revenue; the data-product attach rate and the margin guide are the tell, because the company enters the print 26% lower year to date with debt and interest costs rising against stalled operating income.
- SNOW — 299.72 close, 304.50 after-hours last — reports after the close on Wednesday as the second large software print of the week; after Okta and MongoDB were both sold on margins and guidance, the bar for a consumption-and-guidance beat is the highest of the quarter.
- NVDA — 156.67 close, 156.75 after-hours last — its general counsel appears for the closed-door House committee interviews on Wednesday, ahead of the chief executive's public Senate Banking hearing on Thursday; the export-control headline is the risk that moves the tape, and the stock rose 2.70% on the session without a company filing behind it.

## Day's tape

### Market read

| metric | value | where it comes from |
|---|---|---|
| `advancers` | 2,534 | cron #20 `us-eod/2026-12-01.csv`, 4,850 priced names |
| `decliners` | 2,149 | same |
| `unchanged` | 167 | same |
| `median_name_move_pct` | +0.11% | same — 1,030 names sit inside ±0.2%, which is why the median is nearly flat |
| `cap_weight_penalty_bp` | +43 | bridge `price_history`: SPY +0.836% − RSP +0.409% |
| `liquid_adv_dec_ratio` | 1.38 | 1,031 advancers / 747 decliners in the 1,794 names with market cap above $2B |

The read: an index up 0.81% with a **+0.11%** median name, but breadth underneath is positive — 1,031 advancers against 747 decliners in the liquid set, a ratio of 1.38, the opposite of the previous session's 0.73. That combination is the signature of a leadership-driven tape rather than a broadly broken one: the median name barely moved because the two mega-caps that dominate the index (Microsoft -2.41% and Apple -0.79%) offset the semiconductor bid, not because participation dried up.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-11-24 | -0.49 | +0.54 | -102 |
| 2026-11-25 | -0.29 | +0.83 | -112 |
| 2026-11-27 | +1.62 | +1.22 | +40 |
| 2026-11-30 | +0.63 | -0.31 | +94 |
| 2026-12-01 | +0.84 | +0.41 | +43 |

The penalty has flipped sign and back three times in six sessions, which is what a genuine rotation looks like — not a one-way drift. Tuesday is the middle of that whipsaw: +43bp, less than half the previous session's +94, and the equal-weight index rose on an up day for the first time since 25 November. 26 November was a market holiday, so the five sessions above are the five most recent.

### Index, ETF and volatility levels

| instrument | close | change | as_of (ET) | note |
|---|---|---|---|---|
| S&P 500 (^GSPC) | 7,404.20 | +0.81% | 16:50 | third straight gain, but below the 7,442 high of the day |
| Nasdaq Composite (^IXIC) | 24,800.05 | +1.31% | 17:15 | |
| Dow Jones (^DJI) | 50,935.33 | +0.22% | 16:50 | lagged the other two by a mile |
| Russell 2000 (^RUT) | 2,766.06 | +0.54% | 16:30 | small caps went nowhere |
| Nasdaq 100 (^NDX) | 27,523.77 | +1.69% | 17:15 | |
| Philadelphia Semiconductor (^SOX) | 9,883.19 | +4.71% | 17:15 | the day's leadership |
| SPY | 739.05 | +0.84% | 16:00 | |
| QQQ | 670.01 | +1.80% | 16:00 | |
| RSP | 218.59 | +0.41% | 16:00 | equal-weight proxy — green, but less than SPY |
| IWM | 275.52 | +0.70% | 16:00 | |
| DIA | 509.16 | +0.34% | 16:00 | |
| SMH | 467.13 | +3.99% | 16:00 | |
| VIX | 19.26 | -12.30% | 16:15 | dated close from `price_history`; CBOE file agrees (12/01 close 19.260) |
| VXN | 27.26 | -10.51% | 2026-12-01 close | **the bridge's quote row was stale** — it carried 2026-11-27 (33.34, -13.47%); the published row is the dated close from `price_history`, cross-checked against CBOE's `VXN_History.csv` (12/01/2026 close 27.260). Counted in `degraded_sources`. |

**Put/call (Cboe, session 2026-12-01, the payload's own `selectedDate` and `prevTradingDay` both read 2026-12-01):** total **0.88**, index 1.10, equity 0.56, exchange-traded products 0.85, SPX + SPXW + SPXO 1.10, XSP 1.28, OEX 1.00, VIX 1.08, MGTN 0.33. Every split here comes from the same payload and reconciles with the total (total volume 7,342,947 calls against 6,450,390 puts; index volume 3,457,904 calls against 3,814,707 puts). The equity ratio at 0.56 is again the day's tell: index options were bid while single-stock options were not — the options-market version of the same narrow leadership the breadth describes, on a session when the median name was flat.

The volatility complex came off hard for a second session: VIX -12.30% and VXN -10.51%, both on a session with no fear event. The vol crush came from the AI rebound, not from the tape calming.

### Cross-asset

| instrument | level | change | as_of (ET) | note |
|---|---|---|---|---|
| Gold future (GC=F) | 3,598.70 | -0.80% vs 3,627.70 settle | 22:21:27 | the overnight signal |
| GLD (ETF) | 330.62 | -0.46% close; 328.87 (-0.53%) after hours | 22:35 | the session leg — thin book, repricing lazily |
| WTI future (CL=F) | 86.52 | +0.13% vs 86.41 settle | 22:21:18 | the session settled +4.87% on Persian Gulf tanker attacks |
| Dollar index (DX-Y.NYB) | 104.76 | +0.04% | 22:21:27 | firm on hawkish Fed pricing |
| 10-year Treasury future (ZN=F) | 105.5938 | -0.22% vs 105.8281 settle | 22:20:51 | cash yield ~5.06% on Tuesday |
| 10-year Treasury yield (cash) | ~5.056% | +13bp | 2026-12-01 | CNBC, dated 1 December — back above 5% for the first time since 20 November |

### Day's movers

| name | close | change | market cap | catalyst |
|---|---|---|---|---|
| GLAS | 2.36 | +100.00% | 205.2M | no sourced catalyst |
| BIAF | 2.65 | +79.05% | 4.8M | no sourced catalyst |
| SCLX | 1.62 | +68.36% | 13.8M | no sourced catalyst |
| TPST | 0.474 | +56.33% | 7.6M | no sourced catalyst |
| ARAY | 4.81 | +54.66% | 14.4M | no sourced catalyst |
| BNAI | 16.49 | +53.68% | 123.5M | no sourced catalyst |
| ABTC | 5.83 | +44.67% | 424.5M | no sourced catalyst |
| BE | 227.22 | +18.09% | 66.5B | SpaceX Starbase data centre could use ~4.3GW of fuel cells |
| CBRS | 116.77 | +17.29% | 27.7B | multiyear AI-inference agreement with the leader of the AI complex |
| FRVO | 11.97 | +17.70% | 3.5B | UBS initiated at buy, 18 price target |
| HUT | 64.92 | +15.21% | 8.0B | 18-year, 7.2B AI data-centre lease |
| SMMT | 23.48 | +15.04% | 18.7B | Phase III HARMONi-3 squamous cohort: significant PFS improvement |
| MTZ | 181.93 | +13.97% | 14.6B | no sourced catalyst |
| DELL | 353.01 | +7.49% | 228.8B | AI server and data-centre equipment demand |
| ANET | 195.71 | +7.46% | 246.9B | AI networking complex |
| GLW | 118.17 | +8.81% | 101.8B | AI data-centre build-out |
| MU | 731.58 | +5.96% | 826.2B | memory complex |
| INTC | 62.54 | +5.64% | 315.5B | semiconductor complex |
| AVGO | 341.86 | +5.41% | 1,626.4B | AI complex |
| LITE | 580.35 | +5.38% | 52.1B | AI optical complex |
| STX | 593.65 | +5.33% | 134.5B | storage complex |
| WDC | 337.22 | +4.85% | 121.6B | storage complex |
| PCVX | 50.00 | -23.12% | 7.4B | Phase 2 infant data missed on four shared serotypes |
| RBRK | 100.85 | -13.60% | 20.8B | Q4 revenue guide midpoint below Q3 revenue |
| CNR | 74.55 | -11.05% | 3.7B | no sourced catalyst |
| NIO | 2.68 | -7.27% | 6.6B | Q3 beat, weak Q4 delivery and revenue outlook |
| CAH | 265.27 | -5.53% | 61.7B | no sourced catalyst |
| SHOO | 36.35 | -5.39% | 2.7B | no sourced catalyst |
| CPRT | 30.23 | -5.38% | 28.0B | Q1 EPS 0.37 vs 0.41 expected |
| SIG | 107.97 | -4.70% | 4.2B | no sourced catalyst |
| ACIW | 48.19 | -5.31% | 4.9B | no sourced catalyst |
| MSFT | 475.46 | -2.41% | 3,530.5B | no sourced catalyst |

All closes and changes above are the bridge's prints (the quote source of record). Cron #20's CSV carries the same values to the cent for every name except three: Glass House Brands (CSV 2.46 / +109.40% against the bridge's 2.36 / +100.00%), Nio (CSV 2.675 / -7.76% against 2.68 / -7.27%) and Signet Jewelers (CSV 107.80 / -4.85% against 107.97 / -4.70%).

### Watchlist EOD review

| ticker | close | change | day low | day high | volume | rel. volume | after-hours print |
|---|---|---|---|---|---|---|---|
| AAPL | 351.19 | -0.79% | 348.45 | 351.72 | 38,431,177 | 0.78 | 351.64 (+0.13%) |
| MSFT | 475.46 | -2.41% | 471.96 | 484.80 | 34,207,075 | 1.25 | 476.16 (+0.15%) |
| NVDA | 156.67 | +2.70% | 155.57 | 159.98 | 232,233,063 | 0.84 | 156.75 (+0.05%) |
| GOOGL | 299.98 | +1.63% | 294.55 | 301.68 | 41,793,715 | 0.99 | 297.76 (-0.74%) |
| AMZN | 262.48 | +1.45% | 251.15 | 262.96 | 56,612,768 | 1.14 | 263.14 (+0.25%) |
| IWM | 275.52 | +0.70% | 272.35 | 276.62 | 20,357,937 | n/a | 275.65 (+0.05%) |
| GLD | 330.62 | -0.46% | 329.40 | 334.71 | 9,361,855 | n/a | 328.87 (-0.53%) |
| TLT | 79.88 | -2.00% | 79.87 | 80.58 | 59,133,248 | n/a | 79.88 (0.00%) |

Relative volume is `n/a` for the three ETFs: cron #20's EOD universe holds single stocks, so no relative-volume field exists for IWM, GLD or TLT. The after-hours prints are the TradingView scanner's, one targeted pull for the eight watchlist names, stamped at the fire. Note the divergence inside the watchlist: the two names that fell (Microsoft -2.41% and Apple -0.79%) both recovered slightly after the bell, while Alphabet gave back 0.74% of its session gain after hours even after a +1.63% day.

## Sector rotation

| sector | cap-weighted % | median % | sector ETF | ETF % | gap | names |
|---|---|---|---|---|---|---|
| Information Technology | +2.00% | +2.89% | XLK | +2.28% | -0.28pp | 503 |
| Energy | +1.60% | +1.89% | XLE | +1.40% | +0.20pp | 182 |
| Communication Services | +1.50% | +0.71% | XLC | +1.49% | +0.01pp | 159 |
| Real Estate | -0.17% | -0.38% | XLRE | -0.30% | +0.13pp | 188 |
| Consumer Staples | -0.96% | -0.53% | XLP | -0.76% | -0.20pp | 145 |
| Health Care | -1.18% | -0.17% | XLV | -1.37% | +0.19pp | 842 |

**Every sector sits within 0.5pp of its ETF — the rotation is broad, not a story about one name.** Information Technology's median name was +2.89%, above its cap-weighted return, so the sector's strength is genuinely distributed (Cerebras, Dell, Arista, Micron, Intel, Broadcom, Corning, storage names all up 5-18%). Two observations are worth publishing anyway, because they explain where the cap-weighted return came from inside the sector:

- **Information Technology: Microsoft was the drag, not the leader.** MSFT -2.40% at 3.53T of market cap subtracted 0.33pp from the sector's cap-weighted return, and Apple -0.79% at 5.13T subtracted a further 0.16pp. Excluding Microsoft the sector's cap-weighted return is +2.33%, above the +2.28% ETF print. The sector was led by the semiconductor complex, not by software.
- **Communication Services: Alphabet contributed 0.84pp of the +1.50%.** The sector ex-Alphabet is +1.36%, still short of the +1.49% ETF print — Meta (+2.29%) did the rest of the work. This is the only sector where one name carries more than half a point, and it still reconciles with its ETF.
- **Consumer Staples is the day's cleanest drag: Walmart -2.00% alone cost 0.56pp** of a -0.96% sector return, so the sector is one name rather than a consumer-defensive unwind. Health Care is broad-based weakness (median -0.17% but the cap-weighted -1.18%, dragged by Eli Lilly -1.15% at 1.30T, Johnson & Johnson -1.77% and AbbVie -2.13%), and it is the worst sector of the day while the equal-weight index still rose.

**Coverage note.** The cap-weighted columns cover 4,316 of the 4,850 priced names (89.0%). Excluded: symbols with no market cap, symbols with no sector label (21 priced names), rows flagged `EX_DISTRIBUTION` (98 rows), and the share-class carriers dropped by the de-duplication rule. The excluded sectorless bucket is not ranked. Every published cap-weighted sector return was asserted inside ±20% before it was written — a doubled parent cap (Alphabet, Microsoft) would blow straight through that bound.

## After-hours movers

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| GTLB | 47.57 | 61.08 | 62.20 | 46.85 | 2,626,034 | +28.39% | 32.27% | 47.57 |
| RKT | 15.07 | 16.01 | 16.36 | 15.03 | 7,029,530 | +6.24% | 8.83% | 15.07 |
| TEAM | 146.13 | 152.95 | 153.00 | 146.13 | 592,454 | +4.67% | 4.70% | 146.13 |
| CLVT | 2.00 | 2.09 | 2.09 | 2.00 | 741,521 | +4.50% | 4.50% | 2.00 |
| VYX | 10.34 | 10.77 | 10.77 | 10.24 | 559,154 | +4.16% | 5.13% | 10.34 |
| CRDO | 117.02 | 105.62 | 120.50 | 101.75 | 4,264,615 | -9.74% | 16.02% | 117.02 |
| MDB | 336.00 | 303.92 | 342.00 | 281.08 | 720,662 | -9.55% | 18.13% | 336.00 |
| OKTA | 206.28 | 189.04 | 207.80 | 184.30 | 1,348,232 | -8.36% | 11.39% | 206.28 |
| ALAB | 226.33 | 209.53 | 227.77 | 198.00 | 1,132,575 | -7.42% | 13.15% | 226.33 |
| MRVL | 153.67 | 145.79 | 157.50 | 143.17 | 10,642,141 | -5.13% | 9.33% | 153.67 |

Every one of the ten rows traded **back through** its 16:00 ET close during the extended session, so the gap-fill level is the prior close in all ten cases — no row is a gap that has not been filled. The two widest ranges are MongoDB (18.13%) and Credo (16.02%), i.e. both traded violently in both directions before settling lower.

The screen is the contract's screen: US stocks and depositary receipts, market cap above $1B, more than 50,000 after-hours shares. It is not the whole after-hours tape — see the leaderboard in `## Source health`. The scanner's print is the source of record and is a snapshot as of the fire.

## After-hours earnings reactions

- **GTLB +28.39% to 61.08 — the night's clear winner.** Fiscal Q3 adjusted EPS of 0.24 against 0.20 expected, revenue 293.6M (+20% y/y) against 282.25M expected, and the full-year outlook raised. A beat on both lines and a raise; the +28% is the market repricing the guide, and the 32.27% high-low range says the after-hours book itself could not agree on the price.
- **CRDO -9.74% to 105.62 — guidance, not the quarter.** Fiscal Q2 beat on profit and revenue, but fiscal Q3 revenue is guided to 645-655M with a midpoint slightly below consensus, and adjusted gross margin to 65-67% against 67.5% modelled.
- **MDB -9.55% to 303.92 — a beat-and-raise sold on margin.** Third-quarter results beat and raise across all major metrics, but the non-GAAP gross margin came in slightly below estimates.
- **OKTA -8.36% to 189.04 — the guide overrode the beat.** An earnings and revenue beat plus a raised full-year guide, and a weak fourth-quarter forecast that disappointed the Street.
- **MRVL -5.13% to 145.79 — sold a guide above consensus.** Fiscal Q3 revenue 3.155B and non-GAAP diluted EPS 1.11 (street ~3.15-3.16B and ~1.10), next quarter guided to 3.9B with a 2031 adjusted EPS target above 35 on the pending Lumentum acquisition — and the stock closed +6.03% and then gave it all back.
- **ALAB -7.42% to 209.53** — the connectivity complex sold with Credo; no company-specific catalyst was sourced for this name's print.
- **NTAP -2.75% to 174.80** — fiscal Q2 results; the stock fell in the first ten minutes after the release (MoveSurge, 16:01 ET stamp).
- **BOX +4.12% to 47.55** — fiscal Q3 results; the stock rose 2.74% in the first ten minutes after the release (MoveSurge, 16:05 ET stamp).
- **RKT +6.24% to 16.01** — Rocket Companies joins the S&P 500 prior to the start of trading on Friday, 4 December (CNBC). This is an index-inclusion flow, not an earnings reaction.
- **No sourced catalyst** was found for TEAM (+4.67%), CLVT (+4.50%), VYX (+4.16%), LGN (-4.61%), LITE (-4.54%) or DFTX (-4.13%) in the wire sweep. Their prints are real and internally consistent, but the reason is not established here. TEAM is the one worth watching: MarketWatch carried 151.84 (+3.91%) at 18:24 ET and Public carried 152.95 (+4.67%) at 20:00 ET, and no company release explains it.

## Open research queue

1. **Can the semiconductor complex keep its bid when the after-hours guide was above consensus?** Why it matters: SOX closed +4.71% and the ES/NQ futures are -0.20%/-0.77% against the cash close at 22:20 ET, with Credo -9.74% and Marvell -5.13% after hours — a market that sold an above-consensus guide is pricing perfection in AI infrastructure, and the AI complex is now a third of the S&P's sector weight. What would resolve it: whether the chip complex holds the session's gain into Wednesday's open, and whether Marvell's 3.9B guide and the Lumentum close are treated as a beat or as the new normal.
2. **Is the 5% risk-free rate compatible with a +1.38% liquid adv-dec ratio?** Why it matters: the 10-year closed around 5.056% (+13bp) and a 25bp December hike is widely expected, yet breadth underneath the index was positive for the first time since 25 November. Long-duration AI multiples and a hawkish Fed meet in the same tape, and one of them has to give. What would resolve it: tomorrow's 08:15 ET ADP print (+80K expected) against Friday's jobs report, and whether the equal-weight side keeps up with the cap-weighted side at a 5% yield.
3. **Is the Asia rebound a fresh cycle or a short-covering echo?** Why it matters: the Nikkei rose 1.66% and the Kospi 1.02% on 2 December stamps after four straight gains, but both gave most of an early 3% move back, and the Hang Seng fell 1.21% while Shanghai was flat. A uniform Asian rally and a fading one price the US open differently. What would resolve it: whether the Kospi's semiconductor names hold Wednesday's session, and whether the US export-control headlines that dominate the NVDA calendar on 2-3 December land before or after Asia's cash leg.

## Source health

| source | request | status | note |
|---|---|---|---|
| MCP bridge `market-recap` `get_quotes` | 7 batches, 190+ symbol-rows | ok | quote source of record; Yahoo-sourced, not rate-limited |
| MCP bridge `market-recap` `price_history` | SPY, RSP, ^VIX, ^VXN and 7 futures, 2026-11-18 to 2026-12-01 | ok | dated closes for the cap-weight history, the volatility indices and the futures settlements |
| TradingView scanner (`america/scan`) | 4 pulls via the validated client `tv_scan.py` | ok | HTTP 200 each; gainers, losers, a no-market-cap-floor leaderboard on both sides, and a 16-name targeted pull |
| cron #20 `us-eod/2026-12-01.csv` | `karizaco/minimax-cloud-outputs` @ `main` | ok | 4,898 rows, 4,850 priced — the participation and sector population |
| CBOE daily statistics page | `https://www.cboe.com/us/options/market_statistics/daily/` | ok | payload carries `selectedDate: 2026-12-01`, `prevTradingDay: 2026-12-01` |
| CBOE dated volatility files | `VXN_History.csv`, `VIX_History.csv` | ok | 12/01/2026 closes 27.260 and 19.260 — both agree with `price_history` |
| `refs/watchlist.yaml` | contents API (raw) | ok | 8 names |
| Treasury tentative auction schedule | `home.treasury.gov` PDF | ok | confirms no coupon auction on 2 December |
| MCP catalog probe | `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` — no finance MCP registered; the bridge is the data path |
| web_search / web_fetch | catalyst, calendar, Asia and cross-asset checks | ok | see the per-claim sources above |

**Degraded (1):** the bridge's `get_quotes` row for **^VXN carried `as_of` 2026-11-27T21:00Z** (33.34, -13.47%) — the prior session — while every other symbol in the same call carried 2026-12-01. The published VXN is the dated close from `price_history`, cross-checked to CBOE's own file, and the stale row is disclosed in the levels table. `degraded_sources: 1` and the reply's `errors: 1` are this one item.

**Not degraded, but disclosed:**

- **After-hours vendor spread.** Credo and Marvell printed on several vendors; the scanner is the source of record. TEAM carried 151.84 (+3.91%) on MarketWatch at 18:24 ET and 152.95 (+4.67%) on Public at 20:00 ET. Bloom Energy's close printed 227.22 on the bridge and 227.20 in cron #20's CSV.
- **Asia live-print spread.** Reuters read the Kospi more than 3% higher in early trade on 2 December and another live read put the Nikkei +2.85%; the bridge's stamped prints at 21:35 and 22:24 ET show +1.66% and +1.02%. The stamped numbers are published; the earlier highs are named, not blended.
- **The screen has a floor and it hides the session.** Without the $1B market-cap floor, the after-hours leaders were VGAS +174.40% (0.9988 → 2.7407), BYAH +46.67% (1.20 → 1.76) and TDIC +37.78% (1.80 → 2.48); on the downside CCHH -24.90% (0.719 → 0.54), ELPW -22.76% (0.9951 → 0.7686), LGCL -19.23% (1.82 → 1.47), AMBR -18.88% and CRMT -18.02%. The published table's leader is +28.39%; the session's real leader is +174.40%. One over-the-counter row (a 99% collapse on a penny print) was dropped by the venue filter.
- **Earnings-calendar vendors disagree on the count**: 34 / 45 / 44 / 32 / 31 / 26 across EarningsWhispers, EarningsToday, EarningShark, Seeking Alpha, ATLAS and Hyperstocks. The roster published above is the intersection of at least three of four vendors, and two vendor date errors (Credo, NetApp) are excluded and named.
- **A vendor auction entry conflicts with the Treasury's own schedule.** One economic-calendar site lists a "$44B 7-year Treasury note auction" and a "$69B 2-year note auction" on 2 December; the Treasury's tentative schedule puts the 2-year on 23 November, the 7-year on 25 November, and the next coupon auctions on 7, 8 and 10 December. The Treasury schedule wins; a separately published report of a $44B 7-year at a 4.708% high yield with a C+ grade is therefore not treated as a tomorrow event, and the discrepancy is left visible rather than resolved by assertion.
- **The after-hours tape keeps moving after the fire.** Every after-hours number here is a snapshot as of 22:20-22:35 ET on 1 December.
- **Cron #20's CSV quality flags.** Of the 4,850 priced names, 3,537 carry `settle_status=CONFIRMED` and 1,313 carry `UNCONFIRMED`; the participation counts above are computed over the whole priced universe as published, and the confirmed subset alone would print a median of +0.17% rather than +0.11%.

## Method notes

- **Participation population:** cron #20's `us-eod/2026-12-01.csv` — 4,898 rows, 4,850 priced. `advancers`, `decliners`, `unchanged` and `median_name_move_pct` are computed over that whole priced universe. The liquid set is the 1,794 names with market cap above $2B, and `liquid_adv_dec_ratio` is computed inside it.
- **`cap_weight_penalty_bp` = (SPY `daily_return_pct` − RSP `daily_return_pct`) × 100**, from the bridge's `price_history`, rounded to the nearest basis point. Positive = the cap-weighted index outperformed the equal-weight index.
- **Sector rotation:** one row per `cap_source_symbol`; within each group the row whose `data_quality` does not contain `CAP_CARRIED` is kept; `EX_DISTRIBUTION` rows are dropped; rows with no market cap are excluded from the cap-weighted columns and from the denominator; rows with no sector label are excluded from the ranking. Every published cap-weighted sector return was asserted inside ±20% before it was written — a doubled parent cap (Alphabet, Microsoft) would blow straight through that bound.
- **Gap-fill rule:** if `ah_low ≤ prior_close ≤ ah_high`, the gap fills at the prior close; otherwise the reference is the after-hours midpoint. All ten published rows filled at the prior close.
- **After-hours row verification:** every published row was checked against `postmarket_change == (postmarket_close − close) / close × 100` — zero failures. Venue filter: NASDAQ, NYSE and AMEX only.
- **Volatility indices** were read from `price_history`, not from the quote row, and cross-checked against CBOE's dated files.
- **Futures freshness:** each futures row's `as_of` was read; the freshest was 22:20:51 ET against a 22:30 fire, so the Globex overnight is in the data. Each future is published against both its prior settlement (from `price_history`) and the cash index close. The 10-year future's settle is taken from `price_history` (105.8281); the bridge's quote row carries 105.6875 for the same contract, and the dated history is the one published.
- **No trades, no positions, no sizing.** This brief is read-only. Every factual claim carries a source; where no catalyst could be sourced, that is stated rather than filled in.
