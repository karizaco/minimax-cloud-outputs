# Cron #05 eod-international-daily - Monday, 30 November 2026

## TL;DR

- **Global equities finished the month with a sharp, narrow rebound led by Asia's AI and semiconductor complex.** Eleven of the sixteen boards closed higher - the **TAIEX +4.61% to 41,119.55** (its fourth-largest daily point gain ever), the **Nikkei 225 +2.32% to 60,070.75** (a third straight gain and the first close above 60,000 in a fortnight), the **ASX 200 +1.08% to 8,929.00**, the **ATX +1.10% to 6,294.22** and the **ATHEX +0.86% to 2,534.35** - while Europe's large caps barely moved (the **CAC 40 -0.07%**, the **DAX -0.27%**, the **ISEQ -0.10%**). **4,258 names** were published across the 16 per-region CSVs against 4,221 on 27 November (+0.9%). The trigger was the recovery in US technology after last week's AI-valuation turmoil, with the SOX index up 4.7% on Friday and the KOSPI jumping 6.21% on an $8bn expansion of South Korea's stabilisation fund (AP; Newsday; Focus Taiwan; XTB, 30 Nov).
- **The one consequential move was the AI and memory complex, and a US trader can reach much of it.** Taiwan printed **116 published names up 5% or more, all of them upward, 28 of them closing within 0.1% of the 10% limit** - **Aspeed Technology +10.00% to NT$10,560** (the market's highest-priced stock, locked limit-up), **Hon Precision +9.98%**, **GlobalWafers +9.98%**, **Elite Material +9.99%** - with **TSMC +4.59% to NT$2,280**, **MediaTek +8.56%** and **ASE +9.53%** leading the index (Focus Taiwan / CNA, 30 Nov). Japan's **Kioxia +12.38%** (OTC) was the session's largest turnover, with **MARUWA +14.23%**, **Union Tool +13.16%** and **Furukawa Electric +11.58%** (ADR) behind it; and the US-reachable list runs from **Celestica +8.73%** (NYSE) and **BlackBerry +6.15%** (NYSE) in Toronto to **Vienna Insurance +9.79%**, **Eutelsat +12.05%** (ADR), **OVH +9.69%** (ADR) and **Nokia +5.63%** (ADR) in Europe (Kabutan; Focus Taiwan; ad-hoc-news; investing.com, 30 Nov).
- **The caveat that changes how to read it: `market_cap` is in USD while `open`/`high`/`low`/`close` are in the listing currency** (the `currency` column says which) - and the tape was far narrower than the headline index moves suggest. Tokyo's Prime market had **731 risers against 776 decliners** while the Nikkei rose 2.32%: the index was carried by the AI weights, and the typical name did not rise. Taiwan's 116 big movers are a limit-price artefact of a +4.61% index day, not 116 independent calls, and the four TPEx names outside the +/-10% band are a standing feature of that board rather than one-day corporate actions. The DAX's only published mover fell because **MTU Aero Engines disappointed on its Capital Markets Day targets** (-5.06%).

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1537 | 1537 | 298 | $300M + vol >= 100,000 | 4 | 1219 | 15 | 1 | 0 | 0 | 0 |
| jp | 3 | 3892 | 3872 | 1360 | $300M | 5 | 2506 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2347 | 2347 | 806 | $200M | 57 | 1484 | 0 | 0 | 0 | 2 | 0 |
| ca | 4 | 4265 | 2726 | 612 | $200M | 67 | 1921 | 0 | 126 | 0 | 31 | 0 |
| eu-de | 1 | 4275 | 710 | 133 | $300M + vol >= 50,000 | 5 | 397 | 175 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 543 | 543 | 259 | $100M | 1 | 283 | 0 | 0 | 0 | 6 | 0 |
| eu-it | 1 | 378 | 378 | 177 | $100M | 2 | 199 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 230 | 230 | 134 | $100M | 24 | 72 | 0 | 0 | 0 | 21 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 75 | $100M | 1 | 25 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 50 | $100M | 2 | 14 | 0 | 0 | 0 | 2 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 19 | 19 | 16 | $200M | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 189 | 189 | 100 | $100M | 4 | 85 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 128 | 128 | 82 | $50M | 0 | 46 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18211 | 13087 | **4258** | | 173 | 8338 | 190 | 128 | 0 | 67 | 0 |

The exclusion counts are the per-reason counts in `_excluded.json`, not estimates, and the reconciliation identity `unique_instruments == written + sum(excluded)` holds for every region. Written rows are 4,258 against 4,221 on 27 November (+0.9%), inside the archive's normal band.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 8,929.00 | +95.40 / +1.08% | 2026-11-30 | SP:XJO; Yahoo ^AXJO 8,929.0000 (27 Nov 8,833.5996) - samso Market Update and The Market Online both report 8,929.0, up 95.4 points or 1.08%, with information technology and the miners leading |
| jp | Nikkei 225 | 60,070.75 | +1,359.64 / +2.32% | 2026-11-30 | TVC:NI225; Yahoo ^N225 - Kabutan, Minkabu and Jiji report the close at 60,070.75, up 1,359.64 points or 2.32%, a third straight gain and the first close above 60,000 in about a fortnight |
| jp | TOPIX | 3,878.66 | +63.46 / +1.66% | 2026-11-30 | TSE:TOPIX - note.com and Jiji report 3,878.66, up 63.46 points or 1.66% (no Yahoo index symbol for TOPIX) |
| tw | TAIEX | 41,119.55 | +1,811.47 / +4.61% | 2026-11-30 | TWSE:IX0001; Yahoo ^TWII 41,119.55 - Focus Taiwan / CNA: the fourth-largest single-day point gain in the index's history, up 1,811.47 points or 4.61% on an intraday high of 41,208.27, with turnover of about NT$1 trillion |
| ca | S&P/TSX Composite | 34,950.81 | +110.91 / +0.32% | 2026-11-30 | TSX:TSX; Yahoo ^GSPTSE 34,950.8086 (27 Nov 34,839.8984) - Investing.com reports the same close, up 110.94 points or 0.32% |
| eu-de | DAX | 25,373.68 | -67.56 / -0.27% | 2026-11-30 | XETR:DAX; Yahoo ^GDAXI 25,373.6797 (27 Nov 25,441.2402) - Deutsche Boerse's Xetra close, reported at 25,373.68 (-0.27%); the month closed about 1.7% lower |
| eu-fr | CAC 40 | 8,150.11 | -5.98 / -0.07% | 2026-11-30 | EURONEXT:PX1; Yahoo ^FCHI 8,150.1099 (27 Nov 8,156.0898) - Investing.com and ideal-investisseur report the same close, down 0.07% |
| eu-it | FTSE MIB | 49,294.36 | +18.36 / +0.04% | 2026-11-30 | FTSE:FTSEMIB; Yahoo FTSEMIB.MI 49,294.3594 (27 Nov 49,276.00) |
| eu-es | IBEX 35 | 19,394.10 | +7.50 / +0.04% | 2026-11-30 | BME:IBC; Yahoo ^IBEX 19,394.0996 (27 Nov 19,386.5996) - the index led Europe intraday on the centre-right PP's election win before fading |
| eu-nl | AEX | 1,098.55 | +1.88 / +0.17% | 2026-11-30 | EURONEXT:AEX; Yahoo ^AEX 1,098.55 (27 Nov 1,096.6700) - the day's European outperformer (Newsquawk) |
| eu-be | BEL 20 | 6,005.00 | +12.04 / +0.20% | 2026-11-30 | EURONEXT:BEL20; Yahoo ^BFX 6,005.00 (27 Nov 5,992.9600) |
| eu-at | ATX | 6,294.22 | +68.26 / +1.10% | 2026-11-30 | VIE:ATX; Yahoo ^ATX 6,294.2202 (27 Nov 6,225.9600) - ad-hoc-news, 18:36 local: the strongest named constituent was Vienna Insurance at +9.79% |
| eu-pt | PSI 20 | 9,542.60 | +52.94 / +0.56% | 2026-11-30 | EURONEXT:PSI20; Yahoo PSI20.LS 9,542.5996 (27 Nov 9,489.6602) |
| eu-ie | ISEQ | 14,477.91 | -14.59 / -0.10% | 2026-11-30 | EURONEXT:ISEQ; Yahoo ^ISEQ 14,477.9102 (27 Nov 14,492.5000) |
| eu-fi | OMX Helsinki 25 | 6,091.40 | +31.67 / +0.52% | 2026-11-30 | OMXHEX:OMXH25; Yahoo ^OMXH25 6,091.3984 (27 Nov 6,059.7299) |
| eu-dk | OMX Copenhagen 20 | 1,646.87 | -4.42 / -0.27% | 2026-11-30 | OMXCOP:OMXC20; Yahoo ^OMXC20 1,646.8679 (27 Nov 1,651.2852) |
| eu-gr | ATHEX General | 2,534.35 | +21.52 / +0.86% | 2026-11-30 | Euronext Athens' own print, via sofokleous10, xrimatistirio and SKAI (30 Nov): close 2,534.35, up 21.52 points or 0.86% on an intraday high of 2,537.28, with turnover above EUR 590m on the MSCI index rebalancing and 73 names up against 39 down |
| * | STOXX Europe 600 | 643.92 | +0.07 / +0.01% | 2026-11-30 | STOXX:SXXP; Yahoo ^STOXX 643.92 (27 Nov 643.85) - Anadolu Agency: the pan-European index edged up 0.01%, ending November about 0.4% lower |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 298 | +0.59% | 173 / 105 / 20 | -8.77% | +14.22% |
| jp | 1360 | +0.00% | 656 / 669 / 35 | -10.67% | +14.23% |
| tw | 806 | +2.89% | 642 / 134 / 30 | -9.96% | +22.22% |
| ca | 612 | +0.11% | 320 / 222 / 69 | -9.14% | +21.21% |
| eu-de | 133 | -0.02% | 59 / 67 / 7 | -5.06% | +6.92% |
| eu-fr | 259 | +0.00% | 114 / 121 / 24 | -17.24% | +12.05% |
| eu-it | 177 | -0.14% | 65 / 95 / 17 | -8.31% | +7.14% |
| eu-es | 134 | +0.00% | 51 / 51 / 32 | -6.70% | +5.61% |
| eu-nl | 55 | +0.04% | 28 / 26 / 1 | -2.95% | +4.91% |
| eu-be | 75 | +0.15% | 39 / 27 / 9 | -7.18% | +4.35% |
| eu-at | 50 | +0.49% | 29 / 17 / 4 | -12.34% | +9.79% |
| eu-pt | 26 | -0.34% | 8 / 14 / 4 | -2.23% | +3.08% |
| eu-ie | 16 | -0.08% | 6 / 8 / 2 | -2.83% | +2.96% |
| eu-fi | 100 | -0.34% | 46 / 53 / 1 | -7.12% | +17.02% |
| eu-dk | 75 | -0.25% | 30 / 41 / 4 | -4.81% | +5.61% |
| eu-gr | 82 | +0.42% | 48 / 23 / 11 | -5.70% | +8.80% |

The index move and the typical name disagree in the two markets that matter most: **Taiwan's median name rose 2.89% against a 4.61% index gain** (a limit-up wave in the memory and PCB complex carried the index), and **Japan's median published name was flat at 0.00% against a 2.32% index gain** - 656 risers against 669 decliners, and Tokyo's wider Prime market had 731 risers against 776 decliners, so the index was lifted by the AI weights while the typical name did not rise (Kabutan, 30 Nov). The same gap runs the other way in Europe, where the indices were flat and the medians were too: France's median published name was 0.00% on a CAC 40 that fell 0.07%, and Germany's -0.02% median matched a DAX down 0.27%.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The `Movers` rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - and a name that did not trade today is excluded. Names with no sourced driver are in `## No catalyst`.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:GMD` | Genesis Minerals Limited | **+14.22%** | 7.79 AUD | 47,737,463 | $5.30B | OTC | BlackRock's voting power rose from 8.35% to 10.66% (125,282,648 shares as at 26 November) and the Australian Retirement Trust filed a Form 605 ceasing to be a substantial holder, with four substantial-holder notices lodged on the day (Kapitales, 30 Nov; Intelligent Investor announcement list, 30 Nov) |
| `ASX:CDA` | Codan Limited | **+12.49%** | 55.91 AUD | 1,524,655 | $5.99B | none | lifted its first-half profit guidance - an A$65m increase in first-half communications revenue, most of it from un-forecasted orders from customers supporting conflict regions (Kapitales; Kalkine Evening Wrap, 30 Nov) |
| `ASX:EOS` | Electro Optic Systems Holdings Limited | **+10.14%** | 7.82 AUD | 3,955,678 | $1.04B | OTC | defence-theme bid after Jordan was named online as the customer for its US$16m counter-drone contract; no new ASX announcement since Friday afternoon (Kapitales; Kalkine; samso, 30 Nov) |
| `ASX:WTC` | Wisetech Global Ltd. | **+7.67%** | 58 AUD | 6,816,009 | $11.88B | OTC | no company-specific release found - Wisetech continued its recent run, with information technology leading the ASX 200 (thebull, 30 Nov) |
| `ASX:WAF` | West African Resources Ltd | **+7.21%** | 3.57 AUD | 3,825,225 | $2.52B | OTC | no company-specific release found - the resources complex was in focus as copper rebounded and the miners led the S&P/ASX 200's 1.08% advance, with information technology also leading (Kalkine Evening Wrap; samso Market Update, 30 Nov) |
| `ASX:LTR` | Liontown Limited | **-6.09%** | 0.54 AUD | 46,047,322 | $1.21B | OTC | no company-specific release found - the resources complex was in focus as copper rebounded and the miners led the S&P/ASX 200's 1.08% advance, with information technology also leading (Kalkine Evening Wrap; samso Market Update, 30 Nov) |
| `ASX:PDI` | PDI Gold Limited | **+5.60%** | 4.34 AUD | 5,230,670 | $2.69B | OTC | no company-specific release found - the resources complex was in focus as copper rebounded and the miners led the S&P/ASX 200's 1.08% advance, with information technology also leading (Kalkine Evening Wrap; samso Market Update, 30 Nov) |
| `ASX:PRU` | Perseus Mining Limited | **+5.32%** | 6.53 AUD | 6,015,016 | $5.42B | OTC | no company-specific release found - the resources complex was in focus as copper rebounded and the miners led the S&P/ASX 200's 1.08% advance, with information technology also leading (Kalkine Evening Wrap; samso Market Update, 30 Nov) |
| `ASX:EMR` | Emerald Resources NL | **+5.11%** | 6.79 AUD | 1,901,633 | $2.83B | OTC | no company-specific release found - the resources complex was in focus as copper rebounded and the miners led the S&P/ASX 200's 1.08% advance, with information technology also leading (Kalkine Evening Wrap; samso Market Update, 30 Nov) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:5344` | MARUWA CO., LTD. | **+14.23%** | 47350 JPY | 483,700 | $3.20B | none | no company-specific release found - the day's top Prime-market gainer, on speculation that US ValueAct holds more than 6% (Minkabu / Kabutan, 30 Nov) |
| `TSE:6278` | Union Tool Co. | **+13.16%** | 11440 JPY | 535,200 | $1.23B | none | no company-specific release found - expectations of demand for the tools used in semiconductor manufacturing (Minkabu / Kabutan, 30 Nov) |
| `TSE:6834` | Seikoh Giken Co., Ltd. | **+12.69%** | 4175 JPY | 1,382,200 | $1.08B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:285A` | Kioxia Holdings Corporation | **+12.38%** | 9496 JPY | 176,665,000 | $87.16B | OTC | no company-specific release found - the session's largest turnover, carried by the US memory-stock rally and improved supply and demand (Minkabu / Kabutan, 30 Nov) |
| `TSE:5801` | Furukawa Electric Co., Ltd. | **+11.58%** | 2033 JPY | 60,484,700 | $8.03B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:7826` | Furuya Metal Co., Ltd. | **+10.34%** | 9180 JPY | 824,500 | $1.31B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:4062` | IBIDEN CO., LTD. | **+9.38%** | 5600 JPY | 31,611,300 | $18.16B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:5803` | Fujikura Ltd | **+9.21%** | 2402 JPY | 70,976,300 | $24.18B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6787` | Meiko Electronics Co., Ltd. | **+9.19%** | 10810 JPY | 2,072,100 | $3.26B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+8.10%** | 4295 JPY | 1,527,700 | $2.40B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6976` | Taiyo Yuden Co., Ltd. | **+8.02%** | 7193 JPY | 21,899,800 | $5.55B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6871` | Micronics Japan Co., Ltd. | **+7.98%** | 10430 JPY | 2,249,000 | $2.32B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:4004` | Resonac Holdings Corporation | **+7.89%** | 13670 JPY | 4,240,500 | $14.92B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:3436` | SUMCO Corporation | **+7.89%** | 2216 JPY | 12,185,200 | $4.51B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6507` | Sinfonia Technology Co., Ltd. | **+7.88%** | 8630 JPY | 378,200 | $1.41B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6890` | Ferrotec Corporation | **+7.24%** | 7240 JPY | 2,691,700 | $2.28B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:4186` | Tokyo Ohka Kogyo Co., Ltd. | **+6.89%** | 7446 JPY | 1,243,300 | $5.40B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6762` | TDK Corporation | **+6.79%** | 2462.5 JPY | 19,104,700 | $27.41B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6501` | Hitachi, Ltd. | **+6.62%** | 5510 JPY | 30,187,900 | $146.39B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:5805` | SWCC Corporation | **+6.57%** | 1963.5 JPY | 2,919,900 | $1.77B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:5713` | Sumitomo Metal Mining Co., Ltd. | **+6.55%** | 6542 JPY | 4,802,700 | $10.49B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:7966` | Lintec Corporation | **+6.35%** | 5190 JPY | 599,000 | $2.08B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:8035` | Tokyo Electron Ltd. | **+6.12%** | 8723 JPY | 21,922,400 | $119.80B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6777` | santec Holdings Corporation | **+6.08%** | 17970 JPY | 167,000 | $1.25B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:5186` | Nitta Corporation | **+6.02%** | 6520 JPY | 137,000 | $1.05B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6857` | Advantest Corp. | **+6.00%** | 28180 JPY | 19,379,000 | $116.17B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6508` | Meidensha Corporation | **+5.97%** | 7292 JPY | 591,300 | $1.96B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6622` | Daihen Corporation | **+5.90%** | 2100 JPY | 1,630,300 | $1.52B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:5802` | Sumitomo Electric Industries, Ltd. | **+5.85%** | 1448 JPY | 39,701,000 | $27.09B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6981` | Murata Manufacturing Co., Ltd. | **+5.76%** | 5380 JPY | 23,785,800 | $58.77B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:4063` | Shin-Etsu Chemical Co., Ltd. | **+5.67%** | 5960 JPY | 12,909,500 | $69.73B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:3110` | Nitto Boseki Co., Ltd. | **+5.66%** | 2464.5 JPY | 5,117,200 | $2.74B | OTC | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:4091` | Nippon Sanso Holdings Corporation | **+5.65%** | 6287 JPY | 932,600 | $16.13B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6504` | Fuji Electric Co., Ltd. | **+5.55%** | 11035 JPY | 1,468,200 | $9.35B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:9962` | MISUMI Group Inc. | **+5.52%** | 3709 JPY | 2,778,400 | $5.89B | none | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:6506` | Yaskawa Electric Corporation | **+5.44%** | 3564 JPY | 4,263,100 | $5.53B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:5706` | Mitsui Kinzoku Co., Ltd. | **+5.13%** | 1302 JPY | 20,542,800 | $4.45B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |
| `TSE:7003` | Mitsui ES Holdings Co., Ltd. | **+5.05%** | 3413 JPY | 1,873,200 | $2.05B | ADR | no company-specific release found - the AI and semiconductor bid continued after the SOX index's 4.7% Friday surge, with buying back into the semiconductor complex in the afternoon (Kabutan, 30 Nov) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:5274` | ASPEED Technology, Inc. | **+10.00%** | 10560 TWD | 405,637 | $12.09B | none | Aspeed Technology, the market's highest-priced stock, locked at the NT$10,560 limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2383` | Elite Material Co., Ltd. | **+9.99%** | 3965 TWD | 5,234,442 | $39.19B | none | PCB and IC-substrate names led the advance; Elite Material rose with the substrate group (UURL, 30 Nov) |
| `TPEX:3163` | Browave Corporation | **+9.99%** | 391 TWD | 3,643,346 | $1.02B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:7769` | Hon. Precision, Inc. | **+9.98%** | 3360 TWD | 1,547,708 | $16.67B | none | named among the bellwethers of the advance (UURL, 30 Nov) |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+9.98%** | 562 TWD | 6,750,131 | $8.16B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **+9.97%** | 204 TWD | 5,756,738 | $1.17B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **+9.96%** | 287 TWD | 6,981,937 | $1.93B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2466` | Cosmo Electronics Corporation | **+9.96%** | 397.5 TWD | 333,280 | $1.90B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **+9.96%** | 762 TWD | 2,697,047 | $2.03B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **+9.96%** | 381 TWD | 17,025,669 | $11.91B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6442` | EZconn Corp. | **+9.94%** | 1040 TWD | 1,948,647 | $2.26B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3131` | Grand Process Technology Corporation | **+9.93%** | 1605 TWD | 237,386 | $1.29B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:7734` | Ableprint Technology Co Ltd | **+9.93%** | 1605 TWD | 154,301 | $1.23B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **+9.93%** | 160.5 TWD | 6,617,330 | $1.17B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **+9.93%** | 315.5 TWD | 4,963,490 | $1.63B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:1802` | Taiwan Glass Industry Corp. | **+9.93%** | 62 TWD | 215,098,869 | $4.98B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6223` | MPI Corporation | **+9.92%** | 4320 TWD | 938,796 | $11.68B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:1560` | Kinik Co. | **+9.92%** | 720 TWD | 2,554,494 | $2.99B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3443` | Global Unichip Corp. | **+9.92%** | 5595 TWD | 1,189,351 | $20.69B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3529` | eMemory Technology, Inc. | **+9.92%** | 2050 TWD | 644,585 | $4.14B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:1519` | Fortune Electric Co., Ltd. | **+9.92%** | 532 TWD | 2,461,327 | $5.10B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **+9.92%** | 2605 TWD | 272,541 | $2.37B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **+9.92%** | 388 TWD | 12,293,217 | $1.78B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3037` | Unimicron Technology Corp. | **+9.91%** | 710 TWD | 26,733,915 | $31.63B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **+9.90%** | 283 TWD | 1,668,175 | $1.15B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2408` | Nanya Technology Corporation | **+9.90%** | 338.5 TWD | 40,933,101 | $32.17B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3105` | Win Semiconductors Corp. | **+9.90%** | 488.5 TWD | 26,578,008 | $5.70B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6196` | Marketech International Corp. | **+9.90%** | 366.5 TWD | 1,377,322 | $2.23B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **+9.89%** | 778 TWD | 3,676,637 | $2.54B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:4749` | Advanced Echem Materials Company Limited | **+9.88%** | 645 TWD | 970,362 | $1.69B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6805` | Fositek Corp. | **+9.88%** | 1780 TWD | 1,129,411 | $3.37B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3661` | Alchip Technologies Ltd. | **+9.87%** | 3950 TWD | 2,818,255 | $9.37B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **+9.86%** | 200.5 TWD | 1,512,370 | $2.15B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2049` | HIWIN Technologies Corp. | **+9.85%** | 301 TWD | 4,343,020 | $2.94B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **+9.85%** | 184 TWD | 6,506,921 | $1.49B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:4979` | Luxnet Corporation | **+9.83%** | 296 TWD | 4,620,427 | $1.16B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2492` | Walsin Technology Corporation | **+9.83%** | 229 TWD | 13,203,981 | $3.06B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2360` | Chroma Ate Inc. | **+9.81%** | 1175 TWD | 4,030,374 | $13.74B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:8299` | Phison Electronics Corp. | **+9.81%** | 1735 TWD | 5,675,641 | $10.61B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **+9.80%** | 1625 TWD | 4,372,786 | $3.09B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **+9.80%** | 1020 TWD | 14,271,018 | $14.79B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **+9.76%** | 202.5 TWD | 27,702,387 | $6.91B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3006` | Elite Semiconductor Microelectronics Technology Inc. | **+9.76%** | 202.5 TWD | 17,577,967 | $1.59B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3374` | Xintec Inc. | **+9.68%** | 362.5 TWD | 14,908,510 | $2.72B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **+9.68%** | 1530 TWD | 1,135,744 | $4.30B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3715` | Dynamic Holding Co Ltd | **+9.68%** | 153 TWD | 22,506,113 | $1.20B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+9.66%** | 1010 TWD | 1,275,243 | $2.62B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **+9.66%** | 113.5 TWD | 48,467,904 | $1.93B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **+9.66%** | 579 TWD | 27,738,723 | $8.44B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2344` | Winbond Electronics Corp. | **+9.62%** | 114 TWD | 103,745,818 | $14.89B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3711` | ASE Technology Holding Co., Ltd. | **+9.53%** | 563 TWD | 32,406,745 | $68.84B | ADR | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **+9.15%** | 644 TWD | 6,085,361 | $1.60B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6182` | Wafer Works Corp. | **+9.00%** | 69 TWD | 30,758,751 | $1.20B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3481` | Innolux Corp. | **+8.91%** | 35.45 TWD | 122,200,702 | $7.89B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **+8.86%** | 872 TWD | 5,263,963 | $2.21B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+8.86%** | 1290 TWD | 289,113 | $2.58B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3665` | BizLink Holding Inc. | **+8.63%** | 1825 TWD | 4,484,245 | $10.17B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2454` | MediaTek Inc | **+8.56%** | 3995 TWD | 13,905,315 | $178.29B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2327` | Yageo Corporation | **+8.43%** | 373 TWD | 53,820,446 | $21.49B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3008` | LARGAN Precision Co., Ltd. | **+8.38%** | 4590 TWD | 2,474,710 | $16.80B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:5289` | Innodisk Corp. | **+8.29%** | 849 TWD | 2,057,493 | $2.34B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2059` | King Slide Works Co., Ltd. | **+8.26%** | 7605 TWD | 908,447 | $20.31B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3450` | Elite Advanced Laser Corporation | **+8.04%** | 302.5 TWD | 4,952,529 | $1.24B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6147` | Chipbond Technology Corporation | **+7.72%** | 139.5 TWD | 18,008,079 | $2.93B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2301` | Lite-On Technology Corp. | **+7.67%** | 210.5 TWD | 28,604,774 | $13.10B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **+7.66%** | 3020 TWD | 5,175,857 | $33.41B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **+7.47%** | 259 TWD | 98,259,841 | $57.98B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6285` | WNC Corporation | **+7.46%** | 216 TWD | 42,947,376 | $2.95B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6213` | ITEQ Corporation | **+7.45%** | 447 TWD | 23,899,719 | $4.59B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:1785` | Solar Applied Materials Technology Corp. | **+7.39%** | 84.3 TWD | 6,939,812 | $1.42B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:3680` | Gudeng Precision Industrial Co., Ltd. | **+7.32%** | 374 TWD | 717,553 | $1.01B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3042` | TXC Corporation | **+7.32%** | 132 TWD | 8,199,576 | $1.28B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:8150` | ChipMOS Technologies, Inc. | **+7.29%** | 73.6 TWD | 14,969,655 | $1.47B | ADR | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2337` | Macronix International Co., Ltd. | **+7.19%** | 70.1 TWD | 42,873,697 | $3.92B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2481` | Pan Jit International Inc. | **+6.97%** | 98.2 TWD | 4,923,757 | $1.06B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2002` | China Steel Corporation | **+6.96%** | 18.45 TWD | 66,365,373 | $8.07B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2467` | C Sun Mfg. Ltd. | **+6.94%** | 262 TWD | 886,240 | $1.20B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:5536` | Acter Group Corporation Limited | **+6.81%** | 659 TWD | 719,706 | $2.32B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3583` | Scientech Corporation | **+6.80%** | 432 TWD | 541,228 | $1.02B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+6.65%** | 5210 TWD | 1,157,142 | $21.64B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6415` | Silergy Corp. | **+6.64%** | 345.5 TWD | 3,319,339 | $3.83B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2312` | Kinpo Electronics, Inc. | **+6.62%** | 24.15 TWD | 12,053,387 | $1.02B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6548` | Chang Wah Technology Co., Ltd. | **+6.47%** | 62.5 TWD | 2,492,349 | $1.68B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6239` | Powertech Technology Inc. | **+6.39%** | 216.5 TWD | 5,177,343 | $4.62B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6770` | Powerchip Semiconductor Manufacturing Corp. | **+6.34%** | 53.7 TWD | 74,781,411 | $7.22B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6531` | AP Memory Technology Corp. | **+6.17%** | 551 TWD | 4,214,489 | $2.79B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **+6.06%** | 822 TWD | 984,604 | $1.37B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6526` | Airoha Technology Corp. | **+6.04%** | 685 TWD | 740,576 | $3.28B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6781` | Advanced Energy Solution Holding Co., Ltd. | **+5.98%** | 691 TWD | 330,461 | $1.69B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:5347` | Vanguard International Semiconductor Corp | **+5.76%** | 128.5 TWD | 23,798,593 | $6.92B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:6789` | VisEra Technologies Co., Ltd. | **+5.41%** | 341 TWD | 681,074 | $3.12B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:6274` | Taiwan Union Technology Corporation | **+5.40%** | 800 TWD | 45,983,310 | $6.89B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TPEX:5483` | Sino-American Silicon Products Inc. | **+5.30%** | 149 TWD | 8,976,718 | $2.75B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:1326` | Formosa Chemicals & Fibre Corporation | **+5.30%** | 65.6 TWD | 16,736,090 | $11.05B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:2409` | AUO Corporation | **+5.22%** | 26.2 TWD | 109,011,914 | $5.66B | ADR | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:1513` | Chung-Hsin Electric & Machinery Manufacturing Corp. | **+5.11%** | 144 TWD | 2,100,421 | $2.05B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |
| `TWSE:3044` | Tripod Technology Corporation | **+5.07%** | 508 TWD | 5,793,888 | $7.71B | none | no company-specific release found - the memory, optical, PCB and IC-substrate rally behind the TAIEX's 4.61% advance; 20 stocks above NT$1,000 closed limit-up (Focus Taiwan / CNA, 30 Nov) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:CLS` | Celestica Inc. | **+8.73%** | 315.61 CAD | 1,034,118 | $25.64B | NYSE | no company-specific release found - the global AI and hardware bid behind the technology-led rebound (AP; Newsday, 30 Nov) |
| `TSX:BIP` | Brookfield Infrastructure Partners Inc. Class A | **+8.59%** | 70.27 CAD | 12,953,335 | $36.16B | NYSE | BIP Inc. announced the renewal of its normal course issuer bids for the Class A shares and the preferred units, the TSX having accepted both notices, three weeks after the corporate simplification that began trading BIP on the TSX and NYSE on 23 November (GlobeNewswire, 30 Nov) |
| `TSX:BB` | BlackBerry Limited | **+6.15%** | 13.63 CAD | 4,603,521 | $5.28B | NYSE | no company-specific release found - the technology rebound, ahead of BlackBerry's 17 December earnings (Yahoo Finance, 26 Nov) |
| `TSX:BBD.B` | Bombardier Inc. Class B | **+5.38%** | 328.08 CAD | 536,654 | $21.63B | OTC | no company-specific release found - the global AI and hardware bid (AP, 30 Nov) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:MTX` | MTU Aero Engines AG | **-5.06%** | 336 EUR | 755,481 | $20.77B | ADR | Capital Markets Day: 2030 targets confirmed (adjusted revenue EUR 13-14bn, adjusted EBIT margin 14.5-15.5%, free cash flow EUR 1.3-1.5bn) and a 40% payout ratio promised, but the military-segment growth outlook fell short of what the market had guided to; the DAX's biggest faller (dpa-AFX; investing.com; n-tv, 30 Nov) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:OVH` | OVH Groupe S.A. | **+9.69%** | 14.72 EUR | 577,683 | $2.23B | ADR | rebound after October's annual results (the first positive free cash flow since listing) and the 19 November Qwant and Shadow Europe-hosted AI partnership; among the strongest gainers in the CAC All Shares (ideal-investisseur, 30 Nov) |
| `EURONEXT:TEP` | Teleperformance SE | **-6.81%** | 64.06 EUR | 441,712 | $4.48B | ADR | UBS downgraded to Sell from Neutral with the price target cut to EUR 40 from EUR 55, arguing that AI-driven disruption is now a present risk to the business; the stock closed at the session low of EUR 64.06 (investing.com; MarketScreener; ideal-investisseur, 30 Nov) |
| `EURONEXT:SOI` | Soitec SA | **+6.37%** | 101.6 EUR | 370,412 | $3.73B | OTC | no company-specific release found - the top performer in the SBF 120, riding the global AI and semiconductor bid (investing.com, 30 Nov) |
| `EURONEXT:VU` | VusionGroup S.A. | **-6.32%** | 145.3 EUR | 138,204 | $2.84B | OTC | no company-specific release found - the resources complex was in focus as copper rebounded and the miners led the S&P/ASX 200's 1.08% advance, with information technology also leading (Kalkine Evening Wrap; samso Market Update, 30 Nov) |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `BME:PUIG` | Puig Brands, S.A. Class B | **+5.61%** | 22.2 EUR | 1,337,652 | $12.90B | ADR | the strongest STOXX Europe 600 riser as the centre-right PP won Spain's election; Puig closed +5.61% at EUR 22.20 (MarketScreener, 30 Nov) |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `VIE:VIG` | Vienna Insurance Group AG | **+9.79%** | 78.5 EUR | 127,674 | $9.97B | none | EQS ad-hoc: 2027 result-before-taxes outlook of EUR 1.5-1.55bn including the NURRNBERGER Group, and raised 2028 ambitions (gross written premiums at least EUR 24bn, result before taxes at least EUR 1.75bn, net combined ratio at most 91%); the strongest ATX constituent, a 52-week high at EUR 78.70 (EQS; FT Markets; ad-hoc-news, 30 Nov) |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:NOKIA` | Nokia Oyj | **+5.63%** | 7.318 EUR | 38,357,704 | $42.71B | ADR | no company-specific release found - European technology names bid with the market-wide AI and technology rebound (Newsquawk European Market Wrap, 30 Nov) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (`_excluded.json`, reason `below_cap_floor`) - published, because a -39% or a +200% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in `_excluded.json`. **Most of them are sub-$0.05 micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:HYD | Hydrix Limited | **+100.00%** | 0.002 | 200,000 | $2M | below the $300M Australia cap floor |
| ASX:BST | Boresight Ltd. | **+52.00%** | 0.19 | 4,121,646 | $17M | below the $300M Australia cap floor |
| ASX:AYT | Austin Metals Limited | **-50.00%** | 0.001 | 327,396 | $3M | below the $300M Australia cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:6181 | Tameny, Inc. | **+30.00%** | 78 | 6,682,100 | $17M | below the $300M Japan cap floor |
| TSE:281A | Informetis Co.,Ltd. | **+25.00%** | 400 | 2,748,200 | $12M | below the $300M Japan cap floor |
| TSE:2345 | HODL 1,inc. | **-20.79%** | 80 | 1,597,300 | $12M | below the $300M Japan cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6639 | Grand Green Energy Corp. | **+29.78%** | 2.31 | 758,933 | $3M | below the $200M Taiwan cap floor |
| TPEX:5248 | Pixon Technologies Corporation | **+19.16%** | 19.9 | 194,567 | $12M | below the $200M Taiwan cap floor |
| TPEX:4925 | JMicron Technology Corporation | **+16.20%** | 70.3 | 318,226 | $157M | below the $200M Taiwan cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:ROS | RosCan Gold Corporation | **+59.09%** | 0.175 | 1,810,150 | $35M | below the $200M Canada cap floor |
| TSXV:AUTO | Agereh Technologies Inc. | **-50.00%** | 0.01 | 1,597,500 | $1M | below the $200M Canada cap floor |
| TSXV:TBIX | TrustBix, Inc. | **-50.00%** | 0.005 | 213,000 | $1M | below the $200M Canada cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **+42.31%** | 0.37 | 243,222 | $30M | below the $300M Germany cap floor |
| XETR:BRNK | BRANICKS Group AG | **+27.24%** | 0.369 | 202,452 | $27M | below the $300M Germany cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+6.93%** | 0.247 | 389,602 | $7M | below the $300M Germany cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALNEV | Neovacs SA | **-15.96%** | 0.0358 | 1,304,888 | $0M | below the $100M France cap floor |
| EURONEXT:ALKKO | KKO International SA | **-10.78%** | 0.0414 | 190,489 | $11M | below the $100M France cap floor |
| EURONEXT:ALHPI | Hopium S.A. | **-8.00%** | 0.0023 | 4,485,713 | $4M | below the $100M France cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:FDA | Fidia S.p.A. | **-7.14%** | 0.013 | 38,949,715 | $19M | below the $100M Italy cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:VANA | Vanadi Coffee SA | **-12.38%** | 0.0092 | 3,914,650 | $3M | below the $100M Spain cap floor |
| BME:CITY | Club De Futbol Intercity SAD | **-10.89%** | 0.009 | 13,165,280 | $4M | below the $100M Spain cap floor |
| BME:EZE | Grupo Ezentis SA | **+9.54%** | 0.0574 | 4,655,108 | $46M | below the $100M Spain cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+33.33%** | 0.0016 | 6,267,215 | $0M | below the $100M Belgium cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:WETTERI | Wetteri Oyj | **+16.24%** | 0.0988 | 532,992 | $15M | below the $100M Finland cap floor |
| OMXHEX:LAMOR | Lamor Corporation Oyj | **+11.25%** | 0.692 | 107,952 | $19M | below the $100M Finland cap floor |
| OMXHEX:SBI | Sunborn International Plc | **-11.20%** | 0.0634 | 201,246 | $44M | below the $100M Finland cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:4478` | freee K.K. | **-7.89%** | 3035 JPY | 826,000 | $1.23B | none |
| `TSE:4203` | Sumitomo Bakelite Co., Ltd. | **+7.30%** | 7308 JPY | 1,266,400 | $3.50B | ADR |
| `TSE:7806` | MTG Co., Ltd. | **-7.09%** | 6680 JPY | 394,700 | $1.78B | none |
| `TSE:581A` | GO Inc. | **-6.67%** | 2505 JPY | 3,326,800 | $1.38B | none |
| `TSE:9960` | Totech Corporation | **+5.86%** | 4605 JPY | 286,200 | $1.13B | none |
| `TSE:3132` | MACNICA HOLDINGS INC. | **+5.85%** | 3165 JPY | 1,409,300 | $3.34B | none |
| `TSE:3350` | Metaplanet Inc. | **-5.46%** | 173 JPY | 35,060,800 | $1.56B | ADR |
| `TSE:3923` | RAKUS Co., Ltd. | **-5.40%** | 1015.5 JPY | 1,622,300 | $2.38B | none |
| `TSE:1801` | Taisei Corporation | **+5.15%** | 11740 JPY | 1,958,200 | $11.40B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:6696` | Lin BioScience, Inc. | **+12.26%** | 119 TWD | 5,764,952 | $2.69B | none |
| `TWSE:2618` | Eva Airways Corporation | **+9.90%** | 49.95 TWD | 111,592,007 | $7.45B | none |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **+9.88%** | 3615 TWD | 424,439 | $3.64B | none |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **+9.88%** | 35.6 TWD | 6,549,594 | $1.29B | none |
| `TPEX:7686` | A-Top Health Biotech Co., Ltd. | **+8.66%** | 715 TWD | 112,714 | $1.00B | none |
| `TWSE:9933` | CTCI Corporation | **+7.76%** | 58.3 TWD | 18,065,249 | $1.58B | none |
| `TPEX:7924` | TLC BioSciences Corp | **+7.64%** | 345 TWD | 124,258 | $1.30B | none |
| `TWSE:2880` | Hua Nan Financial Holdings Co., Ltd. | **+7.47%** | 45.3 TWD | 41,260,824 | $17.97B | none |
| `TPEX:3264` | Ardentec Corporation | **+7.19%** | 164 TWD | 9,907,861 | $2.20B | none |
| `TWSE:5876` | Shanghai Commercial & Savings Bank, Ltd. | **+6.63%** | 53.1 TWD | 27,797,350 | $7.40B | none |
| `TWSE:2404` | United Integrated Services Co., Ltd. | **+6.47%** | 988 TWD | 1,309,451 | $5.37B | none |
| `TWSE:6691` | YANKEY ENGINEERING Co. LTD. | **+6.31%** | 556 TWD | 920,549 | $2.12B | none |
| `TWSE:6944` | Mega Union Technology, Inc. | **+6.14%** | 553 TWD | 518,357 | $1.58B | none |
| `TWSE:6257` | Sigurd Microelectronics Corp. | **+5.88%** | 153 TWD | 4,489,896 | $2.12B | none |
| `TWSE:2610` | China Airlines Ltd. | **+5.79%** | 22.85 TWD | 54,002,364 | $4.03B | none |
| `TWSE:2449` | King Yuan Electronics Co., Ltd. | **+5.71%** | 194.5 TWD | 31,630,291 | $7.17B | none |
| `TWSE:2207` | Hotai Motor Co., Ltd. | **+5.44%** | 562 TWD | 1,323,789 | $9.01B | none |
| `TWSE:2855` | President Securities Corp. | **+5.29%** | 46.75 TWD | 2,709,697 | $2.16B | none |
| `TWSE:6446` | PharmaEssentia Corp. | **+5.17%** | 1220 TWD | 3,065,084 | $14.52B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:ATZ` | Aritzia, Inc. | **+6.28%** | 163.5 CAD | 8,701,351 | $12.20B | OTC |
| `TSX:EFX` | Enerflex Ltd. | **+5.80%** | 29.21 CAD | 944,884 | $2.36B | NYSE |
| `TSX:GRGD` | Groupe Dynamite Inc. | **+5.69%** | 59.02 CAD | 501,318 | $4.26B | OTC |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:ETL` | Eutelsat Communications SA | **+12.05%** | 1.7805 EUR | 3,241,415 | $2.04B | ADR |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **+16.57%** | 8.265 EUR | 1,229,411 | $1.47B | ADR |

## Method, source health & caveats

### Method

- **Universe** - the per-country TradingView scanner, server-side filtered on the *issuer's* country, `type=stock`, **one complete pull per region**; every pull was asserted on the set test (unique symbols == `totalCount`), and a truncated or paged pull would have been rejected rather than published. The 16 pulls cover 18,211 issuer-country rows. `us_listing` and the cross-venue cap check come from one America scanner pull (`stock` + `dr`, 13,395 rows).
- **Floors, applied after the cap conversion** - au $300M + volume >= 100,000; jp $300M; tw $200M; ca $200M; eu-de $300M + volume >= 50,000; eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at $100M; eu-ie $200M; eu-fi, eu-dk $100M; eu-pt, eu-gr $50M.
- **FX** - Frankfurter, rate date **2026-11-30**, local currency per 1 USD (EUR 0.91794, JPY 159.64, GBP 0.76639, AUD 1.5127, CAD 1.4278), with **TWD 32.964764** from open.er-api.com (updated Mon, 30 Nov 2026 00:02:32 UTC). The conversion is a **division** - `usd_cap = market_cap_local / rate_per_usd` - and `market_cap_local / close` was checked against the issuer's share count.
- **Venue collapse** - the issuer's **primary** venue's line wins (not the busiest), and a line whose implied prior close does not reconcile with the prior session's published close within 5% is a `stale_venue_print`; the off-official count is 0 for every region today, so no line was dropped on that test.
- **Cap carrier** - the cap is resolved to the issuer's **primary (common) line**, converted once on that line's own currency, and every line of the issuer carries it with `cap_source_symbol` recording the carrier; a group with no common line is dropped as `issuer_unresolved` (128 names in Canada, 1 each in Australia and Japan). A preferred line never outranks the common line on the company-level cap.
- **Venue-official price rule** - where the exchange's own close was obtained it is the published price and the third-party value is recorded in the row's `price_conflict` cell; where no official price could be obtained the source's close stands and the cell is empty. No row carries a `price_conflict` today, because no row's published price differs from an obtained official print.
- **CSV schema** - **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`), unchanged from the previous session; the cap is USD and the prices are in the listing currency, also unchanged.
- **Files written** - `international-eod/2026-11-30/`: 16 per-region CSVs (`au.csv`, `jp.csv`, `tw.csv`, `ca.csv`, `eu-de.csv`, `eu-fr.csv`, `eu-it.csv`, `eu-es.csv`, `eu-nl.csv`, `eu-be.csv`, `eu-at.csv`, `eu-pt.csv`, `eu-ie.csv`, `eu-fi.csv`, `eu-dk.csv`, `eu-gr.csv`), `summary.md`, `_manifest.json`, `_excluded.json`, `_carryover.json`.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView scanner (16 per-country endpoints) | scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan - filter country=<issuer country>, types=stock | ok | 16/16 complete pulls; every pull asserted on the SET test (unique symbols == totalCount); universe 17,478 rows |
| TradingView scanner (america) | scanner.tradingview.com/america/scan - types=stock,dr | ok | 13,395 rows, 13,395 unique, totalCount 13,395 - the us_listing map and the cross-venue cap check |
| Market session probe | market_session_probe.py --region <16 regions> --date 2026-11-30 | ok | 16/16 traded=yes on their own session bars - no closed region, so no region was removed |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-11-30, 30 currencies, local units per 1 USD |
| TWD rate | open.er-api.com/v6/latest/USD | ok | TWD 32.964764 per USD, updated Mon, 30 Nov 2026 00:02:32 +0000 |
| Yahoo chart (index levels) | query1.finance.yahoo.com/v8/finance/chart/{^AXJO,^N225,^TWII,^GSPTSE,^GDAXI,^FCHI,FTSEMIB.MI,^IBEX,^AEX,^BFX,^ATX,PSI20.LS,^ISEQ,^OMXH25,^OMXC20,^STOXX} | ok | 16/16 index series read; ^N225 and ^TWII publish the 30 Nov bar with a null close and carry the close in meta.regularMarketPrice (60,070.75 / 41,119.55), and ^OMXC20's 5d window holds a single bar, so its prior close came from meta.chartPreviousClose |
| Yahoo chart (TOPIX) | query1.finance.yahoo.com/v8/finance/chart/^TOPX | failed:404 | no Yahoo symbol for TOPIX - the level comes from note.com / Jiji (3,878.66) and is flagged as press-only in the index table |
| Yahoo chart (Taiwan constituents) | query1.finance.yahoo.com/v8/finance/chart/{2383.TW,6696.TWO,6488.TWO,4958.TW,7909.TWO,7917.TWO,6748.TWO} | ok | no 30 Nov bar published yet for individual Taiwan names (the index bar is published); the 27 Nov closes agree with the scanner's prior basis to within about 1% - the Taiwan rows are therefore cross-checked against the index and the press, not against a second close |
| Press and wires (catalysts) | Focus Taiwan/CNA, UURL, Kabutan, Minkabu, Reuters, AP, dpa-AFX, EQS, GlobeNewswire, ad-hoc-news, investing.com, MarketScreener, ideal-investisseur, Kapitales, Kalkine, samso, thebull, n-tv, Perplexity finance | ok | every published catalyst cell carries its source and date; names with no sourced driver are in '## No catalyst' |
| Prior sessions' artifacts | raw.githubusercontent.com/karizaco/minimax-cloud-outputs/main/international-eod/2026-11-{16,17,18,19,20,23,24,25,27}/<region>.csv | ok | 9 prior sessions fetched for the carry-over walk-back and the stale-print test; the archive has no 26 Nov session (the routine's US-holiday gate declined that fire) |

### Caveats

- **`market_cap` is USD; the prices are in the listing currency** - the `currency` column says which. The FX table is Frankfurter's 2026-11-30 rates (local units per 1 USD), with TWD from open.er-api; the caps are converted by DIVIDING the local-currency cap by the per-USD rate, never by multiplying it.
- **The index and the typical name disagree in several regions.** Taiwan's TAIEX rose 4.61% and Japan's Nikkei 2.32%, but Tokyo's Prime market had 731 risers against 776 decliners (Kabutan) - the index move was the AI and semiconductor complex carrying the weights, not a broad tape. Canada and Europe barely moved: the TSX added 0.32% and the DAX fell 0.27%.
- **Taiwan is the session's outlier and the file shows it.** 116 published names moved 5% or more, all upward, and 28 of them closed at the limit; the index rose 4.61%, its fourth-largest daily point gain on record. Taiwan's +/-10% prints are limit prices, not calculated moves (Focus Taiwan, 30 Nov).
- **Four TPEx (TPEX) names trade outside the TWSE +/-10% band** - TPEX:7909 +22.22%, TPEX:7917 +17.92%, TPEX:6696 +12.26% and TPEX:6748 +11.57%. The archive shows the same names outside the band on most of the last nine sessions (+41.67%, -22.90%, +21.37% on 24 and 20 November), so these are not one-day corporate-action artefacts; they are published as the venue reported them.
- **Eutelsat (EURONEXT:ETL) carries a third-party price conflict.** The scanner closes it at EUR 1.7805, up 12.05% on a prior close of EUR 1.589, which reconciles exactly with the prior session's published close and sits at the day's high; investing.com reported a 1.67 settle (-5.22% on the same prior base) and the US line EUTLF printed +12.64%. No venue-official Euronext print was obtained, so the row keeps the scanner close and carries no `price_conflict` cell; the differing third-party print is disclosed here instead.
- **Three press prints disagree with the scanner's close on the same day** - for OVH (EUR 14.72 on the scanner against EUR 14.47 at 17:11 local), for the DAX (25,373.68 on the official Xetra close) and for the ATHEX (2,534.35 on the Euronext Athens print). Where a third-party print was still intraday it was not published; where it was a close it agreed with the scanner (Soitec EUR 101.60, Teleperformance EUR 64.06, Vusiongroup EUR 145.30, Vienna Insurance EUR 78.50, Aritzia C$163.50, Celestica C$315.61).
- **The archive has no 26 November international session** - the routine's US-holiday gate declined that fire - so the prior-session anchor for today's stale-print test is 27 November, with 25, 24, 23, 20, 19, 18, 17 and 16 November behind it for the carry-over walk-back.
- **Carry-over rows are disclosed, not hidden.** A row whose close equals the prior session's close and whose volume is zero (or whose change field is a leftover) did not trade today; those rows stay in the CSVs with the source's own fields, are listed in `_carryover.json` with each instrument's last trade date, and are excluded from every movers table.
- **The day's US-listed reach is limited to the ADR/OTC lines.** Only the America scanner's issuer-name match can attach a US listing, so a foreign issuer with a US line that the matcher cannot pair is published as `none`; the US line's own cap is the second reading used for the cross-venue cap check, and a disagreement of more than 10% would be reported as a cap finding.
- **No row's price was taken from a CFD or a delayed quote.** Every close is the scanner's own session close for that venue, and the index table publishes the venue or index-provider close where one was obtained (Xetra for the DAX, Euronext Athens for the ATHEX, the exchange's own print for the others) with the source named in the row.
