# Gap reconciliation — 2026-11-25 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-25-reactions.md` and `us-eod/2026-11-25.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 229 PRE_GAP name(s) tagged at the 2026-11-25 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **This date's base is UNVERIFIED — treat every label as provisional.**
>    See *Session resolution* below for the match rate that failed.
> 4. **Deviations and degraded paths.**
>    - **Session base unverified.** The morning file's `Close` column matches no settled session's closes above 50% (best: 2026-11-24 at 34%, 68 of 200 names compared). The labels in this artifact rest on an unverified base and should not be read as firm.
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 29 of 229 PRE_GAP name(s) have no settled row in the 2026-11-25 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 4083 of 4902 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 8 | same sign, settled move larger than the morning gap |
| `held` | 21 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 65 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 96 | opposite sign, settled move at least 0.5pp |
| `flat` | 10 | settled move under 0.25pp |
| `no_close` | 29 | no settled row for this name in the session file |
| **total** | **229** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-25` |
| Prior session (the `Close` column) | `2026-11-24` |
| Settled session joined to | `2026-11-25` |
| Prior-session match rate | 34% (68 of 200) |
| Verified | **no** |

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
| AMBA | -34.09 | -24.33 | -19.77 | `held` | sourced | US-listed |
| URBN | -12.36 | -9.90 | -10.33 | `held` | sourced | US-listed |
| NTNX | -10.24 | -16.21 | -15.19 | `extended` | sourced | US-listed |
| ICHR | -7.96 | -7.16 | -2.84 | `faded` | not_looked_up | US-listed |
| MXL | -7.43 | -8.28 | +0.38 | `faded` | not_looked_up | US-listed |
| FORM | -7.37 | -7.44 | -1.39 | `faded` | not_looked_up | US-listed |
| ROMA | +7.24 | — | — | `no_close` | not_looked_up | US-listed |
| AEHR | -7.16 | -8.43 | -1.07 | `faded` | not_looked_up | US-listed |
| AAOI | -6.77 | -8.09 | -3.44 | `held` | not_looked_up | US-listed |
| VICR | -6.59 | -7.37 | -0.04 | `flat` | not_looked_up | US-listed |
| ACMR | -6.54 | -7.83 | -0.54 | `faded` | not_looked_up | US-listed |
| AXTI | -6.46 | -7.75 | +1.52 | `reversed` | not_looked_up | US-listed |
| NBIS | -6.45 | — | — | `no_close` | not_looked_up | US-listed |
| CRWV | -6.42 | -8.29 | -0.02 | `flat` | not_looked_up | US-listed |
| GENB | -6.42 | -3.75 | +3.38 | `reversed` | not_looked_up | US-listed |
| PENG | -6.41 | -6.86 | -1.17 | `faded` | not_looked_up | US-listed |
| IPGP | -6.37 | -4.49 | +1.10 | `reversed` | not_looked_up | US-listed |
| CRDO | -6.35 | -7.83 | +0.09 | `faded` | not_looked_up | US-listed |
| MU | -6.25 | -8.56 | -4.37 | `held` | not_looked_up | US-listed |
| CSIQ | -6.20 | — | — | `no_close` | not_looked_up | US-listed |
| LITE | -6.18 | -7.45 | -2.24 | `faded` | not_looked_up | US-listed |
| AEVA | -6.17 | -5.81 | +1.70 | `reversed` | not_looked_up | US-listed |
| ALAB | -6.17 | -7.67 | -0.68 | `faded` | not_looked_up | US-listed |
| CIFR | -6.16 | -7.27 | +0.18 | `faded` | not_looked_up | US-listed |
| AMAT | -6.09 | -7.13 | -3.89 | `held` | not_looked_up | US-listed |
| LRCX | -6.03 | -7.11 | -6.00 | `held` | not_looked_up | US-listed |
| BE | -5.92 | -7.48 | -2.30 | `faded` | not_looked_up | US-listed |
| ONDS | -5.91 | -5.81 | +0.31 | `faded` | not_looked_up | US-listed |
| CIEN | -5.87 | -6.86 | +1.46 | `reversed` | not_looked_up | US-listed |
| MRVL | -5.85 | -6.83 | -0.68 | `faded` | not_looked_up | US-listed |
| NUAI | -5.84 | -7.97 | +8.72 | `reversed` | not_looked_up | US-listed |
| INIO | -5.83 | — | — | `no_close` | not_looked_up | US-listed |
| IREN | -5.83 | — | — | `no_close` | not_looked_up | US-listed |
| TER | -5.80 | -6.31 | -0.09 | `flat` | not_looked_up | US-listed |
| LWLG | -5.78 | -6.50 | -2.89 | `faded` | not_looked_up | US-listed |
| STX | -5.72 | -6.93 | -2.54 | `faded` | not_looked_up | US-listed |
| AMKR | -5.69 | -6.73 | +0.69 | `reversed` | not_looked_up | US-listed |
| VRT | -5.65 | -6.20 | -0.57 | `faded` | not_looked_up | US-listed |
| MTSI | -5.63 | -6.59 | -0.15 | `flat` | not_looked_up | US-listed |
| PLPC | -5.59 | -5.78 | +1.04 | `reversed` | not_looked_up | US-listed |
| WDC | -5.57 | -6.22 | -0.53 | `faded` | not_looked_up | US-listed |
| FCEL | -5.54 | -6.48 | +4.79 | `reversed` | not_looked_up | US-listed |
| AMD | -5.50 | -7.38 | -1.79 | `faded` | not_looked_up | US-listed |
| BELFB | -5.50 | -5.64 | +1.88 | `reversed` | not_looked_up | US-listed |
| LGN | -5.50 | -6.10 | -0.45 | `faded` | not_looked_up | US-listed |
| EROC | -5.47 | -6.50 | -4.70 | `held` | not_looked_up | US-listed |
| HUT | -5.47 | -7.61 | +1.20 | `reversed` | not_looked_up | US-listed |
| UMAC | -5.47 | -5.90 | +2.78 | `reversed` | not_looked_up | US-listed |
| ONTO | -5.46 | -6.97 | -0.81 | `faded` | not_looked_up | US-listed |
| NVT | -5.45 | — | — | `no_close` | not_looked_up | US-listed |
| NVDA | -5.44 | -7.26 | -3.91 | `held` | not_looked_up | US-listed |
| BELFA | -5.42 | -6.04 | +1.73 | `reversed` | not_looked_up | US-listed |
| ECG | -5.41 | -5.16 | +0.69 | `reversed` | not_looked_up | US-listed |
| KLAC | -5.39 | -6.43 | +0.37 | `faded` | not_looked_up | US-listed |
| GLXY | -5.37 | -6.49 | +0.09 | `faded` | not_looked_up | US-listed |
| NVTS | -5.35 | -6.00 | +4.62 | `reversed` | not_looked_up | US-listed |
| GDRX | -5.33 | -13.33 | -20.67 | `extended` | sourced | US-listed |
| APLD | -5.32 | -6.55 | +0.57 | `reversed` | not_looked_up | US-listed |
| CORZ | -5.28 | -6.55 | -1.55 | `faded` | not_looked_up | US-listed |
| POWL | -5.28 | -4.47 | +0.73 | `reversed` | not_looked_up | US-listed |
| SEI | -5.27 | -7.59 | +2.99 | `reversed` | not_looked_up | US-listed |
| SMTC | -5.27 | -6.74 | +7.56 | `reversed` | sourced | US-listed |
| VSH | -5.25 | -5.59 | +2.24 | `reversed` | not_looked_up | US-listed |
| ABSI | -5.23 | -4.58 | -1.85 | `faded` | not_looked_up | US-listed |
| AEIS | -5.18 | -4.92 | -1.10 | `faded` | not_looked_up | US-listed |
| GLW | -5.18 | -6.49 | -1.76 | `faded` | not_looked_up | US-listed |
| RMBS | -5.18 | -5.79 | +0.15 | `faded` | not_looked_up | US-listed |
| CLS | -5.16 | — | — | `no_close` | not_looked_up | US-listed |
| FIX | -5.16 | -5.27 | +0.00 | `flat` | not_looked_up | US-listed |
| STRL | -5.13 | -5.25 | +1.44 | `reversed` | not_looked_up | US-listed |
| FLNC | -5.12 | -4.88 | +15.12 | `reversed` | sourced | US-listed |
| OUST | -5.12 | -6.71 | +2.92 | `reversed` | not_looked_up | US-listed |
| WOLF | -5.11 | -6.96 | -1.75 | `faded` | not_looked_up | US-listed |
| P | -5.10 | -6.73 | +2.59 | `reversed` | sourced | US-listed |
| WULF | -5.09 | -6.18 | +0.50 | `reversed` | not_looked_up | US-listed |
| DELL | -5.08 | -9.37 | +0.62 | `reversed` | sourced | US-listed |
| COHR | -5.07 | -6.85 | -0.02 | `flat` | not_looked_up | US-listed |
| ORCL | -5.07 | -5.67 | -5.03 | `held` | not_looked_up | US-listed |
| SITM | -5.05 | -6.16 | +2.06 | `reversed` | not_looked_up | US-listed |
| TSEM | -4.98 | — | — | `no_close` | not_looked_up | US-listed |
| DOCN | -4.96 | -6.77 | -3.07 | `held` | not_looked_up | US-listed |
| CBRS | -4.91 | -5.54 | +0.98 | `reversed` | not_looked_up | US-listed |
| SANM | -4.90 | -7.09 | +0.22 | `faded` | not_looked_up | US-listed |
| ALGM | -4.89 | -5.86 | +1.19 | `reversed` | not_looked_up | US-listed |
| FRVO | -4.87 | -5.13 | +2.24 | `reversed` | not_looked_up | US-listed |
| ANET | -4.81 | -5.27 | -2.78 | `held` | not_looked_up | US-listed |
| VIAV | -4.77 | -6.24 | +1.11 | `reversed` | not_looked_up | US-listed |
| QBTS | -4.75 | -5.48 | +3.70 | `reversed` | not_looked_up | US-listed |
| INTC | -4.74 | -5.13 | -0.64 | `faded` | not_looked_up | US-listed |
| PURR | -4.72 | -5.68 | -4.19 | `held` | not_looked_up | US-listed |
| CAMT | -4.66 | — | — | `no_close` | not_looked_up | US-listed |
| FN | -4.65 | — | — | `no_close` | not_looked_up | US-listed |
| FPS | -4.62 | -5.81 | +1.02 | `reversed` | not_looked_up | US-listed |
| SMCI | -4.55 | -6.17 | +2.64 | `reversed` | not_looked_up | US-listed |
| LSCC | -4.54 | -5.92 | -1.68 | `faded` | not_looked_up | US-listed |
| KLIC | -4.50 | — | — | `no_close` | sourced | US-listed |
| USAR | -4.49 | -5.61 | -0.95 | `faded` | not_looked_up | US-listed |
| RGTI | -4.48 | -5.28 | +3.78 | `reversed` | not_looked_up | US-listed |
| INFQ | -4.42 | -4.57 | +1.97 | `reversed` | not_looked_up | US-listed |
| ANT | -4.41 | -4.86 | +1.07 | `reversed` | not_looked_up | US-listed |
| RKLB | -4.39 | -4.54 | +2.26 | `reversed` | not_looked_up | US-listed |
| UCTT | -4.38 | -7.37 | -2.41 | `held` | not_looked_up | US-listed |
| PLTR | -4.37 | -4.33 | +1.50 | `reversed` | not_looked_up | US-listed |
| LFUS | -4.36 | -4.42 | +1.33 | `reversed` | not_looked_up | US-listed |
| MPWR | -4.34 | -6.53 | +0.08 | `faded` | not_looked_up | US-listed |
| PANW | -4.34 | -3.88 | +0.96 | `reversed` | sourced | US-listed |
| TTMI | -4.33 | -6.95 | -2.10 | `faded` | not_looked_up | US-listed |
| PL | -4.32 | -4.42 | -0.19 | `flat` | not_looked_up | US-listed |
| VOYG | -4.31 | -4.92 | +2.24 | `reversed` | not_looked_up | US-listed |
| ASST | -4.30 | -4.09 | +5.36 | `reversed` | not_looked_up | US-listed |
| HPE | -4.29 | -6.46 | +1.87 | `reversed` | sourced | US-listed |
| SNX | -4.28 | -3.77 | +0.51 | `reversed` | not_looked_up | US-listed |
| LUNR | -4.26 | -5.04 | +2.35 | `reversed` | not_looked_up | US-listed |
| RDW | -4.24 | -4.92 | -0.25 | `faded` | not_looked_up | US-listed |
| CLSK | -4.20 | -7.02 | +0.97 | `reversed` | sourced | US-listed |
| FLEX | -4.12 | — | — | `no_close` | not_looked_up | US-listed |
| ABCL | -4.11 | — | — | `no_close` | not_looked_up | US-listed |
| ENTG | -4.10 | -6.12 | +0.45 | `faded` | not_looked_up | US-listed |
| SHOP | -4.09 | — | — | `no_close` | not_looked_up | US-listed |
| OKLO | -4.06 | -3.79 | +1.09 | `reversed` | not_looked_up | US-listed |
| FIGR | -4.03 | -4.39 | +5.57 | `reversed` | not_looked_up | US-listed |
| SNOW | -4.02 | -4.60 | -1.54 | `faded` | not_looked_up | US-listed |
| VKTX | -4.02 | -1.50 | +6.66 | `reversed` | not_looked_up | US-listed |
| AVGO | -4.01 | -4.68 | -0.06 | `flat` | not_looked_up | US-listed |
| CRWD | -4.01 | -4.20 | -0.74 | `faded` | sourced | US-listed |
| PLXS | -4.01 | -4.54 | +0.37 | `faded` | not_looked_up | US-listed |
| RIOT | -3.98 | -5.94 | +2.02 | `reversed` | not_looked_up | US-listed |
| CENX | -3.96 | -3.75 | +1.62 | `reversed` | not_looked_up | US-listed |
| PPTA | -3.95 | -4.39 | +6.07 | `reversed` | not_looked_up | US-listed |
| BEAM | -3.93 | -2.31 | -1.77 | `faded` | not_looked_up | US-listed |
| CDNS | -3.91 | -4.30 | -0.81 | `faded` | not_looked_up | US-listed |
| ERO | -3.91 | — | — | `no_close` | not_looked_up | US-listed |
| IMNM | -3.90 | -1.63 | -0.33 | `faded` | not_looked_up | US-listed |
| GEV | -3.84 | -4.30 | -0.89 | `faded` | not_looked_up | US-listed |
| TGB | -3.84 | — | — | `no_close` | not_looked_up | US-listed |
| JBL | -3.83 | -3.92 | +0.48 | `faded` | not_looked_up | US-listed |
| APH | -3.78 | -4.59 | -0.52 | `faded` | not_looked_up | US-listed |
| OMCL | +3.75 | -0.58 | -0.29 | `faded` | not_looked_up | US-listed |
| PLAB | -3.75 | -4.73 | +2.08 | `reversed` | not_looked_up | US-listed |
| FLY | -3.74 | -5.56 | -0.22 | `flat` | not_looked_up | US-listed |
| MTRN | -3.74 | -5.99 | -0.59 | `faded` | not_looked_up | US-listed |
| KEYS | -3.70 | -5.20 | -2.01 | `held` | sourced | US-listed |
| GOOG | -3.66 | -4.95 | -2.17 | `held` | not_looked_up | US-listed |
| STDN | -3.65 | -2.34 | +3.00 | `reversed` | not_looked_up | US-listed |
| GOOGL | -3.63 | -5.15 | -2.29 | `held` | not_looked_up | US-listed |
| NET | -3.58 | -4.10 | -1.39 | `faded` | not_looked_up | US-listed |
| SNPS | -3.57 | -3.99 | -2.15 | `held` | not_looked_up | US-listed |
| LASR | -3.55 | -4.71 | +4.90 | `reversed` | not_looked_up | US-listed |
| POWI | -3.55 | -4.35 | +4.20 | `reversed` | not_looked_up | US-listed |
| GFS | -3.54 | -4.92 | -0.60 | `faded` | not_looked_up | US-listed |
| AGX | -3.50 | -2.62 | +4.50 | `reversed` | not_looked_up | US-listed |
| ECVT | -3.50 | -1.65 | +2.26 | `reversed` | not_looked_up | US-listed |
| PWR | -3.50 | -3.81 | -4.30 | `extended` | not_looked_up | US-listed |
| FTNT | -3.46 | -3.01 | +1.66 | `reversed` | not_looked_up | US-listed |
| SPCX | -3.45 | -5.81 | +1.26 | `reversed` | not_looked_up | US-listed |
| APP | -3.43 | -3.05 | -0.26 | `faded` | not_looked_up | US-listed |
| BXMT | -3.42 | +0.55 | -0.28 | `faded` | not_looked_up | US-listed |
| MSTR | -3.42 | -4.20 | +3.11 | `reversed` | not_looked_up | US-listed |
| SYM | -3.42 | -3.26 | +1.69 | `reversed` | sourced | US-listed |
| LQDA | -3.41 | — | -3.94 | `extended` | not_looked_up | US-listed |
| ETN | -3.32 | -4.59 | -0.91 | `faded` | not_looked_up | US-listed |
| NVMI | -3.32 | — | — | `no_close` | not_looked_up | US-listed |
| BETA | -3.29 | -3.90 | +4.66 | `reversed` | not_looked_up | US-listed |
| EXK | -3.29 | — | — | `no_close` | not_looked_up | US-listed |
| KN | -3.29 | -4.46 | +0.85 | `reversed` | not_looked_up | US-listed |
| MSFT | -3.26 | -2.31 | -1.37 | `faded` | not_looked_up | US-listed |
| METAM | +3.25 | — | — | `no_close` | not_looked_up | US-listed |
| XE | -3.25 | -5.56 | -4.75 | `extended` | not_looked_up | US-listed |
| ON | -3.24 | -3.25 | +1.64 | `reversed` | not_looked_up | US-listed |
| MYRG | -3.23 | -3.28 | +0.77 | `reversed` | not_looked_up | US-listed |
| HLIT | -3.15 | -3.76 | -1.01 | `faded` | not_looked_up | US-listed |
| MRNA | -3.15 | -2.01 | -2.89 | `held` | not_looked_up | US-listed |
| SCCO | -3.15 | -3.54 | +3.03 | `reversed` | not_looked_up | US-listed |
| OCTV | -3.10 | -3.23 | +1.17 | `reversed` | not_looked_up | US-listed |
| HBM | -3.09 | — | — | `no_close` | not_looked_up | US-listed |
| AVT | -3.05 | — | +1.37 | `reversed` | not_looked_up | US-listed |
| CAT | -3.05 | -3.83 | +0.67 | `reversed` | not_looked_up | US-listed |
| MCHP | -3.05 | -3.19 | +2.31 | `reversed` | not_looked_up | US-listed |
| ADI | -3.04 | -2.75 | +6.42 | `reversed` | sourced | US-listed |
| COHU | -3.04 | -7.87 | -0.53 | `faded` | not_looked_up | US-listed |
| ASTS | -3.03 | -4.07 | +10.25 | `reversed` | not_looked_up | US-listed |
| COGT | -3.03 | +1.21 | +9.30 | `reversed` | not_looked_up | US-listed |
| NXT | -3.03 | -3.16 | +4.91 | `reversed` | not_looked_up | US-listed |
| NOW | -3.01 | -2.97 | +0.26 | `faded` | not_looked_up | US-listed |
| DY | -3.00 | -3.69 | -0.79 | `faded` | sourced | US-listed |
| CRCL | -2.98 | -3.66 | +0.86 | `reversed` | not_looked_up | US-listed |
| PRIM | -2.98 | -4.64 | +0.85 | `reversed` | not_looked_up | US-listed |
| IBKR | -2.94 | -4.67 | -0.29 | `faded` | not_looked_up | US-listed |
| NPO | -2.89 | -5.00 | -0.62 | `faded` | not_looked_up | US-listed |
| QCOM | -2.85 | -3.21 | +2.24 | `reversed` | not_looked_up | US-listed |
| PTON | -2.84 | -2.13 | +0.71 | `reversed` | not_looked_up | US-listed |
| IONS | -2.82 | +0.00 | +0.54 | `reversed` | not_looked_up | US-listed |
| UEC | -2.82 | -3.05 | +1.98 | `reversed` | not_looked_up | US-listed |
| CEG | -2.79 | — | -3.96 | `extended` | not_looked_up | US-listed |
| CSCO | -2.76 | -3.14 | +0.04 | `faded` | not_looked_up | US-listed |
| TLN | -2.75 | -2.65 | +1.12 | `reversed` | not_looked_up | US-listed |
| AMZN | -2.73 | -3.65 | -3.13 | `extended` | not_looked_up | US-listed |
| TSLA | -2.73 | -3.57 | -1.07 | `faded` | not_looked_up | US-listed |
| ERAS | -2.72 | -2.84 | -0.19 | `flat` | not_looked_up | US-listed |
| NXPI | -2.71 | — | — | `no_close` | not_looked_up | US-listed |
| NRG | -2.63 | -1.82 | +1.10 | `reversed` | not_looked_up | US-listed |
| GOOGM | -2.61 | — | — | `no_close` | not_looked_up | US-listed |
| NEM | -2.59 | -3.60 | +1.72 | `reversed` | not_looked_up | US-listed |
| BMNR | -2.58 | -4.63 | +1.97 | `reversed` | not_looked_up | US-listed |
| TXN | -2.56 | -3.42 | +4.55 | `reversed` | not_looked_up | US-listed |
| CPNG | -2.53 | — | — | `no_close` | not_looked_up | US-listed |
| AVEX | -2.52 | -3.92 | +8.01 | `reversed` | not_looked_up | US-listed |
| MDT | +2.48 | -1.45 | -0.35 | `faded` | sourced | US-listed |
| SWKS | -2.48 | -2.38 | +1.31 | `reversed` | not_looked_up | US-listed |
| IOVA | -2.46 | -1.99 | -2.33 | `held` | not_looked_up | US-listed |
| AEM | -2.44 | — | — | `no_close` | not_looked_up | US-listed |
| AMTM | -2.42 | -1.17 | +0.32 | `faded` | sourced | US-listed |
| AGLT | -2.41 | -2.41 | +20.19 | `reversed` | not_looked_up | US-listed |
| GOOGN | -2.40 | — | — | `no_close` | not_looked_up | US-listed |
| OCUL | +2.38 | -2.38 | -3.17 | `reversed` | not_looked_up | US-listed |
| REPL | -2.38 | -2.47 | -2.56 | `held` | not_looked_up | US-listed |
| ALM | -2.36 | — | — | `no_close` | not_looked_up | US-listed |
| RACE | +2.33 | — | — | `no_close` | not_looked_up | US-listed |
| COIN | -2.24 | -4.55 | +0.88 | `reversed` | not_looked_up | US-listed |
| DE | -2.24 | -4.20 | +4.54 | `reversed` | sourced | US-listed |
| BSP | -2.19 | — | — | `no_close` | sourced | US-listed |
| FRHC | +2.16 | -0.41 | +2.51 | `extended` | not_looked_up | US-listed |
| PTCT | -2.16 | -0.22 | -1.29 | `held` | not_looked_up | US-listed |
| JCI | -2.14 | -3.36 | -0.29 | `faded` | not_looked_up | US-listed |
| BLSH | -2.02 | — | — | `no_close` | sourced | US-listed |
| COCO | -2.01 | +1.10 | +3.02 | `reversed` | not_looked_up | US-listed |
| META | -2.01 | -2.61 | +3.25 | `reversed` | not_looked_up | US-listed |
| ARW | -2.00 | -4.10 | +0.47 | `faded` | not_looked_up | US-listed |
| BHVN | -2.00 | -0.67 | +6.53 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

207 of 229 name(s) carry `not_looked_up`: the morning scanner's own table says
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

