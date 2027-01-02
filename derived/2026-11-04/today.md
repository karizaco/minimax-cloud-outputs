# Today — 2026-11-04

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-04/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-04 · 19 scheduled slot(s) · read-only · content through the last run record

**18 of 19 scheduled slots published** — **1 missing**.
The names the most pre-market routines saw: **CIFR** (3), **CLSK** (3), **CORZ** (3), **AMZN** (3), **FIS** (2).
11 exception(s) need a look - see `derived/2026-11-04/exceptions.md`.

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
| 09:20 | Brief refresh 09:20 | OK |  |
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
| CIFR | 3 | screen, gap_brief, reactions | -15.52 | -19.95 | Texas election — KBW downgrade |
| CLSK | 3 | screen, gap_brief, reactions | -9.13 | -16.56 | Texas election — the miner/AI complex de-rated |
| CORZ | 3 | screen, gap_brief, reactions | -6.60 | -10.39 | Sold with the AI-datacenter power complex; no company news found |
| AMZN | 3 | gap_brief, options_flow, reactions | +3.56 | +6.12 | same blue-wave capex-discipline thesis; capacity sold as installed |
| FIS | 2 | gap_brief, reminders | -21.70 | -23.65 | Q3 met estimates but the full-year outlook was CUT and the CFO exited — share... |
| DUOL | 2 | gap_brief, reactions | +19.51 | +25.99 | Q3 user growth and upbeat guidance |
| CBLL | 2 | gap_brief, reactions | -15.53 | -3.11 | No confirmed catalyst — issuer IR + wire scan |
| SEDG | 2 | gap_brief, reactions | -14.39 | — | Fell against a clean-energy bid elsewhere (FSLR +8.1%, PLUG +9.9%); heaviest... |
| NVTS | 2 | gap_brief, reactions | +12.73 | +9.00 | Q3 reported Nov 3 after close; guide was rev $13.5M ±$0.5M — the Q4 guide and... |
| DDOG | 2 | gap_brief, reminders | -12.01 | -14.42 | Q3 beat, but flat revenue guidance overshadowed it |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-04/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-03**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 6: CDNA, FISV, GKOS, GPK, LSCC, MRNA | 6: CAI, CLF, CVNA, FIGS, TEM, WING | 2: FTAI, KVYO |
| focus | 12 | 12: AEHR, AEIS, APLD, BETA, CIFR, CLSK, CORZ, ECG ... | 12: CAI, CLF, CVNA, FIGS, FTAI, HTFL, KOD, KVYO ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Stocks in play (open)** (09:50) is missing - no artifact and no marker.
- **LYEL** settled +43.3% and no routine published a catalyst.
- **ADV** settled +36.1% and no routine published a catalyst.
- **RYTM** settled +28.0% and no routine published a catalyst.
- 2 name(s) carry opposite-signed pre-market moves in different routines (WULF, BUUU).

Full list, with every conflict between routines: `derived/2026-11-04/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-04-pre-market.md`; NTRT gap brief `ntrt/2026-11-04.md`; Pre-market gapper `daily-screens/2026-11-04/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-04-reactions.md`; Asia pre-market `asia-pre-market/2026-11-04.md`
- **After the open:** Brief refresh 09:20 `daily-briefs/2026-11-04-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-04.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-04.md`; Reversal bullish `daily-screens/2026-11-04/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-04/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-04-post-market.md`; Daily sweep `daily-screens/2026-11-04/daily-sweep.md`; Options flow `options-flow/2026-11-04.md`; International EOD `international-eod/2026-11-04/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

