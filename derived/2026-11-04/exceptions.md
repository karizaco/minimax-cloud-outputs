# Exceptions — 2026-11-04

**Source:** derived read of the session's artifacts, `derived/2026-11-04/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-11-04 · 11 exception(s), 57 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| AMZN | 3 | gap_brief, options_flow, reactions |
| CIFR | 3 | screen, gap_brief, reactions |
| CLSK | 3 | screen, gap_brief, reactions |
| CORZ | 3 | screen, gap_brief, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| LYEL | Lyell Immunopharma Inc | +43.27 | $360M |
| ADV | Advantage Solutions Inc - Class A | +36.09 | $527M |
| RYTM | Rhythm Pharmaceuticals Inc | +28.04 | $7.6B |
| SNDX | Syndax Pharmaceuticals Inc | -26.87 | $933M |
| XMAX | XMax Inc | +24.43 | $332M |
| WEYS | Weyco Group Inc | +23.55 | $616M |
| KURA | Kura Oncology Inc | -22.98 | $676M |
| TH | Target Hospitality Corp - Class A | -22.08 | $1.1B |
| SOC | Sable Offshore Corp. | -20.36 | $305M |
| PSIX | Power Solutions International Inc | -19.75 | $914M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| WULF | 8.12 (sign flip) | earnings #15 -4.87; pre-open #92a +3.25 |
| BUUU | 6.64 (sign flip) | earnings #15 -2.44; pre-open #92a +4.20 |
| FNV | 8.24 | NTRT #25 +13.63; pre-open #92a +5.39 |
| RIOT | 6.77 | NTRT #25 +21.04; pre-open #92a +14.27 |
| BRKR | 6.73 | NTRT #25 +14.69; pre-open #92a +7.96 |
| SEDG | 6.35 | NTRT #25 -8.04; earnings #15 -14.39; pre-open #92a -8.88 |
| DDOG | 6.14 | NTRT #25 -12.01; pre-open #92a -18.15 |
| CIFR | 5.42 | NTRT #25 -13.30; earnings #15 -15.52; pre-open #92a -18.72 |
| OPEN | 5.18 | NTRT #25 +6.33; pre-open #92a +1.15 |
| METC | 5.05 | NTRT #25 -5.93; pre-open #92a -10.98 |
| FLNC | 4.00 | NTRT #25 +9.82; earnings #15 +5.87; pre-open #92a +5.82 |
| VRDN | 3.97 | NTRT #25 +9.54; pre-open #92a +5.57 |

... and 45 more in `exceptions.json`.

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

