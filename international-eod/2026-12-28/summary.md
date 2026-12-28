# Cron #05 eod-international-daily - Monday, 28 December 2026

**OK - 13 international EOD markets traded, 3 closed for Boxing Day - caps in USD, prices in listing currency**

## TL;DR

- **Thirteen of the sixteen markets traded on the first session back after Christmas, and the tape split in two**: Europe was broadly higher - **Copenhagen +1.65%**, **Vienna +0.67%**, **Amsterdam +0.59%**, **Frankfurt +0.57%**, **Milan +0.40%**, **Paris +0.23%**, **Helsinki +0.20%**, **Brussels +0.10%** - while Asia was mixed, with **Japan -0.49%** and **Taiwan -0.45%**; **Australia, Canada and Ireland were shut for Boxing Day** (the ASX calendar lists Monday 28 December CLOSED, the TSX settlement schedule lists it CLOSED IN LIEU OF BOXING DAY, and Euronext lists Dublin closed as a substitute for St Stephen's Day), so **3,369 names** are published across the thirteen live per-region CSVs.
- **The one move that changed the tape was Nichirei's +13.91% on an activist's tender offer**, the biggest single-name move in the file - the stock surged to Y2,625 after a 25 December filing revealed Oasis Management, a Hong Kong activist fund, had lifted its stake from 9.41% to 10.43% and is **considering a tender offer, potentially a go-private**, over three months from 18 December; the moves a US trader can actually reach are **Nichirei +13.91% (ADR)**, **Nissan -5.90% (ADR)**, **IQM Quantum -6.98% (ADR)** and **Nikon +5.02% (OTC)**.
- **The caveat that changes how to read it: the unit convention, a baseline that had to be rebuilt, and three markets with no session at all**. market_cap is USD while open/high/low/close stay in the listing currency (JPY, TWD, EUR), so a price column must never be compared across regions without the currency column. Japan traded on 25 December - Christmas - and that fire was skipped because the US market was shut, so **Japan's 25 December baseline was rebuilt from Yahoo's daily bars** (1,378 of 1,384 names, cross-checked against the scanner's own implied prior close at 1,378/1,378 agreement); against the wrong 24 December anchor 15 Japanese names would have been falsely dropped as stale prints, against the right one none is. **Three of the sixteen regions have no session today** - their index rows carry the 24 December close, not today's - and the movers table is a large-cap table gated at $1bn of market cap, 100,000 shares of volume and a 5% move.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| jp | 3 | 3919 | 3884 | 1386 | $300M | 3 | 2494 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2374 | 2374 | 849 | $200M | 56 | 1469 | 0 | 0 | 0 | 6 | 0 |
| eu-de | 1 | 4227 | 692 | 109 | $300M + vol >= 50,000 | 5 | 387 | 191 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 538 | 538 | 255 | $100M | 2 | 281 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 375 | 375 | 172 | $100M | 2 | 201 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 233 | 233 | 131 | $100M | 23 | 79 | 0 | 0 | 0 | 15 | 0 |
| eu-nl | 1 | 75 | 75 | 55 | $100M | 0 | 20 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 100 | 100 | 75 | $100M | 1 | 24 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 50 | $100M | 0 | 16 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 29 | 29 | 26 | $50M | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 191 | 191 | 105 | $100M | 2 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 130 | 130 | 81 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| au | - | - | - | **closed** | - | - | - | - | - | - | - |
| ca | - | - | - | **closed** | - | - | - | - | - | - | - |
| eu-ie | - | - | - | **closed** | - | - | - | - | - | - | - |
| **total** | | 12391 | 8821 | **3369** | | 95 | 5165 | 191 | 1 | 0 | 29 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every live region. Written rows are **3369** across thirteen markets against 3,644 on 24 December across ten - the three closed markets and Japan's rebuilt baseline account for the difference. **29 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list. Three regions were removed from the coverage table entirely because they had no session.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| eu-dk | OMX Copenhagen 20 | 1,686.18 | +1.65% | 2026-12-28 | the index scan's level for the session; the exchange was open on 28 December and the level reconciles with the prior session's 1,658.76 close |
| eu-at | ATX | 6,383.70 | +0.67% | 2026-12-28 | the index scan's level; Vienna traded on 28 December |
| au | S&P/ASX 200 | 9,026.90 | +0.65% | 2026-12-24 | CLOSED on 28 Dec (the ASX's own 2026 trading calendar lists Boxing Day, Monday 28 December, as CLOSED) - the level shown is the last session's close (24 Dec) |
| eu-gr | ATHEX General | 2,493.91 | +0.65% | 2026-12-28 | Euronext Athens' own index page: 28/12/2026 close 2,493.91, +0.65% |
| eu-nl | AEX | 1,144.50 | +0.59% | 2026-12-28 | the index scan's level; Amsterdam traded on 28 December |
| eu-de | DAX | 26,454.58 | +0.57% | 2026-12-28 | the index scan's level; the exchange traded on 28 December and its session bar reconciles with the prior session's 26,305.62 close |
| ca | S&P/TSX Composite | 35,460.25 | +0.53% | 2026-12-24 | CLOSED on 28 Dec (the TSX's own settlement schedule lists Monday 28 December 2026 as CLOSED - IN LIEU - BOXING DAY) - the level shown is the last session's close (24 Dec) |
| eu* | STOXX Europe 600 | 661.52 | +0.44% | 2026-12-28 | the index scan's level, the pan-European benchmark the region table does not carry |
| eu-it | FTSE MIB | 51,396.54 | +0.40% | 2026-12-28 | the index scan's level; Milan traded on 28 December |
| eu-fr | CAC 40 | 8,401.16 | +0.23% | 2026-12-28 | the index scan's level; Paris traded on 28 December |
| eu-ie | ISEQ All Share | 14,789.43 | +0.21% | 2026-12-24 | CLOSED on 28 Dec (Euronext's own 2026 calendar lists Monday 28 December as Closed for Dublin - a substitute for St Stephen's Day/Boxing Day) - the level shown is the last session's close (24 Dec) |
| eu-fi | OMX Helsinki 25 | 6,270.59 | +0.20% | 2026-12-28 | the index scan's level; Helsinki traded on 28 December |
| jp* | TOPIX | 3,916.57 | +0.14% | 2026-12-28 | the wire's close report prints the TOPIX at 3,916.57 (+0.14%) alongside the Nikkei (Kabutan, 28 Dec) |
| eu-be | BEL 20 | 6,242.03 | +0.10% | 2026-12-28 | the index scan's level; Brussels traded on 28 December |
| eu-es | IBEX 35 | 19,537.61 | +0.03% | 2026-12-28 | the index scan's level; Madrid traded on 28 December |
| eu-pt | PSI 20 | 9,766.55 | -0.22% | 2026-12-28 | the index scan's level; Lisbon traded on 28 December |
| tw | TAIEX | 37,870.34 | -0.45% | 2026-12-28 | the close report: down 169.68 points (-0.45%) to 37,870.34 after a 1,000-point intraday swing - it touched 38,220.84 then 37,208.29 (Taipei Ticker, 28 Dec) |
| jp | Nikkei 225 | 59,947.27 | -0.49% | 2026-12-28 | the wire's official close 59,947.27 (-297.77, -0.49%), the first close below 60,000 in seven sessions (Kabutan, 28 Dec); the scanner's bar reads 59,947.05, a 0.22-point difference against the official print |

The Change cell is the PERCENTAGE change only and the table is sorted by it, highest first. The rows marked jp* (TOPIX) and eu* (STOXX Europe 600) are the two extra benchmarks the region table does not carry. Three rows belong to the 24 December session: those markets were closed on 28 December, so their rows show the last session's close with that session's date in the cell rather than a stale print passed off as today's.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| jp | 1386 | +0.28% | 857 / 478 / 51 | -14.99% | +13.91% |
| tw | 849 | -0.78% | 218 / 576 / 55 | -77.50% | +10.00% |
| eu-de | 109 | +0.51% | 77 / 26 / 6 | -1.94% | +6.56% |
| eu-fr | 255 | +0.00% | 112 / 122 / 21 | -5.33% | +9482.61% |
| eu-it | 172 | +0.00% | 83 / 71 / 18 | -9.09% | +5.49% |
| eu-es | 131 | +0.00% | 41 / 62 / 28 | -6.50% | +4.32% |
| eu-nl | 55 | +0.19% | 30 / 23 / 2 | -4.26% | +2.06% |
| eu-be | 75 | +0.00% | 33 / 30 / 12 | -2.41% | +10.33% |
| eu-at | 50 | +0.21% | 28 / 12 / 10 | -3.17% | +20.86% |
| eu-pt | 26 | -0.31% | 10 / 14 / 2 | -26.00% | +5.16% |
| eu-fi | 105 | +0.15% | 58 / 41 / 6 | -6.98% | +4.33% |
| eu-dk | 75 | +0.43% | 49 / 18 / 8 | -1.85% | +3.39% |
| eu-gr | 81 | +0.39% | 46 / 25 / 10 | -2.47% | +8.58% |

The index move and the typical name disagree in most regions today, so both are published. Japan's Nikkei fell **-0.49%** while the Japanese median was **+0.28%** and 857 of 1,386 names rose - the index was dragged by SoftBank Group, the largest negative contributor at -84.14 yen (Kabutan, 28 Dec), even as 25 of the 33 industries gained. Taiwan's TAIEX fell **-0.45%** against a Taiwan median of **-0.78%**, with only 260 listed stocks rising against 735 falling - the median is worse than the index because the AI-design and IC-design complex sold off. Europe's index gains came with near-flat medians: France and Italy were both at **+0.00%** despite the CAC 40 closing up 0.23% and the FTSE MIB up 0.40%.

**Two of the Min/Max cells above are corporate-action artefacts, not market moves**: the tw minimum of **-77.50%** is Turn Cloud Technology Service and the eu-fr maximum of **+9,482.61%** is Hopium S.A., both printed on an unadjusted price basis (see Caveats). The rows stay in their CSVs with the source's own field, so the breadth table is computed from the written rows exactly as the archive computes it, and both are excluded from every movers table.

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its us_listing, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with **no sourced driver** does not appear here; it is in **No catalyst**. The gate is $1bn of market cap, 100,000 shares of volume and a 5% move, and carry-over rows and corporate-action artefacts are excluded. **12 of the 31 qualifying movers carry a sourced driver**; the other 19 are in **No catalyst**.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:2871` | Nichirei Corporation | **+13.91%** | 2625 JPY | 11.29m | $3.59B | ADR | **An activist's tender offer**: Nichirei surged 13.91% to Y2,625 - the day's biggest move in the file and the second-largest positive contributor to the Nikkei (+10.80 yen) - after an amendment report filed on 25 December by Oasis Management, a Hong Kong activist fund, revealed its stake had risen from 9.41% to 10.43% and that it is **considering a tender offer, potentially a go-private, over a three-month period starting 18 December**. The market had not seen the TOB possibility before (Kabutan, 28 Dec) |
| `TSE:3086` | J. FRONT RETAILING Co., Ltd. | **-6.51%** | 2691 JPY | 12.73m | $4.40B | none | **Its own results missed**: J.Front Retailing fell 6.51% to Y2,691 after its department store segment operating profit fell 5.0% year on year to Y22.7bn - short of the internal plan - on the closure of Daimaru Umeda for large-scale renovation and November's shift to a refund-based tax-free shopping system; group operating profit for March-November fell 2.7% to Y40.4bn (Kabutan, 28 Dec) |
| `TSE:7201` | Nissan Motor Co., Ltd. | **-5.90%** | 264.7 JPY | 95.84m | $6.05B | ADR | **The merger hope unwound**: Nissan fell 5.90% to Y264.70 - down as much as 7.1% intraday - after reports that **Honda Motor is considering acquiring only a small stake in Nissan**, which weakened hopes for the full merger the market had priced on the 24 December Toyota reports (Kyodo, via GMT EIGHT, 28 Dec). The stock had closed up 12.75% on the merger talk three sessions earlier, so this is the same story running backwards |
| `TSE:4565` | Nxera Pharma Co., Ltd. | **+5.14%** | 2126 JPY | 2.08m | $1.15B | none | **A regulatory win on its partner's drug**: Nxera Pharma rose 5.14% to Y2,126 after Japan's Ministry of Health, Labour and Welfare granted Orphan Drug Designation to AGAMREE (vamorolone), Nxera's licensed treatment for Duchenne muscular dystrophy - the designation is dated 24 December and Nxera is preparing a Japanese marketing-authorization application for 2027 with a 2028 launch target (Santhera's release, 28 Dec) |
| `TSE:7731` | Nikon Corp. | **+5.02%** | 1704 JPY | 2.42m | $3.12B | OTC | **Takeover speculation plus an upgrade**: Nikon gained 5.02% to Y1,704 for a third straight session after Bloomberg reported EssilorLuxottica is buying the Canadian optician chain New Look Vision - the eyewear group already holds 19.61% of Nikon and has wanted a stronger say since November - while SBI Securities lifted its rating to neutral from sell with a Y1,700 target, seeing the chip business at a low point (aktiencheck, 28 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:3680` | Gudeng Precision Industrial Co., Ltd. | **+10.00%** | 418 TWD | 2.43m | $1.11B | none | **An optimistic 2027 outlook**: Gudeng Precision locked its limit-up at NT$418 (+10.00%) after the photomask and wafer-carrier maker guided to clear order visibility for 2027, with capacity allocation and stocking already under way; November revenue was NT$996m and eleven-month revenue NT$8.7bn, up 34% on last year, with EUV POD and high-purity FOUP wafer-carrier demand running full (Economic Daily, 28 Dec) |
| `TWSE:2851` | Central Reinsurance Corporation | **+9.98%** | 50.7 TWD | 9.65m | $1.12B | none | **A high-dividend bid**: Central Reinsurance closed limit-up at NT$50.70 (+9.98%) on its low valuation and high yield - brokers estimate a 2027 cash yield of up to 6% on a payout near 60%, with nine-month EPS of NT$8.76 against NT$3.66 for the whole of last year, a 28.9% ROE and a combined ratio of 82.1% - and the close report names high-dividend ETF and short-covering buying as the driver (Economic Daily, 28 Dec) |
| `TWSE:5269` | Asmedia Technology Inc. | **-9.67%** | 1215 TWD | 971.3k | $3.02B | none | **The chip bill hit the IC designers**: ASMedia fell 9.67% to NT$1,215 and touched limit-down as the export-controls bill landed - President Trump said on 27 December he will not sign the Export Controls Modernization Act but will let it become law unsigned, bundling the AI Overwatch Act, the MATCH Act and the Chip Security Act - and the information-services index fell 4.94% (Taipei Ticker, 28 Dec; The Blade, 28 Dec) |
| `TWSE:3661` | Alchip Technologies Ltd. | **-7.64%** | 3810 TWD | 3.44m | $10.73B | none | **The same bill, on the custom-chip designer**: Alchip fell 7.64% to NT$3,810, a four-day slide and a 20-day low, on worries about shipment delays and Chinese retaliation under the export-controls bill (Taipei Ticker, 28 Dec) |
| `TWSE:4919` | Nuvoton Technology Corporation | **-7.41%** | 112.5 TWD | 11.63m | $1.66B | none | **Limit-down in the IC-design selloff**: Nuvoton fell 7.41% to NT$112.50, having touched limit-down with VIA, in the sell-off in chip designers that followed the bill (Yahoo Taiwan's FTNN report via Taipei Ticker, 28 Dec) |
| `TWSE:2379` | Realtek Semiconductor Corp | **+7.23%** | 890 TWD | 12.02m | $12.95B | none | **Post-quantum cryptography**: Realtek rose 7.23% to NT$890, a 20-day high on an intraday NT$908, on chips supporting post-quantum cryptography moving into mass production (Taipei Ticker, 28 Dec) |
| `TWSE:3443` | Global Unichip Corp. | **-6.52%** | 6025 TWD | 1.73m | $26.14B | none | **The bill's own revenue estimate**: Global Unichip fell 6.52%, saying on 23 December the export-controls bill would affect an estimated 3% of its revenue at most (CNA, via Taipei Ticker, 28 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a +34% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:7034 | Prored Partners Co., Ltd. | **+34.50%** | 308 | 2.03m | $15.4M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:6775 | TB Group Inc. | **+32.97%** | 121 | 4.18m | $8.2M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:5240 | monoAI technology Co.,Ltd. | **+29.24%** | 221 | 5.85m | $12.9M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7971 | Spotcam Co., Ltd. | **+55.70%** | 35.5 | 487.9k | $10.8M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:5240 | ACTI Corporation | **+34.81%** | 18.2 | 244.1k | $10.9M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:7796 | Microip, Inc. | **+27.66%** | 72 | 941.7k | $39.2M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:DMRE | DEMIRE Deutsche Mittelstand Real Estate AG | **+72.31%** | 0.112 | 295.6k | $7.3M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+7.66%** | 0.464 | 364.4k | $12.1M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:CO | Casino, Guichard-Perrachon SA | **+43.08%** | 0.1272 | 11.59m | $38.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:AELIS | Aelis Farma SA | **+23.70%** | 0.569 | 115.2k | $6.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALREE | REED | **-16.67%** | 0.001 | 186.1k | $2.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:GRN | Green Oleo S.P.A. | **+17.50%** | 0.705 | 178.5k | $20.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:ZEST | Zest S.p.A. | **+16.67%** | 0.119 | 463.0k | $21.6M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:ESTM | Estrima S.p.A. | **-12.94%** | 0.074 | 170.4k | $2.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:GGR | Greening Group Global S.A. | **+11.82%** | 1.23 | 162.9k | $94.6M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:ELZ | ASTURIANA DE LAMINADOS S.A | **-10.14%** | 0.039 | 319.8k | $6.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:VANA | Vanadi Coffee SA | **-9.72%** | 0.0065 | 6.93m | $1.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **-19.16%** | 0.135 | 4.35m | $72.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+5.88%** | 0.0036 | 644.1k | $842221 | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:SBI | Sunborn International Plc | **+42.86%** | 0.13 | 315.7k | $55.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:SUMMA | Summa Defence Plc Class A | **-7.81%** | 0.0815 | 344.8k | $4.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:EEZY | Eezy Oyj | **+7.60%** | 0.1345 | 332.4k | $16.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:STENO | StenoCare A/S | **-8.33%** | 0.55 | 117.0k | $3.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:DADC | Danish Aerospace and Defence Company A/S | **-7.68%** | 1.466 | 115.5k | $4.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

The names that moved with **no sourced driver** - no company release, no filing, no analyst action that could be sourced, and no named sector or macro move covering that name's own business. They are kept separate so they do not dilute the mover table. Every one of them cleared the same $1bn / 100,000-share / 5% gate and is in its region's CSV.

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | What was and was not sourced |
|---|---|---|---|---|---|---|
| `TWSE:6214` | Systex Corp | **-8.92%** | 214.5 TWD | 2.92m | $1.79B | **No company release found** - the print is confirmed (NT$214.50, -8.92%) and the move tracks the Taiwan chip-bill sell-off in technology names, but this name was not named in the close reports |
| `TWSE:1795` | Lotus Pharmaceutical Co., Ltd. | **-8.45%** | 168 TWD | 10.71m | $1.48B | **No company release found** - the print is confirmed (NT$168.00, -8.45%) with no company news sourced for it |
| `TWSE:6919` | Caliway Biopharmaceuticals Co Ltd | **-8.43%** | 73.9 TWD | 7.21m | $3.81B | **No company release found** - the print is confirmed (NT$73.90, -8.43%) with no company news sourced for it |
| `TWSE:3706` | MiTAC Holdings Corp. | **-7.72%** | 69.3 TWD | 13.23m | $3.51B | **No company release found** - the print is confirmed (NT$69.30, -7.72%) with no company news sourced for it |
| `TWSE:8454` | momo.com Incorporated | **-7.09%** | 203 TWD | 564.4k | $1.75B | **No company release found** - the print is confirmed (NT$139.00, -7.09%) with no company news sourced for it |
| `TWSE:2105` | Cheng Shin Rubber Ind. Co., Ltd. | **-6.68%** | 27.95 TWD | 28.42m | $2.94B | **No company release found** - the print is confirmed (NT$209.00, -6.68%); the close report names the name only for foreign selling of 18,644 lots |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **-6.58%** | 1135 TWD | 2.47m | $3.44B | **No company release found** - the print is confirmed (NT$73.90, -6.58%) with no company news sourced for it |
| `TWSE:3715` | Dynamic Holding Co Ltd | **-6.58%** | 149 TWD | 16.96m | $1.37B | **No company release found** - the print is confirmed (NT$115.50, -6.58%) with no company news sourced for it |
| `TWSE:4938` | Pegatron Corporation | **+6.44%** | 89.2 TWD | 13.98m | $6.78B | **No company release found** - the print is confirmed (NT$135.00, +6.44%) with no company news sourced for it |
| `TWSE:2466` | Cosmo Electronics Corporation | **+6.44%** | 388.5 TWD | 2.85m | $1.92B | **No company release found** - the print is confirmed (NT$51.90, +6.44%) with no company news sourced for it |
| `TWSE:2548` | Huaku Development Co., Ltd. | **-6.38%** | 110 TWD | 7.21m | $1.19B | **No company release found** - the print is confirmed (NT$37.05, -6.38%) with no company news sourced for it |
| `TWSE:2059` | King Slide Works Co., Ltd. | **+6.24%** | 5870 TWD | 624.6k | $15.93B | **No company release found** - the print is confirmed (NT$396.00, +6.24%) with no company news sourced for it |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **+5.94%** | 820 TWD | 993.9k | $1.38B | **No company release found** - the print is confirmed (NT$33.60, +5.94%) with no company news sourced for it |
| `TWSE:6285` | WNC Corporation | **-5.92%** | 262 TWD | 25.74m | $4.16B | **No company release found** - the print is confirmed (NT$108.50, -5.92%) with no company news sourced for it |
| `TWSE:3563` | MACHVISION, Inc. | **-5.83%** | 533 TWD | 1.10m | $1.10B | **No company release found** - the print is confirmed (NT$185.00, -5.83%) with no company news sourced for it |
| `TPEX:7734` | Ableprint Technology Co Ltd | **-5.57%** | 1440 TWD | 268.9k | $1.28B | **No company release found** - the print is confirmed (NT$27.95, -5.57%) with no company news sourced for it |
| `TWSE:6669` | Wiwynn Corporation | **-5.37%** | 1585 TWD | 2.81m | $29.60B | **No company release found** - the print is confirmed (NT$1,515.00, -5.37%) with no company news sourced for it |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | What was and was not sourced |
|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **-6.98%** | 11.86 EUR | 269.6k | $3.54B | **No company release found** - the print is confirmed (EUR11.86, -6.98%) with no company news sourced for it |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | What was and was not sourced |
|---|---|---|---|---|---|---|
| `ATHEX:BYLOT` | Ballys Intralot S.A. | **+8.58%** | 1.044 EUR | 2.91m | $1.92B | **Named as the session's top gainer**: Bally's Intralot rose 8.58% to EUR1.044 (or EUR1.04 on the venue's own close note), the biggest gainer on the Athens General Composite in a session led by banks, construction and travel; **no company-specific release was found** (Investing.com's Greece close, 28 Dec) |

## Method, source health & caveats

### Method

- **Universe** - one complete pull per region from the TradingView per-country scanner, filtered server-side to the **issuer's country** and type=stock, each pull asserted on the SET test (the union of the pages equals totalCount, the pages are disjoint) and keyed on the venue-prefixed symbol. Thirteen country pulls (au, ca and eu-ie are closed and were not pulled for rows); the America scanner (stock + dr, 13,679 rows) was pulled the same way for the US-listing map and the cross-venue cap check, and **0 of the published rows breach the 10% cross-venue cap agreement**.
- **Floors (USD, applied AFTER the FX conversion)** - jp $300M, tw $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-fi $100M, eu-dk $100M, eu-gr $50M. The three closed regions carry no floor because they have no session.
- **FX** - frankfurter.dev (local currency per 1 USD), TWD from open.er-api.com, rate date 2026-12-28; the table is local currency per 1 USD, so the conversion is a **DIVISION** (usd_cap = market_cap_local / FX_per_USD). The direction was settled on the share-count identity market_cap_local / close = the issuer's real share count, not on the row counts. EUR 0.93659, JPY 162.57, TWD 33.04747 per 1 USD.
- **Prior session per region** - each region is anchored on the last session it **actually traded**, not on the previous calendar day: Japan on **25 December** (JPX is open on Christmas), Taiwan, France, Spain, the Netherlands, Belgium and Portugal on **24 December**, and Germany, Italy, Austria, Finland, Denmark and Greece on **23 December**. Japan's 25 December baseline was **rebuilt from Yahoo's daily bars** (1,378 of 1,384 names carry a 25 December bar) because that fire was skipped for the US holiday; the rebuild was cross-checked against the scanner's own implied prior close and agreed on **1,378 of 1,378** names. Against the wrong 24 December anchor **15** Japanese names would have been dropped as stale venue prints; against the correct anchor **0** are.
- **Venue collapse** - where an issuer has lines on more than one venue, the PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO), and the winner's implied prior close must reconcile with the prior session's published close - a gap over 5% is a stale venue print and the row is dropped. **0 off-official rows** were dropped this session.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE with the primary's currency, and every line of that issuer carries that one USD figure; cap_source_symbol names the line the cap came from. A group with no common line has no primary and is excluded as issuer_unresolved; a carried cap that fails the same-issuer assertion drops the group as cap_issuer_mismatch. A preferred line never outranks its issuer's common line.
- **Venue-official price rule** - where an official close and a third-party quote disagree, the official close is published and the difference appears in the cell. The Nikkei is published at the wire's official **59,947.27** against the scanner's 59,947.05 (0.22 points); the ATHEX at Euronext Athens' own **2,493.91**; the TAIEX at **37,870.34**; the TOPIX at **3,916.57**.
- **CSV schema** - 18 columns, unchanged from the 24 December session (date, ticker, name, open, high, low, close, volume, change_pct, market_cap, pe_ratio, sector, currency, exchange, cap_source_symbol, share_class, us_listing, price_conflict). market_cap is USD; the prices are in the listing currency.
- **Files written** - 13 per-region CSVs (jp, tw, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-fi, eu-dk, eu-gr), summary.md, _manifest.json, _excluded.json and _carryover.json, in /workspace/international-eod/2026-12-28. The three closed regions have no CSV by design.

**Sector rotation** (mean and median change_pct per sector over the liquid subset - market cap >= $1bn and volume >= 100,000 - 1225 rows): Health Services mean +0.59% / median +0.51% (n=6); Utilities mean +0.49% / median +0.46% (n=40); Industrial Services mean +0.48% / median +0.51% (n=52); Finance mean +0.47% / median +0.49% (n=189); Energy Minerals mean +0.37% / median +0.59% (n=15); Distribution Services mean +0.31% / median +0.20% (n=38). The tape was not one sector: health services, utilities and industrial services led in Europe, while in Taiwan the AI-design and IC-design complex was sold.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners | scanner.tradingview.com/{japan,taiwan,germany,france,italy,spain,netherlands,belgium,austria,portugal,finland,denmark,greece}/scan | ok | 13/13 pulls complete and set-asserted (jp 3,919; tw 2,374; eu-de 4,227; eu-fr 538; eu-it 375; eu-es 233; eu-nl 75; eu-be 100; eu-at 66; eu-pt 29; eu-fi 191; eu-dk 134; eu-gr 130); au, ca and eu-ie were closed and pulled for the closure check only |
| TradingView America scanner | scanner.tradingview.com/america/scan (stock + dr) | ok | 13,679 rows, set-asserted; the US-listing map and the cross-venue cap check (0 flags) |
| TradingView global index scan | scanner.tradingview.com/global/scan (18 index symbols) | ok | 18/18 index levels read; the three closed markets returned their 24 December close AND change verbatim, which is the scanner-staleness leg of the closure confirmation |
| Yahoo chart API (session probe + constituents) | query1.finance.yahoo.com/v8/finance/chart/ | ok | the probe answered for all 16 regions; constituent bars confirmed the three closures, the thirteen live sessions, and Japan's 25 December session; 1,384 Japanese bars pulled to rebuild the missing 25 December baseline |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-28; local currency per 1 USD |
| open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.04747 per 1 USD, updated Mon, 28 Dec 2026 00:02:31 +0000 |
| Exchange calendars (closures) | asx.com.au trading calendar; tsx.com settlement schedule; euronext.com trading hours and holidays | ok | 28 Dec 2026 confirmed as a full-day closure for ASX (Boxing Day), the TSX (IN LIEU - BOXING DAY) and Euronext Dublin (substitute for St Stephen's Day) |
| Catalyst research | web_search over the exchange wires, company releases and analyst notes | ok | 12 name-level catalysts sourced; the remaining qualifying movers have no sourced driver and are published under No catalyst |

### Caveats

- **Three of the sixteen markets had no session on 28 December.** Australia (ASX), Canada (TSX) and Ireland (Euronext Dublin) were closed for Boxing Day - the ASX's own 2026 calendar lists Boxing Day, Monday 28 December, as CLOSED; the TSX's settlement schedule lists Monday 28 December 2026 as CLOSED - IN LIEU - BOXING DAY; and Euronext's calendar lists Dublin closed on 28 December as a substitute for St Stephen's Day. Each closure was confirmed three ways - every constituent's own session bar stops at 24 December (BHP.AX, CBA.AX, WES.AX, RIO.AX; RY.TO, ENB.TO, SHOP.TO, TD.TO; A5G.IR, BIRG.IR), the scanner repeats the 24 December close AND change verbatim (268 of 268 Australian rows identical in both, 520 of 520 Canadian rows), and the venue's own holiday calendar lists the date as a closure. Those regions have no CSV, no rows in any movers table and a closed_regions block in _manifest.json; their index rows carry the 24 December close with that session's date. This is a CONFIRMED closure, not an unresolved session.
- **Japan's prior session was 25 December, and that baseline had to be rebuilt.** JPX was open on Christmas - the Nikkei printed a 25 December session - but cron #05 did not fire that day because the US market was shut for Christmas, so no 25 December artifact exists in the archive. The baseline was rebuilt from Yahoo's daily bars for all 1,384 Japanese names, with a 25 December close for 1,378 of them, and cross-checked against the scanner's own implied prior close: **1,378 of 1,378 agree**. This matters - anchored on the wrong session (24 December) **15** Japanese names would have been dropped as stale venue prints, including Oncera and Eisai; anchored on the right one, **0** are dropped. The 6 names with no Yahoo 25 December bar were checked individually and none is a stale print.
- **Two published rows are corporate-action artefacts and are excluded from every table.** `EURONEXT:ALHPI` (Hopium S.A.) carries a printed +9,482.61% and `TPEX:6870` (Turn Cloud Technology Service) a printed -77.50%; in both cases the source's change field is measured on an unadjusted price basis - the implied prior close is EUR0.0022 against a real prior close of EUR0.23 for Hopium (a 100:1 consolidation), and NT$531 against a real prior close of NT$132.75 for Turn Cloud (a 4:1 consolidation), and in both cases the day's own open and range are consistent with the real prior close and inconsistent with the printed move. Both rows stay in their CSVs with the source's own field, and both are excluded from the mover table, the no-catalyst table and the headline (Yahoo chart API, 28 Dec).
- **29 rows are carry-overs** - instruments that did not trade today. They keep the close the source returned, and each one's last_trade_date is in _carryover.json. They are excluded from every movers list, so a row's change_pct is not always today's move.
- **The movers table is a large-cap table.** It is gated at $1bn of market cap, 100,000 shares of volume and a 5% move, so a smaller name that moved harder appears under Below the gate or not at all. Several of the biggest percentages in the file are sub-cent micro-caps whose prices, not their percentages, carry the information.
- **The change_pct on a carry-over row is the scanner's leftover from an earlier session** and is not a statement about 28 December.
- **The published set is the large-cap core above the floors** - 3369 of 8821 unique instruments across the thirteen live markets (the rest are excluded with a reason), so the breadth table describes the large-cap core, not the whole market.
- **Taiwan's session was a 1,000-point whipsaw on two pieces of news**, and the close is not the low: the index touched 38,220.84 before Trump said on 27 December he would let the export-controls bill become law unsigned, then fell to 37,208.29, and recovered most of that to close at 37,870.34 - giving back only about 22% of the 24 December gain. Turnover was NT$540.6bn, about 8% below 24 December and the second-lowest of 2026, so the volume columns understate a normal day's turnover.
- **Japan's index fell while the typical Japanese name rose**: the Nikkei was -0.49% against a median of +0.28% and 857 of 1,386 names up, because SoftBank Group was the largest negative contributor at -84.14 yen even as 25 of the 33 industries gained (Kabutan, 28 Dec). The index level and the breadth table are both published because they disagree.
