---
date: 2026-12-24
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:45
session: 477661600776323
scheduled_at_ms: 1798169402075
status: ok
source: bridge market-recap (Yahoo-sourced) + TradingView scanner + cron #20 us-eod/2026-12-24.csv + CBOE daily statistics + web_search
primary_source: bridge market-recap get_quotes / price_history
universe: cron #20 us-eod/2026-12-24.csv - 4,857 names, 4,751 priced
degraded_sources: 1
---

# Post-market brief — Thursday, 24 December 2026

**DEGRADED 1 · US post-market brief · no overnight futures print before the holiday weekend**

## TL;DR

The Christmas-Eve half-day was a broad, equal-weight-led advance: the S&P 500 closed +0.71% at 7,430.93 (a 13:00 ET early close) with **3,275 advancers** against **1,254 decliners** and 222 unchanged, **median_name_move_pct +0.60**, and the equal-weight index actually beat the cap-weighted one — **cap_weight_penalty_bp -4** (SPY +0.788% vs RSP +0.828%), while the liquid set printed **liquid_adv_dec_ratio 3.66** (1,373 up vs 375 down among 1,773 names above $2B). The driver was the US-China six-month extension of the Busan trade pact, which lifted megacaps and, more unusually, the equal-weight complex, while the semiconductor index was the one place the rally did not reach (SOX -0.90%). Volatility collapsed with the breadth (VIX 14.82, -5.49%; VXN 20.14, -4.41%; put/call 0.61). There is no overnight setup to publish tonight: CME equity-index futures shut at 13:00 ET for Christmas Eve and reopen Sunday 18:00 ET, and the equity market is closed Friday 25 December, so the next cash session is **Monday 28 December**.

## Tomorrow's setup — next session Monday, 28 December 2026

Friday 25 December is the Christmas holiday: US equity markets are closed, so the brief's "tomorrow" is the Monday session. Europe is closed 25-26 December and Asia is thin — Seoul, Hong Kong and Taipei shut for the holiday, leaving Tokyo as the only live cash leg. The week ahead carries the FOMC minutes (Wednesday 30 December, 14:00 ET), consumer confidence (Tuesday) and a heavy Treasury supply calendar.

### Futures and the overnight setup

**There is no overnight print to read.** CME equity-index futures traded 17:00 CST the previous day to 12:00 CST (13:00 ET) for Christmas Eve and are then shut for the holiday week, reopening Sunday 18:00 ET. The TradingView futures scan carries an ES1! update_time stamped 18:53 ET — that is a feed stamp on the settlement, not a trade, so it is published here as the settlement and not as an overnight move.

| instrument | last (settlement) | vs prior settlement | session | vs cash close |
|---|---|---|---|---|
| ES1! (S&P 500) | 7,494.25 | +0.71% (prior settle 7,441.50) | 13:00 ET early close | flat, ~+0.03% |
| NQ1! (Nasdaq 100) | 28,272.50 | +0.46% | 13:00 ET early close | flat |
| YM1! (Dow) | 50,880.00 | +0.78% | 13:00 ET early close | flat |
| RTY1! (Russell 2000) | 2,719.50 | +0.38% | 13:00 ET early close | flat |
| ZN1! (10-year) | 105.92 | +0.03% | 13:00 ET early close | flat |
| CL1! (WTI) | 80.93 | -0.44% | 13:00 ET early close | n/a |
| GC1! (Gold) | 3,646.70 | +0.78% | 13:00 ET early close | n/a |

The cash-close comparison is derived, not quoted: the prior session's ES settlement sat 63.06 points above the S&P 500 cash close (7,441.50 vs 7,378.44), so the implied fair value at today's 7,430.93 cash close is ~7,494.0 — the 7,494.25 settlement is +0.03% against it. **The overnight extended the session's move by nothing.** Note that the bridge's own ES=F quote row is internally inconsistent (previous_close equals price, change 0.00%) and was not used; the figures above come from the dated `price_history` bar and the futures scan.

### Economic calendar

| when (ET) | Monday 28 December | rest of the week |
|---|---|---|
| 08:30 | Advance goods trade balance, November | Thu 31 Dec: initial jobless claims, EIA natural-gas inventories |
| 10:30 | Dallas Fed manufacturing business index, December | Wed 30 Dec: Chicago PMI, Baker Hughes rig count, EIA crude inventories |
| 13:00 | US Treasury sells $69B of 2-year notes and $70B of 5-year notes | Wed 30 Dec 14:00: FOMC minutes |
| — | — | Tue 29 Dec: consumer confidence, S&P/CaseShiller 20-city; Fri 1 Jan: markets closed |

Source: eOption weekly event calendar (27-31 December 2026) and Helious US calendar, both published 24 December. No payrolls, CPI or PPI release lands in the week.

### Earnings calendar

The vendors disagree on the count and on the names for Monday: Yahoo Finance lists 15 reporters (UXIN, RR, ENGN, DAVA, CURR, JOB, CLGN, CNTY, OPHI, CRMT, LNAI, KPTI, CYTOD, YRD, RENB) and ATLAS lists 8 (AIV, ENGN, GDEV, CBAT, CURR, GDC, IPST, MSS). **The roster published here is the intersection of the two sources: ENGN (enGene Therapeutics, before the open, EPS estimate -0.53) and CURR (Currenc Group, before the open).** The single-source names are carried here for completeness but are not treated as confirmed: Yahoo only — UXIN, RR, DAVA, JOB, CLGN, CNTY, OPHI, CRMT, LNAI, KPTI, CYTOD, YRD, RENB; ATLAS only — AIV, GDEV, CBAT, GDC, IPST, MSS. None of the eight watchlist names reports on Monday.

### News to watch for the top movers

- **AON** -7.36% after hours with no company report and no sourced announcement. The last company-sourced items are 8 December (2026 guidance update after the USI acquisition) and 21 December (AI posing harder-to-predict risks for insurers); Wells Fargo downgraded to Equalweight on 19 November. The gap is unexplained in anything I could read.
- **KKR** -5.44% on the scanner's 22:30 ET snapshot, against a 17 December pre-announcement of record quarterly Total Investing Earnings above $2.75B for Q4 2026. Another vendor quotes +0.84% ($94.98) stamped 16:55 ET — the disagreement is disclosed in Source health, and the scanner is the source of record.
- **USAR** +4.73% on the day and +5.66% after hours, with **MP** +3.69% and +3.47% after hours: the rare-earth and AI-supply names traded as one bet on Beijing's leverage, and the six-month truce extension eased export-ban fears. Reuters also flags Beijing weighing retaliation against new US legislation restricting China's access to advanced AI chips, with the truce running only to 10 July 2027.
- **IEX** -6.12% after hours with no report and no sourced catalyst (next scheduled report 3 February 2027).

### Tomorrow's three things to watch

- **NVDA** — 141.83 prior close, gap-fill 141.83, after-hours 140.86 — Beijing's retaliation calculus against the new US restrictions on advanced AI-chip access is the catalyst; the semiconductor sector closed -0.90% while everything else rose, so Monday's open is the first live test of that trade.
- **AON** — 304.61 after-hours print, 328.80 gap-fill — no company report and no sourced news behind the 7.4% drop; Monday's open is what resolves whether that was a print or an information event.
- **ENGN** — 1.85 close — reports before the open on Monday with an EPS estimate of -0.53; it is the one Monday reporter both calendars agree on.

## Day's tape

### Market read

| metric | value | basis |
|---|---|---|
| advancers | 3,275 | names closing higher |
| decliners | 1,254 | names closing lower |
| unchanged | 222 | names closing flat |
| median_name_move_pct | +0.60 | median % move of the 4,751 priced names in the universe |
| cap_weight_penalty_bp | -4 | SPY +0.788% minus RSP +0.828% (bridge price_history) |
| liquid_adv_dec_ratio | 3.66 | 1,373 advancers : 375 decliners among 1,773 names with market cap at or above $2B |

Universe: cron #20's `us-eod/2026-12-24.csv`, 4,857 names, 4,751 priced, one population throughout. The negative penalty means the equal-weight index outperformed the cap-weighted index by 4bp — a broad, participation-led session, not a mega-cap squeeze. The counts are for the shortened 13:00 ET session and are not comparable with a full day's breadth.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-18 | +1.147 | +1.162 | -1 |
| 2026-12-21 | +0.562 | -0.116 | +68 |
| 2026-12-22 | -0.380 | -0.126 | -25 |
| 2026-12-23 | +0.788 | +0.718 | +7 |
| 2026-12-24 | +0.788 | +0.828 | -4 |

Both legs from one bridge `price_history` call (SPY, RSP, 2026-12-10 to 2026-12-24). The penalty has been oscillating around zero all week — no persistent leadership tilt in either direction.

### Index, ETF and volatility levels

| instrument | close | day % | note |
|---|---|---|---|
| S&P 500 (^GSPC) | 7,430.93 | +0.71 | 13:00 ET early close, range 7,393.87-7,436.59 |
| Nasdaq Composite (^IXIC) | 25,187.15 | +0.63 | range 25,108.72-25,258.41 |
| Dow Jones (^DJI) | 50,539.15 | +0.86 | range 50,223.47-50,554.51 |
| Russell 2000 (^RUT) | 2,701.40 | +0.47 | range 2,693.39-2,709.37 |
| Nasdaq 100 (^NDX) | 28,003.51 | +0.50 | |
| Philadelphia semis (^SOX) | 9,743.25 | -0.90 | the one index in the red |
| SPY | 740.23 | +0.79 | |
| QQQ | 680.84 | +0.53 | |
| IWM | 268.07 | +0.49 | |
| DIA | 504.53 | +0.87 | |
| RSP | 217.85 | +0.83 | equal weight beat SPY |
| SMH | 448.65 | -0.67 | |
| GLD | 332.44 | +0.34 | |
| TLT | 79.67 | -0.28 | |
| VIX | 14.82 | -5.49 | read from dated history, cross-checked to CBOE |
| VXN | 20.14 | -4.41 | read from dated history, cross-checked to CBOE |

Put/call ratio (CBOE daily statistics, session stamped 2026-12-24): **total 0.61** (5,585,591 calls / 3,412,085 puts), index 0.74, equity 0.44, ETP 0.58, SPX+SPXW+SPXO 0.82 — all from the same payload, all consistent with the total. This is the shortened session's ratio and is not comparable with a full day's. The volume indices were read from the dated `price_history` rows rather than the quote rows, and both agree with CBOE's own dated close files to the cent (VIX 14.82, VXN 20.14).

### Cross-asset

| instrument | last | day % | session note |
|---|---|---|---|
| US 10-year yield (^TNX) | 5.028% | 0.00% | unchanged on the day |
| Dollar index (DX-Y.NYB) | 106.06 | -0.29% | |
| WTI crude (CL=F) | 80.93 | -0.44% | |
| Gold future (GC=F) | 3,646.70 | +0.78% | GLD ETF closed +0.34% — see Source health |
| Bitcoin | 49,251.76 | +0.12% | live, 22:34 ET |
| FTSE 100 | 10,938.00 | +0.28% | 24 December close (London shut early) |
| DAX | 26,305.62 | +1.41% | **23 December** close — Xetra was shut on 24 December |
| Shanghai Composite | 3,583.72 | +0.14% | 24 December close; the live Friday print was 3,575.84 (-0.22%) |

### Day's movers

Session leaders, all from the universe file (they sit below the after-hours screen's $1B cap floor, so their after-hours prints are in Source health):

| ticker | name | day % | close | volume | rel. volume |
|---|---|---|---|---|---|
| SGLY | Compower Ltd | +126.70 | 4.24 | 32,865,269 | 1126x |
| CLRB | Cellectar Biosciences | +105.70 | 1.20 | 148,112,232 | 114.8x |
| XIFR | XPLR Infrastructure | +95.64 | 10.78 | 27,152,214 | 11.5x |
| TEAD | Teads Holding | +70.33 | 0.1831 | 333,255,471 | 793.5x |
| FBLG | FibroBiologics | +58.00 | 0.0316 | 1,002,427,079 | 35.4x |
| NUCL | Eagle Nuclear Energy | +48.12 | 3.54 | 8,006,372 | 20.7x |
| REBN | Reborn Coffee | +47.61 | 1.02 | 513,301 | 15.1x |
| RGP | Resources Connection | +42.08 | 2.87 | 11,565,816 | 20.1x |

| ticker | name | day % | close |
|---|---|---|---|
| MIRA | Mira Pharmaceuticals | -38.63 | 0.051 |
| ATER | Aterian | -31.85 | 2.29 |
| AUC | ATIF Holdings | -26.64 | 1.79 |
| YHGJ | Yunhong Green CTI | -24.28 | 2.09 |
| BLIN | Bridgeline Digital | -23.62 | 0.4518 |
| CJMB | Callan Jmb | -20.35 | 0.207 |
| CLRO | ClearOne | -19.67 | 4.37 |
| CDT | CDT Equity | -18.99 | 0.693 |
| WHLR | Wheeler Real Estate | -18.85 | 0.232 |
| SEGG | Sports Entertainment Gaming | -18.09 | 0.345 |

### Watchlist EOD review

| ticker | close | day % | day range | volume | rel. volume | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 345.70 | +0.96 | 342.60-345.80 | 12,884,293 | 0.29x | 345.53 (-0.04%) |
| MSFT | 466.60 | +1.39 | 462.60-466.80 | 7,223,103 | 0.26x | 465.20 (-0.31%) |
| NVDA | 141.80 | +0.71 | 139.90-143.60 | 115,038,005 | 0.34x | 140.86 (-0.68%) |
| GOOGL | 292.90 | +1.21 | 290.90-293.50 | 13,173,169 | 0.36x | 291.73 (-0.40%) |
| AMZN | 274.20 | +0.37 | 273.20-275.60 | 13,888,584 | 0.32x | 273.90 (-0.11%) |
| IWM | 268.07 | +0.49 | 266.73-268.88 | 8,416,226 | n/a | 268.10 (+0.01%) |
| GLD | 332.44 | +0.34 | 332.19-334.11 | 2,932,909 | n/a | 332.80 (+0.11%) |
| TLT | 79.67 | -0.28 | 79.67-79.87 | 15,262,663 | n/a | 79.75 (+0.10%) |

Relative volume of 0.26-0.36 against the 30-day average is the signature of the half-day, not of demand. The five equity names are priced from the universe file; the three ETFs are priced from the bridge (they are not in the equity universe). Alphabet and Microsoft led the watchlist into the close on the trade-pact extension; the whole complex faded a little in the after-hours book.

## Sector rotation

Cap-weighted sector return, one row per `cap_source_symbol` (share classes de-duplicated, CAP_CARRIED carrier rows dropped in favour of the primary listing, EX_DISTRIBUTION rows excluded, NO_CAP and NO_SECTOR rows excluded from the weighted columns), against the sector ETF:

| sector | cap-weighted % | median % | names | sector ETF | ETF % | gap |
|---|---|---|---|---|---|---|
| Communication Services | +1.15 | +0.91 | 153 | XLC | +1.21 | -0.06pp |
| Real Estate | +1.11 | +0.86 | 180 | XLRE | +1.19 | -0.08pp |
| Financials | +0.97 | +0.70 | 1,094 | XLF | +1.04 | -0.07pp |
| Industrials | +0.48 | +0.49 | 553 | XLI | +0.65 | -0.17pp |
| Materials | +0.48 | +0.38 | 156 | XLB | +0.85 | -0.37pp |
| Consumer Discretionary | +0.41 | +0.58 | 386 | XLY | +0.52 | -0.11pp |

Every sector was up; the cap-weighted column covers 4,256 priced names (of 4,751 priced, 116 rows carry no sector and 65 no cap, and unpriced rows are excluded). No gap exceeds 0.5pp, so no single constituent is carrying a sector's move — unlike the 6 November session, when one $1.8tn name added 1.82pp to Industrials. Materials is the only sector where the weighted and median reads disagree materially (XLB +0.85% vs a +0.38% median), which is the rare-earth and materials momentum inside a rising index.

Full ranking for the record: Communication Services +1.15, Real Estate +1.11, Financials +0.97, Utilities +0.89, Energy +0.88, Health Care +0.83, Consumer Staples +0.77, Information Technology +0.72, Industrials +0.48, Materials +0.48, Consumer Discretionary +0.41.

## After-hours movers

The contract screen: US stocks and funds above $1B market cap with more than 50,000 after-hours shares. Five gainers and five losers, ranked by absolute move; every row carries the full level set.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| GDYN | 15.37 | 16.29 | 16.29 | 15.25 | 59,193 | +5.96% | 6.74% | 15.37 |
| USAR | 6.095 | 6.44 | 6.50 | 6.08 | 4,997,195 | +5.66% | 6.89% | 6.095 |
| BHVN | 12.68 | 13.23 | 13.33 | 12.66 | 80,630 | +4.33% | 5.28% | 12.68 |
| UUUU | 6.75 | 7.00 | 7.00 | 6.68 | 701,352 | +3.70% | 4.74% | 6.75 |
| KBR | 36.33 | 37.67 | 37.67 | 36.33 | 85,877 | +3.69% | 3.69% | 36.33 |
| AON | 328.80 | 304.61 | 328.80 | 304.61 | 59,943 | -7.36% | 7.36% | 328.80 |
| KKR | 94.18 | 89.06 | 94.27 | 89.06 | 267,777 | -5.44% | 5.53% | 94.18 |
| WPC | 66.32 | 63.72 | 66.32 | 63.72 | 78,344 | -3.92% | 3.92% | 66.32 |
| INIO | 15.97 | 15.35 | 16.15 | 15.35 | 414,845 | -3.88% | 5.01% | 15.97 |
| ARQT | 33.67 | 32.41 | 33.67 | 32.41 | 61,134 | -3.73% | 3.73% | 33.67 |

Every row passes the identity check `(ah_last - prior_close) / prior_close = gap_pct` and every venue is a major US exchange (NASDAQ, NYSE, AMEX); over-the-counter lines were excluded from the screen, and no print above +3% was published without the primary-listing check. `gap_fill_level` is the prior close where the 16:00 close traded through in the after-hours session, otherwise the after-hours midpoint. This is the scanner's snapshot as of the fire, not a settled tape.

The table is not the whole after-hours session: the screen's $1B cap floor hides the small-cap leaders. On the same screen without the floor, the top after-hours gainers were EHGO +14.24%, REBN +13.73%, SPRC +13.06%, INEO +10.49%, UK +8.78%, WTF +7.09%, OLMA +6.63% and ADBT +6.43%; the top losers were RETO -59.46%, RIME -42.71%, WNW -33.33%, BQ -30.30%, AXNX -24.54%, TAOP -23.07%, JDZG -22.73% and AXG -22.39%. The day's own leaders faded in the after-hours book: SGLY -13.21% to 3.68, CLRB -7.50% to 1.11, TEAD -4.32% to 0.1752, XIFR -0.19% to 10.76.

## After-hours earnings reactions

**No S&P 500 company reported after the close on 24 December**, so the after-hours tape is not earnings-driven — the moves below are reactions to something else, or to nothing that could be sourced.

| ticker | after-hours print | what is known |
|---|---|---|
| AON | -7.36% to 304.61 | no report, no announcement; last company news 21 December, last rating change a Wells Fargo downgrade to Equalweight on 19 November |
| IEX | -6.12% to 217.26 | no report; next scheduled report 3 February 2027 |
| KKR | -5.44% to 89.06 (scanner) | pre-announced on 17 December that Q4 2026 Total Investing Earnings will exceed $2.75B, a quarterly record; no filing tonight |
| CSGP | +2.43% to 32.94 | the only S&P 500 gainer of 2% or more, in thin trade |
| STLD | -2.00% to 218.31 | no report |

The KKR print is the one to treat carefully: the scanner's 22:30 ET snapshot says 89.06 (-5.44%) after trading as high as 94.27, while another vendor quotes 94.98 (+0.84%) stamped 16:55 ET. The scanner is the source of record for this brief; the disagreement is disclosed rather than blended. Either way, the after-hours tape of 24 December was not an earnings tape, and the two largest S&P 500 drops (AON, IEX) carry no sourced reason.

## Open research queue

1. **Is the six-month China truce extension a durable change for the rare-earth and AI-supply complex, or another six-month catalyst?** USAR (+4.73%, +5.66% after hours), MP (+3.69%, +3.47% after hours) and the whole complex traded as one bet on Beijing's leverage, and the pact itself runs only to 10 July 2027. Why it matters: a recurring catalyst means the trade has a calendar, and the AI-chip legislation in front of Congress gives Beijing a second lever. What would resolve it: Beijing's formal rare-earth export licensing decisions and the text of the US legislation restricting advanced AI-chip access.
2. **What did the market know about AON at 16:30 ET on 24 December?** A 7.36% after-hours drop with no report, no announcement and no sourced article is either an information event I cannot see or a thin-book print (only 59,943 shares traded). Why it matters: AON is a $69bn insurance broker whose multiple has already been pressured by the USI acquisition leverage story (Fitch BBB+ on negative watch). What would resolve it: Aon's investor-relations release page and any sell-side note published on 24 December.
3. **Was the late KKR collapse real?** The scanner shows 89.06 at 22:30 ET after a 94.27 high; another vendor shows 94.98 at 16:55 ET. Why it matters: if the alternative-asset complex genuinely broke lower in the late session, Monday's open gap is a live question for the Financials complex; if it is a data artefact, the whole after-hours read of Financials is wrong. What would resolve it: a third vendor's after-hours print with a timestamp, and the KKR tape around 16:30-17:00 ET.

## Source health

| source | query / URL | status |
|---|---|---|
| bridge market-recap get_quotes | ^GSPC,^IXIC,^DJI,^RUT,^VIX,^VXN,^NDX,^SOX,SPY,QQQ,IWM,DIA,RSP,SMH,GLD,TLT,ES=F,NQ=F,YM=F,RTY=F,ZN=F,CL=F,GC=F,BTC-USD,XLC..XLY,^N225,^KS11,^HSI,^TNX,DX-Y.NYB,ENGN,CURR,AIV,GDEV,CBAT | ok — 2026-12-24 session; the futures rows are internally inconsistent (previous_close equals price) and were not used for the setup |
| bridge market-recap price_history | SPY,RSP,^VIX,^VXN,ES=F,^TNX,DX-Y.NYB,CL=F,GC=F,^FTSE,^GDAXI,000001.SS, 2026-12-10 to 2026-12-24 | ok — dated rows used for the cap-weight history, the volatility indices and the cross-asset table |
| TradingView scanner (america/scan) | after-hours screen, cap > $1B, postmarket volume > 50k, both sort directions | ok — 200 rows of 1,429 for the contract screen; the no-cap-floor screen returned 100 rows of 1,817 |
| TradingView scanner (futures/scan) | ES1!, NQ1!, YM1!, RTY1!, GC1!, CL1! | ok but indicative — update_time is a feed stamp, not a trade |
| cron #20 us-eod/2026-12-24.csv | karizaco/minimax-cloud-outputs, us-eod/2026-12-24.csv | ok — 4,857 rows, 4,751 priced; present on the outputs repo at the fire, so no universe substitution was needed |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily/ | ok — selectedDate 2026-12-24, prevTradingDay 2026-12-24, payload read directly |
| CBOE dated close files | cdn.cboe.com VIX_History.csv, VXN_History.csv | ok — VIX 14.82 and VXN 20.14 agree to the cent |
| watchlist.yaml | karizaco/minimax-cloud-outputs, refs/watchlist.yaml | ok — 8 names |
| web_search | earnings and economic calendars, AON/KKR/USAR/GDYN catalysts, CME holiday hours | ok |
| MCP availability probe | probe_mcp.py | catalog_ok total=178 finance_tools=0 — no financial MCP is registered on this runtime, so the bridge is the finance path; the absent mcp__ tools are not an error |

Two data caveats worth naming: **GLD** closed +0.34% while the December gold future settled +0.78% — a thin ETF after-hours book repricing lazily against a continuously traded future, so the future is the overnight signal and the ETF is the session leg; and the **Kospi and Hang Seng** prints are prior-session values (Seoul and Hong Kong were shut for the Christmas holiday), so the Asia leg of the overnight is Tokyo only, stamped at 21:35 ET.

## Method notes

- The session was a **Christmas-Eve half-day**: NYSE and Nasdaq closed at 13:00 ET, and Friday 25 December is closed for Christmas, so the next cash session is Monday 28 December. Volume, breadth counts and the put/call ratio all carry that shortened-session caveat and are not comparable with a full session.
- Breadth metrics use one population — cron #20's universe file — for advancers, decliners, unchanged, median_name_move_pct and liquid_adv_dec_ratio (liquid floor: market cap at or above $2B, 1,773 names). The cap-weight penalty comes from the bridge's price_history for SPY and RSP.
- Sector weighting: one row per cap_source_symbol, CAP_CARRIED carrier rows replaced by the primary listing, EX_DISTRIBUTION rows dropped, NO_CAP rows excluded from the weighted columns and the denominator, NO_SECTOR excluded from the ranking. Every published cap-weighted sector return was range-checked inside +/-20%; the largest is +1.15%.
- Volatility indices were read from dated history rows and cross-checked against CBOE's dated close files, not from the quote rows.
- The after-hours table is the TradingView scanner's snapshot at the fire (about 22:35 ET); the tape keeps moving after that, and the `gap_fill_level` rule is applied as specified (prior close where the close traded through, otherwise the after-hours midpoint).
- This fire was not a delayed replay: the scheduled instant and the artifact date are the same session.
