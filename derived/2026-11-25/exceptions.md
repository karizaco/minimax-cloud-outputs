# Exceptions — 2026-11-25

**Source:** derived read of the session's artifacts, `derived/2026-11-25/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-11-25 · 1 exception(s), 265 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| DE | 3 | gap_brief, reminders, reactions |
| NVDA | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| AGLT | Agility Robotics Inc | +20.19 | $1.5B |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| BOXL | 16.98 (sign flip) | NTRT #25 -8.21; brief #26 +8.77 |
| SLMT | 14.21 (sign flip) | NTRT #25 +6.57; brief #26 -7.64 |
| ALLR | 13.36 (sign flip) | NTRT #25 -6.76; brief #26 +6.60 |
| MODD | 10.31 (sign flip) | NTRT #25 +3.64; brief #26 -6.67 |
| BMEA | 9.80 (sign flip) | NTRT #25 -6.91; brief #26 +2.89; pre-open #92a +2.89 |
| AIMD | 9.15 (sign flip) | NTRT #25 +3.16; brief #26 -5.99 |
| MIRA | 9.08 (sign flip) | NTRT #25 -3.84; brief #26 +5.24 |
| MNDR | 8.37 (sign flip) | NTRT #25 -4.40; brief #26 +3.97; pre-open #92a +3.97 |
| TRNR | 7.90 (sign flip) | NTRT #25 -4.19; brief #26 +3.71 |
| KDK | 6.44 (sign flip) | NTRT #25 +4.59; brief #26 -1.85 |
| OCUL | 5.55 (sign flip) | brief #26 -3.17; earnings #15 +2.38 |
| NRSN | 75.00 | NTRT #25 +181.82; brief #26 +239.15; pre-open #92a +256.82 |

... and 87 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| NRSN | 256.82 | NTRT #25: watchlist (not checked) | pre-open #92a |
| NIVF | 55.88 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CHSN | 53.30 | NTRT #25: watchlist (not checked) | pre-open #92a |
| RAYA | 51.52 | NTRT #25: watchlist (not checked) | pre-open #92a |
| BDMD | 24.54 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CDT | 20.61 | NTRT #25: watchlist (not checked) | pre-open #92a |
| PBK | 20.37 | NTRT #25: watchlist (not checked) | pre-open #92a |
| WETO | 19.77 | NTRT #25: watchlist (not checked) | pre-open #92a |
| EVRL | 18.40 | NTRT #25: watchlist (not checked) | pre-open #92a |
| JAGX | 17.56 | NTRT #25: watchlist (not checked) | pre-open #92a |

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

