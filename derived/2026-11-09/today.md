# Today — 2026-11-09

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-09/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-09 · 20 scheduled slot(s) · read-only · content through the last run record

**20 of 20 scheduled slots published**.
1 exception(s) need a look - see `derived/2026-11-09/exceptions.md`.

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

No name was published by two or more pre-market routines (or the confirmation
view has not been built for this session).

## What changed since the previous board

Compared with the boards of **2026-11-06**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 0 | 0 | 8: ACHC, APP, FUN, MRNA, RUN, SEZL, U, XERS | 0 |
| focus | 0 | 0 | 12: ACHC, APP, FUN, JOBY, MRNA, RUN, SEZL, U ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **ITG** settled +17.6% and no routine published a catalyst.
- 13 name(s) carry opposite-signed pre-market moves in different routines (IONQ, IREN, AXON, RGTI, XELB).

Full list, with every conflict between routines: `derived/2026-11-09/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-09-pre-market.md`; NTRT gap brief `ntrt/2026-11-09.md`; Pre-market gapper `daily-screens/2026-11-09/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-09-reactions.md`; Asia pre-market `asia-pre-market/2026-11-09.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-09-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-09-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-09.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-09.md`; Reversal bullish `daily-screens/2026-11-09/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-09/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-09-post-market.md`; Daily sweep `daily-screens/2026-11-09/daily-sweep.md`; Options flow `options-flow/2026-11-09.md`; International EOD `international-eod/2026-11-09/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

