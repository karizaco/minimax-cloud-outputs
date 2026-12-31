# Exceptions — 2026-11-27

**Source:** derived read of the session's artifacts, `derived/2026-11-27/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-11-27 · 6 exception(s), 160 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 09:50 | Pre-open feed 09:50 | skip reason contradicts the calendar | the market is closed - the scanner's pre-market anchor is stale: 100/1142 priced rows match the scanner's own close (flo |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 0 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| INTR | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| TE | T1 Energy Inc | +19.55 | $393M |
| LVWR | LiveWire Group Inc | -17.59 | $346M |
| TROX | Tronox Holdings plc - Class A | +15.97 | $376M |
| YSS | York Space Systems Inc | +15.30 | $589M |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-11-27-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| XP | +17.80 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| IVDA | 14.21 (sign flip) | NTRT #25 -3.67; brief #26 +10.54 |
| MYSZ | 10.35 (sign flip) | NTRT #25 +3.79; brief #26 -6.56 |
| RKDA | 5.23 (sign flip) | brief #26 +1.29; pre-open #92a -3.94 |
| DCX | 29.01 | NTRT #25 +5.59; brief #26 +8.68; pre-open #92a +34.60 |
| SNES | 13.69 | NTRT #25 +6.15; brief #26 +19.84 |
| GDHG | 10.82 | NTRT #25 -10.98; brief #26 -0.16 |
| INTR | 10.73 | NTRT #25 +23.19; brief #26 +23.44; earnings #15 +14.21; pre-open #92a +24.94 |
| PWCM | 9.03 | NTRT #25 -26.28; brief #26 -17.25 |
| BENF | 8.89 | NTRT #25 +16.75; brief #26 +12.25; pre-open #92a +7.86 |
| WETO | 7.53 | NTRT #25 +25.83; brief #26 +30.63; pre-open #92a +33.36 |
| ATPC | 7.15 | NTRT #25 +11.61; brief #26 +4.46 |
| ARAI | 7.07 | NTRT #25 +3.03; brief #26 +10.10 |

... and 126 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| POM | 93.73 | NTRT #25: watchlist (not checked) | pre-open #92a |
| MNDR | 54.68 | NTRT #25: watchlist (not checked) | pre-open #92a |
| INTR | 24.94 | NTRT #25: Brazil macro: Lula named Bradesco chairman Trabuco finance minister — Ibovespa +6.07% Thu, | earnings #15, pre-open #92a |
| XP | 21.40 | NTRT #25: Brazil macro: Lula named Bradesco chairman Trabuco finance minister — Ibovespa +6.07% Thu, | earnings #15 |
| SRTM | 20.06 | NTRT #25: watchlist (not checked) | pre-open #92a |
| BENF | 16.75 | NTRT #25: Delaware Chancery allowed intervention against HCLP; the verified complaint seeks to void  | pre-open #92a |
| ZNB | 16.61 | NTRT #25: Preliminary F-1 for a best-efforts unit offering of up to $5M (one Class A share plus one  | pre-open #92a |
| VERA | 16.44 | pre-open #92a: FDA delayed Vertex's rival kidney drug decision to Feb. 28, 2027, giving Vera a three-mont | earnings #15 |
| VWAV | 16.19 | NTRT #25: $2.0M registered direct offering (10.5M units at $0.19 plus warrants at $0.57), announced  | pre-open #92a |
| ECX | 16.09 | NTRT #25: Board authorised a US$20M buyback through Nov 2027 (~10% of the cap), announced 06:00 ET,  | pre-open #92a |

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

