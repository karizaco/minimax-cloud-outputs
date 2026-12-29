# Exceptions — 2026-12-22

**Source:** derived read of the session's artifacts, `derived/2026-12-22/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-12-22 · 10 exception(s), 100 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 08:34 | Pre-market gapper | missing | no artifact and no skip marker |
| 03:30 | Earnings reminders | status disagrees | scan line `OK`, artifact `earnings/2026-12-22-reminders.md` |
| 06:30 | Asia pre-market | status disagrees | scan line `OK`, artifact `asia-pre-market/2026-12-22.md` |
| 08:00 | Earnings reactions | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-22-reactions.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 1`, artifact `daily-briefs/2026-12-22-pre-market.md` |
| 22:30 | Post-market brief | status disagrees | scan line `DEGRADED 3`, artifact `daily-briefs/2026-12-22-post-market.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 8 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| ANT | 3 | gap_brief, options_flow, reactions |
| MP | 3 | gap_brief, options_flow, reactions |
| NVDA | 3 | options_flow, reminders, reactions |
| ONDS | 3 | screen, options_flow, reactions |
| RIVN | 3 | screen, options_flow, reactions |
| UAMY | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| LIS | LIS Technologies Inc | -26.73 | $578M |
| NB | NioCorp Developments Ltd | +17.05 | $370M |
| KOS | Kosmos Energy Ltd | +15.54 | $1.0B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-22-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| PEPG | +17.58 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| CIGL | 9.54 (sign flip) | NTRT #25 +8.09; brief #26 -1.45; pre-open #92a +5.20 |
| EOSE | 9.35 (sign flip) | NTRT #25 +6.47; brief #26 -2.88; pre-open #92a -2.88 |
| NWTG | 8.04 (sign flip) | NTRT #25 -4.45; brief #26 +3.59 |
| BFRI | 7.36 (sign flip) | NTRT #25 -3.95; brief #26 +3.41 |
| LUCY | 6.22 (sign flip) | NTRT #25 +3.19; brief #26 -3.03 |
| SRFM | 16.52 | NTRT #25 +38.82; brief #26 +22.30; pre-open #92a +31.28 |
| FLD | 12.69 | NTRT #25 +23.83; brief #26 +13.73; pre-open #92a +11.14 |
| CPHI | 12.05 | NTRT #25 +4.95; brief #26 +10.49; pre-open #92a +17.00 |
| BGLC | 11.56 | NTRT #25 +6.40; brief #26 +16.88; pre-open #92a +17.96 |
| HIT | 10.22 | NTRT #25 -14.36; brief #26 -4.14 |
| ZDAI | 9.77 | NTRT #25 +4.45; brief #26 +14.22 |
| NIVF | 9.22 | NTRT #25 -24.11; brief #26 -17.73; pre-open #92a -14.89 |

... and 68 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| NIVF | 24.11 | NTRT #25: watchlist (not checked) | pre-open #92a |
| UAMY | 14.68 | NTRT #25: China critical-minerals retaliation risk after the House chip-export vote; antimony is one | earnings #15, pre-open #92a |
| CGEM | 14.45 | NTRT #25: Phase 1 CLN-978 autoimmune data (8-K, 07:03 ET) disclosed one Grade 3 ICANS event; the +18 | earnings #15, pre-open #92a |
| AGLT | 9.34 | NTRT #25: Gives back part of a 57% three-day rally after the $300M-plus Digit 5 order update (22 Dec | earnings #15, pre-open #92a |
| AEHR | 9.20 | NTRT #25: Chip-export-control selloff: the House passed the package 331-0 (22 Dec); Nvidia -4.7% pre | earnings #15, pre-open #92a |
| AXTI | 9.01 | NTRT #25: Chip-export-control selloff (House 331-0, 22 Dec) plus a research note on Chinese indium-p | earnings #15, pre-open #92a |
| BTGO | 8.62 | NTRT #25: Delaware court awards BitGo $100M from Galaxy Digital on the called-off merger (22 Dec) | earnings #15, pre-open #92a |
| MXL | 8.59 | NTRT #25: Chip-export-control selloff: the House passed the package 331-0 (22 Dec); Nvidia -4.7% pre | earnings #15 |
| ALAB | 8.58 | NTRT #25: Chip-export-control selloff: the House passed the package 331-0 (22 Dec); Nvidia -4.7% pre | earnings #15, pre-open #92a |
| COHR | 8.45 | NTRT #25: Chip-export-control selloff: the House passed the package 331-0 (22 Dec); Nvidia -4.7% pre | earnings #15, pre-open #92a |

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

