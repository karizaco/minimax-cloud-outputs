# Exceptions — 2026-11-16

**Source:** derived read of the session's artifacts, `derived/2026-11-16/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-11-16 · 3 exception(s), 171 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| BMNR | 3 | gap_brief, options_flow, reactions |
| MSTR | 3 | gap_brief, reminders, reactions |
| NBIS | 3 | gap_brief, options_flow, reactions |
| NVDA | 3 | gap_brief, options_flow, reactions |
| TU | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| NANO | Forge Nano Holdings Inc | -16.59 | $466M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-11-16-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| LXEO | +37.28 |
| TU | +26.96 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| GMM | 351.27 (sign flip) | NTRT #25 +347.55; brief #26 -3.72 |
| CYAB | 74.43 (sign flip) | NTRT #25 +71.40; pre-open #92a -3.03 |
| HELP | 29.20 (sign flip) | NTRT #25 +4.74; brief #26 +22.32; pre-open #92a -6.88 |
| RNTX | 22.80 (sign flip) | NTRT #25 -7.06; brief #26 +15.74 |
| INAB | 20.20 (sign flip) | NTRT #25 -4.50; brief #26 -13.41; pre-open #92a +6.79 |
| ATXG | 16.66 (sign flip) | NTRT #25 -9.66; brief #26 +7.00 |
| IMTE | 15.04 (sign flip) | NTRT #25 +12.66; brief #26 -2.38; pre-open #92a +12.38 |
| SMTK | 12.70 (sign flip) | brief #26 +7.65; pre-open #92a -5.05 |
| RENX | 11.56 (sign flip) | NTRT #25 +4.53; brief #26 -7.03 |
| PRSO | 11.18 (sign flip) | NTRT #25 -6.16; brief #26 +5.02; pre-open #92a +5.02 |
| MNTK | 10.48 (sign flip) | NTRT #25 +4.80; brief #26 -5.68; pre-open #92a -5.68 |
| SLGB | 7.99 (sign flip) | NTRT #25 +4.74; brief #26 -3.25 |

... and 125 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| AKAN | 80.88 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CYAB | 71.40 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CLRO | 45.05 | NTRT #25: watchlist (not checked) | pre-open #92a |
| HIHO | 42.55 | NTRT #25: watchlist (not checked) | pre-open #92a |
| LXEO | 37.28 | NTRT #25: Q3 2026 results plus an LX2020 business update on the HEROIC-PKP2 Phase I/II trial; webcas | earnings #15, pre-open #92a |
| DVLT | 34.00 | NTRT #25: watchlist (not checked) | pre-open #92a |
| FCUV | 29.38 | NTRT #25: watchlist (not checked) | pre-open #92a |
| ZBAO | 28.38 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TU | 26.96 | NTRT #25: Pulled out of two Westbank Vancouver AI data-centre projects (planned ~63,000 Nvidia chips | earnings #15, pre-open #92a |
| SMMT | 15.76 | NTRT #25: FDA complete response letter rejects the ivonescimab BLA in EGFR-mutated NSCLC (HARMONi mi | earnings #15 |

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

