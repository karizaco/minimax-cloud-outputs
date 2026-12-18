# Cron #05 eod-international-daily - Friday, 18 December 2026

**OK - 16 international EOD markets - caps in USD, prices in listing currency**

## TL;DR

- **Global markets ended the week higher, but the tape narrowed hard after Wednesday's chip melt-up**: 15 of the 16 regional benchmarks closed up on Friday, with the AEX leading at **+1.33% to 1,116.69**, the Nikkei **+1.20% to 60,482.35** (back above 60,000 for the first time since 8 December, +5.07% for the week, with the BOJ raising its policy rate to 1.50% on two dissenting votes), the DAX **+1.15%** and the STOXX 600 **+1.13% to 643.73**, and **4,278 names published** across the 16 per-region CSVs. The one benchmark lower was Denmark's OMX Copenhagen 20 at **-0.36% to 1,634.35**. Taiwan was the day's sharpest reversal: the TAIEX opened 763 points higher on the SOX's **+8.65%** overnight surge, peaked at 39,409.04 intraday and closed up just 170.15 points (**+0.44% to 38,437.38**) as Micron fell after hours and dragged the memory complex lower.
- **The most consequential move was Nanobiotix's -34.66%** on a delay to its phase 3 head-and-neck cancer trial, with MTU Aero Engines' **-8.84%** on its confirmation that it may bid for Melrose and GNI Group's **-18.57%** after the F351 approval close to home - and the moves a US trader can reach are named: **BlackBerry +8.68%** (NYSE) on upbeat fiscal Q3 results, **Pro Medicus +11.33%** (ADR) on the A$185m Northwell Health contract, **Xanadu Quantum +12.50%** (NASDAQ), **Renesas -8.02%** (ADR) on the $2.25bn Aras deal, **Nintendo +5.15%** (ADR), **MTU -8.84%** (ADR) and **Nanobiotix -34.66%** (ADR).
- **The caveat that changes how to read it: the unit convention, and a movers table that is a large-cap table**. `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD, DKK...), so a price column must never be compared across regions without the currency column. The published set is also the large-cap core above the per-region floors, and the movers table is gated at $1bn of market cap, 100,000 shares of volume and a 5% move, so Taiwan's index rose while its typical name did not: the TAIEX added 0.44% against a Taiwan median of **+0.00%** (402 names up against 390 down), and Europe's +1.13% came with an Italian median of **+0.54%**.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1535 | 1535 | 299 | $300M + vol >= 100,000 | 4 | 1219 | 11 | 2 | 0 | 1 | 0 |
| jp | 3 | 3911 | 3880 | 1377 | $300M | 7 | 2495 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2380 | 2380 | 846 | $200M | 60 | 1474 | 0 | 0 | 0 | 4 | 0 |
| ca | 3 | 4223 | 2686 | 585 | $200M | 59 | 1899 | 0 | 143 | 0 | 26 | 0 |
| eu-de | 1 | 4260 | 714 | 131 | $300M + vol >= 50,000 | 5 | 411 | 167 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 541 | 541 | 256 | $100M | 1 | 284 | 0 | 0 | 0 | 4 | 0 |
| eu-it | 1 | 374 | 374 | 172 | $100M | 2 | 200 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 228 | 228 | 130 | $100M | 22 | 76 | 0 | 0 | 0 | 17 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 74 | $100M | 1 | 27 | 0 | 0 | 0 | 1 | 0 |
| eu-at | 1 | 65 | 65 | 52 | $100M | 0 | 13 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 17 | 17 | 15 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 104 | $100M | 2 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 135 | 135 | 75 | $100M | 1 | 59 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 130 | 130 | 81 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18198 | 13084 | **4278** | | 164 | 8318 | 178 | 146 | 0 | 58 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4278** against 4,246 on 17 December (+0.8%), inside the archive's normal band. **No line was dropped on the stale-print test: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **58 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| eu-nl | AEX | 1,116.69 | +1.33% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^AEX (1,116.69, previous close 1,102.00); the archive's 17 Dec published close is the denominator |
| jp | Nikkei 225 | 60,482.35 | +1.20% | 2026-12-18 | the Tokyo session report (60,482 yen, +716 yen, +1.20%, back above 60,000 for the first time since 8 December, +5.07% for the week) and MSN Money's index page agree; the PDMA market report's Bloomberg-sourced table reads the same 60,482.35 (+1.20%) |
| eu-de | DAX | 25,464.88 | +1.15% | 2026-12-18 | dpa-AFX's European close (25,464.88, +289.37, +1.15%) and MarketWatch's Europe page (25,464.88, +1.15%) agree with the quote vendor's 18 Dec bar |
| eu* | STOXX Europe 600 | 643.73 | +1.13% | 2026-12-18 | MarketWatch's Europe page (SXXP +1.13% to 643.73) and dpa-AFX's European close agree with the quote vendor's 18 Dec bar |
| eu-it | FTSE MIB | 49,773.77 | +1.08% | 2026-12-18 | the quote vendor's 18 Dec settled bar for FTSEMIB.MI (49,773.77, previous close 49,244.00) |
| eu-ie | ISEQ All Share | 14,474.17 | +1.05% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^ISEQ (14,474.17, previous close 14,323.86) |
| eu-fr | CAC 40 | 8,154.31 | +0.99% | 2026-12-18 | MarketWatch's Europe page (PX1 +0.99% to 8,154.31) and dpa-AFX's European close agree with the quote vendor's 18 Dec bar |
| eu-fi | OMX Helsinki 25 | 6,119.99 | +0.98% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^OMXH25 (6,119.99, previous close 6,060.54) |
| eu-es | IBEX 35 | 19,003.50 | +0.88% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^IBEX (19,003.50, previous close 18,838.20) |
| jp* | TOPIX | 3,844.38 | +0.74% | 2026-12-18 | MSN Money's TOPIX page (3,844.38, +0.74%) and the Tokyo session report (3,844, +0.74%) agree; the quote vendor has no TOPIX bar |
| au | S&P/ASX 200 | 8,788.30 | +0.73% | 2026-12-18 | Market Index's ASX Evening Wrap (8,788.3, +63.9 points, +0.73%) and the quote vendor's 18 Dec bar agree |
| ca | S&P/TSX Composite | 34,779.31 | +0.72% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^GSPTSE (34,779.31, previous close 34,530.10) |
| eu-be | BEL 20 | 6,074.23 | +0.68% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^BFX (6,074.23, previous close 6,033.39) |
| tw | TAIEX | 38,437.38 | +0.44% | 2026-12-18 | Taipei Ticker's Taiwan close (38,437.38, +170.15 points, +0.44%, after opening 763.21 points higher and peaking at 39,409.04 intraday); the TPEx fell 1.14% to 300.16 |
| eu-pt | PSI 20 | 9,437.37 | +0.43% | 2026-12-18 | the quote vendor's 18 Dec settled bar for PSI20.LS (9,437.37, previous close 9,396.61) |
| eu-at | ATX | 6,195.74 | +0.43% | 2026-12-18 | the quote vendor's 18 Dec settled bar for ^ATX (6,195.74, previous close 6,169.17) |
| eu-gr | ATHEX General | 2,474.92 | +0.32% | 2026-12-18 | euro2day's Athens close report (the General Index closed at 2,474.92, +0.32%, after an intraday high of 2,486.84 and 2,482.12 at 17:00, with turnover of EUR756.7m of which 60% was the triple rebalancing); the PDMA market report's Bloomberg-sourced table reads 2,482.64 (+0.63%) at its own cut-off - the exchange close is published and the second print is disclosed |
| eu-dk | OMX Copenhagen 20 | 1,634.35 | -0.36% | 2026-12-18 | Nasdaq's OMXC20 index history (1,634.35 for 12/18/2026, previous close 1,640.28) and Investing.com's Danish close report agree; the quote vendor's 18 Dec bar carries no prior session, so the archive's 17 Dec published close is the denominator |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only, and the table is sorted by percentage change, highest first. Every change is computed against the **17 December published close** for that region, so the series stays continuous with the archive; the Nikkei and the TAIEX come from the exchange wires because the quote vendor had not stamped their 18 December bars, and the ATHEX carries a second print (PDMA's Bloomberg-sourced 2,482.64, +0.63%) that is disclosed rather than averaged away.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 299 | +0.79% | 205 / 76 / 18 | -9.05% | +11.33% |
| jp | 1377 | +0.34% | 865 / 464 / 48 | -18.57% | +37.21% |
| tw | 846 | +0.00% | 402 / 390 / 53 | -10.00% | +10.00% |
| ca | 585 | +0.21% | 319 / 201 / 40 | -9.25% | +13.92% |
| eu-de | 131 | +0.80% | 94 / 34 / 3 | -8.84% | +10.34% |
| eu-fr | 256 | +0.50% | 147 / 78 / 31 | -34.66% | +8.47% |
| eu-it | 172 | +0.54% | 111 / 47 / 10 | -7.25% | +5.09% |
| eu-es | 130 | +0.49% | 69 / 33 / 11 | -5.97% | +4.79% |
| eu-nl | 55 | +1.14% | 44 / 10 / 1 | -2.51% | +2.70% |
| eu-be | 74 | +0.80% | 54 / 13 / 7 | -3.77% | +6.18% |
| eu-at | 52 | +0.36% | 28 / 13 / 10 | -15.25% | +4.08% |
| eu-pt | 26 | +0.00% | 11 / 9 / 6 | -3.68% | +2.68% |
| eu-ie | 15 | +0.75% | 14 / 1 / 0 | -2.38% | +1.61% |
| eu-fi | 104 | +0.69% | 70 / 29 / 5 | -5.63% | +6.69% |
| eu-dk | 75 | +0.78% | 52 / 21 / 2 | -2.88% | +7.81% |
| eu-gr | 81 | +0.20% | 44 / 28 / 9 | -3.53% | +6.09% |

Breadth is computed from the written rows only, and it is where the index and the typical name disagree: Taiwan's TAIEX added 0.44% but its median name was flat at **+0.00%** (402 up against 390 down) as the memory and PCB complex sold off, and Denmark's index fell 0.36% while its median name rose **+0.78%** - the only region where the index and the typical name point in opposite directions.

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its `us_listing`, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with no sourced driver does not appear here; it is in **No catalyst**. The gate is $1bn of market cap and 100,000 shares of volume, and carry-over rows are excluded. 24 of the 59 qualifying movers carry a sourced driver; the other 35 are in **No catalyst**.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:PME` | Pro Medicus, Ltd. | **+11.33%** | 249.26 AUD | 649k | $15.13B | ADR | **A$185m, ten-year Northwell Health contract**: Pro Medicus rose 11.33% to A$249.26 after the medical-imaging software group announced a A$185 million, 10-year "Full Stack" contract with Northwell Health - the largest health system in the New York metro - delivered through its US subsidiary Visage Imaging across Northwell's 28 hospitals and 1,000-plus outpatient facilities on a transactional licensing model; the shares hit a one-year high intraday (Investing.com's Pro Medicus report, 18 Dec; Market Index's ASX Evening Wrap, 18 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:2160` | GNI Group Ltd. | **-18.57%** | 2188 JPY | 20.20m | $1.10B | none | **Profit-taking after the F351 approval**: GNI Group dropped 18.57% to yen2,188 on heavy volume (20.2m shares) after regulatory approval of its F351 candidate; the company published a notice on share-price volatility in both itself and its consolidated subsidiary Gyre Therapeutics, said it has no additional material information to disclose, and asked investors to trade on official disclosures rather than speculation (GNI Group's own IR notice, 18 Dec) |
| `TSE:6723` | Renesas Electronics Corporation | **-8.02%** | 2659.5 JPY | 41.64m | $31.82B | ADR | **The Aras acquisition, paid for in cash**: Renesas Electronics fell 8.02% to yen2,659.5 after it announced it is buying US product-development software maker Aras Corp for $2.25 billion in an all-cash deal from GI Partners; the shares erased their early gains on the announcement and posted their biggest drop in about three weeks (Bloomberg, 18 Dec; Bloomberg Law, 18 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:2395` | Advantech Co., Ltd. | **+9.92%** | 776 TWD | 10.31m | $18.54B | none | **The semiconductor complex, with TSMC back above its monthly average**: Advantech rose 9.92% to NT$776 as semiconductor buying resumed, with TSMC recapturing its monthly moving average and Advantech named among the names leading the sector (Gate News' Taiwan wrap, 18 Dec; Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2344` | Winbond Electronics Corp. | **-9.78%** | 101.5 TWD | 118.69m | $16.05B | none | **Memory sold off after Micron's after-hours fall**: Winbond fell 9.78% to NT$101.5, closing limit-down on 118.7m shares as the memory complex gave back two straight limit-up sessions after Micron fell in the US after hours; foreigners sold 29,000 lots (Taipei Ticker's Taiwan close, 18 Dec; Economic Daily News via Taipei Ticker) |
| `TWSE:2408` | Nanya Technology Corporation | **-8.98%** | 289 TWD | 77.34m | $33.05B | none | **Memory sold off after Micron's after-hours fall**: Nanya Technology fell 8.98% to NT$289, slipping below NT$300 with foreigners selling 19,000 lots as the DRAM maker followed Micron's after-hours drop (Taipei Ticker's Taiwan close, 18 Dec; Zero One's daily intelligence brief, 18 Dec) |
| `TWSE:6213` | ITEQ Corporation | **-8.90%** | 471 TWD | 39.52m | $5.68B | none | **The PCB names gave back two days of gains**: ITEQ fell 8.90% to NT$471, one of the PCB and materials names that surrendered their earlier gains as the glass-and-ceramics index lost 7.01% and the plastics index 5.71% (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **-8.58%** | 197 TWD | 121.23m | $51.66B | none | **The materials names gave back their limit-up**: Nan Ya Plastics fell 8.58% to NT$197 after a limit-up session, with the plastics index down 5.71% and the glass-fibre-cloth makers surrendering gains (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2049` | HIWIN Technologies Corp. | **+8.58%** | 348 TWD | 21.51m | $3.43B | none | **The robotics limit-up wave**: HIWIN rose 8.58% to NT$348 with the robotics names - Tongtai Machine, Nexaiot and ADLINK among them - hitting daily limit-up prices as the sector extended its rally (Gate News' Taiwan wrap, 18 Dec) |
| `TPEX:6274` | Taiwan Union Technology Corporation | **-8.13%** | 576 TWD | 4.16m | $5.68B | none | **The PCB and materials names gave back two days of gains**: Taiwan Union Technology fell 8.13% to NT$576 in the electronic-components sell-off (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **-7.95%** | 411 TWD | 42.18m | $7.11B | none | **The PCB names gave back two days of gains**: Kinsus Interconnect fell 7.95% to NT$411 with the PCB complex in the plastics-and-materials sell-off (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:1802` | Taiwan Glass Industry Corp. | **-7.68%** | 54.1 TWD | 243.22m | $5.15B | none | **The glass-and-ceramics index lost 7.01%**: Taiwan Glass Industry fell 7.68% to NT$54.1 with the glass-fibre-cloth makers surrendering their gains (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-6.31%** | 505 TWD | 3.84m | $10.53B | none | **The PCB names gave back two days of gains**: Nan Ya Printed Circuit Board fell 6.31% to NT$505 with the PCB complex (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **-6.28%** | 537 TWD | 7.26m | $1.55B | none | **The plastics index lost 5.71%**: Ta Liang Technology fell 6.28% to NT$537 with the plastics and materials names (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2492` | Walsin Technology Corporation | **-6.24%** | 225.5 TWD | 27.67m | $3.52B | none | **The electronic-components complex gave back gains**: Walsin Technology fell 6.24% to NT$225.5 after two limit-up sessions, as the components complex sold off (Taipei Ticker's Taiwan close, 18 Dec) |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **-6.10%** | 100 TWD | 68.91m | $1.98B | none | **The glass-fibre-cloth makers surrendered their gains**: Fulltech Fiber Glass fell 6.10% to NT$100 with the glass-and-ceramics index down 7.01% (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2539` | Sakura Development Co., Ltd. | **+5.87%** | 28.85 TWD | 1.03m | $1.20B | none | **The central bank's property easing**: Sakura Development rose 5.87% to NT$28.85 with the construction names, which the central bank's rate move and four property-market easing measures drove to daily limit-up prices (Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:2383` | Elite Material Co., Ltd. | **-5.74%** | 3780 TWD | 4.64m | $43.43B | none | **The materials complex sold off**: Elite Material fell 5.74% to NT$3,780 with the copper-clad-laminate and materials names that surrendered their earlier gains (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2352` | Qisda Corporation | **+5.63%** | 27.2 TWD | 9.61m | $1.23B | none | **The semiconductor complex, with TSMC back above its monthly average**: Qisda rose 5.63% to NT$27.2, named among the semiconductor names that led as TSMC recaptured its monthly moving average (Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:2548` | Huaku Development Co., Ltd. | **+5.45%** | 106.5 TWD | 13.39m | $1.02B | none | **The central bank's property easing**: Huaku Development rose 5.45% to NT$106.5 with the construction names limit-up after the central bank raised rates and eased four property-market measures (Gate News' Taiwan wrap, 18 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:BB` | BlackBerry Limited | **+8.68%** | 18.4 CAD | 13.60m | $6.88B | NYSE | **An upbeat fiscal third quarter**: BlackBerry rose 8.68% to CA$18.40 - the biggest gainer on the TSX Composite - after its upbeat fiscal Q3 results; the shares traded as high as CA$19.13 intraday and are up more than 26% since last Friday (Yahoo Finance's TSX Today, 18 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:MTX` | MTU Aero Engines AG | **-8.84%** | 302.1 EUR | 877k | $19.11B | ADR | **It confirmed it may bid for Melrose**: MTU Aero Engines fell 8.84% to EUR302.10 after confirming it is at an early stage of looking at a possible offer for Melrose Industries, the UK owner of GKN Aerospace - which already has a conditional offer of up to 705.4p a share, about GBP8.8bn, from Bain Capital and Advent International; investors fear a bidding contest could push the price up and leave MTU overpaying and stretching its finances (dpa-AFX via InvestPulse, 18 Dec; MarketScreener, 18 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:NANO` | Nanobiotix SA | **-34.66%** | 19.08 EUR | 1.33m | $1.59B | ADR | **A phase 3 trial delay**: Nanobiotix collapsed 34.66% to EUR19.08 after announcing a delay to its phase 3 head-and-neck cancer trial, closing at the session low area after opening at EUR23.70 (ideal-investisseur, 18 Dec, 17:35 CET) |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:HLUN_A` | H. Lundbeck A/S Class A | **+7.81%** | 75.9 DKK | 446k | $10.47B | OTC | **A pivotal phase 3 start**: H. Lundbeck's Class A rose 7.81% to DKK75.90 after the company started the pivotal phase 3 trial of its PACAP migraine drug; the Class A line is the thin one - 445,852 shares against 2.44m in Class B, which rose 0.54% to DKK74.95 (pharmaphorum, 18 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -22% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:VRC | Volt Resources Ltd | **+100.00%** | 0.004 | 46.71m | $9.1m | cleared the volume and move gates, but its market cap is under the $300M + vol >= 100,000 cap floor |
| ASX:SIS | Simble Solutions Ltd. | **+50.00%** | 0.003 | 749k | $4.8m | cleared the volume and move gates, but its market cap is under the $300M + vol >= 100,000 cap floor |
| ASX:SPQ | Superior Resources Limited | **+50.00%** | 0.003 | 5.21m | $4.3m | cleared the volume and move gates, but its market cap is under the $300M + vol >= 100,000 cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:4582 | Symbio Pharmaceuticals Limited | **-35.21%** | 92 | 33.11m | $112.7m | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:2459 | AUN Consulting, Inc. | **+34.09%** | 118 | 5.48m | $4.1m | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:7771 | Nihon Seimitsu Co., Ltd. | **+27.93%** | 229 | 3.96m | $26.6m | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7978 | MACHAN INTERNATIONAL CO LTD | **+63.77%** | 90.4 | 713k | $103.8m | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TWSE:6108 | APCB Inc. | **+43.01%** | 48.05 | 784k | $142.9m | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:7959 | Full Chain Materials Int'l Co., Ltd. | **+14.66%** | 64.9 | 637k | $92.4m | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:APN | Altiplano Metals Inc. | **+100.00%** | 0.01 | 311k | $614954 | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:ABC | Absolutely Critical Resources Corp. | **+100.00%** | 0.01 | 803k | $169046 | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:UIG | Urban Infrastructure Group Inc. | **+100.00%** | 0.04 | 337k | $1.2m | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:BRNK | BRANICKS Group AG | **-10.47%** | 0.385 | 184k | $38.8m | cleared the volume and move gates, but its market cap is under the $300M + vol >= 50,000 cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALCRB | Carbios SA | **+51.92%** | 3.16 | 282k | $37.6m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALIBR | Calibre | **+50.00%** | 0.0003 | 5.26m | $7.2m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALREE | REED | **+40.00%** | 0.0014 | 31.92m | $1.9m | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:MTV | Mondo TV S.p.A. | **-9.90%** | 0.0091 | 5.55m | $5.4m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:AMB | Ambromobiliare S.p.A. | **+6.34%** | 0.436 | 115k | $5.3m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:AEF | Aeffe S.p.A. | **-5.77%** | 0.0718 | 486k | $8.0m | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:CITY | Club De Futbol Intercity SAD | **-14.88%** | 0.0103 | 41.89m | $5.3m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:SAI | Substrate Artificial Intelligence SA | **+14.49%** | 0.0245 | 32.11m | $21.8m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:VANA | Vanadi Coffee SA | **-7.59%** | 0.0073 | 4.41m | $2.1m | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **+12.40%** | 0.1124 | 1.49m | $43.4m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:SIFG | Sif Holding N.V. | **+11.90%** | 3.01 | 261k | $86.1m | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ONTEX | Ontex Group N.V. | **+7.12%** | 1.234 | 639k | $99.8m | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:WETTERI | Wetteri Oyj | **-29.03%** | 0.0616 | 831k | $15.0m | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:FARON | Faron Pharmaceuticals Oy | **+6.62%** | 0.322 | 2.24m | $65.6m | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

Names that moved with **no sourced driver of their own** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row, and the full published row for each is in its region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:GMD` | Genesis Minerals Limited | **-6.90%** | 7.42 AUD | 62.80m | $10.20B | OTC | No company-specific release found - Genesis Minerals fell 6.90% to A$7.42 as the gold miners lagged the tech-led ASX rally (Market Index's ASX Evening Wrap, 18 Dec; FNArena's ASX winners and losers, 18-12-26) |
| `ASX:EQR` | EQ Resources Limited | **-6.15%** | 0.305 AUD | 180.81m | $1.09B | OTC | No company-specific release found - EQ Resources fell 6.15% to A$0.305 with the resource and battery-materials names lagging the risk-on session (FNArena's ASX winners and losers, 18-12-26; Market Index's ASX Evening Wrap, 18 Dec) |
| `ASX:MP1` | Megaport Ltd. | **+5.23%** | 15.5 AUD | 2.87m | $2.34B | OTC | No company-specific release found - Megaport rose 5.23% to A$15.50 with the technology rebound that led the ASX; its last ASX announcements were the 16 December application for quotation of securities and the 15 December completion of its Aryaka Networks purchase, and a 9 December cyber-security incident response (AFR's MP1 announcements page, 18 Dec; Market Index's ASX Evening Wrap, 18 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:456A` | Human Made Inc. | **+6.81%** | 1929 JPY | 954k | $1.03B | none | No company-specific release found - Human Made rose 6.81% to yen1,929; the Nikkei's advance was led by Advantest (+4.95%, worth about 297 index points) and the small-growth names, and Human Made published no company-specific release (the Tokyo session report, 18 Dec) |
| `TSE:7974` | Nintendo Co., Ltd. | **+5.15%** | 9000 JPY | 13.09m | $61.10B | ADR | No company-specific release found - Nintendo rose 5.15% to yen9,000 with the consumer names; it published no company-specific release on the session (the Tokyo session report, 18 Dec) |
| `TSE:7003` | Mitsui ES Holdings Co., Ltd. | **+5.02%** | 3616 JPY | 2.32m | $2.15B | OTC | No company-specific release found - Mitsui E&S Holdings rose 5.02% to yen3,616 on the Tokyo rally; it published no company-specific release on the session (the Tokyo session report, 18 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:6223` | MPI Corporation | **-9.98%** | 3745 TWD | 1.53m | $12.32B | none | No company-specific release found - MPI Corporation fell 9.98% to NT$3,745 with the PCB names that surrendered two days of gains after the index opened 763 points higher on the SOX's 8.65% overnight surge (Taipei Ticker's Taiwan close, 18 Dec; Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:2464` | Mirle Automation Corp. | **+9.97%** | 198.5 TWD | 43.61m | $1.25B | none | No company-specific release found - Mirle Automation rose 9.97% to NT$198.5 with the industrial-automation names in a session led by semiconductors and robotics; it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:9921` | Giant Manufacturing Co., Ltd. | **+9.89%** | 93.3 TWD | 4.78m | $1.01B | none | No company-specific release found - Giant Manufacturing rose 9.89% to NT$93.30 in a session whose leadership was in semiconductors and robotics; it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+9.24%** | 1360 TWD | 6.00m | $3.52B | none | No company-specific release found - Kaori Heat Treatment rose 9.24% to NT$1,360 with the industrial names in the risk-on session; it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:6414` | Ennoconn Corp. | **+8.59%** | 341.5 TWD | 3.25m | $1.49B | none | No company-specific release found - Ennoconn rose 8.59% to NT$341.50 with the semiconductor names; it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TPEX:6696` | Lin BioScience, Inc. | **+8.41%** | 116 TWD | 5.70m | $2.70B | none | No company-specific release found - Lin BioScience rose 8.41% to NT$116; the day's leadership was in semiconductors and robotics and it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TPEX:3529` | eMemory Technology, Inc. | **+8.10%** | 3470 TWD | 914k | $7.09B | none | No company-specific release found - eMemory Technology rose 8.10% to NT$3,470 with the semiconductor complex as TSMC recaptured its monthly moving average; it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+7.59%** | 1630 TWD | 3.99m | $3.29B | none | No company-specific release found - Syntec Technology rose 7.59% to NT$1,630 with the PCB-equipment names; it published no company-specific release (Taipei Ticker's Taiwan close, 18 Dec) |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **-7.57%** | 2015 TWD | 917k | $2.17B | none | No company-specific release found - Chunghwa Precision Test fell 7.57% to NT$2,015 with the testing and packaging names that gave back the semiconductor complex's gains (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **-7.23%** | 288.5 TWD | 7.66m | $1.76B | none | No company-specific release found - Visual Photonics Epitaxy fell 7.23% to NT$288.50 with the AI-hardware names; it published no company-specific release (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **-7.04%** | 3105 TWD | 735k | $3.68B | none | No company-specific release found - WinWay Technology fell 7.04% to NT$3,105; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **-5.84%** | 217.5 TWD | 7.52m | $1.06B | none | No company-specific release found - Topoint Technology fell 5.84% to NT$217.50; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:3008` | LARGAN Precision Co., Ltd. | **-5.84%** | 4030 TWD | 2.07m | $16.92B | none | No company-specific release found - LARGAN Precision fell 5.84% to NT$4,030 with the consumer names lagging the semiconductor-led session; it published no company-specific release (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:6531` | AP Memory Technology Corp. | **-5.68%** | 440 TWD | 2.16m | $2.50B | none | No company-specific release found - AP Memory Technology fell 5.68% to NT$440 with the memory complex that sold off after Micron's after-hours fall (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:1519` | Fortune Electric Co., Ltd. | **+5.65%** | 617 TWD | 6.07m | $6.13B | none | No company-specific release found - Fortune Electric rose 5.65% to NT$617 with the materials names; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:3715` | Dynamic Holding Co Ltd | **-5.59%** | 160.5 TWD | 28.84m | $1.46B | none | No company-specific release found - Dynamic Holding fell 5.59% to NT$160.50; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **+5.47%** | 1640 TWD | 3.49m | $3.24B | none | No company-specific release found - Universal Microwave Technology rose 5.47% to NT$1,640 with the 800G/AI-hardware names; it published no company-specific release (Gate News' Taiwan wrap, 18 Dec) |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **-5.37%** | 1410 TWD | 438k | $1.49B | none | No company-specific release found - Hermes Testing Solutions fell 5.37% to NT$1,410 with the testing names; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TPEX:3131` | Grand Process Technology Corporation | **-5.33%** | 1155 TWD | 1.00m | $1.10B | none | No company-specific release found - Grand Process Technology fell 5.33% to NT$1,155; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **-5.29%** | 680 TWD | 19.09m | $11.39B | none | No company-specific release found - Gold Circuit Electronics fell 5.29% to NT$680 with the PCB names; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **-5.29%** | 349 TWD | 14.55m | $1.85B | none | No company-specific release found - Holy Stone Enterprise fell 5.29% to NT$349 with the PCB names; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **-5.27%** | 260.5 TWD | 12.83m | $2.03B | none | No company-specific release found - CO-TECH Development fell 5.27% to NT$260.50; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TPEX:7734` | Ableprint Technology Co Ltd | **-5.17%** | 1650 TWD | 420k | $1.46B | none | No company-specific release found - Ableprint Technology fell 5.17% to NT$1,650; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |
| `TWSE:1795` | Lotus Pharmaceutical Co., Ltd. | **+5.06%** | 176.5 TWD | 2.98m | $1.35B | OTC | No company-specific release found - Lotus Pharmaceutical rose 5.06% to NT$176.50; it published no company-specific release on the session (Taipei Ticker's Taiwan close, 18 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:XNDU` | Xanadu Quantum Technologies Limited Class B | **+12.50%** | 5.4 CAD | 3.59m | $1.06B | NASDAQ | No company-specific release found - Xanadu Quantum rose 12.50% to CA$5.40 with the TSX's technology names on a day when the composite added 0.72%; it published no company-specific release on the session (Yahoo Finance's TSX Today, 18 Dec) |
| `TSX:SDE` | Spartan Delta Corp | **+5.05%** | 14.77 CAD | 826k | $2.00B | ADR | No company-specific release found - Spartan Delta rose 5.05% to CA$14.77 with the energy names as gold fell 1.83%; it published no company-specific release on the session (Yahoo Finance's TSX Today, 18 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:TKMS` | TKMS AG & Co. KGaA | **+7.54%** | 84.1 EUR | 241k | $5.32B | OTC | No company-specific release found - TKMS rose 7.54% to EUR84.10 with the German small-cap names; it published no company-specific release on the session (dpa-AFX's European close, 18 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:VU` | VusionGroup S.A. | **+8.47%** | 166.5 EUR | 159k | $2.77B | OTC | No company-specific release found - VusionGroup rose 8.47% to EUR166.50, touching EUR158.50 earlier, its highest in 150 sessions and the top of the SBF 120, but it published no company-specific release on the session (ideal-investisseur, 18 Dec) |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `VIE:CAI` | CA Immobilien Anlagen AG | **-9.22%** | 19.2 EUR | 148k | $2.00B | OTC | No company-specific release found - CA Immobilien fell 9.22% to EUR19.20; it published no company-specific release on the session (dpa-AFX's European close, 18 Dec) |

## Method, source health & caveats

### Method

- **Universe**: the TradingView per-country scanner's rows filtered on the **issuer's** `country` column (the endpoint takes it as `filter`; the `filters` key is silently ignored), `type == stock`, one complete pull per region, each pull asserted on the set test (rows == totalCount == distinct symbols). The America scanner (`stock` + `dr`) supplies the US-listing map and the cross-venue cap check.
- **Floors** (USD, applied after the FX conversion): au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX**: frankfurter.dev (local currency per 1 USD), rate date **2026-12-18**, and TWD from open.er-api.com/v6/latest/USD (Fri, 18 Dec 2026 00:02:31 +0000). The table is **local currency per 1 USD**, so the conversion is a **division**: `usd_cap = market_cap_basic / FX_per_USD`. `market_cap_basic` is in the listing currency, and the direction was checked with a share-count reconciliation (`market_cap_basic / close` returns the issuer's share count) and one row satisfying `usd_cap * FX_per_USD == market_cap_local`.
- **Venue collapse**: the issuer's **primary** listing venue's line wins (ASX; TSE/NAG/FSE/SAPSE; TWSE/TPEX; TSX/TSXV/CSE/NEO; XETR and the German secondary venues), and a line whose implied prior close fails to reconcile with the prior session's published close by more than 5% is dropped as a stale venue print. Today's off-official count is 0 in every region.
- **Cap carrier**: the cap is resolved to the issuer's **primary common line** (the line whose own cap carries the source's fractional per-line signature), converted **once** using that line's currency, and every line of the issuer carries it; `cap_source_symbol` records the line it came from. A preferred line carries the issuer's company-level cap and never outranks the common line on it. Every carried cap is asserted to resolve to the same issuer (same venue and ticker root) or the group is dropped.
- **Venue-official price rule**: where an official exchange print and a third-party quote disagree, the official close is published and the delta appears in the `price_conflict` cell. No row carries a conflict today - the `price_conflict` column is empty on every published row; the one conflict of the session, the ATHEX close, is disclosed in the index table's source cell.
- **CSV schema**: **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`) - unchanged from the 17 December session. `market_cap` is USD; the prices are in the listing currency named by the `currency` column.
- **Files written**: 16 per-region CSVs (au, jp, tw, ca, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-ie, eu-fi, eu-dk, eu-gr), `summary.md`, `_manifest.json`, `_excluded.json` and `_carryover.json` - all in `international-eod/2026-12-18/`.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner (16 regions) | POST scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan, country filter | ok | 16/16 complete pulls, every one asserted on the set test (rows == totalCount == distinct symbols); no region was truncated |
| TradingView America scanner | POST scanner.tradingview.com/america/scan, types stock+dr | ok | 13,752 rows, 13,752 distinct, 1,664 depositary receipts - the US-listing map and the cross-venue cap check |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-18; local currency per 1 USD |
| open.er-api FX | open.er-api.com/v6/latest/USD | ok | TWD 33.085371 (Fri, 18 Dec 2026 00:02:31 +0000) |
| Market session probe (16 regions) | intl_scripts/market_session_probe.py --region <r> --date 2026-12-18 | ok | 16/16 traded=yes, every one with a session bar dated 2026-12-18 - no region was skipped |
| Quote vendor (index levels) | query1.finance.yahoo.com/v8/finance/chart/{symbol} | partial | 14 of 18 index symbols carry an 18 December bar. **^N225 and ^TWII still serve the 17 December session** (the vendor had not stamped Asia's 18 December bars), and **ATHEX.GR and ^TOPX have no bar at all** - so the Nikkei, the TAIEX and the TOPIX come from the exchange wires and the ATHEX from euro2day's Athens close report |
| Index cross-checks | MarketWatch, dpa-AFX, Market Index, Taipei Ticker, the Tokyo session report, MSN Money, euro2day, PDMA, Nasdaq's OMXC20 history, Investing.com | ok | the AEX, DAX, STOXX 600, CAC 40, Nikkei, TOPIX, TAIEX, ASX 200, ATHEX General, OMX Copenhagen 20 and the FTSE MIB all carry a second reading; the ATHEX carries a disclosed third-party print |
| Catalyst research (web_search, inline) | exchange wires, company releases, analyst notes, IR notices | ok | every published mover row carries a sourced driver with its source and date; 35 names are published in **No catalyst** because no driver was sourced |
| MCP availability probe | _shared/probe_mcp.py | ok | no financial MCP is registered in this runtime - the scanner and the quote vendor were used instead; the absent mcp__* tools are not an error |

### Caveats

- **58 rows are carry-overs** - instruments that did not trade in their market today. Their close and change_pct are the last session's and are published as the source returned them (the schema is fixed at 18 columns), listed with their `last_trade_date` in `_carryover.json`, and excluded from every movers list. ca 26, eu-es 17, tw 4, eu-it 4, eu-fr 4, eu-gr 1, eu-be 1, au 1.
- **Index levels are not the published set's weights.** The published universe is the large-cap core above the per-region floors, so an index move and the median name legitimately disagree (Taiwan +0.44% index against a +0.00% median; the AEX +1.33% against a +1.14% median).
- **The ATHEX close carries a disclosed conflict**: the exchange's own close is 2,474.92 (+0.32%) per euro2day's 17:46 report, while the PDMA market report's Bloomberg-sourced table reads 2,482.64 (+0.63%) at its own cut-off; the exchange close is published and the second print is disclosed in the index table rather than averaged.
- **The movers table is gated** at $1bn of market cap, 100,000 shares of volume and a 5% move, so it is a large-cap table. The day's larger percentage moves sit in the CSVs and in **Below the gate**, and the sub-cent names there carry little information beyond their price.
- **`market_cap` is USD and the prices are in the listing currency** - the single easiest thing to misread in this file.
- **Sector rotation** across the written rows (median change per sector, sectors with at least five priced rows): Taiwan's robotics and semiconductor names led the upside while memory was the weakest group; Europe's chip-equipment and construction names carried the +1.13% STOXX 600; the Canadian energy names fell with gold, which lost 1.83%. In Greece, 60% of the day's EUR756.7m turnover was the triple rebalancing, not conviction.
- **The day's macro drivers were read on a different session**: the BOJ raised its policy rate to 1.50% with two dissenting votes, Taiwan's central bank raised rates and eased four property-market measures, and Micron's record guidance was beaten but the shares fell after hours - which is why Taiwan's index closed a fraction of a percent up after a 1,100-point intraday gain.

