# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-31 · **Covers:** 144 distinct name(s) across 5 routines; 601 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 39 |
| `options_flow` | the 16:35 unusual-options-flow screen | 42 |
| `reminders` | the 06:00 earnings-reminder watchlist | 10 |
| `reactions` | the 08:00 earnings-reaction scanner | 58 |
| `master board` | the 200-name screen output the tiers are cut from | 601 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & options_flow | 6 — CRML, LAES, ONDS, SNDK, USAR, XRX |
| screen & options_flow | 5 — ANT, CRML, SNDK, USAR, UUUU |
| gap_brief & reactions | 4 — AGLT, IONQ, LZM, MRSH |
| screen & gap_brief | 3 — CRML, SNDK, USAR |
| screen & reactions | 1 — YOU |
| options_flow & reactions | 1 — INTC |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 11 |
| 1 | 130 |

**14 of 144 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| CRML | screen, gap_brief, options_flow | yes | yes | yes |
| SNDK | screen, gap_brief, options_flow | yes | no | yes |
| USAR | screen, gap_brief, options_flow | yes | yes | yes |
| AGLT | gap_brief, reactions | yes | no | no |
| ANT | screen, options_flow | yes | no | yes |
| INTC | options_flow, reactions | yes | no | no |
| IONQ | gap_brief, reactions | yes | no | no |
| LAES | gap_brief, options_flow | yes | no | no |
| LZM | gap_brief, reactions | yes | no | no |
| MRSH | gap_brief, reactions | no | no | no |
| ONDS | gap_brief, options_flow | yes | no | no |
| UUUU | screen, options_flow | yes | yes | yes |
| XRX | gap_brief, options_flow | no | no | no |
| YOU | screen, reactions | yes | yes | yes |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ACOG | gap_brief | no | no | no |
| ALTO | gap_brief | no | no | no |
| ASPN | gap_brief | no | no | no |
| AVAH | gap_brief | no | no | no |
| AZ | gap_brief | no | no | no |
| BGL | gap_brief | no | no | no |
| DAIC | gap_brief | no | no | no |
| EBF | gap_brief | no | no | no |
| EVRL | gap_brief | no | no | no |
| FOFO | gap_brief | no | no | no |
| GFUZ | gap_brief | no | no | no |
| GPRO | gap_brief | yes | no | no |
| HBT | gap_brief | no | no | no |
| IOND | gap_brief | no | no | no |
| KXIN | gap_brief | no | no | no |
| LE | gap_brief | no | no | no |
| MTC | gap_brief | no | no | no |
| NEWP | gap_brief | no | no | no |
| NIVF | gap_brief | no | no | no |
| OPTX | gap_brief | yes | no | no |
| POAS | gap_brief | no | no | no |
| RMBI | gap_brief | no | no | no |
| RMSG | gap_brief | no | no | no |
| SEED | gap_brief | no | no | no |
| SNTI | gap_brief | no | no | no |
| SRTM | gap_brief | no | no | no |
| UTI | gap_brief | yes | no | no |
| XMAX | gap_brief | no | no | no |
| ZOAR | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| ACHR | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BBAI | options_flow | no | no | no |
| BBD | options_flow | no | no | no |
| CRWV | options_flow | yes | no | no |
| DJT | options_flow | no | no | no |
| DNN | options_flow | no | no | no |
| EOSE | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KOS | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| RXRX | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| UBER | options_flow | yes | no | no |
| UWMC | options_flow | no | no | no |
| ADRX | reactions | no | no | no |
| ADVE | reactions | no | no | no |
| ART | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BEWI | reactions | no | no | no |
| BIZ | reactions | no | no | no |
| BLSH | reactions | yes | no | no |
| BSE | reactions | no | no | no |
| CHEF | reactions | no | no | no |
| CHG | reactions | no | no | no |
| CLOUD | reactions | no | no | no |
| CRWD | reactions | no | no | no |
| DRTS | reactions | yes | no | no |
| ELPE | reactions | no | no | no |
| GCSL | reactions | no | no | no |
| GMTD | reactions | no | no | no |
| GNS | reactions | no | no | no |
| GOLD | reactions | no | no | no |
| GRAMMY | reactions | no | no | no |
| HOME | reactions | no | no | no |
| IAM | reactions | no | no | no |
| IDEX | reactions | no | no | no |
| KLAC | reactions | no | no | no |
| LINK | reactions | no | no | no |
| LQDA | reactions | no | no | no |
| LRCX | reactions | yes | no | no |
| MIL | reactions | no | no | no |
| MIM | reactions | no | no | no |
| NANEXA | reactions | no | no | no |
| NANO | reactions | no | no | no |
| NGS | reactions | no | no | no |
| NLST | reactions | yes | no | no |
| NUVB | reactions | no | no | no |
| OMXHEX | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| OVH | reactions | no | no | no |
| PLAT | reactions | no | no | no |
| PSQL | reactions | no | no | no |
| QBTS | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| SA | reactions | yes | no | no |
| SENSO | reactions | no | no | no |
| SG | reactions | yes | no | no |
| SGX | reactions | no | no | no |
| SNPS | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TXT | reactions | no | no | no |
| VU | reactions | no | no | no |
| XTB | reactions | no | no | no |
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
| ALOY | screen | yes | no | yes |
| API | screen | yes | no | yes |
| BSP | screen | yes | no | yes |
| CIFR | screen | yes | yes | yes |
| UAMY | screen | yes | no | yes |
| WHR | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

