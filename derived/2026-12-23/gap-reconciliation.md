# Gap reconciliation — 2026-12-23 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-23-reactions.md` and `us-eod/2026-12-23.csv` (neither source is modified) · **Built:** 2027-01-02 · **Covers:** 26 PRE_GAP name(s) tagged at the 2026-12-23 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (19 of 19 names): the morning
>    file's `Close` column matches the `2026-12-22` settled closes, so the morning gap
>    resolves into the `2026-12-23` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 7 of 26 PRE_GAP name(s) have no settled row in the 2026-12-23 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3717 of 4862 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 6 | same sign, settled move larger than the morning gap |
| `held` | 6 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 2 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 4 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 7 | no settled row for this name in the session file |
| **total** | **26** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-23` |
| Prior session (the `Close` column) | `2026-12-22` |
| Settled session joined to | `2026-12-23` |
| Prior-session match rate | 100% (19 of 19) |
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
| NUAI | +20.96 | +17.81 | +11.94 | `held` | not_looked_up | US-listed |
| CRML | +16.63 | — | — | `no_close` | not_looked_up | US-listed |
| ZJYL | -14.98 | — | — | `no_close` | not_looked_up | US-listed |
| HUBG | -12.37 | -18.74 | -11.59 | `held` | not_looked_up | US-listed |
| ALOY | +10.40 | +10.63 | +18.48 | `extended` | not_looked_up | US-listed |
| NB | +9.98 | +6.69 | -3.54 | `reversed` | not_looked_up | US-listed |
| SA | +8.41 | — | — | `no_close` | not_looked_up | US-listed |
| GLSI | +8.13 | +8.39 | +5.66 | `held` | not_looked_up | US-listed |
| USAR | +7.88 | +7.08 | +4.30 | `held` | not_looked_up | US-listed |
| CODI | +7.02 | +0.15 | +2.78 | `faded` | not_looked_up | US-listed |
| MP | +6.77 | +5.34 | -1.84 | `reversed` | not_looked_up | US-listed |
| ALM | +6.53 | — | — | `no_close` | not_looked_up | US-listed |
| UUUU | +5.58 | +5.75 | +7.55 | `extended` | not_looked_up | US-listed |
| MDXG | +5.48 | +11.99 | +19.86 | `extended` | not_looked_up | US-listed |
| FEIM | +5.13 | -0.99 | +0.22 | `flat` | not_looked_up | US-listed |
| GENB | +4.24 | -0.65 | +4.57 | `extended` | not_looked_up | US-listed |
| TECK | +3.73 | — | — | `no_close` | not_looked_up | US-listed |
| KOD | +3.44 | +0.91 | +3.63 | `held` | not_looked_up | US-listed |
| VIR | +2.83 | +0.34 | +2.04 | `held` | not_looked_up | US-listed |
| PSQL | +2.67 | — | — | `no_close` | not_looked_up | US-listed |
| VERA | +2.47 | +1.84 | +7.63 | `extended` | not_looked_up | US-listed |
| ANT | +2.33 | +1.89 | +10.88 | `extended` | not_looked_up | US-listed |
| UTI | +2.26 | -0.19 | -1.93 | `reversed` | not_looked_up | US-listed |
| FRO | -2.16 | — | — | `no_close` | not_looked_up | US-listed |
| EXE | -2.13 | -0.35 | -0.80 | `faded` | not_looked_up | US-listed |
| INSW | -2.06 | -1.59 | +1.49 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

26 of 26 name(s) carry `not_looked_up`: the morning scanner's own table says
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

