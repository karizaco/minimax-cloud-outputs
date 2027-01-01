# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2027-01-01 · **Covers:** 343 distinct name(s) across 5 routines; 1096 on the 200-name master board · read-only

> **Read this before the table.**
>
> 1. **The five routines are not looking at the same thing, and that is the
>    finding.** The sweep describes the PREVIOUS session's tape (its metrics
>    are T+1), the gap brief describes THIS morning's pre-market, and the
>    flow screen describes the close. A name can appear in more than one
>    only if it persisted across that boundary.
> 2. **A count of one is not a weak signal; it is an unconfirmed one.** It means
>    no other routine saw the name, which is a fact worth having and not the
>    same thing as the routine being wrong.
> 3. **This artifact counts. It does not score.** No name is ranked, sized or
>    recommended, and no name is called a setup.

## What each routine published

| Routine | What it is | Names |
|---|---|---|
| `screen` | the 18:30 sweep - Tier-A and Focus | 12 |
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 46 |
| `options_flow` | the 16:35 unusual-options-flow screen | 39 |
| `reminders` | the 06:00 earnings-reminder watchlist | 16 |
| `reactions` | the 08:00 earnings-reaction scanner | 273 |
| `master board` | the 200-name screen output the tiers are cut from | 1096 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 16 — ADRX, ARQQ, ASST, IBRX, ICHR, IREN, KMX, LEN, LMND, MEI |
| options_flow & reactions | 16 — AMD, ANT, AVGO, BMNR, CRWV, GOOG, GOOGL, INTC, MRNA, MRVL |
| screen & reactions | 8 — EXK, FLNC, FRVO, ICHR, JBL, SHAZ, TXG, XENE |
| reminders & reactions | 3 — ACN, MU, NTRA |
| gap_brief & options_flow | 2 — MRNA, ORCL |
| screen & gap_brief | 1 — ICHR |
| options_flow & reminders | 1 — MU |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 4 |
| 2 | 35 |
| 1 | 304 |

**39 of 343 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ICHR | screen, gap_brief, reactions | yes | no | yes |
| MRNA | gap_brief, options_flow, reactions | yes | no | no |
| MU | options_flow, reminders, reactions | yes | no | no |
| ORCL | gap_brief, options_flow, reactions | yes | no | no |
| ACN | reminders, reactions | yes | no | no |
| ADRX | gap_brief, reactions | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| ARQQ | gap_brief, reactions | no | no | no |
| ASST | gap_brief, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| BMNR | options_flow, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| EXK | screen, reactions | yes | yes | yes |
| FLNC | screen, reactions | yes | yes | yes |
| FRVO | screen, reactions | yes | yes | yes |
| GOOG | options_flow, reactions | yes | no | no |
| GOOGL | options_flow, reactions | yes | no | no |
| IBRX | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| IREN | gap_brief, reactions | yes | no | no |
| JBL | screen, reactions | yes | no | yes |
| KMX | gap_brief, reactions | yes | no | no |
| LEN | gap_brief, reactions | yes | no | no |
| LMND | gap_brief, reactions | yes | no | no |
| MEI | gap_brief, reactions | no | no | no |
| MLKN | gap_brief, reactions | no | no | no |
| MRVL | options_flow, reactions | yes | no | no |
| MSTR | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NTRA | reminders, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| SBET | gap_brief, reactions | no | no | no |
| SHAZ | screen, reactions | yes | yes | yes |
| SPCX | options_flow, reactions | yes | no | no |
| TEM | gap_brief, reactions | yes | no | no |
| TXG | screen, reactions | yes | yes | yes |
| USAR | gap_brief, reactions | yes | no | no |
| XENE | screen, reactions | yes | yes | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AGXI | gap_brief | no | no | no |
| AMOD | gap_brief | no | no | no |
| AMSF | gap_brief | no | no | no |
| ARCT | gap_brief | no | no | no |
| AVZO | gap_brief | no | no | no |
| BRVE | gap_brief | yes | no | no |
| CDT | gap_brief | no | no | no |
| ELRY | gap_brief | no | no | no |
| FCEL | gap_brief | yes | no | no |
| FOFO | gap_brief | no | no | no |
| GLXY | gap_brief | yes | no | no |
| GRAL | gap_brief | yes | no | no |
| IA | gap_brief | yes | no | no |
| IMCC | gap_brief | no | no | no |
| LVWR | gap_brief | no | no | no |
| MCHB | gap_brief | no | no | no |
| MIRA | gap_brief | no | no | no |
| NIVF | gap_brief | no | no | no |
| NUAI | gap_brief | yes | no | no |
| OCC | gap_brief | no | no | no |
| OII | gap_brief | no | no | no |
| PACB | gap_brief | no | no | no |
| PYXS | gap_brief | no | no | no |
| QNME | gap_brief | no | no | no |
| RLAY | gap_brief | yes | no | no |
| ROMA | gap_brief | no | no | no |
| RZLV | gap_brief | no | no | no |
| TE | gap_brief | no | no | no |
| TMC | gap_brief | no | no | no |
| WIMI | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| GRAB | options_flow | no | no | no |
| HBAN | options_flow | yes | no | no |
| IONQ | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LAES | options_flow | yes | no | no |
| LYG | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| STLA | options_flow | no | no | no |
| TLT | options_flow | no | no | no |
| AAOI | reactions | yes | no | no |
| ABSI | reactions | yes | no | no |
| ACMR | reactions | yes | no | no |
| ADI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AG | reactions | yes | no | no |
| AGLT | reactions | yes | no | no |
| AGX | reactions | yes | no | no |
| AIXA | reactions | no | no | no |
| ALAB | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMBA | reactions | yes | no | no |
| AMBQ | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMPX | reactions | yes | no | no |
| AMSC | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| AQ | reactions | no | no | no |
| ARG | reactions | no | no | no |
| ARHS | reactions | no | no | no |
| ARRY | reactions | yes | no | no |
| ASM | reactions | no | no | no |
| ASTS | reactions | yes | no | no |
| ASX | reactions | yes | no | no |
| ATEN | reactions | yes | no | no |
| ATEX | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AVEX | reactions | yes | no | no |
| AVT | reactions | yes | no | no |
| AWHCL | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| AZTA | reactions | no | no | no |
| BE | reactions | yes | no | no |
| BEAM | reactions | yes | no | no |
| BESI | reactions | no | no | no |
| BETA | reactions | yes | no | no |
| BKV | reactions | yes | no | no |
| BLBD | reactions | yes | no | no |
| BO | reactions | no | no | no |
| BRUN | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| BTDR | reactions | yes | no | no |
| CAMT | reactions | yes | no | no |
| CDNA | reactions | yes | no | no |
| CDNS | reactions | no | no | no |
| CEG | reactions | yes | no | no |
| CELC | reactions | yes | no | no |
| CIEN | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CLF | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| COIN | reactions | yes | no | no |
| CRCL | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRL | reactions | no | no | no |
| CRML | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| CURY | reactions | no | no | no |
| CVI | reactions | yes | no | no |
| CYTK | reactions | yes | no | no |
| DAVE | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DHT | reactions | yes | no | no |
| DNA | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| ECG | reactions | yes | no | no |
| ECO | reactions | yes | no | no |
| ELG | reactions | no | no | no |
| ELPE | reactions | no | no | no |
| EMR | reactions | yes | no | no |
| EPD | reactions | no | no | no |
| EROC | reactions | yes | no | no |
| ETN | reactions | yes | no | no |
| EVN | reactions | no | no | no |
| FFIV | reactions | yes | no | no |
| FIGR | reactions | yes | no | no |
| FILM | reactions | no | no | no |
| FLEX | reactions | yes | no | no |
| FLY | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| FTNT | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GFS | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GNRC | reactions | yes | no | no |
| GS | reactions | no | no | no |
| GTK | reactions | no | no | no |
| HAFN | reactions | no | no | no |
| HBM | reactions | yes | no | no |
| HLIT | reactions | yes | no | no |
| HOOD | reactions | yes | no | no |
| HUBN | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| HYMC | reactions | no | no | no |
| IBKR | reactions | yes | no | no |
| IBM | reactions | yes | no | no |
| ILMN | reactions | yes | no | no |
| INFQ | reactions | yes | no | no |
| INOD | reactions | yes | no | no |
| IQMX | reactions | yes | no | no |
| KKR | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KLIC | reactions | yes | no | no |
| KOD | reactions | yes | no | no |
| KTY | reactions | no | no | no |
| LASR | reactions | yes | no | no |
| LBRT | reactions | yes | no | no |
| LGN | reactions | yes | no | no |
| LITE | reactions | yes | no | no |
| LPIN | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| MARA | reactions | yes | no | no |
| MCOT | reactions | no | no | no |
| METAM | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRK | reactions | yes | no | no |
| MRVI | reactions | yes | no | no |
| MS | reactions | no | no | no |
| MTSI | reactions | yes | no | no |
| MWH | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| MYCR | reactions | no | no | no |
| NANEXA | reactions | no | no | no |
| NEM | reactions | yes | no | no |
| NOW | reactions | yes | no | no |
| NSE | reactions | no | no | no |
| NTAP | reactions | yes | no | no |
| NTSK | reactions | yes | no | no |
| NVAX | reactions | yes | no | no |
| NVMI | reactions | no | no | no |
| NVT | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NXPI | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| ON | reactions | yes | no | no |
| ONDS | reactions | yes | no | no |
| ONT | reactions | no | no | no |
| ONTO | reactions | yes | no | no |
| OPTIMA | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PANW | reactions | yes | no | no |
| PDFS | reactions | yes | no | no |
| PENG | reactions | yes | no | no |
| PLTR | reactions | yes | no | no |
| PLXS | reactions | no | no | no |
| POWI | reactions | yes | no | no |
| PRY | reactions | no | no | no |
| PTEN | reactions | yes | no | no |
| PURR | reactions | yes | no | no |
| PWR | reactions | yes | no | no |
| PXM | reactions | no | no | no |
| QCOM | reactions | yes | no | no |
| QXO | reactions | yes | no | no |
| RBRK | reactions | yes | no | no |
| RDW | reactions | yes | no | no |
| RH | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RLCO | reactions | no | no | no |
| RMBS | reactions | yes | no | no |
| RPI | reactions | no | no | no |
| RXRX | reactions | yes | no | no |
| SA | reactions | yes | no | no |
| SANM | reactions | yes | no | no |
| SCCO | reactions | yes | no | no |
| SCL | reactions | no | no | no |
| SECZ | reactions | no | no | no |
| SEI | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SHLS | reactions | yes | no | no |
| SITM | reactions | yes | no | no |
| SIVE | reactions | no | no | no |
| SKS | reactions | no | no | no |
| SLS | reactions | yes | no | no |
| SMCI | reactions | yes | no | no |
| SMDS | reactions | no | no | no |
| SMTC | reactions | yes | no | no |
| SNDK | reactions | yes | no | no |
| SNOW | reactions | yes | no | no |
| SNPS | reactions | yes | no | no |
| SOI | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSMR | reactions | no | no | no |
| SSNC | reactions | yes | no | no |
| STDN | reactions | no | no | no |
| STRD | reactions | yes | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SVM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TLI | reactions | no | no | no |
| TPRO | reactions | no | no | no |
| TRVI | reactions | yes | no | no |
| TSEM | reactions | yes | no | no |
| TSLA | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TUA | reactions | no | no | no |
| TWST | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| UMAC | reactions | no | no | no |
| UPST | reactions | yes | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VLO | reactions | yes | no | no |
| VRC | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| VVVV | reactions | yes | no | no |
| WAF | reactions | no | no | no |
| WAS | reactions | no | no | no |
| WAVE | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WFC | reactions | yes | no | no |
| WGS | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WULF | reactions | yes | no | no |
| XE | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| CTAS | reminders | no | no | no |
| CVE | reminders | no | no | no |
| FDS | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| GIS | reminders | yes | no | no |
| NKE | reminders | yes | no | no |
| RBLX | reminders | yes | no | no |
| TEVA | reminders | yes | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | yes | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| ALKS | screen | yes | no | yes |
| CBRS | screen | yes | yes | yes |
| ORKA | screen | yes | yes | yes |
| WOR | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

