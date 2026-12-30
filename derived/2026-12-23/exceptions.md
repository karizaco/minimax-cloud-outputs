# Exceptions — 2026-12-23

**Source:** derived read of the session's artifacts, `derived/2026-12-23/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-30 · **Covers:** session 2026-12-23 · 10 exception(s), 73 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 09:50 | Pre-open feed 09:50 | skip reason contradicts the calendar | the market is closed - the scanner's pre-market anchor is stale: 47/547 priced rows match the scanner's own close (floor |
| 03:30 | Earnings reminders | status disagrees | scan line `OK`, artifact `earnings/2026-12-23-reminders.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 2`, artifact `daily-briefs/2026-12-23-pre-market.md` |
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-23-reactions-settled.md` |
| 22:30 | Post-market brief | status disagrees | scan line `OK`, artifact `daily-briefs/2026-12-23-post-market.md` |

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
| MP | 4 | screen, gap_brief, options_flow, reactions |
| USAR | 4 | screen, gap_brief, options_flow, reactions |
| UUUU | 4 | screen, gap_brief, options_flow, reactions |
| ANT | 3 | screen, options_flow, reactions |
| CRML | 3 | gap_brief, options_flow, reactions |
| NVDA | 3 | screen, options_flow, reminders |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| STK | Columbia Seligman Premium Technology Gro | -23.83 | $692M |
| FRMI | Fermi Inc | +19.79 | $1.4B |
| CTY | City Therapeutics Inc | -15.97 | $869M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-23-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| NUAI | +20.96 |
| CRML | +16.63 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| VTGN | 23.51 (sign flip) | NTRT #25 -17.41; brief #26 +6.10 |
| LASE | 6.85 (sign flip) | NTRT #25 -5.72; brief #26 +1.13 |
| RMSG | 5.28 (sign flip) | NTRT #25 -4.12; brief #26 +1.16 |
| UK | 12.92 | brief #26 +8.19; pre-open #92a +21.11 |
| FRGT | 7.80 | NTRT #25 -19.30; brief #26 -11.50; pre-open #92a -11.50 |
| BOXL | 6.39 | NTRT #25 -16.17; brief #26 -9.78; pre-open #92a -9.78 |
| DDC | 6.15 | NTRT #25 +22.55; brief #26 +16.40; pre-open #92a +16.40 |
| SRTM | 6.02 | NTRT #25 -24.56; brief #26 -18.54; pre-open #92a -18.54 |
| SPRC | 4.92 | NTRT #25 -11.44; brief #26 -6.52; pre-open #92a -6.52 |
| NUAI | 4.91 | NTRT #25 +16.73; brief #26 +16.05; earnings #15 +20.96; pre-open #92a +16.83 |
| ABTS | 4.88 | NTRT #25 -20.49; brief #26 -15.61; pre-open #92a -15.61 |
| HCAI | 4.84 | NTRT #25 -26.99; brief #26 -22.15; pre-open #92a -22.15 |

... and 43 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| HIHO | 78.08 | NTRT #25: Unit to buy two German manufacturers' operating assets for ~$1.2M, projected to add ~$8.5M | pre-open #92a |
| JDZG | 38.32 | NTRT #25: 1-for-20 share consolidation announced (6-K, 8 Dec) - procedural | pre-open #92a |
| RETO | 31.22 | NTRT #25: Announces a share consolidation (17 Dec) - procedural | pre-open #92a |
| HUBC | 25.85 | NTRT #25: Ends the EvoFem pursuit, keeps the notes and adds a Brazilian transition-minerals LOI (7-8 | pre-open #92a |
| NUAI | 20.96 | NTRT #25: 8-K at 08:02 ET: 15-year triple-net lease of 180 MW at its Texas campus to a leading AI co | earnings #15 |
| CRML | 16.63 | NTRT #25: China weighs broader rare-earth export curbs (Reuters, 23 Dec); the Velta titanium buy-and | earnings #15, pre-open #92a |
| ZJYL | 15.18 | NTRT #25: Dismisses Enrome LLP as auditor and names Audit Alliance (22 Dec), two days after a sharp  | earnings #15 |
| HUBG | 12.56 | NTRT #25: EY steps down as auditor and BDO is appointed, with a January filing roadmap against Nasda | earnings #15, pre-open #92a |
| ALOY | 11.14 | NTRT #25: Rides the China rare-earth export-curb trade (Reuters, 23 Dec) after a 15.2% Monday gain o | earnings #15, pre-open #92a |
| NB | 10.24 | NTRT #25: China's threatened rare-earth export curbs reprice US critical minerals; EXIM reauthorizat | earnings #15, pre-open #92a |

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

