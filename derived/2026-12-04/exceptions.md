# Exceptions — 2026-12-04

**Source:** derived read of the session's artifacts, `derived/2026-12-04/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-12-04 · 5 exception(s), 199 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| IONQ | 4 | screen, gap_brief, options_flow, reactions |
| LAES | 4 | screen, gap_brief, options_flow, reactions |
| ARQQ | 3 | screen, gap_brief, reactions |
| PATH | 3 | gap_brief, options_flow, reactions |
| QNT | 3 | screen, gap_brief, reactions |
| RGTI | 3 | screen, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ATRC | Atricure Inc | +23.91 | $3.4B |
| CTY | City Therapeutics Inc | +23.65 | $1.2B |
| IEP | Icahn Enterprises L P | -18.36 | $1.7B |
| ASPE | Aspen Neuroscience Inc | +15.82 | $439M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-04-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| ALVO | +17.26 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| BETR | 15.62 (sign flip) | NTRT #25 -9.67; brief #26 -9.67; pre-open #92a +5.95 |
| PAGS | 6.13 (sign flip) | NTRT #25 +3.06; brief #26 +3.06; earnings #15 -3.07 |
| OMH | 5.36 (sign flip) | brief #26 +2.21; pre-open #92a -3.15 |
| IZM | 48.42 | NTRT #25 +56.69; brief #26 +22.23; pre-open #92a +8.27 |
| SXTC | 25.34 | NTRT #25 +68.06; brief #26 +70.21; pre-open #92a +44.87 |
| AKAN | 25.00 | NTRT #25 -39.61; brief #26 -44.48; pre-open #92a -19.48 |
| MIRA | 19.56 | NTRT #25 +52.94; brief #26 +55.14; pre-open #92a +35.58 |
| OFAL | 8.90 | NTRT #25 +23.56; brief #26 +28.29; pre-open #92a +32.46 |
| RACC | 7.91 | NTRT #25 +15.31; brief #26 +14.53; pre-open #92a +22.44 |
| AUID | 7.78 | NTRT #25 -7.25; brief #26 -7.93; pre-open #92a -15.03 |
| LICN | 7.48 | NTRT #25 -19.16; brief #26 -17.76; pre-open #92a -11.68 |
| FOFO | 7.02 | NTRT #25 +11.84; brief #26 +4.82; pre-open #92a +4.82 |

... and 63 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| POLA | 105.85 | NTRT #25: watchlist (not checked) | pre-open #92a |
| SXTC | 70.21 | NTRT #25: watchlist (not checked) | pre-open #92a |
| RETO | 58.15 | NTRT #25: watchlist (not checked) | pre-open #92a |
| IZM | 56.69 | NTRT #25: watchlist (not checked) | pre-open #92a |
| AKAN | 44.48 | NTRT #25: watchlist (not checked) | pre-open #92a |
| LOOP | 28.92 | NTRT #25: not published (not checked) | pre-open #92a |
| CCTG | 26.32 | NTRT #25: not published (not checked) | pre-open #92a |
| RACC | 22.44 | NTRT #25: not published (not checked) | pre-open #92a |
| SRTM | 21.55 | NTRT #25: not published (not checked) | pre-open #92a |
| BFLR | 21.35 | NTRT #25: not published (not checked) | pre-open #92a |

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

