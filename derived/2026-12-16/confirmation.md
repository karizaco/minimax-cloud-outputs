# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-31 · **Covers:** 214 distinct name(s) across 5 routines; 809 on the 200-name master board · read-only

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
| `reminders` | the 06:00 earnings-reminder watchlist | 8 |
| `reactions` | the 08:00 earnings-reaction scanner | 140 |
| `master board` | the 200-name screen output the tiers are cut from | 809 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 14 — ABSI, AG, ALKS, ALMR, ANNX, EXK, GRAL, GYRE, HAFN, JBL |
| options_flow & reactions | 8 — AMD, ANNX, ANT, AVGO, EXK, LAES, MU, NVDA |
| screen & reactions | 7 — FSLY, INFQ, LMND, NUAI, QNT, RBRK, WOLF |
| gap_brief & options_flow | 3 — ANNX, EXK, LAES |
| reminders & reactions | 2 — JBL, NYSE |
| screen & options_flow | 1 — ORCL |
| gap_brief & reminders | 1 — JBL |
| screen & gap_brief | 0 |
| screen & reminders | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 4 |
| 2 | 24 |
| 1 | 186 |

**28 of 214 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ANNX | gap_brief, options_flow, reactions | no | no | no |
| EXK | gap_brief, options_flow, reactions | yes | no | no |
| JBL | gap_brief, reminders, reactions | yes | no | no |
| LAES | gap_brief, options_flow, reactions | yes | no | no |
| ABSI | gap_brief, reactions | yes | no | no |
| AG | gap_brief, reactions | yes | no | no |
| ALKS | gap_brief, reactions | yes | no | no |
| ALMR | gap_brief, reactions | no | no | no |
| AMD | options_flow, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| FSLY | screen, reactions | yes | no | yes |
| GRAL | gap_brief, reactions | yes | no | no |
| GYRE | gap_brief, reactions | no | no | no |
| HAFN | gap_brief, reactions | no | no | no |
| INFQ | screen, reactions | yes | no | yes |
| LMND | screen, reactions | yes | yes | yes |
| MU | options_flow, reactions | yes | no | no |
| MXL | gap_brief, reactions | yes | no | no |
| NUAI | screen, reactions | yes | yes | yes |
| NVDA | options_flow, reactions | yes | no | no |
| NYSE | reminders, reactions | no | no | no |
| ORCL | screen, options_flow | yes | yes | yes |
| PRAX | gap_brief, reactions | yes | no | no |
| QNT | screen, reactions | yes | no | yes |
| RBRK | screen, reactions | yes | no | yes |
| WOLF | screen, reactions | yes | no | yes |
| XENE | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AOMC | gap_brief | no | no | no |
| AUUD | gap_brief | no | no | no |
| BGIN | gap_brief | no | no | no |
| COOT | gap_brief | no | no | no |
| CRTO | gap_brief | yes | no | no |
| CSTE | gap_brief | no | no | no |
| DCX | gap_brief | no | no | no |
| ECX | gap_brief | no | no | no |
| ELRY | gap_brief | no | no | no |
| EMAT | gap_brief | no | no | no |
| HCAI | gap_brief | no | no | no |
| ICHR | gap_brief | yes | no | no |
| INCY | gap_brief | no | no | no |
| LAR | gap_brief | yes | no | no |
| LIDR | gap_brief | no | no | no |
| LQDA | gap_brief | yes | no | no |
| NACB | gap_brief | no | no | no |
| NNBR | gap_brief | no | no | no |
| NXL | gap_brief | no | no | no |
| OLB | gap_brief | no | no | no |
| OLOX | gap_brief | no | no | no |
| ORKA | gap_brief | yes | no | no |
| PROK | gap_brief | no | no | no |
| SLBT | gap_brief | no | no | no |
| STTK | gap_brief | no | no | no |
| TMC | gap_brief | no | no | no |
| VABK | gap_brief | no | no | no |
| VCYT | gap_brief | yes | no | no |
| VRXA | gap_brief | no | no | no |
| WOR | gap_brief | yes | no | no |
| YDES | gap_brief | yes | no | no |
| YSXT | gap_brief | yes | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMC | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BMNR | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| HBAN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KEEL | options_flow | no | no | no |
| LYG | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| OWL | options_flow | yes | no | no |
| PBR | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RKLB | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SKYD | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| UBER | options_flow | yes | no | no |
| USAR | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| ABSO | reactions | no | no | no |
| ADI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| ALD | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMBA | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| ATM | reactions | no | no | no |
| ATS | reactions | no | no | no |
| AWX | reactions | no | no | no |
| BB | reactions | yes | no | no |
| BC | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| BNP | reactions | no | no | no |
| BRBY | reactions | no | no | no |
| BSE | reactions | no | no | no |
| CBO | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CDLR | reactions | no | no | no |
| CLS | reactions | yes | no | no |
| COLR | reactions | no | no | no |
| CRDO | reactions | yes | no | no |
| CRWV | reactions | yes | no | no |
| CVI | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DIS | reactions | yes | no | no |
| DVYSR | reactions | no | no | no |
| EFOR | reactions | no | no | no |
| EL | reactions | no | no | no |
| EOS | reactions | no | no | no |
| ETN | reactions | no | no | no |
| FFIV | reactions | yes | no | no |
| FILM | reactions | no | no | no |
| FLEX | reactions | yes | no | no |
| FLNG | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FRNM | reactions | yes | no | no |
| FRVIA | reactions | no | no | no |
| FRVO | reactions | yes | no | no |
| FTNT | reactions | yes | no | no |
| GEV | reactions | yes | no | no |
| GIL | reactions | no | no | no |
| GLW | reactions | yes | no | no |
| GMPL | reactions | no | no | no |
| GO | reactions | yes | no | no |
| GOOGM | reactions | no | no | no |
| HAS | reactions | no | no | no |
| HEM | reactions | no | no | no |
| HMS | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| IBKR | reactions | no | no | no |
| IFX | reactions | no | no | no |
| INTC | reactions | yes | no | no |
| IOVA | reactions | yes | no | no |
| IRDM | reactions | yes | no | no |
| KCC | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KMTS | reactions | no | no | no |
| KTY | reactions | no | no | no |
| LIFE | reactions | yes | no | no |
| LPTH | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| MDV | reactions | no | no | no |
| MIL | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| NAT | reactions | no | no | no |
| NEM | reactions | yes | no | no |
| NEXA | reactions | yes | no | no |
| NGS | reactions | no | no | no |
| NGVT | reactions | no | no | no |
| NTSK | reactions | yes | no | no |
| OMXCOP | reactions | no | no | no |
| PANW | reactions | yes | no | no |
| PENG | reactions | yes | no | no |
| PLT | reactions | no | no | no |
| PTSP | reactions | no | no | no |
| PUM | reactions | no | no | no |
| PWR | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| RDWR | reactions | yes | no | no |
| RELY | reactions | yes | no | no |
| RRC | reactions | no | no | no |
| RSW | reactions | no | no | no |
| SANM | reactions | yes | no | no |
| SCL | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SNDK | reactions | yes | no | no |
| SOI | reactions | no | no | no |
| SSE | reactions | no | no | no |
| STEAV | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TKMS | reactions | no | no | no |
| TRA | reactions | no | no | no |
| TRLV | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TWST | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UNH | reactions | no | no | no |
| UUUU | reactions | yes | no | no |
| VEA | reactions | no | no | no |
| VIA | reactions | yes | no | no |
| VWS | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WPP | reactions | no | no | no |
| WULF | reactions | yes | no | no |
| WYFI | reactions | yes | no | no |
| HEI | reminders | no | no | no |
| LEN | reminders | yes | no | no |
| NTRA | reminders | yes | no | no |
| PGR | reminders | no | no | no |
| UI | reminders | yes | no | no |
| ZS | reminders | yes | no | no |
| ABVX | screen | yes | no | yes |
| NET | screen | yes | no | yes |
| RGTI | screen | yes | no | yes |
| RLAY | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

