# Today — 2026-11-24

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-24/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-24 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **NVDA** (4), **FLNC** (3), **SMTC** (3), **HPE** (3), **ADI** (3).
11 exception(s) need a look - see `derived/2026-11-24/exceptions.md`.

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
| NVDA | 4 | screen, gap_brief, options_flow, reactions | -4.57 | -7.33 | Q4 2026 results, report date 2026-11-17 (Nasdaq earnings calendar; no headlin... |
| FLNC | 3 | gap_brief, options_flow, reactions | +16.84 | +6.32 | Q3 2026 results, report date 2026-11-23 (Nasdaq earnings calendar; no headlin... |
| SMTC | 3 | screen, gap_brief, reactions | -11.84 | -17.00 | Q4 2026 results, report date 2026-11-23 (Nasdaq earnings calendar; no headlin... |
| HPE | 3 | gap_brief, options_flow, reactions | -11.22 | -16.53 | Q4 2026 results, report date 2026-11-23 (Nasdaq earnings calendar; no headlin... |
| ADI | 3 | gap_brief, reminders, reactions | -9.44 | -17.37 | Q4 FY2026 (quarter ended 2026-10-31) reported 2026-11-24: revenue $4.37B +42%... |
| DLTR | 3 | gap_brief, reminders, reactions | +7.48 | +10.71 | Q3 FY2026 (quarter ended 2026-10-31) reported 2026-11-24: net sales $5.1B +6.... |
| MXL | 3 | screen, gap_brief, reactions | -6.24 | -16.26 | Giving back Monday's +22% Nvidia-led chip rally; no MaxLinear-specific news |
| DELL | 3 | screen, reminders, reactions | -5.89 | -9.68 | Q4 2026 results, report date today (Nasdaq earnings calendar; no headline loo... |
| CRWV | 3 | screen, options_flow, reactions | -4.57 | -11.90 | — |
| APLD | 3 | screen, options_flow, reactions | -4.34 | -11.58 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-24/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-23**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 7: ALAB, CRWV, DELL, KYMR, LITE, SITM, SMTC | 3: INTC, IREN, SNDK | 1: NVDA |
| focus | 12 | 11: ALAB, APLD, AXTI, CRWV, DELL, KYMR, LITE, MXL ... | 11: ANT, CBLL, GPN, HTFL, INTC, IREN, KVYO, NOK ... | 1: NVDA |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **SHOE** moved -23.5% pre-market and the earnings scanner did not look it up.
- **LVWR** settled +85.7% and no routine published a catalyst.
- **AMBA** settled -54.3% and no routine published a catalyst.
- **CD** settled +30.4% and no routine published a catalyst.
- 6 name(s) carry opposite-signed pre-market moves in different routines (FTHM, ACRS, CYCU, MMA, RKTO).

Full list, with every conflict between routines: `derived/2026-11-24/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-24-pre-market.md`; NTRT gap brief `ntrt/2026-11-24.md`; Pre-market gapper `daily-screens/2026-11-24/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-24-reactions.md`; Asia pre-market `asia-pre-market/2026-11-24.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-24-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-24-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-24.md`; EU/UK settlement `earnings/2026-11-24-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-24.md`; Reversal bullish `daily-screens/2026-11-24/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-24/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-24-post-market.md`; Daily sweep `daily-screens/2026-11-24/daily-sweep.md`; Options flow `options-flow/2026-11-24.md`; International EOD `international-eod/2026-11-24/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

