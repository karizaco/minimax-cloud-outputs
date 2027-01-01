# Exceptions — 2026-11-03

**Source:** derived read of the session's artifacts, `derived/2026-11-03/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-03 · 9 exception(s), 1 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 09:50 | Stocks in play (open) | missing | no artifact and no skip marker |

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
| RACE | 3 | gap_brief, reminders, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| EVER | EverQuote Inc - Class A | +19.94 | $1.0B |
| XPRO | Expro Ltd | -15.97 | $1.5B |
| KEEL | Keel Infrastructure Corp | +15.87 | $1.3B |
| IHRT | iHeartMedia Inc - Class A New | +15.47 | $316M |
| GLXY | Galaxy Digital | +15.35 | $6.6B |
| XIFR | XPLR Infrastructure LP Common Units repr | -15.28 | $771M |
| CMCO | Columbus Mckinnon Corp | +15.16 | $523M |
| CCXI | Churchill Capital Corp XI | +15.07 | $595M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| CVI | 2.32 | NTRT #25 -4.86; gapper #08 -2.54 |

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

