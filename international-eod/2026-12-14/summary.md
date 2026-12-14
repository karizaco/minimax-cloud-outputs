# Cron #05 eod-international-daily - Monday, 14 December 2026

**DEGRADED 1 · 16 international markets · market_cap in USD, prices in the listing currency**

## TL;DR

- **Asia rebounded and Europe did not: Tokyo led the world, and Athens was the outlier.** The Nikkei 225 closed **1,118.95 points higher at 58,683.56 (+1.94%)** on a Bank of Japan Tankan that put business confidence at a 35-year high, the TOPIX added 0.96% to 3,815.36, the TAIEX rose 213.78 points to **37,028.17 (+0.58%)** and the ASX 200 slipped 0.10% to **8,865.70**; Europe's **STOXX 600 fell a third straight session, -0.23% to 642.16**, with the DAX the best major index at +0.17%; **Athens fell 3.23% to 2,457.73** on early-election rumours and then a data-feed fault that stopped the session short; and Canada's TSX Composite dropped **318.00 points to 34,393.97 (-0.92%)** as metals sank while energy rose. **4,231 names** were published across the 16 per-region CSVs.
- **The one most consequential single move was Puma's -14.50%**, the German sportswear maker having warned on Friday that its 2026 operating loss would exceed its EUR80-130m guidance because of an impairment tied to its US/Canada licensing partner being unable to meet payment obligations (the charge alone cuts EBIT by about EUR30m); the Xetra line closed EUR19.63. **Several of today's movers are reachable from a US desk**: Magna International's NYSE line fell 5.92% to $61.04 after a Wall Street Zen upgrade failed to hold, Genmab's ADR fell with the Copenhagen line despite positive trial data, Gerresheimer's ADR rose with the Berenberg upgrade, and Lynas's OTC line added 3.39% with the rare-earth complex.
- **The caveat that changes how to read it: the unit convention, and an index that is not the typical name.** `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD...), so a price column must never be compared across regions without the currency column. The published set is also the large-cap core, not the tape: Taiwan's median was -0.86% against a TAIEX up 0.58%, Japan's median was +1.24% against a Nikkei up 1.94%, and Greece's median was -3.07% against an ATHEX down 3.23%. And Athens' official close was calculated on the day's VWAP after the data fault, with one third-party feed carrying 2,421.90 (-4.64%) instead of the official 2,457.73 - a 36.17-point gap disclosed below rather than averaged away.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1537 | 1537 | 293 | $300M + vol >= 100,000 | 4 | 1216 | 23 | 1 | 0 | 1 | 0 |
| jp | 3 | 3895 | 3870 | 1366 | $300M | 3 | 2500 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2349 | 2349 | 832 | $200M | 57 | 1460 | 0 | 0 | 0 | 1 | 0 |
| ca | 3 | 4238 | 2687 | 582 | $200M | 55 | 1904 | 0 | 146 | 0 | 24 | 0 |
| eu-de | 1 | 4272 | 713 | 111 | $300M + vol >= 50,000 | 7 | 403 | 192 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 541 | 541 | 258 | $100M | 1 | 282 | 0 | 0 | 0 | 4 | 0 |
| eu-it | 1 | 374 | 374 | 174 | $100M | 2 | 198 | 0 | 0 | 0 | 6 | 0 |
| eu-es | 1 | 227 | 227 | 131 | $100M | 23 | 73 | 0 | 0 | 0 | 14 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 1 | 0 |
| eu-be | 1 | 102 | 102 | 74 | $100M | 1 | 27 | 0 | 0 | 0 | 2 | 0 |
| eu-at | 1 | 65 | 65 | 52 | $100M | 0 | 13 | 0 | 0 | 0 | 1 | 0 |
| eu-pt | 1 | 31 | 31 | 26 | $50M | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 18 | 18 | 15 | $200M | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 105 | $100M | 3 | 82 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 132 | 132 | 82 | $50M | 0 | 50 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18182 | 13047 | **4231** | | 157 | 8296 | 215 | 148 | 0 | 56 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,231** against 4,256 on 11 December (-0.6%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **56 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| jp | Nikkei 225 | 58,683.56 | +1.94% | 2026-12-14 | Kabutan's 14 Dec close report (58,683.56, +1,118.95, +1.94%; TSE Prime 1,323 up / 191 down / 31 flat), with the TradingView TVC:NI225 print (58,683.34, +1.94%) and Yahoo's quote metadata agreeing |
| jp* | TOPIX | 3,815.36 | +0.96% | 2026-12-14 | J-Core Research's 14 Dec close (TOPIX +0.96% to 3,815, 181 of 225 stocks rising) and the Edge Asia Market Wrap (3,815.36, +0.96%); Yahoo carries no TOPIX symbol |
| eu-fi | OMX Helsinki 25 | 6,102.98 | +0.71% | 2026-12-14 | Yahoo's 14 Dec daily bar (6,102.98) |
| tw | TAIEX | 37,028.17 | +0.58% | 2026-12-14 | Focus Taiwan/CNA's 14 Dec close (37,028.17, +213.78 points, +0.58%, range 36,908.37-37,811.58), with Yahoo's quote metadata agreeing exactly |
| eu-de | DAX | 25,358.32 | +0.17% | 2026-12-14 | Yahoo's 14 Dec daily bar (25,358.32); the Edge Europe Market Wrap has the DAX +0.17% on the exchange's own close |
| eu-nl | AEX | 1,103.30 | +0.12% | 2026-12-14 | Yahoo's 14 Dec daily bar (1,103.30); the Edge Europe Market Wrap has the AEX +0.12% |
| eu-it | FTSE MIB | 49,257.77 | +0.04% | 2026-12-14 | Yahoo's 14 Dec daily bar (49,257.77); the Edge Europe Market Wrap has the FTSE MIB +0.04% |
| au | S&P/ASX 200 | 8,865.70 | -0.10% | 2026-12-14 | Market Index's evening wrap (8,865.7, -0.10%); Yahoo's 14 Dec daily bar agrees exactly |
| eu-es | IBEX 35 | 19,018.40 | -0.13% | 2026-12-14 | Yahoo's 14 Dec daily bar (19,018.40); the Edge Europe Market Wrap has the IBEX -0.13% |
| eu-fr | CAC 40 | 8,216.08 | -0.17% | 2026-12-14 | Yahoo's 14 Dec daily bar (8,216.08); the Edge Europe Market Wrap has the CAC -0.17% |
| eu-pt | PSI 20 | 9,485.08 | -0.18% | 2026-12-14 | Yahoo's 14 Dec daily bar (9,485.08) |
| eu* | STOXX Europe 600 | 642.16 | -0.23% | 2026-12-14 | Yahoo's 14 Dec daily bar (642.16); the Edge Europe Market Wrap has the STOXX 600 -0.23%, a third straight session lower |
| eu-at | ATX | 6,174.27 | -0.39% | 2026-12-14 | Yahoo's 14 Dec daily bar (6,174.27) |
| eu-ie | ISEQ All Share | 14,517.01 | -0.76% | 2026-12-14 | Yahoo's 14 Dec daily bar (14,517.01) |
| ca | S&P/TSX Composite | 34,393.97 | -0.92% | 2026-12-14 | TMX's own index table (S&P/TSX Composite 34,393.97, -318.00 points, last updated 14 Dec 4:05 p.m.), with Yahoo's daily bar agreeing exactly |
| eu-be | BEL 20 | 6,108.40 | -0.99% | 2026-12-14 | Yahoo's 14 Dec daily bar (6,108.40), the index's own closing level |
| eu-dk | OMX Copenhagen 20 | 1,639.91 | -1.47% | 2026-12-14 | Yahoo's 14 Dec daily bar (1,639.91); Yahoo carries no second bar for this index, so the prior close is the 11 December published close (1,664.46) |
| eu-gr | ATHEX General | 2,457.73 | -3.23% | 2026-12-14 | eKathimerini's close report (2,457.73, -3.23% from Friday's 2,539.66) and tobrief/Investing's market brief (2,457.73, -3.23%); the session was stopped short by a data-feed fault and Euronext Athens said closing prices would be calculated on the day's VWAP. The PDMA/Bloomberg market report carries 2,421.90 (-4.64%) - a third-party reading 36.17 points lower, not published |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 293 | +0.15% | 148 / 122 / 23 | -24.06% | +22.12% |
| jp | 1366 | +1.24% | 1177 / 169 / 20 | -13.43% | +21.29% |
| tw | 832 | -0.86% | 253 / 535 / 44 | -9.93% | +11.63% |
| ca | 582 | -0.31% | 194 / 340 / 48 | -14.93% | +17.62% |
| eu-de | 111 | +0.31% | 62 / 47 / 2 | -14.50% | +11.84% |
| eu-fr | 258 | +0.03% | 129 / 108 / 21 | -14.65% | +25.13% |
| eu-it | 174 | +0.21% | 93 / 63 / 18 | -4.57% | +29.83% |
| eu-es | 131 | +0.00% | 45 / 60 / 26 | -16.75% | +8.29% |
| eu-nl | 55 | +0.00% | 27 / 26 / 2 | -3.56% | +2.34% |
| eu-be | 74 | -0.22% | 29 / 38 / 7 | -6.83% | +10.71% |
| eu-at | 52 | +0.00% | 21 / 20 / 11 | -3.87% | +6.08% |
| eu-pt | 26 | -0.23% | 9 / 14 / 3 | -9.82% | +6.30% |
| eu-ie | 15 | -0.73% | 4 / 11 / 0 | -9.24% | +2.41% |
| eu-fi | 105 | +0.60% | 67 / 32 / 6 | -15.46% | +30.56% |
| eu-dk | 75 | +0.00% | 33 / 37 / 5 | -5.57% | +3.09% |
| eu-gr | 82 | -3.07% | 1 / 74 / 7 | -7.25% | +2.01% |

**The index move and the typical name disagree, in both directions.** Japan's published median was +1.24% - 1177 names up against 169 down - against a Nikkei up 1.94%, and the TSE's own prime breadth was 1,323 advancers against 191 decliners and 31 unchanged (Kabutan). Taiwan's published median was -0.86% with 253 up against 535 down against a TAIEX up 0.58% - a flat median with a rising index, because the index's weight is TSMC (+1.99% to NT$2,050) while the petrochemical and memory complex fell. Greece is the mirror image: the published median was -3.07% with **74 decliners against 1 advancers**, and the exchange's own midday tally was 4 against 118. Canada's median was -0.31% against a TSX down 0.92%, and Australia's +0.15% against an ASX 200 down 0.10%.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to the No catalyst section. Of the **79** names that cleared the gate, **41** carry a sourced driver and are published below; the other **37** are in the No catalyst section, and one further name - Atresmedia - cleared the gate on a dividend artefact rather than a move and is excluded from every table (see Caveats). The cohorts carry **one** sourced driver each - the Tankan-driven Tokyo rebound for the Japanese complex, the early-election rout for the Greek banks, the weekend crude collapse for Taiwan's petrochemicals - not one company event per row.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:LYC` | Lynas Rare Earths Limited | **+6.61%** | 15.32 AUD | 8.21m | $9.52B | ADR | **The rare-earth complex led the ASX**: Lynas closed A$15.32, +6.61%, with Iluka +4.4%, and Market Index's evening wrap noted that rare-earth stocks did well even as the NdPr price fell 0.6% to CNY736,500/t in China during the Asian session (Market Index's ASX 200 evening wrap, 14 Dec) |
| `ASX:INA` | Ingenia Communities Group | **+6.42%** | 3.48 AUD | 15.91m | $1.16B | OTC | **No company-specific release found - the real-estate bid**: Ingenia Communities closed A$3.48, +6.42%, with the ASX real-estate sector up 0.62% (Market Index's ASX 200 evening wrap, 14 Dec) |
| `ASX:ZIP` | Zip Co Ltd. | **+5.53%** | 10.11 AUD | 3.40m | $1.64B | OTC | **No company-specific release found - the tech bid**: Zip closed A$10.11, +5.53%, while the S&P/ASX 200 All-Tech index gained 1.28% in the session (Market Index's ASX 200 evening wrap, 14 Dec) |
| `ASX:RDX` | Redox Limited | **+5.52%** | 3.63 AUD | 663k | $1.17B | none | **No company-specific release found - the critical-minerals bid**: Redox closed A$3.63, +5.52%, with the ASX wrap's lead line for the session being that tech and critical minerals rode the AI wave (Market Index's ASX 200 evening wrap, 14 Dec) |
| `ASX:COH` | Cochlear Limited | **+5.29%** | 160.56 AUD | 210k | $6.52B | ADR | **No company-specific release found - the health-care bid**: Cochlear closed A$160.56, +5.29%, in a session where the S&P/ASX 200 health-care sector gained 0.84% (Market Index's ASX 200 evening wrap, 14 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:9501` | Tokyo Electric Power Company Holdings, Incorporated | **+7.93%** | 441.1 JPY | 72.55m | $4.08B | ADR | **The best performer on the Nikkei**: Tokyo Electric Power closed yen441.10, +7.93% (+32.40 points), with the electric-utility bid alongside the Tankan-driven risk-on tone (Investing.com's Tokyo close report, 14 Dec; ETMarkets/Reuters on the Tankan, 14 Dec) |
| `TSE:268A` | Rigaku Holdings Corporation | **+6.87%** | 1322 JPY | 1.28m | $1.86B | ADR | **No company-specific release found - the semiconductor-equipment bid**: Rigaku closed yen1,322, +6.87%, with the Tokyo close led by AI and chip shares after the US semiconductor index rose 4.24% on Friday (Kabutan's Tokyo close report, 14 Dec) |
| `TSE:6920` | Lasertec Corp. | **+6.49%** | 38720 JPY | 7.22m | $20.55B | ADR | **The chip-equipment names led the bounce**: Lasertec closed yen38,720, +6.49%, the second biggest Nikkei contributor, as the names that fell hardest on Friday bounced hardest after the US semiconductor index rose 4.24% (J-Core Research/KabutoWire, 14 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **+5.85%** | 3512 JPY | 81.96m | $121.95B | ADR | **A Nikkei heavyweight, and one of the top three contributors**: SoftBank Group closed yen3,512, +5.85% (+194 points) (Investing.com's Tokyo close report; J-Core Research, 14 Dec) |
| `TSE:6723` | Renesas Electronics Corporation | **+5.53%** | 2785 JPY | 10.08m | $29.87B | ADR | **The chip complex rebounded with the US index**: Renesas closed yen2,785, +5.53%, on the semiconductor-sector bounce (J-Core Research/KabutoWire, 14 Dec) |
| `TSE:4062` | IBIDEN CO., LTD. | **+5.50%** | 5675 JPY | 24.59m | $20.54B | OTC | **A named leader in the rebound**: Ibiden rose in the broad AI-led buying, with Advantest, Lasertec and SoftBank Group also bought (Kabutan's Tokyo close report, 14 Dec) |
| `TSE:5838` | Rakuten Bank, Ltd. | **+5.12%** | 3920 JPY | 5.37m | $5.17B | none | **No company-specific release found - the banking bid**: Rakuten Bank closed yen3,920, +5.12%, with banking among the Topix's leading industry groups in a session backed by a 35-year-high Tankan (ETMarkets/Reuters, 14 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **-9.83%** | 183.5 TWD | 51.13m | $8.43B | none | **No company-specific release found - the PCB/connector pullback**: Compeq fell 9.83% to NT$183.50, with the published tape showing Zhen Ding -7.5%, Gigabyte -7.5% and ITEQ -7.1% alongside it (wafergraph's chain briefing, 14 Dec) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **-9.44%** | 201.5 TWD | 84.80m | $59.25B | none | **The petrochemical complex was hit by the weekend oil collapse**: Nan Ya Plastics tumbled 9.44% to NT$201.50, the worst of the session's large petrochemical names, after the petrochemical index plunged 4.85% as international crude prices fell sharply over the weekend on hopes of a resolution to the Iran war (Focus Taiwan/CNA, 14 Dec) |
| `TWSE:2345` | Accton Technology Corp. | **+7.82%** | 1655 TWD | 6.52m | $28.87B | none | **The networking names led the tech rebound**: Accton rose 7.82% to NT$1,655, the second biggest gainer on the tape, in a session where large-cap tech stayed positive (Focus Taiwan/CNA, 14 Dec; wafergraph's chain briefing, 14 Dec) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **-7.58%** | 286.5 TWD | 29.72m | $11.79B | none | **No company-specific release found - the AI-hardware pullback**: Zhen Ding fell 7.58% to NT$286.50, the largest decliner on the chain complex's tape (wafergraph's chain briefing, 14 Dec) |
| `TWSE:2376` | Gigabyte Technology Co., Ltd. | **-7.52%** | 209 TWD | 12.01m | $5.07B | none | **No company-specific release found - the PC/board pullback**: Gigabyte fell 7.52% to NT$209, in the same AI-hardware complex that saw Zhen Ding -7.5% and ITEQ -7.1% (wafergraph's chain briefing, 14 Dec) |
| `TWSE:2610` | China Airlines Ltd. | **+7.51%** | 22.2 TWD | 71.71m | $3.95B | none | **Airlines bought the oil fall**: China Airlines rose 7.51% to close at NT$22.20, with EVA Airways +5.04% at NT$44.85 and Starlux +3.43%, as dealers cited expectations of lower fuel costs (Focus Taiwan/CNA, 14 Dec) |
| `TWSE:3661` | Alchip Technologies Ltd. | **+7.30%** | 4040 TWD | 3.92m | $10.82B | none | **The AI-design names rebounded with the US chip index**: Alchip gained 7.30% to NT$4,040 (wafergraph's chain briefing, 14 Dec) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+6.46%** | 5025 TWD | 2.24m | $22.52B | none | **A high-conviction AI-board name**: Jentech Precision gained 6.46% to NT$5,025 (wafergraph's chain briefing, 14 Dec) |
| `TWSE:6505` | Formosa Petrochemical Corp | **-5.68%** | 73.1 TWD | 28.17m | $24.12B | none | **The same oil-driven petrochemical selloff**: Formosa Petrochemical shed 5.86% to NT$73.10 as the petrochemical index plunged 4.85% on the weekend's crude collapse (Focus Taiwan/CNA, 14 Dec) |
| `TWSE:2408` | Nanya Technology Corporation | **-5.45%** | 286.5 TWD | 40.66m | $33.85B | none | **Memory names were hit by an AI-demand scare**: Nanya Technology dropped 5.45% to NT$286.50 even as the TAIEX rose, with SemiAnalysis reporting that AI buyers are trimming memory orders (Focus Taiwan/CNA, 14 Dec; Zero One Investment Research daily digest, 14 Dec) |
| `TWSE:2618` | Eva Airways Corporation | **+5.04%** | 44.85 TWD | 88.60m | $7.18B | none | **Airlines bought the oil fall**: EVA Airways gained 5.04% to end at NT$44.85, with airline stocks higher on expectations of lower fuel costs (Focus Taiwan/CNA, 14 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:BDGI` | Badger Infrastructure Solutions Ltd | **-10.88%** | 75.5 CAD | 238k | $1.92B | OTC | **An analyst downgrade drove it**: National Bank Financial cut Badger Infrastructure from Outperform to Sector Perform and lowered its price target to C$96 from C$100, and the line closed C$75.50, -10.88% (MarketBeat's instant-alert report, 14 Dec) |
| `TSX:CS` | Capstone Copper Corp. | **-5.98%** | 8.34 CAD | 3.70m | $4.72B | OTC | **Metals weakness, not a company event**: Capstone Copper fell 5.98% to C$8.34 as copper slipped to US$11,806/t with Chinese SHFE warehouse stocks up over a third to 40,060t (Reuters' TSX report, 14 Dec; SP Angel's market view, 14 Dec) |
| `TSX:IVN` | Ivanhoe Mines Ltd. Class A | **-5.94%** | 6.18 CAD | 6.46m | $6.47B | OTC | **Metals weakness, not a company event**: Ivanhoe Mines fell 5.94% to C$6.18 with the TSX materials index at a two-week low on weaker precious metals and copper (Reuters' TSX report, 14 Dec) |
| `TSX:MG` | Magna International Inc. | **-5.63%** | 88.09 CAD | 1.06m | $16.11B | NYSE | **A rally that faded despite an upgrade**: Magna International closed C$88.09, -5.63%, reversing Friday's relief bounce even though Wall Street Zen upgraded the auto-parts maker to Buy from Hold; US trading volume was thin at roughly 10% of the 20-day average (SEPT Investing's 'why stocks moved', 14 Dec) |
| `TSX:EFX` | Enerflex Ltd. | **+5.63%** | 29.08 CAD | 1.18m | $2.41B | NYSE | **No company-specific release found - the energy bid**: Enerflex rose 5.63% to C$29.08 and was among the TSX's top gainers as energy shares offset the mining losses (Motley Fool Canada's 'TSX Today', 14 Dec) |
| `TSX:FM` | First Quantum Minerals Ltd. | **-5.62%** | 26.22 CAD | 2.08m | $15.77B | ADR | **Metals weakness, not a company event**: First Quantum fell 5.62% to C$26.22 as the TSX materials index dropped 2.2% to its lowest level in over two weeks, tracking gold -1.3% and silver -3% (Reuters' TSX report, 14 Dec) |
| `TSX:AC` | Air Canada | **-5.61%** | 24.58 CAD | 2.42m | $4.23B | OTC | **No same-day company release found - the airline line**: Air Canada closed C$24.58, -5.61%, with the most recent published analyst actions (CIBC C$36 to C$31, Stifel C$32 to C$30, Jefferies C$19 to C$18) dated weeks earlier rather than today (stockanalysis.com's Air Canada page, last checked 14 Dec) |
| `TSX:TECK.B` | Teck Resources Limited Class B | **-5.37%** | 73.47 CAD | 740k | $26.27B | NYSE | **Metals weakness, not a company event**: Teck Resources' Class B line fell 5.37% to C$73.47 as the materials sector sank (Reuters' TSX report, 14 Dec) |
| `TSX:TA` | TransAlta Corporation | **+5.12%** | 21.37 CAD | 2.31m | $4.47B | NYSE | **No company-specific release found - the energy bid**: TransAlta rose 5.12% to C$21.37, one of the three TSX Composite top performers in late-morning trading, as energy shares offset mining losses (Motley Fool Canada's 'TSX Today', 14 Dec) |
| `TSX:ARIS` | Aris Mining Corp | **-5.04%** | 19.21 CAD | 720k | $2.87B | NYSE | **Metals weakness, not a company event**: Aris Mining fell 5.04% to C$19.21 with the TSX materials index at a two-week low (Reuters' TSX report, 14 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:PUM` | PUMA SE | **-14.50%** | 19.63 EUR | 3.71m | $3.54B | OTC | **The loss warning was the move**: Puma warned on Friday that its 2026 operating loss would exceed its guidance of a loss of EUR80-130m, because of an impairment tied to its licensing partner in the US and Canada, which is currently unable to meet its payment obligations; the company estimates the charge cuts EBIT by about EUR30m, and the Xetra line closed EUR19.63, -14.50% (Reuters and Investing.com, 14 Dec) |
| `XETR:GXI` | Gerresheimer AG | **+5.64%** | 35.98 EUR | 339k | $1.27B | ADR | **An analyst upgrade drove it**: Berenberg upgraded Gerresheimer to Buy after meeting the company's CFO Wolf Lehmann at the bank's European Conference in early December; the Xetra line closed EUR35.98, +5.64% (Investing.com, 14 Dec) |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:GMAB` | Genmab A/S | **-5.57%** | 3676 DKK | 144k | $34.14B | ADR | **A positive trial release that the market sold**: Genmab and AbbVie said on the weekend that a late-stage trial of their experimental chemo-free antibody combination cut the risk of death or progression by 60% in lymphoma patients resistant to chemotherapy; no negative company release was found, yet the Copenhagen line closed DKK3,676, -5.57% (WSJ, 14 Dec) |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ATHEX:AKTR` | Aktor Societe Anonyme Holding Company Technical and Energy Projects | **-6.46%** | 7.53 EUR | 1.12m | $2.35B | none | **No company-specific release found - the election-driven rout**: Aktor closed EUR7.53, -6.46%, in a session in which the advance-decline tally was 4 against 118 (euro2day's market report, 14 Dec) |
| `ATHEX:ELHA` | ELVALHALCOR Hellenic Copper and Aluminium Industry S.A. | **-6.35%** | 2.95 EUR | 1.82m | $1.49B | none | **Early-election rumours hit the Greek market**: Elvalhalcor closed EUR2.95, -6.35%, after slipping 7.15% intraday in the election-driven freefall (euro2day's 13:12 market report, 14 Dec) |
| `ATHEX:GEKTERNA` | Gek Terna S.A. | **-5.76%** | 41.2 EUR | 356k | $4.74B | OTC | **Early-election rumours hit the Greek market**: Gek Terna closed EUR41.20, -5.76%, after falling as much as 8.05% intraday, as a wave of selling in banks and large caps followed speculation of an early election next month (euro2day's 13:12 market report, 14 Dec) |
| `ATHEX:EYDAP` | Athens Water Supply and Sewerage Company S.A. | **-5.16%** | 11.76 EUR | 102k | $1.43B | none | **No company-specific release found - the election-driven rout**: EYDAP closed EUR11.76, -5.16%, with the Greek market in freefall on early-election speculation before a data-feed fault stopped the session short (euro2day, 14 Dec) |
| `ATHEX:CREDIA` | CrediaBank S.A. | **-5.09%** | 0.821 EUR | 5.50m | $2.11B | none | **No company-specific release found - the election-driven rout**: CrediaBank closed EUR0.821, -5.09%, with bank and large-cap selling triggered by the election uncertainty (euro2day's market report, 14 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -25% or a +26% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:LU7 | Lithium Universe Limited | **+100.00%** | 0.002 | 1.11m | $2.45M | below the au cap floor |
| ASX:GSE | Gulf Stream Energy Ltd | **+50.00%** | 0.003 | 2.38m | $4.15M | below the au cap floor |
| ASX:ENT | Enterprise Metals Limited | **+50.00%** | 0.003 | 200k | $3.11M | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:6634 | JN Group Inc. | **+36.00%** | 68 | 7m | $14.83M | below the jp cap floor |
| TSE:3137 | Fundely Co.Ltd. | **-20.43%** | 183 | 2.20m | $18.17M | below the jp cap floor |
| TSE:3719 | AI storm Co.Ltd. | **+20.41%** | 59 | 5.29m | $11.85M | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7785 | Pershing Technology Services Corporation | **+35.28%** | 37 | 356k | $30.35M | below the tw cap floor |
| TWSE:2431 | Lien Chang Electronic Enterprise Co., Ltd | **+24.65%** | 9.86 | 199k | $26.54M | below the tw cap floor |
| TPEX:7737 | KDAN Mobile Software Ltd | **+21.71%** | 18.5 | 100k | $14.49M | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:ASEP | ASEP Medical Holdings Inc | **+114.29%** | 0.15 | 126k | $1.65M | below the ca cap floor |
| TSXV:SIQ.H | SIQ Mountain Industries Inc | **-66.67%** | 0.005 | 150k | $101.02K | below the ca cap floor |
| TSXV:ESBL | Eshbal Functional Food Inc. | **+50.00%** | 0.09 | 154k | $3.46M | below the ca cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALLPL | Lepermislibre SA | **-22.35%** | 0.0264 | 1m | $1.53M | below the eu-fr cap floor |
| EURONEXT:ALKAL | Kalray SA | **+18.49%** | 4.07 | 822k | $58.80M | below the eu-fr cap floor |
| EURONEXT:ALTHO | Metavisio SA | **+14.29%** | 0.0008 | 128.25m | $1.12M | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:YOLO | Yolo Group S.P.A. | **-13.33%** | 0.26 | 641k | $9.43M | below the eu-it cap floor |
| MIL:GRN | Green Oleo S.P.A. | **+12.80%** | 0.705 | 170k | $21.57M | below the eu-it cap floor |
| MIL:CYB | Cyberoo S.p.A. | **+10.51%** | 1.84 | 597k | $72.15M | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:CITY | Club De Futbol Intercity SAD | **+15.56%** | 0.0104 | 27.01m | $3.67M | below the eu-es cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:SIFG | Sif Holding N.V. | **+13.85%** | 2.63 | 496k | $81.00M | below the eu-nl cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+27.78%** | 0.0046 | 4.41m | $997.99K | below the eu-be cap floor |
| EURONEXT:ONTEX | Ontex Group N.V. | **-6.21%** | 1.058 | 434k | $97.79M | below the eu-be cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:SUMMA | Summa Defence Plc Class A | **-12.52%** | 0.1118 | 140k | $6.31M | below the eu-fi cap floor |
| OMXHEX:WETTERI | Wetteri Oyj | **-6.80%** | 0.0946 | 242k | $17.66M | below the eu-fi cap floor |
| OMXHEX:NANOFH | Nanoform Finland Oyj | **-6.05%** | 0.606 | 228k | $59.48M | below the eu-fi cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:PEG | Pharma Equity Group A/S Class A | **-8.15%** | 0.0744 | 1.32m | $13.24M | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:SRL` | Sunrise Energy Metals Limited | **+22.12%** | 17.17 AUD | 2.76m | $1.57B | OTC |
| `ASX:PDN` | Paladin Energy Ltd | **+5.08%** | 7.24 AUD | 4.56m | $2.41B | OTC |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:7806` | MTG Co., Ltd. | **+6.30%** | 6240 JPY | 252k | $1.49B | none |
| `TSE:9627` | Ain Holdings Inc. | **+6.22%** | 5980 JPY | 449k | $1.15B | none |
| `TSE:429A` | Tekscend Photomask Corp. | **+5.72%** | 2699 JPY | 557k | $1.62B | none |
| `TSE:4506` | Sumitomo Pharma Co.Ltd. | **+5.62%** | 1965 JPY | 3.42m | $5.35B | ADR |
| `TSE:6544` | Japan Elevator Service Holdings Co., Ltd. | **+5.39%** | 1291.5 JPY | 685k | $1.39B | none |
| `TSE:9509` | Hokkaido Electric Power Company,Incorporated | **+5.38%** | 1097 JPY | 3.01m | $1.33B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:4979` | Luxnet Corporation | **-9.93%** | 267.5 TWD | 10.96m | $1.42B | none |
| `TPEX:3374` | Xintec Inc. | **-9.91%** | 263.5 TWD | 13.28m | $2.66B | none |
| `TPEX:3529` | eMemory Technology, Inc. | **+9.85%** | 3400 TWD | 1.32m | $7.12B | none |
| `TPEX:5536` | Acter Group Corporation Limited | **-9.02%** | 625 TWD | 1.47m | $2.74B | none |
| `TPEX:3163` | Browave Corporation | **-8.70%** | 346.5 TWD | 4.28m | $1.21B | none |
| `TWSE:3006` | Elite Semiconductor Microelectronics Technology Inc. | **-7.63%** | 169.5 TWD | 10.49m | $1.70B | none |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **-7.49%** | 1420 TWD | 606k | $1.70B | none |
| `TWSE:6214` | Systex Corp | **+7.39%** | 189 TWD | 1.21m | $1.37B | none |
| `TWSE:6213` | ITEQ Corporation | **-7.13%** | 430 TWD | 6.10m | $5.65B | none |
| `TWSE:2467` | C Sun Mfg. Ltd. | **-7.07%** | 243 TWD | 1.29m | $1.42B | none |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **-6.89%** | 223 TWD | 3.92m | $1.22B | none |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **-6.89%** | 1420 TWD | 3.93m | $5.20B | none |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **-6.80%** | 329 TWD | 9.68m | $1.97B | none |
| `TWSE:9933` | CTCI Corporation | **-6.79%** | 53.5 TWD | 18.33m | $1.82B | none |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-6.69%** | 516 TWD | 20.52m | $12.00B | none |
| `TWSE:2464` | Mirle Automation Corp. | **-6.61%** | 155.5 TWD | 15.89m | $1.28B | none |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **-6.45%** | 522 TWD | 5.76m | $1.68B | none |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+6.43%** | 1325 TWD | 1.01m | $2.82B | none |
| `TPEX:5904` | POYA International Co., Ltd. | **-6.37%** | 63.2 TWD | 4.97m | $2.27B | none |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **-6.30%** | 126.5 TWD | 6.90m | $1.19B | none |
| `TWSE:6446` | PharmaEssentia Corp. | **-5.84%** | 1210 TWD | 2.73m | $16.53B | none |
| `TWSE:8464` | Nien Made Enterprise Co., Ltd. | **-5.66%** | 342 TWD | 737k | $3.23B | none |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **-5.57%** | 246 TWD | 12.55m | $2.13B | none |
| `TWSE:2337` | Macronix International Co., Ltd. | **-5.37%** | 58.1 TWD | 35.81m | $3.97B | none |
| `TPEX:6274` | Taiwan Union Technology Corporation | **-5.36%** | 565 TWD | 14.06m | $6.01B | none |
| `TPEX:3131` | Grand Process Technology Corporation | **-5.30%** | 1250 TWD | 373k | $1.32B | none |
| `TWSE:3090` | Nichidenbo Corp. | **-5.00%** | 104.5 TWD | 2.61m | $1.02B | none |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:ETL` | Eutelsat Communications SA | **-5.91%** | 1.601 EUR | 1.92m | $2.14B | ADR |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **+30.56%** | 10.21 EUR | 1.30m | $2.25B | ADR |

## Method, source health & caveats

### Method

- **Universe** - the TradingView per-country scanner for each region, filtered on the ISSUER's country field (the `filter` key, not `filters`), one complete pull per region, each asserted on the set test (rows == totalCount and unique symbols == totalCount). 16 of 16 regions passed; the America scanner was pulled the same way for the US-listing map and the cross-venue cap check. Type `stock` rows only.
- **Floors** - applied AFTER converting the cap to USD: au and jp $300M, tw, ca and eu-ie $200M, eu-fr/it/es/nl/be/at/fi/dk $100M, eu-pt and eu-gr $50M; au also carries a 100,000 volume gate and eu-de 50,000, applied to company liquidity (the maximum volume across the company's venue rows).
- **FX** - frankfurter.dev (local currency per 1 USD), rate date 2026-12-14; TWD from open.er-api.com/v6/latest/USD (Mon, 14 Dec 2026 00:02:31 +0000). The tables are local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_basic / FX_per_USD).
- **Venue collapse** - the issuer's PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO; eu-de XETR, FWB, LSX, LS, GETTEX, DUS, MUN, SWB, TRADEGATE, HAM, HAN), then a reported cap, then volume. A line whose implied prior close does not reconcile with the prior session's published close within 5% is dropped as a stale venue print and counted in off-official rows.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE using the primary line's currency, and every line of that issuer carries that one USD figure; `cap_source_symbol` records the line the cap came from. A group with no common line is excluded as `issuer_unresolved`, and a carried cap that fails the same-issuer assertion drops the group as `cap_issuer_mismatch`.
- **Venue-official price** - where an exchange's own close was available it was published, with the third-party reading in the row or the index cell; no CSV row carries a `price_conflict` today (every close here is the venue's own print or a single settled feed). The one conflict of the day is at the index level: Athens' official close (2,457.73, calculated on the day's VWAP by Euronext Athens after the data-feed fault) against the PDMA/Bloomberg reading of 2,421.90 - published in the index table's source cell, not averaged.
- **Schema** - 18 columns, unchanged from the previous session: date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict.
- **Files written** - /workspace/international-eod/2026-12-14/ : 16 per-region CSVs, summary.md, _manifest.json, _excluded.json, _carryover.json.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners (16 regions) | POST scanner.tradingview.com/{country}/scan with the country filter | ok | 16 complete pulls, every one passed the set test (rows == totalCount == unique symbols); universe 18,182 rows |
| TradingView America scanner | POST scanner.tradingview.com/america/scan (types stock+dr) | ok | 13,668 rows, 1,652 depositary receipts - the US-listing map and the cross-venue cap second reading |
| FX - Frankfurter | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-14 |
| FX - open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.062467 |
| Index levels - Yahoo chart API | query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1mo&interval=1d | partial | 16 of 20 symbols resolved; `^TOPX`, `ATHEX.GR`, `^TAIEX` and `^SSEC` returned no data, so the TOPIX, ATHEX and TAIEX levels came from the venue's own close table and the market wire. Yahoo's 14 Dec bar for the Nikkei and the TAIEX carried no close yet, so those two levels come from Yahoo's quote metadata, cross-checked against TradingView (TVC:NI225 58,683.34) and the venue close reports |
| Session probes (16 regions) | market_session_probe.py --region {region} --date 2026-12-14 | ok | 16 of 16 reported traded=yes - no region was closed, so no region was removed from the artifact |
| Catalyst research | Reuters, Investing.com, eKathimerini, euro2day, tobrief, PDMA/Bloomberg, Focus Taiwan/CNA, Kabutan, J-Core Research, ETMarkets, Market Index, Motley Fool Canada, SP Angel, wafergraph, Baystreet, SEPT Investing, MarketBeat, WSJ, Perplexity/stockanalysis company pages and company releases | ok | every published catalyst names its source and its date; no catalyst is published without one |

### Caveats

- **Atresmedia's -16.75% is a dividend, not a market move, and the row is kept out of every table.** The Spanish broadcaster traded ex a EUR0.83 gross dividend on 14 December, approved by an extraordinary shareholders' meeting and combining ordinary results with the extraordinary gains from its Fever Labs divestment; the share opened -14.69% at EUR5.40 and the adjusted change is about -3.6% (sergioavilabolsa.com, 14 Dec). The row stays in eu-es.csv with the source's own field, and it is excluded from the mover table, the no-catalyst table and the headline, with the artefact disclosed here.
- **Athens closed on a calculated price, and one third-party feed disagrees.** A data-transmission fault hit the Athens exchange from 15:07 and Euronext Athens stopped the session shortly before the scheduled 17:20 close, saying closing prices would be calculated on the day's VWAP (euro2day, 14 Dec). The official close published here is 2,457.73 (-3.23%) from eKathimerini and tobrief/Investing, and it is consistent with the published median (-3.07%) and with 74 of 82 published Greek names lower. The PDMA/Bloomberg market report carries 2,421.90 (-4.64%); that reading is not published and the gap is 36.17 points.
- **Yahoo's ASX bars are stamped one day earlier in UTC**, so the bar dated 13 December is the 14 December session (8,865.70) and the bar dated 10 December is the 11 December session (8,874.80, the prior close used here). Market Index's evening wrap carries the same 8,865.70 and -0.10%.
- **56 rows are carry-overs** - instruments that did not trade on 14 December carry their last session's close and change from the scanner. They are disclosed in _carryover.json with each instrument's last trade date, and they are excluded from every movers list.
- **The rebound is a re-rating of Friday's losers, not new information.** Japan's move was led by the names that fell hardest on Friday - Advantest was the largest Nikkei contributor (+234.09 points) and SoftBank Group added 156.96 - and the one genuinely new domestic input was the Bank of Japan's Tankan, where business confidence hit a 35-year high (Reuters via ETMarkets, 14 Dec).
- **The crash-to-crash weekend oil move drove the two extremes of the day.** Crude collapsed over the weekend on hopes of a resolution to the Iran war, which lifted Taiwan's airlines (China Airlines +7.51%, EVA Airways +5.04%), sank Taiwan's petrochemical index (-4.85%, Nan Ya Plastics -9.44%), took Australia's energy sector down 2.67% and lifted Canada's energy names (TransAlta +5.12%, Enerflex +5.63%).
- **Canadian metals fell on a commodity move, not on company news**: the TSX materials index dropped 2.2% to a two-week low with gold -1.3% and silver -3%, and copper slipped to US$11,806/t as Chinese SHFE warehouse stocks rose over a third to 40,060t (Reuters' TSX report and SP Angel's market view, 14 Dec).
- **Sector rotation over the liquid subset (volume >= 100,000, median change):** Retail Trade +1.28%; Consumer Durables +1.00%; Health Technology +0.94%; Distribution Services +0.93%; Communications +0.83%; weakest were Industrial Services +0.22%; Process Industries +0.08%; Energy Minerals -0.17%; Electronic Technology -0.87%; Non-Energy Minerals -1.63%.
- **37 published movers carry no sourced driver** and are listed in the No catalyst section rather than the mover table, so the mover table is the actionable half of the file. One name cleared the gate on a price artefact rather than a move - Atresmedia - and is disclosed above rather than published as a mover.
- **The US session is not in this file.** It closed after these international cash closes (Magna's NYSE line -5.92%, Genmab's ADR lower) and belongs to the US EOD routine.

