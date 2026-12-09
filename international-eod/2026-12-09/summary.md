# Cron #05 eod-international-daily - Wednesday, 09 December 2026

**OK - 16 international markets - market_cap in USD, prices in the listing currency**

## TL;DR

- **Europe closed higher and Asia closed lower, and the reason is the same on both sides: the Fed.** Europe's STOXX 600 finished **+0.43% at 656.02** with defence stocks up 2.7% and banks up 1.5% ahead of the Federal Reserve's decision, while Asia sold the chip complex after Nvidia's slide: the **Nikkei 225 fell 657.34 points (-1.09%) to 59,354.99** and the **TAIEX closed -0.88% at 38,633.29**. Canada was the outlier and rose **+0.72% to 35,679.24** after the Bank of Canada hiked. **4,256 names** were published across the 16 per-region CSVs.
- **The one consequential move was the semiconductor reversal in Tokyo, and a US trader can reach most of it.** Yesterday's chip-gear rally unwound completely - **Kokusai Electric -9.77%**, **Tokyo Electron -8.03%**, **Kioxia -5.68%** on 120.8m shares, **Disco -5.77%**, **SCREEN -5.08%** - while the game and software names cushioned the index (**Nintendo +6.01%**, **Nexon +5.23%**, **NEC +5.15%**, **Capcom +5.02%**). The US-listed lines in that cohort are **Tokyo Electron (ADR), Disco (OTC), Kioxia (OTC), Nintendo (ADR) and Nidec (ADR)**. The single biggest name move on the tape was Europe's **Nexans -20.61%** on a $4.4bn acquisition, and the day's extreme was French biotech **Inventiva -84.62%** - a four-hour halt and a delayed Phase III topline read, with a **US ADR line** (Inventiva SA, NASDAQ: IVA) that a US trader can reach directly.
- **The caveat that changes how to read it: the two central-bank moves landed after most of these markets closed, and market_cap is USD while the prices are in the listing currency.** The Fed **raised rates 25bp to 4.00-4.25% and signalled more hikes in 2027 at 14:00 ET**, after Europe's 11:30 ET close and two hours before Canada's close - so Europe's rally was priced *before* the decision, and Canada's was priced *after* the Bank of Canada's hike. And the index move is not the typical name: Japan's median published name was +0.04% against an index down 1.09%, Taiwan's was -0.80% against an index down 0.88%, and Germany's was +0.85% against a DAX up 0.84%.

## Market context

### Coverage

| Region | Venues | Universe | Unique instruments | Written | Floor (USD) | Excluded: no cap | Excluded: below floor | Excluded: below volume | Excluded: issuer unresolved | Excluded: cap mismatch | Carry-over rows | Off-official rows |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| au | 1 | 1538 | 1538 | 302 | $300M + vol >= 100,000 | 4 | 1214 | 17 | 1 | 0 | 0 | 0 |
| jp | 3 | 3901 | 3876 | 1368 | $300M | 4 | 2503 | 0 | 1 | 0 | 2 | 0 |
| tw | 2 | 2349 | 2349 | 833 | $200M | 58 | 1458 | 0 | 0 | 0 | 1 | 0 |
| ca | 3 | 4222 | 2694 | 589 | $200M | 59 | 1900 | 0 | 146 | 0 | 24 | 0 |
| eu-de | 2 | 4263 | 714 | 118 | $300M + vol >= 50,000 | 8 | 401 | 187 | 0 | 0 | 0 | 0 |
| eu-fr | 1 | 540 | 540 | 260 | $100M | 1 | 279 | 0 | 0 | 0 | 3 | 0 |
| eu-it | 1 | 376 | 376 | 175 | $100M | 2 | 199 | 0 | 0 | 0 | 4 | 0 |
| eu-es | 1 | 229 | 229 | 131 | $100M | 23 | 75 | 0 | 0 | 0 | 14 | 0 |
| eu-nl | 1 | 77 | 77 | 55 | $100M | 0 | 22 | 0 | 0 | 0 | 0 | 0 |
| eu-be | 1 | 102 | 102 | 74 | $100M | 1 | 27 | 0 | 0 | 0 | 0 | 0 |
| eu-at | 1 | 65 | 65 | 51 | $100M | 0 | 14 | 0 | 0 | 0 | 1 | 0 |
| eu-pt | 1 | 31 | 31 | 26 | $50M | 0 | 5 | 0 | 0 | 0 | 1 | 0 |
| eu-ie | 1 | 19 | 19 | 15 | $200M | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| eu-fi | 1 | 189 | 189 | 102 | $100M | 3 | 84 | 0 | 0 | 0 | 0 | 0 |
| eu-dk | 1 | 134 | 134 | 75 | $100M | 1 | 58 | 0 | 0 | 0 | 0 | 0 |
| eu-gr | 1 | 132 | 132 | 82 | $50M | 0 | 50 | 0 | 0 | 0 | 0 | 0 |
| **total** | | 18167 | 13065 | **4256** | | 164 | 8293 | 204 | 148 | 0 | 50 | 0 |

The exclusion counts are the per-reason counts in _excluded.json, not estimates, and the reconciliation identity unique_instruments == written + sum(excluded) holds for every region. Written rows are **4,256** against 4,232 on 8 December (+0.6%), inside the archive's normal band. **No line was dropped on the stale-print test and no issuer group failed the venue reconciliation today: off-official rows are 0 in every region.** Canada accounts for all 146 issuer_unresolved names, the usual Canadian preferred-line cohort, and **50 rows are carry-overs** - instruments that did not trade, which carry their last session's close and change and are excluded from every movers list.

### Index levels

| Region | Index | Close | Change | Session date | Source |
|---|---|---|---|---|---|
| it | FTSE MIB | 50,452.52 | +1.38% | 2026-12-09 | Yahoo's daily bar and quote metadata (the close is the 12/09 bar); no press close was published for the index on the day |
| at | ATX | 6,380.16 | +1.32% | 2026-12-09 | Yahoo's daily bar and quote metadata, with finanzen.net's close table agreeing (ATX 6,380, +1.3%) |
| ie | ISEQ All Share | 14,638.57 | +0.86% | 2026-12-09 | Yahoo's daily bar and quote metadata; no press close was published for the index on the day |
| de | DAX | 25,975.26 | +0.84% | 2026-12-09 | Yahoo's daily bar and quote metadata, with alertachart's European close report agreeing exactly (25,975.26, +0.8%) and Reuters/MarketWatch agreeing |
| dk | OMX Copenhagen 20 | 1,674.46 | +0.82% | 2026-12-09 | Yahoo's 12/09 daily bar (1,674.46); Yahoo carries no 12/08 bar for this index, so the prior close is the 8 December published close (1,660.85) |
| gr | ATHEX General | 2,581.84 | +0.81% | 2026-12-09 | Euronext Athens' own historical table (close 2,581.84, +0.81%, high 2,581.84) with euro2day's close report agreeing - the closing auction printed the day's high; Yahoo carries no ATHEX symbol |
| fr | CAC 40 | 8,375.78 | +0.79% | 2026-12-09 | Yahoo's daily bar and quote metadata, with the Fidelity/Sharecast Europe close agreeing exactly (8,375.78, +0.8%) |
| ca | S&P/TSX Composite | 35,679.24 | +0.72% | 2026-12-09 | Yahoo's daily bar and quote metadata (35,679.24); the Reuters Canada wrap confirms the TSX advanced after the Bank of Canada hike, and the prior close is the 8 December published close |
| * | STOXX Europe 600 | 656.02 | +0.43% | 2026-12-09 | Yahoo's daily bar and quote metadata, with Reuters' European close report agreeing (656.02, +0.4%) and MarketWatch agreeing |
| es | IBEX 35 | 19,467.20 | +0.35% | 2026-12-09 | Yahoo's daily bar and quote metadata, with alertachart's European close report agreeing (19,467.21, +0.3%) |
| fi | OMX Helsinki 25 | 6,185.26 | +0.23% | 2026-12-09 | Yahoo's daily bar and quote metadata; no press close was published for the index on the day |
| be | BEL 20 | 6,283.57 | +0.18% | 2026-12-09 | Yahoo's daily bar and quote metadata, with alertachart's European close report agreeing (6,283.57, +0.2%) |
| pt | PSI 20 | 9,659.95 | +0.09% | 2026-12-09 | Yahoo's daily bar and quote metadata; no press close was published for the index on the day |
| nl | AEX | 1,121.46 | -0.08% | 2026-12-09 | Yahoo's daily bar and quote metadata; no press close was published for the index on the day |
| au | S&P/ASX 200 | 9,084.40 | -0.56% | 2026-12-09 | Yahoo's daily bar and quote metadata, with the Marcus Today end-of-day close report agreeing (9,084, -0.6%) and TopShares' ASX 300 wrap |
| * | TOPIX | 3,870.89 | -0.57% | 2026-12-09 | Kabuto Wire's close level reported via the Japan closing report - a press-only level: no Yahoo symbol carries the TOPIX |
| tw | TAIEX | 38,633.29 | -0.88% | 2026-12-09 | TWSE's own close (38,633.29, -343.52, -0.88%, turnover NT$539.53bn) with Focus Taiwan-CNA and Bloomberg's index page agreeing exactly; Yahoo's quote metadata agrees |
| jp | Nikkei 225 | 59,354.99 | -1.10% | 2026-12-09 | Kabutan's close report (59,354.99, -657.34) with Yahoo's quote metadata agreeing exactly; Yahoo's daily bar for 12/09 had not published at the fire hour |

### Regional breadth

| Region | Rows | Median | Up / down / flat | Min | Max |
|---|---|---|---|---|---|
| au | 302 | -0.46% | 108 / 178 / 16 | -9.16% | +12.74% |
| jp | 1368 | +0.04% | 693 / 643 / 32 | -18.40% | +8.41% |
| tw | 833 | -0.80% | 236 / 545 / 52 | -9.88% | +10.00% |
| ca | 589 | +0.44% | 368 / 180 / 41 | -7.10% | +15.81% |
| eu-de | 118 | +0.85% | 83 / 33 / 2 | -15.59% | +27.81% |
| eu-fr | 260 | +0.00% | 129 / 105 / 26 | -84.62% | +6.59% |
| eu-it | 175 | +0.45% | 107 / 56 / 12 | -16.90% | +6.87% |
| eu-es | 131 | +0.00% | 60 / 44 / 27 | -4.25% | +9.91% |
| eu-nl | 55 | +0.04% | 28 / 25 / 2 | -3.47% | +3.77% |
| eu-be | 74 | +0.06% | 38 / 29 / 7 | -2.34% | +8.30% |
| eu-at | 51 | +0.47% | 29 / 11 / 11 | -3.24% | +4.93% |
| eu-pt | 26 | +0.00% | 10 / 12 / 4 | -1.20% | +2.13% |
| eu-ie | 15 | +0.23% | 8 / 5 / 2 | -3.52% | +3.87% |
| eu-fi | 102 | -0.14% | 40 / 55 / 7 | -3.15% | +8.79% |
| eu-dk | 75 | +0.50% | 49 / 19 / 7 | -2.46% | +5.44% |
| eu-gr | 82 | +0.00% | 38 / 30 / 14 | -2.88% | +5.41% |

**The index move and the typical name disagree where it matters.** Japan's median published name was +0.04% - 693 names up against 643 down - against a Nikkei down 1.09%: the index was dragged by the chip complex while the game, software and motor names carried the median, so the index and the typical name pointed in opposite directions. Taiwan was the mirror image and much weaker than its index suggests: a -0.80% median with 236 names up against 545 down, while Taiwan's own market breadth print was 690 advancers against 1,432 decliners across TWSE and TPEx - the published subset hides how weak the market actually was. **Germany and Canada tracked their indexes closely** (a +0.85% median against a DAX up 0.84%, a +0.44% median against a TSX up 0.72%), and Finland was the one European market whose median fell while its index rose.

## Top movers

A name is published here only when a driver was **sourced**: a company-specific event, or a named sector or macro move that covers that name's own business. The rule is the same for every region - a published row with volume >= 100,000, a market cap >= $1bn and a move of 5% or more - a name that did not trade today is excluded, and a **decliner never inherits the session's rally narrative**: without a company-specific driver of its own it goes to the No catalyst section. Of the **48** names that cleared the gate, **29** carry a sourced driver and are published below; the other **19** are in the No catalyst section.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `ASX:MP1` | Megaport Ltd. | **+12.74%** | 13.63 AUD | 4.24m | $1.89B | OTC | **Rebounded after yesterday's trading halt**: the data-centre and connectivity provider addressed the ASX's price query and disclosed the cybersecurity incident that halted the shares on 8 December; TopShares put Megaport top of the ASX 200's daily gainers (TopShares; ABC News live blog, 9 Dec) |
| `ASX:NST` | Northern Star Resources Ltd | **-9.16%** | 23.8 AUD | 16.03m | $24.60B | OTC | **Gold Fields withdrew its A$39.3bn takeover proposal** for the miner after Northern Star rejected the sweetened bid; the shares opened ~12% lower and closed 9.16% down at A$23.80 (ABC News live blog; Cameron Micallef's ASX close note, 9 Dec) |
| `ASX:NXT` | Nextdc Limited | **+8.70%** | 10.37 AUD | 8.09m | $4.78B | OTC | **Jumped on renewed takeover speculation** that the data-centre operator could become a target, alongside news that power distributor Jemena would replace its concrete power poles in Melbourne's west with wooden ones (RTTNews; ABC News live blog, 9 Dec) |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSE:6525` | Kokusai Electric Corporation | **-9.77%** | 5072 JPY | 15.76m | $8.28B | OTC | **The chip complex was sold after US chip weakness**: the Philadelphia Semiconductor Index slipped ~0.7% overnight as Nvidia's slide continued, and Kabutan's close report names Kokusai among the chip names that tumbled sharply (Kabutan, 9 Dec) |
| `TSE:8035` | Tokyo Electron Ltd. | **-8.03%** | 8078 JPY | 24.52m | $126.78B | ADR | **Same chip-gear selloff**: Tokyo Electron tumbled sharply with the semiconductor names as the US Philadelphia Semiconductor Index fell ~0.7% and Nvidia kept sliding ahead of its delayed quarterly filing (Kabutan, 9 Dec) |
| `TSE:7974` | Nintendo Co., Ltd. | **+6.01%** | 8906 JPY | 13.93m | $60.08B | ADR | **The game makers limited the Nikkei's losses** - Nintendo rose 6.01% to Y8,906 as software and game names bought the dip against the chip selloff (Reuters via Kabutan; MarketScreener, 9 Dec) |
| `TSE:6146` | Disco Corporation | **-5.77%** | 44910 JPY | 2.31m | $32.08B | OTC | **Fell with the chip-gear complex** as the US Philadelphia Semiconductor Index dropped ~0.7% overnight and Nvidia's slide weighed on the Tokyo close (Kabutan, 9 Dec) |
| `TSE:285A` | Kioxia Holdings Corporation | **-5.68%** | 9377 JPY | 120.76m | $101.56B | OTC | **Saw heavy selling with the memory and chip names** after the US chip session weakened and Nvidia kept sliding (Kabutan, 9 Dec) |
| `TSE:5016` | JX Advanced Metals Corporation | **-5.56%** | 1987.5 JPY | 20.02m | $12.38B | ADR | **Fell with the semiconductor supply chain**: JX Advanced Metals ranked among the Nikkei's sharpest decliners in a session where the chip names tracked the US Philadelphia Semiconductor Index's ~0.7% drop (Kabutan; MarketScreener, 9 Dec) |
| `TSE:6315` | Towa Corporation | **-5.34%** | 2518 JPY | 3.85m | $1.24B | OTC | **Fell with the chip-gear complex** as US chip weakness and Nvidia's slide set the tone for the Tokyo session (Kabutan, 9 Dec) |
| `TSE:3659` | NEXON Co., Ltd. | **+5.23%** | 3443 JPY | 2.25m | $15.47B | none | **Rose alongside Nintendo as game makers were among the groups limiting losses** in a weak Tokyo session (Reuters via Kabutan, 9 Dec) |
| `TSE:6701` | NEC Corporation | **+5.15%** | 5550 JPY | 12.75m | $44.46B | OTC | **Computer firms cushioned the benchmark's decline**, with NEC up 5.15% while the chip complex dragged the Nikkei down (Reuters via Kabutan, 9 Dec) |
| `TSE:7735` | SCREEN Holdings Co., Ltd | **-5.08%** | 7533 JPY | 2.89m | $9.18B | OTC | **Fell with the chip-gear complex** after the US Philadelphia Semiconductor Index dropped ~0.7% overnight (Kabutan, 9 Dec) |
| `TSE:9697` | Capcom Co., Ltd. | **+5.02%** | 4453 JPY | 1.94m | $11.00B | OTC | **Advanced as another games name holding up against the market's retreat**, with the software and game complex limiting the Nikkei's fall (Reuters via Kabutan; MarketScreener, 9 Dec) |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TWSE:3044` | Tripod Technology Corporation | **+9.99%** | 534 TWD | 9.12m | $7.74B | none | **Reached the 10% daily limit at NT$534** - the PCB maker topped the day's gainers and was one of 20 limit-up names as the AI-hardware complex kept buying while the TAIEX fell (FunSTX limit-up list; Investing.com close report, 9 Dec) |
| `TWSE:2345` | Accton Technology Corp. | **+9.93%** | 1660 TWD | 9.66m | $25.94B | none | **November revenue of NT$46.599bn, up 106.6% year on year and the fourth straight month above NT$40bn**, and the networking maker closed locked at the 10% daily limit at NT$1,660 (Gate News; TWSE close, 9 Dec) |
| `TWSE:6472` | Bora Pharmaceuticals Co Ltd | **+7.47%** | 302 TWD | 1.54m | $1.09B | ADR | **November consolidated revenue of NT$2.07bn, up 38.05% year on year** (Bora Pharmaceuticals release, 9 Dec). The release is dated 9 Dec and its timestamp relative to the TWSE close is not asserted here, so the link to the session is indicative |
| `TWSE:2467` | C Sun Mfg. Ltd. | **+6.67%** | 272 TWD | 1.85m | $1.25B | none | **Follow-through on Tuesday's November revenue print**: C Sun Mfg reported November revenue of NT$1.148bn against NT$582.4m a year earlier - a 97% jump - released during Tuesday's session (TWSE filing via SquawkNews, 8 Dec) |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `TSX:NWC` | North West Company Inc. | **+15.81%** | 66.01 CAD | 794k | $1.90B | NYSE | **Third-quarter sales of C$674.8m beat the C$660.2m consensus**, with same-store sales up 6.4% against a 1.7% decline a year earlier, adjusted EPS of 96 cents versus 86 cents expected, adjusted EBITDA of C$101m versus C$94m expected and a quarterly dividend of $0.42 declared; the stock topped the TSX (Globe and Mail; Baystreet; MarketBeat, 9 Dec) |
| `TSX:GRGD` | Groupe Dynamite Inc. | **+10.17%** | 70.83 CAD | 753k | $4.92B | OTC | **Third-quarter non-GAAP EPS of C$1.03 on revenue of C$462.5m, up 27.4% year on year**, and the company updated its fiscal-2026 guidance ranges (company release via Seeking Alpha, 9 Dec) |
| `TSX:PXT` | Parex Resources Inc. | **+6.80%** | 20.25 CAD | 1.72m | $1.28B | ADR | **The energy sector led the TSX** with the Energy Capped index up 1.1% after the Bank of Canada hike and on firm commodity prices (RTTNews Canada wrap, 9 Dec) |
| `TSX:LUG` | Lundin Gold Inc. | **+6.22%** | 105.04 CAD | 1.05m | $16.78B | OTC | **The precious-metals bid lifted the gold miners** - gold was up 0.7% at about $3,784/oz and the TSX materials index rose about 2% (RTTNews Canada wrap; finanzen.net close table, 9 Dec) |
| `TSX:MAU` | Montage Gold Corp. | **+6.20%** | 16.09 CAD | 970k | $4.34B | OTC | **Reported drilling results at the Wende exploration property in Cote d'Ivoire** (company release via MarketScreener, 9 Dec) |
| `TSX:CLS` | Celestica Inc. | **+6.16%** | 289.53 CAD | 464k | $24.16B | NYSE | **Technology led the TSX after the Bank of Canada hike** - the technology sector index gained 2.6% with Celestica up about 5.5% intraday on continued AI-infrastructure demand (Reuters Canada wrap; AAII, 9 Dec) |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `XETR:TUI1` | TUI AG | **+9.25%** | 7.438 EUR | 11.60m | $3.76B | OTC | **Full-year underlying operating earnings came in slightly above expectations and the group forecast further profit growth in 2027**, lifting the German travel group 9% and the travel-and-leisure sector 1.1% (Reuters; Business Times, 9 Dec) |
| `XETR:TKA` | thyssenkrupp AG | **+5.56%** | 10.505 EUR | 3.65m | $6.74B | ADR | **Recovered half of Tuesday's 10.9% guidance-driven collapse**, closing 5.6% higher at EUR10.51 as the fourth-biggest MDAX gainer, helped by defence-sector strength - its 51%-held marine unit TKMS rose 4.7% (aktiencheck.de; admiralmarkets, 9 Dec) |
| `XETR:R3NK` | RENK Group AG | **+5.49%** | 37.25 EUR | 798k | $3.84B | OTC | **Confirmed its 2030 mid-term targets** and rallied with the defence sector, which rose 2.7% on the STOXX 600 (Reuters, 9 Dec) |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `EURONEXT:NEX` | Nexans SA | **-20.61%** | 98.6 EUR | 1.16m | $5.91B | none | **Agreed to buy Mexico's ViaKable from Xignux for $4.4bn**, funded by issuing new shares and raising debt; the shares slumped 20.6% to EUR98.60 and were the largest faller on the STOXX 600 (WSJ; Reuters; Investing.com, 9 Dec) |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing | Catalyst |
|---|---|---|---|---|---|---|---|
| `OMXHEX:TYRES` | Nokian Renkaat Oyj | **+8.79%** | 13.99 EUR | 978k | $1.93B | none | **Raised its 2026 segment margin outlook to above 10% and issued a positive profit warning** (company guidance via the Nordic market wrap, 9 Dec) |

## Below the gate

Names that moved hard but fell **below the cap floor**, so they are not in the CSVs (_excluded.json, reason below_cap_floor) - published, because a -59% or a +24% move is not noise. Their tickers are printed **without** the backtick format used for CSV rows precisely because they are not CSV rows. The three largest per region are shown; the full list is in _excluded.json. **Most of them are sub-cent micro-caps whose percentage carries little information** - their prices, not their percentages, are the signal.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| ASX:BIT | Biotron Limited | **+100.00%** | 0.002 | 529k | $1.84M | below the au cap floor |
| ASX:WHK | WhiteHawk Ltd. | **+50.00%** | 0.003 | 1.92m | $2.78M | below the au cap floor |
| ASX:GSE | Gulf Stream Energy Ltd | **-50.00%** | 0.001 | 9.51m | $4.22M | below the au cap floor |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TSE:2459 | AUN Consulting, Inc. | **+38.96%** | 107 | 118k | $3.58M | below the jp cap floor |
| TSE:4582 | Symbio Pharmaceuticals Limited | **+34.62%** | 105 | 84.54m | $60.22M | below the jp cap floor |
| TSE:4260 | Hybrid Technologies Co.,Ltd. | **-19.16%** | 270 | 5.08m | $23.82M | below the jp cap floor |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| TPEX:6639 | Grand Green Energy Corp. | **-23.49%** | 1.14 | 1.92m | $2.61M | below the tw cap floor |
| TPEX:7785 | Pershing Technology Services Corporation | **-13.04%** | 32 | 185k | $37.22M | below the tw cap floor |
| TPEX:4117 | General Biologicals Corp. | **-11.77%** | 6.97 | 159k | $16.97M | below the tw cap floor |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| CSE:SYAI | Syntheia Corp. | **+100.00%** | 0.01 | 758k | $828.90K | below the ca cap floor |
| TSXV:BST | Bessor Minerals Inc. | **+100.00%** | 0.01 | 961k | $109.87K | below the ca cap floor |
| CSE:TGIF | 1933 Industries, Inc. | **+100.00%** | 0.01 | 1.15m | $1.83M | below the ca cap floor |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| XETR:HGEA | hGears AG | **-14.22%** | 0.386 | 238k | $5.09M | below the eu-de cap floor |
| XETR:TPG0 | Platform Group SE & Co. KGaA | **-6.85%** | 0.381 | 248k | $11.72M | below the eu-de cap floor |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:ALNEV | Neovacs SA | **-19.18%** | 0.0236 | 4.57m | $57.87K | below the eu-fr cap floor |
| EURONEXT:ALTAO | Aton | **+18.92%** | 0.0088 | 57.31m | $9.09M | below the eu-fr cap floor |
| EURONEXT:NACON | Nacon SAS | **-8.92%** | 0.0378 | 211k | $5.02M | below the eu-fr cap floor |

### eu-it

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| MIL:VNT | Vantea Smart S.p.A. | **+16.45%** | 0.885 | 130k | $10.62M | below the eu-it cap floor |
| MIL:AEF | Aeffe S.p.A. | **+15.66%** | 0.096 | 540k | $8.89M | below the eu-it cap floor |
| MIL:GML | G.M. Leather S.P.A. | **-6.92%** | 0.242 | 101k | $4.85M | below the eu-it cap floor |

### eu-es

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| BME:SAI | Substrate Artificial Intelligence SA | **+7.39%** | 0.0247 | 5.65m | $23.29M | below the eu-es cap floor |

### eu-nl

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:EBUS | Ebusco Holding N.V. | **-12.91%** | 0.085 | 2.66m | $43.10M | below the eu-nl cap floor |
| EURONEXT:SIFG | Sif Holding N.V. | **+6.75%** | 2.69 | 135k | $81.95M | below the eu-nl cap floor |

### eu-be

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| EURONEXT:OXUR | Oxurion NV | **-25.71%** | 0.0052 | 12.49m | $1.77M | below the eu-be cap floor |

### eu-fi

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | Why it is here |
|---|---|---|---|---|---|---|
| OMXHEX:MODU | Modulight Oyj | **+42.41%** | 2.3 | 606k | $74.79M | below the eu-fi cap floor |
| OMXHEX:BIOBV | Biohit Oyj Class B | **+6.14%** | 1.815 | 382k | $28.29M | below the eu-fi cap floor |

## No catalyst

Names that moved with **no sourced driver** - no company release, no filing, no analyst action, and no sourced sector or macro move behind them - kept separate so they do not dilute the mover table. Every one of them is a published CSV row. They are the largest movers that cleared the gate without a driver, sorted by absolute move, and the full published row for each is in the region's CSV.

### au

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `ASX:BPT` | Beach Energy Limited | **+5.76%** | 1.01 AUD | 19.47m | $1.43B | OTC |

### jp

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSE:6594` | Nidec Corporation | **+8.41%** | 1714 JPY | 9.83m | $11.24B | ADR |
| `TSE:2875` | Toyo Suisan Kaisha, Ltd. | **+6.74%** | 12120 JPY | 951k | $7.19B | ADR |
| `TSE:2160` | GNI Group Ltd. | **-5.57%** | 2339 JPY | 5.25m | $1.01B | none |
| `TSE:3046` | JINS HOLDINGS Inc. | **+5.29%** | 7360 JPY | 386k | $1.01B | OTC |
| `TSE:9468` | Kadokawa Corporation | **+5.24%** | 3677 JPY | 641k | $2.96B | none |

### tw

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TPEX:7861` | Bellwether Electronic Corp. | **-9.33%** | 554 TWD | 515k | $1.20B | none |
| `TPEX:4979` | Luxnet Corporation | **+7.46%** | 338.5 TWD | 18.05m | $1.36B | none |
| `TPEX:7828` | Innostar Service Inc | **-7.25%** | 1280 TWD | 192k | $1.70B | none |
| `TPEX:8069` | E Ink Holdings Inc | **+6.30%** | 135 TWD | 13.78m | $4.45B | none |
| `TPEX:6274` | Taiwan Union Technology Corporation | **-6.06%** | 651 TWD | 14.44m | $6.30B | none |
| `TPEX:3529` | eMemory Technology, Inc. | **+5.59%** | 3115 TWD | 1.41m | $6.54B | none |
| `TWSE:6919` | Caliway Biopharmaceuticals Co Ltd | **+5.53%** | 80.1 TWD | 19.03m | $3.59B | none |
| `TWSE:2368` | Gold Circuit Electronics Ltd | **-5.46%** | 744 TWD | 13.76m | $12.53B | none |
| `TPEX:3163` | Browave Corporation | **+5.28%** | 418.5 TWD | 9.33m | $1.14B | none |

### ca

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `TSX:AC` | Air Canada | **+6.05%** | 24.71 CAD | 3.17m | $4.14B | OTC |
| `TSX:LUNR` | LunR Royalties Corp | **+5.52%** | 17.2 CAD | 212k | $1.38B | OTC |

### eu-de

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `XETR:SAX` | Stroeer SE & Co. KGaA | **+6.97%** | 43.9 EUR | 2.04m | $2.46B | ADR |

### eu-fr

| Ticker | Name | Change | Close | Volume | Mkt cap (USD) | US listing |
|---|---|---|---|---|---|---|
| `EURONEXT:NANO` | Nanobiotix SA | **-5.38%** | 28.5 EUR | 140k | $1.67B | ADR |

## Method, source health & caveats

### Method

- **Universe** - the TradingView per-country scanner for each region, filtered on the ISSUER's country field (the `filter` key, not `filters`), one complete pull per region, each asserted on the set test (rows == totalCount and unique symbols == totalCount). 16 of 16 regions passed; the America scanner was pulled the same way for the US-listing map and the cross-venue cap check. Type `stock` rows only.
- **Floors** - applied AFTER converting the cap to USD: au and jp $300M, tw, ca and eu-ie $200M, eu-fr/it/es/nl/be/at/fi/dk $100M, eu-pt and eu-gr $50M; au also carries a 100,000 volume gate and eu-de 50,000, applied to company liquidity (the maximum volume across the company's venue rows).
- **FX** - frankfurter.dev (local currency per 1 USD), rate date 2026-12-09; TWD from open.er-api.com/v6/latest/USD (Wed, 09 Dec 2026 00:02:32 +0000). The tables are local currency per 1 USD, so the conversion is a DIVISION (usd_cap = market_cap_basic / FX_per_USD).
- **Venue collapse** - the issuer's PRIMARY venue's line wins (au ASX; jp TSE, NAG, FSE, SAPSE; tw TWSE, TPEX; ca TSX, TSXV, CSE, NEO; eu-de XETR, FWB, LSX, LS, GETTEX, DUS, MUN, SWB, TRADEGATE, HAM, HAN), then a reported cap, then volume. A line whose implied prior close does not reconcile with the prior session's published close within 5% is dropped as a stale venue print and counted in off-official rows.
- **Cap carrier** - the cap is resolved to the issuer's PRIMARY (common) line, converted ONCE using the primary line's currency, and every line of that issuer carries that one USD figure; `cap_source_symbol` records the line the cap came from. A group with no common line is excluded as `issuer_unresolved`, and a carried cap that fails the same-issuer assertion drops the group as `cap_issuer_mismatch`.
- **Venue-official price** - where an exchange's own close was available it was published, with the third-party reading in `price_conflict`; no row carries a conflict today (the ATHEX close came from Euronext Athens' own table and every other index from Yahoo's daily bar, so no third-party/official split arose).
- **Schema** - 18 columns, unchanged from the previous session: date,ticker,name,open,high,low,close,volume,change_pct,market_cap,pe_ratio,sector,currency,exchange,cap_source_symbol,share_class,us_listing,price_conflict.
- **Files written** - /workspace/international-eod/2026-12-09/ : 16 per-region CSVs, summary.md, _manifest.json, _excluded.json, _carryover.json.

### Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| TradingView per-country scanners (16 regions) | POST scanner.tradingview.com/{country}/scan with the country filter | ok | 16 complete pulls, every one passed the set test (rows == totalCount == unique symbols); universe 18,167 rows |
| TradingView America scanner | POST scanner.tradingview.com/america/scan (types stock+dr) | ok | 13,370 rows, 1,638 depositary receipts - the US-listing map and the cross-venue cap second reading |
| FX - Frankfurter | api.frankfurter.dev/v1/latest?base=USD | ok | rate date 2026-12-09 |
| FX - open.er-api (TWD) | open.er-api.com/v6/latest/USD | ok | TWD 32.966546 |
| Index levels - Yahoo chart API | query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=2y&interval=1d | ok | 16 of 16 headline indexes plus the TOPIX from press; the US indexes are not part of this artifact |
| Session probes (16 regions) | market_session_probe.py --region {region} --date 2026-12-09 | ok | 16 of 16 reported traded=yes - no region was closed, so no region was removed from the artifact |
| Catalyst research | Reuters, WSJ, Kabutan, Focus Taiwan-CNA, TWSE, Euronext Athens, Globe and Mail, ABC News live blog, TopShares, RTTNews, finanzen.net, alertachart, Gate News, SquawkNews and company releases | ok | every published catalyst names its source and its date |

### Caveats

- **The two central-bank decisions landed after most of these markets had closed.** The Bank of Canada hiked in the Canadian morning, so Canada's close reflects it; the Fed raised its target range 25bp to 4.00-4.25% and signalled more hikes in 2027 at 14:00 ET, which is **after** Europe's 11:30 ET close and **before** Canada's 16:00 ET close. Europe's rally was therefore priced *ahead* of the decision, and the US session that followed is not in this artifact - the US EOD cron owns it.
- **50 rows are carry-overs** - instruments that did not trade on 9 December carry their last session's close and change from the scanner. They are disclosed in _carryover.json with each instrument's last trade date, and they are excluded from every movers list.
- **The Nikkei and the TAIEX daily bars had not published at the fire hour.** Their closes come from Yahoo's quote metadata (stamped 15:45 JST and 13:33 TST) and are corroborated exactly by Kabutan's close report and TWSE's own close table; the prior closes are the 8 December published closes.
- **Yahoo carries no ATHEX index symbol and no 12/08 bar for the OMX Copenhagen 20.** Greece's level comes from Euronext Athens' own historical table (2,581.84, +0.81%, closing at the day's high) and Denmark's prior close is the 8 December published close.
- **Investing.com's Taiwan close report reads -1.15% while TWSE's own close is -0.88%.** The official TWSE close is published, and the third-party reading is recorded here as the disagreement.
- **Bora Pharmaceuticals' November revenue release is dated 9 December but its timestamp relative to the TWSE close is not asserted**, so the link to the session is indicative rather than established.
- **The largest published move was checked for a corporate-action artefact before publication**: Nexans (-20.61%) opened at EUR111.80 against a EUR124.20 prior close, so the move is a real reaction to the acquisition, not a contract adjustment; no other published mover carries a split-like signature.
- **Sector rotation over the liquid subset (volume >= 100,000, median change):** Technology Services +0.83%, Non-Energy Minerals +0.66%, Transportation +0.63%, Energy Minerals +0.54%, Consumer Non-Durables +0.47%; weakest were Producer Manufacturing -0.27%, Finance -0.28%, Distribution Services -0.31%, Process Industries -0.36%, Electronic Technology -1.26%.
- **Inventiva's -84.62% is a real move, not a corporate-action artefact.** The French biotech was halted for four hours and said it was not in a position to report the expected Phase III topline results for lanifibranor; Reuters reported it was on track for its biggest one-day drop on record, and both the Paris line (EUR0.4545, -84.62%) and the US line (-82.62%) agree. It is published in eu-fr.csv but falls below the $1bn mover gate, so it is not in any movers table; its move is the France breadth minimum.
- **Two venue lines of one issuer can both be published with different change_pct** (TUI AG on XETR and LSX, Manulife and Fairfax in Canada, AP Moller in Denmark, Eiffage in France). The venue collapse groups an issuer's lines by description and symbol family, so a differently-notated venue symbol stays a separate group. The cap is identical on both lines - the same issuer-level USD figure - but the session's move is the venue's own print.
- **19 published movers carry no sourced driver** and are listed in the No catalyst section rather than the mover table, so the mover table is the actionable half of the file.

