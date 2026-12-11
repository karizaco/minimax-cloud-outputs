---
date: 2026-12-10
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-23:15
session: 472706171519302
scheduled_at_ms: 1796959800472
status: degraded
source: bridge market-recap (quotes, price_history, market_snapshot); TradingView scanner (after-hours, breadth, watchlist); cron #20 us-eod/2026-12-10.csv (universe); CBOE daily statistics; CBOE VIX/VXN dated history; web_search/web_fetch (catalysts, calendars)
primary_source: bridge market-recap get_quotes / price_history (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-10.csv, 4,858 rows (4,737 priced; 4,293 de-duplicated for cap-weighting)
degraded_sources: 2
---

# Post-market brief — Thursday, 10 December 2026

**DEGRADED 2 · US post-market tape · two source conflicts**

## TL;DR

The index was green on nothing: the S&P 500 closed 7046.57, **-2.91%**, on a 3.13% high-to-low range, and the typical stock did better than the index, not worse. Participation was one-sided — **688 advancers** against **3,966 decliners** and 83 unchanged, with **median_name_move_pct -2.20%** across the 4,737 priced names of the published universe — and the cap-weighted index gave nothing back: **cap_weight_penalty_bp -18** (SPY -2.93% vs RSP -2.75%), so mega-cap tech led the decline rather than cushioning it, with **liquid_adv_dec_ratio 0.10** (153 advancers against 1,594 decliners above a $2B market-cap floor). Two things broke the tape: AI-financing anxiety (Nscale halted construction on its $45bn West Virginia data centre and Nvidia's delayed 10-Q disclosed possible export-control fines) and a hawkish CPI read that pushed rate-hike bets up, with year-end tax-loss selling on top. VIX closed 26.23, **+26.53%**, and VXN 34.14, **+18.25%**, both dated from the 10 Dec session and cross-checked to the cent against CBOE's own files. The put/call ratio for that same session was 0.83. Overnight, Asia is trading the 11 Dec session lower (Nikkei -2.97%, Hang Seng -1.17%) while the live Globex print has ES at 7030.75, -0.32% against the 7053 settle — a thin, contested overnight rather than a verdict. Tomorrow's US macro slate is nearly empty: no CPI (November printed this morning), no PPI (15 Dec), no claims (released this morning), and a University of Michigan preliminary sentiment print at 10:00 ET whose release date the sources do not agree on.

## Tomorrow's setup — Friday, 11 December 2026

### Futures and the overnight setup

CME equity-index futures are open: the Globex session that opened 18:00 ET Thursday is live at the fire, so the post-18:00 ET move is in the data (unlike a Friday fire, where the week has already closed). The quotes below are the live Globex print stamped 22:47 ET on 10 Dec, measured against each contract's prior settlement — not against the cash close, so read them as the overnight delta, not as an index level.

| Instrument | Level | vs prior settle | Overnight range |
|---|---|---|---|
| ES=F (S&P 500) | 7030.75 | -0.32% | 7015.5 - 7056.5 |
| NQ=F (Nasdaq 100) | 25822 | -0.74% | 25725.25 - 26012.25 |
| YM=F (Dow) | 49104 | -0.16% | 49017 - 49220 |
| RTY=F (Russell 2000) | 2645.80 | -0.35% | 2641 - 2653.8 |
| ZN=F (10Y note) | 106.703125 | +0.23% | 106.515625 - 106.78125 |

The prior settlement for ES was 7053 against a cash close of 7046.57, so the overnight is a small further step down, not a fresh verdict on the sell-off; the cash index itself is what the setup is anchored to. The rate complex tells the same story as the cash session: ZN is up 0.23% while the 10-year yield closed 4.929% (-0.8bp on the day).

Asia is trading the 11 Dec session now: Nikkei 58038.71 (-2.97%), Hang Seng 22180.87 (-1.17%), Shanghai 3652.71 (+0.49%). Europe's cash session closed with FTSE 10877.32 (-0.92%) and DAX 25605.10 (-1.43%). Overnight cross-asset: DXY 105.658 (flat), WTI 79.98 (-2.36%), gold 3665.20 (-2.15%), bitcoin 46850.01 (-0.05%).

### Economic calendar

The 11 Dec US macro slate is thin, and the reason is that Thursday took the prints.

- **10:00 ET — University of Michigan preliminary December consumer sentiment (HIGH impact).** Release date unresolved: the survey's own page already carries a preliminary December index of 55.7 against 51.5 in November and lists the next update as the final December reading on Friday 18 Dec, while two calendars still show a preliminary release on 11 Dec at 10:00 ET with consensus pending. Treat the number as not-yet-confirmed for Friday.
- **No US CPI tomorrow.** November CPI printed this morning (10 Dec, 08:30 ET) and the calendar's "Friday" block on at least one aggregator wrongly carries it into 11 Dec.
- **No US PPI tomorrow.** The BLS schedule puts November PPI on 15 December.
- **No jobless claims tomorrow.** Initial claims were released this morning: up 12,000 to a seasonally adjusted 193,000 for the week ended 5 December, consistent with a labour market that stayed stable despite November's surprise payroll decline.
- **02:00 ET — UK GDP (monthly and quarterly), MEDIUM** and **04:00 ET — IEA Oil Market Report, MEDIUM** (per the Market Lab calendar). An Eurogroup meeting is also listed for 11 Dec; its time is not pinned by the sources I could read.
- **Treasury:** no 11 December auction line was present in the Treasury tentative schedule I fetched (the 10 December block carries the 13- and 26-week bills), so no auction is claimed for Friday.

Today's inflation print, for context: headline CPI **-0.4% m/m** on a 0.4% prior and **+3.7% y/y**; core CPI **+0.2% m/m** against a 0.3% prior and **+2.9% y/y** against 2.6% prior, with gasoline the drag on the headline. The core reacceleration is what repriced rate-hike odds.

### Earnings calendar

Eleven companies are scheduled for 11 Dec, per the ATLAS calendar, with a heavy small-cap skew. Watchlist names with earnings flags (AAPL, MSFT, NVDA, GOOGL, AMZN) are not on the list.

| Name | Ticker | Session | EPS estimate |
|---|---|---|---|
| Johnson Outdoors | JOUT | before open | -0.79 |
| Immersion | IMMR | before open | 0.039 |
| American Resources | AREC | — | -0.13 |
| PhenixFIN | PFX | — | 0.60 |
| Edesa Biotech | EDSA | — | -0.57 |
| Mesabi Trust | MSB | — | no consensus found |
| Sidus Space | SIDU | — | no consensus found |
| AMREP | AXR | — | no consensus found |
| Atlantic American | AAME | — | no consensus found |
| Celularity | CELU | — | no consensus found |
| Scilex Holding | SCLX | — | no consensus found |

For JOUT the wider consensus on screen is revenue 125.05m against a 189.73m prior-year quarter, released 06:00 ET. Levels for the names I can price: JOUT closed 42.07 (-5.23%), SIDU 0.9119 (-7.67%), AREC 1.35 (-2.17%), IMMR 6.93 (-2.12%), MSB 13.55 (-5.64%), AXR 19.83 (-0.60%).

### News to watch for the top movers

- **COTY, -16.82% to 3.61** — a fifth straight down session, with analyst commentary doing the explaining; I found no company-specific release behind it, so the read is that a consumer-staples name was carried down with the tape.
- **WGS, -16.54% to 52.90** — the universe's WGS is GeneDx Holdings, not Weight Watchers; no catalyst I could source.
- **UEC, -15.83% to 5.05** — a 52-week low for the uranium name, consistent with the funding-driven de-rating in the AI-complex rather than a uranium-specific event.
- **VKTX, +15.57% to 40.39** — takeover speculation: reports that AbbVie may be interested, itself traced to a social-media post, with no confirmed bid.
- **LCID, +15.56% to 2.97** — a next-generation mid-size vehicle platform and the Atlas drive unit, cutting bill-of-materials costs about 37%, with the Cosmos and Earth models priced below $50,000.

### Tomorrow's three things to watch

- **JOUT** — 42.07 prior close, 42.07 after-hours — reports before the open at 06:00 ET with EPS estimated at -0.79 on revenue of 125.05m; the guide is the tell, not the print.
- **NVDA** — 125.57 prior close, 125.15 after-hours — the delayed 10-Q flags possible export-control fines on a Taiwanese customer while data-centre partners are struggling to secure financing; a further financing scare is what resolves it.
- **COST** — 1066.32 prior close, 1070.35 after-hours — reported after the close with EPS at 4.93 against 4.95 expected and revenue of 75.77bn beating 74.90bn, plus 489m of tariff refunds to reinvest in price; the holiday-demand read-through is the tell.

## Day's tape

### Market read

| metric | value | note |
|---|---|---|
| advancers | 688 | names closing higher |
| decliners | 3,966 | names closing lower |
| unchanged | 83 | names closing flat |
| median_name_move_pct | -2.20% | median move of the published universe |
| cap_weight_penalty_bp | -18 | SPY -2.93% minus RSP -2.75%, in basis points; negative = cap-weighted underperformed equal-weight |
| liquid_adv_dec_ratio | 0.10 | 153 advancers against 1,594 decliners above a $2B market-cap floor |

One population for all six rows: cron #20's published us-eod/2026-12-10.csv, 4,858 rows of which 4,737 carry a close (121 rows have none and are excluded). The liquid set is the 1,757 priced names with a market cap above $2B. Share-class de-duplication is applied only to the cap-weighted sector columns below, never to the participation read, so the two are never mixed.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-04 | -1.50 | -0.07 | -143 |
| 2026-12-07 | -0.95 | -0.91 | -4 |
| 2026-12-08 | +0.45 | +0.00 | +45 |
| 2026-12-09 | +0.05 | +0.22 | -17 |
| 2026-12-10 | -2.93 | -2.75 | -18 |

Today's -18bp is the mildest of the five: on 4 December the cap-weighted index gave up 143bp against equal weight, and today's -18bp is a different tape entirely — a broad, roughly one-sided decline in which the median name (-2.20%) fell less than both SPY and RSP.

### Index, ETF and volatility levels

Every index row below carries an as_of of 2026-12-10, so each is the 10 December close and not the prior session's.

| Instrument | Close | Change | Day range | as_of |
|---|---|---|---|---|
| S&P 500 | 7046.57 | -2.91% | 7038.67 - 7266.13 | 2026-12-10 |
| Nasdaq Composite | 23334.34 | -3.03% | 23303.29 - 24194.92 | 2026-12-10 |
| Dow Jones Industrial Average | 49148.59 | -3.13% | 49106.27 - 50480.35 | 2026-12-10 |
| Russell 2000 | 2653.03 | -2.99% | 2651.59 - 2718.86 | 2026-12-10 |
| Nasdaq 100 | 25980.12 | -3.25% | 25946.64 - 26995.00 | 2026-12-10 |
| Philadelphia Semiconductor | 8794.95 | -4.69% | 8784.38 - 9344.28 | 2026-12-10 |
| VIX | 26.23 | +26.53% | 19.89 - 26.53 | 2026-12-10 |
| VXN | 34.14 | +18.25% | 28.55 - 34.64 | 2026-12-10 |
| SPY | 703.50 | -2.93% | 702.75 - 725.58 | 2026-12-10 |
| QQQ | 632.60 | -3.23% | 631.67 - 657.43 | 2026-12-10 |
| IWM | 264.13 | -3.05% | 263.90 - 270.50 | 2026-12-10 |
| DIA | 491.58 | -3.16% | 491.32 - 505.05 | 2026-12-10 |
| RSP | 212.25 | -2.75% | 212.085 - 217.13 | 2026-12-10 |
| SMH | 413.49 | -5.11% | 413.12 - 439.19 | 2026-12-10 |
| GLD | 338.14 | -4.13% | 338.17 - 347.565 | 2026-12-10 |
| TLT | 81.55 | +0.59% | 80.86 - 81.66 | 2026-12-10 |

The S&P's range of 227.46 points is 3.13% of the prior close (7258.07); the close finished 0.11% above the session low. Both volatility indices were read from the dated history rather than the quote row, and both match CBOE's own dated close files to the cent: VIX 26.23 and VXN 34.14 for 12/10/2026.

### Cross-asset

| Instrument | Level | Move |
|---|---|---|
| US 10-year yield | 4.929% | -0.8bp |
| US dollar index (DXY) | 105.658 | -0.01% |
| WTI crude | 79.98 | -2.36% |
| Gold (futures) | 3665.20 | -2.15% |
| Bitcoin | 46850.01 | -0.05% |

Bonds caught a bid (TLT +0.59%) while gold fell 4.13% in the ETF — the hawkish read and the growth scare pulling in opposite directions, with the dollar unchanged.

### Day's movers

| Name | Close | Day % | Catalyst |
|---|---|---|---|
| COTY | 3.61 | -16.82% | fifth straight down session; no company release found |
| WGS | 52.90 | -16.54% | GeneDx Holdings; no catalyst found |
| UEC | 5.05 | -15.83% | 52-week low; no company release found |
| VKTX | 40.39 | +15.57% | AbbVie takeover speculation, itself from a social-media post |
| LCID | 2.97 | +15.56% | mid-size platform, ~37% bill-of-materials cost cut |
| EROC | 6.49 | -15.16% | no catalyst found |
| IEP | 2.76 | +13.58% | no catalyst found |
| TEM | 54.55 | -12.37% | investors shrugged off a new product launch |
| POWL | 147.35 | -11.98% | carried with the AI/electrification complex; no release found |
| BHF | 31.91 | -11.85% | no catalyst found |
| CIEN | 233.57 | -11.61% | fiscal Q4: revenue 1.80bn (+33%), FY27 revenue guide raised to 8.60bn, but gross margin guided to 44-45% in Q1 against 46% for the year |
| OPEN | 1.035 | -11.54% | no catalyst found |
| DELL | 329.99 | -6.79% | AI-hardware de-rating despite a 132bn AI-server backlog and raised guidance |
| NVDA | 125.57 | -5.46% | delayed 10-Q: possible export-control fines on a Taiwanese customer |

### Watchlist EOD review

| Name | Close | Day % | Day range | Volume vs 10-session avg | After-hours print |
|---|---|---|---|---|---|
| AAPL | 341.43 | -3.08% | 340.91 - 351.78 | 40.2m, 1.07x | 341.40 (-0.01%), range 340.46 - 342.88, 9.27m shares |
| MSFT | 441.60 | -3.56% | 440.85 - 463.36 | 25.8m, 0.99x | 440.02 (-0.36%), range 438.28 - 442.43, 5.85m |
| NVDA | 125.57 | -5.46% | 125.08 - 132.89 | 265.9m, 0.98x | 125.15 (-0.33%), range 124.10 - 126.39, 29.57m |
| GOOGL | 271.98 | -3.74% | 270.56 - 282.29 | 34.8m, 0.97x | 269.87 (-0.78%), range 268.80 - 272.29, 4.63m |
| AMZN | 249.89 | -2.97% | 249.19 - 258.53 | 35.3m, 0.86x | 249.45 (-0.18%), range 248.85 - 251.01, 6.46m |
| IWM | 264.13 | -3.05% | 263.90 - 270.50 | 32.2m, 1.49x | 263.89 (-0.09%), range 263.17 - 264.28, 2.36m |
| GLD | 338.14 | -4.13% | 338.17 - 347.57 | 11.0m, 1.03x | 336.56 (-0.47%), range 334.70 - 338.50, 0.52m |
| TLT | 81.55 | +0.59% | 80.86 - 81.66 | 49.1m, 1.40x | 81.64 (+0.12%), range 81.46 - 81.76, 2.67m |

Volume is the settled session volume from the bridge's dated history; the ratio is against the trailing ten-session average from the same series, so a ratio below 1.0 means lighter than normal — which is the case for every mega-cap on the watchlist except Apple. IWM and TLT are the only names with genuinely heavy volume, and TLT's 1.40x is the bid for duration. No watchlist name reported after the close.

## Sector rotation

Cap-weighted returns on the de-duplicated universe, one row per share class, with carrier-only groups excluded, then cross-checked against each sector's ETF.

| Sector | Cap-weighted % | Median % | n | Sector ETF | Cap-w vs ETF |
|---|---|---|---|---|---|
| Consumer Staples | -1.54 | -1.49 | 147 | XLP -1.62 | 0.08pp |
| Energy | -1.56 | -2.43 | 180 | XLE -1.64 | 0.08pp |
| Utilities | -1.83 | -1.47 | 76 | XLU -1.92 | 0.09pp |
| Real Estate | -1.87 | -1.73 | 181 | XLRE -1.88 | 0.01pp |
| Communication Services | -2.15 | -1.65 | 156 | XLC -1.63 | 0.52pp |
| Consumer Discretionary | -2.17 | -2.80 | 384 | XLY -2.01 | 0.16pp |
| Health Care | -2.33 | -2.98 | 833 | XLV -2.27 | 0.06pp |
| Industrials | -2.69 | -3.80 | 554 | XLI -3.63 | 0.94pp |
| Financials | -2.78 | -1.54 | 1102 | XLF -2.72 | 0.06pp |
| Information Technology | -3.74 | -3.74 | 502 | XLK -4.15 | 0.41pp |
| Materials | -4.17 | -5.10 | 154 | XLB -3.92 | 0.25pp |

Best three: Consumer Staples, Energy, Utilities. Worst three: Materials, Information Technology, Financials. Every cap-weighted sector return sits inside ±20%, as it must.

Two gaps exceed half a point and are constituent effects, not rotation:

- **Communication Services: -2.15% cap-weighted, but -0.55% excluding GOOGL.** Alphabet is 49.4% of the sector's cap and fell 3.79%, contributing -1.87pp on its own; the ETF's -1.63% is the rest of the sector. The sector's own median was -1.65%.
- **Industrials: -2.69% cap-weighted, but -3.66% excluding SPCX.** Space Exploration Technologies is 21.3% of the sector's cap and rose 0.87%, contributing +0.19pp; ex-SPCX, Industrials fell further than the ETF's -3.63%.

Information Technology's -3.74% against XLK's -4.15% is inside the threshold but concentrates the same way: Nvidia contributed -0.70pp (12.5% of sector cap, -5.57%) and Apple -0.65pp (20.5%, -3.15%), while Broadcom added +0.12pp on +1.83%. The cap-weighted columns inherit that concentration, so the sector tables are not a clean read of the rotation.

The 24 priced names carrying no sector (a bucket, not a sector) are excluded from the ranking: cap-weighted -3.17%, median -1.35%, 13.9bn of cap. Had they been included they would rank third-worst and push Financials out of the bottom three. The 141 names carrying no market cap are excluded from every cap-weighted column and from the denominators; they remain in the unweighted participation read.

## After-hours movers

The screen keeps names above 1bn of market cap with more than 50,000 after-hours shares, so the session's real extremes sit below the line: without the cap floor, SDA printed +48.94%, YSXT +22.46%, NXL +17.24% on the way up and YFOR -29.99%, YDKG -26.15%, OPTU -23.17%, REFR -22.46% on the way down. NX (+9.07%, 0.8bn cap) is just below the floor and is the largest near-large-cap gainer of the night. Every row here passed the identity check `postmarket_change == (postmarket_close - close) / close x 100` and sits on a major US exchange.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| JLL | 357.83 | 376.05 | 376.05 | 339.97 | 115,002 | +5.09 | 10.08 | 357.83 |
| BEN | 32.34 | 33.90 | 33.90 | 32.34 | 952,926 | +4.82 | 4.82 | 32.34 |
| BKV | 10.99 | 11.40 | 11.40 | 10.98 | 315,437 | +3.73 | 3.82 | 10.99 |
| EBAY | 101.42 | 105.19 | 105.59 | 101.42 | 1,032,056 | +3.72 | 4.11 | 101.42 |
| UTI | 21.11 | 21.84 | 21.99 | 21.11 | 193,547 | +3.46 | 4.17 | 21.11 |
| PL | 12.36 | 10.29 | 12.84 | 9.67 | 8,418,435 | -16.75 | 25.65 | 12.36 |
| GME | 25.23 | 21.92 | 25.23 | 21.15 | 3,791,890 | -13.14 | 16.17 | 25.23 |
| RH | 83.29 | 73.18 | 84.96 | 70.98 | 825,805 | -12.14 | 16.78 | 83.29 |
| VYX | 8.76 | 7.77 | 8.76 | 7.77 | 214,725 | -11.30 | 11.30 | 8.76 |
| SRAD | 12.79 | 12.02 | 12.79 | 12.02 | 128,330 | -6.00 | 6.00 | 12.79 |

All ten traded back through the 16:00 ET close in the after-hours session, so the gap fills at the prior close in every case. Prints are the TradingView scanner as of roughly 22:35 ET on 10 Dec; the tape keeps moving, and other vendors carry materially different numbers for several of these names — see Source health.

Beyond the table, DELL printed 313.00 (-5.15%) on 828,897 shares after closing down 6.79%, and COST 1070.35 (+0.38%) on 626,207 shares. DELL's print is the fourth-largest move of the night that the ten-name table does not carry.

## After-hours earnings reactions

Three names reported after the close with a catalyst I could source, and one more moved on a financing story rather than earnings.

- **COST (Costco), +0.38% after hours to 1070.35.** EPS of 4.93 against 4.95 expected — a two-cent miss — with revenue of 75.77bn beating the 74.90bn estimate for the quarter ended 22 November. The company said it has received 489m of tariff refunds, 90% of the total it expects, and plans to keep investing them to lower prices. The reaction was muted: a small miss and a revenue beat, with the holiday shopping season read as resilient rather than as a warning.
- **PL (Planet Labs), -16.75% after hours to 10.29, on 8.42m shares.** Third-quarter revenue of 107.1m, up 32% year on year, a net loss of 16.8m and adjusted EBITDA profit of 9.3m against 5.6m a year earlier; a 450m multi-year contract expansion with a European defence and intelligence customer; and fiscal 2027 revenue guidance of roughly 430m to 435m, trimmed at the top end on satellite delivery timing. The guidance, not the quarter, is what the market traded.
- **RH (Red Hat), -12.14% after hours to 73.18 on 825,805 shares.** Fiscal Q3 net loss of 7.81m against net income of 36.27m a year earlier, revenue up 2.9% to 909.12m, operating income down to 52.03m from 105.93m, gross profit 371.67m against 389.74m, and a loss of 0.41 per share against earnings of 1.83. The margin and earnings reversal is the story.
- **DELL, -5.15% after hours to 313.00**, having closed down 6.79% at 329.99. No earnings were released today — Dell's last report was Q3 fiscal 2027 on 24 November, with record revenue of 54.9bn and raised guidance — so the after-hours drop is the AI-financing story extending: Nscale halting construction on its 45bn West Virginia data centre, and Nvidia warning that data-centre partners are struggling to secure financing. I found no Dell-specific announcement, so the attribution is to the sector, and the print is reported without a catalyst of its own.

## Open research queue

1. **Is today's AI-financing scare a financing problem or a demand problem?** It matters because the entire index move hangs on it: the Philadelphia Semiconductor index fell 4.69% and Nvidia contributed -0.70pp of Information Technology's -3.74%, so a financing reading says the capex cycle is delayed while a demand reading says it is being cancelled. What would resolve it: the next hyperscaler capex guides, and whether data-centre paper keeps clearing at current spreads rather than widening.
2. **Is the core CPI reacceleration a broadening or an energy-base effect?** Headline CPI fell 0.4% on gasoline while core went to 2.9% year on year from 2.6%, and that combination pushed rate-hike bets up and moved the 10-year only 0.8bp lower. It matters because the sell-off is being read as hawkish rather than growth-driven, and the two readings imply opposite policy paths. What would resolve it: the 15 December PPI print and the core components of the January CPI, once the gasoline base rolls off.
3. **How much of today's move was positioning rather than information?** Tax-loss selling into year-end was cited as an amplifier, and the median name fell 2.20% against a cap-weighted -2.93%, with the sector medians ranging from -1.47% in Utilities to -5.10% in Materials — a wide, information-driven spread rather than a uniform de-risking. What would resolve it: whether the 11 Dec session sees the same breadth, and whether the 0.10 liquid advance-decline ratio recovers or the tape gaps lower on no news.

## Source health

| Source | Used for | Status |
|---|---|---|
| Bridge market-recap get_quotes, price_history, market_snapshot | index/ETF closes, dated history, futures, cross-asset | ok — every index row dated 2026-12-10; the bridge's secondary-source agreement was unavailable for ^VXN and ^SOX, so both were dated from price_history instead |
| TradingView scanner (validated client, TV_SCAN_V2) | after-hours screen, watchlist prints, small-cap leaderboard | partial — see HTH below |
| cron #20 us-eod/2026-12-10.csv | universe, participation, sector rotation | ok — 4,858 rows; 121 without a close excluded; 42 NO_CAP and 24 NO_SECTOR names excluded from cap-weighted columns |
| CBOE daily statistics page | put/call ratio | ok — selectedDate 2026-12-10, equal to the fire date; total 0.83, index 0.95, equity 0.63, ETP 0.80, VIX 0.67, SPX+SPXW+SPXO 1.02, XSP 1.02, all from one payload |
| CBOE VIX/VXN dated history files | volatility close cross-check | ok — 12/10/2026 closes 26.23 and 34.14 match the bridge's dated history to the cent |
| Nasdaq extended-hours API | after-hours cross-check on HTH | ok |
| web_search / web_fetch | catalysts, CPI and PPI schedules, claims, UMich, Treasury schedule | ok — with one date conflict, see below |
| MCP availability probe | source inventory | catalog_ok total=138 finance_tools=0 |

**Degraded source 1 — the HTH after-hours print.** The scanner carries HTH at 39.75, +18.98%, with the after-hours high equal to the last and the low equal to the 16:00 ET close. Two other vendors disagree: Nasdaq's extended-hours tape showed 33.73 (+0.96%) at 21:00 ET on 17 shares, and Public.com records the most recent trade at 33.41 with 39.75 as the session high. The 39.75 print was a spike that was already gone before the fire, so the row is not published and HTH does not appear in the table above; the scanner's after-hours close field is treated as unreliable for this name.

**Degraded source 2 — the University of Michigan release date.** The survey's own page already carries a preliminary December index of 55.7 against 51.5 in November and lists the next release as the final December reading on 18 December, while the Market Lab calendar and the stockevents earnings page still show an 11 December 10:00 ET preliminary with consensus pending. The 10:00 ET slot is published as the calendar shows it; the reading itself is not published, because the two sources disagree about whether it has already been released.

Two further divergences are recorded rather than counted as degraded sources, because a single source of record was kept and the other number named: the TradingView scanner's after-hours prints differ materially from other vendors' for several names (for GME 21.92 against 22.00 on the WSJ tape at 17:57 ET and 22.15 on Nasdaq at 22:35 ET; for DELL 313.00 against 329.35 on one aggregator), and the TradingView price for BEN's after-hours gain (+4.82%) differs from WiseView's +5.35% at 18:31 ET. Also noted: one economic-calendar aggregator lists Thursday's CPI and claims under its 11 December heading; the BLS and DOL schedules were used instead.

## Method notes

- **Contract:** postmkt-artifact-v2. Section order follows the contract spine; the first line after the title is the status line.
- **Prices:** all regular-session closes and levels are the settled 16:00 ET close from the bridge's market-recap pack, which is the quote source of record. After-hours levels are the TradingView scanner as of roughly 22:35 ET; futures are the live Globex print at 22:47 ET.
- **Volatility indices:** ^VIX and ^VXN were read from the dated price history, not from the quote row, and cross-checked against CBOE's own dated close files for 12/10/2026 (26.23 and 34.14, agreeing to the cent).
- **Participation:** one population — cron #20's published universe as published, 4,858 rows of which 4,737 carry a close. No de-duplication is applied to the participation read, because a share-class row is a separate listed name and dropping one would undercount breadth; de-duplication is applied only to the cap-weighted sector columns, which use 4,293 rows.
- **Sector returns:** cap-weighted on the same de-duplicated universe, excluding the 42 NO_CAP rows from both numerator and denominator, with the 24 priced NO_SECTOR rows kept out of the ranking and disclosed; median returns are unweighted over the same rows. Every cap-weighted sector return was asserted inside ±20%.
- **After-hours table:** identity-checked row by row, restricted to major US exchanges (one OTC row excluded), and the ten rows are the largest absolute moves on a screen that keeps names above 1bn of market cap with more than 50,000 after-hours shares. Gap-fill level is the prior close where the after-hours range brackets it, and the after-hours midpoint otherwise.
- **Put/call:** published as sourced from a single CBOE payload with its session date; no component split is published that did not come from that same payload.
- **Read-only:** no trades were placed and no positions are recommended. This brief sets up tomorrow; it is not a portfolio instruction.
