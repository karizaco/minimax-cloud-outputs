# Exceptions — 2026-11-30

**Source:** derived read of the session's artifacts, `derived/2026-11-30/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-11-30 · 10 exception(s), 184 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

Every scheduled slot either published or declined with a marker, and every artifact
describes its own status one way. 0 published artifact(s) declared degraded sources.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| ANT | 3 | screen, options_flow, reactions |
| NVDA | 3 | screen, options_flow, reactions |
| SNDK | 3 | screen, gap_brief, options_flow |
| SPCX | 3 | screen, options_flow, reactions |
| TSLA | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| SHAZ | SharonAI Holdings Inc - Class A | +25.12 | $774M |
| RCAT | Red Cat Holdings Inc | +23.40 | $354M |
| CTY | City Therapeutics Inc | +19.55 | $1.0B |
| BRUN | Boost Run Inc | +18.89 | $340M |
| BE | Bloom Energy Corp - Class A | +18.77 | $57.0B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-11-30-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| SMMT | +75.92 |
| CBIO | +45.69 |
| CADL | -43.68 |
| AEHL | +37.21 |
| LIND | +23.82 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| QNME | 55.72 (sign flip) | NTRT #25 -25.69; brief #26 +30.03; pre-open #92a +27.53 |
| VEEE | 20.66 (sign flip) | NTRT #25 +7.37; brief #26 -13.29 |
| DFLI | 11.61 (sign flip) | NTRT #25 -3.87; brief #26 +7.74 |
| AVAT | 11.29 (sign flip) | NTRT #25 -6.35; brief #26 +4.94 |
| FBGL | 10.78 (sign flip) | NTRT #25 +3.59; brief #26 -7.19 |
| RIME | 8.99 (sign flip) | NTRT #25 -3.48; brief #26 +5.51 |
| AZI | 8.32 (sign flip) | NTRT #25 -4.81; brief #26 +3.51 |
| VNTG | 7.45 (sign flip) | NTRT #25 -3.05; brief #26 +4.40 |
| KYNB | 6.95 (sign flip) | NTRT #25 +3.02; brief #26 -3.93 |
| DWTX | 6.90 (sign flip) | NTRT #25 -3.46; brief #26 +3.44 |
| CRMT | 6.53 (sign flip) | NTRT #25 -3.44; brief #26 +3.09; pre-open #92a +3.09 |
| QCLS | 6.16 (sign flip) | NTRT #25 +3.15; brief #26 -3.01 |

... and 94 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| SMMT | 75.92 | NTRT #25: HARMONi-3 squamous cohort: ivonescimab+chemo cut progression or death risk 30% vs pembroli | earnings #15 |
| ZYN | 59.05 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CADL | 49.83 | NTRT #25: FDA Type B minutes say Candel's proposed aglatimagene BLA is insufficient to support filin | earnings #15 |
| CBIO | 45.69 | NTRT #25: PD-1xVEGF sympathy bid on Summit's HARMONi-3 win - CR-001 is the same class; no Crescent r | earnings #15, pre-open #92a |
| MNDR | 36.72 | NTRT #25: watchlist (not checked) | pre-open #92a |
| LAES | 36.13 | NTRT #25: Euronext Paris approved a secondary listing from Dec 2; Friday's semiconductor rebound plu | pre-open #92a |
| POM | 31.09 | NTRT #25: watchlist (not checked) | pre-open #92a |
| FCHL | 29.47 | NTRT #25: not published (not checked) | pre-open #92a |
| GLXG | 24.64 | NTRT #25: not published (not checked) | pre-open #92a |
| LIND | 24.13 | NTRT #25: Definitive agreement to be acquired by Advance (Conde Nast owner) for $41.00 a share in ca | earnings #15 |

**What this means.** The routines pull at different minutes, so some spread is the tape
moving, not an error. What a reader should take from it: the same name will appear with
different numbers in different files, and the file with the later pull is the fresher one.
A sign flip is worth checking, because it usually means one routine measured from the
wrong reference close.

## Method and caveats

| Rule | Threshold |
|---|---|
| gap conflict | at least two routines priced the name, one moved >= 3%; spread >= max(1.5 pp, 15% of the move), or opposite signs both beyond 1% |
| unexplained settled move | `us-eod` absolute change >= 15%, cap >= $300M, ADV >= $2M, no catalyst in any routine |
| not looked up | `earnings/<date>-reactions.md` catalyst cell says no lookup, absolute pre-market move >= 15% |
| confirmed | `confirmation.csv` n_families >= 3 |
| fleet | `_fleetview.fleet_status`: the schedule in `scripts/build_run_ledger.py`, the skip markers, the run records |

