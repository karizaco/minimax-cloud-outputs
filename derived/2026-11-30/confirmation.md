# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 234 distinct name(s) across 5 routines; 873 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 56 |
| `options_flow` | the 16:35 unusual-options-flow screen | 37 |
| `reminders` | the 06:00 earnings-reminder watchlist | 5 |
| `reactions` | the 08:00 earnings-reaction scanner | 157 |
| `master board` | the 200-name screen output the tiers are cut from | 873 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 14 — AEHL, AGLT, ARQQ, AU, CADL, CBIO, EGG, GILT, KNTK, LFTO |
| options_flow & reactions | 8 — ANT, AVGO, GOOG, MRNA, MU, NVDA, SPCX, TSLA |
| screen & options_flow | 7 — ANT, CRWV, INTC, NVDA, RIG, SNDK, SPCX |
| screen & reactions | 5 — ANT, IREN, NVDA, SPCX, UUUU |
| gap_brief & options_flow | 3 — LAES, SNDK, TSLA |
| screen & gap_brief | 1 — SNDK |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 5 |
| 2 | 23 |
| 1 | 206 |

**28 of 234 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ANT | screen, options_flow, reactions | yes | no | yes |
| NVDA | screen, options_flow, reactions | yes | no | yes |
| SNDK | screen, gap_brief, options_flow | yes | no | yes |
| SPCX | screen, options_flow, reactions | yes | no | yes |
| TSLA | gap_brief, options_flow, reactions | yes | no | no |
| AEHL | gap_brief, reactions | no | no | no |
| AGLT | gap_brief, reactions | yes | no | no |
| ARQQ | gap_brief, reactions | no | no | no |
| AU | gap_brief, reactions | no | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| CADL | gap_brief, reactions | no | no | no |
| CBIO | gap_brief, reactions | yes | no | no |
| CRWV | screen, options_flow | yes | no | yes |
| EGG | gap_brief, reactions | yes | no | no |
| GILT | gap_brief, reactions | yes | no | no |
| GOOG | options_flow, reactions | yes | no | no |
| INTC | screen, options_flow | yes | no | yes |
| IREN | screen, reactions | yes | no | yes |
| KNTK | gap_brief, reactions | yes | no | no |
| LAES | gap_brief, options_flow | yes | no | no |
| LFTO | gap_brief, reactions | no | no | no |
| LIND | gap_brief, reactions | yes | no | no |
| MRNA | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| RIG | screen, options_flow | yes | no | yes |
| SHAZ | gap_brief, reactions | yes | no | no |
| SMMT | gap_brief, reactions | yes | no | no |
| UUUU | screen, reactions | yes | no | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AMOD | gap_brief | no | no | no |
| BIRK | gap_brief | no | no | no |
| BRAI | gap_brief | no | no | no |
| CAR | gap_brief | yes | no | no |
| CHTR | gap_brief | yes | no | no |
| DTIL | gap_brief | no | no | no |
| GRBK | gap_brief | no | no | no |
| HCAI | gap_brief | no | no | no |
| HYMC | gap_brief | no | no | no |
| INIO | gap_brief | yes | no | no |
| IOND | gap_brief | no | no | no |
| ITRN | gap_brief | no | no | no |
| LBTYB | gap_brief | no | no | no |
| LICN | gap_brief | no | no | no |
| LVWR | gap_brief | no | no | no |
| MIRM | gap_brief | yes | no | no |
| MNDR | gap_brief | no | no | no |
| NKLR | gap_brief | no | no | no |
| OIO | gap_brief | no | no | no |
| PHAT | gap_brief | yes | no | no |
| POM | gap_brief | no | no | no |
| PTLO | gap_brief | no | no | no |
| QNC | gap_brief | no | no | no |
| QNME | gap_brief | no | no | no |
| QSPC | gap_brief | no | no | no |
| RDWR | gap_brief | no | no | no |
| RICK | gap_brief | no | no | no |
| SCZM | gap_brief | no | no | no |
| SEER | gap_brief | no | no | no |
| SERV | gap_brief | no | no | no |
| SHLS | gap_brief | yes | no | no |
| SLGL | gap_brief | no | no | no |
| TARA | gap_brief | no | no | no |
| ULH | gap_brief | no | no | no |
| VESI | gap_brief | no | no | no |
| VWAV | gap_brief | no | no | no |
| WSM | gap_brief | no | no | no |
| XRN | gap_brief | yes | no | no |
| ZBIO | gap_brief | no | no | no |
| ZYN | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| AUR | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| GEN | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| JBS | options_flow | yes | no | no |
| KDP | options_flow | yes | no | no |
| KEEL | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| WY | options_flow | yes | no | no |
| AADX | reactions | yes | no | no |
| AAOI | reactions | yes | no | no |
| ACCV | reactions | yes | no | no |
| ACLS | reactions | yes | no | no |
| ACMR | reactions | yes | no | no |
| ADI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| ALAB | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMD | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMSC | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| AQUA | reactions | no | no | no |
| ATEX | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BFLY | reactions | no | no | no |
| BMA | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| BTRW | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CDA | reactions | no | no | no |
| CFRESH | reactions | no | no | no |
| CIEN | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| COHR | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRSR | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DFDS | reactions | no | no | no |
| ENRGY | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| EOS | reactions | no | no | no |
| EROC | reactions | yes | no | no |
| ETN | reactions | no | no | no |
| EXTR | reactions | no | no | no |
| FLY | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FROG | reactions | yes | no | no |
| FRVO | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GMD | reactions | no | no | no |
| GRG | reactions | no | no | no |
| GRND | reactions | no | no | no |
| HEM | reactions | no | no | no |
| HLG | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| INFQ | reactions | yes | no | no |
| IPGP | reactions | yes | no | no |
| IQMX | reactions | yes | no | no |
| KITEX | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KONI | reactions | no | no | no |
| KOPN | reactions | yes | no | no |
| KRAS | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LMGAB | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| LYFT | reactions | yes | no | no |
| MCY | reactions | no | no | no |
| MEL | reactions | no | no | no |
| MGC | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MOH | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRK | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NBIS | reactions | yes | no | no |
| NEXA | reactions | no | no | no |
| NSE | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| NWL | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OCUL | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ON | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| OVH | reactions | no | no | no |
| PDFS | reactions | yes | no | no |
| PENG | reactions | yes | no | no |
| PLAB | reactions | no | no | no |
| PNOR | reactions | no | no | no |
| PRY | reactions | no | no | no |
| PSX | reactions | yes | no | no |
| PUIG | reactions | no | no | no |
| PWR | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| RACE | reactions | no | no | no |
| RDW | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| RSP | reactions | no | no | no |
| SEDG | reactions | yes | no | no |
| SEI | reactions | yes | no | no |
| SENSO | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHOP | reactions | yes | no | no |
| SITM | reactions | yes | no | no |
| SLS | reactions | yes | no | no |
| SNOW | reactions | yes | no | no |
| SSMR | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEP | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TFCO | reactions | no | no | no |
| TOR | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TUB | reactions | no | no | no |
| UCB | reactions | no | no | no |
| UEC | reactions | yes | no | no |
| VECO | reactions | no | no | no |
| VOYG | reactions | no | no | no |
| VSAT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| VU | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WTC | reactions | no | no | no |
| WULF | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| ZIM | reactions | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RBLX | reminders | yes | no | no |
| RKT | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| FUTU | screen | yes | no | yes |
| HLF | screen | yes | no | yes |
| VERA | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

