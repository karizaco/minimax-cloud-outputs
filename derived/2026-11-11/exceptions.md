# Exceptions — 2026-11-11

**Source:** derived read of the session's artifacts, `derived/2026-11-11/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-11-11 · 9 exception(s), 90 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| NBIS | 3 | gap_brief, options_flow, reactions |
| NVDA | 3 | gap_brief, options_flow, reactions |
| RGTI | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| AVTX | Avalo Therapeutics Inc | +18.85 | $456M |
| ETRA | Electra Therapeutics Inc | +18.27 | $373M |
| EQPT | Equipmentshare.Com Inc - Class A | +18.18 | $4.0B |
| REZI | Resideo Technologies Inc | +18.15 | $3.5B |
| BRCB | Black Rock Coffee Bar Inc - Class A | -17.12 | $438M |
| LGN | Legence Corp - Class A | +15.73 | $4.0B |
| BRUN | Boost Run Inc | +15.49 | $453M |
| PHAT | Phathom Pharmaceuticals Inc | +15.34 | $508M |
| AXGN | Axogen Inc | +15.21 | $3.2B |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| DPU | 17.55 (sign flip) | NTRT #25 +14.50; brief #26 -3.05 |
| UPC | 10.97 (sign flip) | NTRT #25 +6.45; brief #26 -4.52 |
| CHSN | 14.25 | NTRT #25 +33.62; brief #26 +47.87 |
| ALGS | 10.51 | NTRT #25 +4.28; brief #26 +14.79 |
| IMNN | 9.10 | NTRT #25 +5.45; brief #26 +14.55 |
| SPAI | 7.51 | NTRT #25 +3.41; brief #26 +10.92 |
| RCT | 7.49 | NTRT #25 +17.92; brief #26 +25.41 |
| RNTZ | 7.44 | NTRT #25 +12.42; brief #26 +19.86 |
| HUHU | 7.24 | NTRT #25 +36.04; brief #26 +43.28 |
| VIVK | 6.67 | NTRT #25 -18.09; brief #26 -11.42 |
| PLUR | 6.25 | NTRT #25 +9.82; brief #26 +3.57 |
| BRAI | 6.18 | NTRT #25 +11.80; brief #26 +5.62 |

... and 76 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| IREN | 7.81 | NTRT #25: AI-cloud read-through: +7.25% pre-market alongside CoreWeave and Nebius (CNBC, Nov 11) | earnings #15 |
| AMAT | 5.78 | pre-open #92a: AMATs upcoming earnings and guidance are a key focus, with traders looking for evidence th | earnings #15 |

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

