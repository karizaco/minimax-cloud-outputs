# Exceptions — 2026-12-15

**Source:** derived read of the session's artifacts, `derived/2026-12-15/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-30 · **Covers:** session 2026-12-15 · 6 exception(s), 106 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-15-reactions-settled.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 9 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| ORCL | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| IEP | Icahn Enterprises L P | -24.84 | $1.6B |
| SLS | SELLAS Life Sciences Group Inc | -19.63 | $2.3B |
| XTND | Xtend AI Robotics Inc | +19.29 | $780M |
| RLAY | Relay Therapeutics Inc | +16.40 | $5.0B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-15-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| ABSI | -46.16 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| SNWV | 14.04 (sign flip) | NTRT #25 -7.30; brief #26 +6.74 |
| NA | 7.03 (sign flip) | NTRT #25 -3.72; brief #26 +3.31 |
| COPR | 6.94 (sign flip) | NTRT #25 +4.37; brief #26 -2.57; pre-open #92a -2.57 |
| TPET | 5.32 (sign flip) | brief #26 -1.21; pre-open #92a +4.11 |
| TRUG | 16.44 | NTRT #25 +3.66; brief #26 +10.05; pre-open #92a +20.10 |
| ABSI | 11.82 | NTRT #25 -34.34; brief #26 -38.42; earnings #15 -46.16; pre-open #92a -40.08 |
| UCAR | 10.39 | NTRT #25 -3.34; brief #26 -13.73; pre-open #92a -9.31 |
| SCNX | 8.32 | NTRT #25 +18.03; brief #26 +26.35 |
| AIB | 6.40 | NTRT #25 +14.13; brief #26 +7.93; pre-open #92a +7.73 |
| MGRX | 6.36 | NTRT #25 -11.03; brief #26 -4.67; pre-open #92a -4.67 |
| HXHX | 6.26 | NTRT #25 -4.88; brief #26 -11.14 |
| ATPC | 6.02 | NTRT #25 +33.62; brief #26 +39.64; pre-open #92a +36.29 |

... and 79 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| AUUD | 164.57 | NTRT #25: watchlist (not checked) | pre-open #92a |
| ABSI | 46.16 | NTRT #25: HEADLINE Phase 1/2a proof-of-concept data (Dec 15): +30.6 hairs/cm2 placebo-adjusted; the  | earnings #15 |
| GMEX | 37.73 | NTRT #25: watchlist (not checked) | pre-open #92a |
| DCX | 37.14 | NTRT #25: watchlist (not checked) | pre-open #92a |
| PPCB | 35.88 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CDT | 33.87 | NTRT #25: watchlist (not checked) | pre-open #92a |
| PMAX | 28.99 | NTRT #25: Exchange and assignment agreement to buy ~$4.16M of Remington-linked notes (Dec 14), a ste | pre-open #92a |
| DUO | 26.85 | NTRT #25: Dec 17 EGM to vote a 10-for-1 share consolidation, par value cut and rights issue (6-K Nov | pre-open #92a |
| CNEY | 22.08 | NTRT #25: watchlist (not checked) | pre-open #92a |
| UK | 20.13 | NTRT #25: $135M Aero Velocity merger completed; exits the Chinese office-space business (Dec 5-10) | pre-open #92a |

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

