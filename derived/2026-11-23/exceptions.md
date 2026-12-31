# Exceptions — 2026-11-23

**Source:** derived read of the session's artifacts, `derived/2026-11-23/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-11-23 · 7 exception(s), 494 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| NVDA | 5 | screen, gap_brief, options_flow, reminders, reactions |
| IREN | 4 | screen, gap_brief, options_flow, reactions |
| SNDK | 4 | screen, gap_brief, options_flow, reactions |
| AMZN | 3 | options_flow, reminders, reactions |
| APLD | 3 | gap_brief, options_flow, reactions |
| CAPR | 3 | gap_brief, options_flow, reactions |
| GOOGL | 3 | options_flow, reminders, reactions |
| MSFT | 3 | options_flow, reminders, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| HPE-P-C | Hewlett Packard Enterprise Company | +18.73 | $64.0B |
| TWN | Taiwan Fund Inc | +16.74 | $412M |
| FWRD | Forward Air Corp | +15.85 | $637M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-11-23-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| CAPR | -74.57 |
| KYMR | +33.30 |
| KNOP | +23.22 |
| ZS | +19.98 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| MLSS | 12.67 (sign flip) | NTRT #25 -4.17; brief #26 +8.50 |
| NUR | 11.54 (sign flip) | NTRT #25 +6.41; brief #26 -5.13 |
| ONFO | 8.24 (sign flip) | NTRT #25 -5.42; brief #26 +2.82 |
| AZIO | 7.33 (sign flip) | NTRT #25 -5.08; brief #26 +2.25 |
| WETO | 62.38 | NTRT #25 +389.27; brief #26 +333.52; pre-open #92a +326.89 |
| GMEX | 39.95 | NTRT #25 +69.84; brief #26 +101.77; pre-open #92a +109.79 |
| INLF | 21.12 | NTRT #25 +4.53; brief #26 +25.00; pre-open #92a +25.65 |
| KYMR | 17.96 | NTRT #25 +15.34; brief #26 +29.70; earnings #15 +33.30; pre-open #92a +30.30 |
| TELO | 16.92 | NTRT #25 +23.24; brief #26 +6.32 |
| FFR | 16.64 | NTRT #25 +28.68; brief #26 +17.93; pre-open #92a +12.04 |
| ELPW | 15.87 | NTRT #25 -17.97; brief #26 -2.10 |
| SMX | 11.02 | NTRT #25 +10.74; brief #26 +21.13; pre-open #92a +21.76 |

... and 142 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| GMEX | 109.79 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CAPR | 75.22 | NTRT #25: FDA Complete Response Letter rejecting the Deramiocel BLA resubmission — a regulatory setb | earnings #15 |
| RSSS | 47.91 | NTRT #25: watchlist (not checked) | pre-open #92a |
| KYMR | 33.30 | NTRT #25: BROADEN2 Ph2b of KT-621 hit its primary endpoint: mid-dose 72% mean EASI reduction vs 27%  | earnings #15 |
| FFR | 28.68 | NTRT #25: watchlist (not checked) | pre-open #92a |
| GNLN | 27.99 | NTRT #25: watchlist (not checked) | pre-open #92a |
| NXAT | 24.25 | NTRT #25: watchlist (not checked) | pre-open #92a |
| KNOP | 23.77 | NTRT #25: Sponsor Knutsen NYK paid $12.50/unit for activist Astaris' stake (Form 4, Nov 20) and buyo | earnings #15, pre-open #92a |
| DWTX | 21.74 | NTRT #25: not checked (not published) | pre-open #92a |
| GOVX | 21.55 | NTRT #25: not checked (not published) | pre-open #92a |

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

