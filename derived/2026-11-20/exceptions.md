# Exceptions — 2026-11-20

**Source:** derived read of the session's artifacts, `derived/2026-11-20/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-11-20 · 11 exception(s), 86 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| IREN | 3 | gap_brief, options_flow, reactions |
| NTSK | 3 | screen, gap_brief, reactions |
| NUAI | 3 | screen, gap_brief, reactions |
| OKTA | 3 | screen, gap_brief, reactions |
| PANW | 3 | screen, gap_brief, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| VCX | Fundrise Innovation Fund LLC of Limited  | -19.61 | $503M |
| KEEL | Keel Infrastructure Corp | -19.36 | $852M |
| SHAZ | SharonAI Holdings Inc - Class A | -18.06 | $603M |
| RXT | Rackspace Technology Inc | -17.75 | $484M |
| KPLT | Katapult Holdings Inc | -17.70 | $643M |
| AEVA | Aeva Technologies Inc | -17.66 | $549M |
| AEHR | Aehr Test Systems | -16.90 | $1.3B |
| CIFR | Cipher Mining Inc | -16.13 | $2.3B |
| EROC | ERock Inc - Class A | -15.66 | $1.7B |
| TE | T1 Energy Inc | -15.50 | $321M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-11-20-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| CAPR | +15.01 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| NIVF | 17.72 (sign flip) | NTRT #25 -6.86; brief #26 +10.86; pre-open #92a +10.29 |
| FUFU | 14.27 (sign flip) | NTRT #25 -4.98; brief #26 +9.29; pre-open #92a +9.00 |
| CISO | 12.15 (sign flip) | NTRT #25 -3.31; brief #26 +8.84; pre-open #92a +8.84 |
| PODC | 8.75 (sign flip) | NTRT #25 +3.83; brief #26 -4.92 |
| FFAI | 7.38 (sign flip) | NTRT #25 -3.81; brief #26 +3.57; pre-open #92a +3.57 |
| NXAT | 61.65 | NTRT #25 +214.71; brief #26 +160.89; pre-open #92a +153.06 |
| SVRA | 22.80 | NTRT #25 -22.22; brief #26 +0.58; pre-open #92a +0.38 |
| MEDS | 11.24 | NTRT #25 +34.23; brief #26 +22.99; pre-open #92a +26.18 |
| UONE | 11.13 | NTRT #25 +14.56; brief #26 +3.43 |
| RAYA | 9.92 | NTRT #25 +36.88; brief #26 +46.80; pre-open #92a +44.15 |
| PARA | 9.32 | NTRT #25 +19.45; brief #26 +28.77; pre-open #92a +26.85 |
| VWAV | 9.29 | NTRT #25 +58.71; brief #26 +49.50; pre-open #92a +49.42 |

... and 62 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| BKHA | 67.44 | NTRT #25: watchlist (not checked) | pre-open #92a |
| RAYA | 46.80 | NTRT #25: watchlist (not checked) | pre-open #92a |
| GMEX | 27.32 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CAPR | 15.01 | NTRT #25: Positioning into the 22 Nov FDA PDUFA for deramiocel in Duchenne muscular dystrophy, pushe | earnings #15 |
| NUAI | 11.92 | NTRT #25: Resale registration (S-3, 16 Nov) covering 23.3M private-placement shares, with the Phase  | earnings #15, pre-open #92a |
| INTU | 9.94 | NTRT #25: Intuit cut its fiscal 2027 revenue outlook on a Credit Karma slowdown; the shares slid rou | pre-open #92a |
| AAOI | 9.07 | NTRT #25: A $550M at-the-market equity sale filed 17 Nov (a fourth programme this year) meets the op | earnings #15, pre-open #92a |
| HTZ | 8.94 | NTRT #25: Moody's cut Hertz to Caa1 on 16 Nov (2028 refi wall, $200M notes due Dec 2026); hawkish-Fe | pre-open #92a |
| SKYA | 7.50 | NTRT #25: Cash tender offer final results - 92.9% of common shares accepted at $3.00, ~$210M, leavin | earnings #15, pre-open #92a |
| BJ | 7.00 | NTRT #25: Q3 beat - adj EPS $1.73 vs $1.26, sales $6.28B, FY26 EPS guidance raised to $5.10-5.30 - b | pre-open #92a |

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

