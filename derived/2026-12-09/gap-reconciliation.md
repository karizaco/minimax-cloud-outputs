# Gap reconciliation — 2026-12-09 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-09-reactions.md` and `us-eod/2026-12-09.csv` (neither source is modified) · **Built:** 2026-12-29 · **Covers:** 49 PRE_GAP name(s) tagged at the 2026-12-09 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 98% (43 of 44 names): the morning
>    file's `Close` column matches the `2026-12-08` settled closes, so the morning gap
>    resolves into the `2026-12-09` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 5 of 49 PRE_GAP name(s) have no settled row in the 2026-12-09 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3733 of 4856 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 28 | same sign, settled move larger than the morning gap |
| `held` | 6 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 1 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 7 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 5 | no settled row for this name in the session file |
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
| Fire date | `2026-12-09` |
| Prior session (the `Close` column) | `2026-12-08` |
| Settled session joined to | `2026-12-09` |
| Prior-session match rate | 98% (43 of 44) |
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
| MBX | +30.67 | +39.74 | +63.87 | `extended` | not_looked_up | US-listed |
| MOD | +24.00 | +23.64 | +22.72 | `held` | not_looked_up | US-listed |
| DNTH | +20.66 | +16.88 | +20.97 | `extended` | not_looked_up | US-listed |
| MAMA | -18.42 | — | -23.72 | `extended` | sourced | US-listed |
| WOOF | -17.72 | -21.35 | -24.10 | `extended` | sourced | US-listed |
| PLAB | -14.52 | -14.86 | -22.96 | `extended` | sourced | US-listed |
| AVAV | +14.20 | +18.15 | +33.72 | `extended` | sourced | US-listed |
| ASPN | -13.13 | -11.94 | -9.31 | `held` | not_looked_up | US-listed |
| GLOO | +12.73 | +2.85 | -13.62 | `reversed` | sourced | US-listed |
| NAVN | +12.52 | +14.86 | +17.71 | `extended` | sourced | US-listed |
| CHWY | +10.70 | +20.02 | +28.18 | `extended` | sourced | US-listed |
| NRIX | +9.57 | +4.07 | +14.40 | `extended` | not_looked_up | US-listed |
| AGXI | -9.33 | — | -56.32 | `extended` | not_looked_up | US-listed |
| ATEN | -8.50 | -7.91 | -6.27 | `held` | not_looked_up | US-listed |
| LULU | -7.41 | — | — | `no_close` | sourced | US-listed |
| ASST | +6.34 | +8.29 | +7.68 | `extended` | not_looked_up | US-listed |
| ORA | -6.17 | -7.51 | -9.66 | `extended` | not_looked_up | US-listed |
| SAIL | -6.01 | -6.53 | -8.56 | `extended` | sourced | US-listed |
| ANNX | +5.93 | +1.28 | +4.04 | `held` | not_looked_up | US-listed |
| NET | -5.32 | -4.50 | -6.94 | `extended` | not_looked_up | US-listed |
| GME | -5.01 | -2.12 | -0.24 | `flat` | sourced | US-listed |
| AVEX | -4.88 | +1.64 | -0.48 | `faded` | not_looked_up | US-listed |
| SNPS | +4.24 | +7.31 | +8.83 | `extended` | sourced | US-listed |
| BHVN | +4.00 | +4.62 | +2.94 | `held` | not_looked_up | US-listed |
| LYFT | -3.83 | -1.04 | +2.27 | `reversed` | not_looked_up | US-listed |
| AAON | +3.77 | +3.52 | +4.12 | `extended` | not_looked_up | US-listed |
| BLSH | +3.56 | — | — | `no_close` | not_looked_up | US-listed |
| OPRA | -2.90 | — | — | `no_close` | not_looked_up | US-listed |
| CRWD | -2.89 | -3.62 | -4.16 | `extended` | not_looked_up | US-listed |
| FSLY | -2.85 | -2.37 | -5.61 | `extended` | not_looked_up | US-listed |
| MSFT | -2.66 | -2.31 | -3.96 | `extended` | not_looked_up | US-listed |
| S | -2.61 | -1.60 | -4.63 | `extended` | sourced | US-listed |
| TENB | -2.57 | -2.00 | -3.86 | `extended` | not_looked_up | US-listed |
| ZS | -2.56 | -3.69 | -4.28 | `extended` | not_looked_up | US-listed |
| NLST | -2.54 | — | — | `no_close` | not_looked_up | US-listed |
| P | -2.53 | -1.33 | +0.80 | `reversed` | not_looked_up | US-listed |
| RPD | -2.53 | -2.63 | -12.96 | `extended` | not_looked_up | US-listed |
| OC | +2.50 | +0.53 | +4.50 | `extended` | not_looked_up | US-listed |
| RBRK | -2.50 | -4.51 | -8.51 | `extended` | not_looked_up | US-listed |
| FTNT | -2.47 | -1.95 | -4.77 | `extended` | not_looked_up | US-listed |
| PANW | -2.44 | -2.72 | -3.23 | `extended` | not_looked_up | US-listed |
| FROG | -2.42 | -2.08 | -9.26 | `extended` | not_looked_up | US-listed |
| DOCN | -2.41 | -1.15 | +2.37 | `reversed` | not_looked_up | US-listed |
| OBX | +2.36 | +0.62 | +2.03 | `held` | not_looked_up | US-listed |
| SLM | +2.31 | +0.06 | -1.19 | `reversed` | not_looked_up | US-listed |
| COHR | -2.24 | -2.00 | +4.47 | `reversed` | not_looked_up | US-listed |
| ENTG | -2.24 | -1.83 | +0.00 | `flat` | not_looked_up | US-listed |
| AEM | +2.19 | — | — | `no_close` | not_looked_up | US-listed |
| SNDK | -2.11 | -2.02 | +4.27 | `reversed` | not_looked_up | US-listed |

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

