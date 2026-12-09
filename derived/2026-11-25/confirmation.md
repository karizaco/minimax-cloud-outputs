# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 354 distinct name(s) across 5 routines; 1366 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 42 |
| `options_flow` | the 16:35 unusual-options-flow screen | 42 |
| `reminders` | the 06:00 earnings-reminder watchlist | 10 |
| `reactions` | the 08:00 earnings-reaction scanner | 288 |
| `master board` | the 200-name screen output the tiers are cut from | 1366 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 18 — AMD, AMZN, APLD, AVGO, BMNR, CLSK, GOOGL, INTC, IREN, MSFT |
| gap_brief & reactions | 15 — AEHR, ALAB, AMBA, CRWV, DE, DELL, GDRX, LITE, METAM, NTNX |
| screen & reactions | 3 — AMTM, ANF, COGT |
| gap_brief & options_flow | 2 — NVDA, SNDK |
| screen & gap_brief | 1 — NNNN |
| screen & options_flow | 1 — INSM |
| gap_brief & reminders | 1 — DE |
| reminders & reactions | 1 — DE |
| screen & reminders | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 2 |
| 2 | 36 |
| 1 | 316 |

**38 of 354 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| DE | gap_brief, reminders, reactions | yes | no | no |
| NVDA | gap_brief, options_flow, reactions | yes | no | no |
| AEHR | gap_brief, reactions | yes | no | no |
| ALAB | gap_brief, reactions | yes | no | no |
| AMBA | gap_brief, reactions | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| AMTM | screen, reactions | yes | no | yes |
| AMZN | options_flow, reactions | yes | no | no |
| ANF | screen, reactions | yes | yes | yes |
| APLD | options_flow, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| BMNR | options_flow, reactions | yes | no | no |
| CLSK | options_flow, reactions | yes | no | no |
| COGT | screen, reactions | yes | yes | yes |
| CRWV | gap_brief, reactions | yes | no | no |
| DELL | gap_brief, reactions | yes | no | no |
| GDRX | gap_brief, reactions | no | no | no |
| GOOGL | options_flow, reactions | yes | no | no |
| INSM | screen, options_flow | yes | yes | yes |
| INTC | options_flow, reactions | yes | no | no |
| IREN | options_flow, reactions | yes | no | no |
| LITE | gap_brief, reactions | yes | no | no |
| METAM | gap_brief, reactions | no | no | no |
| MSFT | options_flow, reactions | yes | no | no |
| MSTR | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NNNN | screen, gap_brief | yes | no | yes |
| NTNX | gap_brief, reactions | yes | no | no |
| ORCL | options_flow, reactions | yes | no | no |
| ROMA | gap_brief, reactions | no | no | no |
| SITM | gap_brief, reactions | yes | no | no |
| SMTC | gap_brief, reactions | yes | no | no |
| SNDK | gap_brief, options_flow | yes | no | no |
| SPCX | options_flow, reactions | yes | no | no |
| TSLA | options_flow, reactions | yes | no | no |
| URBN | gap_brief, reactions | no | no | no |
| WULF | options_flow, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AIP | gap_brief | no | no | no |
| AREC | gap_brief | no | no | no |
| AURA | gap_brief | yes | no | no |
| BLND | gap_brief | no | no | no |
| BUUU | gap_brief | no | no | no |
| CDT | gap_brief | no | no | no |
| CHAI | gap_brief | no | no | no |
| CHSN | gap_brief | no | no | no |
| CIX | gap_brief | no | no | no |
| CYPH | gap_brief | no | no | no |
| GALT | gap_brief | no | no | no |
| GDHG | gap_brief | no | no | no |
| KDK | gap_brief | no | no | no |
| KYMR | gap_brief | yes | no | no |
| LAB | gap_brief | no | no | no |
| NIVF | gap_brief | no | no | no |
| NRSN | gap_brief | no | no | no |
| OLMA | gap_brief | yes | no | no |
| PBK | gap_brief | no | no | no |
| PHOE | gap_brief | no | no | no |
| RAYA | gap_brief | no | no | no |
| SPRY | gap_brief | yes | no | no |
| SYBT | gap_brief | no | no | no |
| VECO | gap_brief | no | no | no |
| WHLR | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| HPQ | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MARA | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| PBR | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| VALE | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| ABCL | reactions | no | no | no |
| ABSI | reactions | yes | no | no |
| ACMR | reactions | yes | no | no |
| ADI | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AEVA | reactions | no | no | no |
| AGLT | reactions | yes | no | no |
| AGX | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| ALM | reactions | yes | no | no |
| ALO | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| ANT | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| ARQT | reactions | yes | no | no |
| ARW | reactions | no | no | no |
| ASST | reactions | yes | no | no |
| ASTS | reactions | yes | no | no |
| AVEX | reactions | no | no | no |
| AVT | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BEAM | reactions | yes | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BETA | reactions | yes | no | no |
| BHVN | reactions | yes | no | no |
| BLSH | reactions | no | no | no |
| BMW | reactions | no | no | no |
| BOOT | reactions | yes | no | no |
| BRO | reactions | yes | no | no |
| BSP | reactions | yes | no | no |
| BVI | reactions | no | no | no |
| BXMT | reactions | no | no | no |
| CAMT | reactions | yes | no | no |
| CBRAIN | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CCC | reactions | yes | no | no |
| CDNS | reactions | no | no | no |
| CEG | reactions | no | no | no |
| CENX | reactions | yes | no | no |
| CFRESH | reactions | no | no | no |
| CIEN | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CITY | reactions | no | no | no |
| CLS | reactions | yes | no | no |
| CNT | reactions | no | no | no |
| COCO | reactions | yes | no | no |
| COHR | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| COIN | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CPNG | reactions | yes | no | no |
| CRCL | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRM | reactions | yes | no | no |
| CRWD | reactions | yes | no | no |
| CSCO | reactions | yes | no | no |
| CSIQ | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| DVP | reactions | no | no | no |
| DY | reactions | yes | no | no |
| ECG | reactions | yes | no | no |
| ECVT | reactions | yes | no | no |
| ELON | reactions | no | no | no |
| ELV | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| ERAS | reactions | yes | no | no |
| ERO | reactions | no | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | no | no | no |
| EXK | reactions | yes | no | no |
| EYDAP | reactions | no | no | no |
| FCEL | reactions | yes | no | no |
| FIGR | reactions | yes | no | no |
| FIX | reactions | yes | no | no |
| FLEX | reactions | yes | no | no |
| FLNC | reactions | yes | no | no |
| FLY | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FRHC | reactions | yes | no | no |
| FRVO | reactions | yes | no | no |
| FTNT | reactions | no | no | no |
| GENB | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GFS | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GOOG | reactions | yes | no | no |
| GOOGM | reactions | no | no | no |
| GOOGN | reactions | no | no | no |
| GRE | reactions | no | no | no |
| GS | reactions | no | no | no |
| HBM | reactions | yes | no | no |
| HLIT | reactions | no | no | no |
| HPE | reactions | yes | no | no |
| HUT | reactions | yes | no | no |
| IBKR | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| IDR | reactions | no | no | no |
| IMNM | reactions | yes | no | no |
| INFQ | reactions | yes | no | no |
| INIO | reactions | yes | no | no |
| IONS | reactions | yes | no | no |
| IOVA | reactions | yes | no | no |
| IPGP | reactions | no | no | no |
| IQMX | reactions | yes | no | no |
| JBL | reactions | no | no | no |
| JCI | reactions | no | no | no |
| JSW | reactions | no | no | no |
| KEYS | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KLIC | reactions | yes | no | no |
| KN | reactions | no | no | no |
| LASR | reactions | yes | no | no |
| LFUS | reactions | yes | no | no |
| LGN | reactions | yes | no | no |
| LINK | reactions | no | no | no |
| LQDA | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| LWLG | reactions | no | no | no |
| MCHP | reactions | yes | no | no |
| MDATA | reactions | no | no | no |
| MDT | reactions | yes | no | no |
| MEL | reactions | no | no | no |
| META | reactions | yes | no | no |
| MLTX | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRCY | reactions | yes | no | no |
| MRNA | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MS | reactions | yes | no | no |
| MTRN | reactions | no | no | no |
| MTSI | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| MYRG | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NPO | reactions | no | no | no |
| NRG | reactions | yes | no | no |
| NUAI | reactions | yes | no | no |
| NVMI | reactions | yes | no | no |
| NVT | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NXPI | reactions | yes | no | no |
| NXT | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OCDO | reactions | no | no | no |
| OCTV | reactions | yes | no | no |
| OCUL | reactions | yes | no | no |
| OKLO | reactions | yes | no | no |
| OMCL | reactions | yes | no | no |
| OMXSTO | reactions | no | no | no |
| ON | reactions | yes | no | no |
| ONDS | reactions | yes | no | no |
| ONTO | reactions | yes | no | no |
| OPTIMA | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PANW | reactions | yes | no | no |
| PENG | reactions | yes | no | no |
| PETS | reactions | no | no | no |
| PINS | reactions | yes | no | no |
| PL | reactions | yes | no | no |
| PLAB | reactions | no | no | no |
| PLPC | reactions | no | no | no |
| PLTR | reactions | yes | no | no |
| PLXS | reactions | yes | no | no |
| POWI | reactions | yes | no | no |
| POWL | reactions | yes | no | no |
| PPTA | reactions | no | no | no |
| PRIM | reactions | yes | no | no |
| PTCT | reactions | yes | no | no |
| PTON | reactions | yes | no | no |
| PURR | reactions | yes | no | no |
| PWR | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| RACE | reactions | yes | no | no |
| RBI | reactions | no | no | no |
| RCO | reactions | no | no | no |
| RDW | reactions | yes | no | no |
| REPL | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RLAY | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| RMC | reactions | no | no | no |
| ROIV | reactions | yes | no | no |
| RVMD | reactions | yes | no | no |
| RYM | reactions | no | no | no |
| SAN | reactions | no | no | no |
| SANM | reactions | yes | no | no |
| SCCO | reactions | yes | no | no |
| SEI | reactions | yes | no | no |
| SGMART | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHOP | reactions | yes | no | no |
| SKL | reactions | no | no | no |
| SMCI | reactions | yes | no | no |
| SMOP | reactions | no | no | no |
| SMT | reactions | no | no | no |
| SNOW | reactions | yes | no | no |
| SNPS | reactions | no | no | no |
| SNX | reactions | no | no | no |
| SRAIL | reactions | no | no | no |
| SSIC | reactions | no | no | no |
| STDN | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SWKS | reactions | yes | no | no |
| SYM | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TGB | reactions | no | no | no |
| TLN | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TUA | reactions | no | no | no |
| TXN | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| UEC | reactions | yes | no | no |
| UMAC | reactions | no | no | no |
| USAR | reactions | yes | no | no |
| VAR | reactions | no | no | no |
| VERA | reactions | yes | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VIE | reactions | no | no | no |
| VKTX | reactions | yes | no | no |
| VOKS | reactions | no | no | no |
| VOYG | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| WAF | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WEB | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| XE | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| YAASHVI | reactions | no | no | no |
| YUPI | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RPRX | reminders | yes | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| CELC | screen | yes | no | yes |
| DKS | screen | yes | no | yes |
| IRON | screen | yes | yes | yes |
| KSS | screen | yes | yes | yes |
| MMED | screen | yes | no | yes |
| NAMS | screen | yes | yes | yes |
| STOK | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

