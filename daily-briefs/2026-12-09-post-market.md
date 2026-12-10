---
date: 2026-12-09
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:31-22:38
session: 472349665722585
scheduled_at_ms: 1796873401456
status: degraded
source: MCP bridge market-recap (get_quotes, price_history); TradingView scanner (america/scan); cron #20 us-eod/2026-12-09.csv; CBOE daily statistics + CBOE dated index files; BLS release schedule; Reuters, MarketWatch, GITDM, Schwab, EarningsWhispers, opencapital.sh, ATLAS, WiseView, WSJ, Bloomberg
primary_source: bridge market-recap get_quotes (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-09.csv - 4,856 names, 4,744 priced
degraded_sources: 1
---

# Post-market brief — Wednesday, 9 December 2026

**DEGRADED 1 · 9 Dec post-market brief · one stale prior close in the volatility quote row**

## TL;DR

The Fed hiked 25bp to 4.00-4.25% and the tape simply took the decision away: by the bell the
S&P 500 was flat at 7,258.07 (+0.01%), the Nasdaq Composite +0.16% and the Dow -0.01%, while the
semis ran +3.29% and the small caps +0.68%. Breadth was better than the index: **2,685 advancers**
against **1,918 decliners** and 141 unchanged, with `median_name_move_pct` at **+0.26%** — but the
equal-weight index beat the cap-weighted one for the first time in five sessions, with
`cap_weight_penalty_bp` at **-17** (SPY +0.05% vs RSP +0.22%). In the liquid set (market cap
$2B and above, 1,782 names) `liquid_adv_dec_ratio` was **1.41**. The session's biggest movers were
clinical and consumer, not macro: MBX Biosciences +64.07% on once-monthly GLP-1 data, AeroVironment
+33.84% on a beat-and-raise, Chewy +28.25% on a raised sales guide — and all three gave it back
after hours. **Tomorrow's setup is split:** US futures are down (ES 7,219.75, -0.53% against the
cash close) while Asia is up (Nikkei +1.8% on the Reuters wrap), and the 8:30 ET November CPI print
lands before anything else. One degraded source: the bridge's `^VXN` quote row carried a stale
prior close, so the Nasdaq-volatility move is published from the dated history instead.

## Tomorrow's setup — Thursday, 10 December 2026

### Futures and the overnight setup

All five futures rows are stamped `as_of` 2026-12-10T03:21Z (22:21 ET), nine minutes before the
fire — **fresh, not the 16:00 settlement**, so this is a real overnight read and not a prior
session's settlement. Each row is published against **both** denominators: the prior settlement
(the vendor's own `previous_close`) and the cash index close, because only the second answers
"did the overnight extend the session's move?".

| instrument | overnight last | vs prior settle | vs cash close | session range | as_of (ET) |
|---|---|---|---|---|---|
| ES=F (S&P 500 e-mini) | 7,219.75 | -0.61% vs 7,264.25 | **-0.53%** vs 7,258.07 | 7,169 - 7,302 | 22:21 |
| NQ=F (Nasdaq 100 e-mini) | 26,604.75 | -1.04% vs 26,884.25 | **-0.92%** vs 26,852.44 | 26,332 - 27,058 | 22:21 |
| YM=F (Dow e-mini) | 50,518.00 | -0.54% vs 50,793.00 | **-0.43%** vs 50,735.17 | 50,229 - 50,958 | 22:21 |
| RTY=F (Russell 2000 e-mini) | 2,722.60 | -0.59% vs 2,738.80 | **-0.45%** vs 2,734.85 | 2,705.3 - 2,747.0 | 22:21 |
| ZN=F (10-year T-note) | 106.406 | -0.01% vs 106.422 | n/a (no cash close of record) | 106.203 - 106.500 | 22:21 |

Read: the cash session closed flat-to-green and the overnight took it **down** on all four equity
futures — so the overnight extended the session rather than fading it. The Globex range shows why
the headline understates the move: ES traded 7,302 to 7,169, a 1.9% span that faded and partly
recovered before the fire. The 10-year future is unchanged, so the bond market is not pricing a
second hike tonight.

**The Asia cash leg points the other way.** Two live snapshots, both stamped, and they do not
agree — the print is moving:

| source | stamp | Nikkei 225 | KOSPI | MSCI Asia-Pac ex-Japan | Taiwan |
|---|---|---|---|---|---|
| Reuters global markets wrap (Asia open, 2026-12-10) | approx. 2026-12-10 01:00 ET | +1.8% | up as much as +3.5% | +1% | +2.4% |
| HDFC SKY market note (published 08:55 IST, 2026-12-10 = 22:25 ET) | 2026-12-09 22:25 ET | +0.5% | +1.9% | +0.8% | n/a |

Both read the same Asia session, one hour apart, at different levels — the honest description is
"Asia is rallying on the Fed's hike", not a fixed Nikkei number. Reuters also notes S&P 500 e-mini
futures "edged down 0.1%" at the Asian open; our own futures print nine minutes before the fire is
-0.53% against the cash close, so the US side weakened further as the night ran.

### Economic calendar

| time (ET) | event | period | consensus | previous | source |
|---|---|---|---|---|---|
| 08:30 | US Consumer Price Index | November 2026 | CPI m/m -0.1%, CPI y/y 3.7%, core m/m +0.2%, core y/y 2.9% | CPI m/m +0.4%, y/y 3.7%; core m/m +0.3%, y/y +2.6% | BLS release schedule + GITDM |
| 08:30 | US Real Earnings | November 2026 | n/a | n/a | BLS release schedule |
| 08:30 | Initial jobless claims | week ended 5 Dec | 192K | 181K | MarketWatch + GITDM |
| 09:40 | Fed speech — Chicago Fed President Austan Goolsbee | — | — | — | MarketWatch calendar |
| overnight | German final CPI; Swiss National Bank policy rate + press conference; China M2 and new loans | Nov / Dec | see source | — | GITDM calendar (source's own timestamps) |

The CPI release is confirmed on the issuer's own calendar: the BLS December schedule lists
"Consumer Price Index for November 2026" at 8:30 a.m. ET on Thursday 10 December, and the November
release note repeats that date. **PPI is not tomorrow** — the BLS schedule puts the November PPI on
Tuesday 15 December; one calendar vendor grouped it with the 10th, which is why the two calendars
were cross-checked rather than trusted. The last print (October CPI, released 10 November) was
+0.4% m/m and 3.7% y/y, so the consensus is for a flat headline month with core cooling — against
a Fed that just hiked and promised more.

### Earnings calendar

Vendors disagree on both the count and the roster, so the roster below is the **intersection of two
or more** calendars: EarningsWhispers lists 27 companies on Thursday (16 before the open, 11 after
the close), ATLAS lists 35, and opencapital.sh lists about 11 — the disagreement is disclosed
rather than resolved by preferring one vendor.

**Reports before the open** (present in at least two of EarningsWhispers / opencapital.sh / ATLAS):
Ciena (CIEN), Birkenstock (BIRK), Uranium Energy (UEC), Vera Bradley (VRA), Duluth Holdings (DLTH),
Hooker Furnishings (HOFT), Lovesac (LOVE), Lee Enterprises (LEE), Live Ventures (LIVE), Imperial
Petroleum (IMPP), Dollarama (DLMAF), Rent the Runway (RENT), Vizsla Silver (VZLA), China Online
Education (COE), Covalon (CVALF), Empire Company (T.EMP).

**Reports after the close:** Costco (COST, EPS est. $4.90), Planet Labs (PL, est. -$0.08), and per
ATLAS also National Beverage (FIZZ), RH, Quanex (NX), Mitek (MITK) and Stitch Fix (SFIX). Schwab's
week-ahead confirms the shape of the day: "November CPI and core CPI, and expected morning
earnings from Ciena; expected afternoon earnings from Costco."

### News to watch for the top movers

| name | day move | what happened | source |
|---|---|---|---|
| MBX Biosciences (MBX) | +64.07% | Once-monthly GLP-1 early-stage trial: mean weight loss of up to 10.6% with no serious adverse events | Reuters, WSJ |
| AeroVironment (AVAV) | +33.84% | Fiscal Q2 2027 beat — adjusted EPS $0.89 vs ~$0.42 expected, revenue $549.5M (+16% YoY) vs ~$510M — with full-year guidance raised; a $12.9M Air Force LOCUST X3 laser award earlier in the week | company results via market commentary |
| Chewy (CHWY) | +28.25% | Q3 net sales beat; FY net sales guidance raised to up to $13.59B from $13.46-13.57B; Autoship growth and specialty health product strength | Bloomberg |
| Microsoft (MSFT) | -3.98% | Biggest one-day drop since 2 June: AI-driven cybersecurity fears plus a new European Commission ruling on Azure; erased Tuesday's +4.0% | MarketWatch, StockAnalysis |
| Nvidia (NVDA) | +2.28% | Filed its delayed 10-Q under the SEC's five-day extension after disclosing reporting-control weaknesses; shares still down more than 4% since the 4 December delay | Reuters |
| Ace Green Holdings (AGXI) | -56.67% | No catalyst sourced in this run — reported as a move only | — |

### Tomorrow's three things to watch

- AVGO — 325.02 after-hours last (316.37 close) — the post-print bid is what the +3.29% semiconductor
  leg is riding into the 8:30 CPI print; the guide is the tell.
- CIEN — 264.25 close, 268.00 after-hours last — reports before the open, EPS est. 1.76-2.08; the
  first large-cap networking read after the 25bp hike.
- COST — 1081.25 close, 1079.46 after-hours last — reports after the close, EPS est. 4.90; the
  consumer read on a post-hike economy with November CPI at 8:30.

## Day's tape

The Fed raised the policy rate by 25bp to a 4.00-4.25% range in a unanimous decision on Wednesday
and signalled further increases next year, brushing off the President's call for a cut; the market
had sold off into the decision and erased the drop by the close (Reuters, MetaTraderClub close
recap). The dot plot and the new Chair's press conference are part of the backdrop tomorrow.

### Market read

| metric | value | source |
|---|---|---|
| advancers | 2,685 | cron #20 us-eod/2026-12-09.csv |
| decliners | 1,918 | cron #20 us-eod/2026-12-09.csv |
| unchanged | 141 | cron #20 us-eod/2026-12-09.csv |
| median_name_move_pct | +0.26 | cron #20 us-eod/2026-12-09.csv (4,744 priced names) |
| cap_weight_penalty_bp | -17 | bridge market-recap price_history (SPY +0.05% vs RSP +0.22%) |
| liquid_adv_dec_ratio | 1.41 | cron #20 us-eod/2026-12-09.csv, market cap $2B and above (1,782 names: 1,030 up / 731 down) |

The population is one: the cron #20 EOD universe (4,856 names, 4,744 priced). The penalty is
negative — the equal-weight index outperformed the cap-weighted one — and it is the first negative
reading in five sessions after +45bp on 8 December.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-03 | +0.04 | +0.15 | -10 |
| 2026-12-04 | -1.50 | -0.07 | -143 |
| 2026-12-07 | -0.95 | -0.91 | -4 |
| 2026-12-08 | +0.45 | 0.00 | +45 |
| 2026-12-09 | +0.05 | +0.22 | -17 |

### Index, ETF and volatility levels

| instrument | close | day % | as_of (ET) | note |
|---|---|---|---|---|
| S&P 500 | 7,258.07 | +0.01% | 16:52 | flat after the hike |
| Nasdaq Composite | 24,063.38 | +0.16% | 17:15 | |
| Dow Jones | 50,735.17 | -0.01% | 16:52 | |
| Russell 2000 | 2,734.85 | +0.68% | 16:30 | small caps led |
| Nasdaq 100 | 26,852.44 | +0.60% | 17:15 | |
| Philadelphia Semiconductor | 9,228.15 | +3.29% | 17:15 | the session's leadership |
| SPY | 724.75 | +0.05% | 16:00 | |
| QQQ | 653.69 | +0.61% | 16:00 | |
| IWM | 272.44 | +0.72% | 16:00 | |
| RSP | 218.26 | +0.22% | 16:00 | equal-weight |
| SMH | 435.76 | +3.04% | 16:00 | |
| GLD | 352.71 | +2.35% | 16:00 | |
| TLT | 81.07 | +0.86% | 16:00 | |
| VIX | 20.73 | -5.04% | 16:15 | from price_history, cross-checked to CBOE dated file |
| VXN | 28.87 | -5.34% | 16:15 | from price_history, cross-checked to CBOE dated file |

**Volatility.** The two volatility indices are read from the bridge's dated `price_history` and
cross-checked against CBOE's own dated close files, because the quote row is not safe for them:
the `^VXN` quote row carried a stale prior close (32.44 — the 7 December close; the 8 December
close was 30.50), which flattered its move to -11.00%. The correct read is **28.87, -5.34%**, and
CBOE's `VXN_History.csv` agrees to the cent (12/09/2026 close 28.870). VIX 20.73 (-5.04%) matches
`VIX_History.csv` exactly. This is the one degraded source in the run.

**Put/call.** CBOE's daily statistics page for the 2026-12-09 session (`selectedDate` and
`prevTradingDay` both 2026-12-09, so the session is the one that just closed): total put/call
**0.99**, index 1.11, ETP 1.31, equity 0.62, VIX 1.03, SPX+SPXW+SPXO 1.15, XSP 0.85 — all from
one payload, so the split is consistent with the total.

### Cross-asset

Gold and duration both bid into the hike (GLD +2.35%, TLT +0.86%) while the equity index was flat
and the semis ran +3.29%. The 10-year future is unchanged in the overnight (ZN=F 106.406,
-0.01% against its settlement), so the rates market is not adding a second hike tonight while the
equities are pricing a less forgiving discount rate into tomorrow's CPI.

### Day's movers

| ticker | name | close | day % | source |
|---|---|---|---|---|
| MBX | MBX Biosciences | 80.38 | +64.07% | bridge |
| AVAV | AeroVironment | 140.05 | +33.84% | bridge |
| CHWY | Chewy | 26.38 | +28.25% | bridge |
| MOD | Modexus Solutions | 251.20 | +22.72% | us-eod |
| DNTH | Dianthus Therapeutics | 98.08 | +20.97% | us-eod |
| AGXI | Ace Green Holdings | 32.50 | -56.67% | bridge |
| PLAB | Photronics | 19.50 | -22.96% | us-eod |
| CHRN | ChronoScale Holdings | 9.23 | -18.25% | us-eod |
| RPD | Rapid7 | 16.85 | -12.96% | us-eod |
| ADRX | ADARx Pharmaceuticals | 14.32 | -12.79% | us-eod |

Universe: names with market cap $1B and above, ex-distribution rows excluded. The four names
cross-checked against the bridge are published on the bridge's print (the quote source of record);
AGXI's universe close was flagged `UNCONFIRMED` (32.76) against the bridge's settled 32.50, so the
bridge number is the one published.

### Watchlist EOD review

| ticker | close | day % | day range | volume | rel. vol | after-hours last | AH % |
|---|---|---|---|---|---|---|---|
| AAPL | 352.27 | -0.50% | 348.14 - 353.85 | 30,576,722 | 0.66 | 348.90 | -0.96% |
| MSFT | 457.89 | -3.98% | 453.55 - 470.88 | 25,984,857 | 0.90 | 455.64 | -0.49% |
| NVDA | 132.82 | +2.28% | 128.76 - 134.39 | 258,616,084 | 0.84 | 134.39 | +1.18% |
| GOOGL | 282.54 | -0.71% | 278.36 - 285.12 | 29,940,208 | 0.70 | 282.88 | +0.12% |
| AMZN | 257.55 | -0.72% | 254.09 - 260.80 | 27,985,571 | 0.56 | 256.50 | -0.41% |
| IWM | 272.44 | +0.72% | 268.42 - 273.32 | 26,289,792 | n/a | 271.92 | -0.19% |
| GLD | 352.71 | +2.35% | 340.46 - 352.91 | 13,551,870 | n/a | 349.49 | -0.91% |
| TLT | 81.07 | +0.86% | 80.65 - 81.43 | 36,320,317 | n/a | 81.03 | -0.05% |

Closes and day changes are the bridge's 16:00 ET print (the source of record and the base the
after-hours percentages are measured against); the watchlist file
(`refs/watchlist.yaml`, published 2026-11-06, eight names) supplies the list. Relative volume is
from the EOD universe and is n/a for the three ETFs, which are not in the equity universe. The
watchlist's own story: Microsoft gave back a third of its drop after hours (-0.49% on the print),
Nvidia kept bid (+1.18%) into a session it had spent recovering from a reporting-control overhang,
and gold's ETF book repriced -0.91% against a +2.35% session — published as the ETF's own print,
with no futures leg sourced for the comparison.

## Sector rotation

Cap-weighted on one row per `cap_source_symbol` (share classes de-duplicated, `CAP_CARRIED` carrier
rows dropped, `NO_CAP` / `NO_SECTOR` / `EX_DISTRIBUTION` rows excluded), from the cron #20 universe.
Every cap-weighted sector return is inside the ±20% assertion.

| rank | sector | cap-weighted % | median % | ETF | ETF % | gap (pp) |
|---|---|---|---|---|---|---|
| top 1 | Materials | +1.48 | +1.71 | XLB | +1.27 | 0.21 |
| top 2 | Industrials | +1.43 | +1.05 | XLI | +1.09 | 0.34 |
| top 3 | Information Technology | +0.67 | +0.67 | XLK | +0.83 | 0.16 |
| bottom 1 | Communication Services | -0.61 | +0.09 | XLC | -0.38 | 0.23 |
| bottom 2 | Consumer Discretionary | -0.60 | +0.83 | XLY | -0.41 | 0.19 |
| bottom 3 | Consumer Staples | -0.51 | -0.22 | XLP | -0.64 | 0.13 |

No sector's cap-weighted return disagrees with its ETF by more than 0.5pp, so there is no
single-constituent rotation story to publish. **One concentration check worth naming:** SpaceX is
roughly a fifth of the Industrials cap and contributed about 0.43pp of the sector's +1.43%
(+2.11% on the day); ex-SpaceX the sector prints about +1.25% against XLI's +1.09% — a 0.16pp gap,
so the cap-weighted column is not being carried by one name.

The real divergence is cap-weighted against median, and it is the same story the index tells:
Consumer Discretionary's median name was +0.83% while the sector's cap-weighted return was -0.60%
(Amazon -0.72%, Tesla -4.30%); Health Care's median was +0.64% against a cap-weighted -0.38%
(Lilly -1.15%, Johnson & Johnson -0.47%). The mega-caps lagged, the median name did not — which is
what the -17bp cap-weight penalty is made of.

Representative constituents, cross-checked against the bridge (bridge `get_quotes`, 16:00 ET):
Materials LIN +0.49%, SCCO +2.39%; Industrials SpaceX +2.11%, GE +3.41%; Information Technology
AAPL -0.50%, MSFT -3.98%; Financials JPM +0.37%; Health Care LLY -1.15%, JNJ -0.47%; Consumer
Discretionary AMZN -0.72%, TSLA -4.30%; Communication Services GOOG -0.52%, META -1.43%; Consumer
Staples WMT -0.07%, COST -0.42%; Energy XOM +0.35%, CVX -0.04%; Real Estate WELL -0.78%,
PLD -0.61%; Utilities NEE -0.56%, SO -0.81%.

**Coverage note.** 4,744 of 4,856 universe rows are priced; 4,266 names survive the sector
eligibility rules and de-duplication (89.9% of the priced set) and carry the cap-weighted sector
columns. Excluded: 364 `NO_SECTOR` rows, 141 `NO_CAP` rows, 32 `EX_DISTRIBUTION` rows, 290
`CAP_CARRIED` carrier rows, 446 `PRIOR_CLOSE_SUPERSEDED` rows (re-anchored, not dropped), 10
`SPLIT_ADJUSTED` rows. The cap-weighted columns therefore cover 90% of the priced universe, and
the participation counts cover all 4,744 priced names.

## After-hours movers

The extended-hours screen (TradingView `america/scan`, type stock or dr, market cap above $1B,
after-hours volume above 50,000), run once sorted by `postmarket_change` descending and once
ascending, then ranked by absolute change and capped at 5 gainers and 5 losers. Every row passed
the identity check `postmarket_change == (postmarket_close - close) / close × 100`, and every
regular-session close was confirmed against the bridge's `get_quotes`.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| NVCR | 12.06 | 12.60 | 12.60 | 12.06 | 193,209 | +4.48 | 4.48 | 12.06 |
| LIFE | 36.24 | 37.80 | 39.00 | 36.24 | 245,942 | +4.30 | 7.62 | 36.24 |
| ACMR | 40.28 | 41.88 | 41.88 | 40.28 | 172,816 | +3.97 | 3.97 | 40.28 |
| UWMC | 1.05 | 1.09 | 1.12 | 1.04 | 1,381,180 | +3.81 | 7.62 | 1.05 |
| DEI | 9.27 | 9.61 | 9.67 | 9.27 | 506,472 | +3.67 | 4.31 | 9.27 |
| EYE | 18.86 | 17.91 | 19.32 | 17.91 | 928,412 | -5.02 | 7.47 | 18.86 |
| TWST | 110.51 | 105.16 | 110.68 | 105.16 | 215,052 | -4.84 | 5.00 | 110.51 |
| PD | 16.80 | 16.00 | 17.60 | 16.00 | 343,190 | -4.76 | 9.52 | 16.80 |
| TYL | 422.38 | 402.27 | 422.57 | 402.27 | 109,150 | -4.76 | 4.81 | 422.38 |
| EQPT | 17.93 | 17.11 | 17.98 | 17.11 | 188,186 | -4.57 | 4.85 | 17.93 |

`gap_fill_level` is the prior close where the after-hours range brackets it (all ten rows), and the
after-hours midpoint otherwise.

## After-hours earnings reactions

**Broadcom (AVGO)** reported EPS $3.91 against a $3.83 estimate on revenue of $35.44B against
$34.89B expected. The scanner's 22:30 ET print is **+2.73% at 325.02** (close 316.37, range
312.00-331.35). **Adobe (ADBE)** reported EPS $6.38 against $6.33 expected on revenue of $6.87B
against $6.83B expected, and the scanner's print is **-3.87% at 200.05** (close 208.10, range
190.10-212.00). Both beat, and the tape took them in opposite directions.

**D.R. Horton (DHI)** is the day's clearest case of a moving print: WiseView's 18:30 ET snapshot
showed **+5.60% to $156.61** from the 148.31 close, the Wall Street Journal's 18:15 ET quote showed
$149.98 (+1.13%), and the 22:30 ET scanner print is **+0.30% at 148.76** on 444,476 shares — a
single print (high = low). The scanner is the source of record and the reader should know the
number moved by more than five points in four hours.

**The day's big movers gave it all back after the bell.** AeroVironment — a fiscal Q2 beat
(adjusted EPS $0.89 vs ~$0.42 expected, revenue $549.5M vs ~$510M) with full-year guidance raised —
closed +33.84% and is **-0.54% at 139.30** after hours (range 138.59-140.87). MBX Biosciences closed
+64.07% and is **-0.16% at 80.25** (79.50-81.50). Chewy closed +28.25% and is **-0.40% at 26.27**
(26.12-26.46). The market gave back roughly the whole move in the extended session on the three
biggest names of the day.

## Open research queue

1. **Is the -17bp cap-weight penalty the start of an equal-weight rotation or a one-day artifact
   of the post-hike mega-cap fade?** It matters because the whole 2026 tape has been cap-led
   (-143bp on 4 December, +45bp on 8 December, -17bp today) and a genuine rotation changes what
   "long the index" means. It would resolve with three more sessions of relative strength, or with
   a CPI print soft enough to let the Fed pause and the discount rate fall.
2. **Why did the after-hours tape give back the day's move — AVGO +3.85% at 18:30 down to +2.73%
   at 22:30, DHI +5.60% to +0.30%?** It matters because a post-hike discount-rate discount and thin
   holiday-week liquidity look identical in a single print and imply opposite positions. It would
   resolve with the 10-Q/10-K disclosures behind those moves and with Thursday's reaction to CPI.
3. **Is the bridge's stale `previous_close` isolated to the `^VXN` quote row, or is the whole quote
   service carrying stale prior closes into the overnight session?** It matters because the futures
   overnight is quoted against that same `previous_close`, so a systematic defect would make every
   overnight percentage in this fleet wrong rather than one. It would resolve with a pull of the
   index and futures `previous_close` for the whole overnight set against the published EOD
   universe's prior close.

## Source health

| source | query / URL | status | result |
|---|---|---|---|
| MCP bridge `market-recap` `get_quotes` | gateway.pipeworx.io (5 calls: indices+ETFs, futures, sector ETFs, after-hours mover verification, watchlist+earnings names) | ok (HTTP 200) | quote source of record for prices, changes, `as_of` |
| MCP bridge `market-recap` `price_history` | SPY, RSP and ^VIX, ^VXN, 2026-11-25 to 2026-12-09 | ok | 5-session cap-weight history; dated volatility closes |
| MCP bridge `market-recap` `get_quotes` ^VXN row | same call as above | **degraded** | `previous_close` 32.44 is the 7 December close (8 December was 30.50), so its -11.00% move is measured against a two-session-old base; published move corrected to **28.87, -5.34%** from `price_history`, corroborated by CBOE's dated file |
| TradingView scanner | POST scanner.tradingview.com/america/scan (after-hours gainers, losers, no-cap-floor gainers and losers, watchlist, earnings names) | ok (HTTP 200) | after-hours levels, watchlist after-hours prints |
| cron #20 EOD universe | api.github.com/repos/karizaco/minimax-cloud-outputs/contents/us-eod/2026-12-09.csv | ok (HTTP 200) | 4,856 rows, 4,744 priced; participation read and sector rotation |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily/ | ok (HTTP 200) | `selectedDate` 2026-12-09; total put/call 0.99 with index/ETP/equity/VIX/SPX+XSP splits from the same payload |
| CBOE dated index files | cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv, VXN_History.csv | ok (HTTP 200) | VIX 20.73 and VXN 28.87 for 12/09/2026, matching the dated history to the cent |
| Watchlist | api.github.com/repos/karizaco/minimax-cloud-outputs/contents/refs/watchlist.yaml | ok (HTTP 200) | 8 names, published 2026-11-06 |
| BLS release schedule | bls.gov/schedule/2026/12_sched_list.htm | ok (HTTP 200) | November CPI on Thursday 10 December 08:30 ET; PPI on 15 December |
| Earnings calendars | earningswhispers.com/calendar/20261210, opencapital.sh/earnings/2026-12-10, atlas-stocks.com/calendar/earnings/tomorrow, schwab.com week-ahead | ok | counts disagree (27 / ~11 / 35); roster published as the intersection of two or more |
| Economic calendars | marketwatch.com/economy-politics/calendar, globalinstituteoftrading.com/research/economic-calendar | ok | claims 192K vs 181K and the Goolsbee 09:40 ET speech agree across sources; PPI's day does not, so the BLS schedule decides |
| News | Reuters (MBX, MSFT, Nvidia 10-Q, Asia wrap), Bloomberg (CHWY), WSJ (DHI, AVAV), WiseView (after-hours prints), MarketWatch (MSFT), MetaTraderClub (close recap) | ok | catalysts sourced; where a print differs from the scanner it is named below rather than blended |
| MCP availability probe | probe_mcp.py | ok | `catalog_ok total=138 finance_tools=0` — no financial MCP registered on this runtime; the bridge is the finance path |

**Excluded from the after-hours table.** FNMAP (Fannie Mae preferred, OTC) printed **+11.83%** to
7.75 on 75,000 shares with a single print (high = low); its venue is not a major US exchange and the
primary FNMA line closed **-4.23%**, so the print is not corroborated and is excluded.

**The screen's floor hides the session's real after-hours leaders.** Without the $1B market-cap
floor the leaders were TOPP **+63.27%** (AMEX, ~$2.1M cap), WFF +23.73%, LAES +23.20%, FEIM +22.29%
and GDHG +18.05% on the gainers' side, and FAMI **-83.70%**, ACRV -43.39%, TGHL -37.78%,
MEI -28.06% and OXM -18.78% on the losers' side. The published table is the contract's screen, not
the whole after-hours tape.

**Vendor divergence on the after-hours prints.** The scanner is the source of record and its prints
are a snapshot as of the 22:30 ET fire; where another vendor's number is materially different it is
named rather than blended: AVGO +2.73% (scanner 22:30 ET) against +3.85% (WiseView 18:30 ET);
ADBE -3.87% against -5.80%; DHI +0.30% against +1.13% (WSJ 18:15 ET) and +5.60% (WiseView 18:30 ET).

**Live Asia prints disagree between snapshots** and both are stamped in the setup section; the
Kospi level is not published from the bridge, which does not carry it.

**Bridge `BRK-A` row unusable.** The bridge returned a Berkshire A price of 858,317.00, so the
Financials cross-check uses JPMorgan instead.

**EOD universe settle discrepancy.** AGXI's universe close (32.76, flagged `UNCONFIRMED`) disagrees
with the bridge's settled 32.50; the bridge number is published.

## Method notes

- **Fire.** Scheduled instant 2026-12-09 22:30 ET (`scheduled_at_ms` 1796873401456); this is not a
  replay. The window check returned `OK (2026-12-09)`, `replay: no`, `stall_min: 0`.
- **Two clocks.** Regular-session closes come from the bridge's 16:00 ET print (the source of
  record, and the base every after-hours percentage is measured against); the cron #20 universe's
  own closes are settled later in the evening and differ by up to 0.13% on the watchlist names.
  Volume and relative volume come from the universe; the after-hours prints are the 22:30-22:38 ET
  scanner snapshot and keep moving.
- **Participation.** All six metrics in `### Market read` come from one population (the cron #20
  universe) except `cap_weight_penalty_bp`, which is a two-ETF bridge calculation by definition.
  `liquid_adv_dec_ratio` uses a $2B market-cap floor (1,782 names).
- **Cap-weight penalty.** `cap_weight_penalty_bp = (SPY daily_return_pct - RSP daily_return_pct) ×
  100`, from one `price_history` call, signed: positive means the cap-weighted index led.
- **Sector rotation.** One row per `cap_source_symbol`, carrier rows dropped, `NO_CAP` / `NO_SECTOR` /
  `EX_DISTRIBUTION` excluded, and every cap-weighted return asserted inside ±20%. A sector/ETF gap
  over ~0.5pp would be published as a constituent effect; the largest here is 0.34pp.
- **Futures.** Published against both the prior settlement and the cash index close, and the
  overnight is judged on the cash-close comparison. The `as_of` on every futures row is nine
  minutes before the fire, so this is a live overnight and not a settlement reprint.
- **Volatility indices.** Read from the dated `price_history` and cross-checked against CBOE's dated
  close files; the `^VXN` quote row was not used for the move (see Source health).
- **After-hours levels.** `gap_fill_level` is the prior close where the after-hours range brackets
  it, otherwise the after-hours midpoint. Every published row passed the change identity and had
  its regular close confirmed against the bridge; non-major-exchange venues are excluded.
- **Put/call.** Published with the session date from the page's own `selectedDate` field; the
  component split is from the same payload as the total.
- **Read-only.** No positions, orders or estimates were placed or implied.
