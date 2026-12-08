# Gap reconciliation — 2026-12-03 pre-market vs the settled close

**Source:** derived join over `earnings/2026-12-03-reactions.md` and `us-eod/2026-12-03.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 170 PRE_GAP name(s) tagged at the 2026-12-03 pre-market fire · read-only

> **Read this before the table.**
> 
> 1. **These labels describe the session path, not a trade.** `held`, `faded`,
>    `reversed`, `extended` and `flat` say what the price did between the morning
>    quote and the settled close. This artifact states no direction and no size.
> 2. **The two sides share one base.** `Pre-mkt %` is the extended-hours move
>    against the prior session's close; `Settled chg %` is the 16:00 ET close
>    against that same close. They are directly comparable — the subtraction a
>    reader would otherwise do across three files is done here.
> 3. **Session resolution is verified** at 97% (140 of 144 names): the morning
>    file's `Close` column matches the `2026-12-02` settled closes, so the morning gap
>    resolves into the `2026-12-03` session.
> 4. **Deviations and degraded paths.**
>    - 4 duplicate ticker key(s) on the settled side; the first row wins.
>    - 27 of 170 PRE_GAP name(s) have no settled row in the 2026-12-03 session file and are labelled `no_close` rather than dropped.
>    - The settled file publishes an `open` for 3877 of 4869 rows, so `Open gap %` is blank wherever the session file has no open.

## Outcome counts

| Outcome | Names | What the label means |
|---|---|---|
| `extended` | 44 | same sign, settled move larger than the morning gap |
| `held` | 33 | same sign, settled move kept at least 50% of the gap's magnitude |
| `faded` | 33 | same sign but under that share, or an opposite sign under 0.5pp |
| `reversed` | 32 | opposite sign, settled move at least 0.5pp |
| `flat` | 1 | settled move under 0.25pp |
| `no_close` | 27 | no settled row for this name in the session file |
| **total** | **170** | |

The counts are a distribution of session paths, not a scorecard. A high `faded`
count means opening moves were given back that day; it does not mean the morning
scan was wrong, and a `reversed` row is not a failure of the routine that found
it. What a reader should **not** conclude from this table is anything about
tradeability: the artifact knows the open and the close, and nothing about the
path between them or whether either price was reachable.

## Session resolution

| Field | Value |
|---|---|
| Fire date | `2026-12-03` |
| Prior session (the `Close` column) | `2026-12-02` |
| Settled session joined to | `2026-12-03` |
| Prior-session match rate | 97% (140 of 144) |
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
| LAES | +44.19 | — | — | `no_close` | not_looked_up | US-listed |
| ARQQ | +43.12 | — | — | `no_close` | not_looked_up | US-listed |
| BBW | -25.30 | -24.28 | -33.89 | `extended` | sourced | US-listed |
| BLBD | -23.32 | -22.68 | -24.22 | `extended` | sourced | US-listed |
| VSXY | -20.83 | -18.68 | -28.26 | `extended` | sourced | US-listed |
| AI | -19.78 | -18.87 | -34.46 | `extended` | sourced | US-listed |
| ASST | -19.13 | -12.91 | -19.88 | `extended` | not_looked_up | US-listed |
| MSTR | -18.66 | -12.80 | -15.49 | `held` | not_looked_up | US-listed |
| GLXY | -16.96 | -10.93 | -5.30 | `faded` | not_looked_up | US-listed |
| NTSK | +15.25 | — | +30.76 | `extended` | sourced | US-listed |
| COIN | -15.09 | -9.39 | -9.92 | `held` | not_looked_up | US-listed |
| CRCL | -14.45 | -8.04 | -9.47 | `held` | not_looked_up | US-listed |
| FWDI | -13.62 | -5.18 | -2.73 | `faded` | not_looked_up | US-listed |
| PURR | -13.47 | -5.36 | -6.36 | `faded` | not_looked_up | US-listed |
| XXI | -13.04 | -10.09 | -14.45 | `extended` | not_looked_up | US-listed |
| SBET | -13.03 | -8.33 | -6.71 | `held` | not_looked_up | US-listed |
| QNT | +13.00 | +9.62 | +27.64 | `extended` | not_looked_up | US-listed |
| BTDR | -12.70 | — | — | `no_close` | not_looked_up | US-listed |
| BMNR | -12.32 | -6.70 | -6.13 | `faded` | not_looked_up | US-listed |
| RMBS | +12.09 | +9.73 | +7.36 | `held` | not_looked_up | US-listed |
| NET | +11.37 | +11.55 | +13.28 | `extended` | not_looked_up | US-listed |
| QBTS | +11.19 | +5.92 | +13.43 | `extended` | not_looked_up | US-listed |
| PANW | +10.85 | +10.33 | +14.16 | `extended` | not_looked_up | US-listed |
| MARA | -10.64 | -7.98 | -8.92 | `held` | not_looked_up | US-listed |
| HOOD | -10.49 | -6.48 | -2.94 | `faded` | not_looked_up | US-listed |
| CLSK | -10.33 | -7.40 | -3.44 | `faded` | not_looked_up | US-listed |
| BLSH | -10.30 | — | — | `no_close` | not_looked_up | US-listed |
| LSCC | +9.91 | +13.86 | +18.13 | `extended` | not_looked_up | US-listed |
| CRM | -8.92 | -10.26 | -4.79 | `held` | sourced | US-listed |
| CRWD | +8.82 | +8.98 | +13.50 | `extended` | not_looked_up | US-listed |
| ABTC | -8.77 | -8.01 | -15.51 | `extended` | not_looked_up | US-listed |
| IONQ | +8.57 | +7.37 | +20.36 | `extended` | not_looked_up | US-listed |
| USAS | +8.52 | — | — | `no_close` | not_looked_up | US-listed |
| ZS | +8.44 | +9.21 | +14.31 | `extended` | not_looked_up | US-listed |
| RGTI | +8.30 | +5.31 | +16.12 | `extended` | not_looked_up | US-listed |
| DJT | -8.23 | -7.68 | -7.57 | `held` | not_looked_up | US-listed |
| FIGR | -7.96 | -5.46 | -5.24 | `held` | not_looked_up | US-listed |
| OKTA | +7.92 | +9.18 | +10.41 | `extended` | sourced | US-listed |
| AEO | -7.90 | -7.24 | -2.67 | `faded` | sourced | US-listed |
| STRD | -7.86 | — | — | `no_close` | not_looked_up | US-listed |
| DGXX | -7.79 | — | — | `no_close` | not_looked_up | US-listed |
| CSIQ | -7.71 | — | — | `no_close` | sourced | US-listed |
| FTNT | +7.54 | +7.58 | +11.37 | `extended` | not_looked_up | US-listed |
| SGHC | +7.50 | — | — | `no_close` | not_looked_up | US-listed |
| S | +7.41 | +6.05 | +3.75 | `held` | sourced | US-listed |
| ADTN | +7.00 | +4.47 | +13.42 | `extended` | not_looked_up | US-listed |
| CIFR | -6.88 | -2.56 | +4.97 | `reversed` | not_looked_up | US-listed |
| SECZ | -6.77 | -4.37 | -8.87 | `extended` | not_looked_up | US-listed |
| FFIV | +6.72 | +7.33 | +18.15 | `extended` | not_looked_up | US-listed |
| WYFI | -6.67 | -0.82 | +14.77 | `reversed` | not_looked_up | US-listed |
| FSLY | +6.50 | +4.53 | +8.65 | `extended` | not_looked_up | US-listed |
| HRL | -6.43 | -9.52 | -11.60 | `extended` | sourced | US-listed |
| XRPN | -6.42 | -2.57 | +2.70 | `reversed` | not_looked_up | US-listed |
| CBIO | -6.34 | -12.05 | -12.12 | `extended` | not_looked_up | US-listed |
| FROG | +6.29 | +3.69 | +2.06 | `faded` | not_looked_up | US-listed |
| SAIL | +6.26 | +6.30 | +17.65 | `extended` | not_looked_up | US-listed |
| TENB | +6.21 | +2.53 | +12.19 | `extended` | not_looked_up | US-listed |
| SATS | -6.20 | — | — | `no_close` | not_looked_up | US-listed |
| BTGO | -6.18 | -4.45 | -5.80 | `held` | not_looked_up | US-listed |
| CSHR | -6.18 | -8.87 | -16.94 | `extended` | not_looked_up | US-listed |
| IBM | +6.05 | +4.91 | +8.75 | `extended` | not_looked_up | US-listed |
| MRVI | -6.00 | +0.00 | +0.00 | `flat` | not_looked_up | US-listed |
| RPD | +5.96 | +4.20 | +2.89 | `faded` | not_looked_up | US-listed |
| RIOT | -5.84 | -2.22 | -1.45 | `faded` | not_looked_up | US-listed |
| HUT | -5.83 | -1.25 | -5.50 | `held` | not_looked_up | US-listed |
| SHAZ | -5.83 | -0.52 | -1.55 | `faded` | not_looked_up | US-listed |
| ENLT | +5.77 | — | — | `no_close` | not_looked_up | US-listed |
| INFQ | +5.56 | +5.34 | +10.02 | `extended` | not_looked_up | US-listed |
| HYMC | +5.36 | +5.47 | +5.12 | `held` | not_looked_up | US-listed |
| QUBT | +5.23 | +4.14 | +11.89 | `extended` | not_looked_up | US-listed |
| RBRK | +5.22 | +4.41 | +16.37 | `extended` | sourced | US-listed |
| IREN | -5.16 | — | — | `no_close` | not_looked_up | US-listed |
| BULL | -5.09 | -3.70 | -4.63 | `held` | not_looked_up | US-listed |
| ARVN | +5.02 | -0.26 | +3.83 | `held` | not_looked_up | US-listed |
| URGN | +4.87 | — | — | `no_close` | not_looked_up | US-listed |
| LYCA | -4.79 | -1.93 | +13.62 | `reversed` | sourced | US-listed |
| CTAS | -4.76 | -3.44 | -2.37 | `faded` | not_looked_up | US-listed |
| NVDA | -4.32 | -3.63 | -0.73 | `faded` | not_looked_up | US-listed |
| UNF | -4.24 | -3.84 | -7.08 | `extended` | not_looked_up | US-listed |
| WGS | -4.21 | -0.75 | -0.45 | `faded` | not_looked_up | US-listed |
| SNOW | +4.10 | +2.68 | -5.02 | `reversed` | sourced | US-listed |
| NG | +3.98 | — | — | `no_close` | not_looked_up | US-listed |
| ABSI | -3.79 | -0.28 | -1.49 | `faded` | not_looked_up | US-listed |
| IBKR | -3.78 | -0.98 | +0.70 | `reversed` | not_looked_up | US-listed |
| BB | +3.65 | — | — | `no_close` | not_looked_up | US-listed |
| AEM | +3.58 | — | — | `no_close` | not_looked_up | US-listed |
| CSCO | +3.56 | +4.93 | +7.59 | `extended` | not_looked_up | US-listed |
| NEM | +3.50 | +3.79 | +2.31 | `held` | not_looked_up | US-listed |
| SEZL | -3.44 | -1.61 | +0.97 | `reversed` | not_looked_up | US-listed |
| BAC | -3.42 | -2.70 | -2.08 | `held` | not_looked_up | US-listed |
| AGLT | -3.38 | +0.83 | +4.03 | `reversed` | not_looked_up | US-listed |
| ELE | +3.35 | — | — | `no_close` | not_looked_up | US-listed |
| NSIT | -3.35 | -0.19 | +3.38 | `reversed` | not_looked_up | US-listed |
| FTRE | -3.33 | -0.81 | -1.40 | `faded` | not_looked_up | US-listed |
| C | -3.27 | -2.43 | -1.34 | `faded` | not_looked_up | US-listed |
| AXTI | -3.20 | +1.22 | +7.51 | `reversed` | not_looked_up | US-listed |
| RY | -3.13 | — | — | `no_close` | sourced | US-listed |
| ON | -3.10 | +0.39 | +2.57 | `reversed` | not_looked_up | US-listed |
| CAMT | -2.99 | — | — | `no_close` | not_looked_up | US-listed |
| PNC | -2.99 | -2.73 | -2.37 | `held` | not_looked_up | US-listed |
| EMR | -2.97 | -0.24 | +1.01 | `reversed` | not_looked_up | US-listed |
| NOW | -2.93 | -3.31 | -2.48 | `held` | not_looked_up | US-listed |
| USAR | -2.88 | +0.98 | -1.72 | `held` | not_looked_up | US-listed |
| APP | -2.87 | -1.73 | -5.11 | `extended` | not_looked_up | US-listed |
| SHOP | -2.85 | — | — | `no_close` | not_looked_up | US-listed |
| STX | -2.84 | -0.38 | +0.74 | `reversed` | not_looked_up | US-listed |
| TSEM | -2.83 | — | — | `no_close` | not_looked_up | US-listed |
| DOCU | -2.82 | -2.31 | -5.40 | `extended` | sourced | US-listed |
| SDGR | -2.81 | -1.04 | -11.49 | `extended` | not_looked_up | US-listed |
| BX | -2.80 | -2.12 | +1.22 | `reversed` | not_looked_up | US-listed |
| CBRS | -2.79 | -0.16 | +4.66 | `reversed` | not_looked_up | US-listed |
| BEAM | -2.77 | -1.37 | +2.63 | `reversed` | not_looked_up | US-listed |
| DASH | -2.76 | -2.11 | -0.68 | `faded` | not_looked_up | US-listed |
| ICE | -2.74 | -2.11 | -1.78 | `held` | not_looked_up | US-listed |
| JPM | -2.73 | -2.34 | -1.29 | `faded` | not_looked_up | US-listed |
| KKR | -2.71 | -2.34 | +0.62 | `reversed` | not_looked_up | US-listed |
| ADBE | -2.67 | -3.14 | -2.24 | `held` | not_looked_up | US-listed |
| LFTO | -2.67 | -1.15 | -3.55 | `extended` | not_looked_up | US-listed |
| RNG | -2.61 | -2.07 | -1.22 | `faded` | not_looked_up | US-listed |
| ORCL | -2.60 | -1.40 | +0.47 | `faded` | not_looked_up | US-listed |
| WOLF | -2.58 | +1.59 | +3.61 | `reversed` | not_looked_up | US-listed |
| BLK | -2.57 | -2.14 | -0.86 | `faded` | not_looked_up | US-listed |
| MS | -2.53 | -1.83 | -0.63 | `faded` | not_looked_up | US-listed |
| META | -2.52 | -1.53 | -2.91 | `extended` | not_looked_up | US-listed |
| NU | -2.52 | — | — | `no_close` | not_looked_up | US-listed |
| ANT | +2.50 | +4.47 | +8.23 | `extended` | not_looked_up | US-listed |
| SCHW | -2.49 | -2.39 | -1.99 | `held` | not_looked_up | US-listed |
| GS | -2.47 | -1.82 | -0.51 | `faded` | not_looked_up | US-listed |
| SKE | +2.44 | — | — | `no_close` | not_looked_up | US-listed |
| TXG | -2.40 | +0.05 | -3.91 | `extended` | not_looked_up | US-listed |
| RACE | -2.39 | — | — | `no_close` | not_looked_up | US-listed |
| VSH | -2.39 | +1.74 | +3.08 | `reversed` | not_looked_up | US-listed |
| AMZN | -2.38 | -1.68 | -1.41 | `held` | not_looked_up | US-listed |
| AVEX | -2.38 | +0.75 | +4.69 | `reversed` | not_looked_up | US-listed |
| ADI | -2.36 | +0.17 | +4.01 | `reversed` | not_looked_up | US-listed |
| COF | -2.36 | -2.24 | -1.86 | `held` | not_looked_up | US-listed |
| MBX | -2.36 | +0.86 | -5.30 | `extended` | not_looked_up | US-listed |
| MSFT | -2.36 | — | -1.97 | `held` | not_looked_up | US-listed |
| NTLA | -2.35 | -1.04 | +0.17 | `faded` | not_looked_up | US-listed |
| AXP | -2.34 | -2.18 | -2.31 | `held` | not_looked_up | US-listed |
| CRDO | -2.34 | +0.71 | +0.53 | `reversed` | sourced | US-listed |
| V | -2.33 | -2.10 | -0.65 | `faded` | not_looked_up | US-listed |
| CDNS | -2.31 | — | -0.29 | `faded` | not_looked_up | US-listed |
| UCTT | -2.31 | +1.54 | +3.62 | `reversed` | not_looked_up | US-listed |
| INIO | -2.28 | — | — | `no_close` | not_looked_up | US-listed |
| SPGI | -2.27 | -1.84 | -1.52 | `held` | not_looked_up | US-listed |
| BAM | -2.26 | — | — | `no_close` | not_looked_up | US-listed |
| MRVL | -2.26 | +1.49 | +4.94 | `reversed` | sourced | US-listed |
| INTC | -2.25 | +0.68 | +4.23 | `reversed` | not_looked_up | US-listed |
| BNY | -2.24 | -1.60 | -1.60 | `held` | not_looked_up | US-listed |
| KLAR | -2.24 | — | — | `no_close` | not_looked_up | US-listed |
| WMB | +2.24 | +2.68 | +2.10 | `held` | not_looked_up | US-listed |
| VKTX | -2.22 | -0.69 | -0.40 | `faded` | not_looked_up | US-listed |
| PLTR | -2.20 | -0.05 | -1.09 | `faded` | not_looked_up | US-listed |
| ACMR | -2.19 | +1.20 | +1.79 | `reversed` | not_looked_up | US-listed |
| PAYC | -2.18 | -2.19 | +0.73 | `reversed` | not_looked_up | US-listed |
| GOOG | -2.17 | -0.59 | -0.28 | `faded` | not_looked_up | US-listed |
| ALAB | -2.16 | +1.11 | +4.82 | `reversed` | not_looked_up | US-listed |
| CDNA | -2.16 | -1.39 | -2.64 | `extended` | not_looked_up | US-listed |
| BKNG | -2.15 | -2.38 | -2.31 | `held` | not_looked_up | US-listed |
| RCUS | +2.15 | +0.05 | +0.55 | `faded` | not_looked_up | US-listed |
| MA | -2.11 | -1.89 | -0.95 | `faded` | not_looked_up | US-listed |
| PTRN | -2.11 | -1.60 | -1.85 | `held` | not_looked_up | US-listed |
| MSCI | -2.07 | -2.17 | -1.77 | `held` | not_looked_up | US-listed |
| TER | -2.07 | +1.37 | +5.77 | `reversed` | not_looked_up | US-listed |
| TMUS | -2.05 | -3.17 | -2.82 | `extended` | not_looked_up | US-listed |
| SMMT | -2.04 | -1.41 | +2.27 | `reversed` | not_looked_up | US-listed |
| GOOGL | -2.01 | -0.58 | +0.03 | `faded` | not_looked_up | US-listed |
| KLAC | -2.01 | +0.75 | +4.97 | `reversed` | not_looked_up | US-listed |
| AMPX | -2.00 | +1.00 | +2.33 | `reversed` | not_looked_up | US-listed |

`Open gap %` is the official 09:30 open against the prior close, taken from the
settled file's own `gap_pct` where it publishes one. It sits between the two
other columns in time, and where it differs sharply from `Pre-mkt %` the move
happened between the morning quote and the opening auction.

### Catalyst coverage

152 of 170 name(s) carry `not_looked_up`: the morning scanner's own table says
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

