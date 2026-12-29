# Exceptions — 2026-11-17

**Source:** derived read of the session's artifacts, `derived/2026-11-17/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-11-17 · 0 exception(s), 201 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| RCAT | 3 | gap_brief, options_flow, reactions |
| SLS | 3 | gap_brief, options_flow, reactions |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| YFOR | 50.26 (sign flip) | NTRT #25 -35.97; brief #26 +14.29; pre-open #92a +12.99 |
| AMSS | 16.98 (sign flip) | NTRT #25 -6.12; brief #26 +10.86 |
| YAAS | 16.50 (sign flip) | NTRT #25 +5.08; brief #26 -11.42 |
| GIPR | 14.82 (sign flip) | NTRT #25 +9.74; brief #26 -5.08; pre-open #92a -5.08 |
| BQ | 14.39 (sign flip) | NTRT #25 -6.37; brief #26 +8.02 |
| PWCM | 13.90 (sign flip) | NTRT #25 +8.42; brief #26 -5.48 |
| TRAW | 13.23 (sign flip) | NTRT #25 +7.23; brief #26 -6.00 |
| REED | 12.86 (sign flip) | NTRT #25 +7.60; brief #26 -5.26; pre-open #92a -5.26 |
| PLYX | 11.08 (sign flip) | NTRT #25 +5.99; brief #26 -5.09 |
| PMEC | 9.89 (sign flip) | NTRT #25 +4.83; brief #26 -5.06 |
| NEXR | 9.63 (sign flip) | NTRT #25 +7.41; brief #26 -2.22 |
| PMAX | 9.53 (sign flip) | NTRT #25 +8.48; brief #26 -1.05 |

... and 126 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| PAVS | 67.26 | NTRT #25: watchlist (not checked) | pre-open #92a |
| GDHG | 48.30 | NTRT #25: watchlist (not checked) | pre-open #92a |
| YFOR | 35.97 | NTRT #25: PR 17 Nov: 1-for-50 reverse split, split-adjusted trading from 19 Nov | pre-open #92a |
| GMM | 30.85 | NTRT #25: PR 16 Nov: its indirect Anthropic investment drove Monday's +124.8%; today is the give-bac | pre-open #92a |
| VIVK | 27.33 | NTRT #25: watchlist (not checked) | pre-open #92a |
| POLA | 23.65 | NTRT #25: watchlist (not checked) | pre-open #92a |
| BMGL | 22.53 | NTRT #25: watchlist (not checked) | pre-open #92a |
| LUCK | 20.58 | NTRT #25: CEO/founder Thomas Shannon's non-binding going-private proposal at $4.35/sh, ~30% above Mo | earnings #15, pre-open #92a |
| PARA | 19.44 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TRUG | 19.11 | NTRT #25: watchlist (not checked) | pre-open #92a |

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

