# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2027-01-02 · **Covers:** 215 distinct name(s) across 5 routines; 743 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 52 |
| `options_flow` | the 16:35 unusual-options-flow screen | 39 |
| `reminders` | the 06:00 earnings-reminder watchlist | 10 |
| `reactions` | the 08:00 earnings-reaction scanner | 131 |
| `master board` | the 200-name screen output the tiers are cut from | 743 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 15 — ACIU, ADBE, AGXI, ASST, BIRK, CIEN, COTY, FIG, GLUE, LAES |
| options_flow & reactions | 8 — ANT, AVGO, CIFR, CRWV, INTC, LAES, MSTR, MU |
| screen & reactions | 3 — CIFR, CLSK, MARA |
| reminders & reactions | 2 — CIEN, RVMD |
| screen & gap_brief | 1 — BTDR |
| screen & options_flow | 1 — CIFR |
| gap_brief & options_flow | 1 — LAES |
| gap_brief & reminders | 1 — CIEN |
| screen & reminders | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 23 |
| 1 | 189 |

**26 of 215 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| CIEN | gap_brief, reminders, reactions | yes | no | no |
| CIFR | screen, options_flow, reactions | yes | no | yes |
| LAES | gap_brief, options_flow, reactions | yes | no | no |
| ACIU | gap_brief, reactions | no | no | no |
| ADBE | gap_brief, reactions | yes | no | no |
| AGXI | gap_brief, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| ASST | gap_brief, reactions | yes | no | no |
| AVGO | options_flow, reactions | yes | no | no |
| BIRK | gap_brief, reactions | yes | no | no |
| BTDR | screen, gap_brief | yes | no | yes |
| CLSK | screen, reactions | yes | no | yes |
| COTY | gap_brief, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| FIG | gap_brief, reactions | yes | no | no |
| GLUE | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| MARA | screen, reactions | yes | no | yes |
| MEI | gap_brief, reactions | yes | no | no |
| MSTR | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| OXM | gap_brief, reactions | yes | no | no |
| ROMA | gap_brief, reactions | no | no | no |
| RVMD | reminders, reactions | no | no | no |
| SYM | gap_brief, reactions | yes | no | no |
| VNDA | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ACRV | gap_brief | no | no | no |
| APP | gap_brief | yes | no | no |
| CENN | gap_brief | no | no | no |
| CHTR | gap_brief | yes | no | no |
| CNCK | gap_brief | no | no | no |
| CNEY | gap_brief | no | no | no |
| CODX | gap_brief | no | no | no |
| DAKT | gap_brief | no | no | no |
| DMRA | gap_brief | no | no | no |
| ECX | gap_brief | yes | no | no |
| EMAT | gap_brief | no | no | no |
| ENTX | gap_brief | no | no | no |
| FAMI | gap_brief | no | no | no |
| FEIM | gap_brief | yes | no | no |
| FRNM | gap_brief | yes | no | no |
| FSLY | gap_brief | yes | no | no |
| FTNT | gap_brief | yes | no | no |
| HQ | gap_brief | no | no | no |
| ICCM | gap_brief | yes | no | no |
| LIFE | gap_brief | no | no | no |
| LOVE | gap_brief | no | no | no |
| LUMN | gap_brief | yes | no | no |
| LXEO | gap_brief | no | no | no |
| MATW | gap_brief | yes | no | no |
| MFI | gap_brief | no | no | no |
| MPLT | gap_brief | no | no | no |
| NMG | gap_brief | no | no | no |
| OLOX | gap_brief | no | no | no |
| REI | gap_brief | no | no | no |
| SAIL | gap_brief | yes | no | no |
| SARO | gap_brief | yes | no | no |
| SLBT | gap_brief | no | no | no |
| TOPP | gap_brief | no | no | no |
| TROO | gap_brief | no | no | no |
| VIP | gap_brief | no | no | no |
| VRA | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AMC | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| AUR | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LYG | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| ORCL | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PL | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SKYD | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| ABMKNO | reactions | no | no | no |
| ABSI | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AF | reactions | no | no | no |
| AGLT | reactions | yes | no | no |
| AKER | reactions | no | no | no |
| ALM | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMD | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AUGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AYA | reactions | yes | no | no |
| BFG | reactions | no | no | no |
| BLSH | reactions | yes | no | no |
| BMNR | reactions | yes | no | no |
| BYGGP | reactions | no | no | no |
| CAMT | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CHI | reactions | no | no | no |
| CHRN | reactions | no | no | no |
| COIN | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CPS | reactions | no | no | no |
| CSMI | reactions | no | no | no |
| DAE | reactions | no | no | no |
| DYN | reactions | yes | no | no |
| ELV | reactions | no | no | no |
| EROC | reactions | yes | no | no |
| EUR | reactions | no | no | no |
| EVD | reactions | no | no | no |
| EXK | reactions | yes | no | no |
| FLNC | reactions | yes | no | no |
| FRAS | reactions | no | no | no |
| GIL | reactions | no | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GSMF | reactions | no | no | no |
| HCA | reactions | no | no | no |
| HOOD | reactions | yes | no | no |
| HPL | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| HYMC | reactions | yes | no | no |
| INOD | reactions | yes | no | no |
| INVP | reactions | no | no | no |
| IREN | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KRMN | reactions | yes | no | no |
| LIME | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LLC | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LXS | reactions | no | no | no |
| MAAS | reactions | yes | no | no |
| MCHP | reactions | yes | no | no |
| MDV | reactions | no | no | no |
| MPWR | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NBIS | reactions | yes | no | no |
| NCOD | reactions | no | no | no |
| NEM | reactions | no | no | no |
| NESTE | reactions | no | no | no |
| NEX | reactions | no | no | no |
| NGS | reactions | no | no | no |
| NOBI | reactions | no | no | no |
| NXT | reactions | yes | no | no |
| OCDO | reactions | no | no | no |
| ODYSSEY | reactions | no | no | no |
| OPTIMA | reactions | no | no | no |
| OVS | reactions | no | no | no |
| PGE | reactions | no | no | no |
| PPTA | reactions | yes | no | no |
| PUUILO | reactions | no | no | no |
| QCOM | reactions | yes | no | no |
| RACE | reactions | no | no | no |
| RBF | reactions | no | no | no |
| RIOT | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| SET | reactions | no | no | no |
| SF | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SITM | reactions | yes | no | no |
| SNDK | reactions | yes | no | no |
| SPG | reactions | no | no | no |
| SRL | reactions | no | no | no |
| SRP | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSRM | reactions | yes | no | no |
| STI | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SUM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TEAM | reactions | yes | no | no |
| TOR | reactions | no | no | no |
| TTMI | reactions | yes | no | no |
| UCTT | reactions | yes | no | no |
| VAC | reactions | yes | no | no |
| VOKS | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WULF | reactions | yes | no | no |
| XVIVO | reactions | no | no | no |
| COST | reminders | no | no | no |
| DOL | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| UI | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| AVAV | screen | yes | yes | yes |
| CHWY | screen | yes | no | yes |
| DNTH | screen | yes | yes | yes |
| FRVO | screen | yes | no | yes |
| MBX | screen | yes | yes | yes |
| MOD | screen | yes | yes | yes |
| NAVN | screen | yes | yes | yes |
| VKTX | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

