# Today — 2026-10-30

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-10-30/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-10-30 · 17 scheduled slot(s) · read-only · content through the last run record

**11 of 17 scheduled slots published** — **6 missing**.
16 exception(s) need a look - see `derived/2026-10-30/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK |  |
| 08:00 | Earnings reactions | MISSING |  |
| 08:30 | Pre-market brief | MISSING |  |
| 08:30 | Pre-open feed 08:30 | not started | the routine had not started publishing yet |
| 08:34 | Pre-market gapper | MISSING |  |
| 08:45 | NTRT gap brief | OK |  |
| 09:20 | Brief refresh 09:20 | not started | the routine had not started publishing yet |
| 09:45 | Focus RVOL | MISSING |  |
| 09:50 | Stocks in play (open) | MISSING |  |
| 09:50 | Pre-open feed 09:50 | not started | the routine had not started publishing yet |
| 10:00 | Cross-asset | MISSING |  |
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

No name was published by two or more pre-market routines (or the confirmation
view has not been built for this session).

## What changed since the previous board

Compared with the boards of **2026-10-29**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 10 | 9: CDNA, FTAI, GRAL, HTFL, IOVA, KOD, MRNA, P ... | 3: GMAB, PRME, SDGR | 1: FIGS |
| focus | 12 | 12: ADT, BHC, CROX, CVNA, DFIN, FTAI, GEN, GKOS ... | 12: AXGN, FIGS, GMAB, HRI, ICLR, KIDS, LQDA, NTSK ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reactions** (08:00) is missing - no artifact and no marker.
- **Pre-market brief** (08:30) is missing - no artifact and no marker.
- **Pre-market gapper** (08:34) is missing - no artifact and no marker.
- **Focus RVOL** (09:45) is missing - no artifact and no marker.
- **Stocks in play (open)** (09:50) is missing - no artifact and no marker.
- **Cross-asset** (10:00) is missing - no artifact and no marker.
- **GDYN** settled +40.8% and no routine published a catalyst.
- **ATEC** settled -38.1% and no routine published a catalyst.
- **ZONE** settled -32.3% and no routine published a catalyst.

Full list, with every conflict between routines: `derived/2026-10-30/exceptions.md`.

## Where to read more

- **Before the open:** NTRT gap brief `ntrt/2026-10-30.md`; Asia pre-market `asia-pre-market/2026-10-30.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-10-30.md`; Reversal bullish `daily-screens/2026-10-30/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-10-30/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-10-30-post-market.md`; Daily sweep `daily-screens/2026-10-30/daily-sweep.md`; Options flow `options-flow/2026-10-30.md`; International EOD `international-eod/2026-10-30/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

