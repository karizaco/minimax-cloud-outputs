# Gap reconciliation — 2026-12-18 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-18-reactions.md` and `us-eod/2026-12-18.csv` (neither source is modified) · **Built:** 2026-12-27 · **Covers:** 49 PRE_GAP name(s) tagged at the 2026-12-18 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 95% (41 of 43 names): the morning
>    file's `Close` column matches the `2026-12-17` settled closes, so the morning gap
>    resolves into the `2026-12-18` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 6 of 49 PRE_GAP name(s) have no settled row in the 2026-12-18 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3451 of 4869 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 12 | same sign, settled move larger than the morning gap |
| `held` | 5 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 5 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 20 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 6 | no settled row for this name in the session file |
| **total** | **49** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-18` |
| Prior session (the `Close` column) | `2026-12-17` |
| Settled session joined to | `2026-12-18` |
| Prior-session match rate | 95% (41 of 43) |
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
| PRGS | -13.31 | -12.37 | -21.74 | `extended` | not_looked_up | US-listed |
| TROO | +12.73 | — | — | `no_close` | not_looked_up | US-listed |
| DGXX | +8.28 | — | — | `no_close` | not_looked_up | US-listed |
| NEXT | +7.94 | +2.47 | +8.47 | `extended` | not_looked_up | US-listed |
| ELRY | +7.54 | +6.56 | +2.62 | `faded` | not_looked_up | US-listed |
| GTE | +7.04 | — | — | `no_close` | not_looked_up | US-listed |
| ASST | -6.75 | — | +2.40 | `reversed` | not_looked_up | US-listed |
| LIS | +6.53 | +6.59 | +54.82 | `extended` | not_looked_up | US-listed |
| MU | -5.56 | -7.21 | -6.21 | `extended` | not_looked_up | US-listed |
| WGO | -5.52 | -7.44 | -6.00 | `extended` | not_looked_up | US-listed |
| SNDK | -5.32 | -7.63 | -4.38 | `held` | not_looked_up | US-listed |
| MSTR | -5.27 | -5.76 | +0.60 | `reversed` | not_looked_up | US-listed |
| BMNR | -4.88 | -4.48 | +1.28 | `reversed` | not_looked_up | US-listed |
| CRCL | -4.73 | -4.54 | +1.54 | `reversed` | not_looked_up | US-listed |
| RY | -4.30 | — | — | `no_close` | not_looked_up | US-listed |
| COIN | -3.59 | -3.24 | +0.86 | `reversed` | not_looked_up | US-listed |
| DELL | -3.51 | — | +1.31 | `reversed` | not_looked_up | US-listed |
| AAOI | -3.41 | -4.46 | -4.94 | `extended` | not_looked_up | US-listed |
| IAM | +3.31 | — | +0.49 | `faded` | not_looked_up | US-listed |
| KMX | +3.22 | +4.05 | +7.17 | `extended` | not_looked_up | US-listed |
| ADRX | +2.88 | -0.68 | -9.93 | `reversed` | not_looked_up | US-listed |
| HOOD | -2.83 | -2.07 | +0.98 | `reversed` | not_looked_up | US-listed |
| INTC | -2.72 | -2.51 | +0.36 | `faded` | not_looked_up | US-listed |
| PANW | +2.68 | +3.20 | +4.61 | `extended` | not_looked_up | US-listed |
| NVTS | -2.64 | -3.07 | +5.61 | `reversed` | not_looked_up | US-listed |
| MXL | -2.63 | -3.16 | -2.70 | `held` | not_looked_up | US-listed |
| ICHR | -2.59 | -2.68 | -2.95 | `extended` | not_looked_up | US-listed |
| PENG | -2.59 | -3.00 | +0.30 | `faded` | not_looked_up | US-listed |
| EROC | -2.55 | -2.19 | +3.53 | `reversed` | not_looked_up | US-listed |
| AMKR | -2.43 | -1.97 | -1.22 | `held` | not_looked_up | US-listed |
| VIAV | -2.41 | -1.16 | -2.06 | `held` | not_looked_up | US-listed |
| AMBQ | -2.35 | -2.47 | +1.77 | `reversed` | not_looked_up | US-listed |
| IONQ | -2.33 | -2.69 | +11.10 | `reversed` | not_looked_up | US-listed |
| SITM | -2.31 | -1.64 | -0.96 | `faded` | not_looked_up | US-listed |
| LITE | -2.29 | -2.57 | -1.17 | `held` | not_looked_up | US-listed |
| TTMI | -2.29 | — | +1.88 | `reversed` | not_looked_up | US-listed |
| FN | -2.25 | — | — | `no_close` | not_looked_up | US-listed |
| CRDO | -2.24 | -3.36 | -4.39 | `extended` | not_looked_up | US-listed |
| INFQ | -2.23 | — | +4.92 | `reversed` | not_looked_up | US-listed |
| STDN | +2.21 | -0.25 | +3.94 | `extended` | not_looked_up | US-listed |
| SMCI | -2.12 | -1.97 | +2.44 | `reversed` | not_looked_up | US-listed |
| CRWD | +2.11 | +2.49 | +5.81 | `extended` | not_looked_up | US-listed |
| SATA | -2.08 | — | — | `no_close` | not_looked_up | US-listed |
| SHAZ | -2.08 | — | +0.00 | `flat` | not_looked_up | US-listed |
| CLSK | -2.07 | — | +8.37 | `reversed` | not_looked_up | US-listed |
| OUST | -2.07 | -2.41 | +3.97 | `reversed` | not_looked_up | US-listed |
| VSTS | +2.05 | -0.18 | -1.35 | `reversed` | not_looked_up | US-listed |
| LEU | -2.04 | — | +7.53 | `reversed` | not_looked_up | US-listed |
| ABSI | -2.03 | +1.33 | +0.68 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

49 of 49 name(s) carry `not_looked_up`: the morning scanner's own table says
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

