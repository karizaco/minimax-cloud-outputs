# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-29 · **Covers:** 190 distinct name(s) across 5 routines; 799 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 43 |
| `options_flow` | the 16:35 unusual-options-flow screen | 45 |
| `reminders` | the 06:00 earnings-reminder watchlist | 7 |
| `reactions` | the 08:00 earnings-reaction scanner | 100 |
| `master board` | the 200-name screen output the tiers are cut from | 799 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 10 — BHF, BMY, CRMD, FISN, INVX, KODK, LNC, ORKA, PSQL, VNDA |
| options_flow & reactions | 4 — ANT, BMY, HBAN, ORCL |
| screen & reactions | 2 — IQMX, LSCC |
| gap_brief & options_flow | 1 — BMY |
| options_flow & reminders | 1 — ORCL |
| reminders & reactions | 1 — ORCL |
| screen & gap_brief | 0 |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 2 |
| 2 | 13 |
| 1 | 175 |

**15 of 190 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| BMY | gap_brief, options_flow, reactions | yes | no | no |
| ORCL | options_flow, reminders, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| BHF | gap_brief, reactions | yes | no | no |
| CRMD | gap_brief, reactions | yes | no | no |
| FISN | gap_brief, reactions | yes | no | no |
| HBAN | options_flow, reactions | yes | no | no |
| INVX | gap_brief, reactions | no | no | no |
| IQMX | screen, reactions | yes | no | yes |
| KODK | gap_brief, reactions | yes | no | no |
| LNC | gap_brief, reactions | yes | no | no |
| LSCC | screen, reactions | yes | yes | yes |
| ORKA | gap_brief, reactions | yes | no | no |
| PSQL | gap_brief, reactions | yes | no | no |
| VNDA | gap_brief, reactions | no | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ACM | gap_brief | no | no | no |
| ANNX | gap_brief | yes | no | no |
| ASTE | gap_brief | no | no | no |
| AVAV | gap_brief | yes | no | no |
| BOLT | gap_brief | no | no | no |
| CABA | gap_brief | no | no | no |
| CCSI | gap_brief | no | no | no |
| CRIS | gap_brief | no | no | no |
| DNTH | gap_brief | yes | no | no |
| ECX | gap_brief | yes | no | no |
| FBLG | gap_brief | no | no | no |
| FTW | gap_brief | no | no | no |
| GNLN | gap_brief | no | no | no |
| HCAC | gap_brief | no | no | no |
| HVT.A | gap_brief | yes | no | no |
| ICU | gap_brief | no | no | no |
| LIND | gap_brief | no | no | no |
| MBX | gap_brief | yes | no | no |
| MOD | gap_brief | yes | no | no |
| MSAI | gap_brief | no | no | no |
| NACB | gap_brief | no | no | no |
| NAVN | gap_brief | yes | no | no |
| NIVF | gap_brief | no | no | no |
| PERI | gap_brief | yes | no | no |
| RGCO | gap_brief | no | no | no |
| RXST | gap_brief | yes | no | no |
| SSII | gap_brief | no | no | no |
| TAP.A | gap_brief | no | no | no |
| TROO | gap_brief | no | no | no |
| TROX | gap_brief | no | no | no |
| VKTX | gap_brief | yes | no | no |
| YMAT | gap_brief | no | no | no |
| YSXT | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| **PUT** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| ACHR | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| AVGO | options_flow | yes | no | no |
| CDE | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| CMG | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KEEL | options_flow | no | no | no |
| LAES | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PCG | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SKYD | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| TSLA | options_flow | yes | no | no |
| USAR | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| WULF | options_flow | yes | no | no |
| ACHC | reactions | no | no | no |
| AFRM | reactions | yes | no | no |
| AKTR | reactions | no | no | no |
| AMP | reactions | no | no | no |
| ARG | reactions | no | no | no |
| ARHS | reactions | yes | no | no |
| AUGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| BA | reactions | yes | no | no |
| BME | reactions | no | no | no |
| BMN | reactions | no | no | no |
| CENER | reactions | no | no | no |
| CLAV | reactions | no | no | no |
| CNQ | reactions | yes | no | no |
| CNT | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| CTY | reactions | no | no | no |
| DFENS | reactions | no | no | no |
| DOCS | reactions | no | no | no |
| DYVOX | reactions | no | no | no |
| ESLT | reactions | no | no | no |
| EYDAP | reactions | no | no | no |
| FCG | reactions | no | no | no |
| FRAS | reactions | no | no | no |
| FRO | reactions | no | no | no |
| GE | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GIL | reactions | yes | no | no |
| GPP | reactions | no | no | no |
| GXI | reactions | no | no | no |
| HAFN | reactions | no | no | no |
| HEM | reactions | no | no | no |
| HROW | reactions | yes | no | no |
| IMNM | reactions | no | no | no |
| IOND | reactions | no | no | no |
| IWS | reactions | no | no | no |
| KARD | reactions | no | no | no |
| LUVE | reactions | no | no | no |
| METC | reactions | no | no | no |
| METK | reactions | no | no | no |
| MGH | reactions | no | no | no |
| MGY | reactions | no | no | no |
| MRB | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| MSI | reactions | no | no | no |
| NASDAQ | reactions | no | no | no |
| NEST | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NSE | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| OPL | reactions | no | no | no |
| PBF | reactions | no | no | no |
| PBT | reactions | no | no | no |
| PEACE | reactions | no | no | no |
| PFG | reactions | yes | no | no |
| PHM | reactions | no | no | no |
| PPC | reactions | no | no | no |
| PRI | reactions | no | no | no |
| PRM | reactions | yes | no | no |
| PTRN | reactions | no | no | no |
| PUM | reactions | no | no | no |
| PXM | reactions | no | no | no |
| SCCO | reactions | no | no | no |
| SCL | reactions | no | no | no |
| SEI | reactions | yes | no | no |
| SENS | reactions | yes | no | no |
| SENSO | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SNLK | reactions | no | no | no |
| SRL | reactions | no | no | no |
| SVV | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TGTX | reactions | no | no | no |
| THL | reactions | no | no | no |
| TITC | reactions | no | no | no |
| TK | reactions | no | no | no |
| TRMD | reactions | no | no | no |
| TTAM | reactions | no | no | no |
| VCEL | reactions | no | no | no |
| VIR | reactions | no | no | no |
| VUL | reactions | no | no | no |
| XPRO | reactions | no | no | no |
| YSN | reactions | no | no | no |
| ZEG | reactions | no | no | no |
| ABVX.PA | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| NYSE | reminders | no | no | no |
| UI | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| ARQT | screen | yes | no | yes |
| BBNX | screen | yes | no | yes |
| CAL | screen | yes | no | yes |
| JBLU | screen | yes | no | yes |
| SEZL | screen | yes | no | yes |
| SFIX | screen | yes | no | yes |
| SHOP | screen | yes | yes | yes |
| TRLN | screen | yes | no | yes |
| ULCC | screen | yes | no | yes |
| VSEC | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

