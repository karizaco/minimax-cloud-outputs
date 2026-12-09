# Gap reconciliation — 2026-11-24 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-24-reactions.md` and `us-eod/2026-11-24.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 159 PRE_GAP name(s) tagged at the 2026-11-24 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 94% (133 of 142 names): the morning
>    file's `Close` column matches the `2026-11-23` settled closes, so the morning gap
>    resolves into the `2026-11-24` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 17 of 159 PRE_GAP name(s) have no settled row in the 2026-11-24 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3707 of 4878 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 121 | same sign, settled move larger than the morning gap |
| `held` | 9 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 5 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 6 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 17 | no settled row for this name in the session file |
| **total** | **159** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-24` |
| Prior session (the `Close` column) | `2026-11-23` |
| Settled session joined to | `2026-11-24` |
| Prior-session match rate | 94% (133 of 142) |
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
| SHOE | -23.47 | -26.71 | -17.34 | `held` | not_looked_up | US-listed |
| DKS | +17.50 | — | +14.44 | `held` | sourced | US-listed |
| FLNC | +16.84 | +18.03 | +6.32 | `faded` | sourced | US-listed |
| INSM | +14.59 | +14.35 | +14.08 | `held` | not_looked_up | US-listed |
| MWH | -13.35 | — | -5.38 | `faded` | not_looked_up | US-listed |
| EMBC | +13.14 | +19.76 | +38.56 | `extended` | sourced | US-listed |
| ANF | +11.93 | +13.18 | +19.73 | `extended` | sourced | US-listed |
| SMTC | -11.84 | -12.04 | -17.00 | `extended` | sourced | US-listed |
| HPE | -11.22 | — | -16.53 | `extended` | sourced | US-listed |
| ADI | -9.44 | -13.41 | -17.37 | `extended` | sourced | US-listed |
| KSS | +8.73 | — | +19.29 | `extended` | sourced | US-listed |
| CHRN | +8.34 | -4.00 | -1.00 | `reversed` | not_looked_up | US-listed |
| DLTR | +7.48 | +7.84 | +10.71 | `extended` | sourced | US-listed |
| NEXA | -7.34 | — | — | `no_close` | not_looked_up | US-listed |
| FORM | -6.77 | -5.04 | -10.08 | `extended` | not_looked_up | US-listed |
| ACMR | -6.63 | -4.65 | -10.34 | `extended` | not_looked_up | US-listed |
| AMTM | +6.54 | +14.11 | +20.27 | `extended` | sourced | US-listed |
| VICR | -6.36 | -4.86 | -10.56 | `extended` | not_looked_up | US-listed |
| BURL | +6.31 | +4.34 | +4.05 | `held` | sourced | US-listed |
| MXL | -6.24 | -6.28 | -16.26 | `extended` | not_looked_up | US-listed |
| BBY | +6.19 | +2.26 | +2.15 | `faded` | sourced | US-listed |
| ALGM | -6.14 | — | -7.85 | `extended` | not_looked_up | US-listed |
| MU | -5.92 | -5.41 | -11.15 | `extended` | not_looked_up | US-listed |
| BTDR | -5.90 | — | — | `no_close` | not_looked_up | US-listed |
| INTC | -5.90 | -3.99 | -8.11 | `extended` | not_looked_up | US-listed |
| DELL | -5.89 | -7.41 | -9.68 | `extended` | sourced | US-listed |
| AXTI | -5.60 | -5.18 | -17.15 | `extended` | not_looked_up | US-listed |
| GRRR | -5.53 | — | — | `no_close` | sourced | US-listed |
| AMKR | -5.49 | -3.73 | -8.65 | `extended` | not_looked_up | US-listed |
| RMBS | -5.46 | -4.29 | -10.25 | `extended` | not_looked_up | US-listed |
| AEHR | -5.44 | — | -12.68 | `extended` | not_looked_up | US-listed |
| KYMR | +5.41 | — | +15.63 | `extended` | not_looked_up | US-listed |
| TER | -5.36 | -4.50 | -9.04 | `extended` | not_looked_up | US-listed |
| ONTO | -5.23 | -4.71 | -9.16 | `extended` | not_looked_up | US-listed |
| NVTS | -5.18 | — | -11.32 | `extended` | not_looked_up | US-listed |
| ICHR | -5.09 | — | -17.28 | `extended` | not_looked_up | US-listed |
| TECK | -5.05 | — | — | `no_close` | not_looked_up | US-listed |
| WOLF | -5.03 | -4.83 | -11.83 | `extended` | not_looked_up | US-listed |
| OUST | -5.02 | -3.76 | -10.25 | `extended` | not_looked_up | US-listed |
| MKSI | -4.98 | — | -6.87 | `extended` | not_looked_up | US-listed |
| SITM | -4.98 | -4.90 | -12.97 | `extended` | not_looked_up | US-listed |
| P | -4.96 | -3.82 | -8.62 | `extended` | sourced | US-listed |
| VSH | -4.96 | -3.71 | -9.95 | `extended` | not_looked_up | US-listed |
| BE | -4.94 | -3.27 | -6.96 | `extended` | not_looked_up | US-listed |
| FN | -4.93 | — | — | `no_close` | not_looked_up | US-listed |
| DIOD | -4.92 | -6.58 | -12.17 | `extended` | not_looked_up | US-listed |
| LITE | -4.83 | -3.33 | -10.45 | `extended` | not_looked_up | US-listed |
| WDC | -4.81 | -3.46 | -7.16 | `extended` | not_looked_up | US-listed |
| SANM | -4.80 | — | -10.14 | `extended` | not_looked_up | US-listed |
| UCTT | -4.80 | -3.64 | -10.76 | `extended` | not_looked_up | US-listed |
| CRDO | -4.79 | -4.65 | -12.90 | `extended` | not_looked_up | US-listed |
| VIAV | -4.79 | -3.54 | -9.20 | `extended` | not_looked_up | US-listed |
| PENG | -4.73 | -4.90 | -11.29 | `extended` | not_looked_up | US-listed |
| ENTG | -4.65 | -4.15 | -18.51 | `extended` | not_looked_up | US-listed |
| COHU | -4.64 | -2.14 | -9.50 | `extended` | not_looked_up | US-listed |
| VRT | -4.64 | -3.92 | -6.49 | `extended` | not_looked_up | US-listed |
| ALAB | -4.61 | -4.64 | -13.73 | `extended` | not_looked_up | US-listed |
| CRWV | -4.57 | -3.39 | -11.90 | `extended` | not_looked_up | US-listed |
| MRVL | -4.57 | -3.46 | -8.91 | `extended` | not_looked_up | US-listed |
| NVDA | -4.57 | -3.63 | -7.33 | `extended` | sourced | US-listed |
| LRCX | -4.45 | -3.67 | -6.20 | `extended` | not_looked_up | US-listed |
| ANT | -4.44 | -4.79 | -7.18 | `extended` | not_looked_up | US-listed |
| SCCO | -4.41 | -4.61 | -7.12 | `extended` | not_looked_up | US-listed |
| TTMI | -4.39 | — | -12.79 | `extended` | not_looked_up | US-listed |
| AVEX | -4.35 | -1.57 | -5.71 | `extended` | not_looked_up | US-listed |
| APLD | -4.34 | -3.04 | -11.58 | `extended` | not_looked_up | US-listed |
| MTSI | -4.31 | -4.80 | -14.48 | `extended` | not_looked_up | US-listed |
| KLIC | -4.26 | — | — | `no_close` | sourced | US-listed |
| IREN | -4.23 | — | — | `no_close` | not_looked_up | US-listed |
| WULF | -4.22 | -3.02 | -8.52 | `extended` | not_looked_up | US-listed |
| LSCC | -4.21 | -4.42 | -11.58 | `extended` | not_looked_up | US-listed |
| SYM | -4.20 | -3.00 | +6.21 | `reversed` | sourced | US-listed |
| TXN | -4.18 | -4.77 | -10.75 | `extended` | not_looked_up | US-listed |
| CLSK | -4.16 | -3.44 | -7.23 | `extended` | sourced | US-listed |
| VECO | -4.14 | -2.77 | -2.98 | `held` | not_looked_up | US-listed |
| DOCN | -4.09 | -3.22 | -4.51 | `extended` | not_looked_up | US-listed |
| KLAC | -4.08 | -4.46 | -8.36 | `extended` | not_looked_up | US-listed |
| CAMT | -4.03 | — | — | `no_close` | not_looked_up | US-listed |
| AEIS | -4.00 | -2.80 | -6.96 | `extended` | not_looked_up | US-listed |
| AMAT | -4.00 | -3.58 | -6.66 | `extended` | not_looked_up | US-listed |
| HBM | -4.00 | — | — | `no_close` | not_looked_up | US-listed |
| BELFA | -3.98 | -3.28 | -5.15 | `extended` | not_looked_up | US-listed |
| TSEM | -3.97 | — | — | `no_close` | not_looked_up | US-listed |
| CORZ | -3.96 | -2.99 | -9.38 | `extended` | not_looked_up | US-listed |
| HUT | -3.95 | -2.38 | -6.07 | `extended` | not_looked_up | US-listed |
| MCHP | -3.95 | -4.92 | -7.94 | `extended` | not_looked_up | US-listed |
| MARA | -3.92 | -1.97 | -3.10 | `held` | not_looked_up | US-listed |
| SMCI | -3.91 | -3.14 | -7.42 | `extended` | not_looked_up | US-listed |
| NVMI | -3.87 | — | — | `no_close` | not_looked_up | US-listed |
| STX | -3.85 | -3.60 | -6.83 | `extended` | not_looked_up | US-listed |
| GLW | -3.84 | -3.23 | -5.82 | `extended` | not_looked_up | US-listed |
| ACLS | -3.77 | -3.02 | -9.65 | `extended` | not_looked_up | US-listed |
| COHR | -3.77 | — | -8.02 | `extended` | not_looked_up | US-listed |
| ON | -3.77 | -4.69 | -7.94 | `extended` | not_looked_up | US-listed |
| BSP | -3.74 | — | — | `no_close` | sourced | US-listed |
| AMD | -3.70 | -6.26 | -8.84 | `extended` | not_looked_up | US-listed |
| PLPC | -3.69 | -3.55 | -6.05 | `extended` | not_looked_up | US-listed |
| CIEN | -3.68 | -3.14 | -9.60 | `extended` | not_looked_up | US-listed |
| GFS | -3.67 | -3.67 | -5.96 | `extended` | not_looked_up | US-listed |
| AMSC | -3.66 | -3.24 | -4.60 | `extended` | not_looked_up | US-listed |
| FPS | -3.65 | -2.02 | -8.28 | `extended` | not_looked_up | US-listed |
| STRL | -3.62 | -2.98 | -7.82 | `extended` | not_looked_up | US-listed |
| QBTS | -3.57 | -3.97 | -7.66 | `extended` | not_looked_up | US-listed |
| ANET | -3.54 | -2.69 | -5.28 | `extended` | not_looked_up | US-listed |
| CGNX | -3.51 | -2.21 | -3.67 | `held` | not_looked_up | US-listed |
| NVT | -3.49 | — | — | `no_close` | not_looked_up | US-listed |
| INOD | -3.45 | -2.83 | -0.68 | `faded` | not_looked_up | US-listed |
| ADEA | -3.41 | -3.55 | -4.12 | `extended` | not_looked_up | US-listed |
| RGTI | -3.40 | -4.01 | -6.56 | `extended` | not_looked_up | US-listed |
| CIFR | -3.39 | -2.26 | -11.29 | `extended` | not_looked_up | US-listed |
| NBIS | -3.38 | — | — | `no_close` | not_looked_up | US-listed |
| MTRN | -3.35 | — | -8.20 | `extended` | not_looked_up | US-listed |
| FLEX | -3.30 | — | — | `no_close` | not_looked_up | US-listed |
| PURR | -3.26 | -3.75 | -6.48 | `extended` | not_looked_up | US-listed |
| Q | -3.24 | -2.79 | -4.70 | `extended` | not_looked_up | US-listed |
| CBRS | -3.21 | -3.15 | -9.85 | `extended` | not_looked_up | US-listed |
| BELFB | -3.19 | — | -7.51 | `extended` | not_looked_up | US-listed |
| AGX | -3.15 | -4.23 | -8.29 | `extended` | not_looked_up | US-listed |
| AVGO | -3.14 | -4.05 | -3.00 | `held` | not_looked_up | US-listed |
| POWL | -3.07 | — | -5.80 | `extended` | not_looked_up | US-listed |
| ECG | -2.98 | — | -4.64 | `extended` | not_looked_up | US-listed |
| PI | -2.96 | -2.52 | +1.13 | `reversed` | not_looked_up | US-listed |
| MPWR | -2.94 | -3.97 | -10.49 | `extended` | not_looked_up | US-listed |
| ALM | -2.93 | — | — | `no_close` | not_looked_up | US-listed |
| PLAB | -2.91 | -3.17 | -5.74 | `extended` | not_looked_up | US-listed |
| CRS | -2.90 | — | -7.25 | `extended` | not_looked_up | US-listed |
| ORCL | -2.89 | -2.11 | -3.87 | `extended` | not_looked_up | US-listed |
| SEI | -2.89 | -2.14 | -7.65 | `extended` | not_looked_up | US-listed |
| IESC | -2.88 | -2.11 | -2.87 | `held` | sourced | US-listed |
| LGN | -2.88 | -3.37 | -7.76 | `extended` | not_looked_up | US-listed |
| IONQ | -2.87 | -3.00 | -3.47 | `extended` | not_looked_up | US-listed |
| FIX | -2.81 | -2.67 | -5.09 | `extended` | not_looked_up | US-listed |
| PDFS | -2.80 | -5.01 | -7.05 | `extended` | not_looked_up | US-listed |
| GLXY | -2.79 | -3.98 | -7.97 | `extended` | not_looked_up | US-listed |
| USAR | -2.79 | -1.85 | -5.23 | `extended` | not_looked_up | US-listed |
| APH | -2.78 | -1.78 | -4.48 | `extended` | not_looked_up | US-listed |
| ABSI | -2.71 | — | +6.13 | `reversed` | not_looked_up | US-listed |
| MDT | -2.70 | -3.37 | -4.37 | `extended` | sourced | US-listed |
| KEYS | -2.58 | -3.11 | -5.66 | `extended` | sourced | US-listed |
| NOW | -2.53 | -2.18 | +0.21 | `faded` | not_looked_up | US-listed |
| AMBQ | -2.47 | -4.47 | -10.18 | `extended` | not_looked_up | US-listed |
| QCOM | -2.35 | -2.90 | -0.24 | `flat` | not_looked_up | US-listed |
| FIGR | -2.33 | -2.56 | -5.24 | `extended` | not_looked_up | US-listed |
| XE | -2.32 | -3.18 | -11.94 | `extended` | not_looked_up | US-listed |
| MOD | -2.31 | -2.77 | -4.58 | `extended` | not_looked_up | US-listed |
| SHOP | -2.30 | — | — | `no_close` | not_looked_up | US-listed |
| RKLB | -2.28 | -2.64 | -6.63 | `extended` | not_looked_up | US-listed |
| GEV | -2.27 | -2.50 | -4.76 | `extended` | not_looked_up | US-listed |
| MYRG | -2.21 | — | -4.99 | `extended` | not_looked_up | US-listed |
| ETN | -2.18 | -2.38 | -4.79 | `extended` | not_looked_up | US-listed |
| FTAI | -2.18 | -2.02 | -3.85 | `extended` | not_looked_up | US-listed |
| NRG | -2.17 | -2.02 | -6.96 | `extended` | not_looked_up | US-listed |
| BMNR | -2.15 | -2.57 | -8.05 | `extended` | not_looked_up | US-listed |
| HWM | -2.13 | -0.60 | -2.95 | `extended` | not_looked_up | US-listed |
| MNR | +2.13 | +2.20 | +3.98 | `extended` | not_looked_up | US-listed |
| PWR | -2.13 | — | -2.94 | `extended` | not_looked_up | US-listed |
| PLTR | -2.11 | — | +1.63 | `reversed` | not_looked_up | US-listed |
| CRM | -2.04 | — | +4.10 | `reversed` | not_looked_up | US-listed |
| FSLY | -2.03 | -2.64 | -3.99 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

136 of 159 name(s) carry `not_looked_up`: the morning scanner's own table says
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

