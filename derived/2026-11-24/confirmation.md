# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 275 distinct name(s) across 5 routines; 1378 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 41 |
| `options_flow` | the 16:35 unusual-options-flow screen | 37 |
| `reminders` | the 06:00 earnings-reminder watchlist | 18 |
| `reactions` | the 08:00 earnings-reaction scanner | 215 |
| `master board` | the 200-name screen output the tiers are cut from | 1378 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 17 — ADI, ANF, BURL, CHRN, DKS, DLTR, EMBC, FLNC, HPE, INSM |
| options_flow & reactions | 13 — AMD, APLD, AVGO, CIFR, CRWV, FLNC, HPE, IREN, MARA, MU |
| screen & reactions | 12 — ALAB, APLD, AXTI, CRWV, DELL, KYMR, LITE, MXL, NBIS, NVDA |
| gap_brief & options_flow | 5 — FLNC, HPE, IREN, NVDA, SNDK |
| reminders & reactions | 5 — ADI, BBY, DELL, DLTR, MDT |
| screen & options_flow | 4 — APLD, CRWV, NBIS, NVDA |
| screen & gap_brief | 3 — MXL, NVDA, SMTC |
| gap_brief & reminders | 2 — ADI, DLTR |
| screen & reminders | 1 — DELL |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 1 |
| 3 | 11 |
| 2 | 23 |
| 1 | 240 |

**35 of 275 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| NVDA | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| ADI | gap_brief, reminders, reactions | yes | no | no |
| APLD | screen, options_flow, reactions | yes | no | yes |
| CRWV | screen, options_flow, reactions | yes | yes | yes |
| DELL | screen, reminders, reactions | yes | yes | yes |
| DLTR | gap_brief, reminders, reactions | yes | no | no |
| FLNC | gap_brief, options_flow, reactions | yes | no | no |
| HPE | gap_brief, options_flow, reactions | yes | no | no |
| IREN | gap_brief, options_flow, reactions | yes | no | no |
| MXL | screen, gap_brief, reactions | yes | no | yes |
| NBIS | screen, options_flow, reactions | yes | no | yes |
| SMTC | screen, gap_brief, reactions | yes | yes | yes |
| ALAB | screen, reactions | yes | yes | yes |
| AMD | options_flow, reactions | yes | no | no |
| ANF | gap_brief, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| AXTI | screen, reactions | yes | no | yes |
| BBY | reminders, reactions | no | no | no |
| BURL | gap_brief, reactions | yes | no | no |
| CHRN | gap_brief, reactions | yes | no | no |
| CIFR | options_flow, reactions | yes | no | no |
| DKS | gap_brief, reactions | yes | no | no |
| EMBC | gap_brief, reactions | yes | no | no |
| INSM | gap_brief, reactions | yes | no | no |
| INTC | gap_brief, reactions | yes | no | no |
| KSS | gap_brief, reactions | yes | no | no |
| KYMR | screen, reactions | yes | yes | yes |
| LITE | screen, reactions | yes | yes | yes |
| MARA | options_flow, reactions | yes | no | no |
| MDT | reminders, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| SHOE | gap_brief, reactions | no | no | no |
| SITM | screen, reactions | yes | yes | yes |
| SMCI | options_flow, reactions | yes | no | no |
| SNDK | gap_brief, options_flow | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ABTS | gap_brief | no | no | no |
| ALTO | gap_brief | no | no | no |
| APUS | gap_brief | no | no | no |
| AURA | gap_brief | yes | no | no |
| BENF | gap_brief | no | no | no |
| BGIN | gap_brief | no | no | no |
| CRMT | gap_brief | no | no | no |
| ETR | gap_brief | no | no | no |
| EVEX | gap_brief | no | no | no |
| EVRL | gap_brief | no | no | no |
| FGL | gap_brief | no | no | no |
| GMEX | gap_brief | no | no | no |
| INN | gap_brief | yes | no | no |
| ITG | gap_brief | no | no | no |
| LIF | gap_brief | no | no | no |
| MRAM | gap_brief | no | no | no |
| MTEX | gap_brief | no | no | no |
| OPTU | gap_brief | no | no | no |
| RGC | gap_brief | no | no | no |
| SAFX | gap_brief | no | no | no |
| TG | gap_brief | no | no | no |
| VTEX | gap_brief | yes | no | no |
| YFOR | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| ADT | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BTG | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LVWR | options_flow | no | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PBR | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| AAL | reactions | yes | no | no |
| ABSI | reactions | yes | no | no |
| ACLS | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| ADEA | reactions | no | no | no |
| AEHR | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| AGX | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| ALM | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMBQ | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMSC | reactions | no | no | no |
| AMTM | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| ANT | reactions | yes | no | no |
| ANTO | reactions | no | no | no |
| APH | reactions | yes | no | no |
| AREA | reactions | no | no | no |
| ASTS | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AVEX | reactions | no | no | no |
| BE | reactions | yes | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BESI | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| BMNR | reactions | yes | no | no |
| BROCK | reactions | no | no | no |
| BSE | reactions | no | no | no |
| BSP | reactions | yes | no | no |
| BTDR | reactions | yes | no | no |
| CAMT | reactions | yes | no | no |
| CBRS | reactions | yes | no | no |
| CGNX | reactions | yes | no | no |
| CIEN | reactions | yes | no | no |
| CLN | reactions | no | no | no |
| CLSK | reactions | yes | no | no |
| CNT | reactions | no | no | no |
| COA | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| COST | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRI | reactions | yes | no | no |
| CRM | reactions | yes | no | no |
| CRS | reactions | yes | no | no |
| CRSR | reactions | no | no | no |
| DEMANT | reactions | no | no | no |
| DIOD | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| ECG | reactions | yes | no | no |
| ECO | reactions | yes | no | no |
| EMEIS | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| ETN | reactions | no | no | no |
| FBU | reactions | no | no | no |
| FIGR | reactions | yes | no | no |
| FIX | reactions | yes | no | no |
| FLEX | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FNM | reactions | no | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| FTAI | reactions | yes | no | no |
| GENO | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GFS | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GRRR | reactions | no | no | no |
| HBM | reactions | yes | no | no |
| HUNT | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| HWM | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| IESC | reactions | yes | no | no |
| INOD | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| JTS | reactions | no | no | no |
| KEYS | reactions | no | no | no |
| KGH | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KLIC | reactions | yes | no | no |
| LGN | reactions | yes | no | no |
| LOV | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| MCHP | reactions | yes | no | no |
| MDB | reactions | yes | no | no |
| MFT | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MNR | reactions | no | no | no |
| MOD | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MTRN | reactions | no | no | no |
| MTSI | reactions | yes | no | no |
| MTZ | reactions | yes | no | no |
| MUR | reactions | no | no | no |
| MWH | reactions | yes | no | no |
| MYRG | reactions | yes | no | no |
| NDA | reactions | no | no | no |
| NEXA | reactions | no | no | no |
| NOD | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NRG | reactions | no | no | no |
| NVMI | reactions | yes | no | no |
| NVT | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ON | reactions | yes | no | no |
| ONTO | reactions | yes | no | no |
| ORCL | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PANW | reactions | yes | no | no |
| PDFS | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PI | reactions | yes | no | no |
| PLAB | reactions | yes | no | no |
| PLPC | reactions | no | no | no |
| PLTR | reactions | yes | no | no |
| POWL | reactions | yes | no | no |
| PRY | reactions | no | no | no |
| PURR | reactions | yes | no | no |
| PWR | reactions | no | no | no |
| QBTS | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| RDW | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| SAN | reactions | no | no | no |
| SANM | reactions | yes | no | no |
| SCCO | reactions | no | no | no |
| SCST | reactions | no | no | no |
| SEI | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SHOP | reactions | yes | no | no |
| SHV | reactions | no | no | no |
| SLR | reactions | no | no | no |
| SOI | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SUM | reactions | no | no | no |
| SYM | reactions | yes | no | no |
| SZG | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEA | reactions | no | no | no |
| TECK | reactions | no | no | no |
| TENB | reactions | yes | no | no |
| TER | reactions | yes | no | no |
| TOM | reactions | no | no | no |
| TOR | reactions | no | no | no |
| TPRO | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TUA | reactions | no | no | no |
| TXG | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| UEC | reactions | yes | no | no |
| USAR | reactions | yes | no | no |
| VECO | reactions | no | no | no |
| VER | reactions | no | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| WDC | reactions | yes | no | no |
| WMUU | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| WULF | reactions | yes | no | no |
| XE | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| ZETA | reactions | yes | no | no |
| ADSK | reminders | no | no | no |
| ATD.TO | reminders | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | yes | no | no |
| HPQ | reminders | yes | no | no |
| NTRA | reminders | yes | no | no |
| SJM | reminders | yes | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| WDAY | reminders | no | no | no |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

