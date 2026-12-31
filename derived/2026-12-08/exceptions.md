# Exceptions — 2026-12-08

**Source:** derived read of the session's artifacts, `derived/2026-12-08/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-12-08 · 7 exception(s), 183 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| RBLX | 3 | screen, gap_brief, reminders |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ANNX | Annexon Inc | -30.98 | $445M |
| SENS | Senseonics Holdings Inc | +26.92 | $638M |
| FRHC | Freedom Holding Corp | +22.15 | $11.1B |
| MBX | MBX Biosciences Inc | -15.58 | $2.4B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-08-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| COGT | -30.86 |
| USNA | +20.92 |
| BKV | +15.12 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| CISO | 19.88 (sign flip) | NTRT #25 +8.86; brief #26 -11.02; pre-open #92a -11.02 |
| ZTG | 6.29 (sign flip) | NTRT #25 +4.68; brief #26 -1.61 |
| BGL | 6.02 (sign flip) | NTRT #25 -3.61; brief #26 +2.41 |
| AUID | 34.76 | NTRT #25 +71.81; brief #26 +37.05; pre-open #92a +40.18 |
| IMCC | 27.39 | NTRT #25 +30.80; brief #26 +58.19; pre-open #92a +45.27 |
| GUTS | 18.62 | NTRT #25 +8.82; brief #26 +27.44 |
| WFF | 15.45 | NTRT #25 -18.47; brief #26 -3.02; pre-open #92a -3.02 |
| BIAF | 12.10 | NTRT #25 +6.32; brief #26 +12.42; pre-open #92a +18.42 |
| SUNE | 9.03 | NTRT #25 -3.87; brief #26 -12.90 |
| STAK | 8.37 | NTRT #25 +25.62; brief #26 +32.02; pre-open #92a +33.99 |
| CETX | 7.33 | NTRT #25 +13.94; brief #26 +6.61 |
| DBI | 7.32 | NTRT #25 +15.12; brief #26 +10.98; earnings #15 +7.80; pre-open #92a +10.98 |

... and 91 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| AUID | 71.81 | NTRT #25: watchlist (not checked) | pre-open #92a |
| IMCC | 58.19 | NTRT #25: PR (Dec 8): SDI advanced into a formal defense sole-supplier evaluation in a European coun | pre-open #92a |
| SXTC | 31.32 | NTRT #25: Priced a $5M registered direct offering, 3.33M Class A shares or pre-funded warrants at $1 | pre-open #92a |
| COGT | 30.86 | NTRT #25: FDA imposed a REMS on bezuclastinib citing severe liver-injury risk; NDA review now likely | earnings #15 |
| JYD | 27.24 | NTRT #25: watchlist (not checked) | pre-open #92a |
| ABTS | 24.94 | NTRT #25: not published (not checked) | pre-open #92a |
| USNA | 24.88 | NTRT #25: Expects ~$180M pre-tax (~$159M net) proceeds from selling its Built Brands stake to Hershe | earnings #15 |
| MEGL | 21.90 | NTRT #25: not published (not checked) | pre-open #92a |
| STEM | 19.64 | NTRT #25: not published (not checked) | pre-open #92a |
| MBIO | 19.06 | NTRT #25: not published (not checked) | pre-open #92a |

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

