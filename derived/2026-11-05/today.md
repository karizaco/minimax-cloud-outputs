# Today — 2026-11-05

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-05/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-05 · 18 scheduled slot(s) · read-only · content through the last run record

**18 of 18 scheduled slots published**.
The names the most pre-market routines saw: **ENOV** (3), **AMD** (3), **MU** (3), **ONDS** (3), **AMZN** (3).
7 exception(s) need a look - see `derived/2026-11-05/exceptions.md`.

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
| 09:50 | Stocks in play (open) | OK |  |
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
| ENOV | 3 | screen, gap_brief, reactions | +8.52 | +17.20 | no same-session company catalyst verified |
| AMD | 3 | gap_brief, options_flow, reactions | -4.56 | -17.26 | no same-session company catalyst verified |
| MU | 3 | gap_brief, options_flow, reactions | -4.55 | -17.46 | no same-session company catalyst verified |
| ONDS | 3 | gap_brief, options_flow, reactions | -3.42 | -14.23 | no same-session company catalyst verified |
| AMZN | 3 | options_flow, reminders, reactions | +2.26 | -2.19 | — |
| SEZL | 2 | gap_brief, reactions | +29.49 | +13.40 | Q3 2026 beat, reported Nov 4 after the close: adj EPS $1.37 vs $1.29 est, rev... |
| APP | 2 | gap_brief, reactions | +21.47 | +31.04 | Record Q3 2026, reported Nov 4 after the close: EPS $4.30 vs $4.03 est, reven... |
| LYNX | 2 | gap_brief, reactions | +20.98 | +20.77 | Q3 FY2026 results, Nov 4 at 4:15 p.m. ET: EPS $0.15 vs $0.08 est, revenue $19... |
| TRIP | 2 | gap_brief, reactions | -20.69 | -27.65 | Q3 2026 results posted pre-open on Nov 5 at 7:05 a.m. ET with the call at 8:3... |
| JOBY | 2 | gap_brief, options_flow | +14.26 | +4.95 | no same-session company catalyst verified |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-05/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-04**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 6 | 6: DUOL, KD, LIVN, OUST, VRDN, XNCR | 8: CDNA, FISV, FTAI, GKOS, GPK, KVYO, LSCC, MRNA | 0 |
| focus | 12 | 12: ARRY, CRCT, DUOL, ENOV, HELE, KD, LIVN, OUST ... | 12: AEHR, AEIS, APLD, BETA, CIFR, CLSK, CORZ, ECG ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **FISK** settled +31.0% and no routine published a catalyst.
- **OXLC** settled -24.9% and no routine published a catalyst.
- **OGCP** settled +23.8% and no routine published a catalyst.
- 1 name(s) carry opposite-signed pre-market moves in different routines (NVAX).

Full list, with every conflict between routines: `derived/2026-11-05/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-05-pre-market.md`; NTRT gap brief `ntrt/2026-11-05.md`; Pre-market gapper `daily-screens/2026-11-05/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-05-reactions.md`; Asia pre-market `asia-pre-market/2026-11-05.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-05-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-05-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-05.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-05.md`; Reversal bullish `daily-screens/2026-11-05/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-05/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-05-post-market.md`; Daily sweep `daily-screens/2026-11-05/daily-sweep.md`; Options flow `options-flow/2026-11-05.md`; International EOD `international-eod/2026-11-05/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

