# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 230 distinct name(s) across 5 routines; 1150 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 40 |
| `reminders` | the 06:00 earnings-reminder watchlist | 18 |
| `reactions` | the 08:00 earnings-reaction scanner | 142 |
| `master board` | the 200-name screen output the tiers are cut from | 1150 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 9 — AMD, CRWV, IONQ, IREN, MRVL, MU, NBIS, RCAT, SLS |
| gap_brief & reactions | 7 — AAOI, COHR, KURA, LUCK, RCAT, SLS, SMWB |
| options_flow & reminders | 6 — AAPL, AMZN, GOOGL, IWM, MSFT, NVDA |
| reminders & reactions | 3 — DIS, HD, NTRA |
| screen & reactions | 2 — HUBS, URGN |
| gap_brief & options_flow | 2 — RCAT, SLS |
| screen & gap_brief | 1 — CGON |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 2 |
| 2 | 24 |
| 1 | 204 |

**26 of 230 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| RCAT | gap_brief, options_flow, reactions | yes | no | no |
| SLS | gap_brief, options_flow, reactions | yes | no | no |
| AAOI | gap_brief, reactions | yes | no | no |
| AAPL | options_flow, reminders | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| AMZN | options_flow, reminders | yes | no | no |
| CGON | screen, gap_brief | yes | yes | yes |
| COHR | gap_brief, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| DIS | reminders, reactions | yes | no | no |
| GOOGL | options_flow, reminders | yes | no | no |
| HD | reminders, reactions | no | no | no |
| HUBS | screen, reactions | yes | no | yes |
| IONQ | options_flow, reactions | yes | no | no |
| IREN | options_flow, reactions | yes | no | no |
| IWM | options_flow, reminders | no | no | no |
| KURA | gap_brief, reactions | no | no | no |
| LUCK | gap_brief, reactions | yes | no | no |
| MRVL | options_flow, reactions | yes | no | no |
| MSFT | options_flow, reminders | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NTRA | reminders, reactions | yes | no | no |
| NVDA | options_flow, reminders | yes | no | no |
| SMWB | gap_brief, reactions | yes | no | no |
| URGN | screen, reactions | yes | no | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ABX | gap_brief | no | no | no |
| ACM | gap_brief | yes | no | no |
| AS | gap_brief | yes | no | no |
| AYTU | gap_brief | no | no | no |
| BAER | gap_brief | no | no | no |
| BGIN | gap_brief | yes | no | no |
| CAPR | gap_brief | no | no | no |
| CBRS | gap_brief | yes | no | no |
| CRSR | gap_brief | no | no | no |
| CYAB | gap_brief | no | no | no |
| CYPH | gap_brief | no | no | no |
| DLO | gap_brief | yes | no | no |
| ENR | gap_brief | yes | no | no |
| EVCM | gap_brief | no | no | no |
| FRTT | gap_brief | no | no | no |
| FWDI | gap_brief | no | no | no |
| GDHG | gap_brief | no | no | no |
| GLSI | gap_brief | no | no | no |
| GMM | gap_brief | no | no | no |
| GP | gap_brief | no | no | no |
| KLAR | gap_brief | yes | no | no |
| KNX | gap_brief | no | no | no |
| LOCL | gap_brief | no | no | no |
| MDXG | gap_brief | no | no | no |
| MFP | gap_brief | no | no | no |
| MOD | gap_brief | yes | no | no |
| NKE | gap_brief | yes | no | no |
| OMER | gap_brief | no | no | no |
| PAVS | gap_brief | no | no | no |
| RWAY | gap_brief | no | no | no |
| RYDE | gap_brief | no | no | no |
| SCZM | gap_brief | yes | no | no |
| SES | gap_brief | no | no | no |
| SSII | gap_brief | no | no | no |
| SWRD | gap_brief | no | no | no |
| TMS | gap_brief | no | no | no |
| YFOR | gap_brief | no | no | no |
| ZJYL | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AVGO | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BMNR | options_flow | yes | no | no |
| BTDR | options_flow | yes | no | no |
| CHYM | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| CMCSA | options_flow | yes | no | no |
| DNN | options_flow | yes | no | no |
| GRAB | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| ORCL | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| AADX | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| ALAB | reactions | yes | no | no |
| ALB | reactions | no | no | no |
| ALGM | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMBA | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMPX | reactions | no | no | no |
| ANET | reactions | no | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| AREA | reactions | no | no | no |
| ASX | reactions | yes | no | no |
| AVIO | reactions | no | no | no |
| BALAXI | reactions | no | no | no |
| BE | reactions | yes | no | no |
| BEC | reactions | no | no | no |
| BELFB | reactions | yes | no | no |
| BLLN | reactions | yes | no | no |
| BUUU | reactions | no | no | no |
| CAI | reactions | yes | no | no |
| CAMT | reactions | yes | no | no |
| CBF | reactions | no | no | no |
| CDR | reactions | no | no | no |
| CIEN | reactions | yes | no | no |
| CNC | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRM | reactions | yes | no | no |
| CVS | reactions | yes | no | no |
| DBK | reactions | no | no | no |
| DDD | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| ENAV | reactions | no | no | no |
| EROC | reactions | no | no | no |
| EXK | reactions | yes | no | no |
| FGP | reactions | no | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GOMX | reactions | no | no | no |
| GRAL | reactions | yes | no | no |
| GUBRA | reactions | no | no | no |
| HEM | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| IDR | reactions | no | no | no |
| IOS | reactions | no | no | no |
| IPH | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| LASR | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LXS | reactions | no | no | no |
| MAF | reactions | no | no | no |
| MBGL | reactions | yes | no | no |
| MGNA | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MONC | reactions | no | no | no |
| MP | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRNA | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NANO | reactions | no | no | no |
| NORBT | reactions | no | no | no |
| NSE | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| NXT | reactions | yes | no | no |
| OCDO | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| OVH | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PEP | reactions | yes | no | no |
| PLT | reactions | no | no | no |
| PRAX | reactions | yes | no | no |
| PRG | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| QURE | reactions | no | no | no |
| RCI | reactions | yes | no | no |
| RMS | reactions | no | no | no |
| ROB | reactions | no | no | no |
| RYTM | reactions | yes | no | no |
| SALASAR | reactions | no | no | no |
| SAN | reactions | no | no | no |
| SECZ | reactions | no | no | no |
| SEYE | reactions | no | no | no |
| SFER | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SKYD | reactions | yes | no | no |
| SMCI | reactions | yes | no | no |
| SMTC | reactions | yes | no | no |
| SNDK | reactions | yes | no | no |
| SPG | reactions | yes | no | no |
| SRL | reactions | no | no | no |
| SSP | reactions | no | no | no |
| STDN | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TECN | reactions | no | no | no |
| TEM | reactions | yes | no | no |
| TER | reactions | yes | no | no |
| TRIN | reactions | yes | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TTWO | reactions | no | no | no |
| UCTT | reactions | yes | no | no |
| UNH | reactions | yes | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VRT | reactions | yes | no | no |
| VSL | reactions | no | no | no |
| VU | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WWI | reactions | no | no | no |
| WWIB | reactions | no | no | no |
| XTB | reactions | no | no | no |
| ZEAL | reactions | no | no | no |
| FNV | reminders | no | no | no |
| GLD | reminders | no | no | no |
| MSTR | reminders | yes | no | no |
| SLF | reminders | no | no | no |
| TLT | reminders | no | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | no | no | no |
| VIK | reminders | yes | no | no |
| WCN | reminders | yes | no | no |
| BILL | screen | yes | no | yes |
| FENC | screen | yes | no | yes |
| MOH | screen | yes | no | yes |
| POWL | screen | yes | no | yes |
| QLYS | screen | yes | no | yes |
| SEZL | screen | yes | yes | yes |
| TSN | screen | yes | no | yes |
| TU | screen | yes | no | yes |
| ULCC | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

