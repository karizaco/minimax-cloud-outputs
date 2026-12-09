# Gap reconciliation — 2026-11-19 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-19-reactions.md` and `us-eod/2026-11-19.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 133 PRE_GAP name(s) tagged at the 2026-11-19 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 97% (116 of 119 names): the morning
>    file's `Close` column matches the `2026-11-18` settled closes, so the morning gap
>    resolves into the `2026-11-19` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 14 of 133 PRE_GAP name(s) have no settled row in the 2026-11-19 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3758 of 4884 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 5 | same sign, settled move larger than the morning gap |
| `held` | 11 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 14 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 87 | opposite sign, settled move at least 0.5pp |
| `flat` | 2 | settled move under 0.25pp |
| `no_close` | 14 | no settled row for this name in the session file |
| **total** | **133** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-19` |
| Prior session (the `Close` column) | `2026-11-18` |
| Settled session joined to | `2026-11-19` |
| Prior-session match rate | 97% (116 of 119) |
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
| SLS | -20.89 | -14.26 | -17.21 | `held` | sourced | US-listed |
| PANW | +9.64 | +4.68 | +6.44 | `held` | sourced | US-listed |
| ASTS | +9.45 | +8.67 | +0.24 | `flat` | not_looked_up | US-listed |
| COHR | +7.62 | +8.42 | +1.08 | `faded` | not_looked_up | US-listed |
| MANU | -7.53 | — | — | `no_close` | sourced | US-listed |
| BE | +7.33 | +5.91 | -1.64 | `reversed` | not_looked_up | US-listed |
| UMAC | +7.28 | +10.95 | +5.84 | `held` | not_looked_up | US-listed |
| CRSR | +7.22 | +1.98 | -2.49 | `reversed` | not_looked_up | US-listed |
| SHAZ | +7.05 | +8.55 | -6.59 | `reversed` | sourced | US-listed |
| EROC | +6.80 | +4.22 | -1.23 | `reversed` | sourced | US-listed |
| NBIS | +6.76 | — | — | `no_close` | sourced | US-listed |
| AXTI | +6.68 | +6.99 | -2.16 | `reversed` | not_looked_up | US-listed |
| HUT | +6.66 | +7.01 | -2.43 | `reversed` | not_looked_up | US-listed |
| CRWD | +6.62 | +4.09 | +2.74 | `faded` | not_looked_up | US-listed |
| STX | +6.61 | +6.01 | +1.07 | `faded` | not_looked_up | US-listed |
| P | +6.49 | +5.25 | +4.26 | `held` | sourced | US-listed |
| CIFR | +6.24 | +5.94 | -1.37 | `reversed` | not_looked_up | US-listed |
| CRWV | +6.17 | +4.66 | -6.11 | `reversed` | not_looked_up | US-listed |
| AEHR | +6.10 | +4.95 | -3.11 | `reversed` | not_looked_up | US-listed |
| AAOI | +5.87 | +5.27 | -3.26 | `reversed` | not_looked_up | US-listed |
| IREN | +5.84 | — | — | `no_close` | not_looked_up | US-listed |
| WSM | +5.79 | -6.46 | -15.08 | `reversed` | sourced | US-listed |
| RIOT | +5.76 | +6.63 | -2.80 | `reversed` | not_looked_up | US-listed |
| WYFI | +5.76 | +5.76 | -10.11 | `reversed` | not_looked_up | US-listed |
| BRUN | +5.73 | +5.07 | -8.04 | `reversed` | sourced | US-listed |
| PS | +5.73 | — | -9.12 | `reversed` | not_looked_up | US-listed |
| NET | +5.67 | +4.15 | +0.93 | `faded` | not_looked_up | US-listed |
| WDC | +5.67 | +6.70 | +2.98 | `held` | not_looked_up | US-listed |
| PL | +5.64 | +5.14 | -3.65 | `reversed` | not_looked_up | US-listed |
| RBRK | +5.45 | +5.54 | +4.18 | `held` | not_looked_up | US-listed |
| WULF | +5.42 | +5.33 | -3.50 | `reversed` | not_looked_up | US-listed |
| SATL | +5.35 | — | — | `no_close` | not_looked_up | US-listed |
| FPS | +5.30 | +3.83 | -3.36 | `reversed` | sourced | US-listed |
| FLNC | +5.26 | +3.50 | -4.96 | `reversed` | not_looked_up | US-listed |
| ALAB | +5.22 | +4.66 | -2.40 | `reversed` | not_looked_up | US-listed |
| APLD | +5.19 | +6.09 | -3.25 | `reversed` | not_looked_up | US-listed |
| GLXY | +5.16 | +6.46 | -7.51 | `reversed` | not_looked_up | US-listed |
| SNDK | +5.12 | +4.55 | -2.71 | `reversed` | not_looked_up | US-listed |
| POET | +5.10 | — | — | `no_close` | sourced | US-listed |
| COHU | +5.00 | +4.69 | -3.32 | `reversed` | not_looked_up | US-listed |
| INIO | +5.00 | — | — | `no_close` | not_looked_up | US-listed |
| MXL | +4.99 | +4.02 | -2.83 | `reversed` | not_looked_up | US-listed |
| ASST | +4.96 | +4.08 | -3.15 | `reversed` | not_looked_up | US-listed |
| OUST | +4.95 | +5.29 | -3.89 | `reversed` | not_looked_up | US-listed |
| MU | +4.91 | +4.98 | -2.11 | `reversed` | not_looked_up | US-listed |
| AMKR | +4.85 | +4.28 | -3.29 | `reversed` | not_looked_up | US-listed |
| FLY | +4.79 | +3.13 | -4.55 | `reversed` | not_looked_up | US-listed |
| TTMI | +4.74 | +4.93 | -2.03 | `reversed` | not_looked_up | US-listed |
| CORZ | +4.70 | +3.35 | -4.91 | `reversed` | not_looked_up | US-listed |
| DELL | +4.70 | +4.63 | -0.26 | `faded` | not_looked_up | US-listed |
| NTSK | +4.66 | +4.08 | +5.49 | `extended` | not_looked_up | US-listed |
| INTC | +4.65 | +5.27 | +1.92 | `faded` | not_looked_up | US-listed |
| OKTA | +4.63 | +3.94 | +5.78 | `extended` | not_looked_up | US-listed |
| RKLB | +4.58 | +4.03 | -3.92 | `reversed` | not_looked_up | US-listed |
| CAMT | +4.52 | — | — | `no_close` | not_looked_up | US-listed |
| NVTS | +4.52 | +4.52 | -1.78 | `reversed` | not_looked_up | US-listed |
| ZS | +4.33 | +2.12 | +3.99 | `held` | not_looked_up | US-listed |
| LRCX | +4.30 | +4.39 | -3.78 | `reversed` | not_looked_up | US-listed |
| MRVL | +4.29 | +3.92 | -4.81 | `reversed` | not_looked_up | US-listed |
| MSTR | +4.20 | +3.09 | -4.64 | `reversed` | not_looked_up | US-listed |
| RPD | +4.17 | -0.65 | -0.07 | `faded` | not_looked_up | US-listed |
| QBTS | +4.16 | +3.32 | -4.94 | `reversed` | not_looked_up | US-listed |
| IONQ | +4.00 | +3.49 | -3.24 | `reversed` | not_looked_up | US-listed |
| BELFB | +3.93 | +4.57 | -2.26 | `reversed` | not_looked_up | US-listed |
| GOOG | +3.91 | +4.12 | -2.94 | `reversed` | not_looked_up | US-listed |
| KLAC | +3.88 | +4.21 | -2.35 | `reversed` | not_looked_up | US-listed |
| LGN | +3.88 | — | -2.74 | `reversed` | sourced | US-listed |
| GLW | +3.87 | +3.88 | -1.94 | `reversed` | not_looked_up | US-listed |
| GOOGL | +3.86 | +4.14 | -3.44 | `reversed` | not_looked_up | US-listed |
| LUNR | +3.85 | +2.87 | -3.36 | `reversed` | sourced | US-listed |
| ABSI | +3.79 | +4.28 | -0.24 | `faded` | sourced | US-listed |
| FTNT | +3.73 | +3.57 | -0.23 | `faded` | not_looked_up | US-listed |
| FIX | +3.70 | +3.07 | -2.37 | `reversed` | not_looked_up | US-listed |
| FSLY | +3.69 | +2.12 | -5.81 | `reversed` | not_looked_up | US-listed |
| S | +3.68 | +2.87 | +2.92 | `held` | not_looked_up | US-listed |
| BELFA | +3.61 | — | -0.97 | `reversed` | not_looked_up | US-listed |
| ANET | +3.51 | +1.91 | -2.22 | `reversed` | not_looked_up | US-listed |
| AGX | +3.47 | +2.89 | -2.70 | `reversed` | not_looked_up | US-listed |
| COIN | +3.47 | +3.53 | -1.45 | `reversed` | not_looked_up | US-listed |
| SNOW | +3.47 | +3.08 | -3.93 | `reversed` | not_looked_up | US-listed |
| CAKE | -3.37 | -1.67 | -6.50 | `extended` | not_looked_up | US-listed |
| SAIL | +3.37 | +1.30 | -0.94 | `reversed` | not_looked_up | US-listed |
| GEV | +3.31 | +3.08 | -2.02 | `reversed` | not_looked_up | US-listed |
| CHKP | +3.23 | — | — | `no_close` | not_looked_up | US-listed |
| GNRC | +3.19 | +2.73 | -0.15 | `faded` | not_looked_up | US-listed |
| ORCL | +3.12 | +2.46 | -2.98 | `reversed` | not_looked_up | US-listed |
| SNPS | +3.11 | +3.64 | -0.71 | `reversed` | not_looked_up | US-listed |
| CBRS | +3.07 | +1.02 | -7.64 | `reversed` | sourced | US-listed |
| HLIT | +3.07 | +0.84 | -2.05 | `reversed` | not_looked_up | US-listed |
| QLYS | +3.05 | +2.23 | -2.43 | `reversed` | not_looked_up | US-listed |
| TWST | +3.01 | +3.69 | -4.12 | `reversed` | sourced | US-listed |
| BLSH | +3.00 | — | — | `no_close` | sourced | US-listed |
| MOD | +2.99 | +1.45 | -2.39 | `reversed` | not_looked_up | US-listed |
| BL | +2.96 | -0.24 | -0.57 | `reversed` | not_looked_up | US-listed |
| TENB | +2.95 | +2.19 | -1.32 | `reversed` | not_looked_up | US-listed |
| XMTR | +2.93 | +1.74 | -7.55 | `reversed` | not_looked_up | US-listed |
| AMD | +2.83 | +2.53 | -7.72 | `reversed` | not_looked_up | US-listed |
| AVGO | +2.82 | +2.48 | -2.09 | `reversed` | not_looked_up | US-listed |
| GRAL | +2.82 | +2.45 | +2.64 | `held` | not_looked_up | US-listed |
| PWR | +2.79 | +2.01 | -2.44 | `reversed` | not_looked_up | US-listed |
| TXN | +2.79 | +2.77 | -2.26 | `reversed` | not_looked_up | US-listed |
| IBKR | +2.77 | +2.84 | -1.05 | `reversed` | not_looked_up | US-listed |
| ADI | +2.66 | +2.62 | -1.20 | `reversed` | not_looked_up | US-listed |
| KRMN | +2.66 | +1.43 | -3.45 | `reversed` | not_looked_up | US-listed |
| MCK | -2.66 | -0.55 | -2.03 | `held` | not_looked_up | US-listed |
| UUUU | +2.66 | +1.77 | -2.57 | `reversed` | not_looked_up | US-listed |
| AGLT | +2.63 | +0.29 | -5.25 | `reversed` | not_looked_up | US-listed |
| APH | +2.62 | +2.21 | -0.89 | `reversed` | not_looked_up | US-listed |
| PLTR | +2.62 | +2.68 | -1.91 | `reversed` | not_looked_up | US-listed |
| ERO | +2.59 | — | — | `no_close` | not_looked_up | US-listed |
| DT | +2.51 | +1.04 | -0.40 | `faded` | not_looked_up | US-listed |
| BB | +2.45 | — | — | `no_close` | not_looked_up | US-listed |
| GOOGN | +2.44 | — | — | `no_close` | not_looked_up | US-listed |
| CDNS | +2.36 | +2.58 | -0.29 | `faded` | not_looked_up | US-listed |
| QCOM | +2.35 | +2.63 | +1.38 | `held` | not_looked_up | US-listed |
| AMZN | +2.33 | +1.83 | -3.85 | `reversed` | not_looked_up | US-listed |
| ATI | +2.28 | +2.04 | -3.65 | `reversed` | not_looked_up | US-listed |
| TTWO | -2.28 | -1.25 | -3.65 | `extended` | not_looked_up | US-listed |
| FIGR | +2.26 | +3.57 | -0.84 | `reversed` | sourced | US-listed |
| SHOP | +2.25 | — | — | `no_close` | not_looked_up | US-listed |
| AKAM | +2.24 | +1.79 | +0.01 | `flat` | not_looked_up | US-listed |
| GWRE | +2.22 | -0.07 | -4.43 | `reversed` | not_looked_up | US-listed |
| BFLY | +2.14 | +4.10 | -4.02 | `reversed` | not_looked_up | US-listed |
| TTD | +2.13 | +1.03 | -6.19 | `reversed` | not_looked_up | US-listed |
| SKYD | +2.11 | +0.00 | -4.37 | `reversed` | not_looked_up | US-listed |
| LFTO | +2.08 | +0.42 | -1.42 | `reversed` | sourced | US-listed |
| TSLA | +2.08 | +1.62 | -2.42 | `reversed` | not_looked_up | US-listed |
| VG | +2.08 | +1.83 | +0.75 | `faded` | not_looked_up | US-listed |
| CAT | +2.05 | +1.63 | -3.88 | `reversed` | not_looked_up | US-listed |
| LIME | +2.05 | +1.52 | +5.88 | `extended` | not_looked_up | US-listed |
| FUN | +2.03 | +2.46 | +0.25 | `faded` | not_looked_up | US-listed |
| CEG | +2.02 | +2.40 | -4.07 | `reversed` | not_looked_up | US-listed |
| HAFN | +2.02 | — | — | `no_close` | sourced | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

113 of 133 name(s) carry `not_looked_up`: the morning scanner's own table says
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

