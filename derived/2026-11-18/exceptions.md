# Exceptions — 2026-11-18

**Source:** derived read of the session's artifacts, `derived/2026-11-18/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-18 · 0 exception(s), 113 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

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
| BRBR | 3 | screen, gap_brief, reactions |
| TJX | 3 | gap_brief, reminders, reactions |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| FCHL | 19.00 (sign flip) | NTRT #25 -5.78; brief #26 +13.22 |
| LINK | 17.50 (sign flip) | NTRT #25 -6.07; brief #26 +11.43 |
| NMTC | 14.46 (sign flip) | NTRT #25 +6.51; brief #26 -7.95 |
| FRMM | 11.95 (sign flip) | NTRT #25 +8.53; brief #26 -3.42 |
| PRE | 11.84 (sign flip) | NTRT #25 -8.14; brief #26 +3.70 |
| DUKR | 11.39 (sign flip) | NTRT #25 +8.23; brief #26 -3.16; pre-open #92a -3.16 |
| DBGI | 10.07 (sign flip) | NTRT #25 +7.03; brief #26 -2.47; pre-open #92a -3.04 |
| RAIN | 6.61 (sign flip) | NTRT #25 +4.72; brief #26 -1.89 |
| HIHO | 29.27 | NTRT #25 +44.72; brief #26 +16.17; pre-open #92a +15.45 |
| INLF | 19.87 | NTRT #25 +21.91; brief #26 +41.78; pre-open #92a +35.78 |
| ICCM | 16.48 | NTRT #25 +16.48; brief #26 +0.00 |
| BRBR | 11.45 | NTRT #25 +20.44; brief #26 +13.08; earnings #15 +8.99; pre-open #92a +13.08 |

... and 82 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| HIHO | 44.72 | NTRT #25: Q2 FY27 net sales $2.44M, +107% YoY, gross profit $907K +201% (37.2% margin) and operating | pre-open #92a |
| INLF | 41.78 | NTRT #25: Subsidiary Ewatt signed six-axis robot purchase/sales deals with 10 partners worth more th | pre-open #92a |
| ZNB | 35.05 | NTRT #25: watchlist (not checked) | pre-open #92a |
| GDHG | 22.25 | NTRT #25: watchlist (not checked) | pre-open #92a |
| BRBR | 20.44 | NTRT #25: Q4 FY26 revenue $692M (+6.8%) beat the ~$658M estimate but adj EPS $0.22 missed $0.23; FY2 | pre-open #92a |
| LICN | 19.55 | NTRT #25: Announced the effective date of a 1-for-100 reverse split (split-adjusted trading 19 Nov,  | pre-open #92a |
| SMTK | 15.03 | NTRT #25: Gives back the 17 Nov +66% close on no new news; its 13 Nov 10-Q flags that cash will not  | pre-open #92a |
| CLRO | 15.02 | NTRT #25: Closed a $2.76M private placement on 17 Nov: 688,885 shares at $4.00, with 10% owner First | pre-open #92a |
| GLBE | 14.09 | NTRT #25: Q3 revenue +42% to $314.1M and adj EPS $0.47 vs $0.22 est with FY guidance raised, but gro | pre-open #92a |
| AZI | 13.09 | NTRT #25: Closed a $12.75M senior secured convertible note on 17 Nov (9.25% interest, 4% OID, conver | pre-open #92a |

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

