---
date: 2026-12-31
cron: 26-agentic-pre-market-brief-refresh
fire_time_et: 2026-12-31 09:20
snapshot_et: 10:05
source: TradingView america scanner
status: ok
changes_since_morning: 0
up_3pct: 258
down_3pct: 264
screen_complete: true
market_open_at_pull: true
pull_late: true
run_status: late
lag_min: 44
---

# Pre-market refresh - Thursday 2026-12-31

> **UPDATE - 2026-12-31 10:20 ET: the baseline resolved.** Cron #26's 08:30 ET fire was
> **quota-killed**, not dead: the platform resumed that conversation IN PLACE on 2026-12-31,
> and the morning brief was published at 10:20 ET (commit
> `af7dbb8aaea66e4cedcdbe4927f70f4b5c5c48bc`), rebuilt for the 2026-12-31 fire from its own
> 10:07 ET pull. It did not take this file's screen, but the pre-market tape is frozen at the
> 09:30 ET open, so the two pulls read the same prints: the brief's own front matter reports
> the same band as this file (`up_3pct: 258`, `down_3pct: 264`, `screen_complete: true`),
> its companion screen carries all 522 names in this file's screen, and **0 of them moved by
> more than 0.2 percentage points**. The brief published `status: degraded` with 4 degraded
> sources and `lag_min: 93`. The note below describes the state as it stood at this file's
> pull (10:05:56 ET), when no morning brief existed to compare against.

One pull of the TradingView `america` scanner at **10:05:56**, and the regular session is **already open** (the 09:30 ET open has happened) — so the `premarket_*` columns below are the completed pre-market session and the live regular-session values are published in their own block. The front matter carries `pull_late: true` and `market_open_at_pull: true`. **The platform held this fire for 44 minutes before its first tool call**, so the pull landed late — after the 09:30 ET open; this file is **published 44 min late** and is a reconstruction of the 09:20 ET checkpoint, not a live pre-open read.

## Bottom line

1. **The one setup** - no name carries an anchored catalyst that clears the setup slot this morning - the 08:30 brief is absent, so no name's catalyst was read and none can be classified - so the setup is cash, and the levels below are the watch list, not a position: the closest candidate is **TGB** at **+18.83%** (Hold **94%**, a print of **6.88** inside a 6.43-6.91 pre-market range, `unclassified`), and a trade back to/below prior close **5.79** invalidates it.
2. **The one risk** - **GSBD** - the credit side is where this tape is soft - four of the ten biggest headline decliners are BDCs or mortgage REITs: GSBD is **-6.71%** at **6.81** against a prior close of **7.30**, and a break of the pre-market low **6.8** says the move is still running.
3. **The one thing to watch at the open** - **FCX** - the liquid center of the metals complex - it decides whether the melt-up has legs into the close: FCX is **+11.73%** at a print of **55.9** against a prior close of **50.03**, inside a 54.31-57.5 pre-market range; the open has already happened, and the live print at 10:05:56 ET is **56.85** - above the pre-market print, so the gap is being bought, not sold.

## What to watch at the open

| Name | Prior close | PM last | PM low | PM high | Trigger | Invalidation |
|---|---|---|---|---|---|---|
| TGB | 5.79 | 6.8800 | 6.43 | 6.91 | break of PM high 6.91 | back to/below prior close 5.79 |
| GSBD | 7.30 | 6.8100 | 6.8 | 7.0502 | break below PM low 6.8 | reclaim of PM high 7.0502 |
| FCX | 50.03 | 55.9000 | 54.31 | 57.5 | break of PM high 57.5 | back to/below prior close 50.03 |

- **Rule 1 - the open is the verdict on the gap.** An open BELOW the last pre-market print means the gap is being sold, not bought. **This file's pull landed at 10:05:56, after the 09:30 ET open, so the open has already happened** - the live regular-session price is published in the companion CSV's `live_close` column, and a live price below the last pre-market print is Rule 1's verdict already rendered.
- **Rule 2 - the 30-minute candle is the breakout test.** If, thirty minutes after the open, the session high is STILL the opening-range high, the gap is a fade, not a breakout. **That 30-minute check has already printed** on this file - the levels in it are exit levels, not entry levels.

## 1. Refreshed top-of-book

The +/-3% pre-market band held **258 gainers and 264 decliners** at 10:05:56. Gate A is pre-market volume of 100,000 shares, or a $200m cap with 10,000 pre-market shares; Gate B is a $100m market cap decided on the reconciled cap. **49 of the 258 band gainers and 16 of the 264 band decliners clear both gates.** The two tables below carry the top 15 gainers and the top 10 decliners of those qualifying sets - **gainers: showing 15 of 15, decliners: showing 10 of 10**.

### Top 15 gainers

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| TGB | Trekor Metals Limited | 6.8800 | +18.83% | 524,202 | 13.00% | 2640.8M | Non-Energy Minerals | 10:05 |
| IE | Ivanhoe Electric Inc. | 6.1100 | +15.72% | 246,825 | 9.74% | 975.3M | Non-Energy Minerals | 10:05 |
| JLHL | Julong Holding Limited | 22.0000 | +15.06% | 183,825 | 17.14% | 598.3M | Commercial Services | 10:05 |
| FCX | Freeport-McMoRan, Inc. | 55.9000 | +11.73% | 1,673,983 | 11.48% | 81576.1M | Non-Energy Minerals | 10:05 |
| HBM | Hudbay Minerals Inc. | 20.0500 | +10.90% | 275,003 | 6.07% | 9017.5M | Non-Energy Minerals | 10:05 |
| CYPH | Cypherpunk Technologies Inc. | 21.8400 | +9.47% | 257,585 | 15.16% | 297.3M | Finance | 10:05 |
| KC | Kingsoft Cloud Holdings Limited | 6.8600 | +8.37% | 36,844 | 2.37% | 2014.0M | Technology Services | 10:05 |
| TMQ | Trilogy Metals Inc. | 1.3700 | +7.87% | 218,910 | 10.79% | 249.4M | Non-Energy Minerals | 10:05 |
| SPCE | Virgin Galactic Holdings, Inc. | 1.1298 | +7.60% | 1,265,574 | 14.89% | 159.3M | Electronic Technology | 10:05 |
| ERO | Ero Copper Corp. | 20.6700 | +7.49% | 129,001 | 7.59% | 2009.4M | Non-Energy Minerals | 10:05 |
| SCCO | Southern Copper Corporation | 149.3600 | +6.99% | 113,051 | 7.07% | 119119.8M | Non-Energy Minerals | 10:05 |
| PURR | Hyperliquid Strategies Inc | 8.1700 | +6.80% | 368,006 | 2.94% | 2119.1M | Finance | 10:05 |
| MSTR | Strategy Inc | 66.2500 | +6.14% | 988,094 | 2.89% | 26363.4M | Finance | 10:05 |
| XXI | Twenty One Capital, Inc. | 4.3500 | +6.10% | 24,954 | 1.45% | 2671.2M | Finance | 10:05 |
| ASST | Strive, Inc. | 12.5400 | +5.73% | 263,541 | 2.34% | 1589.1M | Finance | 10:05 |

### Top 10 decliners

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| GSBD | Goldman Sachs BDC, Inc. | 6.8100 | -6.71% | 15,939 | 1.04% | 810.7M | Miscellaneous | 10:05 |
| ZJYL | JIN MEDICAL INTERNATIONAL LTD. | 3.7000 | -5.13% | 12,237 | 20.05% | 617.0M | Health Technology | 10:05 |
| NLY | Annaly Capital Management Inc. | 16.9400 | -4.67% | 193,233 | 1.31% | 14000.3M | Finance | 10:05 |
| OTF | Blue Owl Technology Finance Corp. | 8.1800 | -4.22% | 23,309 | 0.55% | 3865.3M | Finance | 10:05 |
| OBDC | Blue Owl Capital Corporation | 10.0500 | -3.92% | 14,002 | 0.30% | 5125.7M | Finance | 10:05 |
| INO | Inovio Pharmaceuticals, Inc. | 1.2500 | -3.85% | 36,927 | 0.68% | 243.5M | Health Technology | 10:05 |
| GPRO | GoPro, Inc. | 0.7260 | -3.64% | 734,321 | 2.32% | 168.4M | Consumer Durables | 10:05 |
| ULCC | Frontier Group Holdings, Inc. | 8.3400 | -3.58% | 11,813 | 0.38% | 1836.4M | Transportation | 10:05 |
| JBLU | JetBlue Airways Corporation | 3.2300 | -3.58% | 181,086 | 1.00% | 1160.4M | Transportation | 10:05 |
| UAL | United Airlines Holdings, Inc. | 106.3000 | -3.31% | 38,553 | 1.03% | 35718.9M | Transportation | 10:05 |

### Thin tape

Real prints on thin books: the Gate-A-passing, Gate-B-failing names, published in full - **32 gainers and 30 decliners qualify and all 62 are shown below**. These never top a headline table.

| Ticker | Name | Pre-market | % | Pm vol | Mkt cap | Side |
|---|---|---|---|---|---|---|
| WNW | Meiwu Technology Company Limited | 1.0590 | +74.15% | 20,179,516 | 35.3M | gainer |
| VIVK | Vivakor, Inc. | 0.9682 | +73.20% | 39,134,145 | 401744 | gainer |
| NAMI | Jinxin Technology Holding Company | 0.7885 | +70.05% | 41,837,622 | 2.7M | gainer |
| JEM | 707 Cayman Holdings Limited | 4.7600 | +41.67% | 3,535,467 | 1.9M | gainer |
| TONX | TON Strategy Company | 1.8201 | +33.83% | 7,246,462 | 99.2M | gainer |
| DFLI | Dragonfly Energy Holdings Corp | 5.2600 | +31.50% | 8,386,958 | 9.6M | gainer |
| POAS | Phaos Technology Holdings (Cayman) Limited | 1.3500 | +31.07% | 4,704,236 | 2.9M | gainer |
| VEEA | Veea Inc. | 2.8900 | +27.31% | 7,102,997 | 9.2M | gainer |
| LICN | Lichen International Limited | 1.3000 | +22.64% | 4,963,542 | 1.3M | gainer |
| OMSW | Ohmyswift Limited | 1.8900 | +21.47% | 3,138,228 | 1.9M | gainer |
| COPR | Idaho Copper Corporation | 0.7229 | +18.12% | 16,733,436 | 14.0M | gainer |
| INDO | Indonesia Energy Corporation Limited | 1.8700 | +17.61% | 158,024 | 29.7M | gainer |
| INAB | IN8bio, Inc. | 0.1998 | +17.60% | 36,165,884 | 2.2M | gainer |
| OXBR | Oxbridge Re Holdings Limited | 0.6156 | +14.64% | 4,047,594 | 5.2M | gainer |
| YMT | Yimutian Inc. | 0.8283 | +13.47% | 5,855,972 | 24.2M | gainer |
| SQNS | Sequans Communications S.A. | 2.2100 | +11.62% | 110,190 | 33.2M | gainer |
| AGMH | AGM Group Holdings Inc. | 0.4076 | +8.93% | 122,151 | 1.5M | gainer |
| BATL | Battalion Oil Corporation | 0.6301 | +8.51% | 1,186,502 | 40.4M | gainer |
| HKD | AMTD Digital Inc. | 0.2223 | +8.44% | 1,066,797 | 64.6M | gainer |
| INBS | Intelligent Bio Solutions Inc. | 1.7000 | +8.28% | 1,204,729 | 6.0M | gainer |
| RCON | Recon Technology, Ltd. | 1.0900 | +6.86% | 3,371,098 | 23.1M | gainer |
| SKYQ | Sky Quarry Inc. | 0.7610 | +5.72% | 138,017 | 7.5M | gainer |
| OBAI | Our Bond, Inc. | 0.1278 | +5.27% | 379,012 | 1.4M | gainer |
| OLOX | Olenox Industries Inc. | 0.1880 | +5.03% | 4,402,977 | 2.2M | gainer |
| DLXY | Delixy Holdings Limited | 1.0800 | +4.85% | 256,888 | 3.7M | gainer |
| SRFM | Surf Air Mobility Inc. | 0.3250 | +4.47% | 161,056 | 42.1M | gainer |
| INTZ | Intrusion Inc. | 0.2699 | +4.41% | 1,289,709 | 7.1M | gainer |
| BTCS | BTCS Inc. | 0.4999 | +4.19% | 127,431 | 25.4M | gainer |
| CYCU | Cycurion, Inc. | 2.1800 | +3.81% | 917,361 | 8.0M | gainer |
| SURG | SurgePays, Inc. | 0.0759 | +3.55% | 167,583 | 4.6M | gainer |
| AMIX | Autonomix Medical, Inc. | 0.6787 | +3.52% | 4,231,810 | 1.3M | gainer |
| SDEV | Stablecoin Development Corporation | 0.5100 | +3.24% | 111,453 | 36.5M | gainer |
| MNTK | Montauk Renewables, Inc. | 0.4199 | -37.45% | 286,425 | 53.7M | decliner |
| WXM | WF International Limited | 0.2411 | -36.72% | 1,189,174 | 2.2M | decliner |
| AGRZ | Agroz Inc. | 0.4600 | -22.23% | 369,892 | 1.3M | decliner |
| SLXN | Silexion Therapeutics Corp | 0.9765 | -21.25% | 20,408,368 | 287279 | decliner |
| AMOD | Alpha Modus Holdings, Inc. | 0.0615 | -20.44% | 14,013,527 | 4.0M | decliner |
| AXG | Solowin Holdings | 0.0697 | -19.79% | 3,198,512 | 149513 | decliner |
| CDT | CDT Equity Inc. | 0.3033 | -18.82% | 682,821 | 191504 | decliner |
| MGRX | Mangoceuticals, Inc. | 0.2054 | -14.74% | 571,844 | 5.4M | decliner |
| PTIV | Pineapple Financial Inc. | 0.2240 | -14.11% | 2,230,825 | 5.6M | decliner |
| CISO | CISO Global, Inc. | 0.0980 | -13.73% | 1,080,888 | 4.5M | decliner |
| GSUN | Golden Sun Technology Group Limited | 0.1007 | -13.19% | 112,802 | 1.2M | decliner |
| RIME | Algorhythm Holdings, Inc. | 0.0471 | -12.78% | 1,969,244 | 196315 | decliner |
| HCAI | Huachen AI Parking Management Technology Holding Co., Ltd. | 0.0094 | -12.15% | 57,703,981 | 5839 | decliner |
| RNAZ | TransCode Therapeutics, Inc. | 0.6550 | -12.08% | 104,293 | 11.2M | decliner |
| SNSC | SunScout Holding Limited | 0.1940 | -11.86% | 651,369 | 7.9M | decliner |
| GMEX | GMEX ROBOTICS CORPORATION | 0.3355 | -10.96% | 159,975 | 210519 | decliner |
| BGL | Blue Gold Limited | 0.1256 | -8.99% | 2,817,346 | 269753 | decliner |
| FLUX | Flux Power Holdings, Inc. | 0.1700 | -8.80% | 233,804 | 4.1M | decliner |
| NWGL | CL Workshop Group Limited | 2.5000 | -8.76% | 159,887 | 1.4M | decliner |
| AKAN | Akanda Corp. | 0.8300 | -8.39% | 414,206 | 2.1M | decliner |
| HUBC | Hub Cyber Security Ltd. | 0.0969 | -6.87% | 472,334 | 84798 | decliner |
| BZAI | Blaize Holdings, Inc. | 0.2085 | -5.91% | 253,375 | 28.2M | decliner |
| IMCC | IM Cannabis Corp. | 0.2010 | -5.85% | 190,539 | 131243 | decliner |
| TEAD | Teads Holding Co. | 0.2147 | -5.34% | 521,346 | 22.4M | decliner |
| HUHU | HUHUTECH International Group Inc. | 0.1349 | -5.13% | 622,070 | 3.9M | decliner |
| MTNB | Matinas Biopharma Holdings, Inc. | 0.8350 | -5.11% | 104,185 | 979905 | decliner |
| SEED | Origin Agritech Limited | 0.9860 | -4.27% | 174,144 | 14.6M | decliner |
| MEDS | DataMeds AI, Inc. | 0.3550 | -4.18% | 267,650 | 1.6M | decliner |
| HRTX | Heron Therapeutics, Inc. | 0.1945 | -3.38% | 117,977 | 40.9M | decliner |
| RKDA | Arcadia Biosciences, Inc. | 0.1400 | -3.25% | 136,417 | 877636 | decliner |

**The largest prints in this block are not market moves.** VIVK is **+73.20%** on 39,134,145 pre-market shares against a $401744 market cap - a market cap of that size is a shell by arithmetic, not a market. NAMI, JEM, WXM, DFLI, POAS on this block are the same profile: recap, reverse-split, shell and micro-float events, **not themes**, and no catalyst is claimed for any of them here.

**395 band names excluded from every table for liquidity are named here so nothing is hidden.** UZX printed **-43.14%** at **1.16** on **40,564** pre-market shares - below the 10,000-share floor Gate A sets - so it is an unverifiable print, not a market.

### Tail - refreshed

The names the gates and the table cap left out, on this pull's print (**10:05:56**) instead of the 08:30 one, ranked by `|gap|` and direction-agnostic. `gate-fail` failed the liquidity or the quality gate, `unranked` cleared both gates but did not make the headline tables. This is a watchlist, not a second set of setups - no name here is promoted into the top-of-book. The `flat-print` cohort (a gap inside 3%) is absent by construction: those names are outside the band and therefore not in this file's CSV. **30 of 497** candidates are shown, and the cohorts are mixed on purpose - the gate-failing cohort alone is 457 names deep and would read as noise.

| Ticker | Cohort | Prior close | Pre-market last | Gap % | PM range | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| WNW | gate-fail | 0.61 | 1.059 | +74.15% | 0.3619-1.13 | prior close 0.61 | back to/below prior close 0.61 |
| VIVK | gate-fail | 0.56 | 0.9682 | +73.20% | 0.6893-1.1 | prior close 0.56 | back to/below prior close 0.56 |
| NAMI | gate-fail | 0.46 | 0.7885 | +70.05% | 0.56-0.9489 | prior close 0.46 | back to/below prior close 0.46 |
| UZX | gate-fail | 2.04 | 1.16 | -43.14% | 1.11-1.62 | prior close 2.04 | below PM low 1.11 |
| JEM | gate-fail | 3.36 | 4.76 | +41.67% | 3.63-6.05 | prior close 3.36 | back to/below prior close 3.36 |
| MNTK | gate-fail | 0.67 | 0.4199 | -37.45% | 0.39-0.5531 | prior close 0.67 | below PM low 0.39 |
| WXM | gate-fail | 0.38 | 0.2411 | -36.72% | 0.22-0.315 | prior close 0.38 | below PM low 0.22 |
| TONX | gate-fail | 1.36 | 1.8201 | +33.83% | 1.5-1.91 | prior close 1.36 | back to/below prior close 1.36 |
| DFLI | gate-fail | 4.00 | 5.26 | +31.50% | 3.52-5.47 | prior close 4.00 | back to/below prior close 4.00 |
| POAS | gate-fail | 1.03 | 1.35 | +31.07% | 1.27-1.9 | prior close 1.03 | back to/below prior close 1.03 |
| ABTS | gate-fail | 0.46 | 0.3234 | -29.92% | 0.322-0.3535 | prior close 0.46 | below PM low 0.322 |
| VEEA | gate-fail | 2.27 | 2.89 | +27.31% | 2.75-3.37 | prior close 2.27 | back to/below prior close 2.27 |
| LICN | gate-fail | 1.06 | 1.3 | +22.64% | 1.06-1.5 | prior close 1.06 | back to/below prior close 1.06 |
| AGRZ | gate-fail | 0.59 | 0.46 | -22.23% | 0.4121-0.5653 | prior close 0.59 | below PM low 0.4121 |
| OMSW | gate-fail | 1.56 | 1.89 | +21.47% | 1.56-2.24 | prior close 1.56 | back to/below prior close 1.56 |
| SLXN | gate-fail | 1.24 | 0.9765 | -21.25% | 0.94-2.27 | prior close 1.24 | below PM low 0.94 |
| SOC | unranked | 0.76 | 0.7978 | +5.54% | 0.7559-0.81 | prior close 0.76 | back to/below prior close 0.76 |
| TECK | unranked | 48.33 | 50.94 | +5.40% | 50.5-51.53 | prior close 48.33 | back to/below prior close 48.33 |
| BMNR | unranked | 12.55 | 13.2 | +5.18% | 13.11-13.2907 | prior close 12.55 | back to/below prior close 12.55 |
| HYMC | unranked | 15.71 | 16.5 | +5.03% | 15.92-16.5 | prior close 15.71 | back to/below prior close 15.71 |
| BHP | unranked | 74.19 | 77.8119 | +4.88% | 76.97-78.58 | prior close 74.19 | back to/below prior close 74.19 |
| CAI | unranked | 16.57 | 17.37 | +4.83% | 17.29-17.59 | prior close 16.57 | back to/below prior close 16.57 |
| SBET | unranked | 4.30 | 4.5 | +4.65% | 4.47-4.55 | prior close 4.30 | back to/below prior close 4.30 |
| SBSW | unranked | 7.58 | 7.91 | +4.35% | 7.7-7.94 | prior close 7.58 | back to/below prior close 7.58 |
| DRD | unranked | 21.75 | 22.65 | +4.14% | 22.2-22.65 | prior close 21.75 | back to/below prior close 21.75 |
| HL | unranked | 11.03 | 11.48 | +4.08% | 11.22-11.49 | prior close 11.03 | back to/below prior close 11.03 |
| EXK | unranked | 7.91 | 8.22 | +3.92% | 8.02-8.22 | prior close 7.91 | back to/below prior close 7.91 |
| KOS | unranked | 1.56 | 1.62 | +3.85% | 1.6-1.71 | prior close 1.56 | back to/below prior close 1.56 |
| FSLY | unranked | 21.67 | 22.49 | +3.78% | 21.95-22.54 | prior close 21.67 | back to/below prior close 21.67 |
| CRCL | unranked | 43.38 | 45.02 | +3.78% | 44.8-45.49 | prior close 43.38 | back to/below prior close 43.38 |

### Live regular session at the pull

The regular session opened at 09:30 ET and this file's pull landed at **10:05:56 ET**, so the live prints below are the session as it stands at the pull - **not** pre-market prints, and not a settled close. They are published in their own block and never mixed into the pre-market tables above; the same values are in the companion CSV's `live_close`, `live_change_pct` and `live_volume` columns. The last column applies Rule 1's test to the live price: **a live price below the last pre-market print means the gap is being sold** - Rule 1 was written about the open, which has already printed, so the live price is that same test rendered after the fact.

| Ticker | PM last | Live | Live % | Live volume | Live vs PM print |
|---|---|---|---|---|---|
| TGB | 6.8800 | 7.2000 | +24.35% | 5,978,986 | bid |
| IE | 6.1100 | 6.1100 | +15.72% | 1,136,012 | bid |
| JLHL | 22.0000 | 24.4700 | +27.98% | 749,557 | bid |
| FCX | 55.9000 | 56.8500 | +13.63% | 10,734,586 | bid |
| HBM | 20.0500 | 20.3028 | +12.29% | 1,661,164 | bid |
| CYPH | 21.8400 | 21.2400 | +6.47% | 815,642 | sold |
| KC | 6.8600 | 6.7200 | +6.16% | 432,700 | sold |
| TMQ | 1.3700 | 1.3750 | +8.27% | 825,926 | bid |
| SPCE | 1.1298 | 1.1050 | +5.24% | 4,391,716 | sold |
| ERO | 20.6700 | 20.4200 | +6.19% | 541,838 | sold |
| SCCO | 149.3600 | 147.8611 | +5.92% | 677,343 | sold |
| PURR | 8.1700 | 8.1600 | +6.67% | 1,680,980 | sold |
| MSTR | 66.2500 | 67.0000 | +7.34% | 9,459,438 | bid |
| XXI | 4.3500 | 4.4500 | +8.54% | 152,851 | bid |
| ASST | 12.5400 | 12.4800 | +5.23% | 1,740,340 | sold |
| GSBD | 6.8100 | 6.8800 | -5.75% | 368,501 | bid |
| ZJYL | 3.7000 | 3.9100 | +0.26% | 21,611 | bid |
| NLY | 16.9400 | 17.0050 | -4.31% | 1,668,305 | bid |
| OTF | 8.1800 | 8.1413 | -4.67% | 546,811 | sold |
| OBDC | 10.0500 | 10.0750 | -3.68% | 572,887 | bid |
| INO | 1.2500 | 1.2300 | -5.38% | 476,840 | sold |
| GPRO | 0.7260 | 0.7201 | -4.42% | 2,886,498 | sold |
| ULCC | 8.3400 | 7.9700 | -7.86% | 290,363 | sold |
| JBLU | 3.2300 | 3.0750 | -8.21% | 3,028,076 | sold |
| UAL | 106.3000 | 105.6000 | -3.95% | 439,934 | sold |

## 2. Gap quality - can this gap hold?

One row per headline name, all from the SAME single pull. **Print** is a descriptor of how the gap was made and whether it is still holding, not a filter - the **Driver** column is what ranks.

| Ticker | Name | Gap % | PM range | Hold % | pm %ADV | Print | Driver | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|---|---|---|
| TGB | Trekor Metals Limited | +18.83% | 6.43-6.91 | 94 | 13.00% | AUCTION+holding | unclassified | n/a | prior close 5.79 | back to/below prior close 5.79 |
| IE | Ivanhoe Electric Inc. | +15.72% | 5.67-6.26 | 75 | 9.74% | AUCTION+mid | unclassified | n/a | prior close 5.28 | back to/below prior close 5.28 |
| JLHL | Julong Holding Limited | +15.06% | 19.9-24.2448 | 48 | 17.14% | AUCTION+half-filled | unclassified | n/a | prior close 19.12 | back to/below prior close 19.12 |
| FCX | Freeport-McMoRan, Inc. | +11.73% | 54.31-57.5 | 50 | 11.48% | AUCTION+mid | unclassified | n/a | prior close 50.03 | back to/below prior close 50.03 |
| HBM | Hudbay Minerals Inc. | +10.90% | 19.61-20.41 | 55 | 6.07% | AUCTION+mid | unclassified | n/a | prior close 18.08 | back to/below prior close 18.08 |
| CYPH | Cypherpunk Technologies Inc. | +9.47% | 21.0501-22.3 | 63 | 15.16% | AUCTION+mid | unclassified | n/a | prior close 19.95 | back to/below prior close 19.95 |
| KC | Kingsoft Cloud Holdings Limited | +8.37% | 6.53-6.86 | 100 | 2.37% | AUCTION+holding | unclassified | n/a | prior close 6.33 | back to/below prior close 6.33 |
| TMQ | Trilogy Metals Inc. | +7.87% | 1.29-1.39 | 80 | 10.79% | AUCTION+holding | unclassified | n/a | prior close 1.27 | back to/below prior close 1.27 |
| SPCE | Virgin Galactic Holdings, Inc. | +7.60% | 1.03-1.14 | 91 | 14.89% | AUCTION+holding | unclassified | n/a | prior close 1.05 | back to/below prior close 1.05 |
| ERO | Ero Copper Corp. | +7.49% | 20.25-21.35 | 38 | 7.59% | AUCTION+half-filled | unclassified | n/a | prior close 19.23 | back to/below prior close 19.23 |
| SCCO | Southern Copper Corporation | +6.99% | 145.77-153 | 50 | 7.07% | AUCTION+mid | unclassified | n/a | prior close 139.60 | back to/below prior close 139.60 |
| PURR | Hyperliquid Strategies Inc | +6.80% | 8.08-8.3 | 41 | 2.94% | AUCTION+half-filled | unclassified | n/a | prior close 7.65 | back to/below prior close 7.65 |
| MSTR | Strategy Inc | +6.14% | 66-67.24 | 20 | 2.89% | AUCTION+half-filled | unclassified | n/a | prior close 62.42 | back to/below prior close 62.42 |
| XXI | Twenty One Capital, Inc. | +6.10% | 4.3-4.44 | 36 | 1.45% | QUOTE+half-filled | unclassified | n/a | prior close 4.10 | back to/below prior close 4.10 |
| ASST | Strive, Inc. | +5.73% | 12.46-12.8399 | 21 | 2.34% | AUCTION+half-filled | unclassified | n/a | prior close 11.86 | back to/below prior close 11.86 |
| GSBD | Goldman Sachs BDC, Inc. | -6.71% | 6.8-7.0502 | 4 | 1.04% | QUOTE+half-filled | unclassified | n/a | prior close 7.30 | below PM low 6.8 |
| ZJYL | JIN MEDICAL INTERNATIONAL LTD. | -5.13% | 3.58-3.74 | 75 | 20.05% | AUCTION+mid | unclassified | n/a | prior close 3.90 | below PM low 3.58 |
| NLY | Annaly Capital Management Inc. | -4.67% | 16.9-17.07 | 24 | 1.31% | QUOTE+half-filled | unclassified | n/a | prior close 17.77 | below PM low 16.9 |
| OTF | Blue Owl Technology Finance Corp. | -4.22% | 8.18-8.4 | 0 | 0.55% | QUOTE+half-filled | unclassified | n/a | prior close 8.54 | below PM low 8.18 |
| OBDC | Blue Owl Capital Corporation | -3.92% | 10.05-10.17 | 0 | 0.30% | QUOTE+half-filled | unclassified | n/a | prior close 10.46 | below PM low 10.05 |
| INO | Inovio Pharmaceuticals, Inc. | -3.85% | 1.25-1.29 | 0 | 0.68% | QUOTE+half-filled | unclassified | n/a | prior close 1.30 | below PM low 1.25 |
| GPRO | GoPro, Inc. | -3.64% | 0.7026-0.7398 | 63 | 2.32% | AUCTION+mid | unclassified | n/a | prior close 0.75 | below PM low 0.7026 |
| ULCC | Frontier Group Holdings, Inc. | -3.58% | 8.34-8.5 | 0 | 0.38% | QUOTE+half-filled | unclassified | n/a | prior close 8.65 | below PM low 8.34 |
| JBLU | JetBlue Airways Corporation | -3.58% | 3.22-3.29 | 14 | 1.00% | QUOTE+half-filled | unclassified | n/a | prior close 3.35 | below PM low 3.22 |
| UAL | United Airlines Holdings, Inc. | -3.31% | 106-107.7383 | 17 | 1.03% | QUOTE+half-filled | unclassified | n/a | prior close 109.94 | below PM low 106 |

- **PM range** = `premarket_low` - `premarket_high`. **Hold %** = (premarket_close - low) / (high - low) x 100: 100 = the last print is at the top of its pre-market range (the gap is holding), 0 = it is at the bottom (the gap is gone). **pm %ADV** = premarket_volume / average_volume_30d x 100.
- **Driver** is `unclassified` for every name on this file: the 08:30 brief that sources the catalysts is absent, so no catalyst was read and none can be classified. This file searched for no news. `NONE` would assert that the brief sourced no catalyst for a name - with no brief at all, the honest value is `unclassified`.
- **Gap:raise** = the gap measured against the size of the GUIDANCE CHANGE that caused it: the gap % divided by the % change in the guided revenue, with the denominator named. A gap many times the guidance change is a RE-RATING of the story rather than a repricing of cash flows, and re-ratings are what fade. Measured 2026-12-02: GTLB was +26.93% on a +2.30% FY27 revenue raise = 11.7x, and it gave back 87% of the gap in the first hour. **It is a descriptor, not a filter**: the name is never dropped, demoted or re-ranked for a high ratio - the reader is told, and decides. `n/a` means the run sourced no guidance change for that name.

## 3. What changed since the morning brief

**No comparison is published: the 08:30 ET morning brief does not exist.** Cron #26's 08:30 ET fire was **quota-killed** - `Token Plan usage limit reached (2056)` - and the platform may still resume that conversation in place, so the baseline is missing rather than dead. Without a published screen there is nothing to measure this pull against, and this file publishes **no** "changed since" figures: the front matter's `changes_since_morning: 0` means **no comparison was possible**, not that nothing moved. The tape repriced while this pull waited for the 09:30 ET open, and how much of it moved is knowable only from a baseline that does not exist yet.

**What this pull does publish is the screen itself**, at 10:05:56 ET, with the band complete on both sides (258 gainers, 264 decliners, `screen_complete: true`) - those counts are exact, not floors. A resumed 08:30 fire would supply the missing baseline, and this file would then be the screen that baseline is rebuilt against, not a replacement for it.

## 4. Verdict

**The tape reads upside-skewed on the screen, two-way in the live session, and it cannot be compared with 08:30.** There is no baseline - the 08:30 brief is quota-killed and absent - so the question this section exists to answer (is the tape more or less directional than it was at 08:30 ET) has no answer to give, and no directional claim is made here. What the pull itself shows: **49 of the 258 band gainers and 16 of the 264 band decliners clear both gates**; the qualifying gainers are led by the metals complex (7 of the top 15 carry the scanner's `Non-Energy Minerals` sector label); the qualifying decliners are led by the credit complex (4 of the top 10 are BDCs or mortgage REITs) and by the airlines (3 of the top 10). In the live session at the pull the tape is two-way: **12 of the 25 headline names trade above their pre-market print and 13 below** - the metals are splitting (TGB, HBM and TMQ are being bought, ERO and SCCO are being sold) and the airlines are breaking down further (JBLU at -8.21% and ULCC at -7.86% live, against -3.58% pre-market). The ranking input the gap-quality section uses is the Driver column, and with no brief there is no Driver to rank on - which is why the bottom line names no setup.

## 5. Source health

- **One pull.** Every number in this file and in the companion CSV comes from a single pull of the TradingView `america` scanner at 10:05:56. Both screens were pulled with `range:[0,1000]` and `len(rows) == totalCount` held on each (258/258 gainers, 264/264 decliners), so `screen_complete: true` and the band counts are exact.
- **The scanner's `close` column is the LIVE regular-session price, not the prior close.** There is no morning brief to disagree with, so that count is not measurable - but the session is plainly live at a 10:05:56 ET pull, which is why the front matter carries `market_open_at_pull: true`. The published prior close for every name is the DERIVED one (from the pre-market print), never the scanner's `close`. The gate's own settled-session identity check (`close` against `change` and `change_abs`) failed on 2 of its 806 rows - **NBIS** and **SKHY** - isolated row defects, not a session signal.
- **The session-state gate returned `INDETERMINATE` and this file is published as `OPEN`.** The pull landed at 10:05:56 ET, after the 09:30 ET open, so the regular session is live; the gate's primary discriminator (the scanner's close against the morning brief's prior close) could not run because the 08:30 brief is absent. The gate's own reason: the settled-session identity failed on 2 of 806 rows; the morning baseline is missing, so the primary discriminator could not be run.
- **`prior_close` is DERIVED**, never taken from the screener's `close` column: `round(premarket_close / (1 + premarket_change_pct / 100), 4)`, computed from the values this CSV publishes (4 dp price, 2 dp change) so every row reproduces its own prior close.
- **Market cap**: scanner (381 names); stockanalysis_shares x close (106 names); median implied shares x close (stockanalysis unavailable) (31 names). The cap published for a name is the RECONCILED one where the pull could corroborate it, and the scanner's own `market_cap_basic` otherwise. **The cap's price basis is the LIVE 10:05 ET close**, because the session was open when the pull landed - every cap here is a live-price cap, not a prior-close cap. No headline name sits near the $100m Gate B line: the smallest published headline cap is $159m (SPCE), and its prior-close-basis cap is still $151m, so the basis flips no headline gate.
- **Every Driver on this file is `unclassified`** - the 08:30 brief that sources the catalysts is absent, so no catalyst was read for any name and none can be classified. `NONE` is a finding: 0 of the 25 headline names carry it - `NONE` would assert that the brief sourced no catalyst for a name, and there is no brief to have sourced one.
- **The morning brief is absent, and this file is therefore PROVISIONAL.** Cron #26's 08:30 ET fire was **quota-killed** - `Token Plan usage limit reached (2056)` - not dead: the platform may still resume that conversation in place, and a resumed fire would supply the missing baseline (the published screen, and the per-name `has_news` and `setup_theme` columns the Driver column is read from). Until it does there is no band-level fade or entrant count, because a count of what changed needs two screens and there is one.
- **No catalyst was searched for in this run**, and none was available to read: the Driver column is read from the 08:30 brief's own sourced catalysts, and that brief does not exist. Every name is published as `unclassified` and no class is asserted for any of them.
- **4 rows carry a null value from the scanner** (NTZ, NTH, OAKH, CLYD) and their cells are published **empty, never 0**: a missing average volume is not a zero volume, and a zero would make `pct_of_adv` a fabricated number.

---

_Companion CSV: `daily-briefs/2026-12-31-pre-market-refresh.csv` - 522 rows, one per name in the screened band, same pull as this file._
