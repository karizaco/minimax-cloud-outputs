# Cron #05 eod-international-daily - Thursday, 31 December 2026

**OK - 10 international EOD markets traded, 6 closed for the year-end holiday - caps in USD, prices in listing currency**

## TL;DR

- **Ten of the sixteen markets traded on the year's last session, and the tape was a risk-off close with one commodity bid**: Europe was flat-to-lower - **Amsterdam -0.01%**, **Brussels +0.05%**, **Lisbon +0.08%**, **Athens +0.04%**, **Paris -0.32%**, **Madrid -0.24%** - with the **STOXX 600 -0.05%** still ending 2026 up about 11.9%, a fourth straight annual gain; Asia was lower on the **TAIEX -0.62%** and the **ASX 200 -0.90%**, while **Canada -0.41%** closed 2026 up about 11%; **2,343 names** are published across the ten live per-region CSVs.
- **The one move that changed the tape was the copper squeeze**: President Trump announced a **15% tariff on refined copper imports effective 1 January** (ores and concentrates excluded), which sent Comex March copper up about **10% to $6.03/lb** and lifted the entire Canadian copper complex - **Trekor Metals +24.40%**, **Capstone Copper +13.95%**, **Hudbay Minerals +13.58%**, **First Quantum +8.67%**, **Lundin +6.31%**, **Ivanhoe Mines +5.53%**, **Ero Copper +5.15%**, **Altius +5.68%**, **NGEx Minerals +7.65%** - while Taiwan's answer to the same metal move was a limit-up wave in security and networking names (**Accton +9.97%**, **Arcadyan +9.98%**). The moves a US trader can actually reach are **Capstone +13.95% (ADR)**, **First Quantum +8.67% (ADR)**, **Lundin +6.31% (ADR)**, **Trekor +24.40% (NYSE)**, **Hudbay +13.58% (NYSE)** and **Ero +5.15% (NYSE)**.
- **The caveat that changes how to read it: the unit convention, and six markets with no session at all.** market_cap is USD while open/high/low/close stay in the listing currency (TWD, CAD, EUR, AUD), so a price column must never be compared across regions without the currency column. **Six of the sixteen regions had no session on 31 December - Japan, Germany, Italy, Austria, Finland and Denmark** (year-end closures, confirmed twice: the session probe answers NO-SESSION and the scanner's rows are identical to 30 December), so their index rows carry the **30 December** close with that date in the cell, and their names are absent from the CSVs entirely. The movers table is also a **large-cap table** - gated at $1bn of market cap, 100,000 shares of volume and a 5% move - so the largest percentages in the file are sub-cent micro-caps whose prices, not their percentages, carry the information.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1522 | 1522 | 263 | $300M + vol >= 100,000 | 4 | 1201 | 52 | 2 | 0 | 1 | 0 |
| jp | - | - | - | **closed** | - | - | - | - | - | - | - | - |
| tw | 2 | 2370 | 2370 | 859 | $200M | 58 | 1453 | 0 | 0 | 0 | 5 | 0 |
| ca | 3 | 4163 | 2680 | 584 | $200M | 51 | 1902 | 0 | 143 | 0 | 38 | 0 |
| eu-de | - | - | - | **closed** | - | - | - | - | - | - | - | - |
| eu-fr | 1 | 541 | 541 | 255 | $100M | 2 | 284 | 0 | 0 | 0 | 4 | 0 |
| eu-it | - | - | - | **closed** | - | - | - | - | - | - | - | - |
| eu-es | 1 | 233 | 233 | 128 | $100M | 22 | 83 | 0 | 0 | 0 | 12 | 0 |
| eu-nl | 1 | 75 | 75 | 55 | $100M | 0 | 20 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 75 | $100M | 1 | 25 | 0 | 0 | 0 | 0 | 0 |
| eu-at | - | - | - | **closed** | - | - | - | - | - | - | - | - |
| eu-pt | 1 | 33 | 33 | 27 | $50M | 0 | 6 | 0 | 0 | 0 | 2 | 0 |
| eu-ie | 1 | 18 | 18 | 16 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | - | - | - | **closed** | - | - | - | - | - | - | - | - |
| eu-dk | - | - | - | **closed** | - | - | - | - | - | - | - | - |
| eu-gr | 1 | 130 | 130 | 81 | $50M | 0 | 49 | 0 | 0 | 0 | 0 | 0 |
| **total** | | 9186 | 7703 | **2343** | | 138 | 5025 | 52 | 145 | 0 | 62 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every live region. Written rows are **2343** across ten markets - the six year-end closures remove Japan's, Germany's, Italy's, Austria's, Finland's and Denmark's names from the file, and the ten that traded carry 7703 unique instruments above the floors. **62 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list. **0 of the published rows breach the 10% cross-venue cap agreement.**

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| jp* | TOPIX | 3,981.45 | +0.63% | 2026-12-30 | the JPX real-time index values at 15:30 JST on the last session of 2026 (30 Dec); the scanner agrees exactly |
| jp | Nikkei 225 | 61,060.46 | +0.50% | 2026-12-30 | CLOSED on 31 Dec (JPX year-end holiday - the Nikkei's last 2026 session was 30 December) - the level shown is that session's official close, +304.65 points (Nikkei Indexes, 30 Dec); the scanner reads 61,060.24, a 0.22-point difference |
| eu-at | ATX | 6,441.32 | +0.29% | 2026-12-30 | CLOSED on 31 Dec (the Vienna exchange's own trading calendar lists 12/31 as an exchange holiday, no trading) - the level shown is the 30 December close, +18.51 points (index values, 30 Dec); the scanner agrees exactly |
| eu-it | FTSE MIB | 51,683.41 | +0.19% | 2026-12-30 | CLOSED on 31 Dec (Milan shut) - the Milan close report prints the FTSE MIB at 51,683, +0.19%, with Inwit and Saipem leading (ANSA, 30 Dec); the scanner reads 51,683.41 |
| eu-dk | OMX Copenhagen 20 | 1,687.47 | +0.10% | 2026-12-30 | CLOSED on 31 Dec (the Copenhagen session probe answers NO-SESSION) - the level shown is the last session's close (30 Dec) as read by the index scan |
| eu-fi | OMX Helsinki 25 | 6,297.97 | +0.08% | 2026-12-30 | CLOSED on 31 Dec - Nasdaq OMX's own index history for 30/12/2026: 6,297.97, +4.76 points; the scanner agrees exactly |
| eu-pt | PSI 20 | 9,834.90 | +0.08% | 2026-12-31 | Euronext Lisbon's own level: 9,834.90, +0.08%, stamped 17:05 WET (Euronext, 31 Dec); the scanner agrees exactly |
| eu-be | BEL 20 | 6,239.86 | +0.05% | 2026-12-31 | Euronext Brussels' own level: 6,239.86, +0.05%, stamped 18:05 CET (Euronext, 31 Dec); the scanner agrees exactly |
| eu-gr | ATHEX General | 2,521.69 | +0.04% | 2026-12-31 | Euronext Athens' own historical record for 31/12/2026: 2,521.69, +0.04%, on EUR135.09m of turnover and 16.2m shares (ot.gr / Euronext Athens, 31 Dec) |
| eu-nl | AEX | 1,146.85 | -0.01% | 2026-12-31 | Euronext Amsterdam's own level: 1,146.85, -0.01%, stamped 18:05 CET (Euronext, 31 Dec); the scanner agrees exactly |
| eu* | STOXX Europe 600 | 662.73 | -0.05% | 2026-12-31 | the wire's close: down 0.05% to 662.73 points, a fourth straight annual gain (+11.9% in 2026) (RTE, 31 Dec); the scanner reads 662.68, a 0.05-point difference |
| eu-es | IBEX 35 | 19,522.10 | -0.24% | 2026-12-31 | the close print carried by the European close reports (economies.com / AFX, 31 Dec); the scanner reads 19,522.10, identical |
| eu-fr | CAC 40 | 8,377.92 | -0.32% | 2026-12-31 | Euronext Paris' own level: 8,377.92, -0.32%, stamped 18:05 CET (Euronext / AFX, 31 Dec); the scanner agrees exactly |
| ca | S&P/TSX Composite | 35,174.76 | -0.41% | 2026-12-31 | the official close (BNN Bloomberg closing data via CanadaQuant): down 144.11 points from 35,318.87; the scanner reads 35,173.12, a 1.64-point difference against the official print |
| eu-ie | ISEQ All Share | 14,791.80 | -0.50% | 2026-12-31 | the index scan's level for the session; Euronext Dublin's own ISEQ 20 closed at 2,541.25, -0.45%, stamped 17:05 GMT (Euronext, 31 Dec) |
| tw | TAIEX | 38,835.27 | -0.62% | 2026-12-31 | the exchange's own close: down 240.64 points from Wednesday, foreigners net sold NT$21.47bn, turnover NT$548.45bn (Taipei Ticker, 31 Dec); the scanner's bar reads 38,835.27, identical |
| au | S&P/ASX 200 | 8,994.50 | -0.90% | 2026-12-31 | the ASX's own close: down 81.3 points in a shortened session, ending 2026 up 3.22% - its weakest year since 2022 (AAP, 31 Dec); the scanner reads 8,994.50, identical |

The Change cell is the PERCENTAGE change only and the table is sorted by it, highest first. The rows marked jp* (TOPIX) and eu* (STOXX Europe 600) are the two extra benchmarks the region table does not carry. **Six rows belong to the 30 December session** - Japan, Germany, Italy, Austria, Finland and Denmark were shut on 31 December, so those rows show the last session's close with that session's date in the cell rather than a stale print passed off as today's. Three regions printed an official close that differs from the scanner's own bar, and the official one is published: the Nikkei 61,060.46 against the scanner's 61,060.24, the TSX 35,174.76 against 35,173.12, and the STOXX 600 662.73 against 662.68.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 263 | -0.85% | 69 / 180 / 14 | -3.86% | +5.65% |
| tw | 859 | +0.00% | 419 / 361 / 79 | -15.61% | +18.06% |
| ca | 584 | +0.00% | 286 / 225 / 73 | -8.64% | +24.40% |
| eu-fr | 255 | +0.00% | 110 / 125 / 20 | -4.14% | +8.33% |
| eu-es | 128 | +0.00% | 55 / 46 / 27 | -4.51% | +5.88% |
| eu-nl | 55 | -0.04% | 24 / 29 / 2 | -4.63% | +3.33% |
| eu-be | 75 | +0.00% | 28 / 33 / 14 | -3.51% | +2.86% |
| eu-pt | 27 | -0.10% | 9 / 14 / 4 | -26.00% | +4.00% |
| eu-ie | 16 | -0.42% | 2 / 14 / 0 | -5.56% | +2.50% |
| eu-gr | 81 | +0.00% | 38 / 31 / 12 | -2.20% | +9.42% |

The index move and the typical name disagree in several regions today, so both are published. Taiwan's TAIEX fell **-0.62%** against a Taiwan median of **+0.00%** with 419 names up against 361 down - a broad but shallow year-end session in which the security and networking complex rallied against a weak TSMC. Australia's median was **-0.85%** against the ASX 200's -0.90%, so the index fall is a large-cap move. Canada is the outlier: its median was **+0.00%** while the TSX fell only 0.41% and the copper complex surged - an index that fell because its *heavyweights* are not the copper names. Europe's medians are thin: Belgium **+0.00%**, Portugal **-0.10%**, Spain **+0.00%**, Greece **+0.00%**.

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its us_listing, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with **no sourced driver** does not appear here; it is in **No catalyst**. The gate is $1bn of market cap, 100,000 shares of volume and a 5% move, and carry-over rows are excluded. **18 of the 24 qualifying movers carry a sourced driver**; the other 6 are in **No catalyst**. Eight of the sixteen regions produced no qualifying mover at all - their large-cap cores did not move 5% on the year's last session.

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:3596` | Arcadyan Technology Corporation | **+9.98%** | 226 TWD | 11.16m | $1.35B | none | **Named driver - limit-up in the networking complex**: networking stocks followed Accton higher after the US export-restriction clarification, Arcadyan also closed limit-up, and the communications index rose 2.88% (Taipei Ticker, 31 Dec). |
| `TWSE:2345` | Accton Technology Corp. | **+9.97%** | 1875 TWD | 5.86m | $29.17B | none | **Named driver - US Commerce Department confirmed that export restrictions do not apply to Accton**, largely resolving the mistaken listing; it closed limit-up at NT$1,875 (+9.97%) on 1.3x its 5-day average volume, near its 20-day high of NT$1,890 (Taipei Ticker, 31 Dec). |
| `TWSE:6214` | Systex Corp | **+9.28%** | 259 TWD | 9.37m | $1.80B | none | **Sector move, the cybersecurity wave continued** - the information services index rose 6.17% as security incidents keep surfacing at home and abroad, with CHT Security, Stark Technology and Ares International among those limit-up; Systex was one of the twelve cybersecurity names that hit limit-up in the previous session (Taipei Ticker / Chip Dispatch, 31 and 30 Dec). Systex itself was not called out by name on the day. |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+6.75%** | 1660 TWD | 1.36m | $3.37B | none | **Sector move, the copper-tariff cable bid** - a US tariff on refined copper drove copper prices up and lifted cable makers, with Comex March copper about 10% higher on the day (Taipei Ticker / StockTitan, 31 Dec). Syntec itself was not called out by name on the day. |
| `TWSE:5388` | Sercomm Corp. | **+6.67%** | 120 TWD | 9.82m | $1.03B | none | **Sector move, the networking bid** - networking stocks followed Accton higher after the US export-restriction clarification and the communications index rose 2.88%; Sercomm closed at NT$120.00, a 52-week high, on 9.82m shares (Taipei Ticker / price record, 31 Dec). Sercomm itself was not called out by name on the day. |
| `TWSE:1303` | Nan Ya Plastics Corporation | **-6.44%** | 181.5 TWD | 88.19m | $46.47B | none | **Named driver - plastics fell broadly** and no company-specific bad news was found for it: the stock gave back most of the previous two sessions' gains as foreigners sold 11,266 lots and trusts 8,084, on 1.3x its 5-day average volume (Taipei Ticker, 31 Dec). |
| `TWSE:6285` | WNC Corporation | **+6.08%** | 288 TWD | 44.11m | $4.04B | none | **Sector move, the networking bid** - networking stocks followed Accton higher after the US export-restriction clarification and the communications index rose 2.88% (Taipei Ticker, 31 Dec). WNC itself was not called out by name on the day. |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+5.78%** | 604 TWD | 21.19m | $9.07B | none | **Named driver - the TPEx leaders**: security stocks and wafer makers such as GlobalWafers led the TPEx, which closed up 2.26 points (+0.75%) at 302.22; the silicon-wafer price-hike theme continued, with GlobalWafers and Wafer Works each up half a daily limit in the previous session (Taipei Ticker / Chip Dispatch, 31 and 30 Dec). |
| `TWSE:1326` | Formosa Chemicals & Fibre Corporation | **-5.49%** | 60.3 TWD | 16.58m | $11.27B | none | **Sector move, the plastics group sold off** - plastics fell broadly on the session and no company-specific bad news was found (Taipei Ticker, 31 Dec); Formosa Chemicals & Fibre sits in the same plastics and polyester group as the named laggard Nan Ya Plastics, but the close report did not name it individually. |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:TKO` | Trekor Metals Limited | **+24.40%** | 10.4 CAD | 4.06m | $2.12B | NYSE | **The copper-tariff trade** - Trump announced a 15% tariff on refined copper imports effective 1 January (ores and concentrates excluded), and Comex March copper was up about 10.1% at $6.03/lb on the day; Trekor Metals was the top-performing TSX Composite stock, up about 25% intraday and holding the gain into the close (Yahoo Finance / StockTitan, 31 Dec). |
| `TSX:CS` | Capstone Copper Corp. | **+13.95%** | 9.8 CAD | 8.99m | $4.57B | ADR | **The copper-tariff trade** - Capstone Copper jumped about 15% on the tariff announcement, the second-largest TSX gainer of the session, as refined-metal prices repriced (CanadaQuant / Yahoo Finance, 31 Dec). |
| `TSX:HBM` | Hudbay Minerals Inc | **+13.58%** | 29.6 CAD | 4.57m | $8.02B | NYSE | **The copper-tariff trade** - Hudbay Minerals rallied about 12.9% on the tariff-driven copper move, trimming its gain as copper eased into the close (Yahoo Finance / StockTitan, 31 Dec). |
| `TSX:FM` | First Quantum Minerals Ltd. | **+8.67%** | 29.33 CAD | 3.29m | $15.60B | ADR | **The copper-tariff trade** - First Quantum Minerals jumped about 10% on the tariff announcement, leading the copper complex into the close (CanadaQuant / Yahoo Finance, 31 Dec). |
| `TSX:NGEX` | NGEX Minerals Limited | **+7.65%** | 17.59 CAD | 231.9k | $2.45B | OTC | **Sector move, the copper complex** - the 15% US refined-copper tariff sent Comex copper about 10% higher and lifted the whole Canadian copper group; NGEx Minerals itself was not called out by name in the close coverage (StockTitan / CanadaQuant, 31 Dec). |
| `TSX:LUN` | Lundin Mining Corporation | **+6.31%** | 27.12 CAD | 2.71m | $15.12B | ADR | **Sector move, the copper complex** - the 15% US refined-copper tariff sent Comex copper about 10% higher and lifted the whole Canadian copper group; Lundin Mining itself was not called out by name in the close coverage (StockTitan / CanadaQuant, 31 Dec). |
| `TSX:ALS` | Altius Minerals Corporation | **+5.68%** | 49.51 CAD | 129.6k | $1.91B | OTC | **Sector move, the copper complex** - the 15% US refined-copper tariff sent Comex copper about 10% higher and lifted the whole Canadian copper group; Altius Minerals itself was not called out by name in the close coverage (StockTitan / CanadaQuant, 31 Dec). |
| `TSX:IVN` | Ivanhoe Mines Ltd. Class A | **+5.53%** | 6.3 CAD | 4.86m | $5.90B | OTC | **Sector move, the copper complex** - the 15% US refined-copper tariff sent Comex copper about 10% higher and lifted the whole Canadian copper group; Ivanhoe Mines itself was not called out by name in the close coverage (StockTitan / CanadaQuant, 31 Dec). |
| `TSX:ERO` | Ero Copper Corp. | **+5.15%** | 29.21 CAD | 674.0k | $2.01B | NYSE | **Sector move, the copper complex** - the 15% US refined-copper tariff sent Comex copper about 10% higher and lifted the whole Canadian copper group; Ero Copper itself was not called out by name in the close coverage (StockTitan / CanadaQuant, 31 Dec). |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:MRQ | MRG Metals Limited | **+100.00%** | 0.002 | 120.0k | $2.3M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:AAJ | Aruma Resources Limited | **+50.00%** | 0.003 | 295.0k | $2.5M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:HYD | Hydrix Limited | **-50.00%** | 0.001 | 398.7k | $2.2M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:5240 | ACTI Corporation | **+18.61%** | 29 | 517.1k | $19.6M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6786 | iSTART-TEK INC. | **+15.38%** | 58.5 | 907.6k | $47.2M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:7911 | Apollo Power Co. Ltd. | **+13.61%** | 69.3 | 107.7k | $110.5M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:CEQ | Criterium Energy Ltd | **+133.33%** | 0.28 | 825.8k | $11.2M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| CSE:TAUR | Taurus Gold Corp. | **+133.33%** | 0.07 | 118.0k | $2.7M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:ANTL | Antler Gold, Inc. | **+125.00%** | 0.045 | 327.0k | $1.3M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALREE | REED | **+25.00%** | 0.001 | 3.31m | $1.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALTHO | Metavisio SA | **+14.29%** | 0.0008 | 2.93m | $1.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALNEV | Neovacs SA | **-8.00%** | 0.0138 | 1.11m | $334960 | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:REN | Renta Corporacion Real Estate, S.A. | **+7.41%** | 0.58 | 218.8k | $18.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:CITY | Club De Futbol Intercity SAD | **-6.86%** | 0.0095 | 8.30m | $4.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:MDF | Duro Felguera S.A. | **+6.55%** | 0.192 | 2.21m | $95.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **-7.37%** | 0.1056 | 1.24m | $49.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

The names that moved with **no sourced driver** - no company release, no filing, no analyst action that could be sourced, and no sourced sector or macro move that covers that name's own business. They are kept separate so they do not dilute the mover table. Every one of them cleared the same $1bn / 100,000-share / 5% gate and is in its region's CSV.

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | What was and was not sourced |
|---|---|---|---|---|---|---|---|
| `TWSE:1795` | Lotus Pharmaceutical Co., Ltd. | **+9.72%** | 175 TWD | 3.94m | $1.28B | OTC | **No company-specific release found** - the print is confirmed (NT$175, +9.72%); the close reports name TSMC, plastics and the security and networking themes, and did not name this one (Taipei Ticker, 31 Dec) |
| `TWSE:2634` | Aerospace Industrial Development Corp. | **+8.56%** | 60.9 TWD | 24.94m | $1.60B | none | **No company-specific release found** - the print is confirmed (NT$60.9, +8.56%); the close reports name TSMC, plastics and the security and networking themes, and did not name this one (Taipei Ticker, 31 Dec) |
| `TWSE:6414` | Ennoconn Corp. | **+7.19%** | 395 TWD | 3.56m | $1.75B | none | **No company-specific release found** - the print is confirmed (NT$395, +7.19%); the close reports name TSMC, plastics and the security and networking themes, and did not name this one (Taipei Ticker, 31 Dec) |
| `TWSE:6139` | L&K Engineering Co. Ltd. | **+6.29%** | 659 TWD | 5.93m | $4.41B | none | **No company-specific release found** - the print is confirmed (NT$659, +6.29%); the close reports name TSMC, plastics and the security and networking themes, and did not name this one (Taipei Ticker, 31 Dec) |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **-5.73%** | 773 TWD | 457.2k | $1.46B | none | **No company-specific release found** - the print is confirmed (NT$773, -5.73%); the close reports name TSMC, plastics and the security and networking themes, and did not name this one (Taipei Ticker, 31 Dec) |
| `TWSE:1319` | Tong Yang Industry Co., Ltd. | **+5.28%** | 79.7 TWD | 3.69m | $1.35B | none | **No company-specific release found** - the print is confirmed (NT$79.7, +5.28%); the close reports name TSMC, plastics and the security and networking themes, and did not name this one (Taipei Ticker, 31 Dec) |

## Method, source health & caveats

### Method

- **Universe** - one complete pull per region from the TradingView per-country scanner, filtered server-side to the **issuer's country** and type=stock, each pull asserted on the SET test (the union of the pages equals totalCount, the pages are disjoint) and keyed on the venue-prefixed symbol. **Sixteen country pulls** were taken; the America scanner (stock + dr, 13,852 rows) was pulled the same way for the US-listing map and the cross-venue cap check, and **0 of the published rows breach the 10% cross-venue cap agreement**.
- **Closed markets** - **6 of the sixteen regions had no session on 31 December and are removed from the artifact** (jp, eu-de, eu-it, eu-at, eu-fi, eu-dk): Japan (JPX year-end holiday), Germany (Xetra shut 31 Dec and 1 Jan, reopening 4 Jan), Italy, Austria (the Vienna exchange's own calendar lists 12/31 as an exchange holiday), Finland and Denmark. The closure was confirmed **twice and independently** - the session probe answers **NO-SESSION** with last_bar 2026-12-30 for exactly those six regions, and the scanner's rows for those regions are **byte-identical to the 30 December file** (0 of 94 German, 0 of 172 Italian, 0 of 51 Austrian, 0 of 106 Finnish, 0 of 75 Danish, 0 of 1,396 Japanese published rows moved), while all ten trading regions moved. A closed market is removed, not rebuilt from a stale scanner copy.
- **Floors (USD, applied AFTER the FX conversion)** - au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX** - frankfurter.dev (local currency per 1 USD), TWD from open.er-api.com, rate date 2026-12-31; the table is local currency per 1 USD, so the conversion is a **DIVISION** (usd_cap = market_cap_local / FX_per_USD). EUR 0.94473, JPY 162.6, TWD 33.111979, CAD 1.4434, AUD 1.5427 per 1 USD.
- **Prior session per region** - each live region is anchored on **30 December**, the session it actually traded last, and the anchor was **probed, not assumed**: the session probe confirms 30 December for all sixteen regions and no session for the six closures on 31 December.
- **Venue collapse** - where an issuer has lines on more than one venue, the PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO), and the winner's implied prior close must reconcile with the prior session's published close - a gap over 5% is a stale venue print and the row is dropped. **0 off-official rows** were dropped this session.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE with the primary's currency, and every line of that issuer carries that one USD figure; cap_source_symbol names the line the cap came from. A group with no common line has no primary and is excluded as issuer_unresolved; a carried cap that fails the same-issuer assertion drops the group as cap_issuer_mismatch. A preferred line never outranks its issuer's common line.
- **Venue-official price rule** - where an official close and the scanner's bar disagree, the official close is published and the difference appears in the cell. The Nikkei is published at **61,060.46** (the Nikkei Indexes' official 30 December close) against the scanner's 61,060.24; the TSX at **35,174.76** (BNN Bloomberg closing data) against the scanner's 35,173.12; the STOXX 600 at **662.73** (RTE) against the scanner's 662.68. The TAIEX (38,835.27), the ASX 200 (8,994.50), the CAC 40 (8,377.92), the IBEX 35 (19,522.10), the DAX (26,585.06), the ATX (6,441.32), the OMX Helsinki 25 (6,297.97), the AEX (1,146.85), the BEL 20 (6,239.86), the PSI 20 (9,834.90) and the ATHEX (2,521.69) are the venue's own prints and the scanner agrees exactly.
- **CSV schema** - 18 columns, unchanged from the 30 December session (date, ticker, name, open, high, low, close, volume, change_pct, market_cap, pe_ratio, sector, currency, exchange, cap_source_symbol, share_class, us_listing, price_conflict). market_cap is USD; the prices are in the listing currency.
- **Files written** - 10 per-region CSVs (au, tw, ca, eu-fr, eu-es, eu-nl, eu-be, eu-pt, eu-ie, eu-gr), summary.md, _manifest.json, _excluded.json and _carryover.json, in /workspace/international-eod/2026-12-31. The six closed regions have no CSV, no rows in any movers table, and a closed_regions block in the manifest.

**Sector rotation** (mean and median change_pct per sector over the liquid subset - market cap >= $1bn and volume >= 100,000 - 724 rows): Non-Energy Minerals mean +1.76% / median +1.20% (n=98); Health Technology mean +1.09% / median +0.22% (n=17); Electronic Technology mean +0.33% / median -0.25% (n=123); Energy Minerals mean +0.33% / median +0.59% (n=38); Producer Manufacturing mean +0.30% / median +0.10% (n=41); Consumer Durables mean +0.03% / median -0.27% (n=15). The tape was one commodity, not one market: **Non-Energy Minerals led** on the copper move, while the Process Industries and Technology Services groups lagged - the same split that shows in the indices, with Canada flat-to-lower on its heavyweights while its copper names ripped and Taiwan's index lower on TSMC while security and networking closed limit-up.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners | scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan | ok | 16/16 pulls complete and set-asserted (au 1522; jp 3915; tw 2370; ca 4163; eu-de 4208; eu-fr 541; eu-it 375; eu-es 233; eu-nl 75; eu-be 101; eu-at 67; eu-pt 33; eu-ie 18; eu-fi 191; eu-dk 134; eu-gr 130) |
| TradingView America scanner | scanner.tradingview.com/america/scan (stock + dr) | ok | 13,852 rows, set-asserted; the US-listing map and the cross-venue cap check (0 flags over 10%) |
| TradingView global index scan | scanner.tradingview.com/global/scan (18 index symbols) | ok | 18/18 index levels read |
| market_session_probe | scripts/market_session_probe.py --audit --from 2026-12-31 --to 2026-12-31 | ok | 16/16 regions answered; 10 traded=yes with last_bar 2026-12-31 and 6 answered NO-SESSION with last_bar 2026-12-30 (jp, eu-de, eu-it, eu-at, eu-fi, eu-dk); no region was skipped and no skip marker was written |
| Euronext index pages | euronext.com/en/euronext-indices | ok | the venue's own final levels for the AEX, BEL 20, PSI, ISEQ 20 and CAC 40, each stamped 31/12/2026 |
| Euronext Athens | athens.euronext.com index history (GD) | ok | the ATHEX General's own 31/12/2026 record: 2,521.69, +0.04%, EUR135.09m turnover |
| Nasdaq OMX index history | indexes.nasdaqomx.com/Index/History/OMXH25 | ok | the OMX Helsinki 25's 30/12/2026 close 6,297.97 (the last session before the 31 December closure) |
| Exchange wires and close reports | AAP (ASX), RTE / AFX / economies.com (Europe), ANSA (Milan), Trading Economics (DAX), dpa-AFX (Frankfurt), ot.gr (Athens), Taipei Ticker / Chip Dispatch / Economic Daily (Taiwan), CanadaQuant / BNN Bloomberg (TSX) | ok | every region level read; three of them (Nikkei, TSX, STOXX 600) published at the official print against the scanner's own bar |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-31; local currency per 1 USD |
| open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.111979 per 1 USD, updated Thu, 31 Dec 2026 00:02:31 +0000 |
| Catalyst research | web_search over the exchange wires, company releases and analyst notes | ok | 18 name-level catalysts sourced (9 in Taiwan, 9 in Canada); the remaining 6 qualifying movers have no sourced driver and are published under No catalyst |
| Window gate | _shared/window_check.sh --scheduled-at-ms (this fire's created_at) | ok | window-check: OK (2026-12-31), replay: no, run-status: on_time |

### Caveats

- **Six markets had no session, and their names are absent from the artifact entirely.** Japan, Germany, Italy, Austria, Finland and Denmark were shut on 31 December for the year-end holiday, so they have no CSV and no movers rows; their index rows carry the **30 December** close with that date in the cell. Do not read the missing rows as a data gap - a sixth region, Taiwan, traded normally on 31 December, and Japan's Nikkei had already closed its 2026 book on 30 December at 61,060.46, up 21.3% for the year.
- **The prior-session anchor is the locally built 30 December file, which is not in the published archive.** The outputs repository's international-eod tree currently ends at 2026-12-29: the previous run's 30 December CSVs were built in the workspace but never pushed, so the carry-over detection is anchored on those local files. The data is the same builder on the same scanner source, but the archive and the anchor are one session apart - a reader reconciling this file against the published tree should use the 29 December rows as the published prior and the 30 December rows as the carry-over anchor.
- **62 rows are carry-overs** - instruments that did not trade today. They keep the close the source returned, and each one's last_trade_date is in _carryover.json (the date walks BACK through the prior files, never forward). They are excluded from every movers list, so a row's change_pct is not always today's move. The largest groups are ca 38, eu-es 12, tw 5, eu-fr 4, eu-pt 2, au 1.
- **0 off-official rows were dropped** - rows whose primary-venue implied prior close missed the prior session's published close by more than 5%, the stale-venue-print signature. They would be in _excluded.json with reason stale_venue_print.
- **No corporate-action artefact polluted the file**: 0 written rows in any region carry a change of 40% or more, so every published percentage is a price move rather than a split, a consolidation or a subscription-receipt conversion.
- **The movers table is a large-cap table, and eight of the sixteen regions produced no row in it.** It is gated at $1bn of market cap, 100,000 shares of volume and a 5% move, so Australia's and Europe's large-cap cores simply did not qualify on a flat year-end session. Several of the biggest percentages in the file are sub-cent micro-caps whose prices, not their percentages, carry the information - **MRG Metals at +100.0% on an A$0.002 close** in the Below the gate table is the clearest example.
- **The macro driver was the Fed and the copper tariff, and they pulled in opposite directions.** The December Fed minutes showed **unanimous support for further rate hikes in 2027**, and US stocks fell for a third session (the S&P 500 was down 1.35% by early afternoon), which is what took Asia and Australia lower; on the other side, Trump's **15% tariff on refined copper** (effective 1 January, refined metal only, no ores or concentrates) sent Comex March copper up about 10% to $6.03/lb and lifted the whole Canadian copper complex. Crude also pushed past US$80 on reports the White House was weighing fresh strikes on Iran.
- **The copper rally faded into the close.** Canada's copper names opened sharply higher and gave ground as Wall Street slipped and Treasury yields climbed; the TSX still closed down 0.41% at 35,174.76, capping an annual gain of roughly 11% to 11.4%, with the Canadian dollar ending the year at 1.4434 per US dollar.
- **Taiwan's index fell while its thematic names rallied.** The TAIEX lost 240.64 points (-0.62%) to 38,835.27 on a 5,265-lot closing-auction sale into TSMC (NT$2,150, -1.15%) while the information services index rose 6.17% and the communications index 2.88%; 554 names rose against 412 fell and the TPEx closed higher at 302.22 (+0.75%). Turnover was **NT$548.45bn**, about 15% above the revised 30 December figure of NT$475.02bn but far below 2026's daily average of about NT$978.1bn, and foreigners sold a net NT$21.47bn. For the year the TAIEX gained 9,871.67 points, about 34.1% - its largest annual point gain ever.
- **Europe was flat and narrow, and it was a fourth straight annual gain.** The STOXX 600 closed down 0.05% at 662.73, up about 11.9% in 2026 and ahead of the S&P 500 for a second year running; **France lagged, losing 2.8% for the year** on fiscal worries and the 2027 presidential election, while Germany finished up about 8.55% after an eighth straight gain on a shortened 30 December session. On the day, Ireland and Spain closed weak while Belgium, the Netherlands and Portugal ended flat.
- **Australia closed 2026 on its weakest annual gain in four years.** The ASX 200 fell 81.3 points (-0.90%) to 8,994.50 in a shortened session, ending the year up 3.22% - its fourth straight annual rise but the smallest since 2014 - with miners and banks the drag after energy carried the year on the Iran-driven oil move.
- **The published set is the large-cap core above the floors** - 2343 of 7703 unique instruments across the ten trading markets (the rest are excluded with a reason), so the breadth table describes the large-cap core, not the whole market.
- **The carry-over anchor and the exchange calendars were probed, not assumed.** The skill's holiday table is a hint; the session probe and the scanner's own row-level comparison against the prior session's file are the facts used here, and they agreed on all sixteen regions.
