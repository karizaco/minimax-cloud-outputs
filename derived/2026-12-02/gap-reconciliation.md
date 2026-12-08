# Gap reconciliation — 2026-12-02 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-02-reactions.md` and `us-eod/2026-12-02.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 112 PRE_GAP name(s) tagged at the 2026-12-02 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 96% (98 of 102 names): the morning
>    file's `Close` column matches the `2026-12-01` settled closes, so the morning gap
>    resolves into the `2026-12-02` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 10 of 112 PRE_GAP name(s) have no settled row in the 2026-12-02 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3818 of 4895 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 18 | same sign, settled move larger than the morning gap |
| `held` | 23 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 25 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 34 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 10 | no settled row for this name in the session file |
| **total** | **112** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-02` |
| Prior session (the `Close` column) | `2026-12-01` |
| Settled session joined to | `2026-12-02` |
| Prior-session match rate | 96% (98 of 102) |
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
| GTLB | +27.05 | — | +12.91 | `faded` | sourced | US-listed |
| CXM | -17.19 | -9.48 | -4.36 | `faded` | sourced | US-listed |
| MDB | -12.63 | -12.08 | -19.38 | `extended` | sourced | US-listed |
| CRNC | +12.43 | +14.80 | +9.08 | `held` | sourced | US-listed |
| INN | -9.89 | -10.78 | -8.34 | `held` | not_looked_up | US-listed |
| CRDO | -9.46 | -6.67 | -3.42 | `faded` | sourced | US-listed |
| ALAB | -9.20 | -9.32 | -8.31 | `held` | not_looked_up | US-listed |
| SIG | -9.14 | -3.80 | -1.76 | `faded` | sourced | US-listed |
| DNTH | +8.51 | -0.34 | -9.49 | `reversed` | not_looked_up | US-listed |
| IEP | +8.18 | +1.11 | +4.83 | `held` | not_looked_up | US-listed |
| NWL | +6.99 | +10.07 | +17.75 | `extended` | not_looked_up | US-listed |
| NP | -6.25 | -2.61 | -3.71 | `held` | not_looked_up | US-listed |
| AEHL | -5.94 | — | — | `no_close` | not_looked_up | US-listed |
| MRVL | -5.85 | -5.86 | +0.13 | `faded` | sourced | US-listed |
| RKT | +5.71 | — | +3.32 | `held` | not_looked_up | US-listed |
| LITE | -5.27 | -5.24 | +1.19 | `reversed` | not_looked_up | US-listed |
| CDZI | +5.23 | -0.82 | -5.43 | `reversed` | not_looked_up | US-listed |
| ENLT | +5.21 | — | — | `no_close` | not_looked_up | US-listed |
| UMAC | +5.19 | +9.45 | +15.53 | `extended` | not_looked_up | US-listed |
| AXTI | -5.10 | -5.57 | -3.87 | `held` | not_looked_up | US-listed |
| BKD | +4.74 | +5.78 | +5.01 | `extended` | not_looked_up | US-listed |
| NTAP | -4.70 | -5.95 | -6.73 | `extended` | sourced | US-listed |
| DOCN | -4.20 | -1.34 | -0.94 | `faded` | not_looked_up | US-listed |
| COHR | -4.13 | -3.69 | -1.96 | `faded` | not_looked_up | US-listed |
| BE | -4.01 | -3.52 | -0.66 | `faded` | not_looked_up | US-listed |
| LSCC | -3.95 | -1.64 | +0.08 | `faded` | not_looked_up | US-listed |
| SHAZ | -3.81 | -4.62 | +4.35 | `reversed` | not_looked_up | US-listed |
| VSTS | +3.80 | +4.88 | +3.42 | `held` | sourced | US-listed |
| CRWV | -3.78 | -3.82 | +2.12 | `reversed` | not_looked_up | US-listed |
| OUST | -3.78 | — | +0.76 | `reversed` | not_looked_up | US-listed |
| FRVO | -3.63 | -1.50 | +3.01 | `reversed` | not_looked_up | US-listed |
| TSEM | -3.60 | — | — | `no_close` | not_looked_up | US-listed |
| AMBQ | -3.54 | -2.74 | -0.20 | `flat` | not_looked_up | US-listed |
| ECG | -3.53 | — | +5.13 | `reversed` | not_looked_up | US-listed |
| DELL | -3.52 | — | +1.25 | `reversed` | not_looked_up | US-listed |
| ICHR | -3.52 | -3.66 | -2.33 | `held` | not_looked_up | US-listed |
| NBIS | -3.52 | — | — | `no_close` | not_looked_up | US-listed |
| TTMI | -3.50 | -2.75 | -1.33 | `faded` | not_looked_up | US-listed |
| NVTS | -3.48 | -3.60 | -1.08 | `faded` | not_looked_up | US-listed |
| CIEN | -3.40 | -2.50 | -1.52 | `faded` | not_looked_up | US-listed |
| FN | -3.37 | — | — | `no_close` | not_looked_up | US-listed |
| OKTA | -3.33 | -1.89 | +1.94 | `reversed` | sourced | US-listed |
| WDC | -3.33 | -2.61 | -4.15 | `extended` | not_looked_up | US-listed |
| WOLF | -3.32 | -2.29 | -4.09 | `extended` | not_looked_up | US-listed |
| MTSI | -3.30 | -3.40 | -1.55 | `faded` | not_looked_up | US-listed |
| COHU | -3.29 | -2.88 | +3.04 | `reversed` | not_looked_up | US-listed |
| PENG | -3.29 | -2.96 | +0.56 | `reversed` | not_looked_up | US-listed |
| VSH | -3.24 | -2.64 | -5.88 | `extended` | not_looked_up | US-listed |
| STX | -3.23 | — | -2.75 | `held` | not_looked_up | US-listed |
| ANT | -3.21 | -3.52 | +0.90 | `reversed` | not_looked_up | US-listed |
| AEHR | -3.18 | -2.24 | -0.35 | `faded` | not_looked_up | US-listed |
| INTC | -3.17 | -2.77 | -3.26 | `held` | not_looked_up | US-listed |
| ENTG | -3.10 | -2.58 | -0.97 | `faded` | not_looked_up | US-listed |
| VICR | -3.10 | -3.14 | +3.55 | `reversed` | not_looked_up | US-listed |
| NTSK | -3.07 | -1.77 | +2.27 | `reversed` | sourced | US-listed |
| SMCI | -3.06 | -2.58 | -0.20 | `flat` | not_looked_up | US-listed |
| IREN | -3.04 | — | — | `no_close` | not_looked_up | US-listed |
| GLXY | -3.03 | -3.79 | -1.89 | `held` | not_looked_up | US-listed |
| RKLB | -3.02 | -1.87 | +0.64 | `reversed` | not_looked_up | US-listed |
| IONQ | -3.01 | -3.05 | +3.19 | `reversed` | not_looked_up | US-listed |
| POWL | -3.00 | -1.86 | -0.27 | `faded` | not_looked_up | US-listed |
| MXL | -2.97 | -4.02 | -1.92 | `held` | not_looked_up | US-listed |
| RDW | -2.97 | -2.41 | +0.42 | `faded` | not_looked_up | US-listed |
| RGTI | -2.97 | -3.02 | +4.43 | `reversed` | not_looked_up | US-listed |
| NVMI | -2.94 | — | — | `no_close` | not_looked_up | US-listed |
| CBRS | -2.93 | -2.91 | +4.71 | `reversed` | not_looked_up | US-listed |
| GLW | -2.89 | -2.62 | -2.03 | `held` | not_looked_up | US-listed |
| PINS | +2.87 | +2.35 | +0.61 | `faded` | not_looked_up | US-listed |
| ALGM | -2.86 | -1.91 | +0.41 | `faded` | not_looked_up | US-listed |
| FPS | -2.85 | -2.51 | -1.30 | `faded` | not_looked_up | US-listed |
| SANM | -2.81 | -2.29 | -1.51 | `held` | not_looked_up | US-listed |
| SEI | -2.80 | -0.90 | +4.62 | `reversed` | not_looked_up | US-listed |
| ANDG | -2.79 | +0.41 | +4.54 | `reversed` | not_looked_up | US-listed |
| VIAV | -2.78 | -2.26 | -2.05 | `held` | not_looked_up | US-listed |
| CAMT | -2.77 | — | — | `no_close` | not_looked_up | US-listed |
| CIFR | -2.77 | -2.84 | +2.48 | `reversed` | not_looked_up | US-listed |
| AMD | -2.69 | -2.11 | -1.27 | `faded` | not_looked_up | US-listed |
| P | -2.68 | -1.61 | +0.09 | `faded` | not_looked_up | US-listed |
| SITM | -2.68 | -2.81 | -2.31 | `held` | not_looked_up | US-listed |
| QNT | -2.63 | — | +12.19 | `reversed` | not_looked_up | US-listed |
| MKSI | -2.58 | -0.81 | +0.05 | `faded` | not_looked_up | US-listed |
| AMPX | -2.56 | -3.07 | -4.03 | `extended` | not_looked_up | US-listed |
| EROC | -2.54 | — | +11.60 | `reversed` | not_looked_up | US-listed |
| ON | -2.51 | -1.42 | -3.67 | `extended` | not_looked_up | US-listed |
| QBTS | -2.50 | -3.07 | +6.59 | `reversed` | not_looked_up | US-listed |
| APLD | -2.48 | — | +2.62 | `reversed` | not_looked_up | US-listed |
| MU | -2.48 | -2.47 | -1.65 | `held` | not_looked_up | US-listed |
| TER | -2.48 | -1.97 | -3.10 | `extended` | not_looked_up | US-listed |
| AVEX | -2.47 | -1.04 | +3.90 | `reversed` | not_looked_up | US-listed |
| PLPC | -2.44 | -1.23 | -1.71 | `held` | not_looked_up | US-listed |
| KLAC | -2.35 | -1.90 | -3.73 | `extended` | not_looked_up | US-listed |
| WULF | -2.35 | -2.20 | +2.43 | `reversed` | not_looked_up | US-listed |
| AMAT | -2.34 | -2.00 | -4.17 | `extended` | not_looked_up | US-listed |
| VRT | -2.32 | -2.02 | +0.15 | `faded` | not_looked_up | US-listed |
| PLXS | -2.31 | -1.94 | -1.42 | `held` | not_looked_up | US-listed |
| NVT | -2.30 | — | — | `no_close` | not_looked_up | US-listed |
| MARA | -2.27 | -2.43 | +3.57 | `reversed` | not_looked_up | US-listed |
| PRIM | -2.27 | -1.02 | +6.24 | `reversed` | not_looked_up | US-listed |
| DIOD | -2.26 | -1.98 | -6.86 | `extended` | not_looked_up | US-listed |
| QUBT | -2.25 | -2.63 | +4.13 | `reversed` | not_looked_up | US-listed |
| AEIS | -2.24 | -2.02 | -2.40 | `held` | not_looked_up | US-listed |
| CRTO | -2.20 | — | — | `no_close` | not_looked_up | US-listed |
| STRL | -2.20 | -1.50 | +4.87 | `reversed` | not_looked_up | US-listed |
| POWI | -2.19 | -2.04 | -6.78 | `extended` | not_looked_up | US-listed |
| LASR | -2.17 | -0.49 | -1.20 | `held` | not_looked_up | US-listed |
| MPWR | -2.16 | -2.10 | -3.79 | `extended` | not_looked_up | US-listed |
| SHLS | -2.12 | -0.71 | -9.96 | `extended` | not_looked_up | US-listed |
| PSX | +2.07 | +0.72 | +0.80 | `faded` | not_looked_up | US-listed |
| CRWD | -2.05 | -2.15 | +2.70 | `reversed` | not_looked_up | US-listed |
| PURR | -2.05 | -3.13 | -3.37 | `extended` | not_looked_up | US-listed |
| CLSK | -2.04 | -2.88 | +7.79 | `reversed` | not_looked_up | US-listed |
| NEM | +2.01 | +2.07 | +2.07 | `held` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

101 of 112 name(s) carry `not_looked_up`: the morning scanner's own table says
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

