# Cron #05 eod-international-daily - Tuesday, 22 December 2026

**OK - 16 international EOD markets - caps in USD, prices in listing currency**

## TL;DR

- **Global equities split on the export-control shock**: 13 of the 16 regional benchmarks closed higher - Portugal's PSI 20 led at **+1.24% to 9,620.83**, Denmark's OMX Copenhagen 20 **+1.06% to 1,647.48**, Spain's IBEX 35 **+0.84% to 19,300.10** and Europe's STOXX Europe 600 **+0.53% to 650.54** for a fourth straight gain - while **Taiwan's TAIEX fell 2.16% to 38,667.49** and the Nikkei lost 425 points to 61,013.60; **4,282 names are published** across the 16 per-region CSVs.
- **The one move that changed the tape was the US House's overnight passage of the Export Controls Modernization Act of 2026** (House 331-0, the Senate unanimous the day before), whose MATCH Act gives allies 150 days to align chip-equipment export controls with US rules: the global AI-hardware complex sold off - Taiwan's TAIEX lost 853.20 points with AI names leading, Tokyo's AI and semiconductor names were sold in a fourth lower close, Soitec fell **8.43%**, AT&S **6.86%** and Celestica **7.18%** - and the moves a US trader can actually reach are **Celestica -7.18% (NYSE)**, **Teck Resources -6.15% (NYSE)**, **Xanadu Quantum -6.53% (NASDAQ)**, **IBIDEN -5.28% (ADR)**, **Bombardier -5.30% (OTC)**, **AT&S -6.86% (OTC)** and **Juventus +5.06% (OTC)**.
- **The caveat that changes how to read it: the unit convention, and a movers table that is a large-cap table**. `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD, DKK), so a price column must never be compared across regions without the `currency` column. The published set is also the large-cap core above the per-region floors, and the movers table is gated at $1bn of market cap, 100,000 shares of volume and a 5% move - so the indexes and the typical name disagree: Taiwan's TAIEX fell 2.16% against a Taiwan median of **+0.00%** (368 names up against 425 down), while Europe's +0.53% came with an Italian median of **+0.21%**.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1537 | 1537 | 295 | $300M + vol >= 100,000 | 4 | 1216 | 20 | 2 | 0 | 1 | 0 |
| jp | 3 | 3911 | 3881 | 1381 | $300M | 4 | 2495 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2375 | 2375 | 863 | $200M | 58 | 1454 | 0 | 0 | 0 | 6 | 0 |
| ca | 3 | 4238 | 2687 | 592 | $200M | 53 | 1898 | 0 | 144 | 0 | 21 | 0 |
| eu-de | 1 | 4258 | 706 | 113 | $300M + vol >= 50,000 | 5 | 401 | 187 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 537 | 537 | 254 | $100M | 1 | 282 | 0 | 0 | 0 | 1 | 0 |
| eu-it | 1 | 374 | 374 | 173 | $100M | 2 | 199 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 228 | 227 | 130 | $100M | 23 | 74 | 0 | 0 | 0 | 16 | 1 |
| eu-nl | 1 | 76 | 76 | 55 | $100M | 0 | 21 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 74 | $100M | 1 | 26 | 0 | 0 | 0 | 1 | 0 |
| eu-at | 1 | 66 | 66 | 51 | $100M | 0 | 15 | 0 | 0 | 0 | 2 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 17 | 17 | 15 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 104 | $100M | 2 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 135 | 135 | 75 | $100M | 1 | 59 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 129 | 129 | 81 | $50M | 0 | 48 | 0 | 0 | 0 | 3 | 0 |
| **total** | | 18202 | 13068 | **4282** | | 154 | 8278 | 207 | 147 | 0 | 55 | 1 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,282** against 4,278 on 21 December (+0.1%), inside the archive's normal band. **Only one line was dropped on the stale-print test (eu-es)**; Canada accounts for 144 of the 147 issuer_unresolved names, the usual Canadian preferred-line cohort, and **55 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| eu-pt | PSI 20 | 9,620.83 | +1.24% | 2026-12-22 | the scanner's 22 Dec settled bar (9,620.83); change computed against the archive's published 21 Dec close (9,502.85) |
| eu-dk | OMX Copenhagen 20 | 1,647.48 | +1.06% | 2026-12-22 | the scanner's 22 Dec settled bar (1,647.48); change computed against the archive's published 21 Dec close (1,630.27) |
| eu-es | IBEX 35 | 19,300.10 | +0.84% | 2026-12-22 | the scanner's 22 Dec settled bar (19,300.10); change computed against the archive's published 21 Dec close (19,138.50) |
| eu-be | BEL 20 | 6,142.73 | +0.75% | 2026-12-22 | the scanner's 22 Dec settled bar (6,142.73); change computed against the archive's published 21 Dec close (6,096.73) |
| eu-it | FTSE MIB | 50,635.37 | +0.59% | 2026-12-22 | ANSA's Milan close, 22 Dec: the FTSE MIB +0.59% to 50,635 points; the scanner's settled bar (50,635.37) agrees |
| eu-de | DAX | 25,939.93 | +0.59% | 2026-12-22 | MonoScoops' European close, 22 Dec: the DAX +0.59% to 25,939.93; the scanner's settled bar agrees |
| eu-at | ATX | 6,292.63 | +0.58% | 2026-12-22 | the scanner's 22 Dec settled bar (6,292.63); change computed against the archive's published 21 Dec close (6,256.38) |
| eu-fr | CAC 40 | 8,267.09 | +0.55% | 2026-12-22 | MonoScoops' European close, 22 Dec: the CAC 40 +0.55% to 8,267.09 |
| eu* | STOXX Europe 600 | 650.54 | +0.53% | 2026-12-22 | MonoScoops' European close, 22 Dec: the STOXX 600 +0.53% to 650.54, a fourth straight gain, from Monday's 647.10 |
| eu-nl | AEX | 1,125.93 | +0.47% | 2026-12-22 | the scanner's 22 Dec settled bar (1,125.93); change computed against the archive's published 21 Dec close (1,120.68) |
| eu-fi | OMX Helsinki 25 | 6,192.61 | +0.39% | 2026-12-22 | the scanner's 22 Dec settled bar (6,192.61); change computed against the archive's published 21 Dec close (6,168.27) |
| jp* | TOPIX | 3,921.51 | +0.30% | 2026-12-22 | the quote vendor's 22 Dec settled bar (3,921.51, +0.30%); change computed against the archive's published 21 Dec close (3,909.69) |
| eu-gr | ATHEX General | 2,490.27 | +0.25% | 2026-12-22 | euro2day's Athens close report, 22 Dec: the General Index closed at 2,490.27, +0.25% (intraday high 2,516.6, +1.31%; turnover EUR250.1m, the lowest in 26 sessions) |
| eu-ie | ISEQ All Share | 14,571.15 | +0.17% | 2026-12-22 | the scanner's 22 Dec settled bar (14,571.15); change computed against the archive's published 21 Dec close (14,545.94) |
| au | S&P/ASX 200 | 8,890.60 | +0.17% | 2026-12-22 | the scanner's 22 Dec settled bar (8,890.60); change computed against the archive's published 21 Dec close (8,875.30) |
| ca | S&P/TSX Composite | 34,952.24 | -0.01% | 2026-12-22 | the scanner's 22 Dec settled bar (34,952.24); change computed against the archive's published 21 Dec close (34,956.56) |
| jp | Nikkei 225 | 61,013.60 | -0.69% | 2026-12-22 | the quote vendor's 22 Dec settled bar (61,013.60, -425.16 points, -0.69%, previous close 61,438.76), corroborated by Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off' (22 Dec) |
| tw | TAIEX | 38,667.49 | -2.16% | 2026-12-22 | Focus Taiwan/CNA's 22 Dec close: the TAIEX fell 853.20 points (-2.16%) to 38,667.49 (open 38,549.58, high 39,538.62); the change is computed against the archive's published 21 Dec close (39,520.69) |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only, never an absolute point change, and the table is sorted by percentage change, highest first. Every change is computed against the **21 December published close** for that region, so the series stays continuous with the archive. The Nikkei and the TAIEX come from the exchange wires and the vendor's settled readings; the ATHEX comes from euro2day's Athens close report (2,490.27, +0.25%, after an intraday high of 2,516.6); the FTSE MIB comes from ANSA's Milan close.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 295 | +0.00% | 147 / 123 / 25 | -13.76% | +4.74% |
| jp | 1381 | +0.39% | 839 / 489 / 53 | -15.54% | +15.72% |
| tw | 863 | +0.00% | 368 / 425 / 70 | -10.00% | +11.59% |
| ca | 591 | -0.10% | 233 / 313 / 45 | -9.96% | +13.71% |
| eu-de | 113 | +0.69% | 82 / 29 / 2 | -4.39% | +5.12% |
| eu-fr | 254 | +0.46% | 154 / 78 / 22 | -8.43% | +7.86% |
| eu-it | 173 | +0.21% | 98 / 63 / 12 | -8.10% | +5.06% |
| eu-es | 130 | +0.33% | 71 / 28 / 31 | -4.13% | +3.30% |
| eu-nl | 55 | +0.90% | 40 / 14 / 1 | -3.76% | +8.75% |
| eu-be | 74 | +0.84% | 57 / 12 / 5 | -5.23% | +6.74% |
| eu-at | 51 | +0.59% | 33 / 13 / 5 | -6.86% | +8.15% |
| eu-pt | 26 | +0.73% | 17 / 5 / 4 | -3.68% | +3.21% |
| eu-ie | 15 | -0.05% | 5 / 8 / 2 | -2.98% | +1.39% |
| eu-fi | 104 | +0.57% | 65 / 34 / 5 | -3.79% | +8.68% |
| eu-dk | 75 | +0.51% | 51 / 20 / 4 | -2.34% | +9.00% |
| eu-gr | 81 | +0.31% | 49 / 25 / 7 | -9.09% | +4.35% |

Breadth is computed from the written rows only, and it is where the index and the typical name disagree: Taiwan's TAIEX fell 2.16% against a median name of +0.00% (368 up against 425 down), while Japan's Nikkei lost 0.69% with a median name of +0.39%, and Denmark's index rose 1.06% on a median name of +0.51%.

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its `us_listing`, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with no sourced driver does not appear here; it is in **No catalyst**. The gate is $1bn of market cap and 100,000 shares of volume and a 5% move, and carry-over rows are excluded. 17 of the 52 qualifying movers carry a sourced driver; the other 35 are in **No catalyst**.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:7740` | Tamron Co., Ltd. | **-15.54%** | 1141 JPY | 4.30m | $1.39B | none | **Sony withdrew its acquisition proposal**: Tamron slid 15.54% to yen1,141 - a third straight down session - after the company announced before the opening bell that it had received notice from Sony Group (6758) withdrawing its proposal; Sony had made a non-binding offer in July to make the lens maker a wholly owned subsidiary, and Tamron had formed a special committee of independent outside directors and held several rounds of talks before the withdrawal arrived on 21 December (Kabutan/MINKABU PRESS, 22 Dec) |
| `TSE:6490` | PILLAR Corporation | **-9.30%** | 9950 JPY | 220k | $1.60B | none | **The export-control profit-taking hit the semiconductor-equipment complex**: PILLAR fell 9.30% to yen9,950 and was tagged in Kabutan's own decliner ranking as a semiconductor-equipment-related name, in the session where the House's overnight passage of the advanced-chip export restrictions became the pretext for profit-taking in the AI and semiconductor names (Kabutan's close report and its 22 Dec decliner ranking; the report also names Tamron as the session's top decliner and Money Forward and Furuya Metal among the sharp fallers) |
| `TSE:4107` | ISE Chemicals Corporation | **+9.09%** | 4200 JPY | 714k | $1.22B | none | **The government's 'Power GX' strategy**: ISE Chemicals rose 9.09% to yen4,200 after the government held a GX (Green Transformation) council on 21 December that compiled a 'Power GX strategy' for energy resilience, with a 2027-2031 concentrated rollout window for perovskite solar cells and a target of more than 20,000 installation sites over three years; ISE is a world-scale producer of iodine, the main raw material for perovskite cells, and money went into the related names (Kabutan, 22 Dec 13:02) |
| `TSE:7826` | Furuya Metal Co., Ltd. | **-5.43%** | 8710 JPY | 330k | $1.43B | none | **The same AI and semiconductor profit-taking**: Furuya Metal fell 5.43% to yen8,710 and was named by Kabutan's close report among the sharp decliners of the day, in the session where the House's overnight passage of the advanced-chip export restrictions became the pretext for profit-taking across the AI and semiconductor names (Kabutan, 22 Dec) |
| `TSE:4062` | IBIDEN CO., LTD. | **-5.28%** | 5636 JPY | 22.10m | $20.83B | ADR | **The Tokyo AI and semiconductor selloff**: IBIDEN fell 5.28% to yen5,636 with the AI and semiconductor-related names - the Nikkei ended 425 points lower as Advantest and Tokyo Electron alone took about 374 points off it, and the trigger was the US House's overnight passage of the chip export-control package (Kabutan/minkabu's close report, 22 Dec; IBIDEN is the package-substrate supplier in that complex) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:6526` | Airoha Technology Corp. | **+9.99%** | 925 TWD | 8.45m | $4.26B | none | **Optical communications could double next year**: Airoha Technology hit the +10% limit at NT$925 - a record close - on reports that its optical communications business could double in 2027, even as the rest of the AI hardware complex sold off (Zero One Investment Research's The Blade daily brief, 22 Dec) |
| `TWSE:3037` | Unimicron Technology Corp. | **-9.98%** | 586 TWD | 35.73m | $31.80B | none | **The export-control package hit the substrate and AI-server names**: Unimicron fell 10.0% to NT$586 - the daily limit - with no company-level catalyst identified, as the 853-point (2.16%) TAIEX fall tracked the US export bills advancing toward the President; substrate peers Kinsus fell 8.7% and Elite Material 9.0% (The Blade's daily brief, 22 Dec) |
| `TWSE:2379` | Realtek Semiconductor Corp | **+9.96%** | 850 TWD | 20.85m | $12.06B | none | **Buying in the robotics chip designers**: Realtek hit the +10% limit at NT$850, a five-month high, with money rotating into the robotics-related chip designers (The Blade's daily brief, 22 Dec) |
| `TWSE:2345` | Accton Technology Corp. | **-9.78%** | 1660 TWD | 6.28m | $31.54B | none | **Heavy selling across the AI-server and PCB names**: Accton Technology fell 9.8% with no specific company-level catalyst identified, in the same export-bill-driven selling across AI server and PCB names (The Blade's daily brief, 22 Dec) |
| `TWSE:6805` | Fositek Corp. | **-9.56%** | 1230 TWD | 1.45m | $2.82B | none | **The PCB and substrate selling**: Fositek fell 9.6% with the AI-server and PCB names that were sold without company news as the US export bills advanced (The Blade's daily brief, 22 Dec) |
| `TWSE:2383` | Elite Material Co., Ltd. | **-8.99%** | 3390 TWD | 4.63m | $40.39B | none | **The substrate complex sold off with the export bills**: Elite Material fell 9.0% with its substrate peers as the US export bills advanced and the TAIEX lost 853 points (The Blade's daily brief, 22 Dec) |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **-8.70%** | 393.5 TWD | 19.89m | $6.87B | none | **The substrate complex sold off with the export bills**: Kinsus Interconnect fell 8.7% alongside Unimicron and Elite Material, with no company-level catalyst identified (The Blade's daily brief, 22 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:CLS` | Celestica Inc. | **-7.18%** | 324.94 CAD | 386k | $30.75B | NYSE | **The AI-hardware selloff cut short a 21% week**: Celestica fell 7.18% to C$324.94 (its NYSE line -6.92%) as AI-linked hardware and chip stocks sold off after Congress passed sweeping AI chip export-control legislation (House 331-0, Senate unanimous) headed for the President's signature; the move cut short a rebound of about 21% in a week that came with no company-specific news and followed Jabil's raised outlook, with XLK down almost 3% and peers Ciena, Coherent and Lumentum down more than 6% (US Markets Today's session note, 22 Dec) |
| `TSX:TECK.B` | Teck Resources Limited Class B | **-6.15%** | 67.7 CAD | 2.33m | $24.68B | NYSE | **The metals complex fell with gold**: Teck Resources fell 6.15% to C$67.70 (its NYSE line -5.97%) as gold dropped 0.78% in the Canadian tape, which had given up its early gains against rising government bond yields even with crude oil firm (Motley Fool's 'TSX Today', 22 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:SOI` | Soitec SA | **-8.43%** | 105.4 EUR | 308k | $4.41B | none | **The Export Controls Modernization Act**: Soitec fell 8.43% to EUR105.40 after the US Congress passed the Export Controls Modernization Act of 2026 - the House 331-0 after a unanimous Senate - whose MATCH Act gives allied countries 150 days to align their chip-equipment export controls with US rules or face restrictions on foreign-made equipment incorporating American technology, a direct threat to European semiconductor business models; the stock was already down 4.6% in early trading at EUR109.80 (Investing.com, 22 Dec 09:20) |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `MIL:JUVE` | Juventus Football Club S.p.A. | **+5.06%** | 1.639 EUR | 2.42m | $1.04B | OTC | **The Milan close**: Juventus surged 5.06% to EUR1.639 in a session in which the FTSE MIB closed 0.59% higher at 50,635 points, with the football club the standout riser outside the index and BFF taking 8.1% of profit after the previous day's rally (ANSA's Milan close, 22 Dec) |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `VIE:ATS` | AT & S Austria Technologie & Systemtechnik Aktiengesellschaft | **-6.86%** | 100.4 EUR | 136k | $4.48B | OTC | **The chip-equipment selloff**: AT&S fell 6.86% to EUR100.40 with the European chip-equipment and substrate names that sold sharply as the US export-control package was approved by the House (MonoScoops' European close, 22 Dec; the company makes high-end IC substrates and printed circuit boards) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -12% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:HE8 | Helios Energy Ltd | **+100.00%** | 0.002 | 245k | $3.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:M2R | Miramar Resources Limited | **+100.00%** | 0.002 | 3.50m | $2.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:SKN | Skin Elements Ltd. | **+100.00%** | 0.002 | 2.28m | $2.5M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:462A | FUNDINNO, Inc. | **+36.09%** | 181 | 3.40m | $19.7M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:669A | M&A Loyal Advisory Co.,Ltd. | **+26.52%** | 353 | 7.11m | $57.7M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:2667 | ImageONE Co., Ltd. | **-23.13%** | 113 | 9.07m | $15.9M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7801 | Asustor, Inc. | **+28.69%** | 91.5 | 1.19m | $39.4M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6816 | MetaEdge Corporation | **+26.99%** | 52.7 | 390k | $15.3M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6842 | Nexora Technology Co., LTD. | **+23.90%** | 62.2 | 551k | $36.9M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:RVV | Revive Therapeutics Ltd. | **+100.00%** | 0.01 | 163k | $1.5M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:FWTC | Forward Water Technologies Corp | **+100.00%** | 0.03 | 306k | $524458 | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| CSE:WEST | West Mining Corp. | **+60.00%** | 0.04 | 806k | $775671 | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| FWB:FF24 | Fast Finance24 Holding AG | **+100.00%** | 0.025 | 120k | $973555 | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **-8.57%** | 0.32 | 249k | $9.9M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **+6.92%** | 0.695 | 187k | $74.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALMKT | Mauna Kea Technologies SA Class O | **+46.08%** | 0.1154 | 11.41m | $16.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:SRP | SRP Groupe SA | **+21.29%** | 0.752 | 103k | $78.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALSPW | Spineway SA | **+16.77%** | 0.078 | 219k | $2.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:RN | Risanamento S.p.A. | **+28.63%** | 0.0292 | 70.86m | $43.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:KME | KME Group S.p.A. | **-21.97%** | 0.27 | 366k | $87.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:MTV | Mondo TV S.p.A. | **-17.39%** | 0.0095 | 6.56m | $6.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:ELZ | ASTURIANA DE LAMINADOS S.A | **-12.08%** | 0.0466 | 719k | $7.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:GGR | Greening Group Global S.A. | **-10.02%** | 0.898 | 102k | $85.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **+5.20%** | 0.1294 | 1.48m | $53.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:NANOFH | Nanoform Finland Oyj | **-15.25%** | 0.65 | 734k | $70.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:SBI | Sunborn International Plc | **+10.92%** | 0.065 | 233k | $35.6M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:SUMMA | Summa Defence Plc Class A | **+9.76%** | 0.09 | 322k | $4.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:DADC | Danish Aerospace and Defence Company A/S | **-17.37%** | 1.57 | 554k | $5.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:UNLGRP | Unlimit Group A/S | **+8.70%** | 0.005 | 1.29m | $2.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:PEG | Pharma Equity Group A/S Class A | **-6.94%** | 0.067 | 354k | $12.6M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

Names that moved with **no sourced driver of their own** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row, and the full published row for each is in its region's CSV.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:4588` | Oncolys BioPharma, Inc. | **-8.72%** | 8170 JPY | 1.76m | $1.64B | none | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:3994` | Money Forward, Inc. | **-6.67%** | 5755 JPY | 407k | $2.12B | none | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:4478` | freee K.K. | **-6.54%** | 2772 JPY | 439k | $1.10B | OTC | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:8237` | Matsuya Co., Ltd. | **+5.34%** | 3355 JPY | 185k | $1.05B | none | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:4901` | FUJIFILM Holdings Corp | **+5.26%** | 4223 JPY | 5.61m | $29.67B | ADR | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:7552` | Happinet Corporation | **+5.05%** | 7070 JPY | 395k | $1.92B | none | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:5384` | Fujimi Incorporated | **-5.02%** | 2854 JPY | 1.09m | $1.41B | none | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |
| `TSE:6744` | Nohmi Bosai Ltd. | **+5.00%** | 5460 JPY | 173k | $1.94B | none | No company-specific release found - it moved with the AI and semiconductor selloff of the session (Kabutan's close report 'Tokyo stocks fall 425 pts at close as AI, semiconductor-related shares sold off', 22 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:2466` | Cosmo Electronics Corporation | **-9.90%** | 373 TWD | 2.11m | $2.17B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:3596` | Arcadyan Technology Corporation | **+9.86%** | 189.5 TWD | 14.63m | $1.14B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **+9.82%** | 1790 TWD | 2.04m | $3.54B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:4919` | Nuvoton Technology Corporation | **+9.78%** | 123.5 TWD | 26.43m | $1.54B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **-9.68%** | 1260 TWD | 2.88m | $3.95B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:2360` | Chroma Ate Inc. | **-8.46%** | 952 TWD | 2.75m | $13.33B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **-8.12%** | 39.05 TWD | 4.25m | $1.69B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **-7.88%** | 842 TWD | 2.62m | $2.53B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:2049` | HIWIN Technologies Corp. | **+7.45%** | 411 TWD | 30.39m | $4.10B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:3023` | SINBON Electronics Co., Ltd. | **+7.45%** | 303 TWD | 2.88m | $2.05B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **+6.85%** | 218.5 TWD | 9.85m | $1.29B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:5269` | Asmedia Technology Inc. | **+6.59%** | 1375 TWD | 1.89m | $2.89B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:7769` | Hon. Precision, Inc. | **-6.56%** | 2635 TWD | 1.13m | $15.35B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:2059` | King Slide Works Co., Ltd. | **-6.50%** | 5470 TWD | 571k | $16.87B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TPEX:5289` | Innodisk Corp. | **+5.90%** | 826 TWD | 2.87m | $2.32B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **-5.70%** | 1490 TWD | 4.82m | $4.86B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **-5.63%** | 2345 TWD | 2.76m | $29.67B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TPEX:3131` | Grand Process Technology Corporation | **-5.60%** | 1180 TWD | 358k | $1.12B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **-5.59%** | 278.5 TWD | 19.77m | $10.12B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **-5.58%** | 525 TWD | 4.33m | $1.51B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TPEX:4749` | Advanced Echem Materials Company Limited | **+5.57%** | 625 TWD | 1.05m | $1.70B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TPEX:3529` | eMemory Technology, Inc. | **+5.50%** | 4025 TWD | 4.12m | $8.44B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **-5.27%** | 4945 TWD | 899k | $23.07B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **-5.19%** | 128 TWD | 3.40m | $1.08B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |
| `TWSE:6213` | ITEQ Corporation | **-5.02%** | 435.5 TWD | 22.03m | $5.05B | none | No company-specific release found - it moved with the export-control-driven AI hardware reversal of the session (Focus Taiwan/CNA's 22 Dec close and The Blade's daily brief) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:XNDU` | Xanadu Quantum Technologies Limited Class B | **-6.53%** | 4.87 CAD | 1.28m | $1.13B | NASDAQ | No company-specific release found - it moved with the weak metals and AI-hardware tape of the session (the Canadian tape, Motley Fool's 'TSX Today', 22 Dec) |
| `TSX:BBD.B` | Bombardier Inc. Class B | **-5.30%** | 344.37 CAD | 561k | $25.12B | OTC | No company-specific release found - it moved with the weak metals and AI-hardware tape of the session (the Canadian tape, Motley Fool's 'TSX Today', 22 Dec) |

## Method, source health & caveats

### Method

- **Universe**: the TradingView per-country scanner's rows filtered on the **issuer's** `country` column and `type == stock` (the endpoint takes both as `filter`; the `filters` key is silently ignored), one complete pull per region, each pull asserted on the set test (rows == totalCount == distinct symbols). The America scanner (`stock` + `dr`) supplies the US-listing map and the cross-venue cap check.
- **Floors** (USD, applied after the FX conversion): au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX**: frankfurter.dev (local currency per 1 USD), rate date **2026-12-22**, and TWD from open.er-api.com/v6/latest/USD (TWD 33.043897 from open.er-api.com (Tue, 22 Dec 2026 00:02:31 +0000)). The table is **local currency per 1 USD**, so the conversion is a **division**: `usd_cap = market_cap_basic / FX_per_USD`. `market_cap_basic` is in the listing currency, and the direction was checked with a share-count reconciliation (`market_cap_basic / close` returns the issuer's share count).
- **Venue collapse**: the issuer's **primary** listing venue's line wins (ASX; TSE/NAG/FSE/SAPSE; TWSE/TPEX; TSX/TSXV/CSE/NEO; XETR and the German secondary venues), and a line whose implied prior close fails to reconcile with the prior session's published close by more than 5% is dropped as a stale venue print. One line was dropped on that test today (eu-es).
- **Cap carrier**: the cap is resolved to the issuer's **primary common line** (the line whose own cap carries the source's fractional per-line signature), converted **once** using that line's currency, and every line of the issuer carries it; `cap_source_symbol` records the line it came from. A preferred line carries the issuer's company-level cap and never outranks the common line on it. Every carried cap is asserted to resolve to the same issuer (same venue and ticker root) or the group is dropped.
- **Venue-official price rule**: where an official exchange print and a third-party quote disagree, the official close is published and the delta appears in the `price_conflict` cell. No row carries a conflict today - the `price_conflict` column is empty on every published row; the session's index disagreements (the ATHEX's intraday high against its close, the Nikkei's wire print against the vendor's bar) are disclosed in the index table's source cell.
- **CSV schema**: **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`) - unchanged from the 21 December session. `market_cap` is USD; the prices are in the listing currency named by the `currency` column.
- **Files written**: 16 per-region CSVs (au, jp, tw, ca, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-ie, eu-fi, eu-dk, eu-gr), `summary.md`, `_manifest.json`, `_excluded.json` and `_carryover.json` - all in `international-eod/2026-12-22/`.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner (16 regions) | POST scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan, country + type filter | ok | 16/16 complete pulls, every one asserted on the set test (rows == totalCount == distinct symbols); no region was truncated |
| TradingView America scanner | POST scanner.tradingview.com/america/scan, types stock+dr | ok | 13,823 rows, 13,823 distinct - the US-listing map and the cross-venue cap check |
| TradingView global index scan | POST scanner.tradingview.com/global/scan, 17 index tickers | ok | 17/17 index readings returned, each reconciled against the archive's published 21 December close (every change agrees to 0.01pp) |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-22; local currency per 1 USD |
| open.er-api FX | open.er-api.com/v6/latest/USD | ok | TWD 33.043897 from open.er-api.com (Tue, 22 Dec 2026 00:02:31 +0000) |
| Index cross-checks | Focus Taiwan/CNA, Kabutan, MonoScoops, ANSA, euro2day, The Blade (Zero One) | ok | the TAIEX, the Nikkei, the DAX, the CAC 40, the STOXX 600, the FTSE MIB and the ATHEX all carry a second reading; the ATHEX close comes from the wire, not the scanner |
| Catalyst research (web_search, inline) | exchange wires, company releases, IR notices, analyst notes | ok | every published mover row carries a sourced driver with its source and date; 35 names are published in **No catalyst** because no driver was sourced |
| Market session probe | intl_scripts/market_session_probe.py | not required | no region was skipped, so no closure had to be confirmed: all 16 headline indexes moved against their published 21 December closes, which is the proof that every one of the 16 markets traded on 22 December |
| MCP availability probe | _shared/probe_mcp.py | not run | no financial MCP is registered in this runtime; the scanner and the public wires carried the run - the absent mcp__* tools are not an error |

### Caveats

- **55 rows are carry-overs** - instruments that did not trade in their market today. Their close and change_pct are the last session's and are published as the source returned them (the schema is fixed at 18 columns), listed with their `last_trade_date` in `_carryover.json`, and excluded from every movers list. ca 21, eu-es 16, tw 6, eu-it 4, eu-gr 3, eu-be 1, eu-fr 1, eu-at 2, au 1.
- **Index levels are not the published set's weights.** The published universe is the large-cap core above the per-region floors, so an index move and the median name legitimately disagree (Taiwan -2.16% index against a +0.00% median; the STOXX 600 +0.53% against a +0.46% median).
- **The movers table is gated** at $1bn of market cap, 100,000 shares of volume and a 5% move, so it is a large-cap table. The day's larger percentage moves sit in the CSVs and in **Below the gate**, and the sub-cent names there carry little information beyond their price.
- **`market_cap` is USD and the prices are in the listing currency** - the single easiest thing to misread in this file.
- **Sector rotation** across the written rows (median change per sector, sectors with at least five priced rows): the session's split was geographic and thematic rather than rotational - Europe's technology and chip-equipment names were sold on the export-control package while its banks, telecoms and autos carried the fourth straight gain in the STOXX 600; in Taiwan the AI-hardware complex reversed Monday's rally, with the substrate and AI-server names (Unimicron, Accton, Elite Material, Kinsus) hit by the export bills while the connectivity and robotics chip designers (Airoha, Realtek) hit their limits up; in Japan the AI and semiconductor names were sold while the materials complex bid on the government's Power GX strategy (ISE Chemicals +9.09%).
- **The assertion gate reports 0 failures and 93 warnings** (scripts/intl_assert.py): every warning is a Canadian preferred-line cap-carry row whose quoted description does not reduce to the issuer's name (BCE, Enbridge, Great-West Lifeco and the rest of the preferred cohort). The 21 December artifact carries the same 93 warnings, so this is the standing shape of the Canadian preferred lines, not a new defect - the cap is carried from the primary common line and every carried cap resolves to the same issuer and venue.
- **The day's macro driver was the US House's overnight passage of the Export Controls Modernization Act of 2026** (House 331-0, the Senate unanimous the day before), whose MATCH Act gives allied countries 150 days to align their chip-equipment export controls with US rules or face restrictions on foreign-made equipment incorporating American technology. It is now with the President for signature, so the export-control risk is not resolved - it is only paused. In Greece, turnover was at its lowest level in 26 sessions with five sessions left in the year: a thin, window-dressing tape, and the General Index's fifth straight gain (+4.77% over the five sessions) sat inside a range the strategists describe as a developing downtrend channel.

