# Exceptions — 2026-12-03

**Source:** derived read of the session's artifacts, `derived/2026-12-03/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-27 · **Covers:** session 2026-12-03 · 16 exception(s), 270 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| LAES | 4 | screen, gap_brief, options_flow, reactions |
| AI | 3 | gap_brief, options_flow, reactions |
| BMNR | 3 | gap_brief, options_flow, reactions |
| CLSK | 3 | gap_brief, options_flow, reactions |
| MARA | 3 | gap_brief, options_flow, reactions |
| MSTR | 3 | gap_brief, options_flow, reactions |
| QBTS | 3 | gap_brief, options_flow, reactions |
| QNT | 3 | screen, gap_brief, reactions |
| RGTI | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| BBTX | Bambusa Therapeutics Inc | +21.10 | $793M |
| KPLT | Katapult Holdings Inc | +19.78 | $750M |
| LVWR | LiveWire Group Inc | -18.35 | $371M |
| LSCC | Lattice Semiconductor Corp | +18.13 | $20.5B |
| RSI | Rush Street Interactive Inc - Class A | +17.90 | $3.0B |
| SAIL | Sailpoint Inc | +17.65 | $15.6B |
| PHR | Phreesia Inc | -17.39 | $638M |
| BLZE | Backblaze Inc - Class A | +16.24 | $616M |
| DXCM | Dexcom Inc | -15.92 | $27.0B |
| QLYS | Qualys Inc | +15.39 | $8.4B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-03-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| LAES | +44.19 |
| ARQQ | +43.12 |
| ASST | -19.13 |
| MSTR | -18.66 |
| GLXY | -16.96 |
| COIN | -15.09 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| LBGJ | 20.56 (sign flip) | brief #26 -15.00; pre-open #92a +5.56 |
| SLXN | 16.29 (sign flip) | brief #26 -9.52; pre-open #92a +6.77 |
| INMB | 11.45 (sign flip) | NTRT #25 -4.27; brief #26 +7.18 |
| MEGL | 9.10 (sign flip) | NTRT #25 +6.74; brief #26 -2.36 |
| GELS | 7.80 (sign flip) | NTRT #25 +3.65; brief #26 -4.15 |
| REKR | 6.23 (sign flip) | NTRT #25 -3.16; brief #26 +2.79; pre-open #92a +3.07 |
| QXL | 75.00 | NTRT #25 +209.50; brief #26 +215.00; pre-open #92a +140.00 |
| INV | 62.68 | NTRT #25 +5.30; brief #26 +67.98 |
| QTEX | 18.81 | NTRT #25 +15.67; brief #26 +26.63; pre-open #92a +7.82 |
| GIXI | 17.80 | NTRT #25 +19.09; brief #26 +36.89 |
| WQEY | 16.38 | NTRT #25 +32.47; brief #26 +26.28; pre-open #92a +42.66 |
| PAVS | 16.07 | NTRT #25 +16.43; brief #26 +0.36 |

... and 197 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| QXL | 215.00 | NTRT #25: watchlist (not checked) | pre-open #92a |
| CCTG | 64.04 | NTRT #25: watchlist (not checked) | pre-open #92a |
| LAES | 44.19 | NTRT #25: Shipping QS7001 post-quantum evaluation kits as US industry urges a faster shift; first am | earnings #15 |
| ARQQ | 43.26 | NTRT #25: Quantum-safe encryption read-across: the NSA and major tech firms renewed the call to migr | earnings #15 |
| BLBD | 24.27 | NTRT #25: Record FY26 results, but the adjusted EBITDA margin fell to 14.0% from 15.0%; Needham cut  | pre-open #92a |
| VSXY | 20.83 | NTRT #25: Missed the Q3 EPS estimate and is sunsetting the Adore Me brand, even as FY26 sales guidan | pre-open #92a |
| AI | 19.78 | NTRT #25: Withdrew its FY27 revenue forecast of $210-240M as the shift to the C3 Code model makes re | pre-open #92a |
| ASST | 19.13 | NTRT #25: Bitcoin slump drags the treasury vehicle; the stock trades with the crypto complex (GuruFo | earnings #15, pre-open #92a |
| MSTR | 18.66 | NTRT #25: Bitcoin crashed ~13% overnight on an encryption alert; the 852,500 BTC now sits below cost | earnings #15 |
| GLXY | 16.96 | NTRT #25: Bitcoin plunges on AI/encryption fears; Galaxy slides with the crypto complex (GuruFocus,  | earnings #15, pre-open #92a |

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

