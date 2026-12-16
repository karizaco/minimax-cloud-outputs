# Cron #05 eod-international-daily - Wednesday, 16 December 2026

**16 international markets | market_cap in USD, prices in the listing currency | 4,203 names published**

## TL;DR

- **Two opposite sessions in Asia and one soft day in Europe**: Taiwan turned a 1,254-point morning plunge into a **+2.12% close at 36,866.52** on its December futures settlement day (715 advancers, 30 limit-ups, the IC-design index +7.51%), while Japan stayed weak - the Nikkei fell 165.10 points to **58,033.11 (-0.28%)** with decliners outnumbering advancers roughly three to one - and **4,203 names** were published across the 16 per-region CSVs. Europe fell for a fifth straight session: the **STOXX 600 closed at 629.03 (-0.89%)** on soft euro-zone PMI and an ECB hike expected on Thursday, the **DAX lost 1.27% to 24,823.37** and the **CAC 40 fell 1.37% to 8,012.95**, with defence and luxury the weak spots; Australia slid **1.32% to 8,721.80** and Canada managed **+0.06% to 34,241.10**.
- **The one most consequential move was Taiwan's limit-up AI-hardware wave**: ASPEED +10.00%, Global Unichip +9.99%, Alchip +9.90%, Winbond +9.63% and two dozen more names closed at their limits as the settlement-day short-covering hit the electronics chain - and **the reachable part of it is the US-listed line**: AUO (+9.78%) carries a NASDAQ line and Hon Hai (+2.91%) and Taiwan Semiconductor (+1.00%) both trade on the TSX and in New York. In Europe the consequential name was **First Majestic Silver's $2.6bn all-stock takeover of Endeavour Silver**, which put Endeavour up 16.74% and the acquirer down 10.31% - and both lines are NYSE-listed, as are Celestica (+13.37%), Westpac's ADR (-5.28%) and SoftBank's ADR (+7.23%).
- **The caveat that changes how to read it: the unit convention, and an index that is not the typical name.** `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD, DKK...), so a price column must never be compared across regions without the currency column. The published set is also the large-cap core, not the tape: Taiwan's median was **+1.42% with 553 names up against 199 down** while the TAIEX gained 2.12%, Australia's published median was **-0.31%** against an ASX 200 down 1.32%, and Europe's index moves came from the sectors with the weight, not from the typical name. The movers table is gated too: a name needs $1bn of market cap and 100,000 shares of volume, so the day's biggest moves outside that gate are published in the CSVs and in the Below-the-gate section.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1538 | 1538 | 293 | $300M + vol >= 100,000 | 4 | 1224 | 16 | 1 | 0 | 0 | 0 |
| jp | 3 | 3903 | 3874 | 1369 | $300M | 3 | 2501 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2348 | 2348 | 799 | $200M | 56 | 1493 | 0 | 0 | 0 | 2 | 0 |
| ca | 3 | 4224 | 2668 | 581 | $200M | 55 | 1888 | 0 | 144 | 0 | 15 | 0 |
| eu-de | 1 | 4263 | 716 | 116 | $300M + vol >= 50,000 | 6 | 414 | 180 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 543 | 543 | 258 | $100M | 1 | 284 | 0 | 0 | 0 | 6 | 0 |
| eu-it | 1 | 374 | 374 | 174 | $100M | 2 | 198 | 0 | 0 | 0 | 6 | 0 |
| eu-es | 1 | 228 | 228 | 131 | $100M | 22 | 75 | 0 | 0 | 0 | 18 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 1 | 0 |
| eu-be | 1 | 103 | 103 | 74 | $100M | 1 | 28 | 0 | 0 | 0 | 1 | 0 |
| eu-at | 1 | 65 | 65 | 52 | $100M | 0 | 13 | 0 | 0 | 0 | 2 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 2 | 0 |
| eu-ie | 1 | 18 | 18 | 15 | $200M | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 103 | $100M | 3 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 132 | 132 | 82 | $50M | 0 | 50 | 0 | 0 | 0 | 3 | 0 |
| **total** | | 18170 | 13038 | **4203** | | 154 | 8339 | 196 | 146 | 0 | 57 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,203** against 4,197 on 15 December (+0.1%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **57 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| tw | TAIEX | 36,866.52 | +2.12% | 2026-12-16 | Focus Taiwan/CNA's 16 Dec close (36,866.52, +764.46 points, +2.12%, range 34,847.88-36,937.41) and Taipei Ticker's wrap agree; the quote vendor's -0.44% reading is computed against a two-day-old previous close and is not published |
| eu-gr | ATHEX General | 2,400.93 | +1.01% | 2026-12-16 | euro2day's 16 Dec ATHEX report (closed 2,400.93, +1.01%; intraday high 2,425.03); PDMA/Bloomberg's market report reads 2,406.21 (+1.23%) - the exchange-close reading is published and the delta disclosed |
| eu-dk | OMX Copenhagen 20 | 1,631.43 | +0.39% | 2026-12-16 | the quote vendor's 16 Dec settle for ^OMXC20 (1,631.43, +0.39%, previous close 1,625.08); Nasdaq OMX's own page reads 1,645.41 (+1.25%) at its own cut-off |
| ca | S&P/TSX Composite | 34,241.10 | +0.06% | 2026-12-16 | the quote vendor's settled reading (34,241.10, stamped 16:20 ET, day range 33,899.40-34,316.52); Desjardins' late-session reading was 34,298.17 (+0.23%) and TradingEconomics' CFD reading 34,066 (-0.45%) - Reuters' morning report had the index lower on weak metals |
| jp | Nikkei 225 | 58,033.11 | -0.28% | 2026-12-16 | Yahoo's 16 Dec quote for ^N225 (58,033.11, -165.10 points, previous close 58,198.21) and Kabutan's Tokyo close report agree |
| eu-nl | AEX | 1,084.22 | -0.29% | 2026-12-16 | Yahoo's 16 Dec quote for ^AEX (1,084.22, previous close 1,087.40) |
| eu-be | BEL 20 | 6,018.08 | -0.45% | 2026-12-16 | Yahoo's 16 Dec quote for ^BFX (6,018.08, previous close 6,045.54) |
| eu-at | ATX | 6,041.87 | -0.67% | 2026-12-16 | Yahoo's 16 Dec quote for ^ATX (6,041.87, previous close 6,082.52) |
| eu-pt | PSI 20 | 9,340.78 | -0.78% | 2026-12-16 | MarketWatch's and Barron's 16 Dec PSI 20 quote (9,340.78, -73.29, previous close 9,414.07) |
| eu-fi | OMX Helsinki 25 | 5,980.19 | -0.83% | 2026-12-16 | Yahoo's 16 Dec quote for ^OMXH25 (5,980.19, previous close 6,030.43); Nasdaq OMX's own history page reads 6,015 at its own cut-off |
| eu-it | FTSE MIB | 48,261.02 | -0.87% | 2026-12-16 | MarketScreener's Milan close article (48,261.02, -0.87%) and the quote vendor agree exactly |
| eu* | STOXX Europe 600 | 629.03 | -0.89% | 2026-12-16 | Reuters' European close report (STOXX 600 629.03, -0.9%, a three-week low and a fifth straight session down) and Yahoo's 16 Dec quote (previous close 634.71) agree |
| jp* | TOPIX | 3,748.34 | -0.99% | 2026-12-16 | Kabutan's 16 Dec close report (TOPIX 3,748.34, -0.99%); Yahoo carries no TOPIX symbol, so the wire reading is the close of record |
| eu-es | IBEX 35 | 18,643.80 | -1.24% | 2026-12-16 | Yahoo's 16 Dec quote for ^IBEX (18,643.80, previous close 18,878.30) and Singular Bank's note of a fifth consecutive session of declines (-1.2%) agree |
| eu-de | DAX | 24,823.37 | -1.27% | 2026-12-16 | MarketScreener's Xetra close article (24,823.37, -1.27%), which the quote vendor and CNBC both confirm exactly |
| eu-ie | ISEQ All Share | 14,190.08 | -1.27% | 2026-12-16 | Davy Select's 16 Dec ISEQ quote (14,190.08, -182.84, 16:40 local); Yahoo's reading was 14,210.95 |
| au | S&P/ASX 200 | 8,721.80 | -1.32% | 2026-12-16 | MarketWatch's XJO quote (8,721.8, -116.5, -1.32%, Dec 16 4:10 p.m. AEDT) and Samso's ASX close report agree exactly; Reuters' 8,726.80 (-1.3%) was a mid-session reading |
| eu-fr | CAC 40 | 8,012.95 | -1.37% | 2026-12-16 | Yahoo's 16 Dec daily bar for ^FCHI (8,012.95, -1.37% from 8,124.02), the same basis as the prior session's published close; MarketScreener's Euronext table reads 8,030.41 (-1.15%) - the archive's basis is kept and the delta disclosed |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only, and the table is sorted by percentage change, highest first. Three of the closes carry a disclosed divergence between the exchange-linked reading and a third-party one (CAC 40, ATHEX General, TSX Composite); in each case the reading on the archive's own basis is published and the alternative is named in the source cell rather than averaged away.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 293 | -0.31% | 114 / 157 / 22 | -15.14% | +12.50% |
| jp | 1369 | -0.95% | 320 / 1016 / 33 | -14.35% | +17.74% |
| tw | 799 | +1.42% | 553 / 199 / 47 | -10.00% | +10.00% |
| ca | 581 | -0.20% | 209 / 330 / 42 | -10.31% | +16.74% |
| eu-de | 116 | -0.94% | 31 / 83 / 2 | -6.71% | +13.72% |
| eu-fr | 258 | -0.83% | 54 / 179 / 25 | -11.61% | +7.86% |
| eu-it | 174 | -0.69% | 42 / 117 / 15 | -14.89% | +3.90% |
| eu-es | 131 | -0.81% | 19 / 81 / 31 | -6.43% | +4.84% |
| eu-nl | 55 | -0.68% | 20 / 35 / 0 | -3.75% | +4.63% |
| eu-be | 74 | -0.41% | 20 / 46 / 8 | -7.47% | +15.94% |
| eu-at | 52 | -0.42% | 16 / 29 / 7 | -3.23% | +3.12% |
| eu-pt | 26 | -0.78% | 8 / 15 / 3 | -1.45% | +3.83% |
| eu-ie | 15 | +0.00% | 5 / 7 / 3 | -2.11% | +1.57% |
| eu-fi | 103 | -0.81% | 25 / 72 / 6 | -4.83% | +5.38% |
| eu-dk | 75 | -0.30% | 30 / 42 / 3 | -3.92% | +5.01% |
| eu-gr | 82 | +0.50% | 47 / 22 / 13 | -3.24% | +7.69% |

**The index move and the typical name disagree, in both directions.** Taiwan's published median was +1.42% - 553 names up against 199 down - against a TAIEX up 2.12%, and the exchange's own tally was 715 advancers against 281 decliners; Australia's median was -0.31% with 114 up against 157 down while the ASX 200 fell 1.32%, because the index is a financial-weight index and Westpac's bad-debt warning dragged the banks (financials -2.96%). Japan's median was -0.95% against a Nikkei down 0.28%, and Europe's index moves came from the sectors with the weight - defence and luxury - rather than from the typical name.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a driver of its own it goes to the No catalyst section. Of the **101** names that cleared the gate, **81** carry a sourced driver and are published below; the other **20** are in the No catalyst section. The Taiwan cohort carries **one** sourced driver each - the settlement-day reversal in the electronics chain - not one company event per row.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:VEA` | Viva Energy Group Ltd. | **-15.14%** | 2.13 AUD | 27.04m | $2.65B | none | **A November refining-margin warning is the whole story**: Viva Energy fell 15.14% to A$2.13, its lowest close since early July, after it reported a November refining margin at Geelong of less than half what the market expected (Samso's ASX close report, 16 Dec; Reuters on the refinery warning, 16 Dec) |
| `ASX:ALD` | Ampol Limited | **-8.23%** | 32.33 AUD | 3.71m | $5.37B | none | **The oil-and-refining slide**: Ampol fell 8.23% to A$32.33 as crude slid on worries over global growth and fuel demand, leaving the ASX energy sector on its seventh straight session of losses (Reuters' ASX report, 16 Dec) |
| `ASX:PLS` | PLS Group Limited | **+8.13%** | 2.66 AUD | 37.75m | $5.08B | OTC | **The lithium bid**: PLS rose 8.13% to A$2.66 on A$100.1m of turnover as the lithium producers led the ASX (materials closed up 0.36% while the index fell 1.32%); battery-grade lithium carbonate closed at $13,184/t on 16 Dec against $12,969/t on 15 Dec (Samso's ASX close report, 16 Dec; meltvalue's daily lithium price, 16 Dec) |
| `ASX:LTR` | Liontown Limited | **+7.62%** | 0.565 AUD | 49.26m | $1.07B | OTC | **The lithium bid**: Liontown rose 7.62% to A$0.565 with the Pilbara lithium producers bid, as battery-grade lithium carbonate went to $13,184/t (Samso's ASX close report, 16 Dec; meltvalue, 16 Dec) |
| `ASX:PNI` | Pinnacle Investment Management Group Limited | **-6.14%** | 13.45 AUD | 1.18m | $2.12B | none | **The financials' slide**: Pinnacle Investment Management fell 6.14% to A$13.45 with financials down 2.96% as Westpac's bad-debt warning hit the banks at a two-month low (Reuters, 16 Dec; Samso's ASX close report, 16 Dec) |
| `ASX:IGO` | IGO Limited | **+5.56%** | 4.94 AUD | 6.18m | $2.26B | OTC | **The lithium bid**: IGO rose 5.56% to A$4.94 with the lithium producers leading the materials sector's 0.36% gain while the ASX 200 fell 1.32% (Samso's ASX close report, 16 Dec) |
| `ASX:MI6` | Minerals 260 Limited | **+5.37%** | 0.785 AUD | 5.92m | $1.22B | OTC | **No company-specific release found - the lithium bid**: Minerals 260 rose 5.37% to A$0.785 with the lithium complex, and no ASX announcement had been made since 4:00pm AEDT on Tuesday (Samso's ASX close report, 16 Dec) |
| `ASX:WBC` | Westpac Banking Corporation | **-5.28%** | 32.86 AUD | 8.59m | $75.85B | ADR | **Westpac's bad-debt warning is the story**: Westpac fell 5.28% to A$32.86, its lowest close since July 2025, after warning of higher bad-debt charges as mortgage stress deepened; financials were the worst ASX sector at -2.96% and the banks hit a two-month low (Reuters, 16 Dec; Samso's ASX close report, 16 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:6324` | Harmonic Drive Systems Inc. | **+14.85%** | 5413 JPY | 3.79m | $2.80B | OTC | **The afternoon dip-buying in the AI and hardware complex**: Harmonic Drive Systems rose 14.85% to yen5,413 as the robot and hardware names were bought back after the morning's AI rout (Kabutan's Tokyo close report, 16 Dec) |
| `TSE:6753` | Sharp Corporation | **+7.91%** | 450 JPY | 7.85m | $1.67B | OTC | **The AI-hardware rebound**: Sharp rose 7.91% to yen450 in the afternoon buying that lifted the AI and semiconductor names and pared the Nikkei's losses to 165.10 points (Kabutan's Tokyo close report, 16 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **+7.23%** | 3766 JPY | 133.86m | $123.75B | ADR | **SoftBank led the AI rebound**: SoftBank Group rose 7.23% to yen3,766 as futures buying pushed the Nikkei briefly into positive territory and the AI names led the afternoon dip-buying - although decliners still outnumbered advancers roughly three to one outside the large-cap AI and semiconductor names (Kabutan's Tokyo close report, 16 Dec) |
| `TSE:6268` | Nabtesco Corporation | **+6.25%** | 3980 JPY | 2.12m | $2.63B | ADR | **The AI-and-hardware rebound**: Nabtesco rose 6.25% to yen3,980 in the afternoon buying in the AI, robotics and semiconductor complex (Kabutan's Tokyo close report, 16 Dec) |
| `TSE:6479` | MinebeaMitsumi Inc. | **+5.41%** | 3216 JPY | 6.83m | $7.63B | ADR | **The AI-and-hardware rebound**: MinebeaMitsumi rose 5.41% to yen3,216 with the electronic-components names bought back after the morning's risk-off (Kabutan's Tokyo close report, 16 Dec) |
| `TSE:6525` | Kokusai Electric Corporation | **+5.25%** | 5016 JPY | 12.30m | $6.99B | OTC | **The AI-and-hardware rebound**: Kokusai Electric rose 5.25% to yen5,016 with the semiconductor-equipment names in the afternoon recovery (Kabutan's Tokyo close report, 16 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:5274` | ASPEED Technology, Inc. | **+10.00%** | 11660 TWD | 538k | $13.29B | none | **Limit-up in the IC-design complex**: ASPEED closed limit-up at NT$11,660 (+10.00%) as Taiwan's settlement-day V-turn lifted the TIP Taiwan IC Design index 7.51% - ASPEED was one of three limit-up names named in the session report, with Global Unichip and Alchip (Taipei Ticker's Taiwan wrap, 16 Dec; Storm Media via Taipei Ticker) |
| `TWSE:3443` | Global Unichip Corp. | **+9.99%** | 6605 TWD | 3.64m | $24.30B | none | **Limit-up in the IC-design complex**: Global Unichip closed limit-up at NT$6,605 (+9.99%), one of the three limit-up IC-design names named in the session report as the TIP Taiwan IC Design index rose 7.51% (Taipei Ticker's Taiwan wrap, 16 Dec; Storm Media via Taipei Ticker) |
| `TWSE:8926` | Taiwan Cogeneration Corporation | **+9.96%** | 51.9 TWD | 14.24m | $1.18B | none | **No company-specific release found - the settlement-day electronics rebound**: Taiwan Cogeneration Corporation rose +9.96% to 51.9 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:1519` | Fortune Electric Co., Ltd. | **+9.94%** | 531 TWD | 2.43m | $5.07B | none | **No company-specific release found - the settlement-day electronics rebound**: Fortune Electric Co., Ltd. rose +9.94% to 531 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6213` | ITEQ Corporation | **+9.93%** | 470.5 TWD | 4.82m | $4.70B | none | **No company-specific release found - the settlement-day electronics rebound**: ITEQ Corporation rose +9.93% to 470.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6285` | WNC Corporation | **+9.93%** | 232.5 TWD | 33.22m | $3.09B | none | **No company-specific release found - the settlement-day electronics rebound**: WNC Corporation rose +9.93% to 232.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:5483` | Sino-American Silicon Products Inc. | **+9.92%** | 144 TWD | 5.80m | $2.54B | none | **No company-specific release found - the settlement-day electronics rebound**: Sino-American Silicon Products Inc. rose +9.92% to 144 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3036` | WT Microelectronics Co., Ltd. | **+9.91%** | 177.5 TWD | 16.02m | $6.55B | none | **No company-specific release found - the settlement-day electronics rebound**: WT Microelectronics Co., Ltd. rose +9.91% to 177.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3661` | Alchip Technologies Ltd. | **+9.90%** | 4495 TWD | 6.90m | $10.62B | none | **Limit-up in the IC-design complex**: Alchip Technologies closed limit-up at NT$4,495 (+9.90%), one of the three limit-up IC-design names named in the session report as the TIP Taiwan IC Design index rose 7.51% (Taipei Ticker's Taiwan wrap, 16 Dec; Storm Media via Taipei Ticker) |
| `TWSE:7769` | Hon. Precision, Inc. | **+9.86%** | 2840 TWD | 1.40m | $14.04B | none | **No company-specific release found - the settlement-day electronics rebound**: Hon. Precision, Inc. rose +9.86% to 2840 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:8299` | Phison Electronics Corp. | **+9.86%** | 1560 TWD | 4.93m | $9.49B | none | **No company-specific release found - the settlement-day electronics rebound**: Phison Electronics Corp. rose +9.86% to 1560 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6669` | Wiwynn Corporation | **+9.85%** | 1505 TWD | 6.52m | $24.16B | none | **No company-specific release found - the settlement-day electronics rebound**: Wiwynn Corporation rose +9.85% to 1505 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:3260` | ADATA Technology Co., Ltd. | **+9.83%** | 290.5 TWD | 20.71m | $2.84B | none | **No company-specific release found - the settlement-day electronics rebound**: ADATA Technology Co., Ltd. rose +9.83% to 290.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3006` | Elite Semiconductor Microelectronics Technology Inc. | **+9.82%** | 184.5 TWD | 12.11m | $1.44B | none | **No company-specific release found - the settlement-day electronics rebound**: Elite Semiconductor Microelectronics Technology Inc. rose +9.82% to 184.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2451` | Transcend Information, Inc. | **+9.82%** | 240.5 TWD | 6.43m | $2.85B | none | **No company-specific release found - the settlement-day electronics rebound**: Transcend Information, Inc. rose +9.82% to 240.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:5269` | Asmedia Technology Inc. | **+9.81%** | 1175 TWD | 578k | $2.40B | none | **No company-specific release found - the settlement-day electronics rebound**: Asmedia Technology Inc. rose +9.81% to 1175 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3035` | Faraday Technology Corp. | **+9.79%** | 185 TWD | 19.09m | $1.33B | none | **No company-specific release found - the settlement-day electronics rebound**: Faraday Technology Corp. rose +9.79% to 185 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3533` | Lotes Co., Ltd | **+9.79%** | 1570 TWD | 2.00m | $4.86B | none | **No company-specific release found - the settlement-day electronics rebound**: Lotes Co., Ltd rose +9.79% to 1570 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2409` | AUO Corporation | **+9.78%** | 22.45 TWD | 202.46m | $4.63B | ADR | **The display complex rebounded**: AUO rose 9.78% to NT$22.45 with the optoelectronics and electronics-distribution groups, both up more than 4.5%, as the settlement-day V-turn lifted the tape (Taipei Ticker's Taiwan wrap, 16 Dec) |
| `TPEX:3264` | Ardentec Corporation | **+9.71%** | 152.5 TWD | 8.71m | $1.99B | none | **No company-specific release found - the settlement-day electronics rebound**: Ardentec Corporation rose +9.71% to 152.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2344` | Winbond Electronics Corp. | **+9.63%** | 102.5 TWD | 89.97m | $13.33B | none | **Memory bounced from deep losses**: Winbond Electronics closed limit-up at NT$102.50 (+9.63%) as the memory complex bounced back from its deep losses in the settlement-day reversal (Taipei Ticker's Taiwan wrap, 16 Dec) |
| `TWSE:4919` | Nuvoton Technology Corporation | **+9.61%** | 101.5 TWD | 8.79m | $1.26B | none | **No company-specific release found - the settlement-day electronics rebound**: Nuvoton Technology Corporation rose +9.61% to 101.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:3529` | eMemory Technology, Inc. | **+9.49%** | 3520 TWD | 1.17m | $7.10B | none | **No company-specific release found - the settlement-day electronics rebound**: eMemory Technology, Inc. rose +9.49% to 3520 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3481` | Innolux Corp. | **+8.78%** | 31.6 TWD | 133.12m | $7.04B | none | **The display complex rebounded**: Innolux rose 8.78% to NT$31.60 with the optoelectronics group, up more than 4.5%, in the settlement-day recovery (Taipei Ticker's Taiwan wrap, 16 Dec) |
| `TWSE:2376` | Gigabyte Technology Co., Ltd. | **+8.58%** | 221.5 TWD | 14.71m | $4.42B | none | **No company-specific release found - the settlement-day electronics rebound**: Gigabyte Technology Co., Ltd. rose +8.58% to 221.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:6147` | Chipbond Technology Corporation | **+8.37%** | 129.5 TWD | 20.07m | $2.69B | none | **No company-specific release found - the settlement-day electronics rebound**: Chipbond Technology Corporation rose +8.37% to 129.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+8.25%** | 512 TWD | 8.12m | $7.51B | none | **No company-specific release found - the settlement-day electronics rebound**: GlobalWafers Co., Ltd. rose +8.25% to 512 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6526` | Airoha Technology Corp. | **+7.98%** | 758 TWD | 3.05m | $3.55B | none | **No company-specific release found - the settlement-day electronics rebound**: Airoha Technology Corp. rose +7.98% to 758 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6415` | Silergy Corp. | **+7.85%** | 309 TWD | 3.11m | $3.37B | none | **No company-specific release found - the settlement-day electronics rebound**: Silergy Corp. rose +7.85% to 309 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3715` | Dynamic Holding Co Ltd | **+7.77%** | 159.5 TWD | 39.98m | $1.27B | none | **No company-specific release found - the settlement-day electronics rebound**: Dynamic Holding Co Ltd rose +7.77% to 159.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2408` | Nanya Technology Corporation | **+7.72%** | 300 TWD | 65.84m | $28.96B | none | **Memory bounced from deep losses**: Nanya Technology rose 7.72% to NT$300 as the memory complex rebounded, briefly hitting its limit intraday, from its deep losses in the settlement-day reversal (Taipei Ticker's Taiwan wrap, 16 Dec) |
| `TWSE:2337` | Macronix International Co., Ltd. | **+7.42%** | 60.8 TWD | 44.43m | $3.37B | none | **No company-specific release found - the settlement-day electronics rebound**: Macronix International Co., Ltd. rose +7.42% to 60.8 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2345` | Accton Technology Corp. | **+7.26%** | 1700 TWD | 6.83m | $27.11B | none | **No company-specific release found - the settlement-day electronics rebound**: Accton Technology Corp. rose +7.26% to 1700 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **+7.03%** | 2360 TWD | 4.57m | $26.26B | none | **No company-specific release found - the settlement-day electronics rebound**: Asia Vital Components Co., Ltd. rose +7.03% to 2360 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6770` | Powerchip Semiconductor Manufacturing Corp. | **+7.01%** | 47.3 TWD | 82.35m | $6.30B | none | **No company-specific release found - the settlement-day electronics rebound**: Powerchip Semiconductor Manufacturing Corp. rose +7.01% to 47.3 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6257` | Sigurd Microelectronics Corp. | **+6.77%** | 134 TWD | 8.85m | $1.83B | none | **No company-specific release found - the settlement-day electronics rebound**: Sigurd Microelectronics Corp. rose +6.77% to 134 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:5289` | Innodisk Corp. | **+6.57%** | 730 TWD | 2.05m | $2.03B | none | **No company-specific release found - the settlement-day electronics rebound**: Innodisk Corp. rose +6.57% to 730 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6789` | VisEra Technologies Co., Ltd. | **+6.44%** | 297.5 TWD | 1.26m | $2.69B | none | **No company-specific release found - the settlement-day electronics rebound**: VisEra Technologies Co., Ltd. rose +6.44% to 297.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2049` | HIWIN Technologies Corp. | **+6.39%** | 291.5 TWD | 4.70m | $2.93B | none | **No company-specific release found - the settlement-day electronics rebound**: HIWIN Technologies Corp. rose +6.39% to 291.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2379` | Realtek Semiconductor Corp | **+6.36%** | 669 TWD | 6.35m | $9.79B | none | **No company-specific release found - the settlement-day electronics rebound**: Realtek Semiconductor Corp rose +6.36% to 669 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2383` | Elite Material Co., Ltd. | **+6.34%** | 3775 TWD | 6.03m | $38.41B | none | **No company-specific release found - the settlement-day electronics rebound**: Elite Material Co., Ltd. rose +6.34% to 3775 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **+6.29%** | 253.5 TWD | 11.96m | $1.76B | none | **No company-specific release found - the settlement-day electronics rebound**: CO-TECH DEVELOPMENT CORP. rose +6.29% to 253.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:3105` | Win Semiconductors Corp. | **+6.19%** | 532 TWD | 46.86m | $6.39B | none | **No company-specific release found - the settlement-day electronics rebound**: Win Semiconductors Corp. rose +6.19% to 532 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2464` | Mirle Automation Corp. | **+6.13%** | 164.5 TWD | 22.02m | $1.07B | none | **No company-specific release found - the settlement-day electronics rebound**: Mirle Automation Corp. rose +6.13% to 164.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6531` | AP Memory Technology Corp. | **+6.10%** | 435 TWD | 4.58m | $2.20B | none | **No company-specific release found - the settlement-day electronics rebound**: AP Memory Technology Corp. rose +6.10% to 435 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6139` | L&K Engineering Co. Ltd. | **+6.07%** | 542 TWD | 1.81m | $3.63B | none | **No company-specific release found - the settlement-day electronics rebound**: L&K Engineering Co. Ltd. rose +6.07% to 542 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2353` | Acer Incorporated | **+5.99%** | 28.3 TWD | 17.47m | $2.42B | none | **No company-specific release found - the settlement-day electronics rebound**: Acer Incorporated rose +5.99% to 28.3 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+5.99%** | 1415 TWD | 1.22m | $2.89B | none | **No company-specific release found - the settlement-day electronics rebound**: Syntec Technology Co. Ltd. rose +5.99% to 1415 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3037` | Unimicron Technology Corp. | **+5.85%** | 597 TWD | 45.30m | $27.49B | none | **No company-specific release found - the settlement-day electronics rebound**: Unimicron Technology Corp. rose +5.85% to 597 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3702` | WPG Holding Co Ltd | **+5.72%** | 83.2 TWD | 29.59m | $4.16B | none | **No company-specific release found - the settlement-day electronics rebound**: WPG Holding Co Ltd rose +5.72% to 83.2 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2308` | Delta Electronics, Inc. | **+5.66%** | 971 TWD | 20.97m | $72.08B | none | **No company-specific release found - the settlement-day electronics rebound**: Delta Electronics, Inc. rose +5.66% to 971 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **+5.57%** | 284.5 TWD | 31.35m | $9.22B | none | **No company-specific release found - the settlement-day electronics rebound**: Zhen Ding Technology Holding Limited rose +5.57% to 284.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6781` | Advanced Energy Solution Holding Co., Ltd. | **+5.52%** | 631 TWD | 433k | $1.54B | none | **No company-specific release found - the settlement-day electronics rebound**: Advanced Energy Solution Holding Co., Ltd. rose +5.52% to 631 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:2377` | Micro-Star International Co., Ltd. | **+5.26%** | 120 TWD | 4.21m | $2.91B | none | **No company-specific release found - the settlement-day electronics rebound**: Micro-Star International Co., Ltd. rose +5.26% to 120 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **+5.20%** | 172 TWD | 3.31m | $1.91B | none | **No company-specific release found - the settlement-day electronics rebound**: Formosa Sumco Technology Corporation rose +5.20% to 172 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:5347` | Vanguard International Semiconductor Corp | **+5.19%** | 111.5 TWD | 10.18m | $6.01B | none | **No company-specific release found - the settlement-day electronics rebound**: Vanguard International Semiconductor Corp rose +5.19% to 111.5 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:6182` | Wafer Works Corp. | **+5.17%** | 57 TWD | 19.18m | $1.02B | none | **No company-specific release found - the settlement-day electronics rebound**: Wafer Works Corp. rose +5.17% to 57 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TPEX:7828` | Innostar Service Inc | **+5.13%** | 1230 TWD | 256k | $1.43B | none | **No company-specific release found - the settlement-day electronics rebound**: Innostar Service Inc rose +5.13% to 1230 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |
| `TWSE:6442` | EZconn Corp. | **+5.08%** | 868 TWD | 2.36m | $1.97B | none | **No company-specific release found - the settlement-day electronics rebound**: EZconn Corp. rose +5.08% to 868 as Taiwan's futures settlement session reversed a 1,254-point morning plunge and the electronics chain led the recovery - the TAIEX closed up 764.46 points (+2.12%) at 36,866.52 with 715 advancers, 30 limit-ups, the TIP Taiwan IC Design index up 7.51% and electronic components up 4.79% (Taipei Ticker's Taiwan wrap, 16 Dec; Focus Taiwan/CNA) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:EDR` | Endeavour Silver Corp. | **+16.74%** | 11.3 CAD | 5.01m | $1.99B | NYSE | **A $2.6bn all-stock takeover**: First Majestic Silver agreed to buy Endeavour Silver in an almost entirely stock deal valuing Endeavour at $8.85 a share, a 32% premium to its Tuesday NYSE close; Endeavour rose 16.74% to C$11.30 on the TSX (MarketWatch's deal report, 16 Dec; Reuters' Canada wrap, 16 Dec) |
| `TSX:CLS` | Celestica Inc. | **+13.37%** | 332.94 CAD | 856k | $25.64B | NYSE | **The AI hardware pull**: Celestica rose 13.37% to C$332.94, tracking the Nasdaq's technology rally after it gained more than 7% in early trading (TradingEconomics' Canada wrap, 16 Dec; GuruFocus, 16 Dec) |
| `TSX:AG` | First Majestic Silver Corp. | **-10.31%** | 15.23 CAD | 5.23m | $5.80B | NYSE | **The acquirer paid for it**: First Majestic Silver fell 10.31% to C$15.23 - it is the buyer in the $2.6bn all-stock deal for Endeavour Silver, and the stock lost 12.92% in New York on the same news (MarketWatch's deal report, 16 Dec; Reuters' Canada wrap, 16 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:RHM` | Rheinmetall AG | **-5.21%** | 790.8 EUR | 246k | $41.67B | ADR | **Defence stocks were the drag on Europe**: Rheinmetall fell 5.21% to EUR790.80 as the defence complex weighed on the STOXX 600 ahead of the ECB's rate decision and the euro-zone PMI (Reuters' European open report and close report, 16 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:FRVIA` | Forvia SE | **-11.26%** | 7.974 EUR | 2.13m | $1.89B | OTC | **A cut to the 2026 margin outlook**: Forvia fell 11.26% to EUR7.974, closing at the bottom of the SBF 120, after the French car-parts supplier cut its 2026 margin forecast on higher-than-expected costs at its Hella unit (Reuters, 16 Dec) |
| `EURONEXT:KER` | Kering SA | **-6.24%** | 152.74 EUR | 731k | $21.38B | OTC | **European luxury at four-year lows**: Kering fell 6.24% to EUR152.74 as the STOXX Luxury 10 index hit four-year lows on fresh analyst downgrades and signs of weakening US and Chinese demand (Reuters' Milan report, 16 Dec) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:BC` | Brunello Cucinelli S.p.A. | **-8.93%** | 72 EUR | 1.59m | $5.75B | ADR | **The Italian luxury sell-off**: Brunello Cucinelli fell 8.93% to EUR72.00 as European luxury stocks fell to four-year lows on downgrades and softening US and Chinese demand - Moncler closed down 4.4% at a 52-week low and Salvatore Ferragamo fell 4.5% (Reuters' Milan report, 16 Dec) |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:VWS` | Vestas Wind Systems A/S | **+5.01%** | 164.45 DKK | 6.38m | $22.30B | ADR | **The blade fault was ruled out**: Vestas rose 5.01% to DKK164.45 after its investigation concluded the broken blade was caused by how it was handled rather than a design fault - the shares jumped as much as 11% intraday (Bloomberg, 16 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -25% or a +50% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:PKO | Peako Ltd | **+1214.29%** | 0.092 | 195k | $13.0m | below the au cap floor |
| ASX:IVZ | Invictus Energy Limited | **-61.76%** | 0.013 | 92.72m | $42.8m | below the au cap floor |
| ASX:ENT | Enterprise Metals Limited | **+50.00%** | 0.003 | 200k | $3.7m | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:6721 | Wintest Corp. | **+43.69%** | 148 | 23.36m | $38.6m | below the jp cap floor |
| TSE:7776 | CellSeed Inc. | **+31.65%** | 208 | 18.72m | $38.7m | below the jp cap floor |
| TSE:2667 | ImageONE Co., Ltd. | **+30.26%** | 99 | 10.00m | $8.2m | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:2255 | Jet Optoelectronics Co., Ltd. | **+23.61%** | 13.35 | 154k | $19.7m | below the tw cap floor |
| TPEX:7737 | KDAN Mobile Software Ltd | **-23.10%** | 15.15 | 213k | $17.7m | below the tw cap floor |
| TPEX:4565 | Hong Wei Electrical Industry Co., Ltd. | **+20.81%** | 101 | 236k | $155.8m | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:MEC | Mustang Energy Corp | **+100.00%** | 0.01 | 219k | $347820 | below the ca cap floor |
| TSXV:CRI | Churchill Resources Inc | **+100.00%** | 0.01 | 189k | $1.1m | below the ca cap floor |
| TSXV:CBA | Champion Bear Resources Ltd. | **+100.00%** | 0.04 | 100k | $2.1m | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+14.55%** | 0.378 | 147k | $9.3m | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALIBR | Calibre | **-33.33%** | 0.0002 | 11.15m | $10.7m | below the eu-fr cap floor |
| EURONEXT:ALCRB | Carbios SA | **-20.00%** | 1.8 | 176k | $40.7m | below the eu-fr cap floor |
| EURONEXT:ALOKW | Groupe OKwind SA | **-15.71%** | 0.118 | 104k | $4.1m | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:ESI | ESI S.p.A. | **-11.26%** | 0.156 | 796k | $32.7m | below the eu-it cap floor |
| MIL:YOLO | Yolo Group S.P.A. | **-6.82%** | 0.246 | 177k | $6.2m | below the eu-it cap floor |
| MIL:MTV | Mondo TV S.p.A. | **-6.25%** | 0.012 | 716k | $6.9m | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:CITY | Club De Futbol Intercity SAD | **+34.62%** | 0.014 | 68.88m | $4.5m | below the eu-es cap floor |
| BME:ELZ | ASTURIANA DE LAMINADOS S.A | **-15.15%** | 0.056 | 630k | $9.1m | below the eu-es cap floor |
| BME:VANA | Vanadi Coffee SA | **+10.53%** | 0.0084 | 11.02m | $2.0m | below the eu-es cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:NSE | New Sources Energy NV | **+10.00%** | 0.022 | 279k | $3.5m | below the eu-nl cap floor |
| EURONEXT:SIFG | Sif Holding N.V. | **+7.89%** | 2.735 | 131k | $81.1m | below the eu-nl cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **-14.81%** | 0.0046 | 2.40m | $1.3m | below the eu-be cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:BRETEC | Bioretec Ltd. | **+9.20%** | 0.019 | 1.83m | $25.0m | below the eu-fi cap floor |
| OMXHEX:HEALTH | Nightingale Health Oyj Class B | **+8.17%** | 1.655 | 200k | $99.0m | below the eu-fi cap floor |
| OMXHEX:SUMMA | Summa Defence Plc Class A | **-5.85%** | 0.0998 | 123k | $5.3m | below the eu-fi cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:ESG | Ennogie Solar Group A/S | **-35.85%** | 1.7 | 140k | $12.6m | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row, and the full published row for each is in its region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:L1G` | L1 Group Limited | **-5.75%** | 1.065 AUD | 2.36m | $1.84B | OTC | no company-specific release found - no release found for L1 Group on 16 Dec |
| `ASX:MTS` | Metcash Limited | **-5.05%** | 2.82 AUD | 13.70m | $2.09B | none | no company-specific release found - no release found for Metcash on 16 Dec |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:2175` | SMS Co., Ltd. | **+17.74%** | 2967 JPY | 415k | $1.36B | none | no company-specific release found - Kabutan's Tokyo close report names SMS Co among the session's advancers but gives no driver for it |
| `TSE:9024` | Seibu Holdings, Inc. | **-7.78%** | 3400 JPY | 1.12m | $5.86B | OTC | no company-specific release found - Kabutan's Tokyo close report names Seibu Holdings among the steep losses in a broad-based Tokyo sell-off, with no driver of its own |
| `TSE:3099` | Isetan Mitsukoshi Holdings Ltd. | **-6.91%** | 1658 JPY | 7.81m | $7.85B | none | no company-specific release found - Kabutan's Tokyo close report names Isetan Mitsukoshi among the steep losses in a broad-based Tokyo sell-off, with no driver of its own |
| `TSE:8237` | Matsuya Co., Ltd. | **-6.70%** | 2981 JPY | 341k | $1.05B | none | no company-specific release found - Kabutan's Tokyo close report names Matsuya among the steep losses in a broad-based Tokyo sell-off, with no driver of its own |
| `TSE:3626` | TISI Inc. | **-6.34%** | 4242 JPY | 1.35m | $5.89B | none | no company-specific release found - Kabutan's Tokyo close report names TISI among the day's sharp falls, with no driver of its own |
| `TSE:446A` | Northsand,Inc. | **+6.20%** | 3255 JPY | 1.34m | $1.31B | none | no company-specific release found - no release found for Northsand on 16 Dec |
| `TSE:8050` | SEIKO GROUP CORPORATION | **-5.54%** | 7635 JPY | 693k | $4.12B | none | no company-specific release found - no release found for SEIKO GROUP on 16 Dec |
| `TSE:3549` | KUSURI NO AOKI HOLDINGS CO.,LTD. | **-5.15%** | 5189 JPY | 270k | $3.23B | none | no company-specific release found - no release found for Kusuri no Aoki on 16 Dec |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:1795` | Lotus Pharmaceutical Co., Ltd. | **+9.29%** | 153 TWD | 12.95m | $1.12B | OTC | no company-specific release found - no release found for Lotus Pharmaceutical on 16 Dec |
| `TPEX:6696` | Lin BioScience, Inc. | **+8.91%** | 110 TWD | 4.12m | $2.55B | none | no company-specific release found - no release found for Lin BioScience on 16 Dec |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **+8.39%** | 42 TWD | 4.90m | $1.54B | none | no company-specific release found - no release found for PELL Bio-Med on 16 Dec |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **+5.15%** | 715 TWD | 883k | $1.20B | none | no company-specific release found - no release found for Lianyou Metals on 16 Dec |
| `TWSE:1303` | Nan Ya Plastics Corporation | **+5.09%** | 196 TWD | 115.60m | $44.66B | none | no company-specific release found - no release found for Nan Ya Plastics on 16 Dec |
| `TWSE:2615` | Wan Hai Lines Ltd. | **-5.01%** | 93 TWD | 18.98m | $8.30B | none | no company-specific release found - Wan Hai Lines fell with the market and no driver of its own was found |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:BDT` | Bird Construction Inc. | **+5.37%** | 82.81 CAD | 348k | $3.21B | OTC | no company-specific release found - no release found for Bird Construction on 16 Dec |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:TKMS` | TKMS AG & Co. KGaA | **-6.71%** | 79.2 EUR | 121k | $5.77B | OTC | no company-specific release found - no release found for TKMS on 16 Dec |
| `XETR:AMV0` | Aumovio SE | **-5.63%** | 28.5 EUR | 265k | $3.23B | ADR | no company-specific release found - no release found for Aumovio on 16 Dec |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:FR` | Valeo SE | **-5.38%** | 11 EUR | 1.65m | $3.05B | ADR | no company-specific release found - no release found for Valeo on 16 Dec |

## Method, source health & caveats

### Method

- **Universe** - the TradingView per-country scanner for each region, filtered on the ISSUER's country field (the `filter` key, not `filters`), one complete pull per region, each asserted on the set test (rows == totalCount and unique symbols == totalCount). 16 of 16 regions passed; the America scanner was pulled the same way (13,717 rows, 1,653 of them depositary receipts) for the US-listing map and the cross-venue cap check. Type `stock` rows only. Germany's 36,591-row endpoint was pulled with the country filter server-side and returned 4,263 rows, which is the whole German set.
- **Floors** - applied AFTER converting the cap to USD: au and jp $300M, tw, ca and eu-ie $200M, eu-fr/it/es/nl/be/at/fi/dk $100M, eu-pt and eu-gr $50M; au also carries a 100,000 volume gate and eu-de 50,000, applied to company liquidity (the maximum volume across the company's venue rows).
- **FX** - frankfurter.dev (local currency per 1 USD), rate date 2026-12-16; TWD from open.er-api.com/v6/latest/USD (Wed, 16 Dec 2026 00:02:31 +0000). The tables are local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_basic / FX_per_USD) - multiplying instead would have written Japan about 3x over and left the floors binding on nothing.
- **Venue collapse** - the issuer's PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO; eu-de XETR, FWB, LSX, LS, GETTEX, DUS, MUN, SWB, TRADEGATE, HAM, HAN), then a reported cap, then volume. A line whose implied prior close does not reconcile with the prior session's published close within 5% is dropped as a stale venue print and counted in off-official rows.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE using the primary line's currency, and every line of that issuer carries that one USD figure; `cap_source_symbol` records the line the cap came from. A group with no common line is excluded as `issuer_unresolved`, and a carried cap that fails the same-issuer assertion drops the group as `cap_issuer_mismatch`.
- **Venue-official price** - where an exchange's own close was available it was published, with the third-party reading in the row or the index cell; no CSV row carries a `price_conflict` today (every close here is the venue's own print or a single settled feed). The day's conflicts are at the index level and are disclosed in the index table's source cell: the CAC 40 (Yahoo's daily bar 8,012.95 against MarketScreener's Euronext table 8,030.41), the ATHEX General (euro2day's 2,400.93 against PDMA/Bloomberg's 2,406.21) and the TSX Composite (the settled 34,241.10 against Desjardins' 34,298.17 and TradingEconomics' CFD 34,066).
- **Schema** - 18 columns, unchanged from the previous session: date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict.
- **Files written** - /workspace/international-eod/2026-12-16/ : 16 per-region CSVs, summary.md, _manifest.json, _excluded.json, _carryover.json.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners (16 regions) | POST scanner.tradingview.com/{country}/scan with the country filter | ok | 16 complete pulls; every one passed the set test (rows == totalCount, unique symbols == totalCount) |
| TradingView America scanner | POST scanner.tradingview.com/america/scan, types stock+dr | ok | 13,717 rows, 1,653 depositary receipts - the US-listing map and the cross-venue cap check |
| Yahoo session probe (16 regions) | scripts/market_session_probe.py --region <r> --date 2026-12-16 | ok | 16 of 16 regions traded on 16 December (traded=yes, last bar 2026-12-16); no region was skipped |
| Quote vendor via the MCP bridge (market-recap get_quotes, 16 index symbols) | bridge market-recap get_quotes | ok | 16 of 16 index symbols resolved; used for the index closes - the vendor's previous_close is one session stale and was NOT used |
| Yahoo quote pages (perplexity finance mirror) | ^FCHI, ^N225, ^AEX, ^BFX, ^ATX, ^OMXH25, ^OMXC20, ^IBEX daily bars | ok | 8 index closes with their prior close, used to compute the percentage changes |
| Exchange and market wires | MarketScreener (Xetra, Milan, Euronext), Focus Taiwan/CNA, Kabutan, Reuters, Bloomberg, MarketWatch, Barron's, Samso, euro2day, Davy Select, Taipei Ticker, meltvalue | ok | second readings for the DAX, Nikkei, TAIEX, ASX 200, CAC 40, FTSE MIB, IBEX 35, ATHEX, TSX Composite, TOPIX and the STOXX 600, and the catalyst behind every published mover |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | 29 currencies, rate date 2026-12-16 |
| open.er-api FX (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.118378, updated Wed, 16 Dec 2026 00:02:31 +0000 |
| Yahoo chart API (direct curl) | query1/query2 /v8/finance/chart | degraded | HTTP 429 on every direct request from this egress; the session probe (a different client) answered, and the index levels were taken from the bridge and the wires instead |

### Caveats

- **The unit convention** - market_cap is USD, the prices are in the listing currency, and the `currency` column says which. A price column must never be compared across regions without it.
- **The index closes carry three disclosed divergences** - the CAC 40, the ATHEX General and the TSX Composite each have a second reading that differs from the published close (by 0.2%, 0.2% and 0.2%). The archive's own basis is published in each case and the alternative is named in the source cell; nothing was averaged.
- **The quote vendor's previous_close is one session stale** - it returned the 14 December close for the DAX, the TAIEX, the ASX 200, the TSX and the CAC 40, which would have made the TAIEX read -0.44% instead of +2.12%. Every percentage change in this report is computed against the prior session's published close, not against the vendor's field.
- **57 rows are carry-overs** - instruments that did not trade on 16 December, which carry their last session's close and change. They are published as the source returned them, listed in _carryover.json with each instrument's last trade date, and excluded from every movers list.
- **The scanner's print is not always the venue's official close on thin lines** - TKMS is the clearest case: the scanner row carries EUR79.20 while Xetra's own close was EUR79.80. The CSV carries the scanner print and the difference is not adjusted, because the archive's change_pct is anchored on the scanner's own series.
- **Taiwan's session was a settlement-day V-turn** - the TAIEX traded between 34,847.88 and 36,937.41, so the intraday range was 5.8% of the index level and any single point in the day tells a different story from the close. 30 names closed limit-up, which is why the Taiwanese mover table is long and its rows share one driver.
- **The movers table is gated** - a name needs $1bn of market cap, 100,000 shares of volume and a 5% move. The day's biggest moves outside that gate - sub-$50m micro-caps with +100% prints on 100,000 shares - are in the CSVs' exclusion list and in the Below-the-gate section, where the prices, not the percentages, are the signal.
- **Catalyst coverage is asymmetric by region** - the Asia and Europe wires published the company detail for most of these names, but a handful of Japanese small caps (SMS Co, Seibu, Isetan, Matsuya, TISI), three German and French autos and parts names, two Australian consumer names and six non-technology Taiwanese names carry **no sourced driver** and sit in the No catalyst section rather than being given an invented one.
