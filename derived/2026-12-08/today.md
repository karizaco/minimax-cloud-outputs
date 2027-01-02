# Today — 2026-12-08

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-08/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-08 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published**.
The names the most pre-market routines saw: **RBLX** (3), **IMUX** (2), **COGT** (2), **USNA** (2), **BKV** (2).
7 exception(s) need a look - see `derived/2026-12-08/exceptions.md`.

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
| 17:10 | Stocks in play (settled) | OK |  |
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
| RBLX | 3 | screen, gap_brief, reminders | -0.19 | +6.04 | not published (not checked) |
| IMUX | 2 | gap_brief, options_flow | -81.23 | -85.99 | Tape: Phase 3 ENSURE-1/2 topline - primary endpoint not met in either trial,... |
| COGT | 2 | gap_brief, reactions | -30.86 | -31.93 | FDA imposed a REMS on bezuclastinib citing severe liver-injury risk; NDA revi... |
| USNA | 2 | gap_brief, reactions | +20.92 | +13.73 | Expects ~$180M pre-tax (~$159M net) proceeds from selling its Built Brands st... |
| BKV | 2 | gap_brief, reactions | +15.12 | +2.71 | Withdrew the $475M equity offering on Monday citing volatile markets, after t... |
| JLHL | 2 | gap_brief, reactions | +13.48 | — | — |
| THO | 2 | gap_brief, reactions | -9.34 | -7.13 | Q1 FY2027 results (reported 2026-12-08): net sales $2,125.9M (-11.0%), gross... |
| MEI | 2 | gap_brief, reactions | +8.13 | +3.35 | Sidoti upgraded to Buy with a $17 price target on Dec 8 |
| DBI | 2 | gap_brief, reactions | +7.80 | +7.18 | Q3 2026 results (reported 2026-12-08): net sales $755.4M (+0.4%), comparable... |
| OLLI | 2 | gap_brief, reactions | -7.27 | +0.35 | Q3 FY2026 results (reported 2026-12-08): net sales $680.2M (+10.8%), comparab... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-08/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-07**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 6 | 5: CELH, CHTR, LAES, MOD, NUAI | 4: AKAM, ETON, PBLS, S | 1: RBLX |
| focus | 12 | 11: CELH, CHTR, CRTO, LAES, MOD, NUAI, OOMA, SENS ... | 11: AKAM, ALVO, AMC, BAH, DFTX, DOCU, ETON, NP ... | 1: RBLX |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **COGT** moved -30.9% pre-market and the earnings scanner did not look it up.
- **USNA** moved +20.9% pre-market and the earnings scanner did not look it up.
- **BKV** moved +15.1% pre-market and the earnings scanner did not look it up.
- **ANNX** settled -31.0% and no routine published a catalyst.
- **SENS** settled +26.9% and no routine published a catalyst.
- **FRHC** settled +22.1% and no routine published a catalyst.
- 3 name(s) carry opposite-signed pre-market moves in different routines (CISO, ZTG, BGL).

Full list, with every conflict between routines: `derived/2026-12-08/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-08-pre-market.md`; NTRT gap brief `ntrt/2026-12-08.md`; Pre-market gapper `daily-screens/2026-12-08/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-08-reactions.md`; Asia pre-market `asia-pre-market/2026-12-08.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-08-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-08-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-08.md`; EU/UK settlement `earnings/2026-12-08-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-08.md`; Reversal bullish `daily-screens/2026-12-08/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-08/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-08-post-market.md`; Daily sweep `daily-screens/2026-12-08/daily-sweep.md`; Options flow `options-flow/2026-12-08.md`; International EOD `international-eod/2026-12-08/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-08-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

