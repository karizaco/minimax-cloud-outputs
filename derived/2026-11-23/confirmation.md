# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 457 distinct name(s) across 5 routines; 1477 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 50 |
| `options_flow` | the 16:35 unusual-options-flow screen | 40 |
| `reminders` | the 06:00 earnings-reminder watchlist | 18 |
| `reactions` | the 08:00 earnings-reaction scanner | 394 |
| `master board` | the 200-name screen output the tiers are cut from | 1477 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 21 — AMD, AMZN, APLD, AVGO, CAPR, GOOG, GOOGL, HL, IREN, MSFT |
| gap_brief & reactions | 17 — AEHR, APLD, CAPR, CRWD, DHT, ECO, FWDI, IREN, KNOP, KYMR |
| screen & reactions | 8 — GPN, HTFL, INTC, IREN, KVYO, NTLA, NVDA, SNDK |
| options_flow & reminders | 8 — AAPL, AMZN, GLD, GOOGL, IWM, MSFT, NVDA, TLT |
| reminders & reactions | 6 — AMZN, GOOGL, HPE, MSFT, NVDA, WPM |
| gap_brief & options_flow | 5 — APLD, CAPR, IREN, NVDA, SNDK |
| screen & options_flow | 4 — IREN, NOK, NVDA, SNDK |
| screen & gap_brief | 3 — IREN, NVDA, SNDK |
| screen & reminders | 1 — NVDA |
| gap_brief & reminders | 1 — NVDA |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 5 | 1 |
| 4 | 2 |
| 3 | 5 |
| 2 | 37 |
| 1 | 412 |

**45 of 457 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| NVDA | screen, gap_brief, options_flow, reminders, reactions | yes | yes | yes |
| IREN | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| SNDK | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| AMZN | options_flow, reminders, reactions | yes | no | no |
| APLD | gap_brief, options_flow, reactions | yes | no | no |
| CAPR | gap_brief, options_flow, reactions | yes | no | no |
| GOOGL | options_flow, reminders, reactions | yes | no | no |
| MSFT | options_flow, reminders, reactions | yes | no | no |
| AAPL | options_flow, reminders | yes | no | no |
| AEHR | gap_brief, reactions | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| CRWD | gap_brief, reactions | yes | no | no |
| DHT | gap_brief, reactions | no | no | no |
| ECO | gap_brief, reactions | no | no | no |
| FWDI | gap_brief, reactions | no | no | no |
| GLD | options_flow, reminders | no | no | no |
| GOOG | options_flow, reactions | yes | no | no |
| GPN | screen, reactions | yes | no | yes |
| HL | options_flow, reactions | yes | no | no |
| HPE | reminders, reactions | yes | no | no |
| HTFL | screen, reactions | yes | no | yes |
| INTC | screen, reactions | yes | yes | yes |
| IWM | options_flow, reminders | no | no | no |
| KNOP | gap_brief, reactions | yes | no | no |
| KVYO | screen, reactions | yes | no | yes |
| KYMR | gap_brief, reactions | yes | no | no |
| MNRO | gap_brief, reactions | no | no | no |
| MRAM | gap_brief, reactions | no | no | no |
| MU | options_flow, reactions | yes | no | no |
| NFLX | options_flow, reactions | yes | no | no |
| NOK | screen, options_flow | yes | no | yes |
| NTLA | screen, reactions | yes | no | yes |
| ORCL | options_flow, reactions | yes | no | no |
| PLBL | gap_brief, reactions | no | no | no |
| PLTR | options_flow, reactions | yes | no | no |
| RIVN | options_flow, reactions | yes | no | no |
| SMCI | options_flow, reactions | yes | no | no |
| SPCX | options_flow, reactions | yes | no | no |
| TLT | options_flow, reminders | no | no | no |
| TSLA | options_flow, reactions | yes | no | no |
| UNH | gap_brief, reactions | yes | no | no |
| WPM | reminders, reactions | no | no | no |
| WULF | options_flow, reactions | yes | no | no |
| ZS | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| BRAI | gap_brief | yes | no | no |
| CYPH | gap_brief | no | no | no |
| CZZL | gap_brief | no | no | no |
| EMAT | gap_brief | no | no | no |
| EROK | gap_brief | yes | no | no |
| EXK | gap_brief | yes | no | no |
| FFR | gap_brief | no | no | no |
| FRMI | gap_brief | yes | no | no |
| GEMI | gap_brief | no | no | no |
| GLOO | gap_brief | no | no | no |
| GMEX | gap_brief | no | no | no |
| GNLN | gap_brief | no | no | no |
| HOS | gap_brief | no | no | no |
| INSM | gap_brief | yes | no | no |
| LAES | gap_brief | no | no | no |
| LUCK | gap_brief | no | no | no |
| MEDS | gap_brief | no | no | no |
| NAK | gap_brief | no | no | no |
| NTSK | gap_brief | yes | no | no |
| NXAT | gap_brief | no | no | no |
| OKTA | gap_brief | yes | no | no |
| OPRT | gap_brief | yes | no | no |
| PXED | gap_brief | no | no | no |
| RBNE | gap_brief | no | no | no |
| RCUS | gap_brief | yes | no | no |
| RSSS | gap_brief | no | no | no |
| SLDE | gap_brief | yes | no | no |
| THM | gap_brief | no | no | no |
| TROX | gap_brief | no | no | no |
| TRX | gap_brief | no | no | no |
| VRDN | gap_brief | yes | no | no |
| VWAV | gap_brief | no | no | no |
| WETO | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| ADT | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CCC | options_flow | yes | no | no |
| LYG | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| NU | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| SKHY | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TSM | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| ABNB | reactions | no | no | no |
| ABSI | reactions | no | no | no |
| ABTC | reactions | no | no | no |
| ABVX | reactions | yes | no | no |
| ACCV | reactions | yes | no | no |
| ACHR | reactions | yes | no | no |
| ACLS | reactions | yes | no | no |
| ACMR | reactions | yes | no | no |
| ACN | reactions | no | no | no |
| ADI | reactions | yes | no | no |
| AEM | reactions | yes | no | no |
| AEVA | reactions | yes | no | no |
| AG | reactions | yes | no | no |
| AGI | reactions | no | no | no |
| AGLT | reactions | no | no | no |
| AGX | reactions | yes | no | no |
| AI | reactions | no | no | no |
| ALAB | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| ALM | reactions | yes | no | no |
| ALOY | reactions | no | no | no |
| ALQ | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMBA | reactions | yes | no | no |
| AMC | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMPX | reactions | no | no | no |
| AMRC | reactions | no | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| ARIS | reactions | yes | no | no |
| ASM | reactions | yes | no | no |
| ASML | reactions | yes | no | no |
| ASST | reactions | yes | no | no |
| ASTS | reactions | yes | no | no |
| AU | reactions | yes | no | no |
| AUR | reactions | yes | no | no |
| AVAV | reactions | yes | no | no |
| AVEX | reactions | no | no | no |
| AVR | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXP | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| AYA | reactions | no | no | no |
| BA | reactions | yes | no | no |
| BAM | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BELFA | reactions | yes | no | no |
| BELFB | reactions | yes | no | no |
| BESI | reactions | no | no | no |
| BETA | reactions | yes | no | no |
| BHE | reactions | no | no | no |
| BKNG | reactions | yes | no | no |
| BKSY | reactions | yes | no | no |
| BLK | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| BMNR | reactions | yes | no | no |
| BN | reactions | yes | no | no |
| BNS | reactions | no | no | no |
| BNY | reactions | no | no | no |
| BORR | reactions | yes | no | no |
| BRUN | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| BTDR | reactions | yes | no | no |
| BTG | reactions | yes | no | no |
| BW | reactions | no | no | no |
| BX | reactions | yes | no | no |
| CAMT | reactions | yes | no | no |
| CBRS | reactions | yes | no | no |
| CCJ | reactions | yes | no | no |
| CDE | reactions | yes | no | no |
| CDNL | reactions | no | no | no |
| CDNS | reactions | yes | no | no |
| CEG | reactions | yes | no | no |
| CIEN | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CLF | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| CMBT | reactions | yes | no | no |
| CNT | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRCL | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRM | reactions | no | no | no |
| CRML | reactions | yes | no | no |
| CRNA | reactions | no | no | no |
| CRWV | reactions | yes | no | no |
| CSCO | reactions | yes | no | no |
| CTSH | reactions | no | no | no |
| CUAN | reactions | no | no | no |
| CVS | reactions | yes | no | no |
| DE | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DIOD | reactions | yes | no | no |
| DJT | reactions | no | no | no |
| DNA | reactions | no | no | no |
| DOCN | reactions | yes | no | no |
| DRTS | reactions | no | no | no |
| DRX | reactions | no | no | no |
| DVL | reactions | no | no | no |
| ECG | reactions | yes | no | no |
| ECHO | reactions | yes | no | no |
| ECL | reactions | yes | no | no |
| EFOR | reactions | no | no | no |
| EGO | reactions | yes | no | no |
| ELV | reactions | no | no | no |
| ENPH | reactions | yes | no | no |
| ENT | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| EQIX | reactions | no | no | no |
| EQX | reactions | yes | no | no |
| ERA | reactions | no | no | no |
| ERO | reactions | no | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | yes | no | no |
| EUR | reactions | no | no | no |
| EXTR | reactions | yes | no | no |
| FCEL | reactions | yes | no | no |
| FCT | reactions | no | no | no |
| FIGR | reactions | yes | no | no |
| FLEX | reactions | yes | no | no |
| FLNC | reactions | yes | no | no |
| FLY | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FRVIA | reactions | no | no | no |
| FRVO | reactions | yes | no | no |
| FSLR | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| FSM | reactions | yes | no | no |
| FTAI | reactions | yes | no | no |
| FTNT | reactions | yes | no | no |
| GE | reactions | no | no | no |
| GENB | reactions | no | no | no |
| GENI | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GFS | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GNL | reactions | yes | no | no |
| GOOGN | reactions | no | no | no |
| GS | reactions | yes | no | no |
| GTK | reactions | no | no | no |
| HAWK | reactions | no | no | no |
| HIMS | reactions | yes | no | no |
| HLIT | reactions | yes | no | no |
| HOOD | reactions | yes | no | no |
| HUNT | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| HWM | reactions | no | no | no |
| HYMC | reactions | no | no | no |
| IAG | reactions | yes | no | no |
| IBKR | reactions | yes | no | no |
| IBM | reactions | no | no | no |
| IBRX | reactions | yes | no | no |
| ICHR | reactions | yes | no | no |
| INFQ | reactions | yes | no | no |
| INOD | reactions | yes | no | no |
| INTU | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| IPGP | reactions | yes | no | no |
| ISRG | reactions | yes | no | no |
| ITW | reactions | yes | no | no |
| JBL | reactions | yes | no | no |
| JCI | reactions | yes | no | no |
| JEN | reactions | no | no | no |
| JPM | reactions | yes | no | no |
| JTS | reactions | no | no | no |
| KALU | reactions | yes | no | no |
| KGC | reactions | yes | no | no |
| KKR | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KLIC | reactions | yes | no | no |
| KOPN | reactions | no | no | no |
| KRMN | reactions | yes | no | no |
| KTOS | reactions | yes | no | no |
| LASR | reactions | no | no | no |
| LBRT | reactions | yes | no | no |
| LCID | reactions | no | no | no |
| LEU | reactions | yes | no | no |
| LGN | reactions | yes | no | no |
| LITE | reactions | yes | no | no |
| LPTH | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| LWLG | reactions | no | no | no |
| MARA | reactions | yes | no | no |
| MCO | reactions | no | no | no |
| MDATA | reactions | no | no | no |
| META | reactions | yes | no | no |
| MGI | reactions | no | no | no |
| MKC | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MMM | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRNA | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MS | reactions | yes | no | no |
| MSTR | reactions | yes | no | no |
| MTRN | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| MTZ | reactions | yes | no | no |
| MUX | reactions | no | no | no |
| MWH | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NBIS | reactions | yes | no | no |
| NEM | reactions | yes | no | no |
| NESR | reactions | no | no | no |
| NG | reactions | yes | no | no |
| NNE | reactions | yes | no | no |
| NOHAL | reactions | no | no | no |
| NOVT | reactions | yes | no | no |
| NOW | reactions | yes | no | no |
| NUAI | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NWG | reactions | no | no | no |
| NXE | reactions | yes | no | no |
| NXT | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OHB | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ONDS | reactions | yes | no | no |
| ONTO | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PAAS | reactions | no | no | no |
| PDFS | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PGY | reactions | no | no | no |
| PH | reactions | yes | no | no |
| PI | reactions | yes | no | no |
| PL | reactions | yes | no | no |
| PLAB | reactions | yes | no | no |
| PLPC | reactions | no | no | no |
| PLXS | reactions | yes | no | no |
| PNC | reactions | no | no | no |
| POET | reactions | yes | no | no |
| POS | reactions | no | no | no |
| PRIM | reactions | yes | no | no |
| PRLB | reactions | yes | no | no |
| PS | reactions | no | no | no |
| PURR | reactions | yes | no | no |
| PWR | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| QMCO | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| QS | reactions | yes | no | no |
| QUBT | reactions | yes | no | no |
| QXO | reactions | yes | no | no |
| RBLX | reactions | yes | no | no |
| RCL | reactions | no | no | no |
| RDW | reactions | yes | no | no |
| REAL | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RKT | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| RMIX | reactions | yes | no | no |
| ROG | reactions | yes | no | no |
| RUM | reactions | no | no | no |
| RXRX | reactions | yes | no | no |
| RYM | reactions | no | no | no |
| SAN | reactions | no | no | no |
| SANM | reactions | yes | no | no |
| SATL | reactions | no | no | no |
| SBET | reactions | yes | no | no |
| SBUX | reactions | yes | no | no |
| SCCO | reactions | yes | no | no |
| SDGR | reactions | no | no | no |
| SEDG | reactions | yes | no | no |
| SEI | reactions | yes | no | no |
| SGM | reactions | no | no | no |
| SGML | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SHLS | reactions | yes | no | no |
| SHOP | reactions | yes | no | no |
| SHW | reactions | yes | no | no |
| SITM | reactions | yes | no | no |
| SIVE | reactions | no | no | no |
| SLS | reactions | yes | no | no |
| SMR | reactions | yes | no | no |
| SMTC | reactions | yes | no | no |
| SNOW | reactions | yes | no | no |
| SNPS | reactions | yes | no | no |
| SOJE | reactions | no | no | no |
| SOUN | reactions | yes | no | no |
| SPGI | reactions | no | no | no |
| SSMR | reactions | no | no | no |
| SSRM | reactions | no | no | no |
| STDN | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SVM | reactions | yes | no | no |
| SYK | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEM | reactions | yes | no | no |
| TGB | reactions | yes | no | no |
| TMDX | reactions | yes | no | no |
| TMO | reactions | no | no | no |
| TPRO | reactions | no | no | no |
| TRIN | reactions | no | no | no |
| TRUE | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TTD | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TXG | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| TYRES | reactions | no | no | no |
| UAMY | reactions | no | no | no |
| UBER | reactions | yes | no | no |
| UBS | reactions | no | no | no |
| UCTT | reactions | yes | no | no |
| UEC | reactions | yes | no | no |
| UI | reactions | yes | no | no |
| UMAC | reactions | yes | no | no |
| UNP | reactions | yes | no | no |
| UPST | reactions | yes | no | no |
| UQA | reactions | no | no | no |
| URGN | reactions | no | no | no |
| URI | reactions | yes | no | no |
| UROY | reactions | no | no | no |
| USAR | reactions | yes | no | no |
| UUUU | reactions | yes | no | no |
| VER | reactions | no | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VOD | reactions | no | no | no |
| VOYG | reactions | yes | no | no |
| VRT | reactions | yes | no | no |
| VSAT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| WBTN | reactions | no | no | no |
| WCC | reactions | yes | no | no |
| WDC | reactions | yes | no | no |
| WEB | reactions | no | no | no |
| WFC | reactions | yes | no | no |
| WMB | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WYFI | reactions | yes | no | no |
| XE | reactions | yes | no | no |
| XXI | reactions | yes | no | no |
| YUBICO | reactions | no | no | no |
| ZETA | reactions | yes | no | no |
| CVE | reminders | yes | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | yes | no | no |
| MDLN | reminders | yes | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ANT | screen | yes | no | yes |
| CBLL | screen | yes | no | yes |
| PLMR | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

