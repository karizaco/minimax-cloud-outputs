# Exceptions — 2026-12-21

**Source:** derived read of the session's artifacts, `derived/2026-12-21/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-21 · 17 exception(s), 157 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 03:30 | Earnings reminders | status disagrees | scan line `DEGRADED 2`, artifact `earnings/2026-12-21-reminders.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 1`, artifact `daily-briefs/2026-12-21-pre-market.md` |
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-21-reactions-settled.md` |
| 22:30 | Post-market brief | status disagrees | scan line `DEGRADED 3`, artifact `daily-briefs/2026-12-21-post-market.md` |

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
| ANT | 3 | screen, options_flow, reactions |
| GOOGL | 3 | options_flow, reminders, reactions |
| ONDS | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| NAVI | Navient Corp | +18.13 | $605M |
| CTY | City Therapeutics Inc | -18.11 | $992M |
| INDP | Indaptus Therapeutics Inc | -17.15 | $457M |
| ASTS | AST SpaceMobile Inc - Class A | +16.75 | $12.8B |
| CTEV | Claritev Corporation | +15.85 | $425M |
| LYNX | Lyntris Inc | +15.67 | $2.0B |
| EIKN | Eikon Therapeutics Inc | +15.50 | $303M |
| AGNT | AGNT Inc. | +15.15 | $445M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-21-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| ZJYL | -33.50 |
| CARS | +30.71 |
| VKTX | -17.64 |
| KNOP | +16.50 |
| XE | +16.07 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| GMHS | 17.69 (sign flip) | NTRT #25 -6.11; brief #26 +11.58 |
| RVLV | 14.02 (sign flip) | NTRT #25 +7.23; brief #26 -6.79 |
| ENGS | 13.75 (sign flip) | NTRT #25 +7.65; brief #26 -6.10 |
| INUV | 13.10 (sign flip) | NTRT #25 -4.33; brief #26 -9.81; pre-open #92a +3.29 |
| ITOC | 11.34 (sign flip) | NTRT #25 -6.38; brief #26 +4.96 |
| NUR | 10.17 (sign flip) | NTRT #25 -4.88; brief #26 +4.35; pre-open #92a -5.82 |
| POWB | 9.13 (sign flip) | NTRT #25 +4.07; brief #26 -5.06 |
| AZTR | 8.06 (sign flip) | NTRT #25 +3.62; brief #26 -4.44 |
| AGMH | 6.98 (sign flip) | NTRT #25 +3.91; brief #26 -3.07 |
| ILAG | 6.91 (sign flip) | NTRT #25 +3.77; brief #26 -3.14 |
| PRQR | 5.02 (sign flip) | NTRT #25 +3.31; brief #26 -1.71 |
| CLDI | 38.95 | NTRT #25 +10.53; brief #26 +47.37; pre-open #92a +8.42 |

... and 126 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| AMOD | 91.85 | NTRT #25: Raises $225 million through a warrant exercise (21 Dec) | pre-open #92a |
| CARS | 32.27 | NTRT #25: Capital One agreed to acquire Cars.com in a definitive agreement (Business Wire, 21 Dec) | earnings #15 |
| ALT | 29.44 | NTRT #25: FDA Breakthrough Therapy Designation for pemvidutide in MASH (21 Dec) | pre-open #92a |
| CIRC | 27.73 | NTRT #25: Unveils a global growth strategy after a significant balance-sheet transformation (21 Dec, | pre-open #92a |
| XE | 18.61 | NTRT #25: X-energy, Amazon and Vistra announce a 1 GW advanced SMR project in Pennsylvania (21 Dec,  | earnings #15 |
| VKTX | 17.64 | NTRT #25: AbbVie buyout speculation unwinds after a 28% four-session rally (21 Dec) | earnings #15 |
| KNOP | 17.60 | NTRT #25: Buyout offer from Knutsen NYK Offshore Tankers at $12.50 per unit (21 Dec) | earnings #15, pre-open #92a |
| LIS | 13.73 | NTRT #25: IPO priced and closed (15-17 Dec); first sessions as a listed company | earnings #15, pre-open #92a |
| MLYS | 13.13 | NTRT #25: FDA approves Lohypto (lorundrostat) for hypertension (21 Dec, 07:00 ET) | earnings #15 |
| RZLV | 12.94 | NTRT #25: Five-point 2027 plan for profitable growth - cost cuts, debt management, no growth at any  | pre-open #92a |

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

