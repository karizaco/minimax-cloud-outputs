# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-30 · **Covers:** 197 distinct name(s) across 5 routines; 992 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 48 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 18 |
| `reactions` | the 08:00 earnings-reaction scanner | 109 |
| `master board` | the 200-name screen output the tiers are cut from | 992 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 13 — AGLT, CARS, DNA, KNOP, LIS, MLYS, ONDS, RCAT, TWST, VKTX |
| options_flow & reminders | 6 — AAPL, AMZN, GOOGL, IWM, MSFT, NVDA |
| options_flow & reactions | 5 — ANT, CRWV, GOOGL, ONDS, ORCL |
| screen & options_flow | 2 — ANT, SMR |
| gap_brief & options_flow | 2 — CSBR, ONDS |
| screen & gap_brief | 1 — LAES |
| screen & reactions | 1 — ANT |
| reminders & reactions | 1 — GOOGL |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 22 |
| 1 | 172 |

**25 of 197 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ANT | screen, options_flow, reactions | yes | yes | yes |
| GOOGL | options_flow, reminders, reactions | yes | no | no |
| ONDS | gap_brief, options_flow, reactions | yes | no | no |
| AAPL | options_flow, reminders | yes | no | no |
| AGLT | gap_brief, reactions | yes | no | no |
| AMZN | options_flow, reminders | yes | no | no |
| CARS | gap_brief, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| CSBR | gap_brief, options_flow | no | no | no |
| DNA | gap_brief, reactions | yes | no | no |
| IWM | options_flow, reminders | no | no | no |
| KNOP | gap_brief, reactions | yes | no | no |
| LAES | screen, gap_brief | yes | yes | yes |
| LIS | gap_brief, reactions | yes | no | no |
| MLYS | gap_brief, reactions | yes | no | no |
| MSFT | options_flow, reminders | yes | no | no |
| NVDA | options_flow, reminders | yes | no | no |
| ORCL | options_flow, reactions | yes | no | no |
| RCAT | gap_brief, reactions | no | no | no |
| SMR | screen, options_flow | yes | no | yes |
| TWST | gap_brief, reactions | yes | no | no |
| VKTX | gap_brief, reactions | yes | no | no |
| VRXA | gap_brief, reactions | no | no | no |
| XE | gap_brief, reactions | yes | no | no |
| ZJYL | gap_brief, reactions | no | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| ACEL | gap_brief | no | no | no |
| ALAB | gap_brief | yes | no | no |
| ALT | gap_brief | no | no | no |
| AMOD | gap_brief | no | no | no |
| ATEC | gap_brief | no | no | no |
| ATPC | gap_brief | no | no | no |
| BETA | gap_brief | yes | no | no |
| BGIN | gap_brief | yes | no | no |
| BOLD | gap_brief | no | no | no |
| CD | gap_brief | no | no | no |
| CIRC | gap_brief | no | no | no |
| CLYM | gap_brief | no | no | no |
| DXLG | gap_brief | no | no | no |
| FFTT | gap_brief | no | no | no |
| GFUZ | gap_brief | yes | no | no |
| GSHR | gap_brief | no | no | no |
| GYRE | gap_brief | no | no | no |
| HCAI | gap_brief | yes | no | no |
| KXIN | gap_brief | no | no | no |
| NAUT | gap_brief | no | no | no |
| NSTR | gap_brief | no | no | no |
| OMSW | gap_brief | no | no | no |
| PXED | gap_brief | no | no | no |
| RVLV | gap_brief | no | no | no |
| RZLV | gap_brief | no | no | no |
| SANA | gap_brief | yes | no | no |
| SERV | gap_brief | no | no | no |
| SLDP | gap_brief | no | no | no |
| SORN | gap_brief | yes | no | no |
| TECK | gap_brief | no | no | no |
| TSAT | gap_brief | yes | no | no |
| TXG | gap_brief | yes | no | no |
| WOLF | gap_brief | yes | no | no |
| **CALL** | options_flow | no | no | no |
| AGNC | options_flow | yes | no | no |
| AMC | options_flow | yes | no | no |
| AVGO | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| CSCO | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| INTC | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NKE | options_flow | yes | no | no |
| NU | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| RKLB | options_flow | yes | no | no |
| SKYD | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| SSNC | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| WULF | options_flow | yes | no | no |
| XRX | options_flow | no | no | no |
| ADAM | reactions | yes | no | no |
| ADRX | reactions | no | no | no |
| AKTR | reactions | no | no | no |
| ALLEI | reactions | no | no | no |
| APLD | reactions | yes | no | no |
| ATEN | reactions | yes | no | no |
| BBIK | reactions | no | no | no |
| BBWI | reactions | yes | no | no |
| BGEO | reactions | no | no | no |
| BICO | reactions | no | no | no |
| BNY | reactions | no | no | no |
| BOLT | reactions | no | no | no |
| BONEX | reactions | no | no | no |
| CBPE | reactions | no | no | no |
| CNXC | reactions | yes | no | no |
| COCO | reactions | yes | no | no |
| CRWD | reactions | yes | no | no |
| DEEP | reactions | no | no | no |
| DFENS | reactions | no | no | no |
| DRO | reactions | no | no | no |
| DTG | reactions | no | no | no |
| ENG | reactions | no | no | no |
| ENO | reactions | no | no | no |
| ENRGY | reactions | no | no | no |
| EOS | reactions | no | no | no |
| FBU | reactions | no | no | no |
| FCT | reactions | no | no | no |
| FIVN | reactions | yes | no | no |
| FRVIA | reactions | no | no | no |
| FTNT | reactions | yes | no | no |
| GENB | reactions | no | no | no |
| GOOG | reactions | yes | no | no |
| GOOGM | reactions | no | no | no |
| GOOGN | reactions | no | no | no |
| HAWK | reactions | yes | no | no |
| HNSA | reactions | no | no | no |
| IMC | reactions | yes | no | no |
| IOND | reactions | yes | no | no |
| KWS | reactions | no | no | no |
| LDO | reactions | no | no | no |
| LEU | reactions | yes | no | no |
| LIFE | reactions | yes | no | no |
| LOG | reactions | no | no | no |
| MARA | reactions | yes | no | no |
| MBK | reactions | no | no | no |
| MDV | reactions | no | no | no |
| META | reactions | yes | no | no |
| MLG | reactions | no | no | no |
| MP | reactions | yes | no | no |
| MTX | reactions | no | no | no |
| MVC | reactions | no | no | no |
| NOW | reactions | yes | no | no |
| NSIT | reactions | yes | no | no |
| NTLA | reactions | no | no | no |
| NYSE | reactions | no | no | no |
| OKLO | reactions | yes | no | no |
| OKTA | reactions | yes | no | no |
| OPM | reactions | no | no | no |
| OPTIMA | reactions | no | no | no |
| PANW | reactions | yes | no | no |
| PME | reactions | no | no | no |
| PRAKIT | reactions | no | no | no |
| PRX | reactions | no | no | no |
| QLYS | reactions | yes | no | no |
| RBRK | reactions | yes | no | no |
| RCUS | reactions | no | no | no |
| RDWR | reactions | yes | no | no |
| RPD | reactions | yes | no | no |
| RYM | reactions | no | no | no |
| SA | reactions | no | no | no |
| SAIL | reactions | yes | no | no |
| SDGR | reactions | yes | no | no |
| SER | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SLS | reactions | yes | no | no |
| SRL | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSIC | reactions | no | no | no |
| SUN | reactions | no | no | no |
| SZG | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TENB | reactions | yes | no | no |
| TSLA | reactions | yes | no | no |
| TTE | reactions | yes | no | no |
| UUUU | reactions | yes | no | no |
| VIR | reactions | no | no | no |
| VOE | reactions | no | no | no |
| VSL | reactions | no | no | no |
| WGS | reactions | yes | no | no |
| XPLRA | reactions | no | no | no |
| YOU | reactions | yes | no | no |
| CVE | reminders | no | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| GLD | reminders | no | no | no |
| NTRA | reminders | no | no | no |
| TEVA | reminders | yes | no | no |
| TLT | reminders | no | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | yes | no | no |
| VIK | reminders | no | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| AMPX | screen | yes | no | yes |
| ARQQ | screen | yes | no | yes |
| BTDR | screen | yes | no | yes |
| CHPT | screen | yes | no | yes |
| FLY | screen | yes | no | yes |
| JOBY | screen | yes | no | yes |
| LUNR | screen | yes | no | yes |
| QNT | screen | yes | yes | yes |
| RGTI | screen | yes | yes | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

