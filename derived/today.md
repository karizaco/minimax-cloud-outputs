# Today — 2026-12-30

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-30/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2026-12-30 · **Covers:** session 2026-12-30 · 25 scheduled slot(s) · read-only

**13 of 25 scheduled slots published** — 5 with degraded sources, 12 not due yet.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | DEGRADED 3 | earnings reminder 2026-12-30 · no in-scope reporter; three source paths blocked |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · four markets open; HK AI names hit by lock-up expiries |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 1 | . US pre-market brief 2026-12-30 . cyber bid on thin books, FOMC minutes mid-session |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | DEGRADED 3 | US pre-market gap board · the tape of record was substituted, so print size is unevidenced |
| 08:45 | NTRT gap brief | OK | JLHL +28.2% is the day's heavy book · no confirmed driver on the heaviest book |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) · cyber complex bid, rare-earth trade reverses |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 27 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | not yet |  |
| 14:00 | Macro midweek | not yet |  |
| 15:40 | Reversal bullish | not yet |  |
| 15:50 | Stocks in play (pre-close) | not yet |  |
| 16:00 | US EOD snapshot | not yet |  |
| 16:05 | Earnings bell read | not yet |  |
| 16:25 | Reversal settled | not yet |  |
| 16:30 | International EOD | not yet |  |
| 16:35 | Options flow | not yet |  |
| 17:10 | Stocks in play (settled) | not yet |  |
| 18:30 | Daily sweep | not yet |  |
| 22:30 | Post-market brief | not yet |  |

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

Compared with the boards of **2026-12-29**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 0 | 0 | 5: CIFR, CRML, USAR, UUUU, YOU | 0 |
| focus | 0 | 0 | 12: ALOY, ANT, API, BSP, CIFR, CRML, SNDK, UAMY ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- 6 name(s) carry opposite-signed pre-market moves in different routines (CYCU, CHSN, PBM, AIDX, AQMS).

Full list, with every conflict between routines: `derived/2026-12-30/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-30-pre-market.md`; NTRT gap brief `ntrt/2026-12-30.md`; Pre-market gapper `daily-screens/2026-12-30/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-30-reactions.md`; Asia pre-market `asia-pre-market/2026-12-30.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-30-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-30-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-30.md`; EU/UK settlement `earnings/2026-12-30-reactions-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

