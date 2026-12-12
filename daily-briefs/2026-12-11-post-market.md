---
date: 2026-12-11
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-23:10
session: 473051096277114
scheduled_at_ms: 1797046200412
status: degraded
source: bridge market-recap (get_quotes, price_history, top_movers); TradingView scanner (america after-hours screen, america universe pull, futures scanner); CBOE daily statistics payload + VIX/VXN dated history files; cron #20 us-eod/2026-12-10.csv (taxonomy, de-dup keys, quality flags); web_search (oil, semis, earnings and economic calendars, mover news)
primary_source: bridge market-recap (Yahoo-sourced, not rate-limited)
universe: TradingView US scanner (NYSE/NASDAQ/AMEX, type stock+dr) - 6,058 names, 6,058 priced; cron #20 us-eod/2026-12-11.csv was NOT published (HTTP 404), so the GICS taxonomy, cap_source_symbol keys and data_quality flags are carried from us-eod/2026-12-10.csv (4,162 of 6,058 scanner names mapped, 4,107 kept after flag exclusions)
degraded_sources: 3
---

# Post-market brief — Friday, 11 December 2026

**DEGRADED 3 · US post-market tape · no overnight print, substituted universe**

## TL;DR

Friday's bounce was narrow, and the participation read says so. The S&P 500 closed 7,066.17, **+0.28%**, the Nasdaq Composite 23,587.96, **+1.09%**, and the Philadelphia Semiconductor Index 9,167.84, **+4.24%** — but across the 6,058 priced names of the substitute universe the median_name_move_pct was **0.00%**, with **2,854 advancers** against **2,990 decliners** and 214 unchanged, and the mean name was down 0.25%. The cap_weight_penalty_bp was **+41** (SPY +0.254% vs RSP -0.160%), so the cap-weighted index outperformed the equal-weight one: the green came from a handful of mega-caps and chips, not from the tape. The liquid_adv_dec_ratio of **1.08** (1,137 advancers against 1,057 decliners above a $2B market-cap floor) shows the same split one tier up — the average liquid name was flat-to-down while the index rose. The catalyst was oil: WTI fell **6.06%** to 76.95 as the Iran war-risk premium unwound, which crushed Energy (cap-weighted **-4.71%**, worst sector) and lit up the airlines (ULCC +13.91%, ALK +11.49%, UAL +10.81%) and the chip complex (AVGO +8.72% on AI semiconductor revenue +245% y/y, MU +6.62%). VIX closed **23.25, -11.36%** and VXN **31.02, -9.14%**, both dated from the 11 December session and agreeing to the cent with CBOE's own files. The caveat that changes how this should be read: this is a Friday fire, so the CME equity-index week is closed, Globex does not reopen until Sunday 18:00 ET, and there is no overnight print to find — the futures numbers below are Friday settlements, not a setup. A second caveat: cron #20 did not publish its 11 December universe file, so breadth comes from a TradingView universe and is **not comparable day-over-day** with the last several briefs.

## Tomorrow's setup — Monday, 14 December 2026

Weekend gap risk, not an overnight setup. The CME equity-index week closed Friday 17:00 ET and reopens Sunday 18:00 ET, so nothing below is an overnight move.

### Futures and the overnight setup

The bridge's futures rows carry as_of 2026-12-11 16:59:59 ET — the settlement, five and a half hours old at the fire, and on a Friday there is no post-18:00 ET Globex session to read. The TradingView futures scanner adds a post-close indicative print stamped 19:24 ET. Both are published below against **two** denominators: the prior settlement (what the futures quote is measured against) and the cash index close (what answers "did the futures extend the session?").

| instrument | prior settle | latest print | vs prior settle | vs cash close | stamp |
|---|---|---|---|---|---|
| ES=F (S&P 500) | 7,053.00 | 7,082.75 | +0.42% | +0.235% | 16:59:59 ET settlement |
| NQ=F (Nasdaq-100) | 26,015.00 | 26,348.50 | +1.28% | +0.135% | 16:59:59 ET settlement |
| YM=F (Dow) | 49,184.00 | 49,102.00 | -0.17% | +0.220% | 16:59:58 ET settlement |
| RTY=F (Russell 2000) | 2,655.10 | 2,650.20 | -0.18% | +0.153% | 16:59:58 ET settlement |
| ZN=F (10-year note) | 106.453 | 106.656 | +0.19% | n/a | 16:59:58 ET settlement |

Cash closes used for the comparison column: S&P 500 7,066.17, Nasdaq-100 26,312.85, Dow 48,993.88, Russell 2000 2,646.16.

The TradingView futures scanner's post-close indicative print was ES 7,068.75 (+0.22% against the same 7,053.00 prior settle), NQ 26,322.50 (+1.18%) and RTY 2,646.40 (-0.33%), stamped 19:24 ET. **Treat these as an observation, not a setup**: the equity-index week is closed, Globex reopens Sunday 18:00 ET, and a feed stamp is not a trade. Note also that the two vendor prints of the same ES contract disagree by 14 points — the bridge's 7,082.75 settlement versus the scanner's 7,068.75 indicative — so neither is a clean read on where the week ended.

**Asia cash leg: n/a.** At a Friday 22:30 ET fire there is no Monday Asia session to read — Asian cash markets are closed for the weekend and reopen Sunday evening ET for Monday's trading. No Asian index level is published here rather than a stale one.

Two overnight-adjacent legs that did trade continuously are worth naming separately, and each is published with its own instrument, source and timestamp. **Gold**: the December future settled 3,743.70, **-0.06%**, while the GLD ETF closed **+0.78%** at 340.79 and its extended-hours print was only **+0.24%** at 341.62 — the ETF and the future disagree, and the future is the continuous instrument. **Rates**: the 10-year note future settled 106.656, **+0.19%**, the 10-year yield closed 4.883 (**-4.6bp** from 4.929) and TLT closed **+0.28%** at 81.78 — the oil collapse pulling inflation expectations down with it.

### Economic calendar

| time (ET) | release | source | note |
|---|---|---|---|
| 8:30 | CPI, Canada | WSJ central-banking calendar | outside the US session |
| 11:30 | 13-week and 26-week Treasury bill auctions | Treasury tentative schedule | settlement Thursday 17 December |
| all day | G20 Summit | WSJ central-banking calendar | — |
| 18:00 | White House Committee of Inquiry into Fed Governor Lisa Cook meets | WSJ central-banking calendar | — |

**No major US economic data is scheduled for Monday**, and two independent calendars agree: First Feed (Nasdaq/Schwab calendars) says no major U.S. reports, Investrade says no major U.S. economic data, and Economy Facts lists no headline or major event for 14 December. The week is heavier than Monday: on Tuesday 15 December, PPI and retail sales at 8:30 ET with the Empire State manufacturing survey, industrial production at 9:15 ET, and Fed Vice Chair for Supervision Michelle Bowman testifying before the Senate Banking Committee at 10:00 ET; Micron, Accenture and Nike report Thursday 17 December.

### Earnings calendar

The vendors disagree on the count, so the roster is the intersection of two or more calendars rather than one vendor's list. StockTitan's above-$2bn week-ahead roster puts **two** names on Monday, both after the close: **ORCL** (Oracle, fiscal Q2, confirmed) and **ABVX** (Abivax, date expected). Investing.com's Monday list carries those two plus eight smaller names, and Investrade independently flags **ZDGE** before the open. The published intersection is therefore:

| ticker | when | detail |
|---|---|---|
| ORCL | after the close | fiscal Q2 2027; StockTitan carries EPS consensus $1.56 against $1.95 a year ago, Investing.com carries $1.89 — the vendors disagree on the consensus, so the number is not asserted here |
| ABVX | after the close (date expected) | drug developer; no consensus carried by the intersecting sources |
| ZDGE | before the open | only Investrade and Investing.com place it on Monday, so it is the third name but the least confirmed |

The week's other anchor is **Micron on Thursday** — the largest AI test of the week after Oracle, and the name that decides whether Friday's chip bid holds.

### News to watch for the top movers

- **ULCC** +13.91% — no company-specific news; the airline group rallied on the crude collapse, with ALK +11.49%, UAL +10.81%, ALGT +10.58% and LTM +9.80% alongside. Jet fuel is the entire story, and it reverses the moment crude reverses.
- **GME** -17.56% — filed to sell up to 600 million new shares; the offering, not the quarter (EPS $0.30, in line), is the cause. **IREN** -12.23% on a $652M share offering that dragged the rest of the bitcoin miners with it.
- **AVGO** +8.72% — projected growth in AI semiconductor revenue; Q4 revenue $35.4bn, +97% y/y, AI semiconductor revenue $22.3bn, +245% y/y, and a fiscal Q1 revenue guide of about $38.7bn with AI semiconductor revenue expected at $26.0bn. **MU** +6.62% and **AMD** +3.15% moved with it.
- **SHOP** +10.31% — named one of JPMorgan's top internet picks for 2027, with the note that 2027 is expected to be the trough for hyperscaler free cash flow.

### Tomorrow's three things to watch

- **ORCL** — 97.18 gap-fill, 98.35 after-hours last — reports after the close Monday; the fiscal Q2 guide on cloud and AI infrastructure is the tell, and the vendor consensus EPS figures disagree ($1.56 against $1.89).
- **PFG** — 89.64 gap-fill, 94.21 after-hours last — said the retirement-plan cyber incident is contained and systems are being restored; Monday's open above 89.64 confirms the relief, below it says the market does not believe the containment.
- **AVGO** — 350.80 gap-fill, 352.00 after-hours last — guided AI semiconductor revenue to $26.0bn for the coming quarter after a 245% y/y year; it is the anchor the whole chip bid hangs on into Oracle on Monday and Micron on Thursday.

## Day's tape

### Market read

| metric | value | note |
|---|---|---|
| advancers | 2,854 | names closing higher in the substitute universe |
| decliners | 2,990 | names closing lower |
| unchanged | 214 | names closing flat |
| median_name_move_pct | 0.00% | the median name was flat; the mean name was **-0.25%** |
| cap_weight_penalty_bp | +41 | SPY +0.254% minus RSP -0.160%; positive = cap-weighted outperformed equal-weight |
| liquid_adv_dec_ratio | 1.08 | 1,137 advancers against 1,057 decliners above a $2B market-cap floor (2,218 names) |

One population for all six rows: the TradingView US scanner universe (NYSE/NASDAQ/AMEX, type stock+dr) pulled in one page — 6,058 names, all 6,058 priced, 6,058 unique, totalCount matched. The liquid set is the 2,218 names with a market cap above $2B. Share-class de-duplication is applied only to the cap-weighted sector columns below, never to the participation read, so the two are never mixed.

**The median needs its caveat.** The 50th percentile sits inside a flat cluster: 214 names printed exactly unchanged, so the median lands on zero while advancers (2,854) trail decliners (2,990). The mean name was down 0.25%. Together with the +41bp cap-weight penalty, the read is a green index on a flat-to-red average stock — the S&P's gain came from a handful of mega-caps, not from the crowd.

**This is not comparable day-over-day.** Cron #20's us-eod/2026-12-11.csv is not on the outputs repo (HTTP 404); the newest file is 2026-12-10.csv. The counts above come from a different population with a different composition than the breadth lines published in the 2026-12-10 brief, so they should not be read as a day-over-day change.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-07 | -0.953 | -0.910 | -4 |
| 2026-12-08 | +0.447 | +0.000 | +45 |
| 2026-12-09 | +0.054 | +0.220 | -17 |
| 2026-12-10 | -2.932 | -2.754 | -18 |
| 2026-12-11 | +0.254 | -0.160 | +41 |

Both ETFs' daily returns come from one bridge price_history call over 2026-11-30 to 2026-12-11. The penalty has flipped sign twice in five sessions, which is the point: the equal-weight and cap-weighted indices have been trading each other, and Friday's +41bp says the crowd was left behind.

### Index, ETF and volatility levels

| instrument | close | change | session range |
|---|---|---|---|
| S&P 500 | 7,066.17 | +0.28% | 7,029.13 – 7,124.74 |
| Nasdaq Composite | 23,587.96 | +1.09% | 23,278.07 – 23,717.39 |
| Nasdaq-100 | 26,312.85 | +1.28% | — |
| Dow Jones | 48,993.88 | -0.31% | 48,968.95 – 49,501.76 |
| Russell 2000 | 2,646.16 | -0.26% | 2,636.40 – 2,673.53 |
| Philadelphia Semiconductor | 9,167.84 | +4.24% | — |
| SPY | 705.29 | +0.25% | — |
| QQQ | 640.57 | +1.26% | — |
| IWM | 263.25 | -0.33% | — |
| DIA | 490.21 | -0.28% | — |
| RSP | 211.91 | -0.16% | — |
| SMH | 427.03 | +3.27% | — |
| VIX | 23.25 | -11.36% | 22.68 – 27.95 |
| VXN | 31.02 | -9.14% | 30.52 – 33.65 |

Both volatility indices are read from the bridge's dated price_history and cross-checked against CBOE's own dated close files: VIX 23.25 (CBOE file 23.25) and VXN 31.02 (CBOE file 31.02). The bridge's get_quotes call carried both rows stamped 2026-12-11, so the prior-session trap did not fire today.

CBOE's total put/call ratio for the 11 December session was **0.91** (index 1.11, exchange-traded products 1.02, equity 0.58) — the components come from the same payload as the total and reconcile with it: total volume 8,119,249 calls against 7,387,233 puts is 0.910, index 4,049,454 against 3,663,393 is 1.106, equity 1,616,890 against 2,767,123 is 0.584. A 0.91 total with VIX down 11% says the options market read Friday as relief, not as fear.

### Cross-asset

| instrument | level | change | note |
|---|---|---|---|
| WTI (CL=F) | 76.95 | -6.06% | prior settle 81.91; session range 75.68 – 81.39; the day's driver |
| Gold (GC=F) | 3,743.70 | -0.06% | prior settle 3,745.80; session range 3,662.30 – 3,763.10 |
| Silver (SI=F) | 43.682 | -1.45% | — |
| 10-year Treasury yield | 4.883% | -4.6bp | from 4.929% |
| 30-year Treasury yield | 5.267% | -3.6bp | from 5.303% |
| 10-year note (ZN=F) | 106.656 | +0.19% | settlement |
| TLT | 81.78 | +0.28% | — |
| HYG | 76.12 | +0.22% | credit did not panic with oil |
| LQD | 103.79 | +0.04% | — |
| Dollar index | 105.493 | -0.01% | flat despite the oil move |
| EUR/USD | 1.0791 | +0.20% | — |

The oil story has three layers and the middle one matters: crude fell more than 6% on Middle East de-risking (a 213-208 House vote backing a war-powers resolution, and a change of Israeli prime minister), the IEA's December report projected a 2.7 million bpd fall in 2026 global demand and 2027 production outrunning consumption by 2.5 million bpd, and the dollar barely moved — so this was a risk-premium unwind, not a demand-shock repricing. That is why the 10-year yield fell only 4.6bp and gold was flat: the market took the geopolitical premium out, not the inflation path.

**The vendor prints disagree and the number is not asserted.** Two bridge calls in this run returned two different legs for the same futures symbols at the same timestamp: WTI 76.95 (-6.06%) and 77.20 (-5.75%), gold 3,743.70 (-0.06%) and 3,753.40 (+0.20%). The later, dedicated call is published above; press corroborates the range (WTI down about 5.7% to $77.30 mid-morning per DTN, roughly 7% to around $76 by the close per Axios). Both legs sit inside that range, so the direction and magnitude are safe and the single-digit-tenth difference is not.

### Day's movers

| gainer | close | change | volume |
|---|---|---|---|
| TRLN | 31.01 | +16.93% | 231,214 |
| AGLT | 10.41 | +14.07% | 4,982,441 |
| ULCC | 9.17 | +13.91% | 8,139,432 |
| MMYT | 60.20 | +13.18% | 1,798,600 |
| ALK | 39.09 | +11.49% | 4,759,704 |
| UAL | 113.19 | +10.81% | 8,924,772 |
| ALGT | 95.34 | +10.58% | 663,279 |
| SHOP | 161.28 | +10.31% | 87,476,610 |
| SEZL | 151.50 | +9.90% | 747,963 |
| LTM | 53.57 | +9.80% | 1,890,257 |

| loser | close | change | volume |
|---|---|---|---|
| GME | 20.80 | -17.56% | 35,725,901 |
| IREN | 12.06 | -12.23% | 86,371,851 |
| FIZZ | 35.19 | -11.16% | 910,210 |
| CIFR | 6.62 | -10.30% | 58,652,186 |
| SSL | 10.59 | -10.18% | 1,623,528 |
| PTEN | 9.29 | -9.98% | 10,876,318 |
| MTDR | 42.61 | -9.69% | 2,416,714 |
| MUR | 27.44 | -9.53% | 2,173,254 |
| CRGY | 9.34 | -9.50% | 13,099,834 |
| HP | 31.61 | -9.38% | 2,414,961 |

Two structural notes on this table. First, the energy complex is the loser list's spine — MTDR, MUR, CRGY and HP are all drilling and E&P names, and they fell with crude, so this was a sector event, not a set of company stories. Second, **the bridge's top-movers screen does not rank the mega-caps**: Broadcom's +8.72% ($1.67tn cap), Micron's +6.62% and AMD's +3.15% are absent from a screen that includes a $0.35bn newcomer, and they are confirmed separately from the bridge's own quotes. The chip move was the second-largest driver of the index after the oil move and it does not appear in the gainers table.

### Watchlist EOD review

| ticker | close | change | day range | volume | vs 10-session avg | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 338.65 | -0.81% | 338.17 – 342.35 | 41.30M | 1.14x | 339.46 (+0.24%) |
| MSFT | 439.91 | -0.38% | 435.70 – 443.25 | 26.92M | 1.03x | 441.49 (+0.36%) |
| NVDA | 127.53 | +1.56% | 123.88 – 128.92 | 272.61M | 1.04x | 128.29 (+0.59%) |
| GOOGL | 268.85 | -1.15% | 262.07 – 269.72 | 44.79M | 1.27x | 270.20 (+0.50%) |
| AMZN | 252.39 | +1.00% | 250.60 – 255.90 | 36.19M | 0.94x | 253.20 (+0.32%) |
| IWM | 263.25 | -0.33% | 262.33 – 266.40 | 29.20M | 1.36x | 264.09 (+0.32%) |
| GLD | 340.79 | +0.78% | 337.31 – 341.62 | 7.27M | 0.72x | 341.62 (+0.24%) |
| TLT | 81.78 | +0.28% | 81.72 – 82.13 | 42.18M | 1.20x | 81.84 (+0.07%) |

Volumes and the 10-session average come from the same bridge price_history series, so the ratio is internally consistent. Two names stand out on relative volume: **GOOGL** at 1.27x on a -1.15% day (Alphabet was the single largest drag inside Communication Services) and **IWM** at 1.36x on a -0.33% day — small caps were sold into the oil rally, which is the opposite of the usual pattern. **GLD** traded at just 0.72x its average, so the gold ETF's +0.78% was thin.

## Sector rotation

Cap-weighted returns on the de-duplicated universe — one row per share class, carrier-only groups excluded — with the sector label carried from cron #20's prior-day file and today's move and cap taken from the scanner.

| Sector | Cap-weighted % | Median % | n | Sector ETF | Cap-w vs ETF |
|---|---|---|---|---|---|
| Industrials | +1.53 | +0.66 | 556 | XLI +0.66 | +0.87pp |
| Information Technology | +1.37 | -0.18 | 504 | XLK +1.21 | +0.16pp |
| Communication Services | +1.12 | -0.05 | 157 | XLC +1.32 | -0.20pp |
| Consumer Discretionary | +0.87 | +0.47 | 389 | XLY +0.80 | +0.07pp |
| Real Estate | +0.41 | +0.31 | 182 | XLRE +0.46 | -0.05pp |
| Materials | +0.33 | +0.58 | 155 | XLB +0.22 | +0.11pp |
| Health Care | -0.02 | +0.00 | 833 | XLV -0.10 | +0.08pp |
| Consumer Staples | -0.67 | -0.19 | 148 | XLP -0.70 | +0.03pp |
| Financials | -0.69 | -0.20 | 925 | XLF -0.66 | -0.03pp |
| Utilities | -2.37 | -1.88 | 76 | XLU -2.50 | +0.13pp |
| Energy | -4.71 | -4.12 | 182 | XLE -4.81 | +0.10pp |

Best three: Industrials, Information Technology, Communication Services. Worst three: Financials, Utilities, Energy. Every cap-weighted sector return sits inside the ±20% band, as it must.

**Industrials is a constituent effect, not rotation.** The gap to XLI is +0.87pp, over the half-point threshold, and the constituent is **SPCX** (Space Exploration Technologies): $1.97tn of cap, 22.4% of the sector, +3.98% on the day, contributing **+0.892pp** of Industrials' +1.53% on its own. Strip it and Industrials is **+0.83%**, a 0.17pp gap to XLI's +0.66% — i.e. the sector's real move was roughly one-tenth of a point, and SpaceX is the story. The airline names inside the sector did the visible work (UAL +10.81%, ALK +11.49%), but at $37bn and $38bn of cap they are noise against a $1.97tn neighbour.

**Information Technology's +1.37% is four names.** The gap to XLK is inside the threshold at +0.16pp, but the concentration is the same story in a different sector: AVGO contributes **+0.589pp** (6.8% of sector cap, +8.72%), ANT +0.307pp (6.6%, +4.68%), MU +0.259pp (3.9%, +6.62%) and NVDA +0.193pp (12.3%, +1.56%). Strip AVGO alone and Information Technology is **+0.84%**. The sector's own **median was -0.18%** — the median technology stock fell on a day the sector was up 1.37% cap-weighted, which is the cleanest single statement of how narrow Friday was.

**Communication Services has the mirror problem.** GOOGL is 48.3% of the sector's cap and fell 1.15%, contributing -0.556pp; without it the sector would be +3.24% rather than +1.12%, because META alone added +1.521pp (+5.85%). So Communication Services was, on the day, one stock's rebound against another's decline — and the sector's median was -0.05%.

Two smaller concentrations are worth one line each: **Utilities** -2.37% against XLU -2.50% is a genuine sector move led by NEE -2.90% and CEG -3.10% (a rate-sensitive group rallying as yields fell is odd, and the sector's -1.88% median says it was broad, not a few names); **Energy** -4.71% against XLE -4.81% is XOM -5.26% (-1.196pp) and CVX -5.53% (-0.788pp) doing the work on a crude tape down 6.06%.

**Coverage note.** The sector columns cover 4,107 of the 6,058 scanner names (67.8%): 1,896 scanner names are not in cron #20's prior-day file (mostly newer listings, non-US lines and share classes renamed between dashes and dots), and 55 mapped names were dropped for their flags — 35 carrier-only share-class rows, 13 distribution-flagged rows and 5 rows carrying no sector. The prior-day taxonomy carries GICS labels and de-duplication keys, not prices: every move and cap in this table is Friday's.

## After-hours movers

The screen keeps names above $1bn of market cap with more than 50,000 after-hours shares, so the session's real extremes sit below the line: without the cap floor, **KAPA** printed **+142.99%** (AMEX, prior close 0.32), **TWG** +45.52%, **GMHS** +37.45%, **UK** +35.81%, **GNLN** +28.35% and **NXL** +24.18% on the way up, and **RZAI** -23.42%, **FISN** -19.61% and **DRMA** -19.18% on the way down. Deep Fission (FISN) gave back about a quarter of a 52% session rally in the after-hours tape. Every row below passed the identity check postmarket_change = (postmarket_close - close) / close x 100, sits on a major US exchange, and has its regular-session close confirmed against the bridge's own quote for the same symbol.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| PSQL | 4.81 | 5.16 | 5.37 | 4.35 | 92,482 | +7.28 | 21.21 | 4.81 |
| AVTR | 13.41 | 14.22 | 14.22 | 13.41 | 2,743,064 | +6.07 | 6.07 | 13.41 |
| IQMX | 9.36 | 9.89 | 10.00 | 9.02 | 91,365 | +5.66 | 10.47 | 9.36 |
| RDNT | 69.91 | 66.00 | 69.97 | 64.38 | 322,624 | -5.59 | 8.00 | 69.91 |
| RPD | 17.20 | 18.08 | 18.08 | 17.20 | 519,570 | +5.14 | 5.14 | 17.20 |
| PFG | 89.64 | 94.21 | 96.02 | 89.59 | 959,516 | +5.10 | 7.17 | 89.64 |
| BEPC | 33.61 | 32.33 | 33.64 | 32.33 | 453,547 | -3.81 | 3.90 | 33.61 |
| ADRX | 13.81 | 13.33 | 13.81 | 12.85 | 2,709,850 | -3.48 | 6.95 | 13.81 |
| PRAX | 385.18 | 372.00 | 387.00 | 372.00 | 156,800 | -3.42 | 3.89 | 385.18 |
| OBX | 16.54 | 15.98 | 16.54 | 15.42 | 4,688,882 | -3.39 | 6.77 | 16.54 |

The gap-fill levels follow the fixed rule: where the 16:00 close traded through in the after-hours session the gap fills at the close itself, otherwise at the after-hours midpoint. Every row here printed through its prior close, so every gap-fill level is the prior close.

**PFG is the only name here with a sourced catalyst.** Principal Financial fell 8.63% in the regular session, clawing back part of a two-day slide of 16.6%, after a security incident cut workers off from retirement plans; in a regulatory filing the company said it believes the incident is contained and some systems are already being restored, and the stock rebounded about 5% after the bell. It also has the widest range of the ten (7.17%) and the largest gap to fill.

**AVTR's move has no sourced catalyst.** Avantor +6.07% after hours is real and corroborated (MarketWatch and stockanalysis both show $14.22 against the same $13.41 close at 19:30 ET), but its fiscal-year results were published on 8 December and the only 11 December news is a strategy-house commentary note calling Avantor a top third-quarter contributor after a results beat and a raised outlook. Treat it as a thin-book move, not an event.

**A vendor disagreement on Snap-on.** WiseView's 18:32 ET tape shows SNA -5.09% to $327.49 and DVA -2.01% and MTB -2.00%, and AOS +3.30% and FDXF +3.13% on the way up. The scanner returns SNA, DVA and MTB as unchanged — single prints at the close with no movement — and AOS unchanged, so none of those five is published above. A separate print from the same vendor's tape, PFG +4.86% at 18:32 ET against the scanner's +5.10% at the fire, is the usual after-hours drift between two minutes. The scanner is the source of record.

## After-hours earnings reactions

No S&P 500 company reported after Friday's close — the tape was quiet, and the moves that did happen were event-driven rather than earnings-driven.

- **PFG** +5.10% after hours on the containment filing described above, after a -8.63% session.
- **AVTR** +6.07% after hours on no sourced catalyst; the fiscal-year report was published on 8 December.
- **AOS** +3.30% and **FDXF** +3.13% on WiseView's 18:32 ET tape, but the scanner shows both unchanged at the close, so neither is published as a move.
- **Deep Fission (FISN)** gave back roughly a quarter of a 52% session rally after hours (-19.61%, 4.44m shares) — the sub-$1bn leaderboard's loudest name.

For the record on what did report: no S&P 500 name, and the week's earnings slate starts with Oracle after Monday's close and builds to Micron on Thursday.

## Open research queue

1. **Why did the index rise while breadth went the other way?** The S&P was +0.28% with 2,990 decliners against 2,854 advancers and a flat median, and the cap-weight penalty was +41bp. Either the crowd was wrong and the mega-caps are right, or the crowd is right and Friday was a short-covering bounce in three names (AVGO, META, and SpaceX inside Industrials). It matters because the two readings point at opposite Monday setups — chase the chips versus fade the index. What would resolve it: Monday's advancer-decliner count with the cap-weight penalty still positive, and whether AVGO's $350.80 gap-fill and the semis' +4.24% hold without a fresh catalyst.
2. **Does the oil de-risking change the policy path, or just the risk premium?** WTI -6.06% on Middle East de-risking and a 2.7 million bpd 2026 demand cut from the IEA, with the 10-year yield down only 4.6bp and gold flat. That combination reads as risk premium rather than demand. It matters because Tuesday's PPI and retail sales and the Bowman testimony are priced off the same question. What would resolve it: whether the crude break holds through the weekend, and whether the 10-year follows oil down to the lows instead of the 4.6bp it printed.
3. **Can Principal Financial's containment hold?** The nine-day retirement-plan outage cost 16.6% over two sessions, and the after-hours bounce prices containment that has been stated, not proven. It matters because 401(k) and retirement-plan administration is a shared-service stack, and if the fault was shared, other administrators carry the same exposure. What would resolve it: the detail in the regulatory filing, and whether Monday's open holds above 89.64 rather than filling it.

## Source health

| source | query | status | note |
|---|---|---|---|
| bridge market-recap | get_quotes, 16 index/ETF symbols | ok | quote source of record; every index row date-asserted against 2026-12-11 |
| bridge market-recap | get_quotes, ^VXN and ^VIX rows | ok | both rows stamped 2026-12-11; no prior-session row this run |
| bridge market-recap | price_history, ^VIX/^VXN/^GSPC/SPY/RSP | ok | dated rows; cross-checked against CBOE to the cent |
| bridge market-recap | price_history, 8 watchlist names | ok | closes, ranges and the 10-session volume denominator |
| bridge market-recap | get_quotes, futures ES=F/NQ=F/YM=F/RTY=F/ZN=F | degraded | as_of 16:59:59 ET settlement, 5.5h old at the fire; no overnight print exists on a Friday |
| bridge market-recap | get_quotes, commodity legs CL=F/GC=F/SI=F | degraded | two calls in this run returned two legs for the same symbols at the same timestamp (76.95/-6.06% vs 77.20/-5.75% on WTI); the later call is published, press corroborates the range |
| bridge market-recap | top_movers, gainers and losers | ok | the screen does not rank mega-caps; AVGO/MU/AMD confirmed separately from get_quotes |
| bridge market-recap | get_quotes, 16 AH-screen and sector-leader names | ok | regular-session closes used to confirm the after-hours rows' prior closes |
| TradingView scanner | america/scan, after-hours screen with $1bn floor (2,243 names) | ok | identity check passed on every published row; no OTC venue rows published |
| TradingView scanner | america/scan, after-hours screen without the floor | ok | below-floor leaders published in the movers section |
| TradingView scanner | america/scan, US universe (one page) | ok | 6,058 rows, 6,058 unique, totalCount matched |
| TradingView scanner | futures/scan, CME_MINI front month | degraded | post-close indicative print stamped 19:24 ET; the equity-index week is closed |
| cron #20 | us-eod/2026-12-11.csv (contents API) | failed:HTTP 404 | not published; universe substituted from the TradingView scanner, taxonomy carried from the prior day's file — breadth is not comparable day-over-day |
| cron #20 | us-eod/2026-12-10.csv | ok | 4,858 rows of prior-day taxonomy, de-dup keys and quality flags |
| cron #20 | refs/watchlist.yaml (contents API) | ok | 8 names, published file |
| CBOE | daily statistics page (curl) | ok | selectedDate 2026-12-11; total put/call 0.91 with components from the same payload, reconciling with the volume block |
| CBOE | daily statistics page (web_fetch) | failed:file load failed | the curl fetch of the same URL carried the payload; no published figure depends on the failed path |
| CBOE | VIX_History.csv, VXN_History.csv | ok | 2026-12-11 closes agree with the bridge to the cent |
| _shared/rvol_fetch.py | polygon grouped_daily, 10-session denominators | failed:timeout | superseded by the bridge's own price_history volume series for all eight watchlist names; no published figure depends on it |
| web_search | oil, semis, gold, airlines, filings, earnings and economic calendars | ok | DTN, Axios, Reuters, Barron's, GuruFocus, StockTitan, Investing.com, Investrade, Economy Facts, First Feed, WiseView |
| connector catalog | probe_mcp.py | ok | catalog_ok total=138 finance_tools=0 — no financial MCP registered, bridge used as the source ladder requires |

**Vendor disagreements left as disagreements.** Two bridge calls returned two different commodity legs for the same symbols at the same timestamp (published above, press corroborates the range). The two futures prints of the same ES contract differ by 14 points, the bridge settlement at 7,082.75 against the scanner's indicative 7,068.75. Oracle's consensus EPS is $1.56 on StockTitan and $1.89 on Investing.com. The after-hours tape differs between the scanner at the fire and WiseView at 18:32 ET on five S&P names, in both directions, and only the scanner's readings are published. The earnings rosters differ in size: two above-$2bn names on StockTitan, ten on Investing.com, one on Investrade.

## Method notes

- The universe is the TradingView US scanner (NYSE/NASDAQ/AMEX, type stock+dr), 6,058 names, because cron #20 did not publish us-eod/2026-12-11.csv. The GICS sector labels, cap_source_symbol de-duplication keys and data_quality flags come from cron #20's 2026-12-10 file; today's move and cap come from the scanner. Breadth therefore rests on a different population than the prior brief's and is not comparable day-over-day.
- Sector rotation de-duplicates one row per cap_source_symbol, prefers the row whose data_quality does not contain CAP_CARRIED, and drops EX_DISTRIBUTION, NO_CAP and NO_SECTOR rows from the cap-weighted columns. The participation read is not de-duplicated. Every cap-weighted sector return was asserted inside ±20% before publication; the extremes were +1.53% and -4.71%.
- Prices, moves and levels are the bridge's wherever both carried the field. The scanner is the source of record for extended-hours prints and for the after-hours screen.
- The after-hours table is the scanner's snapshot as of the fire (approximately 22:30-23:10 ET). The extended-hours tape keeps moving after that, and a different vendor at a different minute prints a different number for the same name.
- Friday-specific: the CME equity-index week is closed and Globex reopens Sunday 18:00 ET. Nothing in this brief describes an overnight move, and the futures rows are settlements.
- The Asian cash leg is n/a rather than omitted or filled with a stale level, because at a Friday fire there is no Monday Asia session to read.
- Read-only. No positions, no recommendations.
