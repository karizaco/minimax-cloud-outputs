# Gap reconciliation — 2026-12-15 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-15-reactions.md` and `us-eod/2026-12-15.csv` (neither source is modified) · **Built:** 2026-12-30 · **Covers:** 40 PRE_GAP name(s) tagged at the 2026-12-15 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 89% (31 of 35 names): the morning
>    file's `Close` column matches the `2026-12-14` settled closes, so the morning gap
>    resolves into the `2026-12-15` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 5 of 40 PRE_GAP name(s) have no settled row in the 2026-12-15 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3735 of 4846 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 7 | same sign, settled move larger than the morning gap |
| `held` | 6 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 10 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 12 | opposite sign, settled move at least 0.5pp |
| `no_close` | 5 | no settled row for this name in the session file |
| **total** | **40** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-15` |
| Prior session (the `Close` column) | `2026-12-14` |
| Settled session joined to | `2026-12-15` |
| Prior-session match rate | 89% (31 of 35) |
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
| ABSI | -46.16 | -38.95 | -33.25 | `held` | not_looked_up | US-listed |
| KMTS | -17.86 | -14.37 | -14.33 | `held` | sourced | US-listed |
| SMHI | +13.44 | +13.69 | +14.06 | `extended` | not_looked_up | US-listed |
| KOD | +13.41 | +8.64 | +3.36 | `faded` | not_looked_up | US-listed |
| PYXS | -10.55 | -10.14 | -8.29 | `held` | not_looked_up | US-listed |
| AGXI | -8.97 | -1.45 | -16.62 | `extended` | not_looked_up | US-listed |
| NET | +6.92 | +6.04 | +10.34 | `extended` | not_looked_up | US-listed |
| OCUL | +6.63 | — | +8.80 | `extended` | not_looked_up | US-listed |
| VIK | +5.87 | +0.55 | -1.97 | `reversed` | not_looked_up | US-listed |
| AGLT | +4.73 | +1.76 | -0.56 | `reversed` | not_looked_up | US-listed |
| ORCL | +4.38 | +4.43 | +9.91 | `extended` | sourced | US-listed |
| ROAD | +3.51 | +0.99 | -3.52 | `reversed` | not_looked_up | US-listed |
| MU | +3.13 | +2.49 | +0.65 | `faded` | not_looked_up | US-listed |
| AUGO | +3.10 | +0.89 | -1.75 | `reversed` | not_looked_up | US-listed |
| SRPT | +2.93 | +2.93 | +2.62 | `held` | not_looked_up | US-listed |
| LSCC | +2.78 | +2.87 | +2.34 | `held` | not_looked_up | US-listed |
| TECK | +2.77 | — | — | `no_close` | not_looked_up | US-listed |
| STNE | +2.71 | — | — | `no_close` | not_looked_up | US-listed |
| SSRM | +2.66 | +0.87 | +1.66 | `held` | not_looked_up | US-listed |
| PINS | -2.60 | -0.87 | -1.07 | `faded` | not_looked_up | US-listed |
| MRVL | +2.55 | +1.76 | +1.08 | `faded` | not_looked_up | US-listed |
| SNDK | +2.55 | +0.64 | -4.61 | `reversed` | not_looked_up | US-listed |
| CMCSA | +2.53 | — | -1.26 | `reversed` | not_looked_up | US-listed |
| RPD | +2.52 | +1.56 | -0.16 | `faded` | not_looked_up | US-listed |
| AVGO | +2.44 | +1.12 | +0.52 | `faded` | sourced | US-listed |
| MBC | +2.42 | -0.65 | -7.54 | `reversed` | not_looked_up | US-listed |
| WELL | +2.41 | +0.55 | -0.98 | `reversed` | not_looked_up | US-listed |
| TSLA | +2.35 | +3.67 | +1.05 | `faded` | not_looked_up | US-listed |
| ARIS | +2.33 | — | — | `no_close` | not_looked_up | US-listed |
| CRDO | +2.33 | +2.01 | +0.73 | `faded` | not_looked_up | US-listed |
| EQX | +2.32 | — | — | `no_close` | not_looked_up | US-listed |
| HL | +2.31 | +1.11 | +0.26 | `faded` | not_looked_up | US-listed |
| IAG | +2.30 | — | — | `no_close` | not_looked_up | US-listed |
| AAOI | +2.27 | +0.36 | -3.79 | `reversed` | not_looked_up | US-listed |
| RBRK | +2.26 | +2.83 | +7.36 | `extended` | not_looked_up | US-listed |
| XE | +2.22 | +0.70 | +0.99 | `faded` | not_looked_up | US-listed |
| ULCC | +2.20 | +3.59 | -1.79 | `reversed` | not_looked_up | US-listed |
| IAM | +2.13 | -0.24 | -12.15 | `reversed` | not_looked_up | US-listed |
| OUST | +2.13 | +1.01 | -0.93 | `reversed` | not_looked_up | US-listed |
| WULF | +2.02 | +0.69 | +5.58 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

37 of 40 name(s) carry `not_looked_up`: the morning scanner's own table says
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

