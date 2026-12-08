# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 206 distinct name(s) across 5 routines; 1179 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 44 |
| `options_flow` | the 16:35 unusual-options-flow screen | 43 |
| `reminders` | the 06:00 earnings-reminder watchlist | 14 |
| `reactions` | the 08:00 earnings-reaction scanner | 112 |
| `master board` | the 200-name screen output the tiers are cut from | 1179 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 7 — AAOI, BRBR, GLBE, PRMB, SVRA, TJX, TTWO |
| options_flow & reactions | 3 — FCX, MU, NVDA |
| screen & options_flow | 2 — SLS, SNAP |
| screen & reactions | 2 — ALAB, BRBR |
| reminders & reactions | 2 — LOW, TJX |
| screen & gap_brief | 1 — BRBR |
| screen & reminders | 1 — VIK |
| gap_brief & options_flow | 1 — STLA |
| gap_brief & reminders | 1 — TJX |
| options_flow & reminders | 1 — MDLN |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 2 |
| 2 | 15 |
| 1 | 189 |

**17 of 206 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| BRBR | screen, gap_brief, reactions | yes | yes | yes |
| TJX | gap_brief, reminders, reactions | yes | no | no |
| AAOI | gap_brief, reactions | yes | no | no |
| ALAB | screen, reactions | yes | yes | yes |
| FCX | options_flow, reactions | yes | no | no |
| GLBE | gap_brief, reactions | no | no | no |
| LOW | reminders, reactions | yes | no | no |
| MDLN | options_flow, reminders | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| PRMB | gap_brief, reactions | yes | no | no |
| SLS | screen, options_flow | yes | yes | yes |
| SNAP | screen, options_flow | yes | no | yes |
| STLA | gap_brief, options_flow | yes | no | no |
| SVRA | gap_brief, reactions | yes | no | no |
| TTWO | gap_brief, reactions | yes | no | no |
| VIK | screen, reminders | yes | no | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| APUS | gap_brief | no | no | no |
| ARDT | gap_brief | yes | no | no |
| AZI | gap_brief | no | no | no |
| BKHA | gap_brief | no | no | no |
| BYAH | gap_brief | no | no | no |
| CGON | gap_brief | yes | no | no |
| CLRO | gap_brief | no | no | no |
| CUE | gap_brief | no | no | no |
| DCM | gap_brief | no | no | no |
| FEAM | gap_brief | no | no | no |
| FGL | gap_brief | no | no | no |
| GDHG | gap_brief | no | no | no |
| GMM | gap_brief | no | no | no |
| GP | gap_brief | no | no | no |
| HIHO | gap_brief | no | no | no |
| HY | gap_brief | no | no | no |
| IAUX | gap_brief | no | no | no |
| ICCM | gap_brief | no | no | no |
| IIIV | gap_brief | yes | no | no |
| INLF | gap_brief | no | no | no |
| IRIX | gap_brief | no | no | no |
| LICN | gap_brief | no | no | no |
| LSF | gap_brief | no | no | no |
| NCPL | gap_brief | no | no | no |
| PARA | gap_brief | no | no | no |
| REA | gap_brief | no | no | no |
| RYDE | gap_brief | no | no | no |
| SDEV | gap_brief | no | no | no |
| SEZL | gap_brief | yes | no | no |
| SKIL | gap_brief | no | no | no |
| SMTK | gap_brief | no | no | no |
| SPWR | gap_brief | yes | no | no |
| YFOR | gap_brief | no | no | no |
| ZBAO | gap_brief | no | no | no |
| ZIM | gap_brief | no | no | no |
| ZNB | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| **PUT** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AMD | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BTG | options_flow | yes | no | no |
| CDE | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| DNN | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| HBAN | options_flow | yes | no | no |
| HL | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KEEL | options_flow | yes | no | no |
| LYG | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RXRX | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| WMT | options_flow | yes | no | no |
| AC | reactions | no | no | no |
| AEM | reactions | no | no | no |
| AG | reactions | yes | no | no |
| ALO | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMBQ | reactions | no | no | no |
| ANET | reactions | yes | no | no |
| ANGX | reactions | no | no | no |
| ANTO | reactions | no | no | no |
| ASM | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BALAXI | reactions | no | no | no |
| BB | reactions | yes | no | no |
| BELFB | reactions | no | no | no |
| BLSH | reactions | yes | no | no |
| BORR | reactions | yes | no | no |
| BSP | reactions | yes | no | no |
| CAPR | reactions | yes | no | no |
| CHRN | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| CTEC | reactions | no | no | no |
| DAD | reactions | no | no | no |
| DB | reactions | no | no | no |
| DDS | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| FIX | reactions | yes | no | no |
| FLUT | reactions | yes | no | no |
| FLY | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FUN | reactions | yes | no | no |
| GAU | reactions | no | no | no |
| GENB | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| HEM | reactions | no | no | no |
| HOC | reactions | no | no | no |
| HYMC | reactions | no | no | no |
| IE | reactions | no | no | no |
| IFT | reactions | no | no | no |
| INFQ | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| JTS | reactions | no | no | no |
| KEOC | reactions | no | no | no |
| KESARPE | reactions | no | no | no |
| KGH | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| LLC | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LSE | reactions | no | no | no |
| MEDEZE | reactions | no | no | no |
| MRB | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NKE | reactions | yes | no | no |
| NOD | reactions | no | no | no |
| NXL | reactions | no | no | no |
| NXT | reactions | yes | no | no |
| NZIA | reactions | no | no | no |
| OBM | reactions | no | no | no |
| OMPOWER | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| PEN | reactions | yes | no | no |
| PEPG | reactions | no | no | no |
| PLANB | reactions | no | no | no |
| PRX | reactions | no | no | no |
| QBTS | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| SA | reactions | yes | no | no |
| SCCO | reactions | no | no | no |
| SECZ | reactions | no | no | no |
| SENSO | reactions | no | no | no |
| SEYE | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHLS | reactions | yes | no | no |
| SILEX | reactions | no | no | no |
| SMMT | reactions | yes | no | no |
| SMOP | reactions | no | no | no |
| SNDK | reactions | yes | no | no |
| SOI | reactions | no | no | no |
| SOLA | reactions | no | no | no |
| SPG | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEA | reactions | no | no | no |
| THL | reactions | no | no | no |
| TNDM | reactions | yes | no | no |
| TPRO | reactions | no | no | no |
| TRMD | reactions | no | no | no |
| USAS | reactions | no | no | no |
| VHP | reactions | no | no | no |
| VU | reactions | no | no | no |
| WAF | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| XPLRA | reactions | no | no | no |
| XTB | reactions | no | no | no |
| AU | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| MSTR | reminders | yes | no | no |
| NTRA | reminders | yes | no | no |
| PANW | reminders | yes | no | no |
| TEVA | reminders | no | no | no |
| TGT | reminders | yes | no | no |
| TRI | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ARM | screen | yes | no | yes |
| ENR | screen | yes | no | yes |
| LUMN | screen | yes | no | yes |
| RARE | screen | yes | no | yes |
| RYTM | screen | yes | yes | yes |
| SHAZ | screen | yes | no | yes |
| YALA | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

