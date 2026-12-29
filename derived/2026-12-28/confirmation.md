# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-29 · **Covers:** 154 distinct name(s) across 5 routines; 569 on the 200-name master board · read-only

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
| `reminders` | the 06:00 earnings-reminder watchlist | 11 |
| `reactions` | the 08:00 earnings-reaction scanner | 88 |
| `master board` | the 200-name screen output the tiers are cut from | 569 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 14 — AGLT, ATER, BRUN, CRML, LAES, MP, NB, RCAT, SHAZ, SMCI |
| options_flow & reactions | 12 — ANT, BMNR, GOOGL, INTC, IREN, LAES, MP, MSTR, NVDA, SNDK |
| screen & reactions | 8 — AGLT, ANT, GLXY, IREN, MSTR, NVDA, SNDK, USAR |
| screen & options_flow | 5 — ANT, IREN, MSTR, NVDA, SNDK |
| gap_brief & options_flow | 3 — LAES, MP, UUUU |
| screen & gap_brief | 2 — AGLT, USAR |
| reminders & reactions | 1 — NYSE |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 10 |
| 2 | 15 |
| 1 | 129 |

**25 of 154 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AGLT | screen, gap_brief, reactions | yes | yes | yes |
| ANT | screen, options_flow, reactions | yes | no | yes |
| IREN | screen, options_flow, reactions | yes | no | yes |
| LAES | gap_brief, options_flow, reactions | yes | no | no |
| MP | gap_brief, options_flow, reactions | yes | no | no |
| MSTR | screen, options_flow, reactions | yes | no | yes |
| NVDA | screen, options_flow, reactions | yes | no | yes |
| SNDK | screen, options_flow, reactions | yes | yes | yes |
| USAR | screen, gap_brief, reactions | yes | yes | yes |
| UUUU | gap_brief, options_flow, reactions | yes | no | no |
| ATER | gap_brief, reactions | yes | no | no |
| BMNR | options_flow, reactions | yes | no | no |
| BRUN | gap_brief, reactions | no | no | no |
| CRML | gap_brief, reactions | yes | no | no |
| GLXY | screen, reactions | yes | no | yes |
| GOOGL | options_flow, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| NB | gap_brief, reactions | no | no | no |
| NYSE | reminders, reactions | no | no | no |
| RCAT | gap_brief, reactions | yes | no | no |
| SHAZ | gap_brief, reactions | yes | no | no |
| SMCI | gap_brief, reactions | yes | no | no |
| TSLA | options_flow, reactions | yes | no | no |
| UAMY | gap_brief, reactions | yes | no | no |
| XNDU | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ALM | gap_brief | yes | no | no |
| ALOY | gap_brief | yes | no | no |
| AXG | gap_brief | no | no | no |
| BOOM | gap_brief | no | no | no |
| BQ | gap_brief | no | no | no |
| COOT | gap_brief | no | no | no |
| DAIC | gap_brief | no | no | no |
| EHGO | gap_brief | no | no | no |
| ENLV | gap_brief | no | no | no |
| EOSE | gap_brief | yes | no | no |
| ERAS | gap_brief | yes | no | no |
| EVRL | gap_brief | no | no | no |
| GHRS | gap_brief | no | no | no |
| LIS | gap_brief | no | no | no |
| NMM | gap_brief | no | no | no |
| NSPR | gap_brief | no | no | no |
| NTH | gap_brief | yes | no | no |
| NUAI | gap_brief | yes | no | no |
| NVGS | gap_brief | no | no | no |
| ORBS | gap_brief | no | no | no |
| PANL | gap_brief | no | no | no |
| RETO | gap_brief | no | no | no |
| SD | gap_brief | no | no | no |
| SHIP | gap_brief | no | no | no |
| SPPL | gap_brief | no | no | no |
| TRXB | gap_brief | no | no | no |
| TWFG | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BBAI | options_flow | no | no | no |
| BBD | options_flow | no | no | no |
| CIFR | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| DJT | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| IONQ | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| RFL | options_flow | no | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| UWMC | options_flow | no | no | no |
| XRX | options_flow | yes | no | no |
| ABTC | reactions | no | no | no |
| ADI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| ALSL | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMD | reactions | yes | no | no |
| AMPX | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| ASST | reactions | yes | no | no |
| AXTI | reactions | yes | no | no |
| BIZ | reactions | no | no | no |
| BLSH | reactions | yes | no | no |
| BTDR | reactions | yes | no | no |
| BTRW | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CH | reactions | no | no | no |
| CLSK | reactions | yes | no | no |
| CMCX | reactions | no | no | no |
| COHU | reactions | no | no | no |
| COIN | reactions | yes | no | no |
| CYPH | reactions | no | no | no |
| DC | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | no | no | no |
| FORM | reactions | yes | no | no |
| GCSL | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | no | no | no |
| GOOG | reactions | yes | no | no |
| GRAL | reactions | yes | no | no |
| IBKR | reactions | no | no | no |
| IMB | reactions | no | no | no |
| JTS | reactions | no | no | no |
| KLAC | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| MNST | reactions | no | no | no |
| MRNA | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NSE | reactions | no | no | no |
| ORCL | reactions | yes | no | no |
| PSQL | reactions | no | no | no |
| PWR | reactions | yes | no | no |
| RCL | reactions | no | no | no |
| RGTI | reactions | yes | no | no |
| RUN | reactions | yes | no | no |
| SA | reactions | no | no | no |
| SCCO | reactions | yes | no | no |
| SER | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SMTC | reactions | yes | no | no |
| SSE | reactions | no | no | no |
| STRK | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| VSAT | reactions | yes | no | no |
| WDC | reactions | yes | no | no |
| XE | reactions | yes | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| CMRC | screen | yes | no | yes |
| ONDS | screen | yes | yes | yes |
| QMCO | screen | yes | no | yes |
| XIFR | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

