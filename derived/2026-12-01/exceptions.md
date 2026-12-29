# Exceptions — 2026-12-01

**Source:** derived read of the session's artifacts, `derived/2026-12-01/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-12-01 · 10 exception(s), 201 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| BE | 4 | screen, gap_brief, options_flow, reactions |
| CPRT | 3 | gap_brief, reminders, reactions |
| MRVL | 3 | options_flow, reminders, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| LVWR | LiveWire Group Inc | +28.38 | $386M |
| CHRN | ChronoScale Holdings Corp | +20.00 | $1.7B |
| FWRD | Forward Air Corp | +18.10 | $758M |
| SANA | Sana Biotechnology Inc | +15.74 | $748M |
| ALOY | REalloys Inc | +15.40 | $336M |
| BW | Babcock & Wilcox Enterprises Inc | +15.22 | $745M |
| SMMT | Summit Therapeutics Inc | +15.04 | $18.7B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-01-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| CBRS | +21.56 |
| INFQ | +15.80 |
| DRUG | +15.21 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| STEX | 13.68 (sign flip) | NTRT #25 -10.55; brief #26 +3.13 |
| HUBC | 12.03 (sign flip) | NTRT #25 -3.70; brief #26 +8.33 |
| CHGG | 11.24 (sign flip) | NTRT #25 +5.01; brief #26 -6.23 |
| INLF | 9.04 (sign flip) | NTRT #25 -3.19; brief #26 +5.85; pre-open #92a +5.85 |
| SDA | 7.99 (sign flip) | NTRT #25 +4.26; brief #26 -3.73 |
| TPST | 34.79 | NTRT #25 +55.21; brief #26 +20.42; pre-open #92a +20.42 |
| SRTM | 12.64 | NTRT #25 +51.04; brief #26 +63.68; pre-open #92a +63.68 |
| CRMT | 7.66 | NTRT #25 -7.49; brief #26 -15.15; pre-open #92a -15.15 |
| TWG | 7.24 | NTRT #25 +23.18; brief #26 +30.42; pre-open #92a +30.42 |
| BAOS | 7.07 | NTRT #25 +3.18; brief #26 +10.25; pre-open #92a +10.25 |
| AMTX | 6.67 | NTRT #25 +10.48; brief #26 +3.81 |
| TDIC | 6.66 | NTRT #25 +17.78; brief #26 +24.44; pre-open #92a +24.44 |

... and 71 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| HIHO | 37.16 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TWG | 30.42 | NTRT #25: not published (not checked) | pre-open #92a |
| CHSN | 28.42 | NTRT #25: watchlist (not checked) | pre-open #92a |
| FCUV | 28.33 | NTRT #25: watchlist (not checked) | pre-open #92a |
| PSIG | 26.67 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TDIC | 24.44 | NTRT #25: not published (not checked) | pre-open #92a |
| CBRS | 21.56 | NTRT #25: Multiyear strategic collaboration with NVIDIA on disaggregated inference (GB300 NVL72 for  | earnings #15 |
| WHLR | 19.60 | NTRT #25: not published (not checked) | pre-open #92a |
| SRFM | 19.04 | NTRT #25: not published (not checked) | pre-open #92a |
| GLAS | 18.22 | NTRT #25: not published (not checked) | pre-open #92a |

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

