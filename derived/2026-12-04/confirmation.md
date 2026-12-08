# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 262 distinct name(s) across 5 routines; 906 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 41 |
| `reminders` | the 06:00 earnings-reminder watchlist | 9 |
| `reactions` | the 08:00 earnings-reaction scanner | 195 |
| `master board` | the 200-name screen output the tiers are cut from | 906 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 18 — AMD, ANT, AVGO, CIFR, IONQ, LAES, MARA, MRVL, MSFT, MU |
| gap_brief & reactions | 14 — ALVO, ARQQ, CHPT, DIOD, DOCU, INFQ, IONQ, LAES, PATH, PD |
| screen & reactions | 8 — ARQQ, IONQ, LAES, LSCC, QNT, RBRK, RGTI, SAIL |
| screen & gap_brief | 4 — ARQQ, IONQ, LAES, QNT |
| screen & options_flow | 3 — IONQ, LAES, RGTI |
| gap_brief & options_flow | 3 — IONQ, LAES, PATH |
| screen & reminders | 1 — ZS |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 2 |
| 3 | 4 |
| 2 | 27 |
| 1 | 229 |

**33 of 262 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| IONQ | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| LAES | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| ARQQ | screen, gap_brief, reactions | yes | no | yes |
| PATH | gap_brief, options_flow, reactions | yes | no | no |
| QNT | screen, gap_brief, reactions | yes | yes | yes |
| RGTI | screen, options_flow, reactions | yes | yes | yes |
| ALVO | gap_brief, reactions | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| CHPT | gap_brief, reactions | no | no | no |
| CIFR | options_flow, reactions | yes | no | no |
| DIOD | gap_brief, reactions | yes | no | no |
| DOCU | gap_brief, reactions | yes | no | no |
| INFQ | gap_brief, reactions | yes | no | no |
| LSCC | screen, reactions | yes | yes | yes |
| MARA | options_flow, reactions | yes | no | no |
| MRVL | options_flow, reactions | yes | no | no |
| MSFT | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| ORCL | options_flow, reactions | yes | no | no |
| PD | gap_brief, reactions | yes | no | no |
| POLA | gap_brief, reactions | no | no | no |
| QBTS | options_flow, reactions | yes | no | no |
| QUBT | gap_brief, reactions | yes | no | no |
| RBRK | screen, reactions | yes | no | yes |
| SAIL | screen, reactions | yes | yes | yes |
| SNDK | options_flow, reactions | yes | no | no |
| SPCX | options_flow, reactions | yes | no | no |
| SWBI | gap_brief, reactions | no | no | no |
| ZS | screen, reminders | yes | yes | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AKAN | gap_brief | no | no | no |
| ARGX | gap_brief | yes | no | no |
| BBW | gap_brief | no | no | no |
| BCTX | gap_brief | yes | no | no |
| BETR | gap_brief | no | no | no |
| BXBL | gap_brief | no | no | no |
| CEVA | gap_brief | yes | no | no |
| CNCK | gap_brief | no | no | no |
| EHGO | gap_brief | no | no | no |
| EVRL | gap_brief | no | no | no |
| FRHC | gap_brief | no | no | no |
| GTLB | gap_brief | yes | no | no |
| GWRE | gap_brief | no | no | no |
| INV | gap_brief | no | no | no |
| IZM | gap_brief | no | no | no |
| LCTX | gap_brief | no | no | no |
| LVWR | gap_brief | no | no | no |
| LYCA | gap_brief | yes | no | no |
| NANO | gap_brief | no | no | no |
| NPWR | gap_brief | no | no | no |
| PBYI | gap_brief | no | no | no |
| QNC | gap_brief | no | no | no |
| RETO | gap_brief | no | no | no |
| SLBT | gap_brief | no | no | no |
| SMMT | gap_brief | yes | no | no |
| STLN | gap_brief | no | no | no |
| SVC | gap_brief | no | no | no |
| SVCO | gap_brief | no | no | no |
| SXTC | gap_brief | yes | no | no |
| TTD | gap_brief | yes | no | no |
| VEEV | gap_brief | no | no | no |
| ZCMD | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BMNR | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| TSLA | options_flow | yes | no | no |
| WULF | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| ABVX | reactions | yes | no | no |
| ACLS | reactions | yes | no | no |
| ACP | reactions | no | no | no |
| ADI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AGI | reactions | no | no | no |
| AGLT | reactions | no | no | no |
| AJB | reactions | no | no | no |
| ALAB | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| ALM | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| APR | reactions | no | no | no |
| ART | reactions | no | no | no |
| ASM | reactions | no | no | no |
| ATS | reactions | no | no | no |
| AVEX | reactions | yes | no | no |
| AXTI | reactions | yes | no | no |
| AYA | reactions | no | no | no |
| BDC | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BHVN | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| BRE | reactions | no | no | no |
| BTDR | reactions | yes | no | no |
| CBRL | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CEG | reactions | no | no | no |
| CGON | reactions | yes | no | no |
| CHRN | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| CME | reactions | no | no | no |
| CMP | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| COHU | reactions | no | no | no |
| CPRT | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRWV | reactions | yes | no | no |
| CSMI | reactions | no | no | no |
| CUBI | reactions | no | no | no |
| CURV | reactions | no | no | no |
| CYNCA | reactions | no | no | no |
| DBG | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DFENS | reactions | no | no | no |
| DIE | reactions | no | no | no |
| DOCS | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| ERO | reactions | yes | no | no |
| EROC | reactions | yes | no | no |
| ETN | reactions | no | no | no |
| FCEL | reactions | yes | no | no |
| FCG | reactions | no | no | no |
| FLNC | reactions | no | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FRVO | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GXI | reactions | no | no | no |
| HLG | reactions | no | no | no |
| HLIT | reactions | yes | no | no |
| HPE | reactions | yes | no | no |
| HUT | reactions | yes | no | no |
| HYMC | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| IG | reactions | no | no | no |
| INIO | reactions | yes | no | no |
| INOD | reactions | no | no | no |
| INTC | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| IREN | reactions | yes | no | no |
| KGH | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KNOS | reactions | no | no | no |
| LASR | reactions | yes | no | no |
| LBRT | reactions | yes | no | no |
| LFTO | reactions | yes | no | no |
| LILA | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LLY | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| MBLY | reactions | yes | no | no |
| MCHP | reactions | yes | no | no |
| MKSI | reactions | yes | no | no |
| MLYS | reactions | no | no | no |
| MPWR | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NDR | reactions | no | no | no |
| NEM | reactions | no | no | no |
| NOKIA | reactions | no | no | no |
| NRC | reactions | no | no | no |
| NTAP | reactions | yes | no | no |
| NVMI | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NXPI | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ONTO | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PAGS | reactions | no | no | no |
| PDFS | reactions | yes | no | no |
| PENG | reactions | yes | no | no |
| PGR | reactions | no | no | no |
| PHO | reactions | no | no | no |
| PLTR | reactions | yes | no | no |
| PMV | reactions | no | no | no |
| POWI | reactions | no | no | no |
| PSQL | reactions | no | no | no |
| PVH | reactions | no | no | no |
| QCOM | reactions | yes | no | no |
| REL | reactions | no | no | no |
| RHM | reactions | no | no | no |
| RMBS | reactions | yes | no | no |
| SA | reactions | yes | no | no |
| SECZ | reactions | no | no | no |
| SENSO | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SHLS | reactions | yes | no | no |
| SHOP | reactions | yes | no | no |
| SITM | reactions | yes | no | no |
| SMIL | reactions | no | no | no |
| SMTC | reactions | yes | no | no |
| SNOW | reactions | yes | no | no |
| SOI | reactions | no | no | no |
| SREN | reactions | no | no | no |
| SRL | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSMR | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SWKS | reactions | yes | no | no |
| SYK | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| THL | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| USAS | reactions | no | no | no |
| VECO | reactions | yes | no | no |
| VITR | reactions | no | no | no |
| VOYG | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VSXY | reactions | yes | no | no |
| WAF | reactions | no | no | no |
| WBT | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| WPH | reactions | no | no | no |
| XETR | reactions | no | no | no |
| ZAA | reactions | no | no | no |
| ZUMZ | reactions | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RBLX | reminders | yes | no | no |
| RKT | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| RVMD | reminders | yes | no | no |
| UI | reminders | yes | no | no |
| WCN | reminders | no | no | no |
| BIIB | screen | yes | no | yes |
| NTSK | screen | yes | yes | yes |
| QLYS | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

