# Confirmation — how many routines saw each name

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv, ntrt/<date>.md, options-flow/<date>.md, earnings/<date>-{reminders,reactions}.md (no source file is modified) · **Built:** 2026-12-28 · **Covers:** 189 distinct name(s) across 5 routines; 896 on the 200-name master board · read-only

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
| `options_flow` | the 16:35 unusual-options-flow screen | 41 |
| `reminders` | the 06:00 earnings-reminder watchlist | 9 |
| `reactions` | the 08:00 earnings-reaction scanner | 111 |
| `master board` | the 200-name screen output the tiers are cut from | 896 |

The master board is not one of the five - it is the population the sweep's
tiers are cut from, and it is the baseline for how much overlap a
similarly-sized list would show by chance.

## Where the routines agree

| Pair | Shared names |
|---|---|
| gap_brief & reactions | 18 — AGXI, ASPN, ASST, ATEN, AVAV, CHWY, DNTH, GLOO, LULU, MAMA |
| screen & reactions | 5 — FSLY, FTNT, OC, RPD, SAIL |
| options_flow & reactions | 4 — CHWY, MOD, MSFT, NVDA |
| screen & gap_brief | 2 — CHTR, SAIL |
| gap_brief & options_flow | 2 — CHWY, MOD |
| gap_brief & reminders | 1 — RBLX |
| options_flow & reminders | 1 — AVGO |
| reminders & reactions | 1 — ZS |
| screen & options_flow | 0 |
| screen & reminders | 0 |

## How many routines saw each name

| Routines that saw the name | Names |
|---|---|
| 3 | 3 |
| 2 | 25 |
| 1 | 161 |

**28 of 189 name(s) were seen by two or more routines.** The rest were seen
by exactly one, and which one is in the table below.

## Names seen by more than one routine

| Ticker | Routines | On master board | Tier-A | Focus |
|---|---|---|---|---|
| CHWY | gap_brief, options_flow, reactions | yes | no | no |
| MOD | gap_brief, options_flow, reactions | yes | no | no |
| SAIL | screen, gap_brief, reactions | yes | yes | yes |
| AGXI | gap_brief, reactions | no | no | no |
| ASPN | gap_brief, reactions | no | no | no |
| ASST | gap_brief, reactions | yes | no | no |
| ATEN | gap_brief, reactions | yes | no | no |
| AVAV | gap_brief, reactions | yes | no | no |
| AVGO | options_flow, reminders | yes | no | no |
| CHTR | screen, gap_brief | yes | yes | yes |
| DNTH | gap_brief, reactions | yes | no | no |
| FSLY | screen, reactions | yes | yes | yes |
| FTNT | screen, reactions | yes | yes | yes |
| GLOO | gap_brief, reactions | no | no | no |
| LULU | gap_brief, reactions | yes | no | no |
| MAMA | gap_brief, reactions | yes | no | no |
| MBX | gap_brief, reactions | yes | no | no |
| MSFT | options_flow, reactions | yes | no | no |
| NAVN | gap_brief, reactions | yes | no | no |
| NRIX | gap_brief, reactions | yes | no | no |
| NVDA | options_flow, reactions | yes | no | no |
| OC | screen, reactions | yes | no | yes |
| ORA | gap_brief, reactions | no | no | no |
| PLAB | gap_brief, reactions | no | no | no |
| RBLX | gap_brief, reminders | yes | no | no |
| RPD | screen, reactions | yes | no | yes |
| WOOF | gap_brief, reactions | no | no | no |
| ZS | reminders, reactions | yes | no | no |

## Names seen by exactly one routine

| Ticker | Routine | On master board | Tier-A | Focus |
|---|---|---|---|---|
| AUID | gap_brief | no | no | no |
| BLCO | gap_brief | no | no | no |
| CBIO | gap_brief | yes | no | no |
| CELH | gap_brief | yes | no | no |
| CNCK | gap_brief | no | no | no |
| DRMA | gap_brief | no | no | no |
| GDHG | gap_brief | no | no | no |
| HELE | gap_brief | no | no | no |
| HVT.A | gap_brief | no | no | no |
| INSW | gap_brief | no | no | no |
| JILL | gap_brief | no | no | no |
| JTAI | gap_brief | no | no | no |
| LAES | gap_brief | yes | no | no |
| MDGL | gap_brief | yes | no | no |
| MOBX | gap_brief | no | no | no |
| NUAI | gap_brief | yes | no | no |
| PALI | gap_brief | no | no | no |
| PPIH | gap_brief | no | no | no |
| PURR | gap_brief | yes | no | no |
| RITR | gap_brief | yes | no | no |
| SENS | gap_brief | yes | no | no |
| SRTA | gap_brief | no | no | no |
| SRTM | gap_brief | no | no | no |
| SXTC | gap_brief | no | no | no |
| TANH | gap_brief | no | no | no |
| UPLD | gap_brief | no | no | no |
| ZOAR | gap_brief | no | no | no |
| **CALL** | options_flow | no | no | no |
| AAL | options_flow | yes | no | no |
| AAPL | options_flow | yes | no | no |
| AGNC | options_flow | yes | no | no |
| AMC | options_flow | yes | no | no |
| AMZN | options_flow | yes | no | no |
| ANT | options_flow | yes | no | no |
| APLD | options_flow | yes | no | no |
| BAC | options_flow | yes | no | no |
| BBD | options_flow | no | no | no |
| BMNR | options_flow | yes | no | no |
| CIFR | options_flow | yes | no | no |
| CMCSA | options_flow | yes | no | no |
| CRWV | options_flow | yes | no | no |
| CSCO | options_flow | yes | no | no |
| GOOGL | options_flow | yes | no | no |
| GRAB | options_flow | no | no | no |
| HL | options_flow | yes | no | no |
| INTC | options_flow | yes | no | no |
| IREN | options_flow | yes | no | no |
| ITUB | options_flow | yes | no | no |
| IWM | options_flow | no | no | no |
| MARA | options_flow | yes | no | no |
| MSTR | options_flow | yes | no | no |
| MU | options_flow | yes | no | no |
| NIO | options_flow | no | no | no |
| NU | options_flow | yes | no | no |
| PATH | options_flow | yes | no | no |
| PLUG | options_flow | yes | no | no |
| RIVN | options_flow | yes | no | no |
| RKT | options_flow | yes | no | no |
| SMCI | options_flow | yes | no | no |
| SNAP | options_flow | yes | no | no |
| SPCX | options_flow | yes | no | no |
| STLA | options_flow | yes | no | no |
| TSLA | options_flow | yes | no | no |
| AAON | reactions | yes | no | no |
| ABVX | reactions | yes | no | no |
| ACCV | reactions | yes | no | no |
| AEHR | reactions | yes | no | no |
| AEM | reactions | no | no | no |
| AMPL | reactions | yes | no | no |
| ANNX | reactions | no | no | no |
| ASM | reactions | no | no | no |
| ASX | reactions | yes | no | no |
| AVEX | reactions | yes | no | no |
| AWX | reactions | no | no | no |
| BEKS | reactions | no | no | no |
| BHVN | reactions | no | no | no |
| BLSH | reactions | no | no | no |
| CAF | reactions | no | no | no |
| CDNS | reactions | yes | no | no |
| CNU | reactions | no | no | no |
| COHR | reactions | yes | no | no |
| COLUM | reactions | no | no | no |
| CPS | reactions | no | no | no |
| CRWD | reactions | yes | no | no |
| DDOG | reactions | yes | no | no |
| DFENS | reactions | no | no | no |
| DOCN | reactions | yes | no | no |
| ELV | reactions | no | no | no |
| ENTG | reactions | yes | no | no |
| EROC | reactions | yes | no | no |
| FROG | reactions | yes | no | no |
| GENB | reactions | no | no | no |
| GIL | reactions | no | no | no |
| GME | reactions | yes | no | no |
| GSF | reactions | no | no | no |
| HLG | reactions | no | no | no |
| IHP | reactions | no | no | no |
| IP | reactions | yes | no | no |
| IQMX | reactions | no | no | no |
| KMAR | reactions | no | no | no |
| LMGAB | reactions | no | no | no |
| LSE | reactions | no | no | no |
| LYFT | reactions | yes | no | no |
| MDV | reactions | no | no | no |
| MEDCL | reactions | no | no | no |
| MMIX | reactions | no | no | no |
| MRO | reactions | no | no | no |
| NANO | reactions | yes | no | no |
| NCOD | reactions | no | no | no |
| NEX | reactions | no | no | no |
| NIITMTS | reactions | no | no | no |
| NLST | reactions | no | no | no |
| NSE | reactions | no | no | no |
| NST | reactions | no | no | no |
| NXT | reactions | yes | no | no |
| NYSE | reactions | no | no | no |
| OBX | reactions | no | no | no |
| OKTA | reactions | yes | no | no |
| OMXCOP | reactions | no | no | no |
| OMXSTO | reactions | no | no | no |
| OPRA | reactions | no | no | no |
| ORCHASP | reactions | no | no | no |
| PANW | reactions | yes | no | no |
| PDX | reactions | no | no | no |
| PHM | reactions | yes | no | no |
| PKN | reactions | no | no | no |
| RBF | reactions | no | no | no |
| RBRK | reactions | yes | no | no |
| REGN | reactions | no | no | no |
| RSI | reactions | yes | no | no |
| SAX | reactions | no | no | no |
| SEDG | reactions | yes | no | no |
| SENSO | reactions | no | no | no |
| SET | reactions | no | no | no |
| SGX | reactions | no | no | no |
| SLM | reactions | no | no | no |
| SNDK | reactions | yes | no | no |
| SNPS | reactions | yes | no | no |
| SNT | reactions | no | no | no |
| SSE | reactions | no | no | no |
| STI | reactions | no | no | no |
| SZSE | reactions | no | no | no |
| TADAWUL | reactions | no | no | no |
| TENB | reactions | yes | no | no |
| UBER | reactions | yes | no | no |
| VGL | reactions | no | no | no |
| VICO | reactions | no | no | no |
| WEIR | reactions | no | no | no |
| XETR | reactions | no | no | no |
| ADBE | reminders | yes | no | no |
| HEI | reminders | no | no | no |
| NTRA | reminders | yes | no | no |
| RPRX | reminders | no | no | no |
| UI | reminders | yes | no | no |
| WCN | reminders | no | no | no |
| APP | screen | yes | yes | yes |
| EXTR | screen | yes | no | yes |
| FRHC | screen | yes | no | yes |
| LUMN | screen | yes | yes | yes |
| QNST | screen | yes | no | yes |
| UNFI | screen | yes | no | yes |

## Method and caveats

| Field | Value |
|---|---|
| Sources | 5 families, listed above |
| Ticker extraction | the first ticker-shaped cell of every markdown table row, and the ticker column of every CSV |
| Counts | per family, per name; a name can be in a family's set even if that family listed it in a table the reader would skip |

**What this does not say.** It does not say the routines are wrong, and it
does not say a name seen once is a better or worse setup. It says the repo
currently contains no artifact that would tell you either.

