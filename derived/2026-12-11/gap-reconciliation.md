# Gap reconciliation — 2026-12-11 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-11-reactions.md` and `us-eod/2026-12-11.csv` (neither source is modified) · **Built:** 2026-12-31 · **Covers:** 59 PRE_GAP name(s) tagged at the 2026-12-11 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 88% (38 of 43 names): the morning
>    file's `Close` column matches the `2026-12-10` settled closes, so the morning gap
>    resolves into the `2026-12-11` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 16 of 59 PRE_GAP name(s) have no settled row in the 2026-12-11 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3818 of 4854 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 18 | same sign, settled move larger than the morning gap |
| `held` | 9 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 6 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 9 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 16 | no settled row for this name in the session file |
| **total** | **59** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-11` |
| Prior session (the `Close` column) | `2026-12-10` |
| Settled session joined to | `2026-12-11` |
| Prior-session match rate | 88% (38 of 43) |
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
| SFIX | +17.12 | +19.06 | +54.71 | `extended` | sourced | US-listed |
| GME | -14.82 | -14.08 | -17.53 | `extended` | sourced | US-listed |
| PL | -14.24 | -10.89 | -4.43 | `faded` | sourced | US-listed |
| RH | -10.34 | -7.10 | -22.46 | `extended` | sourced | US-listed |
| MITK | +8.25 | — | +0.96 | `faded` | sourced | US-listed |
| NAT | -6.86 | — | — | `no_close` | not_looked_up | US-listed |
| IOND | +6.23 | +0.16 | -5.26 | `reversed` | not_looked_up | US-listed |
| PFG | -5.97 | -3.14 | -8.63 | `extended` | not_looked_up | US-listed |
| TRLV | +5.96 | +5.83 | +5.14 | `held` | not_looked_up | US-listed |
| RY | +5.74 | — | — | `no_close` | not_looked_up | US-listed |
| JBLU | +5.62 | +8.32 | +15.23 | `extended` | not_looked_up | US-listed |
| DELL | -5.40 | -8.37 | -8.79 | `extended` | not_looked_up | US-listed |
| UAL | +5.13 | +4.99 | +10.76 | `extended` | not_looked_up | US-listed |
| APP | +4.71 | +3.72 | +2.30 | `faded` | not_looked_up | US-listed |
| NET | +4.26 | +3.27 | -6.44 | `reversed` | not_looked_up | US-listed |
| MPC | -3.69 | — | -2.93 | `held` | not_looked_up | US-listed |
| RCL | +3.62 | +3.98 | +1.35 | `faded` | not_looked_up | US-listed |
| VLO | -3.61 | -2.93 | -3.65 | `held` | not_looked_up | US-listed |
| HYMC | +3.54 | +2.84 | +3.61 | `held` | not_looked_up | US-listed |
| ABNB | +3.49 | +2.72 | +2.99 | `held` | not_looked_up | US-listed |
| CNQ | -3.41 | — | — | `no_close` | not_looked_up | US-listed |
| TTE | -3.27 | — | — | `no_close` | not_looked_up | US-listed |
| ELE | +3.25 | — | — | `no_close` | not_looked_up | US-listed |
| AU | +3.24 | — | — | `no_close` | not_looked_up | US-listed |
| WMB | -3.08 | -2.40 | -3.57 | `extended` | not_looked_up | US-listed |
| COP | -3.07 | -4.59 | -5.03 | `extended` | not_looked_up | US-listed |
| EOG | -2.99 | -4.87 | -5.34 | `extended` | not_looked_up | US-listed |
| PPTA | +2.99 | +3.44 | +1.63 | `held` | not_looked_up | US-listed |
| SU | -2.99 | — | — | `no_close` | not_looked_up | US-listed |
| XOM | -2.95 | -4.04 | -5.28 | `extended` | not_looked_up | US-listed |
| MU | +2.94 | +2.65 | +6.74 | `extended` | not_looked_up | US-listed |
| EGO | +2.93 | — | — | `no_close` | not_looked_up | US-listed |
| AEM | +2.80 | — | — | `no_close` | not_looked_up | US-listed |
| CVX | -2.78 | -4.19 | -5.52 | `extended` | not_looked_up | US-listed |
| VKTX | -2.78 | -4.11 | -5.62 | `extended` | not_looked_up | US-listed |
| EXK | +2.77 | — | — | `no_close` | not_looked_up | US-listed |
| SA | +2.76 | — | — | `no_close` | not_looked_up | US-listed |
| WPM | +2.75 | — | — | `no_close` | not_looked_up | US-listed |
| PRU | +2.71 | -1.01 | -2.93 | `reversed` | not_looked_up | US-listed |
| GLXY | +2.61 | +1.61 | -8.04 | `reversed` | not_looked_up | US-listed |
| AG | +2.57 | — | — | `no_close` | not_looked_up | US-listed |
| CEG | +2.50 | +1.72 | -3.09 | `reversed` | not_looked_up | US-listed |
| PSX | -2.50 | -3.29 | -3.90 | `extended` | not_looked_up | US-listed |
| EQX | +2.43 | — | — | `no_close` | not_looked_up | US-listed |
| LBRT | -2.43 | -3.86 | -3.36 | `extended` | not_looked_up | US-listed |
| CDE | +2.38 | — | +0.48 | `faded` | not_looked_up | US-listed |
| NEM | +2.38 | +2.42 | +0.65 | `faded` | not_looked_up | US-listed |
| MARA | +2.36 | +1.18 | -8.48 | `reversed` | not_looked_up | US-listed |
| SKE | +2.33 | — | — | `no_close` | not_looked_up | US-listed |
| XRAY | +2.31 | — | +1.92 | `held` | not_looked_up | US-listed |
| AAON | -2.30 | +1.25 | +3.58 | `reversed` | not_looked_up | US-listed |
| KLAC | +2.26 | +2.06 | +4.49 | `extended` | not_looked_up | US-listed |
| RACE | +2.26 | — | — | `no_close` | not_looked_up | US-listed |
| NWL | +2.23 | -0.41 | +0.04 | `flat` | not_looked_up | US-listed |
| UEC | +2.18 | +1.09 | +2.28 | `held` | sourced | US-listed |
| APLD | +2.15 | +1.81 | -8.26 | `reversed` | not_looked_up | US-listed |
| WHR | +2.10 | +3.32 | +1.51 | `held` | not_looked_up | US-listed |
| VICR | +2.07 | +1.55 | +3.58 | `extended` | not_looked_up | US-listed |
| HL | +2.06 | +1.62 | -1.54 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

53 of 59 name(s) carry `not_looked_up`: the morning scanner's own table says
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

