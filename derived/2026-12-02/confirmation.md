# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 258 distinct name(s) across 5 routines; 961 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 45 |
| `options_flow` | the 16:35 unusual-options-flow screen | 42 |
| `reminders` | the 06:00 earnings-reminder watchlist | 15 |
| `reactions` | the 08:00 earnings-reaction scanner | 176 |
| `master board` | the 200-name screen output the tiers are cut from | 961 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 15 — AGLT, ALAB, BE, CRDO, CRNC, CXM, GTLB, INN, MDB, NTAP |
| options_flow & reactions | 10 — ANT, CRWV, INTC, IREN, MARA, MRVL, MU, RKT, SMCI, WULF |
| screen & reactions | 5 — AEHR, BE, CBRS, FRVO, SLS |
| gap_brief & options_flow | 2 — RKT, SMMT |
| screen & gap_brief | 1 — BE |
| gap_brief & reminders | 1 — RKT |
| options_flow & reminders | 1 — RKT |
| reminders & reactions | 1 — RKT |
| screen & options_flow | 0 |
| screen & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 4 | 1 |
| 3 | 1 |
| 2 | 27 |
| 1 | 229 |

**29 of 258 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| RKT | gap_brief, options_flow, reminders, reactions | yes | no | no |
| BE | screen, gap_brief, reactions | yes | yes | yes |
| AEHR | screen, reactions | yes | no | yes |
| AGLT | gap_brief, reactions | no | no | no |
| ALAB | gap_brief, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| CBRS | screen, reactions | yes | yes | yes |
| CRDO | gap_brief, reactions | yes | no | no |
| CRNC | gap_brief, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| CXM | gap_brief, reactions | no | no | no |
| FRVO | screen, reactions | yes | no | yes |
| GTLB | gap_brief, reactions | yes | no | no |
| INN | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| IREN | options_flow, reactions | yes | no | no |
| MARA | options_flow, reactions | yes | no | no |
| MDB | gap_brief, reactions | yes | no | no |
| MRVL | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NTAP | gap_brief, reactions | yes | no | no |
| NWL | gap_brief, reactions | yes | no | no |
| SHAZ | gap_brief, reactions | yes | no | no |
| SIG | gap_brief, reactions | yes | no | no |
| SLS | screen, reactions | yes | yes | yes |
| SMCI | options_flow, reactions | yes | no | no |
| SMMT | gap_brief, options_flow | yes | no | no |
| UMAC | gap_brief, reactions | yes | no | no |
| WULF | options_flow, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ACIU | gap_brief | no | no | no |
| AGBK | gap_brief | no | no | no |
| AHCO | gap_brief | no | no | no |
| AKAN | gap_brief | yes | no | no |
| BLCO | gap_brief | no | no | no |
| BYAH | gap_brief | no | no | no |
| CRSR | gap_brief | no | no | no |
| EZGO | gap_brief | no | no | no |
| GFUZ | gap_brief | no | no | no |
| GLOO | gap_brief | no | no | no |
| IMCC | gap_brief | no | no | no |
| INV | gap_brief | no | no | no |
| ITG | gap_brief | yes | no | no |
| JEM | gap_brief | no | no | no |
| LGCL | gap_brief | no | no | no |
| LICN | gap_brief | no | no | no |
| LIND | gap_brief | yes | no | no |
| LVWR | gap_brief | yes | no | no |
| NAK | gap_brief | no | no | no |
| OOMA | gap_brief | no | no | no |
| PROK | gap_brief | no | no | no |
| SIGA | gap_brief | no | no | no |
| SLGL | gap_brief | yes | no | no |
| TH | gap_brief | no | no | no |
| TWG | gap_brief | no | no | no |
| VGAS | gap_brief | no | no | no |
| VSAT | gap_brief | yes | no | no |
| XPOF | gap_brief | no | no | no |
| ZJYL | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| ADT | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| AUR | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KEEL | options_flow | yes | no | no |
| LAES | options_flow | yes | no | no |
| LFST | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| PCG | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SNDK | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| USAR | options_flow | yes | no | no |
| WMT | options_flow | yes | no | no |
| AEHL | reactions | no | no | no |
| AEIS | reactions | yes | no | no |
| AERO | reactions | no | no | no |
| AFT | reactions | no | no | no |
| ALGM | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMBQ | reactions | no | no | no |
| AMD | reactions | yes | no | no |
| AMGN | reactions | no | no | no |
| AMPX | reactions | no | no | no |
| ANDG | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| AVEX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| AZT | reactions | no | no | no |
| BEWI | reactions | no | no | no |
| BKD | reactions | yes | no | no |
| BKG | reactions | no | no | no |
| BNLI | reactions | no | no | no |
| BRE | reactions | no | no | no |
| BSE | reactions | no | no | no |
| CAMT | reactions | yes | no | no |
| CDZI | reactions | no | no | no |
| CGNX | reactions | yes | no | no |
| CIEN | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| CME | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| CRTO | reactions | yes | no | no |
| CRWD | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DIOD | reactions | yes | no | no |
| DNTH | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| DTG | reactions | no | no | no |
| ECG | reactions | yes | no | no |
| ELV | reactions | no | no | no |
| ENLT | reactions | yes | no | no |
| ENTG | reactions | yes | no | no |
| EQPT | reactions | yes | no | no |
| ERA | reactions | no | no | no |
| EROC | reactions | yes | no | no |
| EXENS | reactions | no | no | no |
| FAN | reactions | no | no | no |
| FIX | reactions | yes | no | no |
| FLY | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| GFS | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GRE | reactions | no | no | no |
| GRF | reactions | no | no | no |
| GTK | reactions | no | no | no |
| HAG | reactions | no | no | no |
| HUMAN | reactions | no | no | no |
| ICHR | reactions | yes | no | no |
| IEP | reactions | no | no | no |
| INFQ | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| ITX | reactions | no | no | no |
| KGN | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| LASR | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| MIM | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NAT | reactions | no | no | no |
| NBIS | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NP | reactions | no | no | no |
| NTSK | reactions | yes | no | no |
| NVCR | reactions | yes | no | no |
| NVMI | reactions | yes | no | no |
| NVT | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NWG | reactions | no | no | no |
| NYSE | reactions | no | no | no |
| OKTA | reactions | yes | no | no |
| OMXSTO | reactions | no | no | no |
| ON | reactions | yes | no | no |
| ORSTED | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PANW | reactions | yes | no | no |
| PCELL | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PINS | reactions | yes | no | no |
| PLPC | reactions | no | no | no |
| PLXS | reactions | yes | no | no |
| POWI | reactions | yes | no | no |
| POWL | reactions | yes | no | no |
| PRDL | reactions | no | no | no |
| PRI | reactions | no | no | no |
| PRIM | reactions | yes | no | no |
| PS | reactions | yes | no | no |
| PSX | reactions | yes | no | no |
| PURR | reactions | yes | no | no |
| PUUILO | reactions | no | no | no |
| QBTS | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| QUBT | reactions | yes | no | no |
| RANS | reactions | no | no | no |
| RBRK | reactions | yes | no | no |
| RDW | reactions | yes | no | no |
| REACH | reactions | no | no | no |
| RGTI | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| SANM | reactions | yes | no | no |
| SCATC | reactions | no | no | no |
| SCST | reactions | no | no | no |
| SEI | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SHLS | reactions | yes | no | no |
| SITM | reactions | yes | no | no |
| SIVE | reactions | no | no | no |
| SMG | reactions | no | no | no |
| SSE | reactions | no | no | no |
| STO | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SUM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TNA | reactions | no | no | no |
| TPK | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VIL | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| VSTS | reactions | yes | no | no |
| VWS | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| XTB | reactions | no | no | no |
| ZIP | reactions | no | no | no |
| BMO.TO | reminders | no | no | no |
| BNS.TO | reminders | no | no | no |
| CRM | reminders | yes | no | no |
| FAILED | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| SNOW | reminders | yes | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | yes | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| ABTC | screen | yes | no | yes |
| DRUG | screen | yes | yes | yes |
| ENTX | screen | yes | no | yes |
| FAC | screen | yes | no | yes |
| FCEL | screen | yes | no | yes |
| HUT | screen | yes | yes | yes |
| MTZ | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

