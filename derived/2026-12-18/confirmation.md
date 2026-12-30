# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-30 · **Covers:** 196 distinct name(s) across 5 routines; 1236 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 42 |
| `reminders` | the 06:00 earnings-reminder watchlist | 14 |
| `reactions` | the 08:00 earnings-reaction scanner | 110 |
| `master board` | the 200-name screen output the tiers are cut from | 1236 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 15 — ASST, BMNR, CBRS, CRCL, DGXX, ELRY, GTE, MSTR, MU, NEXT |
| options_flow & reactions | 4 — CRWV, INTC, MU, SNDK |
| screen & reactions | 2 — CRDO, PENG |
| gap_brief & options_flow | 2 — MU, SNDK |
| screen & reminders | 1 — ALAB |
| gap_brief & reminders | 1 — DRI |
| options_flow & reminders | 1 — CCL |
| screen & gap_brief | 0 |
| screen & options_flow | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 2 |
| 2 | 20 |
| 1 | 174 |

**22 of 196 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| MU | gap_brief, options_flow, reactions | yes | no | no |
| SNDK | gap_brief, options_flow, reactions | yes | no | no |
| ALAB | screen, reminders | yes | yes | yes |
| ASST | gap_brief, reactions | yes | no | no |
| BMNR | gap_brief, reactions | yes | no | no |
| CBRS | gap_brief, reactions | yes | no | no |
| CCL | options_flow, reminders | yes | no | no |
| CRCL | gap_brief, reactions | yes | no | no |
| CRDO | screen, reactions | yes | no | yes |
| CRWV | options_flow, reactions | yes | no | no |
| DGXX | gap_brief, reactions | no | no | no |
| DRI | gap_brief, reminders | yes | no | no |
| ELRY | gap_brief, reactions | no | no | no |
| GTE | gap_brief, reactions | no | no | no |
| INTC | options_flow, reactions | yes | no | no |
| MSTR | gap_brief, reactions | yes | no | no |
| NEXT | gap_brief, reactions | yes | no | no |
| PENG | screen, reactions | yes | no | yes |
| PRGS | gap_brief, reactions | no | no | no |
| SHAZ | gap_brief, reactions | yes | no | no |
| TROO | gap_brief, reactions | yes | no | no |
| WGO | gap_brief, reactions | no | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ACRS | gap_brief | yes | no | no |
| CGTL | gap_brief | no | no | no |
| CNEY | gap_brief | no | no | no |
| EXK | gap_brief | yes | no | no |
| FLNC | gap_brief | yes | no | no |
| FRVO | gap_brief | yes | no | no |
| GSM | gap_brief | no | no | no |
| HVT.A | gap_brief | no | no | no |
| HYMC | gap_brief | no | no | no |
| IMCC | gap_brief | no | no | no |
| KNOP | gap_brief | no | no | no |
| KXIN | gap_brief | no | no | no |
| MOBI | gap_brief | yes | no | no |
| MOBX | gap_brief | no | no | no |
| OMSW | gap_brief | no | no | no |
| ORKA | gap_brief | yes | no | no |
| PMAX | gap_brief | no | no | no |
| PRTA | gap_brief | no | no | no |
| RIME | gap_brief | no | no | no |
| SMJF | gap_brief | no | no | no |
| STLA | gap_brief | no | no | no |
| TMCR | gap_brief | no | no | no |
| TXG | gap_brief | yes | no | no |
| VJET | gap_brief | no | no | no |
| WFF | gap_brief | no | no | no |
| XENE | gap_brief | yes | no | no |
| **CALL** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| ANT | options_flow | yes | no | no |
| AVGO | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BB | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CIFR | options_flow | yes | no | no |
| CMCSA | options_flow | yes | no | no |
| DNN | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOG | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LAES | options_flow | yes | no | no |
| LNG | options_flow | yes | no | no |
| MDLN | options_flow | yes | no | no |
| MOS | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NKE | options_flow | yes | no | no |
| NOK | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| ONDS | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| ROIV | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| TSLA | options_flow | yes | no | no |
| VZ | options_flow | yes | no | no |
| WULF | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| ABSI | reactions | yes | no | no |
| ACN | reactions | yes | no | no |
| ADRX | reactions | no | no | no |
| AEHR | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AMBQ | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| ASTS | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| ATT | reactions | no | no | no |
| BFG | reactions | no | no | no |
| CAI | reactions | yes | no | no |
| CLAV | reactions | no | no | no |
| CLSK | reactions | yes | no | no |
| CMP | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| COIN | reactions | yes | no | no |
| CRWD | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DGT | reactions | no | no | no |
| DNORD | reactions | no | no | no |
| DYVOX | reactions | no | no | no |
| EROC | reactions | no | no | no |
| EUR | reactions | no | no | no |
| EYDAP | reactions | no | no | no |
| FCT | reactions | no | no | no |
| FLERIE | reactions | no | no | no |
| FN | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| GBF | reactions | no | no | no |
| GLW | reactions | yes | no | no |
| GNS | reactions | no | no | no |
| GST | reactions | no | no | no |
| HOC | reactions | no | no | no |
| HOOD | reactions | yes | no | no |
| IAM | reactions | yes | no | no |
| ICHR | reactions | yes | no | no |
| INFQ | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| JAREN | reactions | no | no | no |
| KCN | reactions | no | no | no |
| KGEN | reactions | no | no | no |
| KMX | reactions | yes | no | no |
| KVTOYS | reactions | no | no | no |
| LEU | reactions | yes | no | no |
| LIS | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| MIM | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NANO | reactions | no | no | no |
| NBIS | reactions | yes | no | no |
| NLST | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| OVS | reactions | no | no | no |
| PANW | reactions | yes | no | no |
| PME | reactions | no | no | no |
| POT | reactions | no | no | no |
| QBTS | reactions | yes | no | no |
| RAJA | reactions | no | no | no |
| RATU | reactions | no | no | no |
| RBW | reactions | no | no | no |
| RSP | reactions | no | no | no |
| RY | reactions | no | no | no |
| SATA | reactions | no | no | no |
| SER | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SITM | reactions | yes | no | no |
| SIVI | reactions | no | no | no |
| SL | reactions | no | no | no |
| SMCI | reactions | yes | no | no |
| SMDS | reactions | no | no | no |
| STDN | reactions | no | no | no |
| SUM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TKMS | reactions | no | no | no |
| TTMI | reactions | yes | no | no |
| UEC | reactions | yes | no | no |
| VCT | reactions | no | no | no |
| VIAV | reactions | yes | no | no |
| VIG | reactions | no | no | no |
| VSTS | reactions | no | no | no |
| VU | reactions | no | no | no |
| VUL | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| XPLRA | reactions | no | no | no |
| YCA | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | yes | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| AGLT | screen | yes | no | yes |
| BGIN | screen | yes | no | yes |
| BRUN | screen | yes | no | yes |
| CMPS | screen | yes | no | yes |
| GLXY | screen | yes | no | yes |
| QMCO | screen | yes | no | yes |
| UNIT | screen | yes | no | yes |
| WOLF | screen | yes | yes | yes |
| XXI | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

