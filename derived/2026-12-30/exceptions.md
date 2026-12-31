# Exceptions — 2026-12-30

**Source:** derived read of the session's artifacts, `derived/2026-12-30/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-12-30 · 6 exception(s), 114 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 16:05 | Earnings bell read | missing | no artifact and no skip marker |
| 16:30 | International EOD | missing | no artifact and no skip marker |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 11 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| CRML | 3 | gap_brief, options_flow, reactions |
| IONQ | 3 | screen, options_flow, reactions |
| USAR | 3 | screen, gap_brief, options_flow |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| IRLA | IRulya Therapeutics Inc | -17.04 | $630M |
| NUAI | New Era Energy & Digital Inc | -16.51 | $464M |
| FRMI | Fermi Inc | -16.35 | $1.1B |
| ALEC | Alector Inc | -16.11 | $411M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| CYCU | 22.91 (sign flip) | NTRT #25 -19.08; brief #26 +3.83 |
| CHSN | 17.84 (sign flip) | NTRT #25 -11.15; brief #26 +6.69 |
| PBM | 12.50 (sign flip) | NTRT #25 +7.07; brief #26 -5.43 |
| AIDX | 12.25 (sign flip) | NTRT #25 +5.39; brief #26 -6.86 |
| AQMS | 7.31 (sign flip) | NTRT #25 -3.31; brief #26 +4.00 |
| WETO | 5.38 (sign flip) | NTRT #25 +3.38; brief #26 -2.00 |
| SNSC | 17.27 | NTRT #25 +23.76; brief #26 +41.03; pre-open #92a +39.77 |
| AKAN | 12.42 | NTRT #25 +77.19; brief #26 +65.90; pre-open #92a +64.77 |
| OXBR | 12.24 | NTRT #25 +10.00; brief #26 +22.24; pre-open #92a +20.11 |
| XRPN | 9.88 | NTRT #25 +13.13; brief #26 +3.25 |
| RIME | 8.00 | NTRT #25 -16.00; brief #26 -8.17; pre-open #92a -8.00 |
| JLHL | 7.87 | NTRT #25 +28.24; brief #26 +32.59; earnings #15 +36.11; pre-open #92a +31.48 |

... and 48 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| SNSC | 41.03 | NTRT #25: watchlist (not checked) | pre-open #92a |
| LNKS | 39.22 | NTRT #25: watchlist (not checked) | pre-open #92a |
| SGLY | 37.94 | NTRT #25: Form 8-K (Dec 29): Nasdaq confirmed on Dec 28 that the stock is back above the $1.00 minim | pre-open #92a |
| WXM | 24.95 | NTRT #25: 6-K (Dec 22): issued 2,000,000 shares at $0.32 to settle a $640,000 advertising agreement | pre-open #92a |
| OXBR | 22.24 | NTRT #25: watchlist (not checked) | pre-open #92a |
| APWC | 22.08 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TAOP | 21.54 | NTRT #25: watchlist (not checked) | pre-open #92a |
| SXTC | 19.68 | NTRT #25: watchlist (not checked) | pre-open #92a |
| OLOX | 18.15 | NTRT #25: watchlist (not checked) | pre-open #92a |
| GMEX | 18.07 | NTRT #25: watchlist (not checked) | pre-open #92a |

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

