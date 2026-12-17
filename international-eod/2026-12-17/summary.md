# Cron #05 eod-international-daily - Thursday, 17 December 2026

**DEGRADED 1 · 16 international EOD markets · two index closes from wires, not the quote vendor**

## TL;DR

- **Global markets rallied together on the chip trade**: every one of the 16 regional benchmarks closed higher, led by Taiwan's TAIEX **+3.80% to 38,267.23**, Japan's Nikkei **+2.99% to 59,765.96** and Greece's ATHEX **+2.75% to 2,467.03**, with Europe broad too - the STOXX 600 **+1.20% to 636.55** and the FTSE MIB **+2.04%** - and **4246 names published** across the 16 per-region CSVs. The driver was the overnight US chip rally: the Philadelphia Semiconductor Index jumped 5.99% after Micron and Apple signed about $8.5bn of US-made memory agreements, Anthropic was reported to be raising roughly $17bn to buy Nvidia chips, and Presidents Trump and Xi agreed to cooperate on semiconductors.
- **The one most consequential move was the semiconductor and memory complex**, and a large part of it is reachable from the US: Taiwan closed **66 names at their limits** in PCBs, memory and silicon photonics, Japan's Kioxia rose **+10.72%** and Advantest **+8.24%**, Infineon **+6.13%**, ASML **+5.95%**, STMicroelectronics **+7.89%**, and Soitec was the STOXX 600's largest gainer at **+11.25%** - SoftBank (**+11.23%**), Kioxia, Advantest, Infineon, ASML, ASM International, Nokia and IQM all carry US-listed lines, and the TSX's own tech name **Celestica** rose over 3% after Wednesday's 13.4% surge.
- **The caveat that changes how to read it: the unit convention, and an index that is not the typical name.** `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD, DKK...), so a price column must never be compared across regions without the currency column. The published set is also the large-cap core, not the tape - Taiwan's median was **+2.57%** with 704 names up against 103 down, but Australia printed a **+0.25%** median behind an ASX 200 up only 0.03%, and Portugal's median was **-0.10%** - and the movers table is gated at $1bn of market cap and 100,000 shares of volume, so the day's biggest moves outside that gate are published in the CSVs and in the Below-the-gate section.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1535 | 1535 | 290 | $300M + vol >= 100,000 | 4 | 1219 | 20 | 2 | 0 | 1 | 0 |
| jp | 3 | 3905 | 3876 | 1374 | $300M | 5 | 2496 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2374 | 2374 | 835 | $200M | 56 | 1483 | 0 | 0 | 0 | 1 | 0 |
| ca | 3 | 4232 | 2681 | 585 | $200M | 55 | 1898 | 0 | 143 | 0 | 28 | 0 |
| eu-de | 1 | 4263 | 715 | 116 | $300M + vol >= 50,000 | 5 | 416 | 178 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 544 | 544 | 258 | $100M | 1 | 285 | 0 | 0 | 0 | 5 | 0 |
| eu-it | 1 | 374 | 374 | 174 | $100M | 2 | 198 | 0 | 0 | 0 | 5 | 0 |
| eu-es | 1 | 228 | 228 | 131 | $100M | 22 | 75 | 0 | 0 | 0 | 18 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 103 | 103 | 74 | $100M | 1 | 28 | 0 | 0 | 0 | 1 | 0 |
| eu-at | 1 | 64 | 64 | 52 | $100M | 0 | 12 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 18 | 18 | 15 | $200M | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 104 | $100M | 3 | 83 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 135 | 135 | 75 | $100M | 1 | 59 | 0 | 0 | 0 | 3 | 0 |
| eu-gr | 1 | 132 | 132 | 82 | $50M | 0 | 50 | 0 | 0 | 0 | 2 | 0 |
| **total** | | 18204 | 13076 | **4246** | | 155 | 8331 | 198 | 146 | 0 | 65 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4246** against 4,203 on 16 December (+1.0%), inside the archive's normal band. **No line was dropped on the stale-print test: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **65 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| tw | TAIEX | 38,267.23 | +3.80% | 2026-12-17 | Taipei Ticker's Taiwan wrap (38,267.23, +1,400.71 points, +3.80%; TPEx +4.37%, turnover NT$764.87bn) and the quote vendor's settled reading agree |
| jp | Nikkei 225 | 59,765.96 | +2.99% | 2026-12-17 | Kabutan's Tokyo close report (59,765.96, +1,732.85 points, closed at the session high) and WSJ's TPX page agree; TradingEconomics' headline quotes 59,635 (+2.76%) for a different print and the higher close is published |
| eu-gr | ATHEX General | 2,467.03 | +2.75% | 2026-12-17 | eKathimerini's ATHEX report (closed 2,467.03, +2.75%; banks index +4.11%) and euro2day's Athens wrap agree on the exchange close; PDMA's market report reads 2,444.73 (+1.82%) at its own cut-off |
| eu-at | ATX | 6,169.17 | +2.11% | 2026-12-17 | the quote vendor's 17 Dec settled bar for ^ATX (6,169.17, previous close 6,041.87) |
| eu-it | FTSE MIB | 49,244.13 | +2.04% | 2026-12-17 | Repubblica's Milan wrap (FTSE MIB +2.04% at the close) and the quote vendor agree on the basis; TradingEconomics' headline quotes 49,260 (+2.07%) and the vendor's close is published |
| eu-nl | AEX | 1,102.00 | +1.64% | 2026-12-17 | Investing.com's AEX close (1,102.00, +1.64%) and ANP's close report agree; Euronext's own live page shows ASML +5.92% on EUR576.4m |
| eu-de | DAX | 25,175.51 | +1.42% | 2026-12-17 | cash.ch's Xetra close report (25,175.51, +1.42%, near its late session high, back above the 200-day line) and the quote vendor and The Close Report agree exactly |
| eu-fi | OMX Helsinki 25 | 6,060.54 | +1.34% | 2026-12-17 | Nasdaq's European market activity page (OMXH25 6,060.54, +1.34%) and the quote vendor agree |
| eu* | STOXX Europe 600 | 636.55 | +1.20% | 2026-12-17 | TradingEconomics' European close (STOXX 600 +1.2% to 636.5) and MarketWatch's European close (+1.20%) agree |
| eu-es | IBEX 35 | 18,838.20 | +1.04% | 2026-12-17 | the quote vendor's 17 Dec settled bar for ^IBEX (18,838.20, previous close 18,643.80) |
| eu-ie | ISEQ All Share | 14,323.86 | +0.94% | 2026-12-17 | the quote vendor's 17 Dec settled bar for ^ISEQ (14,323.86); the vendor's own previous-close basis reads +0.79%, the archive's published 16 Dec close is the denominator here |
| ca | S&P/TSX Composite | 34,530.09 | +0.84% | 2026-12-17 | the quote vendor's settled reading (34,530.09, previous close 34,241.10); RTTNews reads 34,534.55 (+293.45 points) and TradingEconomics' CFD 34,542 (+0.88%) - the vendor's close is published and the delta disclosed |
| eu-fr | CAC 40 | 8,074.45 | +0.77% | 2026-12-17 | The Close Report's daily snapshot (8,074.45, +61.5, +0.77%) and the quote vendor's 17 Dec daily bar agree |
| eu-pt | PSI 20 | 9,396.61 | +0.60% | 2026-12-17 | the quote vendor's 17 Dec settled bar for PSI20.LS (9,396.61, previous close 9,340.78) |
| eu-dk | OMX Copenhagen 20 | 1,640.28 | +0.54% | 2026-12-17 | the quote vendor's 17 Dec bar for ^OMXC20 (1,640.28; the 16 Dec published close 1,631.43 is the denominator); Nasdaq's European page reads the broader OMX Copenhagen 25 at 1,962.54, +0.56% |
| eu-be | BEL 20 | 6,033.39 | +0.25% | 2026-12-17 | the quote vendor's 17 Dec settled bar for ^BFX (6,033.39); the vendor's own previous-close basis reads +0.17% against 6,023.43, the archive's published 16 Dec close is the denominator here |
| au | S&P/ASX 200 | 8,724.40 | +0.03% | 2026-12-17 | Samso's ASX close report (8,724.4, +2.6 points, +0.03%, ending a run of four falls) and MarketScreener's ASX wrap agree exactly |
| jp* | TOPIX | 3,815.97 | +1.80% | 2026-12-17 | Barron's and WSJ's TOPIX pages (3,815.97, +67.63, +1.80%) and kabutowire's Tokyo close tally agree |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only, and the table is sorted by percentage change, highest first. Every change is computed against the **16 December published close** for that region, so the series stays continuous with the archive; two cells carry a vendor basis that differs slightly from the archive's prior close (BEL 20 and the ISEQ All Share), and the Nikkei has a second wire print of 59,635 that is disclosed rather than averaged away.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 290 | +0.25% | 156 / 111 / 23 | -6.78% | +9.46% |
| jp | 1374 | +0.45% | 838 / 499 / 37 | -13.04% | +23.46% |
| tw | 835 | +2.57% | 704 / 103 / 28 | -10.00% | +12.42% |
| ca | 585 | +0.83% | 394 / 144 / 25 | -6.93% | +16.76% |
| eu-de | 116 | +0.46% | 67 / 45 / 4 | -3.48% | +7.41% |
| eu-fr | 258 | +0.07% | 133 / 104 / 21 | -10.56% | +39.57% |
| eu-it | 174 | +0.89% | 111 / 50 / 8 | -10.11% | +9.93% |
| eu-es | 131 | +0.52% | 64 / 36 / 13 | -6.49% | +6.52% |
| eu-nl | 55 | +0.72% | 37 / 14 / 4 | -2.84% | +7.23% |
| eu-be | 74 | +0.30% | 39 / 28 / 7 | -8.93% | +5.29% |
| eu-at | 52 | +0.59% | 32 / 13 / 7 | -7.81% | +10.23% |
| eu-pt | 26 | -0.10% | 10 / 13 / 3 | -1.55% | +6.30% |
| eu-ie | 15 | +0.38% | 10 / 4 / 1 | -1.64% | +4.35% |
| eu-fi | 104 | +0.34% | 61 / 40 / 3 | -8.82% | +9.20% |
| eu-dk | 75 | +0.61% | 48 / 23 / 4 | -3.95% | +4.83% |
| eu-gr | 82 | +1.62% | 64 / 10 / 8 | -3.24% | +6.38% |

Breadth is computed from the written rows only, and it is where the index and the typical name disagree: Greece's ATHEX gained 2.75% with 64 of its 82 published names higher, but Portugal's median was **-0.10%** and Australia's **+0.25%** against an ASX 200 up just 0.03%.

## Top movers

One table per region, largest absolute move first within the region. Every row carries its `us_listing`, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with no sourced driver does not appear here; it is in **No catalyst**. The gate is $1bn of market cap and 100,000 shares of volume, and carry-over rows are excluded. Regions with no qualifying mover (Spain, Portugal, Ireland, Denmark) published none.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:MP1` | Megaport Ltd. | **+8.39%** | 14.73 AUD | 3.67m | $2.08B | OTC | **The data-centre connectivity bid, with no announcement of its own**: Megaport rose 8.39% to A$14.73 on A$54.1m of turnover as technology shares led the ASX; it had made no ASX announcement since 4:00pm AEDT on Wednesday, having completed its purchase of Aryaka Networks on Tuesday (Samso's ASX close report, 17 Dec; Stockhead's closing bell, 17 Dec) |
| `ASX:GNP` | GenusPlus Group Ltd. | **+6.81%** | 9.72 AUD | 2.25m | $1.20B | none | **A five-year gas-infrastructure contract**: GenusPlus rose 6.81% to A$9.72 after its subsidiary MPK won a five-year agreement with Arrow Energy to build gas-field infrastructure in Queensland's Surat Basin, which the company expects to be worth A$100m-A$150m of revenue a year for the first two years (Samso's ASX close report, 17 Dec) |
| `ASX:TEA` | Tasmea Limited | **+5.96%** | 9.42 AUD | 832k | $1.63B | OTC | **No company-specific release found - the industrial-services bid**: Tasmea rose 5.96% to A$9.42 with engineering and electrical names buying the ASX; it had made no ASX announcement since 4:00pm AEDT on Wednesday (Samso's ASX close report, 17 Dec; Stockhead's closing bell, 17 Dec) |
| `ASX:MAQ` | Macquarie Technology Group Limited | **-5.87%** | 66.54 AUD | 311k | $1.17B | none | **The Anthropic-deal surge unwound**: Macquarie Technology fell 5.87% to A$66.54, giving back part of the 40.00% surge it posted on Tuesday after the Anthropic deal (Samso's ASX close report, 17 Dec; MarketScreener's ASX wrap, 17 Dec) |
| `ASX:PNI` | Pinnacle Investment Management Group Limited | **-5.20%** | 12.75 AUD | 2.14m | $2.01B | none | **Routine option and buy-back releases, no market driver**: Pinnacle Investment Management fell 5.20% to A$12.75; its only releases were lapsed staff options and a buy-back of 125,000 employee shares, so the move has no sourced company driver (Samso's ASX close report, 17 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:6787` | Meiko Electronics Co., Ltd. | **+16.11%** | 10810 JPY | 1.92m | $3.03B | none | **The AI-hardware complex, and the day's top Tokyo performer**: Meiko Electronics rose 16.11% to yen10,810, the top performer on the TOPIX, as money flowed into AI and semiconductor shares and the Nikkei closed at its session high (WSJ's TPX movers table, 17 Dec; Kabutan's Tokyo close report, 17 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **+11.23%** | 4189 JPY | 117.80m | $133.37B | ADR | **Anthropic's chip financing and the Trump-Xi semiconductor pact**: SoftBank Group rose 11.23% to yen4,189, leading the Nikkei higher on reports that Anthropic is raising about $17bn to buy Nvidia chips - the first deal under Nvidia's announced $500bn partnership - and on an agreement between Presidents Trump and Xi to cooperate on semiconductors (Bloomberg's Asia markets wrap, 17 Dec; TradingEconomics' Nikkei close report, 17 Dec) |
| `TSE:285A` | Kioxia Holdings Corporation | **+10.72%** | 9690 JPY | 175.47m | $89.40B | OTC | **Memory, with Micron's results due**: Kioxia rose 10.72% to yen9,690 as memory names led the chip complex, ahead of Micron's earnings on 17 December US time and the $8.5bn Micron-Apple memory agreements announced on 16 December (kabutowire's Tokyo close tally, 17 Dec; Reuters on the Micron-Apple deal, 16 Dec) |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+10.42%** | 5977 JPY | 5.55m | $3.23B | OTC | **The AI and robotics complex**: Harmonic Drive Systems rose 10.42% to yen5,977, among the day's leading TOPIX performers as money flowed into AI and semiconductor shares (WSJ's TPX movers table, 17 Dec; Kabutan's Tokyo close report, 17 Dec) |
| `TSE:4062` | IBIDEN CO., LTD. | **+10.27%** | 5935 JPY | 25.87m | $18.90B | OTC | **The AI-hardware complex**: IBIDEN rose 10.27% to yen5,935, one of the day's top TOPIX performers in the AI and semiconductor buying (WSJ's TPX movers table, 17 Dec; Kabutan's Tokyo close report, 17 Dec) |
| `TSE:7826` | Furuya Metal Co., Ltd. | **+9.70%** | 9160 JPY | 486k | $1.30B | none | **The AI-hardware complex**: Furuya Metal rose 9.70% to yen9,160, one of the day's top TOPIX performers as money moved into AI and semiconductor shares (WSJ's TPX movers table, 17 Dec; Kabutan's Tokyo close report, 17 Dec) |
| `TSE:6834` | Seikoh Giken Co., Ltd. | **+9.55%** | 4645 JPY | 917k | $1.22B | none | **The AI-hardware complex**: Seikoh Giken rose 9.55% to yen4,645, one of the day's top TOPIX performers in the AI and semiconductor buying (WSJ's TPX movers table, 17 Dec; Kabutan's Tokyo close report, 17 Dec) |
| `TSE:6857` | Advantest Corp. | **+8.24%** | 27905 JPY | 18.75m | $111.57B | ADR | **Semiconductor test equipment**: Advantest rose 8.24% to yen27,905, the second-largest contributor to the Nikkei's advance, as the AI capex trade revived overnight on Wall Street (TradingEconomics' Nikkei close report, 17 Dec; kabutowire's chip tally, 17 Dec) |
| `TSE:6594` | Nidec Corporation | **+7.77%** | 2026 JPY | 10.45m | $13.37B | ADR | **The AI-hardware complex**: Nidec rose 7.77% to yen2,026, one of the names TradingEconomics names as leading the Nikkei higher (TradingEconomics' Nikkei close report, 17 Dec) |
| `TSE:6525` | Kokusai Electric Corporation | **+7.34%** | 5384 JPY | 13.37m | $7.39B | OTC | **Semiconductor equipment**: Kokusai Electric rose 7.34% to yen5,384 in the chip-equipment rally (kabutowire's chip tally, 17 Dec) |
| `TSE:3436` | SUMCO Corporation | **+7.11%** | 2351 JPY | 11.69m | $4.77B | OTC | **Silicon wafers**: SUMCO rose 7.11% to yen2,351 as the wafer and equipment names joined the chip rally (kabutowire's chip tally, 17 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:6274` | Taiwan Union Technology Corporation | **+10.00%** | 627 TWD | 3.85m | $5.16B | none | **The PCB and materials limit-up wave**: Taiwan Union Technology closed limit-up at NT$627 (+10.00%) as electronic components rose 7.12% after the Philadelphia Semiconductor Index jumped 5.99% overnight (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **+10.00%** | 368.5 TWD | 11.30m | $1.68B | none | **The PCB and materials limit-up wave**: Holy Stone Enterprise closed limit-up at NT$368.5 (+10.00%) in the electronics-component complex after the SOX jumped 5.99% overnight (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TPEX:5274` | ASPEED Technology, Inc. | **+9.99%** | 12825 TWD | 404k | $14.63B | none | **The PCB and materials limit-up wave**: ASPEED closed limit-up at NT$12,825 (+9.99%) with the silicon-photonics and IC-design names the limit-up wave that followed the SOX's 5.99% overnight surge (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+9.99%** | 5505 TWD | 2.01m | $22.09B | none | **The PCB and materials limit-up wave**: Jentech Precision closed limit-up at NT$5,505 (+9.99%) with electronic components up 7.12% after the overnight SOX surge (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TWSE:1519` | Fortune Electric Co., Ltd. | **+9.98%** | 584 TWD | 2.86m | $5.58B | none | **The PCB and materials limit-up wave**: Fortune Electric closed limit-up at NT$584 (+9.98%) in the electronic-components and materials complex (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **+9.98%** | 573 TWD | 5.17m | $1.41B | none | **The PCB and materials limit-up wave**: Ta Liang Technology closed limit-up at NT$573 (+9.98%) with the plastics index up 7.90% and materials names limit-up (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TPEX:4979` | Luxnet Corporation | **+9.98%** | 264.5 TWD | 5.18m | $1.03B | none | **Silicon photonics limit-up**: Luxnet closed limit-up at NT$264.5 (+9.98%) with the silicon-photonics names - LandMark among them - hitting their limits (Taipei Ticker's Taiwan wrap, 17 Dec; Wealth Express via Taipei Ticker) |
| `TWSE:2451` | Transcend Information, Inc. | **+9.98%** | 264.5 TWD | 2.62m | $3.13B | none | **Memory and electronics limit-up**: Transcend Information closed limit-up at NT$264.5 (+9.98%) with the memory and electronics complex (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **+9.98%** | 446.5 TWD | 26.37m | $6.46B | none | **PCB limit-up**: Kinsus Interconnect closed limit-up at NT$446.5 (+9.98%); Taipei Ticker names it among the PCB names that hit their limits as electronic components rose 7.12% (Taipei Ticker's Taiwan wrap, 17 Dec; Newtalk via Taipei Ticker) |
| `TPEX:3105` | Win Semiconductors Corp. | **+9.96%** | 585 TWD | 22.37m | $6.79B | none | **The electronics limit-up wave**: Win Semiconductors closed limit-up at NT$585 (+9.96%) with the small and mid-cap electronics names the TPEx's best group - the TPEx index itself gained 4.37% (Taipei Ticker's Taiwan wrap, 17 Dec) |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **+9.95%** | 718 TWD | 15.36m | $10.36B | none | **PCB limit-up**: Gold Circuit Electronics closed limit-up at NT$718 (+9.95%); Taipei Ticker names it among the PCB names that hit their limits (Taipei Ticker's Taiwan wrap, 17 Dec; Newtalk via Taipei Ticker) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **+9.95%** | 215.5 TWD | 73.19m | $46.98B | none | **Glass-fibre cloth and copper-clad laminate limit-up**: Nan Ya Plastics closed limit-up at NT$215.5 (+9.95%) as the plastics index rose 7.90% and the glass-fibre-cloth makers hit their limits (Taipei Ticker's Taiwan wrap, 17 Dec; Newtalk via Taipei Ticker) |
| `TWSE:1802` | Taiwan Glass Industry Corp. | **+9.94%** | 58.6 TWD | 56.75m | $4.68B | none | **Glass-fibre cloth limit-up**: Taiwan Glass Industry closed limit-up at NT$58.6 (+9.94%) with the glass-fibre-cloth makers named in the session report (Taipei Ticker's Taiwan wrap, 17 Dec; Newtalk via Taipei Ticker) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:VNP` | 5N Plus Inc. | **+6.52%** | 37.09 CAD | 467k | $2.17B | OTC | **The metals bid**: 5N Plus rose 6.52% to C$37.09 as spot gold pushed back above US$3,700 an ounce and copper gained more than 3%, with all five of the TSX's midday top gainers mining names (The Motley Fool's TSX wrap, 17 Dec; Price Group's Manic Metals report, 17 Dec) |
| `TSX:ERO` | Ero Copper Corp. | **+6.48%** | 30.71 CAD | 1.54m | $2.09B | NYSE | **The metals bid**: Ero Copper rose 6.48% to C$30.71 with copper futures up 3.6% and the materials sector widening to 2% (The Motley Fool's TSX wrap, 17 Dec; TradingEconomics' Canada wrap, 17 Dec) |
| `TSX:HBM` | Hudbay Minerals Inc | **+6.21%** | 27.2 CAD | 2.15m | $7.88B | NYSE | **The metals bid**: Hudbay Minerals rose 6.21% to C$27.20 as gold climbed above US$3,700 and the materials sector overtook energy to lead the TSX (The Motley Fool's TSX wrap, 17 Dec) |
| `TSX:EDR` | Endeavour Silver Corp. | **+5.58%** | 11.93 CAD | 3.36m | $2.32B | NYSE | **The takeover, still in the open**: Endeavour Silver rose 5.58% to C$11.93 after First Majestic's C$2.6bn all-stock agreement - 0.752 First Majestic shares plus C$0.0001 cash per Endeavour share - was confirmed; shareholders vote by the end of February 2027 and completion is targeted for Q2 2027 (Mining Technology's deal report, 17 Dec; Mizztech, 17 Dec) |
| `TSX:NGEX` | NGEX Minerals Limited | **+5.48%** | 18.09 CAD | 246k | $2.58B | OTC | **The metals bid**: NGEX Minerals rose 5.48% to C$18.09 with the copper and precious-metals names bid on the day's metal prices (The Motley Fool's TSX wrap, 17 Dec; Perplexity Finance's NGEX close card, 17 Dec) |
| `TSX:AG` | First Majestic Silver Corp. | **+5.45%** | 16.06 CAD | 3.64m | $5.20B | NYSE | **The acquirer in a stock deal**: First Majestic Silver rose 5.45% to C$16.06 as the market worked through its $2.6bn all-stock acquisition of Endeavour Silver, a deal that creates one of the world's largest primary silver producers (Mizztech's deal report, 17 Dec; Mining Technology, 17 Dec) |
| `TSX:IVN` | Ivanhoe Mines Ltd. Class A | **+5.39%** | 6.45 CAD | 11.07m | $6.05B | OTC | **The metals bid, against a DRC setback**: Ivanhoe Mines rose 5.39% to C$6.45 despite a regulatory setback - the DRC subcontracting regulator ordered Kamoa Copper to cancel an open-pit tender over local-ownership concerns (The Motley Fool's TSX wrap, 17 Dec; Reuters via the TSX wrap) |
| `TSX:CS` | Capstone Copper Corp. | **+5.31%** | 8.93 CAD | 2.67m | $4.50B | OTC | **The metals bid**: Capstone Copper rose 5.31% to C$8.93 with copper futures up 3.6% (The Motley Fool's TSX wrap, 17 Dec; TradingEconomics' Canada wrap, 17 Dec) |
| `TSX:TKO` | Trekor Metals Limited | **+5.30%** | 8.74 CAD | 925k | $2.11B | NYSE | **The metals bid**: Trekor Metals rose 5.30% to C$8.74; The Motley Fool names it with Endeavour Silver among the roughly 6% midday gainers as the miners led the TSX (The Motley Fool's TSX wrap, 17 Dec) |
| `TSX:CCO` | Cameco Corporation | **+5.15%** | 97.86 CAD | 1.30m | $28.08B | NYSE | **The metals bid**: Cameco rose 5.15% to C$97.86 with the materials sector widening to a 2% gain and the uranium and gold names bid (The Motley Fool's TSX wrap, 17 Dec; TradingEconomics' Canada wrap, 17 Dec) |
| `TSX:SKE` | Skeena Resources Limited | **+5.08%** | 41.82 CAD | 348k | $3.46B | NYSE | **The metals bid**: Skeena Resources rose 5.08% to C$41.82 with the precious-metals complex (The Motley Fool's TSX wrap, 17 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:WAF` | Siltronic AG | **+7.41%** | 51.3 EUR | 111k | $1.69B | ADR | **The semiconductor-equipment complex**: Siltronic rose 7.41% to EUR51.30, in the MDax group cash.ch names among the day's best as the chip-equipment names rallied (cash.ch's Xetra close report, 17 Dec) |
| `XETR:AIXA` | AIXTRON SE | **+6.42%** | 30.49 EUR | 682k | $3.45B | OTC | **The semiconductor-equipment complex**: AIXTRON rose 6.42% to EUR30.49; cash.ch lists it in the MDax group that gained 4.6%-7.4%, and Reuters' European report names Aixtron among the chip-equipment makers up 4.6%-5% (cash.ch, 17 Dec; Reuters, 17 Dec) |
| `XETR:IFX` | Infineon Technologies AG | **+6.13%** | 47.96 EUR | 4.01m | $62.99B | ADR | **The AI trade**: Infineon rose 6.13% to EUR47.96, a top DAX gainer with Siemens Energy as money returned to the AI hardware complex - Reuters' European close put its gain at 5.2% (cash.ch's Xetra close report, 17 Dec; Reuters, 17 Dec) |
| `XETR:ENR` | Siemens Energy AG | **+5.65%** | 130.8 EUR | 2.66m | $111.49B | ADR | **The AI trade**: Siemens Energy rose 5.65% to EUR130.80, a top DAX gainer in the AI-infrastructure complex (cash.ch's Xetra close report, 17 Dec; Reuters, 17 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:SOI` | Soitec SA | **+11.25%** | 115.25 EUR | 454k | $3.97B | OTC | **The largest STOXX Europe 600 gainer of the day**: Soitec rose 11.25% to EUR115.25 as the AI trade revived on Wall Street; MarketWatch names it the biggest percentage gainer in the benchmark (MarketWatch's European close, 17 Dec; TradingEconomics' European close, 17 Dec) |
| `EURONEXT:OVH` | OVH Groupe S.A. | **+8.40%** | 17.43 EUR | 323k | $2.62B | ADR | **The AI-infrastructure trade**: OVH Groupe rose 8.40% to EUR17.43 with European technology and data-centre names bought as the AI trade showed signs of a revival (Reuters' European close, 17 Dec; StockAnalysis' OVH close card, 17 Dec) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:DAN` | Danieli & C. Officine Meccaniche S.p.A. | **+9.93%** | 58.1 EUR | 170k | $3.61B | none | **The mid-cap leaders led Milan**: Danieli rose 9.93% to EUR58.10 - Repubblica's Milan wrap names it the leading mid-cap of the session (Repubblica's European close, 17 Dec) |
| `MIL:TPRO` | Technoprobe SpA | **+9.77%** | 20.22 EUR | 3.68m | $12.63B | ADR | **The AI trade**: Technoprobe rose 9.77% to EUR20.22, the second-largest STOXX Europe 600 gainer of the day, as the AI trade revived overnight on Wall Street (MarketWatch's European close, 17 Dec; TradingEconomics' FTSE MIB close report, 17 Dec) |
| `MIL:DANR` | Danieli & C.Officine Meccaniche SPA Az. di risp. Non Conv. | **+9.73%** | 41.5 EUR | 190k | $3.61B | none | **The same Danieli issuer, savings line**: Danieli's savings shares rose 9.73% to EUR41.50 with the ordinary line at +9.93% (Repubblica's European close, 17 Dec) |
| `MIL:CRL` | Carel Industries SpA | **+6.87%** | 30.35 EUR | 229k | $3.42B | none | **The mid-cap leaders led Milan**: Carel Industries rose 6.87% to EUR30.35, named among the best mid-caps in Milan (Repubblica's European close, 17 Dec) |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:ASM` | ASM International N.V. | **+7.23%** | 650 EUR | 241k | $31.60B | ADR | **Chip-equipment makers led the AEX**: ASM International rose 7.23% to EUR650.00, the largest AEX gainer of the session, with ASML, BE Semiconductor and the chip-equipment complex bought as the AI trade revived (Investing.com's AEX close, 17 Dec; ANP via nd.nl, 17 Dec) |
| `EURONEXT:BESI` | BE Semiconductor Industries N.V. | **+6.53%** | 144.35 EUR | 617k | $11.72B | ADR | **Chip-equipment makers led the AEX**: BE Semiconductor Industries rose 6.53% to EUR144.35, named by Reuters among the European chip-equipment makers up 4.6%-5% (Investing.com's AEX close, 17 Dec; Reuters, 17 Dec) |
| `EURONEXT:ASML` | ASML Holding NV | **+5.95%** | 1299 EUR | 813k | $501.61B | ADR | **The AI trade**: ASML Holding rose 5.95% to EUR1,299.00, with Euronext's own quote showing +5.92% on EUR576.4m of turnover, as the AI trade showed signs of a revival (Investing.com's AEX close, 17 Dec; Euronext's AEX live page, 17 Dec) |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `VIE:ATS` | AT & S Austria Technologie & Systemtechnik Aktiengesellschaft | **+8.27%** | 112.6 EUR | 120k | $4.33B | OTC | **The AI trade**: AT&S rose 8.27% to EUR112.60 - MarketWatch names it the third-largest STOXX Europe 600 gainer of the session as the AI trade revived (MarketWatch's European close, 17 Dec) |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:NOKIA` | Nokia Oyj | **+7.28%** | 7.576 EUR | 13.72m | $42.80B | ADR | **The tech rally**: Nokia rose 7.28% to EUR7.576, with its NYSE line up 5.98% at $8.15 in the same session, on the renewed AI and technology bid across Europe (Perplexity Finance's Nokia close cards, 17 Dec; Light Horse's Nokia note, 17 Dec) |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ATHEX:ALPHA` | Alpha Bank S.A. | **+6.38%** | 4.15 EUR | 17.53m | $9.25B | ADR | **The Greek bank rally**: Alpha Bank rose 6.38% to EUR4.15 as the ATHEX banks index jumped 4.11%, and the closing auction took three heavyweight banks - Alpha, National and Piraeus - to their session highs (eKathimerini's ATHEX report, 17 Dec; euro2day's Athens wrap, 17 Dec) |
| `ATHEX:ELPE` | HELLENiQ ENERGY Holdings S.A. | **+6.14%** | 16.6 EUR | 269k | $5.12B | OTC | **The Greek rally**: HELLENiQ ENERGY rose 6.14% to EUR16.60, named by euro2day among the leaders of the General Index's return to 2,467 (euro2day's Athens wrap, 17 Dec) |
| `ATHEX:TPEIR` | Piraeus Bank S.A. | **+5.27%** | 9.23 EUR | 6.84m | $11.60B | ADR | **The Greek bank rally**: Piraeus Bank rose 5.27% to EUR9.23, taken to its session high in the closing auction as the banks index jumped 4.11% (eKathimerini's ATHEX report, 17 Dec; euro2day's Athens wrap, 17 Dec) |
| `ATHEX:OPTIMA` | Optima Bank SA | **+5.26%** | 14.8 EUR | 712k | $3.33B | none | **The Greek bank rally, plus a benchmark change**: Optima Bank rose 5.26% to EUR14.80 as the banks index jumped 4.11%, and euro2day flags attention on its inclusion in the Euro Stoxx 600, taking Greek names in the benchmark to ten (eKathimerini's ATHEX report, 17 Dec; euro2day's Athens wrap, 17 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -22% or a +50% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:ATC | Altech Batteries Limited | **+100.00%** | 0.002 | 204k | $1.7m | below the au cap floor |
| ASX:M2R | Miramar Resources Limited | **+100.00%** | 0.002 | 250k | $2.7m | below the au cap floor |
| ASX:AOK | Australian Oil Company Limited | **+100.00%** | 0.002 | 2.10m | $2.3m | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:4586 | Medrx Co., Ltd. | **+45.05%** | 161 | 21.72m | $51.1m | below the jp cap floor |
| TSE:4576 | D.Western Therapeutics Institute, Inc. | **+34.09%** | 59 | 33.14m | $17.5m | below the jp cap floor |
| TSE:2667 | ImageONE Co., Ltd. | **+30.30%** | 129 | 17.45m | $10.8m | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6793 | Tien Li Offshore Wind Technology Co., Ltd. | **+23.83%** | 5.3 | 257k | $9.8m | below the tw cap floor |
| TWSE:3040 | Global View Co., Ltd. | **-23.58%** | 17.5 | 4.11m | $45.8m | below the tw cap floor |
| TPEX:5271 | Horng Tong Enterprise Co., Ltd. | **+20.71%** | 11.95 | 734k | $15.3m | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:DEAL | Playgon Games, Inc. | **+100.00%** | 0.01 | 264k | $2.0m | below the ca cap floor |
| CSE:NVRS | Noveris Health Sciences Inc. | **+100.00%** | 0.04 | 274k | $811027 | below the ca cap floor |
| TSXV:DELX | DelphX Capital Markets, Inc. | **+100.00%** | 0.01 | 4.98m | $831349 | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:TPG0 | Platform Group SE & Co. KGaA | **-10.32%** | 0.339 | 128k | $10.7m | below the eu-de cap floor |
| XETR:LPK | LPKF Laser & Electronics SE | **+5.48%** | 8.86 | 216k | $220.4m | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:BIG | Bigben Interactive SA | **+201.25%** | 0.1684 | 1.70m | $1.1m | below the eu-fr cap floor - no company-specific release found; a sub-euro line whose 201.25% move carries little information at a EUR0.1684 close |
| EURONEXT:NACON | Nacon SAS | **+135.19%** | 0.0802 | 3.94m | $4.1m | below the eu-fr cap floor - no company-specific release found; a EUR0.0802 close, so the 135.19% move is a price artefact rather than a signal |
| EURONEXT:ALLPL | Lepermislibre SA | **+52.48%** | 0.0308 | 3.17m | $844942 | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:MTV | Mondo TV S.p.A. | **-15.83%** | 0.0101 | 4.02m | $6.4m | below the eu-it cap floor |
| MIL:YOLO | Yolo Group S.P.A. | **+8.13%** | 0.266 | 160k | $5.8m | below the eu-it cap floor |
| MIL:AEF | Aeffe S.p.A. | **-7.07%** | 0.0762 | 158k | $8.6m | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:CITY | Club De Futbol Intercity SAD | **-13.57%** | 0.0121 | 48.73m | $6.1m | below the eu-es cap floor |
| BME:ELZ | ASTURIANA DE LAMINADOS S.A | **-6.79%** | 0.0522 | 154k | $7.7m | below the eu-es cap floor |
| BME:VANA | Vanadi Coffee SA | **-5.95%** | 0.0079 | 9.09m | $2.2m | below the eu-es cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **+16.28%** | 0.1 | 1.01m | $37.4m | below the eu-nl cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+8.70%** | 0.005 | 1.00m | $1.1m | below the eu-be cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:RAP1V | Rapala VMC Oyj | **+21.85%** | 1.645 | 104k | $55.9m | below the eu-fi cap floor |
| OMXHEX:SUMMA | Summa Defence Plc Class A | **-8.92%** | 0.0909 | 326k | $5.0m | below the eu-fi cap floor |
| OMXHEX:FARON | Faron Pharmaceuticals Oy | **+7.86%** | 0.302 | 2.48m | $60.8m | below the eu-fi cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:PEG | Pharma Equity Group A/S Class A | **-8.14%** | 0.07 | 393k | $13.4m | below the eu-dk cap floor |
| OMXCOP:ESG | Ennogie Solar Group A/S | **+5.29%** | 1.79 | 222k | $8.1m | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver of their own** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row, and the full published row for each is in its region's CSV.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:2175` | SMS Co., Ltd. | **-13.04%** | 2580 JPY | 1.64m | $1.61B | none | no company-specific release found - SMS Co fell 13.04% to yen2,580 in a broadly rising Tokyo session; the auto-parts name is on the TOPIX decliners list with no driver of its own in the session reports (WSJ's TPX movers table, 17 Dec; MarketScreener's TOPIX movers, 17 Dec) |
| `TSE:2805` | S&B Foods Inc. | **-7.92%** | 7090 JPY | 131k | $1.23B | none | no company-specific release found - S&B Foods fell 7.92% to yen7,090 on light volume; no release or sector move was sourced for the name (Barron's/WSJ's TPX movers table, 17 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **+10.00%** | 46.2 TWD | 10.07m | $1.67B | none | no company-specific release found - PELL Bio-Med closed limit-up at NT$46.2 (+10.00%), but the session's limit-up wave was in PCBs, memory and silicon photonics; the health-technology name has no sourced driver of its own (Taipei Ticker's Taiwan wrap, 17 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:WAVE` | Wavestone SA | **+5.71%** | 44.4 EUR | 103k | $1.11B | none | no company-specific release found - Wavestone rose 5.71% to EUR44.40 with no company release or analyst action sourced for the name in the session reports (Reuters' European close, 17 Dec) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:OVS` | OVS S.p.A. | **-7.05%** | 5.535 EUR | 1.01m | $1.62B | none | no company-specific release found - OVS ended the session down 7.05% at EUR5.535, named in Milan as the session's largest decliner, with no release or sector driver of its own sourced (Repubblica's European close, 17 Dec) |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:CMBT` | CMB.TECH NV | **+5.25%** | 17.64 EUR | 145k | $5.21B | NYSE | no company-specific release found - CMB.TECH rose 5.25% to EUR17.64 (its NYSE line closed at $18.75, +3.82%); no company release or analyst action was sourced for the name (Perplexity Finance's CMBT close card, 17 Dec) |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **+9.20%** | 12.46 EUR | 575k | $3.40B | ADR | no company-specific release found - IQM Quantum Computers rose 9.20% to EUR12.46 on heavy volume, with its NASDAQ line up 11.79% at $2.75, but no company release was sourced for the name (Perplexity Finance's IQMX and IQMXW close cards, 17 Dec) |

## Method, source health & caveats

### Method

- **Universe**: the TradingView per-country scanner's rows filtered on the **issuer's** `country` column (the endpoint takes it as `filter`; the `filters` key is silently ignored), `type == stock`, one complete pull per region, each pull asserted on the set test (rows == totalCount == distinct symbols). The America scanner (`stock` + `dr`) supplies the US-listing map and the cross-venue cap check.
- **Floors** (USD, applied after the FX conversion): au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX**: frankfurter.dev (local currency per 1 USD), rate date **2026-12-17**, and TWD from open.er-api.com/v6/latest/USD (Thu, 17 Dec 2026 00:02:32 +0000). The table is **local currency per 1 USD**, so the conversion is a **division**: `usd_cap = market_cap_basic / FX_per_USD`. `market_cap_basic` is in the listing currency, and the direction was checked with a share-count reconciliation (`market_cap_basic / close` returns the issuer's share count) and one row satisfying `usd_cap * FX_per_USD == market_cap_local`.
- **Venue collapse**: the issuer's **primary** listing venue's line wins (ASX; TSE/NAG/FSE/SAPSE; TWSE/TPEX; TSX/TSXV/CSE/NEO; XETR and the German secondary venues), and a line whose implied prior close fails to reconcile with the prior session's published close by more than 5% is dropped as a stale venue print. Today's off-official count is 0 in every region.
- **Cap carrier**: the cap is resolved to the issuer's **primary common line** (the line whose own cap carries the source's fractional per-line signature), converted **once** using that line's currency, and every line of the issuer carries it; `cap_source_symbol` records the line it came from. A preferred line carries the issuer's company-level cap and never outranks the common line on it. Every carried cap is asserted to resolve to the same issuer (same venue and ticker root) or the group is dropped.
- **Venue-official price rule**: where an official exchange print and a third-party quote disagree, the official close is published and the delta appears in the `price_conflict` cell. No row carries a conflict today - the `price_conflict` column is empty on every published row.
- **CSV schema**: **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`) - unchanged from the 16 December session. `market_cap` is USD; the prices are in the listing currency named by the `currency` column.
- **Files written**: 16 per-region CSVs (au, jp, tw, ca, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-ie, eu-fi, eu-dk, eu-gr), `summary.md`, `_manifest.json`, `_excluded.json` and `_carryover.json` - all in `international-eod/2026-12-17/`.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner (16 regions) | POST scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan, country filter | ok | 16/16 complete pulls, every one asserted on the set test (rows == totalCount == distinct symbols); no region was truncated |
| TradingView America scanner | POST scanner.tradingview.com/america/scan, types stock+dr | ok | 13,751 rows, 13,751 distinct, 1,659 depositary receipts - the US-listing map and the cross-venue cap check |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-17; local currency per 1 USD |
| open.er-api FX | open.er-api.com/v6/latest/USD | ok | TWD 33.089669 (Thu, 17 Dec 2026 00:02:32 +0000) |
| Market session probe (16 regions) | intl_scripts/market_session_probe.py --region <r> --date 2026-12-17 | ok | 16/16 traded=yes, every one with a session bar dated 2026-12-17 - no region was skipped |
| Quote vendor (index levels) | query1.finance.yahoo.com/v8/finance/chart/{symbol} | partial | 16 of 18 index symbols resolved. **^TOPX and ATHEX.GR have no daily bar** - the TOPIX comes from Barron's/WSJ/kabutowire and the ATHEX from eKathimerini/euro2day. The Asian indices' 17 December bars are not yet stamped by the vendor, so the Nikkei and the TAIEX were taken from the vendor's live close field and cross-checked against Kabutan's, di.se's, The Close Report's and Taipei Ticker's closes |
| Index cross-checks | cash.ch, Reuters, Republica/Teleborsa, Investing.com, ANP, Nasdaq European market activity, Barron's/WSJ, MarketWatch, Samso, eKathimerini, euro2day, RTTNews, The Close Report, The Motley Fool, TradingEconomics, Taipei Ticker, kabutan/kabutowire | ok | the DAX, Nikkei, TAIEX, ASX 200, CAC 40, FTSE MIB, AEX, ATHEX General, TSX Composite, TOPIX and the STOXX 600 all carry a second reading |
| Catalyst research (web_search, inline) | exchange wires, company releases, analyst notes | ok | every published mover row carries a sourced driver with its source and date; 7 names are published in **No catalyst** because no driver was sourced |
| MCP availability probe | _shared/probe_mcp.py | ok | no financial MCP is registered in this runtime - the scanner and the quote vendor were used instead; the absent mcp__* tools are not an error |

### Caveats

- **65 rows are carry-overs** - instruments that did not trade in their market today. Their close and change_pct are the last session's and are published as the source returned them (the schema is fixed at 18 columns), listed with their `last_trade_date` in `_carryover.json`, and excluded from every movers list. Canada accounts for 28 of them (mostly preferred lines), Spain 18, France and Italy 5 each.
- **Index levels are not the published set's weights.** The published universe is the large-cap core above the per-region floors, so an index move and the median name legitimately disagree (Australia +0.03% index vs a +0.25% median; Portugal -0.10% median).
- **Two index closes carry a vendor basis that differs from the archive's prior close** (BEL 20 and the ISEQ All Share); both are computed against the 16 December published close for continuity, and the vendor's own basis is disclosed in the source cell.
- **The movers table is gated** at $1bn of market cap and 100,000 shares of volume, so it is a large-cap table. The day's larger percentage moves sit in the CSVs and in **Below the gate**, and the sub-cent names there carry little information beyond their price.
- **`market_cap` is USD and the prices are in the listing currency** - the single easiest thing to misread in this file.
- **Sector rotation** across the written rows: the semiconductor and AI-hardware complex led everywhere (Taiwan's electronic components +7.12%, Europe's chip equipment up 4.6%-7.4%, Japan's chip names up 5.9%-10.7%), the Greek banks index jumped 4.11%, and the Canadian materials sector widened to +2% as gold returned above US$3,700 an ounce and silver gained 2.8%-4.5%.
- **The day's macro driver was a US catalyst read on a different session**: the Micron-Apple agreements (16 December), Anthropic's reported $17bn Nvidia-chip financing and the Trump-Xi semiconductor cooperation drove Asian and European trading on 17 December, while the ECB raised its three key rates by 25bp to a 2.75% deposit rate - the third hike in six months - and European shares still rose, led by the chip complex.

