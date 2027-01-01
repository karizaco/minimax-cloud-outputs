# Exceptions — 2026-12-29

**Source:** derived read of the session's artifacts, `derived/2026-12-29/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-29 · 3 exception(s), 58 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

Every scheduled slot either published or declined with a marker, and every artifact
describes its own status one way. 11 published artifact(s) declared degraded sources.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| CRML | 3 | screen, gap_brief, options_flow |
| SNDK | 3 | screen, gap_brief, options_flow |
| USAR | 3 | screen, gap_brief, options_flow |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| TWN | Taiwan Fund Inc | -25.24 | $307M |
| QSPC | Quantum Space Inc - Class A1 | +20.36 | $563M |
| ABUS | Arbutus Biopharma Corp | -18.21 | $482M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| SEED | 109.69 (sign flip) | NTRT #25 +105.77; brief #26 -3.92 |
| DLXY | 15.89 (sign flip) | NTRT #25 -3.74; brief #26 +12.15 |
| SAGT | 11.53 (sign flip) | NTRT #25 +7.29; brief #26 -4.24 |
| NUR | 6.41 (sign flip) | NTRT #25 +3.24; brief #26 -3.17; pre-open #92a -3.17 |
| LZM | 19.57 | NTRT #25 +6.37; brief #26 +13.92; earnings #15 +25.94; pre-open #92a +15.48 |
| FOFO | 17.13 | NTRT #25 +31.19; brief #26 +47.43; pre-open #92a +48.32 |
| RMSG | 12.16 | NTRT #25 +50.06; brief #26 +62.22; pre-open #92a +60.33 |
| JEM | 11.31 | NTRT #25 +11.67; brief #26 +22.98; pre-open #92a +20.96 |
| AURE | 9.63 | NTRT #25 +4.23; brief #26 +13.86 |
| NTCL | 6.71 | NTRT #25 -7.26; brief #26 -13.97 |
| GYGY | 6.41 | NTRT #25 +13.78; brief #26 +7.37 |
| SGLY | 6.10 | NTRT #25 +18.07; brief #26 +24.17; pre-open #92a +22.51 |

... and 40 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| FOFO | 48.32 | NTRT #25: Immediate suspension of sales under its at-the-market equity offering program (Dec 29) | pre-open #92a |
| NIVF | 19.20 | NTRT #25: 1-for-200 reverse stock split effective Dec 28, 2026 | pre-open #92a |
| XRX | 10.12 | NTRT #25: Cyber-attack fears are reviving demand for paper records; retail buying and short covering | pre-open #92a |
| GPRO | 7.37 | NTRT #25: Streamer 'TOGI' Stoffer's stake drove a +25.9% Monday and a five-session +95.3%; sharehold | pre-open #92a |
| IONQ | 6.90 | NTRT #25: Added to the S&P MidCap 400, replacing Equitable Holdings, effective Jan 4 (Barron's, Dec  | earnings #15 |
| LAES | 5.92 | NTRT #25: Commits $100M for US expansion, including $50M into quantum technologies (Dec 29) | pre-open #92a |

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

