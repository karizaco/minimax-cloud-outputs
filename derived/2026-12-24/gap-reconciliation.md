# Gap reconciliation — 2026-12-24 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-24-reactions.md` and `us-eod/2026-12-24.csv` (neither source is modified) · **Built:** 2026-12-30 · **Covers:** 21 PRE_GAP name(s) tagged at the 2026-12-24 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (17 of 17 names): the morning
>    file's `Close` column matches the `2026-12-23` settled closes, so the morning gap
>    resolves into the `2026-12-24` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 4 of 21 PRE_GAP name(s) have no settled row in the 2026-12-24 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3528 of 4857 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 5 | same sign, settled move larger than the morning gap |
| `held` | 4 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 3 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 5 | opposite sign, settled move at least 0.5pp |
| `no_close` | 4 | no settled row for this name in the session file |
| **total** | **21** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-24` |
| Prior session (the `Close` column) | `2026-12-23` |
| Settled session joined to | `2026-12-24` |
| Prior-session match rate | 100% (17 of 17) |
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
| XIFR | +93.74 | +96.91 | +95.64 | `extended` | not_looked_up | US-listed |
| CMRC | +26.46 | +26.77 | +28.00 | `extended` | not_looked_up | US-listed |
| WYFI | -13.30 | -22.79 | -11.23 | `held` | not_looked_up | US-listed |
| RLMD | +10.18 | — | +2.10 | `faded` | not_looked_up | US-listed |
| USAR | -9.75 | -8.51 | +4.72 | `reversed` | not_looked_up | US-listed |
| ALOY | -9.19 | — | -1.28 | `faded` | not_looked_up | US-listed |
| UAMY | -8.89 | -7.41 | +1.48 | `reversed` | not_looked_up | US-listed |
| CRML | -7.67 | — | — | `no_close` | not_looked_up | US-listed |
| GFUZ | +7.57 | — | -7.96 | `reversed` | not_looked_up | US-listed |
| MP | -5.61 | -6.06 | +3.69 | `reversed` | not_looked_up | US-listed |
| UUUU | -5.50 | — | +3.05 | `reversed` | not_looked_up | US-listed |
| ASST | +4.41 | +5.12 | +7.33 | `extended` | not_looked_up | US-listed |
| AGLT | +4.39 | +5.30 | +22.83 | `extended` | not_looked_up | US-listed |
| PSQL | +4.24 | — | — | `no_close` | not_looked_up | US-listed |
| BMNR | +2.94 | +3.32 | +3.40 | `extended` | not_looked_up | US-listed |
| ALM | -2.82 | — | — | `no_close` | not_looked_up | US-listed |
| CHKP | -2.73 | — | — | `no_close` | not_looked_up | US-listed |
| GDYN | +2.64 | +1.58 | +1.45 | `held` | not_looked_up | US-listed |
| SIBN | -2.56 | -0.32 | -0.51 | `faded` | not_looked_up | US-listed |
| KBR | +2.19 | +0.45 | +1.37 | `held` | not_looked_up | US-listed |
| ORCL | +2.14 | +1.44 | +1.87 | `held` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

21 of 21 name(s) carry `not_looked_up`: the morning scanner's own table says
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

