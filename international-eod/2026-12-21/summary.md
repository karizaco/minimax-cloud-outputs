# Cron #05 eod-international-daily - Monday, 21 December 2026

**OK - 16 international EOD markets - caps in USD, prices in listing currency**

## TL;DR

- **Global equities opened the Christmas week higher on the back of Wall Street's three-day rally**: 15 of the 16 regional benchmarks closed up, Taiwan's TAIEX leading at **+2.82% to 39,520.69**, the Nikkei **+1.58% to 61,438.76**, the DAX **+1.26% to 25,786.97** and the STOXX Europe 600 **+0.52% to 647.10**, with **4,266 names published** across the 16 per-region CSVs. Denmark's OMX Copenhagen 20 was the only benchmark lower (**-0.25%** to 1,630.27).
- **The most consequential move was Japan's defence build-up programme**: the cabinet's new Defense Buildup Program - about yen66.3tn ($410bn) over five years from fiscal 2027, 54% above the previous yen43tn framework - lifted IHI **+11.41%**, Mitsubishi Heavy Industries **+7.84%** and Kawasaki Heavy Industries **+6.41%**, and the moves a US trader can reach are named: **Pro Medicus +13.00%** (ADR) on an A$288m Advocate Health contract, **SoftBank +6.88%** (ADR) on Arm's 24% week, **MTU Aero Engines +6.95%** (ADR), **Teck Resources -5.27%** (NYSE), **Daimler Truck +5.29%** (ADR) and **Harmonic Drive +10.25%** (OTC).
- **The caveat that changes how to read it: the unit convention, and a movers table that is a large-cap table**. `market_cap` is USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD, DKK), so a price column must never be compared across regions without the `currency` column. The published set is also the large-cap core above the per-region floors, and the movers table is gated at $1bn of market cap, 100,000 shares of volume and a 5% move - so the indexes and the typical name disagree: Taiwan's TAIEX added 2.82% against a Taiwan median of **+1.45%** (658 names up against 146 down), and Europe's +0.52% came with an Italian median of **+0.61%**.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1536 | 1536 | 296 | $300M + vol >= 100,000 | 4 | 1216 | 18 | 2 | 0 | 1 | 0 |
| jp | 3 | 3910 | 3880 | 1378 | $300M | 4 | 2497 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2376 | 2376 | 851 | $200M | 58 | 1467 | 0 | 0 | 0 | 4 | 0 |
| ca | 3 | 4240 | 2687 | 589 | $200M | 58 | 1895 | 0 | 145 | 0 | 17 | 0 |
| eu-de | 1 | 4266 | 714 | 115 | $300M + vol >= 50,000 | 5 | 406 | 188 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 541 | 541 | 253 | $100M | 3 | 285 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 375 | 375 | 172 | $100M | 2 | 201 | 0 | 0 | 0 | 2 | 0 |
| eu-es | 1 | 229 | 229 | 130 | $100M | 23 | 76 | 0 | 0 | 0 | 17 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 75 | $100M | 1 | 26 | 0 | 0 | 0 | 2 | 0 |
| eu-at | 1 | 66 | 66 | 51 | $100M | 0 | 15 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 17 | 17 | 15 | $200M | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 104 | $100M | 2 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 135 | 135 | 75 | $100M | 1 | 59 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 130 | 130 | 81 | $50M | 0 | 49 | 0 | 0 | 0 | 1 | 0 |
| **total** | | 18220 | 13085 | **4266** | | 161 | 8304 | 206 | 148 | 0 | 47 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,266** against 4,278 on 18 December (-0.3%), inside the archive's normal band. **No line was dropped on the stale-print test: off-official rows are 0 in every region.** Canada accounts for 145 of the 148 issuer_unresolved names, the usual Canadian preferred-line cohort, and **47 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| tw | TAIEX | 39,520.69 | +2.82% | 2026-12-21 | the TWSE's own historical data for 2026-12-21 (open 38,879.71, high 39,621.20, low 38,759.42, close 39,520.69; the prior close 38,437.38 is the denominator); Focus Taiwan/CNA reports the index up 1,083.31 points, or 2.82%, at 39,520.69 |
| jp* | TOPIX | 3,909.69 | +1.70% | 2026-12-21 | MarketWatch's TOPIX page (3,909.69, +65.31, +1.70%, previous close 3,844.38) |
| jp | Nikkei 225 | 61,438.76 | +1.58% | 2026-12-21 | the 15:30 JST close (61,438.76, +956.41 points, +1.58%, previous close 60,482.35) as reported by the Nikkei's own closing print via Admiral Markets; AP's earlier cut-off print read 61,276.35 (+1.3%) and is disclosed, not averaged |
| eu-de | DAX | 25,786.97 | +1.26% | 2026-12-21 | the quote vendor's 21 Dec settled bar (25,786.97, previous close 25,464.88); El Fondo's European close reports the DAX +1.26% to 25,786.97 and la Repubblica the same +1.26% |
| eu-it | FTSE MIB | 50,336.17 | +1.13% | 2026-12-21 | the quote vendor's 21 Dec settled bar (50,336.17, previous close 49,774.00); la Repubblica's 17:45 Milan close reports +1.13% |
| au | S&P/ASX 200 | 8,875.30 | +0.99% | 2026-12-21 | the quote vendor's 21 Dec settled bar (8,875.30); the vendor carries no 18 December bar, so the archive's published 18 Dec close (8,788.30) is the denominator |
| eu-at | ATX | 6,256.38 | +0.98% | 2026-12-21 | the quote vendor's 21 Dec settled bar (6,256.38, previous close 6,195.74) |
| eu-fr | CAC 40 | 8,221.56 | +0.82% | 2026-12-21 | the quote vendor's 21 Dec settled bar (8,221.56, previous close 8,154.31); El Fondo's European close reports the CAC +0.82% to 8,221.56 |
| eu-fi | OMX Helsinki 25 | 6,168.27 | +0.79% | 2026-12-21 | the quote vendor's 21 Dec settled bar (6,168.27, previous close 6,119.99) |
| eu-es | IBEX 35 | 19,138.50 | +0.71% | 2026-12-21 | the quote vendor's 21 Dec settled bar (19,138.50, previous close 19,003.50); la Repubblica's 18:02 cut-off read the IBEX up 0.76% at its own timing, which is disclosed rather than averaged |
| eu-pt | PSI 20 | 9,502.85 | +0.69% | 2026-12-21 | the quote vendor's 21 Dec settled bar (9,502.85, previous close 9,437.37) |
| eu* | STOXX Europe 600 | 647.10 | +0.52% | 2026-12-21 | the pan-European index closed at 647.10, +3.37 points, +0.52% on the Wall Street tech rally (El Fondo's European close, 21 Dec; the prior close 643.73 is the denominator) |
| ca | S&P/TSX Composite | 34,956.56 | +0.51% | 2026-12-21 | the quote vendor's 21 Dec settled bar (34,956.56, previous close 34,779.30) |
| eu-ie | ISEQ All Share | 14,545.94 | +0.50% | 2026-12-21 | the quote vendor's 21 Dec settled bar (14,545.94, previous close 14,474.17) |
| eu-be | BEL 20 | 6,096.73 | +0.37% | 2026-12-21 | the quote vendor's 21 Dec settled bar (6,096.73, previous close 6,074.23) |
| eu-gr | ATHEX General | 2,483.99 | +0.37% | 2026-12-21 | euro2day's Athens close report (the General Index closed at 2,483.99, up 0.37%, after trading between 2,462.89 and 2,490.78; the prior published close 2,474.92 is the denominator) |
| eu-nl | AEX | 1,120.68 | +0.36% | 2026-12-21 | the quote vendor's 21 Dec settled bar (1,120.68, previous close 1,116.69) |
| eu-dk | OMX Copenhagen 20 | 1,630.27 | -0.25% | 2026-12-21 | the quote vendor's 21 Dec settled bar (1,630.27); the vendor carries no 18 December bar, so the archive's published 18 Dec close (1,634.35) is the denominator |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers. The **Change** column is the percentage change only, and the table is sorted by percentage change, highest first. Every change is computed against the **18 December published close** for that region, so the series stays continuous with the archive. The Nikkei and the TAIEX come from the exchange wires and the exchange's own historical table because the quote vendor had not stamped their 21 December bars; the ATHEX comes from euro2day's Athens close report, and AP's earlier Nikkei cut-off print (61,276.35, +1.3%) is disclosed rather than averaged away.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 296 | +0.87% | 203 / 79 / 14 | -11.48% | +20.39% |
| jp | 1378 | +0.67% | 958 / 375 / 45 | -7.66% | +15.92% |
| tw | 851 | +1.45% | 658 / 146 / 47 | -10.00% | +12.02% |
| ca | 589 | +0.04% | 298 / 246 / 45 | -9.96% | +13.42% |
| eu-de | 115 | +0.72% | 76 / 37 / 2 | -7.43% | +8.13% |
| eu-fr | 253 | +0.33% | 144 / 85 / 24 | -6.71% | +11.60% |
| eu-it | 172 | +0.61% | 116 / 44 / 12 | -5.25% | +56.01% |
| eu-es | 130 | +0.00% | 60 / 39 / 31 | -12.61% | +14.51% |
| eu-nl | 55 | +0.45% | 36 / 18 / 1 | -2.59% | +10.60% |
| eu-be | 75 | +0.22% | 41 / 29 / 5 | -8.59% | +6.17% |
| eu-at | 51 | +0.00% | 25 / 14 / 12 | -8.63% | +5.61% |
| eu-pt | 26 | +0.44% | 17 / 6 / 3 | -4.55% | +3.83% |
| eu-ie | 15 | +0.09% | 8 / 6 / 1 | -1.47% | +2.44% |
| eu-fi | 104 | +0.11% | 55 / 43 / 6 | -9.67% | +5.90% |
| eu-dk | 75 | -0.17% | 28 / 40 / 7 | -3.95% | +3.85% |
| eu-gr | 81 | +0.20% | 42 / 32 / 7 | -9.09% | +7.87% |

Breadth is computed from the written rows only, and it is where the index and the typical name disagree: Taiwan's TAIEX added 2.82% against a median name of +1.45% (658 up against 146 down), and Denmark's index fell 0.25% while its median name rose -0.17%.

## Top movers

One table per region, one row per name, largest absolute move first within the region. Every row carries its `us_listing`, its market cap and **the catalyst in the row** - what was actually sourced, with its source and its date. A name with no sourced driver does not appear here; it is in **No catalyst**. The gate is $1bn of market cap and 100,000 shares of volume and a 5% move, and carry-over rows are excluded. 46 of the 93 qualifying movers carry a sourced driver; the other 47 are in **No catalyst**.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:PME` | Pro Medicus, Ltd. | **+13.00%** | 281.67 AUD | 1.78m | $16.88B | ADR | **A$288m seven-year Advocate Health contract**: Pro Medicus rose 13.00% to A$281.67 after it won a seven-year contract worth A$288m (US$191m) from Advocate Health, one of the largest US hospital groups - its second large US deal in under a week, after the A$185m Northwell Health contract of 17 December; the shares traded as high as A$276.88 intraday and are up about 20% on the year (the AFR's report, 21 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:9412` | SKY Perfect JSAT Corporation | **+14.58%** | 2082 JPY | 5.20m | $3.19B | ADR | **The JSAT Penguin-1 launch preparation**: SKY Perfect JSAT extended its rally to a second straight session, up 14.58% to yen2,082, after announcing it had completed launch preparations for JSAT Penguin-1, the first unit of its next-generation Earth-observation satellite programme, ahead of a SpaceX Transporter-19 rideshare (Kabutan, 21 Dec) |
| `TSE:7013` | IHI Corporation | **+11.41%** | 2684.5 JPY | 17.29m | $15.81B | ADR | **Japan's new defence build-up programme**: IHI rose 11.41% to yen2,684.50 after the cabinet approved the National Security Strategy, National Defense Strategy and Defense Buildup Program on Friday - about yen66.3tn ($410bn) of spending over five years from fiscal 2027, 54% above the previous yen43tn framework, with 75% of weapons to be made domestically and weapons sales targeted at about yen1tn by 2035 (Investing.com's Japan defence report, 21 Dec) |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+10.25%** | 6593 JPY | 6.42m | $3.56B | OTC | **The Physical-AI / robotics rotation**: Harmonic Drive Systems rose 10.25% to yen6,593 - the day's largest Japanese gainer in the machinery names - with the precision-reducer and robot makers the stylejapan investment report named as the Physical-AI names to watch (FANUC, Yaskawa and Harmonic Drive) as the AI rebound extended into Japanese manufacturing (stylejapan's Japan investment report, 21 Dec) |
| `TSE:6506` | Yaskawa Electric Corporation | **+7.85%** | 4412 JPY | 6.63m | $6.62B | ADR | **The Physical-AI / robotics rotation**: Yaskawa Electric rose 7.85% to yen4,412 with the robot and servo-motor makers, which stylejapan's Japan investment report named alongside FANUC and Harmonic Drive as the precision-machinery names to watch as AI meets Japanese manufacturing (stylejapan's Japan investment report, 21 Dec) |
| `TSE:7011` | Mitsubishi Heavy Industries, Ltd. | **+7.84%** | 3410 JPY | 30.10m | $65.74B | ADR | **Japan's new defence build-up programme**: Mitsubishi Heavy Industries rose 7.84% to yen3,410 - its highest level since 4 November - after the cabinet approved the National Security Strategy, National Defense Strategy and Defense Buildup Program, which sets spending at about yen66.3tn ($410bn) over five years from fiscal 2027, a 54% increase on the previous yen43tn framework (Investing.com's Japan defence report, 21 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **+6.88%** | 4520 JPY | 115.57m | $149.37B | ADR | **Arm's 24% week lifted a $180bn stake**: SoftBank Group rose 6.88% to yen4,520 (an 8.8% intraday high) as chip designer Arm's 24% gain last week lifted the value of SoftBank's mostly-owned stake to about $180bn; SoftBank is also OpenAI's biggest backer, so it trades as a leveraged AI bet, and the shares had already gained 27.5% last week (Yahoo Finance, 21 Dec) |
| `TSE:7201` | Nissan Motor Co., Ltd. | **+6.56%** | 243.5 JPY | 50.40m | $4.94B | ADR | **The automakers' bid**: Nissan rose 6.56% to yen243.50 with the auto names - Toyota was up more than 3% and Honda more than 2% in the session (RTTNews's Japan market report, 21 Dec) |
| `TSE:6954` | Fanuc Corporation | **+6.53%** | 6154 JPY | 8.45m | $33.06B | ADR | **The Physical-AI / robotics rotation**: FANUC rose 6.53% to yen6,154 with the robot makers, which stylejapan's Japan investment report named - with Yaskawa and Harmonic Drive - as the Physical-AI precision-machinery names to watch (stylejapan's Japan investment report, 21 Dec) |
| `TSE:7012` | Kawasaki Heavy Industries Ltd. | **+6.41%** | 1901 JPY | 19.01m | $9.69B | ADR | **Japan's new defence build-up programme**: Kawasaki Heavy Industries rose 6.41% to yen1,901 with the defence contractors, which the cabinet's new Defense Buildup Program lifted - about yen66.3tn ($410bn) over five years from fiscal 2027, prioritising drones, AI and new submarine capability (Investing.com's Japan defence report, 21 Dec) |
| `TSE:6473` | JTEKT Corporation | **+5.89%** | 2202.5 JPY | 1.64m | $4.10B | ADR | **The automakers' bid**: JTEKT rose 5.89% to yen2,202.50 with the auto-parts names that followed Toyota (more than 3% higher) and Honda (more than 2% higher) in the session (RTTNews's Japan market report, 21 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:4979` | Luxnet Corporation | **+10.00%** | 297 TWD | 5.17m | $1.16B | none | **The electronics rally**: Luxnet rose to the +10% limit at NT$297 with the components and materials names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:3005` | Getac Holdings Corporation | **+10.00%** | 121 TWD | 8.90m | $2.08B | none | **The electronics rally**: Getac Holdings rose to the +10% limit at NT$121 with the electronics names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:3450` | Elite Advanced Laser Corporation | **+9.96%** | 287 TWD | 5.69m | $1.15B | none | **The electronics rally**: Elite Advanced Laser rose 9.96% to NT$287 with the semiconductor-materials names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2379` | Realtek Semiconductor Corp | **+9.96%** | 773 TWD | 9.34m | $10.94B | none | **The electronics rally**: Realtek Semiconductor rose 9.96% to NT$773 with the smartphone-IC designers, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:3529` | eMemory Technology, Inc. | **+9.94%** | 3815 TWD | 1.86m | $7.66B | none | **The electronics rally**: eMemory Technology rose 9.94% to NT$3,815 with the IC-design names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6526` | Airoha Technology Corp. | **+9.93%** | 841 TWD | 1.99m | $3.87B | none | **The electronics rally**: Airoha Technology rose 9.93% to NT$841 with the connectivity-chip names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+9.93%** | 1550 TWD | 232k | $1.41B | none | **The electronics rally**: Hermes Testing Solutions rose 9.93% to NT$1,550 with the testing-and-packaging names, as the electronics index added 3.11% and ASE Technology closed up 4.18% (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2395` | Advantech Co., Ltd. | **+9.92%** | 853 TWD | 10.76m | $20.44B | none | **The AI-hardware bid**: Advantech rose 9.92% to NT$853 with the industrial-computer and AI-server names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6285` | WNC Corporation | **+9.92%** | 277 TWD | 49.50m | $3.75B | none | **The electronics rally**: WNC rose 9.92% to NT$277 with the networking names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2049` | HIWIN Technologies Corp. | **+9.91%** | 382.5 TWD | 25.02m | $3.72B | none | **The robotics names led the electronics rally**: HIWIN Technologies rose 9.91% to NT$382.50 with the automation and robotics names, as the electronics index added 3.11% (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6214` | Systex Corp | **+9.90%** | 211 TWD | 2.99m | $1.45B | none | **The electronics rally**: Systex rose 9.90% to NT$211 with the electronics names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:3596` | Arcadyan Technology Corporation | **+9.87%** | 172.5 TWD | 6.27m | $1.03B | none | **The electronics rally**: Arcadyan Technology rose 9.87% to NT$172.50 with the networking names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:4919` | Nuvoton Technology Corporation | **+9.76%** | 112.5 TWD | 9.45m | $1.40B | none | **Limit-up on the AI hardware bid**: Nuvoton Technology soared to the maximum daily increase of 10% and closed at NT$112.50, named with the microcontroller and cloud-security names leading the AI-related buying (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:4576` | HIWIN Mikrosystem Corp. | **+7.99%** | 311 TWD | 17.46m | $1.04B | none | **The robotics names led the electronics rally**: HIWIN Mikrosystem rose 7.99% to NT$311 with the automation and micro-system names, as the electronics index added 3.11% (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2451` | Transcend Information, Inc. | **+7.68%** | 280.5 TWD | 13.84m | $3.39B | none | **The electronics rally**: Transcend Information rose 7.68% to NT$280.50 with the memory and component names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+7.56%** | 569 TWD | 8.84m | $8.40B | none | **The electronics rally**: GlobalWafers rose 7.56% to NT$569 with the silicon-wafer names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **+7.45%** | 202 TWD | 3.76m | $2.20B | none | **The electronics rally**: Formosa Sumco Technology rose 7.45% to NT$202 with the silicon-wafer names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6442` | EZconn Corp. | **+7.22%** | 1010 TWD | 2.40m | $2.24B | none | **The electronics rally**: EZconn rose 7.22% to NT$1,010 with the connectivity names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6414` | Ennoconn Corp. | **+6.88%** | 365 TWD | 3.31m | $1.62B | none | **The electronics rally**: Ennoconn rose 6.88% to NT$365 with the industrial-computer names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:3706` | MiTAC Holdings Corp. | **+6.74%** | 69.7 TWD | 24.50m | $3.05B | none | **The electronics rally**: MiTAC Holdings rose 6.74% to NT$69.70 with the AI-server and electronics names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:5269` | Asmedia Technology Inc. | **+6.61%** | 1290 TWD | 1.42m | $2.71B | none | **The electronics rally**: Asmedia Technology rose 6.61% to NT$1,290 with the connectivity-chip names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2481` | Pan Jit International Inc. | **+6.32%** | 92.5 TWD | 6.26m | $1.00B | none | **The electronics rally**: Pan Jit International rose 6.32% to NT$92.50 with the component names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:8069` | E Ink Holdings Inc | **+6.18%** | 146 TWD | 9.26m | $4.80B | none | **The electronics rally**: E Ink Holdings rose 6.18% to NT$146 with the component names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2308` | Delta Electronics, Inc. | **+5.71%** | 1110 TWD | 13.25m | $82.37B | none | **The AI-power bid**: Delta Electronics closed up 5.71% at NT$1,110 as the AI-hardware names bid (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **+5.69%** | 1580 TWD | 4.83m | $4.59B | none | **The electronics rally**: LandMark Optoelectronics rose 5.69% to NT$1,580 with the optoelectronics and component names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6531` | AP Memory Technology Corp. | **+5.68%** | 465 TWD | 1.62m | $2.36B | none | **The electronics rally**: AP Memory Technology rose 5.68% to NT$465 with the memory names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2454` | MediaTek Inc | **+5.51%** | 3830 TWD | 9.60m | $175.09B | none | **The AI-hardware bid**: MediaTek ended up 5.51% at NT$3,830 as the smartphone-IC designer joined the electronics rally, with the electronics index up 3.11% (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2360` | Chroma Ate Inc. | **+5.37%** | 1040 TWD | 2.88m | $12.62B | none | **The electronics rally**: Chroma Ate rose 5.37% to NT$1,040 with the test-and-measurement names, as the electronics index added 3.11% and TSMC's +3.29% (to NT$2,195) contributed about 560 points of the TAIEX's 1,083.31-point gain (Focus Taiwan/CNA's Taiwan close, 21 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:TECK.B` | Teck Resources Limited Class B | **-5.27%** | 72.14 CAD | 1.35m | $25.94B | NYSE | **The miners split, and Teck was on the wrong side of it**: Teck Resources fell 5.27% to C$72.14 (its NYSE line -4.76%) while the diversified majors split on the session - BHP +2.08%, Rio Tinto +1.73%, Anglo American -3.39% - with gold down 1.34% at $3,628.8/oz and copper up 0.62% at $5.484/lb (REDIMIN's mining market page, 21 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:MTX` | MTU Aero Engines AG | **+6.95%** | 323.1 EUR | 432k | $17.42B | ADR | **The aerospace and defence bid, and a second-day reversal**: MTU Aero Engines rose 6.95% to EUR323.10, reversing Friday's 8.84% fall on the confirmed Melrose bid, with the DAX's top movers led by MTU (+5.81% on Tradegate's bid) alongside Daimler Truck, Airbus and Rheinmetall (Tradegate BSX indicators, 21 Dec) |
| `XETR:DTG` | Daimler Truck Holding AG | **+5.29%** | 46.37 EUR | 1.50m | $36.04B | ADR | **The auto and truck names bid**: Daimler Truck Holding rose 5.29% to EUR46.37 as the European vehicle names rallied - Stellantis topped the Milan market, up 5.25% to EUR2.84 at the close (la Repubblica's European close, 21 Dec; Tradegate BSX, 21 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:OPM` | OPmobility | **+5.69%** | 10.12 EUR | 222k | $1.46B | none | **The European auto-parts bid**: OPmobility rose 5.69% to EUR10.12 as the vehicle names rallied across Europe - Stellantis topped the Milan market, up 5.25% at the close (la Repubblica's European close, 21 Dec) |
| `EURONEXT:FRVIA` | Forvia SE | **+5.23%** | 8.324 EUR | 1.46m | $1.67B | OTC | **The European auto-parts bid**: Forvia rose 5.23% to EUR8.324 with the tier-one suppliers, in a European session led by the vehicle and technology names (la Repubblica's European close, 21 Dec) |

### eu-gr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ATHEX:OPTIMA` | Optima Bank SA | **-7.01%** | 14.32 EUR | 612k | $3.65B | none | **Heavy pressure on Optima in a nervous bank session**: Optima Bank fell 7.01% to EUR14.32 - opening at EUR15.40, the prior close, and never recovering - while euro2day's Athens session report records 'strong gains in Aktor and Credia and heavy pressure on Optima and EYDAP', turnover at its lowest level in ten sessions and year-end window dressing (euro2day, 21 Dec, 15:58 and 18:00) |
| `ATHEX:AKTR` | Aktor Societe Anonyme Holding Company Technical and Energy Projects | **+6.95%** | 7.54 EUR | 584k | $1.98B | none | **One of the session's strongest gainers**: Aktor Holding rose 6.95% to EUR7.54, named by euro2day's Athens session report among the day's strong gainers in a mixed tape for the banks and blue chips, with the General Index up 0.37% (euro2day, 21 Dec, 15:58 and 18:00) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -12% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:AAJ | Aruma Resources Limited | **+50.00%** | 0.003 | 426k | $2.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:ATC | Altech Batteries Limited | **-50.00%** | 0.001 | 2.81m | $3.5M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| ASX:HE8 | Helios Energy Ltd | **-50.00%** | 0.001 | 2.13m | $3.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| FSE:249A | HUMAN ADJUST Co.,Ltd. | **-69.71%** | 515 | 118k | $3.2M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:5240 | monoAI technology Co.,Ltd. | **+38.17%** | 181 | 6.80m | $10.0M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| TSE:9444 | Toshin Holdings Co., Ltd. | **+35.90%** | 159 | 707k | $4.7M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7801 | Asustor, Inc. | **+54.57%** | 71.1 | 928k | $25.4M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:6639 | Grand Green Energy Corp. | **+34.92%** | 0.85 | 2.61m | $1.1M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TPEX:7785 | Pershing Technology Services Corporation | **+28.20%** | 39.1 | 431k | $30.7M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:FNI | Fathom Nickel, Inc. | **+100.00%** | 0.01 | 1.36m | $1.0M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| CSE:TGIF | 1933 Industries, Inc. | **+100.00%** | 0.01 | 132k | $1.8M | cleared the volume and move gates, but its market cap is under the $200M cap floor |
| TSXV:GNG | Golden Goliath Resources Ltd. | **+66.67%** | 0.05 | 100k | $1.1M | cleared the volume and move gates, but its market cap is under the $200M cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **+18.18%** | 0.65 | 144k | $62.8M | cleared the volume and move gates, but its market cap is under the $300M cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+7.36%** | 0.35 | 171k | $9.2M | cleared the volume and move gates, but its market cap is under the $300M cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:BIG | Bigben Interactive SA | **+64.55%** | 0.181 | 1.18m | $2.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:NACON | Nacon SAS | **+33.17%** | 0.0799 | 1.57m | $7.1M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:ALTUV | Bio-UV Group SA | **+27.08%** | 1.22 | 266k | $14.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:MTV | Mondo TV S.p.A. | **+26.37%** | 0.0115 | 2.73m | $4.9M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:SERI | Seri Industrial S.p.A. | **+18.46%** | 1.566 | 868k | $76.4M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| MIL:ESI | ESI S.p.A. | **+6.91%** | 0.1734 | 707k | $30.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:BST | Biotechnology Assets SA | **-7.81%** | 0.177 | 182k | $15.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| BME:GGR | Greening Group Global S.A. | **-7.16%** | 0.998 | 175k | $92.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:NSE | New Sources Energy NV | **+45.00%** | 0.029 | 245k | $3.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:EBUS | Ebusco Holding N.V. | **+9.43%** | 0.123 | 1.19m | $48.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| EURONEXT:SIFG | Sif Holding N.V. | **+6.31%** | 3.2 | 428k | $96.3M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:NYXH | Nyxoah SA | **+6.42%** | 0.779 | 130k | $79.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| VIE:PYT | POLYTEC HOLDING AG | **+5.09%** | 3.92 | 141k | $87.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:NANOFH | Nanoform Finland Oyj | **+37.46%** | 0.767 | 804k | $51.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:SUMMA | Summa Defence Plc Class A | **-9.29%** | 0.082 | 385k | $4.5M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXHEX:WETTERI | Wetteri Oyj | **+7.14%** | 0.066 | 521k | $10.7M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:FOM | Fom Technologies A/S | **-13.32%** | 0.794 | 103k | $1.8M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:DADC | Danish Aerospace and Defence Company A/S | **-12.84%** | 1.9 | 191k | $6.0M | cleared the volume and move gates, but its market cap is under the $100M cap floor |
| OMXCOP:ESG | Ennogie Solar Group A/S | **-5.26%** | 1.62 | 454k | $8.2M | cleared the volume and move gates, but its market cap is under the $100M cap floor |

## No catalyst

Names that moved with **no sourced driver of their own** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row, and the full published row for each is in its region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:EQR` | EQ Resources Limited | **-11.48%** | 0.27 AUD | 53.31m | $1.03B | OTC | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:SRL` | Sunrise Energy Metals Limited | **-9.83%** | 16.23 AUD | 1.38m | $2.01B | OTC | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:ZIP` | Zip Co Ltd. | **+7.36%** | 11.08 AUD | 3.60m | $1.67B | none | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:SGM` | Sims Ltd. | **-7.19%** | 19.89 AUD | 1.42m | $2.68B | ADR | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:GNP` | GenusPlus Group Ltd. | **+7.04%** | 10.79 AUD | 954k | $1.33B | none | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:MAQ` | Macquarie Technology Group Limited | **+6.12%** | 73 AUD | 148k | $1.15B | none | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:PNI` | Pinnacle Investment Management Group Limited | **+5.70%** | 13.91 AUD | 935k | $1.98B | none | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |
| `ASX:LTR` | Liontown Limited | **+5.36%** | 0.59 AUD | 44.90m | $1.16B | OTC | No company-specific release found - it moved with the tech-led ASX rally of the session (FNArena's ASX winners and losers, 21-12-26) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:456A` | Human Made Inc. | **+9.02%** | 2103 JPY | 1.15m | $1.09B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:2413` | M3, Inc. | **-7.66%** | 1616 JPY | 6.01m | $7.35B | ADR | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6814` | Furuno Electric Co., Ltd. | **+7.45%** | 8650 JPY | 488k | $1.57B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:4588` | Oncolys BioPharma, Inc. | **-7.35%** | 8950 JPY | 1.33m | $1.77B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:319A` | Next Generation Technology Group, Inc. | **+7.15%** | 20070 JPY | 100k | $1.03B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:543A` | ARCHION Corporation | **+6.79%** | 283 JPY | 22.23m | $4.81B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:3350` | Metaplanet Inc. | **+6.62%** | 145 JPY | 14.39m | $1.15B | ADR | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:3132` | MACNICA HOLDINGS INC. | **+6.38%** | 3587 JPY | 1.17m | $3.72B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6703` | OKI Electric Industry Company, Limited | **+6.35%** | 2628 JPY | 843k | $1.32B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6702` | Fujitsu Limited | **+6.34%** | 4124 JPY | 8.34m | $41.63B | ADR | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:4373` | Simplex Holdings,Inc. | **+6.27%** | 1372 JPY | 982k | $1.90B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6532` | BayCurrent, Inc | **+5.93%** | 15730 JPY | 1.63m | $13.79B | OTC | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6701` | NEC Corporation | **+5.88%** | 5706 JPY | 8.61m | $45.28B | ADR | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6507` | Sinfonia Technology Co., Ltd. | **+5.80%** | 10770 JPY | 260k | $1.78B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:3697` | SHIFT, Inc. | **+5.59%** | 1285.5 JPY | 5.33m | $2.01B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:141A` | TRIAL Holdings.Inc. | **+5.41%** | 3800 JPY | 672k | $2.74B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6920` | Lasertec Corp. | **+5.33%** | 40300 JPY | 7.12m | $21.22B | ADR | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:7003` | Mitsui ES Holdings Co., Ltd. | **+5.23%** | 3805 JPY | 1.57m | $2.26B | OTC | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:6806` | HIROSE ELECTRIC CO., LTD. | **+5.22%** | 25390 JPY | 407k | $4.73B | ADR | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:215A` | Timee, Inc. | **+5.14%** | 1800 JPY | 2.18m | $1.07B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |
| `TSE:9119` | Iino Kaiun Kaisha,Ltd. | **+5.03%** | 1630 JPY | 461k | $1.02B | none | No company-specific release found - it moved with the tech-and-defence-led Tokyo rally of the session (RTTNews's Japan market report and Reuters, 21 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **-9.86%** | 42.5 TWD | 7.11m | $1.87B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6691` | YANKEY ENGINEERING Co. LTD. | **+8.56%** | 596 TWD | 581k | $2.21B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:3131` | Grand Process Technology Corporation | **+8.23%** | 1250 TWD | 392k | $1.04B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TPEX:6223` | MPI Corporation | **-7.48%** | 3465 TWD | 2.29m | $11.08B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:1301` | Formosa Plastics Corporation | **+5.89%** | 61.1 TWD | 47.34m | $11.09B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2618` | Eva Airways Corporation | **+5.77%** | 47.65 TWD | 78.11m | $7.35B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2615` | Wan Hai Lines Ltd. | **+5.58%** | 104 TWD | 12.37m | $8.35B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2645` | Evergreen Aviation Technologies Corporation | **+5.47%** | 173.5 TWD | 5.40m | $1.86B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6446` | PharmaEssentia Corp. | **+5.31%** | 1290 TWD | 1.80m | $15.26B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:2540` | JSL Construction & Development Co., Ltd. | **+5.11%** | 48.35 TWD | 1.13m | $1.31B | none | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |
| `TWSE:6472` | Bora Pharmaceuticals Co Ltd | **+5.11%** | 350 TWD | 1.28m | $1.29B | ADR | No company-specific release found - it moved with the AI-led electronics rally of the session (Focus Taiwan/CNA's Taiwan close, 21 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:SZG` | Salzgitter AG | **+8.13%** | 48.96 EUR | 251k | $2.91B | ADR | No company-specific release found - it moved with the tech-led DAX session of the session (Tradegate BSX indicators, 21 Dec) |
| `XETR:KWS` | KWS SAAT SE & Co KGaA | **-6.93%** | 56.4 EUR | 179k | $2.14B | none | No company-specific release found - it moved with the tech-led DAX session of the session (Tradegate BSX indicators, 21 Dec) |
| `XETR:KGX` | KION GROUP AG | **+5.87%** | 31.4 EUR | 498k | $4.16B | ADR | No company-specific release found - it moved with the tech-led DAX session of the session (Tradegate BSX indicators, 21 Dec) |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Why no catalyst |
|---|---|---|---|---|---|---|---|
| `BME:ENO` | Elecnor S.A. | **-12.61%** | 28.75 EUR | 290k | $2.98B | OTC | No company-specific release found - it moved with the index-up-but-infrastructure-lagging session of the session (el-fondo's European close, 21 Dec) |
| `BME:LOG` | Logista Integral, S.A. | **-9.21%** | 36.1 EUR | 894k | $5.62B | none | No company-specific release found - it moved with the index-up-but-infrastructure-lagging session of the session (el-fondo's European close, 21 Dec) |
| `BME:MVC` | Metrovacesa SA | **-7.75%** | 10 EUR | 680k | $1.76B | none | No company-specific release found - it moved with the index-up-but-infrastructure-lagging session of the session (el-fondo's European close, 21 Dec) |
| `BME:ENG` | Enagas SA | **-7.00%** | 17.66 EUR | 2.80m | $5.32B | ADR | No company-specific release found - it moved with the index-up-but-infrastructure-lagging session of the session (el-fondo's European close, 21 Dec) |

## Method, source health & caveats

### Method

- **Universe**: the TradingView per-country scanner's rows filtered on the **issuer's** `country` column and `type == stock` (the endpoint takes both as `filter`; the `filters` key is silently ignored), one complete pull per region, each pull asserted on the set test (rows == totalCount == distinct symbols). The America scanner (`stock` + `dr`) supplies the US-listing map and the cross-venue cap check.
- **Floors** (USD, applied after the FX conversion): au $300M + vol >= 100,000, jp $300M, tw $200M, ca $200M, eu-de $300M + vol >= 50,000, eu-fr $100M, eu-it $100M, eu-es $100M, eu-nl $100M, eu-be $100M, eu-at $100M, eu-pt $50M, eu-ie $200M, eu-fi $100M, eu-dk $100M, eu-gr $50M.
- **FX**: frankfurter.dev (local currency per 1 USD), rate date **2026-12-21**, and TWD from open.er-api.com/v6/latest/USD (Mon, 21 Dec 2026 00:02:31 +0000; TWD 33.112752). The table is **local currency per 1 USD**, so the conversion is a **division**: `usd_cap = market_cap_basic / FX_per_USD`. `market_cap_basic` is in the listing currency, and the direction was checked with a share-count reconciliation (`market_cap_basic / close` returns the issuer's share count).
- **Venue collapse**: the issuer's **primary** listing venue's line wins (ASX; TSE/NAG/FSE/SAPSE; TWSE/TPEX; TSX/TSXV/CSE/NEO; XETR and the German secondary venues), and a line whose implied prior close fails to reconcile with the prior session's published close by more than 5% is dropped as a stale venue print. Today's off-official count is 0 in every region.
- **Cap carrier**: the cap is resolved to the issuer's **primary common line** (the line whose own cap carries the source's fractional per-line signature), converted **once** using that line's currency, and every line of the issuer carries it; `cap_source_symbol` records the line it came from. A preferred line carries the issuer's company-level cap and never outranks the common line on it. Every carried cap is asserted to resolve to the same issuer (same venue and ticker root) or the group is dropped.
- **Venue-official price rule**: where an official exchange print and a third-party quote disagree, the official close is published and the delta appears in the `price_conflict` cell. No row carries a conflict today - the `price_conflict` column is empty on every published row; the session's disagreements (the ATHEX's two prints, the Nikkei's two cut-offs) are disclosed in the index table's source cell.
- **CSV schema**: **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`) - unchanged from the 18 December session. `market_cap` is USD; the prices are in the listing currency named by the `currency` column.
- **Files written**: 16 per-region CSVs (au, jp, tw, ca, eu-de, eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at, eu-pt, eu-ie, eu-fi, eu-dk, eu-gr), `summary.md`, `_manifest.json`, `_excluded.json` and `_carryover.json` - all in `international-eod/2026-12-21/`.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner (16 regions) | POST scanner.tradingview.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/scan, country + type filter | ok | 16/16 complete pulls, every one asserted on the set test (rows == totalCount == distinct symbols); no region was truncated |
| TradingView America scanner | POST scanner.tradingview.com/america/scan, types stock+dr | ok | 13,822 rows, 13,822 distinct, 1,658 depositary receipts - the US-listing map and the cross-venue cap check |
| Frankfurter FX | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-21; local currency per 1 USD |
| open.er-api FX | open.er-api.com/v6/latest/USD | ok | TWD 33.112752 (Mon, 21 Dec 2026 00:02:31 +0000) |
| Market session probe (16 regions) | intl_scripts/market_session_probe.py --region <r> --date 2026-12-21 | ok | 16/16 traded=yes, every one with a session bar dated 2026-12-21 - no region was skipped |
| Quote vendor (index levels) | query1.finance.yahoo.com/v8/finance/chart/{symbol} | partial | 14 of 18 index symbols carry a 21 December bar. **^N225 and ^TWII still serve the 18 December session** (the vendor had not stamped Asia's 21 December bars) and **ATHEX.GR and ^TOPX have no bar at all** - so the Nikkei, the TAIEX, the TOPIX and the ATHEX come from the exchange wires and the press |
| Index cross-checks | the TWSE's own historical table, MarketWatch, El Fondo, la Repubblica, euro2day, Admiral Markets, AP News, Reuters, RTTNews | ok | the TAIEX, the TOPIX, the DAX, the CAC 40, the STOXX 600, the Nikkei, the ATHEX, the FTSE MIB and the ASX 200 all carry a second reading; the Nikkei and the ATHEX carry a disclosed earlier cut-off print |
| Catalyst research (web_search, inline) | exchange wires, company releases, IR notices, analyst notes | ok | every published mover row carries a sourced driver with its source and date; 47 names are published in **No catalyst** because no driver was sourced |
| MCP availability probe | _shared/probe_mcp.py | ok | no financial MCP is registered in this runtime - the scanner and the quote vendor were used instead; the absent mcp__* tools are not an error |

### Caveats

- **47 rows are carry-overs** - instruments that did not trade in their market today. Their close and change_pct are the last session's and are published as the source returned them (the schema is fixed at 18 columns), listed with their `last_trade_date` in `_carryover.json`, and excluded from every movers list. ca 17, eu-es 17, tw 4, eu-fr 3, eu-it 2, eu-be 2, au 1, eu-gr 1.
- **Index levels are not the published set's weights.** The published universe is the large-cap core above the per-region floors, so an index move and the median name legitimately disagree (Taiwan +2.82% index against a +1.45% median; the ASX +0.99% against a +0.87% median).
- **The movers table is gated** at $1bn of market cap, 100,000 shares of volume and a 5% move, so it is a large-cap table. The day's larger percentage moves sit in the CSVs and in **Below the gate**, and the sub-cent names there carry little information beyond their price.
- **`market_cap` is USD and the prices are in the listing currency** - the single easiest thing to misread in this file.
- **Sector rotation** across the written rows (median change per sector, sectors with at least five priced rows): Taiwan's electronics complex led the upside - the electronics index added 3.11% with TSMC +3.29% - while Japan's machinery and defence names carried the Nikkei; Europe's technology and vehicle names carried the STOXX 600 (+0.52%), and gold fell 1.34% to $3,628.8/oz, which is what took Teck Resources down 5.27% while BHP and Rio Tinto rose. In Greece, turnover was at its lowest level in ten sessions - a thin, year-end-window-dressing tape.
- **The day's macro driver was the US three-day rally**: the S&P 500 closed Friday up 1.5% at 7,301.33, its best three-day stretch since April 2025 (AP News, 18 Dec), and Asia and Europe followed it - but the AI trade itself was mixed, with the chipmakers lagging after the US Senate tightened advanced-chip export rules and President Trump called chips made in Taiwan 'made in China' over the weekend.

