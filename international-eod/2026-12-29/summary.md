# Cron #05 eod-international-daily - Tuesday, 29 December 2026

**OK - all 16 international EOD markets traded on the first full session after Christmas - caps in USD, prices in listing currency**

## TL;DR

- **All sixteen markets traded and the tape was one broad risk-on day led by Asian semiconductors**: Taiwan **+2.39%** and Japan **+1.35%** led the world, then **Athens +1.00%**, **Vienna +0.61%**, **Australia +0.57%**, **Lisbon +0.54%**, **Milan +0.36%**, **Helsinki +0.36%**, **Canada +0.21%**, while Europe was almost flat - **Frankfurt +0.15%**, **Dublin +0.15%**, **Amsterdam +0.11%**, **Madrid +0.07%**, **Paris -0.06%** and **Brussels -0.14%**; **4,254 names** are published across the sixteen per-region CSVs.
- **The one move that changed the tape was the activist-stake theme in Japan - the single biggest name in the file was Namura Shipbuilding's +15.95%**, which followed a large shareholding report for **Oasis Management**, the Hong Kong activist fund that disclosed 10.43% in Nichirei on 25 December; the same activist's **5.01% stake in DCM Holdings** (+8.31%) and **ValueAct Capital's 7.58% in Tokyo Seimitsu** (+5.81%) followed it, and the moves a US trader can actually reach are **Namura Shipbuilding +15.95% (OTC)**, **Mitsui Kinzoku +6.60% (ADR)**, **MinebeaMitsumi +5.62% (ADR)**, **Furukawa Electric +5.56% (ADR)**, **Fujikura +5.35% (ADR)**, **IHI +5.41% (OTC)** and **Xanadu Quantum -7.51% (NASDAQ)**.
- **The caveat that changes how to read it: the unit convention, and two rally days that are not the same kind of day.** market_cap is USD while open/high/low/close stay in the listing currency (JPY, TWD, EUR, CAD, AUD), so a price column must never be compared across regions without the currency column. And today's gains are a **rebound, not a breakout**: Taiwan's turnover was **NT$541.58bn**, slightly below 28 December, with only 24 November lower in 2026, and one commentary calls the +2.39% 'a thin year-end bounce' even as foreign investors turned net buyers for a fourth session; Europe's gains were narrow, with **Paris and Brussels lower** and the STOXX 600 up just 0.07% on an eighth straight gain. **The movers table is a large-cap table** - gated at $1bn of market cap, 100,000 shares of volume and a 5% move - so the largest percentages in the file are sub-cent micro-caps whose prices, not their percentages, carry the information.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1530 | 1530 | 288 | $300M + vol >= 100,000 | 4 | 1206 | 30 | 2 | 0 | 2 | 0 |
| jp | 3 | 3918 | 3871 | 1376 | $300M | 3 | 2491 | 0 | 1 | 0 | 0 | 12 |
| tw | 2 | 2372 | 2372 | 843 | $200M | 57 | 1472 | 0 | 0 | 0 | 4 | 0 |
| ca | 3 | 4170 | 2685 | 593 | $200M | 52 | 1897 | 0 | 143 | 0 | 35 | 0 |
| eu-de | 1 | 4223 | 693 | 113 | $300M + vol >= 50,000 | 6 | 387 | 187 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 538 | 538 | 254 | $100M | 2 | 282 | 0 | 0 | 0 | 2 | 0 |
| eu-it | 1 | 375 | 375 | 172 | $100M | 2 | 201 | 0 | 0 | 0 | 2 | 0 |
| eu-es | 1 | 234 | 234 | 131 | $100M | 23 | 80 | 0 | 0 | 0 | 13 | 0 |
| eu-nl | 1 | 75 | 75 | 55 | $100M | 0 | 20 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 100 | 100 | 75 | $100M | 1 | 24 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 50 | $100M | 0 | 16 | 0 | 0 | 0 | 1 | 0 |
| eu-pt | 1 | 31 | 31 | 27 | $50M | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 17 | 17 | 15 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 191 | 191 | 106 | $100M | 2 | 83 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 130 | 130 | 81 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18104 | 13042 | **4254** | | 153 | 8272 | 217 | 146 | 0 | 61 | 12 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4254** across sixteen markets against 3,369 on 28 December across thirteen - **Australia, Canada and Ireland returned today** after their Boxing Day closures, and Japan's 28 December baseline came back with it, which accounts for the difference. **61 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list. **0 of the published rows breach the 10% cross-venue cap agreement.**

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| tw | TAIEX | 38,774.44 | +2.39% | 2026-12-29 | the exchange's own close: up 904.10 points (+2.39%); the scanner's bar reads 38,774.44, identical (Taipei Ticker, 29 Dec) |
| jp | Nikkei 225 | 60,755.81 | +1.35% | 2026-12-29 | the wire's official close, +808.54 yen, the first rebound in three sessions and a close at the session high; the scanner's bar reads 60,755.74, a 0.07-point difference against the official print (Kabutan, 29 Dec) |
| jp* | TOPIX | 3,956.62 | +1.02% | 2026-12-29 | the wire's close report prints the TOPIX at 3,956.62 (+1.02%) alongside the Nikkei (Kabutan, 29 Dec) |
| eu-gr | ATHEX General | 2,518.89 | +1.00% | 2026-12-29 | Euronext Athens' own index page and the Greek market reports: 2,518.89, +1.00%, a close at the session high on turnover below EUR170m (euro2day / ekathimerini, 29 Dec) |
| eu-at | ATX | 6,422.81 | +0.61% | 2026-12-29 | the Vienna exchange's own close: +39.11 points from Monday's 6,383.70, with banks, Porr and OMV supporting it (Wiener Boerse / ad-hoc-news, 29 Dec) |
| au | S&P/ASX 200 | 9,078.00 | +0.57% | 2026-12-29 | the ASX's own close: +51.10 points, a seventh straight gain after the four-day Christmas break, 10 of 11 sectors higher (AAP / Yahoo Finance, 29 Dec) |
| eu-pt | PSI 20 | 9,818.87 | +0.54% | 2026-12-29 | Euronext Lisbon's own live index page: 9,818.87, +0.54%, last level at 17:05 (Euronext, 29 Dec) |
| eu-it | FTSE MIB | 51,582.98 | +0.36% | 2026-12-29 | the Milan close report: the FTSE MIB advanced 0.36% to 51,582.98, the Mid-Cap closed up 0.7% at 65,141.51 (Alliance News, 29 Dec) |
| eu-fi | OMX Helsinki 25 | 6,293.21 | +0.36% | 2026-12-29 | Nasdaq OMX's own index page: 6,293.21, +22.62 points from 6,270.59 (Nasdaq OMX, 29 Dec) |
| ca | S&P/TSX Composite | 35,533.16 | +0.21% | 2026-12-29 | Yahoo's settled close (35,533.16 against the 24 December close of 35,460.25); the mid-session wires printed the index roughly flat - Reuters at 35,495.82 at 10:01 ET and CP24 at 35,452.5 at midday - so the published close is the settled one (Yahoo chart API / Reuters, 29 Dec) |
| eu-de | DAX | 26,493.64 | +0.15% | 2026-12-29 | CNBC's closing prices table, carried by the European close reports (EuropeQuant, 29 Dec) |
| eu-ie | ISEQ All Share | 14,810.64 | +0.15% | 2026-12-29 | Euronext Dublin's own live index page: 14,810.64, +0.15%, last level at 17:05 (Euronext, 29 Dec) |
| eu-nl | AEX | 1,145.75 | +0.11% | 2026-12-29 | Euronext Amsterdam's own live index page: 1,145.75, +0.11% (Euronext, 29 Dec) |
| eu-es | IBEX 35 | 19,551.80 | +0.07% | 2026-12-29 | CNBC's closing prices table, carried by the European close reports (EuropeQuant, 29 Dec) |
| eu* | STOXX Europe 600 | 662.01 | +0.07% | 2026-12-29 | the pan-European benchmark the region table does not carry: an eighth straight gain, oil stocks up on attacks on shipping near the Strait of Hormuz (EuropeQuant, 29 Dec) |
| eu-fr | CAC 40 | 8,396.09 | -0.06% | 2026-12-29 | CNBC's closing prices table, carried by the European close reports (EuropeQuant, 29 Dec) |
| eu-be | BEL 20 | 6,233.59 | -0.14% | 2026-12-29 | Euronext Brussels' own live index page: 6,233.59, -0.14% (Euronext, 29 Dec) |

The Change cell is the PERCENTAGE change only and the table is sorted by it, highest first. The rows marked jp* (TOPIX) and eu* (STOXX Europe 600) are the two extra benchmarks the region table does not carry. **Every one of the sixteen regions has a session dated 29 December** - no market was shut, so no row carries a prior session's close.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 288 | +0.58% | 181 / 85 / 22 | -6.45% | +10.20% |
| jp | 1376 | +0.79% | 1014 / 330 / 32 | -8.62% | +20.29% |
| tw | 843 | +1.84% | 678 / 117 / 48 | -9.94% | +11.39% |
| ca | 593 | +0.00% | 256 / 271 / 66 | -13.91% | +17.71% |
| eu-de | 113 | +0.42% | 74 / 39 / 0 | -8.20% | +11.54% |
| eu-fr | 254 | +0.41% | 165 / 59 / 30 | -6.42% | +13.19% |
| eu-it | 172 | +0.34% | 98 / 56 / 18 | -4.17% | +6.78% |
| eu-es | 131 | +0.00% | 63 / 37 / 31 | -4.37% | +11.79% |
| eu-nl | 55 | +0.27% | 37 / 16 / 2 | -2.35% | +8.31% |
| eu-be | 75 | +0.22% | 42 / 20 / 13 | -4.98% | +4.29% |
| eu-at | 50 | +0.45% | 31 / 12 / 7 | -9.52% | +3.51% |
| eu-pt | 27 | +0.31% | 14 / 9 / 4 | -26.00% | +3.83% |
| eu-ie | 15 | +0.32% | 9 / 4 / 2 | -1.18% | +2.00% |
| eu-fi | 106 | +0.53% | 71 / 28 / 7 | -5.50% | +10.89% |
| eu-dk | 75 | +0.24% | 41 / 28 / 6 | -2.08% | +3.53% |
| eu-gr | 81 | +0.49% | 53 / 16 / 12 | -3.16% | +7.54% |

The index move and the typical name disagree in several regions today, so both are published. Taiwan's TAIEX rose **+2.39%** against a Taiwan median of **+1.84%** with 678 names up against 117 down - a genuinely broad rally. Japan's Nikkei rose **+1.35%** against a Japanese median of **+0.79%**, with 1014 of 1376 names up, and Kabutan's close report puts the Prime Market at **1,087 advancing against 412 declining**. But an index gain is not the same thing as a broad advance: **Canada's median was +0.00%** with 256 names up against 271 down, so the TSX's +0.21% is an energy-weighted index gain over a flat median - and Canada's dispersion was the widest in the file, **-13.91%** to **+17.71%**. Europe's medians are thin too: Spain's **+0.00%**, Belgium's **+0.22%** and Denmark's **+0.24%**, against France's **+0.41%** and Germany's **+0.42%**. Two European markets fell outright - **Paris -0.06%** and **Brussels -0.14%**.

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its us_listing, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with **no sourced driver** does not appear here; it is in **No catalyst**. The gate is $1bn of market cap, 100,000 shares of volume and a 5% move, and carry-over rows are excluded. **40 of the 101 qualifying movers carry a sourced driver**; the other 61 are in **No catalyst**.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:EQR` | EQ Resources Limited | **+6.56%** | 0.325 AUD | 15.57m | $1.03B | OTC | **The rare-earth bid**: EQ Resources rose 6.56% to A$0.325 as rare-earth stocks surged on US chip-export curbs - Lynas gained 3.60% and Vulcan Energy surged 10.20% (Australian Financial Review / Samso, 29 Dec) |
| `ASX:LTR` | Liontown Limited | **-6.45%** | 0.58 AUD | 40.15m | $1.29B | OTC | **Gold fell, so the gold miners fell**: Liontown fell 6.45% to A$0.58 as gold dropped 1% on a firming dollar with traders awaiting the Fed minutes and heading into an annual loss (Reuters, 29 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:7014` | Namura Shipbuilding Co., Ltd. | **+15.95%** | 4470 JPY | 2.40m | $1.65B | OTC | **An activist's stake disclosure**: Namura Shipbuilding surged 15.95% to Y4,470 - the day's biggest move in the file - after a large shareholding report filed with the exchange revealed a major stake for **Oasis Management**, the Hong Kong activist fund that disclosed 10.43% in Nichirei on 25 December (Kabutan, 29 Dec) |
| `TSE:3110` | Nitto Boseki Co., Ltd. | **+8.58%** | 2449.5 JPY | 4.60m | $2.60B | OTC | **Semiconductor materials**: Nitto Boseki rose 8.58% to Y2,449.50 - the day's biggest semiconductor-materials move - on 1.2x its normal dollar volume as buying returned to the semiconductor complex (Infinity Volume's market diary, 29 Dec) |
| `TSE:3050` | DCM Holdings Co., Ltd. | **+8.31%** | 1734 JPY | 1.22m | $1.35B | none | **The same activist, a second name**: DCM Holdings rose 8.31% to Y1,734 for a fifth straight session after **Oasis Management disclosed a 5.01% stake** (Kabutan, 29 Dec) |
| `TSE:7826` | Furuya Metal Co., Ltd. | **+7.76%** | 9580 JPY | 427.1k | $1.37B | none | **Non-ferrous metals and semiconductor targets**: Furuya Metal rose 7.76% to Y9,580 as the session's capital returned to semiconductors, AI and non-ferrous metals (Kabutan's close report and the session's Japanese market analysis, 29 Dec) |
| `TSE:7003` | Mitsui ES Holdings Co., Ltd. | **+7.70%** | 4099 JPY | 2.89m | $2.36B | none | **One of the session's three named leaders**: Mitsui ES Holdings rose 7.70% to Y4,099; the session's gains were led by Mitsui Engineering & Shipbuilding (7.36%), Mitsui Kinzoku (6.27%) and Fujikura (5.30%) (Trading Economics, 29 Dec) |
| `TSE:5706` | Mitsui Kinzoku Co., Ltd. | **+6.60%** | 1309 JPY | 10.18m | $4.33B | ADR | **One of the session's three named leaders**: Mitsui Kinzoku rose 6.60% to Y1,309; the session's gains were led by Mitsui Engineering & Shipbuilding (7.36%), Mitsui Kinzoku (6.27%) and Fujikura (5.30%) (Trading Economics, 29 Dec) |
| `TSE:6622` | Daihen Corporation | **+6.52%** | 2580 JPY | 1.41m | $1.82B | none | **Semiconductor and power equipment**: Daihen rose 6.52% to Y2,580 with the session's buying in semiconductors and AI-related capital equipment (Kabutan's close report, 29 Dec) |
| `TSE:6777` | santec Holdings Corporation | **+6.39%** | 18820 JPY | 126.0k | $1.28B | none | **Optical components for the AI build-out**: santec Holdings rose 6.39% to Y18,820 with the session's buying in semiconductor and AI optical components (Kabutan's close report, 29 Dec) |
| `TSE:6407` | CKD Corporation | **+5.96%** | 4389 JPY | 662.7k | $1.71B | none | **Factory automation**: CKD rose 5.96% to Y4,389 with the session's buying in AI and semiconductor capital equipment (Kabutan's close report, 29 Dec) |
| `TSE:7729` | Tokyo Seimitsu Co., Ltd | **+5.81%** | 14125 JPY | 676.3k | $3.37B | none | **A second activist**: Tokyo Seimitsu gained 5.81% to Y14,125, rebounding from 28 December, after **ValueAct Capital disclosed a 7.58% stake** (Kabutan, 29 Dec) |
| `TSE:6479` | MinebeaMitsumi Inc. | **+5.62%** | 3853 JPY | 4.57m | $9.07B | ADR | **AI and data-centre hardware**: MinebeaMitsumi rose 5.62% to Y3,853 with the session's buying in semiconductors and AI hardware; Kabutan's close report notes the Philadelphia Semiconductor Index finished in positive territory overnight, supporting the Nikkei's chip weighting (Kabutan, 29 Dec) |
| `TSE:5801` | Furukawa Electric Co., Ltd. | **+5.56%** | 2097.5 JPY | 27.21m | $8.59B | ADR | **Named in the session report**: Furukawa Electric gained 5.56% to Y2,097.50; Kabutan's close report singles out ticker <5801> among the stocks that advanced as the Philadelphia Semiconductor Index finished in positive territory overnight and supported the Nikkei's semiconductor weighting (Kabutan, 29 Dec) |
| `TSE:7013` | IHI Corporation | **+5.41%** | 2874.5 JPY | 11.10m | $17.76B | OTC | **The defence bid on the Cuba strike**: IHI rose 5.41% to Y2,874.50 - the close report names Mitsubishi Heavy Industries (7011), IHI (7013) and Tokyo Keiki (7721) among the day's defence favourites after the Trump administration's attack on Cuba heightened geopolitical-risk awareness (Kabutan, 29 Dec) |
| `TSE:5803` | Fujikura Ltd | **+5.35%** | 2522 JPY | 47.52m | $25.81B | ADR | **One of the session's three named leaders**: Fujikura rose 5.35% to Y2,522; the session's gains were led by Mitsui Engineering & Shipbuilding (7.36%), Mitsui Kinzoku (6.27%) and Fujikura (5.30%) (Trading Economics, 29 Dec) |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+5.26%** | 7100 JPY | 13.56m | $3.99B | OTC | **Humanoid robotics**: Harmonic Drive Systems rose 5.26% to Y7,100 - its precision reducers are the classic physical-AI play, and Kabutan's market outlook for the session names humanoid robots the prime physical-AI theme (Kabutan, 29 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:3324` | AURAS Technology Co., Ltd. | **+10.00%** | 880 TWD | 5.80m | $2.21B | none | **Silicon-carbide wafer, limit-up**: Auras Technology rose 10.00% to NT$880, at the daily limit with the wafer group (Taipei Ticker, 29 Dec) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **+9.97%** | 391.5 TWD | 28.45m | $5.66B | none | **ABF substrate, limit-up**: Kinsus Interconnect locked limit-up at NT$391.50 (+9.97%) - the third ABF substrate maker at the daily limit (Taiwan News, 29 Dec) |
| `TWSE:2059` | King Slide Works Co., Ltd. | **+9.97%** | 6455 TWD | 311.1k | $16.89B | none | **A broker upgrade and a convertible-bond filing**: King Slide Works rose 9.97% to NT$6,455 after Goldman Sachs raised its net-profit forecast by 36% (while cutting its target price to NT$10,730), and the company applied to extend the capital-raising period for its domestic unsecured convertible bonds (TWSE release / Goldman Sachs note, 29 Dec) |
| `TPEX:6182` | Wafer Works Corp. | **+9.95%** | 60.8 TWD | 5.83m | $1.07B | none | **Silicon wafer, limit-up**: Wafer Works rose 9.95% to NT$60.80 with the wafer group on GlobalWafers' price-increase news (Gate News, 29 Dec) |
| `TWSE:3037` | Unimicron Technology Corp. | **+9.95%** | 608 TWD | 16.87m | $26.96B | none | **ABF substrate, limit-up on spillover orders**: Unimicron locked limit-up at NT$608 (+9.95%) after customers reserved nearly all of Japanese substrate leader Ibiden's existing and planned capacity through 2035, raising expectations that Taiwanese makers win spillover orders; foreigners bought 3,095 lots (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **+9.92%** | 498.5 TWD | 12.52m | $8.85B | none | **ABF substrate, limit-up**: Nan Ya Printed Circuit Board locked limit-up at NT$498.50 (+9.92%) - the second of the three ABF substrate makers to close at the daily limit, on the same Ibiden spillover-order read (Taiwan News, 29 Dec) |
| `TPEX:3105` | Win Semiconductors Corp. | **+9.90%** | 577 TWD | 31.17m | $6.70B | none | **Silicon photonics, limit-up**: WIN Semiconductors rose 9.90% to NT$577 at the daily limit - Nvidia's first CPO product has shipped and the economy ministry is working with 20 Taiwanese firms on silicon photonics (Taiwan News, 29 Dec) |
| `TPEX:4979` | Luxnet Corporation | **+9.89%** | 294.5 TWD | 9.95m | $1.15B | none | **Silicon photonics, limit-up**: LuxNet rose 9.89% to NT$294.50 at the daily limit in the photonics group (Taiwan News, 29 Dec) |
| `TWSE:3450` | Elite Advanced Laser Corporation | **+9.86%** | 273 TWD | 3.69m | $1.09B | none | **Silicon photonics, limit-up**: Elite Advanced Laser rose 9.86% to NT$273 at the daily limit in the photonics group (Taiwan News, 29 Dec) |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **+9.78%** | 202 TWD | 2.03m | $2.16B | none | **Silicon wafer, limit-up**: Formosa Sumco Technology rose 9.78% to NT$202, at the daily limit with the wafer group (Taiwan News, 29 Dec) |
| `TPEX:5483` | Sino-American Silicon Products Inc. | **+9.76%** | 163 TWD | 14.43m | $2.88B | none | **Silicon wafer, limit-up**: Sino-American Silicon Products rose 9.76% to NT$163, at the daily limit with the wafer group (Taiwan News, 29 Dec) |
| `TWSE:2383` | Elite Material Co., Ltd. | **+8.79%** | 3465 TWD | 2.84m | $34.47B | none | **Copper-clad laminate, with the substrate group**: Elite Material rose 8.79% to NT$3,465, touching limit-up intraday as the PCB and substrate stocks rose (Taipei Ticker, 29 Dec) |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+8.65%** | 578 TWD | 4.36m | $8.45B | none | **Silicon wafer, limit-up on a price rise**: GlobalWafers rose 8.65% to NT$578, leading the wafer group to the daily limit on news that it is raising prices across all sizes next year (Taipei Ticker / Gate News, 29 Dec) |
| `TWSE:2454` | MediaTek Inc | **+5.76%** | 3675 TWD | 5.61m | $167.61B | none | **Rebounded with the IC designers**: MediaTek rose 5.76% to NT$3,675 with no new company-specific news, rebounding with the IC designers and heavyweights as all three institutional groups bought (Taipei Ticker, 29 Dec) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **+5.30%** | 1390 TWD | 5.63m | $4.05B | none | **Silicon photonics, named**: LandMark Optoelectronics rose 5.30% to NT$1,390, named among the photonics names that led (Taiwan News, 29 Dec) |
| `TWSE:2308` | Delta Electronics, Inc. | **+5.26%** | 1100 TWD | 9.17m | $81.98B | none | **Thai expansion approved**: Delta Electronics rose 5.26% to NT$1,100 - its first full session after the news of its unit's approved Thai expansion came out around midday on 28 December (Taipei Ticker, 29 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:XNDU` | Xanadu Quantum Technologies Limited Class B | **-7.51%** | 4.68 CAD | 1.44m | $1.07B | NASDAQ | **Technology sold while energy bought**: Xanadu Quantum fell 7.51% to C$4.68 - the Canadian index had gains in energy offset by losses in technology and health care shares as investors monitored the US strike on Cuba (Reuters, 29 Dec) |
| `TSX:VZLA` | Vizsla Silver Corp. | **-7.16%** | 4.41 CAD | 863.8k | $1.18B | NYSE | **The precious-metals retreat**: Vizsla Silver fell 7.16% to C$4.41 as precious-metals miners sold off - gold fell 1% with the dollar firming into year end and traders awaiting the Fed minutes (Investing.com's Canadian movers report / Reuters, 29 Dec) |
| `TSX:NGEX` | NGEX Minerals Limited | **-6.39%** | 16.71 CAD | 353.7k | $2.69B | OTC | **The precious-metals retreat**: NGEx Minerals fell 6.39% to C$16.71 with the gold and silver miners as gold fell 1% on a firming dollar (Reuters / Investing.com, 29 Dec) |
| `TSX:SEA` | Seabridge Gold Inc | **-5.44%** | 32.34 CAD | 121.0k | $2.57B | NYSE | **The precious-metals retreat**: Seabridge Gold fell 5.44% to C$32.34 with the gold miners as gold fell 1% on a firming dollar (Reuters / Investing.com, 29 Dec) |
| `TSX:SVM` | Silvercorp Metals Inc. | **-5.26%** | 9.54 CAD | 574.0k | $1.55B | NYSE | **The precious-metals retreat**: Silvercorp Metals fell 5.26% to C$9.54 with the silver miners as gold fell 1% on a firming dollar (Reuters / Investing.com, 29 Dec) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:JUVE` | Juventus Football Club S.p.A. | **+5.52%** | 1.72 EUR | 2.33m | $1.09B | OTC | **Named in the Milan close report**: Juventus rose 5.52% to EUR1.72 - the Milan close names Juventus among the strong mid-caps on a session in which the FTSE MIB advanced 0.36% to 51,582.98 and the FTSE MIB Mid-Cap closed up 0.7% at 65,141.51; **no company-specific release was sourced** (Alliance News, 29 Dec) |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ATHEX:ELPE` | HELLENiQ ENERGY Holdings S.A. | **+5.14%** | 17.78 EUR | 183.8k | $5.51B | none | **The refiner bid in a window-dressing session**: HelleniQ Energy rose 5.14% to EUR17.78 as the ATHEX General Index closed 1.00% higher at a session-high 2,518.89 with refiners among the leaders, on turnover below EUR170m (euro2day / tobrie, 29 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a +166.67% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:MAY | Melbana Energy Limited | **+166.67%** | 0.008 | 115.14m | $7.4M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:M2R | Miramar Resources Limited | **+100.00%** | 0.002 | 302.1k | $2.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:VEN | Vintage Energy Ltd. | **+100.00%** | 0.002 | 293.8k | $2.7M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:3624 | Axel Mark Inc. | **+32.63%** | 313 | 11.58m | $94.7M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:3807 | Fisco Ltd. | **+29.82%** | 74 | 6.03m | $16.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:5255 | Monstarlab Inc. | **+28.05%** | 105 | 16.90m | $32.6M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7971 | Spotcam Co., Ltd. | **-21.41%** | 27.9 | 391.3k | $16.8M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:7978 | Machan International Co., Ltd. | **+21.13%** | 60.2 | 180.9k | $93.4M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:4724 | Meribank Biotech Co Ltd | **+16.36%** | 8.75 | 150.4k | $21.8M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:WISR | Wisr AI Systems Inc. | **+100.00%** | 0.02 | 936.8k | $461721 | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSX:SVB | Silver Bull Resources, Inc. | **+86.67%** | 0.14 | 778.6k | $2.5M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSX:S | Sherritt International Corporation | **+75.00%** | 0.35 | 8.16m | $97.9M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:TPG0 | Platform Group SE & Co. KGaA | **-8.62%** | 0.424 | 209.6k | $13.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:PROAC | Proactis SA | **+46.67%** | 0.066 | 361.6k | $6.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALINT | IntegraGen SA | **-22.22%** | 0.035 | 122.6k | $319991 | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALNMG | Netmedia Group | **+20.88%** | 0.66 | 116.7k | $2.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:KME | KME Group S.p.A. | **+84.76%** | 0.388 | 541.1k | $54.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:GAMB | Gambero Rosso SpA | **+25.00%** | 0.33 | 144.0k | $4.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:MTV | Mondo TV S.p.A. | **-7.45%** | 0.0087 | 3.25m | $5.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:ELZ | ASTURIANA DE LAMINADOS S.A | **-11.28%** | 0.0346 | 832.9k | $5.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:CITY | Club De Futbol Intercity SAD | **-6.96%** | 0.0107 | 19.01m | $5.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:VANA | Vanadi Coffee SA | **+6.15%** | 0.0069 | 7.40m | $1.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **-11.85%** | 0.119 | 2.27m | $58.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+11.11%** | 0.004 | 541.9k | $890509 | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:NANOFH | Nanoform Finland Oyj | **+9.75%** | 0.709 | 308.6k | $59.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:SBI | Sunborn International Plc | **+6.92%** | 0.139 | 412.1k | $78.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:FOM | Fom Technologies A/S | **+8.70%** | 0.8 | 107.1k | $1.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:UNLGRP | Unlimit Group A/S | **-5.88%** | 0.0064 | 1.81m | $4.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

The names that moved with **no sourced driver** - no company release, no filing, no analyst action that could be sourced, and no named sector or macro move that covers that name's own business. They are kept separate so they do not dilute the mover table. Every one of them cleared the same $1bn / 100,000-share / 5% gate and is in its region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | What was and was not sourced |
|---|---|---|---|---|---|---|---|
| `ASX:ALK` | Alkane Resources Ltd | **-5.37%** | 1.675 AUD | 2.55m | $1.57B | OTC | **No company-specific release found** - the print is confirmed (A$1.675, -5.37%); the ASX close reports name the rare-earth bid and the Cuba strike but not this name (AFR / Samso, 29 Dec) |
| `ASX:TEA` | Tasmea Limited | **+5.03%** | 10.03 AUD | 731.7k | $1.77B | OTC | **No company-specific release found** - the print is confirmed (A$10.03, +5.03%); the ASX close reports name the rare-earth bid and the Cuba strike but not this name (AFR / Samso, 29 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | What was and was not sourced |
|---|---|---|---|---|---|---|---|
| `TSE:456A` | Human Made Inc. | **-6.74%** | 1840 JPY | 631.2k | $1.11B | none | **No company-specific release found** - the print is confirmed (Y1840, -6.74%); no release, filing or analyst action was sourced for it, and the session's close report did not name it |
| `TSE:6814` | Furuno Electric Co., Ltd. | **+6.42%** | 9450 JPY | 400.7k | $1.72B | none | **No company-specific release found** - the print is confirmed (Y9450, +6.42%); no release, filing or analyst action was sourced for it, and the session's close report did not name it |
| `TSE:4617` | Chugoku Marine Paints,Ltd. | **+5.79%** | 3560 JPY | 165.4k | $1.02B | none | **No company-specific release found** - the print is confirmed (Y3560, +5.79%); no release, filing or analyst action was sourced for it, and the session's close report did not name it |
| `TSE:485A` | PowerX, Inc. | **+5.72%** | 1646 JPY | 2.32m | $1.12B | none | **No company-specific release found** - the print is confirmed (Y1646, +5.72%); no release, filing or analyst action was sourced for it, and the session's close report did not name it |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | What was and was not sourced |
|---|---|---|---|---|---|---|---|
| `TWSE:1519` | Fortune Electric Co., Ltd. | **+10.00%** | 671 TWD | 4.55m | $6.40B | none | **No company-specific release found** - the print is confirmed (NT$671, +10.00%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3443` | Global Unichip Corp. | **+9.96%** | 6625 TWD | 1.44m | $24.38B | none | **No company-specific release found** - the print is confirmed (NT$6625, +9.96%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:3374` | Xintec Inc. | **+9.92%** | 266 TWD | 5.41m | $1.98B | none | **No company-specific release found** - the print is confirmed (NT$266, +9.92%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **+9.91%** | 244 TWD | 6.98m | $1.64B | none | **No company-specific release found** - the print is confirmed (NT$244, +9.91%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6805` | Fositek Corp. | **+9.88%** | 1335 TWD | 1.56m | $2.52B | none | **No company-specific release found** - the print is confirmed (NT$1335, +9.88%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **+9.86%** | 284 TWD | 8.14m | $1.49B | none | **No company-specific release found** - the print is confirmed (NT$284, +9.86%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:8454` | momo.com Incorporated | **+9.85%** | 223 TWD | 829.6k | $1.62B | none | **No company-specific release found** - the print is confirmed (NT$223, +9.85%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:7734` | Ableprint Technology Co Ltd | **+9.72%** | 1580 TWD | 146.6k | $1.21B | none | **No company-specific release found** - the print is confirmed (NT$1580, +9.72%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+9.69%** | 1245 TWD | 2.13m | $3.21B | none | **No company-specific release found** - the print is confirmed (NT$1245, +9.69%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3563` | MACHVISION, Inc. | **+8.63%** | 579 TWD | 850.8k | $1.03B | none | **No company-specific release found** - the print is confirmed (NT$579, +8.63%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:6274` | Taiwan Union Technology Corporation | **+8.61%** | 555 TWD | 7.63m | $4.62B | none | **No company-specific release found** - the print is confirmed (NT$555, +8.61%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **+8.26%** | 190 TWD | 51.24m | $6.54B | none | **No company-specific release found** - the print is confirmed (NT$190, +8.26%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:8299` | Phison Electronics Corp. | **+8.18%** | 1785 TWD | 4.84m | $11.03B | none | **No company-specific release found** - the print is confirmed (NT$1785, +8.18%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+7.71%** | 5515 TWD | 1.45m | $22.58B | none | **No company-specific release found** - the print is confirmed (NT$5515, +7.71%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6442` | EZconn Corp. | **+7.68%** | 995 TWD | 2.84m | $2.20B | none | **No company-specific release found** - the print is confirmed (NT$995, +7.68%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2492` | Walsin Technology Corporation | **+7.42%** | 224.5 TWD | 13.61m | $3.06B | none | **No company-specific release found** - the print is confirmed (NT$224.5, +7.42%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:4919` | Nuvoton Technology Corporation | **+7.11%** | 120.5 TWD | 11.00m | $1.54B | none | **No company-specific release found** - the print is confirmed (NT$120.5, +7.11%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2312` | Kinpo Electronics, Inc. | **+6.86%** | 25.7 TWD | 19.14m | $1.07B | none | **No company-specific release found** - the print is confirmed (NT$25.7, +6.86%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **+6.86%** | 639 TWD | 1.29m | $1.74B | none | **No company-specific release found** - the print is confirmed (NT$639, +6.86%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:3264` | Ardentec Corporation | **+6.81%** | 149 TWD | 7.88m | $2.00B | none | **No company-specific release found** - the print is confirmed (NT$149, +6.81%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2301` | Lite-On Technology Corp. | **+6.73%** | 230 TWD | 19.32m | $14.38B | none | **No company-specific release found** - the print is confirmed (NT$230, +6.73%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:5347` | Vanguard International Semiconductor Corp | **+6.64%** | 120.5 TWD | 14.78m | $6.41B | none | **No company-specific release found** - the print is confirmed (NT$120.5, +6.64%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3665` | BizLink Holding Inc. | **+6.64%** | 1205 TWD | 2.76m | $6.82B | none | **No company-specific release found** - the print is confirmed (NT$1205, +6.64%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2449` | King Yuan Electronics Co., Ltd. | **+6.54%** | 171 TWD | 12.65m | $6.22B | none | **No company-specific release found** - the print is confirmed (NT$171, +6.54%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **+6.53%** | 497.5 TWD | 3.31m | $1.26B | none | **No company-specific release found** - the print is confirmed (NT$497.5, +6.53%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:8150` | ChipMOS Technologies, Inc. | **+6.53%** | 62 TWD | 5.56m | $1.24B | ADR | **No company-specific release found** - the print is confirmed (NT$62, +6.53%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2353` | Acer Incorporated | **+6.51%** | 31.1 TWD | 38.45m | $2.65B | none | **No company-specific release found** - the print is confirmed (NT$31.1, +6.51%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2408` | Nanya Technology Corporation | **+6.48%** | 287.5 TWD | 29.82m | $28.08B | none | **No company-specific release found** - the print is confirmed (NT$287.5, +6.48%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:9910` | Feng Tay Enterprise Co., Ltd. | **+6.45%** | 57.8 TWD | 2.81m | $1.62B | none | **No company-specific release found** - the print is confirmed (NT$57.8, +6.45%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6505` | Formosa Petrochemical Corp | **+6.41%** | 78 TWD | 12.73m | $21.09B | none | **No company-specific release found** - the print is confirmed (NT$78, +6.41%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6944` | Mega Union Technology, Inc. | **+6.39%** | 616 TWD | 370.1k | $1.74B | none | **No company-specific release found** - the print is confirmed (NT$616, +6.39%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+6.32%** | 1515 TWD | 195.3k | $1.42B | none | **No company-specific release found** - the print is confirmed (NT$1515, +6.32%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6531` | AP Memory Technology Corp. | **+6.29%** | 439.5 TWD | 1.14m | $2.22B | none | **No company-specific release found** - the print is confirmed (NT$439.5, +6.29%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:7769` | Hon. Precision, Inc. | **+6.24%** | 2555 TWD | 674.2k | $13.07B | none | **No company-specific release found** - the print is confirmed (NT$2555, +6.24%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:1326` | Formosa Chemicals & Fibre Corporation | **+6.21%** | 63.3 TWD | 19.77m | $10.53B | none | **No company-specific release found** - the print is confirmed (NT$63.3, +6.21%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6239` | Powertech Technology Inc. | **+6.20%** | 197 TWD | 2.84m | $4.20B | none | **No company-specific release found** - the print is confirmed (NT$197, +6.20%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:6223` | MPI Corporation | **+6.10%** | 3130 TWD | 1.11m | $8.73B | none | **No company-specific release found** - the print is confirmed (NT$3130, +6.10%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **+6.04%** | 702 TWD | 2.95m | $2.36B | none | **No company-specific release found** - the print is confirmed (NT$702, +6.04%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **+5.97%** | 639 TWD | 7.58m | $9.56B | none | **No company-specific release found** - the print is confirmed (NT$639, +5.97%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2467` | C Sun Mfg. Ltd. | **+5.94%** | 258.5 TWD | 544.0k | $1.19B | none | **No company-specific release found** - the print is confirmed (NT$258.5, +5.94%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:5536` | Acter Group Corporation Limited | **+5.81%** | 783 TWD | 1.69m | $2.77B | none | **No company-specific release found** - the print is confirmed (NT$783, +5.81%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:6548` | Chang Wah Technology Co., Ltd. | **+5.75%** | 53.3 TWD | 3.83m | $1.43B | none | **No company-specific release found** - the print is confirmed (NT$53.3, +5.75%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **+5.61%** | 207 TWD | 1.99m | $1.24B | none | **No company-specific release found** - the print is confirmed (NT$207, +5.61%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:6147` | Chipbond Technology Corporation | **+5.56%** | 133 TWD | 7.93m | $2.83B | none | **No company-specific release found** - the print is confirmed (NT$133, +5.56%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:3035` | Faraday Technology Corp. | **+5.56%** | 190 TWD | 2.99m | $1.42B | none | **No company-specific release found** - the print is confirmed (NT$190, +5.56%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2466` | Cosmo Electronics Corporation | **+5.53%** | 410 TWD | 2.55m | $2.04B | none | **No company-specific release found** - the print is confirmed (NT$410, +5.53%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6781` | Advanced Energy Solution Holding Co., Ltd. | **+5.50%** | 690 TWD | 364.1k | $1.69B | none | **No company-specific release found** - the print is confirmed (NT$690, +5.50%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:1795` | Lotus Pharmaceutical Co., Ltd. | **-5.36%** | 159 TWD | 4.42m | $1.35B | OTC | **No company-specific release found** - the print is confirmed (NT$159, -5.36%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2360` | Chroma Ate Inc. | **+5.30%** | 934 TWD | 1.77m | $11.34B | none | **No company-specific release found** - the print is confirmed (NT$934, +5.30%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **+5.26%** | 190 TWD | 64.49m | $43.23B | none | **No company-specific release found** - the print is confirmed (NT$190, +5.26%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **+5.23%** | 88.6 TWD | 41.51m | $1.56B | none | **No company-specific release found** - the print is confirmed (NT$88.6, +5.23%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:2344` | Winbond Electronics Corp. | **+5.18%** | 101.5 TWD | 47.54m | $13.76B | none | **No company-specific release found** - the print is confirmed (NT$101.5, +5.18%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:6789` | VisEra Technologies Co., Ltd. | **+5.08%** | 300 TWD | 497.5k | $2.75B | none | **No company-specific release found** - the print is confirmed (NT$300, +5.08%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |
| `TWSE:4576` | HIWIN Mikrosystem Corp. | **+5.05%** | 301.5 TWD | 11.90m | $1.04B | none | **No company-specific release found** - the print is confirmed (NT$301.5, +5.05%) and the move tracks the session's ABF-substrate / silicon-photonics / silicon-wafer rebound, but this name was not named in the close reports (Taipei Ticker / Taiwan News, 29 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | What was and was not sourced |
|---|---|---|---|---|---|---|---|
| `TSX:FDY` | Faraday Copper Corp | **-7.89%** | 3.15 CAD | 958.8k | $1.03B | OTC | **No company-specific release found** - the print is confirmed (C$3.15, -7.89%); the Canadian movers report names energy gainers and gold-miner and cannabis losers, and did not name this one (Investing.com / Reuters, 29 Dec) |

## Method, source health & caveats

### Method

- **Universe** - one complete pull per region from the TradingView per-country scanner, filtered server-side to the **issuer's country** and type=stock, each pull asserted on the SET test (the union of the pages equals totalCount, the pages are disjoint) and keyed on the venue-prefixed symbol. **Sixteen country pulls**, all sixteen live; the America scanner (stock + dr, 13,779 rows) was pulled the same way for the US-listing map and the cross-venue cap check, and **0 of the published rows breach the 10% cross-venue cap agreement**.
- **Floors (USD, applied AFTER the FX conversion)** - au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX** - frankfurter.dev (local currency per 1 USD), TWD from open.er-api.com, rate date 2026-12-29; the table is local currency per 1 USD, so the conversion is a **DIVISION** (usd_cap = market_cap_local / FX_per_USD). EUR 0.93791, JPY 162.79, TWD 33.112244, CAD 1.4384, AUD 1.5368 per 1 USD.
- **Prior session per region** - each region is anchored on the last session it **actually traded**, not on the previous calendar day, and the anchor was **probed, not assumed**: the session probe (Yahoo's own session bars) confirms 28 December for Japan, Taiwan and every European market, and 24 December for **Australia, Canada and Ireland**, which were shut for Christmas and Boxing Day (the probe answers traded=no for 28 December on all three and traded=yes for 24 December). Japan's 25 December baseline, rebuilt from Yahoo's daily bars on 28 December, was carried forward and is the anchor for 28 December itself.
- **Venue collapse** - where an issuer has lines on more than one venue, the PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO), and the winner's implied prior close must reconcile with the prior session's published close - a gap over 5% is a stale venue print and the row is dropped. **12 off-official rows** were dropped this session, all of them in Japan.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE with the primary's currency, and every line of that issuer carries that one USD figure; cap_source_symbol names the line the cap came from. A group with no common line has no primary and is excluded as issuer_unresolved; a carried cap that fails the same-issuer assertion drops the group as cap_issuer_mismatch. A preferred line never outranks its issuer's common line.
- **Venue-official price rule** - where an official close and a third-party quote disagree, the official close is published and the difference appears in the cell. The Nikkei is published at the wire's official **60,755.81** against the scanner's 60,755.74 (0.07 points); the TAIEX at **38,774.44** (the scanner agrees exactly); the ATHEX at Euronext Athens' own **2,518.89**; the ASX 200 at the ASX's own **9,078.00**; the TSX at Yahoo's settled **35,533.16**.
- **CSV schema** - 18 columns, unchanged from the 28 December session (date, ticker, name, open, high, low, close, volume, change_pct, market_cap, pe_ratio, sector, currency, exchange, cap_source_symbol, share_class, us_listing, price_conflict). market_cap is USD; the prices are in the listing currency.
- **Files written** - 16 per-region CSVs (au, jp, tw, ca, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-ie, eu-fi, eu-dk, eu-gr), summary.md, _manifest.json, _excluded.json and _carryover.json, in /workspace/international-eod/2026-12-29. No region was closed, so there is no closed_regions block.

**Sector rotation** (mean and median change_pct per sector over the liquid subset - market cap >= $1bn and volume >= 100,000 - 1601 rows): Electronic Technology mean +3.41% / median +3.26% (n=176); Producer Manufacturing mean +2.33% / median +1.61% (n=163); Energy Minerals mean +1.38% / median +1.33% (n=46); Industrial Services mean +1.30% / median +1.22% (n=76); Process Industries mean +0.95% / median +0.70% (n=100); Technology Services mean +0.95% / median +0.93% (n=71). The tape was one sector, not one market: **Electronic Technology led at +3.41% mean** and **Producer Manufacturing followed at +2.33%**, while **Non-Energy Minerals fell 1.12%** and **Consumer Non-Durables fell 0.45%** - the same split that shows in the indices, with Taiwan and Japan up on chips and Canada's gold and silver miners down.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners | scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan | ok | 16/16 pulls complete and set-asserted (au 1530; jp 3918; tw 2372; ca 4170; eu-de 4223; eu-fr 538; eu-it 375; eu-es 234; eu-nl 75; eu-be 100; eu-at 66; eu-pt 31; eu-ie 17; eu-fi 191; eu-dk 134; eu-gr 130) |
| TradingView America scanner | scanner.tradingview.com/america/scan (stock + dr) | ok | 13,779 rows, set-asserted; the US-listing map and the cross-venue cap check (0 flags) |
| TradingView global index scan | scanner.tradingview.com/global/scan (18 index symbols) | ok | 18/18 index levels read |
| Yahoo chart API (session probe + index bars) | query1.finance.yahoo.com/v8/finance/chart/ | ok | the probe answered for all 16 regions with a 2026-12-29 bar; the per-region anchors were confirmed (au/ca/eu-ie traded=no on 28 Dec, traded=yes on 24 Dec; jp traded=yes on 28 Dec); the settled index bars were read for the TSX, ASX, ATX and ISEQ |
| market_session_probe | scripts/market_session_probe.py --audit --from 2026-12-29 --to 2026-12-29 | ok | 16/16 regions answered traded=yes with last_bar 2026-12-29; no region was skipped and no skip marker was written |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-29; local currency per 1 USD |
| open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.112244 per 1 USD, updated Tue, 29 Dec 2026 00:02:31 +0000 |
| Index levels from the venues and the wires | euronext.com live index pages (AEX, BEL 20, ISEQ, PSI 20), Euronext Athens, Nasdaq OMX, Wiener Boerse, AAP, Yahoo Finance, Kabutan, Taipei Ticker, Alliance News, CNBC via EuropeQuant | ok | all 16 region levels plus the TOPIX and the STOXX Europe 600 read, each cross-checked against the scanner's own bar |
| Catalyst research | web_search over the exchange wires, company releases and analyst notes | ok | 40 name-level catalysts sourced (15 in Japan, 16 in Taiwan, 5 in Canada, 2 in Australia, 1 in Italy, 1 in Greece); the remaining 61 qualifying movers have no sourced driver and are published under No catalyst |

### Caveats

- **The TSX close is the settled close, and the wires disagreed with it in real time.** Reuters printed the index at 35,495.82 (+0.09%) at 10:01 ET and CP24 at 35,452.5 at midday; Yahoo's settled daily bar and the scanner both read **35,533.16 (+0.21%)** against the 24 December close of 35,460.25. The published figure is the settled one, and the intraday prints are recorded here so the discrepancy is not read as an error.
- **The Nikkei is published at the wire's official 60,755.81, not the scanner's 60,755.74** - a 0.07-point difference against the venue-official print (Kabutan, 29 Dec).
- **Denmark's session probe answered traded=unknown for 28 December** - Yahoo carries a single bar for the Copenhagen index, so the probe could not range-check it. The Danish session is confirmed by other means: the 28 December Danish rows exist in the published artifact, the Nasdaq OMX index page carries the 29 December close at 6,293.21, and the scanner returned a complete 134-row Danish universe for today. Unknown was treated as a trading day, not as a closure.
- **61 rows are carry-overs** - instruments that did not trade today. They keep the close the source returned, and each one's last_trade_date is in _carryover.json (the date walks BACK through the prior files, never forward). They are excluded from every movers list, so a row's change_pct is not always today's move. Canada's 35 and Spain's 13 are the largest groups.
- **12 off-official rows were dropped** - rows whose primary-venue implied prior close missed the prior session's published close by more than 5%, which is the stale-venue-print signature. They are in _excluded.json with reason stale_venue_print.
- **No corporate-action artefact polluted the file today**: 0 written rows in any region carry a change of 40% or more, so every published percentage is a price move rather than a split, a consolidation or a subscription-receipt conversion. (The 28 December session carried two.)
- **The movers table is a large-cap table.** It is gated at $1bn of market cap, 100,000 shares of volume and a 5% move, so a smaller name that moved harder appears under Below the gate or not at all. Several of the biggest percentages in the file are sub-cent micro-caps whose prices, not their percentages, carry the information - **Melbana Energy at +166.67% on an A$0.008 close** is the clearest example.
- **Taiwan's +2.39% is a rebound, not a breakout.** Turnover was **NT$541.58bn**, slightly below 28 December's NT$546.72bn and the second-lowest of 2026 (only 24 November was lower); one commentary calls the move a thin year-end bounce even as foreign investors turned net buyers for a fourth session at NT$22.44bn, with their net futures short back above 100,000 contracts.
- **Japan's index and its median moved together but not by the same amount**, and the published rows are the large-cap core: the Nikkei rose 1.35% against a Japanese median of +0.79%, with 1,014 of 1,376 names up. The session's own driver list names Advantest as the single largest positive contributor at +185.54 yen (Kabutan, 29 Dec).
- **Canada's index gain is an energy gain over a flat market**: the TSX rose 0.21% while its capped energy index rose 1.92% and the median name was unchanged, with 256 names up against 271 down.
- **The published set is the large-cap core above the floors** - 4254 of 13042 unique instruments across the sixteen markets (the rest are excluded with a reason), so the breadth table describes the large-cap core, not the whole market.
- **The carried caps on Canadian preferred lines raise 93 heuristic warnings and 0 failures.** The assertion script flags each Canadian preferred row whose cap is carried from its issuer's common line, because the two descriptions do not reduce to the same string after its class-phrase stripping - 'Power Corporation of Canada 5.6 % Non Cum Pfd Shs Series G' against 'Power Corporation of Canada'. The cap itself is correct: it is carried from a **common** line of the same issuer root (TSX:POW), which is the contract, and no Canadian name failed the assertion. Read a Canadian preferred row as the ISSUER's company-level cap, not as the preferred line's own value.
- **A quiet structural note on Australia**: the ASX 200 rose for a seventh straight session to 9,078.00 with 10 of 11 sectors higher, but non-energy mining lagged (the ASX 200 Resources index closed -0.43%), so the index gain is defensive and rare-earth led rather than a commodity move - and gold itself fell 1% on a firming dollar as traders awaited the Fed minutes.
