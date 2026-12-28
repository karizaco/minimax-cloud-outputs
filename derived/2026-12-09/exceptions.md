# Exceptions — 2026-12-09

**Source:** derived read of the session's artifacts, `derived/2026-12-09/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-12-09 · 10 exception(s), 141 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 06:30 | Asia pre-market | status disagrees | scan line `OK`, artifact `asia-pre-market/2026-12-09.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 4`, artifact `daily-briefs/2026-12-09-pre-market.md` |
| 14:00 | Macro midweek | status disagrees | scan line `OK`, artifact `macro-calendar/2026-12-09-midweek.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 5 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| CHWY | 3 | gap_brief, options_flow, reactions |
| MOD | 3 | gap_brief, options_flow, reactions |
| SAIL | 3 | screen, gap_brief, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| CHRN | ChronoScale Holdings Corp | -18.25 | $1.3B |
| PCT | PureCycle Technologies Inc | +17.20 | $443M |
| MPLT | MapLight Therapeutics Inc | +16.30 | $319M |
| MARA | MARA Holdings Inc | +16.26 | $2.1B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-09-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| MBX | +30.67 |
| MOD | +24.00 |
| DNTH | +20.66 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| FRTT | 10.60 (sign flip) | NTRT #25 -3.95; brief #26 +6.65 |
| INTZ | 9.25 (sign flip) | NTRT #25 +7.89; brief #26 -1.36 |
| ZBAO | 5.85 (sign flip) | NTRT #25 -3.63; brief #26 +2.22 |
| EMAT | 5.71 (sign flip) | NTRT #25 +4.53; brief #26 -1.18 |
| MOBX | 27.77 | NTRT #25 +90.27; brief #26 +62.50; pre-open #92a +63.67 |
| PPIH | 17.25 | NTRT #25 +22.34; brief #26 +5.09 |
| XCUR | 10.17 | NTRT #25 +14.41; brief #26 +4.24 |
| LANV | 9.89 | NTRT #25 -18.57; brief #26 -8.68 |
| VTIX | 8.72 | NTRT #25 +4.68; brief #26 +13.40 |
| RKTO | 8.65 | NTRT #25 +23.51; brief #26 +16.30; pre-open #92a +14.86 |
| NIVF | 7.97 | NTRT #25 +5.06; brief #26 +13.03; pre-open #92a +12.80 |
| UAVS | 7.93 | NTRT #25 +9.00; brief #26 +1.07 |

... and 61 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| MOBX | 90.27 | NTRT #25: Back-to-back six-figure connector orders - defence then commercial transportation (Busines | pre-open #92a |
| AUID | 49.18 | NTRT #25: Closed about $2.8M Series A preferred private placement plus about $4.8M of debentures exc | pre-open #92a |
| UPLD | 47.14 | NTRT #25: Notified Nasdaq of a voluntary delisting and will move to the OTCQB Venture Market | pre-open #92a |
| MBX | 36.26 | NTRT #25: Phase 1 topline: up to 10.6% mean weight loss at 12 weeks vs 0.3% pooled placebo; no serio | earnings #15 |
| SXTC | 30.28 | NTRT #25: About $5M registered direct offering of roughly 3.33M shares at $1.50 plus warrants, at a  | pre-open #92a |
| JTAI | 29.00 | NTRT #25: no dated driver found (looked up; pre-market momentum only, no company release found) | pre-open #92a |
| JYD | 27.08 | NTRT #25: not published (not checked) | pre-open #92a |
| TWG | 24.74 | NTRT #25: not published (not checked) | pre-open #92a |
| MOD | 24.00 | NTRT #25: Samsung to acquire for $267.35 per share in cash, about $14.5B equity value - the largest  | earnings #15 |
| SMX | 23.94 | NTRT #25: not published (not checked) | pre-open #92a |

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

