# Gap reconciliation — 2026-12-09 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-09-reactions.md` and `no settled file` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 49 PRE_GAP name(s) tagged at the 2026-12-09 pre-market fire · read-only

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
>    resolves into the `—` session.
> 4. **Deviations and degraded paths.**
>    - No settled EOD file for 2026-12-09 (`us-eod/<date>.csv`) - the fire landed on a day with no settled US session, so no name can be given a settled close and every row is `no_close`.
>    - No settled file, so no open-gap column.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `no_close` | 49 | no settled row for this name in the session file |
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
| Settled session joined to | `—` |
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
| MBX | +30.67 | — | — | `no_close` | not_looked_up | US-listed |
| MOD | +24.00 | — | — | `no_close` | not_looked_up | US-listed |
| DNTH | +20.66 | — | — | `no_close` | not_looked_up | US-listed |
| MAMA | -18.42 | — | — | `no_close` | sourced | US-listed |
| WOOF | -17.72 | — | — | `no_close` | sourced | US-listed |
| PLAB | -14.52 | — | — | `no_close` | sourced | US-listed |
| AVAV | +14.20 | — | — | `no_close` | sourced | US-listed |
| ASPN | -13.13 | — | — | `no_close` | not_looked_up | US-listed |
| GLOO | +12.73 | — | — | `no_close` | sourced | US-listed |
| NAVN | +12.52 | — | — | `no_close` | sourced | US-listed |
| CHWY | +10.70 | — | — | `no_close` | sourced | US-listed |
| NRIX | +9.57 | — | — | `no_close` | not_looked_up | US-listed |
| AGXI | -9.33 | — | — | `no_close` | not_looked_up | US-listed |
| ATEN | -8.50 | — | — | `no_close` | not_looked_up | US-listed |
| LULU | -7.41 | — | — | `no_close` | sourced | US-listed |
| ASST | +6.34 | — | — | `no_close` | not_looked_up | US-listed |
| ORA | -6.17 | — | — | `no_close` | not_looked_up | US-listed |
| SAIL | -6.01 | — | — | `no_close` | sourced | US-listed |
| ANNX | +5.93 | — | — | `no_close` | not_looked_up | US-listed |
| NET | -5.32 | — | — | `no_close` | not_looked_up | US-listed |
| GME | -5.01 | — | — | `no_close` | sourced | US-listed |
| AVEX | -4.88 | — | — | `no_close` | not_looked_up | US-listed |
| SNPS | +4.24 | — | — | `no_close` | sourced | US-listed |
| BHVN | +4.00 | — | — | `no_close` | not_looked_up | US-listed |
| LYFT | -3.83 | — | — | `no_close` | not_looked_up | US-listed |
| AAON | +3.77 | — | — | `no_close` | not_looked_up | US-listed |
| BLSH | +3.56 | — | — | `no_close` | not_looked_up | US-listed |
| OPRA | -2.90 | — | — | `no_close` | not_looked_up | US-listed |
| CRWD | -2.89 | — | — | `no_close` | not_looked_up | US-listed |
| FSLY | -2.85 | — | — | `no_close` | not_looked_up | US-listed |
| MSFT | -2.66 | — | — | `no_close` | not_looked_up | US-listed |
| S | -2.61 | — | — | `no_close` | sourced | US-listed |
| TENB | -2.57 | — | — | `no_close` | not_looked_up | US-listed |
| ZS | -2.56 | — | — | `no_close` | not_looked_up | US-listed |
| NLST | -2.54 | — | — | `no_close` | not_looked_up | US-listed |
| P | -2.53 | — | — | `no_close` | not_looked_up | US-listed |
| RPD | -2.53 | — | — | `no_close` | not_looked_up | US-listed |
| OC | +2.50 | — | — | `no_close` | not_looked_up | US-listed |
| RBRK | -2.50 | — | — | `no_close` | not_looked_up | US-listed |
| FTNT | -2.47 | — | — | `no_close` | not_looked_up | US-listed |
| PANW | -2.44 | — | — | `no_close` | not_looked_up | US-listed |
| FROG | -2.42 | — | — | `no_close` | not_looked_up | US-listed |
| DOCN | -2.41 | — | — | `no_close` | not_looked_up | US-listed |
| OBX | +2.36 | — | — | `no_close` | not_looked_up | US-listed |
| SLM | +2.31 | — | — | `no_close` | not_looked_up | US-listed |
| COHR | -2.24 | — | — | `no_close` | not_looked_up | US-listed |
| ENTG | -2.24 | — | — | `no_close` | not_looked_up | US-listed |
| AEM | +2.19 | — | — | `no_close` | not_looked_up | US-listed |
| SNDK | -2.11 | — | — | `no_close` | not_looked_up | US-listed |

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

