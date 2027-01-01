# Today — 2026-11-12

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-12/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-12 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **NBIS** (5), **CRWV** (4), **NVDA** (3), **SNDK** (3), **FPS** (3).
1 exception(s) need a look - see `derived/2026-11-12/exceptions.md`.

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
| NBIS | 5 | screen, gap_brief, options_flow, reminders, reactions | -9.11 | — | company |
| CRWV | 4 | screen, gap_brief, options_flow, reactions | -9.45 | -6.86 | sector |
| NVDA | 3 | gap_brief, options_flow, reactions | -7.56 | -4.32 | company |
| SNDK | 3 | screen, gap_brief, reactions | -6.00 | -4.11 | sector |
| FPS | 3 | screen, gap_brief, reactions | -5.98 | -9.77 | medium |
| EYE | 2 | gap_brief, reactions | -16.09 | +2.65 | Q3 FY2026 results (Nov 12): revenue $510.53M vs $512.53M consensus; FY2026 gu... |
| DPC | 2 | gap_brief, reactions | +13.64 | — | Q3 2026 results (Nov 12, pre-open): record revenue $308.1M, +39.2% YoY, net i... |
| LUNR | 2 | gap_brief, options_flow | +11.66 | +6.98 | company |
| AVEX | 2 | gap_brief, reactions | +11.29 | +13.44 | Q3 2026 results (Nov 11): revenue $189.7M, +56.5% YoY and above the $150.8M c... |
| TE | 2 | gap_brief, options_flow | -11.26 | -7.53 | medium |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-12/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-11**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: AXGN, CRWV, NBIS, SHAZ | 4: AAON, LQDA, QNT, ZETA | 0 |
| focus | 12 | 12: AAOI, AXGN, AXTI, AZTA, CAPR, CRWV, FPS, GLXY ... | 12: AAON, BW, CHTR, GDYN, HROW, LQDA, LUMN, MARA ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **EMAT** settled -19.2% and no routine published a catalyst.

Full list, with every conflict between routines: `derived/2026-11-12/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-12-pre-market.md`; NTRT gap brief `ntrt/2026-11-12.md`; Pre-market gapper `daily-screens/2026-11-12/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-12-reactions.md`; Asia pre-market `asia-pre-market/2026-11-12.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-12-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-12-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-12.md`; EU/UK settlement `earnings/2026-11-12-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-12.md`; Reversal bullish `daily-screens/2026-11-12/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-12/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-12-post-market.md`; Daily sweep `daily-screens/2026-11-12/daily-sweep.md`; Options flow `options-flow/2026-11-12.md`; International EOD `international-eod/2026-11-12/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

