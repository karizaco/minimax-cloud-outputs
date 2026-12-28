# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-28 · **Covers:** 158 distinct name(s) across 5 routines; 707 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 38 |
| `options_flow` | the 16:35 unusual-options-flow screen | 35 |
| `reminders` | the 06:00 earnings-reminder watchlist | 11 |
| `reactions` | the 08:00 earnings-reaction scanner | 81 |
| `master board` | the 200-name screen output the tiers are cut from | 707 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 8 — ASST, CMRC, CRML, MP, USAR, UUUU, WYFI, XIFR |
| screen & reactions | 5 — ABVX, ALM, ALOY, SHAZ, UUUU |
| options_flow & reactions | 5 — BMNR, CMRC, MP, UUUU, XIFR |
| gap_brief & options_flow | 4 — CMRC, MP, UUUU, XIFR |
| screen & options_flow | 2 — CRWV, UUUU |
| screen & gap_brief | 1 — UUUU |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 1 |
| 3 | 3 |
| 2 | 10 |
| 1 | 144 |

**14 of 158 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| UUUU | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| CMRC | gap_brief, options_flow, reactions | no | no | no |
| MP | gap_brief, options_flow, reactions | yes | no | no |
| XIFR | gap_brief, options_flow, reactions | yes | no | no |
| ABVX | screen, reactions | yes | no | yes |
| ALM | screen, reactions | yes | yes | yes |
| ALOY | screen, reactions | yes | no | yes |
| ASST | gap_brief, reactions | yes | no | no |
| BMNR | options_flow, reactions | yes | no | no |
| CRML | gap_brief, reactions | yes | no | no |
| CRWV | screen, options_flow | yes | no | yes |
| SHAZ | screen, reactions | yes | yes | yes |
| USAR | gap_brief, reactions | yes | no | no |
| WYFI | gap_brief, reactions | no | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AEI | gap_brief | no | no | no |
| AMOD | gap_brief | yes | no | no |
| BLIN | gap_brief | no | no | no |
| CJMB | gap_brief | no | no | no |
| CLRB | gap_brief | no | no | no |
| CSAI | gap_brief | no | no | no |
| EHGO | gap_brief | no | no | no |
| EHTH | gap_brief | no | no | no |
| FBLG | gap_brief | no | no | no |
| FEMY | gap_brief | no | no | no |
| FLO | gap_brief | yes | no | no |
| GPUS | gap_brief | no | no | no |
| HCAC | gap_brief | no | no | no |
| HCAI | gap_brief | no | no | no |
| INTS | gap_brief | no | no | no |
| JDZG | gap_brief | no | no | no |
| JUNS | gap_brief | no | no | no |
| MIRA | gap_brief | no | no | no |
| NIVF | gap_brief | no | no | no |
| OMSW | gap_brief | no | no | no |
| PTIV | gap_brief | yes | no | no |
| RETO | gap_brief | no | no | no |
| RGP | gap_brief | no | no | no |
| RIME | gap_brief | no | no | no |
| SXTC | gap_brief | no | no | no |
| TAOP | gap_brief | no | no | no |
| TEAD | gap_brief | no | no | no |
| VNTG | gap_brief | no | no | no |
| WHLR | gap_brief | no | no | no |
| XAIR | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| ANT | options_flow | yes | no | no |
| BBAI | options_flow | no | no | no |
| CIFR | options_flow | yes | no | no |
| DJT | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| HOOD | options_flow | yes | no | no |
| INTC | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LAES | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| PCG | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SNDK | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| WMT | options_flow | yes | no | no |
| WULF | options_flow | yes | no | no |
| XRX | options_flow | no | no | no |
| ABCL | reactions | no | no | no |
| AEM | reactions | no | no | no |
| AEVS | reactions | no | no | no |
| AGLT | reactions | yes | no | no |
| AKTR | reactions | no | no | no |
| AMPX | reactions | yes | no | no |
| APCS | reactions | no | no | no |
| ASAN | reactions | no | no | no |
| ATT | reactions | no | no | no |
| AWX | reactions | no | no | no |
| BAPI | reactions | no | no | no |
| BEYOND | reactions | no | no | no |
| BFG | reactions | no | no | no |
| BFLY | reactions | no | no | no |
| BKDP | reactions | no | no | no |
| BLK | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| BMA | reactions | no | no | no |
| BRVE | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| BTRW | reactions | no | no | no |
| CBPE | reactions | no | no | no |
| CHG | reactions | no | no | no |
| CHKP | reactions | no | no | no |
| CMCX | reactions | no | no | no |
| CRAZY | reactions | no | no | no |
| EA | reactions | no | no | no |
| ELPE | reactions | no | no | no |
| ENDUR | reactions | no | no | no |
| ENEA | reactions | no | no | no |
| ENO | reactions | no | no | no |
| ENR | reactions | no | no | no |
| EOS | reactions | no | no | no |
| FMG | reactions | no | no | no |
| GDYN | reactions | no | no | no |
| GFUZ | reactions | no | no | no |
| HUBG | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| IAM | reactions | no | no | no |
| IMB | reactions | no | no | no |
| KBR | reactions | no | no | no |
| MOH | reactions | yes | no | no |
| MRB | reactions | no | no | no |
| NEM | reactions | no | no | no |
| NWG | reactions | no | no | no |
| OBM | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ORCL | reactions | yes | no | no |
| PSQL | reactions | no | no | no |
| REACH | reactions | no | no | no |
| RF | reactions | no | no | no |
| RHM | reactions | no | no | no |
| RLMD | reactions | no | no | no |
| ROB | reactions | no | no | no |
| RVMD | reactions | yes | no | no |
| SA | reactions | yes | no | no |
| SER | reactions | yes | no | no |
| SIBN | reactions | no | no | no |
| SOI | reactions | no | no | no |
| SRL | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TECK | reactions | no | no | no |
| UAMY | reactions | no | no | no |
| VISC | reactions | no | no | no |
| XETR | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| NYSE | reminders | no | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| BHF | screen | yes | no | yes |
| BRUN | screen | yes | no | yes |
| ERAS | screen | yes | yes | yes |
| HYMC | screen | yes | no | yes |
| MDXG | screen | yes | no | yes |
| NUAI | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

