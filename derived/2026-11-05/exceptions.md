# Exceptions — 2026-11-05

**Source:** derived read of the session's artifacts, `derived/2026-11-05/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-11-05 · 7 exception(s), 41 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

Every scheduled slot either published or declined with a marker, and every artifact
describes its own status one way. 0 published artifact(s) declared degraded sources.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| AMD | 3 | gap_brief, options_flow, reactions |
| AMZN | 3 | options_flow, reminders, reactions |
| ENOV | 3 | screen, gap_brief, reactions |
| MU | 3 | gap_brief, options_flow, reactions |
| ONDS | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| FISK | Empire State Realty OP LP | +30.99 | $1.4B |
| OXLC | Oxford Lane Capital Corp | -24.85 | $480M |
| OGCP | Empire State Realty OP LP | +23.78 | $1.4B |
| ESBA | Empire State Realty OP LP | +21.40 | $1.5B |
| MOG-B | Moog Inc - Class B | -16.49 | $10.2B |
| CHRN | ChronoScale Holdings Corp | -15.68 | $1.5B |
| LUCK | Lucky Strike Entertainment Corp - Class  | -15.16 | $512M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| NVAX | 10.14 (sign flip) | NTRT #25 -3.10; brief #26 -3.10; earnings #15 +7.04; pre-open #92a -3.10 |
| GPGI | 10.17 | NTRT #25 -13.30; brief #26 -13.30; earnings #15 -3.13; pre-open #92a -13.30 |
| APP | 7.32 | NTRT #25 +28.79; brief #26 +28.79; earnings #15 +21.47; pre-open #92a +28.79 |
| AEIS | 4.07 | NTRT #25 -5.23; brief #26 -5.23; gapper #08 -1.16; pre-open #92a -5.23 |
| ENOV | 3.97 | NTRT #25 +12.49; brief #26 +12.49; earnings #15 +8.52; pre-open #92a +12.49 |
| ULCC | 3.95 | NTRT #25 +8.04; brief #26 +8.04; earnings #15 +4.09; pre-open #92a +8.04 |
| ARHS | 3.73 | NTRT #25 -3.57; brief #26 -3.57; earnings #15 -7.30; pre-open #92a -3.57 |
| LMAT | 3.68 | NTRT #25 -6.73; brief #26 -6.73; earnings #15 -10.41; pre-open #92a -6.73 |
| ZG | 3.44 | NTRT #25 -8.51; brief #26 -8.51; earnings #15 -11.95; pre-open #92a -8.51 |
| FOUR | 3.43 | NTRT #25 -11.76; brief #26 -11.76; earnings #15 -15.19; pre-open #92a -11.76 |
| VCEL | 3.03 | NTRT #25 +10.53; brief #26 +10.53; earnings #15 +7.50; pre-open #92a +10.53 |
| QCOM | 2.97 | NTRT #25 -13.36; brief #26 -13.36; earnings #15 -10.39; pre-open #92a -13.36 |

... and 20 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| QCOM | 13.36 | NTRT #25: Handset chip revenue -26% to $5.1B, below est; Q1 EPS midpoint $2.25 vs ~$2.35 expected; r | earnings #15 |
| ZG | 11.95 | NTRT #25: Zillow Q3: adj EPS $0.55 vs $0.60 est, revenue $724M vs $754M est, GAAP loss $0.70/sh; for | earnings #15 |
| MELI | 8.67 | NTRT #25: Q3 revenue $10.75B +45% beat, but non-GAAP EPS $8.83 vs ~$9.27-9.55 est; operating margin  | earnings #15 |
| Z | 8.55 | NTRT #25: Zillow Q3: adj EPS $0.55 vs $0.60 est, revenue $724M vs $754M est, GAAP loss $0.70/sh; for | earnings #15 |
| AMD | 7.52 | NTRT #25: Q3 beat and Q4 guide above estimates, yet sold with the post-midterm chip selloff; PHLX Se | earnings #15 |
| SNDK | 7.17 | NTRT #25: NAND pricing and AI-fund unwind; consumer revenue -29% q/q; Kioxia's cautious December-qua | earnings #15 |
| BE | 6.18 | NTRT #25: Fell with the AI-power complex; Q3 free cash flow -$181M vs +$7M a year ago; Barclays cut  | earnings #15 |
| DELL | 6.00 | NTRT #25: AI-hardware unwind; the $95B AI server backlog is intact but memory cost, PC softness and  | earnings #15 |
| MU | 5.37 | NTRT #25: Bloomberg reported Micron paused construction on its $4.5B Taiwan Fab 11E amid the Taoyuan | earnings #15 |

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

