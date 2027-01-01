# Today — 2026-11-06

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-06/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-06 · 20 scheduled slot(s) · read-only · content through the last run record

**20 of 20 scheduled slots published**.
The names the most pre-market routines saw: **IREN** (3), **WULF** (3), **AMD** (3), **MU** (3), **NVDA** (3).
1 exception(s) need a look - see `derived/2026-11-06/exceptions.md`.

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

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| IREN | 3 | gap_brief, options_flow, reactions | +16.03 | — | Q1 FY27 results (5 Nov after close): revenue $228M, +66% QoQ; AI Cloud revenu... |
| WULF | 3 | gap_brief, options_flow, reactions | +7.84 | +12.80 | rebounded with the complex; Q3 report due; no same-session company catalyst |
| AMD | 3 | gap_brief, options_flow, reactions | +7.74 | +11.04 | rebound with the chip complex after the 08:30 ET payrolls print; no same-sess... |
| MU | 3 | gap_brief, options_flow, reactions | +7.23 | +5.12 | rebounded with the memory/storage group after Thursday's 17% crash; SK hynix... |
| NVDA | 3 | options_flow, reminders, reactions | +4.04 | +2.77 | rebounded with the AI-hardware complex after the 08:30 ET payrolls print (+16... |
| MRNA | 3 | screen, reminders, reactions | +2.29 | +5.27 | Q3 surprise profit and a raised 2026 outlook; wins Canadian approval for two... |
| DKNG | 2 | gap_brief, options_flow | -24.15 | -21.30 | cuts its outlook; the print was the story and the print was bad |
| FROG | 2 | gap_brief, reactions | +22.96 | +35.33 | Q3 2026 results (5 Nov after close): revenue $179.2M, +31% YoY; cloud revenue... |
| LASR | 2 | gap_brief, reactions | +16.56 | +29.58 | Q3 2026 results (5 Nov after close): revenue $73.8M beat $68M est; adj. EPS $... |
| VCEL | 2 | gap_brief, reactions | +15.86 | +5.49 | Q3 2026 results (5 Nov after close): EPS $0.27 vs $0.06 est (+382% surprise);... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-06/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-05**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 8: ACHC, APP, FUN, MRNA, RUN, SEZL, U, XERS | 6: DUOL, KD, LIVN, OUST, VRDN, XNCR | 0 |
| focus | 12 | 10: ACHC, APP, FUN, JOBY, MRNA, RUN, SEZL, U ... | 10: ARRY, CRCT, DUOL, ENOV, HELE, KD, LIVN, OUST ... | 2: VRDN, XNCR |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **CGON** settled +17.3% and no routine published a catalyst.
- 2 name(s) carry opposite-signed pre-market moves in different routines (RKTO, VEEA).

Full list, with every conflict between routines: `derived/2026-11-06/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-06-pre-market.md`; NTRT gap brief `ntrt/2026-11-06.md`; Pre-market gapper `daily-screens/2026-11-06/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-06-reactions.md`; Asia pre-market `asia-pre-market/2026-11-06.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-06-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-06-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-06.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-06.md`; Reversal bullish `daily-screens/2026-11-06/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-06/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-06-post-market.md`; Daily sweep `daily-screens/2026-11-06/daily-sweep.md`; Options flow `options-flow/2026-11-06.md`; International EOD `international-eod/2026-11-06/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

