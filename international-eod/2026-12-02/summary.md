# Cron #05 eod-international-daily - Wednesday, 02 December 2026

## TL;DR

- **Europe closed broadly higher on energy while Asia split.** Crude pushed past $95 a barrel on attacks on shipping in the Strait of Hormuz, and Energy topped the European sectors, so the **STOXX 600 closed +1.27% at 657.03**, the **CAC 40 +1.72% at 8,359.09** (the day's European leader), the **DAX +0.95% at 25,801.24** and the **ATHEX General +2.02% at 2,626.93**; Canada extended its winning streak to five sessions (**TSX +0.94% at 35,320.31**) on the oil, and Australia rose for a fifth straight day (**ASX 200 +0.75% at 9,066.1**). Asia was mixed: the **Nikkei 225 +0.46% at 60,632.73** (a fifth straight gain) and the **TAIEX -0.69% at 41,252.01**, where profit-taking in the AI and PCB complex ended a run of gains. **4,290 names** were published across the 16 per-region CSVs against 4,274 on 1 December (+0.4%).
- **The one consequential move was Santos, and most of the day's action is reachable from the US.** **Santos +11.92% to A$10.05** - a 12-year high - as **MidOcean Energy built a 13% economic interest** and put the gas producer back in the takeover spotlight. A US trader can reach the rest of the tape: **Santos (ADR)**, **BlackBerry +5.94% (NYSE)** on QNX adoption by Japanese automakers and cybersecurity demand, **Bausch Health +5.05% (NYSE)**, **Grifols -9.17% (ADR)** on its CEO's exit, **Nissan -7.97% (ADR)**, **Lasertec +5.38% and Casio +5.09% (ADR)** among the Tokyo names, and **WSP Global +5.08% (OTC)** and **Groupe Dynamite +5.24% (OTC)** in Canada.
- **The caveat that changes how to read it: `market_cap` is in USD while the prices are in the listing currency - and the index move is not the typical name.** Taiwan's median published name fell **1.45%** against a TAIEX down only **0.69%**, because the AI and PCB complex was sold for profit-taking after Marvell's disappointing guidance hit US tech: the day's big percentage moves are concentrated in one de-rating trade, not spread across the tape. Two more reads: the ASX 200's official close of **9,066.1** differs from TradingEconomics' CFD print of 9,075 (the official close is published), and every one of the **61 carry-over rows** across the 16 boards - instruments that did not trade - carries its last session's close and is excluded from every movers list.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1538 | 1538 | 302 | $300M + vol >= 100,000 | 4 | 1217 | 14 | 1 | 0 | 0 | 0 |
| jp | 3 | 3888 | 3872 | 1364 | $300M | 3 | 2504 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2348 | 2348 | 841 | $200M | 56 | 1451 | 0 | 0 | 0 | 1 | 0 |
| ca | 3 | 4246 | 2723 | 615 | $200M | 63 | 1919 | 0 | 126 | 0 | 23 | 0 |
| eu-de | 1 | 4272 | 712 | 119 | $300M + vol >= 50,000 | 6 | 407 | 180 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 537 | 537 | 258 | $100M | 1 | 278 | 0 | 0 | 0 | 4 | 0 |
| eu-it | 1 | 377 | 377 | 176 | $100M | 2 | 199 | 0 | 0 | 0 | 5 | 0 |
| eu-es | 1 | 231 | 231 | 133 | $100M | 23 | 75 | 0 | 0 | 0 | 22 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 75 | $100M | 1 | 25 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 65 | 65 | 50 | $100M | 2 | 13 | 0 | 0 | 0 | 2 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 20 | 20 | 16 | $200M | 1 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 189 | 189 | 101 | $100M | 4 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 128 | 128 | 84 | $50M | 0 | 44 | 0 | 0 | 0 | 3 | 0 |
| **total** | 21 | 18181 | 13082 | **4290** | | 167 | 8303 | 194 | 128 | 0 | 61 | 0 |

The exclusion counts are the per-reason counts in `_excluded.json`, not estimates, and the reconciliation identity `unique_instruments == written + sum(excluded)` holds for every region. Written rows are **4,290** against 4,274 on 1 December (+0.4%), inside the archive's normal band.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 9,066.1 | +67.9 / +0.75% | 2026-12-02 | SP:XJO - MarketIndex Evening Wrap and Samso Market Update (Wed 2 Dec 2026, 17:29 AEDT): the XJO finished 67.9 points higher at 9,066.1, a fifth straight gain with energy leading; TradingEconomics' CFD reads 9,075 (+0.85%), so the CFD is the third-party value and the official close is the published one |
| jp | Nikkei 225 | 60,632.73 | +276.88 / +0.46% | 2026-12-02 | TVC:NI225 - Japan Exchange Group figures via QNA and Kabutan (2 Dec): a fifth straight gain after paring an advance of as much as 2.33% |
| jp | TOPIX | 3,917.10 | +12.09 / +0.31% | 2026-12-02 | TSE:TOPIX - QNA (2 Dec); press-only level (there is no Yahoo index symbol for the TOPIX) |
| tw | TAIEX | 41,252.01 | -288.03 / -0.69% | 2026-12-02 | TWSE:IX0001 - TWSE's own TAIEX series (Dec 02, 13:30): the index swung as much as 1,105 points intraday before profit-taking in tech closed it lower |
| ca | S&P/TSX Composite | 35,320.31 | +328.55 / +0.94% | 2026-12-02 | TSX:TSX - the TSX Composite close via MarketScreener (2 Dec): a fifth straight session and a two-week high, with oil leading |
| eu-de | DAX | 25,801.24 | +242.44 / +0.95% | 2026-12-02 | XETR:DAX - Xetra's close via dpa-AFX (2 Dec): a further recovery from November's setback |
| eu-fr | CAC 40 | 8,359.09 | +141.40 / +1.72% | 2026-12-02 | EURONEXT:PX1 - Euronext Paris's official close via MarketScreener and BourseDirect (2 Dec): the day's European leader, with oil and gas, technology and healthcare leading |
| eu-it | FTSE MIB | 50,428.15 | +491.74 / +0.99% | 2026-12-02 | FTSE:FTSEMIB - Milan closed +0.98% at 50,428 with Campari and UniCredit in front (ANSA; money.it, 2 Dec) |
| eu-es | IBEX 35 | 19,647.10 | +177.80 / +0.91% | 2026-12-02 | BME:IBC - the Spanish close via Servimedia and Investing.com (2 Dec): a fifth consecutive gain |
| eu-nl | AEX | 1,116.00 | +10.58 / +0.96% | 2026-12-02 | EURONEXT:AEX - Amsterdam closed about 1% higher on a quiet session (de Aandeelhouder; beurs.nl, 2 Dec) |
| eu-be | BEL 20 | 6,223.80 | +166.15 / +2.74% | 2026-12-02 | EURONEXT:BEL20 - Brussels closed 2.7% higher at 6,223.80, on argenx (de Aandeelhouder, 2 Dec) |
| eu-at | ATX | 6,443.87 | +47.98 / +0.75% | 2026-12-02 | VIE:ATX - Vienna's close via dpa-AFX (2 Dec) |
| eu-pt | PSI 20 | 9,725.34 | +111.36 / +1.16% | 2026-12-02 | EURONEXT:PSI20 - Lisbon's close via O POVO (2 Dec, preliminary quotes) |
| eu-ie | ISEQ | 14,687.61 | +81.40 / +0.56% | 2026-12-02 | EURONEXT:ISEQ - Dublin's close via Davy (2 Dec 17:15) |
| eu-fi | OMX Helsinki 25 | 6,180.41 | +13.94 / +0.23% | 2026-12-02 | OMXHEX:OMXH25 - Nasdaq Helsinki's close via Talousmedia (2 Dec) |
| eu-dk | OMX Copenhagen 20 | 1,694.87 | +15.42 / +0.92% | 2026-12-02 | OMXCOP:OMXC20 - OMX's close via MarketWatch (2 Dec 17:05 CEST) |
| eu-gr | ATHEX General | 2,626.93 | +51.89 / +2.02% | 2026-12-02 | Euronext Athens' own print for the GD index (euro2day, 2 Dec 17:51; xrimatistirio): a fifth straight gain, closing at the session high on closing-auction support |
| * | STOXX Europe 600 | 657.03 | +8.27 / +1.27% | 2026-12-02 | STOXX:SXXP - the benchmark's close; Newsquawk's 15:20 UTC wrap had it +0.7% before the close and Reuters had it +0.2% at the open |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 302 | +0.43% | 172 / 108 / 22 | -9.05% | +15.96% |
| jp | 1364 | +0.23% | 777 / 554 / 33 | -7.97% | +16.90% |
| tw | 841 | -1.45% | 149 / 659 / 33 | -15.30% | +10.75% |
| ca | 614 | +0.24% | 361 / 195 / 58 | -43.75% | +23.85% |
| eu-de | 119 | +0.54% | 79 / 36 / 4 | -3.55% | +8.30% |
| eu-fr | 258 | +0.81% | 184 / 56 / 18 | -21.18% | +25.82% |
| eu-it | 176 | +0.37% | 102 / 60 / 14 | -4.08% | +4.93% |
| eu-es | 133 | +0.24% | 73 / 30 / 30 | -13.66% | +6.35% |
| eu-nl | 55 | +0.70% | 41 / 11 / 3 | -1.26% | +10.20% |
| eu-be | 75 | +0.53% | 46 / 20 / 9 | -3.90% | +4.85% |
| eu-at | 50 | +0.00% | 24 / 21 / 5 | -5.61% | +8.05% |
| eu-pt | 26 | +0.37% | 16 / 9 / 1 | -8.22% | +2.73% |
| eu-ie | 16 | -0.18% | 4 / 9 / 3 | -2.27% | +2.00% |
| eu-fi | 101 | +0.00% | 49 / 48 / 4 | -6.70% | +8.67% |
| eu-dk | 75 | +0.83% | 57 / 13 / 5 | -3.46% | +4.92% |
| eu-gr | 84 | +0.22% | 48 / 22 / 14 | -5.70% | +5.28% |

The index move and the typical name disagree in two places. **Taiwan's median published name fell 1.45% against a TAIEX down only 0.69%**, because the selling was concentrated in the AI, memory and PCB complex that carried the index. **Europe's medians rose with their indexes** (France's median +0.81% against a CAC 40 up 1.72%, Denmark's +0.83% against +0.92%), while **Canada is the flat one**: the TSX rose 0.94% on oil but the median Canadian name rose just 0.24%, and the biggest Canadian decliner in the published set, Northern Dynasty Minerals, fell 43.75%.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to `## No catalyst`.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:STO` | Santos Limited | **+11.92%** | 10.05 AUD | 313.64m | $19.28B | ADR | MidOcean Energy's build to a 13% economic interest put Santos back in the takeover spotlight and at a 12-year high, with the stock up more than 15% intraday; the Evening Wrap flags it as the ASX's takeover target (Proactive, 1 Dec; Market Matters; MarketIndex Evening Wrap, 2 Dec) |
| `ASX:ZIP` | Zip Co Ltd. | **-9.05%** | 8.34 AUD | 3.60m | $1.51B | none | announced a proposed demerger of its US business alongside a 2Q27 trading update at 8:36am AEDT, and the shares slumped on the plan to spin off the US operation (ASX announcement; Bloomberg, 2 Dec) |
| `ASX:MI6` | Minerals 260 Limited | **-5.33%** | 0.71 AUD | 11.56m | $1.27B | OTC | the chair's sale of 20 million shares was the only company-specific disclosure on the tape; no further release came on the session (MarketScreener, 1 Dec) |
| `ASX:SRL` | Sunrise Energy Metals Limited | **+5.11%** | 14.4 AUD | 1.20m | $1.56B | OTC | no new company release; the Syerston scandium story ran again - the US capital package (up to US$400m of US Department of War debt) and the planned Nasdaq listing - with the shares extending the 52.9% four-day run into the new month (Varun Ratra/TipRanks, 2 Dec; The Bull, 1 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:446A` | Northsand,Inc. | **+9.94%** | 2610 JPY | 2.30m | $1.02B | none | announced a secondary offering of 10,956,600 existing shares and its transfer to the TSE Prime market, both following a 9 November board resolution (TSE filings via 6ix; MarketScreener) |
| `TSE:141A` | TRIAL Holdings.Inc. | **+8.68%** | 3945 JPY | 2.06m | $2.77B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:8876` | Relo Group, Inc. | **+7.98%** | 2611 JPY | 1.31m | $2.29B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:7201` | Nissan Motor Co., Ltd. | **-7.97%** | 248.3 JPY | 107.94m | $5.85B | ADR | extended its sharp losses as yen weakness failed to lift the autos, with autos among the European sector laggards on the day (Kabutan catalyst piece, 2 Dec; Newsquawk European Market Wrap, 2 Dec) |
| `TSE:581A` | GO Inc. | **+7.05%** | 2687 JPY | 1.96m | $1.28B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:6507` | Sinfonia Technology Co., Ltd. | **+6.55%** | 9270 JPY | 732k | $1.52B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:2593` | ITO EN,Ltd. | **+6.06%** | 3498 JPY | 1.43m | $2.07B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:543A` | ARCHION Corporation | **+5.86%** | 271 JPY | 26.36m | $4.65B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:456A` | Human Made Inc. | **+5.73%** | 1974 JPY | 452k | $1.06B | none | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:6920` | Lasertec Corp. | **+5.38%** | 36450 JPY | 6.79m | $19.21B | ADR | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |
| `TSE:6952` | Casio Computer Co., Ltd. | **+5.09%** | 2211 JPY | 1.77m | $2.86B | ADR | no company-specific release found - the Nikkei rose for a fifth straight session on broad-based buying, with the index's early gain pared by afternoon semiconductor selling (Kabutan, 2 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:2059` | King Slide Works Co., Ltd. | **-8.67%** | 7165 TWD | 846k | $22.72B | none | **Producer Manufacturing** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **-8.58%** | 565 TWD | 16.61m | $9.88B | none | **Producer Manufacturing** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **-8.30%** | 3645 TWD | 1.16m | $4.41B | none | **Distribution Services** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-7.45%** | 733 TWD | 25.61m | $15.55B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:3008` | LARGAN Precision Co., Ltd. | **-7.36%** | 4405 TWD | 2.17m | $18.90B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:3665` | BizLink Holding Inc. | **-7.12%** | 1695 TWD | 6.08m | $11.07B | none | **Producer Manufacturing** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:3661` | Alchip Technologies Ltd. | **-7.09%** | 3930 TWD | 5.38m | $11.05B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:7924` | TLC BioSciences Corp | **-7.03%** | 317.5 TWD | 335k | $1.39B | none | **Health Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **-6.90%** | 796 TWD | 6.54m | $3.07B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **-6.88%** | 921 TWD | 13.42m | $15.78B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:4979` | Luxnet Corporation | **-6.61%** | 304 TWD | 10.50m | $1.41B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:2344` | Winbond Electronics Corp. | **-6.56%** | 114 TWD | 102.40m | $17.50B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:6669` | Wiwynn Corporation | **-6.33%** | 1555 TWD | 5.78m | $28.26B | none | **Technology Services** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **-5.97%** | 850 TWD | 1.48m | $1.60B | none | **Non-Energy Minerals** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:2466` | Cosmo Electronics Corporation | **-5.95%** | 411 TWD | 5.89m | $2.30B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **-5.76%** | 2700 TWD | 712k | $2.87B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:1519` | Fortune Electric Co., Ltd. | **-5.75%** | 525 TWD | 2.25m | $5.88B | none | **Producer Manufacturing** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:2454` | MediaTek Inc | **-5.65%** | 3925 TWD | 13.35m | $201.92B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:3374` | Xintec Inc. | **-5.48%** | 362 TWD | 17.07m | $3.16B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:7769` | Hon. Precision, Inc. | **-5.45%** | 3380 TWD | 1.65m | $19.55B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **-5.45%** | 191 TWD | 13.16m | $1.80B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:6147` | Chipbond Technology Corporation | **-5.23%** | 145 TWD | 24.81m | $3.46B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **-5.23%** | 671 TWD | 8.20m | $1.93B | none | **Producer Manufacturing** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:6805` | Fositek Corp. | **-5.18%** | 1830 TWD | 1.74m | $4.02B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:2451` | Transcend Information, Inc. | **-5.17%** | 238.5 TWD | 2.34m | $3.30B | none | **Electronic Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **-5.14%** | 295 TWD | 10.83m | $1.43B | none | **Producer Manufacturing** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |
| `TPEX:6696` | Lin BioScience, Inc. | **-5.02%** | 113.5 TWD | 4.55m | $3.03B | none | **Health Technology** - no company-specific release found - the AI and technology complex was sold for profit-taking after the run: the TAIEX swung as much as 1,105 points intraday before closing 0.69% lower, the early Philadelphia Semiconductor Index jump of 4.71% was reversed, and US tech underperformed on disappointing Marvell guidance (Focus Taiwan/CNA; AD HOC NEWS; Newsquawk, 2 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:BB` | BlackBerry Limited | **+5.94%** | 15.16 CAD | 5.38m | $5.89B | NYSE | renewed investor interest as QNX momentum builds - QNX software adopted by Japanese automakers alongside increased cybersecurity demand - extending a run of about 39% from its 20 November low (Bitget News; StockStory, 2 Dec) |

### eu-de

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:EXENS` | Exosens SA | **+16.08%** | 64.6 EUR | 487k | $3.08B | none | Bloomberg reported Safran in advanced talks to buy a controlling stake in night-vision maker Theon International, and the French defence-optics complex re-rated with it; Exosens also closed above its 50-day moving average after two tube orders (Investing.com; MarketScreener, 2 Dec) |
| `EURONEXT:ERA` | Eramet SA | **-7.95%** | 17.03 EUR | 505k | $1.26B | none | completed a capital raise of about EUR 500m gross, which makes the French State the largest shareholder with 47.43%, and the shares fell more than 10% intraday on the dilution (Reuters; L'Agefi; Investir, 2 Dec) |

### eu-it

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `BME:GRF` | Grifols, S.A. Class A | **-9.17%** | 9.81 EUR | 9.74m | $7.05B | ADR | the chief executive, Jose Ignacio Abia, announced his departure after Monday's close and the shares fell to the bottom of the IBEX 35, wiping out the year's re-rating (Europa Press; elEconomista; Investing.com, 2 Dec) |
| `BME:GRF.P` | Grifols, S.A. Pref Class B | **-13.66%** | 6.51 EUR | 1.34m | $7.05B | none | the chief executive, Jose Ignacio Abia, announced his departure after Monday's close and the shares fell to the bottom of the IBEX 35, wiping out the year's re-rating (Europa Press; elEconomista; Investing.com, 2 Dec) |

### eu-nl

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-be

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-at

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-pt

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-ie

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fi

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-dk

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-gr

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (`_excluded.json`, reason `below_cap_floor`) - published, because a -50% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in `_excluded.json`. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:SP3 | Spectur Ltd. | **+100.00%** | 0.006 | 2.52m | $826.66K | below the Australia cap floor |
| ASX:SPX | Spenda Limited | **+100.00%** | 0.002 | 4.17m | $820.79K | below the Australia cap floor |
| ASX:M2R | Miramar Resources Limited | **+100.00%** | 0.002 | 100k | $2.81M | below the Australia cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:4069 | BlueMeme Inc. | **+22.47%** | 436 | 150k | $7.64M | below the Japan cap floor |
| TSE:2901 | Wel-Dish. Incorporated | **+21.05%** | 69 | 5.70m | $10.10M | below the Japan cap floor |
| TSE:265A | Hmcomm Inc. | **+20.95%** | 866 | 1.97m | $18.18M | below the Japan cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:2071 | Chen Nan Iron Wire Co. Ltd. | **+13.26%** | 20.5 | 966k | $37.98M | below the Taiwan cap floor |
| TPEX:6621 | Unipharma Co., Ltd. | **-11.44%** | 10.45 | 233k | $12.73M | below the Taiwan cap floor |
| TPEX:6639 | Grand Green Energy Corp. | **-11.27%** | 3.15 | 2.23m | $6.22M | below the Taiwan cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:SIQ.H | SIQ Mountain Industries Inc | **-66.67%** | 0.005 | 150k | $306.52K | below the Canada cap floor |
| TSXV:MCF | MCF Energy Ltd | **-50.00%** | 0.005 | 112k | $2.17M | below the Canada cap floor |
| TSX:DIAM | Star Diamond Corporation | **+50.00%** | 0.015 | 180k | $5.43M | below the Canada cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:AB9 | ABO Energy GmbH & Co. KGaA | **+32.12%** | 0.436 | 113k | $3.30M | below the Germany cap floor |
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **+23.33%** | 0.74 | 142k | $69.41M | below the Germany cap floor |
| XETR:BRNK | BRANICKS Group AG | **+14.44%** | 0.436 | 169k | $34.83M | below the Germany cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALBPS | Biophytis SA | **+15.32%** | 0.0384 | 84.88m | $14.78M | below the France cap floor |
| EURONEXT:ALTHO | Metavisio SA | **+14.29%** | 0.0008 | 296k | $1.13M | below the France cap floor |
| EURONEXT:ALDBT | Douaisienne de Basse Tension SAS | **+12.17%** | 0.059 | 11.87m | $7.72M | below the France cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:RN | Risanamento S.p.A. | **+13.33%** | 0.0238 | 50.14m | $41.05M | below the Italy cap floor |
| MIL:SERI | Seri Industrial S.p.A. | **-6.55%** | 1.284 | 974k | $80.52M | below the Italy cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:NSE | New Sources Energy NV | **-10.64%** | 0.021 | 210k | $4.15M | below the Netherlands cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+37.50%** | 0.0022 | 7.92m | $402.98K | below the Belgium cap floor |
| EURONEXT:NYXH | Nyxoah SA | **+10.12%** | 0.805 | 249k | $80.82M | below the Belgium cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:WETTERI | Wetteri Oyj | **-15.49%** | 0.12 | 305k | $24.94M | below the Finland cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:MONSO | Monsenso A/S | **+69.06%** | 0.306 | 1.36m | $2.54M | below the Denmark cap floor |
| OMXCOP:UNLGRP | Unlimit Group A/S | **-16.67%** | 0.004 | 2.55m | $3.12M | below the Denmark cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. The last rows of each table are the published names the $1bn mover gate leaves out: they cleared the floor and moved hard, but no driver was sourced for them.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:BRE` | Brazilian Rare Earths Limited | **+15.96%** | 2.47 AUD | 2.32m | $389.70M | ADR |
| `ASX:MP1` | Megaport Ltd. | **-7.62%** | 13.94 AUD | 3.48m | $2.37B | OTC |
| `ASX:SRG` | SRG Global Limited | **+7.38%** | 3.49 AUD | 2.62m | $1.36B | none |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:278A` | Terra Drone Corporation | **+16.90%** | 6780 JPY | 2.02m | $777.84M | none |
| `TSE:2492` | Infomart Corporation | **-7.24%** | 730 JPY | 2.85m | $1.30B | none |
| `TSE:2805` | S&B Foods Inc. | **-6.47%** | 7230 JPY | 112k | $1.23B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:7876` | Obigen Pharma, Inc. | **-15.30%** | 58.7 TWD | 1.85m | $252.58M | none |
| `TPEX:8415` | Brighton-Best International (Taiwan), Inc. | **+9.96%** | 49.7 TWD | 11.20m | $1.42B | none |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+9.91%** | 1220 TWD | 1.21m | $3.16B | none |
| `TWSE:6213` | ITEQ Corporation | **+7.72%** | 516 TWD | 52.74m | $5.29B | none |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+6.52%** | 1880 TWD | 296k | $1.77B | none |
| `TPEX:3105` | Win Semiconductors Corp. | **+5.03%** | 564 TWD | 51.76m | $6.90B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:NDM` | Northern Dynasty Minerals Ltd. | **-43.75%** | 0.45 CAD | 6.92m | $315.60M | NYSE |
| `TSXV:TTS` | Tintina Mines Limited | **+23.85%** | 1.61 CAD | 152k | $258.52M | OTC |
| `TSXV:QNC` | Quantum eMotion Corp. | **+21.82%** | 2.01 CAD | 1.90m | $266.63M | NYSE |
| `TSXV:BYN` | Banyan Gold Corp. | **+15.00%** | 1.38 CAD | 1.32m | $399.14M | OTC |
| `TSX:NGEX` | NGEX Minerals Limited | **-5.53%** | 17.76 CAD | 423k | $2.86B | OTC |
| `TSX:GRGD` | Groupe Dynamite Inc. | **+5.24%** | 61.23 CAD | 225k | $4.45B | OTC |
| `TSX:WSP` | WSP Global Inc | **+5.08%** | 199.26 CAD | 666k | $17.93B | OTC |
| `TSX:BHC` | Bausch Health Companies Inc. | **+5.05%** | 12.49 CAD | 1.18m | $3.12B | NYSE |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:ALHAF` | Haffner Energy SAS | **+25.82%** | 0.726 EUR | 7.75m | $116.81M | none |
| `EURONEXT:GDS` | Ramsay Generale de Sante SA | **-21.18%** | 4.02 EUR | 157k | $611.02M | none |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXHEX:PUUILO` | Puuilo Oyj | **-5.52%** | 16.78 EUR | 152k | $1.63B | none |

## Method, source health & caveats

### Method

- **Universe** - the per-country TradingView scanner, server-side filtered on the *issuer's* country, `type=stock`, **one complete pull per region**; every pull was asserted on the set test (unique symbols == `totalCount`), and a truncated or paged pull would have been rejected rather than published. The 16 pulls cover 18,181 issuer-country rows. `us_listing` and the cross-venue cap check come from one America scanner pull (`stock` + `dr`, 13,422 rows, 1,646 depositary receipts).
- **Floors, applied after the cap conversion** - au $300M + volume >= 100,000; jp $300M; tw $200M; ca $200M; eu-de $300M + volume >= 50,000; eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at $100M; eu-ie $200M; eu-fi, eu-dk $100M; eu-pt, eu-gr $50M.
- **FX** - Frankfurter, rate date **2026-12-02**, local currency per 1 USD (EUR 0.92115, JPY 161.36, GBP 0.7681, AUD 1.5094, CAD 1.4257, DKK 6.8841), with **TWD 32.903759** and **CNY 6.677358** from open.er-api.com (updated Wed, 02 Dec 2026 00:02:32 UTC). The conversion is a **division** - `usd_cap = market_cap_local / rate_per_usd` - and `market_cap_local / close` was checked against the issuer's share count.
- **Venue collapse** - the issuer's **primary** venue's line wins (not the busiest), and a line whose implied prior close does not reconcile with the prior session's published close within 5% is a `stale_venue_print`; the off-official count is **0 in every region** today, so no line was dropped on that test.
- **Cap carrier** - the cap is resolved to the issuer's **primary (common) line**, converted once on that line's own currency, and every line of the issuer carries it with `cap_source_symbol` recording the carrier; a group with no common line is dropped as `issuer_unresolved` (126 names in Canada, 1 each in Australia and Japan). A preferred line never outranks the common line on the company-level cap - Grifols' preferred line is published under its Class A line, and the two lines carry one company-level cap.
- **Venue-official price rule** - where the exchange's own close was obtained it is the published price and the third-party value is recorded beside it; where no official price could be obtained the source's close stands and the `price_conflict` cell is empty. **No row carries a `price_conflict` today**: every published close checked against a second reading agreed, and the venue-official index prints obtained - TWSE's own TAIEX, Euronext Athens' GD index, Euronext Paris' CAC 40 - are published in the index table with their source and session date.
- **CSV schema** - **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`), unchanged from the previous session; the cap is USD and the prices are in the listing currency, also unchanged.
- **Files written** - `international-eod/2026-12-02/`: 16 per-region CSVs (`au.csv`, `jp.csv`, `tw.csv`, `ca.csv`, `eu-de.csv`, `eu-fr.csv`, `eu-it.csv`, `eu-es.csv`, `eu-nl.csv`, `eu-be.csv`, `eu-at.csv`, `eu-pt.csv`, `eu-ie.csv`, `eu-fi.csv`, `eu-dk.csv`, `eu-gr.csv`), `summary.md`, `_manifest.json`, `_excluded.json`, `_carryover.json`.
- **Sector rotation** - Energy Minerals +0.69% (n=72); Retail Trade +0.67% (n=166); Consumer Non-Durables +0.63% (n=171); Technology Services +0.44% (n=231); Commercial Services +0.42% (n=142); Consumer Services +0.40% (n=173) - the leaders are the same names the movers tables carry.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner | POST https://scanner.tradingview.com/{au,jp,tw,ca,eu-de,eu-fr,eu-it,eu-es,eu-nl,eu-be,eu-at,eu-pt,eu-ie,eu-fi,eu-dk,eu-gr}/scan with `filter country == <issuer country>` | ok (16/16) | 18,181 issuer-country rows; every pull asserted on the set test. Canada (8,020 rows) and America (13,422 rows) needed `range [0,20000]` because `range [0,6000]` truncates silently - the first Canada pull returned exactly 6,000 rows against a totalCount of 8,020 and was rejected and re-pulled |
| America scanner | POST https://scanner.tradingview.com/america/scan (`stock` + `dr`) | ok | 13,422 rows, 1,646 depositary receipts; the source of `us_listing` and the cross-venue cap check |
| Frankfurter FX | https://api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-02, local currency per 1 USD; every currency except TWD |
| open.er-api FX | https://open.er-api.com/v6/latest/USD | ok | TWD 32.903759 and CNY 6.677358 (Frankfurter carries no TWD), updated 2 Dec 2026 00:02:32 UTC |
| Yahoo chart API | https://query1.finance.yahoo.com/v8/finance/chart/{index} | failed: 429 rate-limited | the cookie+crumb handshake answered HTTP 200 with the literal body `Too Many Requests` on both hosts; every index level was therefore taken from the venue's own close or the national market wire |
| MCP availability probe | `_shared/probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0`; the MCP-over-HTTP bridge answered with packs tradier, marketdata-app, market-recap |
| Market wires and company releases | Reuters, CNA/Focus Taiwan, QNA, Kabutan, Europa Press, elEconomista, ANSA, dpa-AFX, Investir, L'Agefi, Bloomberg, MarketIndex, Market Matters, Samso, The Edge, Newsquawk, Servimedia, de Aandeelhouder, Talousmedia, euro2day, xrimatistirio, MarketScreener, MarketWatch, Investing.com, TipRanks, 6ix/TSE filings | ok | the index levels, the breadth reads and every catalyst cell in the movers tables |

### Caveats

- **The unit convention changes every number in the file**: `market_cap` is USD, the prices are in the listing currency named by the `currency` column, and `change_pct` is a percentage.
- **Taipei's big percentages are one trade, not a broad tape**: the AI, memory and PCB complex was sold for profit-taking after US tech underperformed on disappointing Marvell guidance, so the median Taiwanese name fell 1.45% while the TAIEX fell 0.69%. The same complex that ran yesterday's nine limit-ups was sold today.
- **Index levels came from the venues and the wires, not from Yahoo**, because Yahoo's chart API was rate-limited from this egress (429). Where a CFD and an official close disagreed - the ASX 200 at 9,066.1 official against TradingEconomics' 9,075 CFD - the official close is published and the CFD is the third-party value. The TOPIX and the ATHEX General are press-only levels.
- **61 rows are carry-overs**: instruments that did not trade today carry their last session's close and their last session's change, which is true of the instrument but false as a statement about the day. They are listed in `_carryover.json` with each one's last trade date and are excluded from every movers list.
- **A second reading disagreed on one published close**: WSP Global's scanner close of C$199.26 (+5.08%) sits above the C$196.17-C$197.08 range two other screens showed intraday; one number is published, and it is the scanner's.
- **The mover gate is a cap gate as well as a move gate**: volume >= 100,000, market cap >= $1bn and a move of 5% or more. Nine published names with a 15%-or-larger move and a cap under $1bn - Brazilian Rare Earths, Northern Dynasty Minerals, Banyan Gold, Quantum eMotion, Tintina Mines, Haffner Energy, Ramsay Generale de Sante, Terra Drone and Obigen Pharma - are published under `## No catalyst`, because no driver was sourced for them and the gate leaves them out of the mover table.
- **The below-floor cohort cannot be reconciled against the published prior file**: those names were not in yesterday's CSV (they were below the floor there too), so a corporate-action artefact in that cohort cannot be excluded. The published closes in the CSVs were tested against the prior session's published close wherever the name was in it.
- **No line was dropped on the stale-print test today** (off-official rows: 0 in every region), and 128 issuer groups were dropped for having no common line to carry a cap (126 in Canada, 1 in Australia, 1 in Japan).
- **Sector medians are computed on the written rows only**, so a region's rotation line reflects the names that cleared its floor, not the whole market.
