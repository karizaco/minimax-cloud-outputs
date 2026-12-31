# Today — 2026-12-31

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-31/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-12-31 · 24 scheduled slot(s) · read-only

**13 of 24 scheduled slots published** — 6 with degraded sources, 7 late, 11 not due yet.
7 exception(s) need a look - see `derived/2026-12-31/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK | earnings reminder 2026-12-31 · year-end session, no S&P 500 or $50B reporter |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · Tokyo and Seoul shut for the year-end |
| 08:00 | Earnings reactions | DEGRADED 2 · LATE 136 min | earnings-reaction scanner · late reconstruction of the 08:00 ET slot, 132 min after its... |
| 08:30 | Pre-market brief | DEGRADED 4 · LATE | agentic pre-market brief 2026-12-31 · published 93 min late, after the open |
| 08:30 | Pre-open feed 08:30 | OK · LATE 109 min |  |
| 08:34 | Pre-market gapper | DEGRADED 4 · LATE 209 min | US pre-market gap board · the tape origin was blocked, so print size is unevidenced |
| 08:45 | NTRT gap brief | DEGRADED 3 · LATE 157 min | copper-tariff bid lifts the screen · published 78 min late, after the open |
| 09:20 | Brief refresh 09:20 | OK · LATE 68 min |  |
| 09:45 | Focus RVOL | OK · LATE |  |
| 09:50 | Stocks in play (open) | DEGRADED 4 | US stocks in play (open) · copper tariff re-rates the metals, oil jumps on Iran |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 21 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | not yet |  |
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

Compared with the boards of **2026-12-30**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 0 | 0 | 4: IONQ, OKTA, S, USAR | 0 |
| focus | 0 | 0 | 12: ALLT, ARQQ, FEIM, IONQ, NGL, OKTA, QMCO, RPD ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

Nothing outside the routine today.

Full list, with every conflict between routines: `derived/2026-12-31/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-31-pre-market.md`; NTRT gap brief `ntrt/2026-12-31.md`; Pre-market gapper `daily-screens/2026-12-31/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-31-reactions.md`; Asia pre-market `asia-pre-market/2026-12-31.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-31-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-31-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-31.md`; EU/UK settlement `earnings/2026-12-31-reactions-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

