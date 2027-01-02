# Today — 2026-10-28

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-10-28/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-10-28 · 18 scheduled slot(s) · read-only · content through the last run record

**16 of 18 scheduled slots published** — **2 missing**.
The names the most pre-market routines saw: **APH** (2), **BSX** (2), **GEV** (2), **GOOGL** (2), **MSFT** (2).
12 exception(s) need a look - see `derived/2026-10-28/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK |  |
| 08:00 | Earnings reactions | MISSING |  |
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
| 14:00 | Macro midweek | OK |  |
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
| APH | 2 | gap_brief, reminders | — | +3.54 | — |
| BSX | 2 | gap_brief, reminders | — | -5.81 | — |
| GEV | 2 | gap_brief, reminders | — | — | — |
| GOOGL | 2 | options_flow, reminders | — | +1.34 | — |
| MSFT | 2 | options_flow, reminders | — | -0.06 | — |
| VRT | 2 | gap_brief, reminders | — | +16.59 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-10-28/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-10-27**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 8: DXC, IOVA, KNSA, NTSK, PRME, QLYS, SOFI, TENB | 8: CRML, CYPH, GLXY, HRI, MXL, ON, RDW, RKLB | 0 |
| focus | 12 | 11: DXC, FIGS, IOVA, KNSA, LQDA, NTSK, PRME, QLYS ... | 11: ALAB, CRML, CYPH, GLXY, HRI, LUNR, MXL, ON ... | 1: SDGR |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reactions** (08:00) is missing - no artifact and no marker.
- **Stocks in play (open)** (09:50) is missing - no artifact and no marker.
- **BCAX** settled -44.2% and no routine published a catalyst.
- **AXGN** settled +31.5% and no routine published a catalyst.
- **KIDS** settled +29.3% and no routine published a catalyst.

Full list, with every conflict between routines: `derived/2026-10-28/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-10-28-pre-market.md`; NTRT gap brief `ntrt/2026-10-28.md`; Pre-market gapper `daily-screens/2026-10-28/pre-market-gapper.md`; Asia pre-market `asia-pre-market/2026-10-28.md`
- **After the open:** Cross-asset `cross-asset/2026-10-28.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-10-28.md`; Reversal bullish `daily-screens/2026-10-28/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-10-28/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-10-28-post-market.md`; Daily sweep `daily-screens/2026-10-28/daily-sweep.md`; Options flow `options-flow/2026-10-28.md`; International EOD `international-eod/2026-10-28/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

