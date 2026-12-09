# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 285 distinct name(s) across 5 routines; 1036 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 37 |
| `reminders` | the 06:00 earnings-reminder watchlist | 11 |
| `reactions` | the 08:00 earnings-reaction scanner | 217 |
| `master board` | the 200-name screen output the tiers are cut from | 1036 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 14 — ABTC, AEHL, AEHR, ASST, BE, CBRS, CPRT, DRUG, INFQ, IREN |
| options_flow & reactions | 10 — APLD, BE, BMNR, CRWV, INTC, MARA, MRVL, MU, NVDA, WULF |
| screen & reactions | 6 — AGLT, BE, BTDR, SHAZ, SMMT, VSAT |
| reminders & reactions | 3 — CPRT, MRVL, ZS |
| options_flow & reminders | 2 — MRVL, RKT |
| screen & gap_brief | 1 — BE |
| screen & options_flow | 1 — BE |
| gap_brief & options_flow | 1 — BE |
| gap_brief & reminders | 1 — CPRT |
| screen & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 1 |
| 3 | 2 |
| 2 | 27 |
| 1 | 255 |

**30 of 285 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| BE | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| CPRT | gap_brief, reminders, reactions | yes | no | no |
| MRVL | options_flow, reminders, reactions | yes | no | no |
| ABTC | gap_brief, reactions | yes | no | no |
| AEHL | gap_brief, reactions | no | no | no |
| AEHR | gap_brief, reactions | yes | no | no |
| AGLT | screen, reactions | yes | yes | yes |
| APLD | options_flow, reactions | yes | no | no |
| ASST | gap_brief, reactions | yes | no | no |
| BMNR | options_flow, reactions | yes | no | no |
| BTDR | screen, reactions | yes | no | yes |
| CBRS | gap_brief, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| DRUG | gap_brief, reactions | yes | no | no |
| INFQ | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| IREN | gap_brief, reactions | yes | no | no |
| MARA | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| PCVX | gap_brief, reactions | yes | no | no |
| RBRK | gap_brief, reactions | yes | no | no |
| RKT | options_flow, reminders | yes | no | no |
| SBET | gap_brief, reactions | yes | no | no |
| SHAZ | screen, reactions | yes | yes | yes |
| SMMT | screen, reactions | yes | yes | yes |
| VICR | gap_brief, reactions | yes | no | no |
| VSAT | screen, reactions | yes | yes | yes |
| WULF | options_flow, reactions | yes | no | no |
| ZS | reminders, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ASYS | gap_brief | no | no | no |
| BRAI | gap_brief | no | no | no |
| BULL | gap_brief | yes | no | no |
| CHSN | gap_brief | no | no | no |
| CLYM | gap_brief | yes | no | no |
| CYPH | gap_brief | no | no | no |
| ETRA | gap_brief | yes | no | no |
| FAC | gap_brief | yes | no | no |
| FCUV | gap_brief | no | no | no |
| FHTX | gap_brief | no | no | no |
| FISN | gap_brief | no | no | no |
| HIHO | gap_brief | no | no | no |
| JEM | gap_brief | no | no | no |
| KGC | gap_brief | yes | no | no |
| LICN | gap_brief | no | no | no |
| LOOP | gap_brief | no | no | no |
| NTSK | gap_brief | yes | no | no |
| OPRT | gap_brief | no | no | no |
| PRGS | gap_brief | no | no | no |
| PSIG | gap_brief | no | no | no |
| QNC | gap_brief | no | no | no |
| SRTM | gap_brief | no | no | no |
| TENB | gap_brief | yes | no | no |
| TLRY | gap_brief | no | no | no |
| TPST | gap_brief | no | no | no |
| VERA | gap_brief | yes | no | no |
| ZOAR | gap_brief | no | no | no |
| ZVRA | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AMBR | options_flow | no | no | no |
| AMZN | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CCC | options_flow | yes | no | no |
| GLAS | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KEEL | options_flow | yes | no | no |
| LAES | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SNDK | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| TSLA | options_flow | yes | no | no |
| AAON | reactions | yes | no | no |
| ACCV | reactions | yes | no | no |
| ACMR | reactions | yes | no | no |
| ADI | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AGS | reactions | no | no | no |
| ALAB | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMD | reactions | yes | no | no |
| AMPX | reactions | yes | no | no |
| AMSC | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| APCO | reactions | no | no | no |
| APH | reactions | yes | no | no |
| APR | reactions | no | no | no |
| ART | reactions | no | no | no |
| ASRNL | reactions | no | no | no |
| ASTS | reactions | yes | no | no |
| ASX | reactions | yes | no | no |
| AU | reactions | no | no | no |
| AVAV | reactions | yes | no | no |
| AVEX | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| AYA | reactions | yes | no | no |
| BELFA | reactions | no | no | no |
| BETA | reactions | yes | no | no |
| BFLY | reactions | yes | no | no |
| BLSH | reactions | no | no | no |
| BRUN | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| CEG | reactions | yes | no | no |
| CIEN | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| COHR | reactions | yes | no | no |
| COIN | reactions | yes | no | no |
| COMP | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRCL | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CTRI | reactions | yes | no | no |
| DBG | reactions | no | no | no |
| DEC | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DGXX | reactions | no | no | no |
| DIOD | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| DOID | reactions | no | no | no |
| DXCM | reactions | no | no | no |
| EFXT | reactions | yes | no | no |
| ELI | reactions | no | no | no |
| EMG | reactions | no | no | no |
| ENA | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| EROC | reactions | yes | no | no |
| ETN | reactions | no | no | no |
| FCEL | reactions | yes | no | no |
| FLEX | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FUTR | reactions | no | no | no |
| FWDI | reactions | no | no | no |
| GD | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GH | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GN | reactions | no | no | no |
| GRF | reactions | no | no | no |
| GXI | reactions | no | no | no |
| HEGAM | reactions | no | no | no |
| HOOD | reactions | yes | no | no |
| HPE | reactions | yes | no | no |
| HUNT | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| HYMC | reactions | yes | no | no |
| ICL | reactions | yes | no | no |
| IESC | reactions | yes | no | no |
| INIO | reactions | yes | no | no |
| IOND | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| JBL | reactions | yes | no | no |
| KEN | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KLIC | reactions | yes | no | no |
| LAND | reactions | no | no | no |
| LFTO | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LMGAB | reactions | no | no | no |
| LMT | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| MDATA | reactions | no | no | no |
| MGH | reactions | no | no | no |
| MGN | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MP | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MSTR | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NBIS | reactions | yes | no | no |
| NEM | reactions | yes | no | no |
| NEO | reactions | yes | no | no |
| NVMI | reactions | yes | no | no |
| NVT | reactions | yes | no | no |
| NWG | reactions | no | no | no |
| NYSE | reactions | no | no | no |
| OKLO | reactions | yes | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ONTO | reactions | yes | no | no |
| ORCL | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PDFS | reactions | yes | no | no |
| PENG | reactions | yes | no | no |
| PGE | reactions | no | no | no |
| PL | reactions | yes | no | no |
| PLTR | reactions | yes | no | no |
| PNN | reactions | no | no | no |
| POET | reactions | yes | no | no |
| POWL | reactions | yes | no | no |
| PURR | reactions | yes | no | no |
| PWR | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| QUBT | reactions | yes | no | no |
| RAPP | reactions | no | no | no |
| RCAT | reactions | no | no | no |
| RDW | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| ROB | reactions | no | no | no |
| RSP | reactions | no | no | no |
| SANM | reactions | yes | no | no |
| SCCO | reactions | yes | no | no |
| SDGR | reactions | yes | no | no |
| SECZ | reactions | no | no | no |
| SEI | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SITM | reactions | yes | no | no |
| SKL | reactions | no | no | no |
| SLS | reactions | yes | no | no |
| SLX | reactions | no | no | no |
| SMTC | reactions | yes | no | no |
| SRL | reactions | no | no | no |
| STDN | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SZG | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEM | reactions | yes | no | no |
| TER | reactions | yes | no | no |
| TFCO | reactions | no | no | no |
| TRA | reactions | no | no | no |
| TRMD | reactions | yes | no | no |
| TTL | reactions | no | no | no |
| TTMI | reactions | yes | no | no |
| TWST | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| USAS | reactions | no | no | no |
| UUUU | reactions | yes | no | no |
| VECO | reactions | yes | no | no |
| VIAV | reactions | yes | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| VSL | reactions | no | no | no |
| VWS | reactions | no | no | no |
| WAF | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WGS | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WWB | reactions | yes | no | no |
| WYFI | reactions | yes | no | no |
| XE | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| XXI | reactions | no | no | no |
| ZBIO | reactions | no | no | no |
| ZG | reactions | no | no | no |
| FNV | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTAP | reminders | yes | no | no |
| NTRA | reminders | yes | no | no |
| OKTA | reminders | yes | no | no |
| RBLX | reminders | yes | no | no |
| UI | reminders | yes | no | no |
| ANT | screen | yes | no | yes |
| CBIO | screen | yes | no | yes |
| LIND | screen | yes | yes | yes |
| RXRX | screen | yes | no | yes |
| SLGL | screen | yes | yes | yes |
| VVVV | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

