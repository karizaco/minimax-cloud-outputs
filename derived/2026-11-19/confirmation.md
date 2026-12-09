# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 280 distinct name(s) across 5 routines; 1129 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 49 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 16 |
| `reactions` | the 08:00 earnings-reaction scanner | 193 |
| `master board` | the 200-name screen output the tiers are cut from | 1129 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| options_flow & reactions | 10 — AMD, AMZN, GOOGL, IREN, MRVL, MU, NBIS, RIOT, SLS, WULF |
| screen & reactions | 8 — FSLY, GNRC, NTSK, OKTA, PANW, QLYS, SAIL, TENB |
| gap_brief & reactions | 7 — ALAB, COHR, IREN, PANW, SLS, SNDK, UMAC |
| screen & gap_brief | 2 — BRBR, PANW |
| gap_brief & options_flow | 2 — IREN, SLS |
| options_flow & reminders | 1 — WMT |
| reminders & reactions | 1 — WSM |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| gap_brief & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 22 |
| 1 | 255 |

**25 of 280 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| IREN | gap_brief, options_flow, reactions | yes | no | no |
| PANW | screen, gap_brief, reactions | yes | yes | yes |
| SLS | gap_brief, options_flow, reactions | yes | no | no |
| ALAB | gap_brief, reactions | yes | no | no |
| AMD | options_flow, reactions | yes | no | no |
| AMZN | options_flow, reactions | yes | no | no |
| BRBR | screen, gap_brief | yes | yes | yes |
| COHR | gap_brief, reactions | yes | no | no |
| FSLY | screen, reactions | yes | no | yes |
| GNRC | screen, reactions | yes | no | yes |
| GOOGL | options_flow, reactions | yes | no | no |
| MRVL | options_flow, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NBIS | options_flow, reactions | yes | no | no |
| NTSK | screen, reactions | yes | yes | yes |
| OKTA | screen, reactions | yes | yes | yes |
| QLYS | screen, reactions | yes | no | yes |
| RIOT | options_flow, reactions | yes | no | no |
| SAIL | screen, reactions | yes | no | yes |
| SNDK | gap_brief, reactions | yes | no | no |
| TENB | screen, reactions | yes | no | yes |
| UMAC | gap_brief, reactions | yes | no | no |
| WMT | options_flow, reminders | yes | no | no |
| WSM | reminders, reactions | yes | no | no |
| WULF | options_flow, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AGIG | gap_brief | no | no | no |
| AMBA | gap_brief | yes | no | no |
| ANTA | gap_brief | no | no | no |
| AZI | gap_brief | no | no | no |
| BOXL | gap_brief | no | no | no |
| CHSN | gap_brief | no | no | no |
| CSAI | gap_brief | no | no | no |
| EJH | gap_brief | no | no | no |
| FCHL | gap_brief | no | no | no |
| GMM | gap_brief | no | no | no |
| GNLN | gap_brief | no | no | no |
| INHD | gap_brief | no | no | no |
| INLF | gap_brief | no | no | no |
| INVZ | gap_brief | no | no | no |
| JDZG | gap_brief | no | no | no |
| LAES | gap_brief | no | no | no |
| LASE | gap_brief | no | no | no |
| LICN | gap_brief | no | no | no |
| LQDT | gap_brief | no | no | no |
| MDRN | gap_brief | no | no | no |
| MRKR | gap_brief | no | no | no |
| NCPL | gap_brief | no | no | no |
| NIKI | gap_brief | no | no | no |
| NIVF | gap_brief | no | no | no |
| NKLR | gap_brief | no | no | no |
| QNC | gap_brief | no | no | no |
| RRGB | gap_brief | no | no | no |
| RYTM | gap_brief | yes | no | no |
| RZLV | gap_brief | no | no | no |
| SA | gap_brief | no | no | no |
| SEAT | gap_brief | no | no | no |
| SKYA | gap_brief | no | no | no |
| SOS | gap_brief | no | no | no |
| SPRC | gap_brief | no | no | no |
| SRTM | gap_brief | no | no | no |
| TU | gap_brief | yes | no | no |
| VIVS | gap_brief | no | no | no |
| VZLA | gap_brief | no | no | no |
| WMG | gap_brief | no | no | no |
| YMAT | gap_brief | no | no | no |
| ZOAR | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| ACHR | options_flow | yes | no | no |
| BTG | options_flow | yes | no | no |
| FRMI | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LYG | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MPT | options_flow | no | no | no |
| NFLX | options_flow | yes | no | no |
| NVDA | options_flow | yes | no | no |
| ONDS | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| AAOI | reactions | yes | no | no |
| ABSI | reactions | yes | no | no |
| ADI | reactions | no | no | no |
| ADP | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AGLT | reactions | no | no | no |
| AGX | reactions | yes | no | no |
| AIXA | reactions | no | no | no |
| AKAM | reactions | yes | no | no |
| ALO | reactions | no | no | no |
| AMKR | reactions | yes | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| ART | reactions | no | no | no |
| ASM | reactions | no | no | no |
| ASML | reactions | no | no | no |
| ASST | reactions | yes | no | no |
| ASTS | reactions | yes | no | no |
| ASX | reactions | yes | no | no |
| ATI | reactions | yes | no | no |
| ATM | reactions | no | no | no |
| ATS | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BAB | reactions | no | no | no |
| BB | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BEAN | reactions | no | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BFLY | reactions | yes | no | no |
| BL | reactions | no | no | no |
| BLSH | reactions | yes | no | no |
| BREE | reactions | no | no | no |
| BRUN | reactions | no | no | no |
| BSE | reactions | no | no | no |
| CAKE | reactions | yes | no | no |
| CAMT | reactions | yes | no | no |
| CBRS | reactions | yes | no | no |
| CDNS | reactions | no | no | no |
| CEG | reactions | no | no | no |
| CHKP | reactions | no | no | no |
| CIFR | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| COIN | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRSR | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| CRWV | reactions | yes | no | no |
| CSCO | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DEZ | reactions | no | no | no |
| DT | reactions | no | no | no |
| EMR | reactions | no | no | no |
| ERO | reactions | no | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | no | no | no |
| FFIV | reactions | yes | no | no |
| FG | reactions | no | no | no |
| FIGR | reactions | yes | no | no |
| FIX | reactions | yes | no | no |
| FLNC | reactions | no | no | no |
| FLY | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FRW | reactions | no | no | no |
| FTNT | reactions | yes | no | no |
| FUN | reactions | yes | no | no |
| GENI | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GOOG | reactions | yes | no | no |
| GOOGN | reactions | no | no | no |
| GRAL | reactions | yes | no | no |
| GRE | reactions | no | no | no |
| GS | reactions | no | no | no |
| GWRE | reactions | no | no | no |
| HAFN | reactions | no | no | no |
| HLIT | reactions | no | no | no |
| HRME | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| IBKR | reactions | no | no | no |
| IFCN | reactions | no | no | no |
| IFSH | reactions | no | no | no |
| INIO | reactions | yes | no | no |
| INTC | reactions | yes | no | no |
| INVP | reactions | no | no | no |
| IONQ | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| JCI | reactions | no | no | no |
| JTS | reactions | no | no | no |
| KEOC | reactions | no | no | no |
| KESARPE | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| KRMN | reactions | yes | no | no |
| LFTO | reactions | no | no | no |
| LGN | reactions | yes | no | no |
| LIME | reactions | no | no | no |
| LMND | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| MANU | reactions | no | no | no |
| MCK | reactions | yes | no | no |
| MLX | reactions | no | no | no |
| MOD | reactions | yes | no | no |
| MSTR | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NANO | reactions | no | no | no |
| NOBLE | reactions | no | no | no |
| NTCT | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OHB | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| ORCL | reactions | yes | no | no |
| OROX | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PHM | reactions | no | no | no |
| PL | reactions | yes | no | no |
| PLTR | reactions | yes | no | no |
| POET | reactions | no | no | no |
| POS | reactions | no | no | no |
| PRCT | reactions | yes | no | no |
| PS | reactions | no | no | no |
| PTSP | reactions | no | no | no |
| PWR | reactions | yes | no | no |
| QBTS | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| RBRK | reactions | yes | no | no |
| RIC | reactions | no | no | no |
| RKLB | reactions | yes | no | no |
| RPD | reactions | yes | no | no |
| SATL | reactions | no | no | no |
| SCCO | reactions | no | no | no |
| SDGR | reactions | no | no | no |
| SENA | reactions | no | no | no |
| SFSN | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SHOP | reactions | no | no | no |
| SKYD | reactions | yes | no | no |
| SLR | reactions | no | no | no |
| SNOW | reactions | no | no | no |
| SNPS | reactions | no | no | no |
| SOI | reactions | no | no | no |
| SPOT | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSPG | reactions | no | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TSLA | reactions | yes | no | no |
| TTD | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TTWO | reactions | yes | no | no |
| TWST | reactions | yes | no | no |
| TXN | reactions | no | no | no |
| UPBD | reactions | yes | no | no |
| UUUU | reactions | yes | no | no |
| VEEFIN | reactions | no | no | no |
| VG | reactions | yes | no | no |
| WDC | reactions | yes | no | no |
| WYFI | reactions | no | no | no |
| XETR | reactions | no | no | no |
| XMTR | reactions | yes | no | no |
| ZS | reactions | yes | no | no |
| AU | reminders | no | no | no |
| CVE | reminders | yes | no | no |
| FER | reminders | no | no | no |
| FNV | reminders | no | no | no |
| INTU | reminders | no | no | no |
| KEYS | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| PDD | reminders | yes | no | no |
| ROST | reminders | no | no | no |
| TEVA | reminders | yes | no | no |
| TRI | reminders | no | no | no |
| UI | reminders | no | no | no |
| VIK | reminders | yes | no | no |
| WCN | reminders | no | no | no |
| ATEN | screen | yes | no | yes |
| NUAI | screen | yes | yes | yes |
| S | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

