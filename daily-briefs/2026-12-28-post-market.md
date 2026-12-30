---
date: 2026-12-28
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:50
session: 479065687118008
scheduled_at_ms: 1798515000742
status: degraded
run_status: on_time
session_close_et: "16:00"
source: bridge market-recap (Yahoo-sourced) + TradingView scanner + cron #20 us-eod/2026-12-28.csv + CBOE dated close files + web_search
primary_source: bridge market-recap get_quotes / price_history
universe: cron #20 us-eod/2026-12-28.csv - 4,862 names, 4,852 priced
degraded_sources: 1
---

# Post-market brief — Monday, 28 December 2026

**DEGRADED 1 · US post-market brief · no S&P 500 earnings after the bell, CBOE page blocked**

- **Since the 24 December brief:** the after-hours screen is a clean sheet. New on the gainer side: HROW, AVAH, IONQ, GENB, IQMX. New on the loser side: FOUR, VERX, YMM, TARS, ACCV. Dropped off entirely: GDYN, USAR, BHVN, UUUU, KBR, AON, KKR, WPC, INIO, ARQT.
- **The one number:** liquid_adv_dec_ratio 0.90 — more liquid names fell than rose, behind an index that fell only 0.16%.
- **The deviation:** no S&P 500 company reported after the close, so tonight's after-hours tape is index-inclusion flow rather than earnings flow; and Cboe's daily-statistics page returned HTTP 403 from this egress.
- **Where the detail is:** every table is in this file — the cap-weight penalty over five sessions, the after-hours level set for ten names, the sector ranking with its ETF cross-check.

## TL;DR

Wall Street gave back two days of gains on a US strike on Cuba's drone and missile programme and a tightening chip-export standoff, but the index damage was shallow and the damage underneath was wider: the S&P 500 closed -0.16% at 7,418.97 with **1,969 advancers** against **2,614 decliners** and 269 unchanged, **median_name_move_pct -0.14**, **cap_weight_penalty_bp -16** (SPY -0.223% versus RSP -0.060%) and **liquid_adv_dec_ratio 0.90** — the equal-weight index lost less than the cap-weighted one while more liquid names fell than rose. Mega-cap tech did the work (GOOGL -0.94%, MSFT -0.62%, AAPL -0.55%) and the cruise lines took the Cuba headline (NCLH -2.98%, RCL -2.30%, CCL -1.93%), while the semiconductor index actually closed higher at +0.84% after Nvidia's 2.9% intraday drop was bought back — the quantum complex was hit hardest on the day (QNT -7.28%, IONQ -4.67%) and then reversed after hours. Volatility spiked and gave most of it back (VIX 15.43, +4.12% after a 17.29 intraday high; VXN 21.02, +4.37%); put/call 0.85. No S&P 500 company reported after the close, so tonight's after-hours tape is index-inclusion flow (IONQ +6.02%, AVAH +6.17%) rather than earnings flow, and the futures overnight is flat while crude rallies 1.18%.

## Tomorrow's setup — Tuesday, 29 December 2026

A thin holiday week: no payrolls, no CPI, no PPI, and no S&P 500 reporters. The session's real events are the 10:00 ET consumer-confidence print, the 13:00 ET seven-year note auction, and Wednesday's FOMC minutes. Europe is on Boxing Day holiday today (London closed; Xetra open and +0.57%).

### Futures and the overnight setup

CME equity-index futures are trading and the prints are fresh — stamped 22:21 ET, nine minutes before the fire — so this is a live overnight, not a settlement reprint. The read is that the overnight extended nothing on the equity index: ES 7,482.25 is 0.00% against the cash-close-implied fair value of 7,482.29, and the same is true of the Dow and the Russell. What did move was crude, up 1.18% overnight after a 1.29% drop on the day, and gold, up 0.47%.

| instrument | overnight last | vs today's settle | today's settle vs prior settle | vs cash close (basis-adjusted) | stamped |
|---|---|---|---|---|---|
| ES=F (S&P 500) | 7,482.25 | +0.03% | -0.19% | ~flat (implied fair value 7,482.29) | 22:21 ET |
| NQ=F (Nasdaq 100) | 28,229.75 | +0.16% | -0.31% | +0.13% (implied 28,193.63) | 22:21 ET |
| YM=F (Dow) | 50,825.00 | -0.03% | -0.08% | ~flat (implied 50,822.77) | 22:21 ET |
| RTY=F (Russell 2000) | 2,710.70 | -0.05% | -0.28% | ~flat (implied 2,710.29) | 22:21 ET |
| ZN=F (10-year) | 105.75 | -0.10% | -0.03% | n/a (yield 5.036%, +0.8bp on the day) | 22:21 ET |
| CL=F (WTI) | 80.83 | +1.18% | -1.29% | n/a | 22:21 ET |
| GC=F (gold) | 3,619.90 | +0.47% | -1.20% | n/a | 22:21 ET |

The cash-close comparison is derived, not quoted: the prior session's ES settlement sat 63.32 points above the S&P 500 cash close (7,494.25 versus 7,430.93), so the implied fair value at today's 7,418.97 close is 7,482.29 and the 7,482.25 overnight print is 0.00% against it. **The overnight extended the session's move by nothing.** The same arithmetic on the Dow (basis 340.85) and the Russell (basis 18.10) gives the same answer, and the Nasdaq is the only equity index with a small overnight bid (+0.13%).

The Asia cash leg is the reason the futures are not lower. Tokyo is +1.03% at 60,563.83 (stamped 21:35 ET), Seoul +1.51% at 5,216.88 (22:11 ET), Hong Kong +1.06% at 22,620.31 (22:16 ET) and Shanghai +0.39% at 3,567.37 (22:16 ET) — Asia is buying back Monday's selloff, having read the same Cuba and chip headlines. Crude's +1.18% overnight is the one overnight that carries a fresh catalyst rather than a rebound: WTI settled at 79.89, -1.29%, after the strike headlines spiked it and then faded.

### Economic calendar

| when (ET) | Tuesday 29 December | rest of the week |
|---|---|---|
| 09:00 | Case-Shiller home prices, October 2026 | Wed 30 Dec: Chicago PMI, Baker Hughes rig count, EIA crude inventories, FOMC minutes (14:00 ET, from the 8-9 December meeting) |
| 10:00 | Consumer confidence (Conference Board), December 2026 | Thu 31 Dec: initial jobless claims, EIA natural-gas inventories |
| 13:00 | US Treasury sells $35B of 7-year notes | Fri 1 Jan: US equity markets closed |

Sources: Macro Bullseye's 29 December calendar (three releases) and the Federal Reserve's own FOMC calendar for the 30 December minutes date; the Thursday claims and the Friday closure are carried from the week-ahead calendar published in the 24 December brief. The 7-year auction size is the scheduled one-off ahead of the 31 December settlement. No payrolls, CPI or PPI release lands this week.

### Earnings calendar

The vendors disagree on both the count and the names for Tuesday, so the roster published here is the intersection of two or more sources: **AVXL** (Anavex Life Sciences), reporting after the close with an EPS estimate of -0.11 — carried by Yahoo's calendar, Investing.com and the Earnings Whispers roster. Yahoo alone lists 14 reporters for the day, including UXIN, ENGN, CURR and CYTOD before the open; Investing.com and Earnings Whispers both show no before-the-open reporters on Tuesday, and ENGN's date differs between Yahoo's 28 and 29 December pages, so none of the single-source names is treated as confirmed. None of the eight watchlist names reports on Tuesday. The tape to watch is therefore not the earnings tape but the index tape: S&P Dow Jones Indices added Axiom Solutions to the S&P 500 and IONQ to the S&P MidCap 400 (effective 4 January) and named AVAH as the S&P SmallCap 600 addition (effective 5 January), which is what the after-hours prints are trading.

### News to watch for the top movers

- **USAR** +13.13% to 6.895 — a fifth straight up day on Beijing weighing broad rare-earth export restrictions; the ex-China rare-earths complex is the trade, and licensing decisions are the tell.
- **MRNA** -6.42% to 234.80 — profit-taking, not news: no filing, downgrade or company announcement broke on Monday, and Piper Sandler reiterated Overweight with a $305 target on cancer-vaccine potential.
- **XRX** +35.11% to 1.77 — AI-cyberattack fears pushing companies back to paper records, plus short covering on a high short-interest base; it added +17.51% after hours to 2.08.
- **BFLY** -11.80% to 5.01 — insider selling (215,587 shares at about $6.50 and a second tranche) rather than an operating event.
- **IONQ** -4.67% on the day, then +6.02% after hours — the day sold the quantum complex on the chip-export standoff and the after-hours tape bought the index inclusion; the two moves are the same story told in two sessions.

### Tomorrow's three things to watch

- **AVXL** — 0.741 close — reports after the close on Tuesday with an EPS estimate of -0.11; the one reporter the calendars agree on, so the print lands in a thin tape with no other scheduled binary event.
- **IONQ** — 31.35 after-hours print, 29.57 prior close — joins the S&P MidCap 400 on 4 January in place of Equitable Holdings; index funds must own it by the open, so today's 6% after-hours move is a dated flow, not a re-rating.
- **NCLH** — 17.90 close — the cruise lines took the Cuba strike hardest on Monday (-2.98% against a -0.16% index) and crude is up 1.18% overnight; Caribbean travel demand into Tuesday's 10:00 ET confidence print is the test.

## Day's tape

### Market read

| metric | value | basis |
|---|---|---|
| advancers | 1,969 | names closing higher |
| decliners | 2,614 | names closing lower |
| unchanged | 269 | names closing flat |
| median_name_move_pct | -0.14 | median % move of the 4,852 priced names in the universe |
| cap_weight_penalty_bp | -16 | SPY -0.223% minus RSP -0.060% (bridge price_history) |
| liquid_adv_dec_ratio | 0.90 | 810 advancers : 901 decliners among 1,765 names with market cap at or above $2B |

Universe: cron #20's `us-eod/2026-12-28.csv`, 4,862 names, 4,852 priced, one population throughout. The negative penalty means the equal-weight index outperformed the cap-weighted one by 16bp — a mega-cap-led weakness on the day (Alphabet, Microsoft, Apple) rather than a broad one, while the median name still fell. The liquid ratio below 1.0 says the decline was broader than the index level suggests: 810 liquid names up against 901 down. Counts are for a full 16:00 ET session and are comparable with the 24 December session only in construction, not in volume.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-21 | +0.562 | -0.116 | +68 |
| 2026-12-22 | -0.380 | -0.126 | -25 |
| 2026-12-23 | +0.788 | +0.718 | +7 |
| 2026-12-24 | +0.788 | +0.828 | -4 |
| 2026-12-28 | -0.223 | -0.060 | -16 |

Both legs from one bridge `price_history` call (SPY, RSP, 2026-12-14 to 2026-12-28). The penalty has flipped sign three times in five sessions — +68, -25, +7, -4, -16 — so there is no persistent leadership tilt in either direction; Monday's -16bp is the same oscillation, not a new regime.

### Index, ETF and volatility levels

| instrument | close | day % | note |
|---|---|---|---|
| S&P 500 (^GSPC) | 7,418.97 | -0.16 | range 7,379.10-7,422.55; -11.96 points |
| Nasdaq Composite (^IXIC) | 25,090.63 | -0.38 | range 24,879.40-25,107.08 |
| Dow Jones (^DJI) | 50,481.92 | -0.11 | range 50,309.73-50,549.64 |
| Russell 2000 (^RUT) | 2,692.19 | -0.34 | range 2,686.80-2,701.61 |
| Nasdaq 100 (^NDX) | 27,924.64 | -0.28 | |
| Philadelphia semis (^SOX) | 9,825.07 | +0.84 | the index up while the Nasdaq was down |
| SPY | 738.58 | -0.22 | |
| QQQ | 678.67 | -0.32 | |
| IWM | 267.21 | -0.32 | |
| DIA | 504.08 | -0.09 | |
| RSP | 217.72 | -0.06 | equal weight beat SPY by 16bp |
| SMH | 451.88 | +0.72 | |
| GLD | 329.02 | -1.03 | see Source health on the gold future |
| TLT | 79.67 | 0.00 | |
| VIX | 15.43 | +4.12 | read from dated history, cross-checked to CBOE; intraday high 17.29 |
| VXN | 21.02 | +4.37 | read from dated history, cross-checked to CBOE; intraday high 23.08 |

Put/call ratio: total **0.85** for the 28 December close (5.4M puts against 6.3M calls, 11.7M contracts), taken from a secondary republisher of Cboe's P/C ALL series because Cboe's own daily-statistics page returned HTTP 403 from this egress; no component split is published because none was available from a single dated payload. The volatility indices were read from the dated `price_history` rows rather than the quote rows, and both agree with Cboe's own dated close files to the cent (VIX 15.43, VXN 21.02). Both indices spiked intraday on the Cuba headline — the VIX high was 17.29 against a 15.43 close, the VXN high 23.08 against 21.02 — and gave most of it back into the close.

### Cross-asset

| instrument | last | day % | session note |
|---|---|---|---|
| US 10-year yield (^TNX) | 5.036% | +0.16 | +0.8bp on the day; the futures leg fell 0.10% overnight |
| Dollar index (DX-Y.NYB) | 106.444 | +0.04 | overnight; the 28 December close was 106.40, +0.32% |
| WTI crude (CL=F) | 80.83 | +1.18 | overnight, above the 79.89 settle; the session settled -1.29% |
| Gold future (GC=F) | 3,619.90 | +0.47 | overnight, above the 3,603.10 settle; the session settled -1.20% |
| Bitcoin | 48,941.25 | -0.05 | live, 22:31 ET |
| FTSE 100 | 10,938.00 | — | 24 December close — London was closed for the Christmas and Boxing Day holidays |
| DAX | 26,454.58 | +0.57 | 28 December close (Xetra was open) |
| Shanghai Composite | 3,567.37 | +0.39 | live, 22:16 ET |
| Nikkei 225 | 60,563.83 | +1.03 | live, 21:35 ET |
| Kospi | 5,216.88 | +1.51 | live, 22:11 ET |
| Hang Seng | 22,620.31 | +1.06 | live, 22:16 ET |

### Day's movers

Liquid names (market cap at or above $1B) from the universe file, ranked by day's move:

| ticker | name | day % | close | volume | rel. volume |
|---|---|---|---|---|---|
| USAR | USA Rare Earth | +13.13 | 6.895 | 142,295,921 | 4.83x |
| WHR | Whirlpool | +6.90 | 22.61 | 4,267,754 | 0.93x |
| YOU | Clear Secure | +6.54 | 58.12 | 2,025,822 | 1.15x |
| ANGX | Angel Studios | +5.85 | 5.43 | 2,252,179 | 0.76x |
| TSHA | Taysha Gene Therapies | +5.81 | 4.19 | 442,588 | 1.26x |
| UUUU | Energy Fuels | +5.78 | 7.14 | 24,763,739 | 2.00x |
| CIFR | Cipher Mining | +5.66 | 7.28 | 36,824,714 | 0.78x |
| BOOT | Boot Barn | +5.60 | 133.80 | 1,056,264 | 1.60x |
| IONQ | IonQ | -4.67 | 29.57 | 19,404,500 | 0.67x |
| QNT | Quantinuum | -7.28 | 59.36 | 2,672,959 | 0.73x |
| MRNA | Moderna | -6.42 | 234.80 | 8,638,444 | 0.89x |
| AGLT | Agility Robotics | -11.20 | 15.86 | 6,849,355 | 1.41x |
| DAVE | Dave Inc | -6.60 | 222.30 | 261,988 | 0.90x |
| BFLY | Butterfly Network | -11.80 | 5.01 | 7,692,904 | 1.92x |
| NCLH | Norwegian Cruise Line | -2.98 | 17.90 | 20,523,097 | 1.34x |
| RCL | Royal Caribbean | -2.30 | 302.33 | 2,039,268 | n/a |
| CCL | Carnival | -1.93 | 29.92 | 15,451,086 | n/a |

Below the $1B floor the day's extremes are much larger and are micro-cap events: FFR +48.19% to 1.06, BODI +47.58% to 2.90, SNWV +42.27% to 1.38, GVAI +37.67% to 6.14, XRX +35.11% to 1.77, RFL +32.47% to 1.17 on the loser side DAIC -55.18%, ATER -41.27%, RIME -36.27%, SRFM -31.74%, ALZN -31.07%.

### Watchlist EOD review

| ticker | close | day % | day range | volume | rel. volume | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 343.76 | -0.55 | 342.70-348.00 | 19,933,428 | 0.45x | 343.55 (-0.06%) |
| MSFT | 463.73 | -0.62 | 461.60-467.10 | 10,350,835 | 0.38x | 464.26 (+0.11%) |
| NVDA | 141.85 | +0.01 | 137.70-142.30 | 135,326,319 | 0.41x | 141.81 (-0.03%) |
| GOOGL | 290.16 | -0.92 | 287.10-291.10 | 15,844,230 | 0.44x | 290.13 (-0.01%) |
| AMZN | 274.04 | -0.07 | 271.90-275.00 | 18,353,685 | 0.43x | 273.99 (-0.02%) |
| IWM | 267.21 | -0.32 | 266.60-268.25 | 12,809,769 | n/a | 267.20 (flat) |
| GLD | 329.02 | -1.03 | 328.05-329.51 | 5,816,023 | n/a | 329.90 (+0.27%) |
| TLT | 79.67 | 0.00 | 79.49-79.88 | 21,277,464 | n/a | 79.75 (+0.10%) |

Relative volume of 0.38-0.45 against the 30-day average is the post-holiday signature of a thin session, not of demand. Nvidia's 137.70 intraday low against a 141.85 close is the day's clearest reversal: the chip-export standoff hit the semis hard at the open and the sector recovered into the close. The five megacaps are priced from the universe file and the three ETFs from the bridge (they are not in the equity universe).

## Sector rotation

Cap-weighted sector return, one row per `cap_source_symbol` (share classes de-duplicated, CAP_CARRIED carrier rows replaced by the primary listing, EX_DISTRIBUTION rows excluded, NO_CAP and NO_SECTOR rows excluded from the weighted columns and the denominator), against the sector ETF:

| sector | cap-weighted % | median % | names | sector ETF | ETF % | gap |
|---|---|---|---|---|---|---|
| Energy | +0.374 | -0.148 | 182 | XLE | +0.35 | +0.02pp |
| Materials | +0.183 | +0.170 | 158 | XLB | +0.28 | -0.10pp |
| Consumer Staples | +0.096 | -0.284 | 146 | XLP | +0.31 | -0.21pp |
| Information Technology | -0.263 | -0.407 | 507 | XLK | -0.13 | -0.13pp |
| Consumer Discretionary | -0.437 | -0.065 | 386 | XLY | -0.42 | -0.02pp |
| Communication Services | -0.893 | -1.182 | 151 | XLC | -0.87 | -0.02pp |

Full ranking for the record: Energy +0.374, Materials +0.183, Consumer Staples +0.096, Real Estate +0.059, Industrials -0.129, Utilities -0.158, Financials -0.166, Health Care -0.204, Information Technology -0.263, Consumer Discretionary -0.437, Communication Services -0.893.

No gap exceeds 0.5pp, so no single constituent is carrying a sector's move. The interesting splits are inside the columns rather than between them: Energy's cap-weighted +0.374% sits against a median of -0.148%, because ExxonMobil (+0.75%), Chevron (+1.67%) and ConocoPhillips (+1.03%) carried a sector whose median name fell — the oil majors took the Cuba supply premium while the rest of the sector did not. Consumer Staples shows the same shape with a -0.284% median against a positive cap-weighted return, and Health Care is -0.204% cap-weighted with a -1.071% median (Moderna -6.42% and Butterfly Network -11.80% against flat-to-up Eli Lilly, Johnson & Johnson and UnitedHealth). The cap-weighted columns cover 4,363 priced names of the 4,852 priced, 327 rows carry no sector and 163 no cap, and every published cap-weighted return was range-checked inside +/-20%.

## After-hours movers

The contract screen: US stocks and funds above $1B market cap with more than 50,000 after-hours shares, 1,934 names in the screen. Five gainers and five losers by absolute move; every row carries the full level set.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| HROW | 36.92 | 39.26 | 39.26 | 36.92 | 54,824 | +6.34% | 6.34% | 36.92 |
| AVAH | 13.30 | 14.12 | 14.30 | 13.30 | 307,200 | +6.17% | 7.52% | 13.30 |
| IONQ | 29.57 | 31.3509 | 31.9493 | 29.4644 | 3,435,930 | +6.02% | 8.40% | 29.57 |
| GENB | 12.00 | 12.4693 | 12.4693 | 12.00 | 65,604 | +3.91% | 3.91% | 12.00 |
| IQMX | 12.73 | 13.20 | 13.20 | 12.57 | 103,784 | +3.69% | 4.95% | 12.73 |
| FOUR | 42.28 | 41.0957 | 42.30 | 41.0957 | 144,887 | -2.80% | 2.85% | 42.28 |
| VERX | 17.44 | 17.00 | 17.44 | 17.00 | 137,163 | -2.52% | 2.52% | 17.44 |
| YMM | 8.88 | 8.6628 | 8.88 | 8.6628 | 1,667,088 | -2.45% | 2.45% | 8.88 |
| TARS | 76.35 | 74.60 | 76.35 | 74.60 | 260,589 | -2.29% | 2.29% | 76.35 |
| ACCV | 14.56 | 14.27 | 14.56 | 14.27 | 194,234 | -1.99% | 1.99% | 14.56 |

Every row passes the identity check `(ah_last - prior_close) / prior_close = gap_pct`, and every venue is a major US exchange (NASDAQ, NYSE, AMEX) — no over-the-counter lines. The prior close of each published name was confirmed against the bridge's regular-session quote (HROW 36.92, AVAH 13.30, IONQ 29.57, GENB 12.00, IQMX 12.73), and every print above +3% was cross-checked against a second vendor. `gap_fill_level` is the prior close where the 16:00 close traded through in the after-hours session, otherwise the after-hours midpoint; on this screen every row traded through the close, so every fill level is the prior close. This is the scanner's snapshot as of about 22:35 ET, not a settled tape.

The table is not the whole after-hours session, and it is not the whole mega-cap after-hours session either. The screen's $1B cap floor hides the small-cap leaders: on the same screen without the floor the top gainers were AXG +33.74%, SNTI +26.28%, SLND +24.82%, XCH +19.95%, XRX +17.51%, GEMI +16.10%, TEAD +13.34%, JEM +13.09%, WHLR +12.80% and FOFO +11.68%; the top losers were FBLG -39.15%, NWTG -19.33%, DUO -19.21%, BGL -18.63%, ZEO -14.27%, ABTS -14.05%, IPDN -10.55%, DAVI -10.42%, ATER -9.29% and IMCC -8.88%. And the scanner's extended-hours feed prints a flat single print at the close for several large names that other vendors show moving (Dover, KKR, Hubbell, PNC, Vulcan, J.B. Hunt and Hershey all read 0.00% here), so a reader should treat the table as the contract screen, not as the session's leaderboard.

## After-hours earnings reactions

**No S&P 500 company reported after the close on 28 December**, so tonight's after-hours tape is not an earnings tape. What it is, is index flow plus a couple of unsourced prints.

| ticker | after-hours print | what is known |
|---|---|---|
| IONQ | +6.02% to 31.35 | joins the S&P MidCap 400 before the 4 January open, replacing Equitable Holdings, which is being acquired by Corebridge Financial; index funds must own it by then, so the move is dated flow rather than a re-rating. The business did not change: Q3 gross margin 22.6% against 48.0% a year earlier |
| AVAH | +6.17% to 14.12 | the S&P SmallCap 600 addition effective 5 January, in place of Centerspace — a passive-flow story on a $2.9bn name |
| HROW | +6.34% to 39.26 | no company news, filing or announcement was found after the bell; the print is 54,824 shares with a 28.48 bid and a 51.20 offer on the screen, so the book is thin and wide. The last company release was the 7 December TRIESENCE cataract-surgery enrolment update |
| GENB | +3.91% to 12.47 | no filing or announcement behind it; Generate Biomedicines last spoke on 15 December, when it said it would present at the J.P. Morgan healthcare conference and that it had signed a Zealand Pharma collaboration on AI-engineered protein therapeutics |
| IQMX | +3.69% to 13.20 | IQM Quantum filed a 6-K on 28 December fixing its 2027 reporting dates (annual report and Q4 results on 24 March 2027, annual meeting 22 April) |
| FOUR | -2.80% to 41.10 | no report and no sourced announcement; Shift4's next scheduled result is later in the year |
| YMM | -2.45% to 8.66 | no sourced catalyst for the Full Truck Alliance ADR |
| TARS | -2.29% to 74.60 | no sourced catalyst for Tarsus Pharmaceuticals |

The HROW print is the one to treat carefully: it is the session's largest after-hours gain in the screen, it has no explanation I could read, and its quoted spread is 28.48 to 51.20. A third vendor (Perplexity Finance) had 38.89 at 19:39 ET against the scanner's 39.26 later, which is the same direction and a different minute — the scanner is the source of record for this table and the disagreement is disclosed rather than blended.

## Open research queue

1. **What did the market know about Harrow at 19:00 ET on 28 December?** A 6.34% after-hours gain on 54,824 shares, a quoted spread of 28.48 to 51.20, and no release, filing or announcement I could read. Why it matters: Harrow is a $1.4bn ophthalmic pharmaceutical company whose shares fell 2.84% on the day, so an unexplained +6% after a down day is either an information event I cannot see or a thin-book artefact — and the two readings point in opposite directions for the small-cap healthcare complex. What would resolve it: Harrow's investor-relations release page and any SEC filing after 22:00 ET, plus a second vendor's print with a timestamp.
2. **Is the Cuba strike a durable risk premium or a one-day headline?** Oil settled 1.29% lower on the strike headlines and then rallied 1.18% overnight; the cruise lines fell 2-3% on Monday; the equity index shrugged off both and Asia bought the dip. Why it matters: if the strike changes Caribbean travel demand or regional supply, the winners are the oil majors and the losers are the travel names — the opposite sign to what a risk-off reading would give, and the two sectors are pulling the tape in opposite directions. What would resolve it: whether WTI holds above the 79.89 settle and whether the cruise lines' Tuesday open holds the Monday lows (NCLH 17.47, RCL 296.27, CCL 29.33).
3. **Did the semiconductor complex's reversal on Monday hold?** SOX closed +0.84% after Nvidia traded 2.9% below its close intraday and the quantum names were hit hardest (QNT -7.28%, IONQ -4.67%), and IONQ then reversed +6.02% after hours on the index inclusion. Why it matters: if the chip-export standoff is a one-day scare, the quantum and semiconductor complex is a buy-the-dip sector again; if it is the start of a policy regime, the -4.67% day on IONQ was the correct price. What would resolve it: the text and timing of the US advanced-chip-access legislation, and whether the 2026-12-28 reversal holds into Tuesday's open.

## Source health

| source | query / URL | status |
|---|---|---|
| bridge market-recap get_quotes | 40 symbols: ^GSPC,^IXIC,^DJI,^RUT,^VIX,^VXN,^NDX,^SOX,SPY,QQQ,IWM,DIA,RSP,SMH,GLD,TLT,XLK..XLI,ES=F,NQ=F,YM=F,RTY=F,ZN=F,CL=F,GC=F,BTC-USD,^TNX,DX-Y.NYB,^N225,^KS11,^HSI, then AAPL,MSFT,NVDA,GOOGL,AMZN and the day movers | ok — 40 of 40 found; every index row carries the 28 December session date and every futures row is stamped 22:21 ET, so no stale settlement was published |
| bridge market-recap price_history | SPY,RSP,^VIX,^VXN,ES=F,NQ=F,YM=F,RTY=F,ZN=F,CL=F,GC=F,^TNX,DX-Y.NYB,^FTSE,^GDAXI,000001.SS,^N225,^KS11,^HSI, 2026-12-14 to 2026-12-28 | ok — dated rows used for the cap-weight history, the volatility indices, the futures settlements and the cross-asset table |
| TradingView scanner (america/scan) | after-hours screen, cap above $1B, postmarket volume above 50k, both sort directions; plus the same screen without the cap floor; plus a named pull for the watchlist and the day movers | ok — 200 rows of 1,934 for the contract screen (both directions), 100 rows of 2,524 for the no-floor screen; every published row passes the identity check and the venue check |
| cron #20 us-eod/2026-12-28.csv | karizaco/minimax-cloud-outputs, us-eod/2026-12-28.csv | ok — 4,862 rows, 4,852 priced; present on the outputs repo at the fire, so no universe substitution was needed |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily/ | failed — HTTP 403 (bot challenge) on four URL forms and on web_fetch; the put/call total was taken from a secondary republisher of the same Cboe series, so no component split is published |
| CBOE dated close files | cdn.cboe.com VIX_History.csv, VXN_History.csv | ok — 28 December closes of 15.43 and 21.02 agree with the bridge's dated rows to the cent |
| watchlist.yaml | karizaco/minimax-cloud-outputs, refs/watchlist.yaml | ok — 8 names |
| web_search | earnings and economic calendars, index changes, Cuba strike, HROW/HROW peers, IONQ and AVAH index flow, XRX and BFLY catalysts | ok |
| MCP availability probe | probe_mcp.py | catalog_ok total=178 finance_tools=0 — no financial MCP is registered on this runtime, so the bridge is the finance path; the absent mcp__ tools are not an error |

Two data caveats worth naming. **GLD** closed -1.03% while the December gold future settled -1.20% and the same future trades +0.47% overnight against the ETF's +0.27% after-hours print — a thin ETF book repricing lazily against a continuously traded future, so the future is the overnight signal and the ETF is the session leg. And the **FTSE** row is the 24 December close because London was closed for the Christmas and Boxing Day holidays: the LSE business-days calendar lists Thursday 24 December as the Christmas closure and Monday 28 December as the substitute Boxing Day closure, and the bridge's FTSE row carries that 24 December date. That is a holiday, not a stale feed.

## Method notes

- The session was a normal full 16:00 ET session: Monday 28 December was the first trading day after the Christmas holiday, and London was closed while Xetra was open.
- Breadth metrics use one population — cron #20's universe file — for advancers, decliners, unchanged, median_name_move_pct and liquid_adv_dec_ratio (liquid floor: market cap at or above $2B, 1,765 names). The cap-weight penalty comes from the bridge's price_history for SPY and RSP, and its five-session history spans 21-28 December because 25 December was a holiday.
- Sector weighting: one row per cap_source_symbol, CAP_CARRIED carrier rows replaced by the primary listing, EX_DISTRIBUTION rows dropped, NO_CAP rows excluded from the weighted columns and the denominator, NO_SECTOR excluded from the ranking. Every published cap-weighted sector return was range-checked inside +/-20%; the largest is +0.374% and the smallest -0.893%.
- Volatility indices were read from dated history rows and cross-checked against Cboe's dated close files, not from the quote rows; both index rows carried the fire date.
- The after-hours table is the TradingView scanner's snapshot at about 22:35 ET; the tape keeps moving after that, and the `gap_fill_level` rule is applied as specified. The three prints above +3% were cross-checked against a second vendor and each name's prior close was confirmed against the bridge's regular-session quote.
- This fire was not a delayed replay: the scheduled instant and the artifact date are the same session.
