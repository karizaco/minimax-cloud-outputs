# Gap reconciliation — 2026-11-23 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-23-reactions.md` and `us-eod/2026-11-23.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 339 PRE_GAP name(s) tagged at the 2026-11-23 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 95% (272 of 286 names): the morning
>    file's `Close` column matches the `2026-11-20` settled closes, so the morning gap
>    resolves into the `2026-11-23` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 53 of 339 PRE_GAP name(s) have no settled row in the 2026-11-23 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3778 of 4882 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 230 | same sign, settled move larger than the morning gap |
| `held` | 39 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 8 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 8 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 53 | no settled row for this name in the session file |
| **total** | **339** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-23` |
| Prior session (the `Close` column) | `2026-11-20` |
| Settled session joined to | `2026-11-23` |
| Prior-session match rate | 95% (272 of 286) |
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
| CAPR | -74.57 | -76.94 | -74.70 | `held` | not_looked_up | US-listed |
| KYMR | +33.30 | +19.69 | +30.44 | `held` | not_looked_up | US-listed |
| KNOP | +23.22 | — | — | `no_close` | not_looked_up | US-listed |
| ZS | +19.98 | +22.79 | +17.66 | `held` | not_looked_up | US-listed |
| APLD | +14.07 | +23.06 | +20.28 | `extended` | not_looked_up | US-listed |
| PLBL | -12.36 | — | — | `no_close` | not_looked_up | US-listed |
| ASST | +11.32 | +21.57 | +6.62 | `held` | not_looked_up | US-listed |
| ABTC | +10.00 | +20.57 | +16.29 | `extended` | not_looked_up | US-listed |
| FWDI | +9.76 | — | +12.20 | `extended` | not_looked_up | US-listed |
| COHU | +9.51 | +16.89 | +12.54 | `extended` | not_looked_up | US-listed |
| BMNR | +9.40 | +17.90 | +11.19 | `extended` | not_looked_up | US-listed |
| SBET | +9.37 | +16.74 | +7.37 | `held` | not_looked_up | US-listed |
| GLXY | +9.27 | +24.96 | +11.85 | `extended` | not_looked_up | US-listed |
| SMTC | +9.04 | +19.25 | +18.79 | `extended` | sourced | US-listed |
| ICHR | +8.72 | +15.87 | +15.84 | `extended` | not_looked_up | US-listed |
| AYA | +8.63 | — | — | `no_close` | not_looked_up | US-listed |
| BTDR | +8.63 | — | — | `no_close` | not_looked_up | US-listed |
| NBIS | +8.46 | — | — | `no_close` | not_looked_up | US-listed |
| FLY | +8.20 | +15.15 | +8.20 | `held` | not_looked_up | US-listed |
| FORM | +8.19 | +19.41 | +11.71 | `extended` | not_looked_up | US-listed |
| NUAI | +8.18 | +13.23 | +14.81 | `extended` | not_looked_up | US-listed |
| SHAZ | +8.14 | +21.45 | +15.33 | `extended` | sourced | US-listed |
| AXTI | +8.08 | +24.70 | +24.37 | `extended` | not_looked_up | US-listed |
| UAMY | +8.07 | +14.86 | +7.43 | `held` | not_looked_up | US-listed |
| NVTS | +8.06 | +20.72 | +20.56 | `extended` | not_looked_up | US-listed |
| NVDA | +8.03 | +33.04 | +31.52 | `extended` | sourced | US-listed |
| PURR | +8.02 | +16.04 | +10.56 | `extended` | not_looked_up | US-listed |
| BORR | +7.92 | — | — | `no_close` | sourced | US-listed |
| ACMR | +7.91 | — | +13.49 | `extended` | not_looked_up | US-listed |
| AEHR | +7.91 | +21.41 | +21.76 | `extended` | not_looked_up | US-listed |
| MSTR | +7.90 | +17.25 | +8.48 | `extended` | not_looked_up | US-listed |
| PENG | +7.88 | +22.25 | +17.17 | `extended` | not_looked_up | US-listed |
| IREN | +7.87 | — | — | `no_close` | not_looked_up | US-listed |
| AVR | +7.82 | +8.22 | +17.84 | `extended` | not_looked_up | US-listed |
| FLNC | +7.80 | +18.21 | +9.83 | `extended` | sourced | US-listed |
| RKLB | +7.79 | +14.93 | +9.27 | `extended` | not_looked_up | US-listed |
| SITM | +7.76 | +19.08 | +21.48 | `extended` | not_looked_up | US-listed |
| VSH | +7.74 | — | +11.15 | `extended` | not_looked_up | US-listed |
| EROC | +7.68 | +16.11 | +2.37 | `faded` | not_looked_up | US-listed |
| AAOI | +7.65 | +28.03 | +17.52 | `extended` | not_looked_up | US-listed |
| CIFR | +7.64 | +18.82 | +14.08 | `extended` | not_looked_up | US-listed |
| CRDO | +7.62 | — | +22.67 | `extended` | not_looked_up | US-listed |
| POET | +7.60 | — | — | `no_close` | sourced | US-listed |
| RDW | +7.60 | +15.07 | +13.74 | `extended` | not_looked_up | US-listed |
| ABSI | +7.59 | +14.25 | +12.92 | `extended` | not_looked_up | US-listed |
| UMAC | +7.58 | +11.56 | +9.94 | `extended` | not_looked_up | US-listed |
| DELL | +7.55 | +35.65 | +20.83 | `extended` | not_looked_up | US-listed |
| UEC | +7.52 | +12.64 | +10.38 | `extended` | not_looked_up | US-listed |
| SANM | +7.48 | +11.16 | +10.09 | `extended` | not_looked_up | US-listed |
| LUNR | +7.46 | +15.10 | +11.11 | `extended` | not_looked_up | US-listed |
| UUUU | +7.46 | +14.23 | +5.25 | `held` | not_looked_up | US-listed |
| MRAM | +7.44 | +15.56 | +17.67 | `extended` | not_looked_up | US-listed |
| ASTS | +7.43 | +17.19 | +10.31 | `extended` | not_looked_up | US-listed |
| MXL | +7.43 | +22.22 | +21.38 | `extended` | not_looked_up | US-listed |
| VOYG | +7.42 | — | +5.02 | `held` | not_looked_up | US-listed |
| RUM | +7.40 | +12.89 | -0.72 | `reversed` | not_looked_up | US-listed |
| WYFI | +7.40 | +22.36 | +16.22 | `extended` | not_looked_up | US-listed |
| ALAB | +7.39 | +20.07 | +23.12 | `extended` | not_looked_up | US-listed |
| MARA | +7.37 | +15.58 | +9.73 | `extended` | not_looked_up | US-listed |
| AVEX | +7.34 | +10.87 | +9.51 | `extended` | not_looked_up | US-listed |
| BRUN | +7.30 | +27.81 | +17.42 | `extended` | not_looked_up | US-listed |
| CRWV | +7.25 | +28.65 | +22.32 | `extended` | not_looked_up | US-listed |
| STDN | +7.25 | +9.61 | +4.96 | `held` | not_looked_up | US-listed |
| UCTT | +7.19 | — | +11.30 | `extended` | not_looked_up | US-listed |
| WOLF | +7.18 | +14.67 | +7.75 | `extended` | not_looked_up | US-listed |
| CRWD | -7.15 | -4.97 | -8.89 | `extended` | not_looked_up | US-listed |
| ARIS | +7.14 | — | — | `no_close` | not_looked_up | US-listed |
| OUST | +7.14 | +16.55 | +17.23 | `extended` | not_looked_up | US-listed |
| ASM | +7.11 | — | — | `no_close` | not_looked_up | US-listed |
| PLAB | +7.11 | +11.49 | +10.15 | `extended` | not_looked_up | US-listed |
| ONDS | +7.10 | +15.29 | +7.18 | `held` | not_looked_up | US-listed |
| EGO | +7.07 | — | — | `no_close` | not_looked_up | US-listed |
| HYMC | +7.06 | — | +3.96 | `held` | not_looked_up | US-listed |
| HPE | +7.02 | — | +18.09 | `extended` | sourced | US-listed |
| AU | +7.00 | — | — | `no_close` | not_looked_up | US-listed |
| ONTO | +6.96 | +17.51 | +12.22 | `extended` | not_looked_up | US-listed |
| CLSK | +6.95 | +16.77 | +13.09 | `extended` | not_looked_up | US-listed |
| RXRX | +6.95 | +16.12 | +8.78 | `extended` | not_looked_up | US-listed |
| CRCL | +6.93 | +15.08 | +7.95 | `extended` | not_looked_up | US-listed |
| ECG | +6.93 | — | +9.53 | `extended` | not_looked_up | US-listed |
| ENTG | +6.92 | +15.18 | +14.14 | `extended` | not_looked_up | US-listed |
| BELFA | +6.89 | — | +10.48 | `extended` | not_looked_up | US-listed |
| FCEL | +6.88 | +18.24 | +16.29 | `extended` | not_looked_up | US-listed |
| ECO | -6.87 | — | — | `no_close` | not_looked_up | US-listed |
| FLEX | +6.87 | — | — | `no_close` | not_looked_up | US-listed |
| ALOY | +6.86 | +13.72 | +6.33 | `held` | not_looked_up | US-listed |
| LPTH | +6.86 | +14.98 | +11.69 | `extended` | not_looked_up | US-listed |
| PL | +6.84 | +13.96 | +6.36 | `held` | not_looked_up | US-listed |
| TSEM | +6.84 | — | — | `no_close` | not_looked_up | US-listed |
| QUBT | +6.82 | +11.93 | +7.39 | `extended` | not_looked_up | US-listed |
| BETA | +6.80 | +7.77 | -3.10 | `reversed` | not_looked_up | US-listed |
| DOCN | +6.79 | +19.81 | +18.16 | `extended` | not_looked_up | US-listed |
| MKSI | +6.76 | — | +11.27 | `extended` | not_looked_up | US-listed |
| KLAC | +6.74 | +18.20 | +14.97 | `extended` | not_looked_up | US-listed |
| QMCO | +6.71 | +15.42 | +18.99 | `extended` | not_looked_up | US-listed |
| DNA | +6.70 | +8.65 | +3.89 | `held` | not_looked_up | US-listed |
| INOD | +6.69 | +15.01 | +14.54 | `extended` | not_looked_up | US-listed |
| PLPC | +6.69 | — | +11.91 | `extended` | not_looked_up | US-listed |
| VSAT | +6.68 | — | +8.46 | `extended` | not_looked_up | US-listed |
| PGY | +6.67 | +9.85 | +8.22 | `extended` | not_looked_up | US-listed |
| RGTI | +6.67 | +14.77 | +13.30 | `extended` | not_looked_up | US-listed |
| RMIX | +6.67 | +5.81 | +21.03 | `extended` | not_looked_up | US-listed |
| AEVA | +6.66 | +17.51 | +16.62 | `extended` | not_looked_up | US-listed |
| HUT | +6.66 | +20.85 | +11.80 | `extended` | not_looked_up | US-listed |
| USAR | +6.66 | +13.56 | +11.96 | `extended` | not_looked_up | US-listed |
| CRML | +6.62 | — | — | `no_close` | not_looked_up | US-listed |
| IONQ | +6.59 | +16.33 | +12.52 | `extended` | not_looked_up | US-listed |
| RIOT | +6.59 | +13.86 | +5.67 | `held` | not_looked_up | US-listed |
| UNH | -6.59 | -5.23 | -1.24 | `faded` | not_looked_up | US-listed |
| LRCX | +6.56 | — | +14.46 | `extended` | not_looked_up | US-listed |
| SMCI | +6.56 | +21.20 | +13.30 | `extended` | not_looked_up | US-listed |
| BKSY | +6.54 | +10.09 | +7.58 | `extended` | not_looked_up | US-listed |
| KOPN | +6.50 | — | +8.74 | `extended` | not_looked_up | US-listed |
| INFQ | +6.49 | +14.08 | +6.72 | `held` | sourced | US-listed |
| MUX | +6.49 | — | — | `no_close` | not_looked_up | US-listed |
| HL | +6.47 | +10.37 | +6.57 | `held` | not_looked_up | US-listed |
| ACHR | +6.44 | +11.72 | +5.69 | `held` | not_looked_up | US-listed |
| AG | +6.42 | — | — | `no_close` | not_looked_up | US-listed |
| MTSI | +6.39 | +17.44 | +18.68 | `extended` | not_looked_up | US-listed |
| VICR | +6.32 | +17.67 | +13.51 | `extended` | not_looked_up | US-listed |
| QBTS | +6.29 | +17.33 | +12.12 | `extended` | not_looked_up | US-listed |
| RMBS | +6.25 | +16.08 | +14.06 | `extended` | not_looked_up | US-listed |
| WULF | +6.21 | +17.66 | +10.76 | `extended` | not_looked_up | US-listed |
| ERO | +6.19 | — | — | `no_close` | not_looked_up | US-listed |
| CDE | +6.18 | +11.52 | +7.02 | `extended` | not_looked_up | US-listed |
| FPS | +6.17 | +13.89 | +12.67 | `extended` | not_looked_up | US-listed |
| AMKR | +6.15 | +16.24 | +15.11 | `extended` | not_looked_up | US-listed |
| BE | +6.14 | +23.60 | +18.12 | `extended` | not_looked_up | US-listed |
| CAMT | +6.14 | — | — | `no_close` | not_looked_up | US-listed |
| CLS | +6.13 | — | — | `no_close` | not_looked_up | US-listed |
| NXE | +6.08 | — | — | `no_close` | not_looked_up | US-listed |
| DIOD | +6.07 | +13.35 | +13.17 | `extended` | not_looked_up | US-listed |
| SATL | +6.07 | — | — | `no_close` | not_looked_up | US-listed |
| SEI | +6.05 | +13.80 | +11.99 | `extended` | not_looked_up | US-listed |
| SVM | +6.04 | — | — | `no_close` | not_looked_up | US-listed |
| ALGM | +6.03 | +13.97 | +14.63 | `extended` | not_looked_up | US-listed |
| NESR | +6.02 | +7.59 | +5.34 | `held` | not_looked_up | US-listed |
| NXT | +6.02 | +10.61 | +5.14 | `held` | not_looked_up | US-listed |
| FTAI | +5.98 | +10.67 | +9.07 | `extended` | not_looked_up | US-listed |
| EQX | +5.96 | — | — | `no_close` | not_looked_up | US-listed |
| SGML | +5.96 | — | — | `no_close` | not_looked_up | US-listed |
| AMAT | +5.94 | +16.29 | +14.64 | `extended` | not_looked_up | US-listed |
| P | +5.94 | — | +9.96 | `extended` | sourced | US-listed |
| UPST | +5.94 | +8.62 | +8.43 | `extended` | not_looked_up | US-listed |
| BW | +5.93 | +16.34 | +16.76 | `extended` | not_looked_up | US-listed |
| STX | +5.91 | +21.01 | +13.81 | `extended` | not_looked_up | US-listed |
| SHOP | +5.88 | — | — | `no_close` | not_looked_up | US-listed |
| STRL | +5.88 | +15.53 | +12.46 | `extended` | not_looked_up | US-listed |
| TTMI | +5.88 | +17.99 | +16.52 | `extended` | not_looked_up | US-listed |
| RBLX | +5.84 | +14.46 | +10.50 | `extended` | not_looked_up | US-listed |
| CIEN | +5.82 | +16.38 | +12.88 | `extended` | not_looked_up | US-listed |
| LEU | +5.81 | +14.26 | +6.88 | `extended` | not_looked_up | US-listed |
| CBRS | +5.80 | +15.21 | +19.16 | `extended` | not_looked_up | US-listed |
| QNT | +5.80 | +12.65 | +8.15 | `extended` | not_looked_up | US-listed |
| XE | +5.80 | +12.51 | +12.57 | `extended` | not_looked_up | US-listed |
| ALM | +5.79 | — | — | `no_close` | not_looked_up | US-listed |
| PDFS | +5.78 | +12.42 | +16.10 | `extended` | not_looked_up | US-listed |
| BLSH | +5.77 | — | — | `no_close` | sourced | US-listed |
| HOOD | +5.77 | +11.89 | +8.36 | `extended` | not_looked_up | US-listed |
| INTC | +5.77 | +15.19 | +16.34 | `extended` | not_looked_up | US-listed |
| SOUN | +5.75 | +11.95 | +10.92 | `extended` | not_looked_up | US-listed |
| QS | +5.73 | +10.57 | +5.02 | `held` | not_looked_up | US-listed |
| Q | +5.71 | — | +10.92 | `extended` | not_looked_up | US-listed |
| LITE | +5.65 | +22.52 | +18.22 | `extended` | not_looked_up | US-listed |
| MRVL | +5.64 | +19.54 | +18.32 | `extended` | not_looked_up | US-listed |
| WDC | +5.63 | +16.24 | +13.86 | `extended` | not_looked_up | US-listed |
| LSCC | +5.60 | +14.94 | +14.94 | `extended` | not_looked_up | US-listed |
| BTG | +5.58 | — | — | `no_close` | not_looked_up | US-listed |
| CDNL | +5.58 | +12.75 | +15.07 | `extended` | not_looked_up | US-listed |
| VIAV | +5.58 | +14.19 | +11.04 | `extended` | not_looked_up | US-listed |
| AUR | +5.56 | — | +7.56 | `extended` | not_looked_up | US-listed |
| FSM | +5.53 | — | — | `no_close` | not_looked_up | US-listed |
| MPWR | +5.53 | +13.31 | +16.81 | `extended` | not_looked_up | US-listed |
| TEM | +5.48 | +11.58 | +5.55 | `held` | not_looked_up | US-listed |
| CORZ | +5.47 | +18.53 | +9.09 | `extended` | not_looked_up | US-listed |
| XXI | +5.46 | +11.39 | +6.44 | `extended` | not_looked_up | US-listed |
| SDGR | +5.45 | +10.12 | +6.41 | `extended` | not_looked_up | US-listed |
| URGN | +5.42 | — | — | `no_close` | not_looked_up | US-listed |
| SNDK | +5.38 | +24.38 | +10.69 | `extended` | not_looked_up | US-listed |
| APP | +5.37 | +10.11 | +7.35 | `extended` | not_looked_up | US-listed |
| SMR | +5.37 | +12.54 | +5.37 | `held` | not_looked_up | US-listed |
| DJT | +5.36 | +9.25 | +4.16 | `held` | not_looked_up | US-listed |
| MTRN | +5.35 | +10.76 | +11.86 | `extended` | not_looked_up | US-listed |
| GOOGL | +5.34 | +7.16 | +6.33 | `extended` | not_looked_up | US-listed |
| IAG | +5.33 | — | — | `no_close` | not_looked_up | US-listed |
| PAAS | +5.33 | — | — | `no_close` | not_looked_up | US-listed |
| QXO | +5.32 | — | +6.67 | `extended` | not_looked_up | US-listed |
| AEM | +5.27 | — | — | `no_close` | not_looked_up | US-listed |
| NNE | +5.27 | +12.42 | +4.07 | `held` | not_looked_up | US-listed |
| WPM | +5.27 | — | — | `no_close` | not_looked_up | US-listed |
| MNRO | -5.26 | -6.63 | -11.79 | `extended` | not_looked_up | US-listed |
| NG | +5.26 | — | +11.70 | `extended` | not_looked_up | US-listed |
| PI | +5.26 | +10.28 | +10.28 | `extended` | not_looked_up | US-listed |
| ACLS | +5.25 | — | +11.35 | `extended` | not_looked_up | US-listed |
| CCJ | +5.25 | — | — | `no_close` | not_looked_up | US-listed |
| FN | +5.25 | — | — | `no_close` | not_looked_up | US-listed |
| DHT | -5.24 | — | — | `no_close` | not_looked_up | US-listed |
| MU | +5.24 | +16.18 | +19.04 | `extended` | not_looked_up | US-listed |
| SSRM | +5.23 | +8.75 | +7.13 | `extended` | not_looked_up | US-listed |
| GLW | +5.21 | +13.37 | +14.75 | `extended` | not_looked_up | US-listed |
| LCID | +5.20 | +9.60 | +4.40 | `held` | not_looked_up | US-listed |
| GFS | +5.17 | +10.83 | +9.53 | `extended` | not_looked_up | US-listed |
| GNL | +5.17 | +3.00 | +4.66 | `held` | not_looked_up | US-listed |
| UROY | +5.17 | — | — | `no_close` | not_looked_up | US-listed |
| AGI | +5.15 | — | — | `no_close` | not_looked_up | US-listed |
| AGLT | +5.13 | +8.38 | +0.34 | `faded` | not_looked_up | US-listed |
| ZETA | +5.11 | +8.43 | +9.88 | `extended` | not_looked_up | US-listed |
| MWH | +5.10 | +10.49 | +9.84 | `extended` | not_looked_up | US-listed |
| KRMN | +5.09 | — | +3.76 | `held` | not_looked_up | US-listed |
| FIGR | +5.08 | +9.06 | +9.77 | `extended` | not_looked_up | US-listed |
| GOOG | +5.08 | +7.01 | +5.87 | `extended` | not_looked_up | US-listed |
| KGC | +5.08 | — | — | `no_close` | not_looked_up | US-listed |
| AMC | +5.06 | +9.16 | +11.31 | `extended` | not_looked_up | US-listed |
| TGB | +5.06 | — | — | `no_close` | not_looked_up | US-listed |
| AMPX | +5.03 | +10.49 | +6.59 | `extended` | not_looked_up | US-listed |
| MTZ | +5.03 | +12.51 | +10.16 | `extended` | not_looked_up | US-listed |
| LWLG | +5.02 | +15.83 | +12.55 | `extended` | not_looked_up | US-listed |
| JBL | +5.01 | +9.35 | +7.40 | `extended` | not_looked_up | US-listed |
| CVS | -5.00 | -3.81 | -1.45 | `faded` | not_looked_up | US-listed |
| COHR | +4.96 | +23.93 | +15.28 | `extended` | not_looked_up | US-listed |
| FRVO | +4.95 | +11.81 | +7.91 | `extended` | not_looked_up | US-listed |
| SNOW | +4.94 | +9.11 | +6.44 | `extended` | not_looked_up | US-listed |
| NEM | +4.91 | +7.20 | +6.36 | `extended` | not_looked_up | US-listed |
| VRT | +4.88 | — | +12.09 | `extended` | not_looked_up | US-listed |
| IPGP | +4.86 | +9.46 | +9.63 | `extended` | not_looked_up | US-listed |
| FSLY | +4.83 | +10.73 | +9.19 | `extended` | not_looked_up | US-listed |
| AVGO | +4.81 | +5.32 | +3.02 | `held` | not_looked_up | US-listed |
| GOOGN | +4.81 | — | — | `no_close` | not_looked_up | US-listed |
| TSLA | +4.80 | +8.39 | +11.48 | `extended` | not_looked_up | US-listed |
| PLTR | +4.56 | +9.62 | +11.08 | `extended` | not_looked_up | US-listed |
| RIVN | +4.55 | +6.29 | +8.62 | `extended` | not_looked_up | US-listed |
| SEDG | +4.54 | — | — | `no_close` | not_looked_up | US-listed |
| KTOS | +4.50 | +9.26 | +5.99 | `extended` | not_looked_up | US-listed |
| ROG | +4.50 | +10.00 | +9.91 | `extended` | not_looked_up | US-listed |
| PLXS | +4.48 | +12.11 | +6.63 | `extended` | not_looked_up | US-listed |
| PRIM | +4.48 | — | +12.11 | `extended` | not_looked_up | US-listed |
| LASR | +4.46 | +12.42 | +11.86 | `extended` | not_looked_up | US-listed |
| UI | +4.46 | +8.17 | +8.22 | `extended` | not_looked_up | US-listed |
| ORCL | +4.40 | +15.02 | +12.45 | `extended` | not_looked_up | US-listed |
| APH | +4.39 | +8.17 | +10.99 | `extended` | not_looked_up | US-listed |
| ACCV | +4.38 | +9.71 | +12.32 | `extended` | not_looked_up | US-listed |
| NET | +4.38 | +8.96 | +6.05 | `extended` | not_looked_up | US-listed |
| SCCO | +4.37 | +5.52 | +6.94 | `extended` | not_looked_up | US-listed |
| HLIT | +4.36 | +8.71 | +9.99 | `extended` | not_looked_up | US-listed |
| TXG | +4.36 | +11.68 | +11.29 | `extended` | not_looked_up | US-listed |
| AMD | +4.35 | +12.23 | +6.86 | `extended` | not_looked_up | US-listed |
| EXTR | +4.34 | — | +6.36 | `extended` | not_looked_up | US-listed |
| LGN | +4.33 | +15.17 | +12.81 | `extended` | not_looked_up | US-listed |
| SSMR | +4.30 | +8.34 | -6.66 | `reversed` | not_looked_up | US-listed |
| HIMS | +4.28 | +6.43 | +3.15 | `held` | not_looked_up | US-listed |
| AMRC | +4.25 | +9.37 | +6.37 | `extended` | not_looked_up | US-listed |
| ENPH | +4.23 | +9.32 | +6.32 | `extended` | not_looked_up | US-listed |
| QCOM | +4.23 | +9.47 | +10.34 | `extended` | not_looked_up | US-listed |
| ADI | +4.21 | +11.56 | +9.51 | `extended` | not_looked_up | US-listed |
| CDNS | +4.21 | +7.92 | +7.99 | `extended` | not_looked_up | US-listed |
| ETN | +4.21 | +9.99 | +8.10 | `extended` | not_looked_up | US-listed |
| TXN | +4.20 | +10.16 | +10.39 | `extended` | not_looked_up | US-listed |
| KLIC | +4.19 | — | — | `no_close` | sourced | US-listed |
| AGX | +4.16 | +11.15 | +10.18 | `extended` | not_looked_up | US-listed |
| PWR | +4.11 | +8.38 | +8.87 | `extended` | not_looked_up | US-listed |
| SHLS | +4.10 | +9.11 | +0.93 | `faded` | not_looked_up | US-listed |
| ANET | +4.07 | +11.03 | +6.26 | `extended` | not_looked_up | US-listed |
| AVAV | +4.06 | +9.16 | +4.47 | `extended` | not_looked_up | US-listed |
| BELFB | +3.91 | +13.34 | +11.25 | `extended` | not_looked_up | US-listed |
| WCC | +3.89 | +8.26 | +7.33 | `extended` | not_looked_up | US-listed |
| NTLA | +3.86 | — | +1.50 | `faded` | not_looked_up | US-listed |
| PS | +3.84 | +5.59 | -2.97 | `reversed` | not_looked_up | US-listed |
| LBRT | +3.77 | +11.52 | +8.46 | `extended` | not_looked_up | US-listed |
| IBKR | +3.75 | +9.57 | +7.42 | `extended` | not_looked_up | US-listed |
| SNPS | +3.74 | +8.15 | +7.77 | `extended` | not_looked_up | US-listed |
| AMBA | +3.73 | +7.18 | +4.69 | `extended` | not_looked_up | US-listed |
| GEV | +3.67 | +10.62 | +8.25 | `extended` | not_looked_up | US-listed |
| META | +3.59 | +5.53 | +6.56 | `extended` | not_looked_up | US-listed |
| FTNT | +3.56 | +5.22 | +5.22 | `extended` | not_looked_up | US-listed |
| REAL | +3.53 | +7.05 | +8.90 | `extended` | not_looked_up | US-listed |
| BHE | +3.52 | — | +7.85 | `extended` | not_looked_up | US-listed |
| AI | +3.50 | +7.07 | +9.10 | `extended` | not_looked_up | US-listed |
| CSCO | +3.49 | +6.42 | +6.80 | `extended` | not_looked_up | US-listed |
| CLF | +3.37 | +6.47 | +4.59 | `extended` | not_looked_up | US-listed |
| WBTN | +3.31 | — | -1.58 | `reversed` | not_looked_up | US-listed |
| MS | +3.27 | — | +4.22 | `extended` | not_looked_up | US-listed |
| BN | +3.26 | — | — | `no_close` | not_looked_up | US-listed |
| URI | +3.24 | +5.57 | +7.01 | `extended` | not_looked_up | US-listed |
| JCI | +3.23 | +5.07 | +5.99 | `extended` | not_looked_up | US-listed |
| SLS | +3.22 | +5.49 | -2.78 | `reversed` | not_looked_up | US-listed |
| CEG | +3.21 | +7.50 | +6.02 | `extended` | not_looked_up | US-listed |
| FSLR | +3.21 | +7.63 | +6.47 | `extended` | not_looked_up | US-listed |
| BAM | +3.17 | — | — | `no_close` | not_looked_up | US-listed |
| BX | +3.15 | +5.60 | +4.60 | `extended` | not_looked_up | US-listed |
| KALU | +3.15 | +8.93 | +9.94 | `extended` | not_looked_up | US-listed |
| CAT | +3.14 | +8.61 | +7.15 | `extended` | not_looked_up | US-listed |
| BNY | +3.13 | +3.32 | +3.18 | `held` | not_looked_up | US-listed |
| BLK | +3.09 | +4.36 | +3.90 | `extended` | not_looked_up | US-listed |
| TTD | +3.06 | +4.41 | +5.08 | `extended` | not_looked_up | US-listed |
| NOVT | -3.04 | — | +6.18 | `reversed` | not_looked_up | US-listed |
| AMZN | +3.02 | +5.47 | +3.48 | `extended` | not_looked_up | US-listed |
| EQIX | +2.99 | +5.35 | +3.22 | `held` | not_looked_up | US-listed |
| MSFT | +2.99 | +4.46 | +1.65 | `held` | not_looked_up | US-listed |
| PRLB | +2.99 | +5.59 | +6.79 | `extended` | not_looked_up | US-listed |
| SOJE | +2.99 | — | — | `no_close` | not_looked_up | US-listed |
| MRNA | +2.92 | +5.13 | +8.77 | `extended` | not_looked_up | US-listed |
| SPCX | +2.86 | +9.55 | +4.38 | `extended` | not_looked_up | US-listed |
| HWM | +2.84 | +4.63 | +3.77 | `extended` | not_looked_up | US-listed |
| GENB | +2.83 | +8.60 | +7.02 | `extended` | not_looked_up | US-listed |
| HTFL | +2.83 | +5.50 | +3.47 | `extended` | not_looked_up | US-listed |
| PH | +2.83 | +5.06 | +5.29 | `extended` | not_looked_up | US-listed |
| GS | +2.82 | +5.04 | +4.12 | `extended` | not_looked_up | US-listed |
| NOW | +2.81 | +3.96 | +4.68 | `extended` | not_looked_up | US-listed |
| ELV | -2.80 | -2.38 | -4.00 | `extended` | not_looked_up | US-listed |
| HAWK | +2.79 | +5.33 | +3.22 | `extended` | not_looked_up | US-listed |
| KKR | +2.78 | +5.30 | +4.59 | `extended` | not_looked_up | US-listed |
| ECL | +2.65 | +1.08 | +3.77 | `extended` | not_looked_up | US-listed |
| RKT | +2.59 | +1.09 | +0.80 | `faded` | not_looked_up | US-listed |
| RCL | +2.54 | +4.55 | +3.61 | `extended` | not_looked_up | US-listed |
| UBER | +2.54 | +2.71 | +0.98 | `faded` | not_looked_up | US-listed |
| TMDX | +2.53 | +4.15 | +8.77 | `extended` | not_looked_up | US-listed |
| KVYO | +2.52 | +0.67 | +4.81 | `extended` | not_looked_up | US-listed |
| PNC | +2.52 | — | +1.92 | `held` | not_looked_up | US-listed |
| ECHO | +2.50 | +7.43 | +4.74 | `extended` | not_looked_up | US-listed |
| ITW | +2.46 | +2.52 | +2.74 | `extended` | not_looked_up | US-listed |
| C | +2.42 | +3.88 | +3.34 | `extended` | not_looked_up | US-listed |
| ISRG | +2.34 | +2.96 | +4.29 | `extended` | not_looked_up | US-listed |
| GENI | +2.32 | — | — | `no_close` | not_looked_up | US-listed |
| IBM | +2.29 | +2.81 | +3.88 | `extended` | not_looked_up | US-listed |
| WFC | +2.26 | — | +1.77 | `held` | not_looked_up | US-listed |
| INTU | +2.24 | +1.52 | +1.89 | `held` | sourced | US-listed |
| JPM | +2.23 | +2.77 | +2.00 | `held` | not_looked_up | US-listed |
| CRM | +2.19 | +1.50 | +2.71 | `extended` | not_looked_up | US-listed |
| WMB | +2.19 | +2.32 | +1.74 | `held` | not_looked_up | US-listed |
| EFOR | +2.17 | +1.47 | +3.70 | `extended` | not_looked_up | US-listed |
| IBRX | +2.16 | — | -2.66 | `reversed` | not_looked_up | US-listed |
| GAP | +2.14 | +1.67 | +3.82 | `extended` | sourced | US-listed |
| SHW | +2.14 | +1.62 | +2.91 | `extended` | not_looked_up | US-listed |
| GE | +2.11 | +3.33 | +3.75 | `extended` | not_looked_up | US-listed |
| BNS | +2.08 | — | — | `no_close` | not_looked_up | US-listed |
| DRTS | +2.08 | — | — | `no_close` | sourced | US-listed |
| BA | +2.06 | +2.63 | +4.17 | `extended` | not_looked_up | US-listed |
| BKNG | +2.03 | +3.04 | +0.00 | `flat` | not_looked_up | US-listed |
| UBS | +2.03 | — | — | `no_close` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

325 of 339 name(s) carry `not_looked_up`: the morning scanner's own table says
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

