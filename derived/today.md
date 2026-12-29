# Today — 2026-12-29

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-29/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2026-12-29 · **Covers:** session 2026-12-29 · 24 scheduled slot(s) · read-only

**13 of 24 scheduled slots published** — 5 with degraded sources, 11 not due yet.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK | earnings reminder 2026-12-29 · thin holiday week, no S&P 500 or $50B reporter |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · KOSPI ex-dividend day, so 1.93% understates the move |
| 08:00 | Earnings reactions | DEGRADED 1 | earnings-reaction-scanner · Nasdaq earnings calendar degraded |
| 08:30 | Pre-market brief | OK | US pre-market brief · nickel sale leads, only 12 names clear both gates |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | DEGRADED 1 | US pre-market gap board · the tape of record was substituted, so size is a stand-in rea... |
| 08:45 | NTRT gap brief | DEGRADED 1 | SEED +105.8% is the day's extreme · pre-open tape short at 83 rows |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) · rare earths bid, Xerox squeeze unwinds |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK | cross-asset correlation snapshot · TLT–GLD +0.0776 past the 0.07 threshold |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 26 rows · US gap path is mid-session, not a settled... |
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

Compared with the boards of **2026-12-28**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 0 | 0 | 4: AGLT, ONDS, SNDK, USAR | 0 |
| focus | 0 | 0 | 12: AGLT, ANT, CMRC, GLXY, IREN, MSTR, NVDA, ONDS ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- 4 name(s) carry opposite-signed pre-market moves in different routines (SEED, DLXY, SAGT, NUR).

Full list, with every conflict between routines: `derived/2026-12-29/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-29-pre-market.md`; NTRT gap brief `ntrt/2026-12-29.md`; Pre-market gapper `daily-screens/2026-12-29/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-29-reactions.md`; Asia pre-market `asia-pre-market/2026-12-29.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-29-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-29-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-29.md`; EU/UK settlement `earnings/2026-12-29-reactions-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

