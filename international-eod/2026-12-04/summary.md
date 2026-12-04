# Cron #05 eod-international-daily - Friday, 04 December 2026

## TL;DR

- **Asia's AI complex broke, Europe absorbed it, and Australia went the other way.** A Wall Street Journal report that **OpenAI is running below its internal fourth-quarter revenue targets** hit the semiconductor supply chain, and the damage landed first in Asia: the **Nikkei 225 -2.70% to 59,944.73** (its six-day winning streak ended), the **TOPIX -1.73% to 3,916.37**, and the **TAIEX -2.57% to 40,963.46**, down 1,079.63 points with **TSMC -2.38% to NT$2,260** alone cutting about 760 points from the index. Europe was mixed and flat (**STOXX Europe 600 -0.01% at 656.60**, DAX +0.40%, CAC 40 -0.22%, IBEX 35 -0.63%, ATX -1.73%) on a **weak US payrolls print -6,000 against a +90,000 expectation** that revived rate-hike fears. Australia refused the tape: the **S&P/ASX 200 +0.44% to 9,161.90**, a seventh straight gain, with health care +1.79% leading and the miners left behind. Canada was flat (**S&P/TSX Composite -0.04% to 35,458.83**) and Greece edged up (**ATHEX General +0.41% to 2,612.03**). **4283 names** were published across the 16 per-region CSVs (4252 on 3 December, +0.7%).
- **The one consequential move was the AI hardware chain, and most of it is reachable from the US.** The trigger was a WSJ report on OpenAI's revenue miss, and it hit the semiconductor equipment, wafer, memory and AI-server names hardest: **Celestica -11.15% to C$291.99 (NYSE)**, **Metaplanet -12.50% to Y140 (ADR)** after dropping its 100,000-bitcoin target and saying it may sell about 15% of its holdings, **SoftBank Group -7.04% (ADR)** after whipping from an early +15% to a loss, **Sumco -10.02% (OTC)**, **Resonac -9.99% (OTC)**, **Mitsui Kinzoku -9.97% (ADR)**, **Disco -6.42% (OTC)**, **Tokyo Electron -6.91% (ADR)**, **Kioxia -6.05% (OTC)**, **Advantest -5.83% (ADR)**, **Soitec -5.23% (OTC)**, **AT&S -5.91% (OTC)**, **Abivax -5.81% (ADR)** and **Zip Co +8.02% (OTC)** on its plan to separate its Australian and US businesses.
- **The caveat that changes how to read it: `market_cap` is USD while the prices are in the listing currency, and the index move is not the typical name.** Japan's median published name fell only **0.69%** against a Nikkei down **2.70%** - the loss was concentrated in the chip complex, not spread across the market - and Taiwan's median fell **1.59%** against a TAIEX down **2.57%**. In Europe the medians were **flat** (France +0.05%, Italy 0.00%, Spain 0.00%, Greece 0.00%) while the indexes drifted, and Australia's median rose **0.33%** against an index up 0.44%. Two more reads: **63 rows are carry-overs** (instruments that did not trade carry their last session's close and change, and are excluded from every movers list), and the **STOXX 600's prior close differs by source** (the wire says 656.67, the STOXX daily series says 656.45), so today's published change is computed on the wire basis.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1537 | 1537 | 303 | $300M + vol >= 100,000 | 4 | 1214 | 15 | 1 | 0 | 0 | 0 |
| jp | 3 | 3891 | 3874 | 1373 | $300M | 3 | 2497 | 0 | 1 | 0 | 0 | 0 |
| tw | 2 | 2347 | 2347 | 849 | $200M | 55 | 1443 | 0 | 0 | 0 | 3 | 0 |
| ca | 3 | 4193 | 2707 | 600 | $200M | 61 | 1901 | 0 | 145 | 0 | 26 | 0 |
| eu-de | 1 | 4265 | 711 | 112 | $300M + vol >= 50,000 | 6 | 400 | 193 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 539 | 539 | 259 | $100M | 1 | 279 | 0 | 0 | 0 | 5 | 0 |
| eu-it | 1 | 377 | 377 | 176 | $100M | 2 | 199 | 0 | 0 | 0 | 5 | 0 |
| eu-es | 1 | 229 | 229 | 130 | $100M | 24 | 75 | 0 | 0 | 0 | 16 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 75 | $100M | 1 | 26 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 66 | 66 | 51 | $100M | 2 | 13 | 0 | 0 | 0 | 3 | 0 |
| eu-pt | 1 | 31 | 31 | 26 | $50M | 0 | 5 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 20 | 20 | 15 | $200M | 1 | 4 | 0 | 0 | 0 | 1 | 0 |
| eu-fi | 1 | 188 | 188 | 101 | $100M | 3 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 1 | 0 |
| eu-gr | 1 | 129 | 129 | 83 | $50M | 0 | 46 | 0 | 0 | 0 | 2 | 0 |
| **total** | 21 | 18125 | 13068 | **4283** | | 164 | 8266 | 208 | 147 | 0 | 63 | 0 |

The exclusion counts are the per-reason counts in `_excluded.json`, not estimates, and the reconciliation identity `unique_instruments == written + sum(excluded)` holds for every region. Written rows are **4283** against 4,252 on 3 December (+0.7%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for 145 of the 146 `issuer_unresolved` names, the usual Canadian preferred-line cohort.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| au | S&P/ASX 200 | 9,161.90 | +40.30 / +0.44% | 2026-12-04 | Market Index's Evening Wrap (40.3 points higher, +0.44%) and MarketWatch (9,161.9, +40.3, previous close 9,121.6), with Yahoo's own history bar giving the same 3 December close of 9,121.60. The bridge's previous_close field was stale by one session (9,066.1), so the change is computed on the published 3 December close |
| jp | Nikkei 225 | 59,944.73 | -1,665.17 / -2.70% | 2026-12-04 | the market-recap bridge (Yahoo) with CNBC agreeing exactly, plus Reuters and MT Newswires ('Japan's Nikkei plunges 3% as AI-related shares stumble; SoftBank whipsaws') and the Kabutan session report |
| jp | TOPIX | 3,916.37 | -69.08 / -1.73% | 2026-12-04 | MarketScreener's TOPIX index page (3,916.37, -1.73%, from 3,985.45 on 3 December) - press-only level: no Yahoo symbol carries the TOPIX |
| tw | TAIEX | 40,963.46 | -1,079.63 / -2.57% | 2026-12-04 | TWSE's own TAIEX series via CNA/Focus Taiwan (4 Dec 16:19: down 1,079.63 points, or 2.57%, from 42,043.09). Investing.com printed -2.61% - the third-party value; the bridge's previous_close (41,252) was stale by one session |
| ca | S&P/TSX Composite | 35,458.83 | -12.80 / -0.04% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing on the close (35,458.83, -0.05%); MarketScreener's readings of 35,478.62 and 35,502.78 are mid-session, not the close |
| eu-de | DAX | 25,917.05 | +104.37 / +0.40% | 2026-12-04 | the market-recap bridge (Yahoo) with CNBC agreeing exactly, plus Sharecast's Europe close wrap (DAX rose 0.4% to 25,917.05) |
| eu-fr | CAC 40 | 8,347.40 | -18.19 / -0.22% | 2026-12-04 | the market-recap bridge (Yahoo) with CNBC agreeing exactly, plus Sharecast's Europe close wrap (CAC 40 fell 0.2% to 8,347.40) |
| eu-it | FTSE MIB | 49,893.28 | -200.57 / -0.40% | 2026-12-04 | the market-recap bridge (Yahoo) with MarketScreener's Borsa Italiana page agreeing exactly (04/12: 49,893.28, -0.40%, from 50,093.85). TradingEconomics printed 49,736.19 - the third-party value |
| eu-es | IBEX 35 | 19,466.30 | -123.70 / -0.63% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (19,466.30, -0.63%) |
| eu-nl | AEX | 1,118.39 | +1.27 / +0.11% | 2026-12-04 | ANP's close report (the AEX rose 0.1% to 1,118.39) and MarketWatch (1,118.39, +1.27, previous close 1,117.12). TradingEconomics printed 1,117.00 - the third-party value |
| eu-be | BEL 20 | 6,291.42 | +37.81 / +0.60% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (6,291.42, +0.60%) |
| eu-at | ATX | 6,286.06 | -110.79 / -1.73% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (6,286.06, -1.73%) |
| eu-pt | PSI 20 | 9,624.40 | -21.89 / -0.23% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (9,624.40, -0.23%) |
| eu-ie | ISEQ All Share | 14,585.11 | -53.62 / -0.37% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (14,585.11, -0.37%) |
| eu-fi | OMX Helsinki 25 | 6,211.66 | -21.62 / -0.35% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (6,211.66, -0.35%) |
| eu-dk | OMX Copenhagen 20 | 1,704.59 | +0.54 / +0.03% | 2026-12-04 | the market-recap bridge (Yahoo) with TradingEconomics agreeing exactly (1,704.59, +0.03%) |
| eu-gr | ATHEX General | 2,612.03 | +10.72 / +0.41% | 2026-12-04 | euro2day's close report (closed at 2,612.03, up 0.41%) and xrimatistirio's 4 December session page agree. The Beta Sec daily report printed 2,601.31 - the third-party value, which is the 3 December close |
| * | STOXX Europe 600 | 656.60 | -0.07 / -0.01% | 2026-12-04 | Sharecast's Europe close wrap (ended flat at 656.60) and MarketScreener (656.60, -0.01%); the bridge agrees. The wire prior close is 656.67; the STOXX daily series' 3 December close was 656.45, on which basis the session is +0.02% |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 303 | +0.33% | 168 / 110 / 25 | -12.94% | +8.02% |
| jp | 1373 | -0.69% | 438 / 903 / 32 | -14.07% | +8.02% |
| tw | 849 | -1.59% | 166 / 638 / 45 | -11.55% | +12.78% |
| ca | 600 | -0.12% | 223 / 319 / 58 | -19.42% | +13.47% |
| eu-de | 112 | +0.36% | 75 / 37 / 0 | -4.68% | +5.44% |
| eu-fr | 259 | +0.05% | 131 / 101 / 27 | -8.50% | +10.57% |
| eu-it | 176 | +0.00% | 74 / 84 / 18 | -4.91% | +4.18% |
| eu-es | 130 | +0.00% | 56 / 44 / 30 | -9.47% | +6.50% |
| eu-nl | 55 | +0.43% | 32 / 19 / 4 | -5.05% | +4.12% |
| eu-be | 75 | +0.30% | 44 / 19 / 12 | -6.36% | +3.47% |
| eu-at | 50 | -0.79% | 14 / 31 / 5 | -5.91% | +4.13% |
| eu-pt | 26 | +0.00% | 12 / 10 / 4 | -8.22% | +5.70% |
| eu-ie | 15 | -0.52% | 5 / 10 / 0 | -6.78% | +2.55% |
| eu-fi | 101 | +0.00% | 50 / 44 / 7 | -5.52% | +7.02% |
| eu-dk | 75 | +0.02% | 38 / 30 / 7 | -2.65% | +4.75% |
| eu-gr | 83 | +0.00% | 39 / 32 / 12 | -5.70% | +4.78% |

The index move and the typical name disagree everywhere it matters. **Japan's loss was concentrated**: the median published name fell 0.69% against a Nikkei down 2.70%, because the selling sat in the chip complex - 903 of 1,373 published names fell, but the median barely moved. **Taiwan was broad**: 638 of 849 names fell and the median lost 1.59%, close to the index's 2.57%. **Europe was flat underneath a moving index**: France +0.05%, Italy 0.00%, Spain 0.00% and Greece 0.00% against a CAC down 0.22% and an ATX down 1.73%, the Austrian index's move coming from a handful of large names rather than the board. **Australia was the only broad gainer**: 168 of 303 names rose for a +0.33% median, with health care +1.79% leading and the miners dragging.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to `## No catalyst`. Of the **131** names that cleared the gate, **43** carry a sourced driver and are published below; the other **88** are in `## No catalyst`.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:PMV` | Premier Investments Limited | **-12.68%** | 11.84 AUD | 2.83m | $1.42B | none | **told its annual general meeting that sales were down**, the ASX's largest decliner at A$11.84 (-12.7%) (Samso Market Update, 4 Dec) |
| `ASX:SRL` | Sunrise Energy Metals Limited | **-12.66%** | 13.87 AUD | 1.28m | $1.80B | OTC | no company-specific release found - **copper and critical minerals tumbled as the AI trade unwound**, with the AI-trade usual suspects hit hardest while banks and health care picked up the slack (Market Index Evening Wrap, 4 Dec) |
| `ASX:ZIP` | Zip Co Ltd. | **+8.02%** | 9.56 AUD | 4.08m | $1.45B | OTC | **plan to separate its Australian and US businesses, announced on Wednesday**, plus its daily share buy-back notice - A$9.56, +8.02% (ABC News via Samso Market Update, 4 Dec) |
| `ASX:TPG` | TPG Telecom Limited | **+7.18%** | 4.18 AUD | 19.18m | $5.00B | none | **said its 2026 depreciation and amortisation expense would be about A$100m lower, at about A$1,180m**, on A$76.2m of turnover (Samso Market Update, 4 Dec) |
| `ASX:LTR` | Liontown Limited | **-6.56%** | 0.57 AUD | 35.17m | $1.28B | OTC | no company-specific release found - **copper and critical minerals tumbled as the AI trade unwound**, with the AI-trade usual suspects hit hardest while banks and health care picked up the slack (Market Index Evening Wrap, 4 Dec) |
| `ASX:EQR` | EQ Resources Limited | **-6.45%** | 0.29 AUD | 39.60m | $1.06B | OTC | no company-specific release found - **copper and critical minerals tumbled as the AI trade unwound**, with the AI-trade usual suspects hit hardest while banks and health care picked up the slack (Market Index Evening Wrap, 4 Dec) |
| `ASX:PLS` | PLS Group Limited | **-5.26%** | 2.7 AUD | 33.65m | $6.04B | OTC | no company-specific release found - **copper and critical minerals tumbled as the AI trade unwound**, with the AI-trade usual suspects hit hardest while banks and health care picked up the slack (Market Index Evening Wrap, 4 Dec) |
| `ASX:PDN` | Paladin Energy Ltd | **-5.10%** | 6.88 AUD | 4.82m | $2.46B | OTC | no company-specific release found - **copper and critical minerals tumbled as the AI trade unwound**, with the AI-trade usual suspects hit hardest while banks and health care picked up the slack (Market Index Evening Wrap, 4 Dec) |
| `ASX:ILU` | Iluka Resources Limited | **-5.06%** | 6.01 AUD | 3.89m | $1.79B | ADR | no company-specific release found - **copper and critical minerals tumbled as the AI trade unwound**, with the AI-trade usual suspects hit hardest while banks and health care picked up the slack (Market Index Evening Wrap, 4 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:6787` | Meiko Electronics Co., Ltd. | **-12.74%** | 10820 JPY | 2.89m | $4.04B | none | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the PCB maker for AI servers closed at Y10,820, -12.74% |
| `TSE:3350` | Metaplanet Inc. | **-12.50%** | 140 JPY | 40.80m | $1.36B | ADR | **dropped its 100,000-bitcoin year-end target and said it may sell about 15% of its holdings** (roughly 6,600 BTC) in staged sales - the shares closed at Y140, -12.5% (Cointelegraph; Coinyong, 4 Dec) |
| `TSE:6525` | Kokusai Electric Corporation | **-11.22%** | 5117 JPY | 15.29m | $8.50B | none | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the semiconductor equipment maker closed at -11.22% |
| `TSE:8050` | SEIKO GROUP CORPORATION | **-10.40%** | 8578 JPY | 1.20m | $4.91B | none | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - Seiko Group closed at -10.40% |
| `TSE:3436` | SUMCO Corporation | **-10.02%** | 2246 JPY | 19.62m | $5.43B | OTC | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the silicon wafer maker SUMCO closed at -10.02% (MarketScreener's TOPIX decliners table) |
| `TSE:4004` | Resonac Holdings Corporation | **-9.99%** | 14060 JPY | 5.85m | $18.23B | OTC | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - Resonac, the semiconductor materials maker, closed at -9.99% |
| `TSE:5706` | Mitsui Kinzoku Co., Ltd. | **-9.97%** | 1282.5 JPY | 26.89m | $5.08B | ADR | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the chip-materials maker Mitsui Kinzoku closed at -9.97% |
| `TSE:7735` | SCREEN Holdings Co., Ltd | **-8.11%** | 7718 JPY | 3m | $9.73B | none | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the lithography-equipment maker SCREEN Holdings closed at -8.11% |
| `TSE:3697` | SHIFT, Inc. | **+7.61%** | 1272 JPY | 11.20m | $1.96B | none | **rose to a 52-week high**, the best Nikkei performer of the session at Y1,272, +7.61%, as money rotated into software (Investing.com, 4 Dec) |
| `TSE:9984` | SoftBank Group Corp. | **-7.04%** | 3169 JPY | 217.02m | $120.83B | ADR | **whipsawed from an early gain of 15% to a loss of 7%** as the AI complex broke down, SoftBank being an early OpenAI investor; Nvidia fell 8.2% the same session (Reuters; AP/local10, 4 Dec) |
| `TSE:8035` | Tokyo Electron Ltd. | **-6.91%** | 8536 JPY | 31.79m | $132.48B | ADR | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - Tokyo Electron closed at -6.91% |
| `TSE:6146` | Disco Corporation | **-6.42%** | 45760 JPY | 2.78m | $32.95B | OTC | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the grinding-equipment maker Disco closed at -6.42% |
| `TSE:285A` | Kioxia Holdings Corporation | **-6.05%** | 9743 JPY | 209.52m | $106.02B | OTC | **named in the session report as one of the AI and chip-related shares that faced heavier selling pressure** after the Wall Street Journal's OpenAI story (Kabutan, 4 Dec) - Kioxia closed at -6.05% |
| `TSE:6857` | Advantest Corp. | **-5.83%** | 27950 JPY | 26.83m | $128.56B | ADR | no company-specific release found - **the global AI and chip complex was sold off**: a Wall Street Journal report that OpenAI is running below its internal Q4 revenue targets, Nvidia -8.2% after CEO Jensen Huang's Senate testimony, and US payrolls falling 6,000 against a +90,000 expectation that revived rate-hike fears (Washington Post; Globe and Mail/AP; MT Newswires 'Tech Rout, Looming Rate Hikes Sink Japanese Equities'; Kabutan, 4 Dec) - the chip-test maker Advantest closed at -5.83% |
| `TSE:6702` | Fujitsu Limited | **+5.36%** | 3931 JPY | 11.60m | $40.19B | OTC | **added 5.36% to Y3,931** in the same rotation into software, with Nomura Research Institute up 3.93% (Investing.com, 4 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TPEX:7965` | Kuen Tong Technology Co., Ltd. | **-11.55%** | 942 TWD | 313k | $1.26B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the PCB maker Kuen Tong closed at -11.55% |
| `TPEX:3491` | Universal Microwave Technology, Inc. | **-9.75%** | 1620 TWD | 3.22m | $3.75B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the optical-component maker Universal Microwave closed at -9.75% |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **-9.39%** | 868 TWD | 15.19m | $15.27B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - **Gold Circuit Electronics touched limit down intraday** and closed at -9.39% (CNA/Focus Taiwan; BigGo Finance market report, 4 Dec) |
| `TWSE:2345` | Accton Technology Corp. | **-9.01%** | 1565 TWD | 5.16m | $29.07B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - **Accton Technology was named among the AI-server and thermal names that could not escape the selling**, closing at NT$1,565, -9.01% (BigGo Finance market report; FT Markets, 4 Dec) |
| `TPEX:3081` | LandMark Optoelectronics Corp. | **-8.74%** | 1670 TWD | 6.38m | $5.65B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the optical maker LandMark Optoelectronics closed at -8.74% |
| `TWSE:1808` | Run Long Construction Co., Ltd. | **-8.54%** | 42.3 TWD | 2.19m | $1.00B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the PCB maker Run Long closed at -8.54% |
| `TWSE:3532` | Formosa Sumco Technology Corporation | **-8.07%** | 205 TWD | 6.55m | $2.63B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the wafer maker Formosa Sumco Technology closed at -8.07% |
| `TWSE:2313` | Compeq Manufacturing Co., Ltd. | **-7.86%** | 217 TWD | 13.73m | $8.82B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the PCB maker Compeq closed at -7.86% |
| `TWSE:6415` | Silergy Corp. | **-7.16%** | 337 TWD | 3.04m | $4.29B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the chip designer Silergy closed at -7.16% |
| `TWSE:6442` | EZconn Corp. | **-7.08%** | 1115 TWD | 3.44m | $2.87B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - the connector maker EZconn closed at -7.08% |
| `TWSE:3665` | BizLink Holding Inc. | **-6.98%** | 1665 TWD | 3.83m | $10.85B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - BizLink Holding closed at -6.98% |
| `TWSE:3715` | Dynamic Holding Co Ltd | **-6.98%** | 160 TWD | 29.51m | $1.48B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - Dynamic Holding closed at -6.98% |
| `TWSE:3017` | Asia Vital Components Co., Ltd. | **-6.24%** | 2855 TWD | 2.87m | $36.30B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - **Asia Vital Components, the thermal-solutions maker, was named among the names that could not escape the selling**, closing at -6.24% (BigGo Finance market report, 4 Dec) |
| `TWSE:6285` | WNC Corporation | **-6.12%** | 207 TWD | 13.32m | $3.24B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - **WNC was named among the AI-server and thermal names that could not escape the selling**, closing at -6.12% (BigGo Finance market report, 4 Dec) |
| `TWSE:6669` | Wiwynn Corporation | **-5.49%** | 1550 TWD | 4.65m | $27.89B | none | no company-specific release found - **fears of tighter US chip export controls** after Nvidia CEO Jensen Huang's Senate grilling, plus the OpenAI revenue report: the TAIEX fell 1,079.63 points, TSMC -2.38% to NT$2,260, foreign investors sold NT$41.2bn in a day and more than 1,500 stocks closed lower (CNA/Focus Taiwan, 4 Dec 16:19) - **Wiwynn was named among the AI-server and thermal names that could not escape the selling**, closing at -5.49% (BigGo Finance market report, 4 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:CLS` | Celestica Inc. | **-11.15%** | 291.99 CAD | 699k | $29.04B | NYSE | **fell 11.5% as AI-linked hardware names sold off broadly** - the hyperscale-server maker slipped to C$206.01 intraday on a C$25.85bn market cap (GuruFocus, 4 Dec) |

### eu-de

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:ABVX` | Abivax SA | **-5.81%** | 74.55 EUR | 122k | $7.49B | ADR | no company-specific release found - **the AI-driven rout reached Europe**: ASML, BE Semiconductor, ASM International, Infineon and STMicroelectronics all fell, and the name was listed among the STOXX Europe 600's sharpest declines (Reuters; Sharecast Europe close; MarketScreener, 4 Dec) - Abivax closed at -5.81% |
| `EURONEXT:SOI` | Soitec SA | **-5.23%** | 105.1 EUR | 295k | $4.29B | OTC | **fell more than 5% with the Europe-listed chip stocks**, the semiconductor wafer maker Soitec down 5.23% (Reuters, 4 Dec) |

### eu-it

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-es

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-nl

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-be

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-at

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `VIE:ATS` | AT & S Austria Technologie & Systemtechnik Aktiengesellschaft | **-5.91%** | 105 EUR | 138k | $4.68B | OTC | **Deutsche Bank cut its price target from EUR220 to EUR200** (APA) - the circuit-board maker led the STOXX Europe 600's decliners at EUR105, -5.91% (Kunkafa Europe close movers, 4 Dec 17:13 GMT) |

### eu-pt

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-ie

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-fi

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-dk

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

### eu-gr

No published name cleared the mover gate today with a sourced driver (volume >= 100,000, market cap >= $1bn, a move of 5% or more).

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (`_excluded.json`, reason `below_cap_floor`) - published, because a -50% or a +100% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in `_excluded.json`. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:1TT | Thrive Tribe Technologies Limited | **+100.00%** | 0.002 | 835k | $125.96K | below the Australia cap floor |
| ASX:AYT | Austin Metals Limited | **+100.00%** | 0.002 | 1m | $1.44M | below the Australia cap floor |
| ASX:M2R | Miramar Resources Limited | **+100.00%** | 0.002 | 250k | $2.78M | below the Australia cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:4260 | Hybrid Technologies Co.,Ltd. | **+30.67%** | 213 | 5.80m | $11.63M | below the Japan cap floor |
| TSE:4371 | Core Concept Technologies Inc. | **+24.79%** | 1510 | 159k | $131.68M | below the Japan cap floor |
| TSE:4498 | Cybertrust Japan Co.Ltd. | **+22.35%** | 2190 | 7.21m | $186.59M | below the Japan cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:7595 | Pharmigene, Inc. | **-17.27%** | 13.65 | 2.58m | $25.28M | below the Taiwan cap floor |
| TPEX:6816 | MetaEdge Corporation | **+16.22%** | 43 | 106k | $13.68M | below the Taiwan cap floor |
| TPEX:6623 | SG Biomedical Co., Ltd. | **+14.59%** | 69.9 | 300k | $49.64M | below the Taiwan cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSXV:BIGT | Big Tree Carbon Inc | **+200.00%** | 0.015 | 234k | $418.11K | below the Canada cap floor |
| TSXV:BCU | Bell Copper Corporation | **+114.29%** | 0.15 | 1.46m | $6.70M | below the Canada cap floor |
| TSXV:SIQ.H | SIQ Mountain Industries Inc | **-66.67%** | 0.005 | 150k | $102.09K | below the Canada cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:TPG0 | Platform Group SE & Co. KGaA | **+83.45%** | 0.51 | 900k | $7.91M | below the Germany cap floor |
| LSX:A40ZW8 | Platform Group SE & Co. KGaA | **+79.42%** | 0.497 | 139k | $7.91M | below the Germany cap floor |
| XETR:SNG | SINGULUS TECHNOLOGIES AG | **+25.11%** | 29.4 | 409k | $225.81M | below the Germany cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALTHO | Metavisio SA | **+16.67%** | 0.0007 | 36.26m | $967.89K | below the France cap floor |
| EURONEXT:ALDBT | Douaisienne de Basse Tension SAS | **+16.43%** | 0.0652 | 16.05m | $8.18M | below the France cap floor |
| EURONEXT:ALAGO | E-Pango | **+15.45%** | 0.1442 | 565k | $6.57M | below the France cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:MS | Misitano and Stracuzzi S.p.A. | **+54.05%** | 0.798 | 158k | $16.82M | below the Italy cap floor |
| MIL:ESI | ESI S.p.A. | **-9.09%** | 0.185 | 4.88m | $38.22M | below the Italy cap floor |
| MIL:CYB | Cyberoo S.p.A. | **+7.64%** | 1.48 | 444k | $61.51M | below the Italy cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:SAI | Substrate Artificial Intelligence SA | **-16.15%** | 0.0244 | 22.92m | $25.30M | below the Spain cap floor |
| BME:RIO | Bodegas Riojanas, S.A. | **+12.68%** | 0.8 | 114k | $3.65M | below the Spain cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:SIFG | Sif Holding N.V. | **+20.28%** | 2.58 | 334k | $69.25M | below the Netherlands cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **+14.29%** | 0.0048 | 27.76m | $1.05M | below the Belgium cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:LUOTEA | Luotea Plc | **+5.44%** | 2.035 | 140k | $79.61M | below the Finland cap floor |

### eu-dk

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXCOP:DADC | Danish Aerospace and Defence Company A/S | **+25.27%** | 2.29 | 268k | $5.08M | below the Denmark cap floor |
| OMXCOP:UNLGRP | Unlimit Group A/S | **-12.00%** | 0.0044 | 3.26m | $3.23M | below the Denmark cap floor |
| OMXCOP:MONSO | Monsenso A/S | **+9.09%** | 0.6 | 247k | $7.69M | below the Denmark cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:DTL` | Data#3 Limited. | **+5.07%** | 15.76 AUD | 525k | $1.53B | none |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:3110` | Nitto Boseki Co., Ltd. | **-9.70%** | 2480.5 JPY | 7.66m | $3.19B | OTC |
| `TSE:6324` | Harmonic Drive Systems Inc. | **-9.68%** | 4312 JPY | 1.60m | $2.85B | OTC |
| `TSE:7806` | MTG Co., Ltd. | **-9.36%** | 5910 JPY | 460k | $1.60B | none |
| `TSE:6323` | Rorze Corporation | **-9.34%** | 2933 JPY | 2.41m | $3.54B | none |
| `TSE:6834` | Seikoh Giken Co., Ltd. | **-8.69%** | 4255 JPY | 1.78m | $1.34B | none |
| `TSE:5016` | JX Advanced Metals Corporation | **-8.55%** | 2033 JPY | 29.13m | $13.08B | ADR |
| `TSE:6407` | CKD Corporation | **-8.41%** | 4096 JPY | 1.35m | $1.85B | none |
| `TSE:6890` | Ferrotec Corporation | **-8.34%** | 6751 JPY | 2.98m | $2.47B | OTC |
| `TSE:6590` | Shibaura Mechatronics Corp. | **-8.17%** | 2562 JPY | 1.27m | $1.20B | none |
| `TSE:6278` | Union Tool Co. | **-7.86%** | 10780 JPY | 297k | $1.42B | none |
| `TSE:6871` | Micronics Japan Co., Ltd. | **-7.84%** | 10405 JPY | 2.25m | $2.69B | OTC |
| `TSE:5344` | MARUWA CO., LTD. | **-7.55%** | 46900 JPY | 243k | $3.89B | none |
| `TSE:6777` | santec Holdings Corporation | **-7.47%** | 17840 JPY | 219k | $1.41B | none |
| `TSE:4062` | IBIDEN CO., LTD. | **-7.42%** | 6052 JPY | 54.56m | $22.98B | OTC |
| `TSE:5838` | Rakuten Bank, Ltd. | **-7.37%** | 3643 JPY | 4.18m | $5.47B | none |
| `TSE:4768` | OTSUKA CORPORATION | **+7.34%** | 4258 JPY | 2.60m | $9.35B | OTC |
| `TSE:5801` | Furukawa Electric Co., Ltd. | **-7.30%** | 2107.5 JPY | 76.81m | $9.93B | ADR |
| `TSE:6315` | Towa Corporation | **-7.26%** | 2428 JPY | 6.43m | $1.22B | OTC |
| `TSE:446A` | Northsand,Inc. | **+7.21%** | 3035 JPY | 2.19m | $1.21B | none |
| `TSE:7729` | Tokyo Seimitsu Co., Ltd | **-7.20%** | 12500 JPY | 443k | $3.43B | OTC |
| `TSE:6976` | Taiyo Yuden Co., Ltd. | **-7.02%** | 7506 JPY | 28.03m | $6.66B | ADR |
| `TSE:9501` | Tokyo Electric Power Company Holdings, Incorporated | **-6.99%** | 421.8 JPY | 38.46m | $4.51B | ADR |
| `TSE:6490` | PILLAR Corporation | **-6.97%** | 10410 JPY | 200k | $1.64B | OTC |
| `TSE:4478` | freee K.K. | **-6.74%** | 2835 JPY | 1.32m | $1.13B | none |
| `TSE:6101` | Tsugami Corp. | **-6.69%** | 3555 JPY | 371k | $1.07B | none |
| `TSE:4588` | Oncolys BioPharma, Inc. | **-6.60%** | 10040 JPY | 2.06m | $1.98B | none |
| `TSE:6134` | FUJI CORPORATION | **-6.54%** | 5027 JPY | 981k | $3.22B | none |
| `TSE:6361` | Ebara Corporation | **-6.30%** | 3630 JPY | 3.30m | $11.00B | none |
| `TSE:456A` | Human Made Inc. | **-6.23%** | 1807 JPY | 582k | $1.10B | none |
| `TSE:6622` | Daihen Corporation | **-6.22%** | 2201 JPY | 1.47m | $1.78B | OTC |
| `TSE:6925` | Ushio Inc. | **-6.20%** | 2882.5 JPY | 947k | $1.53B | none |
| `TSE:6762` | TDK Corporation | **-6.18%** | 2468.5 JPY | 14.90m | $31.00B | ADR |
| `TSE:6268` | Nabtesco Corporation | **-5.99%** | 3581 JPY | 1.22m | $2.77B | ADR |
| `TSE:7826` | Furuya Metal Co., Ltd. | **-5.91%** | 8600 JPY | 518k | $1.42B | none |
| `TSE:4443` | Sansan, Inc. | **-5.89%** | 1852 JPY | 1.51m | $1.55B | OTC |
| `TSE:6506` | Yaskawa Electric Corporation | **-5.60%** | 3675 JPY | 3.78m | $6.32B | ADR |
| `TSE:6963` | ROHM Company Limited | **-5.58%** | 3010 JPY | 4.74m | $7.64B | OTC |
| `TSE:6920` | Lasertec Corp. | **-5.50%** | 36940 JPY | 7.60m | $21.76B | ADR |
| `TSE:4186` | Tokyo Ohka Kogyo Co., Ltd. | **-5.37%** | 7416 JPY | 1.01m | $6.02B | none |
| `TSE:3132` | MACNICA HOLDINGS INC. | **+5.29%** | 3541 JPY | 3.79m | $3.72B | none |
| `TSE:5713` | Sumitomo Metal Mining Co., Ltd. | **-5.27%** | 6273 JPY | 3.39m | $11.21B | ADR |
| `TSE:3774` | Internet Initiative Japan Inc. | **+5.27%** | 4157 JPY | 1.27m | $4.42B | ADR |
| `TSE:6136` | OSG Corp | **-5.26%** | 3205 JPY | 581k | $1.95B | none |
| `TSE:4182` | Mitsubishi Gas Chemical Company, Inc. | **-5.21%** | 3181 JPY | 1.24m | $4.06B | ADR |
| `TSE:268A` | Rigaku Holdings Corporation | **-5.19%** | 1389 JPY | 3.57m | $2.06B | ADR |
| `TSE:9831` | Yamada Holding Co., Ltd. | **+5.16%** | 871.6 JPY | 6.58m | $3.42B | none |
| `TSE:7911` | TOPPAN Holdings Inc. | **-5.13%** | 1840 JPY | 4.59m | $6.83B | ADR |
| `TSE:4980` | Dexerials Corp. | **-5.10%** | 1953 JPY | 2.95m | $2.19B | none |
| `TSE:6723` | Renesas Electronics Corporation | **-5.04%** | 2809.5 JPY | 13.56m | $32.65B | ADR |
| `TSE:1515` | Nittetsu Mining Co., Ltd. | **-5.02%** | 2384 JPY | 612k | $1.25B | none |
| `TSE:6113` | AMADA Co., Ltd. | **-5.01%** | 2349 JPY | 1.92m | $4.69B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TWSE:6919` | Caliway Biopharmaceuticals Co Ltd | **+10.00%** | 75.9 TWD | 11.54m | $3.27B | none |
| `TPEX:3529` | eMemory Technology, Inc. | **+9.96%** | 2595 TWD | 337k | $5.24B | none |
| `TWSE:2312` | Kinpo Electronics, Inc. | **+9.83%** | 28.5 TWD | 36.59m | $1.16B | none |
| `TPEX:6696` | Lin BioScience, Inc. | **-7.47%** | 111.5 TWD | 4.06m | $3.05B | none |
| `TPEX:8358` | CO-TECH DEVELOPMENT CORP. | **-6.98%** | 320 TWD | 22.60m | $2.55B | none |
| `TWSE:4919` | Nuvoton Technology Corporation | **+6.97%** | 107.5 TWD | 13.92m | $1.38B | none |
| `TWSE:3189` | Kinsus Interconnect Technology Corp. | **-6.94%** | 577 TWD | 26.40m | $9.92B | none |
| `TWSE:8021` | Topoint Technology Co., Ltd. | **-6.63%** | 303 TWD | 7.01m | $1.49B | none |
| `TPEX:6510` | Chunghwa Precision Test Tech Co., Ltd. | **-6.56%** | 2635 TWD | 786k | $2.82B | none |
| `TPEX:3324` | AURAS Technology Co., Ltd. | **-6.41%** | 920 TWD | 4.51m | $2.71B | none |
| `TWSE:6949` | PELL Bio-Med Technology Co Ltd | **-6.37%** | 39.7 TWD | 4.35m | $1.69B | none |
| `TPEX:3131` | Grand Process Technology Corporation | **-6.34%** | 1625 TWD | 217k | $1.53B | none |
| `TWSE:6531` | AP Memory Technology Corp. | **-6.27%** | 553 TWD | 2.96m | $3.18B | none |
| `TWSE:2059` | King Slide Works Co., Ltd. | **-6.24%** | 7210 TWD | 528k | $22.25B | none |
| `TWSE:6278` | Taiwan Surface Mounting Technology Corp. | **-6.16%** | 190.5 TWD | 5.95m | $1.80B | none |
| `TWSE:7750` | Syntec Technology Co. Ltd. | **-6.07%** | 1315 TWD | 408k | $3.05B | none |
| `TWSE:7769` | Hon. Precision, Inc. | **-5.99%** | 3375 TWD | 992k | $19.61B | none |
| `TPEX:3363` | FOCI Fiber Optic Communications, Inc. | **-5.90%** | 303 TWD | 3.19m | $1.11B | none |
| `TWSE:3653` | Jentech Precision Industrial Co., Ltd | **-5.82%** | 5100 TWD | 556k | $24.01B | none |
| `TPEX:6182` | Wafer Works Corp. | **-5.80%** | 69.8 TWD | 20.76m | $1.41B | none |
| `TPEX:3163` | Browave Corporation | **-5.78%** | 415.5 TWD | 6.46m | $1.27B | none |
| `TWSE:3533` | Lotes Co., Ltd | **-5.75%** | 1640 TWD | 822k | $5.94B | none |
| `TWSE:8039` | TAIFLEX Scientific Co., Ltd. | **-5.73%** | 164.5 TWD | 16.77m | $1.40B | none |
| `TPEX:6147` | Chipbond Technology Corporation | **-5.67%** | 141.5 TWD | 16.32m | $3.39B | none |
| `TPEX:6187` | All Ring Tech Co., Ltd. | **-5.48%** | 810 TWD | 2.13m | $2.51B | none |
| `TPEX:5274` | ASPEED Technology, Inc. | **+5.29%** | 12135 TWD | 1.11m | $14.52B | none |
| `TPEX:1815` | Fulltech Fiber Glass Corp. | **-5.28%** | 125.5 TWD | 77.76m | $2.47B | none |
| `TWSE:3406` | GeniuS Electronic Optical Co., Ltd. | **-5.23%** | 779 TWD | 7.86m | $2.95B | none |
| `TWSE:2301` | Lite-On Technology Corp. | **-5.22%** | 218 TWD | 21.32m | $15.42B | none |
| `TWSE:2466` | Cosmo Electronics Corporation | **-5.14%** | 396.5 TWD | 2.16m | $2.20B | none |
| `TWSE:3563` | MACHVISION, Inc. | **-5.01%** | 588 TWD | 889k | $1.20B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:MTL` | Mullen Group Ltd. | **-14.41%** | 27.32 CAD | 792k | $2.16B | OTC |
| `TSX:FDY` | Faraday Copper Corp | **-5.54%** | 3.41 CAD | 440k | $1.09B | OTC |
| `TSX:FTT` | Finning International Inc. | **-5.44%** | 87.27 CAD | 547k | $8.35B | OTC |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:DBG` | Derichebourg SA | **+5.11%** | 8.335 EUR | 560k | $1.36B | none |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `BME:RLIA` | Realia Business, S.A. | **+6.50%** | 1.065 EUR | 372k | $1.62B | none |

## Method, source health & caveats

### Method

- **Universe** - the per-country TradingView scanner, server-side filtered on the *issuer's* country, `type=stock`, **one complete pull per region**; every pull was asserted on the set test (unique symbols == `totalCount`), and a truncated or paged pull would have been rejected rather than published. The 16 pulls returned **23796 rows** in total; the type=stock, deduplicated issuer-country universe is **18125 rows**, and the America pull (`stock` + `dr`, 13385 rows, 1636 depositary receipts) supplies `us_listing` and the cross-venue cap check.
- **Floors, applied after the cap conversion** - au $300M + volume >= 100,000; jp $300M; tw $200M; ca $200M; eu-de $300M + volume >= 50,000; eu-fr, eu-it, eu-es, eu-nl, eu-be, eu-at $100M; eu-ie $200M; eu-fi, eu-dk $100M; eu-pt, eu-gr $50M.
- **FX** - Frankfurter, rate date **2026-12-04**, local currency per 1 USD (EUR 0.92584, JPY 161.05, GBP 0.77227, AUD 1.5225, CAD 1.4269, DKK 6.9189), with **TWD 32.938641** from open.er-api.com (updated Fri, 04 Dec 2026 00:02:32 UTC). The conversion is a **division** - `usd_cap = market_cap_local / rate_per_usd` - and `market_cap_local / close` was checked against the issuer's share count.
- **Venue collapse** - the issuer's **primary** venue's line wins (not the busiest), and a line whose implied prior close does not reconcile with the prior session's published close within 5% is a `stale_venue_print`; the off-official count is **0 in every region** today, so no line was dropped on that test. The prior-session anchor is the 3 December published file for each region, and the carry-over walk-back reads **backwards** through 3 December, 2 December, 1 December, 30 November, 27 November and 25 November.
- **Cap carrier** - the cap is resolved to the issuer's **primary (common) line**, converted once on that line's own currency, and every line of the issuer carries it with `cap_source_symbol` recording the carrier; a group with no common line is dropped as `issuer_unresolved` (145 names in Canada, 1 each in Australia and Japan). A preferred line never outranks the common line on the company-level cap.
- **Venue-official price rule** - where the exchange's own close was obtained it is the published price and the third-party value is recorded beside it in the index table's source cell; where no official price could be obtained the source's close stands and the `price_conflict` cell is empty. **No row carries a `price_conflict` today**: every published close checked against a second reading agreed.
- **CSV schema** - **18 columns** (`date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict`), unchanged from the previous session; the cap is USD and the prices are in the listing currency, also unchanged.
- **Files written** - `international-eod/2026-12-04/`: 16 per-region CSVs (`au.csv`, `jp.csv`, `tw.csv`, `ca.csv`, `eu-de.csv`, `eu-fr.csv`, `eu-it.csv`, `eu-es.csv`, `eu-nl.csv`, `eu-be.csv`, `eu-at.csv`, `eu-pt.csv`, `eu-ie.csv`, `eu-fi.csv`, `eu-dk.csv`, `eu-gr.csv`), `summary.md`, `_manifest.json`, `_excluded.json`, `_carryover.json`.
- **Sector rotation** - Retail Trade +0.55% (n=166); Consumer Services +0.55% (n=174); Communications +0.42% (n=63); Consumer Non-Durables +0.40% (n=172); Technology Services +0.35% (n=237); Commercial Services +0.00% (n=141) - the rotation into retail, consumer services and software is the same rotation the movers tables carry.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanner | POST https://scanner.tradingview.com/{au,jp,tw,ca,eu-de,eu-fr,eu-it,eu-es,eu-nl,eu-be,eu-at,eu-pt,eu-ie,eu-fi,eu-dk,eu-gr}/scan with `filter country == <issuer country>`, range [0,20000] | ok (16/16) | 23796 rows returned; the type=stock deduplicated universe is 18125 rows; every pull asserted on the set test (rows == unique symbols == totalCount) |
| America scanner | POST https://scanner.tradingview.com/america/scan (`stock` + `dr`) | ok | 13385 rows, 1636 depositary receipts; the source of `us_listing` and the cross-venue cap check |
| Frankfurter FX | https://api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-04, local currency per 1 USD; every currency except TWD |
| open.er-api FX | https://open.er-api.com/v6/latest/USD | ok | TWD 32.938641 (Frankfurter carries no TWD), updated 4 Dec 2026 00:02:32 UTC |
| MCP availability probe | `_shared/probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0`; the MCP-over-HTTP bridge answered with packs dexscreener, tradier, market-recap |
| market-recap bridge (index levels) | `get_quotes` on ^AXJO, ^N225, ^TWII, ^GSPTSE, ^GDAXI, ^FCHI, FTSEMIB.MI, ^IBEX, ^AEX, ^BFX, ^ATX, PSI20.LS, ^ISEQ, ^OMXH25, ^OMXC20, ^STOXX | ok | 16 of 16 symbols resolved; CNBC agreed exactly on the Nikkei, the DAX and the CAC 40. The bridge's `previous_close` field was stale by one session for the ASX 200 (9,066.1) and the TAIEX (41,252), so those two changes are computed on the published 3 December closes |
| TradingEconomics country index pages | tradingeconomics.com/{canada,italy,spain,netherlands,belgium,austria,portugal,ireland,finland,denmark,greece}/stock-market | ok | the independent second reading for 11 region levels; every one agreed with the bridge on the close. Its AEX (1,117.00) and FTSE MIB (49,736.19) prints are the third-party values - the national wire and the exchange's own page carry 1,118.39 and 49,893.28 |
| Market wires and company releases | Reuters, AP/local10, MT Newswires, Washington Post, Globe and Mail, CNBC/Investing.com, CNA/Focus Taiwan, BigGo Finance, Kabutan, Il Sole 24 Ore Radiocor, MarketScreener, Market Index Evening Wrap, Samso Market Update, euro2day, APA via Kunkafa, GuruFocus, FT Markets, Cointelegraph, MarketWatch, TradingEconomics, Sharecast | ok | the index levels, the breadth reads and every catalyst cell in the movers tables |
| Yahoo chart API | https://query1.finance.yahoo.com/v8/finance/chart/{index} | failed: 429 rate-limited | the plain chart endpoint answered HTTP 429 with the literal body `Too Many Requests` from this egress; index levels came from the market-recap bridge, TradingEconomics and the national market wires instead |
| Yahoo dated news API | https://query2.finance.yahoo.com/v1/finance/search?q=<symbol>&newsCount=12 | failed: 429 rate-limited | the per-ticker dated-news route returned `Too Many Requests` from this egress; every catalyst was sourced inline through `web_search` against the named wires instead |

### Caveats

- **The unit convention changes every number in the file**: `market_cap` is USD, the prices are in the listing currency named by the `currency` column, and `change_pct` is a percentage.
- **One macro story, many different-shaped moves**: the OpenAI revenue report and the payrolls miss are a single trigger, but the session's shape differs by market - Japan's loss sat in the chip complex (median -0.69% against an index -2.70%), Taiwan's was broad (median -1.59% against -2.57%), Europe's was flat underneath moving indexes (medians 0.00% to +0.05%), and Australia rallied on health care while its miners fell (median +0.33% against +0.44%). A reader who takes the index level as the name-level outcome will misread all four.
- **The STOXX 600's prior close differs by source**: the wire says 656.67 and the STOXX daily series says 656.45, so today's published change of -0.01% would be +0.02% on the official series. The discrepancy is disclosed rather than reconciled away, and the same one-session staleness affected the bridge's ASX 200 and TAIEX prior closes.
- **63 rows are carry-overs**: instruments that did not trade today carry their last session's close and their last session's change, which is true of the instrument but false as a statement about the day. They are listed in `_carryover.json` with each one's last trade date and are excluded from every movers list. Canada accounts for 26 of them and Spain for 16.
- **The mover gate is a cap gate as well as a move gate**: volume >= 100,000, market cap >= $1bn and a move of 5% or more. **131** published names cleared it and **43** carried a sourced driver; the other **88** are published under `## No catalyst`, because no driver was sourced for them. The Japan cohort is the largest of them - **51 names** - because the chip complex sold off hard and the source's own drivers were the macro story rather than company news.
- **The market-session probe could not be run**: it reads the exchange's session bars from the Yahoo chart API, which was rate-limited from this egress. Every region was instead confirmed by its own scanner pull returning a 4 December session and a dated index close, and no region was excluded as closed - an unconfirmed closure is never a licence to skip one.
- **The below-floor cohort cannot be reconciled against the published prior file**: those names were not in yesterday's CSV (they were below the floor there too), so a corporate-action artefact in that cohort cannot be excluded. The published closes in the CSVs were tested against the prior session's published close wherever the name was in it.
- **Sector medians are computed on the written rows only**, so a region's rotation line reflects the names that cleared its floor, not the whole market.
