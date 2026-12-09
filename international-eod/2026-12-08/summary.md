# Cron #05 eod-international-daily - Tuesday, 08 December 2026

## TL;DR

- **Global markets split into two sessions: Asia's AI complex bounced, Europe did not.** Taiwan staged a more than 1,000-point swing and closed **TAIEX +0.23% at 38,976.81** with **1,433 advancers against 396 decliners**, Japan closed **above 60,000 for the first time in this move (Nikkei 225 +0.65% to 60,012.33, closing at the session high)** on chip-gear short-covering, and Australia was flat (**ASX 200 -0.07% to 9,135.80**) as the RBA held rates. Europe reversed its early gains into the close ahead of the Fed: **STOXX Europe 600 -0.27% to 653.23**, **CAC 40 -0.43%**, **IBEX 35 -0.51%**, **DAX -0.16%**, and **ATHEX General -0.65% to 2,561.06 in the closing auction**. **4,232 names** were published across the 16 per-region CSVs (4,266 on 7 December, -0.8%).
- **The one consequential move was the rebound in the semiconductor supply chain, and a US trader can reach much of it.** The trigger was Semafor's report that Nvidia's finance team was working urgently to finish its delayed quarterly filing and expected to wrap it up by 9 December, which sparked a wave of short-covering: Japan's chip-gear names led (**Kokusai Electric +11.88%**, **Towa +8.66%**, **Disco +5.51%**, **Tokyo Electron +5.37%**) and **SoftBank Group +7.52% (ADR)** led a broad Asian technology rebound, while Taiwan's limit-up cohort was led by **LandMark Optoelectronics +9.97%**, **Innostar +9.96%**, **Universal Microwave +9.86%**, **Win Semiconductors +9.89%** (October net profit +316.75% year on year) and **Eclat Textile +10.00%** on a 20.66% jump in November sales. The counterweight was Europe, where **thyssenkrupp -10.86% (ADR)** cut its FY2027 outlook, **Durr -16.30%** withdrew 2026 targets, **Schott Pharma -13.43%** issued subdued 2027 guidance, and **Bekaert +6.92%** rose on a possible divestment of its tyre-reinforcement division.
- **The caveat that changes how to read it: the market_cap column is USD while the prices are in the listing currency, and the index move is not the typical name.** Taiwan's median published name rose **+1.40%** against an index up only 0.23% (the index is TSMC-heavy and TSMC itself fell 0.47%), Japan's median was **-0.08%** against a Nikkei up 0.65%, Germany's was **-0.35%** against a DAX down 0.16%, and only Greece (**-0.39%**) and Finland (**-0.34%**) had a median materially worse than their index. Two more reads: **73 rows are carry-overs** (instruments that did not trade carry their last session's close and change, and are excluded from every movers list), and **the TAIEX change had to be recomputed by hand** because the quote feed's prior close for the TAIEX is still 4 December's - the published +0.23% is computed on the 7 December close of 38,886.28.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1541 | 1541 | 297 | $300M + vol >= 100,000 | 4 | 1218 | 21 | 1 | 0 | 0 | 0 |
| jp | 3 | 3899 | 3875 | 1371 | $300M | 3 | 2500 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2348 | 2348 | 811 | $200M | 57 | 1480 | 0 | 0 | 0 | 4 | 0 |
| ca | 3 | 4210 | 2692 | 591 | $200M | 59 | 1896 | 0 | 146 | 0 | 34 | 0 |
| eu-de | 1 | 4259 | 712 | 113 | $300M + vol >= 50,000 | 8 | 399 | 192 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 536 | 536 | 260 | $100M | 2 | 274 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 377 | 377 | 176 | $100M | 2 | 199 | 0 | 0 | 0 | 7 | 0 |
| eu-es | 1 | 228 | 228 | 130 | $100M | 23 | 75 | 0 | 0 | 0 | 20 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 75 | $100M | 1 | 26 | 0 | 0 | 0 | 1 | 0 |
| eu-at | 1 | 64 | 64 | 51 | $100M | 0 | 13 | 0 | 0 | 0 | 1 | 0 |
| eu-pt | 1 | 31 | 31 | 26 | $50M | 0 | 5 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 18 | 18 | 16 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 189 | 189 | 102 | $100M | 3 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 132 | 132 | 83 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| **total** | 21 | 18145 | 13056 | **4232** | | 163 | 8300 | 213 | 148 | 0 | 73 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,232** against 4,266 on 7 December (-0.8%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 9,135.80 | -6.30 / -0.07% | 2026-12-08 | the market-recap bridge (Yahoo) and Yahoo's own 8 December daily bar agreeing, with ABC's live close report at 9,136 ('down 0.1%') - TradingEconomics' CFD page printed 9,144, the third-party value |
| jp | Nikkei 225 | 60,012.33 | +388.97 / +0.65% | 2026-12-08 | the market-recap bridge (Yahoo) with CNBC agreeing exactly, plus Kabutan's close report (60,012.11) and the Armenpress market table (60,012.33) |
| jp | TOPIX | 3,893.24 | +0.36 / +0.01% | 2026-12-08 | Kabutan's session pages and the Armenpress market table - a press-only level: no Yahoo symbol carries the TOPIX |
| tw | TAIEX | 38,976.81 | +90.53 / +0.23% | 2026-12-08 | TWSE's own close via Focus Taiwan-CNA and the UURL session report (turnover NT$608.7bn, 1,433 advancers). The bridge's own change field is stale - it compares against 40,963.50, the 4 December close - so the change here is computed on the published 7 December close of 38,886.28 |
| ca | S&P/TSX Composite | 35,425.11 | +126.99 / +0.36% | 2026-12-08 | the market-recap bridge (Yahoo) with the Globe and Mail's markets page agreeing exactly (35,425.11, +126.99) and Yahoo's own daily bar; Bloomberg showed 35,456.37 at 15:06 ET |
| eu-de | DAX | 25,758.99 | -40.37 / -0.16% | 2026-12-08 | the market-recap bridge (Yahoo) with Yahoo's own daily bar and The Edge's European close table agreeing (Xetra close) |
| eu-fr | CAC 40 | 8,310.46 | -36.29 / -0.43% | 2026-12-08 | the market-recap bridge (Yahoo) with CNBC agreeing exactly and Il Sole 24 Ore Radiocor's close report (8,310.46) |
| eu-it | FTSE MIB | 49,765.30 | +2.30 / +0.00% | 2026-12-08 | the market-recap bridge (Yahoo) with Yahoo's own daily bar and Il Sole 24 Ore Radiocor's close report agreeing exactly |
| eu-es | IBEX 35 | 19,399.80 | -98.60 / -0.51% | 2026-12-08 | the market-recap bridge (Yahoo) with Yahoo's own daily bar and The Edge's close report at 19,399.80 in Madrid's closing auction. Radiocor printed 19,415.66 (-0.42%) - the third-party reading |
| eu-nl | AEX | 1,122.37 | -0.56 / -0.05% | 2026-12-08 | the market-recap bridge (Yahoo) with Yahoo's own daily bar and The Edge's close table agreeing exactly |
| eu-be | BEL 20 | 6,272.46 | +10.49 / +0.17% | 2026-12-08 | the market-recap bridge (Yahoo) with Yahoo's own daily bar and TradingEconomics' Belgium page agreeing exactly |
| eu-at | ATX | 6,297.30 | -6.84 / -0.11% | 2026-12-08 | the market-recap bridge (Yahoo) with TradingEconomics' Austria page agreeing exactly |
| eu-pt | PSI 20 | 9,650.92 | -37.51 / -0.39% | 2026-12-08 | the market-recap bridge (Yahoo) with TradingEconomics' Portugal page agreeing exactly |
| eu-ie | ISEQ All Share | 14,514.03 | -45.02 / -0.31% | 2026-12-08 | the market-recap bridge (Yahoo) with TradingEconomics' Ireland page agreeing exactly |
| eu-fi | OMX Helsinki 25 | 6,171.21 | -36.10 / -0.58% | 2026-12-08 | the market-recap bridge (Yahoo) with TradingEconomics' Finland page and Yahoo's own daily bar agreeing exactly |
| eu-dk | OMX Copenhagen 20 | 1,660.85 | -2.23 / -0.13% | 2026-12-08 | the market-recap bridge (Yahoo) with TradingEconomics' Denmark page agreeing exactly |
| eu-gr | ATHEX General | 2,561.06 | -16.86 / -0.65% | 2026-12-08 | euro2day's close report - the closing auction printed a new low of 2,560.88 and the index ended at 2,561.06, -0.65% - with TradingEconomics' Greece page agreeing; Yahoo carries no ATHEX index symbol, so the level is press-only |
| * | STOXX Europe 600 | 653.23 | -1.76 / -0.27% | 2026-12-08 | the market-recap bridge (Yahoo) with Yahoo's own daily bar and The Edge's European close table agreeing exactly |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 297 | +0.16% | 152 / 116 / 29 | -14.13% | +8.87% |
| jp | 1371 | -0.08% | 618 / 704 / 49 | -8.66% | +11.88% |
| tw | 811 | +1.40% | 621 / 159 / 31 | -9.97% | +10.00% |
| ca | 591 | +0.00% | 229 / 289 / 73 | -10.43% | +10.14% |
| eu-de | 113 | -0.35% | 38 / 74 / 1 | -16.30% | +2.62% |
| eu-fr | 260 | +0.00% | 112 / 120 / 28 | -10.91% | +10.33% |
| eu-it | 176 | +0.00% | 70 / 85 / 21 | -22.30% | +5.82% |
| eu-es | 130 | +0.00% | 33 / 63 / 34 | -2.78% | +8.52% |
| eu-nl | 55 | -0.16% | 20 / 34 / 1 | -3.48% | +1.76% |
| eu-be | 75 | +0.00% | 32 / 37 / 6 | -3.57% | +6.92% |
| eu-at | 51 | +0.00% | 19 / 20 / 12 | -9.49% | +4.65% |
| eu-pt | 26 | +0.00% | 8 / 12 / 6 | -1.42% | +1.77% |
| eu-ie | 16 | -0.13% | 7 / 8 / 1 | -3.41% | +7.32% |
| eu-fi | 102 | -0.34% | 33 / 59 / 10 | -10.18% | +9.94% |
| eu-dk | 75 | +0.00% | 32 / 37 / 6 | -7.63% | +3.38% |
| eu-gr | 83 | -0.39% | 20 / 51 / 12 | -5.47% | +2.33% |

**The index move and the typical name disagree everywhere it matters.** Taiwan's rebound was broad at the small-cap end - a **+1.40% median** with 621 names up against 159 down - while the TAIEX rose only 0.23% because TSMC, the index's heaviest weight, actually fell 0.47% to NT$2,130. **Japan was the mirror image**: the Nikkei closed at its session high above 60,000 but the median published name was **-0.08%**, with 618 names up against 704 down, so the index was carried by the chip-gear complex and the market underneath it was flat to lower. **Europe was mixed rather than directional**: Italy, France, Spain, Belgium, Portugal, Denmark and Canada all printed a 0.00% median against indexes that moved between -0.65% and +0.36%. **Germany was the worst of the large markets** (-0.35% median) as the industrials took the guidance cuts, and **Australia was a coin-toss** (+0.16% median, 152 names up against 116 down) with the banks up on the RBA hold and the lithium and rare-earth names down on the UBS downgrade.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to the No catalyst section. Of the **60** names that cleared the gate, **35** carry a sourced driver and are published below; the other **25** are in the No catalyst section.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:MP1` | Megaport Ltd. | **-14.13%** | 12.09 AUD | 3.28m | $2.20B | OTC | **A security incident disrupted the services of its cloud platform Latitude.sh and the company halted trading** - Megaport was the worst performer in the ASX 200, losing 14.1% (ABC News live blog, 8 Dec) |
| `ASX:WTC` | Wisetech Global Ltd. | **-10.39%** | 54.87 AUD | 22.11m | $13.43B | ADR | **Founder and executive director Richard White entered a new collar derivative and borrowing facility with Macquarie Bank covering 22 million shares**, and Macquarie was reported to have sold 17.8 million borrowed shares in an institutional bookbuild - the shares tumbled on 12 times normal volume (TopShares; AFR, 8 Dec) |
| `ASX:LTR` | Liontown Limited | **-5.45%** | 0.52 AUD | 44.50m | $1.15B | OTC | **UBS wound back its lithium price forecast** and the lithium names were sold - Liontown -5.45% to A$0.52, with the rare-earth names also in the doghouse (Market Updates end-of-day report; AFR, 8 Dec) |
| `ASX:PLS` | PLS Group Limited | **-5.28%** | 2.51 AUD | 41.18m | $5.63B | OTC | **UBS wound back its lithium price forecast** and the lithium names were sold - Pilbara -5.28% to A$2.51, with the rare-earth names also in the doghouse (Market Updates end-of-day report; AFR, 8 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:6525` | Kokusai Electric Corporation | **+11.88%** | 5621 JPY | 16.73m | $7.43B | none | **no company-specific release found - the chip-gear complex rebounded**: Semafor reported that Nvidia's finance team was working urgently to finish its quarterly filing and now expected to wrap it up by 9 December, which sparked a wave of short-covering in semiconductor shares; Kokusai led the TSE percentage gainers (Kabutan, 8 Dec) |
| `TSE:6315` | Towa Corporation | **+8.66%** | 2660 JPY | 5.88m | $1.15B | OTC | **no company-specific release found - the chip-gear complex rebounded** on the report that Nvidia was on track to complete its quarterly filing by 9 December; Towa was the TSE's second-best percentage gainer (Kabutan, 8 Dec) |
| `TSE:2782` | Seria Co., Ltd. | **-8.66%** | 3640 JPY | 1.24m | $1.87B | none | **November same-store sales rose just 1.6% year on year**, a marked slowdown from the high single digits and double digits of prior months, and company-wide sales growth slowed to 5.3% from 10.5% (Kabutan, 8 Dec) |
| `TSE:3994` | Money Forward, Inc. | **-8.41%** | 6150 JPY | 697k | $2.32B | none | **no company-specific release found - the consumer and restaurant names were sold together**: the Tokyo close report flags sharp drops in Money Forward, CTI Engineering and Saizeriya, with Keisei, Yoshinoya and Yamazaki Baking also sliding (Kabutan, 8 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **+7.52%** | 3362 JPY | 112.86m | $111.11B | ADR | **SoftBank jumped 7.52% to Y3,362, leading a broad Asian technology rebound that erased a chip-driven slump at the open** (Yahoo Finance, 8 Dec) |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+6.64%** | 4527 JPY | 1.47m | $2.54B | OTC | **no company-specific release found - the chip-gear complex rebounded**: Semafor reported Nvidia was working urgently to finish its quarterly filing and expected to wrap it up by 9 December, and the report sparked a wave of short-covering in semiconductor shares (Kabutan, 8 Dec) |
| `TSE:7581` | Saizeriya Co., Ltd. | **-5.64%** | 8360 JPY | 363k | $2.69B | none | **no company-specific release found - the consumer and restaurant names were sold together**: the Tokyo close report flags sharp drops in Saizeriya along with Money Forward and CTI Engineering, with Keisei, Yoshinoya and Yamazaki Baking also sliding (Kabutan, 8 Dec) |
| `TSE:6323` | Rorze Corporation | **+5.60%** | 3000 JPY | 2.14m | $3.11B | none | **no company-specific release found - the chip-gear complex rebounded** on the report that Nvidia was working urgently to finish its quarterly filing and expected to wrap it up by 9 December (Kabutan, 8 Dec) |
| `TSE:9009` | Keisei Electric Railway Co., Ltd. | **-5.57%** | 1525 JPY | 2.09m | $5.10B | OTC | **no company-specific release found - the consumer and restaurant names were sold together**: the Tokyo close report flags Keisei falling with Yoshinoya and Yamazaki Baking, alongside sharp drops in Money Forward and Saizeriya (Kabutan, 8 Dec) |
| `TSE:6146` | Disco Corporation | **+5.51%** | 47660 JPY | 2.55m | $30.51B | OTC | **DISCO posted a steep gain** as chip-gear shares short-covered on the report that Nvidia's finance team was working urgently to finish its quarterly filing and expected to wrap it up by 9 December (Kabutan, 8 Dec) |
| `TSE:8035` | Tokyo Electron Ltd. | **+5.37%** | 8783 JPY | 22.96m | $120.71B | ADR | **Tokyo Electron reversed an early-morning drop to post a sharp gain**, buying against the report that Nvidia was on track to complete its quarterly filing by 9 December (Kabutan, 8 Dec) |
| `TSE:7735` | SCREEN Holdings Co., Ltd | **+5.04%** | 7936 JPY | 4.00m | $8.77B | none | **no company-specific release found - the chip-gear complex rebounded** on the report that Nvidia was working urgently to finish its quarterly filing and expected to wrap it up by 9 December (Kabutan, 8 Dec) |
| `TSE:6507` | Sinfonia Technology Co., Ltd. | **+5.04%** | 10220 JPY | 266k | $1.71B | none | **no company-specific release found - the chip-gear complex rebounded** on the report that Nvidia was working urgently to finish its quarterly filing and expected to wrap it up by 9 December (Kabutan, 8 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:1476` | Eclat Textile Co., Ltd. | **+10.00%** | 401.5 TWD | 4.26m | $3.04B | none | **November sales rose 20.66% year on year** and the shares closed at the 10% daily limit, NT$401.50 (Focus Taiwan-CNA, 8 Dec) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **+9.97%** | 1655 TWD | 4.67m | $4.64B | none | **hit the daily limit-up** - the optical-communications name was named among the limit-up cohort as wider adoption of AI vision technology in production lines and end-user applications drew investors to related suppliers (Taiwan News citing Yahoo Stocks; TVBS, 8 Dec) |
| `TPEX:7828` | Innostar Service Inc | **+9.96%** | 1380 TWD | 188k | $1.54B | none | **hit the daily limit-up** - the semiconductor testing-equipment maker was named among the day's limit-up names (Taiwan News citing Yahoo Stocks, 8 Dec) |
| `TPEX:3105` | Win Semiconductors Corp. | **+9.89%** | 578 TWD | 33.35m | $6.74B | none | **reversed the prior day's limit-down by staying locked at the upper limit of NT$578 on 32,900 lots** after reporting October net profit after tax of NT$846 million, up 316.75% year on year (EPS NT$2 against NT$0.48), and November revenue of NT$2.104 billion, up 29.85% year on year to a near five-year high, on low-earth-orbit satellite and AI-datacentre optical demand (UURL; Focus Taiwan-CNA, 8 Dec) |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **+9.86%** | 1615 TWD | 3.50m | $3.07B | none | **hit the daily limit-up** - the satellite-component maker was named among the day's limit-up cohort (Taiwan News citing Yahoo Stocks, 8 Dec) |
| `TWSE:1477` | Makalot Industrial Co., Ltd. | **+9.82%** | 274 TWD | 3.99m | $1.87B | none | **November revenue rose 15.82%** and the shares closed at the 10% daily limit, NT$274 (Focus Taiwan-CNA, 8 Dec) |
| `TWSE:2395` | Advantech Co., Ltd. | **+8.10%** | 654 TWD | 3.68m | $15.94B | none | **touched the upper limit intraday** as post-quantum-cryptography and industrial-computer names led the session - some industrial-computer makers reported November revenue growth close to double, helped by the convergence of edge AI, physical AI and PQC security (UURL, 8 Dec) |
| `TWSE:5434` | Topco Scientific Co., Ltd. | **+7.48%** | 438 TWD | 1.10m | $2.42B | none | **November consolidated revenue of NT$8.62 billion, up 50.13% year on year** (and up 5.26% month on month), with January-November revenue up about 30% on overseas orders (Digitimes; urgent.news, 8 Dec) |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **+6.06%** | 332.5 TWD | 10.23m | $1.78B | none | **no company-specific release found - the AI-vision trade**: wider adoption of AI vision technology in production lines and end-user applications drew investor attention to related suppliers (TVBS via Taiwan News, 8 Dec) |
| `TWSE:3563` | MACHVISION, Inc. | **+5.58%** | 568 TWD | 499k | $1.04B | none | **no company-specific release found - the AI-vision trade**: wider adoption of AI vision technology in production lines and end-user applications drew investor attention to related suppliers (TVBS via Taiwan News, 8 Dec) |
| `TWSE:1319` | Tong Yang Industry Co., Ltd. | **+5.03%** | 68.9 TWD | 1.43m | $1.18B | none | **November consolidated revenue of NT$2.202 billion set a new high for the year**, with the eleven-month total at NT$21.568 billion (Tong Yang Industries release, 7 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:GRGD` | Groupe Dynamite Inc. | **+8.63%** | 64.29 CAD | 1.12m | $4.52B | OTC | **third-quarter profit of C$118.2 million (from C$81.5 million a year earlier), EPS of C$1.05 against 71 cents, and revenue of C$462.5 million from C$363.0 million with comparable store sales up 11.3%**; the company raised full-year revenue growth guidance to 28.0-29.0% from 25.0-27.0% and declared a special cash dividend of C$2.05 a share (Canadian Press; company release, 8 Dec) |
| `TSX:BB` | BlackBerry Limited | **+8.56%** | 15.85 CAD | 4.81m | $6.01B | NYSE | **no company-specific release found - the technology complex extended its gains**: BlackBerry reached a new 52-week high as the TSX rose on technology shares (MarketBeat instant alert; MarketScreener Canada, 8 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:DUE` | Durr AG | **-16.30%** | 13.76 EUR | 1.21m | $1.23B | none | **cut its 2026 EBIT margin forecast before extraordinary effects to 4.0-5.0% from 5.0-6.5%** because of additional operating costs at BBS Automation, and lowered its 2026 order-intake target to EUR3.4-3.9 billion from EUR3.8-4.2 billion - the shares broke to a 14-year low (Durr Group press release, 8 Dec; fuw.ch) |
| `XETR:1SXP` | SCHOTT Pharma AG & Co. KGaA | **-13.43%** | 18.18 EUR | 262k | $3.43B | OTC | **issued subdued targets for 2027** and the shares shed more than 13% (MarketScreener, 8 Dec) |
| `XETR:TKA` | thyssenkrupp AG | **-10.86%** | 9.952 EUR | 7.74m | $7.54B | ADR | **guided FY2027 adjusted operating profit to EUR600 million-EUR1 billion, below the EUR1.17 billion an LSEG poll expected, and expects to burn cash for a second consecutive year** (negative free cash flow of EUR400-700 million over 2026-27, including up to EUR400 million of restructuring costs); Bank of America's Jason Fairclough called it 'clearly disappointing to the market' and Citi flagged the outlook as a key drag on the earnings outlook (Reuters, 8 Dec) |

### eu-fr

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-it

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-es

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-nl

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:BEKB` | Bekaert SA | **+6.92%** | 45.6 EUR | 120k | $2.20B | none | **mandated Morgan Stanley to examine strategic options for its Rubber Reinforcement division**, with Mergermarket and De Tijd reporting that the Belgian industrial group is considering a sale or spin-off of the tyre-reinforcement business; the stock was up over 6% in early trading and closed +6.92% at EUR45.60 (MarketScreener, 8 Dec) |

### eu-at

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-pt

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-ie

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **-10.18%** | 7.85 EUR | 11.15m | $1.67B | ADR | **completed a directed share issue of about 10 million treasury shares through an accelerated bookbuild, raising approximately EUR82.5 million** (announced 7 December 23:59 EET, with Jefferies, Danske Bank and Nordea as joint global coordinators) - the dilution is the driver (MarketScreener; company release, 8 Dec) |

### eu-dk

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-gr

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -59% or a +24% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:STP | Step One Clothing Limited | **+53.85%** | 0.2 | 2.50m | $15.85M | below the au cap floor |
| ASX:BIT | Biotron Limited | **-50.00%** | 0.001 | 5.83m | $3.66M | below the au cap floor |
| ASX:HPC | Hydration Pharmaceuticals Company Limited | **+50.00%** | 0.003 | 333k | $1.06M | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:462A | FUNDINNO, Inc. | **+30.86%** | 212 | 2.39m | $24.09M | below the jp cap floor |
| TSE:4260 | Hybrid Technologies Co.,Ltd. | **+19.29%** | 334 | 8.16m | $20.03M | below the jp cap floor |
| TSE:4238 | Miraial Co., Ltd. | **+18.02%** | 1958 | 1.56m | $93.33M | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6475 | Assem Technology Co., Ltd. | **+53.92%** | 78.5 | 1.01m | $55.66M | below the tw cap floor |
| TPEX:6639 | Grand Green Energy Corp. | **+23.14%** | 1.49 | 2.67m | $2.11M | below the tw cap floor |
| TPEX:7796 | Microip, Inc. | **+15.53%** | 53.2 | 248k | $32.05M | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:MATA | Matador Technologies Inc. | **+100.00%** | 0.01 | 11.56m | $0.52M | below the ca cap floor |
| CSE:SYAI | Syntheia Corp. | **+100.00%** | 0.01 | 758k | $0.41M | below the ca cap floor |
| TSXV:GCUC | Green Canada Uranium Corp. | **+45.45%** | 0.08 | 166k | $1.33M | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:HGEA | hGears AG | **+73.08%** | 0.45 | 399k | $2.93M | below the eu-de cap floor |
| XETR:SNG | SINGULUS TECHNOLOGIES AG | **+17.88%** | 35.6 | 321k | $291.40M | below the eu-de cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **-7.05%** | 0.409 | 114k | $12.57M | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALREE | REED | **-25.00%** | 0.0012 | 22.91m | $3.13M | below the eu-fr cap floor |
| EURONEXT:ALNEV | Neovacs SA | **-16.81%** | 0.0292 | 9.85m | $0.07M | below the eu-fr cap floor |
| EURONEXT:EKI | Ekinops SA | **+10.25%** | 2.85 | 254k | $75.79M | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:AEF | Aeffe S.p.A. | **+29.69%** | 0.083 | 574k | $6.83M | below the eu-it cap floor |
| MIL:GRN | Green Oleo S.P.A. | **+24.44%** | 0.555 | 154k | $15.65M | below the eu-it cap floor |
| MIL:VNT | Vantea Smart S.p.A. | **+7.04%** | 0.76 | 124k | $9.89M | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:CITY | Club De Futbol Intercity SAD | **-5.95%** | 0.0079 | 5.00m | $3.70M | below the eu-es cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:NYXH | Nyxoah SA | **+6.12%** | 0.78 | 118k | $81.18M | below the eu-be cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:OPTOMED | Optomed Oyj Class A | **-6.18%** | 1.426 | 146k | $34.67M | below the eu-fi cap floor |
| OMXHEX:EAGLE | Eagle Filters Group Plc Class A | **-5.36%** | 0.06 | 288k | $20.06M | below the eu-fi cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:DADC | Danish Aerospace and Defence Company A/S | **-10.20%** | 2.51 | 286k | $7.80M | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:GYG` | Guzman y Gomez Ltd. | **-6.04%** | 25.03 AUD | 460k | $1.75B | none |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:4588` | Oncolys BioPharma, Inc. | **-6.33%** | 9330 JPY | 1.47m | $1.84B | none |
| `TSE:9960` | Totech Corporation | **-5.28%** | 4485 JPY | 117k | $1.23B | none |
| `TSE:4478` | freee K.K. | **-5.11%** | 2844 JPY | 726k | $1.12B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TWSE:6919` | Caliway Biopharmaceuticals Co Ltd | **+10.00%** | 75.9 TWD | 11.60m | $3.26B | none |
| `TWSE:6691` | YANKEY ENGINEERING Co. LTD. | **+9.91%** | 588 TWD | 989k | $2.17B | none |
| `TWSE:6191` | Global Brands Manufacture Limited | **+7.16%** | 73.3 TWD | 2.60m | $1.09B | none |
| `TPEX:6274` | Taiwan Union Technology Corporation | **-7.10%** | 693 TWD | 15.81m | $6.77B | none |
| `TPEX:8069` | E Ink Holdings Inc | **+6.72%** | 127 TWD | 7.94m | $4.17B | none |
| `TPEX:1785` | Solar Applied Materials Technology Corp. | **+6.63%** | 82 TWD | 5.70m | $1.39B | none |
| `TWSE:2377` | Micro-Star International Co., Ltd. | **+6.53%** | 130.5 TWD | 5.36m | $3.14B | none |
| `TWSE:3706` | MiTAC Holdings Corp. | **+6.51%** | 60.5 TWD | 8.34m | $2.66B | none |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+6.32%** | 4880 TWD | 712k | $20.32B | none |
| `TPEX:3163` | Browave Corporation | **+6.28%** | 397.5 TWD | 5.28m | $1.07B | none |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **-6.08%** | 394 TWD | 13.39m | $2.11B | none |
| `TWSE:6446` | PharmaEssentia Corp. | **+6.05%** | 1315 TWD | 3.30m | $15.51B | none |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **+5.30%** | 38.75 TWD | 3.41m | $1.46B | none |
| `TPEX:6223` | MPI Corporation | **-5.27%** | 4225 TWD | 1.21m | $13.25B | none |
| `TWSE:6805` | Fositek Corp. | **-5.26%** | 1620 TWD | 2.07m | $3.55B | none |
| `TPEX:8299` | Phison Electronics Corp. | **-5.14%** | 1660 TWD | 3.55m | $11.75B | none |
| `TWSE:2312` | Kinpo Electronics, Inc. | **-5.07%** | 24.35 TWD | 22.43m | $1.15B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:VZLA` | Vizsla Silver Corp. | **-5.47%** | 4.49 CAD | 753k | $1.18B | NYSE |
| `CSE:HG` | Hydrograph Clean Power Inc | **+5.00%** | 4.2 CAD | 179k | $1.02B | OTC |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXCOP:AMBU_B` | Ambu A/S Class B | **-7.63%** | 91.45 DKK | 1.66m | $3.81B | none |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ATHEX:MOH` | MOTOR OIL (HELLAS) CORINTH REFINERIES S.A. | **-5.47%** | 56.2 EUR | 208k | $7.12B | ADR |


## Method, source health & caveats

### Method

- **Universe** - the per-country TradingView scanner, server-side filtered on the *issuer's* country, type=stock, **one complete pull per region**; every pull was asserted on the set test (rows returned == unique symbols == totalCount), and a truncated or paged pull would have been rejected rather than published. The 16 pulls returned **23,807 rows** in total, the type=stock deduplicated issuer-country universe is **18,116 rows**, and the America pull (stock + dr, 13,416 rows, 1,655 depositary receipts) supplies the us_listing column and the cross-venue cap check. One implementation note for the next run: the scanner's filter key is **filter (singular)** - a body that sends the plural key is accepted with HTTP 200 and the filter is **silently ignored**, which would have published a Germany file 10x too fat and an Austria file with 1,147 rows instead of 64.
- **Session verification** - the exchange-session probe was run for all 16 regions against the venues' own session bars and **every region returned a 2026-12-08 session**, so no region was excluded as closed; an unconfirmed closure is never a licence to skip a market.
- **Floors, applied after the cap conversion** - au $300M + volume >= 100,000; jp $300M; tw $200M; ca $200M; eu-de $300M + volume >= 50,000; eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at $100M; eu-ie $200M; eu-fi, eu-dk $100M; eu-pt, eu-gr $50M.
- **FX** - Frankfurter, rate date **2026-12-08**, local currency per 1 USD (EUR 0.922, JPY 160.66, GBP 0.76978, AUD 1.5202, CAD 1.4262, DKK 6.8909), with **TWD 32.988533** from open.er-api.com (updated Tue, 08 Dec 2026 00:02:31 UTC). The conversion is a **division** - usd_cap = market_cap_local / rate_per_usd - and the archive's per-region row counts land within ~1% of the previous session, which is the check that catches a flipped direction.
- **Venue collapse** - the issuer's **primary** venue's line wins (not the busiest), and a line whose implied prior close does not reconcile with the prior session's published close within 5% is a stale_venue_print; the off-official count is **0 in every region** today, so no line was dropped on that test. The prior-session anchor is the 7 December published file for each region, and the carry-over walk-back reads **backwards** through 7 December, 4 December, 3 December, 2 December, 1 December, 30 November and 27 November.
- **Cap carrier** - the cap is resolved to the issuer's **primary (common) line**, converted once on that line's own currency, and every line of the issuer carries it with cap_source_symbol recording the carrier; a group with no common line is dropped as issuer_unresolved (146 names, all of them in Canada). A preferred line never outranks the common line on the company-level cap.
- **Cross-venue cap check** - the America scanner's line for the same issuer was compared with the local line's converted cap wherever both exist; the primary line's own cap is published in every case and the cross-venue reading is a check, not an override.
- **Venue-official price rule** - where the exchange's own close was obtained it is the published price and the third-party value is recorded beside it in the index table's source cell; where no official price could be obtained the source's close stands and the price_conflict cell is empty. **No row carries a price_conflict today**: the published closes agreed with their second readings, and the three third-party disagreements (Radiocor's IBEX 35 19,415.66, TradingEconomics' ASX CFD 9,144 and the bridge's stale TAIEX prior close) are index-level readings, disclosed in the index table.
- **CSV schema** - **18 columns** (date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict), unchanged from the previous session; the cap is USD and the prices are in the listing currency, also unchanged.
- **Files written** - international-eod/2026-12-08/: 16 per-region CSVs (au.csv, jp.csv, tw.csv, ca.csv, eu-de.csv, eu-fr.csv, eu-it.csv, eu-es.csv, eu-nl.csv, eu-be.csv, eu-at.csv, eu-pt.csv, eu-ie.csv, eu-fi.csv, eu-dk.csv, eu-gr.csv), summary.md, _manifest.json, _excluded.json, _carryover.json.
- **Sector rotation** - Electronic Technology +1.33% (n=465); Producer Manufacturing +0.51% (n=430); Process Industries +0.43% (n=281); Finance +0.03% (n=683); Technology Services +0.00% (n=237); Commercial Services +0.00% (n=141); Distribution Services +0.00% (n=146); Health Technology -0.18% (n=178); Utilities -0.49% (n=133) - the session's single sector story is the electronics rebound, and everything else sat inside a one-percent band.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner | POST https://scanner.tradingview.com/{au,jp,tw,ca,eu-de,eu-fr,eu-it,eu-es,eu-nl,eu-be,eu-at,eu-pt,eu-ie,eu-fi,eu-dk,eu-gr}/scan with the country filter, range [0,6000], sort name asc | ok (16/16) | 23,807 rows returned; the type=stock deduplicated universe is 18,116 rows; every pull asserted on the set test (rows == unique symbols == totalCount). One body defect found and fixed mid-run: the filter key must be singular, or the filter is silently ignored |
| America scanner | POST https://scanner.tradingview.com/america/scan (stock + dr), range [0,6000] paged on name | ok | 13,416 rows, 1,655 depositary receipts; the source of us_listing and the cross-venue cap check |
| market-session probe | scripts/market_session_probe.py --region <r> --date 2026-12-08 (16 regions) | ok | 16/16 regions returned a 2026-12-08 session bar; no region excluded as closed |
| Frankfurter FX | https://api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-08, local currency per 1 USD; every currency except TWD |
| open.er-api FX | https://open.er-api.com/v6/latest/USD | ok | TWD 32.988533 (Frankfurter carries no TWD), updated Tue, 08 Dec 2026 00:02:31 UTC |
| market-recap bridge (index levels) | get_quotes on ^AXJO, ^N225, ^TWII, ^GSPTSE, ^GDAXI, ^FCHI, FTSEMIB.MI, ^IBEX, ^AEX, ^BFX, ^ATX, PSI20.LS, ^ISEQ, ^OMXH25, ^OMXC20, ^STOXX | ok | 16 of 16 symbols resolved; CNBC agreed exactly on the Nikkei, the DAX and the CAC 40. The bridge's previous_close is stale for ^AXJO and ^TWII (it returns the 4 December close), so every change in the index table is computed on the **published 7 December close**, not on the feed's prior close |
| Yahoo daily bars (index cross-check) | https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1mo&interval=1d | ok (after a 429 burst on the plain egress) | 15 of 16 symbols returned their own 2026-12-08 bar; ^N225 and ^TWII had not published an 8 December daily bar yet, so their levels come from the bridge and the exchange's own close. The chart endpoint needs the sandbox CA certificate; without it the egress returns 429 |
| TradingEconomics country index pages | tradingeconomics.com/{belgium,austria,portugal,ireland,finland,denmark,greece}/stock-market | ok | the independent second reading for seven region levels; all agreed with the bridge to the cent. Its Australia page printed a 9,144 CFD against the official 9,135.80 - the third-party value, disclosed in the index table |
| Market wires and company releases | Focus Taiwan-CNA, UURL, Taiwan News, Reuters, Euro2day, Il Sole 24 Ore Radiocor, Kabutan, ABC News live blog, TopShares, FNArena, AFR, Market Updates, MarketScreener, Digitimes, Canadian Press, Durr Group release, The Edge, Globe and Mail, Armenpress, fuw.ch | ok | the index levels, the breadth reads and every catalyst cell in the movers tables |
| Yahoo dated news API | https://query2.finance.yahoo.com/v1/finance/search?q=<symbol>&newsCount=10 | ok but empty | the endpoint answered for all 36 symbols tried and returned an empty news array for every one of them, so it could not attribute the unsourced movers; those names are in the No catalyst section |

### Caveats

- **The unit convention changes every number in the file**: market_cap is USD, the prices are in the listing currency named by the currency column, and change_pct is a percentage.
- **One trigger, very different shapes.** The Nvidia filing report produced a chip-gear short-covering rally in Japan and a limit-up cohort in Taiwan, but the median published name in Japan was **-0.08%** against a Nikkei up 0.65%, and Taiwan's **+1.40%** median sat far above its 0.23% index gain. A reader who takes the index level as the name-level outcome misreads both markets.
- **73 rows are carry-overs**: instruments that did not trade today carry their last session's close and their last session's change, which is true of the instrument but false as a statement about the day. They are listed in _carryover.json with each one's last trade date and are excluded from every movers list. Canada accounts for 34 of them and Spain for 20.
- **The mover gate is a cap gate as well as a move gate**: volume >= 100,000, market cap >= $1bn and a move of 5% or more. **60** published names cleared it and **35** carried a sourced driver; the other **25** are published under the No catalyst section, because no driver was sourced for them. Taiwan is the extreme case - 28 names cleared the gate, 11 carry a sourced driver and 17 are published without one, because the day's Taiwanese movers are mid-cap AI-hardware and component names whose individual releases could not be sourced.
- **The Taiwan cohort shares its drivers by necessity**: the names with a sourced driver carry the company's own numbers (November revenue or sales for Eclat, Makalot, Topco and Tong Yang; October profit and November revenue for Win Semi) or the session's named themes (post-quantum cryptography and industrial computers; the AI-vision trade). No company-specific reason was invented for the ones without one.
- **The index table needed two manual corrections.** The quote feed's prior close for the TAIEX is still 4 December's (40,963.50) and for the ASX 200 it is also the 4 December close (9,161.90), so both changes are computed here on the **published 7 December closes** (38,886.28 and 9,142.10). A reader who takes the feed's own change field for either index will read a -4.85% Taiwan session and a -0.28% Australian session that did not happen.
- **The TOPIX is a press-only level** and the two sources that carried it on 7 December disagree with each other (3,907.94 in the previous session's artifact against 3,892.88 on the wire), so today's 3,893.24 is published with the wire's own +0.01% and the previous session's TOPIX figure is not restated here.
- **A few European rows printed on almost no volume**: EURONEXT:MLCHE -10.91% on 8 shares, EURONEXT:SPEL -9.47% on 50 shares and EURONEXT:BLEE +6.59% on 1 share are in the published CSVs because they clear their cap floors, but their percentages carry almost no information. The largest genuinely liquid extremes reconcile on their own arithmetic - **XETR:DUE -16.30%**, **MIL:KMER -22.30%** (33,610 shares), **TSX:NOU -10.43%** and **TWSE:1476 +10.00%** all match their reported company events.
- **The below-floor cohort cannot be reconciled against the published prior file**: those names were not in yesterday's CSV (they were below the floor there too), so a corporate-action artefact in that cohort cannot be excluded.
- **Sector medians are computed on the written rows only**, so a region's rotation line reflects the names that cleared its floor, not the whole market.
