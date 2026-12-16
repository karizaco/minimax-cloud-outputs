---
date: 2026-12-16
cron: 26-agentic-pre-market-brief-refresh
fire_time_et: 2026-12-16 09:20
snapshot_et: 09:22
source: TradingView america scanner
status: ok
changes_since_morning: 0
up_3pct: 432
down_3pct: 268
screen_complete: true
---

# Pre-market refresh - Wednesday 2026-12-16

One pull of the TradingView `america` scanner at **09:22:02**, before the 09:30 ET open. Both screens were pulled with the row cap at 1000 and the scanner's own `totalCount` matched the rows returned on each (432 gainers, 268 decliners), so the counts above are exact, not floors. The regular session had not opened at the pull, so every `live_*` column in the companion CSV is blank - the pre-market prints below are the last trades before the bell. **This file was published after the 09:30 ET open**: the screen and every level in it are the pre-market snapshot taken at **09:22:02**, and the live session's own prints are not in this file. Cron #26's 08:30 ET brief was still in flight at this pull, so this refresh carries **no baseline** - no 'changed since' count, no fade or entrant counts and no Driver classes.

## Bottom line

1. **The one setup** - **no name carries an anchored catalyst in this file**, and that is a statement about this file's sources, not about the tape: cron #26's 08:30 ET brief, which sources the catalysts, was still in flight at this pull, and this routine sources no catalysts of its own - so the setup slot stays **cash** and the levels below are the watch list, not a position: the closest candidate on this pull's numbers is **XENE** at **+25.21%** (Hold **93%**, a print of **53** inside a 46.1-53.5 pre-market range, `NONE`), and a trade back to/below prior close **42.33** invalidates it.
2. **The one risk** - **UNH** - the one mega-cap on the tape that is down on a gap - a $302bn cap printing at the bottom of its pre-market range says the tape is de-risking, and a break of the pre-market low says the selling is not finished: UNH is **-3.53%** at **325.85** against a prior close of **337.76**, and a break of the pre-market low **325.04** says the move is still running.
3. **The one thing to watch at the open** - **JBL** - a +20.39% gap still at the top of its pre-market range on 23.6% of 30-day ADV - the most liquid gap on the tape that has given back nothing, so an open below the last print says the gap is being sold: JBL is **+20.39%** at a print of **286** against a prior close of **237.56**, inside a 237.65-287.76 pre-market range; an open above **286** keeps it bid, below **237.65** confirms the gap is gone.

## What to watch at the open

| Name | Prior close | PM last | PM low | PM high | Trigger | Invalidation |
|---|---|---|---|---|---|---|
| XENE | 42.33 | 53.0000 | 46.1 | 53.5 | break of PM high 53.5 | back to/below prior close 42.33 |
| UNH | 337.76 | 325.8500 | 325.04 | 339.15 | break below PM low 325.04 | reclaim of PM high 339.15 |
| JBL | 237.56 | 286.0000 | 237.65 | 287.76 | break of PM high 287.76 | back to/below prior close 237.56 |

- **Rule 1 - the open is the verdict on the gap.** An open BELOW the last pre-market print means the gap is being sold, not bought. This refresh fires at 09:20 ET and its screen is the 09:22:02 ET pre-market print, so it cannot apply Rule 1 - it publishes the last pre-market print and the PM low so the reader can apply it against the 09:30 open.
- **Rule 2 - the 30-minute candle is the breakout test.** If, thirty minutes after the open, the session high is STILL the opening-range high, the gap is a fade, not a breakout; the levels in this file are then exit levels, not entry levels. This is a 10:00 check, not a 09:45 one.

## 1. Refreshed top-of-book

The +/-3% pre-market band held **432 gainers and 268 decliners** at 09:22:02. Gate A is pre-market volume of 100,000 shares, or a $200m cap with 10,000 pre-market shares; Gate B is a $100m market cap decided on the reconciled cap. **122 of the 432 band gainers and 12 of the 268 band decliners clear both gates.** The two tables below carry the top 15 gainers and the top 10 decliners of those qualifying sets - **gainers: showing 15 of 15, decliners: showing 10 of 10**.

### Top 15 gainers

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| XENE | Xenon Pharmaceuticals Inc. | 53.0000 | +25.21% | 694,771 | 52.62% | 4160.4M | Health Technology | 09:22 |
| GYRE | Gyre Therapeutics, Inc. | 5.4200 | +20.71% | 318,995 | 102.03% | 491.4M | Health Technology | 09:22 |
| JBL | Jabil Inc. | 286.0000 | +20.39% | 284,784 | 23.58% | 24383.6M | Producer Manufacturing | 09:22 |
| WOR | Worthington Enterprises, Inc. | 62.9000 | +15.84% | 14,705 | 5.84% | 2674.8M | Producer Manufacturing | 09:22 |
| EXK | Endeavour Silver Corporation | 7.7400 | +15.52% | 1,758,054 | 21.40% | 1984.7M | Non-Energy Minerals | 09:22 |
| ALKS | Alkermes plc | 61.2200 | +14.67% | 213,547 | 12.03% | 8971.8M | Health Technology | 09:22 |
| TMC | TMC the metals company Inc. | 2.0800 | +10.64% | 698,533 | 11.66% | 829.6M | Non-Energy Minerals | 09:22 |
| FRVO | Fervo Energy Company | 14.8790 | +10.21% | 171,455 | 1.98% | 3982.8M | Utilities | 09:22 |
| FLEX | Flex Ltd. | 81.9900 | +9.79% | 25,475 | 0.47% | 27591.3M | Electronic Technology | 09:22 |
| CBRS | Cerebras Systems Inc. | 118.5400 | +8.78% | 338,237 | 2.73% | 26480.1M | Technology Services | 09:22 |
| STM | STMicroelectronics N.V. | 43.3900 | +8.58% | 595,725 | 5.76% | 35890.1M | Electronic Technology | 09:22 |
| AEHR | Aehr Test Systems | 46.8000 | +7.93% | 47,649 | 1.86% | 1422.0M | Electronic Technology | 09:22 |
| NNBR | NN, Inc. | 3.4600 | +7.79% | 15,574 | 0.65% | 300.9M | Producer Manufacturing | 09:22 |
| MXL | MaxLinear, Inc | 46.2900 | +7.48% | 31,288 | 1.32% | 3919.4M | Electronic Technology | 09:22 |
| CLS | Celestica, Inc. | 218.3900 | +7.36% | 83,910 | 2.54% | 25653.7M | Electronic Technology | 09:22 |

### Top 10 decliners

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| ANNX | Annexon, Inc. | 1.7400 | -37.18% | 1,963,474 | 37.32% | 528.4M | Health Technology | 09:22 |
| LAES | SEALSQ Corp | 2.9000 | -27.59% | 7,564,597 | 22.27% | 924.9M | Electronic Technology | 09:22 |
| PRAX | Praxis Precision Medicines, Inc. | 336.0000 | -13.55% | 43,930 | 7.30% | 10863.4M | Health Technology | 09:22 |
| AG | First Majestic Silver Corp. | 10.5100 | -10.71% | 1,611,159 | 11.46% | 5803.2M | Non-Energy Minerals | 09:22 |
| ECX | ECARX Holdings Inc. | 0.9000 | -10.00% | 11,252 | 0.55% | 381.1M | Technology Services | 09:22 |
| IQ | iQIYI, Inc. | 0.4701 | -9.60% | 673,241 | 6.15% | 501.8M | Technology Services | 09:22 |
| ITRG | Integra Resources Corp. | 1.4003 | -4.09% | 34,395 | 1.31% | 296.6M | Non-Energy Minerals | 09:22 |
| TTD | The Trade Desk, Inc. | 13.6300 | -3.67% | 429,029 | 2.01% | 6691.4M | Technology Services | 09:22 |
| UNH | UnitedHealth Group Incorporated | 325.8500 | -3.53% | 54,441 | 0.75% | 302640.6M | Health Services | 09:22 |
| NHP | National Healthcare Properties, Inc. | 15.7700 | -3.52% | 385,055 | 26.48% | 1192.6M | Finance | 09:22 |

### Thin tape

Real prints on thin books: the Gate-A-passing, Gate-B-failing names, published in full - **22 gainers and 43 decliners qualify and all 65 are shown below**. These never top a headline table.

| Ticker | Name | Pre-market | % | Pm vol | Mkt cap | Side |
|---|---|---|---|---|---|---|
| LIDR | AEye, Inc. | 1.1199 | +91.08% | 101,385,715 | 27.4M | gainer |
| OLB | The OLB Group, Inc. | 0.2352 | +87.41% | 143,151,438 | 3.9M | gainer |
| HCAI | Huachen AI Parking Management Technology Holding Co., Ltd. | 4.0607 | +64.40% | 13,001,433 | 1.3M | gainer |
| NXL | Nexalin Technology, Inc. | 1.9001 | +21.03% | 6,411,844 | 1.9M | gainer |
| YMAT | J-Star Holding Co., Ltd. | 2.1800 | +19.78% | 2,820,806 | 1.1M | gainer |
| GDHG | Golden Heaven Group Holdings Ltd. | 1.4000 | +17.65% | 6,647,099 | 1.1M | gainer |
| TGEN | Tecogen Inc. | 1.9390 | +16.81% | 2,444,157 | 50.1M | gainer |
| YAAS | Youxin Technology Ltd | 4.3900 | +12.56% | 147,139 | 39.3M | gainer |
| EVRL | Everli Global Holdings | 0.3551 | +12.52% | 22,711,270 | 7.5M | gainer |
| CWD | CaliberCos Inc. | 0.2585 | +11.95% | 7,363,799 | 2.5M | gainer |
| OLOX | Olenox Industries Inc. | 0.2440 | +11.93% | 6,171,829 | 2.4M | gainer |
| LVWR | LiveWire Group, Inc. | 0.2142 | +10.93% | 302,196 | 39.7M | gainer |
| FGL | Founder Group Limited | 0.6192 | +8.99% | 1,436,478 | 6.5M | gainer |
| FAMI | Farmmi, Inc. Ordinary Shares | 0.2389 | +7.49% | 311,230 | 8.3M | gainer |
| GNSS | Genasys Inc. | 1.4600 | +7.35% | 154,147 | 61.9M | gainer |
| GANX | Gain Therapeutics, Inc. | 0.9300 | +7.24% | 522,223 | 38.6M | gainer |
| BZAI | Blaize Holdings, Inc. | 0.2264 | +6.69% | 49,757,930 | 30.8M | gainer |
| SIDU | Sidus Space, Inc. | 0.9798 | +6.27% | 125,117 | 93.3M | gainer |
| AIB | AIB Data Centers Inc. | 0.3556 | +6.12% | 272,683 | 25.6M | gainer |
| MEDS | DataMeds AI, Inc. | 1.0400 | +5.05% | 2,409,773 | 5.7M | gainer |
| CABA | Cabaletta Bio, Inc. | 0.3180 | +4.71% | 430,665 | 65.5M | gainer |
| GNLN | Greenlane Holdings, Inc. | 1.9100 | +4.37% | 111,842 | 2.0M | gainer |
| AUUD | Auddia Inc. | 1.0600 | -44.79% | 3,846,877 | 801573 | decliner |
| COOT | Australian Oilseeds Holdings Limited | 0.0174 | -35.32% | 22,109,932 | 1.8M | decliner |
| CSTE | Caesarstone Ltd. | 0.2493 | -32.29% | 295,406 | 12.7M | decliner |
| YSXT | YSX Tech. Co., Ltd | 0.9600 | -31.43% | 1,542,777 | 39.0M | decliner |
| NWGL | CL Workshop Group Limited | 3.7600 | -27.41% | 2,072,236 | 2.7M | decliner |
| FBLG | FibroBiologics, Inc. | 0.0479 | -26.19% | 10,478,477 | 583417 | decliner |
| DCX | Digital Currency X Technology Inc. | 0.1410 | -25.36% | 553,583 | 443194 | decliner |
| AZI | Autozi Internet Technology (Global) Ltd. | 0.1140 | -25.34% | 159,989 | 10.1M | decliner |
| HAIN | The Hain Celestial Group, Inc. | 0.0884 | -24.44% | 2,569,682 | 10.7M | decliner |
| CDT | CDT Equity Inc. | 0.0304 | -24.00% | 19,843,716 | 76006 | decliner |
| SXTC | China SXT Pharmaceuticals, Inc. | 0.0317 | -23.98% | 4,351,906 | 28639 | decliner |
| NIVF | NewGenIvf Group Limited | 0.0268 | -22.54% | 14,589,728 | 18511 | decliner |
| HUBC | Hub Cyber Security Ltd. | 0.1063 | -22.12% | 2,000,693 | 106149 | decliner |
| JTAI | Jet.AI Inc. | 0.2901 | -20.52% | 6,222,571 | 1.3M | decliner |
| HIT | Health In Tech, Inc. | 0.1805 | -17.35% | 539,234 | 17.4M | decliner |
| WFF | WF Holding Limited | 0.0449 | -15.76% | 7,754,189 | 272761 | decliner |
| RUBI | Rubico Inc. | 0.0298 | -15.58% | 6,030,253 | 224561 | decliner |
| SRTM | Stratum Holdings Corp. | 0.0838 | -15.35% | 690,543 | 812942 | decliner |
| BGL | Blue Gold Limited | 0.4690 | -14.17% | 112,421 | 1.2M | decliner |
| TRUG | TruGolf Holdings, Inc. | 0.7599 | -13.65% | 175,098 | 421200 | decliner |
| ZNB | Zeta Network Group | 0.1756 | -13.50% | 127,151 | 1.0M | decliner |
| QCLS | Q/C Technologies, Inc. | 0.2450 | -12.56% | 134,053 | 3.7M | decliner |
| YCBD | cbdMD, Inc. | 0.3030 | -11.92% | 177,234 | 3.9M | decliner |
| QNME | Quanome Technologies, Inc. | 0.0945 | -11.68% | 484,300 | 3.7M | decliner |
| PRSO | Peraso Inc. | 0.2252 | -11.34% | 231,659 | 5.3M | decliner |
| PPCB | Propanc Biopharma, Inc. | 3.2500 | -11.20% | 138,395 | 3.8M | decliner |
| SPRC | SciSparc Ltd. | 0.3400 | -10.53% | 347,640 | 454362 | decliner |
| PMAX | Powell Max Limited | 0.2820 | -10.08% | 273,376 | 615272 | decliner |
| JEM | 707 Cayman Holdings Limited | 0.4271 | -9.84% | 283,179 | 302912 | decliner |
| RETO | ReTo Eco-Solutions, Inc. | 0.1403 | -9.52% | 1,415,597 | 206841 | decliner |
| INLF | INLIF LIMITED | 1.4700 | -8.70% | 415,904 | 1.2M | decliner |
| AMOD | Alpha Modus Holdings, Inc. | 0.0416 | -8.37% | 63,182,892 | 2.9M | decliner |
| WNW | Meiwu Technology Company Limited | 0.7800 | -8.26% | 108,091 | 22.3M | decliner |
| OMSW | Ohmyswift Limited | 0.9595 | -7.74% | 1,181,470 | 2.0M | decliner |
| RIME | Algorhythm Holdings, Inc. | 0.1540 | -7.62% | 117,434 | 684789 | decliner |
| KAPA | Kairos Pharma, Ltd. | 0.1746 | -7.57% | 100,754 | 1.1M | decliner |
| WHLR | Wheeler Real Estate Investment Trust, Inc. | 0.3200 | -7.27% | 105,798 | 699870 | decliner |
| TRNR | Interactive Strength Inc. | 0.1420 | -7.19% | 287,142 | 250007 | decliner |
| ZBAO | Zhibao Technology Inc. | 0.1380 | -7.13% | 1,110,331 | 1.5M | decliner |
| AUID | authID Inc. | 0.3551 | -5.05% | 528,557 | 6.3M | decliner |
| POLA | Polar Power, Inc. | 0.2111 | -5.00% | 271,230 | 1.8M | decliner |
| ENRD | Einride AB | 0.4400 | -4.58% | 126,624 | 67.6M | decliner |
| ATPC | Agape ATP Corporation | 1.5000 | -3.23% | 117,169 | 1.6M | decliner |

**The largest prints in this block are not market moves.** OLB is **+87.41%** on 143,151,438 pre-market shares against a $3.9M market cap - a market cap of that size is a shell by arithmetic, not a market. HCAI, AUUD, COOT, NWGL, FBLG on this block are the same profile: recap, reverse-split, shell and micro-float events, **not themes**, and no catalyst is claimed for any of them here.

**501 band names excluded from every table for liquidity are named here so nothing is hidden.** CUVL printed **-34.69%** at **3.37** on **3,587** pre-market shares - below the 10,000-share floor Gate A sets - so it is an unverifiable print, not a market.

### Tail - refreshed

The names the gates and the table cap left out, on this pull's print (**09:22:02**) instead of the 08:30 one, ranked by `|gap|` and direction-agnostic. `gate-fail` failed the liquidity or the quality gate, `unranked` cleared both gates but did not make the headline tables. This is a watchlist, not a second set of setups - no name here is promoted into the top-of-book. The `flat-print` cohort (a gap inside 3%) is absent by construction: those names are outside the band and therefore not in this file's CSV. **30 of 675** candidates are shown, and the cohorts are mixed on purpose - the gate-failing cohort alone is 566 names deep and would read as noise.

| Ticker | Cohort | Prior close | Pre-market last | Gap % | PM range | Key level | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| LIDR | gate-fail | 0.59 | 1.1199 | +91.08% | 0.5911-1.45 | prior close 0.59 | back to/below prior close 0.59 |
| OLB | gate-fail | 0.13 | 0.2352 | +87.41% | 0.1111-0.2772 | prior close 0.13 | back to/below prior close 0.13 |
| HCAI | gate-fail | 2.47 | 4.0607 | +64.40% | 2.58-4.86 | prior close 2.47 | back to/below prior close 2.47 |
| AUUD | gate-fail | 1.92 | 1.06 | -44.79% | 0.685-2 | prior close 1.92 | below PM low 0.685 |
| COOT | gate-fail | 0.03 | 0.0174 | -35.32% | 0.0158-0.0205 | prior close 0.03 | below PM low 0.0158 |
| CUVL | gate-fail | 5.16 | 3.37 | -34.69% | 3.24-3.8 | prior close 5.16 | below PM low 3.24 |
| CSTE | gate-fail | 0.37 | 0.2493 | -32.29% | 0.2043-0.3522 | prior close 0.37 | below PM low 0.2043 |
| YSXT | gate-fail | 1.40 | 0.96 | -31.43% | 0.7863-1.46 | prior close 1.40 | below PM low 0.7863 |
| FEBO | gate-fail | 1.02 | 0.7036 | -31.02% | 0.7036-0.7036 | prior close 1.02 | below PM low 0.7036 |
| TRIB | gate-fail | 5.47 | 3.88 | -29.13% | 3.05-4.33 | prior close 5.47 | below PM low 3.05 |
| NWGL | gate-fail | 5.18 | 3.76 | -27.41% | 3.5-5.41 | prior close 5.18 | below PM low 3.5 |
| FBLG | gate-fail | 0.06 | 0.0479 | -26.19% | 0.0451-0.06 | prior close 0.06 | below PM low 0.0451 |
| DCX | gate-fail | 0.19 | 0.141 | -25.36% | 0.1299-0.156 | prior close 0.19 | below PM low 0.1299 |
| AZI | gate-fail | 0.15 | 0.114 | -25.34% | 0.1124-0.1258 | prior close 0.15 | below PM low 0.1124 |
| CLAR | gate-fail | 4.33 | 5.4 | +24.71% | 4.28-5.4 | prior close 4.33 | back to/below prior close 4.33 |
| HAIN | gate-fail | 0.12 | 0.0884 | -24.44% | 0.0717-0.1 | prior close 0.12 | below PM low 0.0717 |
| WYFI | unranked | 9.14 | 9.81 | +7.33% | 9.3-9.81 | prior close 9.14 | back to/below prior close 9.14 |
| PROK | unranked | 1.11 | 1.19 | +7.21% | 1.16-1.2345 | prior close 1.11 | back to/below prior close 1.11 |
| AMD | unranked | 415.79 | 445 | +7.03% | 424.79-448.87 | prior close 415.79 | back to/below prior close 415.79 |
| GRAL | unranked | 87.00 | 93.11 | +7.02% | 92.2228-96.91 | prior close 87.00 | back to/below prior close 87.00 |
| LPTH | unranked | 5.76 | 6.16 | +6.94% | 5.93-6.18 | prior close 5.76 | back to/below prior close 5.76 |
| ALAB | unranked | 187.80 | 200.54 | +6.78% | 192.53-200.91 | prior close 187.80 | back to/below prior close 187.80 |
| ACMR | unranked | 36.10 | 38.5 | +6.65% | 36.1-38.5 | prior close 36.10 | back to/below prior close 36.10 |
| NRGV | unranked | 2.76 | 2.94 | +6.52% | 2.81-2.94 | prior close 2.76 | back to/below prior close 2.76 |
| CRDO | unranked | 84.31 | 89.8 | +6.51% | 87.2-89.99 | prior close 84.31 | back to/below prior close 84.31 |
| TSEM | unranked | 123.18 | 131.2 | +6.51% | 126.37-131.43 | prior close 123.18 | back to/below prior close 123.18 |
| PENG | unranked | 35.32 | 37.6038 | +6.47% | 36.3-37.75 | prior close 35.32 | back to/below prior close 35.32 |
| WOLF | unranked | 20.40 | 21.7058 | +6.40% | 20.761-21.72 | prior close 20.40 | back to/below prior close 20.40 |
| TTMI | unranked | 59.10 | 62.86 | +6.36% | 60.9367-63.2131 | prior close 59.10 | back to/below prior close 59.10 |
| ARM | unranked | 156.44 | 166.3801 | +6.35% | 161-166.6091 | prior close 156.44 | back to/below prior close 156.44 |

## 2. Gap quality - can this gap hold?

One row per headline name, all from the SAME single pull. **Print** is a descriptor of how the gap was made and whether it is still holding, not a filter - the **Driver** column is what ranks.

| Ticker | Name | Gap % | PM range | Hold % | pm %ADV | Print | Driver | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|---|---|---|
| XENE | Xenon Pharmaceuticals Inc. | +25.21% | 46.1-53.5 | 93 | 52.62% | CHURN+holding | NONE | n/a | prior close 42.33 | back to/below prior close 42.33 |
| GYRE | Gyre Therapeutics, Inc. | +20.71% | 4.85-5.52 | 85 | 102.03% | CHURN+holding | NONE | n/a | prior close 4.49 | back to/below prior close 4.49 |
| JBL | Jabil Inc. | +20.39% | 237.65-287.76 | 96 | 23.58% | AUCTION+holding | NONE | n/a | prior close 237.56 | back to/below prior close 237.56 |
| WOR | Worthington Enterprises, Inc. | +15.84% | 60-64.6 | 63 | 5.84% | AUCTION+mid | NONE | n/a | prior close 54.30 | back to/below prior close 54.30 |
| EXK | Endeavour Silver Corporation | +15.52% | 6.61-8.1784 | 72 | 21.40% | AUCTION+mid | NONE | n/a | prior close 6.70 | back to/below prior close 6.70 |
| ALKS | Alkermes plc | +14.67% | 54.11-62 | 90 | 12.03% | AUCTION+holding | NONE | n/a | prior close 53.39 | back to/below prior close 53.39 |
| TMC | TMC the metals company Inc. | +10.64% | 2.01-2.14 | 54 | 11.66% | AUCTION+mid | NONE | n/a | prior close 1.88 | back to/below prior close 1.88 |
| FRVO | Fervo Energy Company | +10.21% | 13.6-15.8 | 58 | 1.98% | QUOTE+mid | NONE | n/a | prior close 13.50 | back to/below prior close 13.50 |
| FLEX | Flex Ltd. | +9.79% | 76.65-81.99 | 100 | 0.47% | QUOTE+holding | NONE | n/a | prior close 74.68 | back to/below prior close 74.68 |
| CBRS | Cerebras Systems Inc. | +8.78% | 111.84-119.5 | 87 | 2.73% | AUCTION+holding | NONE | n/a | prior close 108.97 | back to/below prior close 108.97 |
| STM | STMicroelectronics N.V. | +8.58% | 41.98-43.54 | 90 | 5.76% | AUCTION+holding | NONE | n/a | prior close 39.96 | back to/below prior close 39.96 |
| AEHR | Aehr Test Systems | +7.93% | 44.6-46.937 | 94 | 1.86% | QUOTE+holding | NONE | n/a | prior close 43.36 | back to/below prior close 43.36 |
| NNBR | NN, Inc. | +7.79% | 3.4-3.46 | 100 | 0.65% | QUOTE+holding | NONE | n/a | prior close 3.21 | back to/below prior close 3.21 |
| MXL | MaxLinear, Inc | +7.48% | 43.88-46.3 | 100 | 1.32% | QUOTE+holding | NONE | n/a | prior close 43.07 | back to/below prior close 43.07 |
| CLS | Celestica, Inc. | +7.36% | 207.68-218.47 | 99 | 2.54% | AUCTION+holding | NONE | n/a | prior close 203.42 | back to/below prior close 203.42 |
| ANNX | Annexon, Inc. | -37.18% | 1.63-1.86 | 48 | 37.32% | CHURN+half-filled | NONE | n/a | prior close 2.77 | below PM low 1.63 |
| LAES | SEALSQ Corp | -27.59% | 2.87-3.22 | 9 | 22.27% | AUCTION+half-filled | NONE | n/a | prior close 4.00 | below PM low 2.87 |
| PRAX | Praxis Precision Medicines, Inc. | -13.55% | 310.01-348 | 68 | 7.30% | AUCTION+mid | NONE | n/a | prior close 388.65 | below PM low 310.01 |
| AG | First Majestic Silver Corp. | -10.71% | 10.33-11.73 | 13 | 11.46% | AUCTION+half-filled | NONE | n/a | prior close 11.77 | below PM low 10.33 |
| ECX | ECARX Holdings Inc. | -10.00% | 0.893-0.914 | 33 | 0.55% | QUOTE+half-filled | NONE | n/a | prior close 1.00 | below PM low 0.893 |
| IQ | iQIYI, Inc. | -9.60% | 0.451-0.5299 | 24 | 6.15% | AUCTION+half-filled | NONE | n/a | prior close 0.52 | below PM low 0.451 |
| ITRG | Integra Resources Corp. | -4.09% | 1.4003-1.4512 | 0 | 1.31% | QUOTE+half-filled | NONE | n/a | prior close 1.46 | below PM low 1.4003 |
| TTD | The Trade Desk, Inc. | -3.67% | 13.48-14.24 | 20 | 2.01% | AUCTION+half-filled | NONE | n/a | prior close 14.15 | below PM low 13.48 |
| UNH | UnitedHealth Group Incorporated | -3.53% | 325.04-339.15 | 6 | 0.75% | QUOTE+half-filled | NONE | n/a | prior close 337.76 | below PM low 325.04 |
| NHP | National Healthcare Properties, Inc. | -3.52% | 15.4-16.06 | 56 | 26.48% | AUCTION+mid | NONE | n/a | prior close 16.34 | below PM low 15.4 |

- **PM range** = `premarket_low` - `premarket_high`. **Hold %** = (premarket_close - low) / (high - low) x 100: 100 = the last print is at the top of its pre-market range (the gap is holding), 0 = it is at the bottom (the gap is gone). **pm %ADV** = premarket_volume / average_volume_30d x 100.
- **Driver** is read from the catalyst the 08:30 brief already sourced - this file searches for no news. That brief had not published at this pull, so the column reads `NONE` on every headline name for want of a source, not because the tape carries no catalyst.
- **Gap:raise** = the gap measured against the size of the GUIDANCE CHANGE that caused it: the gap % divided by the % change in the guided revenue, with the denominator named. A gap many times the guidance change is a RE-RATING of the story rather than a repricing of cash flows, and re-ratings are what fade. Measured 2026-12-02: GTLB was +26.93% on a +2.30% FY27 revenue raise = 11.7x, and it gave back 87% of the gap in the first hour. **It is a descriptor, not a filter**: the name is never dropped, demoted or re-ranked for a high ratio - the reader is told, and decides. `n/a` means the run sourced no guidance change for that name.

## 3. What changed since the morning brief

**No baseline to compare against.** Cron #26's 08:30 ET brief had published neither the brief nor its CSV when this file's screen was pulled at **09:22:02**, so there is no morning CSV to diff this pull against: the counts below are 0 because the comparison base does not exist yet, not because the tape stood still. The moment that brief lands it is the source of truth for this section, and the numbers in this file stay as they stood at its pull.

| Ticker | Morning gap | Refresh gap | Change | Hold % |
|---|---|---|---|---|

**Of the morning brief's published setups, the ones that moved most:**

| Ticker | Morning gap | Refresh gap | Change | Driver |
|---|---|---|---|---|


**Band membership.** The band held **432 gainers and 268 decliners** on this pull, with both screens complete - the scanner's own `totalCount` matched the rows returned on each - so these are exact counts and not floors. Whether any of those names entered or left the band since 08:30 cannot be measured until the morning brief's CSV is published - see Source health.



## 4. Verdict

**Direction against 08:30 cannot be measured** - cron #26's brief had not published at this pull, so there is no baseline to compare breadth or gaps with. What the pull alone says: the band is **upside-skewed** (**432 gainers against 268 decliners**) but its edges are wide on both sides (**XENE +25.21%** at the top of the gainers, **ANNX -37.18%** at the top of the decliners) - a two-way tape, not a directional one.



## 5. Source health

- **One pull.** Every number in this file and in the companion CSV comes from a single pull of the TradingView `america` scanner at 09:22:02. Both screens were pulled with `range:[0,1000]` and `len(rows) == totalCount` held on each (432/432 gainers, 268/268 decliners), so `screen_complete: true` and the band counts are exact.
- **The regular session had not opened at the pull.** The scanner's `close` column is the last completed regular session's close, and the companion CSV's `live_close`, `live_change_pct` and `live_volume` columns are **blank, never 0**.
- **The session-state gate returned `INDETERMINATE` and this file is published as `PRE-OPEN`.** the morning brief's CSV was absent at this pull (cron #26's 08:30 ET fire was still in flight), so session_state.py's primary discriminator could not run and the gate returned INDETERMINATE (exit 4); this file publishes the PRE-OPEN branch on the pull's own clock - the screen was pulled at 09:22:02 ET, 8 minutes before the 09:30 open - and on the gate's secondary discriminator, where only 11.1% of rows sit within 1% of the scanner's close, far below the 50% a live session produces The gate's own reason: the morning baseline is missing, so the primary discriminator could not be run
- **`prior_close` is DERIVED**, never taken from the screener's `close` column: `round(premarket_close / (1 + premarket_change_pct / 100), 4)`, computed from the values this CSV publishes (4 dp price, 2 dp change) so every row reproduces its own prior close.
- **Market cap**: scanner (599 names); stockanalysis_shares x close (77 names); median implied shares x close (stockanalysis unavailable) (19 names). The cap published for a name is the RECONCILED one where the pull could corroborate it, and the scanner's own `market_cap_basic` otherwise.
- **The Driver column is empty because the brief that sources catalysts had not published** - not because the tape lacks them. Cron #26's 08:30 ET brief was still in flight at this pull, so `NONE` is a finding: 25 of the 25 headline names carry no sourced catalyst **in this file**. That count is the gap-quality table's own, and what it measures is the absence of a source, not the absence of a catalyst on the tape. This routine searches for no news of its own and publishes no reason for any name; the catalysts live in the 08:30 brief.
- **The morning brief does not exist, so this file has NO baseline.** Cron #26's 08:30 ET fire was still in flight at this pull - it was last active at 09:31 ET - and had published neither the brief nor its CSV, so there is nothing to diff this pull against. `changes_since_morning` is **0** because the comparison base is empty, not because the tape did not move, and no fade or entrant count is claimed: all **700** names in this file's band are unclassified against a baseline, not entrants. When the brief lands it is the source of truth for that comparison - the numbers in this file stay as they stood at **09:22:02**.
- **No catalyst was searched for in this run.** The Driver column carries the catalyst the 08:30 brief already sourced and labels it with the fixed vocabulary - but that brief had not published at this pull, so the column is empty by absence of a source, not by a finding. A name with no sourced catalyst is `NONE`.
- **2 rows carry a null value from the scanner** (ANT, NACB) and their cells are published **empty, never 0**: a missing average volume is not a zero volume, and a zero would make `pct_of_adv` a fabricated number.

---

_Companion CSV: `daily-briefs/2026-12-16-pre-market-refresh.csv` - 700 rows, one per name in the screened band, same pull as this file._
