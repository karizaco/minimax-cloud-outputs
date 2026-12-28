# Exceptions — 2026-11-24

**Source:** derived read of the session's artifacts, `derived/2026-11-24/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-11-24 · 11 exception(s), 113 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| NVDA | 4 | screen, gap_brief, options_flow, reactions |
| ADI | 3 | gap_brief, reminders, reactions |
| APLD | 3 | screen, options_flow, reactions |
| CRWV | 3 | screen, options_flow, reactions |
| DELL | 3 | screen, reminders, reactions |
| DLTR | 3 | gap_brief, reminders, reactions |
| FLNC | 3 | gap_brief, options_flow, reactions |
| HPE | 3 | gap_brief, options_flow, reactions |
| IREN | 3 | gap_brief, options_flow, reactions |
| MXL | 3 | screen, gap_brief, reactions |
| NBIS | 3 | screen, options_flow, reactions |
| SMTC | 3 | screen, gap_brief, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| LVWR | LiveWire Group Inc | +85.71 | $378M |
| AMBA | Ambarella Inc | -54.28 | $1.1B |
| CD | Chaince DigitalHoldings Inc | +30.38 | $647M |
| GDRX | GoodRx Holdings Inc - Class A | +25.08 | $1.3B |
| PHAT | Phathom Pharmaceuticals Inc | +22.15 | $468M |
| VSTM | Verastem Inc | +20.47 | $1.0B |
| TROX | Tronox Holdings plc - Class A | +19.88 | $314M |
| MPLT | MapLight Therapeutics Inc | +18.52 | $320M |
| ENTG | Entegris Inc | -18.51 | $17.7B |
| VCX | Fundrise Innovation Fund LLC of Limited  | +17.88 | $590M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-11-24-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| SHOE | -23.47 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| FTHM | 18.68 (sign flip) | NTRT #25 -11.81; brief #26 +6.87 |
| ACRS | 11.05 (sign flip) | NTRT #25 +4.82; brief #26 -6.23; pre-open #92a -6.23 |
| CYCU | 11.03 (sign flip) | NTRT #25 +3.07; brief #26 -7.96 |
| MMA | 10.53 (sign flip) | NTRT #25 +3.87; brief #26 -6.66 |
| RKTO | 9.84 (sign flip) | NTRT #25 +5.52; brief #26 -4.32 |
| DCGO | 6.73 (sign flip) | NTRT #25 -3.38; brief #26 +3.35; pre-open #92a +3.35 |
| YFOR | 17.33 | NTRT #25 +48.40; brief #26 +31.07; pre-open #92a +31.07 |
| ONFO | 8.78 | NTRT #25 +3.06; brief #26 +11.84; pre-open #92a +11.84 |
| FLNC | 6.05 | NTRT #25 +22.89; brief #26 +18.16; earnings #15 +16.84; pre-open #92a +18.16 |
| AZIO | 6.02 | NTRT #25 -6.19; brief #26 -0.17 |
| AGMH | 5.75 | NTRT #25 -10.01; brief #26 -4.26 |
| BSEM | 5.48 | NTRT #25 +4.25; brief #26 +9.73 |

... and 85 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| FGL | 54.01 | NTRT #25: watchlist (not checked) | pre-open #92a |
| YFOR | 48.40 | NTRT #25: watchlist (not checked) | pre-open #92a |
| SHOE | 23.47 | NTRT #25: Q3 net sales $280.0M vs $297.2M, gross margin -570bps, $18.0M goodwill impairment; FY26 ad | earnings #15 |
| DKS | 17.50 | NTRT #25: Q3 net sales $5.13B +23.2%, adj EPS $1.94; FY26 adj EPS guidance raised to $11.45-$12.30 | pre-open #92a |
| INSM | 14.59 | NTRT #25: Sanofi to acquire INSM for $175/share cash ($41.0B) - a 46% premium to the Nov 18 close; b | earnings #15 |
| ADI | 12.88 | NTRT #25: Record Q4 revenue $4.37B +42%, adj EPS $4.06; Q1 FY27 adj EPS guided to $3.82 vs $3.88 con | pre-open #92a |
| ANF | 11.93 | NTRT #25: Record Q3 net sales $1.44B +11%, EPS $3.82 (+62%); FY EPS outlook raised to $13.70-$13.90 | pre-open #92a |
| SMTC | 11.84 | NTRT #25: Record Q3 sales $423.0M +58%, adj EPS $1.17; sold off on the Q4 outlook and the pending ce | pre-open #92a |
| OPTU | 9.93 | NTRT #25: Skipped $102.5M interest payment Nov 16 amid talks on a $22B balance-sheet restructuring;  | pre-open #92a |
| MXL | 8.39 | NTRT #25: Giving back Monday's +22% Nvidia-led chip rally; no MaxLinear-specific news | earnings #15, pre-open #92a |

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

