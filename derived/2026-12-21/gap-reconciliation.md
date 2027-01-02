# Gap reconciliation — 2026-12-21 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-21-reactions.md` and `us-eod/2026-12-21.csv` (neither source is modified) · **Built:** 2027-01-02 · **Covers:** 49 PRE_GAP name(s) tagged at the 2026-12-21 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 98% (41 of 42 names): the morning
>    file's `Close` column matches the `2026-12-18` settled closes, so the morning gap
>    resolves into the `2026-12-21` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 7 of 49 PRE_GAP name(s) have no settled row in the 2026-12-21 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3825 of 4865 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 12 | same sign, settled move larger than the morning gap |
| `held` | 11 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 7 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 9 | opposite sign, settled move at least 0.5pp |
| `flat` | 3 | settled move under 0.25pp |
| `no_close` | 7 | no settled row for this name in the session file |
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
| Fire date | `2026-12-21` |
| Prior session (the `Close` column) | `2026-12-18` |
| Settled session joined to | `2026-12-21` |
| Prior-session match rate | 98% (41 of 42) |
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
| ZJYL | -33.50 | — | — | `no_close` | not_looked_up | US-listed |
| CARS | +30.71 | +32.35 | +31.96 | `extended` | not_looked_up | US-listed |
| VKTX | -17.64 | -16.19 | -27.72 | `extended` | not_looked_up | US-listed |
| KNOP | +16.50 | — | — | `no_close` | not_looked_up | US-listed |
| XE | +16.07 | +11.15 | +9.25 | `held` | not_looked_up | US-listed |
| VRXA | +12.68 | — | — | `no_close` | not_looked_up | US-listed |
| MLYS | +9.18 | +13.53 | +8.23 | `held` | not_looked_up | US-listed |
| TWST | +9.16 | +6.67 | +6.59 | `held` | not_looked_up | US-listed |
| LIS | +8.48 | +11.52 | -21.32 | `reversed` | not_looked_up | US-listed |
| RCAT | +8.35 | +8.37 | -0.40 | `faded` | not_looked_up | US-listed |
| DNA | +7.98 | +5.78 | +4.95 | `held` | not_looked_up | US-listed |
| ONDS | +7.31 | +10.47 | +10.04 | `extended` | not_looked_up | US-listed |
| AGLT | +7.26 | +6.75 | +19.87 | `extended` | not_looked_up | US-listed |
| ADAM | -5.49 | — | -1.22 | `faded` | not_looked_up | US-listed |
| UUUU | +5.25 | +5.25 | -1.52 | `reversed` | not_looked_up | US-listed |
| COCO | -4.73 | -3.59 | -12.32 | `extended` | not_looked_up | US-listed |
| U | +4.37 | +3.12 | +8.39 | `extended` | not_looked_up | US-listed |
| IMC | +3.90 | — | — | `no_close` | not_looked_up | US-listed |
| ORCL | +3.60 | +3.32 | +0.41 | `faded` | not_looked_up | US-listed |
| SUN | +3.60 | — | — | `no_close` | not_looked_up | US-listed |
| SDGR | +3.56 | +1.80 | +9.37 | `extended` | not_looked_up | US-listed |
| GOOG | +3.51 | +4.13 | +2.62 | `held` | not_looked_up | US-listed |
| GOOGL | +3.51 | +4.25 | +2.73 | `held` | not_looked_up | US-listed |
| IOND | +3.41 | +4.04 | +1.86 | `held` | not_looked_up | US-listed |
| GENB | +3.30 | +2.02 | +2.58 | `held` | not_looked_up | US-listed |
| NSIT | +3.24 | +1.50 | -0.98 | `reversed` | not_looked_up | US-listed |
| RDWR | +3.09 | — | — | `no_close` | not_looked_up | US-listed |
| GOOGN | +3.05 | — | — | `no_close` | not_looked_up | US-listed |
| OKTA | +3.04 | +1.65 | +0.13 | `flat` | not_looked_up | US-listed |
| WGS | +3.00 | — | +4.55 | `extended` | not_looked_up | US-listed |
| RBRK | +2.80 | +2.06 | +6.17 | `extended` | not_looked_up | US-listed |
| RPD | +2.69 | +2.51 | +1.43 | `held` | not_looked_up | US-listed |
| QLYS | +2.61 | +1.95 | -2.70 | `reversed` | not_looked_up | US-listed |
| S | +2.52 | +1.35 | +0.12 | `flat` | not_looked_up | US-listed |
| ADRX | +2.51 | +0.31 | -5.01 | `reversed` | not_looked_up | US-listed |
| CNXC | -2.47 | — | -1.75 | `held` | not_looked_up | US-listed |
| OKLO | +2.47 | +4.25 | -0.05 | `faded` | not_looked_up | US-listed |
| NOW | +2.39 | +2.45 | -1.13 | `reversed` | not_looked_up | US-listed |
| SLS | +2.37 | +0.28 | -0.37 | `faded` | not_looked_up | US-listed |
| MARA | -2.35 | -2.18 | -9.32 | `extended` | not_looked_up | US-listed |
| TENB | +2.31 | +1.63 | -2.69 | `reversed` | not_looked_up | US-listed |
| CRWD | +2.30 | +0.74 | +0.39 | `faded` | not_looked_up | US-listed |
| ANT | -2.24 | -2.90 | -4.25 | `extended` | not_looked_up | US-listed |
| RCUS | +2.18 | -0.62 | -0.44 | `faded` | not_looked_up | US-listed |
| CRWV | +2.14 | +3.21 | -1.17 | `reversed` | not_looked_up | US-listed |
| SAIL | +2.12 | +1.61 | +4.89 | `extended` | not_looked_up | US-listed |
| LEU | +2.05 | +3.21 | +0.19 | `flat` | not_looked_up | US-listed |
| VIR | +2.04 | +0.91 | -0.96 | `reversed` | not_looked_up | US-listed |
| FIVN | +2.00 | +0.95 | +2.08 | `held` | not_looked_up | US-listed |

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

