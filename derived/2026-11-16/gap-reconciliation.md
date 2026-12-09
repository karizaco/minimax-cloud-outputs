# Gap reconciliation — 2026-11-16 pre-market vs the settled close

**Source:** derived join over `earnings/2026-11-16-reactions.md` and `us-eod/2026-11-16.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 165 PRE_GAP name(s) tagged at the 2026-11-16 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 99% (146 of 147 names): the morning
>    file's `Close` column matches the `2026-11-13` settled closes, so the morning gap
>    resolves into the `2026-11-16` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 18 of 165 PRE_GAP name(s) have no settled row in the 2026-11-16 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3806 of 4890 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 99 | same sign, settled move larger than the morning gap |
| `held` | 36 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 9 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 3 | opposite sign, settled move at least 0.5pp |
| `no_close` | 18 | no settled row for this name in the session file |
| **total** | **165** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-11-16` |
| Prior session (the `Close` column) | `2026-11-13` |
| Settled session joined to | `2026-11-16` |
| Prior-session match rate | 99% (146 of 147) |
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
| LXEO | +37.28 | +23.69 | +12.54 | `faded` | not_looked_up | US-listed |
| TU | +26.96 | — | — | `no_close` | not_looked_up | US-listed |
| SMMT | -13.00 | -10.39 | -16.47 | `extended` | not_looked_up | US-listed |
| DRTS | +11.14 | — | — | `no_close` | not_looked_up | US-listed |
| BNC | -11.11 | -9.66 | -14.49 | `extended` | not_looked_up | US-listed |
| POET | -9.75 | — | — | `no_close` | sourced | US-listed |
| PURR | -9.54 | -6.90 | -4.48 | `faded` | not_looked_up | US-listed |
| ASST | -9.41 | -8.85 | -11.94 | `extended` | not_looked_up | US-listed |
| FWDI | -9.31 | -8.91 | -13.66 | `extended` | not_looked_up | US-listed |
| BRUN | -8.68 | -7.05 | -13.92 | `extended` | sourced | US-listed |
| MSTR | -8.39 | -7.08 | -7.71 | `held` | not_looked_up | US-listed |
| GLXY | -8.21 | -6.95 | -8.62 | `extended` | not_looked_up | US-listed |
| CRCL | -8.17 | -7.30 | -7.30 | `held` | not_looked_up | US-listed |
| ACRS | -7.92 | — | -8.04 | `held` | not_looked_up | US-listed |
| BMNR | -7.74 | -6.55 | -7.23 | `held` | sourced | US-listed |
| VICR | -7.51 | -7.67 | -7.92 | `extended` | not_looked_up | US-listed |
| SBET | -7.49 | -6.77 | -5.53 | `held` | not_looked_up | US-listed |
| COIN | -7.48 | -6.50 | -6.11 | `held` | not_looked_up | US-listed |
| AXTI | -7.31 | -7.72 | -8.08 | `extended` | not_looked_up | US-listed |
| MXL | -7.23 | -7.92 | -6.83 | `held` | not_looked_up | US-listed |
| SITM | -7.09 | -6.64 | -5.24 | `held` | not_looked_up | US-listed |
| MARA | -7.01 | -6.29 | -5.01 | `held` | sourced | US-listed |
| WOLF | -6.97 | -6.97 | -8.74 | `extended` | not_looked_up | US-listed |
| ABTC | -6.90 | -6.90 | -7.10 | `held` | not_looked_up | US-listed |
| PENG | -6.88 | -7.07 | -6.63 | `held` | not_looked_up | US-listed |
| OPTX | -6.78 | -16.38 | -15.54 | `extended` | sourced | US-listed |
| NBIS | -6.76 | — | — | `no_close` | sourced | US-listed |
| BTDR | -6.70 | — | — | `no_close` | sourced | US-listed |
| AAOI | -6.67 | -6.29 | -9.48 | `extended` | not_looked_up | US-listed |
| COHU | -6.65 | -7.09 | -7.98 | `extended` | not_looked_up | US-listed |
| CIFR | -6.63 | -6.12 | -4.67 | `held` | not_looked_up | US-listed |
| UCTT | -6.58 | -7.59 | -7.51 | `extended` | not_looked_up | US-listed |
| WULF | -6.50 | -5.55 | -5.86 | `held` | not_looked_up | US-listed |
| LITE | -6.47 | -7.14 | -8.48 | `extended` | not_looked_up | US-listed |
| COHR | -6.41 | -7.70 | -6.78 | `extended` | not_looked_up | US-listed |
| MTSI | -6.40 | -4.96 | -5.04 | `held` | not_looked_up | US-listed |
| MAZE | +6.32 | +1.25 | -1.25 | `reversed` | sourced | US-listed |
| FORM | -6.26 | -7.40 | -7.30 | `extended` | not_looked_up | US-listed |
| HUT | -6.26 | -6.18 | -7.54 | `extended` | not_looked_up | US-listed |
| XXI | -6.26 | -6.56 | -7.37 | `extended` | sourced | US-listed |
| NUAI | -6.25 | -4.38 | -2.81 | `faded` | sourced | US-listed |
| AEHR | -6.23 | -7.39 | -10.53 | `extended` | not_looked_up | US-listed |
| ICHR | -6.22 | -6.83 | -5.79 | `held` | not_looked_up | US-listed |
| RIOT | -6.22 | -5.02 | -2.63 | `faded` | not_looked_up | US-listed |
| ONTO | -6.19 | -6.63 | -3.29 | `held` | sourced | US-listed |
| ACMR | -6.15 | -7.30 | -8.24 | `extended` | not_looked_up | US-listed |
| SNDK | -6.07 | -6.50 | -8.58 | `extended` | not_looked_up | US-listed |
| IREN | -6.05 | — | — | `no_close` | not_looked_up | US-listed |
| CLSK | -6.02 | -5.71 | -5.26 | `held` | not_looked_up | US-listed |
| CRWV | -6.00 | -6.83 | -6.12 | `held` | sourced | US-listed |
| USAR | -6.00 | -6.19 | -12.62 | `extended` | sourced | US-listed |
| HOOD | -5.94 | -5.00 | -7.45 | `extended` | not_looked_up | US-listed |
| MRVL | -5.94 | -5.68 | -7.27 | `extended` | not_looked_up | US-listed |
| APLD | -5.93 | -6.07 | -8.70 | `extended` | not_looked_up | US-listed |
| KLIC | -5.89 | — | — | `no_close` | not_looked_up | US-listed |
| ALAB | -5.86 | -6.22 | -8.79 | `extended` | not_looked_up | US-listed |
| STX | -5.83 | -5.74 | -5.55 | `held` | not_looked_up | US-listed |
| CRDO | -5.82 | -6.77 | -8.21 | `extended` | not_looked_up | US-listed |
| SMTC | -5.75 | -7.85 | -8.12 | `extended` | not_looked_up | US-listed |
| BXDC | +5.69 | +3.23 | +0.36 | `faded` | sourced | US-listed |
| AUGO | -5.68 | -4.05 | -7.67 | `extended` | not_looked_up | US-listed |
| CORZ | -5.65 | -5.37 | -6.47 | `extended` | not_looked_up | US-listed |
| SGML | -5.63 | — | — | `no_close` | sourced | US-listed |
| MU | -5.56 | -5.55 | -7.62 | `extended` | not_looked_up | US-listed |
| WYFI | -5.51 | -6.79 | -9.12 | `extended` | sourced | US-listed |
| FPS | -5.47 | -6.15 | -6.96 | `extended` | sourced | US-listed |
| FN | -5.42 | — | — | `no_close` | not_looked_up | US-listed |
| VIAV | -5.40 | -5.96 | -6.48 | `extended` | not_looked_up | US-listed |
| BE | -5.38 | -8.02 | -7.66 | `extended` | not_looked_up | US-listed |
| NVTS | -5.36 | -6.35 | -11.96 | `extended` | not_looked_up | US-listed |
| WDC | -5.30 | -5.07 | -5.00 | `held` | not_looked_up | US-listed |
| AMKR | -5.29 | -5.46 | -5.71 | `extended` | not_looked_up | US-listed |
| BW | -5.28 | -5.50 | -4.72 | `held` | sourced | US-listed |
| SANM | -5.25 | -4.74 | -2.84 | `held` | sourced | US-listed |
| CRMD | +5.23 | +8.37 | +3.43 | `held` | sourced | US-listed |
| VRT | -5.23 | -4.95 | -6.63 | `extended` | not_looked_up | US-listed |
| AMD | -5.21 | -5.73 | -5.58 | `extended` | not_looked_up | US-listed |
| LGN | -5.18 | -5.54 | -2.34 | `faded` | sourced | US-listed |
| INTC | -5.15 | -5.00 | -7.07 | `extended` | not_looked_up | US-listed |
| VSH | -5.15 | -5.82 | -4.62 | `held` | not_looked_up | US-listed |
| FLNC | -5.13 | -5.98 | -8.33 | `extended` | not_looked_up | US-listed |
| FIGR | -5.11 | -3.41 | +0.56 | `reversed` | sourced | US-listed |
| PDFS | -5.08 | -6.79 | -4.95 | `held` | not_looked_up | US-listed |
| CLS | -5.05 | — | — | `no_close` | not_looked_up | US-listed |
| HPE | -5.05 | -5.59 | -3.56 | `held` | not_looked_up | US-listed |
| ONDS | -5.04 | — | -8.72 | `extended` | sourced | US-listed |
| ENTG | -5.01 | -4.68 | -5.02 | `held` | not_looked_up | US-listed |
| TER | -4.84 | -5.13 | -7.09 | `extended` | not_looked_up | US-listed |
| AMAT | -4.83 | -5.91 | -5.45 | `extended` | sourced | US-listed |
| CIEN | -4.83 | -5.56 | -8.20 | `extended` | not_looked_up | US-listed |
| LRCX | -4.82 | -5.13 | -6.68 | `extended` | not_looked_up | US-listed |
| BELFA | -4.75 | -4.63 | -8.14 | `extended` | not_looked_up | US-listed |
| SECZ | -4.70 | -4.27 | -9.04 | `extended` | sourced | US-listed |
| RMBS | -4.66 | -5.40 | -5.22 | `extended` | not_looked_up | US-listed |
| BELFB | -4.65 | -3.77 | -7.67 | `extended` | not_looked_up | US-listed |
| DIOD | -4.64 | -5.26 | -4.47 | `held` | not_looked_up | US-listed |
| AEIS | -4.63 | -4.23 | -4.55 | `held` | not_looked_up | US-listed |
| ALM | -4.62 | — | — | `no_close` | sourced | US-listed |
| CAMT | -4.53 | — | — | `no_close` | not_looked_up | US-listed |
| DELL | -4.51 | -4.27 | -6.88 | `extended` | not_looked_up | US-listed |
| ALGM | -4.50 | -4.91 | -6.70 | `extended` | not_looked_up | US-listed |
| GLW | -4.45 | -4.82 | -6.92 | `extended` | not_looked_up | US-listed |
| EPC | +4.44 | +0.29 | +4.18 | `held` | sourced | US-listed |
| TEM | -4.37 | -3.56 | -9.55 | `extended` | not_looked_up | US-listed |
| PWR | -4.32 | -0.68 | -2.67 | `held` | not_looked_up | US-listed |
| FLYW | -4.31 | -0.18 | -0.45 | `faded` | not_looked_up | US-listed |
| CBRS | -4.25 | -5.24 | -7.08 | `extended` | sourced | US-listed |
| LASR | -4.24 | -5.31 | -8.31 | `extended` | not_looked_up | US-listed |
| STRL | -4.24 | -4.99 | -5.92 | `extended` | not_looked_up | US-listed |
| AMSC | -4.23 | -5.35 | -5.55 | `extended` | not_looked_up | US-listed |
| KKR | -4.13 | -1.38 | -2.57 | `held` | sourced | US-listed |
| ACAD | -4.01 | +0.48 | -0.43 | `faded` | not_looked_up | US-listed |
| FLEX | -4.00 | — | — | `no_close` | not_looked_up | US-listed |
| VECO | -3.99 | -4.74 | -4.76 | `extended` | not_looked_up | US-listed |
| OUST | -3.97 | -5.64 | -6.72 | `extended` | not_looked_up | US-listed |
| ANET | -3.90 | -4.31 | -5.22 | `extended` | not_looked_up | US-listed |
| ASTS | -3.90 | -3.04 | -12.33 | `extended` | sourced | US-listed |
| LSCC | -3.85 | -6.05 | -3.74 | `held` | not_looked_up | US-listed |
| GEV | -3.74 | -2.38 | -4.91 | `extended` | not_looked_up | US-listed |
| INIO | -3.71 | — | — | `no_close` | not_looked_up | US-listed |
| Q | -3.68 | -4.90 | -2.79 | `held` | not_looked_up | US-listed |
| TSEM | -3.54 | — | — | `no_close` | not_looked_up | US-listed |
| AVGO | -3.49 | -4.12 | -3.92 | `extended` | not_looked_up | US-listed |
| RDW | -3.49 | -3.56 | -8.86 | `extended` | not_looked_up | US-listed |
| CRSR | -3.48 | — | -4.50 | `extended` | not_looked_up | US-listed |
| MP | -3.48 | -3.20 | -6.82 | `extended` | not_looked_up | US-listed |
| ORCL | -3.45 | -2.07 | -5.02 | `extended` | not_looked_up | US-listed |
| VSAT | -3.43 | -3.81 | -5.64 | `extended` | not_looked_up | US-listed |
| CDLR | -3.31 | — | — | `no_close` | not_looked_up | US-listed |
| DOCN | -3.27 | -6.58 | -8.60 | `extended` | not_looked_up | US-listed |
| MPWR | -3.27 | -5.10 | -5.54 | `extended` | not_looked_up | US-listed |
| ETN | -3.25 | -3.37 | -4.56 | `extended` | not_looked_up | US-listed |
| RGTI | -3.22 | -4.26 | -5.82 | `extended` | sourced | US-listed |
| ALNT | -3.19 | -4.29 | -1.47 | `faded` | not_looked_up | US-listed |
| IONQ | -3.15 | — | -8.25 | `extended` | not_looked_up | US-listed |
| APH | -3.14 | -3.04 | -3.59 | `extended` | not_looked_up | US-listed |
| FSLY | -3.13 | -3.13 | -4.57 | `extended` | not_looked_up | US-listed |
| QNT | -3.08 | -4.01 | -10.31 | `extended` | not_looked_up | US-listed |
| PI | -2.98 | -2.91 | -3.03 | `held` | not_looked_up | US-listed |
| RKLB | -2.94 | -2.97 | -6.76 | `extended` | sourced | US-listed |
| AMPX | -2.90 | -4.98 | -10.16 | `extended` | sourced | US-listed |
| NVDA | -2.87 | -2.39 | -4.17 | `extended` | not_looked_up | US-listed |
| QUBT | -2.85 | -3.20 | -5.58 | `extended` | sourced | US-listed |
| VERA | -2.81 | -0.46 | -4.02 | `extended` | not_looked_up | US-listed |
| FCX | -2.80 | -3.81 | -6.83 | `extended` | not_looked_up | US-listed |
| ACCV | -2.79 | -2.86 | -12.93 | `extended` | sourced | US-listed |
| POWI | -2.78 | -4.50 | -4.17 | `extended` | not_looked_up | US-listed |
| AADX | -2.74 | — | -18.79 | `extended` | sourced | US-listed |
| NET | -2.72 | -2.45 | -3.99 | `extended` | not_looked_up | US-listed |
| BFLY | -2.63 | — | -6.00 | `extended` | not_looked_up | US-listed |
| IBKR | -2.56 | -1.97 | -4.11 | `extended` | not_looked_up | US-listed |
| NMAX | -2.51 | — | -7.83 | `extended` | sourced | US-listed |
| ABSI | -2.49 | — | -11.54 | `extended` | sourced | US-listed |
| CAT | -2.45 | -2.03 | -4.96 | `extended` | not_looked_up | US-listed |
| JOBY | -2.36 | -3.45 | -7.19 | `extended` | not_looked_up | US-listed |
| CECO | -2.30 | — | — | `no_close` | not_looked_up | US-listed |
| IOND | -2.22 | +0.27 | +3.69 | `reversed` | not_looked_up | US-listed |
| CB | +2.20 | — | — | `no_close` | not_looked_up | US-listed |
| HYMC | -2.20 | -3.15 | -3.77 | `extended` | not_looked_up | US-listed |
| SNOW | -2.18 | -2.06 | -3.57 | `extended` | not_looked_up | US-listed |
| ADI | -2.16 | -2.69 | -3.72 | `extended` | not_looked_up | US-listed |
| BULL | -2.12 | -2.70 | -5.41 | `extended` | not_looked_up | US-listed |
| MOD | -2.11 | -2.50 | -3.76 | `extended` | not_looked_up | US-listed |
| DAVE | -2.09 | -1.55 | -1.41 | `held` | not_looked_up | US-listed |
| CLF | -2.06 | -2.05 | -4.42 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

127 of 165 name(s) carry `not_looked_up`: the morning scanner's own table says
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

