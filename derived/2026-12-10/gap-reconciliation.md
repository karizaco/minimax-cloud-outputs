# Gap reconciliation — 2026-12-10 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-10-reactions.md` and `us-eod/2026-12-10.csv` (neither source is modified) · **Built:** 2026-12-27 · **Covers:** 66 PRE_GAP name(s) tagged at the 2026-12-10 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 87% (46 of 53 names): the morning
>    file's `Close` column matches the `2026-12-09` settled closes, so the morning gap
>    resolves into the `2026-12-10` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 13 of 66 PRE_GAP name(s) have no settled row in the 2026-12-10 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3851 of 4858 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 41 | same sign, settled move larger than the morning gap |
| `held` | 4 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 2 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 4 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 13 | no settled row for this name in the session file |
| **total** | **66** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-10` |
| Prior session (the `Close` column) | `2026-12-09` |
| Settled session joined to | `2026-12-10` |
| Prior-session match rate | 87% (46 of 53) |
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
| AGXI | +69.23 | +67.92 | +4.18 | `faded` | not_looked_up | US-listed |
| VNDA | +39.11 | +39.25 | +31.07 | `held` | not_looked_up | US-listed |
| MEI | -29.89 | -33.50 | -57.44 | `extended` | sourced | US-listed |
| OXM | -18.12 | -10.07 | +6.14 | `reversed` | sourced | US-listed |
| LAES | +17.97 | — | — | `no_close` | not_looked_up | US-listed |
| ACIU | +17.56 | — | — | `no_close` | not_looked_up | US-listed |
| BIRK | -14.37 | — | — | `no_close` | sourced | US-listed |
| COTY | -7.37 | -8.76 | -16.94 | `extended` | not_looked_up | US-listed |
| CIEN | -7.00 | -6.62 | -11.68 | `extended` | sourced | US-listed |
| GLUE | +6.93 | — | +15.23 | `extended` | not_looked_up | US-listed |
| ROMA | -6.36 | — | — | `no_close` | not_looked_up | US-listed |
| ADBE | -5.79 | -5.04 | -1.97 | `faded` | sourced | US-listed |
| AUGO | -5.62 | -3.55 | -8.00 | `extended` | not_looked_up | US-listed |
| SYM | -5.06 | -6.58 | -10.20 | `extended` | not_looked_up | US-listed |
| ASST | -4.94 | -3.99 | -11.22 | `extended` | not_looked_up | US-listed |
| MSTR | -3.50 | -3.41 | -8.33 | `extended` | not_looked_up | US-listed |
| HYMC | -3.29 | -2.30 | -9.82 | `extended` | not_looked_up | US-listed |
| FIG | -3.23 | -5.45 | -8.90 | `extended` | not_looked_up | US-listed |
| CLSK | -3.19 | -3.19 | -3.94 | `extended` | not_looked_up | US-listed |
| CHRN | -3.15 | -3.03 | +1.73 | `reversed` | not_looked_up | US-listed |
| MARA | -3.08 | -3.00 | -7.90 | `extended` | not_looked_up | US-listed |
| AYA | -3.05 | — | — | `no_close` | not_looked_up | US-listed |
| AEHR | -2.96 | -3.17 | -5.10 | `extended` | not_looked_up | US-listed |
| CRWV | -2.96 | -3.71 | -6.45 | `extended` | not_looked_up | US-listed |
| ALM | -2.91 | — | — | `no_close` | not_looked_up | US-listed |
| CORZ | -2.87 | -2.87 | -6.17 | `extended` | not_looked_up | US-listed |
| EXK | -2.83 | — | — | `no_close` | not_looked_up | US-listed |
| NBIS | -2.83 | — | — | `no_close` | not_looked_up | US-listed |
| IREN | -2.81 | — | — | `no_close` | not_looked_up | US-listed |
| AAOI | -2.76 | -2.59 | -6.86 | `extended` | not_looked_up | US-listed |
| CIFR | -2.65 | -2.31 | -2.51 | `held` | not_looked_up | US-listed |
| INTC | -2.58 | -3.11 | -7.44 | `extended` | not_looked_up | US-listed |
| BMNR | -2.54 | -3.27 | -7.19 | `extended` | not_looked_up | US-listed |
| SSRM | -2.48 | -2.48 | -5.63 | `extended` | not_looked_up | US-listed |
| DYN | -2.46 | — | +0.00 | `flat` | not_looked_up | US-listed |
| COIN | -2.45 | -2.79 | -6.42 | `extended` | not_looked_up | US-listed |
| SNDK | -2.45 | -2.35 | -8.65 | `extended` | not_looked_up | US-listed |
| WOLF | -2.45 | -4.64 | -5.71 | `extended` | not_looked_up | US-listed |
| AMAT | -2.39 | -3.28 | -8.96 | `extended` | not_looked_up | US-listed |
| PPTA | -2.38 | -2.27 | -10.57 | `extended` | not_looked_up | US-listed |
| AMD | -2.36 | -1.92 | -7.08 | `extended` | not_looked_up | US-listed |
| RVMD | -2.34 | -0.76 | -2.38 | `held` | not_looked_up | US-listed |
| LIME | +2.33 | -0.69 | -1.01 | `reversed` | not_looked_up | US-listed |
| UCTT | -2.33 | -3.25 | -7.71 | `extended` | not_looked_up | US-listed |
| MAAS | -2.31 | — | — | `no_close` | not_looked_up | US-listed |
| GLW | -2.28 | -2.03 | -6.91 | `extended` | not_looked_up | US-listed |
| LRCX | -2.28 | -3.03 | -7.25 | `extended` | not_looked_up | US-listed |
| RIOT | -2.28 | -2.75 | -5.82 | `extended` | not_looked_up | US-listed |
| ABSI | -2.26 | — | -0.19 | `flat` | not_looked_up | US-listed |
| WULF | -2.26 | -3.84 | -9.19 | `extended` | not_looked_up | US-listed |
| HOOD | -2.25 | -1.81 | -6.94 | `extended` | not_looked_up | US-listed |
| WDC | -2.23 | -2.44 | -5.93 | `extended` | not_looked_up | US-listed |
| AVGO | +2.17 | +2.40 | +1.83 | `held` | sourced | US-listed |
| BLSH | -2.17 | — | — | `no_close` | not_looked_up | US-listed |
| ANT | +2.15 | +1.26 | -2.19 | `reversed` | not_looked_up | US-listed |
| STX | -2.14 | -2.75 | -6.26 | `extended` | not_looked_up | US-listed |
| NEM | -2.12 | -1.66 | -6.20 | `extended` | not_looked_up | US-listed |
| CAMT | -2.11 | — | — | `no_close` | not_looked_up | US-listed |
| FLNC | -2.10 | -2.74 | -8.21 | `extended` | not_looked_up | US-listed |
| CBRS | -2.05 | -2.08 | -5.28 | `extended` | not_looked_up | US-listed |
| KLAC | -2.05 | -2.51 | -5.29 | `extended` | not_looked_up | US-listed |
| MPWR | -2.05 | -2.43 | -5.22 | `extended` | not_looked_up | US-listed |
| QCOM | -2.04 | -2.67 | -5.71 | `extended` | not_looked_up | US-listed |
| TTMI | -2.02 | -2.93 | -6.33 | `extended` | not_looked_up | US-listed |
| RACE | -2.01 | — | — | `no_close` | not_looked_up | US-listed |
| MRVL | -2.00 | -1.36 | -5.71 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

60 of 66 name(s) carry `not_looked_up`: the morning scanner's own table says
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

