# Gap reconciliation — 2026-12-16 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-16-reactions.md` and `us-eod/2026-12-16.csv` (neither source is modified) · **Built:** 2026-12-28 · **Covers:** 80 PRE_GAP name(s) tagged at the 2026-12-16 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 91% (59 of 65 names): the morning
>    file's `Close` column matches the `2026-12-15` settled closes, so the morning gap
>    resolves into the `2026-12-16` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 15 of 80 PRE_GAP name(s) have no settled row in the 2026-12-16 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3850 of 4847 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 50 | same sign, settled move larger than the morning gap |
| `held` | 3 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 4 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 8 | opposite sign, settled move at least 0.5pp |
| `no_close` | 15 | no settled row for this name in the session file |
| **total** | **80** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-16` |
| Prior session (the `Close` column) | `2026-12-15` |
| Settled session joined to | `2026-12-16` |
| Prior-session match rate | 91% (59 of 65) |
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
| ANNX | -38.59 | -38.16 | -44.48 | `extended` | not_looked_up | US-listed |
| LAES | -24.09 | — | — | `no_close` | not_looked_up | US-listed |
| XENE | +19.32 | — | — | `no_close` | not_looked_up | US-listed |
| GYRE | +17.59 | — | -5.59 | `reversed` | not_looked_up | US-listed |
| ALKS | +15.45 | +14.25 | +27.10 | `extended` | not_looked_up | US-listed |
| EXK | +14.03 | — | — | `no_close` | not_looked_up | US-listed |
| JBL | +13.85 | +20.73 | +20.77 | `extended` | sourced | US-listed |
| PRAX | -13.82 | -16.00 | -8.54 | `held` | not_looked_up | US-listed |
| ALMR | -13.59 | +1.70 | +6.44 | `reversed` | not_looked_up | US-listed |
| AG | -10.88 | — | — | `no_close` | not_looked_up | US-listed |
| GRAL | +7.73 | +7.80 | +13.98 | `extended` | not_looked_up | US-listed |
| LPTH | +5.90 | +8.41 | +8.50 | `extended` | not_looked_up | US-listed |
| MXL | +5.64 | +7.89 | +11.88 | `extended` | not_looked_up | US-listed |
| FLEX | +5.57 | — | — | `no_close` | not_looked_up | US-listed |
| CBRS | +5.52 | +8.44 | +16.97 | `extended` | not_looked_up | US-listed |
| AMD | +5.45 | +7.00 | +9.26 | `extended` | not_looked_up | US-listed |
| AEHR | +5.38 | +7.98 | +12.08 | `extended` | not_looked_up | US-listed |
| ABSI | +5.34 | +4.16 | +14.51 | `extended` | not_looked_up | US-listed |
| CRDO | +5.33 | +6.62 | +9.76 | `extended` | not_looked_up | US-listed |
| PENG | +5.24 | +6.37 | +7.45 | `extended` | not_looked_up | US-listed |
| TSEM | +5.24 | — | — | `no_close` | not_looked_up | US-listed |
| CLS | +5.20 | — | — | `no_close` | not_looked_up | US-listed |
| WYFI | +5.14 | +4.32 | +5.80 | `extended` | not_looked_up | US-listed |
| NUAI | +5.06 | +4.97 | -1.48 | `reversed` | not_looked_up | US-listed |
| CRWV | +4.90 | +5.92 | +14.21 | `extended` | not_looked_up | US-listed |
| FRNM | -4.67 | +0.00 | +1.72 | `reversed` | not_looked_up | US-listed |
| KLAC | +4.45 | +6.48 | +6.25 | `extended` | not_looked_up | US-listed |
| NGVT | +4.45 | +6.35 | +0.83 | `faded` | not_looked_up | US-listed |
| MRVL | +4.38 | +5.70 | +6.71 | `extended` | not_looked_up | US-listed |
| MU | +4.38 | +6.04 | +7.66 | `extended` | not_looked_up | US-listed |
| STX | +4.28 | +7.40 | +11.18 | `extended` | not_looked_up | US-listed |
| WDC | +4.27 | +5.72 | +11.08 | `extended` | not_looked_up | US-listed |
| WOLF | +4.22 | +8.49 | +6.19 | `extended` | not_looked_up | US-listed |
| SANM | +4.20 | +7.34 | +7.28 | `extended` | not_looked_up | US-listed |
| AAOI | +4.19 | +6.53 | +4.86 | `extended` | not_looked_up | US-listed |
| LRCX | +4.10 | +5.60 | +7.94 | `extended` | not_looked_up | US-listed |
| LIFE | +3.99 | -2.56 | -1.04 | `reversed` | not_looked_up | US-listed |
| AMAT | +3.96 | +5.48 | +5.07 | `extended` | not_looked_up | US-listed |
| FN | +3.95 | — | — | `no_close` | not_looked_up | US-listed |
| IRDM | +3.93 | +2.68 | +0.73 | `faded` | not_looked_up | US-listed |
| ANT | +3.88 | +2.79 | +1.78 | `faded` | not_looked_up | US-listed |
| INTC | +3.88 | +5.28 | +4.31 | `extended` | not_looked_up | US-listed |
| SNDK | +3.79 | +5.70 | +11.82 | `extended` | not_looked_up | US-listed |
| DELL | +3.66 | +4.53 | +8.18 | `extended` | not_looked_up | US-listed |
| GLW | +3.58 | +3.87 | +6.50 | `extended` | not_looked_up | US-listed |
| RELY | +3.46 | +1.18 | +5.14 | `extended` | not_looked_up | US-listed |
| ANET | +3.42 | +4.04 | +7.14 | `extended` | not_looked_up | US-listed |
| AMBA | +3.34 | +4.64 | +4.99 | `extended` | not_looked_up | US-listed |
| RRC | +3.12 | +0.46 | -1.91 | `reversed` | not_looked_up | US-listed |
| CAT | +2.95 | +3.42 | +2.95 | `held` | not_looked_up | US-listed |
| QNT | +2.94 | +2.13 | -0.63 | `reversed` | not_looked_up | US-listed |
| GEV | +2.93 | — | +8.58 | `extended` | not_looked_up | US-listed |
| WULF | +2.93 | +4.63 | +9.63 | `extended` | not_looked_up | US-listed |
| GO | -2.91 | -0.62 | -3.18 | `extended` | not_looked_up | US-listed |
| RDWR | +2.80 | — | — | `no_close` | not_looked_up | US-listed |
| QCOM | +2.79 | +3.29 | +7.68 | `extended` | not_looked_up | US-listed |
| TXN | +2.74 | +3.40 | +5.49 | `extended` | not_looked_up | US-listed |
| APH | +2.64 | +2.56 | +4.21 | `extended` | not_looked_up | US-listed |
| INFQ | +2.64 | +2.86 | -3.85 | `reversed` | not_looked_up | US-listed |
| ADI | +2.59 | +4.77 | +4.99 | `extended` | not_looked_up | US-listed |
| BLSH | -2.58 | — | — | `no_close` | not_looked_up | US-listed |
| FTNT | +2.56 | +2.21 | +1.46 | `held` | not_looked_up | US-listed |
| HAFN | +2.52 | — | — | `no_close` | not_looked_up | US-listed |
| AVGO | +2.50 | +3.71 | +2.80 | `extended` | sourced | US-listed |
| ETN | +2.36 | +1.96 | +2.91 | `extended` | not_looked_up | US-listed |
| PANW | +2.36 | +2.39 | +3.53 | `extended` | not_looked_up | US-listed |
| FFIV | +2.27 | +2.09 | +6.38 | `extended` | not_looked_up | US-listed |
| VIA | -2.24 | — | -2.60 | `extended` | not_looked_up | US-listed |
| GOOGM | +2.22 | — | — | `no_close` | not_looked_up | US-listed |
| FRVO | +2.21 | — | +22.56 | `extended` | not_looked_up | US-listed |
| BB | +2.18 | — | — | `no_close` | not_looked_up | US-listed |
| PWR | +2.18 | +2.08 | +4.20 | `extended` | not_looked_up | US-listed |
| RBRK | +2.12 | +2.06 | +6.18 | `extended` | not_looked_up | US-listed |
| APP | +2.11 | +4.12 | +3.68 | `extended` | not_looked_up | US-listed |
| S | +2.10 | +1.44 | -0.03 | `faded` | not_looked_up | US-listed |
| FSLY | +2.07 | +2.34 | +4.62 | `extended` | not_looked_up | US-listed |
| NTSK | +2.06 | +2.85 | +4.73 | `extended` | not_looked_up | US-listed |
| NAT | +2.03 | — | — | `no_close` | not_looked_up | US-listed |
| TWST | +2.03 | +1.97 | +14.30 | `extended` | not_looked_up | US-listed |
| AEM | -2.00 | — | — | `no_close` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

78 of 80 name(s) carry `not_looked_up`: the morning scanner's own table says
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

