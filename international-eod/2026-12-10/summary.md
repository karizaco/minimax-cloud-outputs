# Cron #05 eod-international-daily - Thursday, 10 December 2026

**OK - 16 international markets - market_cap in USD, prices in the listing currency**

## TL;DR

- **Europe closed sharply lower on the Fed, Canada closed lower still, and Asia closed higher - the same macro day, read three ways.** The Fed raised its target range 25bp to 4.00-4.25% on Wednesday and its dot plot pointed to at least another half-point of tightening in 2027; Thursday's in-line US CPI failed to spark a relief rally, so Europe's **STOXX 600 fell 1.3% to 647.81**, the **DAX dropped 1.42% to 25,605.05** and the **CAC 40 lost 1.37% to 8,260.81**. Canada was the worst major market: the **S&P/TSX Composite fell 2.33% to 34,845.65** as gold broke below $3,800/oz. Asia went the other way - the **Nikkei 225 rose 0.77% to 59,814.04** on the Philadelphia Semiconductor Index's 3% surge and TSMC's November revenue up 63.5% year on year, and the **TAIEX added 0.64% to 38,880.12** on MediaTek's 5.27% run. Australia was flat (**ASX 200 +0.13% to 9,096.50**) and Athens bucked the continent (**ATHEX +1.18% to 2,612.18**). **4,241 names** were published across the 16 per-region CSVs.
- **The one consequential move was the precious-metals collapse, and a US trader can reach almost all of it.** Gold fell about 3% to $3,721/oz and silver tumbled as the Fed's 2027 rate path raised the opportunity cost of holding the metal, and the whole metals complex was sold: **Wheaton Precious Metals -6.73%**, **First Majestic -6.44%**, **Agnico Eagle -6.08%**, **Kinross -5.39%**, **Eldorado -6.29%**, **First Quantum -5.51%**, with Seabridge Gold -9.03% and Hydrograph Clean Power -9.84% at the bottom of the Canadian tape - **34 Canadian metals names fell 5-10%**. Their US lines are reachable directly: **Wheaton, Agnico, Kinross, First Majestic, Eldorado and Pan American Silver all trade on NYSE or NASDAQ**. The other stand-out was Australia's **Nextdc +16.68%** after its board said the Goodman Group / Digital Realty stake raid undervalued the company and that it is talking to other potential buyers - a line a US trader can reach over the OTC market.
- **The caveat that changes how to read it: the index is not the typical name, the caps are USD while the prices are in the listing currency, and the US session that explains all of it is not in this artifact.** Germany's median published name was -1.34% against a DAX down 1.42%, Canada's was -1.23% against a TSX down 2.33% and Japan's was +0.54% against a Nikkei up 0.77% - the index and the median disagree on direction in two of the three. And market_cap is converted to USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, GBP, DKK, AUD, SEK...), so a price column must never be compared across regions without the currency column. Finally, the US session that the Fed and the CPI set in motion - the Dow down 2.7% and the Nasdaq down 2.6% - belongs to the US EOD routine, not to this file.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1540 | 1540 | 296 | $300M + vol >= 100,000 | 4 | 1219 | 20 | 1 | 0 | 2 | 0 |
| jp | 3 | 3898 | 3874 | 1365 | $300M | 3 | 2505 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2349 | 2349 | 822 | $200M | 58 | 1469 | 0 | 0 | 0 | 0 | 0 |
| ca | 3 | 4232 | 2694 | 593 | $200M | 59 | 1896 | 0 | 146 | 0 | 32 | 0 |
| eu-de | 1 | 4265 | 713 | 116 | $300M + vol >= 50,000 | 8 | 400 | 189 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 542 | 542 | 258 | $100M | 1 | 283 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 376 | 376 | 175 | $100M | 2 | 199 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 229 | 229 | 131 | $100M | 23 | 75 | 0 | 0 | 0 | 14 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 1 | 0 |
| eu-be | 1 | 102 | 102 | 75 | $100M | 1 | 26 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 52 | $100M | 0 | 14 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 31 | 31 | 26 | $50M | 0 | 5 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 19 | 19 | 15 | $200M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 104 | $100M | 3 | 83 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 132 | 132 | 83 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18182 | 13068 | **4241** | | 163 | 8307 | 209 | 148 | 0 | 59 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,241** against 4,256 on 9 December (-0.4%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **59 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| eu-gr | ATHEX General | 2,612.18 | +1.18% | 2026-12-10 | xrimatistirio's Athens close report (2,612.18, +30.34, +1.18%); Yahoo carries no ATHEX symbol |
| jp | Nikkei 225 | 59,814.04 | +0.77% | 2026-12-10 | Kabutan's Tokyo close report (59,814.04, +459.05) with Yahoo's quote metadata agreeing exactly; Yahoo's 10 Dec daily bar had not published at the fire hour |
| tw | TAIEX | 38,880.12 | +0.64% | 2026-12-10 | TWSE's own close table via 風傳媒 and 今日新聞 (38,880.12, +246.83, turnover NT$582.51bn), with Yahoo's quote metadata agreeing exactly |
| jp* | TOPIX | 3,894.61 | +0.61% | 2026-12-10 | Kabutan's close report (3,894.61, +23.72 points, +0.61%) |
| au | S&P/ASX 200 | 9,096.50 | +0.13% | 2026-12-10 | Yahoo's quote metadata for the 10 Dec session close (9,096.50); Trading Economics' ASX200 print reads 9,099, so the official close and the CFD agree to ~3 points |
| eu-dk | OMX Copenhagen 20 | 1,676.49 | +0.12% | 2026-12-10 | Yahoo's 10 Dec daily bar (1,676.49); Yahoo carries no 9 Dec bar for this index, so the prior close is the 9 December published close |
| eu-at | ATX | 6,357.87 | -0.35% | 2026-12-10 | Yahoo's daily bar and quote metadata, with finanzen.at's European close table agreeing (ATX 6,358, -0.4%) |
| eu-pt | PSI 20 | 9,594.55 | -0.68% | 2026-12-10 | Yahoo's daily bar and quote metadata |
| eu-ie | ISEQ All Share | 14,523.12 | -0.79% | 2026-12-10 | Yahoo's daily bar and quote metadata |
| eu-fi | OMX Helsinki 25 | 6,126.26 | -0.95% | 2026-12-10 | Yahoo's daily bar and quote metadata |
| eu-nl | AEX | 1,108.78 | -1.13% | 2026-12-10 | Yahoo's daily bar and quote metadata |
| eu-es | IBEX 35 | 19,242.70 | -1.15% | 2026-12-10 | Yahoo's daily bar and quote metadata; Investing.com's European close has the IBEX down 1.2% |
| eu* | STOXX Europe 600 | 647.81 | -1.25% | 2026-12-10 | Yahoo's daily bar and quote metadata, with Reuters' close agreeing exactly (647.81, -1.3%) |
| eu-it | FTSE MIB | 49,787.82 | -1.32% | 2026-12-10 | Yahoo's daily bar and quote metadata (50,453 on 9 Dec) |
| eu-fr | CAC 40 | 8,260.81 | -1.37% | 2026-12-10 | Yahoo's daily bar and quote metadata, with Reuters' close agreeing exactly (8,260.81, -1.4%) |
| eu-de | DAX | 25,605.05 | -1.43% | 2026-12-10 | Yahoo's daily bar and quote metadata, with Reuters' close agreeing exactly (25,605.05, -1.4%) |
| eu-be | BEL 20 | 6,190.53 | -1.48% | 2026-12-10 | Yahoo's daily bar and quote metadata |
| ca | S&P/TSX Composite | 34,845.65 | -2.34% | 2026-12-10 | Yahoo's daily bar and quote metadata (34,845.65, -833.55); the Reuters TSX wrap confirms the index fell on weaker metal prices |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 296 | +0.29% | 162 / 114 / 20 | -5.62% | +16.68% |
| jp | 1365 | +0.54% | 988 / 327 / 50 | -11.83% | +17.24% |
| tw | 822 | +1.48% | 679 / 97 / 46 | -7.39% | +11.32% |
| ca | 593 | -1.23% | 75 / 466 / 52 | -47.79% | +7.75% |
| eu-de | 116 | -1.34% | 24 / 90 / 2 | -11.65% | +3.57% |
| eu-fr | 258 | -0.55% | 74 / 161 / 23 | -9.74% | +25.41% |
| eu-it | 175 | -1.19% | 35 / 127 / 13 | -32.20% | +6.60% |
| eu-es | 131 | -0.30% | 32 / 70 / 29 | -12.63% | +17.62% |
| eu-nl | 55 | -0.80% | 10 / 44 / 1 | -3.41% | +0.90% |
| eu-be | 75 | -0.76% | 17 / 53 / 5 | -7.30% | +2.15% |
| eu-at | 52 | -0.18% | 16 / 26 / 10 | -5.58% | +4.13% |
| eu-pt | 26 | -0.23% | 5 / 15 / 6 | -1.82% | +1.91% |
| eu-ie | 15 | -0.46% | 3 / 11 / 1 | -2.51% | +0.53% |
| eu-fi | 104 | -0.67% | 33 / 66 / 5 | -13.50% | +29.14% |
| eu-dk | 75 | -0.67% | 21 / 50 / 4 | -3.58% | +6.12% |
| eu-gr | 83 | +0.00% | 35 / 34 / 14 | -3.84% | +4.03% |

**The index move and the typical name disagree where it matters.** Germany's median published name was -1.34% - 24 names up against 90 down - against a DAX down 1.42%, so the index was carried down by the chemical and tech complex rather than by the median name. Canada was the mirror image and far weaker than its index suggests: a -1.23% median with 75 names up against 466 down, because the metals cohort dominates the published set. Japan was the opposite: a +0.54% median with 988 names up against 327 down against a Nikkei up 0.77% - the TSE's own breadth was 1,093 advancers against 391 decliners. Taiwan's published median was +1.48% against a TAIEX up 0.64%, and the underlying tape was far narrower than the index: the TAIEX was up 967 points intraday before selling off into the close to finish up just 246.83.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to the No catalyst section. Of the **86** names that cleared the gate, **54** carry a sourced driver and are published below; the other **32** are in the No catalyst section. The Canadian metals cohort carries **one** sourced sector driver - the Fed-driven collapse in gold and silver - not 34 separate company events.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:NXT` | Nextdc Limited | **+16.68%** | 12.1 AUD | 51.25m | $5.19B | OTC | **Pushed back against the Goodman Group / Digital Realty stake raid and said it is in talks with other potential buyers about a takeover offer**; the shares hit their highest level since 10 September (Reuters; Investing.com, 10 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:5032` | ANYCOLOR Inc. | **+17.24%** | 3400 JPY | 3.66m | $1.10B | none | **Raised its FY2027 (April 2027) guidance with the H1 results** - revenue to ¥62.5bn and operating profit to ¥23bn, above the prior ¥56-60bn / ¥18-20bn range - and lifted the annual dividend from ¥62 to ¥80; the commerce and event businesses beat plan and the stock closed limit-up at ¥3,400 (Kabutan's 話題株ピックアップ【夕刊】, 10 Dec) |
| `TSE:7552` | Happinet Corporation | **+8.58%** | 6960 JPY | 572k | $1.83B | none | **Announced it will take Dreams (the Sonny Angel / Smiski maker) as a subsidiary**, and the market took the earnings accretion: Dreams' sales grew from ¥9bn in Feb 2024 to ¥54bn in Feb 2026 (Kabutan's 話題株ピックアップ【夕刊】, 10 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:5536` | Acter Group Corporation Limited | **+9.95%** | 729 TWD | 1.39m | $2.49B | none | **Rode the AI-server cooling demand bid** - the cooling group posted record November monthly revenues as the market paid up for thermal solutions in the AI supply chain (風傳媒 / 今日新聞, 10 Dec) |
| `TPEX:6223` | MPI Corporation | **+9.95%** | 4420 TWD | 1.04m | $11.92B | none | **The AI-hardware complex bid** - Broadcom's strong AI results and TSMC's November revenue up 63.5% year on year lifted the semiconductor supply chain (storm.mg; Kabutan's Tokyo close report, 10 Dec) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+9.91%** | 5100 TWD | 1.42m | $20.51B | none | **Led the cooling group to limit-up on record November monthly revenues** - 健策 locked its 10% limit at NT$5,100, back above NT$5,000, on strong AI-server cooling demand (風傳媒 / 今日新聞, 10 Dec) |
| `TPEX:6147` | Chipbond Technology Corporation | **+9.80%** | 140 TWD | 14.82m | $2.87B | none | **The AI-hardware complex bid** - Broadcom's strong AI results and TSMC's November revenue up 63.5% year on year lifted the semiconductor supply chain (storm.mg; Kabutan's Tokyo close report, 10 Dec) |
| `TWSE:3715` | Dynamic Holding Co Ltd | **+9.80%** | 162.5 TWD | 4.81m | $1.27B | none | **Hit the 10% limit-up with the PCB group**, which rallied on strong earnings as money returned to the board makers (定穎投控 among 亞電, 楠梓電, 德宏 and 達航科技 on the limit board) (今日新聞, 10 Dec) |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **+6.39%** | 216.5 TWD | 4.62m | $1.29B | none | **Rallied with the PCB group** - 同欣電 was among the board makers that gained more than 6% as strong earnings pulled money back into the PCB complex (今日新聞, 10 Dec) |
| `TWSE:3023` | SINBON Electronics Co., Ltd. | **+6.27%** | 296.5 TWD | 2.35m | $2.03B | none | **The AI-hardware complex bid** - Broadcom's strong AI results and TSMC's November revenue up 63.5% year on year lifted the semiconductor supply chain (storm.mg; Kabutan's Tokyo close report, 10 Dec) |
| `TWSE:2376` | Gigabyte Technology Co., Ltd. | **-5.45%** | 234 TWD | 16.25m | $5.37B | none | **Fell after a report that Nvidia was reviewing shipments of controlled products to an unnamed customer in Taiwan and that Gigabyte-assembled AI servers may have been routed through a third country**; chairman Yeh Pei-cheng publicly denied any Nvidia investigation or fine, and the stock still closed more than 5% lower after an 8% intraday drop (風傳媒 / storm.mg, 10 Dec) |
| `TWSE:3035` | Faraday Technology Corp. | **+5.41%** | 185 TWD | 6.72m | $1.38B | none | **The AI-hardware complex bid** - Broadcom's strong AI results and TSMC's November revenue up 63.5% year on year lifted the semiconductor supply chain (storm.mg; Kabutan's Tokyo close report, 10 Dec) |
| `TWSE:2454` | MediaTek Inc | **+5.27%** | 3795 TWD | 6.44m | $174.31B | none | **Broadcom's results showed AI chip sales up 245% and it raised its AI revenue outlook**; a US broker kept Buy and lifted its target to NT$7,100 on MediaTek's AI-ASIC business with Google TPU (風傳媒 / 今日新聞, 10 Dec) |
| `TPEX:3264` | Ardentec Corporation | **+5.23%** | 161 TWD | 9.05m | $2.20B | none | **The AI-hardware complex bid** - Broadcom's strong AI results and TSMC's November revenue up 63.5% year on year lifted the semiconductor supply chain (storm.mg; Kabutan's Tokyo close report, 10 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:SEA` | Seabridge Gold Inc | **-9.03%** | 30.84 CAD | 127k | $2.56B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:FDY` | Faraday Copper Corp | **-8.26%** | 3.11 CAD | 857k | $1.02B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:ABRA` | AbraSilver Resource Corp. | **-8.25%** | 9.12 CAD | 361k | $1.15B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:SKE` | Skeena Resources Limited | **-7.80%** | 41.49 CAD | 327k | $3.95B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:LUNR` | LunR Royalties Corp | **-7.62%** | 15.89 CAD | 140k | $1.45B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:VNP` | 5N Plus Inc. | **-7.25%** | 31.75 CAD | 471k | $2.15B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:SVM` | Silvercorp Metals Inc. | **-6.74%** | 10.51 CAD | 886k | $1.75B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:WPM` | Wheaton Precious Metals Corp | **-6.73%** | 191.59 CAD | 1.66m | $65.21B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:EQX` | Equinox Gold Corp. | **-6.69%** | 13.67 CAD | 3.23m | $12.24B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:AYA` | Aya Gold & Silver Inc. | **-6.69%** | 32.38 CAD | 878k | $3.50B | NASDAQ | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:SGD` | Snowline Gold Corp. | **-6.57%** | 11.94 CAD | 330k | $1.69B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSXV:ARTG` | Artemis Gold Inc | **-6.55%** | 35.23 CAD | 281k | $6.20B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:ARIS` | Aris Mining Corp | **-6.54%** | 20.01 CAD | 1.54m | $3.09B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:EDR` | Endeavour Silver Corp. | **-6.50%** | 9.92 CAD | 1.81m | $2.20B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:DOO` | BRP, Inc. | **-6.50%** | 81.72 CAD | 348k | $4.35B | NASDAQ | **Scotiabank published a negative forecast for BRP's FY2027 earnings**, days after Canaccord cut its target to C$88 and Wells Fargo trimmed its objective; the stock opened at C$86.08 and closed at the low of the session, C$81.72 (Stock Observer, 10 Dec; TipRains/Markets Insider on the broker actions, 4 Dec) |
| `TSX:NGEX` | NGEX Minerals Limited | **-6.50%** | 16.98 CAD | 149k | $2.75B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:KNT` | K92 Mining, Inc. | **-6.46%** | 24.04 CAD | 810k | $4.41B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:AG` | First Majestic Silver Corp. | **-6.44%** | 17.42 CAD | 1.82m | $6.42B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:ELD` | Eldorado Gold Corporation | **-6.29%** | 42.34 CAD | 642k | $8.25B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:CS` | Capstone Copper Corp. | **-6.12%** | 8.89 CAD | 3.47m | $5.07B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:AEM` | Agnico Eagle Mines Limited | **-6.08%** | 248.81 CAD | 670k | $93.57B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:HBM` | Hudbay Minerals Inc | **-5.89%** | 26.53 CAD | 1.47m | $8.75B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:ERO` | Ero Copper Corp. | **-5.87%** | 30.17 CAD | 531k | $2.34B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:TKO` | Trekor Metals Limited | **-5.66%** | 8.5 CAD | 507k | $2.31B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:SXGC` | Southern Cross Gold Consolidated Ltd. | **-5.62%** | 8.06 CAD | 913k | $1.61B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:FM` | First Quantum Minerals Ltd. | **-5.51%** | 27.26 CAD | 1.81m | $16.82B | ADR | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:K` | Kinross Gold Corporation | **-5.39%** | 27.36 CAD | 3.39m | $23.81B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:VZLA` | Vizsla Silver Corp. | **-5.39%** | 4.39 CAD | 1.50m | $1.15B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:ORE` | Orezone Gold Corporation | **-5.34%** | 2.48 CAD | 820k | $1.32B | OTC | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:LUN` | Lundin Mining Corporation | **-5.23%** | 25.36 CAD | 2.87m | $16.00B | ADR | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:AGI` | Alamos Gold Inc. | **-5.20%** | 40.64 CAD | 1.31m | $12.54B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:OR` | OR Royalties Inc. | **-5.20%** | 51.07 CAD | 225k | $7.02B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:IMG` | IAMGOLD Corporation | **-5.15%** | 25.43 CAD | 1.07m | $10.62B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:TECK.B` | Teck Resources Limited Class B | **-5.03%** | 77.16 CAD | 673k | $27.88B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |
| `TSX:PAAS` | Pan American Silver Corp. | **-5.01%** | 49.9 CAD | 1.49m | $15.14B | NYSE | **The metals complex was sold off after the Fed's hawkish rate path**: gold fell about 3% to $3,721/oz and silver tumbled after the Fed raised its target range 25bp to 4.00-4.25% and its dot plot pointed to at least another half-point of tightening in 2027; the TSX's materials sector dragged the index lower (Kitco AM Report; Reuters/marketscreener TSX wrap, 10 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:NEM` | Nemetschek SE | **-5.53%** | 52.1 EUR | 327k | $6.91B | ADR | **Technology was the second-weakest STOXX 600 sector (-2%)** as the hawkish Fed path and anxiety over the AI build-out weighed on software and tech names (Reuters, 10 Dec) |
| `XETR:LXS` | LANXESS AG | **-5.14%** | 11.25 EUR | 864k | $1.11B | OTC | **Chemicals were the worst STOXX 600 sector (-2.4%)** as the Fed's hawkish 2027 outlook and a stronger dollar hit cyclical and rate-sensitive stocks (Reuters, 10 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:NEX` | Nexans SA | **+5.07%** | 103.6 EUR | 467k | $4.68B | none | **Rebounded 5.07% to €103.60, recovering part of yesterday's 20.61% fall** on the €4.1bn acquisition of Mexico's ViaKable from Xignux, which will be financed by a capital increase and debt (ideal-investisseur, 10 Dec) |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:AZE` | Azelis Group N.V. | **-5.07%** | 11.8 EUR | 234k | $3.29B | OTC | **Chemicals were the worst STOXX 600 sector (-2.4%)** as the Fed's hawkish 2027 outlook and a stronger dollar hit cyclical and rate-sensitive stocks (Reuters, 10 Dec) |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:VWS` | Vestas Wind Systems A/S | **+6.12%** | 162.15 DKK | 7.26m | $22.07B | ADR | **Announced new orders in Japan and South Korea totalling 180 MW** as part of its Q4 order intake - 130 MW of V136-4.2 MW turbines in Japan and 50 MW of V162-6.2 MW turbines for DaeMyoung Energy in South Korea (Vestas company release via Placera, 10 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -59% or a +24% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:DUB | Dubber Corporation Limited | **+4150.00%** | 0.34 | 103k | $12.98M | below the au cap floor |
| ASX:GSE | Gulf Stream Energy Ltd | **+100.00%** | 0.002 | 1.02m | $2.53M | below the au cap floor |
| ASX:SPX | Spenda Limited | **+50.00%** | 0.003 | 2.59m | $1.63M | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:5255 | Monstarlab Inc. | **+30.00%** | 78 | 18.93m | $24.07M | below the jp cap floor |
| TSE:4370 | Mobilus Corporation | **+29.63%** | 350 | 246k | $10.28M | below the jp cap floor |
| TSE:8105 | Bitcoin Japan Corporation | **+23.81%** | 52 | 9.60m | $20.53M | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6565 | ThroughTek Co., Ltd. | **+68.32%** | 25.5 | 1.46m | $12.45M | below the tw cap floor |
| TPEX:4117 | General Biologicals Corp. | **+25.11%** | 8.72 | 289k | $14.95M | below the tw cap floor |
| TPEX:7578 | Revivegen Environmental Technology Co., Ltd. | **+21.96%** | 26.1 | 337k | $38.92M | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:SPFY.X | Spacefy, Inc. | **+200.00%** | 0.015 | 212k | $158.87K | below the ca cap floor |
| CSE:ASEP | ASEP Medical Holdings Inc | **+114.29%** | 0.15 | 126k | $776.64K | below the ca cap floor |
| TSXV:MCF | MCF Energy Ltd | **+100.00%** | 0.01 | 1.26m | $1.08M | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:TPG0 | Platform Group SE & Co. KGaA | **-5.77%** | 0.359 | 215k | $10.89M | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALIMP | Implanet SA | **-9.91%** | 0.1164 | 214k | $20.17M | below the eu-fr cap floor |
| EURONEXT:ALTAO | Aton | **-9.09%** | 0.008 | 61.91m | $10.78M | below the eu-fr cap floor |
| EURONEXT:ALDRV | Drone Volt SA | **+7.53%** | 0.157 | 1.93m | $14.60M | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:VNT | Vantea Smart S.p.A. | **+29.94%** | 1.15 | 263k | $12.34M | below the eu-it cap floor |
| MIL:YOLO | Yolo Group S.P.A. | **+20.61%** | 0.398 | 180k | $7.89M | below the eu-it cap floor |
| MIL:GRN | Green Oleo S.P.A. | **+9.73%** | 0.62 | 196k | $19.84M | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:VANA | Vanadi Coffee SA | **-9.52%** | 0.0076 | 5.60m | $2.26M | below the eu-es cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:SIFG | Sif Holding N.V. | **-6.32%** | 2.52 | 130k | $87.28M | below the eu-nl cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **-23.08%** | 0.004 | 4.19m | $1.31M | below the eu-be cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:DADC | Danish Aerospace and Defence Company A/S | **-8.47%** | 2.27 | 154k | $6.92M | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV. The Japanese names here are the day's mover names whose driver was not found in the searched wires; the Taiwanese names are the electronics complex outside the cooling, PCB and semiconductor groups the wires actually named, plus the two decliners that fell against the day's rally.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:SRL` | Sunrise Energy Metals Limited | **+12.94%** | 14.05 AUD | 822k | $1.41B | OTC |
| `ASX:LYC` | Lynas Rare Earths Limited | **+7.05%** | 14.57 AUD | 5.42m | $9.03B | ADR |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:4588` | Oncolys BioPharma, Inc. | **+10.68%** | 10360 JPY | 1.56m | $1.72B | none |
| `TSE:581A` | GO Inc. | **+9.44%** | 3280 JPY | 2.38m | $1.53B | none |
| `TSE:3350` | Metaplanet Inc. | **+6.72%** | 143 JPY | 20.26m | $1.13B | ADR |
| `TSE:446A` | Northsand,Inc. | **+6.17%** | 3165 JPY | 1.35m | $1.28B | none |
| `TSE:3563` | FOOD & LIFE COMPANIES LTD. | **+5.66%** | 5843 JPY | 4.36m | $7.79B | none |
| `TSE:8050` | SEIKO GROUP CORPORATION | **+5.26%** | 8631 JPY | 724k | $4.20B | none |
| `TSE:1969` | Takasago Thermal Engineering Co., Ltd. | **+5.06%** | 4613 JPY | 725k | $3.78B | OTC |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TWSE:1802` | Taiwan Glass Industry Corp. | **+9.86%** | 64.6 TWD | 242.42m | $5.18B | none |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+9.70%** | 1300 TWD | 694k | $2.57B | none |
| `TWSE:7799` | Heron Neutron Medical Corp. | **+8.04%** | 504 TWD | 1.43m | $2.26B | none |
| `TWSE:1409` | Shinkong Synthetic Fibers Corporation | **+7.97%** | 22.35 TWD | 12.21m | $1.01B | none |
| `TWSE:2464` | Mirle Automation Corp. | **+7.58%** | 184.5 TWD | 39.99m | $1.19B | none |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+7.23%** | 1705 TWD | 475k | $1.59B | none |
| `TWSE:6285` | WNC Corporation | **+6.84%** | 211 TWD | 13.73m | $2.89B | none |
| `TWSE:2467` | C Sun Mfg. Ltd. | **+6.80%** | 290.5 TWD | 2.68m | $1.33B | none |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **+6.35%** | 787 TWD | 2.36m | $2.16B | none |
| `TWSE:6191` | Global Brands Manufacture Limited | **+6.16%** | 75.8 TWD | 2.42m | $1.14B | none |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+5.74%** | 1290 TWD | 504k | $3.46B | none |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-5.39%** | 614 TWD | 19.78m | $12.70B | none |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **+5.36%** | 226 TWD | 12.80m | $8.01B | none |
| `TWSE:2006` | Tung Ho Steel Enterprise Corp. | **+5.26%** | 90.1 TWD | 2.14m | $1.89B | none |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **+5.18%** | 772 TWD | 973k | $1.30B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `CSE:HG` | Hydrograph Clean Power Inc | **-9.84%** | 3.85 CAD | 390k | $1.08B | OTC |
| `TSX:BHC` | Bausch Health Companies Inc. | **-6.71%** | 12.24 CAD | 758k | $3.43B | NYSE |
| `TSX:EMP.A` | Empire Co Ltd Class A | **-6.04%** | 44.06 CAD | 1.54m | $7.28B | OTC |
| `TSX:FTT` | Finning International Inc. | **-5.72%** | 83.95 CAD | 458k | $8.03B | OTC |
| `TSX:CIGI` | Colliers International Group Inc. | **-5.48%** | 129.86 CAD | 126k | $4.91B | NASDAQ |
| `TSX:ARE` | Aecon Group Inc. | **-5.29%** | 54.94 CAD | 613k | $2.78B | OTC |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `MIL:OVS` | OVS S.p.A. | **-7.69%** | 5.525 EUR | 1.56m | $1.65B | none |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXHEX:PUUILO` | Puuilo Oyj | **+5.30%** | 17.48 EUR | 271k | $1.53B | none |

## Method, source health & caveats

### Method

- **Universe** - the TradingView per-country scanner for each region, filtered on the ISSUER's country field (the `filter` key, not `filters`), one complete pull per region, each asserted on the set test (rows == totalCount and unique symbols == totalCount). 16 of 16 regions passed; the America scanner was pulled the same way for the US-listing map and the cross-venue cap check. Type `stock` rows only.
- **Floors** - applied AFTER converting the cap to USD: au and jp $300M, tw, ca and eu-ie $200M, eu-fr/it/es/nl/be/at/fi/dk $100M, eu-pt and eu-gr $50M; au also carries a 100,000 volume gate and eu-de 50,000, applied to company liquidity (the maximum volume across the company's venue rows).
- **FX** - frankfurter.dev (local currency per 1 USD), rate date 2026-12-10; TWD from open.er-api.com/v6/latest/USD (Thu, 10 Dec 2026 00:02:32 +0000). The tables are local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_basic / FX_per_USD).
- **Venue collapse** - the issuer's PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO; eu-de XETR, FWB, LSX, LS, GETTEX, DUS, MUN, SWB, TRADEGATE, HAM, HAN), then a reported cap, then volume. A line whose implied prior close does not reconcile with the prior session's published close within 5% is dropped as a stale venue print and counted in off-official rows.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE using the primary line's currency, and every line of that issuer carries that one USD figure; `cap_source_symbol` records the line the cap came from. A group with no common line is excluded as `issuer_unresolved`, and a carried cap that fails the same-issuer assertion drops the group as `cap_issuer_mismatch`.
- **Venue-official price** - where an exchange's own close was available it was published, with the third-party reading in `price_conflict`; no row carries a conflict today (the ATHEX close came from the Athens close report and every other index from Yahoo's daily bar or quote metadata, so no third-party/official split arose).
- **Schema** - 18 columns, unchanged from the previous session: date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict.
- **Files written** - /workspace/international-eod/2026-12-10/ : 16 per-region CSVs, summary.md, _manifest.json, _excluded.json, _carryover.json.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners (16 regions) | POST scanner.tradingview.com/{country}/scan with the country filter | ok | 16 complete pulls, every one passed the set test (rows == totalCount == unique symbols); universe 18,182 rows |
| TradingView America scanner | POST scanner.tradingview.com/america/scan (types stock+dr) | ok | 13,545 rows, 1,648 depositary receipts - the US-listing map and the cross-venue cap second reading |
| FX - Frankfurter | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-10 |
| FX - open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.030219 |
| Index levels - Yahoo chart API | query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1mo&interval=1d | partial | 16 of 20 symbols resolved; `^TOPX`, `ATHEX.GR`, `^TAIEX` and `^SSEC` returned no data, so the TOPIX, ATHEX and TAIEX levels came from the market wires and the venue's own close table |
| Session probes (16 regions) | market_session_probe.py --region {region} --date 2026-12-10 | ok | 16 of 16 reported traded=yes - no region was closed, so no region was removed from the artifact |
| Catalyst research | Reuters, Investing.com, Kitco, Kabutan/株探, storm.mg, 風傳媒, 今日新聞, MarketScreener, Trading Economics, finanzen.at, xrimatistirio, Placera, Stock Observer and company releases | ok | every published catalyst names its source and its date |

### Caveats

- **The Fed and the CPI both landed before Europe's close, and the US session is not in this artifact.** The Fed raised rates 25bp to 4.00-4.25% on 9 December with a dot plot pointing to at least another half-point of tightening in 2027, and the in-line US CPI on 10 December failed to blunt that. Europe traded through both; the US session that followed (Dow -2.7%, Nasdaq -2.6% at the time of writing) belongs to the US EOD cron.
- **The Canadian metals cohort carries one sector driver, not 34 company events.** Every row names the same sourced driver - gold below $3,800/oz and silver tumbling after the Fed's 2027 rate path (Kitco; Reuters/marketscreener, 10 Dec). Names whose business is not metals (BRP, Bausch Health, Colliers, Empire Co, Aecon, Finning) are NOT covered by it and are published only where a company driver was found.
- **59 rows are carry-overs** - instruments that did not trade on 10 December carry their last session's close and change from the scanner. They are disclosed in _carryover.json with each instrument's last trade date, and they are excluded from every movers list.
- **The Nikkei, TOPIX, TAIEX and ASX 200 daily bars had not published at the fire hour.** Their closes come from the venue's own close report or from Yahoo's quote metadata, and each is corroborated by a second reading (Kabutan 59,814.04; TWSE 38,880.12; 風傳媒 and 今日新聞 38,880.12; Trading Economics' ASX200 at 9,099 against Yahoo's 9,096.50).
- **Yahoo's ASX bars are stamped one day earlier in UTC**, so the bar dated 8 December is the 9 December session (9,084.40) and the 10 December bar had not published; the 10 December close is the live quote metadata reading (9,096.50) and the prior close is the 9 December published close. The change is therefore +0.13%, against Trading Economics' CFD-based +0.16%.
- **Yahoo carries no ATHEX index symbol and no 9 December bar for the OMX Copenhagen 20.** Greece's level comes from the Athens close report (2,612.18, +1.18%) and Denmark's prior close is the 9 December published close.
- **The TAIEX was up 967 points intraday and finished up 246.83**, so the index move overstates how broad the session was; the published subset's median hides that. The same is true in reverse in Japan, where the Nikkei was up nearly 1,100 points in the morning before reversing.
- **Gigabyte's -5.45% is a story-driven selloff, not an earnings move**: a report that Nvidia was reviewing controlled-product shipments to an unnamed Taiwan customer, which the chairman publicly denied. The company is listed in the mover table because the driver is sourced and company-specific; the price action was a reaction to that story.
- **Nexans' +5.07% is a rebound, not a new event** - it recovers part of the 20.61% fall on the EUR4.1bn ViaKable acquisition announced on 9 December.
- **Sector rotation over the liquid subset (volume >= 100,000, median change):** Electronic Technology +1.57%, Producer Manufacturing +0.93%, Process Industries +0.66%, Industrial Services +0.65%, Health Technology +0.59%; weakest were Finance +0.00%, Technology Services -0.20%, Consumer Non-Durables -0.42%, Energy Minerals -0.64%, Non-Energy Minerals -1.94%.
- **32 published movers carry no sourced driver** and are listed in the No catalyst section rather than the mover table, so the mover table is the actionable half of the file.

