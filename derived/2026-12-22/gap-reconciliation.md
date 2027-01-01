# Gap reconciliation — 2026-12-22 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-22-reactions.md` and `us-eod/2026-12-22.csv` (neither source is modified) · **Built:** 2027-01-01 · **Covers:** 108 PRE_GAP name(s) tagged at the 2026-12-22 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 100% (94 of 94 names): the morning
>    file's `Close` column matches the `2026-12-21` settled closes, so the morning gap
>    resolves into the `2026-12-22` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 14 of 108 PRE_GAP name(s) have no settled row in the 2026-12-22 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3754 of 4862 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 44 | same sign, settled move larger than the morning gap |
| `held` | 31 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 15 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 3 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 14 | no settled row for this name in the session file |
| **total** | **108** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-22` |
| Prior session (the `Close` column) | `2026-12-21` |
| Settled session joined to | `2026-12-22` |
| Prior-session match rate | 100% (94 of 94) |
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
| PEPG | +17.58 | +19.86 | +7.76 | `faded` | not_looked_up | US-listed |
| UAMY | +14.68 | +7.80 | +36.24 | `extended` | not_looked_up | US-listed |
| CGEM | -10.61 | -17.61 | -15.69 | `extended` | not_looked_up | US-listed |
| AXTI | -8.53 | — | -15.04 | `extended` | not_looked_up | US-listed |
| AGLT | -8.41 | -4.58 | -2.17 | `faded` | not_looked_up | US-listed |
| AEHR | -8.34 | -7.75 | -9.96 | `extended` | not_looked_up | US-listed |
| COHR | -8.03 | -9.88 | -12.62 | `extended` | not_looked_up | US-listed |
| ICHR | -7.98 | -7.63 | -5.84 | `held` | not_looked_up | US-listed |
| MXL | -7.78 | -9.16 | -8.27 | `extended` | not_looked_up | US-listed |
| ALAB | -7.69 | -6.86 | -7.17 | `held` | not_looked_up | US-listed |
| NVMI | -7.23 | — | — | `no_close` | not_looked_up | US-listed |
| BTGO | +7.19 | — | +2.59 | `faded` | not_looked_up | US-listed |
| CRDO | -7.10 | -6.80 | -7.43 | `extended` | not_looked_up | US-listed |
| CAMT | -7.04 | — | — | `no_close` | not_looked_up | US-listed |
| AAOI | -6.98 | -6.80 | -7.99 | `extended` | not_looked_up | US-listed |
| LRCX | -6.92 | -6.75 | -5.76 | `held` | not_looked_up | US-listed |
| LITE | -6.79 | -6.50 | -8.12 | `extended` | not_looked_up | US-listed |
| FORM | -6.76 | -6.71 | -7.90 | `extended` | not_looked_up | US-listed |
| PENG | -6.67 | -6.07 | -6.48 | `held` | not_looked_up | US-listed |
| UCTT | -6.56 | -6.79 | -5.34 | `held` | not_looked_up | US-listed |
| MRVL | -6.55 | -5.95 | -7.66 | `extended` | not_looked_up | US-listed |
| ACMR | -6.15 | — | -7.06 | `extended` | not_looked_up | US-listed |
| AMAT | -6.15 | -6.33 | -5.63 | `held` | not_looked_up | US-listed |
| AMRZ | +6.07 | +4.84 | +4.34 | `held` | not_looked_up | US-listed |
| NVTS | -6.01 | -5.63 | -8.57 | `extended` | not_looked_up | US-listed |
| VRT | -5.98 | -5.38 | -6.87 | `extended` | not_looked_up | US-listed |
| CBRS | -5.96 | — | -9.55 | `extended` | not_looked_up | US-listed |
| OUST | -5.95 | -5.63 | -3.61 | `held` | not_looked_up | US-listed |
| WOLF | -5.88 | -5.82 | -7.16 | `extended` | not_looked_up | US-listed |
| KLAC | -5.83 | -5.85 | -5.85 | `held` | not_looked_up | US-listed |
| SNDK | -5.82 | -7.19 | -6.00 | `held` | not_looked_up | US-listed |
| AMD | -5.79 | -5.07 | -5.80 | `held` | not_looked_up | US-listed |
| BE | -5.75 | -4.41 | -1.76 | `faded` | not_looked_up | US-listed |
| FPS | -5.68 | -4.62 | -7.75 | `extended` | not_looked_up | US-listed |
| VVVV | +5.59 | — | — | `no_close` | not_looked_up | US-listed |
| GLW | -5.57 | -5.33 | -3.34 | `held` | not_looked_up | US-listed |
| AMKR | -5.55 | -5.86 | -6.67 | `extended` | not_looked_up | US-listed |
| WDC | -5.36 | -4.12 | -4.09 | `held` | not_looked_up | US-listed |
| SHAZ | -5.33 | — | -8.02 | `extended` | not_looked_up | US-listed |
| CLS | -5.31 | — | — | `no_close` | not_looked_up | US-listed |
| DELL | -5.28 | -3.63 | -1.97 | `faded` | not_looked_up | US-listed |
| HWM | -5.22 | -0.77 | -1.05 | `faded` | not_looked_up | US-listed |
| LSCC | -5.18 | -4.47 | -1.42 | `faded` | not_looked_up | US-listed |
| MP | +5.08 | +7.00 | +13.95 | `extended` | not_looked_up | US-listed |
| FN | -5.07 | — | — | `no_close` | not_looked_up | US-listed |
| STX | -5.05 | -5.36 | -3.71 | `held` | not_looked_up | US-listed |
| XNDU | -5.04 | — | — | `no_close` | not_looked_up | US-listed |
| SMCI | -5.03 | -3.74 | -1.78 | `faded` | not_looked_up | US-listed |
| NVDA | -4.96 | -4.60 | -4.60 | `held` | not_looked_up | US-listed |
| VICR | -4.57 | -5.41 | -5.48 | `extended` | not_looked_up | US-listed |
| EROC | -4.44 | -4.81 | -2.10 | `faded` | not_looked_up | US-listed |
| AGX | -4.43 | — | -3.79 | `held` | not_looked_up | US-listed |
| GILD | +4.39 | +3.15 | +3.73 | `held` | not_looked_up | US-listed |
| MU | -4.38 | -5.24 | -3.26 | `held` | not_looked_up | US-listed |
| GEV | -4.32 | -3.78 | -2.80 | `held` | not_looked_up | US-listed |
| GLXY | -4.32 | -2.98 | -8.07 | `extended` | not_looked_up | US-listed |
| APLD | -4.31 | -4.04 | -6.15 | `extended` | not_looked_up | US-listed |
| IREN | -4.30 | — | — | `no_close` | not_looked_up | US-listed |
| LUNR | -4.26 | -2.68 | -9.02 | `extended` | not_looked_up | US-listed |
| NBIS | -4.10 | — | — | `no_close` | not_looked_up | US-listed |
| ONDS | -4.07 | -2.62 | -8.54 | `extended` | not_looked_up | US-listed |
| TXN | -4.02 | -3.04 | -2.38 | `held` | not_looked_up | US-listed |
| FLY | -3.98 | -2.85 | -7.73 | `extended` | not_looked_up | US-listed |
| RGTI | -3.97 | -3.76 | -10.88 | `extended` | not_looked_up | US-listed |
| AVGO | -3.95 | -3.68 | -2.73 | `held` | not_looked_up | US-listed |
| ADI | -3.90 | -3.40 | -3.15 | `held` | not_looked_up | US-listed |
| INTC | -3.87 | — | -3.94 | `held` | not_looked_up | US-listed |
| XE | -3.85 | -2.60 | -5.29 | `extended` | not_looked_up | US-listed |
| WULF | -3.76 | -3.56 | -4.43 | `extended` | not_looked_up | US-listed |
| ETN | -3.69 | -3.00 | -2.25 | `held` | not_looked_up | US-listed |
| CIFR | -3.67 | — | -9.52 | `extended` | not_looked_up | US-listed |
| DOCN | -3.67 | -4.89 | -2.19 | `held` | not_looked_up | US-listed |
| ANET | -3.54 | -3.34 | -1.91 | `held` | not_looked_up | US-listed |
| APH | -3.33 | -2.94 | -2.16 | `held` | not_looked_up | US-listed |
| TD | -3.33 | — | — | `no_close` | not_looked_up | US-listed |
| SLVM | +3.29 | +2.86 | +1.46 | `faded` | not_looked_up | US-listed |
| CORZ | -3.27 | — | -3.53 | `extended` | not_looked_up | US-listed |
| MDA | -3.25 | — | — | `no_close` | not_looked_up | US-listed |
| PL | -3.25 | -3.18 | -7.78 | `extended` | not_looked_up | US-listed |
| CAT | -3.21 | -2.31 | -1.22 | `faded` | not_looked_up | US-listed |
| QCOM | -3.20 | -2.36 | -2.00 | `held` | not_looked_up | US-listed |
| CECO | -3.18 | — | — | `no_close` | not_looked_up | US-listed |
| IAM | +3.14 | — | -13.62 | `reversed` | not_looked_up | US-listed |
| ANT | -3.03 | -3.37 | -7.14 | `extended` | not_looked_up | US-listed |
| HUT | -2.99 | -3.42 | -6.18 | `extended` | not_looked_up | US-listed |
| TEM | -2.98 | -2.13 | -4.14 | `extended` | not_looked_up | US-listed |
| RIOT | -2.96 | -2.56 | -1.77 | `held` | not_looked_up | US-listed |
| HUN | -2.90 | — | -3.41 | `extended` | not_looked_up | US-listed |
| TWST | -2.90 | -2.59 | -9.28 | `extended` | not_looked_up | US-listed |
| PWR | -2.85 | — | -0.80 | `faded` | not_looked_up | US-listed |
| ASTS | -2.77 | -0.82 | -8.26 | `extended` | not_looked_up | US-listed |
| MYRG | -2.74 | -0.89 | -1.78 | `held` | not_looked_up | US-listed |
| CLSK | -2.70 | -2.74 | -6.46 | `extended` | not_looked_up | US-listed |
| BB | -2.65 | — | — | `no_close` | not_looked_up | US-listed |
| RDDT | -2.57 | -1.68 | +0.71 | `reversed` | not_looked_up | US-listed |
| VOYG | +2.57 | — | -3.92 | `reversed` | not_looked_up | US-listed |
| VST | -2.48 | -1.07 | -0.47 | `faded` | not_looked_up | US-listed |
| ORCL | -2.43 | -2.65 | -2.40 | `held` | not_looked_up | US-listed |
| TLN | -2.39 | -0.92 | -0.14 | `flat` | not_looked_up | US-listed |
| PLTR | -2.38 | -1.45 | -0.58 | `faded` | not_looked_up | US-listed |
| WGS | -2.33 | -3.31 | -6.56 | `extended` | not_looked_up | US-listed |
| TECK | -2.27 | — | — | `no_close` | not_looked_up | US-listed |
| NOVT | -2.21 | -1.47 | -3.28 | `extended` | not_looked_up | US-listed |
| AEM | -2.15 | — | — | `no_close` | not_looked_up | US-listed |
| NG | -2.08 | -1.89 | -6.62 | `extended` | not_looked_up | US-listed |
| SCCO | -2.07 | -2.10 | -0.42 | `faded` | not_looked_up | US-listed |
| CAR | -2.06 | -0.40 | -5.99 | `extended` | not_looked_up | US-listed |
| SNPS | -2.03 | -1.84 | -10.69 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

108 of 108 name(s) carry `not_looked_up`: the morning scanner's own table says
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

