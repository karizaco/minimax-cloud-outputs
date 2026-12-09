# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 302 distinct name(s) across 5 routines; 943 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 75 |
| `options_flow` | the 16:35 unusual-options-flow screen | 40 |
| `reminders` | the 06:00 earnings-reminder watchlist | 16 |
| `reactions` | the 08:00 earnings-reaction scanner | 228 |
| `master board` | the 200-name screen output the tiers are cut from | 943 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 39 — AEO, AI, ARQQ, ASST, BBW, BLBD, BLSH, BMNR, BTDR, BTGO |
| options_flow & reactions | 19 — AI, AMZN, ANT, BAC, BMNR, CLSK, HOOD, INTC, IREN, LAES |
| gap_brief & options_flow | 9 — AI, BMNR, CLSK, CYPH, LAES, MARA, MSTR, QBTS, RGTI |
| screen & reactions | 6 — LAES, LYCA, PTRN, QNT, SMMT, USAR |
| reminders & reactions | 3 — HRL, RY, ZS |
| screen & gap_brief | 2 — LAES, QNT |
| screen & options_flow | 1 — LAES |
| options_flow & reminders | 1 — RKT |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 1 |
| 3 | 8 |
| 2 | 50 |
| 1 | 243 |

**59 of 302 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| LAES | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| AI | gap_brief, options_flow, reactions | yes | no | no |
| BMNR | gap_brief, options_flow, reactions | yes | no | no |
| CLSK | gap_brief, options_flow, reactions | yes | no | no |
| MARA | gap_brief, options_flow, reactions | yes | no | no |
| MSTR | gap_brief, options_flow, reactions | yes | no | no |
| QBTS | gap_brief, options_flow, reactions | yes | no | no |
| QNT | screen, gap_brief, reactions | yes | yes | yes |
| RGTI | gap_brief, options_flow, reactions | yes | no | no |
| AEO | gap_brief, reactions | yes | no | no |
| AMZN | options_flow, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| ARQQ | gap_brief, reactions | yes | no | no |
| ASST | gap_brief, reactions | yes | no | no |
| BAC | options_flow, reactions | yes | no | no |
| BBW | gap_brief, reactions | no | no | no |
| BLBD | gap_brief, reactions | no | no | no |
| BLSH | gap_brief, reactions | no | no | no |
| BTDR | gap_brief, reactions | yes | no | no |
| BTGO | gap_brief, reactions | no | no | no |
| CBRS | gap_brief, reactions | yes | no | no |
| COIN | gap_brief, reactions | yes | no | no |
| CRCL | gap_brief, reactions | yes | no | no |
| CRM | gap_brief, reactions | yes | no | no |
| CSHR | gap_brief, reactions | no | no | no |
| CYPH | gap_brief, options_flow | yes | no | no |
| FFIV | gap_brief, reactions | yes | no | no |
| FIGR | gap_brief, reactions | yes | no | no |
| FWDI | gap_brief, reactions | no | no | no |
| GLXY | gap_brief, reactions | yes | no | no |
| HOOD | options_flow, reactions | yes | no | no |
| HRL | reminders, reactions | yes | no | no |
| HUT | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| IONQ | gap_brief, reactions | yes | no | no |
| IREN | options_flow, reactions | yes | no | no |
| LSCC | gap_brief, reactions | yes | no | no |
| LYCA | screen, reactions | yes | yes | yes |
| MRVL | options_flow, reactions | yes | no | no |
| MSFT | options_flow, reactions | yes | no | no |
| NTSK | gap_brief, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| PANW | gap_brief, reactions | yes | no | no |
| PTRN | screen, reactions | yes | no | yes |
| PURR | gap_brief, reactions | yes | no | no |
| QUBT | options_flow, reactions | yes | no | no |
| RKT | options_flow, reminders | yes | no | no |
| RMBS | gap_brief, reactions | yes | no | no |
| RY | reminders, reactions | no | no | no |
| SBET | gap_brief, reactions | yes | no | no |
| SGHC | gap_brief, reactions | yes | no | no |
| SMMT | screen, reactions | yes | yes | yes |
| SPCX | options_flow, reactions | yes | no | no |
| STRD | gap_brief, reactions | no | no | no |
| USAR | screen, reactions | yes | no | yes |
| USAS | gap_brief, reactions | no | no | no |
| VSXY | gap_brief, reactions | yes | no | no |
| XXI | gap_brief, reactions | no | no | no |
| ZS | reminders, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AGXI | gap_brief | yes | no | no |
| AMOD | gap_brief | no | no | no |
| AOUT | gap_brief | no | no | no |
| BE | gap_brief | yes | no | no |
| BIIB | gap_brief | yes | no | no |
| BTBT | gap_brief | no | no | no |
| CCTG | gap_brief | no | no | no |
| CTMX | gap_brief | no | no | no |
| DRUG | gap_brief | no | no | no |
| DXCM | gap_brief | yes | no | no |
| EMAT | gap_brief | no | no | no |
| EZGO | gap_brief | no | no | no |
| FGL | gap_brief | no | no | no |
| HIVE | gap_brief | no | no | no |
| HLP | gap_brief | no | no | no |
| JEM | gap_brief | no | no | no |
| KRSA | gap_brief | yes | no | no |
| LE | gap_brief | no | no | no |
| LICN | gap_brief | no | no | no |
| LOOP | gap_brief | no | no | no |
| MTZ | gap_brief | yes | no | no |
| NPWR | gap_brief | no | no | no |
| PSQL | gap_brief | yes | no | no |
| QNC | gap_brief | yes | no | no |
| QXL | gap_brief | no | no | no |
| ROMA | gap_brief | no | no | no |
| SILC | gap_brief | yes | no | no |
| SLS | gap_brief | yes | no | no |
| TRON | gap_brief | no | no | no |
| TRX | gap_brief | no | no | no |
| UK | gap_brief | no | no | no |
| VALU | gap_brief | no | no | no |
| WEST | gap_brief | no | no | no |
| XNDU | gap_brief | yes | no | no |
| ZOOZ | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMD | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BTG | options_flow | yes | no | no |
| BTQ | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MU | options_flow | yes | no | no |
| NBIS | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| ABSI | reactions | no | no | no |
| ABTC | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| ADBE | reactions | no | no | no |
| ADI | reactions | yes | no | no |
| ADTN | reactions | yes | no | no |
| AEM | reactions | yes | no | no |
| AGLT | reactions | no | no | no |
| ALAB | reactions | yes | no | no |
| AM | reactions | no | no | no |
| AMPX | reactions | no | no | no |
| APP | reactions | yes | no | no |
| APPF | reactions | no | no | no |
| ARVN | reactions | no | no | no |
| AVEX | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXP | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| AXVIK | reactions | no | no | no |
| BAM | reactions | yes | no | no |
| BB | reactions | yes | no | no |
| BEAM | reactions | yes | no | no |
| BKNG | reactions | no | no | no |
| BLK | reactions | no | no | no |
| BNY | reactions | no | no | no |
| BRE | reactions | no | no | no |
| BSP | reactions | yes | no | no |
| BULL | reactions | yes | no | no |
| BWY | reactions | no | no | no |
| BX | reactions | no | no | no |
| CAMT | reactions | yes | no | no |
| CBIO | reactions | yes | no | no |
| CDNA | reactions | yes | no | no |
| CDNS | reactions | no | no | no |
| CIFR | reactions | yes | no | no |
| CLAV | reactions | no | no | no |
| CMP | reactions | no | no | no |
| COF | reactions | no | no | no |
| CRDO | reactions | yes | no | no |
| CRI | reactions | no | no | no |
| CRSR | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| CSCO | reactions | yes | no | no |
| CSIQ | reactions | yes | no | no |
| CTAS | reactions | no | no | no |
| DASH | reactions | no | no | no |
| DGXX | reactions | no | no | no |
| DJT | reactions | no | no | no |
| DOCU | reactions | yes | no | no |
| DRO | reactions | no | no | no |
| ELE | reactions | no | no | no |
| ELV | reactions | no | no | no |
| EMEIS | reactions | no | no | no |
| EMR | reactions | no | no | no |
| ENLT | reactions | yes | no | no |
| EYDAP | reactions | no | no | no |
| FCT | reactions | no | no | no |
| FROG | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| FTNT | reactions | yes | no | no |
| FTRE | reactions | yes | no | no |
| FUTR | reactions | no | no | no |
| GOOG | reactions | yes | no | no |
| GOOGL | reactions | yes | no | no |
| GS | reactions | no | no | no |
| GXI | reactions | no | no | no |
| HO | reactions | no | no | no |
| HYMC | reactions | no | no | no |
| IBKR | reactions | no | no | no |
| IBM | reactions | yes | no | no |
| ICE | reactions | no | no | no |
| INFQ | reactions | yes | no | no |
| INIO | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| JMT | reactions | no | no | no |
| JPM | reactions | no | no | no |
| KDTN | reactions | no | no | no |
| KKR | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KLAR | reactions | yes | no | no |
| LDO | reactions | no | no | no |
| LFTO | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LSE | reactions | no | no | no |
| MA | reactions | no | no | no |
| MBX | reactions | no | no | no |
| META | reactions | yes | no | no |
| MONY | reactions | no | no | no |
| MP | reactions | yes | no | no |
| MRNA | reactions | yes | no | no |
| MRVI | reactions | no | no | no |
| MS | reactions | no | no | no |
| MSCI | reactions | no | no | no |
| NAT | reactions | no | no | no |
| NEM | reactions | no | no | no |
| NG | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NSE | reactions | no | no | no |
| NSIT | reactions | yes | no | no |
| NTLA | reactions | yes | no | no |
| NU | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OKTA | reactions | yes | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ON | reactions | yes | no | no |
| ONT | reactions | no | no | no |
| ORCL | reactions | yes | no | no |
| PAYC | reactions | no | no | no |
| PLTR | reactions | yes | no | no |
| PNC | reactions | no | no | no |
| PRGO | reactions | no | no | no |
| QURE | reactions | yes | no | no |
| RACE | reactions | no | no | no |
| RBRK | reactions | yes | no | no |
| RCUS | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RNG | reactions | yes | no | no |
| RPD | reactions | yes | no | no |
| RSI | reactions | yes | no | no |
| SAIL | reactions | yes | no | no |
| SATS | reactions | no | no | no |
| SCHW | reactions | yes | no | no |
| SDGR | reactions | no | no | no |
| SECZ | reactions | no | no | no |
| SEZL | reactions | yes | no | no |
| SG | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SHOP | reactions | yes | no | no |
| SKE | reactions | yes | no | no |
| SNOW | reactions | yes | no | no |
| SOLEX | reactions | no | no | no |
| SPGI | reactions | no | no | no |
| SQN | reactions | no | no | no |
| SRL | reactions | no | no | no |
| SSE | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SUM | reactions | no | no | no |
| SUNN | reactions | no | no | no |
| SXE | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TENB | reactions | yes | no | no |
| TER | reactions | yes | no | no |
| TMUS | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TSLA | reactions | yes | no | no |
| TURTLE | reactions | no | no | no |
| TXG | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| UMI | reactions | no | no | no |
| UNF | reactions | no | no | no |
| URGN | reactions | yes | no | no |
| USB | reactions | no | no | no |
| VKTX | reactions | yes | no | no |
| VOKS | reactions | no | no | no |
| VSH | reactions | yes | no | no |
| WFC | reactions | yes | no | no |
| WGS | reactions | yes | no | no |
| WMB | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WYFI | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| XRPN | reactions | no | no | no |
| XTB | reactions | no | no | no |
| YSN | reactions | no | no | no |
| YUBICO | reactions | no | no | no |
| ZAA | reactions | no | no | no |
| ZAP | reactions | no | no | no |
| BF.B | reminders | no | no | no |
| COO | reminders | no | no | no |
| DG | reminders | no | no | no |
| HEI | reminders | no | no | no |
| KR | reminders | yes | no | no |
| RBLX | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| TD | reminders | no | no | no |
| UI | reminders | yes | no | no |
| ULTA | reminders | no | no | no |
| VEEV | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ARGX | screen | yes | yes | yes |
| FAC | screen | yes | no | yes |
| GTLB | screen | yes | yes | yes |
| MAAS | screen | yes | no | yes |
| NWL | screen | yes | no | yes |
| PBLS | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

