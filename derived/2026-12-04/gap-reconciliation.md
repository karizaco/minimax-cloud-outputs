# Gap reconciliation — 2026-12-04 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-04-reactions.md` and `us-eod/2026-12-04.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 139 PRE_GAP name(s) tagged at the 2026-12-04 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (119 of 119 names): the morning
>    file's `Close` column matches the `2026-12-03` settled closes, so the morning gap
>    resolves into the `2026-12-04` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 20 of 139 PRE_GAP name(s) have no settled row in the 2026-12-04 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3716 of 4869 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 84 | same sign, settled move larger than the morning gap |
| `held` | 17 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 7 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 9 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 20 | no settled row for this name in the session file |
| **total** | **139** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-04` |
| Prior session (the `Close` column) | `2026-12-03` |
| Settled session joined to | `2026-12-04` |
| Prior-session match rate | 100% (119 of 119) |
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
| CURV | -26.09 | -33.91 | -29.78 | `extended` | sourced | US-listed |
| CHPT | +20.85 | +29.62 | +11.49 | `held` | sourced | US-listed |
| ALVO | +17.26 | — | — | `no_close` | not_looked_up | US-listed |
| ZUMZ | -13.86 | -3.92 | -2.94 | `faded` | sourced | US-listed |
| PD | +13.14 | +15.25 | +5.85 | `faded` | sourced | US-listed |
| PATH | -10.96 | -6.22 | -8.50 | `held` | sourced | US-listed |
| SWBI | +10.47 | +4.69 | +0.61 | `faded` | sourced | US-listed |
| S | +9.82 | +9.89 | +19.98 | `extended` | sourced | US-listed |
| AXTI | -7.78 | -7.61 | -11.24 | `extended` | not_looked_up | US-listed |
| CBRS | -7.74 | -9.14 | -17.81 | `extended` | not_looked_up | US-listed |
| SSMR | -7.70 | +0.00 | -1.98 | `faded` | not_looked_up | US-listed |
| CRWV | -7.62 | -7.51 | -12.30 | `extended` | not_looked_up | US-listed |
| COHU | -7.47 | -4.16 | -5.55 | `held` | not_looked_up | US-listed |
| DOCU | +7.39 | +14.30 | +15.05 | `extended` | sourced | US-listed |
| NBIS | -7.06 | — | — | `no_close` | not_looked_up | US-listed |
| COHR | -7.00 | -8.96 | -9.52 | `extended` | not_looked_up | US-listed |
| CHRN | -6.46 | -2.13 | +0.90 | `reversed` | not_looked_up | US-listed |
| UCTT | -6.41 | -5.17 | -8.61 | `extended` | not_looked_up | US-listed |
| AEHR | -6.33 | -6.49 | -10.00 | `extended` | not_looked_up | US-listed |
| CRDO | -6.21 | -7.57 | -10.30 | `extended` | sourced | US-listed |
| ALAB | -6.14 | -7.22 | -7.40 | `extended` | not_looked_up | US-listed |
| SHAZ | -6.14 | -4.94 | -13.63 | `extended` | not_looked_up | US-listed |
| SMTC | -6.06 | -7.05 | -7.05 | `extended` | not_looked_up | US-listed |
| HYMC | -6.05 | -0.28 | -0.39 | `faded` | not_looked_up | US-listed |
| TSEM | -6.01 | — | — | `no_close` | not_looked_up | US-listed |
| ORCL | -5.97 | -5.76 | -9.51 | `extended` | not_looked_up | US-listed |
| LAES | -5.95 | — | — | `no_close` | not_looked_up | US-listed |
| FORM | -5.93 | -6.18 | -7.91 | `extended` | not_looked_up | US-listed |
| USAS | -5.90 | — | — | `no_close` | not_looked_up | US-listed |
| LITE | -5.82 | -6.46 | -5.68 | `held` | not_looked_up | US-listed |
| SITM | -5.82 | -6.67 | -10.20 | `extended` | not_looked_up | US-listed |
| OUST | -5.69 | -5.34 | -7.68 | `extended` | not_looked_up | US-listed |
| WOLF | -5.67 | -6.83 | -7.46 | `extended` | not_looked_up | US-listed |
| TER | -5.64 | -5.84 | -7.57 | `extended` | not_looked_up | US-listed |
| AAOI | -5.63 | -7.39 | -10.22 | `extended` | not_looked_up | US-listed |
| APLD | -5.59 | -5.38 | -10.45 | `extended` | not_looked_up | US-listed |
| INFQ | -5.54 | -5.05 | -9.11 | `extended` | not_looked_up | US-listed |
| MTSI | -5.47 | -5.69 | -8.71 | `extended` | not_looked_up | US-listed |
| NVTS | -5.47 | -6.64 | -7.32 | `extended` | not_looked_up | US-listed |
| PENG | -5.36 | -6.23 | -5.58 | `held` | not_looked_up | US-listed |
| ARQQ | -5.30 | — | — | `no_close` | not_looked_up | US-listed |
| MRVL | -5.30 | -5.70 | -6.01 | `extended` | sourced | US-listed |
| INIO | -5.25 | — | — | `no_close` | not_looked_up | US-listed |
| CLS | -5.18 | — | — | `no_close` | not_looked_up | US-listed |
| IREN | -5.15 | — | — | `no_close` | not_looked_up | US-listed |
| ENTG | -5.14 | -6.38 | -6.62 | `extended` | not_looked_up | US-listed |
| IONQ | -5.14 | -4.01 | -10.62 | `extended` | not_looked_up | US-listed |
| BE | -5.13 | -5.37 | -5.11 | `held` | not_looked_up | US-listed |
| BTDR | -5.06 | — | — | `no_close` | not_looked_up | US-listed |
| POWI | -5.05 | -4.98 | -3.89 | `held` | not_looked_up | US-listed |
| FCEL | -5.04 | -4.95 | -7.55 | `extended` | not_looked_up | US-listed |
| ONTO | -5.03 | -5.56 | -7.04 | `extended` | not_looked_up | US-listed |
| INTC | -4.93 | -5.12 | -7.28 | `extended` | not_looked_up | US-listed |
| RGTI | -4.90 | -4.32 | -11.22 | `extended` | not_looked_up | US-listed |
| CIFR | -4.87 | -6.09 | -5.34 | `extended` | not_looked_up | US-listed |
| MPWR | -4.84 | -5.35 | -8.23 | `extended` | not_looked_up | US-listed |
| KLAC | -4.80 | -5.57 | -5.57 | `extended` | not_looked_up | US-listed |
| NVDA | -4.80 | -6.97 | -7.97 | `extended` | not_looked_up | US-listed |
| QNT | -4.72 | -4.47 | -8.34 | `extended` | not_looked_up | US-listed |
| LRCX | -4.71 | -5.74 | -6.88 | `extended` | not_looked_up | US-listed |
| GEV | -4.70 | -4.56 | -6.70 | `extended` | not_looked_up | US-listed |
| STX | -4.67 | -5.60 | -6.69 | `extended` | not_looked_up | US-listed |
| AMKR | -4.66 | -5.35 | -8.09 | `extended` | not_looked_up | US-listed |
| PDFS | -4.65 | -4.73 | -8.80 | `extended` | not_looked_up | US-listed |
| AMAT | -4.62 | -4.94 | -6.60 | `extended` | not_looked_up | US-listed |
| ICHR | -4.61 | -4.54 | -6.61 | `extended` | not_looked_up | US-listed |
| MXL | -4.58 | -7.78 | -9.56 | `extended` | not_looked_up | US-listed |
| FPS | -4.50 | -4.71 | -8.75 | `extended` | not_looked_up | US-listed |
| VECO | -4.50 | — | -4.42 | `held` | not_looked_up | US-listed |
| AMD | -4.44 | — | -8.12 | `extended` | not_looked_up | US-listed |
| GLW | -4.41 | -5.27 | -5.52 | `extended` | not_looked_up | US-listed |
| VRT | -4.40 | -5.60 | -6.81 | `extended` | not_looked_up | US-listed |
| VSXY | +4.39 | — | +9.62 | `extended` | sourced | US-listed |
| QUBT | -4.35 | -3.06 | -9.42 | `extended` | not_looked_up | US-listed |
| ACLS | -4.29 | -3.52 | -4.60 | `extended` | not_looked_up | US-listed |
| P | -4.29 | -3.77 | -5.78 | `extended` | not_looked_up | US-listed |
| HUT | -4.20 | -4.05 | -8.06 | `extended` | not_looked_up | US-listed |
| CGON | +4.17 | +4.18 | -1.08 | `reversed` | not_looked_up | US-listed |
| SNDK | -4.13 | -4.37 | +1.39 | `reversed` | not_looked_up | US-listed |
| AEIS | -4.12 | -4.49 | -6.27 | `extended` | not_looked_up | US-listed |
| AVGO | -4.07 | -4.68 | -7.91 | `extended` | not_looked_up | US-listed |
| MKSI | -4.06 | -4.48 | -6.54 | `extended` | not_looked_up | US-listed |
| DELL | -4.05 | -5.05 | -5.71 | `extended` | not_looked_up | US-listed |
| FLNC | -3.98 | -4.50 | -6.47 | `extended` | not_looked_up | US-listed |
| MU | -3.96 | -5.47 | -4.47 | `extended` | not_looked_up | US-listed |
| HPE | -3.92 | -4.67 | -3.71 | `held` | not_looked_up | US-listed |
| MCHP | -3.88 | -3.67 | -6.61 | `extended` | not_looked_up | US-listed |
| QBTS | -3.85 | -3.85 | -10.62 | `extended` | not_looked_up | US-listed |
| LSCC | -3.81 | -3.40 | -0.07 | `flat` | not_looked_up | US-listed |
| ALGM | -3.77 | -5.33 | -8.70 | `extended` | not_looked_up | US-listed |
| AYA | -3.77 | — | — | `no_close` | not_looked_up | US-listed |
| CLSK | -3.74 | -4.54 | -11.50 | `extended` | not_looked_up | US-listed |
| MLYS | +3.68 | +1.21 | -1.47 | `reversed` | not_looked_up | US-listed |
| ANET | -3.67 | -3.53 | -2.58 | `held` | not_looked_up | US-listed |
| RMBS | -3.65 | -5.10 | -7.68 | `extended` | not_looked_up | US-listed |
| ADI | -3.60 | -3.50 | -4.32 | `extended` | not_looked_up | US-listed |
| FRVO | -3.48 | -4.18 | -3.71 | `held` | not_looked_up | US-listed |
| QCOM | -3.44 | -3.55 | -4.14 | `extended` | not_looked_up | US-listed |
| NXPI | -3.42 | — | — | `no_close` | not_looked_up | US-listed |
| EROC | -3.28 | -3.79 | -8.14 | `extended` | not_looked_up | US-listed |
| ERO | -3.25 | — | — | `no_close` | not_looked_up | US-listed |
| LILA | -3.25 | +1.36 | +2.73 | `reversed` | not_looked_up | US-listed |
| NVMI | -3.15 | — | — | `no_close` | not_looked_up | US-listed |
| LFTO | -3.09 | -0.12 | -4.04 | `extended` | not_looked_up | US-listed |
| PAGS | -3.07 | — | — | `no_close` | not_looked_up | US-listed |
| BHVN | -3.05 | -0.35 | -0.21 | `flat` | not_looked_up | US-listed |
| AVEX | -2.99 | -1.61 | -3.71 | `extended` | not_looked_up | US-listed |
| TXN | -2.99 | -3.19 | -4.24 | `extended` | not_looked_up | US-listed |
| INOD | -2.98 | -2.54 | -8.55 | `extended` | not_looked_up | US-listed |
| GLXY | -2.97 | -3.48 | -12.05 | `extended` | not_looked_up | US-listed |
| LASR | -2.87 | -5.33 | -7.04 | `extended` | not_looked_up | US-listed |
| LBRT | -2.78 | -4.03 | -2.15 | `held` | not_looked_up | US-listed |
| ALM | -2.76 | — | — | `no_close` | not_looked_up | US-listed |
| FSLY | -2.71 | -1.67 | +3.33 | `reversed` | not_looked_up | US-listed |
| BDC | -2.66 | -1.94 | -1.32 | `faded` | not_looked_up | US-listed |
| VOYG | -2.66 | -3.06 | -3.52 | `extended` | not_looked_up | US-listed |
| AEM | -2.65 | — | — | `no_close` | not_looked_up | US-listed |
| SA | -2.65 | — | — | `no_close` | not_looked_up | US-listed |
| ANT | -2.61 | -0.41 | +4.13 | `reversed` | not_looked_up | US-listed |
| Q | -2.54 | — | -5.09 | `extended` | not_looked_up | US-listed |
| HLIT | -2.52 | -2.62 | -4.78 | `extended` | not_looked_up | US-listed |
| AGI | -2.50 | — | — | `no_close` | not_looked_up | US-listed |
| CAT | -2.42 | -1.53 | -1.61 | `held` | not_looked_up | US-listed |
| SAIL | -2.40 | -0.58 | -4.37 | `extended` | not_looked_up | US-listed |
| MSFT | -2.37 | -1.95 | -3.66 | `extended` | not_looked_up | US-listed |
| NTAP | -2.33 | — | -1.60 | `held` | sourced | US-listed |
| APH | -2.29 | -2.78 | -3.38 | `extended` | not_looked_up | US-listed |
| CUBI | +2.29 | +1.50 | -2.17 | `reversed` | not_looked_up | US-listed |
| ETN | -2.29 | -2.56 | -3.74 | `extended` | not_looked_up | US-listed |
| PSQL | -2.25 | — | — | `no_close` | not_looked_up | US-listed |
| MARA | -2.23 | -2.92 | -12.80 | `extended` | not_looked_up | US-listed |
| CME | +2.18 | +1.20 | +0.73 | `faded` | not_looked_up | US-listed |
| SECZ | -2.16 | -3.09 | -12.13 | `extended` | not_looked_up | US-listed |
| PVH | -2.11 | -2.91 | -2.33 | `held` | sourced | US-listed |
| CPRT | +2.09 | +3.67 | +2.20 | `held` | sourced | US-listed |
| CBRL | +2.07 | +1.66 | +3.71 | `extended` | sourced | US-listed |
| LLY | +2.07 | +1.80 | +2.30 | `held` | not_looked_up | US-listed |
| AGLT | +2.05 | +3.19 | -2.74 | `reversed` | not_looked_up | US-listed |
| DIOD | -2.02 | -4.66 | -4.96 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

124 of 139 name(s) carry `not_looked_up`: the morning scanner's own table says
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

