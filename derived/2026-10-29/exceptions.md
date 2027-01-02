# Exceptions — 2026-10-29

**Source:** derived read of the session's artifacts, `derived/2026-10-29/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-10-29 · 13 exception(s), 0 routine conflict(s) · pre-market families read: earnings #15

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 08:34 | Pre-market gapper | missing | no artifact and no skip marker |
| 09:45 | Focus RVOL | missing | no artifact and no skip marker |
| 10:00 | Cross-asset | missing | no artifact and no skip marker |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 0 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| AMZN | 3 | options_flow, reminders, reactions |
| GOOGL | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| IOVA | Iovance Biotherapeutics Inc | -35.45 | $4.3B |
| GKOS | Glaukos Corporation | +33.43 | $14.2B |
| ADT | ADT Inc | +33.27 | $7.8B |
| PRCH | Porch Group Inc - Class A | +28.16 | $2.7B |
| NOW | ServiceNow Inc | -26.97 | $113.0B |
| TDOC | Teladoc Health Inc | +26.82 | $1.6B |
| CLMB | Climb Global Solutions Inc | +26.29 | $778M |
| TWI | Titan International Inc | -26.28 | $314M |
| CROX | Crocs Inc | +25.54 | $7.5B |
| ALNY | Alnylam Pharmaceuticals Inc | -25.13 | $23.2B |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

No two routines disagreed past the thresholds.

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

