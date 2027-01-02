# Exceptions — 2026-11-13

**Source:** derived read of the session's artifacts, `derived/2026-11-13/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-13 · 0 exception(s), 110 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| AMD | 3 | screen, options_flow, reactions |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| FCHL | 20.68 (sign flip) | NTRT #25 -7.11; brief #26 +13.57 |
| ATXG | 11.24 (sign flip) | NTRT #25 -7.42; brief #26 +3.82 |
| DRMA | 9.52 (sign flip) | NTRT #25 +4.39; brief #26 -5.13 |
| ZTG | 9.22 (sign flip) | NTRT #25 -5.53; brief #26 +3.69 |
| TXMD | 7.70 (sign flip) | NTRT #25 -3.30; brief #26 +4.40 |
| THRY | 6.58 (sign flip) | NTRT #25 +3.58; brief #26 -3.00 |
| FCUV | 59.37 | NTRT #25 +93.37; brief #26 +34.00; pre-open #92a +39.00 |
| OWLT | 28.15 | NTRT #25 -45.90; brief #26 -17.75 |
| EUDA | 23.74 | NTRT #25 -27.85; brief #26 -4.11 |
| RAIN | 9.16 | NTRT #25 +9.80; brief #26 +18.96; pre-open #92a +17.75 |
| SLSN | 8.80 | NTRT #25 +21.01; brief #26 +28.71; pre-open #92a +29.81 |
| OPTT | 8.78 | NTRT #25 -45.96; brief #26 -37.18; pre-open #92a -37.20 |

... and 83 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| NPCE | 43.01 | NTRT #25: Q3 revenue $23.1M missed the $27.1M consensus; FY26 revenue guidance cut to $91-92M from $ | pre-open #92a |
| LFTO | 25.07 | NTRT #25: Q3 revenue $238M (+32%) and adj EBITDA $145M beat; Q4 guided $244-249M; Freedom Capital up | pre-open #92a |
| DGXX | 19.26 | NTRT #25: Q3 revenue $12.25M, +85% q/q; AI revenue $5.66M, +400% q/q (46% of sales); 2027 run-rate t | pre-open #92a |
| VIR | 16.67 | NTRT #25: $150M follow-on priced at $10.00 a share, a 17.5% discount to the $12.12 close (15M shares | pre-open #92a |
| SES | 12.21 | NTRT #25: Q3 revenue $6.6M (+31% q/q), net loss narrowed to $13.4M; Chungju drone-cell line ramped t | pre-open #92a |
| HAWK | 12.13 | NTRT #25: Q3 revenue $59.3M (+84%), adj EBITDA $13.3M; 2026 guidance raised to $225-227M; $135M of c | pre-open #92a |
| YSS | 11.82 | NTRT #25: Q3 EPS -$5.99 vs -$0.23 est; $749.7M goodwill impairment on revenue cuts; Q3 revenue -7% t | pre-open #92a |
| FLO | 11.81 | NTRT #25: Q3 revenue -4.7% to $1.169B and adj EPS $0.10 vs $0.15 est; FY26 adj EPS guidance cut to $ | pre-open #92a |
| SBC | 10.11 | NTRT #25: Q3 revenue $58.6M (+35%) vs $48.9M est, adj EPS $0.15 vs $0.12; also a minority investment | pre-open #92a |
| RZLT | 9.82 | NTRT #25: Phase 3 upLIFT hit its primary endpoint (13 of 16 responders); priced a ~$100M offering at | pre-open #92a |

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

