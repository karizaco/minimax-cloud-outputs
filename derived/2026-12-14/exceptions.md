# Exceptions — 2026-12-14

**Source:** derived read of the session's artifacts, `derived/2026-12-14/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-12-14 · 10 exception(s), 162 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-14-reactions-settled.md` |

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
| BMY | 3 | gap_brief, options_flow, reactions |
| ORCL | 3 | options_flow, reminders, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| KELYB | Kelly Services Inc - Class B | -32.00 | $403M |
| TMCI | Treace Medical Concepts Inc | +28.94 | $356M |
| BRVE | Braveheart Bio Inc | +24.81 | $3.1B |
| DMRA | Damora Therapeutics Inc | +22.93 | $2.0B |
| IRLA | IRulya Therapeutics Inc | +21.15 | $637M |
| IAM | Iambic Therapeutics Inc | +17.63 | $804M |
| USAR | USA Rare Earth Inc - Class A | -15.36 | $2.0B |
| AVLN | Avalyn Pharma Inc | +15.24 | $1.6B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-14-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| FISN | -21.76 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| ITP | 23.41 (sign flip) | NTRT #25 -9.65; brief #26 +13.76 |
| SMTK | 15.46 (sign flip) | NTRT #25 -12.35; brief #26 +3.11 |
| BLIV | 8.10 (sign flip) | NTRT #25 -4.75; brief #26 +3.35; pre-open #92a +3.35 |
| DDC | 6.40 (sign flip) | NTRT #25 +3.20; brief #26 -3.20 |
| CRIS | 23.14 | NTRT #25 -33.48; brief #26 -10.34; pre-open #92a -11.69 |
| MSAI | 22.02 | NTRT #25 +30.40; brief #26 +52.42; pre-open #92a +40.53 |
| SPRC | 20.46 | NTRT #25 -25.86; brief #26 -5.72; pre-open #92a -5.40 |
| XPON | 14.08 | NTRT #25 +23.95; brief #26 +37.63; pre-open #92a +38.03 |
| FFAI | 13.95 | NTRT #25 +23.28; brief #26 +35.32; pre-open #92a +37.23 |
| GNSS | 12.41 | NTRT #25 +8.03; brief #26 +20.44 |
| ENVB | 11.90 | NTRT #25 +15.48; brief #26 +27.38 |
| XBIO | 9.98 | NTRT #25 +4.05; brief #26 +14.03 |

... and 78 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| XPON | 38.03 | NTRT #25: not published (no lookup) | pre-open #92a |
| YSXT | 36.50 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CRIS | 33.48 | NTRT #25: watchlist (not checked) | pre-open #92a |
| SPRC | 25.86 | NTRT #25: not published (no lookup) | pre-open #92a |
| FISN | 23.51 | pre-open #92a: Iceberg Research short report claiming Deep Fission, Inc.'s underground borehole reactor t | earnings #15 |
| TWG | 20.90 | NTRT #25: not published (no lookup) | pre-open #92a |
| KAPA | 16.67 | NTRT #25: not published (no lookup) | pre-open #92a |
| BRNX | 16.53 | NTRT #25: not published (no lookup) | pre-open #92a |
| OLOX | 16.46 | NTRT #25: not published (no lookup) | pre-open #92a |
| ORKA | 16.30 | NTRT #25: Positive Week 52 EVERLAST-A psoriasis data: 89% PASI 100 at week 52; Phase 3 entry pulled  | earnings #15, pre-open #92a |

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

