# Gap reconciliation — 2026-11-20 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-20-reactions.md` and `us-eod/2026-11-20.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 121 PRE_GAP name(s) tagged at the 2026-11-20 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 97% (106 of 109 names): the morning
>    file's `Close` column matches the `2026-11-19` settled closes, so the morning gap
>    resolves into the `2026-11-20` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 12 of 121 PRE_GAP name(s) have no settled row in the 2026-11-20 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 4054 of 4881 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 93 | same sign, settled move larger than the morning gap |
| `held` | 5 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 9 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 2 | opposite sign, settled move at least 0.5pp |
| `no_close` | 12 | no settled row for this name in the session file |
| **total** | **121** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-20` |
| Prior session (the `Close` column) | `2026-11-19` |
| Settled session joined to | `2026-11-20` |
| Prior-session match rate | 97% (106 of 109) |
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
| CAPR | +15.01 | +8.37 | +0.80 | `faded` | not_looked_up | US-listed |
| AXTI | -9.21 | -5.77 | -12.26 | `extended` | not_looked_up | US-listed |
| INTU | -8.07 | -8.36 | -12.77 | `extended` | sourced | US-listed |
| AAOI | -8.01 | -5.80 | -16.55 | `extended` | not_looked_up | US-listed |
| NUAI | -7.46 | -5.37 | -11.68 | `extended` | not_looked_up | US-listed |
| BE | -7.14 | -3.63 | -15.29 | `extended` | not_looked_up | US-listed |
| BJ | -7.00 | -2.53 | -5.15 | `held` | sourced | US-listed |
| PURR | -6.90 | -3.10 | -10.95 | `extended` | not_looked_up | US-listed |
| MXL | -6.86 | -4.41 | -13.88 | `extended` | not_looked_up | US-listed |
| ACMR | -6.53 | -3.12 | -12.53 | `extended` | not_looked_up | US-listed |
| AMD | -6.49 | -3.54 | -13.25 | `extended` | not_looked_up | US-listed |
| PENG | -6.37 | -3.72 | -15.20 | `extended` | not_looked_up | US-listed |
| NVTS | -6.14 | -3.63 | -15.20 | `extended` | not_looked_up | US-listed |
| AEHR | -6.13 | — | -16.90 | `extended` | not_looked_up | US-listed |
| SPCX | -6.07 | -4.70 | -7.66 | `extended` | not_looked_up | US-listed |
| NBIS | -5.90 | — | — | `no_close` | not_looked_up | US-listed |
| SKYA | +5.88 | +7.75 | -45.50 | `reversed` | not_looked_up | US-listed |
| LITE | -5.87 | — | -13.96 | `extended` | not_looked_up | US-listed |
| COHR | -5.85 | -3.68 | -12.89 | `extended` | not_looked_up | US-listed |
| CLS | -5.84 | — | — | `no_close` | not_looked_up | US-listed |
| SEZL | -5.69 | -2.39 | -6.08 | `extended` | not_looked_up | US-listed |
| DELL | -5.67 | — | -11.07 | `extended` | not_looked_up | US-listed |
| CRWV | -5.54 | — | -12.02 | `extended` | not_looked_up | US-listed |
| ICHR | -5.53 | -4.98 | -15.15 | `extended` | not_looked_up | US-listed |
| CEVA | -5.47 | -4.61 | -12.46 | `extended` | not_looked_up | US-listed |
| ROST | -5.40 | -3.41 | -2.91 | `held` | sourced | US-listed |
| AGLT | -5.36 | -2.93 | -9.86 | `extended` | not_looked_up | US-listed |
| MRVL | -5.36 | -4.19 | -11.70 | `extended` | not_looked_up | US-listed |
| WULF | -5.34 | -4.49 | -14.94 | `extended` | not_looked_up | US-listed |
| STX | -5.29 | -3.24 | -12.35 | `extended` | not_looked_up | US-listed |
| CIFR | -5.25 | -2.55 | -16.13 | `extended` | not_looked_up | US-listed |
| OUST | -5.18 | -3.76 | -15.48 | `extended` | not_looked_up | US-listed |
| ALOY | -5.06 | -3.56 | -12.87 | `extended` | not_looked_up | US-listed |
| RVMD | +5.06 | +1.38 | +1.13 | `faded` | not_looked_up | US-listed |
| CRDO | -5.01 | -3.82 | -15.23 | `extended` | not_looked_up | US-listed |
| LPTH | -5.01 | -4.16 | -13.89 | `extended` | not_looked_up | US-listed |
| CHRN | -4.94 | — | -6.58 | `extended` | not_looked_up | US-listed |
| REAL | +4.90 | -2.03 | -8.88 | `reversed` | not_looked_up | US-listed |
| WDC | -4.85 | -3.57 | -12.03 | `extended` | not_looked_up | US-listed |
| VRT | -4.80 | -2.21 | -10.16 | `extended` | not_looked_up | US-listed |
| MU | -4.78 | -3.59 | -13.89 | `extended` | not_looked_up | US-listed |
| GLW | -4.69 | -2.74 | -10.96 | `extended` | not_looked_up | US-listed |
| INTC | -4.46 | -2.62 | -7.97 | `extended` | not_looked_up | US-listed |
| ESTC | -4.38 | -2.12 | -1.24 | `faded` | sourced | US-listed |
| IREN | -4.37 | — | — | `no_close` | not_looked_up | US-listed |
| P | -4.27 | -1.99 | -12.69 | `extended` | sourced | US-listed |
| OKTA | -4.25 | -1.55 | -7.44 | `extended` | not_looked_up | US-listed |
| KLIC | -4.19 | — | — | `no_close` | sourced | US-listed |
| GEV | -4.14 | -2.54 | -7.59 | `extended` | not_looked_up | US-listed |
| ANET | -4.00 | -2.42 | -11.60 | `extended` | not_looked_up | US-listed |
| GAP | +3.95 | +7.20 | +10.85 | `extended` | sourced | US-listed |
| USAR | -3.93 | -2.62 | -8.73 | `extended` | not_looked_up | US-listed |
| PLTR | -3.86 | -2.60 | -6.64 | `extended` | not_looked_up | US-listed |
| NET | -3.85 | -1.22 | -9.65 | `extended` | not_looked_up | US-listed |
| QBTS | -3.83 | -2.33 | -10.81 | `extended` | not_looked_up | US-listed |
| CBRS | -3.69 | -2.86 | -4.93 | `extended` | not_looked_up | US-listed |
| PWR | -3.65 | -3.05 | -4.80 | `extended` | not_looked_up | US-listed |
| RBRK | -3.63 | -2.44 | -6.81 | `extended` | not_looked_up | US-listed |
| FIVN | -3.58 | -2.24 | -2.80 | `held` | not_looked_up | US-listed |
| STGW | +3.58 | -0.39 | -0.48 | `faded` | not_looked_up | US-listed |
| INIO | -3.51 | — | — | `no_close` | not_looked_up | US-listed |
| GLXY | -3.49 | -2.60 | -8.93 | `extended` | not_looked_up | US-listed |
| ZS | -3.49 | -1.46 | -5.30 | `extended` | not_looked_up | US-listed |
| CLSK | -3.42 | -1.20 | -16.27 | `extended` | not_looked_up | US-listed |
| ORCL | -3.36 | -1.81 | -8.42 | `extended` | not_looked_up | US-listed |
| META | -3.35 | -2.23 | -5.94 | `extended` | not_looked_up | US-listed |
| FSLY | -3.32 | -4.03 | -11.57 | `extended` | not_looked_up | US-listed |
| AMAT | -3.31 | -2.69 | -10.71 | `extended` | not_looked_up | US-listed |
| LRCX | -3.28 | — | -10.01 | `extended` | not_looked_up | US-listed |
| MARA | -3.28 | -2.32 | -18.57 | `extended` | not_looked_up | US-listed |
| ETN | -3.26 | -1.66 | -5.84 | `extended` | not_looked_up | US-listed |
| NVDA | -3.08 | -1.64 | -12.26 | `extended` | sourced | US-listed |
| QNT | -3.08 | -2.65 | -0.79 | `faded` | not_looked_up | US-listed |
| AVGO | -3.07 | -1.24 | -12.20 | `extended` | not_looked_up | US-listed |
| ZETA | -3.07 | -2.17 | -8.32 | `extended` | not_looked_up | US-listed |
| CORZ | -3.05 | -3.22 | -15.19 | `extended` | not_looked_up | US-listed |
| PPTA | -3.04 | -2.46 | -6.21 | `extended` | sourced | US-listed |
| ECHO | -3.02 | -1.45 | -8.72 | `extended` | not_looked_up | US-listed |
| PGY | -3.01 | -2.94 | -7.66 | `extended` | not_looked_up | US-listed |
| TWLO | -3.01 | -1.57 | -3.52 | `extended` | not_looked_up | US-listed |
| CAT | -2.99 | -1.62 | -4.90 | `extended` | not_looked_up | US-listed |
| NTSK | -2.91 | -1.61 | -3.51 | `extended` | not_looked_up | US-listed |
| TH | -2.91 | -1.85 | -1.32 | `faded` | not_looked_up | US-listed |
| UPST | -2.88 | -2.41 | -7.88 | `extended` | not_looked_up | US-listed |
| CRWD | -2.84 | -2.50 | -5.79 | `extended` | not_looked_up | US-listed |
| HIMS | -2.84 | -3.18 | -8.80 | `extended` | not_looked_up | US-listed |
| AMBA | -2.83 | -1.65 | -9.94 | `extended` | not_looked_up | US-listed |
| TEM | -2.78 | -2.72 | -9.34 | `extended` | not_looked_up | US-listed |
| APH | -2.74 | -2.26 | -7.70 | `extended` | not_looked_up | US-listed |
| APP | -2.70 | -1.32 | -8.10 | `extended` | not_looked_up | US-listed |
| EEFT | -2.63 | -0.03 | -0.48 | `faded` | not_looked_up | US-listed |
| FOUR | -2.53 | +0.13 | +0.47 | `faded` | not_looked_up | US-listed |
| PRIM | -2.50 | -2.21 | -10.83 | `extended` | not_looked_up | US-listed |
| ABCL | -2.48 | — | — | `no_close` | not_looked_up | US-listed |
| KLAC | -2.46 | -2.05 | -10.32 | `extended` | not_looked_up | US-listed |
| SNOW | -2.45 | -1.27 | -5.14 | `extended` | not_looked_up | US-listed |
| SA | -2.44 | — | — | `no_close` | not_looked_up | US-listed |
| HYMC | -2.43 | -2.25 | -8.49 | `extended` | not_looked_up | US-listed |
| PTRN | -2.39 | -2.07 | -1.86 | `held` | not_looked_up | US-listed |
| SNAP | -2.38 | -1.17 | -10.96 | `extended` | not_looked_up | US-listed |
| SNPS | -2.35 | -1.83 | -8.05 | `extended` | not_looked_up | US-listed |
| AMZN | -2.34 | -1.55 | -4.12 | `extended` | not_looked_up | US-listed |
| AYA | -2.31 | — | — | `no_close` | not_looked_up | US-listed |
| EXK | -2.30 | — | — | `no_close` | not_looked_up | US-listed |
| CEG | -2.27 | -1.27 | -5.79 | `extended` | not_looked_up | US-listed |
| JCI | -2.26 | -1.32 | -4.26 | `extended` | not_looked_up | US-listed |
| FTNT | -2.25 | -0.84 | -5.25 | `extended` | not_looked_up | US-listed |
| MSFT | -2.25 | -0.96 | -2.77 | `extended` | not_looked_up | US-listed |
| VVV | -2.25 | -0.87 | -1.60 | `held` | sourced | US-listed |
| CDE | -2.18 | -1.73 | -7.53 | `extended` | not_looked_up | US-listed |
| IBKR | -2.18 | -1.72 | -5.90 | `extended` | not_looked_up | US-listed |
| MAAS | -2.17 | — | — | `no_close` | not_looked_up | US-listed |
| PANW | -2.14 | -0.77 | -5.11 | `extended` | sourced | US-listed |
| VOYG | -2.13 | -2.36 | -14.90 | `extended` | not_looked_up | US-listed |
| AG | -2.12 | — | — | `no_close` | not_looked_up | US-listed |
| BETA | -2.12 | -2.02 | -9.08 | `extended` | not_looked_up | US-listed |
| TSLA | -2.10 | -1.12 | -7.64 | `extended` | not_looked_up | US-listed |
| SCCO | -2.09 | -1.98 | -5.23 | `extended` | not_looked_up | US-listed |
| GCT | -2.04 | -2.22 | -4.33 | `extended` | not_looked_up | US-listed |
| AADX | -2.02 | -0.16 | -0.62 | `faded` | not_looked_up | US-listed |
| EGO | -2.01 | — | — | `no_close` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

110 of 121 name(s) carry `not_looked_up`: the morning scanner's own table says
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

