# Today — 2026-11-10

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-10/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-10 · 20 scheduled slot(s) · read-only · content through the last run record

**20 of 20 scheduled slots published**.
The names the most pre-market routines saw: **TTD** (4), **RKLB** (3), **PEPG** (2), **APPS** (2), **BW** (2).

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK |  |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | OK |  |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK |  |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | OK |  |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | not started | the routine had not started publishing yet |
| 14:00 | Breadth | OK |  |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | OK |  |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | not started | the routine had not started publishing yet |
| 16:30 | International EOD | OK |  |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | not started | the routine had not started publishing yet |
| 18:30 | Daily sweep | OK |  |
| 22:30 | Post-market brief | OK |  |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| TTD | 4 | screen, gap_brief, options_flow, reactions | -5.44 | +3.28 | Q3 revenue $736M beat $651M and adj EPS $0.33 vs $0.25; Q4 guide at least $75... |
| RKLB | 3 | gap_brief, options_flow, reactions | -7.78 | +6.54 | Q3 FY26: record revenue $268M (+73% y/y, above $257M cons) but EPS -$0.12 vs... |
| PEPG | 2 | gap_brief, options_flow | +121.34 | +92.89 | high |
| APPS | 2 | gap_brief, reactions | -23.89 | -35.84 | Q2 FY27 results released after the Nov 9 close (consensus rev $166.75M, EPS -... |
| BW | 2 | screen, gap_brief | +9.23 | +18.21 | high |
| QBTS | 2 | gap_brief, options_flow | -5.62 | -8.63 | none |
| SNDK | 2 | gap_brief, reactions | -3.58 | -2.99 | none |
| ASTS | 2 | options_flow, reactions | -2.82 | -8.67 | none |
| LUNR | 2 | screen, reactions | -2.74 | -1.91 | none |
| PL | 2 | screen, reactions | -2.06 | -0.70 | none |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-10/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-06**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: FRVO, PRAX, QXO, WRBY | 8: ACHC, APP, FUN, MRNA, RUN, SEZL, U, XERS | 0 |
| focus | 12 | 11: BW, FRVO, IAM, IMVT, LUNR, MPWR, PL, PRAX ... | 11: ACHC, APP, FUN, JOBY, MRNA, RUN, SEZL, U ... | 1: WRBY |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- 13 name(s) carry opposite-signed pre-market moves in different routines (FRVO, COHR, FPS, FLY, MPWR).

Full list, with every conflict between routines: `derived/2026-11-10/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-10-pre-market.md`; NTRT gap brief `ntrt/2026-11-10.md`; Pre-market gapper `daily-screens/2026-11-10/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-10-reactions.md`; Asia pre-market `asia-pre-market/2026-11-10.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-10-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-10-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-10.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-10.md`; Reversal bullish `daily-screens/2026-11-10/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-10/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-10-post-market.md`; Daily sweep `daily-screens/2026-11-10/daily-sweep.md`; Options flow `options-flow/2026-11-10.md`; International EOD `international-eod/2026-11-10/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

