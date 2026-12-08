# Gap reconciliation — 2026-11-17 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-17-reactions.md` and `us-eod/2026-11-17.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 77 PRE_GAP name(s) tagged at the 2026-11-17 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (68 of 68 names): the morning
>    file's `Close` column matches the `2026-11-16` settled closes, so the morning gap
>    resolves into the `2026-11-17` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 9 of 77 PRE_GAP name(s) have no settled row in the 2026-11-17 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3960 of 4887 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 7 | same sign, settled move larger than the morning gap |
| `held` | 11 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 22 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 25 | opposite sign, settled move at least 0.5pp |
| `flat` | 3 | settled move under 0.25pp |
| `no_close` | 9 | no settled row for this name in the session file |
| **total** | **77** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-17` |
| Prior session (the `Close` column) | `2026-11-16` |
| Settled session joined to | `2026-11-17` |
| Prior-session match rate | 100% (68 of 68) |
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
| RCAT | -36.26 | -27.48 | -31.73 | `held` | sourced | US-listed |
| SMWB | +17.65 | — | — | `no_close` | sourced | US-listed |
| LUCK | +14.16 | +20.48 | +25.90 | `extended` | not_looked_up | US-listed |
| COHR | +9.50 | +5.65 | +3.69 | `faded` | not_looked_up | US-listed |
| AAOI | +8.41 | — | +0.13 | `flat` | not_looked_up | US-listed |
| SLS | +7.10 | +221.30 | +156.40 | `extended` | sourced | US-listed |
| KURA | +6.93 | +8.32 | +5.64 | `held` | sourced | US-listed |
| CAI | +6.62 | +1.91 | -5.05 | `reversed` | not_looked_up | US-listed |
| STDN | +6.00 | +0.64 | -0.80 | `reversed` | sourced | US-listed |
| LITE | +5.66 | +3.90 | +2.56 | `faded` | not_looked_up | US-listed |
| MRVL | +5.20 | +3.30 | +2.27 | `faded` | not_looked_up | US-listed |
| TEM | +5.09 | +3.63 | -2.05 | `reversed` | not_looked_up | US-listed |
| ALAB | +4.99 | +2.77 | +4.60 | `held` | not_looked_up | US-listed |
| CRDO | +4.90 | +2.90 | +2.73 | `held` | not_looked_up | US-listed |
| CIEN | +4.83 | +2.48 | +2.76 | `held` | not_looked_up | US-listed |
| NTRA | +4.36 | +1.04 | -0.35 | `faded` | not_looked_up | US-listed |
| TSEM | +4.20 | — | — | `no_close` | not_looked_up | US-listed |
| MBGL | -4.03 | -0.91 | -0.62 | `faded` | sourced | US-listed |
| BUUU | -4.00 | — | — | `no_close` | not_looked_up | US-listed |
| PRG | -3.94 | -4.44 | -2.35 | `held` | not_looked_up | US-listed |
| ACMR | +3.39 | +0.30 | +0.27 | `faded` | not_looked_up | US-listed |
| NBIS | +3.38 | — | — | `no_close` | sourced | US-listed |
| FORM | +3.36 | +1.80 | +2.33 | `held` | not_looked_up | US-listed |
| BE | +3.34 | +2.09 | -2.14 | `reversed` | not_looked_up | US-listed |
| MP | +3.33 | +1.80 | -3.46 | `reversed` | not_looked_up | US-listed |
| TTMI | +3.27 | +1.92 | -2.21 | `reversed` | not_looked_up | US-listed |
| RYTM | -3.24 | -0.65 | +8.46 | `reversed` | not_looked_up | US-listed |
| ALGM | +3.17 | +1.96 | +0.43 | `faded` | not_looked_up | US-listed |
| FPS | +3.16 | +4.52 | +3.11 | `held` | sourced | US-listed |
| SECZ | +3.14 | +0.68 | -5.85 | `reversed` | not_looked_up | US-listed |
| GLW | +3.12 | +1.98 | +2.17 | `held` | not_looked_up | US-listed |
| MXL | +2.94 | — | -1.06 | `reversed` | not_looked_up | US-listed |
| PENG | +2.87 | +3.21 | -0.88 | `reversed` | not_looked_up | US-listed |
| UCTT | +2.85 | +1.61 | +0.63 | `faded` | not_looked_up | US-listed |
| SMTC | +2.84 | +1.90 | +1.43 | `held` | not_looked_up | US-listed |
| QURE | +2.83 | — | — | `no_close` | not_looked_up | US-listed |
| VICR | +2.83 | +3.35 | -1.02 | `reversed` | not_looked_up | US-listed |
| EROC | +2.80 | +2.34 | +0.94 | `faded` | sourced | US-listed |
| BLLN | +2.74 | +2.92 | +1.24 | `faded` | not_looked_up | US-listed |
| ALB | +2.73 | +1.60 | -0.53 | `reversed` | not_looked_up | US-listed |
| AMD | +2.70 | +1.45 | -0.18 | `faded` | not_looked_up | US-listed |
| VIAV | +2.68 | +3.52 | +3.62 | `extended` | not_looked_up | US-listed |
| PRAX | +2.65 | +1.74 | -1.68 | `reversed` | not_looked_up | US-listed |
| TER | +2.64 | +0.91 | +0.99 | `faded` | not_looked_up | US-listed |
| IREN | +2.62 | — | — | `no_close` | not_looked_up | US-listed |
| UNH | -2.60 | -3.13 | -5.41 | `extended` | not_looked_up | US-listed |
| AEHR | +2.59 | +1.69 | -2.43 | `reversed` | not_looked_up | US-listed |
| CAMT | +2.55 | — | — | `no_close` | not_looked_up | US-listed |
| MPWR | +2.50 | +1.52 | +0.23 | `flat` | not_looked_up | US-listed |
| CVS | -2.46 | -3.12 | -3.16 | `extended` | not_looked_up | US-listed |
| NXT | +2.45 | +2.12 | -12.13 | `reversed` | not_looked_up | US-listed |
| GRAL | +2.38 | +3.12 | +0.28 | `faded` | not_looked_up | US-listed |
| QNT | +2.36 | +1.61 | +4.03 | `extended` | not_looked_up | US-listed |
| WOLF | +2.33 | +1.59 | +2.29 | `held` | not_looked_up | US-listed |
| OUST | +2.31 | — | -2.40 | `reversed` | not_looked_up | US-listed |
| SMCI | +2.30 | +1.08 | -3.56 | `reversed` | not_looked_up | US-listed |
| TTWO | +2.30 | +1.03 | -4.50 | `reversed` | not_looked_up | US-listed |
| BELFB | +2.29 | +1.97 | +4.80 | `extended` | not_looked_up | US-listed |
| RCI | -2.28 | — | — | `no_close` | not_looked_up | US-listed |
| AMPX | +2.25 | +0.70 | -5.06 | `reversed` | sourced | US-listed |
| NVTS | +2.25 | +1.78 | -3.55 | `reversed` | not_looked_up | US-listed |
| ICHR | +2.23 | +0.27 | -0.03 | `faded` | not_looked_up | US-listed |
| STX | +2.20 | +2.20 | +1.08 | `faded` | not_looked_up | US-listed |
| URGN | +2.17 | — | — | `no_close` | not_looked_up | US-listed |
| SKYD | +2.13 | -0.28 | -1.91 | `reversed` | not_looked_up | US-listed |
| AMAT | +2.12 | +1.11 | -0.31 | `faded` | sourced | US-listed |
| DELL | +2.12 | +2.31 | +0.72 | `faded` | not_looked_up | US-listed |
| LRCX | +2.11 | +1.66 | -0.05 | `faded` | not_looked_up | US-listed |
| MRNA | +2.08 | +2.14 | -3.95 | `reversed` | not_looked_up | US-listed |
| VRT | +2.08 | +1.75 | +0.79 | `faded` | not_looked_up | US-listed |
| AADX | +2.06 | +1.25 | +0.51 | `faded` | sourced | US-listed |
| APLD | +2.06 | +0.34 | -2.47 | `reversed` | not_looked_up | US-listed |
| LASR | +2.06 | — | +0.63 | `faded` | not_looked_up | US-listed |
| WDC | +2.06 | +1.67 | +0.85 | `faded` | not_looked_up | US-listed |
| SNDK | +2.04 | +0.09 | -1.47 | `reversed` | not_looked_up | US-listed |
| CRWV | +2.00 | -0.38 | +0.02 | `flat` | sourced | US-listed |
| MU | +2.00 | +1.00 | -0.92 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

64 of 77 name(s) carry `not_looked_up`: the morning scanner's own table says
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

