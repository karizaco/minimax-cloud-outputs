# Exceptions — 2026-11-09

**Source:** derived read of the session's artifacts, (no confirmation view for this session), the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-27 · **Covers:** session 2026-11-09 · 1 exception(s), 116 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

Every scheduled slot either published or declined with a marker, and every artifact
describes its own status one way. 0 published artifact(s) declared degraded sources.

## Names

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ITG | ITG Inc - Class A | +17.60 | $666M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| IONQ | 25.01 (sign flip) | brief #26 -1.59; pre-open #92a +23.42 |
| IREN | 23.90 (sign flip) | NTRT #25 -3.42; brief #26 -3.88; earnings #15 -3.33; pre-open #92a +20.02 |
| AXON | 20.99 (sign flip) | brief #26 +1.92; earnings #15 +2.81; pre-open #92a -18.18 |
| RGTI | 20.48 (sign flip) | brief #26 -1.19; pre-open #92a +19.29 |
| XELB | 13.19 (sign flip) | NTRT #25 -8.60; brief #26 +4.59 |
| RVSN | 11.15 (sign flip) | NTRT #25 +7.91; brief #26 -3.24 |
| CABR | 10.68 (sign flip) | NTRT #25 +6.86; brief #26 -3.82 |
| MNTK | 8.71 (sign flip) | NTRT #25 -5.13; brief #26 +3.58 |
| AMIX | 8.55 (sign flip) | NTRT #25 -3.29; brief #26 +5.26 |
| BMM | 7.61 (sign flip) | NTRT #25 -4.44; brief #26 +3.17 |
| VJET | 7.56 (sign flip) | NTRT #25 +3.63; brief #26 -3.93 |
| VRDN | 5.32 (sign flip) | NTRT #25 +3.78; gapper #08 -1.54 |

... and 95 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| IREN | 20.02 | pre-open #92a: Strong Q1 FY27 earnings with AI cloud revenue growth | earnings #15 |
| AXON | 18.18 | pre-open #92a: Axon Enterprise lowered its annual revenue growth forecast following Q3 earnings report | earnings #15 |
| VIR | 15.09 | NTRT #25: Phase 3 ECLIPSE-1 met all endpoints (79% of treated patients undetectable at 48 weeks); SO | pre-open #92a |
| MNDY | 10.16 | NTRT #25: Q3 revenue $377.5M, +19% YoY, record non-GAAP operating income $89.4M; Q4 revenue guided t | earnings #15 |
| KGS | 8.16 | NTRT #25: Q3 record adjusted EBITDA $224.5M (+28.5% YoY) on $401.8M revenue; FY26 adjusted EBITDA gu | earnings #15 |
| NRG | 7.58 | NTRT #25: Agreed to sell six natural-gas plants (4.9 GW) to LS Power for $4B cash at 8.0x 2027 EV/ad | earnings #15 |
| QXO | 7.53 | NTRT #25: Preliminary Q3 net sales ~$4.90B (+79% YoY on Kodiak and TopBuild) and adjusted EBITDA ~$5 | pre-open #92a |
| SGI | 6.87 | NTRT #25: Q3 net sales +10.8% to $2.35B with adjusted EPS $1.04 vs $1.05 est, but FY26 adjusted EPS  | earnings #15 |
| NVDA | 5.45 | NTRT #25: Board opened an investigation into whether CEO Jensen Huang was the target of a foreign in | earnings #15 |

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

