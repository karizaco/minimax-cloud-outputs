---
date: 2026-12-21
cron: 26-agentic-pre-market-brief-refresh
fire_time_et: 2026-12-21 09:20
snapshot_et: 09:27
source: TradingView america scanner
status: ok
changes_since_morning: 0
up_3pct: 342
down_3pct: 246
screen_complete: true
---

# Pre-market refresh - Monday 2026-12-21

> **RECONSTRUCTION - produced 2026-12-23 at 23:56 ET, 62 h 36 min after the 09:20 ET fire.** This routine's 09:20 ET fire on 2026-12-21 died with a platform turn failure (`CRON_TURN_FAILED` - the model's reply looped and the platform stopped the turn) after it had set the title, fetched the shared procedure and run the window check - it never reached the screen pull - so the 09:20 ET pull this slot needs was never taken and the 2026-12-21 refresh was never published. The scheduler did not re-fire this routine for that date: the 2026-12-22 and 2026-12-23 fires ran into their own conversations, and this one was resumed in place on 2026-12-23, when the live scanner had already moved on to the 2026-12-23 session. This file is a late reconstruction: **its screen of record is cron #26's own published 09:27 ET pre-market screen for 2026-12-21**, carried forward unchanged. Every number below traces to that screen, to cron #92a's 08:31 ET pre-open tape, or to the 2026-12-21 morning brief's CSV. **No post-open price is used anywhere in this file**, and the session's settled outcome is published separately in `daily-briefs/2026-12-21-post-market.md`.

One pull of the TradingView `america` scanner at **09:27:00**, before the 09:30 ET open. Both screens were pulled with the row cap at 1000 and the scanner's own `totalCount` matched the rows returned on each (342 gainers, 246 decliners), so the counts above are exact, not floors. The regular session had **not** opened at that pull, so every `live_*` column in the companion CSV is blank - the pre-market prints below are the last trades before the bell.

## Bottom line

1. **The one setup** - **CARS** (Cars.com Inc.) - a break of its pre-market high **18.85** is the trigger, invalidated by a trade back to/below prior close **12.83**; the gap is **+32.27%** at a print of **16.97**, which is 68% of its 13.02-18.85 pre-market range - its catalyst is anchored: Capital One agreed to acquire Cars.com for $17.00 per share in cash, about $993 million of equity value (Business Wire, Dec 21); the print of 16.97 is UNDER the offer price and the pre-market high of 18.85 was a stray print above it, so the market is not paying the bid - so this is a rung 1 - the class is one of the five slot: `CASH-IN+ANCHORED`.
2. **The one risk** - **KNOP** - the cash-bid complex is the setup's risk, and Knutsen's offer is the weak link in it - a NON-BINDING $12.50 per unit against a print of 11.76, a 6.3% discount, so the group is not paying these bids, and a trade back to/below the prior close says the complex is being sold and CARS goes with it: KNOP is **+17.60%** at **11.76** against a prior close of **10.00**, and a trade back to/below the prior close **10.00** says the gap is gone.
3. **The one thing to watch at the open** - **ASTS** - the morning brief's own setup was still building into the pull - ASTS printed +1.10% at the 09:08 ET pull, +8.30% at 09:18 and +14.15% at the published 09:27 ET pull - but the carrier JV carries no dollar figure, so that gap is momentum and the level test is its prior close: ASTS is **+14.15%** at a print of **32.1** against a prior close of **28.12**, inside a 28.41-32.12 pre-market range; an open above **32.1** keeps it bid, below **28.41** confirms the gap is gone.

## What to watch at the open

| Name | Prior close | PM last | PM low | PM high | Trigger | Invalidation |
|---|---|---|---|---|---|---|
| CARS | 12.83 | 16.9700 | 13.02 | 18.85 | break of PM high 18.85 | back to/below prior close 12.83 |
| KNOP | 10.00 | 11.7600 | 10.3 | 11.83 | break of PM high 11.83 | back to/below prior close 10.00 |
| ASTS | 28.12 | 32.1000 | 28.41 | 32.12 | break of PM high 32.12 | back to/below prior close 28.12 |

- **Rule 1 - the open is the verdict on the gap.** An open BELOW the last pre-market print means the gap is being sold, not bought. This refresh fires at 09:20, so it cannot apply Rule 1 - it publishes the last pre-market print and the PM low so the reader can apply it at 09:31.
- **Rule 2 - the 30-minute candle is the breakout test.** If, thirty minutes after the open, the session high is STILL the opening-range high, the gap is a fade, not a breakout; the levels in this file are then exit levels, not entry levels. This is a 10:00 check, not a 09:45 one.

## 1. Refreshed top-of-book

The +/-3% pre-market band held **342 gainers and 246 decliners** at 09:27:00. Gate A is pre-market volume of 100,000 shares, or a $200m cap with 10,000 pre-market shares; Gate B is a $100m market cap decided on the reconciled cap. **68 of the 342 band gainers and 17 of the 246 band decliners clear both gates.** The two tables below carry the top 15 gainers and the top 10 decliners of those qualifying sets - **gainers: showing 15 of 15, decliners: showing 10 of 10**.

### Top 15 gainers

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| CARS | Cars.com Inc. | 16.9700 | +32.27% | 944,525 | 113.32% | 668.1M | Technology Services | 09:27 |
| ALT | Altimmune, Inc. | 1.8100 | +29.44% | 1,617,138 | 33.14% | 272.4M | Health Technology | 09:27 |
| RR | Richtech Robotics Inc. | 0.8200 | +18.96% | 957,297 | 16.64% | 156.1M | Consumer Durables | 09:27 |
| XE | X-Energy, Inc. | 11.2800 | +18.61% | 2,344,103 | 31.22% | 3863.0M | Producer Manufacturing | 09:27 |
| KNOP | KNOT Offshore Partners LP | 11.7600 | +17.60% | 76,087 | 50.78% | 345.5M | Transportation | 09:27 |
| ASTS | AST SpaceMobile, Inc. | 32.1000 | +14.15% | 1,718,346 | 9.81% | 10969.9M | Communications | 09:27 |
| LIS | LIS Technologies Inc. | 15.9000 | +13.73% | 53,671 | n/a | 1045.9M | Producer Manufacturing | 09:27 |
| MLYS | Mineralys Therapeutics, Inc. | 14.3000 | +13.13% | 820,616 | 50.02% | 1119.4M | Health Technology | 09:27 |
| ONDS | Ondas Inc | 5.2400 | +11.97% | 3,679,066 | 9.03% | 2768.0M | Electronic Technology | 09:27 |
| SANA | Sana Biotechnology, Inc. | 2.5300 | +11.95% | 367,590 | 9.80% | 677.2M | Health Technology | 09:27 |
| SERV | Serve Robotics Inc. | 2.4100 | +11.61% | 979,186 | 18.54% | 189.8M | Producer Manufacturing | 09:27 |
| AUTL | Autolus Therapeutics plc | 0.9700 | +10.15% | 246,229 | 7.08% | 234.5M | Health Technology | 09:27 |
| RCAT | Red Cat Holdings, Inc. | 2.7600 | +9.96% | 588,966 | 6.72% | 383.9M | Technology Services | 09:27 |
| XPEV | XPeng Inc. | 10.2300 | +9.41% | 657,556 | 6.78% | 8576.7M | Consumer Durables | 09:27 |
| CRML | Critical Metals Corp. | 2.7100 | +8.60% | 658,227 | 7.79% | 602.1M | Non-Energy Minerals | 09:27 |

### Top 10 decliners

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| HEPS | D-Market Electronic Services & Trading | 1.2900 | -46.47% | 269,960 | 308.32% | 1033.1M | Technology Services | 09:27 |
| ZJYL | JIN MEDICAL INTERNATIONAL LTD. | 4.0100 | -31.45% | 21,988 | 34.76% | 925.4M | Health Technology | 09:27 |
| DH | Definitive Healthcare Corp. | 1.1500 | -19.01% | 330,857 | 56.73% | 206.3M | Technology Services | 09:27 |
| VKTX | Viking Therapeutics, Inc. | 32.1900 | -16.99% | 1,376,313 | 29.42% | 4945.3M | Health Technology | 09:27 |
| RZLV | Rezolve AI PLC | 1.4100 | -8.44% | 2,327,039 | 22.88% | 642.0M | Technology Services | 09:27 |
| EVO | Evotec SE | 1.5300 | -7.27% | 17,141 | 10.73% | 551.5M | Commercial Services | 09:27 |
| SES | SES AI Corporation | 0.4500 | -6.23% | 295,147 | 1.61% | 173.1M | Producer Manufacturing | 09:27 |
| NWCL | newcleo plc | 3.3600 | -5.35% | 22,918 | 3.78% | 1086.4M | Producer Manufacturing | 09:27 |
| ADAM | Adamas Trust, Inc. | 4.6700 | -5.08% | 30,341 | 1.47% | 444.3M | Finance | 09:27 |
| TECK | Teck Resources Ltd | 50.1300 | -4.95% | 113,755 | 3.84% | 25895.2M | Non-Energy Minerals | 09:27 |

### Thin tape

Real prints on thin books: the Gate-A-passing, Gate-B-failing names, published in full - **26 gainers and 35 decliners qualify and all 61 are shown below**. These never top a headline table.

| Ticker | Name | Pre-market | % | Pm vol | Mkt cap | Side |
|---|---|---|---|---|---|---|
| MYND | Mynd.ai, Inc. | 1.5400 | +99.97% | 57,527,085 | 4.8M | gainer |
| AMOD | Alpha Modus Holdings, Inc. | 0.1100 | +91.85% | 425,015,109 | 3.7M | gainer |
| CSBR | Champions Oncology, Inc. | 12.1600 | +80.15% | 4,417,902 | 96.3M | gainer |
| CLDI | Calidi Biotherapeutics, Inc. | 1.4000 | +47.37% | 20,101,692 | 3.3M | gainer |
| ATPC | Agape ATP Corporation | 1.6500 | +36.36% | 8,155,883 | 1.2M | gainer |
| FLD | Fold Holdings, Inc. | 0.2000 | +33.98% | 63,376,690 | 8.3M | gainer |
| DXLG | Destination XL Group, Inc. | 0.5300 | +32.14% | 30,139,032 | 22.3M | gainer |
| PETS | PetMed Express, Inc. | 1.0700 | +19.93% | 2,365,123 | 19.8M | gainer |
| TROO | TROOPS, Inc. | 0.6900 | +18.95% | 9,447,960 | 70.9M | gainer |
| VBIO | Valion Bio, Inc. | 1.9200 | +14.29% | 5,770,833 | 963648 | gainer |
| TWG | Top Wealth Group Holding Limited | 1.6200 | +14.08% | 2,418,670 | 1.6M | gainer |
| JAGU | Jaguar Uranium Corp. | 0.4600 | +13.44% | 170,195 | 8.2M | gainer |
| HDRN | Hadron Energy, Inc. | 0.2300 | +11.48% | 101,931 | 14.6M | gainer |
| MOBX | Mobix Labs, Inc. | 1.7200 | +10.97% | 273,588 | 5.2M | gainer |
| IPDN | Professional Diversity Network, Inc. | 0.9800 | +10.09% | 139,657 | 1.2M | gainer |
| VHUB | VenHub Global, Inc. | 0.1900 | +10.00% | 268,456 | 16.6M | gainer |
| RZAI | Roze AI Inc. | 0.5600 | +8.83% | 629,098 | 28.7M | gainer |
| MIRA | MIRA Pharmaceuticals, Inc. | 0.0900 | +7.18% | 517,038 | 3.6M | gainer |
| AZI | Autozi Internet Technology (Global) Ltd. | 4.3000 | +6.97% | 859,787 | 5.3M | gainer |
| DOGZ | Dogness (International) Corporation | 0.4800 | +6.84% | 6,151,973 | 8.0M | gainer |
| IMCC | IM Cannabis Corp. | 0.3900 | +6.65% | 7,858,157 | 227385 | gainer |
| CIRC | Circle8 Group, Inc. | 0.2900 | +6.30% | 20,666,901 | 32.1M | gainer |
| SLNH | Soluna Holdings, Inc. | 0.3300 | +6.06% | 298,240 | 80.2M | gainer |
| OPTT | Ocean Power Technologies, Inc. | 0.2100 | +5.28% | 8,084,841 | 682500 | gainer |
| NUR | Nuran Wireless Inc. | 0.1800 | +4.35% | 612,668 | 2.9M | gainer |
| XTIA | XTI Aerospace, Inc. | 1.0400 | +4.01% | 119,063 | 57.5M | gainer |
| OMSW | Ohmyswift Limited | 0.1500 | -73.76% | 72,625,018 | 1.1M | decliner |
| NSTR | NorthStar Earth & Space Enterprises, Inc. | 0.4600 | -64.33% | 624,106 | 83.5M | decliner |
| FFTT | Masonglory Limited | 0.2600 | -40.42% | 805,675 | 1.8M | decliner |
| HCAI | Huachen AI Parking Management Technology Holding Co., Ltd. | 0.1000 | -35.00% | 4,713,669 | 85124 | decliner |
| JUNS | Jupiter Neurosciences, Inc. | 2.2300 | -30.31% | 4,244,073 | 4.2M | decliner |
| RNAZ | TransCode Therapeutics, Inc. | 0.9700 | -22.40% | 194,635 | 21.6M | decliner |
| WFF | WF Holding Limited | 0.5500 | -20.68% | 760,327 | 502135 | decliner |
| EJH | E-Home Household Service Holdings Limited | 0.1900 | -19.53% | 413,347 | 18.1M | decliner |
| CSTE | Caesarstone Ltd. | 0.1100 | -18.76% | 486,367 | 4.7M | decliner |
| HYFM | Hydrofarm Holdings Group, Inc. | 0.2100 | -18.65% | 189,651 | 3.5M | decliner |
| GSUN | Golden Sun Technology Group Limited | 0.1200 | -14.80% | 1,207,203 | 1.4M | decliner |
| NIVF | NewGen Global Limited | 0.0100 | -14.33% | 63,480,137 | 9149 | decliner |
| BGLC | BioNexus Gene Lab Corp | 0.9800 | -14.12% | 324,460 | 4.0M | decliner |
| VJET | Flyte Aviation, Inc. | 0.2400 | -13.52% | 153,733 | 954733 | decliner |
| SRTM | Stratum Holdings Corp. | 0.0700 | -12.47% | 2,354,670 | 757827 | decliner |
| NXL | Nexalin Technology, Inc. | 0.8600 | -12.21% | 220,159 | 1.2M | decliner |
| GPUS | Hyperscale Data, Inc. | 0.1200 | -11.54% | 5,449,303 | 34.5M | decliner |
| TKLF | Tokyo Lifestyle Co., Ltd. | 1.9700 | -10.45% | 129,093 | 9.3M | decliner |
| INUV | Inuvo, Inc. | 0.1900 | -9.81% | 22,865,672 | 3.8M | decliner |
| ZBAO | Zhibao Technology Inc. | 0.1100 | -9.39% | 10,993,782 | 1.3M | decliner |
| XHG | XChange TEC.INC | 0.2500 | -9.18% | 475,687 | 12.8M | decliner |
| FBLG | FibroBiologics, Inc. | 0.0400 | -7.93% | 22,560,518 | 351488 | decliner |
| OLOX | Olenox Industries Inc. | 0.1500 | -7.54% | 1,331,476 | 1.8M | decliner |
| MBIO | Mustang Bio, Inc. | 0.2200 | -7.48% | 105,580 | 1.8M | decliner |
| LOOP | Loop Industries, Inc. | 0.1400 | -7.30% | 657,143 | 7.2M | decliner |
| HAIN | The Hain Celestial Group, Inc. | 0.0700 | -6.05% | 409,425 | 6.5M | decliner |
| SDEV | Stablecoin Development Corporation | 0.6200 | -5.96% | 367,075 | 48.5M | decliner |
| YSXT | YSX Tech. Co., Ltd | 0.8000 | -5.00% | 210,429 | 26.8M | decliner |
| HUBC | Hub Cyber Security Ltd. | 0.1200 | -4.70% | 229,088 | 116957 | decliner |
| LIDR | AEye, Inc. | 0.7600 | -4.63% | 281,471 | 37.3M | decliner |
| BZAI | Blaize Holdings, Inc. | 0.2400 | -4.53% | 937,150 | 35.9M | decliner |
| FAMI | Farmmi, Inc. Ordinary Shares | 0.2500 | -4.36% | 207,566 | 9.9M | decliner |
| WIMI | WiMi Hologram Cloud Inc. | 2.5100 | -4.29% | 467,126 | 48.2M | decliner |
| EDVA | Endovia Health Sciences, Inc. | 0.1500 | -3.27% | 146,190 | 1.7M | decliner |
| UVXY | ProShares Ultra VIX Short-Term Futures ETF | 17.3300 | -3.15% | 331,132 | n/a | decliner |

**The largest prints in this block are not market moves.** MYND is **+99.97%** on 57,527,085 pre-market shares against a $4.8M market cap - a market cap of that size is a shell by arithmetic, not a market. AMOD, OMSW, CLDI, FFTT, ATPC on this block are the same profile: recap, reverse-split, shell and micro-float events, **not themes**, and no catalyst is claimed for any of them here.

**442 band names excluded from every table for liquidity are named here so nothing is hidden.** VGAS printed **-36.20%** at **1.04** on **47,951** pre-market shares - below the 10,000-share floor Gate A sets - so it is an unverifiable print, not a market.

### Tail - refreshed

The names the gates and the table cap left out, on this pull's print (**09:27:00**) instead of the 08:30 one, ranked by `|gap|` and direction-agnostic. `gate-fail` failed the liquidity or the quality gate, `unranked` cleared both gates but did not make the headline tables. This is a watchlist, not a second set of setups - no name here is promoted into the top-of-book. The `flat-print` cohort (a gap inside 3%) is absent by construction: those names are outside the band and therefore not in this file's CSV. **30 of 563** candidates are shown, and the cohorts are mixed on purpose - the gate-failing cohort alone is 503 names deep and would read as noise.

| Ticker | Cohort | Prior close | Pre-market last | Gap % | PM range | Key level | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| MYND | gate-fail | 0.77 | 1.54 | +99.97% | 0.77-1.87 | prior close 0.77 | back to/below prior close 0.77 |
| AMOD | gate-fail | 0.06 | 0.11 | +91.85% | 0.07-0.13 | prior close 0.06 | back to/below prior close 0.06 |
| CSBR | gate-fail | 6.75 | 12.16 | +80.15% | 7.89-13.31 | prior close 6.75 | back to/below prior close 6.75 |
| OMSW | gate-fail | 0.57 | 0.15 | -73.76% | 0.05-0.87 | prior close 0.57 | below PM low 0.05 |
| NSTR | gate-fail | 1.29 | 0.46 | -64.33% | 0.4-1.47 | prior close 1.29 | below PM low 0.4 |
| CLDI | gate-fail | 0.95 | 1.4 | +47.37% | 0.86-1.58 | prior close 0.95 | back to/below prior close 0.95 |
| FFTT | gate-fail | 0.44 | 0.26 | -40.42% | 0.25-0.38 | prior close 0.44 | below PM low 0.25 |
| ATPC | gate-fail | 1.21 | 1.65 | +36.36% | 1.41-1.86 | prior close 1.21 | back to/below prior close 1.21 |
| VGAS | gate-fail | 1.63 | 1.04 | -36.20% | 1.04-1.27 | prior close 1.63 | below PM low 1.04 |
| HCAI | gate-fail | 0.15 | 0.1 | -35.00% | 0.1-0.14 | prior close 0.15 | below PM low 0.1 |
| FLD | gate-fail | 0.15 | 0.2 | +33.98% | 0.13-0.25 | prior close 0.15 | back to/below prior close 0.15 |
| DXLG | gate-fail | 0.40 | 0.53 | +32.14% | 0.49-0.7 | prior close 0.40 | back to/below prior close 0.40 |
| JUNS | gate-fail | 3.20 | 2.23 | -30.31% | 1.67-2.54 | prior close 3.20 | below PM low 1.67 |
| ZDGE | gate-fail | 3.01 | 2.15 | -28.57% | 2.02-2.25 | prior close 3.01 | below PM low 2.02 |
| RNAZ | gate-fail | 1.25 | 0.97 | -22.40% | 0.96-1.24 | prior close 1.25 | below PM low 0.96 |
| HIT | gate-fail | 0.29 | 0.23 | -21.82% | 0.23-0.29 | prior close 0.29 | below PM low 0.23 |
| SMR | unranked | 3.10 | 3.36 | +8.39% | 3.07-3.36 | prior close 3.10 | back to/below prior close 3.10 |
| TWST | unranked | 130.38 | 141.27 | +8.35% | 140-143 | prior close 130.38 | back to/below prior close 130.38 |
| DNA | unranked | 7.27 | 7.85 | +7.98% | 7.8-8.1 | prior close 7.27 | back to/below prior close 7.27 |
| URG | unranked | 0.43 | 0.46 | +7.53% | 0.44-0.48 | prior close 0.43 | back to/below prior close 0.43 |
| OKLO | unranked | 21.89 | 23.5 | +7.36% | 22.14-23.55 | prior close 21.89 | back to/below prior close 21.89 |
| TROX | unranked | 1.69 | 1.81 | +7.10% | 1.7-1.85 | prior close 1.69 | back to/below prior close 1.69 |
| PONY | unranked | 2.87 | 3.06 | +6.46% | 3.04-3.1 | prior close 2.87 | back to/below prior close 2.87 |
| ATER | unranked | 3.11 | 3.31 | +6.43% | 3.04-3.38 | prior close 3.11 | back to/below prior close 3.11 |
| AGLT | unranked | 13.49 | 14.35 | +6.38% | 14.16-14.58 | prior close 13.49 | back to/below prior close 13.49 |
| NNE | unranked | 8.04 | 8.55 | +6.34% | 8.15-8.8 | prior close 8.04 | back to/below prior close 8.04 |
| HSAI | unranked | 15.99 | 17 | +6.32% | 16.88-17.04 | prior close 15.99 | back to/below prior close 15.99 |
| TXG | unranked | 71.33 | 75.63 | +6.03% | 74.8-76.48 | prior close 71.33 | back to/below prior close 71.33 |
| LPTH | unranked | 7.27 | 7.7 | +5.91% | 7.32-7.75 | prior close 7.27 | back to/below prior close 7.27 |
| UMAC | unranked | 11.57 | 12.25 | +5.88% | 11.98-12.25 | prior close 11.57 | back to/below prior close 11.57 |

## 2. Gap quality - can this gap hold?

One row per headline name, all from the SAME single pull. **Print** is a descriptor of how the gap was made and whether it is still holding, not a filter - the **Driver** column is what ranks.

| Ticker | Name | Gap % | PM range | Hold % | pm %ADV | Print | Driver | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|---|---|---|
| CARS | Cars.com Inc. | +32.27% | 13.02-18.85 | 68 | 113.32% | CHURN+mid | CASH-IN+ANCHORED | n/a | prior close 12.83 | back to/below prior close 12.83 |
| ALT | Altimmune, Inc. | +29.44% | 1.4-1.82 | 98 | 33.14% | CHURN+holding | EARNINGS-RECONFIRM | n/a | prior close 1.40 | back to/below prior close 1.40 |
| RR | Richtech Robotics Inc. | +18.96% | 0.77-0.83 | 83 | 16.64% | AUCTION+holding | NONE | n/a | prior close 0.69 | back to/below prior close 0.69 |
| XE | X-Energy, Inc. | +18.61% | 9.8-11.43 | 91 | 31.22% | CHURN+holding | CORPORATE-EVENT | n/a | prior close 9.51 | back to/below prior close 9.51 |
| KNOP | KNOT Offshore Partners LP | +17.60% | 10.3-11.83 | 95 | 50.78% | CHURN+holding | CASH-IN+ANCHORED | n/a | prior close 10.00 | back to/below prior close 10.00 |
| ASTS | AST SpaceMobile, Inc. | +14.15% | 28.41-32.12 | 99 | 9.81% | AUCTION+holding | CORPORATE-EVENT | n/a | prior close 28.12 | back to/below prior close 28.12 |
| LIS | LIS Technologies Inc. | +13.73% | 14.51-16 | 93 | n/a | n/a+holding | NONE | n/a | prior close 13.98 | back to/below prior close 13.98 |
| MLYS | Mineralys Therapeutics, Inc. | +13.13% | 13.34-15.49 | 45 | 50.02% | CHURN+half-filled | EARNINGS-RECONFIRM | n/a | prior close 12.64 | back to/below prior close 12.64 |
| ONDS | Ondas Inc | +11.97% | 4.92-5.24 | 100 | 9.03% | AUCTION+holding | CORPORATE-EVENT+ANCHORED | n/a | prior close 4.68 | back to/below prior close 4.68 |
| SANA | Sana Biotechnology, Inc. | +11.95% | 2.25-2.6 | 80 | 9.80% | AUCTION+holding | CORPORATE-EVENT+ANCHORED | n/a | prior close 2.26 | back to/below prior close 2.26 |
| SERV | Serve Robotics Inc. | +11.61% | 2.23-2.55 | 56 | 18.54% | AUCTION+mid | NONE | n/a | prior close 2.16 | back to/below prior close 2.16 |
| AUTL | Autolus Therapeutics plc | +10.15% | 0.85-1.02 | 71 | 7.08% | AUCTION+mid | EARNINGS-RAISE+ANCHORED | n/a | prior close 0.88 | back to/below prior close 0.88 |
| RCAT | Red Cat Holdings, Inc. | +9.96% | 2.62-2.84 | 64 | 6.72% | AUCTION+mid | NONE | n/a | prior close 2.51 | back to/below prior close 2.51 |
| XPEV | XPeng Inc. | +9.41% | 10.06-10.35 | 59 | 6.78% | AUCTION+mid | NONE | n/a | prior close 9.35 | back to/below prior close 9.35 |
| CRML | Critical Metals Corp. | +8.60% | 2.53-2.74 | 86 | 7.79% | AUCTION+holding | CORPORATE-EVENT+ANCHORED | n/a | prior close 2.50 | back to/below prior close 2.50 |
| HEPS | D-Market Electronic Services & Trading | -46.47% | 1.04-1.37 | 76 | 308.32% | CHURN+mid | CORPORATE-EVENT | n/a | prior close 2.41 | below PM low 1.04 |
| ZJYL | JIN MEDICAL INTERNATIONAL LTD. | -31.45% | 3.86-4.7 | 18 | 34.76% | CHURN+half-filled | NONE | n/a | prior close 5.85 | below PM low 3.86 |
| DH | Definitive Healthcare Corp. | -19.01% | 1.02-1.67 | 20 | 56.73% | CHURN+half-filled | CASH-IN+ANCHORED | n/a | prior close 1.42 | below PM low 1.02 |
| VKTX | Viking Therapeutics, Inc. | -16.99% | 30.6-39.33 | 18 | 29.42% | AUCTION+half-filled | NONE | n/a | prior close 38.78 | below PM low 30.6 |
| RZLV | Rezolve AI PLC | -8.44% | 1.3-1.57 | 41 | 22.88% | AUCTION+half-filled | NONE | n/a | prior close 1.54 | below PM low 1.3 |
| EVO | Evotec SE | -7.27% | 1.53-1.57 | 0 | 10.73% | AUCTION+half-filled | NONE | n/a | prior close 1.65 | below PM low 1.53 |
| SES | SES AI Corporation | -6.23% | 0.43-0.46 | 67 | 1.61% | QUOTE+mid | NONE | n/a | prior close 0.48 | below PM low 0.43 |
| NWCL | newcleo plc | -5.35% | 3.25-3.84 | 19 | 3.78% | AUCTION+half-filled | NONE | n/a | prior close 3.55 | below PM low 3.25 |
| ADAM | Adamas Trust, Inc. | -5.08% | 4.61-4.95 | 18 | 1.47% | QUOTE+half-filled | NONE | n/a | prior close 4.92 | below PM low 4.61 |
| TECK | Teck Resources Ltd | -4.95% | 49.78-51.49 | 20 | 3.84% | AUCTION+half-filled | NONE | n/a | prior close 52.74 | below PM low 49.78 |

- **PM range** = `premarket_low` - `premarket_high`. **Hold %** = (premarket_close - low) / (high - low) x 100: 100 = the last print is at the top of its pre-market range (the gap is holding), 0 = it is at the bottom (the gap is gone). **pm %ADV** = premarket_volume / average_volume_30d x 100.
- **Driver** is read from the catalyst the 08:30 brief already sourced - this file searches for no news. `has_news = no` in the morning CSV is `NONE`, and so is a name whose cluster carried the news but whose own catalyst was not sourced.
- **Gap:raise** = the gap measured against the size of the GUIDANCE CHANGE that caused it: the gap % divided by the % change in the guided revenue, with the denominator named. A gap many times the guidance change is a RE-RATING of the story rather than a repricing of cash flows, and re-ratings are what fade. Measured 2026-12-02: GTLB was +26.93% on a +2.30% FY27 revenue raise = 11.7x, and it gave back 87% of the gap in the first hour. **It is a descriptor, not a filter**: the name is never dropped, demoted or re-ranked for a high ratio - the reader is told, and decides. `n/a` means the run sourced no guidance change for that name.

## 3. What changed since the morning brief

**The comparison this slot exists for could not be made against the morning brief's CSV, because this file's screen of record IS that CSV's screen.** The 09:20 ET fire that should have produced this file died with a platform turn failure at 09:21 ET - its reply looped and the platform stopped it - after it had set the title, fetched the shared procedure and run the window check, but before it reached the screen pull, so no 09:20 ET pull was ever taken. The screen published here is cron #26's own 09:27 ET pull of 2026-12-21, carried forward unchanged - it is the only full pre-open screen published for the session, and it is a LATER print than this slot's nominal pull, not an earlier one: cron #26's pull landed at 09:27 ET, seven minutes after the 09:20 ET fire, and the brief itself reached the outputs branch at 09:49 ET, after this slot had already failed. **0 of the 588 names in it moved against the morning brief's CSV, because the two are the same pull.** That is what `changes_since_morning: 0` above means, and it is not a statement that nothing moved.

**What did move is in cron #92a's 08:31 ET pre-open tape**, the session's other published pre-open print. It carries a gap for 163 names; 157 are in the morning brief's CSV, and **131** of those are comparable - the same prior close on both sides, within 1 per cent. **107 of those 131 moved more than 0.2 percentage points between 08:31 and 09:27 ET: 61 extended their gap and 46 gave it back.** Of the 89 that were up at 08:31, 46 extended and 29 gave back. The largest repricings into the open:

| Ticker | 08:31 ET gap | 09:27 ET gap | Change | Hold % at 09:27 |
|---|---|---|---|---|
| CLDI | +8.42% | +47.37% | +38.95pp | 75 |
| ALT | +7.86% | +29.44% | +21.58pp | 98 |
| NSTR | -49.63% | -64.33% | -14.70pp | 6 |
| INUV | +3.29% | -9.81% | -13.10pp | 8 |
| FFTT | -27.90% | -40.42% | -12.52pp | 8 |
| OMSW | -63.46% | -73.76% | -10.30pp | 12 |
| NUR | -5.82% | +4.35% | +10.17pp | 100 |
| FLD | +25.05% | +33.98% | +8.93pp | 58 |
| SANA | +3.54% | +11.95% | +8.41pp | 80 |
| MOBX | +3.16% | +10.97% | +7.81pp | 95 |
| BGLC | -21.86% | -14.12% | +7.74pp | 82 |
| VRXA | +11.27% | +3.69% | -7.58pp | 16 |

**The morning brief's published setups, measured the same way:** 45 of the 54 the tape covers moved more than 0.2 percentage points into the 09:27 ET screen.

| Ticker | 08:31 ET gap | 09:27 ET gap | Change | Driver |
|---|---|---|---|---|
| CLDI | +8.42% | +47.37% | +38.95pp | CORPORATE-EVENT+ANCHORED |
| ALT | +7.86% | +29.44% | +21.58pp | EARNINGS-RECONFIRM |
| NSTR | -49.63% | -64.33% | -14.70pp | NONE |
| FFTT | -27.90% | -40.42% | -12.52pp | NONE |
| OMSW | -63.46% | -73.76% | -10.30pp | NONE |
| FLD | +25.05% | +33.98% | +8.93pp | NONE |
| SANA | +3.54% | +11.95% | +8.41pp | CORPORATE-EVENT+ANCHORED |
| VRXA | +11.27% | +3.69% | -7.58pp | CASH-IN+ANCHORED |
| RNAZ | -15.68% | -22.40% | -6.72pp | NONE |
| CRML | +2.80% | +8.60% | +5.80pp | CORPORATE-EVENT+ANCHORED |
| LIS | +7.94% | +13.73% | +5.79pp | NONE |
| SMR | +3.55% | +8.39% | +4.84pp | NONE |

**Band membership.** The band went from the brief's 342 gainers / 246 decliners to 342 / 246 - the same screen, so the membership cannot have moved. Of the 588 band names the morning brief published in its CSV, **0 no longer clear the +/-3 per cent band** and **0 published names entered it**. 15 of the 92 setups the morning brief published sit outside the +/-3 per cent band at the 09:27 ET screen (BABA +2.97%, QBTS +2.88%, CRWV +2.83%, SATL +2.82%, UEC +2.81%, MP +2.73%, OCGN +2.72%, EOSE +2.70%, TMC +2.57%, SIDU +0.92%, RGTI +0.71%, TRLV -0.90%, YSS -0.97%, BRUN -1.51%, BRAI -2.97%), and cron #92a's 08:31 ET print covers 54 of the 92 in all - that is the base the movement above is measured on.

## 4. Verdict

**No clearer directional, and to the upside.** The breadth could not be compared at all: this file's screen of record IS the morning brief's own 09:27 ET screen, because the 09:20 ET pull this slot needed was never taken. What did move is in cron #92a's 08:31 ET pre-open tape - of the 131 names both prints cover on the same prior close, 107 moved more than 0.2 percentage points by 09:27 ET, 61 extending their gap and 46 giving it back, and of the 89 that were up at 08:31, 46 extended and 29 gave it back. On the band itself the screen holds 342 gainers against 246 decliners, to the upside

## 5. Source health

- **One screen of record.** Every number in this file and in the companion CSV comes from ONE pull of the TradingView `america` scanner - cron #26's 09:27:00 ET pull of 2026-12-21, carried forward unchanged because the 09:20 ET pull this slot needed was never taken. Both of that pull's screens were pulled with `range:[0,1000]` and `len(rows) == totalCount` held on each (342/342 gainers, 246/246 decliners), so `screen_complete: true` and the band counts are exact.
- **The regular session had not opened at the pull.** The scanner's `close` column is the last completed regular session's close, and the companion CSV's `live_close`, `live_change_pct` and `live_volume` columns are **blank, never 0**.
- **`prior_close` is DERIVED**, never taken from the screener's `close` column: `round(premarket_close / (1 + premarket_change_pct / 100), 4)`, computed from the values this CSV publishes (4 dp price, 2 dp change) so every row reproduces its own prior close.
- **Market cap**: the morning brief's reconciled cap (587 names); no cap published (1 names). The cap published for a name is the RECONCILED one where the pull could corroborate it, and the scanner's own `market_cap_basic` otherwise.
- **The setup slot is a rung-1 slot.** The ladder takes the first rung that is satisfiable: anchored plus one of the five classes (rung 1), then anchored plus any class whose gap is still holding at Hold 80 or better (rung 2). The slot is a LONG on a gap-up - the trigger is the pre-market high, the level that must break for the gap to extend - so a rung-1 class sitting on a gap-down name whose gap has already given back its range is not a setup.
- **The Driver is read from the morning brief's OWN sourced catalysts**, per name - `has_news = no` is `NONE`, and so is a name whose cluster carried the news but whose own catalyst was not sourced. `NONE` is a finding: 13 of the 25 headline names have no sourced catalyst.
- **The morning brief's CSV is a published-name subset, not the whole band.** It holds 865 rows (588 of them in the +/-3% band) against a band the brief counted at 588 names, so band-level fade and entrant counts cannot be derived from it: a name absent from the CSV was never published, which is not the same as having faded out of the band. **The comparison base used here is the 588 published band names**, and the fade count (0) and the entrant count (0) are stated against that base. The 0 live-band names the morning CSV never carried are reported as unclassified rather than counted as entrants.
- **No catalyst was searched for in this run.** The Driver column carries the catalyst the 08:30 brief already sourced and labels it with the fixed vocabulary. A name with no sourced catalyst is `NONE`.
- **3 rows carry a null value from the scanner** (LIS, NTH, UVXY) and their cells are published **empty, never 0**: a missing average volume is not a zero volume, and a zero would make `pct_of_adv` a fabricated number.

- **This is a reconstruction, and the comparison base is named.** The 09:20 ET fire failed before it pulled; the platform resumed this conversation 62 h 36 min later, on 2026-12-23 at 23:56 ET, when the live scanner carried the 2026-12-23 session. The screen of record is therefore cron #26's published 09:27 ET screen, not a fresh pull, and the `changes_since_morning: 0` above is that screen compared with itself. **The movement published in section 3 comes from cron #92a's 08:31 ET pre-open tape** - the session's other published pre-open print - over the 131 names both prints cover on the same prior close, within 1 per cent. 25 names were excluded from that base because the morning brief publishes the prior close rounded to 2 dp and on those sub-$1 names it differs from the tape's by more than 1 per cent, so the two gap series are not comparable; they are not counted as unchanged either.

---

_Companion CSV: `daily-briefs/2026-12-21-pre-market-refresh.csv` - 588 rows, one per name in the screened band, same pull as this file._
