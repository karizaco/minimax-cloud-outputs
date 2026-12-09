# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-09 · **Covers:** 222 distinct name(s) across 5 routines; 902 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 44 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 11 |
| `reactions` | the 08:00 earnings-reaction scanner | 136 |
| `master board` | the 200-name screen output the tiers are cut from | 902 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 12 — BKV, COGT, DBI, EIKN, JLHL, LIME, MEI, OCUL, OLLI, THO |
| screen & gap_brief | 2 — LAES, RBLX |
| gap_brief & options_flow | 2 — IMUX, SAIL |
| screen & reminders | 1 — RBLX |
| screen & reactions | 1 — MOD |
| gap_brief & reminders | 1 — RBLX |
| options_flow & reactions | 1 — CRWV |
| screen & options_flow | 0 |
| options_flow & reminders | 0 |
| reminders & reactions | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 1 |
| 2 | 17 |
| 1 | 204 |

**18 of 222 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| RBLX | screen, gap_brief, reminders | yes | yes | yes |
| BKV | gap_brief, reactions | yes | no | no |
| COGT | gap_brief, reactions | yes | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| DBI | gap_brief, reactions | no | no | no |
| EIKN | gap_brief, reactions | no | no | no |
| IMUX | gap_brief, options_flow | no | no | no |
| JLHL | gap_brief, reactions | no | no | no |
| LAES | screen, gap_brief | yes | yes | yes |
| LIME | gap_brief, reactions | no | no | no |
| MEI | gap_brief, reactions | yes | no | no |
| MOD | screen, reactions | yes | yes | yes |
| OCUL | gap_brief, reactions | no | no | no |
| OLLI | gap_brief, reactions | no | no | no |
| SAIL | gap_brief, options_flow | yes | no | no |
| THO | gap_brief, reactions | no | no | no |
| TOL | gap_brief, reactions | no | no | no |
| USNA | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AENT | gap_brief | no | no | no |
| AHRT | gap_brief | no | no | no |
| AKAM | gap_brief | yes | no | no |
| ARTNA | gap_brief | no | no | no |
| ASO | gap_brief | no | no | no |
| ATER | gap_brief | no | no | no |
| AUID | gap_brief | yes | no | no |
| BMM | gap_brief | no | no | no |
| CRE | gap_brief | no | no | no |
| CTEV | gap_brief | no | no | no |
| CTMX | gap_brief | no | no | no |
| CYTK | gap_brief | no | no | no |
| DFH | gap_brief | no | no | no |
| ETON | gap_brief | yes | no | no |
| FVN | gap_brief | no | no | no |
| GYRE | gap_brief | no | no | no |
| HNRG | gap_brief | no | no | no |
| IMCC | gap_brief | no | no | no |
| JYD | gap_brief | no | no | no |
| KNOP | gap_brief | yes | no | no |
| KNX | gap_brief | no | no | no |
| LTH | gap_brief | yes | no | no |
| PBLS | gap_brief | yes | no | no |
| PTIV | gap_brief | no | no | no |
| SD | gap_brief | no | no | no |
| STAK | gap_brief | no | no | no |
| SXTC | gap_brief | no | no | no |
| TWG | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| ANT | options_flow | yes | no | no |
| AUR | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| CDE | options_flow | yes | no | no |
| CMCSA | options_flow | yes | no | no |
| CSCO | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| HL | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MARA | options_flow | yes | no | no |
| MSFT | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| NVDA | options_flow | yes | no | no |
| ORCL | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TLT | options_flow | no | no | no |
| TSLA | options_flow | yes | no | no |
| WULF | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| AAON | reactions | yes | no | no |
| ACCV | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| ACP | reactions | no | no | no |
| AEHR | reactions | yes | no | no |
| ALAB | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| AMAT | reactions | yes | no | no |
| AMD | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMRC | reactions | no | no | no |
| ANET | reactions | yes | no | no |
| ANTIN | reactions | no | no | no |
| APLD | reactions | yes | no | no |
| ASTR | reactions | no | no | no |
| ASX | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BAH | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BEKB | reactions | no | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BHVN | reactions | yes | no | no |
| BITTI | reactions | no | no | no |
| BO | reactions | no | no | no |
| BOKUS | reactions | no | no | no |
| BSE | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CHG | reactions | no | no | no |
| CKF | reactions | no | no | no |
| CLS | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRS | reactions | yes | no | no |
| DOCN | reactions | yes | no | no |
| DOID | reactions | no | no | no |
| DUE | reactions | no | no | no |
| ECG | reactions | yes | no | no |
| ECH | reactions | no | no | no |
| FLEX | reactions | yes | no | no |
| FRNM | reactions | no | no | no |
| FRVO | reactions | yes | no | no |
| FTNT | reactions | yes | no | no |
| FUTR | reactions | no | no | no |
| GAW | reactions | no | no | no |
| GFS | reactions | no | no | no |
| GIL | reactions | no | no | no |
| GLXY | reactions | yes | no | no |
| HPE | reactions | yes | no | no |
| HUNT | reactions | no | no | no |
| IDEX | reactions | no | no | no |
| III | reactions | no | no | no |
| INOD | reactions | no | no | no |
| INTC | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| IREN | reactions | yes | no | no |
| KLAC | reactions | yes | no | no |
| KRMN | reactions | yes | no | no |
| LEU | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LUNR | reactions | yes | no | no |
| MADAME | reactions | no | no | no |
| MDV | reactions | no | no | no |
| META | reactions | yes | no | no |
| MIM | reactions | no | no | no |
| MMT | reactions | no | no | no |
| MRVL | reactions | yes | no | no |
| MTZ | reactions | yes | no | no |
| MU | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NBIS | reactions | yes | no | no |
| NN | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| NZX | reactions | no | no | no |
| OCDO | reactions | no | no | no |
| OCL | reactions | no | no | no |
| OHB | reactions | no | no | no |
| OKLO | reactions | yes | no | no |
| OKTA | reactions | yes | no | no |
| OMXCOP | reactions | no | no | no |
| ONTO | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PCAR | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PL | reactions | yes | no | no |
| RBRK | reactions | yes | no | no |
| REACH | reactions | no | no | no |
| RIOT | reactions | yes | no | no |
| RUG | reactions | no | no | no |
| RUSTA | reactions | no | no | no |
| RYM | reactions | no | no | no |
| SEI | reactions | yes | no | no |
| SENSO | reactions | no | no | no |
| SEYE | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SITM | reactions | yes | no | no |
| SM | reactions | yes | no | no |
| SOI | reactions | no | no | no |
| SPM | reactions | no | no | no |
| SSE | reactions | no | no | no |
| SSPG | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| SUM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TKA | reactions | no | no | no |
| TMC | reactions | yes | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| UCTT | reactions | no | no | no |
| VIA | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WTC | reactions | no | no | no |
| XE | reactions | yes | no | no |
| XPLRA | reactions | no | no | no |
| ZBIO | reactions | yes | no | no |
| AZO | reminders | no | no | no |
| CASY | reminders | no | no | no |
| HEI | reminders | no | no | no |
| LULU | reminders | yes | no | no |
| NTRA | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| SNPS | reminders | yes | no | no |
| UI | reminders | yes | no | no |
| WCN | reminders | no | no | no |
| ZS | reminders | yes | no | no |
| CELH | screen | yes | yes | yes |
| CHTR | screen | yes | yes | yes |
| CRTO | screen | yes | no | yes |
| NUAI | screen | yes | yes | yes |
| OOMA | screen | yes | no | yes |
| SENS | screen | yes | no | yes |
| SEZL | screen | yes | no | yes |
| SMWB | screen | yes | no | yes |
| WGS | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

