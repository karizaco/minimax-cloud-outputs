# Today — 2026-11-25

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-25/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-25 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published**.
The names the most pre-market routines saw: **NVDA** (3), **DE** (3), **AMBA** (2), **NNNN** (2), **URBN** (2).
1 exception(s) need a look - see `derived/2026-11-25/exceptions.md`.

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
| NVDA | 3 | gap_brief, options_flow, reactions | -5.44 | -3.91 | not checked (outside published set) |
| DE | 3 | gap_brief, reminders, reactions | -2.24 | +4.54 | Q4 FY2026 results (reported 2026-11-25): net income $1.051bn ($3.89/sh) vs $3... |
| AMBA | 2 | gap_brief, reactions | -34.09 | -19.77 | Q3 FY2027 results (reported 2026-11-24): revenue $115.2M missed the $119.4M c... |
| NNNN | 2 | screen, gap_brief | -14.88 | — | — |
| URBN | 2 | gap_brief, reactions | -12.36 | -10.33 | Q3 FY2027 results (reported 2026-11-24): adj EPS $1.54 edged past the $1.52-1... |
| NTNX | 2 | gap_brief, reactions | -10.24 | -15.19 | Q1 FY2027 results (reported 2026-11-24): record revenue $772M and adj EPS $0.... |
| ROMA | 2 | gap_brief, reactions | +7.24 | — | — |
| AEHR | 2 | gap_brief, reactions | -7.16 | -1.07 | — |
| SNDK | 2 | gap_brief, options_flow | -6.49 | -5.07 | NAND contract prices seen flat/-5% for Q1-27 (TrendForce), Kioxia -12% in Tok... |
| NBIS | 2 | options_flow, reactions | -6.45 | — | not checked (outside published set) |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-25/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-24**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 7 | 7: ANF, COGT, INSM, IRON, KSS, NAMS, STOK | 8: ALAB, CRWV, DELL, KYMR, LITE, NVDA, SITM, SMTC | 0 |
| focus | 12 | 12: AMTM, ANF, CELC, COGT, DKS, INSM, IRON, KSS ... | 12: ALAB, APLD, AXTI, CRWV, DELL, KYMR, LITE, MXL ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **AGLT** settled +20.2% and no routine published a catalyst.
- 11 name(s) carry opposite-signed pre-market moves in different routines (BOXL, SLMT, ALLR, MODD, BMEA).

Full list, with every conflict between routines: `derived/2026-11-25/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-25-pre-market.md`; NTRT gap brief `ntrt/2026-11-25.md`; Pre-market gapper `daily-screens/2026-11-25/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-25-reactions.md`; Asia pre-market `asia-pre-market/2026-11-25.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-25-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-25-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-25.md`; EU/UK settlement `earnings/2026-11-25-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-25.md`; Reversal bullish `daily-screens/2026-11-25/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-25/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-25-post-market.md`; Daily sweep `daily-screens/2026-11-25/daily-sweep.md`; Options flow `options-flow/2026-11-25.md`; International EOD `international-eod/2026-11-25/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

