# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 251 distinct name(s) across 5 routines; 1120 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 42 |
| `options_flow` | the 16:35 unusual-options-flow screen | 39 |
| `reminders` | the 06:00 earnings-reminder watchlist | 10 |
| `reactions` | the 08:00 earnings-reaction scanner | 183 |
| `master board` | the 200-name screen output the tiers are cut from | 1120 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 16 — AMD, AMZN, AVGO, IREN, MARA, MSFT, MU, NBIS, NVDA, ORCL |
| gap_brief & reactions | 13 — AAOI, AXTI, BJ, CAPR, ERAS, INTU, IREN, NTSK, NUAI, OKTA |
| screen & reactions | 6 — AMBA, NTSK, NUAI, OKTA, PANW, PURR |
| screen & gap_brief | 4 — NTSK, NUAI, OKTA, PANW |
| gap_brief & options_flow | 1 — IREN |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 5 |
| 2 | 25 |
| 1 | 221 |

**30 of 251 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| IREN | gap_brief, options_flow, reactions | yes | no | no |
| NTSK | screen, gap_brief, reactions | yes | yes | yes |
| NUAI | screen, gap_brief, reactions | yes | no | yes |
| OKTA | screen, gap_brief, reactions | yes | yes | yes |
| PANW | screen, gap_brief, reactions | yes | no | yes |
| AAOI | gap_brief, reactions | yes | no | no |
| AMBA | screen, reactions | yes | no | yes |
| AMD | options_flow, reactions | yes | no | no |
| AMZN | options_flow, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| AXTI | gap_brief, reactions | yes | no | no |
| BJ | gap_brief, reactions | no | no | no |
| CAPR | gap_brief, reactions | yes | no | no |
| ERAS | gap_brief, reactions | yes | no | no |
| INTU | gap_brief, reactions | yes | no | no |
| MARA | options_flow, reactions | yes | no | no |
| MSFT | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| ORCL | options_flow, reactions | yes | no | no |
| OUST | gap_brief, reactions | yes | no | no |
| PLTR | options_flow, reactions | yes | no | no |
| PURR | screen, reactions | yes | no | yes |
| SKYA | gap_brief, reactions | no | no | no |
| SNAP | options_flow, reactions | yes | no | no |
| SPCX | options_flow, reactions | yes | no | no |
| TSLA | options_flow, reactions | yes | no | no |
| WMT | options_flow, reactions | yes | no | no |
| WULF | options_flow, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AKAN | gap_brief | no | no | no |
| AMS | gap_brief | no | no | no |
| ANT | gap_brief | yes | no | no |
| BILL | gap_brief | yes | no | no |
| BKHA | gap_brief | no | no | no |
| BOX | gap_brief | no | no | no |
| BRBR | gap_brief | yes | no | no |
| BUUU | gap_brief | no | no | no |
| CD | gap_brief | no | no | no |
| CMTV | gap_brief | no | no | no |
| DGICB | gap_brief | no | no | no |
| ENHA | gap_brief | no | no | no |
| ESE | gap_brief | no | no | no |
| EVH | gap_brief | yes | no | no |
| FCHL | gap_brief | no | no | no |
| GMEX | gap_brief | no | no | no |
| GRSD | gap_brief | no | no | no |
| HTZ | gap_brief | no | no | no |
| MEDS | gap_brief | no | no | no |
| MOG.A | gap_brief | no | no | no |
| NGVC | gap_brief | no | no | no |
| NXAT | gap_brief | no | no | no |
| OSUR | gap_brief | no | no | no |
| PYPL | gap_brief | yes | no | no |
| RAYA | gap_brief | no | no | no |
| SLBT | gap_brief | no | no | no |
| SVRA | gap_brief | yes | no | no |
| TRON | gap_brief | no | no | no |
| VWAV | gap_brief | no | no | no |
| **PUT** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| APLD | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BMNR | options_flow | yes | no | no |
| CCC | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOG | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LYG | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SNDK | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TSM | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| AADX | reactions | no | no | no |
| ABCL | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AG | reactions | yes | no | no |
| AGLT | reactions | no | no | no |
| AIXA | reactions | no | no | no |
| ALOY | reactions | no | no | no |
| ALT | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| ASM | reactions | yes | no | no |
| ASML | reactions | no | no | no |
| ASX | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AVAV | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AYA | reactions | no | no | no |
| BE | reactions | yes | no | no |
| BETA | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| CAKE | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CDE | reactions | yes | no | no |
| CEG | reactions | no | no | no |
| CEVA | reactions | no | no | no |
| CGEO | reactions | no | no | no |
| CHRN | reactions | no | no | no |
| CIFR | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| COHR | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRI | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| CRWV | reactions | yes | no | no |
| CTEK | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DIG | reactions | no | no | no |
| ECHO | reactions | yes | no | no |
| EEFT | reactions | no | no | no |
| EGO | reactions | yes | no | no |
| ESTC | reactions | yes | no | no |
| ETN | reactions | no | no | no |
| EXK | reactions | yes | no | no |
| FCG | reactions | no | no | no |
| FIG | reactions | yes | no | no |
| FIVN | reactions | yes | no | no |
| FOUR | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| FTNT | reactions | no | no | no |
| GCT | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GNE | reactions | no | no | no |
| GOMX | reactions | no | no | no |
| HCA | reactions | no | no | no |
| HEM | reactions | no | no | no |
| HEX | reactions | no | no | no |
| HIMS | reactions | yes | no | no |
| HUBN | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| HYMC | reactions | no | no | no |
| IBKR | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| IFCN | reactions | no | no | no |
| INIO | reactions | yes | no | no |
| INTC | reactions | yes | no | no |
| JACK | reactions | no | no | no |
| JCI | reactions | no | no | no |
| KCE | reactions | no | no | no |
| KGX | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KLIC | reactions | yes | no | no |
| LITE | reactions | yes | no | no |
| LPTH | reactions | no | no | no |
| LQDT | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| MAAS | reactions | no | no | no |
| MASB | reactions | no | no | no |
| META | reactions | yes | no | no |
| MGI | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NEM | reactions | yes | no | no |
| NOKIA | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NTBK | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OAL | reactions | no | no | no |
| OMXHEX | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PGY | reactions | no | no | no |
| PKO | reactions | no | no | no |
| PPTA | reactions | no | no | no |
| PRIM | reactions | yes | no | no |
| PRN | reactions | no | no | no |
| PRY | reactions | no | no | no |
| PTRN | reactions | no | no | no |
| PWR | reactions | no | no | no |
| QBTS | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| RBRK | reactions | yes | no | no |
| REAL | reactions | yes | no | no |
| ROST | reactions | no | no | no |
| RVMD | reactions | no | no | no |
| SA | reactions | no | no | no |
| SCCO | reactions | no | no | no |
| SEL | reactions | no | no | no |
| SEZL | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SHOP | reactions | yes | no | no |
| SIVE | reactions | no | no | no |
| SMG | reactions | no | no | no |
| SNOW | reactions | no | no | no |
| SNPS | reactions | no | no | no |
| SOI | reactions | no | no | no |
| SPK | reactions | no | no | no |
| STGW | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SXI | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEA | reactions | no | no | no |
| TEM | reactions | yes | no | no |
| TH | reactions | no | no | no |
| TPRO | reactions | no | no | no |
| TWLO | reactions | yes | no | no |
| TXN | reactions | yes | no | no |
| UNH | reactions | yes | no | no |
| UPST | reactions | yes | no | no |
| USAR | reactions | yes | no | no |
| VIE | reactions | no | no | no |
| VK | reactions | no | no | no |
| VOR | reactions | yes | no | no |
| VOYG | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VVV | reactions | yes | no | no |
| WDC | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| YAASHVI | reactions | no | no | no |
| YUPI | reactions | no | no | no |
| ZAP | reactions | no | no | no |
| ZETA | reactions | yes | no | no |
| ZIP | reactions | no | no | no |
| ZM | reactions | no | no | no |
| ZS | reactions | yes | no | no |
| CVE | reminders | yes | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| MDLN | reminders | yes | no | no |
| NTRA | reminders | yes | no | no |
| TEVA | reminders | yes | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| DPC | screen | yes | no | yes |
| INSM | screen | yes | yes | yes |
| IVR | screen | yes | no | yes |
| P | screen | yes | no | yes |
| TU | screen | yes | no | yes |
| VRDN | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

