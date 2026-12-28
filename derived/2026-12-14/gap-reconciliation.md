# Gap reconciliation — 2026-12-14 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-14-reactions.md` and `us-eod/2026-12-14.csv` (neither source is modified) · **Built:** 2026-12-28 · **Covers:** 38 PRE_GAP name(s) tagged at the 2026-12-14 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (34 of 34 names): the morning
>    file's `Close` column matches the `2026-12-11` settled closes, so the morning gap
>    resolves into the `2026-12-14` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 4 of 38 PRE_GAP name(s) have no settled row in the 2026-12-14 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3702 of 4852 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 13 | same sign, settled move larger than the morning gap |
| `held` | 8 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 1 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 12 | opposite sign, settled move at least 0.5pp |
| `no_close` | 4 | no settled row for this name in the session file |
| **total** | **38** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-14` |
| Prior session (the `Close` column) | `2026-12-11` |
| Settled session joined to | `2026-12-14` |
| Prior-session match rate | 100% (34 of 34) |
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
| FISN | -21.76 | -25.49 | -21.96 | `held` | not_looked_up | US-listed |
| KODK | +13.97 | +12.27 | +11.48 | `held` | not_looked_up | US-listed |
| ORKA | +13.62 | +11.30 | +16.30 | `extended` | not_looked_up | US-listed |
| CRMD | +12.97 | +7.53 | +6.50 | `held` | not_looked_up | US-listed |
| PSQL | +10.81 | — | — | `no_close` | not_looked_up | US-listed |
| BHF | +9.00 | +3.46 | +9.87 | `extended` | not_looked_up | US-listed |
| BMY | -8.12 | -7.45 | -8.40 | `extended` | not_looked_up | US-listed |
| METC | +6.13 | +4.23 | +4.68 | `held` | not_looked_up | US-listed |
| TK | +5.89 | — | — | `no_close` | not_looked_up | US-listed |
| PRM | +5.88 | +6.73 | +11.47 | `extended` | not_looked_up | US-listed |
| VNDA | -5.00 | -6.87 | -10.65 | `extended` | not_looked_up | US-listed |
| INVX | -4.96 | +1.37 | -0.66 | `faded` | not_looked_up | US-listed |
| VIR | +4.60 | +0.70 | -1.65 | `reversed` | not_looked_up | US-listed |
| SVV | +4.53 | +8.11 | +3.79 | `held` | not_looked_up | US-listed |
| HROW | -4.16 | +0.42 | +1.60 | `reversed` | not_looked_up | US-listed |
| LNC | +3.89 | +5.43 | +7.36 | `extended` | not_looked_up | US-listed |
| PFG | +3.84 | +1.17 | +5.01 | `extended` | not_looked_up | US-listed |
| BA | -3.83 | -3.81 | -5.44 | `extended` | not_looked_up | US-listed |
| CTY | +3.65 | -0.46 | +9.66 | `extended` | not_looked_up | US-listed |
| ANT | -3.54 | -3.29 | +1.23 | `reversed` | not_looked_up | US-listed |
| AUGO | -3.27 | -3.00 | -6.09 | `extended` | not_looked_up | US-listed |
| ARHS | +3.24 | +0.75 | -6.10 | `reversed` | not_looked_up | US-listed |
| ESLT | +3.03 | — | — | `no_close` | not_looked_up | US-listed |
| ACHC | +2.98 | +2.25 | +2.29 | `held` | not_looked_up | US-listed |
| IMNM | +2.93 | — | -14.75 | `reversed` | not_looked_up | US-listed |
| COHR | +2.90 | +2.11 | -1.45 | `reversed` | not_looked_up | US-listed |
| LSCC | +2.73 | +1.21 | +3.09 | `extended` | not_looked_up | US-listed |
| GE | -2.68 | -1.79 | -2.22 | `held` | not_looked_up | US-listed |
| XPRO | +2.65 | +0.09 | -12.26 | `reversed` | not_looked_up | US-listed |
| SCCO | -2.50 | -3.20 | -5.29 | `extended` | not_looked_up | US-listed |
| GEV | +2.49 | +2.35 | +2.77 | `extended` | not_looked_up | US-listed |
| TGTX | +2.24 | +0.46 | -0.91 | `reversed` | not_looked_up | US-listed |
| VCEL | +2.11 | +0.67 | -0.73 | `reversed` | not_looked_up | US-listed |
| DOCS | +2.07 | — | -5.70 | `reversed` | not_looked_up | US-listed |
| HBAN | +2.06 | +2.29 | +1.27 | `held` | not_looked_up | US-listed |
| PBT | +2.06 | — | — | `no_close` | not_looked_up | US-listed |
| TTAM | +2.04 | — | -4.08 | `reversed` | not_looked_up | US-listed |
| AFRM | +2.01 | +1.93 | -2.42 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

38 of 38 name(s) carry `not_looked_up`: the morning scanner's own table says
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

