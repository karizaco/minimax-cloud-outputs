# Cron #05 eod-international-daily - Tuesday, 01 December 2026

## TL;DR

- **All sixteen boards closed higher, and the shape was European-led with Asia close behind.** Eurozone inflation eased in November and manufacturing activity picked up, so the **STOXX 600 +0.75% to 648.76** (a fourth straight session) with the **FTSE MIB +1.30% to 49,936.41** leading Europe's major indexes, the **CAC 40 +0.83% to 8,217.69** and the **DAX +0.73% to 25,558.80**; Asia followed with the **Nikkei 225 +0.47% to 60,355.85** (a fourth straight gain, 1,027 Prime risers against 467 decliners), the **TAIEX +1.02% to 41,540.04** and the **ASX 200 +0.78% to 8,998.20**, while Canada barely moved (**TSX +0.12% to 34,991.76**). **4,274 names** were published across the 16 per-region CSVs against 4,258 on 30 November (+0.4%).
- **The one consequential move was H. Lundbeck, and a US trader can reach most of the day's action.** The **DEEp OCEAN phase-3 readout on bexicaserin cut monthly seizure frequency 47% from baseline against 4% for placebo**, which Jefferies said materially de-risks a US$1.5-2bn peak-sales opportunity - the **B shares +14.19% to DKK 69.60** and the A shares **+12.86% to DKK 65.80**, up as much as 18% intraday, the biggest gain in a decade (Reuters; Bloomberg). The US-reachable names run from **Sunrise Energy Metals +22.98% to A$13.70** (OTC) and **Gerresheimer +11.63% to EUR 33.98** (ADR) to **Vestas +8.33% to DKK 176.80** (ADR, a Bank of America double upgrade), **GN Store Nord +7.21%** (ADR, a new buyback programme) and **Saipem +7.89%** (about US$650m of Aramco offshore contracts) (The Bull; investing.com; Il Sole 24 Ore; Nasdaq; Saipem, 1 Dec).
- **The caveat that changes how to read it: `market_cap` is in USD while `open`/`high`/`low`/`close` are in the listing currency** (the `currency` column says which) - and the index move is not the typical name. Taiwan's and Japan's medians lagged their indexes because the money was concentrated in the AI and PCB complex, and Taiwan's nine limit-up PCB names are limit prices, not calculated moves. Two published changes need their basis read carefully: **Fnac Darty's -10.86%** is a real fall against a confirmed EUR 35.90 prior close (no release explaining it was found, though the company announced an S&P upgrade to BBB- that morning), and **Brookfield Infrastructure's -7.39%** has no company-specific driver either.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1537 | 1537 | 300 | $300M + vol >= 100,000 | 4 | 1216 | 16 | 1 | 0 | 0 | 0 |
| jp | 3 | 3889 | 3872 | 1365 | $300M | 3 | 2503 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2348 | 2348 | 824 | $200M | 59 | 1465 | 0 | 0 | 0 | 1 | 0 |
| ca | 3 | 4253 | 2719 | 613 | $200M | 65 | 1916 | 0 | 125 | 0 | 25 | 0 |
| eu-de | 1 | 4280 | 712 | 120 | $300M + vol >= 50,000 | 6 | 399 | 187 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 542 | 542 | 261 | $100M | 1 | 280 | 0 | 0 | 0 | 8 | 0 |
| eu-it | 1 | 376 | 376 | 176 | $100M | 2 | 198 | 0 | 0 | 0 | 7 | 0 |
| eu-es | 1 | 230 | 230 | 133 | $100M | 23 | 74 | 0 | 0 | 0 | 21 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 75 | $100M | 1 | 26 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 50 | $100M | 2 | 14 | 0 | 0 | 0 | 3 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 20 | 20 | 16 | $200M | 1 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 189 | 189 | 101 | $100M | 4 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 128 | 128 | 84 | $50M | 0 | 44 | 0 | 0 | 0 | 5 | 0 |
| **total** | | 18201 | 13082 | **4274** | | 172 | 8306 | 203 | 127 | 0 | 71 | 0 |

The exclusion counts are the per-reason counts in `_excluded.json`, not estimates, and the reconciliation identity `unique_instruments == written + sum(excluded)` holds for every region. Written rows are 4,274 against 4,258 on 30 November (+0.4%), inside the archive's normal band.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 8,998.20 | +69.20 / +0.78% | 2026-12-01 | SP:XJO; Yahoo ^AXJO 8,998.2002 (30 Nov 8,929.0000) - MarketIndex Evening Wrap and stockbinge both report 8,998.2, up 69.2 points or 0.78%, a fourth straight gain with all eleven sectors higher |
| jp | Nikkei 225 | 60,355.85 | +285.10 / +0.47% | 2026-12-01 | TVC:NI225; Yahoo ^N225 - Kabutan and TradingEconomics report the close at 60,355.85, up 285.10 points or 0.47%, a fourth straight gain, with 1,027 TSE Prime risers against 467 decliners and 29 of 33 industries higher |
| jp | TOPIX | 3,905.01 | +26.35 / +0.68% | 2026-12-01 | TSE:TOPIX; MarketScreener TOPIX - 3,905.01, +0.68% (there is no Yahoo index symbol for TOPIX; the level is press-only and is flagged as such) |
| tw | TAIEX | 41,540.04 | +420.49 / +1.02% | 2026-12-01 | TWSE:IX0001; Yahoo ^TWII 41,119.55 on 30 Nov - Focus Taiwan / CNA: the fourth consecutive session in the green, up 420.49 points or 1.02% on NT$1.0106trn turnover, with a 1,173-point intraday swing and TSMC flat at NT$2,280 |
| ca | S&P/TSX Composite | 34,991.76 | +40.95 / +0.12% | 2026-12-01 | TSX:TSX; Yahoo ^GSPTSE 34,991.7617 (30 Nov 34,950.8086) - Reuters: the index opened higher on commodity-linked miners and energy with crude jumping, and closed up for a fourth straight session ahead of Canadian bank earnings |
| eu-de | DAX | 25,558.80 | +185.12 / +0.73% | 2026-12-01 | XETR:DAX; Yahoo ^GDAXI 25,558.8008 (30 Nov 25,373.6797) - Deutsche Boerse's Xetra close as reported by Anadolu Agency (+0.73%); investing.com reports +0.80% on its own rounding |
| eu-fr | CAC 40 | 8,217.69 | +67.58 / +0.83% | 2026-12-01 | EURONEXT:PX1; Yahoo ^FCHI 8,217.6904 (30 Nov 8,150.1099) - Anadolu Agency and investing.com report the same close, up 0.83% with Oil & Gas, Technology and Healthcare leading |
| eu-it | FTSE MIB | 49,936.41 | +642.05 / +1.30% | 2026-12-01 | FTSE:FTSEMIB; Yahoo FTSEMIB.MI 49,936.4102 (30 Nov 49,294.3594) - the day's European leader (Anadolu Agency) |
| eu-es | IBEX 35 | 19,469.30 | +75.20 / +0.39% | 2026-12-01 | BME:IBC; Yahoo ^IBEX 19,469.3008 (30 Nov 19,394.0996) |
| eu-nl | AEX | 1,105.42 | +6.87 / +0.63% | 2026-12-01 | EURONEXT:AEX; Yahoo ^AEX 1,105.4200 (30 Nov 1,098.5500) |
| eu-be | BEL 20 | 6,057.65 | +52.65 / +0.88% | 2026-12-01 | EURONEXT:BEL20; Yahoo ^BFX 6,057.6499 (30 Nov 6,005.0000) |
| eu-at | ATX | 6,395.89 | +101.67 / +1.62% | 2026-12-01 | VIE:ATX; Yahoo ^ATX 6,395.8901 (30 Nov 6,294.2202) |
| eu-pt | PSI 20 | 9,613.98 | +71.38 / +0.75% | 2026-12-01 | EURONEXT:PSI20; Yahoo PSI20.LS 9,613.9805 (30 Nov 9,542.5996) |
| eu-ie | ISEQ | 14,606.21 | +128.30 / +0.89% | 2026-12-01 | EURONEXT:ISEQ; Yahoo ^ISEQ 14,606.2099 (30 Nov 14,477.9102) |
| eu-fi | OMX Helsinki 25 | 6,166.47 | +75.07 / +1.23% | 2026-12-01 | OMXHEX:OMXH25; Yahoo ^OMXH25 6,166.4702 (30 Nov 6,091.3984) |
| eu-dk | OMX Copenhagen 20 | 1,679.45 | +32.59 / +1.98% | 2026-12-01 | OMXCOP:OMXC20; Yahoo ^OMXC20 1,679.4543 - the prior close came from meta.chartPreviousClose (1,646.8679, the 30 Nov close) because the 10-day window holds a single bar |
| eu-gr | ATHEX General | 2,575.04 | +40.69 / +1.61% | 2026-12-01 | Euronext Athens' own print for the GD index (Euronext Athens historical data; euro2day, 1 Dec 17:46): close 2,575.04, up 40.69 points or 1.61% on an intraday high of 2,583.68, turnover EUR 378.5m, with blue chips (refineries, GEK Terna, OTE, EYDAP) driving the fourth straight gain |
| * | STOXX Europe 600 | 648.76 | +4.84 / +0.75% | 2026-12-01 | STOXX:SXXP; Yahoo ^STOXX 648.7600 (30 Nov 643.9200) - Anadolu Agency: a fourth straight session higher on easing eurozone inflation and firmer manufacturing activity |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 300 | +1.01% | 217 / 62 / 21 | -6.29% | +22.98% |
| jp | 1365 | +0.50% | 923 / 406 / 36 | -9.06% | +8.83% |
| tw | 824 | +1.76% | 578 / 196 / 50 | -10.44% | +13.68% |
| ca | 613 | +0.25% | 350 / 199 / 64 | -17.81% | +21.21% |
| eu-de | 120 | +0.92% | 85 / 33 / 2 | -2.47% | +16.82% |
| eu-fr | 261 | +0.39% | 150 / 87 / 24 | -33.77% | +11.92% |
| eu-it | 176 | +0.13% | 94 / 67 / 15 | -4.42% | +7.89% |
| eu-es | 133 | +0.00% | 51 / 46 / 36 | -7.57% | +5.93% |
| eu-nl | 55 | +0.59% | 38 / 16 / 1 | -3.88% | +6.00% |
| eu-be | 75 | +0.14% | 40 / 25 / 10 | -2.86% | +5.58% |
| eu-at | 50 | +0.60% | 31 / 16 / 3 | -2.48% | +8.89% |
| eu-pt | 26 | +0.44% | 15 / 8 / 3 | -8.22% | +2.30% |
| eu-ie | 16 | +0.72% | 9 / 6 / 1 | -1.46% | +2.18% |
| eu-fi | 101 | +0.10% | 53 / 42 / 6 | -4.59% | +7.53% |
| eu-dk | 75 | +0.78% | 51 / 20 / 4 | -4.05% | +14.19% |
| eu-gr | 84 | +0.93% | 60 / 17 / 7 | -5.70% | +13.97% |

The index move and the typical name do not agree everywhere. **Taiwan's median published name rose +1.76% against the TAIEX's +1.02%** and **Japan's median was +0.50% against the Nikkei's +0.47%**, because in both markets the day's money went into the AI, memory and PCB complex and carried the weights rather than the median name - Tokyo's wider Prime market had 1,027 risers against 467 decliners (Kabutan, 1 Dec). Europe is the opposite case: the indices rose and the medians rose with them, and Canada is the flat one (median +0.25% on a TSX up 0.12%).

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to `## No catalyst`.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:SRL` | Sunrise Energy Metals Limited | **+22.98%** | 13.7 AUD | 1,641,862 | $1.28B | OTC | led the ASX 200, extending a four-day run of 52.9% on the US capital story: the final investment decision on the Syerston scandium project (US$322m development capital, 60tpa of high-purity scandium oxide, first output in H2 2028) underpinned by up to US$400m of long-term debt from the US Department of War's Office of Strategic Capital, plus FIRB clearance for the redomiciliation to the US and a planned Nasdaq listing (scheme papers in December, shareholder approval January 2027, dual Nasdaq and ASX trading from February 2027) (The Bull; IBTimes, 1 Dec) |
| `ASX:VCX` | Vicinity Centres | **+7.53%** | 2.57 AUD | 29,101,335 | $7.44B | OTC | no company-specific release found - the property complex led the ASX 200's 0.78% advance, with all eleven sectors higher (MarketIndex Evening Wrap; stockbinge, 1 Dec) |
| `ASX:RHC` | Ramsay Health Care Limited | **+5.47%** | 54.19 AUD | 2,054,288 | $7.85B | ADR | no company-specific release found - health services joined an all-eleven-sectors-higher ASX 200 (MarketIndex Evening Wrap; stockbinge, 1 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:6674` | GS Yuasa Corporation | **+5.63%** | 4259 JPY | 1,121,900 | $2.53B | none | named as a leading contributor to the Nikkei's advance (GS Yuasa +6.18% on TradingEconomics' close reading) as the AI rebound gained traction (TradingEconomics; Kabutan, 1 Dec) |
| `TSE:5991` | NHK Spring Co., Ltd. | **+5.55%** | 2824 JPY | 3,203,200 | $3.39B | none | named among the day's popular picks in a brisk but mixed session, with the AI rebound gaining traction (Kabutan, 1 Dec) |
| `TSE:4062` | IBIDEN CO., LTD. | **+5.50%** | 5908 JPY | 41,185,900 | $19.83B | ADR | an AI-related advancer in the fourth straight session higher, with Ibiden +5.5% (TradingEconomics, 1 Dec) |
| `TSE:9042` | Hankyu Hanshin Holdings, Inc. | **+5.43%** | 4891 JPY | 3,606,300 | $6.91B | none | no company-specific release found - the AI rebound gained traction for a fourth straight session, with the Nikkei +0.47% to 60,355.85 on 1,027 TSE Prime risers against 467 decliners, led by the semiconductor and AI complex (TradingEconomics; Kabutan, 1 Dec) |
| `TSE:3407` | Asahi Kasei Corporation | **+5.20%** | 1679 JPY | 6,052,500 | $13.34B | none | no company-specific release found - the AI rebound gained traction for a fourth straight session, with the Nikkei +0.47% to 60,355.85 on 1,027 TSE Prime risers against 467 decliners, led by the semiconductor and AI complex (TradingEconomics; Kabutan, 1 Dec) |
| `TSE:3110` | Nitto Boseki Co., Ltd. | **+5.05%** | 2589 JPY | 5,768,700 | $2.89B | OTC | no company-specific release found - the AI rebound gained traction for a fourth straight session, with the Nikkei +0.47% to 60,355.85 on 1,027 TSE Prime risers against 467 decliners, led by the semiconductor and AI complex (TradingEconomics; Kabutan, 1 Dec) |
| `TSE:6361` | Ebara Corporation | **+5.05%** | 3579 JPY | 5,021,800 | $9.75B | ADR | no company-specific release found - the AI rebound gained traction for a fourth straight session, with the Nikkei +0.47% to 60,355.85 on 1,027 TSE Prime risers against 467 decliners, led by the semiconductor and AI complex (TradingEconomics; Kabutan, 1 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:1802` | Taiwan Glass Industry Corp. | **+10.00%** | 68.2 TWD | 303,321,623 | $5.48B | none | Taiwan Glass closed limit-up with the fiberglass-cloth names as interest returned to that material after the recent correction (Taiwan News, 1 Dec) |
| `TPEX:3529` | eMemory Technology, Inc. | **+10.00%** | 2255 TWD | 496,189 | $4.56B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3037` | Unimicron Technology Corp. | **+10.00%** | 781 TWD | 22,216,984 | $34.84B | none | Unimicron closed limit-up with nine PCB names as AI-server demand for high-end boards met short-term shortages of fiberglass cloth and drill bits (Focus Taiwan / CNA; BigGo Finance, 1 Dec) |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **+9.98%** | 347 TWD | 11,247,004 | $1.79B | none | Visual Photonics Epitaxy closed limit-up with the beaten-down optical communications group, which rebounded sharply (BigGo Finance, 1 Dec) |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **+9.98%** | 2865 TWD | 497,895 | $2.61B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+9.97%** | 1765 TWD | 245,023 | $1.61B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:4979` | Luxnet Corporation | **+9.97%** | 325.5 TWD | 9,474,838 | $1.28B | none | Luxnet closed limit-up with the beaten-down optical communications group, which rebounded sharply (BigGo Finance, 1 Dec) |
| `TPEX:6223` | MPI Corporation | **+9.95%** | 4750 TWD | 381,672 | $12.87B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2466` | Cosmo Electronics Corporation | **+9.94%** | 437 TWD | 1,235,612 | $2.10B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:3105` | Win Semiconductors Corp. | **+9.93%** | 537 TWD | 27,122,700 | $6.28B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **+9.92%** | 426.5 TWD | 13,171,845 | $1.96B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:4749` | Advanced Echem Materials Company Limited | **+9.92%** | 709 TWD | 469,481 | $1.86B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3443` | Global Unichip Corp. | **+9.92%** | 6150 TWD | 1,098,281 | $22.79B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **+9.90%** | 855 TWD | 3,673,865 | $2.80B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **+9.88%** | 222.5 TWD | 37,246,257 | $7.60B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2492` | Walsin Technology Corporation | **+9.83%** | 251.5 TWD | 10,066,421 | $3.37B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **+9.80%** | 224 TWD | 6,066,138 | $1.29B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2360` | Chroma Ate Inc. | **+9.79%** | 1290 TWD | 988,100 | $15.12B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **+9.78%** | 202 TWD | 4,753,167 | $1.64B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2464` | Mirle Automation Corp. | **+9.76%** | 163 TWD | 3,365,782 | $1.03B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **+9.69%** | 124.5 TWD | 42,717,178 | $2.12B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:6147` | Chipbond Technology Corporation | **+9.68%** | 153 TWD | 28,095,343 | $3.16B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:6442` | EZconn Corp. | **+9.62%** | 1140 TWD | 2,849,615 | $2.49B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2408` | Nanya Technology Corporation | **+9.01%** | 369 TWD | 54,347,434 | $35.44B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:6805` | Fositek Corp. | **+8.43%** | 1930 TWD | 2,632,785 | $3.71B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:7828` | Innostar Service Inc | **+7.84%** | 1445 TWD | 395,042 | $1.65B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3715` | Dynamic Holding Co Ltd | **+7.52%** | 164.5 TWD | 58,962,929 | $1.32B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:3131` | Grand Process Technology Corporation | **+7.17%** | 1720 TWD | 497,440 | $1.42B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:6213` | ITEQ Corporation | **+7.16%** | 479 TWD | 25,652,390 | $4.94B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3661` | Alchip Technologies Ltd. | **+7.09%** | 4230 TWD | 6,023,003 | $10.32B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2344` | Winbond Electronics Corp. | **+7.02%** | 122 TWD | 109,906,245 | $16.36B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **+6.96%** | 407.5 TWD | 29,512,180 | $13.13B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:7769` | Hon. Precision, Inc. | **+6.40%** | 3575 TWD | 1,616,178 | $18.38B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3450` | Elite Advanced Laser Corporation | **+6.12%** | 321 TWD | 9,497,765 | $1.34B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2467` | C Sun Mfg. Ltd. | **+6.11%** | 278 TWD | 1,324,437 | $1.28B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **+6.02%** | 792 TWD | 23,153,272 | $14.67B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:3583` | Scientech Corporation | **+6.02%** | 458 TWD | 772,555 | $1.09B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:5274` | ASPEED Technology, Inc. | **+5.97%** | 11190 TWD | 665,315 | $13.32B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2337` | Macronix International Co., Ltd. | **+5.85%** | 74.2 TWD | 65,785,488 | $4.21B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **+5.85%** | 1720 TWD | 6,091,422 | $3.40B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:3374` | Xintec Inc. | **+5.66%** | 383 TWD | 19,560,890 | $2.99B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:1560` | Kinik Co. | **+5.56%** | 760 TWD | 4,283,025 | $3.29B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:8299` | Phison Electronics Corp. | **+5.48%** | 1830 TWD | 6,808,163 | $11.68B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:2481` | Pan Jit International Inc. | **+5.40%** | 103.5 TWD | 7,354,643 | $1.14B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:8150` | ChipMOS Technologies, Inc. | **+5.30%** | 77.5 TWD | 15,293,612 | $1.58B | ADR | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **+5.30%** | 169 TWD | 16,117,362 | $1.29B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **+5.28%** | 918 TWD | 7,353,481 | $2.41B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:4919` | Nuvoton Technology Corporation | **+5.21%** | 96.9 TWD | 4,567,849 | $1.27B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:6191` | Global Brands Manufacture Limited | **+5.12%** | 76 TWD | 2,421,196 | $1.16B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+5.04%** | 1355 TWD | 398,068 | $2.81B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |
| `TPEX:5536` | Acter Group Corporation Limited | **+5.01%** | 692 TWD | 563,212 | $2.49B | none | no company-specific release found - the money went into the PCB and fiberglass-cloth complex: AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits put nine PCB names on their daily limits, with the beaten-down optical group rebounding; the TAIEX added 1.02% to 41,540.04 on NT$1.0106trn turnover (Focus Taiwan / CNA; Taiwan News, 1 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:SXGC` | Southern Cross Gold Consolidated Ltd. | **+7.22%** | 7.87 CAD | 725,381 | $1.39B | OTC | no company-specific release found - the precious-metals complex bid with the commodity-linked miners that lifted the TSX at the open (Reuters, 1 Dec) |
| `TSX:NGEX` | NGEX Minerals Limited | **+5.26%** | 18.8 CAD | 333,448 | $2.72B | OTC | no company-specific release found - the precious-metals complex bid with the commodity-linked miners that lifted the TSX at the open (Reuters, 1 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:GXI` | Gerresheimer AG | **+11.63%** | 33.98 EUR | 610,471 | $1.15B | ADR | the surprise early completion of the sale of its Primary Packaging Plastics business to private equity firm Apax Partners, a deal expected to close only in the first quarter of 2027, announced by ad-hoc on the evening of 30 November and carried into the Xetra session; the shares closed at EUR 33.98, a 52-week high of EUR 34.60 (investing.com; MarketScreener, 1 Dec) |
| `XETR:S92` | SMA Solar Technology AG | **+6.19%** | 51.65 EUR | 100,336 | $1.84B | ADR | the top TecDAX performer, +6.19% to EUR 51.65, in a session where Technology, Pharmaceuticals & Healthcare and Industrials led the DAX (investing.com, 1 Dec) |
| `XETR:WAF` | Siltronic AG | **+5.78%** | 54.9 EUR | 159,648 | $1.87B | ADR | the third top TecDAX performer, +5.78% to EUR 54.90, in a session where Technology, Pharmaceuticals & Healthcare and Industrials led the DAX (investing.com, 1 Dec) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:SPM` | Saipem S.p.A. | **+7.89%** | 5.058 EUR | 50,689,504 | $10.09B | ADR | awarded two offshore contract release purchase orders (CRPO 168 and CRPO 170) under its existing long-term agreement with Aramco, worth about US$650m, covering production deck manifolds, roughly 39km of pipeline and 41km of 15kV power cable for the Abu Safah, Safaniyah, Manifa, Berri and Marjan fields (Saipem release via Cyprus Shipping News, 1 Dec) |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:HLUN_B` | H. Lundbeck A/S Class B | **+14.19%** | 69.6 DKK | 3,495,770 | $8.75B | none | the experimental epilepsy drug bexicaserin cut monthly seizure frequency by 47% from baseline in the late-stage DEEp OCEAN trial against 4% for placebo; Jefferies said the result materially de-risks the drug's US$1.5-2bn peak-sales opportunity, with the shares up as much as 18% intraday, their biggest gain in a decade (Reuters; Bloomberg, 1 Dec) |
| `OMXCOP:HLUN_A` | H. Lundbeck A/S Class A | **+12.86%** | 65.8 DKK | 245,859 | $8.75B | none | the experimental epilepsy drug bexicaserin cut monthly seizure frequency by 47% from baseline in the late-stage DEEp OCEAN trial against 4% for placebo; Jefferies said the result materially de-risks the drug's US$1.5-2bn peak-sales opportunity, with the shares up as much as 18% intraday, their biggest gain in a decade (Reuters; Bloomberg, 1 Dec) |
| `OMXCOP:VWS` | Vestas Wind Systems A/S | **+8.33%** | 176.8 DKK | 5,252,578 | $23.69B | ADR | Bank of America double-upgraded the stock to buy from underperform, pointing to stronger US order intake, improved margins in offshore wind and a less negative US stance on onshore wind (Il Sole 24 Ore Radiocor; Reuters via MarketScreener, 1 Dec) |
| `OMXCOP:GN` | GN Store Nord A/S | **+7.21%** | 129.4 DKK | 1,436,179 | $2.56B | ADR | initiated a new share buyback programme (company announcement via Nasdaq, 1 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (`_excluded.json`, reason `below_cap_floor`) - published, because a -50% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in `_excluded.json`. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:MMR | MEC Resources Ltd | **+100.00%** | 0.002 | 286,815 | $1.87M | below the $300M Australia cap floor |
| ASX:RKB | Rokeby Resources Limited | **-50.00%** | 0.001 | 2,922,703 | $5.07M | below the $300M Australia cap floor |
| ASX:ENT | Enterprise Metals Limited | **+50.00%** | 0.003 | 2,082,397 | $3.19M | below the $300M Australia cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:4586 | Medrx Co., Ltd. | **+32.26%** | 123 | 27,984,000 | $43.13M | below the $300M Japan cap floor |
| TSE:9425 | ReYuu Japan Inc. | **+24.00%** | 155 | 3,145,200 | $7.31M | below the $300M Japan cap floor |
| TSE:4582 | Symbio Pharmaceuticals Limited | **+22.50%** | 98 | 27,882,200 | $53.74M | below the $300M Japan cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6639 | Grand Green Energy Corp. | **+53.68%** | 3.55 | 1,944,841 | $4.05M | below the $200M Taiwan cap floor |
| TPEX:6549 | TaiwanJ Pharmaceuticals Co., Ltd. | **+24.46%** | 6.36 | 282,241 | $12.45M | below the $200M Taiwan cap floor |
| TPEX:6555 | Long Time Technology Co., Ltd. | **+17.78%** | 10.4 | 296,736 | $31.72M | below the $200M Taiwan cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:MTLO | Martello Technologies Group, Inc. | **+100.00%** | 0.01 | 108,752 | $2.05M | below the $200M Canada cap floor |
| TSXV:QMC | QMC Quantum Minerals Corp. | **+100.00%** | 0.05 | 710,000 | $1.83M | below the $200M Canada cap floor |
| TSXV:SAF.H | Seasif Exploration Inc. | **+66.67%** | 0.025 | 400,500 | $1.54M | below the $200M Canada cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:AB9 | ABO Energy GmbH & Co. KGaA | **+115.69%** | 0.33 | 336,229 | $1.54M | below the $300M Germany cap floor |
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **+62.16%** | 0.6 | 356,633 | $43.00M | below the $300M Germany cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+8.10%** | 0.267 | 227,700 | $7.09M | below the $300M Germany cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALIMP | Implanet SA | **+27.99%** | 0.15 | 801,264 | $18.38M | below the $100M France cap floor |
| EURONEXT:ALBPS | Biophytis SA | **+16.84%** | 0.0333 | 58,771,805 | $12.71M | below the $100M France cap floor |
| EURONEXT:ALGID | Egide SA | **+16.58%** | 0.886 | 205,143 | $16.40M | below the $100M France cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:SERI | Seri Industrial S.p.A. | **-13.48%** | 1.374 | 508,245 | $93.49M | below the $100M Italy cap floor |
| MIL:RN | Risanamento S.p.A. | **+8.81%** | 0.021 | 16,980,594 | $37.91M | below the $100M Italy cap floor |
| MIL:RKT | Rocket Sharing Company S.p.A. | **-5.33%** | 0.284 | 182,000 | $6.20M | below the $100M Italy cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:VANA | Vanadi Coffee SA | **+7.61%** | 0.0099 | 4,339,970 | $2.48M | below the $100M Spain cap floor |
| BME:EZE | Grupo Ezentis SA | **+5.75%** | 0.0607 | 6,163,085 | $50.20M | below the $100M Spain cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **+9.73%** | 0.115 | 1,474,414 | $30.06M | below the $100M Netherlands cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:NYXH | Nyxoah SA | **+9.10%** | 0.731 | 162,022 | $74.42M | below the $100M Belgium cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:WETTERI | Wetteri Oyj | **+43.72%** | 0.142 | 612,696 | $17.43M | below the $100M Finland cap floor |
| OMXHEX:EAGLE | Eagle Filters Group Plc Class A | **+5.71%** | 0.0666 | 111,599 | $20.04M | below the $100M Finland cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:UNLGRP | Unlimit Group A/S | **+9.09%** | 0.0048 | 2,167,418 | $2.87M | below the $100M Denmark cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:GMD` | Genesis Minerals Limited | **-6.29%** | 7.3 AUD | 37,920,689 | $6.09B | OTC |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:4967` | Kobayashi Pharmaceutical Co., Ltd. | **-9.06%** | 6122 JPY | 834,200 | $3.12B | none |
| `TSE:4443` | Sansan, Inc. | **-8.01%** | 1872 JPY | 2,335,300 | $1.62B | none |
| `TSE:3923` | RAKUS Co., Ltd. | **-7.19%** | 942.5 JPY | 3,346,300 | $2.25B | none |
| `TSE:6890` | Ferrotec Corporation | **-5.46%** | 6845 JPY | 2,911,200 | $2.44B | OTC |
| `TSE:7806` | MTG Co., Ltd. | **-5.24%** | 6330 JPY | 602,500 | $1.65B | none |
| `TSE:3994` | Money Forward, Inc. | **-5.18%** | 6389 JPY | 744,100 | $2.34B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:7861` | Bellwether Electronic Corp. | **-10.44%** | 635 TWD | 186,324 | $1.39B | none |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **+9.98%** | 904 TWD | 416,250 | $1.46B | none |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **+9.97%** | 838 TWD | 3,913,717 | $2.23B | none |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **+9.97%** | 39.15 TWD | 5,291,098 | $1.42B | none |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+9.96%** | 618 TWD | 8,977,010 | $8.99B | none |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **+9.96%** | 3975 TWD | 891,981 | $4.01B | none |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **+9.94%** | 708 TWD | 7,108,973 | $1.75B | none |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **+9.93%** | 315.5 TWD | 9,036,958 | $2.13B | none |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+9.90%** | 1110 TWD | 544,536 | $2.87B | none |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **+9.89%** | 311 TWD | 4,330,677 | $1.30B | none |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **+9.80%** | 1680 TWD | 1,421,289 | $4.73B | none |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **+7.23%** | 215 TWD | 1,489,554 | $2.36B | none |
| `TWSE:2880` | Hua Nan Financial Holdings Co., Ltd. | **-7.17%** | 42.05 TWD | 37,591,729 | $19.36B | none |
| `TPEX:3264` | Ardentec Corporation | **+6.71%** | 175 TWD | 20,652,093 | $2.36B | none |
| `TWSE:2207` | Hotai Motor Co., Ltd. | **-6.05%** | 528 TWD | 648,890 | $9.52B | none |
| `TPEX:3680` | Gudeng Precision Industrial Co., Ltd. | **+6.02%** | 396.5 TWD | 904,339 | $1.09B | none |
| `TWSE:5876` | Shanghai Commercial & Savings Bank, Ltd. | **-5.93%** | 49.95 TWD | 19,024,607 | $7.91B | none |
| `TWSE:2892` | First Financial Holding Co. Ltd. | **+5.87%** | 37.85 TWD | 96,258,834 | $15.63B | NASDAQ |
| `TWSE:6257` | Sigurd Microelectronics Corp. | **+5.56%** | 161.5 TWD | 9,683,267 | $2.25B | none |
| `TWSE:8926` | Taiwan Cogeneration Corporation | **+5.50%** | 47 TWD | 3,381,595 | $1.12B | none |
| `TPEX:7734` | Ableprint Technology Co Ltd | **+5.30%** | 1690 TWD | 316,609 | $1.35B | none |
| `TWSE:2890` | SinoPac Financial Holdings Co., Ltd. | **+5.11%** | 37 TWD | 109,473,052 | $16.38B | none |
| `TWSE:6944` | Mega Union Technology, Inc. | **+5.06%** | 581 TWD | 533,250 | $1.68B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:BIP` | Brookfield Infrastructure Partners Inc. Class A | **-7.39%** | 65.08 CAD | 3,278,217 | $38.37B | NYSE |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:FNAC` | Fnac Darty SA | **-10.86%** | 32 EUR | 285,957 | $1.16B | OTC |
| `EURONEXT:DBG` | Derichebourg SA | **+6.57%** | 7.87 EUR | 173,185 | $1.28B | none |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `BME:GRF` | Grifols, S.A. Class A | **-5.64%** | 10.8 EUR | 3,944,543 | $7.46B | ADR |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:ELI` | Elia Group SA/NV | **+5.58%** | 139.9 EUR | 253,056 | $15.76B | none |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXCOP:BAVA` | Bavarian Nordic A/S | **+5.91%** | 265.4 DKK | 469,862 | $2.90B | ADR |

## Method, source health & caveats

### Method

- **Universe** - the per-country TradingView scanner, server-side filtered on the *issuer's* country, `type=stock`, **one complete pull per region**; every pull was asserted on the set test (unique symbols == `totalCount`), and a truncated or paged pull would have been rejected rather than published. The 16 pulls cover 18,201 issuer-country rows. `us_listing` and the cross-venue cap check come from one America scanner pull (`stock` + `dr`, 13,418 rows).
- **Floors, applied after the cap conversion** - au $300M + volume >= 100,000; jp $300M; tw $200M; ca $200M; eu-de $300M + volume >= 50,000; eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at $100M; eu-ie $200M; eu-fi, eu-dk $100M; eu-pt, eu-gr $50M.
- **FX** - Frankfurter, rate date **2026-12-01**, local currency per 1 USD (EUR 0.91794, JPY 159.64, GBP 0.76639, AUD 1.5127, CAD 1.4278), with **TWD 32.964764** from open.er-api.com (updated Tue, 01 Dec 2026 00:02:31 UTC). The conversion is a **division** - `usd_cap = market_cap_local / rate_per_usd` - and `market_cap_local / close` was checked against the issuer's share count.
- **Venue collapse** - the issuer's **primary** venue's line wins (not the busiest), and a line whose implied prior close does not reconcile with the prior session's published close within 5% is a `stale_venue_print`; the off-official count is 0 for every region today, so no line was dropped on that test.
- **Cap carrier** - the cap is resolved to the issuer's **primary (common) line**, converted once on that line's own currency, and every line of the issuer carries it with `cap_source_symbol` recording the carrier; a group with no common line is dropped as `issuer_unresolved` (125 names in Canada, 1 each in Australia and Japan). A preferred line never outranks the common line on the company-level cap.
- **Venue-official price rule** - where the exchange's own close was obtained it is the published price and the third-party value is recorded in the row's `price_conflict` cell; where no official price could be obtained the source's close stands and the cell is empty. No row carries a `price_conflict` today, because every published close checked against a second reading agreed to the cent, and the only venue-official print obtained - the Euronext Athens index close of 2,575.04 - is published in the index table with its source.
- **CSV schema** - **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`), unchanged from the previous session; the cap is USD and the prices are in the listing currency, also unchanged.
- **Files written** - `international-eod/2026-12-01/`: 16 per-region CSVs (`au.csv`, `jp.csv`, `tw.csv`, `ca.csv`, `eu-de.csv`, `eu-fr.csv`, `eu-it.csv`, `eu-es.csv`, `eu-nl.csv`, `eu-be.csv`, `eu-at.csv`, `eu-pt.csv`, `eu-ie.csv`, `eu-fi.csv`, `eu-dk.csv`, `eu-gr.csv`), `summary.md`, `_manifest.json`, `_excluded.json`, `_carryover.json`.
- **Sector rotation** - Electronic Technology +2.72% median (n=416); Utilities +1.39% median (n=77); Energy Minerals +1.35% median (n=63); Producer Manufacturing +1.34% median (n=319); Transportation +1.13% median (n=91); Process Industries +1.01% median (n=202) - the leaders are the same names the movers tables carry.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView scanner (16 per-country endpoints) | scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan - filter country=<issuer country> | ok | 16/16 complete pulls; every pull asserted on the SET test (returned == totalCount and unique symbols == totalCount); 17,482 rows behind the 16 country filters, of which 18,201 are type=stock |
| TradingView scanner (america) | scanner.tradingview.com/america/scan - types=stock,dr | ok | 13,418 rows, 13,418 unique, totalCount 13,418 - the us_listing map and the cross-venue cap check |
| Market session probe | market_session_probe.py --region <16 regions> --date 2026-12-01 | ok | 16/16 traded=yes on their own session bars (Yahoo daily bars, last bar 2026-12-01 for every region) - no closed region, so no region was removed |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-01, 30 currencies, local units per 1 USD |
| TWD rate | open.er-api.com/v6/latest/USD | ok | TWD 32.964764 per USD, updated Tue, 01 Dec 2026 00:02:31 +0000 (open.er-api's own rate date) |
| Yahoo chart (index levels) | query1.finance.yahoo.com/v8/finance/chart/{^AXJO,^N225,^TWII,^GSPTSE,^GDAXI,^FCHI,FTSEMIB.MI,^IBEX,^AEX,^BFX,^ATX,PSI20.LS,^ISEQ,^OMXH25,^OMXC20,^STOXX} | ok | 16/16 index series read; ^N225 and ^TWII publish the 30 Nov bar with a null close and carry the 1 Dec close in meta.regularMarketPrice (60,355.85 / 41,540.04), and ^OMXC20's 10-day window holds a single bar, so its prior close came from meta.chartPreviousClose |
| Yahoo chart (TOPIX) | query1.finance.yahoo.com/v8/finance/chart/^TOPX | failed:404 | no Yahoo symbol for TOPIX - the level comes from MarketScreener's TOPIX series (3,905.01) and is flagged press-only in the index table |
| Yahoo chart (per-name closes, cross-check) | query1.finance.yahoo.com/v8/finance/chart/{FNAC.PA,GDS.PA} and the price-history readings quoted in the rows | ok | every published close checked against a second reading (Gerresheimer EUR 33.98, SMA Solar EUR 51.65, Siltronic EUR 54.90, Fnac Darty EUR 32.00, Lundbeck DKK 69.60/65.80, Vestas DKK 176.80, GN DKK 129.40, Sunrise A$13.70, Vicinity A$2.57, Ramsay A$54.19, BIP C$65.08) agreed to the cent - no row carries a price_conflict |
| Yahoo news API (per-ticker headlines) | query2.finance.yahoo.com/v1/finance/search?q=<symbol>&newsCount=6 | failed:429 | rate-limited from this egress for every symbol tried - the catalysts were sourced with web_search instead, and the 429 is not evidence that the symbols have no news |
| Press and wires (catalysts) | Reuters, Bloomberg, Focus Taiwan / CNA, Taiwan News, Kabutan, TradingEconomics, MarketScreener, Il Sole 24 Ore Radiocor, Anadolu Agency, investing.com, ideal-investisseur, euro2day, Euronext Athens, MarketIndex, stockbinge, FNArena, The Bull, IBTimes, company releases | ok | every published catalyst cell carries its source and date; names with no sourced driver are in '## No catalyst' |
| Prior sessions' artifacts | the routine's own published international-eod/<date>/<region>.csv for 2026-11-30 and the sessions behind it (11-27, 11-25, 11-24, 11-23, 11-20, 11-19, 11-18, 11-17, 11-16, 11-13) | ok | 10 prior sessions read for the carry-over walk-back and the stale-print test; the archive has no 26 November international session (the routine's US-holiday gate declined that fire) |

### Caveats

- **`market_cap` is USD; the prices are in the listing currency** - the `currency` column says which. The FX table is Frankfurter's 2026-12-01 rates (local units per 1 USD), with TWD from open.er-api; the caps are converted by DIVIDING the local-currency cap by the per-USD rate, never by multiplying it.
- **Every one of the sixteen boards closed higher, but the typical name and the index do not agree everywhere.** Taiwan's median published name moved far less than the TAIEX's +1.02%, because the day's money was concentrated in the PCB and optical complex and the rest of the board did not follow; Japan's median name also lagged the Nikkei's +0.47% even though 1,027 Prime names rose against 467 decliners, because the index was carried by the AI weights. Europe is the opposite case: the indices rose and the medians rose with them.
- **Taiwan's big movers are limit prices, not calculated moves.** Nine PCB names closed on their daily limits on AI-server demand for high-end boards and short-term shortages of fiberglass cloth and drill bits, and the optical group rebounded from a beaten-down base; the TAIEX itself swung 1,173 points intraday and TSMC closed flat at NT$2,280 (Focus Taiwan / CNA; Taiwan News, 1 Dec).
- **Japan's semiconductor names gave back an intraday AI rally.** TradingEconomics reported Kioxia -3.2%, Advantest -2.7% and Tokyo Electron -2.4% while investors took profits in the AI trade, before the close turned higher on the rebound; Tokyo Electron was the largest negative contributor to the Nikkei (TradingEconomics; Kabutan, 1 Dec). Ferrotec's -5.46% is the visible remnant of that rotation.
- **Fnac Darty (EURONEXT:FNAC) is published at -10.86% (EUR 32.00), the CAC 40's worst name, and no release explaining the fall was found.** The company announced the same morning that S&P had upgraded its long-term rating from BB+ to BBB- (investment grade, stable outlook) following the completed EP Group takeover, and the shares opened at EUR 35.50 and closed at EUR 32.00; the EP Group's offer closed at 71.02% of the capital on 27 November. The prior session's close is confirmed at EUR 35.90 by ideal-investisseur (Euronext source, 30 Nov 17:40), so the move itself is real - it is the driver that is missing, which is why the name sits in '## No catalyst'.
- **Brookfield Infrastructure (TSX:BIP) fell 7.39% to C$65.08 (NYSE:BIP -6.08% to US$45.55) with no company-specific release found** - the only material news on 30 November was the renewal of the preferred-unit and class A buyback programmes. It is the fourth-largest TSX decliner of the session, in a day when energy led the index on a crude jump (Reuters, 1 Dec).
- **The cross-venue cap check flagged 61 issuer pairs whose US line and local line disagree by more than 10%; 28 of those are name-stem collisions between different companies** (Endeavour Silver against Endeavour Group, Perpetuals.com against Perpetual, Vertex against VERTEX CORPORATION, Iren against IREN, Kura Sushi against Kura Sushi USA, Banco Santander against Banco Santander Chile, Cleanaway Co against Cleanaway Waste Management and others). The remaining 33 are same-issuer pairs, and the published cap is always the primary listing line's: the widest genuine gaps are Nomura Holdings (NYSE:NMR +2,960% on a broken US-line cap), Argan (NYSE:AGX +123%), SoftBank Group (OTC:SOBKY -37%), Japan Post Holdings (OTC:JPPTY +65%), Sunrise Energy Metals (OTC:SREMF +26%) and APA Group (NASDAQ:APA +61%). No row's published cap was replaced by the US line's.
- **Carry-over rows are disclosed, not hidden.** 71 rows across eight regions did not trade today: their close equals the prior session's close and their volume is zero or their change field is a leftover. Those rows stay in the CSVs with the source's own fields, are listed in `_carryover.json` with each instrument's last trade date, and are excluded from every movers table.
- **The day's US-listed reach runs through the ADR and OTC lines.** Only the America scanner's issuer-name match can attach a US listing, so a foreign issuer with a US line the matcher cannot pair is published as `none`; the reachable movers are H. Lundbeck (OTC line, ADR-registered), Vestas (ADR), Gerresheimer (ADR), GN Store Nord (ADR), Sunrise Energy Metals (OTC), Vicinity Centres (OTC) and Ramsay Health Care (ADR).
- **No row's price was taken from a CFD or a delayed quote, and no row carries a `price_conflict`** - every published close was checked against a second reading and agreed to the cent, and the only venue-official print obtained, the Euronext Athens index close of 2,575.04, is published in the index table with its own source.
- **The archive has no 26 November international session** - the routine's US-holiday gate declined that fire - so the prior-session anchor for today's stale-print test is 30 November, with 27, 25, 24, 23, 20, 19, 18, 17, 16 and 13 November behind it for the carry-over walk-back. The off-official count is 0 for every region, so no line was dropped as a stale venue print.
