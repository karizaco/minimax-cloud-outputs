# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2027-01-02 · **Covers:** 187 distinct name(s) across 5 routines; 506 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 40 |
| `reminders` | the 06:00 earnings-reminder watchlist | 10 |
| `reactions` | the 08:00 earnings-reaction scanner | 108 |
| `master board` | the 200-name screen output the tiers are cut from | 506 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 16 — CYPH, ERO, FCX, GSBD, HBM, IE, IIPR, JLHL, MSTR, NLY |
| options_flow & reactions | 4 — CDE, HL, MSTR, MU |
| screen & reactions | 3 — JLHL, RBRK, WOLF |
| screen & gap_brief | 2 — JLHL, RBRK |
| gap_brief & options_flow | 2 — IONQ, MSTR |
| screen & options_flow | 1 — BB |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 19 |
| 1 | 165 |

**22 of 187 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| JLHL | screen, gap_brief, reactions | yes | yes | yes |
| MSTR | gap_brief, options_flow, reactions | yes | no | no |
| RBRK | screen, gap_brief, reactions | yes | yes | yes |
| BB | screen, options_flow | yes | yes | yes |
| CDE | options_flow, reactions | yes | no | no |
| CYPH | gap_brief, reactions | no | no | no |
| ERO | gap_brief, reactions | yes | no | no |
| FCX | gap_brief, reactions | yes | no | no |
| GSBD | gap_brief, reactions | no | no | no |
| HBM | gap_brief, reactions | yes | no | no |
| HL | options_flow, reactions | yes | no | no |
| IE | gap_brief, reactions | yes | no | no |
| IIPR | gap_brief, reactions | no | no | no |
| IONQ | gap_brief, options_flow | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NLY | gap_brief, reactions | yes | no | no |
| PURR | gap_brief, reactions | yes | no | no |
| SCCO | gap_brief, reactions | yes | no | no |
| SES | gap_brief, reactions | no | no | no |
| TGB | gap_brief, reactions | yes | no | no |
| WOLF | screen, reactions | yes | yes | yes |
| ZJYL | gap_brief, reactions | no | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ABTS | gap_brief | no | no | no |
| AGRZ | gap_brief | no | no | no |
| BCSF | gap_brief | no | no | no |
| BHFAM | gap_brief | no | no | no |
| CIM | gap_brief | no | no | no |
| DFLI | gap_brief | no | no | no |
| FBRT | gap_brief | no | no | no |
| IRLA | gap_brief | no | no | no |
| JEM | gap_brief | no | no | no |
| MFA | gap_brief | no | no | no |
| MNTK | gap_brief | no | no | no |
| OKTA | gap_brief | yes | no | no |
| RXST | gap_brief | no | no | no |
| SPTX | gap_brief | no | no | no |
| THM | gap_brief | no | no | no |
| TMQ | gap_brief | no | no | no |
| TONX | gap_brief | no | no | no |
| TSHA | gap_brief | no | no | no |
| USAR | gap_brief | yes | no | no |
| UZX | gap_brief | no | no | no |
| VIVK | gap_brief | no | no | no |
| VRXA | gap_brief | no | no | no |
| WGS | gap_brief | no | no | no |
| WNW | gap_brief | no | no | no |
| WXM | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| ANT | options_flow | yes | no | no |
| BBAI | options_flow | no | no | no |
| CCC | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| CRBG | options_flow | yes | no | no |
| CRML | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| EOSE | options_flow | no | no | no |
| FRMI | options_flow | no | no | no |
| GLD | options_flow | no | no | no |
| GRAB | options_flow | no | no | no |
| INTC | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| JBLU | options_flow | yes | no | no |
| LAES | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SNDK | options_flow | yes | no | no |
| SOUN | options_flow | no | no | no |
| SPCX | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| WULF | options_flow | yes | no | no |
| XRX | options_flow | yes | no | no |
| AAL | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AG | reactions | yes | no | no |
| AGLT | reactions | yes | no | no |
| AGLX | reactions | no | no | no |
| AKTR | reactions | no | no | no |
| ALK | reactions | no | no | no |
| ANDE | reactions | yes | no | no |
| ANDF | reactions | no | no | no |
| ANTO | reactions | no | no | no |
| ARE | reactions | no | no | no |
| ASPI | reactions | no | no | no |
| ASST | reactions | yes | no | no |
| AVEX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BIKE | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| BMNR | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| BXMT | reactions | no | no | no |
| BXSL | reactions | no | no | no |
| BYG | reactions | no | no | no |
| CALT | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CCL | reactions | yes | no | no |
| CGAU | reactions | no | no | no |
| CHRN | reactions | no | no | no |
| CNQ | reactions | yes | no | no |
| COIN | reactions | yes | no | no |
| COP | reactions | yes | no | no |
| CUPID | reactions | no | no | no |
| DAL | reactions | no | no | no |
| DVP | reactions | no | no | no |
| ELE | reactions | no | no | no |
| ENA | reactions | no | no | no |
| ENEA | reactions | no | no | no |
| EOG | reactions | no | no | no |
| EXK | reactions | yes | no | no |
| FBK | reactions | no | no | no |
| FFM | reactions | no | no | no |
| FLY | reactions | yes | no | no |
| FSM | reactions | no | no | no |
| GPT | reactions | no | no | no |
| GREEN | reactions | no | no | no |
| HUNT | reactions | no | no | no |
| HYMC | reactions | no | no | no |
| IQMX | reactions | no | no | no |
| JSW | reactions | no | no | no |
| LBRT | reactions | yes | no | no |
| LUV | reactions | no | no | no |
| MBSS | reactions | no | no | no |
| MPC | reactions | yes | no | no |
| MSDL | reactions | no | no | no |
| NCLH | reactions | yes | no | no |
| NEM | reactions | no | no | no |
| NEXA | reactions | no | no | no |
| NVD | reactions | no | no | no |
| OBDC | reactions | no | no | no |
| ORRON | reactions | no | no | no |
| OTF | reactions | no | no | no |
| PAAS | reactions | no | no | no |
| PRAKIT | reactions | no | no | no |
| PRS | reactions | no | no | no |
| PSX | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QXO | reactions | yes | no | no |
| RCL | reactions | no | no | no |
| RGTI | reactions | yes | no | no |
| RITM | reactions | yes | no | no |
| SAAM | reactions | no | no | no |
| SFR | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SNT | reactions | no | no | no |
| SSIC | reactions | no | no | no |
| STWD | reactions | no | no | no |
| SU | reactions | yes | no | no |
| SVM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TECK | reactions | yes | no | no |
| TNGX | reactions | yes | no | no |
| UAL | reactions | no | no | no |
| UEL | reactions | no | no | no |
| ULCC | reactions | yes | no | no |
| UNIBAP | reactions | no | no | no |
| WAS | reactions | no | no | no |
| XETR | reactions | no | no | no |
| XXI | reactions | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| TEVA | reminders | no | no | no |
| TRI | reminders | no | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| ARQQ | screen | yes | no | yes |
| FSLY | screen | yes | no | yes |
| NET | screen | yes | yes | yes |
| NTSK | screen | yes | yes | yes |
| PLAY | screen | yes | no | yes |
| RDWR | screen | yes | no | yes |
| RPD | screen | yes | no | yes |
| S | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

