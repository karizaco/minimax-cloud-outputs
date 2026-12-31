# Gap reconciliation — 2026-12-30 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-30-reactions.md` and `us-eod/2026-12-30.csv` (neither source is modified) · **Built:** 2026-12-31 · **Covers:** 24 PRE_GAP name(s) tagged at the 2026-12-30 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (20 of 20 names): the morning
>    file's `Close` column matches the `2026-12-29` settled closes, so the morning gap
>    resolves into the `2026-12-30` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 4 of 24 PRE_GAP name(s) have no settled row in the 2026-12-30 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3663 of 4863 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 9 | same sign, settled move larger than the morning gap |
| `held` | 6 | same sign, settled move kept at least 50% of the gap's magnitude |
| `reversed` | 5 | opposite sign, settled move at least 0.5pp |
| `no_close` | 4 | no settled row for this name in the session file |
| **total** | **24** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-30` |
| Prior session (the `Close` column) | `2026-12-29` |
| Settled session joined to | `2026-12-30` |
| Prior-session match rate | 100% (20 of 20) |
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
| JLHL | +36.11 | — | — | `no_close` | sourced | US-listed |
| CYPH | +11.09 | +7.91 | +24.30 | `extended` | not_looked_up | US-listed |
| SHAZ | +9.44 | +1.77 | -6.95 | `reversed` | not_looked_up | US-listed |
| CRML | +5.74 | — | — | `no_close` | not_looked_up | US-listed |
| RPD | +4.66 | — | +5.01 | `extended` | not_looked_up | US-listed |
| AKAM | +3.89 | +3.12 | +2.71 | `held` | not_looked_up | US-listed |
| S | +3.77 | +2.98 | +7.74 | `extended` | not_looked_up | US-listed |
| OKTA | +3.76 | +2.31 | +4.78 | `extended` | not_looked_up | US-listed |
| RBRK | +3.43 | +2.41 | +10.17 | `extended` | not_looked_up | US-listed |
| CRWD | +3.32 | +3.15 | +3.42 | `held` | not_looked_up | US-listed |
| PANW | +3.07 | +1.79 | +2.99 | `held` | not_looked_up | US-listed |
| BMNR | +3.06 | +3.69 | -1.57 | `reversed` | not_looked_up | US-listed |
| FTNT | +2.88 | +2.07 | +3.27 | `extended` | not_looked_up | US-listed |
| IONQ | +2.81 | +3.12 | +5.83 | `extended` | not_looked_up | US-listed |
| OLED | +2.77 | +1.10 | -1.05 | `reversed` | not_looked_up | US-listed |
| BCO | +2.54 | — | -4.41 | `reversed` | not_looked_up | US-listed |
| NET | +2.48 | +2.59 | +4.91 | `extended` | not_looked_up | US-listed |
| FROG | +2.42 | +2.07 | +3.32 | `extended` | not_looked_up | US-listed |
| AMBQ | +2.26 | +0.22 | -1.76 | `reversed` | not_looked_up | US-listed |
| ANT | +2.20 | +1.66 | +2.06 | `held` | not_looked_up | US-listed |
| CSCO | +2.13 | +1.11 | +1.78 | `held` | not_looked_up | US-listed |
| PLBL | +2.11 | — | — | `no_close` | not_looked_up | US-listed |
| BIRK | +2.00 | — | — | `no_close` | not_looked_up | US-listed |
| BOOT | -2.00 | +0.00 | -2.01 | `held` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

23 of 24 name(s) carry `not_looked_up`: the morning scanner's own table says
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

