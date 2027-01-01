# Today — 2026-11-13

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-13/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-13 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **AMD** (3), **MRLN** (2), **VIR** (2), **CBRS** (2), **SLS** (2).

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
| 12:15 | EU/UK settlement | OK |  |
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
| AMD | 3 | screen, options_flow, reactions | -2.78 | -8.75 | material |
| MRLN | 2 | gap_brief, options_flow | +40.00 | +17.17 | material |
| VIR | 2 | gap_brief, reactions | -16.67 | -17.82 | Public offering priced at $10.00/sh (15.0m shares, ~$150M) announced after th... |
| CBRS | 2 | gap_brief, options_flow | +10.74 | +11.20 | material |
| SLS | 2 | gap_brief, reactions | +8.66 | -2.12 | Q3 2026 results after the close Nov 12: net loss $10.1M (vs $6.8M), cash $134... |
| SPCE | 2 | gap_brief, options_flow | -7.49 | -31.66 | material |
| CSCO | 2 | options_flow, reactions | -3.62 | -6.24 | material |
| NBIS | 2 | options_flow, reactions | -2.44 | — | none |
| MSTR | 2 | reminders, reactions | -2.41 | -2.45 | — |
| PLBL | 2 | screen, reactions | -2.34 | — | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-13/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-12**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 5 | 5: AMD, CHA, DPC, IRTC, LUNR | 4: AXGN, CRWV, NBIS, SHAZ | 0 |
| focus | 12 | 12: AMD, ANET, CHA, DPC, FIGR, HUBS, IBP, IRTC ... | 12: AAOI, AXGN, AXTI, AZTA, CAPR, CRWV, FPS, GLXY ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- 6 name(s) carry opposite-signed pre-market moves in different routines (FCHL, ATXG, DRMA, ZTG, TXMD).

Full list, with every conflict between routines: `derived/2026-11-13/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-13-pre-market.md`; NTRT gap brief `ntrt/2026-11-13.md`; Pre-market gapper `daily-screens/2026-11-13/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-13-reactions.md`; Asia pre-market `asia-pre-market/2026-11-13.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-13-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-13-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-13.md`; EU/UK settlement `earnings/2026-11-13-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-13.md`; Reversal bullish `daily-screens/2026-11-13/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-13/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-13-post-market.md`; Daily sweep `daily-screens/2026-11-13/daily-sweep.md`; Options flow `options-flow/2026-11-13.md`; International EOD `international-eod/2026-11-13/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

