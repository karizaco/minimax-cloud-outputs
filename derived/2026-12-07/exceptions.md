# Exceptions — 2026-12-07

**Source:** derived read of the session's artifacts, `derived/2026-12-07/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-30 · **Covers:** session 2026-12-07 · 6 exception(s), 103 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| IONQ | 3 | gap_brief, options_flow, reactions |
| QBTS | 3 | gap_brief, options_flow, reactions |
| RBLX | 3 | screen, reminders, reactions |
| RGTI | 3 | gap_brief, options_flow, reactions |
| SNDK | 3 | gap_brief, options_flow, reactions |
| TSLA | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| XTND | Xtend AI Robotics Inc | +33.70 | $673M |
| CD | Chaince DigitalHoldings Inc | +29.95 | $549M |
| BLSM | BlossomHill Therapeutics Inc. | -19.71 | $367M |
| KPLT | Katapult Holdings Inc | +17.54 | $842M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-07-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| MOD | +47.23 |
| EPRX | -44.82 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| VNTG | 12.76 (sign flip) | NTRT #25 -3.25; brief #26 +9.51 |
| PSIG | 10.29 (sign flip) | NTRT #25 -7.41; brief #26 +2.88; pre-open #92a +2.88 |
| DAIC | 9.38 (sign flip) | NTRT #25 +5.21; brief #26 -4.17 |
| SUGP | 9.25 (sign flip) | NTRT #25 -4.60; brief #26 +4.65; pre-open #92a +4.65 |
| DDC | 8.10 (sign flip) | NTRT #25 -4.50; brief #26 +3.60; pre-open #92a +3.60 |
| CLIK | 7.05 (sign flip) | NTRT #25 -6.04; brief #26 +1.01 |
| ABR | 5.97 (sign flip) | NTRT #25 -3.36; brief #26 +2.61; pre-open #92a +2.61 |
| YMAT | 98.21 | NTRT #25 +28.80; brief #26 +92.41; pre-open #92a +127.01 |
| POAS | 29.11 | NTRT #25 +80.14; brief #26 +52.73; pre-open #92a +51.03 |
| EPRX | 25.99 | NTRT #25 -70.81; brief #26 -62.36; earnings #15 -44.82; pre-open #92a -61.72 |
| SXTC | 17.72 | NTRT #25 +40.57; brief #26 +55.71; pre-open #92a +58.29 |
| INTZ | 16.19 | NTRT #25 +10.38; brief #26 +25.52; pre-open #92a +26.57 |

... and 75 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| EPRX | 70.81 | NTRT #25: Filed a 6-K with the SEC on 2026-12-07 (tape) | earnings #15 |
| TWG | 64.66 | NTRT #25: watchlist (not checked) | pre-open #92a |
| SXTC | 58.29 | NTRT #25: watchlist (not checked) | pre-open #92a |
| RETO | 50.61 | NTRT #25: watchlist (not checked) | pre-open #92a |
| MOD | 48.03 | NTRT #25: Samsung in advanced talks to acquire Modexus Solutions for ~$15B incl. debt (Bloomberg, De | earnings #15 |
| BHF | 16.63 | NTRT #25: Terminated its merger agreement with an Aquarian Capital affiliate over funding uncertaint | earnings #15, pre-open #92a |
| CYPH | 9.28 | NTRT #25: Closed a $7.95M Morristown, TN data-centre purchase (Dec 4) | pre-open #92a |
| TSLA | 8.78 | NTRT #25: Called off merger talks with SpaceX over price and other terms (SEC filing, Dec 7) | earnings #15 |
| LAES | 8.64 | NTRT #25: Listed on Euronext Growth Paris at a EUR 458M market cap (Dec 7); also updating its Quinte | earnings #15, pre-open #92a |
| FRHC | 8.40 | NTRT #25: CEO says there is a good chance of settling with the SEC (Dec 7) while a possible chairman | earnings #15, pre-open #92a |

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

