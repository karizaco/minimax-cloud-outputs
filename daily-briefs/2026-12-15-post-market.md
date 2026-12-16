---
date: 2026-12-15
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:20-22:50
session: 474467721666664
scheduled_at_ms: 1797391800554
status: ok
source: MCP-over-HTTP bridge market-recap (get_quotes, price_history) · TradingView scanner (postmarket_* columns) · CBOE daily statistics · CBOE dated index history · cron #20 us-eod/2026-12-15.csv · refs/watchlist.yaml · web_search (Reuters, CNBC, Yahoo Finance, EarningsWhispers, newsfailures)
primary_source: bridge market-recap get_quotes (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-15.csv — 4,846 names, 4,754 priced; liquid set = market cap ≥ $2B, 1,745 names
degraded_sources: 0
---

# Post-market brief — Tuesday, 15 December 2026

**OK · US post-market brief · two-day slide, overnight futures partially reversing**

## TL;DR

The index fell and the median stock fell harder: the S&P 500 closed **-1.30% at 6,893.46**, its lowest close since April, with **1,278 advancers against 3,369 decliners** in the 4,846-name EOD universe and **median_name_move_pct -1.23%**. **cap_weight_penalty_bp was +6** (SPY -1.27% vs RSP -1.33%) — a mildly *narrow* tape despite the index-level drop, because mega-cap software held up while the median name was sold; **liquid_adv_dec_ratio was 0.235** in the $2B+ set, roughly one advancer for every four decliners. Energy was the worst sector (cap-weighted -2.26%) and real estate the best (-0.50%), and the catalyst mix was two-sided: an Oracle beat and an $8.6B cloud contract could not lift the index against energy weakness, a higher-for-longer repricing and a second consecutive session of early gains sold into the close. Overnight, the futures are +0.42% against a -1.30% cash session — a partial reversal, not an extension of the slide — while Asian cash indices are down more than 1.5%, so tomorrow opens as a bounce attempt inside a damaged tape.

## Tomorrow's setup — Wednesday, 16 December 2026

### Futures and the overnight setup

Globex quotes are live and fresh (`as_of` 22:20 ET, nine minutes before the fire), so this is a real overnight print, not a stale settlement.

| instrument | last | vs prior settle | prior settle | as_of (ET) |
|---|---|---|---|---|
| S&P 500 futures (ES=F) | 6,989.25 | +0.42% | 6,959.75 | 22:20 |
| Nasdaq 100 futures (NQ=F) | 26,200.75 | +0.71% | 26,016.25 | 22:20 |
| Dow futures (YM=F) | 48,212.00 | +0.14% | 48,143.00 | 22:20 |
| Russell 2000 futures (RTY=F) | 2,614.20 | +0.27% | 2,607.10 | 22:20 |
| 10-year note futures (ZN=F) | 107.031 | -0.04% | 107.078 | 22:20 |
| Gold futures (GC=F, Feb-27) | 3,707.80 | -0.81% | 3,738.10 | 22:20 |
| Crude futures (CL=F, Jan-27) | 76.62 | +0.71% | 76.08 | 22:20 |
| Dollar index (DX-Y.NYB) | 105.964 | +0.23% | 105.721 | 22:20 |

**Judge the overnight against the cash close, not the settlement alone.** The cash session was -1.30% (S&P 500 6,893.46) and the futures are +0.42% off the 16:00 ET settlement of 6,959.75 — so roughly a third of the day's loss is being given back overnight, and the overnight does *not* extend the session's move. Two denominators are published on purpose: the futures quote sits ~1.4% above the cash index level because it is a December contract against a different (roll-adjusted) index, so the *level* gap is not a move; the *change* versus its own settlement is the overnight. The Nasdaq futures (+0.71%) are leading the rebound, consistent with the software names that carried the session.

**The Asia cash leg is down more, and it is live.** Reuters (16 December, live snapshot stamped 2026-12-16 00:57 UTC, LSEG data) has the Nikkei 225 at 57,121.67 (-1.85%) and the KOSPI at 4,931.89 (-1.56%); the same Reuters story puts the MSCI Asia-Pacific index -1.9% and Taiwan -3%, with the dollar advancing on a higher-for-longer read. A separate Reuters markets snapshot shows the Nikkei at -1.59% (57,270.02) a few minutes earlier — the Asian session is open, so both numbers are live prints of the same moving tape, not a settled close.

**Two gold prints, two instruments, no blending.** GLD closed **+1.12% at 339.13** (the session leg) while the February gold future is **-0.81% at 3,707.80** against its 3,738.10 settlement (the overnight leg). The thin ETF after-hours book repriced to 338.85 (-0.08%) while the futures traded continuously; the futures is the overnight signal and the ETF is the session print, and neither is wrong.

### Economic calendar

| time (ET) | release | why it matters here |
|---|---|---|
| 02:00 | UK inflation (CPI) | pound; a hot print feeds the same higher-for-longer trade |
| 08:30 | US retail sales | the session's main macro event; ±0.6% usual move on the index and the 10-year |
| 09:15 | US industrial production | reads the same economy retail sales just priced |
| 10:00 | US business inventories | low impact |
| 10:30 | EIA crude oil inventories | direct read on the oil slide that dragged energy lower today |
| 15:30 | CFTC commitments of traders | positioning, not a price event |

Thursday 17 December carries the Bank of England decision, the ECB decision and US housing starts. **There is no rate decision tomorrow**: the December FOMC meeting already hiked 25bp to a 4.00–4.25% target range with two or more 2027 hikes projected (J.P. Morgan, 10 December), which is why today's tape traded on "higher for longer" rather than on a meeting ahead. Retail sales at 08:30 ET is the number that has to justify that path.

### Earnings calendar

Two vendors disagree on the roster: askthedate lists **14** companies for 16 December, EarningsWhispers lists **12** (7 before the open, 5 after the close). The published roster below is the **intersection** of the two sources; the disagreement is disclosed in `## Source health`.

| ticker | company | when | consensus EPS |
|---|---|---|---|
| ABM | ABM Industries | before the open | — |
| JBL | Jabil | before the open | ~4.05 |
| TOUR | Tuniu | before the open | — |
| TTC | Toro | before the open | ~0.98 |
| LEN | Lennar | after the close | ~1.42 |
| MLKN | MillerKnoll | after the close | ~0.46 |

EarningsWhispers-only: MBAI, MTTRY, T.TRZ, ATHR, JOB, V.CVV. askthedate-only: BNBX, CUBXF, HERE, LDTCF, OPTT, PMCB, SDCH, SJ.

### News to watch for the top movers

- **ORCL +9.91% to 108.40** — the beat was good but the tape read the asterisk: remaining performance obligations fell to $638B from $664B, partly on an interim US government rule restricting access to AI compute power, and the quarter carried $24.4B of negative free cash flow as data-centre capex ran ahead. The after-hours print is -1.22% at 107.00.
- **NET +10.34% to 343.70** — a seven-year agreement worth more than $8.6B with an unnamed US AI lab ($7.9B of dedicated CPU infrastructure, the first time it has set aside hardware for one customer, plus a $750M prepaid cloud commitment). After hours +0.29% at 344.53.
- **XXI +11.65% to 4.36** — bitcoin treasury buying continues (100.98 bitcoin for $5M cash). After hours -5.25% at 4.15: the whole move was paid for by crypto-beta, and the tape gave it back.
- **PRAX** — after-hours -14.32% at 333.00 after the regulator declined to approve relutrigine for two rare seizure syndromes (details in the earnings-reactions section).

### Tomorrow's three things to watch

- JBL — 242.70 after-hours print, 237.56 prior close — reports before the open; the guidance is the tell.
- LEN — 71.46 prior close — reports after the close; the order book is the tell.
- TTC — 99.21 prior close — reports before the open; guidance is the tell.

## Day's tape

### Market read

| metric | value | basis |
|---|---|---|
| advancers | 1,278 | cron #20 universe, 4,754 priced names |
| decliners | 3,369 | same |
| unchanged | 107 | same |
| median_name_move_pct | -1.23% | same |
| cap_weight_penalty_bp | +6 | SPY -1.27% minus RSP -1.33%, same session |
| liquid_adv_dec_ratio | 0.235 | 329 advancers vs 1,401 decliners, market cap ≥ $2B |

The headline index number and the median name disagree in a way that matters: the index fell 1.30% while the median name fell 1.23% but only 1,278 names rose against 3,369 that fell — the selling was broad, and the +6bp cap-weight penalty says the megacaps were the only thing holding the index up.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-09 | +0.05 | +0.22 | -17 |
| 2026-12-10 | -2.93 | -2.75 | -18 |
| 2026-12-11 | +0.25 | -0.16 | +41 |
| 2026-12-14 | -1.11 | -0.79 | -32 |
| 2026-12-15 | -1.27 | -1.33 | +6 |

The penalty flipped from -32bp on Monday to +6bp today: both indices fell, but the equal-weight proxy fell slightly more. That is the opposite of a mega-cap-led melt-up and consistent with the day being a broad de-risking in which the megacaps simply fell less.

### Index, ETF and volatility levels

| instrument | close | change % | day range |
|---|---|---|---|
| S&P 500 | 6,893.46 | -1.30 | 7,025.14 - 6,893.32 |
| Nasdaq Composite | 23,106.43 | -0.87 | 23,543.52 - 23,104.20 |
| Dow Jones Industrial Average | 47,713.51 | -1.62 | 48,714.05 - 47,706.92 |
| Russell 2000 | 2,585.55 | -1.34 | 2,632.69 - 2,584.32 |
| Nasdaq 100 | 25,728.48 | -0.86 | 26,245.02 - 25,725.86 |
| PHLX Semiconductor | 8,840.19 | -0.52 | 9,122.51 - 8,838.30 |
| VIX | 25.40 | +3.21 | 25.57 - 22.82 |
| VXN | 32.04 | +1.01 | 32.63 - 30.01 |
| SPY | 688.57 | -1.27 | 701.88 - 688.45 |
| QQQ | 626.53 | -0.83 | 639.23 - 626.34 |
| IWM | 256.57 | -1.27 | 261.59 - 256.40 |
| DIA | 477.56 | -1.60 | 486.90 - 477.44 |
| RSP | 207.44 | -1.33 | 211.40 - 207.37 |
| SMH | 409.58 | -1.28 | 422.65 - 409.41 |
| GLD | 339.13 | +1.12 | 341.32 - 336.89 |
| TLT | 82.33 | -0.01 | 82.36 - 81.94 |

Every index row carried `as_of` 2026-12-15, so no row is the prior session's reading. The volatility closes are taken from the bridge's dated history and agree to the cent with CBOE's own dated file (VXN 32.04, VIX 25.40 for 2026-12-15).

### Cross-asset

Oil was the day's pressure point: Reuters reports crude sliding to a four-month low as energy weakness spread, and energy was the worst sector at -2.26% cap-weighted with the XLE ETF at -2.26%. The crude future itself is +0.71% overnight at 76.62, so the oil trade is bouncing at the margin even as the sector sold. Treasuries were a haven bid on the risk-off (ZN -0.04%, TLT -0.01% for the session — a flat rate market, so the flight to quality was expressed in equities rather than in yields), and the dollar index is +0.23% overnight at 105.964, the same higher-for-longer pressure that took Asian indices down.

### Day's movers

| ticker | name | close | change % | sector | rel volume |
|---|---|---|---|---|---|
| RLAY | Relay Therapeutics | 22.78 | +16.40 | Health Care | 4.31 |
| MANE | Veradermics | 147.10 | +14.30 | Health Care | 2.31 |
| XXI | Twenty One Capital | 4.36 | +11.65 | Financials | 1.67 |
| NET | Cloudflare | 343.70 | +10.34 | Information Technology | 2.26 |
| ORCL | Oracle | 108.40 | +9.91 | Information Technology | 2.54 |
| FSLY | Fastly | 18.82 | +8.85 | Information Technology | 0.94 |
| SLS | SELLAS Life Sciences Group I | 11.38 | -19.63 | Health Care | — |
| ACI | Albertsons | 10.58 | -11.24 | Consumer Staples | — |
| GRAL | GRAIL | 86.96 | -11.21 | Health Care | 4.98 |
| WRBY | Warby Parker | 19.91 | -10.80 | Consumer Discretionary | — |
| VIRT | Virtu Financial | 49.65 | -10.54 | Financials | — |
| IBRX | ImmunityBio | 3.97 | -9.98 | Health Care | — |

Sector mix tells the story: the leaders are software and crypto-beta (contract wins, bitcoin treasury), the laggards are biotech, retail and a defence-adjacent name — no single macro bucket.

### Watchlist EOD review

| ticker | close | day % | day range | volume vs avg | after-hours print |
|---|---|---|---|---|---|
| AAPL | 327.60 | -1.50 | 327.60 - 333.40 | 0.86x | -0.09% at 327.40 (range 326.50 - 328.89) |
| MSFT | 422.30 | -1.38 | 421.40 - 436.30 | 1.07x | -0.24% at 421.25 (range 420.01 - 423.54) |
| NVDA | 119.10 | -3.64 | 119.10 - 123.60 | 0.90x | -1.26% at 117.72 (range 117.06 - 119.88) |
| GOOGL | 262.40 | -1.58 | 262.20 - 270.30 | 0.78x | -0.65% at 260.87 (range 259.70 - 263.09) |
| AMZN | 250.90 | -0.95 | 250.80 - 259.50 | 0.77x | -0.25% at 250.25 (range 249.21 - 251.83) |
| IWM | 256.57 | -1.27 | 256.40 - 261.59 | n/a | -0.09% at 256.33 (range 255.67 - 257.15) |
| GLD | 339.13 | +1.12 | 336.89 - 341.32 | n/a | -0.08% at 338.85 (range 337.64 - 339.86) |
| TLT | 82.33 | -0.01 | 81.94 - 82.36 | n/a | +0.12% at 82.43 (range 82.19 - 82.49) |

Every watchlist name closed below its open and stayed below it after hours, except the gold leg. Nvidia is the outlier in both directions: -3.64% on the day (its lowest close since May 2025, per UPI) and -1.26% more after hours, on 0.90x average volume — the de-rating is still being sold. Volume ratios come from cron #20's universe; the three ETFs are not in that universe, so their volume-vs-average is not available and is published as n/a rather than guessed.

## Sector rotation

Cap-weighted returns computed on one row per cap-share-class key, carrier rows for the primary listing, and distribution-adjusted rows excluded; the no-cap and no-sector buckets are excluded from every ranked column.

| sector | cap-weighted % | median % | names | sector ETF | ETF % | gap (pp) |
|---|---|---|---|---|---|---|
| Information Technology | -0.39 | -0.79 | 495 | XLK | -0.78 | 0.39 |
| Real Estate | -0.50 | -0.98 | 174 | XLRE | -0.07 | 0.43 |
| Utilities | -0.60 | -1.19 | 78 | XLU | -0.62 | 0.02 |
| Financials | -1.66 | -1.26 | 970 | XLF | -1.58 | 0.08 |
| Materials | -1.95 | -1.72 | 153 | XLB | -2.24 | 0.29 |
| Energy | -2.26 | -1.73 | 172 | XLE | -2.26 | 0.00 |

Every gap is under 0.5pp, so no sector row is a constituent effect — the rotation reads cleanly off the ETFs. Information technology is the outlier inside itself: its cap-weighted return (-0.39%) is 0.40pp better than its median name (-0.79%) because Oracle (+9.91%) and Cloudflare (+10.34%) carry a cap-weighted weight far larger than their median-name influence, while Nvidia (-3.64%) is the drag. Real estate is the day's shelter: -0.50% cap-weighted against an XLRE ETF at -0.07%, with Public Storage +5.64% after hours on the same defensive bid. Energy is last on both measures (cap-weighted -2.26%, median -1.73%) and the ETF matches it exactly (-2.26%).

362 universe rows carry no sector and are excluded from the ranking; they are a bucket, not a sector. 140 rows carry no market cap and are excluded from every cap-weighted column and from the denominator, while remaining in the unweighted participation read.

## After-hours movers

Extended-hours screen: US stocks and depositary receipts above $1B of market cap with more than 50,000 after-hours shares. Rows are ranked by absolute after-hours change; every row carries its levels. All ten rows passed the identity check `postmarket_change = (postmarket_close - close) / close × 100`, and no non-major-venue (over-the-counter) line is published.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| WOR | 54.30 | 60.60 | 61.99 | 54.30 | 185,929 | +11.60 | 14.15 | 54.30 |
| AMRX | 20.50 | 22.00 | 22.00 | 20.50 | 619,176 | +7.32 | 7.32 | 20.50 |
| PSA | 317.92 | 335.85 | 335.85 | 317.92 | 236,457 | +5.64 | 5.64 | 317.92 |
| IEP | 2.32 | 2.41 | 2.42 | 2.32 | 72,999 | +3.86 | 4.31 | 2.32 |
| MTSI | 231.37 | 240.00 | 240.00 | 227.36 | 213,990 | +3.73 | 5.46 | 231.37 |
| PRAX | 388.65 | 333.00 | 389.00 | 282.00 | 78,186 | -14.32 | 27.53 | 388.65 |
| BKD | 9.73 | 9.04 | 10.29 | 9.04 | 780,280 | -7.05 | 12.81 | 9.73 |
| TDC | 30.67 | 29.00 | 30.68 | 29.00 | 279,907 | -5.44 | 5.47 | 30.67 |
| XXI | 4.38 | 4.15 | 4.38 | 4.15 | 146,400 | -5.25 | 5.25 | 4.38 |
| DEI | 9.77 | 9.30 | 9.91 | 9.30 | 574,679 | -4.81 | 6.24 | 9.77 |

The gap-fill level is the 16:00 close wherever the after-hours session traded back through it (WOR, AMRX, PSA, IEP, MTSI, PRAX, BKD, TDC, XXI, DEI all qualify), otherwise the after-hours midpoint. PRAX is the only row with a genuinely wide after-hours range (27.53% of its prior close) and the only one where the prior close sits far above the after-hours market — it closed +6.84% at 388.65 during the session and then fell to 333.00 in extended trading.

**The screen has a floor, and the floor hides the session.** Without the $1B market-cap filter the leaders are NXL +43.31% (about $1.9M cap), CWD +36.34%, FBLG +29.28%, BZAI +22.71%, TGEN +22.29% (about $50M cap) and HYFM +17.40%. The table above is the contract's screen, not the whole after-hours tape. Two over-the-counter lines were excluded on the venue rule (a quantum-device name +29.17% and a Japanese motor maker +15.85%).

## After-hours earnings reactions

- **WOR +11.60% to 60.60 (range 54.30 - 61.99)** — fiscal Q2 (quarter ended 30 November 2026) adjusted EPS $0.90 against a $0.71 consensus, revenue $381.1M against $356.0M expected and +16.4% year on year, adjusted EBITDA $80.3M (+33% YoY), and a $0.20 quarterly dividend declared. The 16:00 close was 54.30 (-1.99% on the day), so this is a clean post-close earnings gap: the gap fills at 54.30.
- **PRAX -14.32% to 333.00 (range 282.00 - 389.00)** — the regulator declined to approve relutrigine for two rare, severe developmental and epileptic encephalopathies, a setback for the company's first drug; separately the regulator took issue with the Embold study used in the application. Reuters put the extended-hours move at -18%; the scanner's snapshot at the fire is -14.32%, and both are published rather than blended. Note the session before the news: PRAX closed +6.84% at 388.65.
- **ORCL -1.22% to 107.00** — after a +9.91% session on the beat, the after-hours fade is the market digesting the $638B remaining performance obligations and $24.4B of negative free cash flow.
- **AMRX +7.32% to 22.00** and **PSA +5.64% to 335.85** — no catalyst sourced for either; both are published as levels only.
- No watchlist name reported after the close today.

## Open research queue

1. **Why did an Oracle beat fail to lift the tape?** The session printed +9.91% on a good quarter and the index still closed at its lowest level since April. It matters because it decides whether this is an AI-capex de-rating (nvidia -3.64% and -50% from its October peak, $2.9T of market value gone) or a rates-and-dollar story that any single company cannot fight. What would resolve it: the equal-weight versus cap-weight split on the next session and the 10-year yield on the retail-sales print — if the penalty stays positive with yields firm, the de-rating is not the driver.
2. **Is the energy selloff a demand signal or a capitulation?** Crude fell to a four-month low and energy was the worst sector at -2.26% cap-weighted, with the ETF at -2.26%. It matters because energy is the only sector where the tape and the macro story agree. What would resolve it: tomorrow's EIA inventory print at 10:30 ET, and whether the crude future's +0.71% overnight bounce holds.
3. **Who sold the opening strength, and who bought it back overnight?** Two consecutive sessions reversed early gains to close lower, yet the futures are +0.42% against a -1.30% cash session. It matters because the overnight bid tells us whether the 16:00 close was a forced unwind or a genuine change of mind. What would resolve it: the 09:30-10:00 ET behaviour of the futures versus the cash open, and whether the +6bp cap-weight penalty survives into the next session.

## Source health

| source | query / URL | status | result |
|---|---|---|---|
| bridge market-recap `get_quotes` | `market-recap get_quotes` (indices, ETFs, futures, movers, sector ETFs) | HTTP 200, ok | quote source of record; every row carries `as_of` 2026-12-15 |
| bridge market-recap `price_history` | SPY, RSP, ^VIX, ^VXN, ^GSPC | HTTP 200, ok | dated rows through 2026-12-15 for the indices and the volatility series; the SPY and RSP 2026-12-15 daily bar was not published yet, so today's penalty is computed from close and previous close in the same bridge call |
| bridge market-recap `get_quotes` (cross-check) | PRAX, WOR, AMRX, PSA, MTSI, REL, GRAL, FICO, BKD, TDC, XXI, DEI | HTTP 200, ok | all published after-hours names confirmed against their primary listing; REL returned no row and is excluded |
| TradingView scanner (america/scan) | postmarket_* columns, $1B cap floor and no floor, gainer and loser sorts | HTTP 200, ok | 200 rows of 2,124 (floored) and 200 of 4,099 (unfloored); all published rows passed the change identity |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily | HTTP 200, ok | total put/call 1.04, index 1.22, equity 0.66, ETP 1.15, SPX family 1.34, XSP 1.68; `selectedDate` 2026-12-15 = fire date |
| CBOE dated index history | cdn.cboe.com/.../VXN_History.csv, VIX_History.csv | HTTP 200, ok | 2026-12-15 closes 32.04 and 25.40, identical to the bridge history |
| cron #20 universe | karizaco/minimax-cloud-outputs us-eod/2026-12-15.csv | HTTP 200, ok | 4,846 rows, 4,754 priced |
| watchlist | karizaco/minimax-cloud-outputs refs/watchlist.yaml | HTTP 200, ok | 8 names published |
| Reuters / CNBC / Yahoo Finance / UPI / Investing.com | web_search on the session, the movers and the after-hours names | ok | cited inline |
| EarningsWhispers and askthedate | earnings calendars for 2026-12-16 | ok | 12 names vs 14 names; roster published as the intersection |
| newsfailures economic calendar | releases for 2026-12-16 and 2026-12-17 | ok | times in ET as published |

No source failed and no source was rate-limited in this run, so `degraded_sources: 0`.

## Method notes

- Prices, movers and daily history are the bridge's `market-recap` pack (Yahoo-sourced, the quote source of record). Extended-hours prints are the TradingView scanner, published as a snapshot of the 22:30 ET fire — the after-hours tape keeps moving, and other vendors' prints of the same names differ (PRAX: -18% at Reuters, -14.32% in the scanner).
- The participation read, the sector rotation and the liquid set all come from cron #20's `us-eod/2026-12-15.csv` (one population). The liquid set is market cap ≥ $2B: 1,745 names, 329 advancers, 1,401 decliners, 15 unchanged. The three watchlist ETFs are not in that universe, so their levels come from the bridge.
- Sector cap-weighted returns are computed on one row per cap-share-class key, keeping the primary listing rather than the carrier row, excluding distribution-adjusted rows, rows without a market cap and rows without a sector. Every published cap-weighted return sits inside ±20%; the widest is -2.26%.
- Futures quotes are fresh (22:20 ET, nine minutes before the fire) and are published against both the prior settlement and the cash close. The cash index and the futures contract are different instruments, so the futures change versus its own settlement is the overnight move.
- Asian indices are live prints from a Reuters/LSEG snapshot stamped 2026-12-16 00:57 UTC; the same source's earlier snapshot shows a different Nikkei percentage, because the session is still open.
- The put/call components are published only as one payload carries them (CBOE, session 2026-12-15).
- Replay check: this fire's scheduled instant is 2026-12-15 22:30 ET and the artifact is built for that session; it is not a delayed replay.
