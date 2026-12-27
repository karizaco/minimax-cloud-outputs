# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-27 · **Covers:** 237 distinct name(s) across 5 routines; 710 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 41 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 19 |
| `reactions` | the 08:00 earnings-reaction scanner | 169 |
| `master board` | the 200-name screen output the tiers are cut from | 710 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 17 — AEHR, AGLT, ALAB, AMRZ, ANT, AXTI, BTGO, CAMT, CGEM, COHR |
| options_flow & reactions | 12 — AMD, ANT, INTC, MP, MU, NVDA, ONDS, ORCL, RIVN, RKT |
| options_flow & reminders | 7 — AAPL, AMZN, GLD, GOOGL, IWM, MSFT, NVDA |
| gap_brief & options_flow | 5 — ANT, CRML, LAES, MP, UAMY |
| screen & reactions | 4 — ASTS, ONDS, RIVN, XE |
| screen & options_flow | 2 — ONDS, RIVN |
| reminders & reactions | 1 — NVDA |
| screen & gap_brief | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 6 |
| 2 | 30 |
| 1 | 201 |

**36 of 237 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ANT | gap_brief, options_flow, reactions | yes | no | no |
| MP | gap_brief, options_flow, reactions | yes | no | no |
| NVDA | options_flow, reminders, reactions | yes | no | no |
| ONDS | screen, options_flow, reactions | yes | yes | yes |
| RIVN | screen, options_flow, reactions | yes | no | yes |
| UAMY | gap_brief, options_flow, reactions | yes | no | no |
| AAPL | options_flow, reminders | yes | no | no |
| AEHR | gap_brief, reactions | yes | no | no |
| AGLT | gap_brief, reactions | yes | no | no |
| ALAB | gap_brief, reactions | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| AMRZ | gap_brief, reactions | yes | no | no |
| AMZN | options_flow, reminders | yes | no | no |
| ASTS | screen, reactions | yes | yes | yes |
| AXTI | gap_brief, reactions | yes | no | no |
| BTGO | gap_brief, reactions | no | no | no |
| CAMT | gap_brief, reactions | yes | no | no |
| CGEM | gap_brief, reactions | no | no | no |
| COHR | gap_brief, reactions | yes | no | no |
| CRML | gap_brief, options_flow | yes | no | no |
| GLD | options_flow, reminders | no | no | no |
| GOOGL | options_flow, reminders | yes | no | no |
| ICHR | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| IWM | options_flow, reminders | no | no | no |
| LAES | gap_brief, options_flow | yes | no | no |
| MSFT | options_flow, reminders | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| MXL | gap_brief, reactions | yes | no | no |
| ORCL | options_flow, reactions | yes | no | no |
| PEPG | gap_brief, reactions | yes | no | no |
| RGTI | gap_brief, reactions | yes | no | no |
| RKT | options_flow, reactions | yes | no | no |
| SNDK | options_flow, reactions | yes | no | no |
| UCTT | gap_brief, reactions | no | no | no |
| XE | screen, reactions | yes | yes | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ALRM | gap_brief | no | no | no |
| AOSL | gap_brief | no | no | no |
| CYRX | gap_brief | no | no | no |
| EIKN | gap_brief | no | no | no |
| EOSE | gap_brief | no | no | no |
| FLO | gap_brief | yes | no | no |
| GLSI | gap_brief | no | no | no |
| HCAI | gap_brief | no | no | no |
| HPP | gap_brief | no | no | no |
| JDZG | gap_brief | no | no | no |
| LIS | gap_brief | yes | no | no |
| NIVF | gap_brief | no | no | no |
| OMSW | gap_brief | no | no | no |
| QNT | gap_brief | yes | no | no |
| RMBI | gap_brief | no | no | no |
| SIF | gap_brief | yes | no | no |
| SRFM | gap_brief | no | no | no |
| SXTP | gap_brief | no | no | no |
| TWIN | gap_brief | no | no | no |
| VBIO | gap_brief | yes | no | no |
| VRAX | gap_brief | no | no | no |
| WYY | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AUR | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| CSCO | options_flow | yes | no | no |
| HL | options_flow | yes | no | no |
| KOS | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| NKE | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| XRX | options_flow | no | no | no |
| AAOI | reactions | yes | no | no |
| ACMR | reactions | no | no | no |
| ADI | reactions | no | no | no |
| AEM | reactions | no | no | no |
| AGIIL | reactions | no | no | no |
| AGX | reactions | yes | no | no |
| AIXA | reactions | no | no | no |
| AKTR | reactions | no | no | no |
| AMAT | reactions | no | no | no |
| AMKR | reactions | yes | no | no |
| ANET | reactions | no | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| ASM | reactions | no | no | no |
| ASML | reactions | no | no | no |
| ASX | reactions | no | no | no |
| ATS | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AYLS | reactions | no | no | no |
| AZM | reactions | no | no | no |
| BAMI | reactions | no | no | no |
| BB | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BEKB | reactions | no | no | no |
| BESI | reactions | no | no | no |
| BKW | reactions | no | no | no |
| BONEX | reactions | no | no | no |
| BSE | reactions | no | no | no |
| CAR | reactions | yes | no | no |
| CBRS | reactions | yes | no | no |
| CDNS | reactions | no | no | no |
| CE | reactions | no | no | no |
| CECO | reactions | no | no | no |
| CEG | reactions | no | no | no |
| CENER | reactions | no | no | no |
| CGEO | reactions | no | no | no |
| CIFR | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| CMP | reactions | no | no | no |
| CORZ | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CYNCA | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| ECG | reactions | no | no | no |
| ECII | reactions | no | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | no | no | no |
| FLY | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| GENO | reactions | no | no | no |
| GEV | reactions | no | no | no |
| GILD | reactions | yes | no | no |
| GLF | reactions | no | no | no |
| GLW | reactions | no | no | no |
| GLXY | reactions | yes | no | no |
| HUBTOWN | reactions | no | no | no |
| HUN | reactions | yes | no | no |
| HUNT | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| HWM | reactions | no | no | no |
| IAM | reactions | no | no | no |
| IDEX | reactions | no | no | no |
| IQMX | reactions | no | no | no |
| IREN | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KTOS | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LLY | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| MAIR | reactions | no | no | no |
| MDA | reactions | no | no | no |
| MFT | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MRK | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MYRG | reactions | no | no | no |
| NBIS | reactions | yes | no | no |
| NG | reactions | yes | no | no |
| NOG | reactions | no | no | no |
| NOVT | reactions | no | no | no |
| NVMI | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OCUL | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PCELL | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PL | reactions | yes | no | no |
| PLTR | reactions | yes | no | no |
| PRIN | reactions | no | no | no |
| PWR | reactions | no | no | no |
| QCOM | reactions | yes | no | no |
| RDDT | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| ROVI | reactions | no | no | no |
| SA | reactions | no | no | no |
| SALM | reactions | no | no | no |
| SBGI | reactions | no | no | no |
| SCCO | reactions | no | no | no |
| SET | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SIGN | reactions | no | no | no |
| SLVM | reactions | no | no | no |
| SMCI | reactions | yes | no | no |
| SNPS | reactions | no | no | no |
| SOI | reactions | no | no | no |
| SPXC | reactions | yes | no | no |
| SSMR | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SUN | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TD | reactions | no | no | no |
| TECK | reactions | no | no | no |
| TEM | reactions | yes | no | no |
| TLN | reactions | no | no | no |
| TRUK | reactions | no | no | no |
| TWST | reactions | yes | no | no |
| TXN | reactions | no | no | no |
| VICR | reactions | yes | no | no |
| VOYG | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VST | reactions | yes | no | no |
| VVVV | reactions | no | no | no |
| WAF | reactions | no | no | no |
| WAS | reactions | no | no | no |
| WBT | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WGS | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| WULF | reactions | yes | no | no |
| XNDU | reactions | yes | no | no |
| YUBICO | reactions | no | no | no |
| CCEP | reminders | no | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| PAYX | reminders | no | no | no |
| TEVA | reminders | yes | no | no |
| TLT | reminders | no | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | yes | no | no |
| VIK | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| BLSM | screen | yes | no | yes |
| CARS | screen | yes | no | yes |
| CHWY | screen | yes | no | yes |
| COMP | screen | yes | no | yes |
| MLYS | screen | yes | no | yes |
| QMCO | screen | yes | no | yes |
| RBLX | screen | yes | yes | yes |
| U | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

