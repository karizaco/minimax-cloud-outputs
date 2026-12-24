# Cron #05 eod-international-daily - Thursday, 24 December 2026

**OK - 10 international EOD markets traded, 6 closed for Christmas Eve - caps in USD, prices in listing currency**

## TL;DR

- **Ten of the sixteen markets traded on Christmas Eve and every one of them closed higher**: the best was **Taiwans TAIEX +2.06% to 38,040.02** on the extended US-China trade truce and a rebound in US chip stocks, then **Japan +0.70%**, **Australia +0.65%**, **Canada +0.53%** and a half-day European session where the **AEX +0.40%** led a six-session winning run; **Germany, Italy, Austria, Finland, Denmark and Greece were shut for Christmas Eve**, so **3,644 names** are published across the ten live per-region CSVs (against 4,273 on 23 December across sixteen markets).
- **The one move that changed the tape was Nissan's +12.75% on merger talk**, the biggest single-name move in the file - the stock surged to Y288.20 after reports that Toyota had approached it on engine cooperation and a possible stake, and that it had revived merger talks with Honda - and the moves a US trader can actually reach are **Nissan +12.75% (ADR)**, **Towa +9.13% (OTC)**, **Harmonic Drive Systems +8.15% (OTC)**, **MinebeaMitsumi +8.12% (ADR)**, **Mitsubishi Motors +7.05% (OTC)**, **Fortescue +6.51% (ADR)** and **Sunrise Energy Metals -5.54% (OTC)**.
- **The caveat that changes how to read it: the unit convention, and a movers table that is a large-cap table**. market_cap is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD), so a price column must never be compared across regions without the currency column. The published set is the large-cap core above the per-region floors, the movers table is gated at $1bn of market cap, 100,000 shares of volume and a 5% move, and **six of the sixteen regions have no session today at all** - their index rows carry the 23 December close, not today's. The indexes and the typical name disagree: Taiwans TAIEX rose **2.06%** against a Taiwan median of **+0.45%**.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1538 | 1538 | 268 | $300M + vol >= 100,000 | 4 | 1214 | 50 | 2 | 0 | 2 | 0 |
| jp | 3 | 3914 | 3880 | 1384 | $300M | 4 | 2491 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2375 | 2375 | 843 | $200M | 57 | 1475 | 0 | 0 | 0 | 5 | 0 |
| ca | 4 | 4216 | 2688 | 594 | $200M | 53 | 1898 | 0 | 143 | 0 | 72 | 0 |
| eu-fr | 1 | 540 | 540 | 254 | $100M | 3 | 283 | 0 | 0 | 0 | 6 | 0 |
| eu-es | 1 | 233 | 233 | 130 | $100M | 23 | 80 | 0 | 0 | 0 | 20 | 0 |
| eu-nl | 1 | 76 | 76 | 55 | $100M | 0 | 21 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 75 | $100M | 1 | 25 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 2 | 0 |
| eu-ie | 1 | 17 | 17 | 15 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-at | - | - | - | **closed** | - | - | - | - | - | - | - |
| eu-de | - | - | - | **closed** | - | - | - | - | - | - | - |
| eu-dk | - | - | - | **closed** | - | - | - | - | - | - | - |
| eu-fi | - | - | - | **closed** | - | - | - | - | - | - | - |
| eu-gr | - | - | - | **closed** | - | - | - | - | - | - | - |
| eu-it | - | - | - | **closed** | - | - | - | - | - | - | - |
| **total** | | 13040 | 11478 | **3644** | | 145 | 7493 | 50 | 146 | 0 | 107 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every live region. Written rows are **3644** across ten markets against 4,273 on 23 December across sixteen - the six closed markets account for the difference. **107 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list. Six regions were removed from the coverage table entirely because they had no session.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| tw | TAIEX | 38,040.02 | +2.06% | 2026-12-24 | the exchange's close report: the TAIEX +768.89 points (+2.06%) to 38,040.02 after the US-China trade truce was extended and US chip stocks rebounded (J-Core Research, 24 Dec); the global index scan reads the same close and change |
| eu-de | DAX | 26,305.62 | +1.41% | 2026-12-23 | CLOSED on 24 Dec (Xetra's holiday list lists Christmas Eve, and the Europe close wrap says the German, Swiss and Italian markets were closed for Christmas holidays) - the level shown is the last session's close (23 Dec) |
| eu-it | FTSE MIB | 51,191.94 | +1.10% | 2026-12-23 | CLOSED on 24 Dec (Borsa Italiana's Christmas Eve closure, per the Europe close wrap) - the level shown is the last session's close (23 Dec) |
| eu-fi | OMX Helsinki 25 | 6,257.82 | +1.05% | 2026-12-23 | CLOSED on 24 Dec (Nasdaq Helsinki's own holiday list: Christmas Eve, no trading) - the level shown is the last session's close (23 Dec) |
| eu-at | ATX | 6,340.95 | +0.77% | 2026-12-23 | CLOSED on 24 Dec (the Vienna Stock Exchange's own trading calendar lists 12/24 as an exchange holiday with no trading) - the level shown is the last session's close (23 Dec) |
| jp | Nikkei 225 | 60,615.39 | +0.70% | 2026-12-24 | the wire's official close 60,615.39 (+418.76, +0.70%), the first gain in three sessions (Kabutan, 24 Dec); the scanner's bar reads 60,615.17, a 0.22-point difference against the official print |
| eu-dk | OMX Copenhagen 20 | 1,658.76 | +0.68% | 2026-12-23 | CLOSED on 24 Dec (Nasdaq Copenhagen's own holiday list: Christmas Eve, no trading) - the level shown is the last session's close (23 Dec) |
| jp* | TOPIX | 3,925.33 | +0.66% | 2026-12-24 | the quote vendor's settled bar (3,925.33, +0.66%) - Kabutan's close report carries the same figure |
| au | S&P/ASX 200 | 9,026.90 | +0.65% | 2026-12-24 | the session report: the ASX 200 +58.4 points (+0.65%) to 9,026.9, its first close above 9,000 since 10 December, in a session cut at 2.10pm (CommBank Newsroom, 24 Dec) |
| ca | S&P/TSX Composite | 35,460.25 | +0.53% | 2026-12-24 | the wire's official close: the TSX +185.41 points (+0.5%) to 35,460.25, a two-week high, with technology +0.8% and financials +0.6% (Reuters, 24 Dec) |
| eu-nl | AEX | 1,137.76 | +0.40% | 2026-12-24 | Euronext's index page and the market wrap: the AEX +0.40% to 1,137.76 on Christmas Eve's half day, 27 of the 30 members higher (The Edge, 24 Dec) |
| eu-es | IBEX 35 | 19,532.30 | +0.35% | 2026-12-24 | Euronext's close 19,532.30 (+0.35%) in a session that ended early at 13:00 GMT (The Edge, 24 Dec); the Europe close wrap reads 19,535.88 (+0.37%) on its 13:00 GMT cut |
| eu-be | BEL 20 | 6,235.67 | +0.33% | 2026-12-24 | the market wrap: Brussels' BEL 20 +0.33% to 6,235.67 (Sharecast, 24 Dec) |
| eu-pt | PSI 20 | 9,787.98 | +0.32% | 2026-12-24 | the market wrap: Lisbon's PSI +0.32% to 9,787.98 (Sharecast, 24 Dec) |
| eu-fr | CAC 40 | 8,382.20 | +0.32% | 2026-12-24 | the market wrap: the CAC 40 +0.32% to 8,382.20 (Sharecast, 24 Dec); the global index scan reads the same close |
| eu* | STOXX Europe 600 | 658.61 | +0.23% | 2026-12-24 | the global index scan (658.61, +0.23%); the Europe close wrap had it at 658.49 (+0.22%) on its 13:00 GMT cut, a five-week high (Sharecast, 24 Dec) |
| eu-ie | ISEQ All Share | 14,789.43 | +0.21% | 2026-12-24 | the broker's index page: the ISEQ All Share 14,789.43, +31.33 (+0.21%) (Davy Select, 24 Dec, 17:49 IST) |
| eu-gr | ATHEX General | 2,477.69 | -0.51% | 2026-12-23 | CLOSED on 24 Dec (Euronext Athens' 2026 holiday list: Euronext Athens is closed for Christmas Eve) - the level shown is the last session's close (23 Dec) |

The Change cell is the PERCENTAGE change only and the table is sorted by it, highest first. The rows marked jp* (TOPIX) and eu* (STOXX Europe 600) are the two extra benchmarks the region table does not carry. Six rows belong to the 23 December session: those markets were closed on 24 December, so their rows show the last session's close with that session's date in the cell rather than a stale print passed off as today's.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 268 | +0.36% | 165 / 82 / 21 | -5.56% | +13.33% |
| jp | 1384 | +0.86% | 1123 / 229 / 32 | -14.99% | +12.75% |
| tw | 843 | +0.45% | 525 / 241 / 77 | -10.00% | +14.84% |
| ca | 594 | +0.01% | 297 / 178 / 119 | -10.62% | +14.80% |
| eu-fr | 254 | +0.36% | 164 / 57 / 33 | -6.19% | +15.45% |
| eu-es | 130 | +0.19% | 67 / 28 / 35 | -6.85% | +5.45% |
| eu-nl | 55 | +0.35% | 42 / 13 / 0 | -10.39% | +2.09% |
| eu-be | 75 | +0.19% | 51 / 16 / 8 | -2.54% | +3.20% |
| eu-pt | 26 | +0.00% | 11 / 10 / 5 | -1.59% | +4.00% |
| eu-ie | 15 | +0.28% | 8 / 5 / 2 | -0.65% | +4.35% |


## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its us_listing, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with no sourced driver does not appear here; it is in **No catalyst**. The gate is $1bn of market cap, 100,000 shares of volume and a 5% move, and carry-over rows are excluded. **10 of the 31 qualifying movers carry a sourced driver**; the other 21 are in **No catalyst**.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:FMG` | Fortescue Ltd | **+6.51%** | 14.4 AUD | 9.70m | $27.11B | ADR | **Its China standoff ended**: Fortescue jumped 6.51% to A$14.40 after it concluded sales-contract talks with China Mineral Resources Group, ending a near six-month standoff over unsold ore - about 97Mt shipped to 31 December against only about 82Mt sold (Ore Daily's Perspective, 24 Dec). The ASX session report also names it the index's best performer |
| `ASX:OBM` | Ora Banda Mining Ltd. | **+6.01%** | 1.5 AUD | 3.45m | $1.86B | none | **The gold bid**: Ora Banda Mining rose 6.01% to A$1.50 with the session report naming gold miners among the standouts in a materials-led session (materials +1.53%); the press figure is +5.83% against the scanner's +6.01% (CommBank Newsroom, 24 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:7201` | Nissan Motor Co., Ltd. | **+12.75%** | 288.2 JPY | 250.12m | $5.52B | ADR | **Merger talk, from both sides**: Nissan surged 12.75% to Y288.20 - its steepest one-day gain since December 2024 - after reports that Toyota had approached it on engine cooperation and hybrid technology, with the Nikkei reporting a possible Toyota stake, and the Financial Times reporting revived merger talks with Honda (Reuters, 24 Dec; Dow Jones/Morningstar, 24 Dec) |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+8.15%** | 6884 JPY | 11.79m | $3.78B | OTC | **Morgan Stanley's coverage**: Harmonic Drive Systems rose 8.15% to Y6,884 after Morgan Stanley flagged it in the robotics concept for its automotive precision-transmission technology (Gate News' Taiwan close note, 24 Dec, which prints +7.71%); the name also hit limit-up territory in the robotics bid |
| `TSE:6479` | MinebeaMitsumi Inc. | **+8.12%** | 3807 JPY | 6.26m | $8.80B | ADR | **Named in the close report**: MinebeaMitsumi surged 8.12% to Y3,807, one of the advancers Kabutan singled out as having surged sharply in a session where investment funds flowed into a wide range of stocks (Kabutan, 24 Dec) |
| `TSE:7211` | Mitsubishi Motors Corporation | **+7.05%** | 317.2 JPY | 24.14m | $2.67B | OTC | **Named in the close report**: Mitsubishi Motors jumped 7.05% to Y317.20 - Kabutan listed it with Nissan among the names that jumped notably on the day's broad fund inflow (1,281 advancers against 232 decliners, Kabutan, 24 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+9.93%** | 4925 TWD | 847.3k | $19.76B | none | **The data-centre component bid**: Jentech rose 9.93% to NT$4,925, one of the three second-tier AI-component names the Asia close named as leading Taiwan's rebound after the six-month US-China truce extension (Omny's Stock Movers, 24 Dec) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **+9.93%** | 2325 TWD | 3.19m | $25.21B | none | **The data-centre component bid**: Asia Vital Components rose 9.93% to NT$2,325 - the Asia close named it at almost +10% with YWIN and Jentech as the three second-tier AI components leading the relief rally after the US-China truce extension and Washington's reluctance to sign new chip curbs (Omny's Stock Movers, 24 Dec) |
| `TPEX:5274` | ASPEED Technology, Inc. | **-9.13%** | 9650 TWD | 865.1k | $13.32B | none | **Its own guidance disappointed**: ASPEED fell 9.13% to NT$9,650 after hitting limit-down on 23 December, and the Q1 2027 outlook took the stock below NT$10,000 - the one decliner in a Taiwan session otherwise led by the AI-component bid (Gate News, 24 Dec) |
| `TWSE:6669` | Wiwynn Corporation | **+8.41%** | 1675 TWD | 6.98m | $27.26B | none | **The data-centre component bid**: Wiwynn rose 8.41% to NT$1,675 - the Asia close listed it at +8% alongside Asia Vital Components and Jentech as the AI-build-out names leading the relief rally (Omny's Stock Movers, 24 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:AM3 | Amara Minerals Limited | **+100.00%** | 0.002 | 1.08m | $4.6M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:LU7 | Lithium Universe Limited | **+100.00%** | 0.002 | 250.0k | $1.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:SKN | Skin Elements Ltd. | **+100.00%** | 0.002 | 2.28m | $5.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:4598 | Delta-Fly Pharma, Inc. | **-33.33%** | 70 | 9.61m | $14.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:3624 | Axel Mark Inc. | **+32.26%** | 205 | 7.55m | $62.5M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:2721 | J-Holdings Corp. (Japan) | **+20.24%** | 101 | 2.59m | $9.3M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7785 | Pershing Technology Services Corporation | **+29.76%** | 48.4 | 707.4k | $37.6M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6786 | iSTART-TEK INC. | **+25.73%** | 54 | 643.7k | $40.0M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:7969 | ExtremeData System Inc | **+22.64%** | 78 | 117.2k | $31.7M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:EDM | EDM Resources Inc | **+66.67%** | 0.5 | 602.1k | $17.1M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| CSE:CAT | CAT Strategic Metals Corporation | **+60.00%** | 0.04 | 492.5k | $700629 | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:BST | Bessor Minerals Inc. | **-50.00%** | 0.005 | 102.1k | $108903 | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ABNX | ABIONYX Pharma SA | **+13.07%** | 1.54 | 307.4k | $63.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:CO | Casino, Guichard-Perrachon SA | **+11.82%** | 0.0889 | 960.5k | $34.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALMKT | Mauna Kea Technologies SA Class O | **-5.28%** | 0.104 | 2.40m | $22.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:BST | Biotechnology Assets SA | **-6.25%** | 0.165 | 242.3k | $14.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:SAI | Substrate Artificial Intelligence SA | **-6.17%** | 0.0213 | 14.92m | $22.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **+7.46%** | 0.167 | 2.56m | $67.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **-15.00%** | 0.0034 | 2.35m | $992512 | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

The names that moved with **no sourced driver** - no company release, no filing, no analyst action that could be sourced. They are kept separate so they do not dilute the mover table. Every one of them cleared the same $1bn / 100,000-share / 5% gate and is in its region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | What was and was not sourced |
|---|---|---|---|---|---|---|
| `ASX:SRL` | Sunrise Energy Metals Limited | **-5.54%** | 16.53 AUD | 781.3k | $1.97B | no company-specific release found - the ASX session report names the gold miners and Fortescue as the standouts, not this lithium name |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | What was and was not sourced |
|---|---|---|---|---|---|---|
| `TSE:4588` | Oncolys BioPharma, Inc. | **-14.99%** | 5670 JPY | 1.48m | $1.22B | no company-specific release found - the print is confirmed (Y5,670, -14.99%, a Y1,000 fall) but no release, filing or analyst action was sourced for it |
| `TSE:6315` | Towa Corporation | **+9.13%** | 2499 JPY | 4.71m | $1.06B | no company-specific release found - the print is confirmed (Y2,499, +9.13%) and the close report's broad fund inflow is the only sourced driver |
| `TSE:446A` | Northsand,Inc. | **+6.56%** | 3330 JPY | 827.9k | $1.33B | no company-specific release found - the print is confirmed (Y3,330, +6.56%) with no company release sourced |
| `TSE:5471` | Daido Steel Co., Ltd. | **+5.13%** | 2029 JPY | 1.18m | $2.45B | no company-specific release found - the print is confirmed (Y2,029, +5.13%) with no company release sourced |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | What was and was not sourced |
|---|---|---|---|---|---|---|
| `TWSE:3036` | WT Microelectronics Co., Ltd. | **+8.33%** | 214.5 TWD | 20.89m | $8.04B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:3702` | WPG Holding Co Ltd | **+8.23%** | 94.7 TWD | 44.76m | $4.63B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2105` | Cheng Shin Rubber Ind. Co., Ltd. | **+8.12%** | 29.95 TWD | 49.57m | $2.71B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2464` | Mirle Automation Corp. | **+7.10%** | 188.5 TWD | 43.17m | $1.22B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+7.05%** | 1215 TWD | 3.37m | $3.21B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2301` | Lite-On Technology Corp. | **+6.97%** | 215 TWD | 17.95m | $13.41B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:3443` | Global Unichip Corp. | **+6.88%** | 6445 TWD | 1.69m | $24.41B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:6805` | Fositek Corp. | **+6.67%** | 1200 TWD | 1.57m | $2.33B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+6.45%** | 1485 TWD | 246.4k | $1.39B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2345` | Accton Technology Corp. | **+6.35%** | 1590 TWD | 4.65m | $25.58B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2059` | King Slide Works Co., Ltd. | **+5.84%** | 5525 TWD | 323.5k | $15.03B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2474` | Catcher Technology Co., Ltd. | **+5.53%** | 200.5 TWD | 5.13m | $2.91B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:3037` | Unimicron Technology Corp. | **+5.45%** | 561 TWD | 31.72m | $25.94B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2466` | Cosmo Electronics Corporation | **+5.34%** | 365 TWD | 1.86m | $1.82B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:3715` | Dynamic Holding Co Ltd | **+5.28%** | 159.5 TWD | 31.57m | $1.30B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |
| `TWSE:2383` | Elite Material Co., Ltd. | **+5.18%** | 3250 TWD | 3.38m | $33.45B | no company-specific release found - the move tracks the AI-component relief rally after the US-China truce extension (J-Core Research and Omny, 24 Dec), but this name was not named in the close reports |

## Method, source health & caveats

### Method

- **Universe** - one complete pull per region from the TradingView per-country scanner, filtered to the issuer's country and type=stock, each pull asserted on the SET test (the union of the pages equals totalCount, the pages are disjoint) and keyed on the bare ticker. Sixteen country pulls, sixteen passes; the America scanner (stock + dr) was pulled the same way for the US-listing map and the cross-venue cap check (ok rows=13798 total=13798). The universe is the large-cap core above the per-region floors, not the exchange's full listing.
- **Floors (USD, applied AFTER the FX conversion)** - au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-fr $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-pt $50M, eu-ie $200M. The six closed regions carry no floor because they have no session.
- **FX** - frankfurter.dev (local currency per 1 USD), TWD from open.er-api.com, rate date 2026-12-24; the table is local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_local / FX_per_USD). The direction was settled on the share-count identity market_cap_local / close = the issuer's real share count, not on the row counts. EUR 0.93502, JPY 161.95, TWD 33.098555, AUD 1.5345, CAD 1.4364 per 1 USD.
- **Venue collapse** - where an issuer has lines on more than one venue, the PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO), and the winner's implied prior close must reconcile with the prior session's published close - a gap over 5% is a stale venue print and the row is dropped.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE with the primary's currency, and every line of that issuer carries that one USD figure; cap_source_symbol names the line the cap came from. A group with no common line has no primary and is excluded as issuer_unresolved; a carried cap that fails the same-issuer assertion drops the group as cap_issuer_mismatch. A preferred line never outranks its issuer's common line.
- **Venue-official price rule** - where an official close and a third-party quote disagree, the official close is published and the difference appears in the cell. Every published price this session matched its official print: Nikkei 60,615.39 against the scanner's 60,615.17 (0.22 points), CAC 40 8,382.20, AEX 1,137.76, IBEX 35 19,532.30, BEL 20 6,235.67, PSI 20 9,787.98, ISEQ 14,789.43, ASX 200 9,026.9, TSX 35,460.25, TAIEX 38,040.02.
- **CSV schema** - 18 columns, unchanged from the 23 December session (date, ticker, name, open, high, low, close, volume, change_pct, market_cap, pe_ratio, sector, currency, exchange, cap_source_symbol, share_class, us_listing, price_conflict). market_cap is USD; the prices are in the listing currency.
- **Files written** - 10 per-region CSVs (au, jp, tw, ca, eu-fr, eu-es, eu-nl, eu-be, eu-pt, eu-ie), summary.md, _manifest.json, _excluded.json and _carryover.json, in /workspace/international-eod/2026-12-24. The six closed regions have no CSV by design.

**Sector rotation** (mean and median change_pct per sector over the liquid subset - market cap >= $1bn and volume >= 100,000 - 1284 rows): Producer Manufacturing mean +1.49% / median +1.44% (n=138); Consumer Durables mean +1.21% / median +0.99% (n=55); Electronic Technology mean +1.20% / median +0.98% (n=158); Technology Services mean +1.10% / median +0.85% (n=57); Non-Energy Minerals mean +1.06% / median +0.82% (n=104); Finance mean +0.84% / median +0.75% (n=197). The tape was not one sector - the AI-component complex in Taiwan and the Japanese autos were the loudest, and the metals carried the ASX.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners | scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan | ok | 16/16 pulls complete and set-asserted (au 1,538; jp 3,914; tw 2,375; ca 4,216; eu-de 4,231; eu-fr 540; eu-it 374; eu-es 233; eu-nl 76; eu-be 101; eu-at 65; eu-pt 30; eu-ie 17; eu-fi 191; eu-dk 135; eu-gr 129) |
| TradingView America scanner | scanner.tradingview.com/america/scan (stock + dr) | ok | 13,798 rows, set-asserted; the US-listing map and the cross-venue cap check |
| TradingView global index scan | scanner.tradingview.com/global/scan (18 index symbols) | ok | 18/18 index levels read; the six closed markets returned their 23 December close AND change verbatim, which is the scanner-staleness leg of the closure confirmation |
| Yahoo chart API (session probe + constituents) | query1.finance.yahoo.com/v8/finance/chart/ | ok | the probe answered for all 16 regions; constituent bars for 20 names confirmed the six closures and the ten live sessions |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-24; local currency per 1 USD |
| open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.098555 per 1 USD, updated Thu, 24 Dec 2026 00:02:31 +0000 |
| Exchange calendars (closures) | wienerborse.at trading calendar; tradingcalendars.com XHEL/XCSE/XATH; markethours.io; Sharecast's Europe close wrap | ok | 24 Dec confirmed as a full-day closure for Xetra, Borsa Italiana, Vienna, Nasdaq Helsinki, Nasdaq Copenhagen and Euronext Athens |
| Catalyst research | web_search over the exchange wires, company releases and analyst notes | ok | 10 name-level catalysts sourced; the remaining qualifying movers have no sourced driver and are published under No catalyst |

### Caveats

- **Six of the sixteen markets had no session on 24 December.** Germany (Xetra), Italy (Borsa Italiana), Austria (Vienna), Finland (Nasdaq Helsinki), Denmark (Nasdaq Copenhagen) and Greece (Euronext Athens) were closed for Christmas Eve. Each closure was confirmed three ways - every constituent's own session bar stops at 23 December (SAP.DE, SIE.DE, BMW.DE, ENEL.MI, ENI.MI, VOE.VI, NOKIA.HE, NESTE.HE, NOVO-B.CO, MAERSK-B.CO, ALPHA.AT, MOH.AT, ETE.AT), the scanner repeats the 23 December close AND change verbatim, and the venue's own holiday calendar lists 24 December as a closure. Those regions have no CSV, no rows in any movers table and a closed_regions block in _manifest.json; their index rows carry the 23 December close with that session's date. This is a CONFIRMED closure, not an unresolved session.
- **107 rows are carry-overs** - instruments that did not trade today. They keep the close the source returned, and each one's last_trade_date is in _carryover.json. They are excluded from every movers list, so a row's change_pct is not always today's move.
- **The movers table is a large-cap table.** It is gated at $1bn of market cap, 100,000 shares of volume and a 5% move, so a smaller name that moved harder appears under Below the gate or not at all. Several of the biggest percentages in the file are sub-cent micro-caps whose prices, not their percentages, carry the information.
- **The change_pct on a carry-over row is the scanner's leftover from an earlier session** and is not a statement about 24 December.
- **The published set is the large-cap core above the floors** - 3644 of 11478 unique instruments across the ten live markets (the rest are excluded with a reason), so the breadth table describes the large-cap core, not the whole market.
- **The IBEX 35 close carries a small source disagreement**: Euronext's close is 19,532.30 (+0.35%) and Sharecast's 13:00 GMT cut reads 19,535.88 (+0.37%); the official close is published. The Stoxx 600 is on the same footing - 658.61 (+0.23%) on the index scan against 658.49 (+0.22%) at Sharecast's cut.
- **Ora Banda Mining's move is 6.01% on the scanner and +5.83% in the session report**; both are published side by side in the mover row rather than one of them being picked silently.
- **Shortened sessions, not full ones, in most of Europe and in Australia**: the ASX cut at 2.10pm, Euronext's Amsterdam, Paris, Brussels and Lisbon ran Christmas Eve half days, Madrid ended at 13:00 GMT, and Toronto ran a shortened pre-Christmas session - so the volume columns understate a normal day's turnover and relative volume is depressed for every name in those markets.

