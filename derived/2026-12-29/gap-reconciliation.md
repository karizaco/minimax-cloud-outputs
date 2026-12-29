# Gap reconciliation — 2026-12-29 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-29-reactions.md` and `no settled file` (neither source is modified) · **Built:** 2026-12-29 · **Covers:** 9 PRE_GAP name(s) tagged at the 2026-12-29 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (6 of 6 names): the morning
>    file's `Close` column matches the `2026-12-28` settled closes, so the morning gap
>    resolves into the `—` session.
> 4. **Deviations and degraded paths.**
>    - No settled EOD file for 2026-12-29 (`us-eod/<date>.csv`) - the fire landed on a day with no settled US session, so no name can be given a settled close and every row is `no_close`.
>    - No settled file, so no open-gap column.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `no_close` | 9 | no settled row for this name in the session file |
| **total** | **9** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-29` |
| Prior session (the `Close` column) | `2026-12-28` |
| Settled session joined to | `—` |
| Prior-session match rate | 100% (6 of 6) |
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
| LZM | +25.94 | — | — | `no_close` | sourced | US-listed |
| IONQ | +5.78 | — | — | `no_close` | not_looked_up | US-listed |
| MRSH | +4.78 | — | — | `no_close` | not_looked_up | US-listed |
| IAM | +3.88 | — | — | `no_close` | not_looked_up | US-listed |
| YOU | +3.41 | — | — | `no_close` | not_looked_up | US-listed |
| PSQL | +2.72 | — | — | `no_close` | not_looked_up | US-listed |
| LQDA | -2.47 | — | — | `no_close` | not_looked_up | US-listed |
| AGLT | +2.27 | — | — | `no_close` | not_looked_up | US-listed |
| DRTS | +2.19 | — | — | `no_close` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

8 of 9 name(s) carry `not_looked_up`: the morning scanner's own table says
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

