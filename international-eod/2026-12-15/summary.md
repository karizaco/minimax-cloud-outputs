# Cron #05 eod-international-daily - Tuesday, 15 December 2026

**DEGRADED 1 · 16 international markets · market_cap in USD, prices in the listing currency**

## TL;DR

- **A broad risk-off with one outlier: Taiwan's tech complex and Europe's banks were sold, while Australia closed with most stocks higher.** Wall Street sold AI-linked names overnight (the Dow dropped 786 points) and Asia followed: the TAIEX fell **926.11 points to 36,102.06 (-2.50%)**, with TSMC -2.44% at NT$2,000 accounting for some 400 points of it, the Nikkei 225 lost **485.35 points to 58,198.21 (-0.83%)**, the TOPIX gave up 0.77% to 3,785.84, and the ASX 200 slipped **27.4 points to 8,838.30 (-0.31%)** - its third fall in a row - even as property surged and 185 of the 294 published ASX names rose. Europe's **STOXX 600 fell over 1% to 634.71 (-1.16%)** on bank-sector losses and weak data with the euro at its lowest since March 2025, the DAX lost 0.85% to 25,141.77, and **Athens closed 3.29% lower at 2,376.99, a six-month low**, after its bank index fell 5.5%. **4,197 names** were published across the 16 per-region CSVs.
- **The one most consequential move was Macquarie Technology's +40.00%, on a 15-year A$709.5m Anthropic data-centre lease** - the ASX's biggest riser, but with a market cap of $830m it clears the published floor and not the $1bn movers gate, so it sits in au.csv and in no table. **Several of today's movers are reachable from a US desk**: APA Group's NASDAQ line fell 8.00% to A$10.58 after a A$1.1bn discounted placement, Heidelberg Materials' ADR fell 7.12% as the DAX's biggest loser, Abivax's ADR rose 11.16%, IQM Quantum's NASDAQ line added 9.33% on a GBP14m UK quantum contract, FLSmidth's ADR fell 6.08% on a Barclays downgrade, and G Mining's OTC line fell 5.78% with the Canadian mining complex.
- **The caveat that changes how to read it: the unit convention, and an index that is not the typical name.** `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD...), so a price column must never be compared across regions without the currency column. The published set is also the large-cap core, not the tape: Taiwan's median was -1.58% against a TAIEX down 2.50%, Japan's median was -0.04% against a Nikkei down 0.83%, and **Australia's median was +0.52% - 185 names up against 86 down - while the ASX 200 fell 0.31%**, because the index is a financial-weight index and the big banks dragged it. And the movers table is gated: a name needs $1bn of market cap and 100,000 shares of volume, so the day's biggest moves - Macquarie Technology +40.00% and TECSYS +54.01%, on Haveli Investments' C$60.00-per-share cash offer - are published in the CSVs but appear in no table.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1538 | 1538 | 294 | $300M + vol >= 100,000 | 4 | 1223 | 16 | 1 | 0 | 0 | 0 |
| jp | 3 | 3894 | 3869 | 1365 | $300M | 4 | 2499 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2347 | 2347 | 806 | $200M | 57 | 1484 | 0 | 0 | 0 | 1 | 0 |
| ca | 3 | 4244 | 2684 | 577 | $200M | 54 | 1908 | 0 | 145 | 0 | 30 | 0 |
| eu-de | 1 | 4274 | 713 | 111 | $300M + vol >= 50,000 | 6 | 410 | 186 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 541 | 541 | 257 | $100M | 1 | 283 | 0 | 0 | 0 | 6 | 0 |
| eu-it | 1 | 374 | 374 | 174 | $100M | 2 | 198 | 0 | 0 | 0 | 7 | 0 |
| eu-es | 1 | 226 | 226 | 131 | $100M | 22 | 73 | 0 | 0 | 0 | 19 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 1 | 0 |
| eu-be | 1 | 103 | 103 | 74 | $100M | 1 | 28 | 0 | 0 | 0 | 1 | 0 |
| eu-at | 1 | 65 | 65 | 52 | $100M | 0 | 13 | 0 | 0 | 0 | 3 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 18 | 18 | 15 | $200M | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 103 | $100M | 3 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 132 | 132 | 82 | $50M | 0 | 50 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18187 | 13041 | **4197** | | 155 | 8340 | 202 | 147 | 0 | 70 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,197** against 4,231 on 14 December (-0.8%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 145 issuer_unresolved names, the usual Canadian preferred-line cohort, and **70 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 8,838.30 | -0.31% | 2026-12-15 | Sharetrader's ASX close report (8,838.3, -27.4 points, -0.31%) and Samso's evening wrap, with Yahoo's 15 Dec bar agreeing |
| ca | S&P/TSX Composite | 34,220.90 | -0.50% | 2026-12-15 | Reuters/MT Newswires' global close report (34,220.90, -173.07 points, -0.50%) and Yahoo's 15 Dec daily bar, which agree exactly |
| eu-es | IBEX 35 | 18,878.30 | -0.74% | 2026-12-15 | Yahoo's 15 Dec daily bar (18,878.30, -0.74%), the exchange's own closing level |
| eu-pt | PSI 20 | 9,414.07 | -0.75% | 2026-12-15 | Yahoo's 15 Dec daily bar (9,414.07, -0.75%), the exchange's own closing level |
| jp* | TOPIX | 3,785.84 | -0.77% | 2026-12-15 | Barron's/MarketWatch's TOPIX table (3,785.84, -29.52 points, -0.77%) and Kabutan's TOPIX page; Yahoo carries no TOPIX symbol |
| jp | Nikkei 225 | 58,198.21 | -0.83% | 2026-12-15 | Kabutan's 15 Dec close report (58,198.21, -485.35 points, -0.83%) and Reuters' Tokyo close, with Yahoo's quote metadata agreeing |
| eu-de | DAX | 25,141.77 | -0.85% | 2026-12-15 | MarketScreener's DAX index table (25,141.77, -0.85%) and Yahoo's 15 Dec daily bar; TradingEconomics' CFD reading of 25,133 (-0.89%) is a third-party quote and is not published |
| eu-dk | OMX Copenhagen 20 | 1,625.08 | -0.90% | 2026-12-15 | Yahoo's 15 Dec quote (1,625.08); Yahoo carries no prior bar for this index, so the prior close is the 14 Dec published close (1,639.91) |
| eu-ie | ISEQ All Share | 14,372.92 | -0.99% | 2026-12-15 | Yahoo's 15 Dec daily bar (14,372.92, -0.99%), the exchange's own closing level |
| eu-be | BEL 20 | 6,045.54 | -1.03% | 2026-12-15 | Yahoo's 15 Dec daily bar (6,045.54, -1.03%), the index's own closing level |
| eu-fr | CAC 40 | 8,124.02 | -1.12% | 2026-12-15 | Yahoo's 15 Dec daily bar (8,124.02, -1.12%), the exchange's own closing level |
| eu* | STOXX Europe 600 | 634.71 | -1.16% | 2026-12-15 | Yahoo's 15 Dec daily bar (634.71, -1.16%); Reuters' STXE 600 reading of 635.36 (-1.06%) is a third-party quote and is not published |
| eu-it | FTSE MIB | 48,685.50 | -1.16% | 2026-12-15 | Yahoo's 15 Dec daily bar (48,685.50, -1.16%), the exchange's own closing level |
| eu-fi | OMX Helsinki 25 | 6,030.43 | -1.19% | 2026-12-15 | Yahoo's 15 Dec daily bar (6,030.43, -1.19%), the exchange's own closing level |
| eu-nl | AEX | 1,087.40 | -1.44% | 2026-12-15 | Yahoo's 15 Dec daily bar (1,087.40, -1.44%), the exchange's own closing level |
| eu-at | ATX | 6,082.52 | -1.49% | 2026-12-15 | Yahoo's 15 Dec daily bar (6,082.52, -1.49%), the exchange's own closing level |
| tw | TAIEX | 36,102.06 | -2.50% | 2026-12-15 | Focus Taiwan/CNA's 15 Dec close (36,102.06, -926.11 points, -2.50%, range 35,980.87-36,694.53) and TradingEconomics, with Yahoo's quote metadata agreeing |
| eu-gr | ATHEX General | 2,376.99 | -3.29% | 2026-12-15 | euro2day's 15 Dec close report (2,376.99, -80.74 points, -3.29%) and the ATHEX movers table, which agree exactly; the bank index fell 5.5% |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 294 | +0.52% | 185 / 86 / 23 | -10.14% | +40.00% |
| jp | 1365 | -0.04% | 615 / 692 / 58 | -17.21% | +14.29% |
| tw | 806 | -1.58% | 133 / 635 / 38 | -10.93% | +9.99% |
| ca | 577 | -0.08% | 222 / 295 / 60 | -8.40% | +54.01% |
| eu-de | 111 | -0.47% | 31 / 76 / 4 | -7.12% | +5.57% |
| eu-fr | 257 | -0.48% | 81 / 151 / 25 | -23.88% | +11.16% |
| eu-it | 174 | -0.27% | 57 / 94 / 23 | -14.63% | +6.81% |
| eu-es | 131 | +0.00% | 41 / 56 / 34 | -6.91% | +3.98% |
| eu-nl | 55 | -0.70% | 13 / 42 / 0 | -5.08% | +4.37% |
| eu-be | 74 | -0.57% | 19 / 50 / 5 | -4.26% | +7.96% |
| eu-at | 52 | -0.51% | 13 / 33 / 6 | -4.90% | +3.12% |
| eu-pt | 26 | -0.50% | 7 / 16 / 3 | -6.67% | +3.83% |
| eu-ie | 15 | -0.22% | 5 / 9 / 1 | -3.59% | +0.65% |
| eu-fi | 103 | -0.72% | 30 / 66 / 7 | -5.88% | +12.63% |
| eu-dk | 75 | -0.40% | 28 / 42 / 5 | -6.08% | +3.67% |
| eu-gr | 82 | -1.39% | 16 / 59 / 7 | -9.76% | +7.69% |

**The index move and the typical name disagree, in both directions.** Taiwan's published median was -1.58% - 133 names up against 635 down - against a TAIEX down 2.50%, and the exchange's own tally was 410 stocks up against 1,504 down (Focus Taiwan/CNA, 15 Dec). Australia's published median was +0.52% - 185 up against 86 down - while the ASX 200 fell 0.31%: the index is a financial-weight index and the big banks (NAB -2.83%, Westpac -2.28%, ANZ -1.76%, CBA -1.69%) dragged it while property surged (Sharetrader's ASX close report, 15 Dec). Japan's median was -0.04% against a Nikkei down 0.83%, and Greece's median was -1.39% with 59 decliners against 16 advancers against an ATHEX down 3.29%.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to the No catalyst section. Of the **50** names that cleared the gate, **34** carry a sourced driver and are published below; the other **16** are in the No catalyst section. The cohorts carry **one** sourced driver each - the AI-spending rout for Taiwan's hardware chain, the political-risk bank rout for Greece, the European bank and weak-data sell-off for the continent - not one company event per row.


### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:APA` | APA Group | **-8.00%** | 10.58 AUD | 12.73m | $9.87B | NASDAQ | **An A$1.1bn discounted placement is the whole story**: APA Group closed A$10.58, -8.00%, after the gas pipeline operator completed an institutional placement of about A$1.1-1.2bn at a 7.8% discount to fund a push into power generation; the shares fell into oversold as the raise completed (Reuters, IBTimes and AlphAI's report of the completion, 15 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:3350` | Metaplanet Inc. | **-6.82%** | 123 JPY | 11.10m | $1.11B | ADR | **A bitcoin-treasury unwind**: Metaplanet closed yen123, -6.82%, after it dropped its 100,000-BTC target, said it may sell up to 15% (about 6,600 BTC, roughly $400m) of its holdings, and was seen sending at least 5,000 BTC to Coinbase Prime after an MSCI removal - with the Tokyo market itself sold on Wall Street's AI worries (Crypto Week/Arkham-based reporting and Coin Bureau, 15 Dec; Reuters/Fidelity on the Nikkei slide, 15 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:4979` | Luxnet Corporation | **-9.91%** | 241 TWD | 9.36m | $1.15B | none | **No company-specific release found - the AI-hardware pullback**: Luxnet fell 9.91% to NT$241, the biggest decliner of the session, as the AI-spending concerns that hit TSMC and the whole electronics chain spread through the optical and AI-hardware names (Focus Taiwan/CNA's 15 Dec close report) |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **-8.99%** | 167 TWD | 44.93m | $6.84B | none | **No company-specific release found - the PCB complex was the hardest hit**: Compeq fell 8.99% to NT$167, with the PCB groups (Nan Ya PCB, Kinsus, Compeq and Unimicron among them) named as the worst-hit sector of the session after Goldman Sachs refuted the mSAP pricing rumours that had supported them (FTNN's 15 Dec close report; Gate News on the mSAP pricing refutation, 15 Dec) |
| `TWSE:5469` | HannStar Board Corp. | **-8.72%** | 62.8 TWD | 2.13m | $1.01B | none | **No company-specific release found - the PCB complex was the hardest hit**: HannStar fell 8.72% to NT$62.80, in the same PCB rout that took Compeq, Unimicron, Zhen Ding, Kinsus and Nan Ya PCB down after Goldman Sachs refuted the mSAP pricing rumours (Gate News, 15 Dec) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **-7.44%** | 186.5 TWD | 81.97m | $48.31B | none | **The petrochemical complex was hit again by the oil picture**: Nan Ya Plastics fell 7.44% to NT$186.50, the worst of the session's large petrochemical names, even as crude recovered slightly overnight - the electronics sell-off spread to non-tech stocks and dragged the index (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **-6.94%** | 389 TWD | 39.96m | $6.66B | none | **No company-specific release found - the PCB complex was the hardest hit**: Kinsus fell 6.94% to NT$389, named in the mSAP-pricing refutation sell-off alongside Zhen Ding, Nan Ya PCB and Unimicron (Gate News, 15 Dec) |
| `TWSE:3037` | Unimicron Technology Corp. | **-6.78%** | 564 TWD | 27.15m | $29.52B | none | **No company-specific release found - the PCB complex was the hardest hit**: Unimicron fell 6.78% to NT$564, named in the mSAP-pricing refutation sell-off alongside Zhen Ding, Kinsus and Nan Ya PCB (Gate News, 15 Dec; Yahoo's 15 Dec close agrees at NT$564, -6.78%) |
| `TWSE:3665` | BizLink Holding Inc. | **-6.46%** | 1230 TWD | 2.79m | $7.93B | none | **No company-specific release found - the AI-hardware pullback**: BizLink fell 6.46% to NT$1,230 in the connectors and AI-hardware complex that took the session's electronics lower (Focus Taiwan/CNA's 15 Dec close report) |
| `TPEX:3131` | Grand Process Technology Corporation | **-6.40%** | 1170 TWD | 356k | $1.12B | none | **No company-specific release found - the AI-hardware pullback**: Grand Process fell 6.40% to NT$1,170, with the semiconductor-equipment and AI-hardware names sold on the export-control and AI-spending concerns that drove the session (BriefAsia's 15 Dec export-control piece; Focus Taiwan/CNA, 15 Dec) |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-6.30%** | 483.5 TWD | 20.77m | $10.08B | none | **No company-specific release found - the PCB complex was the hardest hit**: Nan Ya Printed Circuit Board fell 6.30% to NT$483.50, one of the names the mSAP-pricing refutation hit (Gate News, 15 Dec) |
| `TPEX:3680` | Gudeng Precision Industrial Co., Ltd. | **-5.97%** | 346.5 TWD | 897k | $1.07B | none | **No company-specific release found - the AI-hardware pullback**: Gudeng Precision fell 5.97% to NT$346.50 with the equipment and AI-hardware complex (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **-5.93%** | 269.5 TWD | 27.34m | $9.82B | none | **No company-specific release found - the PCB complex was the hardest hit**: Zhen Ding fell 5.93% to NT$269.50, the name the Goldman Sachs mSAP-pricing refutation was about (Gate News, 15 Dec) |
| `TPEX:6223` | MPI Corporation | **-5.73%** | 3700 TWD | 990k | $11.63B | none | **No company-specific release found - the PCB complex was the hardest hit**: MPI fell 5.73% to NT$3,700 in the same mSAP-pricing rout (Gate News, 15 Dec) |
| `TPEX:3260` | ADATA Technology Co., Ltd. | **+5.59%** | 264.5 TWD | 4.93m | $2.69B | none | **The one name in the complex that went the other way - memory held up**: ADATA rose 5.59% to NT$264.50, with the memory names the day's outlier against the AI-hardware sell-off (News.gg's 15 Dec Taiwan close tape) |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **-5.58%** | 1100 TWD | 3.09m | $3.30B | none | **No company-specific release found - the AI-hardware pullback**: Kaori Heat Treatment fell 5.58% to NT$1,100 with the server-thermal and AI-hardware names (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **-5.57%** | 2205 TWD | 3.08m | $27.84B | none | **No company-specific release found - the AI-hardware pullback**: Asia Vital Components fell 5.57% to NT$2,205, part of the connector and AI-hardware complex that sold with the export-control worries (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:2466` | Cosmo Electronics Corporation | **+5.48%** | 404 TWD | 4.65m | $2.01B | none | **The AI-server assemblers bucked the rout**: Cosmo Electronics rose 5.48% to NT$404, holding up against the AI-hardware sell-off as the server assemblers took their playbook global (Yahoo's 15 Dec close agrees at NT$404, +5.48%; TVBS World's 15 Dec server-assembly piece) |
| `TPEX:3529` | eMemory Technology, Inc. | **-5.44%** | 3215 TWD | 776k | $7.52B | none | **No company-specific release found - the AI-hardware pullback**: eMemory fell 5.44% to NT$3,215, in the IC-design and AI-hardware complex (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **-5.38%** | 211 TWD | 3.29m | $1.02B | none | **No company-specific release found - the AI-hardware pullback**: Topoint fell 5.38% to NT$211 with the optical and AI-hardware names (Focus Taiwan/CNA, 15 Dec) |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **-5.32%** | 765 TWD | 3.16m | $2.23B | none | **No company-specific release found - the AI-hardware pullback**: AURAS Technology fell 5.32% to NT$765, in the thermal and AI-hardware complex (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:6442` | EZconn Corp. | **-5.06%** | 826 TWD | 1.42m | $2.07B | none | **No company-specific release found - the AI-hardware pullback**: EZconn fell 5.06% to NT$826 with the connector and AI-hardware names (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:2360` | Chroma Ate Inc. | **-5.05%** | 941 TWD | 3.45m | $12.69B | none | **No company-specific release found - the AI-hardware pullback**: Chroma Ate fell 5.05% to NT$941, in the test-equipment and AI-hardware complex (Focus Taiwan/CNA, 15 Dec) |
| `TWSE:2449` | King Yuan Electronics Co., Ltd. | **-5.03%** | 151 TWD | 13.31m | $6.17B | none | **No company-specific release found - the AI-hardware pullback**: King Yuan Electronics fell 5.03% to NT$151 with the passive-component and AI-hardware names (Focus Taiwan/CNA, 15 Dec) |
| `TPEX:8299` | Phison Electronics Corp. | **-5.02%** | 1420 TWD | 2.84m | $10.01B | none | **No company-specific release found - the AI-hardware pullback**: Phison Electronics fell 5.02% to NT$1,420, in the storage and AI-hardware complex (Focus Taiwan/CNA, 15 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:GMIN` | G Mining Ventures Corp | **-5.78%** | 44.85 CAD | 1.44m | $9.77B | OTC | **No company-specific release found - the mining complex weighed on the TSX**: G Mining Ventures fell 5.78% to C$44.85 as the TSX closed lower with mining names leading the weakness, offset by lower oil at a four-month low and a rally in precious metals (Reuters/MarketScreener's 'TSX falls as mining stocks weigh' and the Canadian Press, 15 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:HEI` | Heidelberg Materials AG | **-7.12%** | 169.05 EUR | 926k | $34.34B | ADR | **No company-specific release found - the DAX's biggest loser in a pre-year-end, bank-led risk-off**: Heidelberg Materials fell 7.12% to EUR169.05, leading the DAX lower alongside Zalando (-4.60%) and Adidas (-3.09%) as investors stayed cautious ahead of the ECB's rate decision and the year end, with JP Morgan maintaining a Buy on the name the same morning (TradingEconomics' DAX close report and MarketScreener's 'Frankfurt stocks close: DAX falls, investors cautious ahead of year-end', 15 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:ABVX` | Abivax SA | **+11.16%** | 74.2 EUR | 255k | $6.27B | ADR | **Results plus a filing on track**: Abivax rose 11.16% to EUR74.20, the strongest gainer in the SBF 120, after its third-quarter accounts and the news that its ulcerative-colitis filing stays on track, with the EUR1bn cash pile highlighted (ideal-investisseur's 15 Dec report; TIKR, 15 Dec) |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **+12.63%** | 11.5 EUR | 941k | $2.97B | ADR | **A UK government contract**: IQM Quantum Computers rose 12.63% to EUR11.50 after securing a GBP14m UK quantum computing contract and a plan to build an Edinburgh R&D hub (Yahoo Finance's 15 Dec release; the NASDAQ line closed at $12.30, +9.33%) |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:FLS` | FLSmidth & Co. A/S | **-6.08%** | 463.6 DKK | 277k | $4.03B | ADR | **An analyst downgrade and a buy-back announcement**: FLSmidth fell 6.08% to DKK463.60 after Barclays cut it to Equal Weight from Overweight with a DKK552 target, on the same day the company announced the conclusion of its share buy-back programme (MarketScreener's 15 Dec analyst-action report and FT.com's announcement listing, 15 Dec) |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ATHEX:OPTIMA` | Optima Bank SA | **-8.69%** | 14.19 EUR | 1.27m | $3.69B | none | **The Greek bank rout**: Optima Bank fell 8.69% to EUR14.19, the sharpest of the day's bank decliners, as wiretapping revelations tied to the recycling-houses scandal pushed New Democracy's polling to 22-23% - below the 25% threshold for the parliamentary seat bonus - and the bank index fell 5.5%, dragging the General Index to 2,376 (bankingnews.gr's 15 Dec piece on the political risk; euro2day's 15 Dec close report; the ATHEX movers table) |
| `ATHEX:ALPHA` | Alpha Bank S.A. | **-7.95%** | 3.807 EUR | 25.54m | $9.82B | ADR | **The Greek bank rout**: Alpha Bank fell 7.95% to EUR3.807 as the wiretapping revelations hit the banks' valuations with New Democracy's polling down to 22-23% and the bank index down 5.5% (bankingnews.gr, 15 Dec; euro2day, 15 Dec; the ATHEX movers table) |
| `ATHEX:ETE` | National Bank of Greece S.A. | **-7.58%** | 14.64 EUR | 9.17m | $15.35B | ADR | **The Greek bank rout**: National Bank of Greece fell 7.58% to EUR14.64 in the bank rout that took the ATHEX bank index down 5.5% and the General Index to 2,376 on political risk (eKathimerini's 15 Dec 'ATHEX: Price drop picks up pace'; bankingnews.gr, 15 Dec) |
| `ATHEX:TPEIR` | Piraeus Bank S.A. | **-5.43%** | 8.6 EUR | 15.96m | $12.06B | ADR | **The Greek bank rout**: Piraeus Bank fell 5.43% to EUR8.60 as political risk hit the banks - with the wiretapping and recycling-houses revelations, New Democracy's polls at 22-23% and business leaders pushing for a post-Mitsotakis coalition (bankingnews.gr's 15 Dec piece; euro2day, 15 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -25% or a +26% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:SVL | Silver Mines Limited | **-76.80%** | 0.029 | 281.90m | $222.03M | below the au cap floor |
| ASX:SIS | Simble Solutions Ltd. | **+50.00%** | 0.003 | 749k | $4.75M | below the au cap floor |
| ASX:HLM | Highland Metals Limited | **+50.00%** | 0.003 | 133k | $1.12M | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:2978 | TSUKURUBA, Inc. | **-24.41%** | 161 | 257k | $15.42M | below the jp cap floor |
| TSE:3179 | Syuppin Co., Ltd. | **-20.79%** | 846 | 1.36m | $120.95M | below the jp cap floor |
| TSE:4260 | Hybrid Technologies Co.,Ltd. | **+19.74%** | 273 | 4.56m | $16.17M | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6639 | Grand Green Energy Corp. | **-22.47%** | 0.69 | 2.63m | $1.55M | below the tw cap floor |
| TPEX:7719 | Carbon-Based Technology, Inc. | **+22.41%** | 39.6 | 562k | $35.21M | below the tw cap floor |
| TPEX:7607 | DuoGenic StemCells Corporation | **+22.35%** | 10.4 | 135k | $9.42M | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:ASEP | ASEP Medical Holdings Inc | **+114.29%** | 0.15 | 126k | $1.65M | below the ca cap floor |
| TSXV:CBA | Champion Bear Resources Ltd. | **+100.00%** | 0.04 | 100k | $1.04M | below the ca cap floor |
| CSE:RHEL | Rhelion Life Sciences Corp. | **+100.00%** | 0.02 | 504k | $4.26M | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **-9.43%** | 0.48 | 204k | $60.62M | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALCRB | Carbios SA | **-19.06%** | 2.25 | 170k | $50.43M | below the eu-fr cap floor |
| EURONEXT:ALLPL | Lepermislibre SA | **-18.94%** | 0.0214 | 360k | $1.11M | below the eu-fr cap floor |
| EURONEXT:ALKAL | Kalray SA | **-11.30%** | 3.61 | 408k | $82.93M | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:ESI | ESI S.p.A. | **-5.28%** | 0.1758 | 627k | $34.63M | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:ELZ | ASTURIANA DE LAMINADOS S.A | **+13.79%** | 0.066 | 176k | $7.99M | below the eu-es cap floor |
| BME:PVA | Pescanova, S.A. | **+6.38%** | 0.2 | 163k | $5.80M | below the eu-es cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+17.39%** | 0.0054 | 4.42m | $1.15M | below the eu-be cap floor |
| EURONEXT:ONTEX | Ontex Group N.V. | **+5.29%** | 1.114 | 464k | $91.87M | below the eu-be cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:IMPERO | Impero A/S | **+18.12%** | 9.45 | 107k | $30.96M | below the eu-dk cap floor |
| OMXCOP:STENO | StenoCare A/S | **+5.12%** | 0.616 | 156k | $3.63M | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:OBM` | Ora Banda Mining Ltd. | **+5.84%** | 1.45 AUD | 10.94m | $1.75B | none |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:4588` | Oncolys BioPharma, Inc. | **-6.76%** | 9110 JPY | 1.38m | $1.79B | none |
| `TSE:2805` | S&B Foods Inc. | **+5.71%** | 7770 JPY | 101k | $1.17B | none |
| `TSE:446A` | Northsand,Inc. | **+5.65%** | 3065 JPY | 1.35m | $1.24B | none |
| `TSE:4506` | Sumitomo Pharma Co.Ltd. | **-5.14%** | 1864 JPY | 3.63m | $5.44B | ADR |
| `TSE:4565` | Nxera Pharma Co., Ltd. | **-5.00%** | 2012 JPY | 1.92m | $1.21B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:3374` | Xintec Inc. | **-6.83%** | 245.5 TWD | 10.68m | $2.16B | none |
| `TWSE:1802` | Taiwan Glass Industry Corp. | **-6.40%** | 54.1 TWD | 188.55m | $5.08B | none |
| `TWSE:8464` | Nien Made Enterprise Co., Ltd. | **-6.14%** | 321 TWD | 478k | $3.03B | none |
| `TWSE:2409` | AUO Corporation | **-5.76%** | 20.45 TWD | 113.77m | $4.92B | ADR |
| `TWSE:2885` | Yuanta Financial Holding Co. Ltd. | **-5.17%** | 55 TWD | 23.68m | $24.31B | none |
| `TWSE:7799` | Heron Neutron Medical Corp. | **-5.15%** | 479 TWD | 915k | $2.44B | none |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXHEX:SENSO` | Sensofusion Oyj | **+6.17%** | 26.14 EUR | 127k | $2.58B | none |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ATHEX:BYLOT` | Ballys Intralot S.A. | **-6.02%** | 0.9365 EUR | 5.70m | $2.00B | none |
| `ATHEX:EYDAP` | Athens Water Supply and Sewerage Company S.A. | **-5.78%** | 11.08 EUR | 157k | $1.34B | none |
| `ATHEX:MOH` | MOTOR OIL (HELLAS) CORINTH REFINERIES S.A. | **-5.36%** | 49.12 EUR | 454k | $6.15B | ADR |

## Method, source health & caveats

### Method

- **Universe** - the TradingView per-country scanner for each region, filtered on the ISSUER's country field (the `filter` key, not `filters`), one complete pull per region, each asserted on the set test (rows == totalCount and unique symbols == totalCount). 16 of 16 regions passed; the America scanner was pulled the same way for the US-listing map and the cross-venue cap check. Type `stock` rows only.
- **Floors** - applied AFTER converting the cap to USD: au and jp $300M, tw, ca and eu-ie $200M, eu-fr/it/es/nl/be/at/fi/dk $100M, eu-pt and eu-gr $50M; au also carries a 100,000 volume gate and eu-de 50,000, applied to company liquidity (the maximum volume across the company's venue rows).
- **FX** - frankfurter.dev (local currency per 1 USD), rate date 2026-12-15; TWD from open.er-api.com/v6/latest/USD (Tue, 15 Dec 2026 00:02:31 +0000). The tables are local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_basic / FX_per_USD).
- **Venue collapse** - the issuer's PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO; eu-de XETR, FWB, LSX, LS, GETTEX, DUS, MUN, SWB, TRADEGATE, HAM, HAN), then a reported cap, then volume. A line whose implied prior close does not reconcile with the prior session's published close within 5% is dropped as a stale venue print and counted in off-official rows.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE using the primary line's currency, and every line of that issuer carries that one USD figure; `cap_source_symbol` records the line the cap came from. A group with no common line is excluded as `issuer_unresolved`, and a carried cap that fails the same-issuer assertion drops the group as `cap_issuer_mismatch`.
- **Venue-official price** - where an exchange's own close was available it was published, with the third-party reading in the row or the index cell; no CSV row carries a `price_conflict` today (every close here is the venue's own print or a single settled feed). The two conflicts of the day are at the index level: the DAX's official close of 25,141.77 against TradingEconomics' CFD reading of 25,133, and the STOXX 600's 634.71 against Reuters' 635.36 - both published in the index table's source cell, neither averaged away.
- **Schema** - 18 columns, unchanged from the previous session: date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict.
- **Files written** - /workspace/international-eod/2026-12-15/ : 16 per-region CSVs, summary.md, _manifest.json, _excluded.json, _carryover.json.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners (16 regions) | POST scanner.tradingview.com/{country}/scan with the country filter | ok | 16 complete pulls, every one passed the set test (rows == totalCount == unique symbols); universe 18,187 rows |
| TradingView America scanner | POST scanner.tradingview.com/america/scan (types stock+dr) | ok | 13,694 rows, 1,658 depositary receipts - the US-listing map and the cross-venue cap second reading |
| FX - Frankfurter | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-15 |
| FX - open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.080403 |
| Index levels - Yahoo chart API | query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=3mo&interval=1d | partial | 16 of 20 symbols resolved; `^TOPX`, `ATHEX.GR`, `^TAIEX` and `^SSEC` returned no data, so the TOPIX and ATHEX levels came from the venue's own close table and the market wire and the TAIEX from Focus Taiwan/CNA. Yahoo's 15 Dec bar carried no close for the Nikkei, the TAIEX and the ASX 200, so those three levels come from Yahoo's quote metadata, cross-checked against Kabutan, Focus Taiwan/CNA, Sharetrader and Samso |
| Session probes (16 regions) | market_session_probe.py --region {region} --date 2026-12-15 | ok | 16 of 16 reported traded=yes - no region was closed, so no region was removed from the artifact |
| Catalyst research | Reuters, Reuters/Fidelity, Focus Taiwan/CNA, TradingEconomics, Gate News, FTNN, Kabutan, Barron's, MarketScreener, MarketWatch, Irish Times, euro2day, eKathimerini, bankingnews.gr, xrimatistirio, sharetrader, Samso, AAP Finance, IDEAL-Investisseur, TIKR, Morningstar, Globe and Mail/Motley Fool Canada, PR Newswire, Coin Bureau and company releases | ok | every published catalyst names its source and its date; no catalyst is published without one |

### Caveats

- **The day's biggest moves are published but sit in no table, because the movers gate is a $1bn market cap.** Macquarie Technology rose 40.00% to A$70.00 on the 15-year A$709.5m Anthropic Sydney data-centre lease (Reuters and the AFR, 15 Dec) on a $830m cap; TECSYS rose 54.01% to C$59.20 after agreeing to be bought by Haveli Investments for C$60.00 per share in cash (PR Newswire and the Canadian Press, 15 Dec) on a $384m cap; Ramsay Generale de Sante fell 23.88% to EUR2.55 after its Australian listing (ideal-investisseur, 15 Dec) on a $397m cap; KME Group fell 14.63% to EUR0.70 after a unit of the group entered a moratorium on talks to extend a EUR466m credit facility (MarketScreener, 15 Dec) on a $122m cap; and Inventiva fell 10.32% to EUR0.643. All five are in their region's CSV and none is in the mover table or the below-gate table, because they clear the region's floor and not the $1bn movers gate.
- **The Greek close and the scanner's change field do not agree exactly, and the official close is published.** The ATHEX General closed at 2,376.99, -80.74 points (-3.29%), on euro2day's 15 Dec close report and the exchange's own movers table, which agree exactly; the general index fell to a six-month low after the bank index dropped 5.5% on the wiretapping and recycling-houses revelations, with New Democracy's polling at 22-23% - below the 25% seat-bonus threshold - and business leaders pushing for a post-Mitsotakis coalition (bankingnews.gr, 15 Dec; eKathimerini, 15 Dec). The published change percentages are the scanner's own fields and they differ from the exchange's movers table by a few tenths on the banks (Alpha Bank: -7.95% published against -7.80% on the exchange's table); the CLOSES agree to the cent (Alpha EUR3.807, Optima EUR14.19, National Bank EUR14.64, Piraeus EUR8.60, Motor Oil EUR49.12, EYDAP EUR11.08).
- **Europe's sell-off had three named inputs, all of them sourced: banks, data and the euro.** The STOXX 600 fell over 1% on bank-sector losses and weak data (Reuters, 15 Dec; Irish Times, 15 Dec), the euro touched its lowest since March 2025, and investors were cautious ahead of the ECB's rate decision and the year end (MarketScreener's 'Frankfurt stocks close: DAX falls, investors cautious ahead of year-end'). The bank damage is visible in the published rows - KBC -4.08%, Erste -3.69%, Unicaja -4.73%, Bank of Ireland -2.75%, AIB -2.02%.
- **The AI trade was the day's axis, and it started in Wall Street overnight.** The Dow fell 786 points and the chip stocks fell sharply, deepening December's fourth-quarter loss (MarketWatch, 15 Dec; Reuters' global markets wrap), and Taiwan followed with the TAIEX down 926.11 points as investors worried about AI-infrastructure spending, AI-start-up financing and tighter US export controls (Focus Taiwan/CNA, 15 Dec). The Taiwan damage was then concentrated in the PCB complex after Goldman Sachs refuted the mSAP pricing rumours (Gate News, 15 Dec), and memory was the one place that held - ADATA rose 5.59% (FTNN and News.gg's 15 Dec close tapes).
- **Two index readings disagree with the published close and are disclosed rather than averaged.** The DAX's official close of 25,141.77 (-0.85%) is the Xetra settlement carried by MarketScreener's index table and Yahoo's daily bar; TradingEconomics' CFD reading of 25,133 (-0.89%) is a third-party quote and is not published. The STOXX 600's 634.71 (-1.16%) is Yahoo's daily bar; Reuters' STXE 600 quote of 635.36 (-1.06%) is not published.
- **70 rows are carry-overs** - instruments that did not trade on 15 December carry their last session's close and change from the scanner. They are disclosed in _carryover.json with each instrument's last trade date, and they are excluded from every movers list.
- **Sector rotation over the liquid subset (volume >= 100,000, median change):** Communications +0.50%; Non-Energy Minerals +0.20%; Technology Services +0.06%; Consumer Services +0.00%; Utilities +0.00%; weakest were Consumer Durables -0.61%; Industrial Services -0.78%; Finance -1.11%; Energy Minerals -1.29%; Electronic Technology -1.50%.
- **16 published movers carry no sourced driver** and are listed in the No catalyst section rather than the mover table, so the mover table is the actionable half of the file - including five of Taiwan's twenty-nine movers, whose business (panels, solar, financials, medical devices) sits outside the AI-hardware complex the day's sources named.
- **The US session is not in this file.** It closed after these international cash closes (Anthropic's ADR +5.67%, IQM's NASDAQ line +9.33%) and belongs to the US EOD routine.


