# Gap reconciliation — 2026-12-31 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-31-reactions.md` and `us-eod/2026-12-31.csv` (neither source is modified) · **Built:** 2027-01-01 · **Covers:** 58 PRE_GAP name(s) tagged at the 2026-12-31 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **This date's base is UNVERIFIED — treat every label as provisional.**
>    See *Session resolution* below for the match rate that failed.
> 4. **Deviations and degraded paths.**
>    - **Session base unverified.** The morning file's `Close` column matches no settled session's closes above 50% (best: 2026-12-30 at 2%, 1 of 44 names compared). The labels in this artifact rest on an unverified base and should not be read as firm.
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 14 of 58 PRE_GAP name(s) have no settled row in the 2026-12-31 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3785 of 4866 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 17 | same sign, settled move larger than the morning gap |
| `held` | 14 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 8 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 3 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 14 | no settled row for this name in the session file |
| **total** | **58** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-31` |
| Prior session (the `Close` column) | `2026-12-30` |
| Settled session joined to | `2026-12-31` |
| Prior-session match rate | 2% (1 of 44) |
| Verified | **no** |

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
| TGB | +18.83 | — | — | `no_close` | sourced | US-listed |
| IE | +15.72 | +15.53 | +16.67 | `extended` | sourced | US-listed |
| JLHL | +15.06 | — | — | `no_close` | sourced | US-listed |
| FCX | +11.73 | +11.53 | +12.53 | `extended` | not_looked_up | US-listed |
| HBM | +10.90 | — | — | `no_close` | not_looked_up | US-listed |
| CYPH | +9.47 | +8.52 | -1.70 | `reversed` | not_looked_up | US-listed |
| ERO | +7.49 | — | — | `no_close` | not_looked_up | US-listed |
| SCCO | +6.99 | +6.16 | +4.51 | `held` | not_looked_up | US-listed |
| PURR | +6.80 | +6.01 | +4.05 | `held` | not_looked_up | US-listed |
| GSBD | -6.71 | — | -3.70 | `held` | not_looked_up | US-listed |
| MSTR | +6.14 | +6.12 | +2.69 | `faded` | not_looked_up | US-listed |
| XXI | +6.10 | +6.58 | +8.78 | `extended` | not_looked_up | US-listed |
| ASST | +5.73 | +5.23 | +1.01 | `faded` | not_looked_up | US-listed |
| TECK | +5.40 | — | — | `no_close` | not_looked_up | US-listed |
| BMNR | +5.18 | +5.26 | +1.27 | `faded` | not_looked_up | US-listed |
| ZJYL | -5.13 | — | — | `no_close` | not_looked_up | US-listed |
| HYMC | +5.03 | +4.90 | +3.95 | `held` | not_looked_up | US-listed |
| SES | -5.00 | -4.84 | +0.00 | `flat` | not_looked_up | US-listed |
| IIPR | -4.77 | -4.81 | -7.42 | `extended` | not_looked_up | US-listed |
| NLY | -4.67 | -4.78 | -3.77 | `held` | not_looked_up | US-listed |
| CHRN | +4.59 | -0.99 | -2.64 | `reversed` | not_looked_up | US-listed |
| EOG | +4.53 | +1.27 | -0.20 | `faded` | not_looked_up | US-listed |
| BXSL | -4.24 | -4.06 | -3.78 | `held` | not_looked_up | US-listed |
| OTF | -4.22 | -4.57 | -3.04 | `held` | not_looked_up | US-listed |
| HL | +4.08 | +3.81 | +2.90 | `held` | not_looked_up | US-listed |
| EXK | +3.92 | — | — | `no_close` | not_looked_up | US-listed |
| OBDC | -3.92 | -3.54 | -1.72 | `faded` | not_looked_up | US-listed |
| BXMT | -3.85 | -3.56 | -3.10 | `held` | not_looked_up | US-listed |
| STWD | -3.81 | -3.63 | -3.72 | `held` | not_looked_up | US-listed |
| COIN | +3.71 | +3.43 | +1.24 | `faded` | not_looked_up | US-listed |
| CDE | +3.66 | +3.66 | +3.30 | `held` | not_looked_up | US-listed |
| ULCC | -3.58 | -3.70 | -10.29 | `extended` | not_looked_up | US-listed |
| MSDL | -3.45 | -4.07 | -3.05 | `held` | not_looked_up | US-listed |
| PAAS | +3.32 | — | — | `no_close` | not_looked_up | US-listed |
| ARE | -3.31 | -2.61 | -4.91 | `extended` | not_looked_up | US-listed |
| RITM | -3.31 | -3.54 | -2.24 | `held` | not_looked_up | US-listed |
| UAL | -3.31 | -3.19 | -4.19 | `extended` | not_looked_up | US-listed |
| AG | +3.19 | — | — | `no_close` | not_looked_up | US-listed |
| RBRK | +3.18 | +3.16 | +2.07 | `held` | not_looked_up | US-listed |
| SVM | +3.10 | — | — | `no_close` | not_looked_up | US-listed |
| ALK | -3.08 | -3.13 | -6.65 | `extended` | not_looked_up | US-listed |
| LBRT | +2.95 | +2.60 | -4.44 | `reversed` | not_looked_up | US-listed |
| CGAU | +2.73 | — | — | `no_close` | not_looked_up | US-listed |
| FSM | +2.67 | — | — | `no_close` | not_looked_up | US-listed |
| ELE | +2.64 | +1.82 | +1.28 | `faded` | not_looked_up | US-listed |
| NEXA | +2.63 | — | — | `no_close` | not_looked_up | US-listed |
| CCL | -2.45 | -1.92 | -4.00 | `extended` | not_looked_up | US-listed |
| NCLH | -2.45 | — | -5.06 | `extended` | not_looked_up | US-listed |
| AAL | -2.43 | -2.42 | -3.72 | `extended` | not_looked_up | US-listed |
| AEM | +2.43 | — | — | `no_close` | not_looked_up | US-listed |
| NEM | +2.37 | +2.19 | +1.15 | `faded` | not_looked_up | US-listed |
| WOLF | -2.36 | -2.72 | -6.35 | `extended` | not_looked_up | US-listed |
| CBRS | -2.35 | -2.45 | -2.63 | `extended` | not_looked_up | US-listed |
| DAL | -2.33 | -2.21 | -3.27 | `extended` | not_looked_up | US-listed |
| PSX | +2.21 | +1.11 | +0.08 | `flat` | not_looked_up | US-listed |
| AXTI | -2.14 | -1.58 | -5.14 | `extended` | not_looked_up | US-listed |
| AVEX | -2.09 | -0.78 | -3.65 | `extended` | not_looked_up | US-listed |
| LUV | -2.08 | -2.70 | -3.82 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

55 of 58 name(s) carry `not_looked_up`: the morning scanner's own table says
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

