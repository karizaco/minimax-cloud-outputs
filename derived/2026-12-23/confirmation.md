# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2027-01-02 · **Covers:** 159 distinct name(s) across 5 routines; 754 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 39 |
| `reminders` | the 06:00 earnings-reminder watchlist | 18 |
| `reactions` | the 08:00 earnings-reaction scanner | 85 |
| `master board` | the 200-name screen output the tiers are cut from | 754 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 15 — ALM, ALOY, CODI, CRML, FEIM, GLSI, HUBG, MDXG, MP, NB |
| screen & options_flow | 6 — ANT, MP, MSTR, NVDA, USAR, UUUU |
| options_flow & reactions | 6 — ANT, CRML, MP, SPCX, USAR, UUUU |
| screen & reactions | 5 — ANT, DHT, MP, USAR, UUUU |
| gap_brief & options_flow | 5 — CRML, MP, ONDS, USAR, UUUU |
| options_flow & reminders | 5 — AAPL, AMZN, GLD, IWM, NVDA |
| screen & gap_brief | 3 — MP, USAR, UUUU |
| screen & reminders | 1 — NVDA |
| gap_brief & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 3 |
| 3 | 3 |
| 2 | 19 |
| 1 | 134 |

**25 of 159 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| MP | screen, gap_brief, options_flow, reactions | yes | no | yes |
| USAR | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| UUUU | screen, gap_brief, options_flow, reactions | yes | yes | yes |
| ANT | screen, options_flow, reactions | yes | no | yes |
| CRML | gap_brief, options_flow, reactions | yes | no | no |
| NVDA | screen, options_flow, reminders | yes | no | yes |
| AAPL | options_flow, reminders | yes | no | no |
| ALM | gap_brief, reactions | yes | no | no |
| ALOY | gap_brief, reactions | no | no | no |
| AMZN | options_flow, reminders | yes | no | no |
| CODI | gap_brief, reactions | no | no | no |
| DHT | screen, reactions | yes | no | yes |
| FEIM | gap_brief, reactions | yes | no | no |
| GLD | options_flow, reminders | no | no | no |
| GLSI | gap_brief, reactions | no | no | no |
| HUBG | gap_brief, reactions | no | no | no |
| IWM | options_flow, reminders | no | no | no |
| MDXG | gap_brief, reactions | yes | no | no |
| MSTR | screen, options_flow | yes | no | yes |
| NB | gap_brief, reactions | no | no | no |
| NUAI | gap_brief, reactions | yes | no | no |
| ONDS | gap_brief, options_flow | yes | no | no |
| SA | gap_brief, reactions | yes | no | no |
| SPCX | options_flow, reactions | yes | no | no |
| ZJYL | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AGEN | gap_brief | no | no | no |
| ASTS | gap_brief | yes | no | no |
| BGIN | gap_brief | yes | no | no |
| CMRC | gap_brief | no | no | no |
| DDC | gap_brief | no | no | no |
| EMAT | gap_brief | yes | no | no |
| EVGO | gap_brief | no | no | no |
| GFUZ | gap_brief | yes | no | no |
| HCAI | gap_brief | no | no | no |
| HIHO | gap_brief | no | no | no |
| HTCR | gap_brief | no | no | no |
| HUBC | gap_brief | no | no | no |
| IMAX | gap_brief | yes | no | no |
| JDZG | gap_brief | no | no | no |
| KNTK | gap_brief | no | no | no |
| MNOV | gap_brief | no | no | no |
| OMSW | gap_brief | no | no | no |
| RBLX | gap_brief | yes | no | no |
| RETO | gap_brief | no | no | no |
| ROCK | gap_brief | no | no | no |
| RUBI | gap_brief | no | no | no |
| WH | gap_brief | no | no | no |
| XE | gap_brief | yes | no | no |
| **CALL** | options_flow | no | no | no |
| AMC | options_flow | yes | no | no |
| APLD | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CRWV | options_flow | yes | no | no |
| CSCO | options_flow | yes | no | no |
| DJT | options_flow | no | no | no |
| DNN | options_flow | no | no | no |
| EOSE | options_flow | yes | no | no |
| HL | options_flow | yes | no | no |
| INTC | options_flow | yes | no | no |
| KEEL | options_flow | no | no | no |
| KOS | options_flow | no | no | no |
| LAC | options_flow | no | no | no |
| LAES | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SNDK | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| UAMY | options_flow | no | no | no |
| WULF | options_flow | yes | no | no |
| XRX | options_flow | no | no | no |
| AAL | reactions | yes | no | no |
| ADI | reactions | yes | no | no |
| ALO | reactions | no | no | no |
| AMR | reactions | yes | no | no |
| AMRZ | reactions | yes | no | no |
| APCS | reactions | no | no | no |
| BAPI | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BEYOND | reactions | no | no | no |
| BFG | reactions | no | no | no |
| BKDP | reactions | no | no | no |
| BRE | reactions | no | no | no |
| CBPE | reactions | no | no | no |
| CHG | reactions | no | no | no |
| COMSYN | reactions | no | no | no |
| CRK | reactions | no | no | no |
| DEZ | reactions | no | no | no |
| DRTS | reactions | no | no | no |
| ECO | reactions | yes | no | no |
| EGL | reactions | no | no | no |
| ENDUR | reactions | no | no | no |
| ENO | reactions | no | no | no |
| ENR | reactions | no | no | no |
| ENRGY | reactions | no | no | no |
| ERA | reactions | no | no | no |
| EXE | reactions | yes | no | no |
| FCG | reactions | no | no | no |
| FIGR | reactions | yes | no | no |
| FRO | reactions | no | no | no |
| GENB | reactions | no | no | no |
| GLF | reactions | no | no | no |
| HOME | reactions | no | no | no |
| HUBTOWN | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| INSW | reactions | yes | no | no |
| KBR | reactions | no | no | no |
| KOD | reactions | yes | no | no |
| MDV | reactions | no | no | no |
| METK | reactions | no | no | no |
| MOH | reactions | no | no | no |
| MRB | reactions | no | no | no |
| MTZ | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NCLH | reactions | yes | no | no |
| NGS | reactions | no | no | no |
| NWG | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| PASURA | reactions | no | no | no |
| PCELL | reactions | no | no | no |
| PSQL | reactions | no | no | no |
| RCL | reactions | no | no | no |
| REACH | reactions | no | no | no |
| RF | reactions | yes | no | no |
| RHIM | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SRL | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TECK | reactions | yes | no | no |
| TKA | reactions | no | no | no |
| TXT | reactions | no | no | no |
| UTI | reactions | yes | no | no |
| VERA | reactions | yes | no | no |
| VIR | reactions | no | no | no |
| VISC | reactions | no | no | no |
| VUL | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| GOOGL | reminders | yes | no | no |
| HEI | reminders | no | no | no |
| MSFT | reminders | yes | no | no |
| NTRA | reminders | no | no | no |
| TEVA | reminders | no | no | no |
| TLT | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| ASST | screen | yes | yes | yes |
| BAND | screen | yes | no | yes |
| FLO | screen | yes | yes | yes |
| PEPG | screen | yes | no | yes |
| VSNT | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

