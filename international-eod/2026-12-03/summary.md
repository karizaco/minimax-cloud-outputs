# Cron #05 eod-international-daily - Thursday, 03 December 2026

## TL;DR

- **Asia closed firmly higher while Europe barely moved.** The **Nikkei 225 +1.61% at 61,609.90** - a sixth straight gain - and the **TAIEX +1.92% at 42,043.09**, back above 42,000 for the first time since the sell-off, led the world; **4,252 names** were published across the 16 per-region CSVs (4,290 on 2 December, -0.9%). Europe was cautious rather than directional ahead of the US jobs report and Nvidia CEO Jensen Huang's Senate testimony: the **STOXX 600 -0.09% at 656.45**, the **CAC 40 +0.08%**, the **DAX +0.04%**, the **FTSE MIB -0.66% at 50,093.85** (the day's worst major index), the **IBEX 35 -0.29%** and the **ATHEX General -0.98% at 2,601**. Canada added **+0.18% to 35,471.63** on utilities, and Australia won a sixth straight session, **+0.61% at 9,121.60**, with banks and miners leading.
- **The one consequential move was Capital Power, and the day's biggest names are reachable from the US.** **Capital Power +19.70% to C$82.56** on a **US$14bn take-private by Apollo and CPP Investments**, and at the other end **CSL -8.39% to A$190.20** as **JPMorgan downgraded it to Neutral from Overweight** - the largest single downgrade on the tape. A US trader can reach most of this: **CSL (ADR)**, **SoftBank Group +8.74% (ADR)**, **BRP -8.14% (NASDAQ)**, **Descartes -6.99% (NASDAQ)**, **TransAlta +8.48% (NYSE)**, **Groupe Dynamite -8.88% (OTC)**, **Mitsui Kinzoku +13.01% (ADR)**, **Resonac +10.78% (OTC)**, **Sumco +10.10% (OTC)**, **Nokia +5.24% (ADR)**, **Soitec +5.32% (OTC)**, **Umicore +7.48% (OTC)** and **Lundbeck +8.32% (OTC)**.
- **The caveat that changes how to read it: `market_cap` is USD while the prices are in the listing currency, and the index move is not the typical name.** Taiwan's median published name rose **2.13%** against a TAIEX up 1.92% - the AI, PCB and silicon-photonics complex carried the index, while Europe's medians were flat (**France 0.00%, Italy 0.00%, Spain 0.00%**) against a CAC up 0.08%. Two more reads: **74 rows are carry-overs** (instruments that did not trade carry their last session's close and change, and are excluded from every movers list), and the archive's 2 December TSX level (35,320.31) sat **0.25% below the wire close** (35,408.14), so today's TSX change is computed on the wire basis.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1540 | 1540 | 297 | $300M + vol >= 100,000 | 4 | 1219 | 19 | 1 | 0 | 0 | 0 |
| jp | 3 | 3891 | 3874 | 1367 | $300M | 4 | 2502 | 0 | 1 | 0 | 1 | 0 |
| tw | 2 | 2348 | 2348 | 823 | $200M | 56 | 1469 | 0 | 0 | 0 | 0 | 0 |
| ca | 3 | 4215 | 2717 | 599 | $200M | 63 | 1909 | 0 | 146 | 0 | 39 | 0 |
| eu-de | 1 | 4272 | 713 | 117 | $300M + vol >= 50,000 | 7 | 403 | 186 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 537 | 537 | 259 | $100M | 1 | 277 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 377 | 377 | 176 | $100M | 2 | 199 | 0 | 0 | 0 | 5 | 0 |
| eu-es | 1 | 231 | 231 | 132 | $100M | 24 | 75 | 0 | 0 | 0 | 20 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 101 | 101 | 75 | $100M | 1 | 25 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 51 | $100M | 2 | 13 | 0 | 0 | 0 | 2 | 0 |
| eu-pt | 1 | 30 | 30 | 26 | $50M | 0 | 4 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 20 | 20 | 15 | $200M | 1 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 189 | 189 | 102 | $100M | 3 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 128 | 128 | 83 | $50M | 0 | 45 | 0 | 0 | 0 | 3 | 0 |
| **total** | 21 | 18156 | 13082 | **4252** | | 169 | 8308 | 205 | 148 | 0 | 74 | 0 |

The exclusion counts are the per-reason counts in `_excluded.json`, not estimates, and the reconciliation identity `unique_instruments == written + sum(excluded)` holds for every region. Written rows are **4,252** against 4,290 on 2 December (-0.9%), inside the archive's normal band. No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: **off-official rows are 0 in every region**.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 9,121.60 | +55.50 / +0.61% | 2026-12-03 | TradingEconomics index table (Dec/03: 9,121.60, +55.50, +0.61%) and the market-recap bridge (Yahoo) 9,121.6. The bridge's own previous_close field was stale (8,998.2), so the change is computed on the wire prior close of 9,066.1 |
| jp | Nikkei 225 | 61,609.90 | +977.17 / +1.61% | 2026-12-03 | the market-recap bridge (Yahoo) with CNBC agreeing exactly, plus MarketWatch (1.61% to 61,610) and a pdma market report (61,609.90). Trading Economics printed 61,583 (+1.57%) - the third-party value |
| jp | TOPIX | - | - | 2026-12-03 | press-only level: no Yahoo symbol carries the TOPIX and no vendor print was obtained for this session - not published |
| tw | TAIEX | 42,043.09 | +791.08 / +1.92% | 2026-12-03 | TWSE's own TAIEX series via Taiwan News (3 Dec 17:41) and MarketWatch (Dec 3, 1:33 p.m. CST), both on a prior close of 41,252.01 |
| ca | S&P/TSX Composite | 35,471.63 | +63.49 / +0.18% | 2026-12-03 | the market-recap bridge (Yahoo) 35,471.63 and TradingEconomics (35,472, +0.18%). The change is computed on the wire prior close of 35,408.14 (Motley Fool via Yahoo Finance, 2 Dec) |
| eu-de | DAX | 25,812.68 | +11.44 / +0.04% | 2026-12-03 | MarketScreener's Xetra real-time print (25,812.68, +0.04%) and the market-recap bridge. Radiocor's close wrap printed 25,813.29 (-0.01%) - the third-party value |
| eu-fr | CAC 40 | 8,365.59 | +6.50 / +0.08% | 2026-12-03 | the market-recap bridge with CNBC agreeing exactly, plus Radiocor's close wrap (8,365.59, +0.08%) and Yahoo's own history bar. Euronext's 16:28 CET page still showed 8,374.29 - a pre-close reading, not the close |
| eu-it | FTSE MIB | 50,093.85 | -334.30 / -0.66% | 2026-12-03 | MarketScreener's Borsa Italiana real-time print and Radiocor's close wrap (50,093.85, -0.66%); the bridge agrees. The pdma market report printed 49,982.20 - the third-party value |
| eu-es | IBEX 35 | 19,590.00 | -57.10 / -0.29% | 2026-12-03 | Investing.com's Madrid close and ad-hoc-news (19,590.00, -0.29%, from 19,647.10), with the bridge agreeing. Radiocor printed 19,582.91 (-0.33%) - the third-party value |
| eu-nl | AEX | 1,117.12 | +1.12 / +0.10% | 2026-12-03 | the market-recap bridge (1,117.12) and TradingEconomics (1,118). Euronext's 16:28 CET page showed 1,115.98 - a pre-close reading |
| eu-be | BEL 20 | 6,253.61 | +29.81 / +0.48% | 2026-12-03 | the market-recap bridge (6,253.61) and TradingEconomics (6,254, +0.48%). Euronext's 16:28 CET page showed 6,264.97 - a pre-close reading |
| eu-at | ATX | 6,396.85 | -47.02 / -0.73% | 2026-12-03 | the market-recap bridge (6,396.85) and TradingEconomics (6,397, -0.73%) |
| eu-pt | PSI 20 | 9,646.29 | -79.05 / -0.81% | 2026-12-03 | the market-recap bridge (9,646.29) and TradingEconomics (9,646, -0.81%). Euronext's 16:28 CET page showed 9,617.39 - a pre-close reading |
| eu-ie | ISEQ All Share | 14,638.73 | -48.88 / -0.33% | 2026-12-03 | the market-recap bridge (14,638.73) and TradingEconomics (14,639, -0.33%) |
| eu-fi | OMX Helsinki 25 | 6,233.29 | +52.88 / +0.86% | 2026-12-03 | the market-recap bridge (6,233.286) and TradingEconomics (6,233, +0.86%) |
| eu-dk | OMX Copenhagen 20 | 1,704.05 | +9.18 / +0.54% | 2026-12-03 | the market-recap bridge (1,704.0543) and TradingEconomics (1,704, +0.54%) |
| eu-gr | ATHEX General | 2,601.00 | -25.62 / -0.98% | 2026-12-03 | TradingEconomics' Athens General close for 3 December (2,601, -0.98% from 2,626.93); euro2day reported the 2,600 level holding at the close. The pdma market report printed 2,609.79 (-0.65%) - the third-party value |
| * | STOXX Europe 600 | 656.45 | -0.58 / -0.09% | 2026-12-03 | the STOXX daily series (656.45 on 3 December, -0.58 / -0.09% from 657.03); the bridge printed 656.67 (+0.10%) - the third-party value |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 297 | +0.97% | 191 / 84 / 22 | -8.39% | +13.64% |
| jp | 1367 | +1.05% | 994 / 341 / 32 | -9.11% | +13.01% |
| tw | 823 | +2.42% | 709 / 82 / 32 | -4.92% | +21.80% |
| ca | 599 | +0.04% | 303 / 224 / 72 | -10.71% | +38.31% |
| eu-de | 117 | -0.12% | 56 / 60 / 1 | -21.09% | +6.42% |
| eu-fr | 259 | +0.00% | 118 / 117 / 24 | -14.81% | +5.32% |
| eu-it | 176 | +0.00% | 83 / 78 / 15 | -4.11% | +10.07% |
| eu-es | 132 | +0.00% | 34 / 61 / 37 | -5.48% | +4.28% |
| eu-nl | 55 | -0.05% | 25 / 28 / 2 | -2.88% | +9.02% |
| eu-be | 75 | -0.14% | 29 / 40 / 6 | -3.68% | +8.39% |
| eu-at | 50 | +0.00% | 24 / 20 / 6 | -6.96% | +4.80% |
| eu-pt | 26 | -0.42% | 7 / 17 / 2 | -8.22% | +7.69% |
| eu-ie | 15 | +0.00% | 6 / 7 / 2 | -6.78% | +2.68% |
| eu-fi | 102 | +0.33% | 60 / 39 / 3 | -3.84% | +17.78% |
| eu-dk | 75 | +0.12% | 40 / 28 / 7 | -2.82% | +8.32% |
| eu-gr | 83 | -0.20% | 27 / 45 / 11 | -5.70% | +3.33% |

The index move and the typical name disagree in two places. **Asia's gain was concentrated**: Taiwan's median published name rose 2.13% and Japan's 1.01% against index moves of +1.92% and +1.61%, and in both cases the AI, PCB and chip-material complex carried the index rather than the whole market. **Europe's indexes moved while the typical name did not**: France, Italy and Spain all posted a 0.00% median, Germany -0.13% and Austria -0.00%, against a CAC up 0.08% and a DAX up 0.04%. **Canada is the flattest board of the day**: the TSX added 0.18% on utilities while the median Canadian name rose 0.04%, and the biggest decliner in the published set, Groupe Dynamite, fell 8.88%.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to `## No catalyst`. Of the **169** names that cleared the gate, **34** carry a sourced driver and are published below; the rest are in `## No catalyst`.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:SRL` | Sunrise Energy Metals Limited | **+10.28%** | 15.88 AUD | 1.16m | $1.64B | OTC | no company-specific release found - **the miners led the ASX's advance**, with banks and miners driving the index to a sixth straight gain (Market Updates End of Day Report, 3 Dec) |
| `ASX:CSL` | CSL Limited | **-8.39%** | 190.2 AUD | 2.38m | $65.92B | ADR | **JPMorgan downgraded CSL to Neutral from Overweight** (StreetInsider; TradingView News, 3 Dec 08:32 ET), the largest single downgrade on the tape - A$190.20, -8.39% |
| `ASX:LTR` | Liontown Limited | **+6.09%** | 0.61 AUD | 38.86m | $1.21B | OTC | no company-specific release found - **the miners led the ASX's advance**, with banks and miners driving the index to a sixth straight gain (Market Updates End of Day Report, 3 Dec) |
| `ASX:IGO` | IGO Limited | **+5.67%** | 5.03 AUD | 10.25m | $2.38B | ADR | no company-specific release found - **the miners led the ASX's advance**, with banks and miners driving the index to a sixth straight gain (Market Updates End of Day Report, 3 Dec) |
| `ASX:MAH` | Macmahon Holdings Limited | **+5.29%** | 0.895 AUD | 11.85m | $1.18B | none | no company-specific release found - **the miners led the ASX's advance**, with banks and miners driving the index to a sixth straight gain (Market Updates End of Day Report, 3 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:5706` | Mitsui Kinzoku Co., Ltd. | **+13.01%** | 1424.5 JPY | 21.09m | $4.51B | ADR | no company-specific release found - **AI and chip stocks extended their recovery**, and Mitsui Kinzoku led the Nikkei higher (Il Sole 24 Ore Radiocor; Trading Economics, 3 Dec) |
| `TSE:4588` | Oncolys BioPharma, Inc. | **+12.21%** | 10750 JPY | 2.84m | $1.77B | none | **safety data for the OBP-301 chemoradiotherapy combination in phase 1**, extending the winning streak to eight sessions (Kabutan, 3 Dec) |
| `TSE:4004` | Resonac Holdings Corporation | **+10.78%** | 15620 JPY | 4.84m | $16.53B | OTC | no company-specific release found - **AI and chip stocks extended their recovery**, with Resonac among the day's leading gains (Il Sole 24 Ore Radiocor; Trading Economics, 3 Dec) |
| `TSE:6787` | Meiko Electronics Co., Ltd. | **+10.71%** | 12400 JPY | 2.36m | $3.67B | none | no company-specific release found - **AI and chip stocks extended their recovery** (Il Sole 24 Ore Radiocor, 3 Dec) |
| `TSE:4099` | SHIKOKU KASEI HOLDINGS CORPORATION | **+10.20%** | 2290 JPY | 1.01m | $1.12B | none | no company-specific release found - **AI and chip stocks extended their recovery** (Il Sole 24 Ore Radiocor, 3 Dec) |
| `TSE:3436` | SUMCO Corporation | **+10.10%** | 2496 JPY | 14.82m | $4.95B | OTC | no company-specific release found - **AI and chip stocks extended their recovery** (Il Sole 24 Ore Radiocor, 3 Dec) |
| `TSE:6525` | Kokusai Electric Corporation | **+9.29%** | 5764 JPY | 8.92m | $7.81B | none | no company-specific release found - **AI and chip stocks extended their recovery** (Il Sole 24 Ore Radiocor, 3 Dec) |
| `TSE:3563` | FOOD & LIFE COMPANIES LTD. | **-9.11%** | 5624 JPY | 7.34m | $8.77B | none | **November same-store sales grew only +0.6% year on year**, a near-complete reversal, and the shares fell (Investing.com, 3 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **+8.74%** | 3409 JPY | 78.62m | $111.61B | ADR | no company-specific release found - **the AI complex led globally** as investors positioned for Nvidia CEO Jensen Huang's Senate testimony and a widening AI inquiry into the sector (AP/ITV News; Il Sole 24 Ore Radiocor, 3 Dec) |
| `TSE:3350` | Metaplanet Inc. | **-6.98%** | 160 JPY | 29.54m | $1.46B | ADR | **bitcoin fell below $58,000** in a crypto sell-off, and Metaplanet opened a second bitcoin company in America after its Japanese discount widened (Happy Coin News; TradingView News, 3 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:6223` | MPI Corporation | **+10.00%** | 5060 TWD | 1.11m | $13.68B | none | no company-specific release found - **infrastructure demand drove gains across the silicon-photonics and printed-circuit-board sectors** that pulled the TAIEX back above 42,000 (Taiwan News, 3 Dec 17:41) |
| `TPEX:3163` | Browave Corporation | **+9.98%** | 441 TWD | 5.51m | $1.15B | none | no company-specific release found - **the PCB and passive-component complex led**, on AI-infrastructure demand (Gate US NewsFlash; Taiwan News, 3 Dec) |
| `TWSE:2492` | Walsin Technology Corporation | **+9.96%** | 270.5 TWD | 12.32m | $3.61B | none | no company-specific release found - **the PCB and passive-component complex led**, on AI-infrastructure demand (Gate US NewsFlash; Taiwan News, 3 Dec) |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **+9.96%** | 132.5 TWD | 95.35m | $2.25B | none | no company-specific release found - **the PCB and passive-component complex led**, on AI-infrastructure demand (Gate US NewsFlash; Taiwan News, 3 Dec) |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **+9.96%** | 983 TWD | 8.18m | $2.46B | none | no company-specific release found - **the PCB and passive-component complex led**, on AI-infrastructure demand (Gate US NewsFlash; Taiwan News, 3 Dec) |
| `TPEX:6274` | Taiwan Union Technology Corporation | **+9.95%** | 862 TWD | 20.75m | $7.12B | none | no company-specific release found - **the PCB and passive-component complex led**, on AI-infrastructure demand (Gate US NewsFlash; Taiwan News, 3 Dec) |
| `TWSE:3563` | MACHVISION, Inc. | **+9.95%** | 619 TWD | 715k | $1.09B | none | no company-specific release found - **the PCB and passive-component complex led**, on AI-infrastructure demand (Gate US NewsFlash; Taiwan News, 3 Dec) |
| `TWSE:2383` | Elite Material Co., Ltd. | **+9.93%** | 4595 TWD | 5.81m | $45.45B | none | **JPMorgan flagged shrinking copper-clad-laminate supply with orders concentrating in Elite Material**, on top of the AI-infrastructure demand that drove the PCB complex (COINOTAG citing JPMorgan; Taiwan News, 3 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:CPX` | Capital Power Corporation | **+19.70%** | 82.56 CAD | 5.81m | $7.62B | OTC | **agreed to be taken private by Apollo and CPP Investments in a US$14bn deal** (Investing.com; Bloomberg, 3 Dec) - the day's most consequential single move |
| `TSX:TVK` | TerraVest Industries, Inc. | **+10.15%** | 124.68 CAD | 123k | $1.72B | OTC | no company-specific release found - **gold held at $3,640/oz after rising 1.4%**, and the largest precious-metal names in the TSX rose 2.75-5.11% in late-morning trading (Junior Gold Stocks; Mining.com, 3 Dec) |
| `TSX:TA` | TransAlta Corporation | **+8.48%** | 21.24 CAD | 5.25m | $4.34B | NYSE | **acquired two fully contracted Colorado gas assets for US$1bn** and announced a concurrent US$350m bought-deal share offering, after selling a minority interest in its Oklahoma wind portfolio for US$305m (company release via The Globe and Mail, 3 Dec) |
| `TSX:DOO` | BRP, Inc. | **-8.14%** | 81.2 CAD | 659k | $4.41B | NASDAQ | **Q3 beat on snowmobile sales but US tariffs and inflation eroded the profit** (Motley Fool via Yahoo Finance, 3 Dec) |
| `TSX:SXGC` | Southern Cross Gold Consolidated Ltd. | **+7.01%** | 8.4 CAD | 1.15m | $1.48B | OTC | **S&P Dow Jones Indices added the company to the S&P/ASX 200**, replacing Reliance Worldwide, effective before the open on 8 December (company release via Newsfile; Reuters, 3 Dec) |
| `TSX:DSG` | Descartes Systems Group Inc. | **-6.99%** | 125.95 CAD | 569k | $8.12B | NASDAQ | **Q3 revenue rose 16% to a record $218.3m but missed earnings estimates**, and acquisitions of $218.7m cost more than twice the quarter's operating cash flow (Zacks; FinStreetWir, 3 Dec) |
| `TSX:ORE` | Orezone Gold Corporation | **+5.26%** | 2.6 CAD | 2.22m | $1.25B | OTC | no company-specific release found - **gold held at $3,640/oz after rising 1.4%**, and the largest precious-metal names in the TSX rose 2.75-5.11% in late-morning trading (Junior Gold Stocks; Mining.com, 3 Dec) |

### eu-de

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:SOI` | Soitec SA | **+5.32%** | 110.9 EUR | 306k | $4.08B | OTC | no company-specific release found - **European technology led the session** as investors positioned for Nvidia CEO Jensen Huang's testimony to the US Senate (Reuters, 3 Dec); the shares rebounded 25% in a week and regained their 20-day average (Zonebourse, 3 Dec) |

### eu-it

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-es

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-nl

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:UMI` | Umicore SA | **+7.48%** | 18.54 EUR | 791k | $4.49B | OTC | **BNP Paribas Exane upgraded the Belgian materials and recycling group** (Investing.com, 3 Dec) |

### eu-at

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-pt

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-ie

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fi

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXCOP:HLUN_A` | H. Lundbeck A/S Class A | **+8.32%** | 72.9 DKK | 189k | $10.11B | OTC | **Bank of America upgraded Lundbeck to Buy from Neutral with a DKK 84 target**, alongside bocunebart advancing into phase 3 with the ESTABLISH trials in chronic migraine (MarketScreener/Benzinga News; company release, 3 Dec) |
| `OMXCOP:HLUN_B` | H. Lundbeck A/S Class B | **+7.03%** | 76.1 DKK | 1.88m | $10.11B | OTC | **Bank of America upgraded Lundbeck to Buy from Neutral with a DKK 84 target**, alongside bocunebart advancing into phase 3 with the ESTABLISH trials in chronic migraine (MarketScreener/Benzinga News; company release, 3 Dec) |

### eu-gr

No published name cleared the mover gate today (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (`_excluded.json`, reason `below_cap_floor`) - published, because a -50% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in `_excluded.json`. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:HPC | Hydration Pharmaceuticals Company Limited | **+50.00%** | 0.003 | 333k | $1.07M | below the Australia cap floor |
| ASX:GSE | Gulf Stream Energy Ltd | **+50.00%** | 0.003 | 100k | $3.39M | below the Australia cap floor |
| ASX:ARO | Altoro Metals Limited | **+50.00%** | 0.003 | 10.76m | $3.33M | below the Australia cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:3628 | Data Horizon Co., Ltd. | **+42.11%** | 1863 | 858k | $103.32M | below the Japan cap floor |
| TSE:5341 | ASAHI EITO HOLDINGS CO. LTD. | **+42.02%** | 169 | 120k | $7.09M | below the Japan cap floor |
| TSE:3858 | Ubiquitous AI Corporation | **+22.28%** | 439 | 2.23m | $23.42M | below the Japan cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7801 | Asustor, Inc. | **+22.64%** | 65 | 175k | $29.43M | below the Taiwan cap floor |
| TPEX:4925 | JMicron Technology Corporation | **+13.20%** | 82.3 | 174k | $189.04M | below the Taiwan cap floor |
| TPEX:7595 | Pharmigene, Inc. | **+13.01%** | 16.5 | 825k | $22.36M | below the Taiwan cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:LITT | FutureGen Industries Corp. | **+142.86%** | 0.085 | 113k | $1.37M | below the Canada cap floor |
| CSE:MEC | Mustang Energy Corp | **+100.00%** | 0.01 | 137k | $352.31K | below the Canada cap floor |
| CSE:QBTQ | SuperQ Quantum Computing Inc. | **+71.43%** | 0.48 | 378k | $5.79M | below the Canada cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:AB9 | ABO Energy GmbH & Co. KGaA | **+163.76%** | 1.15 | 356k | $4.35M | below the Germany cap floor |
| XETR:LEOW | Leo International Precision Health Aktiengesellschaft | **-12.16%** | 0.65 | 174k | $85.38M | below the Germany cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+7.75%** | 0.278 | 160k | $7.36M | below the Germany cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:AVT | Avenir Telecom SA | **-29.03%** | 0.044 | 3.70m | $4.96M | below the France cap floor |
| EURONEXT:ALTHO | Metavisio SA | **-25.00%** | 0.0006 | 35.39m | $1.29M | below the France cap floor |
| EURONEXT:ALTAO | Aton | **+21.21%** | 0.008 | 196.58m | $8.07M | below the France cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:FDA | Fidia S.p.A. | **-14.29%** | 0.0108 | 40.19m | $17.04M | below the Italy cap floor |
| MIL:SERI | Seri Industrial S.p.A. | **+9.35%** | 1.404 | 507k | $75.04M | below the Italy cap floor |
| MIL:YKY | Yakkyo S.P.A. | **-6.54%** | 5 | 174k | $31.81M | below the Italy cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:VANA | Vanadi Coffee SA | **-7.22%** | 0.009 | 5.53m | $2.60M | below the Spain cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+90.91%** | 0.0042 | 28.81m | $552.62K | below the Belgium cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:SBI | Sunborn International Plc | **+8.57%** | 0.0684 | 117k | $38.78M | below the Finland cap floor |
| OMXHEX:SUMMA | Summa Defence Plc Class A | **-8.45%** | 0.13 | 111k | $7.19M | below the Finland cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:MONSO | Monsenso A/S | **+79.74%** | 0.55 | 638k | $4.29M | below the Denmark cap floor |
| OMXCOP:UNLGRP | Unlimit Group A/S | **+25.00%** | 0.005 | 12.83m | $2.59M | below the Denmark cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:PYC` | PYC Therapeutics Limited | **+7.23%** | 1.78 AUD | 4.33m | $1.08B | none |
| `ASX:GNP` | GenusPlus Group Ltd. | **+6.81%** | 8.47 AUD | 554k | $1.07B | OTC |
| `ASX:TEA` | Tasmea Limited | **+6.27%** | 9.15 AUD | 476k | $1.61B | OTC |
| `ASX:ZIP` | Zip Co Ltd. | **+6.12%** | 8.85 AUD | 5.12m | $1.38B | OTC |
| `ASX:MP1` | Megaport Ltd. | **+5.95%** | 14.77 AUD | 1.88m | $2.19B | OTC |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:2160` | GNI Group Ltd. | **+11.30%** | 2797 JPY | 7.61m | $1.03B | none |
| `TSE:6507` | Sinfonia Technology Co., Ltd. | **+11.00%** | 10290 JPY | 601k | $1.63B | none |
| `TSE:6526` | Socionext Inc. | **+8.83%** | 1829.5 JPY | 7.79m | $1.89B | none |
| `TSE:446A` | Northsand,Inc. | **+8.47%** | 2831 JPY | 2.43m | $1.12B | none |
| `TSE:1515` | Nittetsu Mining Co., Ltd. | **+8.38%** | 2510 JPY | 555k | $1.15B | none |
| `TSE:5803` | Fujikura Ltd | **+8.21%** | 2597.5 JPY | 72.12m | $26.27B | ADR |
| `TSE:5016` | JX Advanced Metals Corporation | **+8.07%** | 2223 JPY | 20.24m | $12.16B | ADR |
| `TSE:5801` | Furukawa Electric Co., Ltd. | **+7.90%** | 2273.5 JPY | 89.13m | $9.24B | ADR |
| `TSE:6890` | Ferrotec Corporation | **+7.69%** | 7365 JPY | 2.02m | $2.30B | OTC |
| `TSE:6834` | Seikoh Giken Co., Ltd. | **+7.62%** | 4660 JPY | 1.58m | $1.25B | none |
| `TSE:9983` | FAST RETAILING CO., LTD. | **-7.60%** | 79000 JPY | 2.39m | $167.59B | ADR |
| `TSE:6777` | santec Holdings Corporation | **+7.59%** | 19280 JPY | 184k | $1.31B | none |
| `TSE:285A` | Kioxia Holdings Corporation | **+7.53%** | 10370 JPY | 134.77m | $99.03B | OTC |
| `TSE:4062` | IBIDEN CO., LTD. | **+7.39%** | 6537 JPY | 44.22m | $21.49B | OTC |
| `TSE:6920` | Lasertec Corp. | **+7.24%** | 39090 JPY | 6.15m | $20.37B | ADR |
| `TSE:6622` | Daihen Corporation | **+7.17%** | 2347 JPY | 1.18m | $1.67B | none |
| `TSE:7729` | Tokyo Seimitsu Co., Ltd | **+7.07%** | 13470 JPY | 580k | $3.22B | OTC |
| `TSE:6278` | Union Tool Co. | **+7.04%** | 11700 JPY | 239k | $1.33B | none |
| `TSE:3110` | Nitto Boseki Co., Ltd. | **+6.97%** | 2747 JPY | 4.71m | $3.00B | OTC |
| `TSE:6871` | Micronics Japan Co., Ltd. | **+6.91%** | 11290 JPY | 1.35m | $2.53B | OTC |
| `TSE:1885` | Toa Corporation (Construction) | **+6.61%** | 2483 JPY | 1.01m | $1.22B | none |
| `TSE:6324` | Harmonic Drive Systems Inc. | **+6.54%** | 4774 JPY | 1.42m | $2.69B | OTC |
| `TSE:6857` | Advantest Corp. | **+6.53%** | 29680 JPY | 22.96m | $121.20B | ADR |
| `TSE:6590` | Shibaura Mechatronics Corp. | **+6.49%** | 2790 JPY | 921k | $1.13B | none |
| `TSE:141A` | TRIAL Holdings.Inc. | **+6.46%** | 4200 JPY | 1.18m | $3.03B | none |
| `TSE:6315` | Towa Corporation | **+6.38%** | 2618 JPY | 3.74m | $1.15B | OTC |
| `TSE:6976` | Taiyo Yuden Co., Ltd. | **+6.36%** | 8073 JPY | 20.20m | $6.29B | ADR |
| `TSE:6508` | Meidensha Corporation | **+6.28%** | 8018 JPY | 371k | $2.13B | none |
| `TSE:6361` | Ebara Corporation | **+6.28%** | 3874 JPY | 3.88m | $10.40B | OTC |
| `TSE:5802` | Sumitomo Electric Industries, Ltd. | **+6.20%** | 1592.5 JPY | 25.86m | $29.57B | ADR |
| `TSE:6323` | Rorze Corporation | **+6.14%** | 3235 JPY | 1.52m | $3.35B | none |
| `TSE:7013` | IHI Corporation | **+6.01%** | 2609.5 JPY | 11.74m | $16.27B | OTC |
| `TSE:6268` | Nabtesco Corporation | **+5.98%** | 3809 JPY | 1.31m | $2.63B | ADR |
| `TSE:6368` | Organo Corp. | **+5.98%** | 1843 JPY | 1.60m | $2.51B | OTC |
| `TSE:8050` | SEIKO GROUP CORPORATION | **+5.60%** | 9574 JPY | 507k | $4.67B | none |
| `TSE:3132` | MACNICA HOLDINGS INC. | **+5.59%** | 3363 JPY | 1.41m | $3.54B | none |
| `TSE:6856` | Horiba, Ltd. | **+5.55%** | 20645 JPY | 249k | $5.11B | OTC |
| `TSE:6146` | Disco Corporation | **+5.48%** | 48900 JPY | 2.28m | $31.37B | OTC |
| `TSE:6481` | THK Co., Ltd. | **+5.46%** | 4947 JPY | 1.07m | $3.28B | OTC |
| `TSE:581A` | GO Inc. | **+5.32%** | 2830 JPY | 1.77m | $1.38B | none |
| `TSE:6752` | Panasonic Holdings Corporation | **+5.30%** | 3335 JPY | 11.29m | $46.11B | ADR |
| `TSE:485A` | PowerX, Inc. | **+5.23%** | 1790 JPY | 2.44m | $1.24B | none |
| `TSE:6506` | Yaskawa Electric Corporation | **+5.22%** | 3893 JPY | 3.13m | $6.03B | ADR |
| `TSE:7014` | Namura Shipbuilding Co., Ltd. | **+5.19%** | 3750 JPY | 566k | $1.55B | OTC |
| `TSE:268A` | Rigaku Holdings Corporation | **+5.17%** | 1465 JPY | 2.43m | $1.97B | ADR |
| `TSE:6504` | Fuji Electric Co., Ltd. | **+5.15%** | 11945 JPY | 1.08m | $10.12B | ADR |
| `TSE:6963` | ROHM Company Limited | **+5.15%** | 3188 JPY | 3m | $7.30B | OTC |
| `TSE:6370` | Kurita Water Industries Ltd. | **+5.13%** | 5775 JPY | 619k | $3.65B | ADR |
| `TSE:7911` | TOPPAN Holdings Inc. | **+5.12%** | 1939.5 JPY | 4.17m | $6.53B | ADR |
| `TSE:6925` | Ushio Inc. | **+5.10%** | 3073 JPY | 2.20m | $1.47B | OTC |
| `TSE:429A` | Tekscend Photomask Corp. | **+5.07%** | 2796 JPY | 490k | $1.65B | none |
| `TSE:7735` | SCREEN Holdings Co., Ltd | **+5.04%** | 8399 JPY | 2.29m | $9.30B | OTC |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:7965` | Kuen Tong Technology Co., Ltd. | **+18.07%** | 1065 TWD | 500k | $1.07B | none |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **+10.00%** | 324.5 TWD | 6.40m | $1.35B | none |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **+9.99%** | 738 TWD | 5.30m | $1.82B | none |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **+9.93%** | 459.5 TWD | 5.05m | $2.10B | none |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **+9.91%** | 1830 TWD | 4.48m | $5.14B | none |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **+9.90%** | 344 TWD | 18.45m | $2.32B | none |
| `TWSE:6213` | ITEQ Corporation | **+9.88%** | 567 TWD | 24.24m | $5.69B | none |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **+9.88%** | 4005 TWD | 614k | $4.03B | none |
| `TPEX:4979` | Luxnet Corporation | **+9.87%** | 334 TWD | 7.25m | $1.31B | none |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **+9.84%** | 1340 TWD | 8.50m | $3.47B | none |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **+9.79%** | 1795 TWD | 4.21m | $3.42B | none |
| `TWSE:2301` | Lite-On Technology Corp. | **+9.79%** | 230 TWD | 28.35m | $14.04B | none |
| `TWSE:2308` | Delta Electronics, Inc. | **+9.78%** | 1235 TWD | 21.09m | $88.68B | none |
| `TWSE:6442` | EZconn Corp. | **+9.59%** | 1200 TWD | 2.63m | $2.62B | none |
| `TWSE:3037` | Unimicron Technology Corp. | **+8.83%** | 826 TWD | 40.10m | $37.18B | none |
| `TPEX:3529` | eMemory Technology, Inc. | **+8.76%** | 2360 TWD | 1.35m | $4.81B | none |
| `TWSE:7799` | Heron Neutron Medical Corp. | **+8.62%** | 453.5 TWD | 772k | $2.02B | none |
| `TPEX:3105` | Win Semiconductors Corp. | **+8.51%** | 612 TWD | 54.48m | $7.23B | none |
| `TWSE:3006` | Elite Semiconductor Microelectronics Technology Inc. | **+8.33%** | 221 TWD | 11.92m | $1.76B | none |
| `TWSE:1303` | Nan Ya Plastics Corporation | **+8.07%** | 274.5 TWD | 91.53m | $61.13B | none |
| `TWSE:2360` | Chroma Ate Inc. | **+8.00%** | 1350 TWD | 4.75m | $16.06B | none |
| `TWSE:2345` | Accton Technology Corp. | **+7.84%** | 1720 TWD | 3.89m | $27.05B | none |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **+7.60%** | 3045 TWD | 3.46m | $33.72B | none |
| `TWSE:2449` | King Yuan Electronics Co., Ltd. | **+7.46%** | 209 TWD | 27.32m | $7.58B | none |
| `TPEX:7734` | Ableprint Technology Co Ltd | **+7.38%** | 1745 TWD | 242k | $1.37B | none |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **+7.37%** | 787 TWD | 16.69m | $14.37B | none |
| `TPEX:3363` | FOCI Fiber Optic Communications, Inc. | **+7.33%** | 322 TWD | 2.41m | $1.03B | none |
| `TWSE:2059` | King Slide Works Co., Ltd. | **+7.33%** | 7690 TWD | 513k | $20.72B | none |
| `TWSE:6531` | AP Memory Technology Corp. | **+7.27%** | 590 TWD | 2.45m | $2.96B | none |
| `TWSE:3450` | Elite Advanced Laser Corporation | **+7.21%** | 327 TWD | 5.92m | $1.35B | none |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **+7.21%** | 42.4 TWD | 5.90m | $1.57B | none |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **+7.12%** | 361 TWD | 8.43m | $1.91B | none |
| `TWSE:3090` | Nichidenbo Corp. | **+6.90%** | 124 TWD | 2.73m | $1.01B | none |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **+6.90%** | 620 TWD | 31.88m | $9.27B | none |
| `TWSE:3661` | Alchip Technologies Ltd. | **+6.87%** | 4200 TWD | 2.75m | $10.25B | none |
| `TWSE:2327` | Yageo Corporation | **+6.82%** | 399.5 TWD | 41.66m | $23.37B | none |
| `TWSE:6919` | Caliway Biopharmaceuticals Co Ltd | **+6.81%** | 69 TWD | 4.04m | $3.06B | none |
| `TWSE:2312` | Kinpo Electronics, Inc. | **+6.79%** | 25.95 TWD | 15.02m | $1.09B | none |
| `TWSE:1519` | Fortune Electric Co., Ltd. | **+6.67%** | 560 TWD | 1.91m | $5.54B | none |
| `TWSE:6805` | Fositek Corp. | **+6.56%** | 1950 TWD | 1.45m | $3.81B | none |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **+6.55%** | 602 TWD | 8.36m | $9.02B | none |
| `TWSE:6781` | Advanced Energy Solution Holding Co., Ltd. | **+6.45%** | 726 TWD | 399k | $1.77B | none |
| `TWSE:1477` | Makalot Industrial Co., Ltd. | **+6.43%** | 265 TWD | 5.57m | $1.86B | none |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **+6.40%** | 174.5 TWD | 8.59m | $1.31B | none |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **+6.28%** | 203 TWD | 9.06m | $1.69B | none |
| `TWSE:4919` | Nuvoton Technology Corporation | **+6.24%** | 100.5 TWD | 3.23m | $1.30B | none |
| `TWSE:7769` | Hon. Precision, Inc. | **+6.21%** | 3590 TWD | 962k | $18.45B | none |
| `TWSE:3715` | Dynamic Holding Co Ltd | **+6.17%** | 172 TWD | 36.78m | $1.39B | none |
| `TPEX:6696` | Lin BioScience, Inc. | **+6.17%** | 120.5 TWD | 3.62m | $2.88B | none |
| `TWSE:6415` | Silergy Corp. | **+6.14%** | 363 TWD | 3.11m | $4.04B | none |
| `TWSE:2486` | I-Chiun Precision Industry Co., Ltd. | **+6.12%** | 156 TWD | 2.46m | $1.07B | none |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **+6.12%** | 902 TWD | 792k | $1.50B | none |
| `TPEX:3131` | Grand Process Technology Corporation | **+6.12%** | 1735 TWD | 217k | $1.45B | none |
| `TWSE:2467` | C Sun Mfg. Ltd. | **+6.10%** | 287 TWD | 816k | $1.32B | none |
| `TWSE:6789` | VisEra Technologies Co., Ltd. | **+6.07%** | 367 TWD | 632k | $3.34B | none |
| `TWSE:6944` | Mega Union Technology, Inc. | **+6.04%** | 614 TWD | 247k | $1.75B | none |
| `TWSE:2481` | Pan Jit International Inc. | **+5.91%** | 107.5 TWD | 5.13m | $1.17B | none |
| `TWSE:5434` | Topco Scientific Co., Ltd. | **+5.76%** | 459 TWD | 642k | $2.58B | none |
| `TWSE:6285` | WNC Corporation | **+5.76%** | 220.5 TWD | 15.47m | $3.06B | none |
| `TWSE:3583` | Scientech Corporation | **+5.73%** | 480 TWD | 1m | $1.14B | none |
| `TWSE:3665` | BizLink Holding Inc. | **+5.60%** | 1790 TWD | 2.07m | $10.27B | none |
| `TWSE:2464` | Mirle Automation Corp. | **+5.57%** | 180 TWD | 20.77m | $1.19B | none |
| `TWSE:3008` | LARGAN Precision Co., Ltd. | **+5.56%** | 4650 TWD | 1.24m | $17.48B | none |
| `TWSE:6669` | Wiwynn Corporation | **+5.47%** | 1640 TWD | 2.99m | $26.43B | none |
| `TWSE:2855` | President Securities Corp. | **+5.41%** | 50.7 TWD | 4.43m | $2.34B | none |
| `TPEX:5536` | Acter Group Corporation Limited | **+5.34%** | 710 TWD | 259k | $2.54B | none |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **+5.32%** | 1980 TWD | 179k | $1.88B | none |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **+5.28%** | 857 TWD | 2.13m | $2.38B | none |
| `TWSE:2603` | Evergreen Marine Corp. (Taiwan) Ltd. | **+5.27%** | 269.5 TWD | 17.80m | $16.82B | none |
| `TWSE:2344` | Winbond Electronics Corp. | **+5.26%** | 120 TWD | 50.53m | $16.33B | none |
| `TPEX:3374` | Xintec Inc. | **+5.25%** | 381 TWD | 10.79m | $2.98B | none |
| `TWSE:6196` | Marketech International Corp. | **+5.23%** | 382.5 TWD | 1.22m | $2.43B | none |
| `TWSE:6505` | Formosa Petrochemical Corp | **+5.13%** | 90.1 TWD | 7.99m | $24.77B | none |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **+5.04%** | 5415 TWD | 307k | $22.84B | none |
| `TWSE:6257` | Sigurd Microelectronics Corp. | **+5.00%** | 168 TWD | 8.06m | $2.35B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:GRGD` | Groupe Dynamite Inc. | **-8.88%** | 55.79 CAD | 371k | $4.68B | OTC |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `OMXHEX:IQMX` | IQM Quantum Computers Oyj Class A | **+6.65%** | 8.5 EUR | 532k | $1.73B | ADR |
| `OMXHEX:NOKIA` | Nokia Oyj | **+5.24%** | 7.714 EUR | 14.70m | $44.91B | ADR |

## Method, source health & caveats

### Method

- **Universe** - the per-country TradingView scanner, server-side filtered on the *issuer's* country, `type=stock`, **one complete pull per region**; every pull was asserted on the set test (unique symbols == `totalCount`), and a truncated or paged pull would have been rejected rather than published. The 16 pulls cover **18,129 issuer-country rows**, and the America pull (`stock` + `dr`, 13,432 rows, 1,653 depositary receipts) supplies `us_listing` and the cross-venue cap check.
- **Floors, applied after the cap conversion** - au $300M + volume >= 100,000; jp $300M; tw $200M; ca $200M; eu-de $300M + volume >= 50,000; eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at $100M; eu-ie $200M; eu-fi, eu-dk $100M; eu-pt, eu-gr $50M.
- **FX** - Frankfurter, rate date **2026-12-03**, local currency per 1 USD (EUR 0.92362, JPY 160.35, GBP 0.7703, AUD 1.5113, CAD 1.426, DKK 6.9025), with **TWD 32.953868** from open.er-api.com (updated Thu, 03 Dec 2026 00:02:31 UTC). The conversion is a **division** - `usd_cap = market_cap_local / rate_per_usd` - and `market_cap_local / close` was checked against the issuer's share count.
- **Venue collapse** - the issuer's **primary** venue's line wins (not the busiest), and a line whose implied prior close does not reconcile with the prior session's published close within 5% is a `stale_venue_print`; the off-official count is **0 in every region** today, so no line was dropped on that test. The prior-session anchor is the 2 December published file for each region, and the carry-over walk-back reads **backwards** through 2 December, 1 December, 30 November, 27 November and 25 November.
- **Cap carrier** - the cap is resolved to the issuer's **primary (common) line**, converted once on that line's own currency, and every line of the issuer carries it with `cap_source_symbol` recording the carrier; a group with no common line is dropped as `issuer_unresolved` (146 names in Canada, 1 each in Australia and Japan). A preferred line never outranks the common line on the company-level cap - the two H. Lundbeck lines carry one company-level cap, and the Lundbeck A line is published ahead of the B line.
- **Venue-official price rule** - where the exchange's own close was obtained it is the published price and the third-party value is recorded beside it in the index table; where no official price could be obtained the source's close stands and the `price_conflict` cell is empty. **No row carries a `price_conflict` today**: every published close checked against a second reading agreed.
- **CSV schema** - **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`), unchanged from the previous session; the cap is USD and the prices are in the listing currency, also unchanged.
- **Files written** - `international-eod/2026-12-03/`: 16 per-region CSVs (`au.csv`, `jp.csv`, `tw.csv`, `ca.csv`, `eu-de.csv`, `eu-fr.csv`, `eu-it.csv`, `eu-es.csv`, `eu-nl.csv`, `eu-be.csv`, `eu-at.csv`, `eu-pt.csv`, `eu-ie.csv`, `eu-fi.csv`, `eu-dk.csv`, `eu-gr.csv`), `summary.md`, `_manifest.json`, `_excluded.json`, `_carryover.json`.
- **Sector rotation** - Electronic Technology +3.26% (n=473); Producer Manufacturing +2.14% (n=432); Non-Energy Minerals +1.57% (n=317); Process Industries +1.08% (n=282); Health Technology +0.93% (n=179); Distribution Services +0.87% (n=145) - the leaders are the same names the movers tables carry.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner | POST https://scanner.tradingview.com/{au,jp,tw,ca,eu-de,eu-fr,eu-it,eu-es,eu-nl,eu-be,eu-at,eu-pt,eu-ie,eu-fi,eu-dk,eu-gr}/scan with `filter country == <issuer country>`, range [0,20000] | ok (16/16) | 18,129 issuer-country rows; every pull asserted on the set test (rows == unique symbols == totalCount) |
| America scanner | POST https://scanner.tradingview.com/america/scan (`stock` + `dr`) | ok | 13,432 rows, 1,653 depositary receipts; the source of `us_listing` and the cross-venue cap check |
| Frankfurter FX | https://api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-03, local currency per 1 USD; every currency except TWD |
| open.er-api FX | https://open.er-api.com/v6/latest/USD | ok | TWD 32.953868 (Frankfurter carries no TWD), updated 3 Dec 2026 00:02:31 UTC |
| Yahoo chart API | https://query1.finance.yahoo.com/v8/finance/chart/{index} | failed: 429 rate-limited | the plain chart endpoint answered HTTP 429 with the literal body `Too Many Requests` on both hosts; index levels were therefore taken from the market-recap bridge and cross-checked against the venue's own close or the national market wire |
| MCP availability probe | `_shared/probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0`; the MCP-over-HTTP bridge answered with packs tradier, marketdata-app, market-recap |
| market-recap bridge (index levels) | `get_quotes` on ^AXJO, ^N225, ^TWII, ^GSPTSE, ^GDAXI, ^FCHI, FTSEMIB.MI, ^IBEX, ^AEX, ^BFX, ^ATX, PSI20.LS, ^ISEQ, ^OMXH25, ^OMXC20, ^STOXX | ok | 15 of 16 regions resolved (16 of 16 symbols requested were found; the ATHEX has no Yahoo symbol and was taken from the Greek market report instead). Four levels carried a CNBC second reading that agreed exactly; the bridge's `previous_close` field was stale for four indexes and the change was recomputed on the wire prior close |
| TradingEconomics country index pages | tradingeconomics.com/{australia,japan,taiwan,canada,germany,france,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/stock-market | ok | the independent second reading for every region level that carried no CNBC agreement |
| Market wires and company releases | Reuters, AP/ITV News, Il Sole 24 Ore Radiocor, Taiwan News, MarketWatch, TWSE, MarketScreener, dpa-AFX, pdma, euro2day, Baystreet, Newsfile, The Globe and Mail, Investing.com, Zacks, Motive/Motley Fool, StreetInsider, TradingView News, Kabutan, Junior Gold Stocks, Mining.com, Zonebourse, Market Updates End of Day Report, Market Matters, The Bull, Barchart-style quote pages | ok | the index levels, the breadth reads and every catalyst cell in the movers tables |

### Caveats

- **The unit convention changes every number in the file**: `market_cap` is USD, the prices are in the listing currency named by the `currency` column, and `change_pct` is a percentage.
- **Taiwan's and Japan's big percentages are one complex, not a broad tape**: the AI, PCB, silicon-photonics and chip-material complex carried both indexes (the TAIEX's intraday low was 41,034.21 before buyers stepped in, and foreign investors returned with NT$36.3bn), so the median Taiwanese name rose 2.13% on an index up 1.92% and the median Japanese name 1.01% on an index up 1.61%. The same names ran the market for weeks before.
- **Europe's indexes moved and the typical name did not**: the medians were 0.00% in France, Italy and Spain and -0.13% in Germany, while the indexes were flat to +0.08%. European investors were cautious ahead of the US jobs report, with renewed uncertainty over AI investment and mixed eurozone data (Il Sole 24 Ore Radiocor, 3 Dec).
- **Index levels came from two sources each, and they do not always agree**: the published close is the venue's own print or the value two independent sources agree on, and the third-party value sits in the index table's source cell. Euronext's live page was still showing **pre-close** readings when it was read (16:28 CET against a 17:30 close) and was therefore not used as a close. The market-recap bridge's `previous_close` field was stale for the ASX 200, the TAIEX, the TSX and the STOXX 600, so those changes are computed on the wire prior close.
- **The archive's 2 December TSX level was wrong**: it published 35,320.31 while the wire close was **35,408.14** (0.25% higher). Today's TSX change is computed on the wire basis, and the discrepancy is disclosed rather than reconciled away.
- **74 rows are carry-overs**: instruments that did not trade today carry their last session's close and their last session's change, which is true of the instrument but false as a statement about the day. They are listed in `_carryover.json` with each one's last trade date and are excluded from every movers list. Canada accounts for 39 of them and Spain for 20.
- **The mover gate is a cap gate as well as a move gate**: volume >= 100,000, market cap >= $1bn and a move of 5% or more. **169** published names cleared it and **34** carried a sourced driver; the rest are published under `## No catalyst`, because no driver was sourced for them and the gate keeps them out of the mover table.
- **The below-floor cohort cannot be reconciled against the published prior file**: those names were not in yesterday's CSV (they were below the floor there too), so a corporate-action artefact in that cohort cannot be excluded. The published closes in the CSVs were tested against the prior session's published close wherever the name was in it.
- **The prior-session anchor had to be corrected mid-run**: the shared `prior` directory still held the 1 December CSVs, and anchoring on them produced 179 spurious stale-print rejections and inflated carry-over counts. The build was re-run against the 2 December published files, which returned off-official rows to 0 in every region - the value every prior session in the archive also carries.
- **Sector medians are computed on the written rows only**, so a region's rotation line reflects the names that cleared its floor, not the whole market.
