# Gap reconciliation — 2026-12-28 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-28-reactions.md` and `us-eod/2026-12-28.csv` (neither source is modified) · **Built:** 2026-12-31 · **Covers:** 61 PRE_GAP name(s) tagged at the 2026-12-28 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (50 of 50 names): the morning
>    file's `Close` column matches the `2026-12-24` settled closes, so the morning gap
>    resolves into the `2026-12-28` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 11 of 61 PRE_GAP name(s) have no settled row in the 2026-12-28 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3789 of 4862 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 5 | same sign, settled move larger than the morning gap |
| `held` | 15 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 17 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 12 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 11 | no settled row for this name in the session file |
| **total** | **61** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-28` |
| Prior session (the `Close` column) | `2026-12-24` |
| Settled session joined to | `2026-12-28` |
| Prior-session match rate | 100% (50 of 50) |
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
| CRML | +14.08 | — | — | `no_close` | not_looked_up | US-listed |
| USAR | +9.11 | +10.34 | +13.13 | `extended` | not_looked_up | US-listed |
| CYPH | -7.30 | -5.52 | +1.03 | `reversed` | not_looked_up | US-listed |
| UAMY | +6.93 | +8.39 | +13.87 | `extended` | not_looked_up | US-listed |
| UUUU | +6.52 | +7.41 | +5.78 | `held` | not_looked_up | US-listed |
| BTDR | -6.38 | — | — | `no_close` | not_looked_up | US-listed |
| LAES | -6.36 | — | — | `no_close` | not_looked_up | US-listed |
| SMCI | -6.29 | -4.44 | -3.43 | `held` | not_looked_up | US-listed |
| ASST | -6.20 | -5.51 | -1.24 | `faded` | not_looked_up | US-listed |
| NB | +6.07 | +7.29 | +2.83 | `faded` | not_looked_up | US-listed |
| BRUN | -6.05 | -6.05 | -1.81 | `faded` | not_looked_up | US-listed |
| XNDU | -5.95 | — | — | `no_close` | not_looked_up | US-listed |
| ABTC | -5.72 | -4.66 | -4.87 | `held` | not_looked_up | US-listed |
| SHAZ | -5.61 | — | -0.50 | `faded` | not_looked_up | US-listed |
| IREN | -5.60 | — | — | `no_close` | not_looked_up | US-listed |
| AXTI | -5.48 | -4.77 | -3.72 | `held` | not_looked_up | US-listed |
| CBRS | -5.41 | -4.95 | -5.10 | `held` | not_looked_up | US-listed |
| RCAT | +5.30 | +3.69 | +0.82 | `faded` | not_looked_up | US-listed |
| BLSH | -5.27 | — | — | `no_close` | not_looked_up | US-listed |
| ATER | -5.24 | — | -41.27 | `extended` | not_looked_up | US-listed |
| DC | -5.20 | -1.42 | +1.66 | `reversed` | not_looked_up | US-listed |
| EROC | -5.10 | -3.08 | -4.11 | `held` | not_looked_up | US-listed |
| RGTI | -5.01 | -4.08 | -5.10 | `held` | not_looked_up | US-listed |
| MXL | -4.99 | -2.65 | -1.78 | `faded` | not_looked_up | US-listed |
| GLXY | -4.86 | — | -0.47 | `faded` | not_looked_up | US-listed |
| MP | +4.64 | +3.46 | +1.27 | `faded` | not_looked_up | US-listed |
| CLSK | -4.48 | — | +0.95 | `reversed` | not_looked_up | US-listed |
| MSTR | -4.37 | -4.28 | -3.49 | `held` | not_looked_up | US-listed |
| SNDK | -4.36 | -4.57 | +0.27 | `faded` | not_looked_up | US-listed |
| AEHR | -4.32 | -4.48 | -0.93 | `faded` | not_looked_up | US-listed |
| COIN | -4.21 | -4.39 | -3.56 | `held` | not_looked_up | US-listed |
| AGLT | -4.12 | -1.79 | -11.20 | `extended` | not_looked_up | US-listed |
| BMNR | -4.09 | -3.87 | -2.99 | `held` | not_looked_up | US-listed |
| TSEM | -4.04 | — | — | `no_close` | not_looked_up | US-listed |
| DELL | -4.01 | -2.49 | -3.27 | `held` | not_looked_up | US-listed |
| SMTC | -3.94 | -1.87 | -2.23 | `held` | not_looked_up | US-listed |
| PSQL | +3.84 | — | — | `no_close` | not_looked_up | US-listed |
| FORM | -3.81 | -1.59 | +0.91 | `reversed` | not_looked_up | US-listed |
| XE | -3.81 | -3.72 | -1.30 | `faded` | not_looked_up | US-listed |
| MRVL | -3.66 | -2.37 | +0.81 | `reversed` | not_looked_up | US-listed |
| WDC | -3.49 | -2.11 | -0.36 | `faded` | not_looked_up | US-listed |
| STRK | -3.45 | — | — | `no_close` | not_looked_up | US-listed |
| GLW | -3.40 | -1.96 | +0.00 | `flat` | not_looked_up | US-listed |
| STX | -3.39 | -2.66 | +0.92 | `reversed` | not_looked_up | US-listed |
| COHU | -3.27 | -1.39 | +2.32 | `reversed` | not_looked_up | US-listed |
| ORCL | -3.17 | -2.42 | -1.92 | `held` | not_looked_up | US-listed |
| RCL | -3.14 | -3.75 | -2.29 | `held` | not_looked_up | US-listed |
| INTC | -2.87 | -1.95 | +2.40 | `reversed` | not_looked_up | US-listed |
| AMD | -2.75 | -1.58 | +0.62 | `reversed` | not_looked_up | US-listed |
| KLAC | -2.74 | -1.08 | +2.31 | `reversed` | not_looked_up | US-listed |
| MRNA | -2.72 | — | -6.42 | `extended` | not_looked_up | US-listed |
| SA | -2.64 | — | — | `no_close` | not_looked_up | US-listed |
| LRCX | -2.61 | -1.17 | +3.80 | `reversed` | not_looked_up | US-listed |
| NET | -2.56 | -0.86 | -0.78 | `faded` | not_looked_up | US-listed |
| VSAT | -2.56 | -0.43 | -2.03 | `held` | not_looked_up | US-listed |
| GEV | -2.39 | -0.93 | +0.29 | `faded` | not_looked_up | US-listed |
| NVDA | -2.38 | -2.19 | +0.07 | `faded` | not_looked_up | US-listed |
| AMAT | -2.32 | -1.01 | +2.19 | `reversed` | not_looked_up | US-listed |
| SCCO | -2.24 | -1.33 | +0.07 | `faded` | not_looked_up | US-listed |
| AEM | -2.15 | — | — | `no_close` | not_looked_up | US-listed |
| NEM | -2.03 | -1.38 | -0.64 | `faded` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

61 of 61 name(s) carry `not_looked_up`: the morning scanner's own table says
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

