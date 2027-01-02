# Today — 2026-11-18

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-18/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-18 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published**.
The names the most pre-market routines saw: **BRBR** (3), **TJX** (3), **GLBE** (2), **AAOI** (2), **TTWO** (2).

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
| BRBR | 3 | screen, gap_brief, reactions | +8.99 | +23.96 | Q4 FY2026 results (reported 2026-11-18, 07:00 ET): net sales $692.0m +7% y/y... |
| TJX | 3 | gap_brief, reminders, reactions | +6.28 | +8.01 | Q3 FY2027 results (reported 2026-11-18, 07:30 ET): net sales $15.95bn +6% vs... |
| GLBE | 2 | gap_brief, reactions | -12.58 | — | Q3 2026 results (reported 2026-11-18, 06:02 ET): adjusted EPS $0.37 vs $0.33... |
| AAOI | 2 | gap_brief, reactions | -9.95 | -9.80 | none |
| TTWO | 2 | gap_brief, reactions | +6.05 | +6.23 | material |
| SVRA | 2 | gap_brief, reactions | +5.79 | +5.36 | none |
| PRMB | 2 | gap_brief, reactions | -5.36 | -5.40 | none |
| LOW | 2 | reminders, reactions | -4.74 | +0.95 | Q3 FY2026 results (reported 2026-11-18, 06:00 ET): adjusted EPS $3.10 vs the... |
| SLS | 2 | screen, options_flow | -4.34 | -6.27 | none |
| MDLN | 2 | options_flow, reminders | -3.40 | +3.93 | material |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-18/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-17**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: ALAB, BRBR, RYTM, SLS | 2: CGON, SEZL | 0 |
| focus | 12 | 12: ALAB, ARM, BRBR, ENR, LUMN, RARE, RYTM, SHAZ ... | 12: BILL, CGON, FENC, HUBS, MOH, POWL, QLYS, SEZL ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- 8 name(s) carry opposite-signed pre-market moves in different routines (FCHL, LINK, NMTC, FRMM, PRE).

Full list, with every conflict between routines: `derived/2026-11-18/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-18-pre-market.md`; NTRT gap brief `ntrt/2026-11-18.md`; Pre-market gapper `daily-screens/2026-11-18/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-18-reactions.md`; Asia pre-market `asia-pre-market/2026-11-18.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-18-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-18-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-18.md`; EU/UK settlement `earnings/2026-11-18-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-18.md`; Reversal bullish `daily-screens/2026-11-18/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-18/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-18-post-market.md`; Daily sweep `daily-screens/2026-11-18/daily-sweep.md`; Options flow `options-flow/2026-11-18.md`; International EOD `international-eod/2026-11-18/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

