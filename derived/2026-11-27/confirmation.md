# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 369 distinct name(s) across 5 routines; 1265 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 49 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 11 |
| `reactions` | the 08:00 earnings-reaction scanner | 292 |
| `master board` | the 200-name screen output the tiers are cut from | 1265 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 19 — AMD, AMZN, APLD, AVGO, BTG, GOOGL, HL, INTR, IREN, MARA |
| screen & reactions | 6 — AADX, ASTS, BTDR, INIO, QXO, SHLS |
| gap_brief & reactions | 6 — ALVO, INTR, NVTS, SCZM, STNE, XP |
| gap_brief & options_flow | 2 — INTR, SNDK |
| options_flow & reminders | 1 — RKT |
| screen & gap_brief | 0 |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 1 |
| 2 | 31 |
| 1 | 337 |

**32 of 369 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| INTR | gap_brief, options_flow, reactions | yes | no | no |
| AADX | screen, reactions | yes | no | yes |
| ALVO | gap_brief, reactions | no | no | no |
| AMD | options_flow, reactions | yes | no | no |
| AMZN | options_flow, reactions | yes | no | no |
| APLD | options_flow, reactions | yes | no | no |
| ASTS | screen, reactions | yes | no | yes |
| AVGO | options_flow, reactions | yes | no | no |
| BTDR | screen, reactions | yes | no | yes |
| BTG | options_flow, reactions | yes | no | no |
| GOOGL | options_flow, reactions | yes | no | no |
| HL | options_flow, reactions | yes | no | no |
| INIO | screen, reactions | yes | yes | yes |
| IREN | options_flow, reactions | yes | no | no |
| MARA | options_flow, reactions | yes | no | no |
| MSFT | options_flow, reactions | yes | no | no |
| MSTR | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NU | options_flow, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| NVTS | gap_brief, reactions | yes | no | no |
| QXO | screen, reactions | yes | no | yes |
| RKT | options_flow, reminders | yes | no | no |
| SCZM | gap_brief, reactions | yes | no | no |
| SHLS | screen, reactions | yes | yes | yes |
| SNDK | gap_brief, options_flow | yes | no | no |
| SPCX | options_flow, reactions | yes | no | no |
| STLA | options_flow, reactions | yes | no | no |
| STNE | gap_brief, reactions | yes | no | no |
| TSLA | options_flow, reactions | yes | no | no |
| XP | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AFYA | gap_brief | yes | no | no |
| AIOK | gap_brief | no | no | no |
| ANF | gap_brief | yes | no | no |
| APUS | gap_brief | no | no | no |
| AREC | gap_brief | no | no | no |
| ASPE | gap_brief | yes | no | no |
| ATTT | gap_brief | no | no | no |
| BENF | gap_brief | no | no | no |
| CABR | gap_brief | no | no | no |
| CLYD | gap_brief | no | no | no |
| COGT | gap_brief | yes | no | no |
| DARE | gap_brief | no | no | no |
| DRIO | gap_brief | no | no | no |
| ECX | gap_brief | no | no | no |
| FBGL | gap_brief | no | no | no |
| FCHL | gap_brief | no | no | no |
| FWDI | gap_brief | no | no | no |
| INSM | gap_brief | yes | no | no |
| IRON | gap_brief | yes | no | no |
| JDZG | gap_brief | no | no | no |
| KSS | gap_brief | yes | no | no |
| LAES | gap_brief | yes | no | no |
| LOOP | gap_brief | no | no | no |
| MNDR | gap_brief | no | no | no |
| NAMS | gap_brief | yes | no | no |
| NCPL | gap_brief | no | no | no |
| NMAD | gap_brief | no | no | no |
| NXAT | gap_brief | no | no | no |
| POM | gap_brief | no | no | no |
| PWCM | gap_brief | no | no | no |
| RAYA | gap_brief | no | no | no |
| RETO | gap_brief | no | no | no |
| SRTM | gap_brief | no | no | no |
| STOK | gap_brief | yes | no | no |
| TMC | gap_brief | no | no | no |
| TOPP | gap_brief | no | no | no |
| UFG | gap_brief | no | no | no |
| VIVK | gap_brief | no | no | no |
| VWAV | gap_brief | no | no | no |
| WETO | gap_brief | no | no | no |
| XCUR | gap_brief | no | no | no |
| ZNB | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| ABEV | options_flow | no | no | no |
| BBD | options_flow | yes | no | no |
| BMNR | options_flow | yes | no | no |
| DV | options_flow | yes | no | no |
| GGB | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| NFLX | options_flow | yes | no | no |
| NKE | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| AAOI | reactions | yes | no | no |
| AAUC | reactions | yes | no | no |
| ABCL | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| ADI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEM | reactions | yes | no | no |
| AG | reactions | yes | no | no |
| AGI | reactions | no | no | no |
| AGLT | reactions | yes | no | no |
| AGRO | reactions | yes | no | no |
| AGX | reactions | yes | no | no |
| ALAB | reactions | yes | no | no |
| ALM | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMBA | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMLX | reactions | yes | no | no |
| AMPX | reactions | no | no | no |
| AMSC | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| ANT | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| ARIS | reactions | yes | no | no |
| AROC | reactions | no | no | no |
| ASM | reactions | yes | no | no |
| ASST | reactions | yes | no | no |
| ASX | reactions | yes | no | no |
| ATI | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AU | reactions | no | no | no |
| AUGO | reactions | yes | no | no |
| AVEX | reactions | yes | no | no |
| AXON | reactions | yes | no | no |
| AXTI | reactions | yes | no | no |
| AYA | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BEKB | reactions | no | no | no |
| BETA | reactions | yes | no | no |
| BITTI | reactions | no | no | no |
| BMA | reactions | no | no | no |
| BRUN | reactions | no | no | no |
| BTU | reactions | yes | no | no |
| BW | reactions | no | no | no |
| CAI | reactions | yes | no | no |
| CBRS | reactions | yes | no | no |
| CDE | reactions | yes | no | no |
| CDLR | reactions | no | no | no |
| CDNS | reactions | no | no | no |
| CEG | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CLMT | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| CNQ | reactions | yes | no | no |
| COHR | reactions | yes | no | no |
| COP | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRI | reactions | no | no | no |
| CRK | reactions | no | no | no |
| CRML | reactions | no | no | no |
| CRNA | reactions | no | no | no |
| CRSP | reactions | yes | no | no |
| CRWV | reactions | yes | no | no |
| CSCO | reactions | yes | no | no |
| CVI | reactions | yes | no | no |
| DASH | reactions | yes | no | no |
| DC | reactions | no | no | no |
| DDOG | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DESN | reactions | no | no | no |
| DFENS | reactions | no | no | no |
| DFTX | reactions | yes | no | no |
| DIA | reactions | no | no | no |
| DIOD | reactions | yes | no | no |
| DK | reactions | yes | no | no |
| DKNG | reactions | yes | no | no |
| DNA | reactions | no | no | no |
| DOCN | reactions | yes | no | no |
| EGO | reactions | yes | no | no |
| ELG | reactions | no | no | no |
| ELON | reactions | no | no | no |
| ENT | reactions | no | no | no |
| EQX | reactions | yes | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | no | no | no |
| EXENS | reactions | no | no | no |
| EXK | reactions | yes | no | no |
| FCEL | reactions | yes | no | no |
| FCG | reactions | no | no | no |
| FCT | reactions | no | no | no |
| FCX | reactions | yes | no | no |
| FIGR | reactions | yes | no | no |
| FLNC | reactions | yes | no | no |
| FLY | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FSM | reactions | no | no | no |
| GCT | reactions | no | no | no |
| GENI | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GOLD | reactions | no | no | no |
| GOOG | reactions | yes | no | no |
| GPGI | reactions | yes | no | no |
| GS | reactions | no | no | no |
| GTK | reactions | no | no | no |
| HAG | reactions | no | no | no |
| HOC | reactions | no | no | no |
| HOOD | reactions | yes | no | no |
| HUT | reactions | yes | no | no |
| HYMC | reactions | yes | no | no |
| IAG | reactions | yes | no | no |
| IBKR | reactions | no | no | no |
| IBRX | reactions | yes | no | no |
| INFQ | reactions | yes | no | no |
| INTC | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| IQMX | reactions | yes | no | no |
| JCI | reactions | no | no | no |
| KEN | reactions | no | no | no |
| KGC | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KOMPL | reactions | no | no | no |
| LASR | reactions | yes | no | no |
| LB | reactions | no | no | no |
| LBRT | reactions | yes | no | no |
| LIF | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LMGAB | reactions | no | no | no |
| LMND | reactions | yes | no | no |
| LPTH | reactions | yes | no | no |
| LQDA | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| LWLG | reactions | no | no | no |
| MDV | reactions | no | no | no |
| MELI | reactions | no | no | no |
| META | reactions | yes | no | no |
| METSO | reactions | no | no | no |
| MGC | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MO | reactions | no | no | no |
| MOD | reactions | yes | no | no |
| MPC | reactions | no | no | no |
| MRL | reactions | no | no | no |
| MRNA | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MS | reactions | yes | no | no |
| MUX | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NEO | reactions | no | no | no |
| NEOG | reactions | no | no | no |
| NETV | reactions | no | no | no |
| NEU | reactions | no | no | no |
| NEXA | reactions | yes | no | no |
| NG | reactions | no | no | no |
| NNE | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NSE | reactions | no | no | no |
| NTNX | reactions | yes | no | no |
| NXT | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OCUL | reactions | no | no | no |
| OGC | reactions | yes | no | no |
| OHB | reactions | no | no | no |
| OKLO | reactions | yes | no | no |
| OLED | reactions | yes | no | no |
| OMXCOP | reactions | no | no | no |
| ONDS | reactions | yes | no | no |
| OR | reactions | no | no | no |
| ORCL | reactions | yes | no | no |
| OSCR | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PAAS | reactions | yes | no | no |
| PAGS | reactions | no | no | no |
| PANW | reactions | yes | no | no |
| PARR | reactions | no | no | no |
| PATH | reactions | yes | no | no |
| PAX | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PH | reactions | no | no | no |
| PICS | reactions | no | no | no |
| PL | reactions | yes | no | no |
| PLTR | reactions | yes | no | no |
| POET | reactions | no | no | no |
| PPTA | reactions | no | no | no |
| PSDN | reactions | no | no | no |
| PSX | reactions | no | no | no |
| PURR | reactions | yes | no | no |
| PWR | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| RBLX | reactions | yes | no | no |
| RIG | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RUM | reactions | no | no | no |
| SA | reactions | no | no | no |
| SAIL | reactions | yes | no | no |
| SATL | reactions | no | no | no |
| SCCO | reactions | no | no | no |
| SEDG | reactions | yes | no | no |
| SEI | reactions | yes | no | no |
| SENSO | reactions | no | no | no |
| SERV | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SHOP | reactions | yes | no | no |
| SILEX | reactions | no | no | no |
| SIMAT | reactions | no | no | no |
| SKE | reactions | no | no | no |
| SKL | reactions | no | no | no |
| SKN | reactions | no | no | no |
| SKS | reactions | no | no | no |
| SLS | reactions | yes | no | no |
| SMR | reactions | yes | no | no |
| SMTC | reactions | yes | no | no |
| SNOW | reactions | yes | no | no |
| SNPS | reactions | yes | no | no |
| SOI | reactions | no | no | no |
| SOSS | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSMR | reactions | no | no | no |
| SSRM | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SVM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TGB | reactions | yes | no | no |
| TPL | reactions | yes | no | no |
| TSEM | reactions | yes | no | no |
| TT | reactions | no | no | no |
| TTMI | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UAMY | reactions | no | no | no |
| UEC | reactions | yes | no | no |
| USAR | reactions | yes | no | no |
| UUUU | reactions | yes | no | no |
| VER | reactions | no | no | no |
| VERA | reactions | yes | no | no |
| VET | reactions | no | no | no |
| VLO | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VRTX | reactions | no | no | no |
| VZLA | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WFRD | reactions | no | no | no |
| WHR | reactions | yes | no | no |
| WMB | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| WPM | reactions | yes | no | no |
| WTC | reactions | no | no | no |
| WULF | reactions | yes | no | no |
| WYFI | reactions | no | no | no |
| XE | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| MPNGY | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RPRX | reminders | yes | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ARRY | screen | yes | no | yes |
| CAR | screen | yes | yes | yes |
| CHTR | screen | yes | yes | yes |
| JOBY | screen | yes | no | yes |
| LI | screen | yes | no | yes |
| RH | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

