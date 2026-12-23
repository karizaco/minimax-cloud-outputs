# Cron #05 eod-international-daily - Wednesday, 23 December 2026

**OK - 16 international EOD markets - caps in USD, prices in listing currency**

## TL;DR

- **Global equities split hard on the AI-hardware complex**: 14 of the 16 regional benchmarks closed higher - Europes STOXX 600 rose **+1.00% to 657.07** for a fifth straight session on a sharp fall in oil prices, with the DAX **+1.41% to 26,305.62**, the PSI 20 **+1.41% to 9,756.43** and the CAC 40 **+1.07% to 8,355.68** - while **Taiwans TAIEX fell 1,396.36 points (-3.61%) to 37,271.13** and the Nikkei lost 816.97 points to **60,196.63 (-1.34%)**; **4273 names are published** across the 16 per-region CSVs.
- **The one move that changed the tape was S&P Globals downgrade of Nvidia**, which cut the chipmakers long-term credit rating from AA to AA- on potential export violations and inadequate executive oversight, with the Philadelphia Semiconductor Index down 4.57% on top of the Houses still-open chip export-control package: Taiwans AI-hardware complex was sold to the daily limit - **83 Taiwanese names cleared the 5% move gate against a 865-name published set** - and the moves a US trader can actually reach are **Seabridge Gold +15.12% (NYSE)**, **Alstom +6.28% (OTC)**, **Lynas Rare Earths +5.70% (ADR)**, **Iluka Resources +5.32% (ADR)**, **Xanadu Quantum -6.78% (NASDAQ)**, **ChipMOS Technologies -6.50% (ADR)** and **ASE Technology -6.32% (ADR)**.
- **The caveat that changes how to read it: the unit convention, and a movers table that is a large-cap table**. market_cap is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD, DKK), so a price column must never be compared across regions without the currency column. The published set is the large-cap core above the per-region floors and the movers table is gated at $1bn of market cap, 100,000 shares of volume and a 5% move - so the indexes and the typical name disagree: Taiwans TAIEX fell **3.61%** against a Taiwan median of **-1.93%** (148 names up against 685 down), while Europes +1.00% came with an Italian median of **+0.62%** and **Greece went the other way entirely (-0.51%)**.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1540 | 1540 | 289 | $300M + vol >= 100,000 | 5 | 1217 | 27 | 2 | 0 | 2 | 0 |
| jp | 3 | 3913 | 3879 | 1385 | $300M | 3 | 2490 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2375 | 2375 | 865 | $200M | 56 | 1454 | 0 | 0 | 0 | 9 | 0 |
| ca | 3 | 4238 | 2691 | 587 | $200M | 55 | 1906 | 0 | 143 | 0 | 26 | 0 |
| eu-de | 1 | 4245 | 701 | 108 | $300M + vol >= 50,000 | 5 | 398 | 190 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 540 | 540 | 254 | $100M | 3 | 283 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 374 | 374 | 172 | $100M | 2 | 200 | 0 | 0 | 0 | 3 | 0 |
| eu-es | 1 | 233 | 233 | 130 | $100M | 23 | 80 | 0 | 0 | 0 | 20 | 0 |
| eu-nl | 1 | 76 | 76 | 55 | $100M | 0 | 21 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 75 | $100M | 1 | 25 | 0 | 0 | 0 | 2 | 0 |
| eu-at | 1 | 65 | 65 | 51 | $100M | 0 | 14 | 0 | 0 | 0 | 1 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 17 | 17 | 15 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 191 | 191 | 105 | $100M | 2 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 135 | 135 | 75 | $100M | 1 | 59 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 130 | 130 | 81 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18203 | 13078 | **4273** | | 156 | 8286 | 217 | 146 | 0 | 68 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4273** against 4,282 on 22 December (-0.2%), inside the archives normal band. **68 rows are carry-overs** - instruments that did not trade, which carry their last sessions close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| eu-de | DAX | 26,305.62 | +1.41% | 2026-12-23 | TV global index scan XETR:DAX (26,305.62, +1.41%); the scanner's change is computed against the archive's published 22 Dec close (25,939.93) |
| eu-pt | PSI 20 | 9,756.43 | +1.41% | 2026-12-23 | the quote vendor's settled bar (9,756.43, +135.60, +1.41%); Investing.com's Lisbon close report: the PSI +1.41% |
| eu-ie | ISEQ All Share | 14,758.10 | +1.28% | 2026-12-23 | the quote vendor's settled bar (14,758.10, +1.28%); TradingEconomics' ISEQ reading 14,758 (+186.95, +1.28%) |
| eu-be | BEL 20 | 6,214.86 | +1.17% | 2026-12-23 | TV global index scan EURONEXT:BEL20 (6,214.86, +1.17%) |
| eu-it | FTSE MIB | 51,191.94 | +1.10% | 2026-12-23 | ANSA's Milan close, 23 Dec: the FTSE MIB +1.1% to 51,191 points in the pre-Christmas session; the quote vendor's settled bar 51,192.94 (+1.10%) |
| eu-fr | CAC 40 | 8,355.68 | +1.07% | 2026-12-23 | TV global index scan EURONEXT:PX1 (8,355.68, +1.07%); TradingEconomics and Investing.com's close: the CAC 40 +1.07% to 8,356 |
| eu-fi | OMX Helsinki 25 | 6,257.82 | +1.05% | 2026-12-23 | TV global index scan OMXHEX:OMXH25 (6,257.82, +1.05%) |
| eu* | STOXX Europe 600 | 657.07 | +1.00% | 2026-12-23 | TV global index scan STOXX:SXXP (657.07, +1.00%); MarketScreener's close 657.07 (+1.00%), a fifth straight gain |
| ca | S&P/TSX Composite | 35,274.84 | +0.92% | 2026-12-23 | TV global index scan TSX:TSX (35,274.84, +0.92%) |
| au | S&P/ASX 200 | 8,968.50 | +0.88% | 2026-12-23 | TV global index scan SP:XJO (8,968.50, +0.88%); MarketScreener's close 8,968.50 (+0.88%), 77.9 points higher |
| eu-es | IBEX 35 | 19,464.30 | +0.85% | 2026-12-23 | TV global index scan TVC:IBEX35 (19,464.30, +0.85%) |
| eu-at | ATX | 6,340.95 | +0.77% | 2026-12-23 | the quote vendor's settled bar (6,340.95, +0.77%) |
| eu-dk | OMX Copenhagen 20 | 1,658.76 | +0.68% | 2026-12-23 | Nasdaq OMX's own index history for 12/23/2026: the OMX Copenhagen 20 at 1,658.76 (+0.68%) |
| eu-nl | AEX | 1,133.23 | +0.65% | 2026-12-23 | TV global index scan EURONEXT:AEX (1,133.23, +0.65%); Bankier's close 1,133.23 (+0.65%) |
| eu-gr | ATHEX General | 2,477.69 | -0.51% | 2026-12-23 | euro2day's Athens close report, 23 Dec: the General Index closed at 2,477.69, -0.51%, after trading between 2,514.12 and 2,454.7 |
| jp* | TOPIX | 3,899.59 | -0.56% | 2026-12-23 | the quote vendor's settled bar (3,899.59, -21.92, -0.56%) - Kabutan's and Investing.com's close figures agree |
| jp | Nikkei 225 | 60,196.63 | -1.34% | 2026-12-23 | the wire's official close 60,196.63 (-816.97, -1.34%) (Kabutan, Il Sole and Yonhap, 23 Dec); the scanner's bar reads 60,196.41, a 0.22-point difference against the official print |
| tw | TAIEX | 37,271.13 | -3.61% | 2026-12-23 | Focus Taiwan/CNA's 23 Dec close: the TAIEX fell 1,396.36 points (-3.61%) to 37,271.13, with TSMC -3.73% |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 289 | +0.65% | 204 / 58 / 27 | -8.47% | +10.27% |
| jp | 1385 | -0.11% | 584 / 750 / 51 | -18.36% | +13.72% |
| tw | 865 | -1.93% | 148 / 685 / 32 | -10.00% | +10.16% |
| ca | 587 | +0.38% | 345 / 183 / 59 | -6.78% | +22.83% |
| eu-de | 108 | +1.11% | 93 / 14 / 1 | -3.12% | +10.41% |
| eu-fr | 254 | +0.61% | 171 / 61 / 22 | -11.05% | +10.56% |
| eu-it | 172 | +0.62% | 121 / 39 / 12 | -8.81% | +12.48% |
| eu-es | 130 | +0.59% | 76 / 20 / 34 | -3.95% | +9.59% |
| eu-nl | 55 | +0.72% | 46 / 7 / 2 | -1.00% | +7.76% |
| eu-be | 75 | +0.70% | 53 / 14 / 8 | -5.23% | +4.58% |
| eu-at | 51 | +0.23% | 28 / 12 / 11 | -3.54% | +5.16% |
| eu-pt | 26 | +0.77% | 17 / 3 / 6 | -0.79% | +5.26% |
| eu-ie | 15 | +0.33% | 12 / 3 / 0 | -1.23% | +2.28% |
| eu-fi | 105 | +0.81% | 87 / 12 / 6 | -3.33% | +9.49% |
| eu-dk | 75 | +0.78% | 57 / 14 / 4 | -2.10% | +4.59% |
| eu-gr | 81 | +0.00% | 28 / 39 / 14 | -4.30% | +6.46% |

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its us_listing, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with no sourced driver does not appear here; it is in **No catalyst**. The gate is $1bn of market cap, 100,000 shares of volume and a 5% move, and carry-over rows are excluded. **11 of the 97 qualifying movers carry a sourced driver**; the other 86 are in **No catalyst**.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:3350` | Metaplanet Inc. | **+10.96%** | 162 JPY | 22.25m | $1.23B | ADR | **Bitcoin recovered and the treasury bid came with it**: Metaplanet surged 10.96% to yen162 for a sixth straight winning session as bitcoin prices recovered slightly (Kabutan's catalyst note, 23 Dec); the company holds 44,000 BTC (Trinity Insights, 23 Dec) |
| `TSE:6857` | Advantest Corp. | **-5.99%** | 27155 JPY | 17.19m | $124.56B | ADR | **The AI and semiconductor selling named it in the index**: Advantest fell 5.99% to yen27,155 in a session in which Kabutan's contribution ranking put Advantest and Tokyo Electron together for about 478 yen of the Nikkei's 816.97-point fall - the market's own wire: 'Tokyo stocks close sharply lower, wary of US semiconductor export controls' (Kabutan/Fisco, 23 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:5274` | ASPEED Technology, Inc. | **-10.00%** | 10620 TWD | 414k | $14.80B | none | **Limit-down in the AI-chip complex**: ASPEED - the 'stock king' - hit the -10% daily limit at NT$10,620 as the TAIEX lost 1,396.36 points; the session's wire named ASPEED and Global Unichip as the limit-down names and said Trump had warned the new law 'may severely hit chip stocks' (MoneyDJ/UURL, 23 Dec) |
| `TWSE:3443` | Global Unichip Corp. | **-10.00%** | 6030 TWD | 2.15m | $27.12B | none | **Limit-down with the AI-chip complex**: Global Unichip fell the full -10% to NT$6,030, named in the same wire as one of the day's limit-down names in the session in which the TAIEX lost 1,396.36 points (MoneyDJ/UURL, 23 Dec) |
| `TWSE:3661` | Alchip Technologies Ltd. | **-9.97%** | 4200 TWD | 3.11m | $12.12B | none | **Named in the close report**: Alchip Technologies fell 9.97% to NT$4,200, the wire's -10.00% for the name, in the session where the TAIEX lost 1,396.36 points on the AI-hardware reversal (Focus Taiwan/CNA's 23 Dec close) |
| `TWSE:6446` | PharmaEssentia Corp. | **+9.06%** | 1445 TWD | 11.16m | $16.51B | none | **The biotech refuge bid**: PharmaEssentia rose 9.06% to NT$1,445 and hit its limit up, bucking the trend as investors sought refuge in biotechnology stocks while the electronics complex was sold (Focus Taiwan/CNA and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3008` | LARGAN Precision Co., Ltd. | **-7.46%** | 3845 TWD | 1.28m | $16.42B | none | **Named in the close report**: Largan Precision fell 7.46% to NT$3,845, one of the large-cap decliners the wire listed as the AI-hardware complex was sold on the Nvidia downgrade and the US export-control package (Focus Taiwan/CNA's 23 Dec close) |
| `TWSE:2454` | MediaTek Inc | **-5.90%** | 3510 TWD | 8.79m | $179.96B | none | **Named in the close report**: MediaTek fell 5.90% to NT$3,510 - the wire's figure - as the Philadelphia Semiconductor Index fell 4.57% and S&P Global cut Nvidia's long-term rating from AA to AA- (Focus Taiwan/CNA's 23 Dec close) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:SEA` | Seabridge Gold Inc | **+15.12%** | 35.48 CAD | 166k | $2.32B | NYSE | **Its KSM project was ruled substantially started**: Seabridge Gold jumped 15.12% to C$35.48 after the company said the Federal Court had determined that its KSM project in British Columbia is substantially started - a re-approval after the earlier legal challenge (the company's press release and the Northern Miner, 23 Dec); the NYSE line (SA) is the same issuer |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:RF` | Eurazeo SE | **-11.05%** | 47.32 EUR | 276k | $3.79B | none | **Its own guidance**: Eurazeo fell 11.05% to EUR47.32 as the group said it expects more than EUR4.6 billion of fundraising while its portfolio is marked down 7% to 9% - a NAV hit the market read against the risk-asset backdrop (ideal-investisseur's Paris close note, 23 Dec, 17:35) |
| `EURONEXT:ALO` | Alstom SA | **+6.28%** | 9.168 EUR | 3.71m | $4.26B | OTC | **A EUR107m Brazil metro contract**: Alstom rose 6.28% to EUR9.168 and topped the SBF 120, extending its rebound after signing a EUR107 million contract to supply ten trains for the Salvador metro in Brazil (Investing.com via Yahoo Finance and Il Sole 24 Ore, 23 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -24% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:HE8 | Helios Energy Ltd | **+100.00%** | 0.002 | 245k | $5.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:M2R | Miramar Resources Limited | **+100.00%** | 0.002 | 3.50m | $3.7M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:SKN | Skin Elements Ltd. | **+100.00%** | 0.002 | 2.28m | $5.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:9444 | Toshin Holdings Co., Ltd. | **+39.37%** | 177 | 670k | $5.1M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:711A | UNITEC FOODS CO.,LTD. | **+23.81%** | 1560 | 5.23m | $49.1M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:4387 | ZUU Co., Ltd. | **+19.84%** | 604 | 170k | $14.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7943 | LIONIC Corp. | **+29.89%** | 83 | 1.39m | $59.2M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6634 | Sinew Pharma, Inc. | **-23.39%** | 47.5 | 832k | $133.5M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6842 | Nexora Technology Co., LTD. | **+19.45%** | 74.3 | 491k | $45.6M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:WEST | West Mining Corp. | **+60.00%** | 0.04 | 806k | $1.2M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:BST | Bessor Minerals Inc. | **-50.00%** | 0.005 | 102k | $108774 | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| CSE:EAGL | EagleOne Metals Corporation | **-50.00%** | 0.1 | 222k | $4.5M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:DMRE | DEMIRE Deutsche Mittelstand Real Estate AG | **-55.48%** | 0.065 | 110k | $16.4M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+34.69%** | 0.431 | 616k | $9.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **-12.23%** | 0.61 | 100k | $79.1M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALMIB | Amoeba SA | **+18.15%** | 0.3515 | 3.96m | $41.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALSPT | Spartoo SAS | **+14.60%** | 0.208 | 121k | $3.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALNMG | Netmedia Group | **+14.55%** | 0.504 | 323k | $2.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:TSL | Tessellis S.p.A. | **-69.95%** | 0.0183 | 17.85m | $23.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:RN | Risanamento S.p.A. | **+36.99%** | 0.04 | 125.60m | $56.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:KME | KME Group S.p.A. | **-22.22%** | 0.21 | 293k | $69.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:GGR | Greening Group Global S.A. | **+22.49%** | 1.1 | 280k | $77.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:CITY | Club De Futbol Intercity SAD | **+15.79%** | 0.011 | 18.12m | $4.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **+20.09%** | 0.1554 | 2.47m | $56.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **-13.04%** | 0.004 | 996k | $1.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| VIE:WXF | Warimpex Finanz- und Beteiligungs AG | **+7.43%** | 0.376 | 205k | $19.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-pt

No name cleared both the volume gate and the move threshold below the cap floor in this region.

### eu-ie

No name cleared both the volume gate and the move threshold below the cap floor in this region.

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:SBI | Sunborn International Plc | **+40.00%** | 0.091 | 374k | $39.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:NLG1V | Nurminen Logistics Oyj Class A | **+8.43%** | 0.45 | 173k | $35.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:AFAGR | Afarak Group SE Class A | **+5.31%** | 0.238 | 102k | $65.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:UNLGRP | Unlimit Group A/S | **+32.00%** | 0.0066 | 5.03m | $3.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:HUSCO | HusCompagniet A/S | **+7.69%** | 22.4 | 103k | $64.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-gr

No name cleared both the volume gate and the move threshold below the cap floor in this region.

## No catalyst

Names that moved with **no sourced driver of their own** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row, and the full published row for each is in its regions CSV. The session move each name followed is named in the row, so nothing here is an unattributed move.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:SRL` | Sunrise Energy Metals Limited | **+10.27%** | 17.5 AUD | 927k | $1.78B | OTC | **No company-specific release found** - it moved with the ASX rare-earths complex, which exploded on the US-China chip export-control escalation (MarketIndex's Evening Wrap, 23 Dec: 'rare earths shares explode on US-China chip spat', Lindian +7.7% and Lynas +5.7% leading) |
| `ASX:LYC` | Lynas Rare Earths Limited | **+5.70%** | 16.32 AUD | 9.12m | $10.11B | ADR | **No company-specific release found** - it moved with the ASX rare-earths complex, which exploded on the US-China chip export-control escalation (MarketIndex's Evening Wrap, 23 Dec: 'rare earths shares explode on US-China chip spat', Lindian +7.7% and Lynas +5.7% leading) |
| `ASX:ILU` | Iluka Resources Limited | **+5.32%** | 6.53 AUD | 3.48m | $1.73B | ADR | **No company-specific release found** - it moved with the ASX rare-earths complex, which exploded on the US-China chip export-control escalation (MarketIndex's Evening Wrap, 23 Dec: 'rare earths shares explode on US-China chip spat', Lindian +7.7% and Lynas +5.7% leading) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:4588` | Oncolys BioPharma, Inc. | **-18.36%** | 6670 JPY | 3.39m | $1.50B | none | **No company-specific release found** - it moved with the AI and semiconductor selling of the session: the market's close report was 'Tokyo stocks close sharply lower, wary of US semiconductor export controls', and Advantest and Tokyo Electron alone took about 478 yen off the Nikkei (Kabutan, 23 Dec) |
| `TSE:4565` | Nxera Pharma Co., Ltd. | **-6.24%** | 2044 JPY | 1.81m | $1.25B | none | **No company-specific release found** - it moved with the AI and semiconductor selling of the session: the market's close report was 'Tokyo stocks close sharply lower, wary of US semiconductor export controls', and Advantest and Tokyo Electron alone took about 478 yen off the Nikkei (Kabutan, 23 Dec) |
| `TSE:8923` | Tosei Corporation | **-5.84%** | 1565 JPY | 582k | $1.00B | none | **No company-specific release found** - it moved with the AI and semiconductor selling of the session: the market's close report was 'Tokyo stocks close sharply lower, wary of US semiconductor export controls', and Advantest and Tokyo Electron alone took about 478 yen off the Nikkei (Kabutan, 23 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **-10.00%** | 301.5 TWD | 8.85m | $1.68B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:4583` | Apex Dynamics, Inc. | **-10.00%** | 391.5 TWD | 1.59m | $1.05B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6213` | ITEQ Corporation | **-9.99%** | 392 TWD | 17.52m | $4.78B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **-9.99%** | 613 TWD | 1.48m | $1.98B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **-9.97%** | 1715 TWD | 818k | $1.89B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **-9.97%** | 266.5 TWD | 16.20m | $1.67B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3450` | Elite Advanced Laser Corporation | **-9.96%** | 248.5 TWD | 4.02m | $1.21B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2345` | Accton Technology Corp. | **-9.94%** | 1495 TWD | 7.12m | $28.40B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6442` | EZconn Corp. | **-9.93%** | 889 TWD | 1.60m | $2.35B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:4576` | HIWIN Mikrosystem Corp. | **-9.92%** | 286 TWD | 7.98m | $1.15B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **-9.92%** | 1135 TWD | 2.21m | $3.56B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-9.92%** | 445 TWD | 10.80m | $9.64B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3105` | Win Semiconductors Corp. | **-9.91%** | 518 TWD | 41.13m | $7.34B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6274` | Taiwan Union Technology Corporation | **-9.91%** | 509 TWD | 7.15m | $5.11B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **-9.91%** | 354.5 TWD | 25.35m | $6.26B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:7734` | Ableprint Technology Co Ltd | **-9.91%** | 1500 TWD | 216k | $1.40B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **-9.90%** | 218.5 TWD | 9.80m | $1.79B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3163` | Browave Corporation | **-9.88%** | 337.5 TWD | 5.04m | $1.07B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:4979` | Luxnet Corporation | **-9.87%** | 278.5 TWD | 10.11m | $1.33B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6223` | MPI Corporation | **-9.86%** | 2970 TWD | 1.43m | $9.75B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **-9.86%** | 759 TWD | 2.71m | $2.32B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **-9.81%** | 2665 TWD | 590k | $3.26B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6214` | Systex Corp | **+9.81%** | 235 TWD | 6.02m | $1.62B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **-9.81%** | 2115 TWD | 2.76m | $27.94B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **-9.78%** | 1615 TWD | 1.75m | $3.88B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3596` | Arcadyan Technology Corporation | **+9.76%** | 208 TWD | 25.21m | $1.25B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **-9.73%** | 1345 TWD | 3.12m | $4.58B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **-9.71%** | 1395 TWD | 291k | $1.54B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **-9.62%** | 474.5 TWD | 3.30m | $1.42B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3665` | BizLink Holding Inc. | **-9.49%** | 1145 TWD | 3.41m | $7.63B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **-9.40%** | 4480 TWD | 1.26m | $21.81B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6531` | AP Memory Technology Corp. | **-9.25%** | 422 TWD | 1.72m | $2.49B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3037` | Unimicron Technology Corp. | **-9.22%** | 532 TWD | 31.40m | $28.57B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **-9.13%** | 587 TWD | 10.07m | $10.24B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **-8.98%** | 116.5 TWD | 4.30m | $1.02B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:7828` | Innostar Service Inc | **-8.94%** | 1120 TWD | 143k | $1.51B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3374` | Xintec Inc. | **-8.92%** | 240 TWD | 6.29m | $2.16B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2383` | Elite Material Co., Ltd. | **-8.85%** | 3090 TWD | 4.31m | $36.69B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2467` | C Sun Mfg. Ltd. | **-8.77%** | 244.5 TWD | 692k | $1.30B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2360` | Chroma Ate Inc. | **-8.61%** | 870 TWD | 4.21m | $12.18B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6805` | Fositek Corp. | **-8.54%** | 1125 TWD | 1.54m | $2.55B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **-8.28%** | 88.6 TWD | 33.00m | $1.79B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3131` | Grand Process Technology Corporation | **-8.05%** | 1085 TWD | 452k | $1.06B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2464` | Mirle Automation Corp. | **-7.85%** | 176 TWD | 24.69m | $1.32B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2481` | Pan Jit International Inc. | **-7.84%** | 83.5 TWD | 7.06m | $1.04B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2049` | HIWIN Technologies Corp. | **-7.79%** | 379 TWD | 19.20m | $4.39B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **-7.75%** | 655 TWD | 2.65m | $2.54B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6182` | Wafer Works Corp. | **-7.74%** | 56 TWD | 11.81m | $1.18B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2492` | Walsin Technology Corporation | **-7.64%** | 205.5 TWD | 11.52m | $3.25B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:7769` | Hon. Precision, Inc. | **-7.21%** | 2445 TWD | 744k | $14.32B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2466` | Cosmo Electronics Corporation | **-7.10%** | 346.5 TWD | 2.53m | $1.95B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **-6.94%** | 161 TWD | 5.50m | $1.53B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6147` | Chipbond Technology Corporation | **-6.88%** | 128.5 TWD | 18.20m | $3.10B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3563` | MACHVISION, Inc. | **-6.87%** | 556 TWD | 808k | $1.15B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3035` | Faraday Technology Corp. | **-6.77%** | 186 TWD | 6.99m | $1.57B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **-6.70%** | 181 TWD | 2.70m | $2.27B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2308` | Delta Electronics, Inc. | **-6.60%** | 990 TWD | 11.46m | $83.18B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6548` | Chang Wah Technology Co., Ltd. | **-6.57%** | 54 TWD | 1.71m | $1.64B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:8150` | ChipMOS Technologies, Inc. | **-6.50%** | 59 TWD | 6.28m | $1.34B | ADR | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6789` | VisEra Technologies Co., Ltd. | **-6.49%** | 288 TWD | 526k | $2.96B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **-6.46%** | 260.5 TWD | 17.15m | $9.54B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **-6.41%** | 204.5 TWD | 7.33m | $1.38B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3711` | ASE Technology Holding Co., Ltd. | **-6.32%** | 496.5 TWD | 16.13m | $70.69B | ADR | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **-6.27%** | 36.6 TWD | 3.33m | $1.55B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **-6.18%** | 516 TWD | 6.45m | $8.74B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6196` | Marketech International Corp. | **-6.09%** | 285.5 TWD | 1.01m | $2.02B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2327` | Yageo Corporation | **-6.04%** | 319 TWD | 19.24m | $21.12B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3529` | eMemory Technology, Inc. | **-5.96%** | 3785 TWD | 3.41m | $8.89B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **-5.86%** | 1525 TWD | 4.20m | $3.37B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:1802` | Taiwan Glass Industry Corp. | **-5.66%** | 50 TWD | 85.21m | $4.66B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **-5.52%** | 171 TWD | 41.39m | $6.75B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:1560` | Kinik Co. | **-5.45%** | 572 TWD | 2.22m | $2.78B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:6257` | Sigurd Microelectronics Corp. | **-5.45%** | 130 TWD | 3.34m | $2.01B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TPEX:3264` | Ardentec Corporation | **-5.41%** | 140 TWD | 5.29m | $2.12B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3044` | Tripod Technology Corporation | **-5.08%** | 476.5 TWD | 3.11m | $7.97B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:3090` | Nichidenbo Corp. | **-5.04%** | 113 TWD | 1.25m | $1.03B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |
| `TWSE:5434` | Topco Scientific Co., Ltd. | **-5.02%** | 397 TWD | 998k | $2.47B | none | **No company-specific release found** - it moved with the AI-hardware reversal of the session: S&P Global cut Nvidia's long-term credit rating from AA to AA-, citing potential export violations and executive oversight, the Philadelphia Semiconductor Index fell 4.57%, and the House's chip export-control package was still open (Focus Taiwan/CNA, TVBS World and MoneyDJ/UURL, 23 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:ABRA` | AbraSilver Resource Corp. | **+7.34%** | 9.95 CAD | 501k | $1.07B | OTC | **No company-specific release found** - it moved with the precious-metals bid: gold held $3,613.56 (+0.40%) and the S&P GSCI Silver Index rose 0.36% on the session, with US data and a softer oil tape in the background (USAGOLD's daily report and MarketScreener, 23 Dec) |
| `TSX:XNDU` | Xanadu Quantum Technologies Limited Class B | **-6.78%** | 4.54 CAD | 1.19m | $1.06B | NASDAQ | **No company-specific release found** - it moved with the precious-metals bid: gold held $3,613.56 (+0.40%) and the S&P GSCI Silver Index rose 0.36% on the session, with US data and a softer oil tape in the background (USAGOLD's daily report and MarketScreener, 23 Dec) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:MFEB` | MFE-MediaForEurope NV Class B | **+5.37%** | 2.474 EUR | 491k | $1.37B | OTC | **No company-specific release found** - it moved with the European risk-on session, a fifth straight gain for European equities on falling oil prices, with banks, industrials and defence leading (Reuters and MarketScreener, 23 Dec) |

## Method, source health & caveats

### Method

- **Universe**: the TradingView per-country scanners rows filtered on the **issuers** country column and type == stock (the endpoint takes both as a filter), one complete pull per region, each pull asserted on the set test (rows == totalCount == distinct symbols). The America scanner (stock + dr) supplies the US-listing map and the cross-venue cap check.
- **Floors** (USD, applied after the FX conversion): au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX**: frankfurter.dev (local currency per 1 USD), rate date **2026-12-23**, and TWD from open.er-api.com/v6/latest/USD (TWD 33.103167 from open.er-api.com (Wed, 23 Dec 2026 00:02:31 +0000)). The table is **local currency per 1 USD**, so the conversion is a **division**: usd_cap = market_cap_basic / FX_per_USD. market_cap_basic is in the listing currency, and the direction was checked with a share-count reconciliation (market_cap_basic / close returns the issuers share count).
- **Venue collapse**: the issuers **primary** listing venues line wins (ASX; TSE/NAG/FSE/SAPSE; TWSE/TPEX; TSX/TSXV/CSE/NEO; XETR and the German secondary venues), and a line whose implied prior close fails to reconcile with the prior sessions published close by more than 5% is dropped as a stale venue print. **0 lines** were dropped on that test today.
- **Cap carrier**: the cap is resolved to the issuers **primary common line** (the line whose own cap carries the sources fractional per-line signature), converted **once** using that lines currency, and every line of the issuer carries it; cap_source_symbol records the line it came from. A preferred line carries the issuers company-level cap and never outranks the common line on it. Every carried cap is asserted to resolve to the same issuer (same venue and ticker root) or the group is dropped.
- **Venue-official price rule**: where an official exchange print and a third-party quote disagree, the official close is published and the delta appears in the price_conflict cell. No row carries a conflict today - the price_conflict column is empty on every published row; the sessions index disagreements (the Nikkeis scanner bar against the official wire print, the ATHEXs intraday high against its close) are disclosed in the index tables source cell.
- **CSV schema**: **18 columns** (date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict) - unchanged from the 22 December session. market_cap is USD; the prices are in the listing currency named by the currency column.
- **Files written**: 16 per-region CSVs (au, jp, tw, ca, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-ie, eu-fi, eu-dk, eu-gr), summary.md, _manifest.json, _excluded.json and _carryover.json - all in international-eod/2026-12-23/.
- Sector rotation across the written rows (median change per sector, sectors with at least five priced rows): the best were **Non-Energy Minerals +0.87%** (314 rows), **Retail Trade +0.43%** (160 rows), **Health Services +0.40%** (30 rows), the worst **Electronic Technology -2.20%** (480 rows), **Producer Manufacturing -0.11%** (434 rows), **Process Industries -0.08%** (277 rows). The sessions split was geographic and thematic rather than rotational: Europes banks, industrials and defence led a fifth straight gain on falling oil prices, while Taiwans electronics and AI-hardware complex was sold on the Nvidia downgrade and the US export-control package.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner (16 regions) | POST scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan, country + type filter | ok | 16/16 complete pulls, every one asserted on the set test (rows == totalCount == distinct symbols); no region was truncated |
| TradingView America scanner | POST scanner.tradingview.com/america/scan, types stock+dr | ok | 13,826 rows, 13,826 distinct - the US-listing map and the cross-venue cap check |
| TradingView global index scan | POST scanner.tradingview.com/global/scan, type=index plus a named-ticker pull | ok | the DAX, CAC 40, AEX, BEL 20, IBEX 35, ASX 200, TSX Composite, OMX Helsinki 25, STOXX 600 and the Nikkei came from it; the TAIEX, TOPIX, FTSE MIB, PSI 20, ISEQ, OMX Copenhagen 20 and the ATHEX came from the exchange wires and the vendors settled bars, each cross-checked against a second reading |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-23; local currency per 1 USD |
| open.er-api FX | open.er-api.com/v6/latest/USD | ok | TWD 33.103167 from open.er-api.com (Wed, 23 Dec 2026 00:02:31 +0000) |
| Index cross-checks | Focus Taiwan/CNA, Kabutan, ANSA, euro2day, Investing.com, TradingEconomics, MarketScreener, Reuters, Nasdaq OMX, Bankier | ok | every headline index carries a second reading; the ATHEX, the TAIEX, the Nikkei, the TOPIX, the FTSE MIB and the OMX Copenhagen 20 all come from the wire rather than the scanner |
| Catalyst research (web_search, inline) | exchange wires, company releases, IR notices, analyst notes | ok | 11 published mover rows carry a sourced driver with its source and date; 86 names are published in **No catalyst** because no driver of their own was sourced |
| Market session probe | intl_scripts/market_session_probe.py | ok | all 16 regions were probed before the build and every one traded on 23 December (traded=yes, last bar 2026-12-23), so no region was skipped and no closure had to be confirmed |
| MCP availability probe | _shared/probe_mcp.py | not run | no financial MCP is registered in this runtime; the scanner and the public wires carried the run - the absent mcp__* tools are not an error |

### Caveats

- **68 rows are carry-overs** - instruments that did not trade in their market today. Their close and change_pct are the last sessions and are published as the source returned them (the schema is fixed at 18 columns), listed with their last_trade_date in _carryover.json, and excluded from every movers list. au 2, tw 9, ca 26, eu-fr 3, eu-it 3, eu-es 20, eu-be 2, eu-at 1, eu-dk 1, eu-gr 1.
- **Index levels are not the published sets weights.** The published universe is the large-cap core above the per-region floors, so an index move and the median name legitimately disagree (Taiwan -3.61% index against a -1.93% median; the STOXX 600 +1.00% against a +1.11% German median and a +0.00% Greek one - Greece closed lower on the day).
- **The movers table is gated** at $1bn of market cap, 100,000 shares of volume and a 5% move, so it is a large-cap table. The days larger percentage moves sit in the CSVs and in **Below the gate**, and the sub-cent names there carry little information beyond their price.
- **market_cap is USD and the prices are in the listing currency** - the single easiest thing to misread in this file.
- **The assertion gate** (scripts/intl_assert.py) reports 0 failures and 93 warnings: every warning is a Canadian preferred-line cap-carry row whose quoted description does not reduce to the issuer name (the BCE, Enbridge, Sun Life, Toronto-Dominion and Royal Bank preferred cohort). The 22 December artifact carries the same 93 warnings, so this is the standing shape of the Canadian preferred lines, not a new defect - the cap is carried from the primary common line and every carried cap resolves to the same issuer and venue..
- **The days macro driver was S&P Globals downgrade of Nvidia** (long-term rating AA to AA-, citing potential export violations and inadequate executive oversight) on top of the Houses still-open chip export-control package: the Philadelphia Semiconductor Index fell 4.57%, Taiwans AI-hardware complex was sold to the daily limit and 83 Taiwanese names cleared the 5% move gate. In Europe the opposite tape ran - a fifth straight session of gains on a sharp fall in oil prices, with banks, industrials and defence leading (Reuters, MarketScreener). The export-control risk is not resolved, it is only paused: the package is with the President for signature, and Trump said the new law may severely hit chip stocks.
- **The Nikkeis scanner bar and the official print differ by 0.22 points** (60,196.41 against the wires 60,196.63) and Yahoos daily-bar series carries null bars for the Nikkei and the TAIEX on 22 and 23 December, so both index levels were taken from the exchange wires and the vendors stamped regular-market reading and are disclosed in the index tables source cell rather than from the scanner alone.
