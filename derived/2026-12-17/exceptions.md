# Exceptions — 2026-12-17

**Source:** derived read of the session's artifacts, `derived/2026-12-17/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-17 · 13 exception(s), 105 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 03:30 | Earnings reminders | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-17-reminders.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 1`, artifact `daily-briefs/2026-12-17-pre-market.md` |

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
| ICHR | 3 | screen, gap_brief, reactions |
| MRNA | 3 | gap_brief, options_flow, reactions |
| MU | 3 | options_flow, reminders, reactions |
| ORCL | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| WOLF | Wolfspeed Inc (New) | +36.75 | $1.4B |
| BLSM | BlossomHill Therapeutics Inc. | +30.65 | $415M |
| BRUN | Boost Run Inc | +30.07 | $308M |
| IAM | Iambic Therapeutics Inc | +29.69 | $929M |
| IA | Innovative Solutions and Support Inc. | +29.19 | $464M |
| LIS | LIS Technologies Inc | +28.45 | $676M |
| KYTX | Kyverna Therapeutics Inc | +26.10 | $387M |
| BOT | RoboStrategy Inc | +25.72 | $601M |
| RCAT | Red Cat Holdings Inc | +24.18 | $346M |
| AGLT | Agility Robotics Inc | +23.59 | $3.1B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-17-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| MRNA | +22.95 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| LGCL | 9.94 (sign flip) | NTRT #25 -3.14; brief #26 +6.80 |
| IA | 9.91 (sign flip) | NTRT #25 -5.38; brief #26 +4.53 |
| NWCL | 7.39 (sign flip) | NTRT #25 +3.11; brief #26 -4.28 |
| MIRA | 55.50 | NTRT #25 +58.53; brief #26 +3.03 |
| RETO | 37.79 | NTRT #25 +21.64; brief #26 +59.43; pre-open #92a +59.43 |
| OCC | 19.76 | NTRT #25 +47.83; brief #26 +28.07; pre-open #92a +28.07 |
| BHST | 12.26 | NTRT #25 +3.12; brief #26 +15.38 |
| AQMS | 10.28 | NTRT #25 -12.87; brief #26 -22.23; pre-open #92a -23.15 |
| SQFT | 8.24 | NTRT #25 +9.47; brief #26 +17.71 |
| HOLO | 8.01 | NTRT #25 +10.38; brief #26 +18.39; pre-open #92a +18.39 |
| RZAI | 7.17 | NTRT #25 -20.63; brief #26 -13.46; pre-open #92a -13.46 |
| YMAT | 7.00 | NTRT #25 -20.00; brief #26 -13.00; pre-open #92a -13.00 |

... and 75 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| WIMI | 270.93 | NTRT #25: Dec 16 quantum-simulation research release; the print is a 4x move on a 18.3M-share float, | pre-open #92a |
| IMCC | 75.16 | NTRT #25: watchlist (not checked) | pre-open #92a |
| AMOD | 47.96 | NTRT #25: watchlist (not checked) | pre-open #92a |
| FOFO | 24.96 | NTRT #25: watchlist (not checked) | pre-open #92a |
| MRNA | 22.95 | NTRT #25: Moderna/Merck: personalised mRNA-4157 + Keytruda met the primary endpoint in a mid-stage m | earnings #15 |
| TE | 18.52 | NTRT #25: ATM offering priced: 52.6M shares plus 21.7M pre-funded warrants at $1.08, about $80.25M ( | pre-open #92a |
| MLKN | 18.43 | NTRT #25: Q2 FY27 adj EPS $0.43 vs $0.46 est; revenue -1.6% to $940.1M; FY27 revenue guide cut to $3 | pre-open #92a |
| IBRX | 10.83 | NTRT #25: Founder Patrick Soon-Shiong's NantX won FINRA approval to trade Nasdaq and NYSE-listed sha | earnings #15, pre-open #92a |
| MEI | 10.23 | NTRT #25: Definitive agreement to sell the Hetronic business to Allgon, proceeds to cut debt (Dec 17 | earnings #15, pre-open #92a |
| SLS | 9.61 | pre-open #92a: Discussion centers on Sellas's sharp selloff after recent clinical updates: bulls cite pos | earnings #15 |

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

