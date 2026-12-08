# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 294 distinct name(s) across 5 routines; 1163 on the 200-name master board · read-only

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
| `gap_brief` | the 09:00 pre-open gap brief (ntrt) | 54 |
| `options_flow` | the 16:35 unusual-options-flow screen | 38 |
| `reminders` | the 06:00 earnings-reminder watchlist | 7 |
| `reactions` | the 08:00 earnings-reaction scanner | 223 |
| `master board` | the 200-name screen output the tiers are cut from | 1163 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 22 — ABTC, ACRS, AMD, ASST, BMNR, BRUN, BXDC, COIN, CRMD, DRTS |
| options_flow & reactions | 12 — AMD, BMNR, BTDR, CIFR, CRWV, HOOD, IREN, MARA, MU, NBIS |
| gap_brief & options_flow | 6 — AMD, BMNR, FRMI, NBIS, NVDA, TU |
| screen & reactions | 3 — ALM, CBRS, MOD |
| screen & gap_brief | 1 — CGON |
| gap_brief & reminders | 1 — MSTR |
| reminders & reactions | 1 — MSTR |
| screen & options_flow | 0 |
| screen & reminders | 0 |
| options_flow & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 6 |
| 2 | 28 |
| 1 | 260 |

**34 of 294 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AMD | gap_brief, options_flow, reactions | yes | no | no |
| BMNR | gap_brief, options_flow, reactions | yes | no | no |
| MSTR | gap_brief, reminders, reactions | yes | no | no |
| NBIS | gap_brief, options_flow, reactions | yes | no | no |
| NVDA | gap_brief, options_flow, reactions | yes | no | no |
| TU | gap_brief, options_flow, reactions | yes | no | no |
| ABTC | gap_brief, reactions | no | no | no |
| ACRS | gap_brief, reactions | yes | no | no |
| ALM | screen, reactions | yes | no | yes |
| ASST | gap_brief, reactions | yes | no | no |
| BRUN | gap_brief, reactions | no | no | no |
| BTDR | options_flow, reactions | yes | no | no |
| BXDC | gap_brief, reactions | no | no | no |
| CBRS | screen, reactions | yes | yes | yes |
| CGON | screen, gap_brief | yes | yes | yes |
| CIFR | options_flow, reactions | yes | no | no |
| COIN | gap_brief, reactions | yes | no | no |
| CRMD | gap_brief, reactions | no | no | no |
| CRWV | options_flow, reactions | yes | no | no |
| DRTS | gap_brief, reactions | no | no | no |
| FRMI | gap_brief, options_flow | yes | no | no |
| FWDI | gap_brief, reactions | no | no | no |
| HOOD | options_flow, reactions | yes | no | no |
| IREN | options_flow, reactions | yes | no | no |
| LXEO | gap_brief, reactions | no | no | no |
| MARA | options_flow, reactions | yes | no | no |
| MOD | screen, reactions | yes | yes | yes |
| MU | options_flow, reactions | yes | no | no |
| ONDS | gap_brief, reactions | yes | no | no |
| OPTX | gap_brief, reactions | no | no | no |
| POET | gap_brief, reactions | yes | no | no |
| PURR | gap_brief, reactions | yes | no | no |
| SMMT | gap_brief, reactions | yes | no | no |
| SNDK | gap_brief, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AKAN | gap_brief | no | no | no |
| ARCT | gap_brief | no | no | no |
| BGIN | gap_brief | yes | no | no |
| BLDP | gap_brief | no | no | no |
| CHA | gap_brief | no | no | no |
| CLRO | gap_brief | no | no | no |
| CYAB | gap_brief | no | no | no |
| DH | gap_brief | no | no | no |
| DPC | gap_brief | yes | no | no |
| DVLT | gap_brief | no | no | no |
| ECX | gap_brief | no | no | no |
| FAC | gap_brief | no | no | no |
| FCDH | gap_brief | no | no | no |
| FCUV | gap_brief | no | no | no |
| GMM | gap_brief | no | no | no |
| GYRE | gap_brief | no | no | no |
| HIHO | gap_brief | no | no | no |
| IDYA | gap_brief | no | no | no |
| IEP | gap_brief | no | no | no |
| IMC | gap_brief | no | no | no |
| IMRX | gap_brief | no | no | no |
| IRTC | gap_brief | yes | no | no |
| LUNR | gap_brief | yes | no | no |
| MBOT | gap_brief | no | no | no |
| PKE | gap_brief | no | no | no |
| POWW | gap_brief | no | no | no |
| SLDP | gap_brief | no | no | no |
| URGN | gap_brief | yes | no | no |
| WWB | gap_brief | no | no | no |
| ZBAO | gap_brief | no | no | no |
| **MIXED** | options_flow | no | no | no |
| **PUT** | options_flow | no | no | no |
| AAPL | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| DNN | options_flow | yes | no | no |
| GLD | options_flow | no | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| KDP | options_flow | yes | no | no |
| MPT | options_flow | no | no | no |
| MSFT | options_flow | yes | no | no |
| NFLX | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| NU | options_flow | yes | no | no |
| PCG | options_flow | yes | no | no |
| PFE | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SOFI | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| VALE | options_flow | yes | no | no |
| AADX | reactions | no | no | no |
| AAOI | reactions | yes | no | no |
| ABSI | reactions | no | no | no |
| ACAD | reactions | yes | no | no |
| ACCV | reactions | yes | no | no |
| ACE | reactions | no | no | no |
| ACMR | reactions | yes | no | no |
| ADEN | reactions | no | no | no |
| ADI | reactions | no | no | no |
| AEHR | reactions | yes | no | no |
| AEIS | reactions | yes | no | no |
| ALAB | reactions | yes | no | no |
| ALGM | reactions | yes | no | no |
| ALNT | reactions | no | no | no |
| AMAT | reactions | yes | no | no |
| AMKR | reactions | yes | no | no |
| AMPX | reactions | no | no | no |
| AMSC | reactions | no | no | no |
| ANET | reactions | no | no | no |
| APH | reactions | yes | no | no |
| APLD | reactions | yes | no | no |
| APP | reactions | yes | no | no |
| AREA | reactions | no | no | no |
| ASTS | reactions | yes | no | no |
| ATI | reactions | yes | no | no |
| ATS | reactions | no | no | no |
| ATT | reactions | no | no | no |
| AUGO | reactions | yes | no | no |
| AVGO | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| AXTI | reactions | yes | no | no |
| BE | reactions | yes | no | no |
| BELFA | reactions | no | no | no |
| BELFB | reactions | no | no | no |
| BEWI | reactions | no | no | no |
| BFLY | reactions | no | no | no |
| BNC | reactions | no | no | no |
| BSE | reactions | no | no | no |
| BULL | reactions | yes | no | no |
| BW | reactions | no | no | no |
| CAMT | reactions | yes | no | no |
| CB | reactions | yes | no | no |
| CBF | reactions | no | no | no |
| CDLR | reactions | no | no | no |
| CDNS | reactions | no | no | no |
| CECO | reactions | no | no | no |
| CENX | reactions | yes | no | no |
| CFR | reactions | no | no | no |
| CIEN | reactions | yes | no | no |
| CLF | reactions | yes | no | no |
| CLS | reactions | yes | no | no |
| CLSK | reactions | yes | no | no |
| CMB | reactions | no | no | no |
| CNI | reactions | yes | no | no |
| COHR | reactions | yes | no | no |
| COHU | reactions | yes | no | no |
| CORZ | reactions | yes | no | no |
| CRCL | reactions | yes | no | no |
| CRDO | reactions | yes | no | no |
| CRSR | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| CTEK | reactions | no | no | no |
| DAVE | reactions | yes | no | no |
| DELL | reactions | yes | no | no |
| DIOD | reactions | no | no | no |
| DOCN | reactions | yes | no | no |
| DVP | reactions | no | no | no |
| ELD | reactions | no | no | no |
| ENS | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| EPC | reactions | yes | no | no |
| ETN | reactions | no | no | no |
| EXENS | reactions | no | no | no |
| FCX | reactions | yes | no | no |
| FIGR | reactions | yes | no | no |
| FLEX | reactions | yes | no | no |
| FLNC | reactions | no | no | no |
| FLYW | reactions | no | no | no |
| FN | reactions | yes | no | no |
| FORM | reactions | yes | no | no |
| FPS | reactions | yes | no | no |
| FSLY | reactions | yes | no | no |
| GENB | reactions | no | no | no |
| GENO | reactions | no | no | no |
| GEV | reactions | yes | no | no |
| GLW | reactions | yes | no | no |
| GLXY | reactions | yes | no | no |
| GMAB | reactions | yes | no | no |
| GOMX | reactions | no | no | no |
| GPW | reactions | no | no | no |
| GRE | reactions | no | no | no |
| HGH | reactions | no | no | no |
| HLF | reactions | yes | no | no |
| HNSA | reactions | no | no | no |
| HPE | reactions | yes | no | no |
| HUT | reactions | yes | no | no |
| HYMC | reactions | no | no | no |
| IBKR | reactions | no | no | no |
| ICHR | reactions | no | no | no |
| INIO | reactions | yes | no | no |
| INTC | reactions | yes | no | no |
| IOND | reactions | yes | no | no |
| IONQ | reactions | yes | no | no |
| JOBY | reactions | yes | no | no |
| KKR | reactions | no | no | no |
| KLIC | reactions | no | no | no |
| KPGEL | reactions | no | no | no |
| LASR | reactions | no | no | no |
| LFTO | reactions | yes | no | no |
| LGN | reactions | yes | no | no |
| LITE | reactions | yes | no | no |
| LRCX | reactions | yes | no | no |
| LSCC | reactions | yes | no | no |
| LSE | reactions | no | no | no |
| MAIRE | reactions | no | no | no |
| MAZE | reactions | no | no | no |
| MIM | reactions | no | no | no |
| MOL | reactions | no | no | no |
| MP | reactions | yes | no | no |
| MPWR | reactions | yes | no | no |
| MRVL | reactions | yes | no | no |
| MTSI | reactions | yes | no | no |
| MXL | reactions | yes | no | no |
| NAT | reactions | no | no | no |
| NHC | reactions | yes | no | no |
| NMAX | reactions | yes | no | no |
| NOBLE | reactions | no | no | no |
| NUAI | reactions | yes | no | no |
| NVTS | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OMXCOP | reactions | no | no | no |
| ONTO | reactions | yes | no | no |
| ORCL | reactions | yes | no | no |
| OUST | reactions | yes | no | no |
| PDFS | reactions | no | no | no |
| PENG | reactions | yes | no | no |
| PI | reactions | yes | no | no |
| PLAT | reactions | no | no | no |
| PLT | reactions | no | no | no |
| POST | reactions | no | no | no |
| POWI | reactions | no | no | no |
| PWR | reactions | yes | no | no |
| QCOM | reactions | yes | no | no |
| QNT | reactions | yes | no | no |
| QUBT | reactions | no | no | no |
| RDW | reactions | yes | no | no |
| RGTI | reactions | yes | no | no |
| RIOT | reactions | yes | no | no |
| RKLB | reactions | yes | no | no |
| RMBS | reactions | yes | no | no |
| SANM | reactions | yes | no | no |
| SBET | reactions | yes | no | no |
| SCCO | reactions | no | no | no |
| SDGR | reactions | yes | no | no |
| SECZ | reactions | no | no | no |
| SGML | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SITM | reactions | yes | no | no |
| SLR | reactions | no | no | no |
| SMCRT | reactions | no | no | no |
| SMTC | reactions | yes | no | no |
| SNOW | reactions | no | no | no |
| SPK | reactions | no | no | no |
| STDN | reactions | no | no | no |
| STRL | reactions | yes | no | no |
| STX | reactions | yes | no | no |
| SVM | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TEM | reactions | yes | no | no |
| TER | reactions | yes | no | no |
| THL | reactions | no | no | no |
| TRIN | reactions | yes | no | no |
| TSEM | reactions | yes | no | no |
| TXN | reactions | no | no | no |
| UCTT | reactions | yes | no | no |
| USAR | reactions | yes | no | no |
| VECO | reactions | no | no | no |
| VERA | reactions | no | no | no |
| VIAV | reactions | yes | no | no |
| VICR | reactions | yes | no | no |
| VRT | reactions | yes | no | no |
| VSAT | reactions | yes | no | no |
| VSH | reactions | yes | no | no |
| VU | reactions | no | no | no |
| WDC | reactions | yes | no | no |
| WISE | reactions | no | no | no |
| WOLF | reactions | yes | no | no |
| WULF | reactions | yes | no | no |
| WYFI | reactions | no | no | no |
| XETR | reactions | no | no | no |
| XXI | reactions | no | no | no |
| HEI | reminders | yes | no | no |
| IQ | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| POLI.TA | reminders | no | no | no |
| TSN | reminders | yes | no | no |
| UI | reminders | no | no | no |
| ALNY | screen | yes | no | yes |
| CPRI | screen | yes | no | yes |
| FENC | screen | yes | no | yes |
| FOUR | screen | yes | no | yes |
| SENS | screen | yes | no | yes |
| TNDM | screen | yes | no | yes |
| U | screen | yes | no | yes |
| VKTX | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

