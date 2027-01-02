# Exceptions — 2026-11-10

**Source:** derived read of the session's artifacts, `derived/2026-11-10/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-10 · 0 exception(s), 126 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| TTD | 4 | screen, gap_brief, options_flow, reactions |
| RKLB | 3 | gap_brief, options_flow, reactions |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| FRVO | 29.17 (sign flip) | NTRT #25 -3.08; pre-open #92a +26.09 |
| COHR | 22.26 (sign flip) | NTRT #25 -5.47; brief #26 -3.95; earnings #15 -3.43; pre-open #92a +16.79 |
| FPS | 21.92 (sign flip) | NTRT #25 -5.90; brief #26 -5.31; earnings #15 -2.70; pre-open #92a +16.02 |
| FLY | 21.79 (sign flip) | NTRT #25 -4.69; brief #26 -3.70; earnings #15 -3.62; gapper #08 -3.54; pre-open #92a +17.10 |
| MPWR | 18.61 (sign flip) | earnings #15 -2.01; pre-open #92a +16.60 |
| RKDA | 16.53 (sign flip) | NTRT #25 +6.76; brief #26 -9.77 |
| MGRX | 11.93 (sign flip) | NTRT #25 +8.48; brief #26 -3.45 |
| FLD | 10.94 (sign flip) | NTRT #25 -4.69; brief #26 +6.25 |
| SVRN | 10.79 (sign flip) | NTRT #25 +3.44; brief #26 -7.35 |
| BRUN | 9.22 (sign flip) | NTRT #25 -5.64; brief #26 +3.58 |
| XMTR | 8.79 (sign flip) | NTRT #25 -3.79; brief #26 +5.00 |
| DRMA | 7.76 (sign flip) | NTRT #25 +3.99; brief #26 -3.77 |

... and 108 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| COHR | 16.79 | pre-open #92a: Q1 fiscal 2027 earnings expected to be reported on Nov. 4 with projected 70.7% earnings gr | earnings #15 |
| SENS | 16.32 | NTRT #25: Q3 revenue a record $19.6M, +140% YoY; FY26 revenue guide raised a third time to $68-70M;  | pre-open #92a |
| FPS | 16.02 | pre-open #92a: CFO Ryan Fiedler's unexpected departure less than nine months after the company's IPO, des | earnings #15 |
| SANM | 14.27 | earnings #15: Q4 FY26 (ended Oct 3): revenue $3.86B, non-GAAP EPS $4.43; FY26 revenue $14.53B (+79% y/y) | pre-open #92a |
| BTDR | 6.81 | pre-open #92a: Bitdeers quarterly results are driving attention, with traders weighing strong revenue gro | earnings #15 |
| TTD | 6.57 | NTRT #25: Q3 revenue $736M beat $651M and adj EPS $0.33 vs $0.25; Q4 guide at least $755M; no normal | earnings #15 |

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

