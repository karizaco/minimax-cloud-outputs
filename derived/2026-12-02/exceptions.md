# Exceptions — 2026-12-02

**Source:** derived read of the session's artifacts, `derived/2026-12-02/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-12-02 · 6 exception(s), 176 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

Every scheduled slot either published or declined with a marker, and every artifact
describes its own status one way. 1 published artifact(s) declared degraded sources.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| RKT | 4 | gap_brief, options_flow, reminders, reactions |
| BE | 3 | screen, gap_brief, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ASPI | ASP Isotopes Inc | +51.88 | $373M |
| CBIO | Crescent Biopharma Inc. Common Stock | +23.45 | $984M |
| SMMT | Summit Therapeutics Inc | +17.93 | $22.1B |
| LVWR | LiveWire Group Inc | +17.49 | $425M |
| METC | Ramaco Resources Inc - Class A | +15.82 | $464M |
| UMAC | Unusual Machines Inc | +15.53 | $634M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| CPOP | 20.73 (sign flip) | NTRT #25 -12.44; brief #26 +8.29 |
| CJMB | 17.86 (sign flip) | NTRT #25 +9.78; brief #26 -8.08; pre-open #92a -8.08 |
| MDXH | 16.22 (sign flip) | NTRT #25 -12.59; brief #26 +3.63 |
| OBAI | 7.51 (sign flip) | NTRT #25 +4.06; brief #26 -3.45 |
| AGRZ | 7.11 (sign flip) | NTRT #25 -5.08; brief #26 +2.03 |
| FRTT | 4.38 (sign flip) | NTRT #25 +3.04; brief #26 -1.34 |
| VGAS | 49.06 | NTRT #25 +206.37; brief #26 +159.31; pre-open #92a +157.31 |
| JEM | 19.60 | NTRT #25 +39.99; brief #26 +59.59; pre-open #92a +58.66 |
| EZGO | 16.92 | NTRT #25 +80.64; brief #26 +92.74; pre-open #92a +97.56 |
| FFAI | 16.58 | NTRT #25 +5.94; brief #26 +14.18; pre-open #92a +22.52 |
| BSIN | 14.16 | NTRT #25 +34.30; brief #26 +20.14; pre-open #92a +21.88 |
| ATHR | 10.21 | NTRT #25 +7.48; brief #26 +17.69 |

... and 81 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| TWG | 253.16 | NTRT #25: watchlist (not checked) | pre-open #92a |
| BYAH | 65.07 | NTRT #25: watchlist (not checked) | pre-open #92a |
| IMCC | 44.78 | NTRT #25: watchlist (not checked) | pre-open #92a |
| INV | 37.55 | NTRT #25: watchlist (not checked) | pre-open #92a |
| FFAI | 22.52 | NTRT #25: not checked (not published in this brief) | pre-open #92a |
| ZNB | 21.68 | NTRT #25: not checked (not published in this brief) | pre-open #92a |
| LGCL | 20.33 | NTRT #25: watchlist (not checked) | pre-open #92a |
| NAK | 19.46 | NTRT #25: Alaska court ruling on the Pebble EPA veto (Dec 1): both summary-judgment motions granted  | pre-open #92a |
| INHD | 18.53 | NTRT #25: not checked (not published in this brief) | pre-open #92a |
| CXM | 17.80 | NTRT #25: Q3 FY27 revenue $215.5M, down 2% YoY; Q4 revenue guided to $214-215M and FY27 subscription | pre-open #92a |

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

