# Gap reconciliation — 2026-11-18 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-18-reactions.md` and `us-eod/2026-11-18.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 49 PRE_GAP name(s) tagged at the 2026-11-18 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 95% (38 of 40 names): the morning
>    file's `Close` column matches the `2026-11-17` settled closes, so the morning gap
>    resolves into the `2026-11-18` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 9 of 49 PRE_GAP name(s) have no settled row in the 2026-11-18 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3828 of 4887 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 8 | same sign, settled move larger than the morning gap |
| `held` | 9 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 8 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 14 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 9 | no settled row for this name in the session file |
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
| Fire date | `2026-11-18` |
| Prior session (the `Close` column) | `2026-11-17` |
| Settled session joined to | `2026-11-18` |
| Prior-session match rate | 95% (38 of 40) |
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
| GLBE | -12.58 | — | — | `no_close` | sourced | US-listed |
| AAOI | -9.95 | -8.71 | -9.80 | `held` | not_looked_up | US-listed |
| CHRN | -9.14 | -0.51 | -1.75 | `faded` | not_looked_up | US-listed |
| BRBR | +8.99 | +19.87 | +23.96 | `extended` | sourced | US-listed |
| BLSH | +8.72 | — | — | `no_close` | sourced | US-listed |
| BORR | +8.17 | — | — | `no_close` | sourced | US-listed |
| CAPR | +7.95 | +4.40 | -4.52 | `reversed` | not_looked_up | US-listed |
| PEPG | +7.57 | +6.96 | -1.29 | `reversed` | not_looked_up | US-listed |
| TJX | +6.28 | +5.47 | +8.01 | `extended` | sourced | US-listed |
| TTWO | +6.05 | +4.27 | +6.23 | `held` | not_looked_up | US-listed |
| HYMC | -5.93 | -5.86 | -2.80 | `faded` | not_looked_up | US-listed |
| SVRA | +5.79 | +2.68 | +5.36 | `held` | not_looked_up | US-listed |
| ANGX | +5.56 | +6.39 | +2.29 | `faded` | not_looked_up | US-listed |
| PRMB | -5.36 | -8.99 | -5.40 | `held` | not_looked_up | US-listed |
| TNDM | +5.28 | +3.63 | -0.06 | `faded` | not_looked_up | US-listed |
| USAS | -5.16 | — | — | `no_close` | sourced | US-listed |
| GAU | -5.12 | — | — | `no_close` | not_looked_up | US-listed |
| AG | -5.03 | — | — | `no_close` | not_looked_up | US-listed |
| LOW | -4.74 | -3.85 | +0.95 | `reversed` | sourced | US-listed |
| NEM | -3.74 | -4.04 | -6.11 | `extended` | not_looked_up | US-listed |
| SA | -3.58 | — | — | `no_close` | sourced | US-listed |
| QBTS | +3.47 | +2.35 | -4.83 | `reversed` | not_looked_up | US-listed |
| FLUT | +3.41 | -0.07 | -3.55 | `reversed` | not_looked_up | US-listed |
| COHR | +3.39 | — | +0.81 | `faded` | not_looked_up | US-listed |
| SCCO | -3.36 | -5.47 | -5.92 | `extended` | not_looked_up | US-listed |
| BELFB | +3.35 | +1.65 | +3.39 | `held` | not_looked_up | US-listed |
| BSP | +3.35 | — | — | `no_close` | not_looked_up | US-listed |
| FCX | -3.24 | -5.71 | -7.03 | `extended` | not_looked_up | US-listed |
| AMBQ | +3.21 | +0.57 | +0.61 | `faded` | not_looked_up | US-listed |
| IE | -3.17 | -3.73 | -5.24 | `extended` | not_looked_up | US-listed |
| GENB | +3.15 | +0.30 | +5.49 | `extended` | sourced | US-listed |
| SMMT | -3.09 | -4.03 | -1.59 | `held` | not_looked_up | US-listed |
| DELL | +2.85 | +1.76 | -2.94 | `reversed` | not_looked_up | US-listed |
| NVDA | +2.85 | +2.38 | -2.89 | `reversed` | sourced | US-listed |
| AEM | -2.78 | — | — | `no_close` | not_looked_up | US-listed |
| INFQ | +2.65 | +1.99 | +1.13 | `faded` | sourced | US-listed |
| FIX | +2.45 | +1.91 | +3.54 | `extended` | not_looked_up | US-listed |
| AXTI | +2.42 | — | -2.22 | `reversed` | not_looked_up | US-listed |
| ALAB | +2.41 | +2.13 | +2.46 | `held` | not_looked_up | US-listed |
| STX | +2.38 | +3.25 | +2.28 | `held` | not_looked_up | US-listed |
| FPS | +2.36 | +2.36 | +2.31 | `held` | sourced | US-listed |
| RGTI | +2.25 | +1.66 | -1.54 | `reversed` | not_looked_up | US-listed |
| IONQ | +2.21 | +2.82 | -5.51 | `reversed` | not_looked_up | US-listed |
| FLY | +2.19 | +1.40 | -4.66 | `reversed` | not_looked_up | US-listed |
| FUN | -2.19 | -1.82 | +7.56 | `reversed` | not_looked_up | US-listed |
| NXT | +2.08 | +0.34 | -0.09 | `faded` | not_looked_up | US-listed |
| MRVL | +2.06 | +2.22 | -2.15 | `reversed` | not_looked_up | US-listed |
| KLAC | +2.03 | +2.01 | +0.21 | `flat` | not_looked_up | US-listed |
| MTSI | +2.00 | — | -2.77 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

37 of 49 name(s) carry `not_looked_up`: the morning scanner's own table says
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

