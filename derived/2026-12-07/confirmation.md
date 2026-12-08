# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 267 distinct name(s) across 5 routines; 841 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 47 |
| `options_flow` | the 16:35 unusual-options-flow screen | 36 |
| `reminders` | the 06:00 earnings-reminder watchlist | 8 |
| `reactions` | the 08:00 earnings-reaction scanner | 195 |
| `master board` | the 200-name screen output the tiers are cut from | 841 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 15 — BHF, COHR, EPRX, FRHC, GEV, IONQ, LAES, MOD, NLST, QBTS |
| options_flow & reactions | 13 — ANT, INTC, IONQ, IREN, MU, NVDA, ORCL, QBTS, RGTI, SMCI |
| gap_brief & options_flow | 5 — IONQ, QBTS, RGTI, SNDK, TSLA |
| screen & reminders | 1 — RBLX |
| screen & reactions | 1 — RBLX |
| gap_brief & reminders | 1 — ZS |
| reminders & reactions | 1 — RBLX |
| screen & gap_brief | 0 |
| screen & options_flow | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 6 |
| 2 | 19 |
| 1 | 242 |

**25 of 267 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| IONQ | gap_brief, options_flow, reactions | yes | no | no |
| QBTS | gap_brief, options_flow, reactions | yes | no | no |
| RBLX | screen, reminders, reactions | yes | yes | yes |
| RGTI | gap_brief, options_flow, reactions | yes | no | no |
| SNDK | gap_brief, options_flow, reactions | yes | no | no |
| TSLA | gap_brief, options_flow, reactions | yes | no | no |
| ANT | options_flow, reactions | yes | no | no |
| BHF | gap_brief, reactions | no | no | no |
| COHR | gap_brief, reactions | yes | no | no |
| EPRX | gap_brief, reactions | no | no | no |
| FRHC | gap_brief, reactions | yes | no | no |
| GEV | gap_brief, reactions | yes | no | no |
| INTC | options_flow, reactions | yes | no | no |
| IREN | options_flow, reactions | yes | no | no |
| LAES | gap_brief, reactions | yes | no | no |
| MOD | gap_brief, reactions | yes | no | no |
| MU | options_flow, reactions | yes | no | no |
| NLST | gap_brief, reactions | no | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| ORCL | options_flow, reactions | yes | no | no |
| SAIL | gap_brief, reactions | yes | no | no |
| SILC | gap_brief, reactions | no | no | no |
| SMCI | options_flow, reactions | yes | no | no |
| WULF | options_flow, reactions | yes | no | no |
| ZS | gap_brief, reminders | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AVZO | gap_brief | yes | no | no |
| BHFAM | gap_brief | yes | no | no |
| BHFAO | gap_brief | yes | no | no |
| BKV | gap_brief | yes | no | no |
| CNCK | gap_brief | no | no | no |
| CYPH | gap_brief | no | no | no |
| DTIL | gap_brief | no | no | no |
| EMBC | gap_brief | no | no | no |
| EVLV | gap_brief | no | no | no |
| EVMN | gap_brief | yes | no | no |
| FGL | gap_brief | no | no | no |
| FWDI | gap_brief | no | no | no |
| GOVX | gap_brief | no | no | no |
| HQ | gap_brief | no | no | no |
| LSCC | gap_brief | yes | no | no |
| MTA | gap_brief | yes | no | no |
| MWH | gap_brief | yes | no | no |
| NANO | gap_brief | no | no | no |
| NTSK | gap_brief | yes | no | no |
| POAS | gap_brief | no | no | no |
| PUSA | gap_brief | no | no | no |
| QNC | gap_brief | no | no | no |
| QNT | gap_brief | yes | no | no |
| RARE | gap_brief | no | no | no |
| RETO | gap_brief | no | no | no |
| SXTC | gap_brief | no | no | no |
| TWG | gap_brief | yes | no | no |
| WFF | gap_brief | no | no | no |
| WRN | gap_brief | no | no | no |
| YMAT | gap_brief | no | no | no |
| ZCMD | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| **MIXED** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BTG | options_flow | yes | no | no |
| CDE | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| LYG | options_flow | yes | no | no |
| MARA | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIG | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SMR | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| AAOI | reactions | yes | no | no |
| AAON | reactions | yes | no | no |
| ABSI | reactions | no | no | no |
| ABVX | reactions | yes | no | no |
| ACLS | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| ADIG | reactions | no | no | no |
| AEHR | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| AEL | reactions | no | no | no |
| ALAB | reactions | yes | no | no |
| ALM | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMBA | reactions | yes | no | no |
| AMBQ | reactions | no | no | no |
| AMD | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMPX | reactions | no | no | no |
| AMSC | reactions | no | no | no |
| ANET | reactions | yes | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| APR | reactions | no | no | no |
| ASPI | reactions | no | no | no |
| ASX | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| AVGO | reactions | yes | no | no |
| AXTI | reactions | yes | no | no |
| AZT | reactions | no | no | no |
| BE | reactions | yes | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BITTI | reactions | no | no | no |
| BMNR | reactions | yes | no | no |
| CAMT | reactions | no | no | no |
| CBRS | reactions | yes | no | no |
| CHKP | reactions | yes | no | no |
| CIEN | reactions | yes | no | no |
| CIFR | reactions | yes | no | no |
| CLAV | reactions | no | no | no |
| CLS | reactions | yes | no | no |
| COHU | reactions | no | no | no |
| CON | reactions | no | no | no |
| CORZ | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRS | reactions | yes | no | no |
| CRWV | reactions | yes | no | no |
| DBG | reactions | no | no | no |
| DELL | reactions | yes | no | no |
| DFENS | reactions | no | no | no |
| DIG | reactions | no | no | no |
| DIOD | reactions | no | no | no |
| DOLLEX | reactions | no | no | no |
| DRO | reactions | no | no | no |
| ECG | reactions | yes | no | no |
| ELV | reactions | no | no | no |
| ENA | reactions | no | no | no |
| ENEA | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| EROC | reactions | no | no | no |
| ETN | reactions | no | no | no |
| FBU | reactions | no | no | no |
| FCG | reactions | no | no | no |
| FIX | reactions | yes | no | no |
| FLEX | reactions | yes | no | no |
| FLYW | reactions | yes | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FRO | reactions | yes | no | no |
| GFS | reactions | no | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GMAB | reactions | yes | no | no |
| GNS | reactions | no | no | no |
| GOOGM | reactions | no | no | no |
| GRE | reactions | no | no | no |
| GTK | reactions | no | no | no |
| GUBRA | reactions | no | no | no |
| HNSA | reactions | no | no | no |
| HUT | reactions | yes | no | no |
| IBM | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| IESC | reactions | yes | no | no |
| IFX | reactions | no | no | no |
| INA | reactions | no | no | no |
| INIO | reactions | yes | no | no |
| INOD | reactions | no | no | no |
| IQMX | reactions | no | no | no |
| JCI | reactions | no | no | no |
| JSW | reactions | no | no | no |
| KESKOB | reactions | no | no | no |
| KLAC | reactions | yes | no | no |
| LABA | reactions | no | no | no |
| LITE | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| MCHP | reactions | yes | no | no |
| META | reactions | yes | no | no |
| METAM | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MKSI | reactions | yes | no | no |
| MP | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| MYRG | reactions | no | no | no |
| NBIS | reactions | yes | no | no |
| NDR | reactions | no | no | no |
| NN | reactions | no | no | no |
| NSIT | reactions | yes | no | no |
| NVMI | reactions | no | no | no |
| NVTS | reactions | yes | no | no |
| NXPI | reactions | no | no | no |
| NYSE | reactions | no | no | no |
| OCUL | reactions | no | no | no |
| ON | reactions | yes | no | no |
| ONTO | reactions | yes | no | no |
| ORSTED | reactions | no | no | no |
| OUST | reactions | yes | no | no |
| PANW | reactions | yes | no | no |
| PCELL | reactions | no | no | no |
| PDFS | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PFD | reactions | no | no | no |
| PI | reactions | yes | no | no |
| PLAB | reactions | no | no | no |
| PLPC | reactions | no | no | no |
| PLXS | reactions | no | no | no |
| POWL | reactions | yes | no | no |
| QUBT | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RMKO | reactions | no | no | no |
| SANM | reactions | yes | no | no |
| SATA | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SHAZ | reactions | yes | no | no |
| SHOP | reactions | yes | no | no |
| SMTC | reactions | yes | no | no |
| SNEX | reactions | yes | no | no |
| SSE | reactions | no | no | no |
| STRD | reactions | no | no | no |
| STRK | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TER | reactions | yes | no | no |
| TKMS | reactions | no | no | no |
| TPRO | reactions | no | no | no |
| TSEM | reactions | yes | no | no |
| TTMI | reactions | yes | no | no |
| TWST | reactions | yes | no | no |
| TXN | reactions | no | no | no |
| UCTT | reactions | no | no | no |
| UEC | reactions | yes | no | no |
| USAR | reactions | yes | no | no |
| UUUU | reactions | yes | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VONN | reactions | no | no | no |
| VPK | reactions | no | no | no |
| VRT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| VWS | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WOLF | reactions | yes | no | no |
| WPH | reactions | no | no | no |
| XE | reactions | yes | no | no |
| XETR | reactions | no | no | no |
| ZAA | reactions | no | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| RVMD | reminders | no | no | no |
| UI | reminders | yes | no | no |
| WCN | reminders | no | no | no |
| AKAM | screen | yes | yes | yes |
| ALVO | screen | yes | no | yes |
| AMC | screen | yes | no | yes |
| BAH | screen | yes | no | yes |
| DFTX | screen | yes | no | yes |
| DOCU | screen | yes | no | yes |
| ETON | screen | yes | yes | yes |
| NP | screen | yes | no | yes |
| PBLS | screen | yes | yes | yes |
| PD | screen | yes | no | yes |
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

