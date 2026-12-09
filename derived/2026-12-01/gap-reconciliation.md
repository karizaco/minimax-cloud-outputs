# Gap reconciliation — 2026-12-01 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-01-reactions.md` and `us-eod/2026-12-01.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 158 PRE_GAP name(s) tagged at the 2026-12-01 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 93% (124 of 134 names): the morning
>    file's `Close` column matches the `2026-11-30` settled closes, so the morning gap
>    resolves into the `2026-12-01` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 24 of 158 PRE_GAP name(s) have no settled row in the 2026-12-01 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3821 of 4898 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 86 | same sign, settled move larger than the morning gap |
| `held` | 34 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 7 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 7 | opposite sign, settled move at least 0.5pp |
| `no_close` | 24 | no settled row for this name in the session file |
| **total** | **158** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-01` |
| Prior session (the `Close` column) | `2026-11-30` |
| Settled session joined to | `2026-12-01` |
| Prior-session match rate | 93% (124 of 134) |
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
| CBRS | +21.56 | +16.01 | +17.32 | `held` | not_looked_up | US-listed |
| RBRK | -16.77 | -15.36 | -13.54 | `held` | sourced | US-listed |
| INFQ | +15.80 | +11.39 | +10.71 | `held` | not_looked_up | US-listed |
| DRUG | +15.21 | — | — | `no_close` | not_looked_up | US-listed |
| VICR | +13.16 | +11.42 | +5.92 | `faded` | not_looked_up | US-listed |
| AEHL | -11.85 | — | — | `no_close` | not_looked_up | US-listed |
| AEHR | +11.31 | +9.77 | +16.55 | `extended` | not_looked_up | US-listed |
| ASST | +10.49 | +6.39 | +4.24 | `faded` | not_looked_up | US-listed |
| BRUN | +10.28 | +7.01 | +5.37 | `held` | not_looked_up | US-listed |
| HUT | +9.41 | +7.42 | +15.21 | `extended` | not_looked_up | US-listed |
| MSTR | +9.37 | +6.93 | +7.34 | `held` | not_looked_up | US-listed |
| BE | +9.32 | +9.71 | +18.08 | `extended` | not_looked_up | US-listed |
| SBET | +9.07 | +5.62 | +6.91 | `held` | not_looked_up | US-listed |
| GLXY | +9.06 | +5.30 | +6.64 | `held` | not_looked_up | US-listed |
| ABTC | +8.93 | +19.85 | +44.67 | `extended` | not_looked_up | US-listed |
| FWDI | +8.61 | +5.56 | +4.72 | `held` | not_looked_up | US-listed |
| PURR | +8.40 | +8.01 | +7.24 | `held` | not_looked_up | US-listed |
| EROC | +7.82 | +6.57 | +17.14 | `extended` | not_looked_up | US-listed |
| FCEL | +7.78 | +6.34 | +24.04 | `extended` | not_looked_up | US-listed |
| COIN | +7.72 | +6.93 | +5.49 | `held` | not_looked_up | US-listed |
| BMNR | +7.58 | +5.35 | +5.65 | `held` | not_looked_up | US-listed |
| SECZ | +7.45 | +4.68 | +1.71 | `faded` | not_looked_up | US-listed |
| PCVX | -7.36 | -15.97 | -23.12 | `extended` | not_looked_up | US-listed |
| CRCL | +7.34 | +4.37 | +2.53 | `faded` | not_looked_up | US-listed |
| RCAT | +6.90 | +4.31 | +8.62 | `extended` | not_looked_up | US-listed |
| HOOD | +6.85 | +5.93 | +6.52 | `held` | not_looked_up | US-listed |
| WYFI | +6.77 | +5.21 | +12.63 | `extended` | not_looked_up | US-listed |
| BTDR | +6.76 | — | — | `no_close` | not_looked_up | US-listed |
| USAS | +6.76 | — | — | `no_close` | not_looked_up | US-listed |
| CIFR | +6.33 | +5.38 | +8.70 | `extended` | not_looked_up | US-listed |
| STDN | +6.32 | +1.88 | -2.84 | `reversed` | not_looked_up | US-listed |
| MARA | +6.07 | +4.51 | +6.93 | `extended` | not_looked_up | US-listed |
| ICL | +6.04 | — | — | `no_close` | not_looked_up | US-listed |
| DGXX | +6.02 | — | — | `no_close` | not_looked_up | US-listed |
| FPS | +5.82 | +4.20 | +11.63 | `extended` | not_looked_up | US-listed |
| UCTT | +5.76 | +3.14 | +4.51 | `held` | not_looked_up | US-listed |
| AGLT | +5.70 | +1.85 | +8.01 | `extended` | not_looked_up | US-listed |
| MTSI | +5.56 | +2.86 | +6.34 | `extended` | not_looked_up | US-listed |
| HYMC | +5.55 | +2.82 | +1.68 | `faded` | not_looked_up | US-listed |
| SHAZ | +5.50 | +3.05 | +20.21 | `extended` | not_looked_up | US-listed |
| CLSK | +5.49 | +4.71 | +5.69 | `held` | sourced | US-listed |
| AXTI | +5.48 | +4.69 | +5.45 | `held` | not_looked_up | US-listed |
| MXL | +5.47 | — | +4.92 | `held` | not_looked_up | US-listed |
| XXI | +5.46 | +4.99 | +5.46 | `held` | not_looked_up | US-listed |
| VECO | +5.34 | +1.60 | +2.95 | `held` | not_looked_up | US-listed |
| BLSH | +5.33 | — | — | `no_close` | not_looked_up | US-listed |
| POET | +5.17 | — | — | `no_close` | not_looked_up | US-listed |
| IREN | +5.10 | — | — | `no_close` | not_looked_up | US-listed |
| UUUU | +5.06 | +4.23 | +7.45 | `extended` | not_looked_up | US-listed |
| CORZ | +4.96 | +2.36 | +2.60 | `held` | not_looked_up | US-listed |
| SMTC | +4.91 | +3.80 | +4.77 | `held` | not_looked_up | US-listed |
| LSCC | +4.89 | +2.88 | +6.47 | `extended` | not_looked_up | US-listed |
| SITM | +4.89 | +3.20 | +5.10 | `held` | not_looked_up | US-listed |
| FORM | +4.88 | — | +1.69 | `faded` | not_looked_up | US-listed |
| TEM | +4.86 | +4.38 | +3.27 | `held` | not_looked_up | US-listed |
| LITE | +4.85 | +3.54 | +5.39 | `extended` | not_looked_up | US-listed |
| KEN | +4.78 | — | — | `no_close` | not_looked_up | US-listed |
| APLD | +4.77 | +4.32 | +10.16 | `extended` | not_looked_up | US-listed |
| TWST | +4.68 | +2.92 | -1.29 | `reversed` | not_looked_up | US-listed |
| IESC | +4.58 | +2.98 | +6.80 | `extended` | not_looked_up | US-listed |
| TTMI | +4.58 | +3.25 | +9.01 | `extended` | not_looked_up | US-listed |
| ONTO | +4.51 | +4.01 | +4.38 | `held` | not_looked_up | US-listed |
| COHR | +4.44 | +2.97 | +9.56 | `extended` | not_looked_up | US-listed |
| CPRT | -4.38 | -4.95 | -5.38 | `extended` | sourced | US-listed |
| MRVL | +4.36 | +3.17 | +6.07 | `extended` | sourced | US-listed |
| NBIS | +4.36 | — | — | `no_close` | not_looked_up | US-listed |
| ACMR | +4.34 | +0.31 | +3.53 | `held` | not_looked_up | US-listed |
| WULF | +4.28 | — | +7.05 | `extended` | not_looked_up | US-listed |
| CTRI | +4.27 | +1.38 | +2.76 | `held` | not_looked_up | US-listed |
| FN | +4.27 | — | — | `no_close` | not_looked_up | US-listed |
| ACCV | +4.25 | +0.52 | +2.95 | `held` | not_looked_up | US-listed |
| QBTS | +4.19 | +1.97 | +8.37 | `extended` | not_looked_up | US-listed |
| AU | +4.16 | — | — | `no_close` | not_looked_up | US-listed |
| MP | +4.15 | +2.86 | +5.74 | `extended` | not_looked_up | US-listed |
| CRDO | +4.12 | +2.33 | -2.82 | `reversed` | sourced | US-listed |
| NVDA | +4.08 | +2.88 | +2.69 | `held` | not_looked_up | US-listed |
| AYA | +4.07 | — | — | `no_close` | not_looked_up | US-listed |
| XE | +4.05 | — | +8.79 | `extended` | not_looked_up | US-listed |
| OUST | +4.03 | +2.98 | +11.85 | `extended` | not_looked_up | US-listed |
| LUNR | +4.01 | +0.64 | +4.20 | `held` | not_looked_up | US-listed |
| CIEN | +3.98 | +2.24 | +7.13 | `extended` | not_looked_up | US-listed |
| FLEX | +3.96 | — | — | `no_close` | not_looked_up | US-listed |
| OKLO | +3.93 | +1.25 | +6.51 | `extended` | not_looked_up | US-listed |
| RDW | +3.86 | +1.99 | +4.90 | `extended` | not_looked_up | US-listed |
| ALAB | +3.75 | +2.83 | +3.19 | `held` | not_looked_up | US-listed |
| STX | +3.73 | +3.32 | +5.34 | `extended` | not_looked_up | US-listed |
| PENG | +3.72 | +3.96 | +7.20 | `extended` | not_looked_up | US-listed |
| RIOT | +3.72 | +2.97 | +5.63 | `extended` | not_looked_up | US-listed |
| GLW | +3.70 | +2.85 | +8.84 | `extended` | not_looked_up | US-listed |
| RGTI | +3.70 | +3.03 | +11.34 | `extended` | not_looked_up | US-listed |
| AEIS | +3.69 | +2.70 | +6.59 | `extended` | not_looked_up | US-listed |
| TER | +3.65 | +1.77 | +5.11 | `extended` | not_looked_up | US-listed |
| MKSI | +3.63 | +2.57 | +6.00 | `extended` | not_looked_up | US-listed |
| KLIC | +3.52 | — | — | `no_close` | not_looked_up | US-listed |
| DOCN | +3.49 | +2.57 | +8.79 | `extended` | not_looked_up | US-listed |
| POWL | +3.48 | +3.16 | +10.87 | `extended` | not_looked_up | US-listed |
| RMBS | +3.48 | +2.98 | +3.93 | `extended` | not_looked_up | US-listed |
| VIAV | +3.48 | +1.77 | +7.46 | `extended` | not_looked_up | US-listed |
| NVMI | +3.44 | — | — | `no_close` | not_looked_up | US-listed |
| AMPX | +3.42 | +2.42 | +11.40 | `extended` | not_looked_up | US-listed |
| AMAT | +3.40 | +2.41 | +4.22 | `extended` | not_looked_up | US-listed |
| SANM | +3.40 | +2.77 | +9.44 | `extended` | not_looked_up | US-listed |
| NVT | +3.37 | — | — | `no_close` | not_looked_up | US-listed |
| VRT | +3.36 | +3.31 | +8.16 | `extended` | not_looked_up | US-listed |
| WOLF | +3.36 | +2.85 | +13.11 | `extended` | not_looked_up | US-listed |
| AEM | +3.34 | — | — | `no_close` | not_looked_up | US-listed |
| LRCX | +3.33 | +2.17 | +4.54 | `extended` | not_looked_up | US-listed |
| CLS | +3.31 | — | — | `no_close` | not_looked_up | US-listed |
| AAON | +3.28 | +1.51 | +2.88 | `held` | not_looked_up | US-listed |
| WDC | +3.26 | +3.27 | +4.85 | `extended` | not_looked_up | US-listed |
| DELL | +3.24 | +1.71 | +7.53 | `extended` | sourced | US-listed |
| KLAC | +3.22 | +2.74 | +4.59 | `extended` | not_looked_up | US-listed |
| P | +3.18 | +1.79 | +5.28 | `extended` | not_looked_up | US-listed |
| QUBT | +3.16 | +2.96 | +5.13 | `extended` | not_looked_up | US-listed |
| AMD | +3.14 | +2.67 | +8.39 | `extended` | not_looked_up | US-listed |
| ANET | +3.09 | +2.96 | +7.47 | `extended` | not_looked_up | US-listed |
| RAPP | +3.07 | -0.11 | +1.73 | `held` | not_looked_up | US-listed |
| COMP | +3.04 | +0.85 | +5.60 | `extended` | not_looked_up | US-listed |
| ZBIO | +3.00 | +1.06 | -0.83 | `reversed` | not_looked_up | US-listed |
| ENTG | +2.99 | +1.71 | +6.08 | `extended` | not_looked_up | US-listed |
| AMSC | +2.97 | +2.38 | +5.85 | `extended` | not_looked_up | US-listed |
| PL | +2.89 | +0.94 | +2.72 | `held` | not_looked_up | US-listed |
| NEO | +2.88 | +5.02 | +5.45 | `extended` | not_looked_up | US-listed |
| SMMT | -2.86 | -2.06 | +15.04 | `reversed` | not_looked_up | US-listed |
| NEM | +2.85 | +1.33 | +0.57 | `faded` | not_looked_up | US-listed |
| GEV | +2.84 | +1.79 | +3.55 | `extended` | not_looked_up | US-listed |
| AVGO | +2.78 | +2.68 | +5.43 | `extended` | not_looked_up | US-listed |
| IONQ | +2.78 | +2.74 | +6.21 | `extended` | not_looked_up | US-listed |
| ETN | +2.73 | +2.27 | +6.36 | `extended` | not_looked_up | US-listed |
| SDGR | +2.73 | +0.50 | +4.96 | `extended` | not_looked_up | US-listed |
| DIOD | +2.67 | +3.25 | +8.49 | `extended` | not_looked_up | US-listed |
| NET | -2.64 | — | +0.51 | `reversed` | not_looked_up | US-listed |
| PWR | +2.64 | +2.69 | +9.46 | `extended` | not_looked_up | US-listed |
| HPE | +2.62 | — | +4.64 | `extended` | not_looked_up | US-listed |
| INIO | +2.55 | — | — | `no_close` | not_looked_up | US-listed |
| QNT | +2.54 | +2.00 | +6.12 | `extended` | not_looked_up | US-listed |
| MU | +2.51 | +2.48 | +5.95 | `extended` | not_looked_up | US-listed |
| MPWR | +2.50 | +1.29 | +8.36 | `extended` | not_looked_up | US-listed |
| BFLY | +2.49 | — | +4.41 | `extended` | not_looked_up | US-listed |
| CRWV | +2.48 | +0.88 | +6.40 | `extended` | not_looked_up | US-listed |
| INTC | +2.47 | +1.39 | +5.64 | `extended` | not_looked_up | US-listed |
| ASTS | +2.46 | +0.84 | +3.36 | `extended` | not_looked_up | US-listed |
| VSAT | +2.41 | +1.54 | +3.86 | `extended` | not_looked_up | US-listed |
| CAT | +2.40 | +2.01 | +3.22 | `extended` | not_looked_up | US-listed |
| BELFA | +2.39 | +3.11 | +5.49 | `extended` | not_looked_up | US-listed |
| TRMD | +2.37 | — | — | `no_close` | not_looked_up | US-listed |
| BETA | +2.32 | +1.05 | +3.04 | `extended` | not_looked_up | US-listed |
| RKLB | +2.28 | +1.40 | +7.22 | `extended` | not_looked_up | US-listed |
| SCCO | +2.23 | +1.58 | +2.06 | `held` | not_looked_up | US-listed |
| APH | +2.22 | +2.13 | +5.79 | `extended` | not_looked_up | US-listed |
| LFTO | -2.18 | -6.05 | -3.31 | `extended` | not_looked_up | US-listed |
| JBL | +2.09 | +2.32 | +5.25 | `extended` | not_looked_up | US-listed |
| EFXT | +2.06 | — | — | `no_close` | not_looked_up | US-listed |
| ORCL | +2.04 | +0.91 | -1.09 | `reversed` | not_looked_up | US-listed |
| LMT | -2.03 | -0.11 | -1.71 | `held` | not_looked_up | US-listed |
| WGS | +2.02 | — | +3.69 | `extended` | not_looked_up | US-listed |
| WWB | -2.01 | — | — | `no_close` | not_looked_up | US-listed |
| CEG | +2.00 | +1.79 | +5.71 | `extended` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

152 of 158 name(s) carry `not_looked_up`: the morning scanner's own table says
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

