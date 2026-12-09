# Gap reconciliation — 2026-12-08 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-08-reactions.md` and `us-eod/2026-12-08.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 72 PRE_GAP name(s) tagged at the 2026-12-08 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 91% (59 of 65 names): the morning
>    file's `Close` column matches the `2026-12-07` settled closes, so the morning gap
>    resolves into the `2026-12-08` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 7 of 72 PRE_GAP name(s) have no settled row in the 2026-12-08 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3547 of 4858 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 10 | same sign, settled move larger than the morning gap |
| `held` | 12 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 13 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 28 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 7 | no settled row for this name in the session file |
| **total** | **72** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-08` |
| Prior session (the `Close` column) | `2026-12-07` |
| Settled session joined to | `2026-12-08` |
| Prior-session match rate | 91% (59 of 65) |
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
| COGT | -30.86 | -31.67 | -31.93 | `extended` | not_looked_up | US-listed |
| USNA | +20.92 | +25.48 | +13.73 | `held` | not_looked_up | US-listed |
| BKV | +15.12 | +9.96 | +2.71 | `faded` | not_looked_up | US-listed |
| JLHL | +13.48 | — | — | `no_close` | not_looked_up | US-listed |
| THO | -9.34 | -4.94 | -7.13 | `held` | sourced | US-listed |
| MEI | +8.13 | — | +3.35 | `faded` | not_looked_up | US-listed |
| DBI | +7.80 | +20.92 | +7.18 | `held` | sourced | US-listed |
| OLLI | -7.27 | -5.24 | +0.35 | `faded` | sourced | US-listed |
| TOL | -6.62 | -4.97 | -5.66 | `held` | sourced | US-listed |
| EIKN | +6.35 | +0.10 | -4.07 | `reversed` | not_looked_up | US-listed |
| TMC | +5.63 | — | — | `no_close` | not_looked_up | US-listed |
| GLXY | +5.45 | +4.34 | -0.10 | `faded` | not_looked_up | US-listed |
| ZBIO | +5.33 | — | +4.76 | `held` | not_looked_up | US-listed |
| OCUL | +5.03 | +3.64 | -4.68 | `reversed` | not_looked_up | US-listed |
| MOD | +4.70 | +2.38 | +8.36 | `extended` | not_looked_up | US-listed |
| LIME | -4.28 | -9.57 | -7.77 | `extended` | not_looked_up | US-listed |
| T | -4.00 | -4.91 | -0.48 | `faded` | not_looked_up | US-listed |
| ACMR | +3.83 | — | -0.63 | `reversed` | not_looked_up | US-listed |
| AXTI | +3.68 | +1.84 | -0.89 | `reversed` | not_looked_up | US-listed |
| AAOI | +3.56 | +0.93 | -0.70 | `reversed` | not_looked_up | US-listed |
| BHVN | +3.52 | +4.44 | -6.66 | `reversed` | not_looked_up | US-listed |
| ALGM | +3.37 | +1.86 | +0.86 | `faded` | not_looked_up | US-listed |
| UCTT | +3.36 | — | -2.76 | `reversed` | not_looked_up | US-listed |
| SITM | +3.19 | +1.84 | +2.77 | `held` | not_looked_up | US-listed |
| VICR | +3.15 | +1.67 | +1.67 | `held` | not_looked_up | US-listed |
| TSEM | +3.09 | — | — | `no_close` | not_looked_up | US-listed |
| BE | +3.04 | +0.92 | -3.33 | `reversed` | not_looked_up | US-listed |
| MXL | +3.03 | +1.03 | -1.90 | `reversed` | not_looked_up | US-listed |
| NVTS | +3.03 | +1.08 | -3.93 | `reversed` | not_looked_up | US-listed |
| SM | +2.96 | +0.91 | -0.50 | `reversed` | not_looked_up | US-listed |
| PENG | +2.82 | +0.91 | -1.96 | `reversed` | not_looked_up | US-listed |
| BELFB | +2.75 | — | -0.62 | `reversed` | not_looked_up | US-listed |
| WOLF | +2.74 | +0.53 | -3.37 | `reversed` | not_looked_up | US-listed |
| CRWV | +2.70 | +1.44 | -0.82 | `reversed` | not_looked_up | US-listed |
| STRL | +2.68 | -0.14 | -0.11 | `faded` | not_looked_up | US-listed |
| AMKR | +2.66 | +1.20 | -0.13 | `faded` | not_looked_up | US-listed |
| AMD | +2.64 | +1.05 | -2.31 | `reversed` | not_looked_up | US-listed |
| TTMI | +2.59 | — | +0.95 | `faded` | not_looked_up | US-listed |
| ECG | +2.58 | — | -1.86 | `reversed` | not_looked_up | US-listed |
| MTZ | +2.56 | +0.53 | +0.24 | `flat` | not_looked_up | US-listed |
| AAON | +2.55 | +2.46 | +6.10 | `extended` | not_looked_up | US-listed |
| MRVL | +2.54 | +1.36 | +0.00 | `flat` | sourced | US-listed |
| CLS | +2.53 | — | — | `no_close` | not_looked_up | US-listed |
| BELFA | +2.50 | — | -0.83 | `reversed` | not_looked_up | US-listed |
| FLEX | +2.50 | — | — | `no_close` | not_looked_up | US-listed |
| ACCV | +2.47 | +2.46 | +4.43 | `extended` | not_looked_up | US-listed |
| OUST | +2.46 | +1.25 | -2.39 | `reversed` | not_looked_up | US-listed |
| META | +2.43 | +1.41 | +1.48 | `held` | not_looked_up | US-listed |
| AEHR | +2.40 | +0.63 | -5.69 | `reversed` | not_looked_up | US-listed |
| KRMN | +2.38 | +0.74 | +2.59 | `held` | not_looked_up | US-listed |
| TER | +2.38 | +1.62 | -0.18 | `faded` | not_looked_up | US-listed |
| CRDO | +2.33 | -1.36 | -4.24 | `reversed` | sourced | US-listed |
| IREN | +2.33 | — | — | `no_close` | not_looked_up | US-listed |
| FRVO | +2.28 | +0.00 | -3.47 | `reversed` | not_looked_up | US-listed |
| ALAB | +2.27 | -0.21 | -2.89 | `reversed` | not_looked_up | US-listed |
| ONTO | +2.27 | +1.74 | +0.28 | `faded` | not_looked_up | US-listed |
| INTC | +2.26 | +0.99 | -0.54 | `reversed` | not_looked_up | US-listed |
| PL | +2.23 | +1.86 | +0.65 | `faded` | not_looked_up | US-listed |
| VRT | +2.23 | +0.57 | +2.29 | `held` | not_looked_up | US-listed |
| LRCX | +2.20 | +2.00 | -0.74 | `reversed` | not_looked_up | US-listed |
| XE | +2.16 | +0.67 | +1.08 | `held` | not_looked_up | US-listed |
| MU | +2.14 | +0.71 | -1.84 | `reversed` | not_looked_up | US-listed |
| LUNR | +2.13 | +0.30 | +1.32 | `held` | not_looked_up | US-listed |
| LEU | +2.12 | +1.07 | +3.29 | `extended` | not_looked_up | US-listed |
| NBIS | +2.10 | — | — | `no_close` | not_looked_up | US-listed |
| INOD | +2.07 | +0.68 | +2.37 | `extended` | not_looked_up | US-listed |
| RBRK | +2.07 | +0.91 | +8.51 | `extended` | not_looked_up | US-listed |
| BAH | +2.06 | +1.99 | +3.31 | `extended` | not_looked_up | US-listed |
| APLD | +2.05 | +0.08 | -1.82 | `reversed` | not_looked_up | US-listed |
| RIOT | +2.05 | +0.40 | -2.39 | `reversed` | not_looked_up | US-listed |
| KLAC | +2.01 | +1.78 | -0.43 | `faded` | not_looked_up | US-listed |
| FTNT | +2.00 | — | +9.62 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

66 of 72 name(s) carry `not_looked_up`: the morning scanner's own table says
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

