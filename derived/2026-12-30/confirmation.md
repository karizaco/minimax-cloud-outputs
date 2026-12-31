# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-31 · **Covers:** 159 distinct name(s) across 5 routines; 578 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 39 |
| `options_flow` | the 16:35 unusual-options-flow screen | 43 |
| `reminders` | the 06:00 earnings-reminder watchlist | 10 |
| `reactions` | the 08:00 earnings-reaction scanner | 71 |
| `master board` | the 200-name screen output the tiers are cut from | 578 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 5 — ANT, BMNR, CRML, IONQ, SNDK |
| screen & reactions | 4 — IONQ, OKTA, RPD, UTI |
| gap_brief & reactions | 4 — CRML, CYPH, JLHL, SHAZ |
| gap_brief & options_flow | 3 — BB, CRML, USAR |
| screen & options_flow | 2 — IONQ, USAR |
| screen & gap_brief | 1 — USAR |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 10 |
| 1 | 146 |

**13 of 159 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| CRML | gap_brief, options_flow, reactions | yes | no | no |
| IONQ | screen, options_flow, reactions | yes | yes | yes |
| USAR | screen, gap_brief, options_flow | yes | yes | yes |
| ANT | options_flow, reactions | yes | no | no |
| BB | gap_brief, options_flow | yes | no | no |
| BMNR | options_flow, reactions | yes | no | no |
| CYPH | gap_brief, reactions | no | no | no |
| JLHL | gap_brief, reactions | no | no | no |
| OKTA | screen, reactions | yes | yes | yes |
| RPD | screen, reactions | yes | no | yes |
| SHAZ | gap_brief, reactions | yes | no | no |
| SNDK | options_flow, reactions | yes | no | no |
| UTI | screen, reactions | yes | no | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AKAN | gap_brief | no | no | no |
| ARLO | gap_brief | no | no | no |
| BBIO | gap_brief | no | no | no |
| BRUN | gap_brief | no | no | no |
| CIFR | gap_brief | yes | no | no |
| CLVT | gap_brief | no | no | no |
| CRAC | gap_brief | no | no | no |
| DAIC | gap_brief | no | no | no |
| EGY | gap_brief | no | no | no |
| GCT | gap_brief | no | no | no |
| HVT.A | gap_brief | no | no | no |
| INDP | gap_brief | no | no | no |
| KRC | gap_brief | no | no | no |
| LNKS | gap_brief | no | no | no |
| LSPD | gap_brief | no | no | no |
| MTC | gap_brief | no | no | no |
| NANO | gap_brief | no | no | no |
| NEXR | gap_brief | no | no | no |
| OBAI | gap_brief | no | no | no |
| OCS | gap_brief | no | no | no |
| OMSW | gap_brief | no | no | no |
| PBT | gap_brief | yes | no | no |
| RFL | gap_brief | no | no | no |
| SGLY | gap_brief | no | no | no |
| SND | gap_brief | no | no | no |
| SNSC | gap_brief | no | no | no |
| SPRY | gap_brief | no | no | no |
| TMQ | gap_brief | no | no | no |
| UUUU | gap_brief | yes | no | no |
| VLYPP | gap_brief | no | no | no |
| WXM | gap_brief | no | no | no |
| XRPN | gap_brief | yes | no | no |
| YOU | gap_brief | yes | no | no |
| **MIXED** | options_flow | no | no | no |
| **PUT** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| CDE | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| DJT | options_flow | no | no | no |
| DNN | options_flow | no | no | no |
| EOSE | options_flow | yes | no | no |
| FRMI | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| HL | options_flow | yes | no | no |
| INTC | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| JBLU | options_flow | yes | no | no |
| KOS | options_flow | no | no | no |
| MARA | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| ONDS | options_flow | yes | no | no |
| ORCL | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SKYD | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| WULF | options_flow | yes | no | no |
| XRX | options_flow | no | no | no |
| ABT | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AKAM | reactions | yes | no | no |
| ALAB | reactions | yes | no | no |
| AMBQ | reactions | no | no | no |
| ASPI | reactions | no | no | no |
| ASX | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| BCO | reactions | yes | no | no |
| BIKE | reactions | no | no | no |
| BIRK | reactions | no | no | no |
| BOOT | reactions | no | no | no |
| BSE | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CIA | reactions | no | no | no |
| CNI | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| CSCO | reactions | yes | no | no |
| CUPID | reactions | no | no | no |
| DK | reactions | yes | no | no |
| ENEA | reactions | no | no | no |
| FROG | reactions | yes | no | no |
| FTNT | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GNE | reactions | no | no | no |
| GRAL | reactions | yes | no | no |
| GREEN | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| KER | reactions | no | no | no |
| LSE | reactions | no | no | no |
| MBSS | reactions | no | no | no |
| MTSI | reactions | yes | no | no |
| NVD | reactions | no | no | no |
| NYSE | reactions | no | no | no |
| ODFB | reactions | no | no | no |
| OLED | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ORRON | reactions | no | no | no |
| PANW | reactions | yes | no | no |
| PHO | reactions | no | no | no |
| PLBL | reactions | no | no | no |
| PRAKIT | reactions | no | no | no |
| PRS | reactions | no | no | no |
| RBRK | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RPI | reactions | no | no | no |
| SAAM | reactions | no | no | no |
| SBLK | reactions | no | no | no |
| SENSO | reactions | no | no | no |
| SER | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SO | reactions | no | no | no |
| SSIC | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| WAS | reactions | no | no | no |
| WBT | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | no | no | no |
| ALLT | screen | yes | no | yes |
| ARQQ | screen | yes | no | yes |
| FEIM | screen | yes | no | yes |
| NGL | screen | yes | no | yes |
| QMCO | screen | yes | no | yes |
| RXRX | screen | yes | no | yes |
| S | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

