# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-27 · **Covers:** 178 distinct name(s) across 5 routines; 659 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 40 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 6 |
| `reactions` | the 08:00 earnings-reaction scanner | 100 |
| `master board` | the 200-name screen output the tiers are cut from | 659 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 7 — ABSI, KMTS, KOD, LSCC, ORCL, PYXS, SMHI |
| options_flow & reactions | 6 — AVGO, MU, ORCL, SNDK, TSLA, WULF |
| screen & reactions | 2 — RPD, XE |
| reminders & reactions | 2 — HEI, NYSE |
| screen & gap_brief | 1 — KODK |
| gap_brief & options_flow | 1 — ORCL |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 1 |
| 2 | 16 |
| 1 | 161 |

**17 of 178 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ORCL | gap_brief, options_flow, reactions | yes | no | no |
| ABSI | gap_brief, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| HEI | reminders, reactions | no | no | no |
| KMTS | gap_brief, reactions | yes | no | no |
| KOD | gap_brief, reactions | yes | no | no |
| KODK | screen, gap_brief | yes | no | yes |
| LSCC | gap_brief, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NYSE | reminders, reactions | no | no | no |
| PYXS | gap_brief, reactions | no | no | no |
| RPD | screen, reactions | yes | no | yes |
| SMHI | gap_brief, reactions | no | no | no |
| SNDK | options_flow, reactions | yes | no | no |
| TSLA | options_flow, reactions | yes | no | no |
| WULF | options_flow, reactions | yes | no | no |
| XE | screen, reactions | yes | no | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AAME | gap_brief | no | no | no |
| AIB | gap_brief | no | no | no |
| ATPC | gap_brief | no | no | no |
| AUUD | gap_brief | no | no | no |
| CDT | gap_brief | no | no | no |
| CNET | gap_brief | no | no | no |
| CNEY | gap_brief | no | no | no |
| DCX | gap_brief | no | no | no |
| DGNX | gap_brief | no | no | no |
| DUO | gap_brief | no | no | no |
| EPSM | gap_brief | no | no | no |
| FBGL | gap_brief | no | no | no |
| GMEX | gap_brief | no | no | no |
| GNSS | gap_brief | no | no | no |
| INAB | gap_brief | no | no | no |
| JL | gap_brief | no | no | no |
| KAPA | gap_brief | no | no | no |
| NIVF | gap_brief | no | no | no |
| PLAY | gap_brief | no | no | no |
| PMAX | gap_brief | no | no | no |
| PPCB | gap_brief | no | no | no |
| REBN | gap_brief | no | no | no |
| SCNX | gap_brief | no | no | no |
| SHOP | gap_brief | yes | no | no |
| SPRC | gap_brief | no | no | no |
| SPWH | gap_brief | no | no | no |
| SXTC | gap_brief | no | no | no |
| TTRX | gap_brief | no | no | no |
| UK | gap_brief | no | no | no |
| YAAS | gap_brief | no | no | no |
| YSXT | gap_brief | no | no | no |
| ZSTK | gap_brief | no | no | no |
| **MIXED** | options_flow | no | no | no |
| **PUT** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| ANT | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBAI | options_flow | no | no | no |
| BBD | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HBAN | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MSFT | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PCG | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| PRM | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| USAR | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| AARNAV | reactions | no | no | no |
| ABVX | reactions | yes | no | no |
| ACX | reactions | no | no | no |
| ADEN | reactions | no | no | no |
| AGLT | reactions | no | no | no |
| AGXI | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMD | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| ARIS | reactions | no | no | no |
| ATM | reactions | no | no | no |
| AUGO | reactions | yes | no | no |
| AUTO | reactions | no | no | no |
| AWX | reactions | no | no | no |
| BEYOND | reactions | no | no | no |
| CMCSA | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| DFENS | reactions | no | no | no |
| EQX | reactions | yes | no | no |
| EROC | reactions | no | no | no |
| FILM | reactions | no | no | no |
| FLS | reactions | no | no | no |
| GXI | reactions | no | no | no |
| HL | reactions | yes | no | no |
| HOLN | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| IAG | reactions | no | no | no |
| IAM | reactions | no | no | no |
| ING | reactions | no | no | no |
| KGC | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KOMPL | reactions | no | no | no |
| LBRT | reactions | yes | no | no |
| LLOY | reactions | no | no | no |
| LTMH | reactions | no | no | no |
| MAQ | reactions | no | no | no |
| MBC | reactions | no | no | no |
| MBK | reactions | no | no | no |
| MFT | reactions | no | no | no |
| MRB | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NSE | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| OCUL | reactions | yes | no | no |
| OMXSTO | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PEACE | reactions | no | no | no |
| PGHN | reactions | no | no | no |
| PINS | reactions | yes | no | no |
| PKO | reactions | no | no | no |
| PURR | reactions | yes | no | no |
| QXO | reactions | yes | no | no |
| RAND | reactions | no | no | no |
| RBRK | reactions | yes | no | no |
| RCL | reactions | no | no | no |
| RDW | reactions | yes | no | no |
| REG | reactions | no | no | no |
| RHM | reactions | no | no | no |
| ROAD | reactions | yes | no | no |
| SAFE | reactions | no | no | no |
| SAGE | reactions | no | no | no |
| SECARE | reactions | no | no | no |
| SENSO | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SOI | reactions | no | no | no |
| SRPT | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSRM | reactions | no | no | no |
| STNE | reactions | no | no | no |
| SUS | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TECK | reactions | no | no | no |
| TTE | reactions | no | no | no |
| ULCC | reactions | yes | no | no |
| UNI | reactions | no | no | no |
| VACN | reactions | no | no | no |
| VCT | reactions | no | no | no |
| VIK | reactions | no | no | no |
| VOLO | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WELL | reactions | no | no | no |
| NDSN | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| UI | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| CTRI | screen | yes | no | yes |
| DMRA | screen | yes | no | yes |
| IQMX | screen | yes | no | yes |
| IRD | screen | yes | no | yes |
| LAES | screen | yes | yes | yes |
| LQDA | screen | yes | yes | yes |
| ORKA | screen | yes | yes | yes |
| PRCT | screen | yes | no | yes |
| VCYT | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

