# Cron #05 eod-international-daily - Friday, 11 December 2026

**DEGRADED 1 - 16 international markets - market_cap in USD, prices in the listing currency**

> **This is a reconstruction, produced about 16 hours late.** The platform blocked the 16:30 ET fire on 11 December and the session was resumed on 12 December, so every number below is rebuilt for the **11 December session** from settled data - the venue's own close table, the market wires and Yahoo's published daily bars - rather than from a live pull at the fire hour. The session itself is intact; the timing is not.

## TL;DR

- **Asia was the epicentre and Europe the rim: the AI-financing rout took Taiwan -5.31% and Japan -3.76% while Europe closed 0.6% lower.** The TAIEX fell 2,065.73 points to **36,814.39**, the sixth-largest point drop in its history, with **137 limit-downs**; the **Nikkei lost 2,249.43 points to 57,564.61 (-3.76%)** and the TOPIX fell 115.37 to **3,779.24 (-2.96%)**. The same doubts hit Australia's miners - the **ASX 200 closed 221.7 points lower at 8,874.80 (-2.44%)** on the session low - and Europe's **STOXX 600 closed 0.64% lower at 643.67**, its worst level in two weeks, with energy (-4.3%) and banks (-2.1%) leading the decline. The one bright spot was oil: **Brent fell about 5% to its lowest since August** after the US House moved to curb the Iran war and Benjamin Netanyahu was ousted, and fuel-hungry airlines rallied. **4,256 names** were published across the 16 per-region CSVs.
- **The most consequential move was the collapse in the AI complex, and a US trader can reach the names that made it.** Taiwan's AI supply chain was wiped out - **TSMC -4.74%**, **MediaTek -8.17%**, **Delta -8.61%**, **Unimicron and Asia Vital Components limit-down**, **Alchip -9.5%**, **Elite Material -9.57%** - and Japan followed: **Kioxia -8.15%**, **Ibiden -8.43%**, **Resonac -9.87%**, **Advantest -5.61%**, **Sumitomo Electric -5.1%**. Several of those lines are directly reachable: **TSMC (ADR), ASE, ChipMOS, AUO and MediaTek's US lines all trade on NYSE or NASDAQ**, and the Japanese names carry ADRs too. The second leg was oil and energy: **Canadian Natural -5.27%**, **Suncor -5.25%**, **Cenovus -6.99%**, **Whitecap -7.12%** and **International Petroleum -9.84%**, all of them NYSE- or ADR-listed names. The counter-move was **Air France-KLM +7.23%, Ryanair +7.34% and Air Canada +7.78%** - fuel-cost-sensitive airlines bought the oil fall, and all three have US lines.
- **The caveat that changes how to read it: the index is not the typical name, and this file was rebuilt late.** Taiwan's published median was -4.43% against a TAIEX down 5.31% and Japan's median was -1.79% against a Nikkei down 3.76% - the published set is the large-cap core, so it cannot show the hundred-odd limit-downs that actually defined the session. And market_cap is converted to USD while open/high/low/close stay in the listing currency (JPY, TWD, CAD, EUR, AUD...), so a price column must never be compared across regions without the currency column. Finally, the US session that closed this day in rebounding (Dow -0.31%, Nasdaq +1.09%, the Philadelphia Semiconductor Index +4.24%) is not in this artifact - it belongs to the US EOD routine.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1541 | 1541 | 298 | $300M + vol >= 100,000 | 4 | 1219 | 19 | 1 | 0 | 1 | 0 |
| jp | 3 | 3896 | 3871 | 1367 | $300M | 3 | 2500 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2349 | 2349 | 832 | $200M | 58 | 1459 | 0 | 0 | 0 | 4 | 0 |
| ca | 3 | 4241 | 2693 | 583 | $200M | 58 | 1906 | 0 | 146 | 0 | 33 | 0 |
| eu-de | 1 | 4270 | 715 | 128 | $300M + vol >= 50,000 | 8 | 404 | 175 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 542 | 542 | 258 | $100M | 1 | 283 | 0 | 0 | 0 | 4 | 0 |
| eu-it | 1 | 375 | 375 | 175 | $100M | 2 | 198 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 228 | 228 | 131 | $100M | 23 | 74 | 0 | 0 | 0 | 19 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 74 | $100M | 1 | 27 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 52 | $100M | 0 | 14 | 0 | 0 | 0 | 0 | 0 |
| eu-pt | 1 | 31 | 31 | 26 | $50M | 0 | 5 | 0 | 0 | 0 | 0 | 0 |
| eu-ie | 1 | 19 | 19 | 15 | $200M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 190 | 190 | 105 | $100M | 3 | 82 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 132 | 132 | 82 | $50M | 0 | 50 | 0 | 0 | 0 | 2 | 0 |
| **total** | | 18193 | 13065 | **4256** | | 162 | 8305 | 194 | 148 | 0 | 68 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,256** against 4,241 on 10 December (+0.4%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **68 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| eu-ie | ISEQ All Share | 14,627.53 | +0.72% | 2026-12-11 | Yahoo's daily bar and quote metadata (14,627.53, +0.72%) |
| eu-be | BEL 20 | 6,169.20 | -0.34% | 2026-12-11 | Yahoo's daily bar and quote metadata (6,169.20, -0.34%) |
| eu-fr | CAC 40 | 8,230.29 | -0.37% | 2026-12-11 | Yahoo's daily bar and quote metadata (8,230.29, -0.37%); Investing's European close had the CAC down 0.8% in morning dealing |
| ca | S&P/TSX Composite | 34,712.00 | -0.38% | 2026-12-11 | Reuters' close report, 'TSX ends at two-week low on oil selloff, hawkish Fed outlook' (34,711.97); Yahoo's daily bar (34,712.00) agrees |
| eu-nl | AEX | 1,101.97 | -0.61% | 2026-12-11 | Yahoo's daily bar and quote metadata (1,101.97, -0.61%) |
| eu* | STOXX Europe 600 | 643.67 | -0.64% | 2026-12-11 | Reuters' close report, 'Europe's STOXX 600 ends at two-week low as energy and banks weigh' (643.67, -0.64%, -2% on the week), with Yahoo's daily bar agreeing exactly |
| eu-dk | OMX Copenhagen 20 | 1,664.46 | -0.72% | 2026-12-11 | Yahoo's 11 Dec daily bar (1,664.46); Yahoo carries no second bar for this index, so the prior close is the 10 December published close (1,676.49) |
| eu-pt | PSI 20 | 9,502.13 | -0.96% | 2026-12-11 | Yahoo's daily bar and quote metadata (9,502.13, -0.96%) |
| eu-es | IBEX 35 | 19,042.40 | -1.04% | 2026-12-11 | Yahoo's daily bar and quote metadata; Demócrata's European close had IAG leading the Ibex gains on lower Brent |
| eu-fi | OMX Helsinki 25 | 6,059.77 | -1.09% | 2026-12-11 | Yahoo's daily bar and quote metadata (6,059.77, -1.09%) |
| eu-it | FTSE MIB | 49,236.00 | -1.11% | 2026-12-11 | Yahoo's daily bar and quote metadata (49,236, -1.11%) |
| eu-de | DAX | 25,315.60 | -1.13% | 2026-12-11 | Yahoo's daily bar and quote metadata (25,315.60, -1.13%); Investing's European close had the DAX down 1.3% in morning dealing |
| au | S&P/ASX 200 | 8,874.80 | -2.44% | 2026-12-11 | Market Index's evening wrap (8,874.8, -221.7 points, -2.44%, a close on the session low), with the TradingView index print (XJO 8,874.8, -2.437%) and MarketScreener's 8,874.80 agreeing exactly |
| eu-at | ATX | 6,198.49 | -2.51% | 2026-12-11 | Yahoo's daily bar and quote metadata (6,198.49, -2.51%) |
| eu-gr | ATHEX General | 2,539.66 | -2.78% | 2026-12-11 | aftodioikisi's Athens close report (2,539.66, -72.52, -2.78%), the worst session in nine months and a close on the day's low, with easyinvest.gr and paraskhnio.gr agreeing; Yahoo carries no ATHEX symbol |
| jp* | TOPIX | 3,779.24 | -2.96% | 2026-12-11 | Nomura's TSE market page and 時事エクイティ (3,779.24, -115.37 points, -2.96%); Yahoo carries no TOPIX symbol |
| jp | Nikkei 225 | 57,564.61 | -3.76% | 2026-12-11 | Nomura's TSE market page (57,564.61, -2,249.43) and 時事エクイティ's close report agreeing; Yahoo's daily bar agrees exactly |
| tw | TAIEX | 36,814.39 | -5.31% | 2026-12-11 | TWSE's own close via 非凡新聘, udn money and cubelv's 台股盤後研究 (36,814.39, -2,065.73 points, -5.31%, turnover NT$576.2bn), with Yahoo's daily bar agreeing exactly |

The * rows are the two extra benchmarks the summary carries - the TOPIX (the broader Tokyo index) and the STOXX Europe 600 - so the 16 regional headlines and the 16 chat rows are the same numbers.

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 298 | -2.07% | 42 / 249 / 7 | -25.34% | +5.56% |
| jp | 1367 | -1.79% | 184 / 1160 / 23 | -14.48% | +26.09% |
| tw | 832 | -4.43% | 32 / 782 / 18 | -14.81% | +9.92% |
| ca | 583 | -0.04% | 233 / 293 / 57 | -10.20% | +11.67% |
| eu-de | 128 | -0.34% | 51 / 71 / 6 | -4.46% | +6.77% |
| eu-fr | 258 | +0.00% | 109 / 123 / 26 | -10.88% | +9.91% |
| eu-it | 175 | -0.24% | 67 / 96 / 12 | -21.53% | +5.69% |
| eu-es | 131 | -0.49% | 26 / 76 / 29 | -5.34% | +14.12% |
| eu-nl | 55 | -0.19% | 26 / 29 / 0 | -5.05% | +4.29% |
| eu-be | 74 | -0.30% | 28 / 40 / 6 | -4.35% | +2.94% |
| eu-at | 52 | -0.30% | 15 / 28 / 9 | -5.75% | +4.41% |
| eu-pt | 26 | +0.00% | 12 / 6 / 8 | -4.67% | +19.85% |
| eu-ie | 15 | +0.12% | 8 / 5 / 2 | -3.03% | +7.34% |
| eu-fi | 105 | -0.54% | 34 / 63 / 8 | -8.41% | +13.21% |
| eu-dk | 75 | -0.52% | 22 / 48 / 5 | -5.62% | +2.74% |
| eu-gr | 82 | -0.80% | 16 / 56 / 10 | -4.74% | +2.71% |

**The index move and the typical name disagree, and the published set hides the session's real breadth.** Taiwan's published median was -4.43% - 32 names up against 782 down - against a TAIEX down 5.31%, and the underlying tape was far worse: 137 names hit the limit-down, only 11 rose limit-up, and 1,840 shares fell against 150 higher. Japan's median was -1.79% with 184 names up against 1160 down against a Nikkei down 3.76%, and the TSE's own prime breadth was 1,342 decliners against 174 advancers. Canada's median was -0.04% against a TSX down only 0.38% - the index barely moved while the energy cohort was sold off - and Germany's was -0.34% against a DAX down 1.13%. Athens bucked the pattern in the other direction: the ATHEX lost 2.78% to 2,539.66, its worst session in nine months, while Dublin's ISEQ rose +0.12%.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to the No catalyst section. Of the **261** names that cleared the gate, **80** carry a sourced driver and are published below; the other **181** are in the No catalyst section. The cohorts carry **one** sourced driver each - the AI-financing rout for the Taiwanese and Japanese technology complex, the oil collapse for the Canadian energy cohort - not one company event per row.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:INA` | Ingenia Communities Group | **-25.34%** | 3.27 AUD | 28.79m | $1.17B | OTC | **The takeover premium unwound in a single session**: Avid Property Group confirmed it will not submit a binding offer for the company before the 15 December court hearing, and Ingenia separately declined Discovery Parks' A$1.09bn enterprise-value bid for its Ingenia Holidays business; the shares hit a six-year low of A$3.27 after an A$3.21 intraday low (Investing.com; The Bull, 11 Dec) |
| `ASX:EOS` | Electro Optic Systems Holdings Limited | **-9.95%** | 6.61 AUD | 3.67m | $1.06B | OTC | **A 3:29pm business update disappointed**: the unconditional order book reached A$1,420m at 1 December, but there has been **no progress on the conditions of the US$80m conditional contract in Korea** and the company is reviewing whether to continue with it; the shares were A$6.90 before the release and fell to A$6.52 in the five minutes after it (Samso's ASX market update, 11 Dec) |
| `ASX:BGL` | Bellevue Gold Limited | **-5.99%** | 1.57 AUD | 10.96m | $1.63B | ADR | **Gold miners led the ASX rout** as precious metals fell with the AI trade unwinding: the Gold sub-index (XGD) closed down 4.2%, the worst sector on the ASX, with Bellevue Gold -6.0%, Regis Resources -5.8% and Evolution Mining -5.3% (Market Index's evening wrap, 11 Dec) |
| `ASX:RRL` | Regis Resources Limited | **-5.75%** | 6.72 AUD | 4.27m | $3.53B | OTC | **Gold miners led the ASX rout** as precious metals fell with the AI trade unwinding: the Gold sub-index (XGD) closed down 4.2%, the worst sector on the ASX, with Bellevue Gold -6.0%, Regis Resources -5.8% and Evolution Mining -5.3% (Market Index's evening wrap, 11 Dec) |
| `ASX:PDI` | PDI Gold Limited | **-5.52%** | 4.79 AUD | 4.37m | $3.27B | OTC | **Gold miners led the ASX rout** as precious metals fell with the AI trade unwinding: the Gold sub-index (XGD) closed down 4.2%, the worst sector on the ASX, with Bellevue Gold -6.0%, Regis Resources -5.8% and Evolution Mining -5.3% (Market Index's evening wrap, 11 Dec) |
| `ASX:EVN` | Evolution Mining Limited | **-5.30%** | 12.68 AUD | 7.07m | $18.05B | ADR | **Gold miners led the ASX rout** as precious metals fell with the AI trade unwinding: the Gold sub-index (XGD) closed down 4.2%, the worst sector on the ASX, with Bellevue Gold -6.0%, Regis Resources -5.8% and Evolution Mining -5.3% (Market Index's evening wrap, 11 Dec) |
| `ASX:IGO` | IGO Limited | **-5.26%** | 4.5 AUD | 4.48m | $2.35B | none | **Gold miners led the ASX rout** as precious metals fell with the AI trade unwinding: the Gold sub-index (XGD) closed down 4.2%, the worst sector on the ASX, with Bellevue Gold -6.0%, Regis Resources -5.8% and Evolution Mining -5.3% (Market Index's evening wrap, 11 Dec) |
| `ASX:SFR` | Sandfire Resources Ltd | **-5.26%** | 18.02 AUD | 2.18m | $5.82B | ADR | **Miners led the ASX decline, critical minerals hardest hit**, as doubts over funding the AI boom collided with stubborn US inflation and bets on another Fed hike: Capstone Copper -8.16% and Fortescue -4.13% in the same wrap (Market Index, 11 Dec) |
| `ASX:NIC` | Nickel Industries Limited | **-5.17%** | 0.55 AUD | 9.03m | $1.65B | OTC | **Miners led the ASX decline, critical minerals hardest hit**, as doubts over funding the AI boom collided with stubborn US inflation and bets on another Fed hike: Capstone Copper -8.16% and Fortescue -4.13% in the same wrap (Market Index, 11 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:4088` | Air Water Inc. | **-14.48%** | 2771 JPY | 2.61m | $4.55B | NASDAQ | **Itochu became the largest shareholder and the dilution did the rest**: on 10 December Air Water announced a capital and business alliance with Itochu, which is buying about 6% from activist Aya Nomura and subscribing a ~¥100bn third-party allotment to hold 12.6%; the allotment dilutes EPS by about 7.47% and the stock lost the tender-offer premium it had carried, falling ¥469 to ¥2,771 (株探 and 会社四季報, 11 Dec) |
| `TSE:3563` | FOOD & LIFE COMPANIES LTD. | **-13.49%** | 5055 JPY | 9.21m | $8.24B | none | **Kura Sushi's guidance shock spilled over into its peers**: Kura Sushi reported FY26 operating profit of ¥5bn (-19.5% y/y) and guided FY27 to ¥1.7bn, 65.8% lower and about ¥4bn below consensus, and the negative surprise dragged FOOD&LIFE down with it (Fisco's 欄星日記, 11 Dec) |
| `TSE:3350` | Metaplanet Inc. | **-11.89%** | 126 JPY | 22.45m | $1.21B | ADR | **Bitcoin-linked**: the shares are the TSE's listed proxy for the crypto treasury trade, and bitcoin fell about 6.8% to $46,930 over 24 hours as the Fed's hike wiped risk appetite (株探 tagged the fall 盢遺貨相關; crypto market wrap, 11 Dec) |
| `TSE:141A` | TRIAL Holdings.Inc. | **-10.98%** | 3650 JPY | 1.77m | $3.13B | none | **November same-store sales fell year on year for the first time in eleven months**, per the monthly sales flash published on 10 December (株探's decliners ranking, 11 Dec) |
| `TSE:4004` | Resonac Holdings Corporation | **-9.87%** | 12835 JPY | 3.98m | $16.61B | OTC | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:6098` | Recruit Holdings Co., Ltd. | **-9.23%** | 16080 JPY | 5.16m | $152.33B | OTC | **Sold as a TOPIX core-30 heavyweight** in the index-wide AI and rate sell-off (株探's decliners ranking tags the name TOPIXコア30関連, 11 Dec) |
| `TSE:5016` | JX Advanced Metals Corporation | **-9.02%** | 1831 JPY | 23.61m | $11.83B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:5706` | Mitsui Kinzoku Co., Ltd. | **-8.47%** | 1161.5 JPY | 16.92m | $4.52B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:4062` | IBIDEN CO., LTD. | **-8.43%** | 5379 JPY | 28.92m | $20.63B | OTC | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:285A` | Kioxia Holdings Corporation | **-8.15%** | 8750 JPY | 112.49m | $97.30B | OTC | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:5801` | Furukawa Electric Co., Ltd. | **-7.59%** | 1961.5 JPY | 37.28m | $9.26B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:6525` | Kokusai Electric Corporation | **-6.93%** | 4690 JPY | 9.28m | $7.43B | OTC | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:3436` | SUMCO Corporation | **-6.45%** | 2095.5 JPY | 10.66m | $4.87B | OTC | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:6981` | Murata Manufacturing Co., Ltd. | **-6.35%** | 5103 JPY | 18.35m | $62.34B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:4188` | Mitsubishi Chemical Group Corporation | **-6.28%** | 1022 JPY | 6.81m | $9.19B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:5713` | Sumitomo Metal Mining Co., Ltd. | **-6.11%** | 6039 JPY | 2.74m | $10.88B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:4005` | Sumitomo Chemical Co., Ltd. | **-5.94%** | 448.4 JPY | 19.11m | $4.86B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:8377` | Hokuhoku Financial Group, Inc. | **-5.70%** | 662 JPY | 4.48m | $5.21B | none | **The banks fell on the same US-rate caution**: the Nomura close report names the 米利上げ警成 as one of the two reasons for the 2,200-point Nikkei drop, with next week's Bank of Japan decision among the central-bank tests the market is waiting for (Reuters; Nomura's TSE market page, 11 Dec) |
| `TSE:6857` | Advantest Corp. | **-5.61%** | 25500 JPY | 18.96m | $116.90B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:8308` | Resona Holdings, Inc. | **-5.57%** | 1906.5 JPY | 15.39m | $28.84B | OTC | **The banks fell on the same US-rate caution**: the Nomura close report names the 米利上げ警成 as one of the two reasons for the 2,200-point Nikkei drop, with next week's Bank of Japan decision among the central-bank tests the market is waiting for (Reuters; Nomura's TSE market page, 11 Dec) |
| `TSE:8309` | Sumitomo Mitsui Trust Group, Inc. | **-5.51%** | 1621.5 JPY | 12.32m | $29.36B | ADR | **The banks fell on the same US-rate caution**: the Nomura close report names the 米利上げ警成 as one of the two reasons for the 2,200-point Nikkei drop, with next week's Bank of Japan decision among the central-bank tests the market is waiting for (Reuters; Nomura's TSE market page, 11 Dec) |
| `TSE:7182` | Japan Post Bank Co., Ltd. | **-5.39%** | 2790 JPY | 10.84m | $65.40B | ADR | **The banks fell on the same US-rate caution**: the Nomura close report names the 米利上げ警成 as one of the two reasons for the 2,200-point Nikkei drop, with next week's Bank of Japan decision among the central-bank tests the market is waiting for (Reuters; Nomura's TSE market page, 11 Dec) |
| `TSE:7167` | Mebuki Financial Group, Inc. | **-5.28%** | 1301 JPY | 3.70m | $7.40B | none | **The banks fell on the same US-rate caution**: the Nomura close report names the 米利上げ警成 as one of the two reasons for the 2,200-point Nikkei drop, with next week's Bank of Japan decision among the central-bank tests the market is waiting for (Reuters; Nomura's TSE market page, 11 Dec) |
| `TSE:6501` | Hitachi, Ltd. | **-5.13%** | 5306 JPY | 16.78m | $156.90B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |
| `TSE:5802` | Sumitomo Electric Industries, Ltd. | **-5.10%** | 1423 JPY | 22.23m | $29.41B | ADR | **The AI-investment doubt and US-rate caution took the Tokyo technology and materials complex with it**: the Nikkei closed down 2,249.43 points at 57,564.61 (-3.76%) on 「AI投資疑忠や米利上げ警成」 (AI-investment doubts and caution on US rate rises), with TSE prime breadth 1,342 decliners against 174 advancers (Nomura's TSE market page and 時事エクイティ, 11 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **-10.00%** | 427.5 TWD | 4.79m | $7.57B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3037` | Unimicron Technology Corp. | **-9.99%** | 604 TWD | 11.77m | $32.75B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TPEX:6223` | MPI Corporation | **-9.95%** | 3980 TWD | 522k | $13.09B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:1303` | Nan Ya Plastics Corporation | **-9.92%** | 222.5 TWD | 40.12m | $59.23B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **-9.86%** | 2285 TWD | 2.20m | $30.24B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:2383` | Elite Material Co., Ltd. | **-9.57%** | 3590 TWD | 2.86m | $43.01B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3661` | Alchip Technologies Ltd. | **-9.50%** | 3765 TWD | 3.34m | $10.82B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TPEX:6147` | Chipbond Technology Corporation | **-9.29%** | 127 TWD | 21.37m | $3.15B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:2345` | Accton Technology Corp. | **-8.90%** | 1535 TWD | 5.27m | $28.86B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3008` | LARGAN Precision Co., Ltd. | **-8.89%** | 3895 TWD | 1.11m | $16.91B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:2308` | Delta Electronics, Inc. | **-8.61%** | 955 TWD | 17.52m | $82.07B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3711` | ASE Technology Holding Co., Ltd. | **-8.58%** | 490 TWD | 19.38m | $71.55B | ADR | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:2454` | MediaTek Inc | **-8.17%** | 3485 TWD | 10.19m | $183.26B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3035` | Faraday Technology Corp. | **-7.84%** | 170.5 TWD | 4.93m | $1.46B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **-7.45%** | 4720 TWD | 2.45m | $22.52B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:2344` | Winbond Electronics Corp. | **-7.34%** | 101 TWD | 54.04m | $15.56B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |
| `TWSE:2408` | Nanya Technology Corporation | **-6.77%** | 303 TWD | 32.24m | $33.84B | none | **Taiwan's AI supply chain was the epicentre of the AI-financing rout**: the TAIEX fell 2,065.73 points (-5.31%) to 36,814.39, the sixth-largest point drop in its history, with 137 limit-downs and only 11 limit-ups across the two boards; TSMC fell NT$100 to NT$2,010 (-4.74%) and alone dragged roughly 760 points off the index, and the three institutional investors sold a net NT$70.79bn with foreign investors pulling NT$50.19bn (非凡新聘; udn money; cubelv's 台股盤後研究, 11 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:TVK` | TerraVest Industries, Inc. | **+10.88%** | 135.43 CAD | 300k | $1.85B | OTC | **Fourth-quarter and fiscal-2026 results**: Q4 sales of $553,285 against $419,409 a year earlier and full-year sales of $1,865,094 against $1,371,151, with a 12.5% dividend increase and board changes announced alongside (TerraVest's own release, 11 Dec) |
| `TSX:IPCO` | International Petroleum Corp. (British Columbia) | **-9.84%** | 33.52 CAD | 472k | $2.89B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:SHOP` | Shopify, Inc. Class A | **+9.74%** | 231.45 CAD | 3.29m | $189.11B | NASDAQ | **JPMorgan named Shopify one of its three top internet picks for 2027** (alongside Alphabet and Amazon), on the view that 2027 is the trough for hyperscaler free cash flow, and Meta's Muse AI agent - with Shop Pay checkout built in - had topped the free iPhone app charts in all 27 EU countries; the US line closed +10.31% at $161.28 (Yahoo Finance / Fizland; The Globe and Mail, 11 Dec) |
| `TSX:SOIL` | Saturn Oil & Gas Inc. | **-8.41%** | 7.51 CAD | 1.45m | $1.01B | ADR | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:AC` | Air Canada | **+7.78%** | 26.04 CAD | 5m | $4.26B | OTC | **The top gainer on the TSX** as fuel costs fell with the oil collapse - the Reuters TSX wrap had Air Canada at +7.82% leading the index (Reuters, 11 Dec) |
| `TSX:VET` | Vermilion Energy Inc. | **-7.77%** | 14.25 CAD | 1.51m | $1.63B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:PD` | Precision Drilling Corporation | **-7.74%** | 125.88 CAD | 116k | $1.19B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:BTE` | Baytex Energy Corp. | **-7.43%** | 5.36 CAD | 6.69m | $2.72B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:SCR` | Strathcona Resources Ltd. | **-7.27%** | 32.26 CAD | 1.12m | $5.19B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:PXT` | Parex Resources Inc. | **-7.19%** | 18.71 CAD | 1.61m | $1.35B | ADR | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:WCP` | Whitecap Resources Inc. | **-7.12%** | 15.78 CAD | 8.84m | $14.37B | ADR | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:CVE` | Cenovus Energy Inc. | **-6.99%** | 36.87 CAD | 7.90m | $50.81B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:SDE` | Spartan Delta Corp | **-6.75%** | 13.26 CAD | 2.74m | $2.04B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:TNZ` | Tenaz Energy Corp | **-6.70%** | 42.45 CAD | 298k | $1.05B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:TVE` | Tamarack Valley Energy Ltd. | **-6.35%** | 11.8 CAD | 2.65m | $6.22B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:POU` | Paramount Resources Ltd. Class A | **-6.34%** | 28.68 CAD | 812k | $3.12B | ADR | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:IMO` | Imperial Oil Limited | **-5.81%** | 163.99 CAD | 949k | $57.28B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:CEU` | CES Energy Solutions Corp. | **-5.57%** | 18.47 CAD | 466k | $2.83B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:KEL` | Kelt Exploration Ltd. | **-5.29%** | 12.9 CAD | 1.74m | $1.93B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:CNQ` | Canadian Natural Resources Limited | **-5.27%** | 63.64 CAD | 25.35m | $95.29B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:SU` | Suncor Energy Inc. | **-5.25%** | 92.33 CAD | 5.96m | $78.19B | NYSE | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:CJ` | Cardinal Energy Ltd. | **-5.23%** | 10.51 CAD | 1.21m | $1.36B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |
| `TSX:PSK` | PrairieSky Royalty Ltd | **-5.18%** | 34.44 CAD | 593k | $5.88B | OTC | **The oil collapse - the day's second macro leg**: Brent fell about 5% to its lowest since August after the US House narrowly backed a resolution to stop the US-Israeli war on Iran unless Congress authorises hostilities, and former army chief Gadi Eisenkot ousted Benjamin Netanyahu as prime minister, eroding the geopolitical risk premium built into crude since March; the Fed's hawkish path, a stronger dollar and soft 2027 demand did the rest (Reuters, 11 Dec: Brent -5.05% to $85.63 at 10:30 GMT, WTI -5.16% to $77.68; the settlement was Brent $84.77 and WTI $77.20, a four-month low) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:AF` | Air France-KLM SA | **+7.23%** | 16.245 EUR | 3.53m | $4.30B | ADR | **Fuel-cost-sensitive airlines were the session's winners** as oil broke below $85 for the first time since August: Reuters reported Lufthansa +7.3% and Ryanair +4.5% topping the benchmark (the venue lines in this file close +4.47% and +7.34%); the ADR lines followed - Air France-KLM +7.30% and Ryanair's RYAAY +6.95% at $59.54 (Reuters; MarketWatch, 11 Dec) |
| `EURONEXT:MAU` | Etablissements Maurel & Prom SA | **-5.78%** | 6.115 EUR | 283k | $1.38B | none | **Oil services paid for the oil collapse**: Brent's 5% drop to its lowest since August, driven by the US House vote on the Iran war and Netanyahu's ouster, took the energy complex down with it (Reuters, 11 Dec) |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:AGN` | Aegon Ltd. | **-5.05%** | 7.448 EUR | 11.54m | $12.75B | ADR | **European banks were sold off as investors reassessed the rate outlook**: the STOXX 600 banking index closed at its lowest in over two weeks, down 2.1%, with Eurobank -4.2% and Standard Chartered -3.1% (Reuters, 11 Dec) |

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `VIE:OMV` | OMV Aktiengesellschaft | **-5.38%** | 66 EUR | 447k | $24.68B | ADR | **European energy led the sectoral declines**: the STOXX 600 energy index fell 4.3% as oil prices hit their lowest since August (Reuters, 11 Dec) |

### eu-ie

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:RYA` | Ryanair Holdings PLC | **+7.34%** | 27.35 EUR | 4.29m | $28.56B | ADR | **Fuel-cost-sensitive airlines were the session's winners** as oil broke below $85 for the first time since August: Reuters reported Lufthansa +7.3% and Ryanair +4.5% topping the benchmark (the venue lines in this file close +4.47% and +7.34%); the ADR lines followed - Air France-KLM +7.30% and Ryanair's RYAAY +6.95% at $59.54 (Reuters; MarketWatch, 11 Dec) |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:FIA1S` | Finnair Oyj | **+8.66%** | 6.275 EUR | 944k | $1.28B | OTC | **Fuel-cost-sensitive airlines were the session's winners** as oil broke below $85 for the first time since August: Reuters reported Lufthansa +7.3% and Ryanair +4.5% topping the benchmark (the venue lines in this file close +4.47% and +7.34%); the ADR lines followed - Air France-KLM +7.30% and Ryanair's RYAAY +6.95% at $59.54 (Reuters; MarketWatch, 11 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -25% or a +26% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:GSE | Gulf Stream Energy Ltd | **+100.00%** | 0.002 | 1.02m | $4.18M | below the au cap floor |
| ASX:SPX | Spenda Limited | **+50.00%** | 0.003 | 2.59m | $2.43M | below the au cap floor |
| ASX:ENT | Enterprise Metals Limited | **+50.00%** | 0.003 | 200k | $3.13M | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:3133 | Kaihan Co., Ltd. | **+42.86%** | 40 | 11.57m | $12.09M | below the jp cap floor |
| TSE:4370 | Mobilus Corporation | **-22.86%** | 270 | 1.37m | $13.33M | below the jp cap floor |
| TSE:4438 | Welby Inc. | **+22.70%** | 346 | 1.30m | $14.93M | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6819 | Oriental System Technology Inc | **-17.56%** | 33.8 | 289k | $48.93M | below the tw cap floor |
| TPEX:7959 | Full Chain Materials Int'l Co., Ltd. | **-15.38%** | 51.7 | 280k | $99.76M | below the tw cap floor |
| TPEX:2256 | oToBrite Electronic,Inc. | **-12.23%** | 48.8 | 336k | $71.49M | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:SPFY.X | Spacefy, Inc. | **+200.00%** | 0.015 | 212k | $475.24K | below the ca cap floor |
| CSE:ASEP | ASEP Medical Holdings Inc | **+114.29%** | 0.15 | 126k | $1.66M | below the ca cap floor |
| CSE:WDGY | Wedgemount Resources Corp. | **+60.00%** | 0.04 | 214k | $1.20M | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:HGEA | hGears AG | **-14.13%** | 0.316 | 155k | $4.14M | below the eu-de cap floor |
| XETR:CA1 | Circus SE | **-11.97%** | 1.236 | 126k | $40.42M | below the eu-de cap floor |
| XETR:BRNK | BRANICKS Group AG | **-5.67%** | 0.416 | 165k | $40.18M | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALHPI | Hopium S.A. | **+28.57%** | 0.0027 | 103.09m | $3.77M | below the eu-fr cap floor |
| EURONEXT:ALKAL | Kalray SA | **+19.27%** | 3.435 | 515k | $59.16M | below the eu-fr cap floor |
| EURONEXT:ALNEV | Neovacs SA | **-9.48%** | 0.021 | 1.45m | $45.73K | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:YOLO | Yolo Group S.P.A. | **-24.62%** | 0.3 | 502k | $9.49M | below the eu-it cap floor |
| MIL:MTV | Mondo TV S.p.A. | **-10.96%** | 0.013 | 6.58m | $7.92M | below the eu-it cap floor |
| MIL:ENY | Energy SpA | **-6.39%** | 0.366 | 204k | $24.48M | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:CITY | Club De Futbol Intercity SAD | **+7.14%** | 0.009 | 54.59m | $3.69M | below the eu-es cap floor |
| BME:SAI | Substrate Artificial Intelligence SA | **-6.69%** | 0.0223 | 7.52m | $23.48M | below the eu-es cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:SIFG | Sif Holding N.V. | **-8.33%** | 2.31 | 111k | $81.50M | below the eu-nl cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **-10.00%** | 0.0036 | 6.01m | $1.00M | below the eu-be cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:SBI | Sunborn International Plc | **+10.68%** | 0.0622 | 210k | $34.58M | below the eu-fi cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:PEG | Pharma Equity Group A/S Class A | **+8.00%** | 0.081 | 149k | $13.33M | below the eu-dk cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move that covers their own business - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:MSB` | Mesoblast Limited | **-9.19%** | 1.63 AUD | 6.09m | $1.53B | ADR |
| `ASX:SGM` | Sims Ltd. | **-5.55%** | 19.39 AUD | 635k | $2.58B | ADR |
| `ASX:PYC` | PYC Therapeutics Limited | **-5.44%** | 1.565 AUD | 3.89m | $1.06B | OTC |
| `ASX:MP1` | Megaport Ltd. | **-5.41%** | 12.76 AUD | 3m | $2.09B | OTC |
| `ASX:ZIP` | Zip Co Ltd. | **-5.34%** | 9.58 AUD | 3.09m | $1.65B | OTC |
| `ASX:REA` | REA Group Ltd | **-5.23%** | 156.37 AUD | 189k | $14.11B | none |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:2492` | Infomart Corporation | **-9.62%** | 695 JPY | 2.19m | $1.27B | none |
| `TSE:446A` | Northsand,Inc. | **-8.78%** | 2887 JPY | 1.24m | $1.35B | none |
| `TSE:3697` | SHIFT, Inc. | **-8.68%** | 1158 JPY | 5.88m | $2.10B | none |
| `TSE:6532` | BayCurrent, Inc | **-7.99%** | 14285 JPY | 3.06m | $14.45B | OTC |
| `TSE:3769` | GMO Payment Gateway, Inc. | **-7.86%** | 7211 JPY | 731k | $3.68B | none |
| `TSE:4588` | Oncolys BioPharma, Inc. | **-7.72%** | 9560 JPY | 1.48m | $1.91B | none |
| `TSE:6787` | Meiko Electronics Co., Ltd. | **-7.58%** | 9260 JPY | 2.56m | $3.27B | none |
| `TSE:4704` | Trend Micro Incorporated | **-7.35%** | 7755 JPY | 2.56m | $6.82B | ADR |
| `TSE:6871` | Micronics Japan Co., Ltd. | **-7.22%** | 9436 JPY | 1.41m | $2.42B | OTC |
| `TSE:6590` | Shibaura Mechatronics Corp. | **-7.16%** | 2322 JPY | 1.57m | $1.07B | none |
| `TSE:268A` | Rigaku Holdings Corporation | **-6.85%** | 1237 JPY | 2.01m | $1.87B | ADR |
| `TSE:6834` | Seikoh Giken Co., Ltd. | **-6.82%** | 4030 JPY | 624k | $1.25B | none |
| `TSE:6490` | PILLAR Corporation | **-6.74%** | 9970 JPY | 116k | $1.57B | OTC |
| `TSE:4373` | Simplex Holdings,Inc. | **-6.41%** | 1271 JPY | 1.04m | $2.00B | none |
| `TSE:5714` | DOWA HOLDINGS CO., LTD. | **-6.38%** | 7224 JPY | 940k | $2.85B | none |
| `TSE:5393` | Nichias Corporation | **-6.34%** | 2956 JPY | 622k | $3.71B | none |
| `TSE:4186` | Tokyo Ohka Kogyo Co., Ltd. | **-6.25%** | 6837 JPY | 1.39m | $5.60B | none |
| `TSE:9627` | Ain Holdings Inc. | **+6.23%** | 5630 JPY | 289k | $1.16B | none |
| `TSE:2531` | TAKARA HOLDINGS INC. | **-6.20%** | 2585.5 JPY | 463k | $3.34B | none |
| `TSE:8050` | SEIKO GROUP CORPORATION | **-6.20%** | 8096 JPY | 649k | $4.43B | none |
| `TSE:5711` | Mitsubishi Materials Corp. | **-6.07%** | 3619 JPY | 1.87m | $3.12B | none |
| `TSE:7936` | Asics Corporation | **-6.01%** | 4083 JPY | 4.74m | $18.14B | OTC |
| `TSE:6976` | Taiyo Yuden Co., Ltd. | **-6.00%** | 7070 JPY | 21m | $6.20B | ADR |
| `TSE:8524` | North Pacific Bank, Ltd. | **-5.97%** | 1023 JPY | 1.84m | $2.48B | none |
| `TSE:4733` | OBIC Business Consultants Co., Ltd. | **-5.96%** | 10415 JPY | 314k | $5.16B | none |
| `TSE:4099` | SHIKOKU KASEI HOLDINGS CORPORATION | **-5.95%** | 2040 JPY | 546k | $1.16B | none |
| `TSE:6432` | Takeuchi Mfg.Co., Ltd. | **-5.90%** | 6700 JPY | 344k | $2.11B | none |
| `TSE:5344` | MARUWA CO., LTD. | **-5.83%** | 43490 JPY | 174k | $3.53B | none |
| `TSE:6951` | JEOL Ltd. | **-5.82%** | 6878 JPY | 317k | $2.31B | none |
| `TSE:9983` | FAST RETAILING CO., LTD. | **-5.72%** | 75270 JPY | 1.73m | $155.67B | ADR |
| `TSE:6814` | Furuno Electric Co., Ltd. | **-5.65%** | 7680 JPY | 190k | $1.59B | none |
| `TSE:3994` | Money Forward, Inc. | **-5.61%** | 5874 JPY | 450k | $2.14B | none |
| `TSE:6454` | Max Co., Ltd. | **-5.51%** | 1766 JPY | 328k | $2.16B | none |
| `TSE:6890` | Ferrotec Corporation | **-5.50%** | 6422 JPY | 1.91m | $2.28B | OTC |
| `TSE:6724` | Seiko Epson Corp. | **-5.31%** | 2799.5 JPY | 2.04m | $5.87B | ADR |
| `TSE:8544` | Keiyo Bank, Ltd. | **-5.30%** | 1912 JPY | 349k | $1.45B | none |
| `TSE:8392` | Oita Bank, Ltd. | **-5.30%** | 2055 JPY | 295k | $1.05B | none |
| `TSE:7581` | Saizeriya Co., Ltd. | **-5.27%** | 8090 JPY | 774k | $2.59B | none |
| `TSE:6526` | Socionext Inc. | **-5.26%** | 1665.5 JPY | 4.70m | $1.96B | none |
| `TSE:3132` | MACNICA HOLDINGS INC. | **-5.25%** | 3159 JPY | 1.24m | $3.69B | none |
| `TSE:6963` | ROHM Company Limited | **-5.24%** | 2927 JPY | 2.97m | $7.40B | none |
| `TSE:7966` | Lintec Corporation | **-5.24%** | 5240 JPY | 259k | $2.34B | none |
| `TSE:8522` | Bank of Nagoya, Ltd. | **-5.24%** | 5240 JPY | 195k | $1.69B | none |
| `TSE:485A` | PowerX, Inc. | **-5.23%** | 1540 JPY | 2.79m | $1.18B | none |
| `TSE:9107` | Kawasaki Kisen Kaisha, Ltd. | **-5.15%** | 3073 JPY | 3.25m | $11.59B | none |
| `TSE:6278` | Union Tool Co. | **-5.13%** | 10170 JPY | 261k | $1.30B | none |
| `TSE:3097` | Monogatari Corporation | **-5.10%** | 5210 JPY | 388k | $1.34B | none |
| `TSE:4443` | Sansan, Inc. | **-5.08%** | 1794 JPY | 1.16m | $1.49B | OTC |
| `TSE:6645` | OMRON Corporation | **-5.08%** | 4784 JPY | 1.38m | $6.15B | ADR |
| `TSE:4203` | Sumitomo Bakelite Co., Ltd. | **-5.05%** | 7178 JPY | 544k | $3.85B | OTC |
| `TSE:2802` | Ajinomoto Co., Inc. | **-5.03%** | 4154 JPY | 4.17m | $25.39B | ADR |
| `TSE:6807` | Japan Aviation Electronics Industry, Limited | **-5.02%** | 2345 JPY | 427k | $1.06B | none |
| `TSE:3407` | Asahi Kasei Corporation | **-5.02%** | 1533 JPY | 4.77m | $13.38B | ADR |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:7965` | Kuen Tong Technology Co., Ltd. | **-11.80%** | 785 TWD | 204k | $1.05B | none |
| `TPEX:5274` | ASPEED Technology, Inc. | **-9.99%** | 10725 TWD | 355k | $14.95B | none |
| `TWSE:7769` | Hon. Precision, Inc. | **-9.98%** | 2750 TWD | 741k | $16.62B | none |
| `TWSE:2467` | C Sun Mfg. Ltd. | **-9.98%** | 261.5 TWD | 742k | $1.42B | none |
| `TPEX:7856` | Hermes Testing Solutions Inc. | **-9.97%** | 1535 TWD | 242k | $1.70B | none |
| `TWSE:3443` | Global Unichip Corp. | **-9.97%** | 5915 TWD | 370k | $26.62B | none |
| `TWSE:6531` | AP Memory Technology Corp. | **-9.97%** | 438 TWD | 2.15m | $2.61B | none |
| `TWSE:3450` | Elite Advanced Laser Corporation | **-9.97%** | 262 TWD | 1.45m | $1.28B | none |
| `TPEX:3163` | Browave Corporation | **-9.96%** | 379.5 TWD | 1.39m | $1.21B | none |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **-9.96%** | 239.5 TWD | 1.84m | $1.22B | none |
| `TWSE:2059` | King Slide Works Co., Ltd. | **-9.96%** | 5875 TWD | 241k | $18.80B | none |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **-9.96%** | 203.5 TWD | 20.94m | $8.43B | none |
| `TPEX:6274` | Taiwan Union Technology Corporation | **-9.95%** | 597 TWD | 4.16m | $6.00B | none |
| `TWSE:3026` | Holy Stone Enterprise Co., Ltd. | **-9.95%** | 353 TWD | 2.88m | $1.97B | none |
| `TWSE:2481` | Pan Jit International Inc. | **-9.95%** | 85.1 TWD | 4.90m | $1.09B | none |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **-9.94%** | 2130 TWD | 253k | $2.35B | none |
| `TWSE:2492` | Walsin Technology Corporation | **-9.94%** | 213 TWD | 6.29m | $3.46B | none |
| `TWSE:6805` | Fositek Corp. | **-9.94%** | 1405 TWD | 315k | $3.23B | none |
| `TWSE:8046` | Nan Ya Printed Circuit Board Corporation | **-9.93%** | 553 TWD | 5.09m | $12.00B | none |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **-9.93%** | 816 TWD | 1.13m | $2.50B | none |
| `TWSE:2327` | Yageo Corporation | **-9.93%** | 331 TWD | 22.25m | $22.88B | none |
| `TWSE:6442` | EZconn Corp. | **-9.93%** | 898 TWD | 795k | $2.38B | none |
| `TWSE:6515` | WinWay Technology Co., Ltd. | **-9.93%** | 3175 TWD | 133k | $3.89B | none |
| `TWSE:6213` | ITEQ Corporation | **-9.92%** | 463 TWD | 2.24m | $5.65B | none |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **-9.91%** | 627 TWD | 1.19m | $2.49B | none |
| `TPEX:3105` | Win Semiconductors Corp. | **-9.91%** | 509 TWD | 13.01m | $7.22B | none |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **-9.91%** | 709 TWD | 1.30m | $2.29B | none |
| `TPEX:6182` | Wafer Works Corp. | **-9.91%** | 59.1 TWD | 10.32m | $1.24B | none |
| `TPEX:3131` | Grand Process Technology Corporation | **-9.90%** | 1320 TWD | 213k | $1.32B | none |
| `TWSE:6789` | VisEra Technologies Co., Ltd. | **-9.89%** | 296 TWD | 844k | $3.16B | none |
| `TWSE:4958` | Zhen Ding Technology Holding Limited | **-9.88%** | 310 TWD | 9.85m | $11.79B | none |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **-9.87%** | 648 TWD | 6.33m | $11.41B | none |
| `TWSE:2049` | HIWIN Technologies Corp. | **-9.87%** | 287.5 TWD | 5.32m | $3.41B | none |
| `TPEX:4979` | Luxnet Corporation | **-9.86%** | 297 TWD | 1.87m | $1.42B | none |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **-9.86%** | 260.5 TWD | 4.61m | $2.13B | none |
| `TPEX:3374` | Xintec Inc. | **-9.86%** | 292.5 TWD | 2.60m | $2.66B | none |
| `TWSE:3167` | Ta Liang Technology Co., Ltd. | **-9.85%** | 558 TWD | 1.48m | $1.68B | none |
| `TWSE:8150` | ChipMOS Technologies, Inc. | **-9.84%** | 63.2 TWD | 7.84m | $1.49B | ADR |
| `TWSE:2360` | Chroma Ate Inc. | **-9.82%** | 1010 TWD | 815k | $14.34B | none |
| `TWSE:2455` | Visual Photonics Epitaxy Co., Ltd. | **-9.79%** | 299.5 TWD | 2.95m | $1.88B | none |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **-9.76%** | 1525 TWD | 422k | $5.19B | none |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **-9.76%** | 171 TWD | 1.50m | $2.22B | none |
| `TWSE:2464` | Mirle Automation Corp. | **-9.76%** | 166.5 TWD | 11.79m | $1.28B | none |
| `TWSE:3665` | BizLink Holding Inc. | **-9.76%** | 1295 TWD | 1.13m | $8.66B | none |
| `TPEX:7828` | Innostar Service Inc | **-9.74%** | 1205 TWD | 150k | $1.64B | none |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **-9.70%** | 135 TWD | 2.89m | $1.19B | none |
| `TWSE:1560` | Kinik Co. | **-9.69%** | 634 TWD | 909k | $3.23B | none |
| `TWSE:2486` | I-Chiun Precision Industry Co., Ltd. | **-9.64%** | 126.5 TWD | 1.89m | $1.02B | none |
| `TWSE:3563` | MACHVISION, Inc. | **-9.60%** | 494.5 TWD | 339k | $1.06B | none |
| `TWSE:8210` | Chenbro Micom Co., Ltd. | **-9.59%** | 410 TWD | 776k | $1.71B | none |
| `TWSE:6257` | Sigurd Microelectronics Corp. | **-9.57%** | 137 TWD | 6.27m | $2.22B | none |
| `TWSE:6139` | L&K Engineering Co. Ltd. | **-9.48%** | 535 TWD | 1.24m | $4.21B | none |
| `TWSE:3583` | Scientech Corporation | **-9.33%** | 379 TWD | 760k | $1.05B | none |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **-9.32%** | 1410 TWD | 1.54m | $3.24B | none |
| `TWSE:3533` | Lotes Co., Ltd | **-9.32%** | 1410 TWD | 1.22m | $5.29B | none |
| `TWSE:6196` | Marketech International Corp. | **-9.28%** | 313 TWD | 808k | $2.30B | none |
| `TWSE:2449` | King Yuan Electronics Co., Ltd. | **-9.17%** | 163.5 TWD | 11.21m | $6.99B | none |
| `TWSE:2404` | United Integrated Services Co., Ltd. | **-8.90%** | 880 TWD | 1.73m | $5.57B | none |
| `TWSE:4763` | Jinan Acetate Chemical Co., Ltd. | **-8.88%** | 30.8 TWD | 9.16m | $1.01B | none |
| `TPEX:5289` | Innodisk Corp. | **-8.77%** | 728 TWD | 1.16m | $2.37B | none |
| `TWSE:7610` | LIANYOU METALS CO.,LTD. | **-8.68%** | 705 TWD | 631k | $1.36B | none |
| `TWSE:5269` | Asmedia Technology Inc. | **-8.48%** | 1025 TWD | 355k | $2.51B | none |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **-8.42%** | 168.5 TWD | 3.54m | $1.63B | none |
| `TWSE:6271` | Tong Hsing Electronic Industries ,Ltd. | **-8.31%** | 198.5 TWD | 3.52m | $1.37B | none |
| `TWSE:3481` | Innolux Corp. | **-8.30%** | 30.95 TWD | 71.14m | $8.15B | none |
| `TWSE:3030` | Test Research, Inc. | **-8.28%** | 199.5 TWD | 806k | $1.55B | none |
| `TWSE:9933` | CTCI Corporation | **-8.16%** | 57.4 TWD | 15.10m | $1.82B | none |
| `TWSE:1326` | Formosa Chemicals & Fibre Corporation | **-8.15%** | 57.5 TWD | 15.53m | $11.07B | none |
| `TWSE:6890` | Lai Yih Footwear Co., Ltd. | **-8.12%** | 124.5 TWD | 1.05m | $1.03B | none |
| `TWSE:5434` | Topco Scientific Co., Ltd. | **-8.04%** | 394.5 TWD | 691k | $2.54B | none |
| `TPEX:6488` | GlobalWafers Co., Ltd. | **-8.01%** | 505 TWD | 4.91m | $8.73B | none |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **-7.96%** | 104 TWD | 29.97m | $2.10B | none |
| `TWSE:3042` | TXC Corporation | **-7.66%** | 114.5 TWD | 2.41m | $1.29B | none |
| `TWSE:6944` | Mega Union Technology, Inc. | **-7.59%** | 536 TWD | 351k | $1.75B | none |
| `TWSE:6239` | Powertech Technology Inc. | **-7.56%** | 189.5 TWD | 8.89m | $4.64B | none |
| `TWSE:2337` | Macronix International Co., Ltd. | **-7.53%** | 61.4 TWD | 21.27m | $3.96B | none |
| `TPEX:8299` | Phison Electronics Corp. | **-7.51%** | 1540 TWD | 2.02m | $11.15B | none |
| `TPEX:4749` | Advanced Echem Materials Company Limited | **-7.46%** | 583 TWD | 442k | $1.80B | none |
| `TPEX:3264` | Ardentec Corporation | **-7.45%** | 149 TWD | 7.91m | $2.31B | none |
| `TWSE:6505` | Formosa Petrochemical Corp | **-7.41%** | 77.5 TWD | 25.38m | $24.11B | none |
| `TWSE:6781` | Advanced Energy Solution Holding Co., Ltd. | **-7.38%** | 602 TWD | 530k | $1.68B | none |
| `TWSE:2379` | Realtek Semiconductor Corp | **-7.35%** | 643 TWD | 4.85m | $10.82B | none |
| `TWSE:6409` | Voltronic Power Technology Corp. | **-7.32%** | 709 TWD | 166k | $2.03B | none |
| `TWSE:1802` | Taiwan Glass Industry Corp. | **-7.28%** | 59.9 TWD | 186.58m | $5.68B | none |
| `TWSE:1717` | Eternal Materials Co., Ltd. | **-7.27%** | 48.5 TWD | 3.19m | $1.87B | none |
| `TWSE:6770` | Powerchip Semiconductor Manufacturing Corp. | **-7.17%** | 47.25 TWD | 48.49m | $7.26B | none |
| `TWSE:3019` | Asia Optical Co., Inc. | **-7.14%** | 110.5 TWD | 2.49m | $1.00B | none |
| `TWSE:3006` | Elite Semiconductor Microelectronics Technology Inc. | **-7.09%** | 183.5 TWD | 5.75m | $1.70B | none |
| `TPEX:3260` | ADATA Technology Co., Ltd. | **-7.07%** | 256.5 TWD | 4.18m | $2.97B | none |
| `TWSE:3044` | Tripod Technology Corporation | **-6.95%** | 482 TWD | 5.57m | $8.23B | none |
| `TWSE:2301` | Lite-On Technology Corp. | **-6.87%** | 196.5 TWD | 10.79m | $14.09B | none |
| `TPEX:7861` | Bellwether Electronic Corp. | **-6.84%** | 504 TWD | 198k | $1.06B | none |
| `TWSE:2466` | Cosmo Electronics Corporation | **-6.67%** | 371 TWD | 2.06m | $2.08B | none |
| `TPEX:6548` | Chang Wah Technology Co., Ltd. | **-6.61%** | 57.9 TWD | 1.38m | $1.77B | none |
| `TWSE:6691` | YANKEY ENGINEERING Co. LTD. | **-6.51%** | 531 TWD | 434k | $2.29B | none |
| `TPEX:7734` | Ableprint Technology Co Ltd | **-6.44%** | 1525 TWD | 194k | $1.37B | none |
| `TWSE:3090` | Nichidenbo Corp. | **-6.38%** | 110 TWD | 1.78m | $1.02B | none |
| `TWSE:1301` | Formosa Plastics Corporation | **-6.20%** | 56 TWD | 31.93m | $11.49B | none |
| `TPEX:5483` | Sino-American Silicon Products Inc. | **-6.16%** | 137 TWD | 3.72m | $2.83B | none |
| `TWSE:6285` | WNC Corporation | **-6.16%** | 198 TWD | 11.83m | $3.08B | none |
| `TWSE:4919` | Nuvoton Technology Corporation | **-6.00%** | 94 TWD | 4.11m | $1.37B | none |
| `TWSE:2645` | Evergreen Aviation Technologies Corporation | **-5.86%** | 152.5 TWD | 868k | $1.83B | none |
| `TWSE:6414` | Ennoconn Corp. | **-5.86%** | 297 TWD | 848k | $1.50B | none |
| `TWSE:6415` | Silergy Corp. | **-5.86%** | 297 TWD | 3.26m | $3.71B | none |
| `TWSE:2409` | AUO Corporation | **-5.82%** | 22.65 TWD | 81.71m | $5.45B | ADR |
| `TWSE:8996` | Kaori Heat Treatment Co., Ltd. | **-5.81%** | 1215 TWD | 475k | $3.65B | none |
| `TPEX:5536` | Acter Group Corporation Limited | **-5.76%** | 687 TWD | 1.85m | $2.73B | none |
| `TWSE:2451` | Transcend Information, Inc. | **-5.62%** | 218.5 TWD | 2.15m | $3.02B | none |
| `TPEX:3680` | Gudeng Precision Industrial Co., Ltd. | **-5.53%** | 358.5 TWD | 779k | $1.10B | none |
| `TWSE:2312` | Kinpo Electronics, Inc. | **-5.49%** | 23.25 TWD | 10.33m | $1.10B | none |
| `TWSE:2891` | CTBC Financial Holding Company Ltd. | **-5.47%** | 57 TWD | 94.99m | $35.87B | none |
| `TWSE:6669` | Wiwynn Corporation | **-5.41%** | 1400 TWD | 3.44m | $26.13B | none |
| `TWSE:2371` | Tatung Co. | **-5.39%** | 23.7 TWD | 5.85m | $1.63B | none |
| `TWSE:1409` | Shinkong Synthetic Fibers Corporation | **-5.37%** | 21.15 TWD | 8.12m | $1.09B | none |
| `TWSE:6526` | Airoha Technology Corp. | **-5.34%** | 691 TWD | 1.67m | $3.70B | none |
| `TWSE:2303` | United Microelectronics Corp. | **-5.33%** | 83.4 TWD | 68.28m | $33.40B | ADR |
| `TWSE:1590` | Airtac International Group | **-5.20%** | 930 TWD | 627k | $5.93B | none |
| `TWSE:2441` | Greatek Electronics, Inc. | **-5.18%** | 91.5 TWD | 1.63m | $1.66B | none |
| `TPEX:6696` | Lin BioScience, Inc. | **-5.02%** | 104 TWD | 2.38m | $2.76B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:MX` | Methanex Corporation | **-5.34%** | 82.44 CAD | 508k | $4.70B | NASDAQ |
| `TSX:VNP` | 5N Plus Inc. | **+5.29%** | 33.43 CAD | 420k | $1.99B | OTC |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `MIL:GVS` | GVS S.p.A | **+5.69%** | 6.32 EUR | 100k | $1.22B | none |

## Method, source health & caveats

### Method

- **Universe** - the TradingView per-country scanner for each region, filtered on the ISSUER's country field (the `filter` key, not `filters`), one complete pull per region, each asserted on the set test (rows == totalCount and unique symbols == totalCount). 16 of 16 regions passed; the America scanner was pulled the same way for the US-listing map and the cross-venue cap check. Type `stock` rows only.
- **Floors** - applied AFTER converting the cap to USD: au and jp $300M, tw, ca and eu-ie $200M, eu-fr/it/es/nl/be/at/fi/dk $100M, eu-pt and eu-gr $50M; au also carries a 100,000 volume gate and eu-de 50,000, applied to company liquidity (the maximum volume across the company's venue rows).
- **FX** - frankfurter.dev (local currency per 1 USD), rate date 2026-12-11; TWD from open.er-api.com/v6/latest/USD (Sat, 12 Dec 2026 00:02:32 +0000). The tables are local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_basic / FX_per_USD).
- **Venue collapse** - the issuer's PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO; eu-de XETR, FWB, LSX, LS, GETTEX, DUS, MUN, SWB, TRADEGATE, HAM, HAN), then a reported cap, then volume. A line whose implied prior close does not reconcile with the prior session's published close within 5% is dropped as a stale venue print and counted in off-official rows.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE using the primary line's currency, and every line of that issuer carries that one USD figure; `cap_source_symbol` records the line the cap came from. A group with no common line is excluded as `issuer_unresolved`, and a carried cap that fails the same-issuer assertion drops the group as `cap_issuer_mismatch`.
- **Venue-official price** - where an exchange's own close was available it was published, with the third-party reading in `price_conflict`; no row carries a conflict today (the ATHEX, TOPIX, Nikkei, TAIEX and ASX 200 levels came from the venue's own close table or the market wire and every other index from Yahoo's daily bar or quote metadata, so no third-party/official split arose).
- **Schema** - 18 columns, unchanged from the previous session: date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict.
- **Files written** - /workspace/international-eod/2026-12-11/ : 16 per-region CSVs, summary.md, _manifest.json, _excluded.json, _carryover.json.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners (16 regions) | POST scanner.tradingview.com/{country}/scan with the country filter | ok | 16 complete pulls, every one passed the set test (rows == totalCount == unique symbols); universe 18,193 rows |
| TradingView America scanner | POST scanner.tradingview.com/america/scan (types stock+dr) | ok | 13,667 rows, 1,656 depositary receipts - the US-listing map and the cross-venue cap second reading |
| FX - Frankfurter | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-11 |
| FX - open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 33.07321 |
| Index levels - Yahoo chart API | query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=1mo&interval=1d | partial | 16 of 20 symbols resolved; `^TOPX`, `ATHEX.GR`, `^TAIEX` and `^SSEC` returned no data, so the TOPIX, ATHEX and TAIEX levels came from the venue's own close table and the market wire |
| Session probes (16 regions) | market_session_probe.py --region {region} --date 2026-12-11 | ok | 16 of 16 reported traded=yes - no region was closed, so no region was removed from the artifact |
| Catalyst research | Reuters, Al Jazeera, Business Standard, Investing.com, Market Index, MarketScreener, Samso, TerraVest, Kabutan, Nomura, 時事エクイティ, Fisco/欄星日記, 株探, 非凡新聘, udn money, cubelv, 会社四季報, aftodioikisi and company releases | ok | every published catalyst names its source and its date |

### Caveats

- **This artifact is a late reconstruction.** The platform blocked the 16:30 ET fire on 11 December (repeated sandbox-connection failures and a wall-clock stop on the first turn) and the session was resumed on 12 December, about 690 minutes later. The prices are the settled session's, not a fire-hour snapshot, and no US session is included in this file.
- **The AI-financing rout is a market-wide driver, not 17 company events.** Every Taiwanese row names the same sourced driver - AI-infrastructure financing doubts plus the Philadelphia Semiconductor Index's crash - and the Japanese technology and materials cohort names the same Tokyo close report. A name whose business is not in that complex is NOT covered by it and is published only where a company driver was found.
- **The Canadian energy cohort carries one sector driver, not 20 company events**: the oil collapse after the US House vote on the Iran war and Netanyahu's ouster (Reuters, 11 Dec). Names outside energy - Shopify, TerraVest, Air Canada - are published only where a company driver was found.
- **68 rows are carry-overs** - instruments that did not trade on 11 December carry their last session's close and change from the scanner. They are disclosed in _carryover.json with each instrument's last trade date, and they are excluded from every movers list.
- **Yahoo's ASX bars are stamped one day earlier in UTC**, so the bar dated 10 December is the 11 December session: the ASX 200 close of 8,874.80 is that bar, and the 10 December close of 9,096.50 is the bar dated 9 December. The 11 December bar itself carried a zero volume and the previous close, so it was not used. Market Index's evening wrap, the TradingView index print and MarketScreener all carry the same 8,874.80 close and -2.44% change.
- **Yahoo carries no ATHEX index symbol, no TOPIX symbol and no second bar for the OMX Copenhagen 20.** Greece's level comes from the Athens close report (2,539.66, -2.78%, the worst session in nine months) and its prior close is this archive's 10 December figure of 2,612.18 - the Greek close report prints 2,612.03 for that session, a 15-point difference that does not move the percentage. Denmark's prior close is the 10 December published close.
- **The Reuters close report and the venue lines disagree on the two airline moves** - Reuters had Lufthansa +7.3% and Ryanair +4.5% while this file's venue lines close Lufthansa +4.47% and Ryanair +7.34%. The two sets are published side by side rather than reconciled; the driver is the same either way.
- **The session ended with the US market rebounding, and that session is not in this file.** On the 11 December US close the Dow fell 0.31% to 48,993.88, the Nasdaq rose 1.09% to 23,587.96 and the Philadelphia Semiconductor Index rose 4.24% - the AI complex that led this artifact's Asian sell-off rebounded the same evening. Those numbers belong to the US EOD routine, and no international market in this file saw them.
- **Sector rotation over the liquid subset (volume >= 100,000, median change):** Communications +0.40%, Consumer Non-Durables -0.43%, Retail Trade -0.55%, Utilities -0.72%, Transportation -0.80%; weakest were Technology Services -2.38%, Process Industries -2.62%, Producer Manufacturing -2.90%, Energy Minerals -4.47%, Electronic Technology -5.50%.
- **181 published movers carry no sourced driver** and are listed in the No catalyst section rather than the mover table, so the mover table is the actionable half of the file.

