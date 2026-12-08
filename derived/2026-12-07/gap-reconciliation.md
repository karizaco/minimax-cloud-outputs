# Gap reconciliation — 2026-12-07 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-07-reactions.md` and `us-eod/2026-12-07.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 135 PRE_GAP name(s) tagged at the 2026-12-07 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 85% (100 of 117 names): the morning
>    file's `Close` column matches the `2026-12-04` settled closes, so the morning gap
>    resolves into the `2026-12-07` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 18 of 135 PRE_GAP name(s) have no settled row in the 2026-12-07 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3653 of 4859 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 79 | same sign, settled move larger than the morning gap |
| `held` | 27 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 5 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 5 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 18 | no settled row for this name in the session file |
| **total** | **135** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-07` |
| Prior session (the `Close` column) | `2026-12-04` |
| Settled session joined to | `2026-12-07` |
| Prior-session match rate | 85% (100 of 117) |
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
| MOD | +47.23 | — | +32.38 | `held` | not_looked_up | US-listed |
| EPRX | -44.82 | — | — | `no_close` | not_looked_up | US-listed |
| BHF | -14.87 | -16.34 | -18.42 | `extended` | not_looked_up | US-listed |
| SILC | +9.44 | — | — | `no_close` | not_looked_up | US-listed |
| TSLA | -8.65 | -9.72 | -10.33 | `extended` | not_looked_up | US-listed |
| FRHC | -8.40 | -4.27 | +9.84 | `reversed` | not_looked_up | US-listed |
| LAES | +7.97 | — | — | `no_close` | not_looked_up | US-listed |
| SNDK | -7.12 | -8.57 | -11.35 | `extended` | not_looked_up | US-listed |
| COHR | -6.47 | -7.12 | -2.17 | `faded` | not_looked_up | US-listed |
| CRWV | -6.30 | -3.84 | -5.57 | `held` | not_looked_up | US-listed |
| SHAZ | -6.29 | -4.38 | -6.50 | `held` | not_looked_up | US-listed |
| RBLX | +6.14 | +10.46 | +8.00 | `extended` | not_looked_up | US-listed |
| MU | -5.99 | — | -6.82 | `extended` | not_looked_up | US-listed |
| NBIS | -5.93 | — | — | `no_close` | not_looked_up | US-listed |
| AEHR | -5.62 | -6.12 | -10.82 | `extended` | not_looked_up | US-listed |
| BE | -5.57 | -6.54 | -9.46 | `extended` | not_looked_up | US-listed |
| NVDA | -5.46 | -6.42 | -5.63 | `held` | not_looked_up | US-listed |
| AAOI | -5.43 | -5.30 | -9.63 | `extended` | not_looked_up | US-listed |
| AMD | -5.42 | -5.57 | -4.84 | `held` | not_looked_up | US-listed |
| COHU | -5.26 | -4.88 | -4.72 | `held` | not_looked_up | US-listed |
| TTMI | -5.24 | -5.24 | -7.93 | `extended` | not_looked_up | US-listed |
| ADIG | -5.17 | -2.13 | -8.02 | `extended` | not_looked_up | US-listed |
| AXTI | -5.15 | -7.19 | -8.17 | `extended` | not_looked_up | US-listed |
| LITE | -5.14 | -6.49 | -4.36 | `held` | not_looked_up | US-listed |
| STRK | +5.05 | — | — | `no_close` | not_looked_up | US-listed |
| QBTS | +5.04 | +1.21 | +3.58 | `held` | not_looked_up | US-listed |
| WOLF | -5.02 | -4.74 | -7.23 | `extended` | not_looked_up | US-listed |
| GEV | -4.99 | -7.13 | -6.83 | `extended` | not_looked_up | US-listed |
| APLD | -4.76 | -3.80 | -8.91 | `extended` | not_looked_up | US-listed |
| MXL | -4.74 | -5.05 | -8.15 | `extended` | not_looked_up | US-listed |
| VRT | -4.67 | -7.52 | -8.72 | `extended` | not_looked_up | US-listed |
| PENG | -4.66 | -4.98 | -6.99 | `extended` | not_looked_up | US-listed |
| WDC | -4.65 | -5.00 | -5.38 | `extended` | not_looked_up | US-listed |
| STX | -4.63 | -5.54 | -6.10 | `extended` | not_looked_up | US-listed |
| VICR | -4.62 | -4.34 | -6.19 | `extended` | not_looked_up | US-listed |
| MRVL | -4.61 | -5.40 | -3.36 | `held` | sourced | US-listed |
| IONQ | +4.55 | +1.74 | +0.81 | `faded` | not_looked_up | US-listed |
| ALAB | -4.46 | -5.36 | -7.35 | `extended` | not_looked_up | US-listed |
| CRDO | -4.45 | -4.77 | -6.79 | `extended` | sourced | US-listed |
| ANT | -4.18 | -5.71 | -8.10 | `extended` | not_looked_up | US-listed |
| FORM | -4.17 | -4.47 | -4.21 | `held` | not_looked_up | US-listed |
| SMTC | -4.15 | -5.03 | -3.98 | `held` | not_looked_up | US-listed |
| CIFR | -4.14 | -4.86 | -2.65 | `held` | not_looked_up | US-listed |
| UCTT | -4.14 | -4.36 | -4.82 | `extended` | not_looked_up | US-listed |
| ENTG | -4.10 | -4.45 | -4.20 | `held` | not_looked_up | US-listed |
| OUST | -4.06 | -4.70 | -5.81 | `extended` | not_looked_up | US-listed |
| USAR | -3.99 | -3.66 | -10.86 | `extended` | not_looked_up | US-listed |
| DELL | -3.98 | -5.84 | -5.84 | `extended` | not_looked_up | US-listed |
| RGTI | +3.98 | +0.84 | +1.87 | `faded` | not_looked_up | US-listed |
| NVTS | -3.96 | -4.94 | -8.89 | `extended` | not_looked_up | US-listed |
| ALM | -3.95 | — | — | `no_close` | not_looked_up | US-listed |
| INTC | -3.95 | -4.26 | -4.87 | `extended` | not_looked_up | US-listed |
| ACMR | -3.94 | -5.00 | -4.64 | `extended` | not_looked_up | US-listed |
| P | -3.93 | -5.34 | -3.74 | `held` | not_looked_up | US-listed |
| GLW | -3.92 | -5.31 | -5.22 | `extended` | not_looked_up | US-listed |
| CLS | -3.86 | — | — | `no_close` | not_looked_up | US-listed |
| SHOP | +3.83 | — | — | `no_close` | not_looked_up | US-listed |
| CIEN | -3.76 | -5.18 | -2.70 | `held` | not_looked_up | US-listed |
| SAIL | +3.73 | +3.88 | -10.21 | `reversed` | not_looked_up | US-listed |
| VSH | -3.73 | -4.86 | -5.27 | `extended` | not_looked_up | US-listed |
| VIAV | -3.72 | -5.14 | -3.07 | `held` | not_looked_up | US-listed |
| IREN | -3.66 | — | — | `no_close` | not_looked_up | US-listed |
| TER | -3.66 | -4.16 | -5.86 | `extended` | not_looked_up | US-listed |
| SMCI | -3.63 | -4.08 | -5.99 | `extended` | not_looked_up | US-listed |
| SANM | -3.60 | -3.57 | -1.95 | `held` | not_looked_up | US-listed |
| CBRS | -3.59 | -3.71 | -6.54 | `extended` | not_looked_up | US-listed |
| EROC | -3.57 | -3.78 | -1.38 | `faded` | not_looked_up | US-listed |
| AAON | +3.54 | +1.34 | +3.85 | `extended` | not_looked_up | US-listed |
| NLST | -3.54 | — | — | `no_close` | not_looked_up | US-listed |
| HUT | -3.53 | -4.72 | -4.13 | `extended` | not_looked_up | US-listed |
| TSEM | -3.39 | — | — | `no_close` | not_looked_up | US-listed |
| SATA | +3.37 | — | — | `no_close` | not_looked_up | US-listed |
| JCI | -3.36 | -3.19 | -5.06 | `extended` | not_looked_up | US-listed |
| FLEX | -3.35 | — | — | `no_close` | not_looked_up | US-listed |
| STRL | -3.33 | -3.25 | -6.33 | `extended` | not_looked_up | US-listed |
| CAMT | -3.31 | — | — | `no_close` | not_looked_up | US-listed |
| OCUL | +3.29 | -1.04 | -0.17 | `faded` | not_looked_up | US-listed |
| BELFB | -3.27 | -3.49 | -5.39 | `extended` | not_looked_up | US-listed |
| MKSI | -3.27 | — | -3.45 | `held` | not_looked_up | US-listed |
| WULF | -3.26 | -5.53 | -3.99 | `extended` | not_looked_up | US-listed |
| AMKR | -3.24 | -3.60 | -5.07 | `extended` | not_looked_up | US-listed |
| ABSI | -3.23 | -4.84 | -2.51 | `held` | not_looked_up | US-listed |
| MTSI | -3.16 | -4.20 | -2.78 | `held` | not_looked_up | US-listed |
| ANET | -3.10 | -4.39 | -2.50 | `held` | not_looked_up | US-listed |
| GLXY | -3.09 | -0.58 | -4.44 | `extended` | not_looked_up | US-listed |
| ONTO | -3.09 | -4.50 | -5.67 | `extended` | not_looked_up | US-listed |
| CORZ | -3.07 | -2.48 | -4.27 | `extended` | not_looked_up | US-listed |
| AEIS | -3.03 | -3.61 | -4.61 | `extended` | not_looked_up | US-listed |
| DIOD | -3.01 | — | -4.51 | `extended` | not_looked_up | US-listed |
| LRCX | -3.00 | -3.00 | -3.06 | `held` | not_looked_up | US-listed |
| MCHP | -2.96 | — | -2.96 | `held` | not_looked_up | US-listed |
| FPS | -2.92 | -5.52 | -7.26 | `extended` | not_looked_up | US-listed |
| FN | -2.87 | — | — | `no_close` | not_looked_up | US-listed |
| GFS | -2.85 | -3.31 | -5.75 | `extended` | not_looked_up | US-listed |
| FIX | -2.80 | -3.21 | -3.64 | `extended` | not_looked_up | US-listed |
| AMSC | -2.79 | -5.06 | -6.57 | `extended` | not_looked_up | US-listed |
| PANW | +2.73 | +1.65 | -2.40 | `reversed` | not_looked_up | US-listed |
| ECG | -2.70 | -3.76 | -5.31 | `extended` | not_looked_up | US-listed |
| ICHR | -2.69 | -4.90 | -3.32 | `extended` | not_looked_up | US-listed |
| ON | -2.68 | -2.49 | -3.63 | `extended` | not_looked_up | US-listed |
| AMAT | -2.67 | -3.27 | -2.96 | `extended` | not_looked_up | US-listed |
| PI | -2.66 | — | -3.58 | `extended` | not_looked_up | US-listed |
| MPWR | -2.65 | -3.06 | -2.32 | `held` | not_looked_up | US-listed |
| PDFS | -2.63 | -5.61 | -3.18 | `extended` | not_looked_up | US-listed |
| INIO | -2.62 | — | — | `no_close` | not_looked_up | US-listed |
| IESC | -2.58 | -2.38 | -5.27 | `extended` | not_looked_up | US-listed |
| AMBA | -2.57 | — | -10.46 | `extended` | not_looked_up | US-listed |
| Q | -2.57 | -4.07 | -4.42 | `extended` | not_looked_up | US-listed |
| KLAC | -2.51 | -2.75 | -3.77 | `extended` | not_looked_up | US-listed |
| NSIT | -2.48 | -0.53 | -3.46 | `extended` | not_looked_up | US-listed |
| QUBT | +2.48 | -0.80 | -2.49 | `reversed` | not_looked_up | US-listed |
| CON | +2.47 | +0.67 | +0.13 | `flat` | not_looked_up | US-listed |
| NET | -2.47 | -2.21 | -5.77 | `extended` | not_looked_up | US-listed |
| PLAB | -2.47 | -3.11 | -4.86 | `extended` | not_looked_up | US-listed |
| ORCL | -2.46 | -3.08 | -2.72 | `extended` | not_looked_up | US-listed |
| XE | -2.46 | -2.29 | -13.08 | `extended` | not_looked_up | US-listed |
| RIOT | -2.44 | -3.54 | -5.64 | `extended` | not_looked_up | US-listed |
| ETN | -2.40 | -3.41 | -4.23 | `extended` | not_looked_up | US-listed |
| META | +2.40 | +2.00 | +4.03 | `extended` | not_looked_up | US-listed |
| POWL | -2.40 | -3.50 | -3.62 | `extended` | not_looked_up | US-listed |
| PLPC | -2.39 | -3.31 | -4.10 | `extended` | not_looked_up | US-listed |
| PLXS | -2.35 | — | -2.94 | `extended` | not_looked_up | US-listed |
| CAT | -2.30 | -3.31 | -3.90 | `extended` | not_looked_up | US-listed |
| MP | -2.29 | -1.97 | -5.49 | `extended` | not_looked_up | US-listed |
| STRD | +2.24 | — | — | `no_close` | not_looked_up | US-listed |
| ACLS | -2.23 | -3.03 | -2.37 | `held` | not_looked_up | US-listed |
| NVMI | -2.23 | — | — | `no_close` | not_looked_up | US-listed |
| INOD | -2.22 | — | -5.90 | `extended` | not_looked_up | US-listed |
| TXN | -2.19 | -1.99 | -2.77 | `extended` | not_looked_up | US-listed |
| BELFA | -2.15 | -3.92 | -5.20 | `extended` | not_looked_up | US-listed |
| MYRG | -2.07 | -3.16 | -5.23 | `extended` | not_looked_up | US-listed |
| TWST | -2.07 | -4.27 | -1.09 | `held` | not_looked_up | US-listed |
| AVGO | -2.06 | -3.25 | -2.08 | `held` | not_looked_up | US-listed |
| NN | +2.06 | -0.38 | -4.64 | `reversed` | not_looked_up | US-listed |
| AMPX | -2.05 | -3.75 | -9.42 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

133 of 135 name(s) carry `not_looked_up`: the morning scanner's own table says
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

