# Exceptions — 2026-11-19

**Source:** derived read of the session's artifacts, `derived/2026-11-19/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-11-19 · 3 exception(s), 176 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| IREN | 3 | gap_brief, options_flow, reactions |
| PANW | 3 | screen, gap_brief, reactions |
| SLS | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| VCX | Fundrise Innovation Fund LLC of Limited  | -19.62 | $626M |
| RMIX | Suncrete Inc | -16.33 | $463M |
| FRMI | Fermi Inc | -16.26 | $1.3B |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| CHSN | 75.10 (sign flip) | NTRT #25 +62.35; brief #26 -12.75; pre-open #92a -12.75 |
| MODD | 20.35 (sign flip) | NTRT #25 +6.06; brief #26 -14.29 |
| ALP | 16.49 (sign flip) | NTRT #25 +7.16; brief #26 -9.33 |
| WSM | 14.28 (sign flip) | NTRT #25 -7.70; brief #26 -8.49; earnings #15 +5.79 |
| SLBT | 12.10 (sign flip) | NTRT #25 +8.08; brief #26 -4.02 |
| QUCY | 9.96 (sign flip) | NTRT #25 -3.80; brief #26 +6.16 |
| ZEO | 9.66 (sign flip) | NTRT #25 +5.62; brief #26 -4.04 |
| YIBO | 9.49 (sign flip) | NTRT #25 +4.49; brief #26 -5.00 |
| LABT | 9.21 (sign flip) | NTRT #25 -5.04; brief #26 +4.17; pre-open #92a +4.17 |
| VVV | 7.52 (sign flip) | NTRT #25 +3.33; brief #26 -4.19 |
| FGL | 6.37 (sign flip) | NTRT #25 -4.59; brief #26 +1.78 |
| NIVF | 72.32 | NTRT #25 -76.54; brief #26 -4.22; pre-open #92a -4.22 |

... and 139 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| SEAT | 96.88 | NTRT #25: Transaction Support Agreement with a majority of term-loan lenders: net debt cut ~$232M, $ | pre-open #92a |
| FCHL | 86.67 | NTRT #25: watchlist (not checked) | pre-open #92a |
| NIVF | 76.54 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CHSN | 62.35 | NTRT #25: watchlist (not checked) | pre-open #92a |
| VIVS | 62.33 | NTRT #25: watchlist (not checked) | pre-open #92a |
| GMM | 30.32 | NTRT #25: Anthropic priced its IPO at $70-78 on 18 Nov ahead of its 19 Nov Nasdaq debut, re-rating G | pre-open #92a |
| JDZG | 20.83 | NTRT #25: 6-K on 18 Nov: the offering buyer exercised warrants for 4.4M new Class A shares against ~ | pre-open #92a |
| LASE | 19.81 | NTRT #25: HC Wainwright initiated at Buy with a $2 target at 07:03 ET on 19 Nov, and a PR premiering | pre-open #92a |
| SRTM | 19.72 | NTRT #25: 1-for-9 reverse split announced 08:00 ET on 19 Nov (5,903,237 to ~655,915 shares), effecti | pre-open #92a |
| MRKR | 19.55 | NTRT #25: $16.2M CPRIT non-dilutive grant (8-K and PR on 19 Nov) to fund the Phase 2 APOLLO study of | pre-open #92a |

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

