# Gap reconciliation — 2026-12-17 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-17-reactions.md` and `us-eod/2026-12-17.csv` (neither source is modified) · **Built:** 2026-12-30 · **Covers:** 211 PRE_GAP name(s) tagged at the 2026-12-17 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 86% (159 of 185 names): the morning
>    file's `Close` column matches the `2026-12-16` settled closes, so the morning gap
>    resolves into the `2026-12-17` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 26 of 211 PRE_GAP name(s) have no settled row in the 2026-12-17 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3590 of 4871 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 142 | same sign, settled move larger than the morning gap |
| `held` | 31 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 8 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 4 | opposite sign, settled move at least 0.5pp |
| `no_close` | 26 | no settled row for this name in the session file |
| **total** | **211** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-17` |
| Prior session (the `Close` column) | `2026-12-16` |
| Settled session joined to | `2026-12-17` |
| Prior-session match rate | 86% (159 of 185) |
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
| MRNA | +22.95 | +18.66 | +9.65 | `faded` | not_looked_up | US-listed |
| MLKN | -18.43 | — | -21.64 | `extended` | sourced | US-listed |
| IBRX | +10.83 | +6.71 | +5.02 | `faded` | not_looked_up | US-listed |
| TEM | +9.65 | +8.01 | +12.65 | `extended` | not_looked_up | US-listed |
| SLS | +9.61 | +3.73 | +7.00 | `held` | not_looked_up | US-listed |
| MEI | +8.96 | +23.24 | +37.85 | `extended` | not_looked_up | US-listed |
| BRUN | +8.45 | +9.46 | +30.07 | `extended` | not_looked_up | US-listed |
| ARQQ | +8.12 | — | — | `no_close` | sourced | US-listed |
| ASST | +8.10 | +7.12 | +12.78 | `extended` | not_looked_up | US-listed |
| KMX | +7.85 | +7.18 | +13.69 | `extended` | sourced | US-listed |
| BMNR | +7.79 | +7.61 | +17.58 | `extended` | not_looked_up | US-listed |
| SSNC | +7.71 | +4.79 | +4.20 | `held` | not_looked_up | US-listed |
| IREN | +7.65 | — | — | `no_close` | not_looked_up | US-listed |
| LEN | -7.62 | -7.45 | -5.38 | `held` | sourced | US-listed |
| SBET | +7.35 | +5.88 | +11.37 | `extended` | not_looked_up | US-listed |
| NVTS | +7.23 | +8.70 | +11.01 | `extended` | not_looked_up | US-listed |
| STRD | +7.19 | — | — | `no_close` | not_looked_up | US-listed |
| BTDR | +7.10 | — | — | `no_close` | not_looked_up | US-listed |
| APLD | +7.00 | +8.28 | +5.37 | `held` | not_looked_up | US-listed |
| ATEX | +6.99 | +6.43 | +10.37 | `extended` | not_looked_up | US-listed |
| TWST | +6.98 | +6.73 | +5.52 | `held` | not_looked_up | US-listed |
| ICHR | +6.74 | +8.75 | +11.36 | `extended` | not_looked_up | US-listed |
| USAR | +6.72 | +7.61 | +11.44 | `extended` | not_looked_up | US-listed |
| ACN | +6.70 | — | -2.99 | `reversed` | sourced | US-listed |
| MSTR | +6.68 | +5.57 | +9.54 | `extended` | not_looked_up | US-listed |
| FORM | +6.62 | +5.78 | +8.70 | `extended` | not_looked_up | US-listed |
| DNA | +6.59 | +7.38 | +9.65 | `extended` | not_looked_up | US-listed |
| ONTO | +6.58 | +5.36 | +10.78 | `extended` | not_looked_up | US-listed |
| VICR | +6.55 | +6.57 | +7.01 | `extended` | not_looked_up | US-listed |
| MRVI | +6.52 | +4.93 | +7.46 | `extended` | not_looked_up | US-listed |
| NVAX | +6.48 | +4.46 | +7.91 | `extended` | not_looked_up | US-listed |
| SMTC | +6.43 | — | +7.01 | `extended` | not_looked_up | US-listed |
| MXL | +6.36 | +5.91 | +13.69 | `extended` | not_looked_up | US-listed |
| ARRY | +6.32 | +3.17 | +7.65 | `extended` | not_looked_up | US-listed |
| RXRX | +6.30 | +5.01 | +12.43 | `extended` | not_looked_up | US-listed |
| PENG | +6.06 | +6.41 | +14.10 | `extended` | not_looked_up | US-listed |
| CRWV | +6.02 | +6.07 | +9.55 | `extended` | not_looked_up | US-listed |
| CRML | +5.99 | — | — | `no_close` | not_looked_up | US-listed |
| UMAC | +5.80 | +5.18 | +10.57 | `extended` | not_looked_up | US-listed |
| TTMI | +5.79 | — | +11.97 | `extended` | not_looked_up | US-listed |
| HUT | +5.77 | +8.16 | +5.11 | `held` | not_looked_up | US-listed |
| ALAB | +5.73 | +6.46 | +14.71 | `extended` | not_looked_up | US-listed |
| INOD | +5.68 | +5.58 | +4.64 | `held` | not_looked_up | US-listed |
| ASTS | +5.65 | +5.91 | +12.82 | `extended` | not_looked_up | US-listed |
| BE | +5.60 | +5.94 | +10.58 | `extended` | not_looked_up | US-listed |
| MARA | +5.52 | +5.97 | +8.37 | `extended` | not_looked_up | US-listed |
| AEHR | +5.51 | +7.00 | +13.19 | `extended` | not_looked_up | US-listed |
| AXTI | +5.50 | +7.95 | +9.42 | `extended` | not_looked_up | US-listed |
| PURR | +5.47 | +4.54 | +5.60 | `held` | not_looked_up | US-listed |
| SECZ | +5.46 | +5.91 | +9.85 | `extended` | not_looked_up | US-listed |
| CELC | +5.45 | +0.59 | +0.94 | `faded` | not_looked_up | US-listed |
| FPS | +5.43 | +5.88 | +6.83 | `extended` | not_looked_up | US-listed |
| HBM | +5.43 | — | — | `no_close` | not_looked_up | US-listed |
| OUST | +5.42 | +5.01 | +10.06 | `extended` | not_looked_up | US-listed |
| TER | +5.39 | +6.23 | +7.45 | `extended` | not_looked_up | US-listed |
| CRCL | +5.38 | +4.18 | +10.35 | `extended` | not_looked_up | US-listed |
| AMPX | +5.34 | +6.24 | +5.00 | `held` | not_looked_up | US-listed |
| ACMR | +5.33 | +5.57 | +7.65 | `extended` | not_looked_up | US-listed |
| SITM | +5.32 | +5.74 | +13.92 | `extended` | not_looked_up | US-listed |
| WULF | +5.32 | +7.05 | +2.38 | `faded` | not_looked_up | US-listed |
| LRCX | +5.30 | +5.41 | +7.95 | `extended` | not_looked_up | US-listed |
| VRT | +5.27 | +5.36 | +5.13 | `held` | not_looked_up | US-listed |
| UCTT | +5.21 | +6.69 | +8.34 | `extended` | not_looked_up | US-listed |
| RIOT | +5.20 | +6.33 | +4.66 | `held` | not_looked_up | US-listed |
| HOOD | +5.19 | +4.46 | +12.12 | `extended` | not_looked_up | US-listed |
| SHLS | +5.18 | +2.82 | +8.00 | `extended` | not_looked_up | US-listed |
| TSEM | +5.18 | — | — | `no_close` | not_looked_up | US-listed |
| CLS | +5.17 | — | — | `no_close` | not_looked_up | US-listed |
| AAOI | +5.15 | +5.38 | +12.03 | `extended` | not_looked_up | US-listed |
| COIN | +5.12 | +3.66 | +7.24 | `extended` | not_looked_up | US-listed |
| VIAV | +5.11 | +5.17 | +11.06 | `extended` | not_looked_up | US-listed |
| DOCN | +5.05 | +6.16 | +7.14 | `extended` | not_looked_up | US-listed |
| KLAC | +5.02 | +4.89 | +7.30 | `extended` | not_looked_up | US-listed |
| SNDK | +5.02 | +4.55 | +5.00 | `held` | not_looked_up | US-listed |
| STX | +5.01 | +6.62 | +11.08 | `extended` | not_looked_up | US-listed |
| ONDS | +5.00 | +5.59 | +13.38 | `extended` | not_looked_up | US-listed |
| VSH | +5.00 | +4.06 | +8.49 | `extended` | not_looked_up | US-listed |
| ADRX | -4.98 | +0.98 | +15.97 | `reversed` | not_looked_up | US-listed |
| NBIS | +4.93 | — | — | `no_close` | not_looked_up | US-listed |
| RMBS | +4.92 | +5.18 | +8.74 | `extended` | not_looked_up | US-listed |
| AMKR | +4.91 | — | +8.36 | `extended` | not_looked_up | US-listed |
| P | +4.91 | +5.53 | +4.87 | `held` | not_looked_up | US-listed |
| FLEX | +4.90 | — | — | `no_close` | not_looked_up | US-listed |
| AMBQ | +4.87 | — | +13.74 | `extended` | not_looked_up | US-listed |
| NVDA | +4.85 | — | +11.94 | `extended` | not_looked_up | US-listed |
| WDC | +4.83 | +5.38 | +9.26 | `extended` | not_looked_up | US-listed |
| RDW | +4.81 | — | +9.50 | `extended` | not_looked_up | US-listed |
| SHAZ | +4.76 | +7.39 | +11.83 | `extended` | not_looked_up | US-listed |
| STDN | +4.76 | +0.70 | +13.25 | `extended` | not_looked_up | US-listed |
| ALGM | +4.72 | — | +13.26 | `extended` | not_looked_up | US-listed |
| CAMT | +4.70 | — | — | `no_close` | not_looked_up | US-listed |
| STRL | +4.63 | +6.12 | +6.42 | `extended` | not_looked_up | US-listed |
| LITE | +4.62 | +3.74 | +10.91 | `extended` | not_looked_up | US-listed |
| ABSI | +4.57 | +7.90 | +13.12 | `extended` | not_looked_up | US-listed |
| MTSI | +4.52 | +7.07 | +9.54 | `extended` | not_looked_up | US-listed |
| CRDO | +4.50 | +5.55 | +15.75 | `extended` | not_looked_up | US-listed |
| AMAT | +4.49 | +4.99 | +7.15 | `extended` | not_looked_up | US-listed |
| LGN | +4.45 | +5.90 | +7.02 | `extended` | not_looked_up | US-listed |
| WOLF | +4.44 | +28.99 | +36.75 | `extended` | not_looked_up | US-listed |
| FLY | +4.43 | +2.58 | +6.40 | `extended` | not_looked_up | US-listed |
| AEIS | +4.37 | +4.06 | +6.11 | `extended` | not_looked_up | US-listed |
| FIGR | +4.34 | +3.90 | +6.60 | `extended` | not_looked_up | US-listed |
| TXG | +4.31 | +5.87 | -2.13 | `reversed` | not_looked_up | US-listed |
| SANM | +4.30 | +3.48 | +7.13 | `extended` | not_looked_up | US-listed |
| BETA | +4.29 | +1.76 | +3.31 | `held` | not_looked_up | US-listed |
| COHU | +4.27 | +5.60 | +5.91 | `extended` | not_looked_up | US-listed |
| MKSI | +4.22 | +4.33 | +5.99 | `extended` | not_looked_up | US-listed |
| KLIC | +4.20 | — | — | `no_close` | not_looked_up | US-listed |
| AMSC | +4.19 | +3.99 | +6.93 | `extended` | not_looked_up | US-listed |
| FN | +4.18 | — | — | `no_close` | not_looked_up | US-listed |
| MPWR | +4.15 | +4.63 | +11.51 | `extended` | not_looked_up | US-listed |
| NTAP | +4.15 | +2.65 | +7.38 | `extended` | not_looked_up | US-listed |
| GLW | +4.11 | +4.17 | +6.06 | `extended` | not_looked_up | US-listed |
| CIFR | +4.10 | +4.83 | +13.33 | `extended` | not_looked_up | US-listed |
| HYMC | +4.08 | +2.84 | +3.66 | `held` | not_looked_up | US-listed |
| ECG | +4.00 | +3.68 | +4.76 | `extended` | not_looked_up | US-listed |
| MRVL | +4.00 | +3.58 | +11.06 | `extended` | not_looked_up | US-listed |
| AMD | +3.99 | +4.18 | +11.69 | `extended` | not_looked_up | US-listed |
| CIEN | +3.99 | +4.26 | +6.69 | `extended` | sourced | US-listed |
| POWI | +3.98 | +3.50 | +6.66 | `extended` | not_looked_up | US-listed |
| SCCO | +3.96 | +3.44 | +4.03 | `held` | not_looked_up | US-listed |
| FLNC | +3.85 | +3.13 | -0.08 | `faded` | not_looked_up | US-listed |
| DELL | +3.77 | +4.68 | +8.37 | `extended` | not_looked_up | US-listed |
| INFQ | +3.76 | +4.11 | +13.71 | `extended` | not_looked_up | US-listed |
| AVEX | +3.74 | +1.87 | +9.11 | `extended` | not_looked_up | US-listed |
| FRVO | +3.63 | +4.10 | +9.11 | `extended` | not_looked_up | US-listed |
| ILMN | +3.63 | +4.45 | +2.94 | `held` | not_looked_up | US-listed |
| LBRT | +3.63 | +4.78 | +7.34 | `extended` | not_looked_up | US-listed |
| XE | +3.63 | +3.11 | +5.88 | `extended` | not_looked_up | US-listed |
| EROC | +3.62 | +4.09 | +10.11 | `extended` | not_looked_up | US-listed |
| SMCI | +3.52 | — | +10.46 | `extended` | not_looked_up | US-listed |
| NVT | +3.51 | — | — | `no_close` | not_looked_up | US-listed |
| GEV | +3.47 | +3.26 | +4.98 | `extended` | not_looked_up | US-listed |
| MWH | +3.47 | +2.39 | +6.91 | `extended` | not_looked_up | US-listed |
| NTSK | +3.42 | -2.44 | +1.09 | `faded` | not_looked_up | US-listed |
| CDNA | +3.39 | +3.51 | +2.27 | `held` | not_looked_up | US-listed |
| LASR | +3.35 | +3.38 | +4.80 | `extended` | not_looked_up | US-listed |
| SEI | +3.35 | +5.77 | +6.53 | `extended` | not_looked_up | US-listed |
| AMBA | +3.33 | +2.76 | +4.63 | `extended` | not_looked_up | US-listed |
| MRK | +3.33 | +2.53 | +2.76 | `held` | not_looked_up | US-listed |
| ON | +3.33 | +3.73 | +9.43 | `extended` | not_looked_up | US-listed |
| ORCL | +3.33 | +3.92 | +6.85 | `extended` | sourced | US-listed |
| ANET | +3.28 | +3.38 | +7.64 | `extended` | not_looked_up | US-listed |
| NVMI | +3.26 | — | — | `no_close` | not_looked_up | US-listed |
| ECO | +3.25 | — | — | `no_close` | not_looked_up | US-listed |
| AG | +3.24 | — | — | `no_close` | not_looked_up | US-listed |
| ARHS | +3.22 | +3.31 | +3.22 | `held` | not_looked_up | US-listed |
| TRVI | +3.20 | +1.70 | +2.35 | `held` | not_looked_up | US-listed |
| APH | +3.18 | +3.35 | +5.64 | `extended` | not_looked_up | US-listed |
| GFS | +3.11 | +3.43 | +7.34 | `extended` | not_looked_up | US-listed |
| ETN | +3.09 | +3.46 | +5.24 | `extended` | not_looked_up | US-listed |
| METAM | +3.04 | — | — | `no_close` | not_looked_up | US-listed |
| RBRK | +3.04 | +1.68 | +5.47 | `extended` | not_looked_up | US-listed |
| FFIV | +2.99 | +0.92 | +1.12 | `faded` | not_looked_up | US-listed |
| ANT | +2.97 | +2.21 | +4.56 | `extended` | not_looked_up | US-listed |
| CVI | +2.97 | +1.23 | +5.09 | `extended` | not_looked_up | US-listed |
| TSLA | +2.95 | +2.67 | +3.47 | `extended` | not_looked_up | US-listed |
| LSCC | +2.94 | +3.11 | +6.39 | `extended` | not_looked_up | US-listed |
| PWR | +2.94 | +3.78 | +7.73 | `extended` | not_looked_up | US-listed |
| SVM | +2.94 | — | — | `no_close` | not_looked_up | US-listed |
| DAVE | +2.93 | +1.46 | +3.00 | `held` | not_looked_up | US-listed |
| PDFS | +2.89 | +5.23 | +7.88 | `extended` | not_looked_up | US-listed |
| CEG | +2.86 | +2.42 | +6.39 | `extended` | not_looked_up | US-listed |
| VLO | +2.83 | +1.35 | +4.23 | `extended` | not_looked_up | US-listed |
| AGX | +2.79 | +3.91 | +6.14 | `extended` | not_looked_up | US-listed |
| CRWD | +2.75 | +1.79 | +2.55 | `held` | not_looked_up | US-listed |
| XENE | +2.72 | — | — | `no_close` | not_looked_up | US-listed |
| NXPI | +2.71 | — | — | `no_close` | not_looked_up | US-listed |
| SNOW | +2.69 | +2.03 | +1.53 | `held` | not_looked_up | US-listed |
| MU | +2.66 | +1.94 | +7.37 | `extended` | sourced | US-listed |
| ADI | +2.64 | +2.92 | +7.02 | `extended` | not_looked_up | US-listed |
| NET | +2.63 | +2.63 | +4.90 | `extended` | not_looked_up | US-listed |
| PANW | +2.62 | +1.41 | +2.42 | `held` | not_looked_up | US-listed |
| Q | +2.62 | +3.63 | +5.54 | `extended` | not_looked_up | US-listed |
| PLXS | +2.61 | — | +3.16 | `extended` | not_looked_up | US-listed |
| WGS | +2.60 | +3.31 | -0.23 | `faded` | not_looked_up | US-listed |
| INTC | +2.58 | +2.69 | +9.45 | `extended` | not_looked_up | US-listed |
| RKLB | +2.57 | +2.25 | +5.50 | `extended` | not_looked_up | US-listed |
| GNRC | +2.54 | +2.84 | +4.12 | `extended` | not_looked_up | US-listed |
| KKR | +2.54 | +1.02 | +4.10 | `extended` | not_looked_up | US-listed |
| NTRA | +2.53 | +2.48 | -0.58 | `reversed` | not_looked_up | US-listed |
| HAFN | +2.52 | — | — | `no_close` | not_looked_up | US-listed |
| PTEN | +2.51 | +3.39 | +2.98 | `extended` | not_looked_up | US-listed |
| CAT | +2.47 | +2.57 | +4.61 | `extended` | not_looked_up | US-listed |
| TXN | +2.46 | +2.67 | +6.52 | `extended` | not_looked_up | US-listed |
| CYTK | +2.44 | +0.91 | +5.71 | `extended` | not_looked_up | US-listed |
| CLF | +2.43 | +2.43 | +2.24 | `held` | not_looked_up | US-listed |
| AEM | +2.42 | — | — | `no_close` | not_looked_up | US-listed |
| SNPS | +2.41 | +3.19 | +5.24 | `extended` | not_looked_up | US-listed |
| HLIT | +2.38 | +2.28 | +4.18 | `extended` | not_looked_up | US-listed |
| AVT | +2.34 | — | +4.04 | `extended` | not_looked_up | US-listed |
| JBL | +2.32 | +1.32 | +7.24 | `extended` | sourced | US-listed |
| QCOM | +2.32 | +3.12 | +6.94 | `extended` | not_looked_up | US-listed |
| AZTA | +2.31 | +1.86 | +2.27 | `held` | not_looked_up | US-listed |
| EXK | +2.25 | — | — | `no_close` | not_looked_up | US-listed |
| WFC | +2.24 | +1.60 | +3.65 | `extended` | not_looked_up | US-listed |
| DHT | +2.20 | — | — | `no_close` | not_looked_up | US-listed |
| ATEN | +2.19 | +1.74 | +1.99 | `held` | not_looked_up | US-listed |
| SSMR | +2.17 | +3.25 | +6.43 | `extended` | not_looked_up | US-listed |
| NOW | +2.16 | +1.45 | +4.27 | `extended` | not_looked_up | US-listed |
| PLTR | +2.15 | +2.19 | +6.51 | `extended` | not_looked_up | US-listed |
| AGLT | +2.14 | -0.19 | +23.59 | `extended` | not_looked_up | US-listed |
| VVVV | +2.13 | — | — | `no_close` | not_looked_up | US-listed |
| LMND | +2.12 | +2.04 | +1.97 | `held` | not_looked_up | US-listed |
| GOOG | +2.10 | +2.06 | +5.12 | `extended` | not_looked_up | US-listed |
| GOOGL | +2.09 | +1.96 | +5.26 | `extended` | not_looked_up | US-listed |
| KOD | +2.08 | +8.28 | +1.13 | `held` | not_looked_up | US-listed |
| UPST | +2.07 | +0.85 | +5.83 | `extended` | not_looked_up | US-listed |
| EPD | +2.06 | +0.81 | +1.09 | `held` | not_looked_up | US-listed |
| QXO | +2.06 | -0.10 | +4.31 | `extended` | not_looked_up | US-listed |
| CDNS | +2.04 | +3.71 | +4.92 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

202 of 211 name(s) carry `not_looked_up`: the morning scanner's own table says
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

