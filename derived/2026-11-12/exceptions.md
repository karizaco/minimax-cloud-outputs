# Exceptions — 2026-11-12

**Source:** derived read of the session's artifacts, `derived/2026-11-12/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-11-12 · 1 exception(s), 104 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| NBIS | 5 | screen, gap_brief, options_flow, reminders, reactions |
| CRWV | 4 | screen, gap_brief, options_flow, reactions |
| FPS | 3 | screen, gap_brief, reactions |
| NVDA | 3 | gap_brief, options_flow, reactions |
| SNDK | 3 | screen, gap_brief, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| EMAT | Evolution Metals & Technologies Corp | -19.18 | $587M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| POAS | 64.95 | NTRT #25 +162.57; brief #26 +97.62 |
| PARA | 20.61 | NTRT #25 +79.25; brief #26 +58.64 |
| KYTX | 14.64 | brief #26 +21.09; pre-open #92a +6.45 |
| BMGL | 11.80 | NTRT #25 -12.18; brief #26 -23.98 |
| TWST | 9.63 | NTRT #25 -15.89; brief #26 -6.26; earnings #15 -8.23; pre-open #92a -6.26 |
| MERC | 8.42 | NTRT #25 +13.85; brief #26 +5.43 |
| NIQ | 8.29 | NTRT #25 -10.73; brief #26 -19.02 |
| XXII | 7.60 | NTRT #25 -16.03; brief #26 -8.43 |
| DPC | 6.66 | NTRT #25 +6.98; earnings #15 +13.64 |
| LICN | 6.07 | NTRT #25 -12.62; brief #26 -6.55 |
| DBGI | 5.88 | NTRT #25 +36.89; brief #26 +31.01 |
| SES | 5.36 | NTRT #25 -9.76; brief #26 -4.40 |

... and 47 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| CDNL | 41.63 | NTRT #25: Q3 loss $0.21/sh vs $0.41 est; adj EBITDA margin 4.2% vs 17.5%; FY26 guidance withdrawn; H | pre-open #92a |
| PSFE | 26.69 | NTRT #25: Q3 net loss $247.5M incl $203.3M goodwill impairment; adj EBITDA $105.7M -17% | pre-open #92a |
| TWST | 15.89 | NTRT #25: FQ4 revenue $126.6M +28%; FY26 revenue a record $459.4M; FY27 guidance $550-560M | earnings #15, pre-open #92a |
| NBIS | 14.34 | NTRT #25: Q3 revenue $980.8M beat, but FY26 capex guided to $27B and FY27 capex $40-45B vs ~$28.8B e | earnings #15 |
| CTVA | 12.52 | NTRT #25: Q3 net loss $570M ($0.85/sh); pro forma organic sales -9%; FY26 adj EBITDA cut to $1.10-1. | pre-open #92a |
| CRWV | 10.37 | NTRT #25: gives back Wednesday's +25% as the Nvidia board weighs Huang's exit; seeking a $4B investm | earnings #15 |
| FIGR | 9.34 | NTRT #25: Q3 marketplace volume $5.8B +135% YoY; net revenue $287M +84%; adj EBITDA $164M +91% | pre-open #92a |
| NVDA | 9.29 | NTRT #25: WSJ reports the board is preparing to oust CEO Jensen Huang; pre-market -9.3%, market cap  | earnings #15 |
| YETI | 8.62 | NTRT #25: Q3 revenue $509.4M missed the $523M estimate; FY26 sales growth cut to ~6% and adj EPS to  | earnings #15 |
| UCTT | 7.86 | NTRT #25: not published (not checked) | earnings #15 |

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

