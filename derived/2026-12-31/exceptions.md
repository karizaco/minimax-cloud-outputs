# Exceptions — 2026-12-31

**Source:** derived read of the session's artifacts, `derived/2026-12-31/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-31 · 8 exception(s), 18 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 22:30 | Post-market brief | missing | no artifact and no skip marker |
| 08:00 | Earnings reactions | late | 136 min after the slot |
| 08:30 | Pre-market brief | late | labelled late |
| 08:30 | Pre-open feed 08:30 | late | 109 min after the slot |
| 08:34 | Pre-market gapper | late | 209 min after the slot |
| 08:45 | NTRT gap brief | late | 157 min after the slot |
| 09:20 | Brief refresh 09:20 | late | 68 min after the slot |
| 09:45 | Focus RVOL | late | labelled late |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 11 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| JLHL | 3 | screen, gap_brief, reactions |
| MSTR | 3 | gap_brief, options_flow, reactions |
| RBRK | 3 | screen, gap_brief, reactions |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| WNW | 74.15 | NTRT #25: No dated catalyst confirmed: no filing since the Dec 2 6-K/424B5, two Nasdaq volatility ha | pre-open #92a |
| VIVK | 73.20 | NTRT #25: watchlist (not checked) | pre-open #92a |
| UZX | 43.14 | NTRT #25: watchlist (not checked) | pre-open #92a |
| JEM | 41.67 | NTRT #25: watchlist (not checked) | pre-open #92a |
| DFLI | 31.50 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TGB | 18.83 | NTRT #25: 15% Section 232 refined-copper tariff signed Dec 30 (30% in 2028) lifted COMEX copper ~11% | pre-open #92a |
| IE | 15.72 | NTRT #25: Same refined-copper tariff: COMEX copper +11.3% to $6.10/lb overnight; Ivanhoe's Santa Cru | pre-open #92a |
| JLHL | 15.06 | earnings #15: Zijin Mining confirms the Julong (Tibet) copper resource and reserve filing passed review  | pre-open #92a |
| FCX | 11.73 | NTRT #25: Copper tariff (15% from Jan 1, 2027) lifted COMEX copper ~11%; Freeport is the largest US  | earnings #15 |
| HBM | 10.90 | NTRT #25: Copper-tariff beta: COMEX copper +11.3% to $6.10/lb overnight on the Dec 30 Section 232 pr | earnings #15, pre-open #92a |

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

