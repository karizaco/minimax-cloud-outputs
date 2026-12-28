# Exceptions — 2026-12-10

**Source:** derived read of the session's artifacts, `derived/2026-12-10/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-28 · **Covers:** session 2026-12-10 · 10 exception(s), 200 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 15:50 | Stocks in play (pre-close) | missing | no artifact and no skip marker |
| 06:30 | Asia pre-market | status disagrees | scan line `OK`, artifact `asia-pre-market/2026-12-10.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 4`, artifact `daily-briefs/2026-12-10-pre-market.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 6 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| CIEN | 3 | gap_brief, reminders, reactions |
| CIFR | 3 | screen, options_flow, reactions |
| LAES | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| BIOA | BioAge Labs Inc | +26.49 | $311M |
| WGS | GeneDx Holdings Corp - Class A | -16.83 | $1.6B |
| LCID | Lucid Group Inc | +15.37 | $1.2B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-10-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| AGXI | +69.23 |
| VNDA | +39.11 |
| LAES | +17.97 |
| ACIU | +17.56 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| ICCM | 85.11 (sign flip) | NTRT #25 +80.21; brief #26 -4.90 |
| YSXT | 26.42 (sign flip) | NTRT #25 +5.68; brief #26 -20.74 |
| PLBY | 20.67 (sign flip) | NTRT #25 -16.18; brief #26 +4.49 |
| WVVIP | 15.46 (sign flip) | NTRT #25 -4.10; brief #26 +11.36 |
| SMTK | 11.33 (sign flip) | NTRT #25 -5.22; brief #26 +6.11 |
| NKLR | 10.92 (sign flip) | NTRT #25 +7.56; brief #26 -3.36 |
| SXTP | 10.73 (sign flip) | NTRT #25 -3.58; brief #26 +7.15 |
| BGLC | 9.54 (sign flip) | NTRT #25 +5.85; brief #26 -3.69 |
| PMAX | 9.47 (sign flip) | NTRT #25 -5.32; brief #26 +4.15 |
| FSP | 9.35 (sign flip) | NTRT #25 -3.74; brief #26 +5.61 |
| OLOX | 32.69 | NTRT #25 +63.89; brief #26 +96.58; pre-open #92a +96.58 |
| TOPP | 29.03 | NTRT #25 +53.92; brief #26 +82.95; pre-open #92a +82.53 |

... and 113 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| CNEY | 161.78 | NTRT #25: CN Energy agreed a $2.2M direct offering paid in USDT that dilutes Class A by 129%, after  | pre-open #92a |
| OLOX | 96.58 | NTRT #25: Proposed a transformational acquisition of natural-resources assets worldwide (Dec 10) and | pre-open #92a |
| TOPP | 82.95 | NTRT #25: Agreed to buy Lumira International, owner of shopaeo, for $40M (agreement Dec 7, announced | pre-open #92a |
| AGXI | 73.08 | NTRT #25: Ace Green Recycling closed its business combination with Athena Technology Acquisition Cor | earnings #15 |
| VNDA | 42.40 | NTRT #25: Bausch Health proposed to acquire Vanda for $7.00 a share in cash on Dec 10, fully funded  | earnings #15, pre-open #92a |
| BOXL | 29.33 | NTRT #25: not published (not checked) | pre-open #92a |
| CODX | 28.71 | NTRT #25: CoSara Diagnostics won CDSCO clearance in India for its point-of-care PCR TB test (Dec 9,  | pre-open #92a |
| ACIU | 20.95 | NTRT #25: AC Immune licensed its NLRP3 portfolio (ACI-19764, now KPL-630) exclusively and globally t | earnings #15 |
| LAES | 20.26 | NTRT #25: SEALSQ signed long-term purchase, licence and development agreements with Texas Instrument | earnings #15, pre-open #92a |
| HUBC | 20.21 | NTRT #25: not published (not checked) | pre-open #92a |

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

