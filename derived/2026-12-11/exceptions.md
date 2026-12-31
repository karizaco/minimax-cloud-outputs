# Exceptions — 2026-12-11

**Source:** derived read of the session's artifacts, (no confirmation view for this session), the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-12-11 · 12 exception(s), 5 routine conflict(s) · pre-market families read: brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 03:30 | Earnings reminders | missing | no artifact and no skip marker |
| 08:45 | NTRT gap brief | missing | no artifact and no skip marker |
| 17:10 | Stocks in play (settled) | missing | no artifact and no skip marker |
| 18:30 | Daily sweep | missing | no artifact and no skip marker |
| 06:30 | Asia pre-market | status disagrees | scan line `DEGRADED 1`, artifact `asia-pre-market/2026-12-11.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 3`, artifact `daily-briefs/2026-12-11-pre-market.md` |
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-11-reactions-settled.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 8 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ALMS | Alumis Inc | +27.16 | $542M |
| ANNX | Annexon Inc | +17.15 | $577M |
| IEP | Icahn Enterprises L P | +16.67 | $2.3B |
| BHF | Brighthouse Financial Inc | -15.89 | $1.5B |
| JBLU | Jetblue Airways Corp | +15.23 | $1.4B |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| RH | 3.58 | brief #26 -6.76; earnings #15 -10.34; pre-open #92a -6.76 |
| CDT | 2.72 | brief #26 -10.88; pre-open #92a -8.16 |
| PFG | 1.79 | brief #26 -7.76; earnings #15 -5.97 |

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| SFIX | 18.47 | earnings #15: Q1 FY2027 results (reported 2026-12-10): revenue $329.4M beat estimates and adjusted earni | pre-open #92a |
| TRLV | 6.29 | pre-open #92a: Trulieve's expected Russell 2000/3000 inclusion and the potential for passive-fund buying  | earnings #15 |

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

