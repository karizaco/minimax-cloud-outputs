# Exceptions — 2026-11-06

**Source:** derived read of the session's artifacts, `derived/2026-11-06/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-30 · **Covers:** session 2026-11-06 · 1 exception(s), 240 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| IREN | 3 | gap_brief, options_flow, reactions |
| MRNA | 3 | screen, reminders, reactions |
| MU | 3 | gap_brief, options_flow, reactions |
| NVDA | 3 | options_flow, reminders, reactions |
| WULF | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| CGON | Cg Oncology Inc | +17.27 | $6.7B |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| RKTO | 10.77 (sign flip) | NTRT #25 +5.72; brief #26 -5.05; pre-open #92a -5.05 |
| VEEA | 6.46 (sign flip) | NTRT #25 -3.12; pre-open #92a +3.34 |
| VIVK | 77.65 | NTRT #25 +95.22; brief #26 +17.57; pre-open #92a +17.57 |
| DBGI | 33.64 | NTRT #25 +59.62; brief #26 +93.26; pre-open #92a +93.26 |
| SXTP | 19.73 | NTRT #25 -29.16; brief #26 -9.43 |
| CIIT | 14.84 | NTRT #25 +60.00; brief #26 +74.84; pre-open #92a +74.84 |
| INDI | 11.81 | NTRT #25 +23.99; brief #26 +12.18; pre-open #92a +12.18 |
| IMTE | 11.71 | NTRT #25 +5.79; brief #26 +17.50; pre-open #92a +17.50 |
| INLX | 10.20 | NTRT #25 +5.97; brief #26 +16.17 |
| RIME | 9.49 | NTRT #25 +3.95; brief #26 +13.44; pre-open #92a +13.44 |
| SNT | 8.49 | NTRT #25 +26.92; brief #26 +18.43; pre-open #92a +18.43 |
| STAK | 8.38 | NTRT #25 +13.41; brief #26 +5.03; pre-open #92a +5.03 |

... and 130 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| ABNB | 14.32 | NTRT #25: Q3 earnings and revenue beat with a raised full-year outlook — https://finance.yahoo.com/m | earnings #15 |
| SITM | 13.66 | NTRT #25: Chip-stock rebound after Thursday's selloff; SiTime +11% premarket — https://news.openbell | earnings #15 |
| DIOD | 12.93 | NTRT #25: Q3 record revenue $533M, +35.8% YoY, gross margin up about 500bp to 36.1% — https://www.st | earnings #15 |
| LRCX | 12.79 | NTRT #25: not published (not checked) | earnings #15 |
| FLY | 12.36 | NTRT #25: Firefly signed a rocket-engine deal worth more than $1.3B with AST SpaceMobile — https://f | earnings #15 |
| WULF | 12.30 | NTRT #25: Q3 revenue $76.2M beat the consensus by 22% as HPC hosting scaled; reported before the ope | earnings #15 |
| CIFR | 12.07 | NTRT #25: not published (not checked) | earnings #15 |
| OKLO | 11.61 | NTRT #25: Q3 2026 results and business update out before the open, plus a US Forged Rings manufactur | earnings #15 |
| CRDO | 11.46 | NTRT #25: not published (not checked) | earnings #15 |
| PENG | 11.36 | NTRT #25: not published (not checked) | earnings #15 |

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

