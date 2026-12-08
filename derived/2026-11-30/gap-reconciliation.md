# Gap reconciliation — 2026-11-30 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-30-reactions.md` and `us-eod/2026-11-30.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 99 PRE_GAP name(s) tagged at the 2026-11-30 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 90% (77 of 86 names): the morning
>    file's `Close` column matches the `2026-11-27` settled closes, so the morning gap
>    resolves into the `2026-11-30` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 13 of 99 PRE_GAP name(s) have no settled row in the 2026-11-30 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3752 of 4898 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 63 | same sign, settled move larger than the morning gap |
| `held` | 16 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 5 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 2 | opposite sign, settled move at least 0.5pp |
| `no_close` | 13 | no settled row for this name in the session file |
| **total** | **99** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-30` |
| Prior session (the `Close` column) | `2026-11-27` |
| Settled session joined to | `2026-11-30` |
| Prior-session match rate | 90% (77 of 86) |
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
| SMMT | +75.92 | +60.40 | +92.00 | `extended` | not_looked_up | US-listed |
| CBIO | +45.69 | +32.39 | +45.25 | `held` | not_looked_up | US-listed |
| CADL | -43.68 | -51.97 | -60.17 | `extended` | not_looked_up | US-listed |
| AEHL | +37.21 | — | — | `no_close` | not_looked_up | US-listed |
| LIND | +23.82 | +24.13 | +24.84 | `extended` | not_looked_up | US-listed |
| SHAZ | +14.29 | +11.00 | +25.12 | `extended` | not_looked_up | US-listed |
| ARQQ | +12.31 | — | — | `no_close` | not_looked_up | US-listed |
| STX | +8.39 | +6.53 | +10.57 | `extended` | not_looked_up | US-listed |
| GILT | +8.12 | — | — | `no_close` | not_looked_up | US-listed |
| EGG | +7.93 | — | — | `no_close` | not_looked_up | US-listed |
| KNTK | -7.46 | — | -5.67 | `held` | not_looked_up | US-listed |
| WDC | +6.80 | +6.40 | +10.10 | `extended` | not_looked_up | US-listed |
| AGLT | +6.79 | +10.83 | +22.11 | `extended` | not_looked_up | US-listed |
| IPGP | +6.63 | +1.71 | +3.94 | `held` | not_looked_up | US-listed |
| AXTI | +6.57 | +4.32 | +4.37 | `held` | not_looked_up | US-listed |
| LFTO | -5.81 | -8.11 | -5.16 | `held` | not_looked_up | US-listed |
| CRSR | +5.80 | +2.28 | +3.34 | `held` | not_looked_up | US-listed |
| ZIM | -5.75 | — | — | `no_close` | not_looked_up | US-listed |
| ANT | +5.51 | +5.26 | +15.91 | `extended` | not_looked_up | US-listed |
| KOPN | +5.51 | +2.66 | +6.57 | `extended` | not_looked_up | US-listed |
| OCUL | +5.45 | +0.68 | +4.77 | `held` | not_looked_up | US-listed |
| MU | +4.83 | +4.33 | +6.72 | `extended` | not_looked_up | US-listed |
| COHR | +4.80 | +3.62 | +8.35 | `extended` | not_looked_up | US-listed |
| LITE | +4.79 | +3.92 | +7.01 | `extended` | not_looked_up | US-listed |
| ACCV | +4.68 | +0.29 | +10.33 | `extended` | not_looked_up | US-listed |
| AAOI | +4.60 | +2.88 | +2.88 | `held` | not_looked_up | US-listed |
| PENG | +4.60 | +4.60 | +6.58 | `extended` | not_looked_up | US-listed |
| AEHR | +4.59 | +2.94 | +6.31 | `extended` | not_looked_up | US-listed |
| VSAT | +4.57 | +5.50 | +14.27 | `extended` | not_looked_up | US-listed |
| SITM | +4.43 | +3.56 | +6.70 | `extended` | not_looked_up | US-listed |
| MXL | +4.39 | +4.28 | +5.22 | `extended` | not_looked_up | US-listed |
| SLS | +4.20 | +4.03 | +6.59 | `extended` | not_looked_up | US-listed |
| VOYG | +4.12 | -0.26 | -0.26 | `faded` | not_looked_up | US-listed |
| EROC | +4.10 | +3.26 | +4.94 | `extended` | not_looked_up | US-listed |
| ACMR | +3.94 | +5.74 | +5.07 | `extended` | not_looked_up | US-listed |
| BE | +3.94 | +3.19 | +18.77 | `extended` | not_looked_up | US-listed |
| TSEM | +3.94 | — | — | `no_close` | not_looked_up | US-listed |
| OUST | +3.86 | +2.76 | +4.68 | `extended` | not_looked_up | US-listed |
| CIEN | +3.68 | +4.01 | +7.47 | `extended` | not_looked_up | US-listed |
| ALAB | +3.60 | +3.29 | +6.04 | `extended` | not_looked_up | US-listed |
| TER | +3.59 | +2.60 | +6.10 | `extended` | not_looked_up | US-listed |
| CRDO | +3.57 | +2.94 | +4.15 | `extended` | not_looked_up | US-listed |
| TSLA | +3.53 | +3.80 | +3.42 | `held` | not_looked_up | US-listed |
| LRCX | +3.43 | +2.80 | +2.80 | `held` | not_looked_up | US-listed |
| GLW | +3.40 | — | +3.23 | `held` | not_looked_up | US-listed |
| MRVL | +3.32 | +3.06 | +3.13 | `held` | not_looked_up | US-listed |
| TTMI | +3.29 | +3.01 | +6.13 | `extended` | not_looked_up | US-listed |
| AMKR | +3.23 | +2.65 | +3.70 | `extended` | not_looked_up | US-listed |
| CORZ | +3.22 | +0.53 | +8.36 | `extended` | not_looked_up | US-listed |
| NVTS | +3.17 | +2.20 | +2.75 | `held` | not_looked_up | US-listed |
| FROG | +3.12 | +2.06 | +4.84 | `extended` | not_looked_up | US-listed |
| RMBS | +3.12 | +3.16 | +3.73 | `extended` | not_looked_up | US-listed |
| NEXA | +3.10 | — | — | `no_close` | not_looked_up | US-listed |
| FN | +3.07 | — | — | `no_close` | not_looked_up | US-listed |
| PDFS | +3.00 | +3.08 | +4.76 | `extended` | not_looked_up | US-listed |
| UUUU | +2.98 | +0.61 | +3.23 | `extended` | not_looked_up | US-listed |
| HUT | +2.94 | +0.69 | +7.42 | `extended` | not_looked_up | US-listed |
| KLAC | +2.91 | +2.84 | +3.62 | `extended` | not_looked_up | US-listed |
| ACLS | +2.88 | +2.82 | +3.59 | `extended` | not_looked_up | US-listed |
| SSMR | +2.86 | +1.31 | -0.08 | `faded` | not_looked_up | US-listed |
| LSCC | +2.83 | +2.80 | +10.42 | `extended` | not_looked_up | US-listed |
| SEDG | +2.81 | — | — | `no_close` | not_looked_up | US-listed |
| MPWR | +2.77 | +2.77 | +4.03 | `extended` | not_looked_up | US-listed |
| SEI | +2.73 | +2.88 | +4.88 | `extended` | not_looked_up | US-listed |
| AMSC | +2.70 | +2.61 | +4.18 | `extended` | not_looked_up | US-listed |
| MRK | -2.68 | -0.99 | +0.49 | `faded` | not_looked_up | US-listed |
| AVGO | +2.66 | +3.62 | +3.84 | `extended` | not_looked_up | US-listed |
| RGTI | +2.64 | +1.76 | +4.46 | `extended` | not_looked_up | US-listed |
| AMAT | +2.63 | +1.89 | +2.98 | `extended` | not_looked_up | US-listed |
| VSH | +2.63 | — | +4.79 | `extended` | not_looked_up | US-listed |
| EXTR | +2.60 | — | +2.52 | `held` | not_looked_up | US-listed |
| AEIS | +2.58 | — | +5.60 | `extended` | not_looked_up | US-listed |
| ENTG | +2.58 | +2.21 | +7.57 | `extended` | not_looked_up | US-listed |
| INFQ | +2.55 | — | +3.19 | `extended` | not_looked_up | US-listed |
| DELL | +2.54 | +2.71 | +3.53 | `extended` | sourced | US-listed |
| FRVO | +2.54 | +0.68 | -0.68 | `reversed` | not_looked_up | US-listed |
| UEC | +2.51 | +0.50 | +3.51 | `extended` | not_looked_up | US-listed |
| AMD | +2.50 | +2.38 | +0.78 | `faded` | not_looked_up | US-listed |
| MRNA | +2.46 | +4.55 | +6.65 | `extended` | not_looked_up | US-listed |
| ATEX | +2.45 | — | +14.71 | `extended` | not_looked_up | US-listed |
| ANET | +2.44 | +2.11 | +4.06 | `extended` | not_looked_up | US-listed |
| NET | +2.43 | +4.35 | +11.49 | `extended` | not_looked_up | US-listed |
| CLS | +2.42 | — | — | `no_close` | not_looked_up | US-listed |
| AU | -2.40 | — | — | `no_close` | not_looked_up | US-listed |
| GEV | +2.29 | +2.62 | +5.11 | `extended` | not_looked_up | US-listed |
| SNOW | +2.29 | — | +5.35 | `extended` | not_looked_up | US-listed |
| BELFA | +2.26 | +3.87 | +3.76 | `extended` | not_looked_up | US-listed |
| BFLY | +2.25 | +0.35 | +3.71 | `extended` | not_looked_up | US-listed |
| QBTS | +2.24 | +1.32 | +7.12 | `extended` | not_looked_up | US-listed |
| PLAB | +2.17 | +1.53 | +0.37 | `faded` | not_looked_up | US-listed |
| SHOP | -2.17 | — | — | `no_close` | not_looked_up | US-listed |
| VECO | +2.15 | +2.88 | +4.87 | `extended` | not_looked_up | US-listed |
| ON | +2.13 | +1.75 | +3.10 | `extended` | not_looked_up | US-listed |
| RACE | -2.07 | — | — | `no_close` | not_looked_up | US-listed |
| RKLB | +2.06 | +1.34 | +6.66 | `extended` | not_looked_up | US-listed |
| NVDA | -2.05 | -2.13 | +1.40 | `reversed` | not_looked_up | US-listed |
| ADI | +2.02 | +1.24 | +1.42 | `held` | sourced | US-listed |
| BELFB | +2.02 | +2.92 | +3.15 | `extended` | not_looked_up | US-listed |
| PSX | +2.02 | +1.11 | +1.49 | `held` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

97 of 99 name(s) carry `not_looked_up`: the morning scanner's own table says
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

