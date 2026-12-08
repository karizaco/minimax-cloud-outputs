# Gap reconciliation — 2026-11-27 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-27-reactions.md` and `us-eod/2026-11-27.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 231 PRE_GAP name(s) tagged at the 2026-11-27 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 96% (167 of 174 names): the morning
>    file's `Close` column matches the `2026-11-25` settled closes, so the morning gap
>    resolves into the `2026-11-27` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 57 of 231 PRE_GAP name(s) have no settled row in the 2026-11-27 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3617 of 4902 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 83 | same sign, settled move larger than the morning gap |
| `held` | 58 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 23 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 9 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 57 | no settled row for this name in the session file |
| **total** | **231** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-27` |
| Prior session (the `Close` column) | `2026-11-25` |
| Settled session joined to | `2026-11-27` |
| Prior-session match rate | 96% (167 of 174) |
| Verified | yes |

The reactions file's `Ref close` / `Ref asof` columns are the base of its `Chg %`
column — the prior session's own change — and are **not** the base of the
pre-market column. Using them to pick the session dates the join two sessions
early and turns held gaps into false reversals; that error was found and fixed
before this artifact was first published.

## Every PRE_GAP name

Sorted by the magnitude of the morning gap. Every row the scanner tagged
`PRE_GAP` is here, including the ones it did not look up a catalyst for.

| Ticker | Pre-mkt % | Open gap % | Settled chg % | Outcome | Catalyst | US access |
|---|---|---|---|---|---|---|
| XP | +17.80 | — | — | `no_close` | not_looked_up | US-listed |
| INTR | +14.21 | — | — | `no_close` | not_looked_up | US-listed |
| STNE | +14.12 | — | — | `no_close` | not_looked_up | US-listed |
| VERA | +14.00 | +15.66 | +16.14 | `extended` | not_looked_up | US-listed |
| PICS | +12.55 | — | — | `no_close` | not_looked_up | US-listed |
| PAGS | +11.04 | — | — | `no_close` | not_looked_up | US-listed |
| AGLT | +10.02 | +5.55 | +2.46 | `faded` | not_looked_up | US-listed |
| AXTI | +9.47 | +8.57 | +13.73 | `extended` | not_looked_up | US-listed |
| NU | +9.47 | — | — | `no_close` | not_looked_up | US-listed |
| AAOI | +9.24 | +9.72 | +10.48 | `extended` | not_looked_up | US-listed |
| ALVO | -9.03 | — | — | `no_close` | not_looked_up | US-listed |
| AYA | +8.76 | — | — | `no_close` | not_looked_up | US-listed |
| ASM | +8.71 | — | — | `no_close` | not_looked_up | US-listed |
| HYMC | +8.60 | +8.09 | +14.94 | `extended` | not_looked_up | US-listed |
| SCZM | +8.52 | — | — | `no_close` | not_looked_up | US-listed |
| SERV | +8.49 | +6.99 | +6.99 | `held` | not_looked_up | US-listed |
| GLXY | +8.29 | +8.82 | +1.12 | `faded` | not_looked_up | US-listed |
| UUUU | +8.25 | +9.13 | +9.99 | `extended` | not_looked_up | US-listed |
| NG | +8.21 | +5.24 | +1.72 | `faded` | not_looked_up | US-listed |
| COHR | +8.06 | +7.64 | +14.12 | `extended` | not_looked_up | US-listed |
| LITE | +8.05 | +8.02 | +7.97 | `held` | not_looked_up | US-listed |
| EXK | +7.98 | — | — | `no_close` | not_looked_up | US-listed |
| IREN | +7.94 | — | — | `no_close` | not_looked_up | US-listed |
| BTDR | +7.87 | — | — | `no_close` | not_looked_up | US-listed |
| DC | +7.76 | +4.85 | +11.37 | `extended` | not_looked_up | US-listed |
| CRML | +7.75 | — | — | `no_close` | not_looked_up | US-listed |
| LPTH | +7.72 | +6.37 | +10.77 | `extended` | not_looked_up | US-listed |
| PURR | +7.69 | +8.10 | +5.26 | `held` | not_looked_up | US-listed |
| MUX | +7.67 | — | — | `no_close` | not_looked_up | US-listed |
| VRTX | -7.64 | -8.28 | -5.23 | `held` | not_looked_up | US-listed |
| NBIS | +7.54 | — | — | `no_close` | not_looked_up | US-listed |
| AUGO | +7.53 | — | +8.18 | `extended` | not_looked_up | US-listed |
| ACMR | +7.50 | +8.47 | +7.79 | `extended` | not_looked_up | US-listed |
| TTMI | +7.44 | +5.83 | +8.58 | `extended` | not_looked_up | US-listed |
| SATL | +7.33 | — | — | `no_close` | not_looked_up | US-listed |
| AG | +7.30 | — | — | `no_close` | not_looked_up | US-listed |
| BE | +7.26 | +5.49 | +6.61 | `held` | not_looked_up | US-listed |
| POET | +7.26 | — | — | `no_close` | not_looked_up | US-listed |
| AEHR | +7.17 | — | +5.21 | `held` | not_looked_up | US-listed |
| SHAZ | +7.14 | — | +3.41 | `faded` | not_looked_up | US-listed |
| UAMY | +7.08 | +7.03 | +2.72 | `faded` | not_looked_up | US-listed |
| MXL | +7.06 | — | +6.61 | `held` | not_looked_up | US-listed |
| LUNR | +7.05 | +6.62 | +9.41 | `extended` | not_looked_up | US-listed |
| ALAB | +7.03 | +5.10 | +8.67 | `extended` | not_looked_up | US-listed |
| SVM | +7.01 | — | — | `no_close` | not_looked_up | US-listed |
| DNA | +6.95 | +3.42 | +3.98 | `held` | not_looked_up | US-listed |
| SA | +6.90 | — | — | `no_close` | not_looked_up | US-listed |
| TGB | +6.89 | — | — | `no_close` | not_looked_up | US-listed |
| PAX | +6.84 | — | — | `no_close` | not_looked_up | US-listed |
| AMPX | +6.82 | +5.53 | +8.34 | `extended` | not_looked_up | US-listed |
| MELI | +6.73 | — | — | `no_close` | not_looked_up | US-listed |
| APLD | +6.66 | +5.86 | +5.70 | `held` | not_looked_up | US-listed |
| ALM | +6.64 | — | — | `no_close` | not_looked_up | US-listed |
| NVTS | +6.62 | +6.91 | +6.76 | `held` | not_looked_up | US-listed |
| MRVL | +6.60 | +6.49 | +7.33 | `extended` | not_looked_up | US-listed |
| WULF | +6.56 | +4.99 | +7.38 | `extended` | not_looked_up | US-listed |
| CIFR | +6.53 | +4.63 | +3.08 | `faded` | not_looked_up | US-listed |
| ARIS | +6.52 | — | — | `no_close` | not_looked_up | US-listed |
| CDE | +6.47 | +5.37 | +8.77 | `extended` | not_looked_up | US-listed |
| INFQ | +6.47 | +2.48 | +9.20 | `extended` | not_looked_up | US-listed |
| SMR | +6.46 | +5.54 | +6.92 | `extended` | not_looked_up | US-listed |
| BW | +6.42 | +5.76 | +9.10 | `extended` | not_looked_up | US-listed |
| ONDS | +6.41 | +6.79 | +5.13 | `held` | not_looked_up | US-listed |
| OUST | +6.40 | +6.71 | +9.51 | `extended` | not_looked_up | US-listed |
| HL | +6.39 | +5.95 | +7.63 | `extended` | not_looked_up | US-listed |
| PPTA | +6.38 | +6.51 | +9.99 | `extended` | not_looked_up | US-listed |
| WDC | +6.35 | +4.99 | +7.19 | `extended` | not_looked_up | US-listed |
| STX | +6.33 | +4.66 | +7.92 | `extended` | not_looked_up | US-listed |
| VZLA | +6.29 | — | — | `no_close` | not_looked_up | US-listed |
| TSEM | +6.27 | — | — | `no_close` | not_looked_up | US-listed |
| EGO | +6.25 | — | — | `no_close` | not_looked_up | US-listed |
| FLY | +6.23 | +6.39 | +7.17 | `extended` | not_looked_up | US-listed |
| CRDO | +6.21 | +3.93 | +8.24 | `extended` | not_looked_up | US-listed |
| IAG | +6.16 | — | — | `no_close` | not_looked_up | US-listed |
| WOLF | +6.13 | — | +4.07 | `held` | not_looked_up | US-listed |
| EQX | +6.12 | — | — | `no_close` | not_looked_up | US-listed |
| ASST | +6.09 | — | +4.28 | `held` | not_looked_up | US-listed |
| TER | +6.06 | +4.62 | +5.09 | `held` | not_looked_up | US-listed |
| PAAS | +6.05 | — | — | `no_close` | not_looked_up | US-listed |
| SSRM | +6.03 | +4.96 | +7.22 | `extended` | not_looked_up | US-listed |
| STLA | +6.01 | — | — | `no_close` | not_looked_up | US-listed |
| QBTS | +6.00 | +5.71 | +8.29 | `extended` | not_looked_up | US-listed |
| HUT | +5.98 | +5.65 | +7.43 | `extended` | not_looked_up | US-listed |
| CLSK | +5.97 | +4.63 | -0.58 | `reversed` | sourced | US-listed |
| SMTC | +5.88 | — | +4.77 | `held` | sourced | US-listed |
| PL | +5.86 | +5.46 | +5.65 | `held` | not_looked_up | US-listed |
| XE | +5.84 | +5.23 | +1.09 | `faded` | not_looked_up | US-listed |
| PENG | +5.81 | +5.24 | +6.26 | `extended` | not_looked_up | US-listed |
| UEC | +5.80 | +6.16 | +5.81 | `held` | not_looked_up | US-listed |
| MU | +5.78 | +4.82 | +7.60 | `extended` | not_looked_up | US-listed |
| SKE | +5.78 | — | — | `no_close` | not_looked_up | US-listed |
| KGC | +5.75 | — | — | `no_close` | not_looked_up | US-listed |
| FPS | +5.74 | — | +4.47 | `held` | not_looked_up | US-listed |
| FCEL | +5.70 | +6.32 | +7.53 | `extended` | not_looked_up | US-listed |
| FSM | +5.68 | — | — | `no_close` | not_looked_up | US-listed |
| LRCX | +5.65 | +4.54 | +4.16 | `held` | not_looked_up | US-listed |
| NNE | +5.62 | +7.62 | +7.74 | `extended` | not_looked_up | US-listed |
| SEI | +5.62 | +5.24 | +6.05 | `extended` | not_looked_up | US-listed |
| CRWV | +5.61 | +2.91 | +3.71 | `held` | not_looked_up | US-listed |
| LWLG | +5.58 | +4.46 | +8.74 | `extended` | not_looked_up | US-listed |
| BETA | +5.54 | +4.09 | +4.70 | `held` | not_looked_up | US-listed |
| WYFI | +5.54 | +5.38 | +1.23 | `faded` | not_looked_up | US-listed |
| AMKR | +5.53 | +4.62 | +7.21 | `extended` | not_looked_up | US-listed |
| CLS | +5.50 | — | — | `no_close` | not_looked_up | US-listed |
| AAUC | +5.48 | — | — | `no_close` | not_looked_up | US-listed |
| AEM | +5.46 | — | — | `no_close` | not_looked_up | US-listed |
| USAR | +5.46 | — | +1.75 | `faded` | not_looked_up | US-listed |
| CORZ | +5.36 | +2.87 | +4.99 | `held` | not_looked_up | US-listed |
| EROC | +5.36 | — | -3.77 | `reversed` | not_looked_up | US-listed |
| FCX | +5.36 | +3.91 | +4.65 | `held` | not_looked_up | US-listed |
| AMAT | +5.31 | +4.05 | +3.47 | `held` | not_looked_up | US-listed |
| AGI | +5.29 | — | — | `no_close` | not_looked_up | US-listed |
| RUM | +5.25 | +6.10 | +6.67 | `extended` | not_looked_up | US-listed |
| VRT | +5.25 | +4.44 | +3.23 | `held` | not_looked_up | US-listed |
| CBRS | +5.24 | +5.62 | +5.08 | `held` | not_looked_up | US-listed |
| MSTR | +5.23 | +5.76 | +2.08 | `faded` | not_looked_up | US-listed |
| OGC | +5.18 | — | — | `no_close` | not_looked_up | US-listed |
| WPM | +5.18 | — | — | `no_close` | not_looked_up | US-listed |
| MARA | +5.17 | +4.80 | +3.14 | `held` | not_looked_up | US-listed |
| HOOD | +5.16 | +4.93 | +3.25 | `held` | not_looked_up | US-listed |
| BTG | +5.13 | — | — | `no_close` | not_looked_up | US-listed |
| FLNC | +5.12 | +6.36 | +9.96 | `extended` | sourced | US-listed |
| AU | +5.11 | — | — | `no_close` | not_looked_up | US-listed |
| OR | +5.10 | — | — | `no_close` | not_looked_up | US-listed |
| BRUN | +5.08 | +2.94 | -3.74 | `reversed` | not_looked_up | US-listed |
| OKLO | +5.08 | +4.82 | +6.98 | `extended` | not_looked_up | US-listed |
| SCCO | +5.06 | +3.62 | +4.33 | `held` | not_looked_up | US-listed |
| NXT | +5.04 | +5.42 | +7.52 | `extended` | not_looked_up | US-listed |
| RKLB | +5.04 | +5.19 | +8.21 | `extended` | not_looked_up | US-listed |
| DOCN | +5.01 | +6.11 | +2.54 | `held` | not_looked_up | US-listed |
| MKSI | +4.99 | +3.37 | +3.16 | `held` | not_looked_up | US-listed |
| NEM | +4.99 | +4.14 | +5.52 | `extended` | not_looked_up | US-listed |
| OCUL | +4.92 | +1.64 | -3.77 | `reversed` | not_looked_up | US-listed |
| DIOD | +4.89 | +5.10 | +5.38 | `extended` | not_looked_up | US-listed |
| LBRT | +4.87 | — | +3.19 | `held` | not_looked_up | US-listed |
| IONQ | +4.84 | +5.14 | +6.12 | `extended` | not_looked_up | US-listed |
| GLW | +4.83 | +4.39 | +4.99 | `held` | not_looked_up | US-listed |
| AADX | +4.82 | +4.52 | +6.07 | `extended` | not_looked_up | US-listed |
| AVEX | +4.75 | +6.45 | +12.81 | `extended` | not_looked_up | US-listed |
| SHLS | +4.73 | +3.80 | +5.35 | `extended` | not_looked_up | US-listed |
| FIGR | +4.62 | +3.27 | +2.81 | `held` | not_looked_up | US-listed |
| NEXA | +4.61 | — | — | `no_close` | not_looked_up | US-listed |
| AMD | +4.59 | +3.37 | +4.56 | `held` | not_looked_up | US-listed |
| KLAC | +4.58 | +3.50 | +4.99 | `extended` | not_looked_up | US-listed |
| LMND | +4.53 | +2.37 | +3.53 | `held` | not_looked_up | US-listed |
| QNT | +4.46 | +4.71 | +4.71 | `held` | not_looked_up | US-listed |
| INIO | +4.43 | — | — | `no_close` | not_looked_up | US-listed |
| ANET | +4.40 | +3.66 | +6.64 | `extended` | not_looked_up | US-listed |
| PARR | +4.33 | +3.61 | +2.27 | `held` | not_looked_up | US-listed |
| SEDG | +4.31 | — | — | `no_close` | not_looked_up | US-listed |
| KEN | +4.26 | — | — | `no_close` | not_looked_up | US-listed |
| MPC | +4.26 | +2.48 | +3.98 | `held` | not_looked_up | US-listed |
| SSMR | +4.26 | +4.35 | +10.87 | `extended` | not_looked_up | US-listed |
| INTC | +4.24 | +3.67 | +5.38 | `extended` | not_looked_up | US-listed |
| APP | +4.23 | +4.86 | +5.33 | `extended` | not_looked_up | US-listed |
| LASR | +4.20 | +4.29 | +7.41 | `extended` | not_looked_up | US-listed |
| ABCL | +4.06 | — | — | `no_close` | not_looked_up | US-listed |
| DELL | +4.02 | +3.33 | +6.70 | `extended` | sourced | US-listed |
| APH | +4.00 | +2.87 | +2.91 | `held` | not_looked_up | US-listed |
| ORCL | +3.94 | +2.79 | +3.37 | `held` | not_looked_up | US-listed |
| SHOP | +3.86 | — | — | `no_close` | not_looked_up | US-listed |
| AMSC | +3.82 | +6.26 | +8.24 | `extended` | not_looked_up | US-listed |
| CLMT | +3.80 | +2.73 | +1.40 | `faded` | not_looked_up | US-listed |
| MOD | +3.78 | +1.17 | +3.22 | `held` | not_looked_up | US-listed |
| ADI | +3.68 | +2.97 | +3.87 | `held` | sourced | US-listed |
| ANT | +3.67 | +2.66 | +10.98 | `extended` | not_looked_up | US-listed |
| ETN | +3.57 | +2.58 | +2.84 | `held` | not_looked_up | US-listed |
| RIG | +3.38 | — | — | `no_close` | not_looked_up | US-listed |
| BTU | +3.34 | +3.29 | +5.41 | `extended` | not_looked_up | US-listed |
| SNPS | +3.34 | +2.94 | +3.70 | `extended` | not_looked_up | US-listed |
| SPCX | +3.29 | +2.98 | +4.87 | `extended` | not_looked_up | US-listed |
| PWR | +3.28 | +3.61 | +2.60 | `held` | not_looked_up | US-listed |
| WFRD | +3.28 | +3.58 | +4.11 | `extended` | not_looked_up | US-listed |
| AGRO | +3.22 | — | — | `no_close` | not_looked_up | US-listed |
| GEV | +3.22 | +2.85 | +3.19 | `held` | not_looked_up | US-listed |
| META | +3.18 | +2.94 | +3.13 | `held` | not_looked_up | US-listed |
| QCOM | +3.17 | +2.85 | +6.28 | `extended` | not_looked_up | US-listed |
| CAI | +3.14 | +3.25 | +0.90 | `faded` | not_looked_up | US-listed |
| AGX | +3.11 | +1.41 | +3.71 | `extended` | not_looked_up | US-listed |
| CDNS | +3.09 | +2.88 | +3.05 | `held` | not_looked_up | US-listed |
| CDLR | +3.08 | — | — | `no_close` | not_looked_up | US-listed |
| IBKR | +3.08 | +3.95 | +4.67 | `extended` | not_looked_up | US-listed |
| CVI | +3.06 | +2.56 | +0.20 | `flat` | not_looked_up | US-listed |
| AVGO | +3.04 | +1.83 | +3.79 | `extended` | not_looked_up | US-listed |
| DDOG | +2.98 | +3.16 | +4.74 | `extended` | not_looked_up | US-listed |
| GPGI | +2.95 | +2.69 | +1.64 | `held` | not_looked_up | US-listed |
| NVDA | +2.93 | +1.74 | +0.80 | `faded` | not_looked_up | US-listed |
| TPL | +2.92 | +1.23 | +1.11 | `faded` | not_looked_up | US-listed |
| OSCR | +2.84 | +1.99 | -0.11 | `faded` | not_looked_up | US-listed |
| CEG | +2.77 | — | +1.19 | `faded` | not_looked_up | US-listed |
| CAT | +2.76 | +3.22 | +3.64 | `extended` | not_looked_up | US-listed |
| QXO | +2.76 | +1.92 | +1.84 | `held` | not_looked_up | US-listed |
| ASTS | +2.73 | +1.84 | +3.19 | `extended` | not_looked_up | US-listed |
| NET | +2.71 | +3.00 | +4.76 | `extended` | not_looked_up | US-listed |
| SNOW | +2.71 | +1.68 | +3.36 | `extended` | not_looked_up | US-listed |
| PLTR | +2.70 | +3.79 | +5.26 | `extended` | not_looked_up | US-listed |
| ATI | +2.66 | +3.36 | +3.42 | `extended` | not_looked_up | US-listed |
| MS | +2.63 | +2.63 | +2.09 | `held` | not_looked_up | US-listed |
| AXON | +2.61 | +3.56 | +5.95 | `extended` | not_looked_up | US-listed |
| LQDA | +2.61 | +1.48 | +2.36 | `held` | not_looked_up | US-listed |
| GOOGL | +2.59 | +2.23 | +0.70 | `faded` | not_looked_up | US-listed |
| AMBA | +2.58 | +1.60 | -1.23 | `reversed` | sourced | US-listed |
| TXN | +2.56 | +1.26 | +4.33 | `extended` | not_looked_up | US-listed |
| CSCO | +2.55 | +2.71 | +3.02 | `extended` | not_looked_up | US-listed |
| DK | +2.53 | — | +1.14 | `faded` | not_looked_up | US-listed |
| VLO | +2.53 | +2.07 | +2.04 | `held` | not_looked_up | US-listed |
| CNQ | +2.52 | — | — | `no_close` | not_looked_up | US-listed |
| PSX | +2.50 | +2.58 | +2.63 | `held` | not_looked_up | US-listed |
| OLED | +2.48 | — | +2.16 | `held` | not_looked_up | US-listed |
| TSLA | +2.45 | +2.95 | +5.24 | `extended` | not_looked_up | US-listed |
| GS | +2.44 | +2.26 | +1.59 | `held` | not_looked_up | US-listed |
| DFTX | +2.43 | — | +7.21 | `extended` | not_looked_up | US-listed |
| VET | +2.40 | — | — | `no_close` | not_looked_up | US-listed |
| AMZN | +2.38 | +2.46 | +3.97 | `extended` | not_looked_up | US-listed |
| PANW | -2.37 | -3.57 | +3.00 | `reversed` | not_looked_up | US-listed |
| GCT | +2.33 | +2.17 | +7.42 | `extended` | not_looked_up | US-listed |
| WMB | +2.33 | +1.52 | +1.16 | `faded` | not_looked_up | US-listed |
| SAIL | +2.32 | +1.40 | +2.84 | `extended` | not_looked_up | US-listed |
| GENI | +2.29 | — | — | `no_close` | not_looked_up | US-listed |
| NTNX | +2.28 | +2.50 | +0.43 | `faded` | sourced | US-listed |
| GOOG | +2.27 | +2.21 | +0.52 | `faded` | not_looked_up | US-listed |
| JCI | +2.26 | +2.12 | +0.81 | `faded` | not_looked_up | US-listed |
| AROC | +2.23 | — | +0.71 | `faded` | not_looked_up | US-listed |
| LIF | +2.23 | -1.39 | -0.64 | `reversed` | not_looked_up | US-listed |
| GOLD | +2.19 | +2.99 | +3.73 | `extended` | not_looked_up | US-listed |
| C | +2.15 | +1.94 | +2.03 | `held` | not_looked_up | US-listed |
| MRNA | +2.11 | +1.22 | +3.53 | `extended` | not_looked_up | US-listed |
| MO | -2.05 | -1.71 | +0.88 | `reversed` | not_looked_up | US-listed |
| CRK | +2.04 | +0.86 | +1.33 | `held` | not_looked_up | US-listed |
| IBRX | +2.04 | +1.77 | -0.80 | `reversed` | not_looked_up | US-listed |
| LB | +2.01 | +2.49 | +3.38 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

224 of 231 name(s) carry `not_looked_up`: the morning scanner's own table says
"no catalyst lookup (outside the per-run budget)" for them. **The absence of a
catalyst for those names is a budget decision, not a finding** — and a reader of
the sweep has no way to tell those two apart. This column makes the difference
visible instead of leaving an empty cell that reads as "nothing happened".

## Method and caveats

| Rule | Value |
|---|---|
| Morning gap counts as a gap at | 1.0 pp |
| `held` keeps at least | 50% of the gap's magnitude |
| `extended` requires | settled move ≥ gap + 0.25 pp |
| `reversed` requires | opposite sign and settled move ≥ 0.5 pp |
| `flat` is | settled move < 0.25 pp |

These constants live at the top of `scripts/build_gap_reconciliation.py`. Change
them there and the labels change here — this table is never adjusted by hand.

The join is a copy: every value in it comes from one of the two sources in the
provenance line. Nothing is interpolated, no missing price is filled in, and a
name with no settled row is labelled rather than dropped. `gap-reconciliation.csv`
beside this file carries the same rows with the prior close, the move-vs-average
figure and the catalyst text in full.

