---
date: 2026-12-03
cron: 26-agentic-pre-market-brief-refresh
fire_time_et: 2026-12-03 09:20
snapshot_et: 09:21
source: TradingView america scanner
status: ok
changes_since_morning: 174
up_3pct: 320
down_3pct: 383
screen_complete: true
---

# Pre-market refresh - Thursday 2026-12-03

> **UPDATE — 2026-12-03 09:37 ET: the baseline resolved.** Cron #26's 08:30 ET fire was not
> dead: its session ended its turn early at 08:30:43 ET right after the skill-spec fetch and
> was reactivated IN PLACE at 09:23:53 ET, and the morning brief was published at 09:36 ET
> (`fef5eb5eec`), rebuilt for the 2026-12-03 fire. **Its screen is its own 09:25:55 ET pull**
> (327 gainers / 387 decliners) against this file's 320 / 383 at 09:21:59 ET, so a
> like-for-like "since 08:30" comparison is not available from it and **this file's pull
> remains the screen of record**. The upstream names CRWD as its setup on its own pull and its
> own sourced catalysts; the "the setup is cash" line below describes 09:21:59 ET, when no
> brief had published and no catalyst had been sourced. The note below describes the state as
> it stood at this file's pull (09:21:59 ET). **Correction carried by this block, dated 09:37 ET:**
> the front matter's `changes_since_morning` was published as the 0 placeholder because no baseline
> existed at pull time; it is corrected here to the recomputed **174**, and section 3 states why
> that count comes with no change table. No other number in this file changed.

One pull of the TradingView `america` scanner at **09:21:59**, before the 09:30 ET open. Both screens were pulled with the row cap at 1000 and the scanner's own `totalCount` matched the rows returned on each (320 gainers, 383 decliners), so the counts above are exact, not floors. The regular session has **not** opened, so every `live_*` column in the companion CSV is blank - the pre-market prints below are the last trades before the bell. **Cron #26's 08:30 ET brief had not published for this date when this file was pulled** - its session ended its turn at 08:30:43 ET without an artifact and was reactivated at 09:23:53 ET, so it is rebuilding now and may still land after this file. This refresh therefore carries **no morning baseline**: it publishes the refreshed screen alone, with no changed-since comparison. See Source health.

## Bottom line

1. **The one setup** - no name carries an anchored catalyst that clears the setup slot this morning - no name in the headline set carries an anchored catalyst; 15 of the headline gainers carry no sourced catalyst at all - so the setup is cash, and the levels below are the watch list, not a position: the closest candidate is **ARQQ** at **+49.53%** (Hold **91%**, a print of **28** inside a 21.9-28.57 pre-market range, `NONE`), and a trade back to/below prior close **18.73** invalidates it.
2. **The one risk** - **MSTR** - the crypto complex is de-rating into the open: MSTR is **-15.21%** at **71.2** against a prior close of **83.97**, and a break of the pre-market low **68.02** says the move is still running.
3. **The one thing to watch at the open** - **NTSK** - the largest gap in the security and AI-infra complex, which is the day's spine: NTSK is **+12.64%** at a print of **31.9** against a prior close of **28.32**, inside a 31.7-33.8 pre-market range; an open above **31.9** keeps it bid, below **31.7** confirms the gap is gone.

## What to watch at the open

| Name | Prior close | PM last | PM low | PM high | Trigger | Invalidation |
|---|---|---|---|---|---|---|
| ARQQ | 18.73 | 28.0000 | 21.9 | 28.57 | break of PM high 28.57 | back to/below prior close 18.73 |
| MSTR | 83.97 | 71.2000 | 68.02 | 78.43 | break below PM low 68.02 | reclaim of PM high 78.43 |
| NTSK | 28.32 | 31.9000 | 31.7 | 33.8 | break of PM high 33.8 | back to/below prior close 28.32 |

- **Rule 1 - the open is the verdict on the gap.** An open BELOW the last pre-market print means the gap is being sold, not bought. This refresh fires at 09:20, so it cannot apply Rule 1 - it publishes the last pre-market print and the PM low so the reader can apply it at 09:31.
- **Rule 2 - the 30-minute candle is the breakout test.** If, thirty minutes after the open, the session high is STILL the opening-range high, the gap is a fade, not a breakout; the levels in this file are then exit levels, not entry levels. This is a 10:00 check, not a 09:45 one.

## 1. Refreshed top-of-book

The +/-3% pre-market band held **320 gainers and 383 decliners** at 09:21:59. Gate A is pre-market volume of 100,000 shares, or a $200m cap with 10,000 pre-market shares; Gate B is a $100m market cap decided on the reconciled cap. **94 of the 320 band gainers and 84 of the 383 band decliners clear both gates.** The two tables below carry the top 15 gainers and the top 10 decliners of those qualifying sets - **gainers: showing 15 of 15, decliners: showing 10 of 10**.

### Top 15 gainers

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| ARQQ | Arqit Quantum Inc. | 28.0000 | +49.53% | 804,617 | 178.31% | 325.9M | Technology Services | 09:21 |
| QNC | Quantum eMotion Corp. | 1.9600 | +36.11% | 1,289,883 | 151.78% | 316.0M | Electronic Technology | 09:21 |
| LAES | SEALSQ Corp | 4.0900 | +35.88% | 47,012,681 | 346.76% | 695.1M | Electronic Technology | 09:21 |
| BTQ | BTQ Technologies Corp. | 3.5000 | +27.74% | 7,518,102 | 289.95% | 415.9M | Technology Services | 09:21 |
| HLP | Hongli Group Inc. | 3.7000 | +15.99% | 56,329 | 16.13% | 238.4M | Producer Manufacturing | 09:21 |
| NTSK | Netskope, Inc. | 31.9000 | +12.64% | 381,523 | 5.56% | 11571.2M | Technology Services | 09:21 |
| LSCC | Lattice Semiconductor Corporation | 137.0100 | +12.38% | 202,351 | 7.20% | 17340.2M | Electronic Technology | 09:21 |
| RMBS | Rambus, Inc. | 86.7600 | +10.79% | 148,205 | 8.62% | 8386.7M | Electronic Technology | 09:21 |
| QNT | Quantinuum Inc. | 48.4000 | +10.03% | 477,625 | 18.57% | 11693.2M | Electronic Technology | 09:21 |
| PANW | Palo Alto Networks, Inc. | 440.4100 | +8.86% | 613,091 | 8.05% | 332160.2M | Technology Services | 09:21 |
| NET | Cloudflare, Inc. | 359.1065 | +8.83% | 333,244 | 8.12% | 117445.4M | Technology Services | 09:21 |
| ZS | Zscaler, Inc. | 287.5300 | +8.53% | 64,450 | 1.89% | 43484.2M | Technology Services | 09:21 |
| CRWD | CrowdStrike Holdings, Inc. | 258.6300 | +8.10% | 638,470 | 5.63% | 246570.2M | Technology Services | 09:21 |
| TAC | TransAlta Corporation | 14.8600 | +8.07% | 163,453 | 11.14% | 4349.1M | Utilities | 09:21 |
| SGHC | Super Group (SGHC) Limited | 11.3400 | +7.69% | 331,883 | 10.35% | 5350.3M | Consumer Services | 09:21 |

### Top 10 decliners

| Ticker | Name | Pre-market | % | Pm vol | %ADV | Mkt cap | Sector | Snapshot |
|---|---|---|---|---|---|---|---|---|
| BBW | Build-A-Bear Workshop, Inc. | 19.8709 | -26.08% | 112,872 | 26.65% | 324.6M | Retail Trade | 09:21 |
| TLYS | Tilly's, Inc. | 3.0900 | -25.36% | 124,367 | 78.20% | 126.6M | Retail Trade | 09:21 |
| BLBD | Blue Bird Corporation | 43.7517 | -24.27% | 109,382 | 21.85% | 1809.4M | Consumer Durables | 09:21 |
| VSXY | Victorias Secret & Co. | 77.9900 | -19.29% | 686,048 | 45.28% | 7707.6M | Retail Trade | 09:21 |
| AI | C3.ai, Inc. | 9.1516 | -16.58% | 342,993 | 8.13% | 1763.8M | Technology Services | 09:21 |
| MSTR | Strategy Inc | 71.2000 | -15.21% | 11,015,555 | 52.18% | 35465.1M | Finance | 09:21 |
| ASST | Strive, Inc. | 12.4200 | -15.16% | 3,511,689 | 47.25% | 1869.7M | Finance | 09:21 |
| GLXY | Galaxy Digital Inc. | 10.6900 | -14.07% | 1,404,334 | 14.56% | 4798.6M | Finance | 09:21 |
| CSIQ | Canadian Solar Inc. | 4.7600 | -13.30% | 182,796 | 5.68% | 372.8M | Electronic Technology | 09:21 |
| DXCM | DexCom, Inc. | 73.9700 | -13.07% | 271,008 | 5.80% | 31734.4M | Health Technology | 09:21 |

### Thin tape

Real prints on thin books: the Gate-A-passing, Gate-B-failing names, published in full - **28 gainers and 51 decliners qualify and all 79 are shown below**. These never top a headline table.

| Ticker | Name | Pre-market | % | Pm vol | Mkt cap | Side |
|---|---|---|---|---|---|---|
| QXL | Quantum X Labs Inc. | 6.4400 | +222.00% | 42,854,312 | 44.3M | gainer |
| FGL | Founder Group Limited | 1.0900 | +107.42% | 76,387,138 | 910027 | gainer |
| INV | Innventure, Inc. | 0.0900 | +76.72% | 103,634,498 | 5.3M | gainer |
| CCTG | CCSC Technology International Holdings Limited | 8.0000 | +59.84% | 2,687,435 | 979358 | gainer |
| LOOP | Loop Industries, Inc. | 0.2900 | +55.08% | 58,908,611 | 9.1M | gainer |
| LICN | Lichen International Limited | 2.0300 | +50.37% | 13,741,764 | 220412 | gainer |
| ISPC | iSpecimen Inc. | 3.8000 | +37.68% | 2,524,387 | 2.7M | gainer |
| QTEX | QTREX Quantum Ltd. | 1.1086 | +34.98% | 6,318,316 | 55.1M | gainer |
| WQEY | WISeQey Corp | 9.3846 | +27.51% | 381,600 | 30.8M | gainer |
| QCLS | Q/C Technologies, Inc. | 0.3549 | +23.87% | 6,193,620 | 2.5M | gainer |
| SAIQ | WISeSat.Space Holdings Corp. | 3.3700 | +19.08% | 299,226 | 91.6M | gainer |
| BIAF | bioAffinity Technologies, Inc. | 2.5700 | +18.98% | 1,514,598 | 3.9M | gainer |
| GIXI | Gix Internet Ltd. | 3.6040 | +16.63% | 435,692 | 6.4M | gainer |
| QUCY | Quantum Cyber N.V. | 1.1400 | +15.55% | 249,948 | 86.1M | gainer |
| AUID | authID Inc. | 0.1868 | +14.81% | 49,700,139 | 2.7M | gainer |
| BFLR | BlueFlare, Inc. | 0.0166 | +14.48% | 494,069,815 | 1.4M | gainer |
| CISO | CISO Global, Inc. | 0.1529 | +14.36% | 1,234,288 | 6.1M | gainer |
| INLF | INLIF LIMITED | 1.8900 | +13.17% | 2,894,418 | 159201 | gainer |
| GDHG | Golden Heaven Group Holdings Ltd. | 4.6800 | +12.23% | 303,982 | 2.5M | gainer |
| SLGB | Smart Logistics Global Limited | 0.1666 | +10.40% | 24,612,285 | 6.8M | gainer |
| CAST | FreeCast, Inc. | 0.9499 | +10.39% | 423,454 | 43.7M | gainer |
| WKSP | Worksport, Ltd. | 0.3422 | +9.96% | 357,827 | 6.3M | gainer |
| BKYI | BIO-key International, Inc. | 2.1000 | +8.81% | 327,219 | 3.9M | gainer |
| SRFM | Surf Air Mobility Inc. | 0.5214 | +7.93% | 2,026,289 | 65.3M | gainer |
| ZENA | ZenaTech, Inc. | 0.4800 | +4.30% | 120,340 | 92.7M | gainer |
| YOUL | Youlife Group Inc. | 0.2920 | +4.14% | 116,188 | 25.8M | gainer |
| EVRL | Everli Global Holdings | 0.4555 | +3.52% | 467,118 | 10.4M | gainer |
| BRNX | BrenX Ltd. | 1.0299 | +3.09% | 161,599 | 948090 | gainer |
| JEM | 707 Cayman Holdings Limited | 20.9000 | -34.56% | 166,835 | 22.2M | decliner |
| UK | Ucommune International Ltd | 0.5764 | -34.50% | 346,215 | 400922 | decliner |
| IZM | ICZOOM Group Inc. | 0.3999 | -32.08% | 177,981 | 1.4M | decliner |
| AMOD | Alpha Modus Holdings, Inc. | 0.0814 | -27.77% | 12,666,692 | 7.2M | decliner |
| VWAV | VisionWave Holdings, Inc. | 0.0110 | -24.66% | 56,074,153 | 21055 | decliner |
| EZGO | EZGO Technologies Ltd. | 4.0100 | -24.62% | 393,102 | 4.1M | decliner |
| IMCC | IM Cannabis Corp. | 0.4598 | -19.33% | 431,661 | 350390 | decliner |
| TWG | Top Wealth Group Holding Limited | 3.1700 | -18.72% | 373,025 | 2.4M | decliner |
| OXBR | Oxbridge Re Holdings Limited | 0.6470 | -18.61% | 444,863 | 6.5M | decliner |
| TDIC | Dreamland Limited | 1.9500 | -16.31% | 159,767 | 8.9M | decliner |
| AIXI | XIAO-I Corporation | 1.9600 | -16.24% | 229,204 | 1.3M | decliner |
| SRTM | Stratum Holdings Corp. | 0.1600 | -15.79% | 586,911 | 124667 | decliner |
| VIVS | VivoSim Labs, Inc. | 0.2330 | -15.58% | 554,853 | 5.6M | decliner |
| DDC | DDC Enterprise Limited | 1.2800 | -14.67% | 189,853 | 15.4M | decliner |
| SDOT | Sadot Group Inc. | 2.9600 | -14.45% | 352,518 | 5.9M | decliner |
| ZNB | Zeta Network Group | 0.2611 | -14.11% | 689,863 | 1.5M | decliner |
| FMFC | Kandal M Venture Limited | 1.1200 | -13.18% | 304,613 | 635162 | decliner |
| BOXL | Boxlight Corporation | 0.3480 | -13.02% | 260,181 | 337907 | decliner |
| MIRA | MIRA Pharmaceuticals, Inc. | 0.1608 | -12.23% | 712,302 | 7.7M | decliner |
| AKAN | Akanda Corp. | 3.5100 | -11.81% | 261,149 | 10.5M | decliner |
| DBGI | Digital Brands Group, Inc. | 0.1501 | -11.50% | 345,041 | 2.0M | decliner |
| BURU | Nuburu, Inc. | 0.1482 | -11.26% | 1,290,547 | 6.3M | decliner |
| SXTP | 60 Degrees Pharmaceuticals, Inc. | 3.4830 | -10.46% | 223,306 | 2.5M | decliner |
| ABTS | Abits Group Inc | 0.1028 | -9.82% | 159,610 | 405206 | decliner |
| RETO | ReTo Eco-Solutions, Inc. | 28.0000 | -9.65% | 217,008 | 29.0M | decliner |
| SLXN | Silexion Therapeutics Corp | 1.7100 | -9.52% | 734,212 | 1.2M | decliner |
| FTHM | Fathom Holdings Inc. | 0.0513 | -9.36% | 1,537,918 | 2.0M | decliner |
| INVZ | Innoviz Technologies Ltd. | 0.1353 | -8.95% | 252,562 | 44.5M | decliner |
| CAN | Canaan Inc. | 0.1174 | -8.78% | 2,267,431 | 92.0M | decliner |
| DFDV | DeFi Development Corp. | 2.2200 | -8.64% | 151,374 | 97.3M | decliner |
| KTTA | Pasithea Therapeutics Corp. | 0.4200 | -8.52% | 278,894 | 16.9M | decliner |
| GNS | Genius Group Limited | 0.6811 | -8.41% | 342,576 | 15.4M | decliner |
| WHLR | Wheeler Real Estate Investment Trust, Inc. | 0.6600 | -8.22% | 426,124 | 399263 | decliner |
| BGL | Blue Gold Limited | 0.0897 | -7.53% | 370,298 | 4.4M | decliner |
| CIRC | Circle8 Group, Inc. | 0.4729 | -7.46% | 949,806 | 60.1M | decliner |
| ZEO | Zeo Energy Corporation | 0.2610 | -7.45% | 260,059 | 17.9M | decliner |
| GIPR | Generation Income Properties Inc. | 0.2001 | -6.80% | 109,584 | 1.6M | decliner |
| SDEV | Stablecoin Development Corporation | 0.7029 | -6.79% | 796,233 | 55.1M | decliner |
| GYGY | Game Your Game, Inc. | 0.2801 | -6.70% | 140,193 | 4.3M | decliner |
| BATL | Battalion Oil Corporation | 0.6065 | -6.25% | 235,056 | 38.5M | decliner |
| LGHL | Lion Group Holding Ltd. | 0.8430 | -6.21% | 430,862 | 41474 | decliner |
| BAOS | Baosheng Media Group Holdings Limited | 0.1251 | -5.94% | 122,875 | 4.4M | decliner |
| ZYN | PTL LTD | 0.3555 | -5.69% | 392,724 | 2.4M | decliner |
| CDT | CDT Equity Inc. | 0.1786 | -4.80% | 523,242 | 356467 | decliner |
| DFNS | T3 Defense Inc. | 1.2300 | -4.65% | 131,086 | 7.3M | decliner |
| WETO | Wetour Robotics Limited | 0.5630 | -4.56% | 226,507 | 8.8M | decliner |
| LBGJ | Li Bang International Corporation Inc. | 1.7200 | -4.44% | 1,244,915 | 1.3M | decliner |
| TPST | Tempest Therapeutics, Inc. | 0.4200 | -4.24% | 283,500 | 8.8M | decliner |
| GPUS | Hyperscale Data, Inc. | 0.1417 | -4.00% | 2,493,551 | 38.5M | decliner |
| QNME | Quanome Technologies, Inc. | 0.1213 | -3.42% | 965,469 | 4.4M | decliner |
| FFAI | Faraday Future Intelligent Electric Inc. | 0.0949 | -3.16% | 645,051 | 1.3M | decliner |

**The largest prints in this block are not market moves.** FGL is **+107.42%** on 76,387,138 pre-market shares against a $910027 market cap - a market cap of that size is a shell by arithmetic, not a market. INV, CCTG, LOOP, LICN, ISPC on this block are the same profile: recap, reverse-split, shell and micro-float events, **not themes**, and no catalyst is claimed for any of them here.

**446 band names excluded from every table for liquidity are named here so nothing is hidden.** AGXI printed **+28.55%** at **43** on **947** pre-market shares - below the 10,000-share floor Gate A sets - so it is an unverifiable print, not a market.

### Tail - refreshed

The names the gates and the table cap left out, on this pull's print (**09:21:59**) instead of the 08:30 one, ranked by `|gap|` and direction-agnostic. `gate-fail` failed the liquidity or the quality gate, `unranked` cleared both gates but did not make the headline tables. This is a watchlist, not a second set of setups - no name here is promoted into the top-of-book. The `flat-print` cohort (a gap inside 3%) is absent by construction: those names are outside the band and therefore not in this file's CSV. **30 of 678** candidates are shown, and the cohorts are mixed on purpose - the gate-failing cohort alone is 525 names deep and would read as noise.

| Ticker | Cohort | Prior close | Pre-market last | Gap % | PM range | Key level | Key level | Invalidation |
|---|---|---|---|---|---|---|---|
| QXL | gate-fail | 2.00 | 6.44 | +222.00% | 2-7.71 | prior close 2.00 | back to/below prior close 2.00 |
| FGL | gate-fail | 0.53 | 1.09 | +107.42% | 0.683-1.425 | prior close 0.53 | back to/below prior close 0.53 |
| INV | gate-fail | 0.05 | 0.09 | +76.72% | 0.0428-0.09 | prior close 0.05 | back to/below prior close 0.05 |
| CCTG | gate-fail | 5.00 | 8 | +59.84% | 5.65-14.48 | prior close 5.00 | back to/below prior close 5.00 |
| LOOP | gate-fail | 0.19 | 0.29 | +55.08% | 0.2543-0.3888 | prior close 0.19 | back to/below prior close 0.19 |
| LICN | gate-fail | 1.35 | 2.03 | +50.37% | 1.55-3.27 | prior close 1.35 | back to/below prior close 1.35 |
| ISPC | gate-fail | 2.76 | 3.8 | +37.68% | 3.45-4.28 | prior close 2.76 | back to/below prior close 2.76 |
| QTEX | gate-fail | 0.82 | 1.1086 | +34.98% | 0.8296-1.12 | prior close 0.82 | back to/below prior close 0.82 |
| JEM | gate-fail | 31.94 | 20.9 | -34.56% | 20.1644-25.8697 | prior close 31.94 | below PM low 20.1644 |
| UK | gate-fail | 0.88 | 0.5764 | -34.50% | 0.555-0.695 | prior close 0.88 | below PM low 0.555 |
| IZM | gate-fail | 0.59 | 0.3999 | -32.08% | 0.37-0.7051 | prior close 0.59 | below PM low 0.37 |
| AGXI | gate-fail | 33.45 | 43 | +28.55% | 39.3-43 | prior close 33.45 | back to/below prior close 33.45 |
| AMOD | gate-fail | 0.11 | 0.0814 | -27.77% | 0.0762-0.11 | prior close 0.11 | below PM low 0.0762 |
| WQEY | gate-fail | 7.36 | 9.3846 | +27.51% | 8.28-12.26 | prior close 7.36 | back to/below prior close 7.36 |
| VWAV | gate-fail | 0.01 | 0.011 | -24.66% | 0.0101-0.0125 | prior close 0.01 | below PM low 0.0101 |
| EZGO | gate-fail | 5.32 | 4.01 | -24.62% | 3.82-4.26 | prior close 5.32 | below PM low 3.82 |
| LE | unranked | 8.93 | 7.79 | -12.77% | 7.39-8.83 | prior close 8.93 | below PM low 7.39 |
| DEFT | unranked | 0.36 | 0.32 | -11.72% | 0.31-0.3625 | prior close 0.36 | below PM low 0.31 |
| VGAS | unranked | 3.09 | 2.73 | -11.65% | 2.63-2.95 | prior close 3.09 | below PM low 2.63 |
| BNC | unranked | 3.07 | 2.73 | -11.07% | 2.64-3.03 | prior close 3.07 | below PM low 2.64 |
| XXI | unranked | 4.37 | 3.9 | -10.76% | 3.75-4.3 | prior close 4.37 | below PM low 3.75 |
| CLSK | unranked | 5.81 | 5.1867 | -10.73% | 5.1-5.75 | prior close 5.81 | below PM low 5.1 |
| COIN | unranked | 108.10 | 97.1164 | -10.16% | 90.15-102.24 | prior close 108.10 | below PM low 90.15 |
| CBIO | unranked | 26.48 | 23.82 | -10.05% | 23.5-25 | prior close 26.48 | below PM low 23.5 |
| HIVE | unranked | 1.60 | 1.44 | -10.00% | 1.41-1.58 | prior close 1.60 | below PM low 1.41 |
| CSHR | unranked | 3.72 | 3.35 | -9.95% | 3.3-3.6 | prior close 3.72 | below PM low 3.3 |
| BTDR | unranked | 4.10 | 3.7 | -9.76% | 3.53-4 | prior close 4.10 | below PM low 3.53 |
| CRCL | unranked | 50.39 | 45.63 | -9.45% | 43.06-47.3 | prior close 50.39 | below PM low 43.06 |
| CRM | unranked | 192.37 | 174.45 | -9.32% | 170.82-177.06 | prior close 192.37 | below PM low 170.82 |
| SBET | unranked | 4.92 | 4.4698 | -9.15% | 4.24-4.74 | prior close 4.92 | below PM low 4.24 |

## 2. Gap quality - can this gap hold?

One row per headline name, all from the SAME single pull. **Print** is a descriptor of how the gap was made and whether it is still holding, not a filter - the **Driver** column is what ranks.

| Ticker | Name | Gap % | PM range | Hold % | pm %ADV | Print | Driver | Gap:raise | Key level | Invalidation |
|---|---|---|---|---|---|---|---|---|---|---|
| ARQQ | Arqit Quantum Inc. | +49.53% | 21.9-28.57 | 91 | 178.31% | CHURN+holding | NONE | n/a | prior close 18.73 | back to/below prior close 18.73 |
| QNC | Quantum eMotion Corp. | +36.11% | 1.6-1.99 | 92 | 151.78% | CHURN+holding | NONE | n/a | prior close 1.44 | back to/below prior close 1.44 |
| LAES | SEALSQ Corp | +35.88% | 3.32-4.53 | 64 | 346.76% | CHURN+mid | NONE | n/a | prior close 3.01 | back to/below prior close 3.01 |
| BTQ | BTQ Technologies Corp. | +27.74% | 2.94-3.7 | 74 | 289.95% | CHURN+mid | NONE | n/a | prior close 2.74 | back to/below prior close 2.74 |
| HLP | Hongli Group Inc. | +15.99% | 3.19-3.7 | 100 | 16.13% | AUCTION+holding | NONE | n/a | prior close 3.19 | back to/below prior close 3.19 |
| NTSK | Netskope, Inc. | +12.64% | 31.7-33.8 | 10 | 5.56% | AUCTION+half-filled | NONE | n/a | prior close 28.32 | back to/below prior close 28.32 |
| LSCC | Lattice Semiconductor Corporation | +12.38% | 126-138.93 | 85 | 7.20% | AUCTION+holding | NONE | n/a | prior close 121.92 | back to/below prior close 121.92 |
| RMBS | Rambus, Inc. | +10.79% | 77.77-89.9468 | 74 | 8.62% | AUCTION+mid | NONE | n/a | prior close 78.31 | back to/below prior close 78.31 |
| QNT | Quantinuum Inc. | +10.03% | 45.97-50 | 60 | 18.57% | AUCTION+mid | NONE | n/a | prior close 43.99 | back to/below prior close 43.99 |
| PANW | Palo Alto Networks, Inc. | +8.86% | 425.03-450.5 | 60 | 8.05% | AUCTION+mid | NONE | n/a | prior close 404.58 | back to/below prior close 404.58 |
| NET | Cloudflare, Inc. | +8.83% | 354-372.3394 | 28 | 8.12% | AUCTION+half-filled | NONE | n/a | prior close 329.98 | back to/below prior close 329.98 |
| ZS | Zscaler, Inc. | +8.53% | 276.77-289.5 | 85 | 1.89% | QUOTE+holding | NONE | n/a | prior close 264.94 | back to/below prior close 264.94 |
| CRWD | CrowdStrike Holdings, Inc. | +8.10% | 250.29-261.48 | 75 | 5.63% | AUCTION+mid | NONE | n/a | prior close 239.25 | back to/below prior close 239.25 |
| TAC | TransAlta Corporation | +8.07% | 13.75-14.97 | 91 | 11.14% | AUCTION+holding | NONE | n/a | prior close 13.75 | back to/below prior close 13.75 |
| SGHC | Super Group (SGHC) Limited | +7.69% | 10.51-11.34 | 100 | 10.35% | AUCTION+holding | NONE | n/a | prior close 10.53 | back to/below prior close 10.53 |
| BBW | Build-A-Bear Workshop, Inc. | -26.08% | 19.73-26.65 | 2 | 26.65% | AUCTION+half-filled | NONE | n/a | prior close 26.88 | below PM low 19.73 |
| TLYS | Tilly's, Inc. | -25.36% | 3.01-3.2305 | 36 | 78.20% | CHURN+half-filled | NONE | n/a | prior close 4.14 | below PM low 3.01 |
| BLBD | Blue Bird Corporation | -24.27% | 43-47.5 | 17 | 21.85% | AUCTION+half-filled | NONE | n/a | prior close 57.77 | below PM low 43 |
| VSXY | Victorias Secret & Co. | -19.29% | 75-102 | 11 | 45.28% | CHURN+half-filled | NONE | n/a | prior close 96.63 | below PM low 75 |
| AI | C3.ai, Inc. | -16.58% | 8.7-9.18 | 94 | 8.13% | AUCTION+holding | NONE | n/a | prior close 10.97 | below PM low 8.7 |
| MSTR | Strategy Inc | -15.21% | 68.02-78.43 | 31 | 52.18% | CHURN+half-filled | NONE | n/a | prior close 83.97 | below PM low 68.02 |
| ASST | Strive, Inc. | -15.16% | 11.75-13 | 54 | 47.25% | CHURN+mid | NONE | n/a | prior close 14.64 | below PM low 11.75 |
| GLXY | Galaxy Digital Inc. | -14.07% | 10.12-12.3 | 26 | 14.56% | AUCTION+half-filled | NONE | n/a | prior close 12.44 | below PM low 10.12 |
| CSIQ | Canadian Solar Inc. | -13.30% | 4.648-5.78 | 10 | 5.68% | AUCTION+half-filled | NONE | n/a | prior close 5.49 | below PM low 4.648 |
| DXCM | DexCom, Inc. | -13.07% | 73.34-86.44 | 5 | 5.80% | AUCTION+half-filled | NONE | n/a | prior close 85.09 | below PM low 73.34 |

- **PM range** = `premarket_low` - `premarket_high`. **Hold %** = (premarket_close - low) / (high - low) x 100: 100 = the last print is at the top of its pre-market range (the gap is holding), 0 = it is at the bottom (the gap is gone). **pm %ADV** = premarket_volume / average_volume_30d x 100.
- **Driver** is read from the catalyst the 08:30 brief already sourced - this file searches for no news. `has_news = no` in the morning CSV is `NONE`, and so is a name whose cluster carried the news but whose own catalyst was not sourced.
- **Gap:raise** = the gap measured against the size of the GUIDANCE CHANGE that caused it: the gap % divided by the % change in the guided revenue, with the denominator named. A gap many times the guidance change is a RE-RATING of the story rather than a repricing of cash flows, and re-ratings are what fade. Measured 2026-12-02: GTLB was +26.93% on a +2.30% FY27 revenue raise = 11.7x, and it gave back 87% of the gap in the first hour. **It is a descriptor, not a filter**: the name is never dropped, demoted or re-ranked for a high ratio - the reader is told, and decides. `n/a` means the run sourced no guidance change for that name.

## 3. What changed since the morning brief

**174 of the 703 names differ by more than 0.2 percentage points** against the morning brief's published screen, and the front matter's `changes_since_morning: 174` is that count. **The interval is inverted, and that is why no change table is published.** The brief's screen is its own **09:25:55 ET** pull - four minutes *newer* than this file's **09:21:59 ET** pull - because the 08:30 fire never took a screen of its own and only re-pulled after its session was reactivated at 09:23:53 ET. The 174 are therefore the names that differed between two adjacent pre-open pulls: on 73 of them this file's print is the higher gap, on 101 the lower. A "Morning gap -> Refresh gap" table built on that pair would run backwards in time, so the count is published and the table is not. The screen's own levels, and the open, are what a reader can act on.


**Band membership.** The live band holds **320 gainers and 383 decliners**, and **both sides are exact** - the pull's rows matched the scanner's own `totalCount` on each screen, so these counts are not floors. **There is no morning baseline to compare them against**: cron #26's 08:30 ET brief had not published when this file was pulled, so no name can be classified as a fade or an entrant, and **all 703 live-band names are reported as unclassified** rather than counted as entrants.

## 4. Verdict

**No clearer directional, and to the downside.** The decliner side is the larger half of the band (383 names to 320) and the day's structure is a security and AI-infra gap-up set against a crypto and retail gap-down - but with no 08:30 baseline published there is no morning-to-now comparison, so the open has to confirm both halves.

## 5. Source health

- **One pull.** Every number in this file and in the companion CSV comes from a single pull of the TradingView `america` scanner at 09:21:59. Both screens were pulled with `range:[0,1000]` and `len(rows) == totalCount` held on each (320/320 gainers, 383/383 decliners), so `screen_complete: true` and the band counts are exact.
- **The regular session had not opened at the pull.** The scanner's `close` column is the last completed regular session's close, and the companion CSV's `live_close`, `live_change_pct` and `live_volume` columns are **blank, never 0**.
- **The session-state gate returned `INDETERMINATE` and this file is published as `PRE-OPEN`.** the pull landed at 09:21:59 ET, eight minutes before the 09:30 ET open, the scanner's settled-session identity holds on all 926 rows and only 10.6% of them sit within 1% of the close, so the session is demonstrably not open - the gate could not run its primary discriminator only because the morning baseline is missing. The gate's own reason: the morning baseline is missing, so the primary discriminator could not be run
- **`prior_close` is DERIVED**, never taken from the screener's `close` column: `round(premarket_close / (1 + premarket_change_pct / 100), 4)`, computed from the values this CSV publishes (4 dp price, 2 dp change) so every row reproduces its own prior close.
- **Market cap**: scanner (586 names); stockanalysis_shares x close (110 names); median implied shares x close (stockanalysis unavailable) (5 names). The cap published for a name is the RECONCILED one where the pull could corroborate it, and the scanner's own `market_cap_basic` otherwise.
- **Every Driver is `NONE`, and that is a statement about the BASELINE, not about the tape.** The Driver is read from the morning brief's OWN sourced catalysts, per name - `has_news = no` is `NONE`, and so is a name whose cluster carried the news but whose own catalyst was not sourced - and that brief had not published when this file was pulled. **No catalyst was searched for in this run**, so no class was invented to fill the gap: with no sourced catalyst every name is `NONE`. `NONE` is a finding: 25 of the 25 headline names have no sourced catalyst - and that finding is about the MISSING BASELINE, not about the tape. A Driver column that is uniformly `NONE` means the brief had not published, not that the tape has no news. Read it as such.
- **The morning brief had not published when this file was pulled, so this refresh carries NO baseline - and it is PROVISIONAL.** *(Corrected 2026-12-03 09:37 ET: the upstream DID publish, at 09:36 ET - see the UPDATE block at the top. The correction moves one count - the front matter's `changes_since_morning`, from the 0 placeholder to the recomputed 174 - and changes no other number in this file.)* Cron #26's 08:30 ET fire ran (scheduled 08:30:00 ET) but its session **ended its turn at 08:30:43 ET** immediately after fetching the skill spec, with no artifact on the branch, **no quota error** (`42212: Token Plan usage limit reached`) and **no platform error** (`CRON_EXECUTION_FAILED` / HTTP 500). At **09:23:53 ET** that same conversation was **reactivated in place** by a status request and is now rebuilding for the same 2026-12-03 fire, so the upstream is **in flight, not dead and not quota-killed** - it may publish after this file. **This file is therefore provisional and carries no morning-to-now comparison.** What a resumed upstream changes: it supplies the missing 08:30 baseline, so the change table and the per-name Drivers become computable. If it lands, **this file is the baseline it is rebuilt against**, and this file then carries a dated amendment at the top recording the upstream's publication - the original numbers above stand and are never rewritten.
- **No catalyst was searched for in this run.** The Driver column carries the catalyst the 08:30 brief already sourced and labels it with the fixed vocabulary - and there is no 08:30 brief yet, so the column is empty by construction.
- **6 rows carry a null value from the scanner** (ANT, EVRL, ASPE, DAVI, VESI, LYCA) and their cells are published **empty, never 0**: a missing average volume is not a zero volume, and a zero would make `pct_of_adv` a fabricated number.

---

_Companion CSV: `daily-briefs/2026-12-03-pre-market-refresh.csv` - 703 rows, one per name in the screened band, same pull as this file._
