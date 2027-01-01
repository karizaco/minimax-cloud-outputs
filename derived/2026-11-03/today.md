# Today — 2026-11-03

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-03/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-03 · 17 scheduled slot(s) · read-only · content through the last run record

**16 of 17 scheduled slots published** — **1 missing**.
The names the most pre-market routines saw: **RACE** (3), **SHOP** (2), **ZBRA** (2), **FISV** (2), **AXTI** (2).
9 exception(s) need a look - see `derived/2026-11-03/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK |  |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | OK |  |
| 08:30 | Pre-open feed 08:30 | not started | the routine had not started publishing yet |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK |  |
| 09:20 | Brief refresh 09:20 | not started | the routine had not started publishing yet |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | MISSING |  |
| 09:50 | Pre-open feed 09:50 | not started | the routine had not started publishing yet |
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
| RACE | 3 | gap_brief, reminders, reactions | +3.73 | — | — |
| SHOP | 2 | gap_brief, reminders | -15.62 | — | A |
| ZBRA | 2 | gap_brief, reminders | -14.66 | -8.76 | A |
| FISV | 2 | gap_brief, reminders | +9.72 | +12.46 | A |
| AXTI | 2 | gap_brief, reactions | +3.69 | +6.49 | — |
| LITE | 2 | reminders, reactions | +3.53 | -0.62 | — |
| MPC | 2 | reminders, reactions | — | — | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-03/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-02**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 7: CLF, CVNA, FIGS, FTAI, KVYO, TEM, WING | 10: ABCL, CDNA, CVI, HTFL, KOD, MRNA, MTZ, NOW ... | 1: CAI |
| focus | 12 | 8: CLF, CVNA, FIGS, FTAI, KVYO, TEM, VSEC, WING | 8: ABCL, CDNA, CVI, LQDA, MTZ, NOW, PURR, QLYS | 4: CAI, HTFL, KOD, MRNA |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Stocks in play (open)** (09:50) is missing - no artifact and no marker.
- **EVER** settled +19.9% and no routine published a catalyst.
- **XPRO** settled -16.0% and no routine published a catalyst.
- **KEEL** settled +15.9% and no routine published a catalyst.

Full list, with every conflict between routines: `derived/2026-11-03/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-03-pre-market.md`; NTRT gap brief `ntrt/2026-11-03.md`; Pre-market gapper `daily-screens/2026-11-03/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-03-reactions.md`; Asia pre-market `asia-pre-market/2026-11-03.md`
- **After the open:** Cross-asset `cross-asset/2026-11-03.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-03.md`; Reversal bullish `daily-screens/2026-11-03/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-03/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-03-post-market.md`; Daily sweep `daily-screens/2026-11-03/daily-sweep.md`; Options flow `options-flow/2026-11-03.md`; International EOD `international-eod/2026-11-03/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

