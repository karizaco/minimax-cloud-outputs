# Today — 2026-11-27

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-27/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-27 · 21 scheduled slot(s) · read-only · content through the last run record

**20 of 21 scheduled slots published** — 1 declined with a marker.
The names the most pre-market routines saw: **INTR** (3), **XP** (2), **STNE** (2), **SNDK** (2), **NU** (2).
6 exception(s) need a look - see `derived/2026-11-27/exceptions.md`.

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
| 09:50 | Pre-open feed 09:50 | SKIPPED | the market is closed - the scanner's pre-market anchor is stale: 100/1142 priced rows m... |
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
| INTR | 3 | gap_brief, options_flow, reactions | +14.21 | — | Brazil macro: Lula named Bradesco chairman Trabuco finance minister — Ibovesp... |
| XP | 2 | gap_brief, reactions | +17.80 | — | Brazil macro: Lula named Bradesco chairman Trabuco finance minister — Ibovesp... |
| STNE | 2 | gap_brief, reactions | +14.12 | — | Brazil macro: Lula named Bradesco chairman Trabuco finance minister — Ibovesp... |
| SNDK | 2 | gap_brief, options_flow | +10.64 | +15.96 | No company news — the AI/memory trade returns after the holiday: Nasdaq-100 f... |
| NU | 2 | options_flow, reactions | +9.47 | — | — |
| ALVO | 2 | gap_brief, reactions | -9.03 | — | E.D. Va. granted Janssen a preliminary injunction blocking AVT05 (Simponi bio... |
| SCZM | 2 | gap_brief, reactions | +8.52 | — | No company news — silver +9.0% to $44.19/oz as risk appetite returns; silver... |
| IREN | 2 | options_flow, reactions | +7.94 | — | — |
| BTDR | 2 | screen, reactions | +7.87 | — | — |
| NBIS | 2 | options_flow, reactions | +7.54 | — | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-27/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-25**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: CAR, CHTR, INIO, SHLS | 7: ANF, COGT, INSM, IRON, KSS, NAMS, STOK | 0 |
| focus | 12 | 12: AADX, ARRY, ASTS, BTDR, CAR, CHTR, INIO, JOBY ... | 12: AMTM, ANF, CELC, COGT, DKS, INSM, IRON, KSS ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Pre-open feed 09:50** skipped a trading day saying "the market is closed - the scanner's pre-market anchor is stale: 100/1".
- **XP** moved +17.8% pre-market and the earnings scanner did not look it up.
- **TE** settled +19.6% and no routine published a catalyst.
- **LVWR** settled -17.6% and no routine published a catalyst.
- **TROX** settled +16.0% and no routine published a catalyst.
- 3 name(s) carry opposite-signed pre-market moves in different routines (IVDA, MYSZ, RKDA).

Full list, with every conflict between routines: `derived/2026-11-27/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-27-pre-market.md`; NTRT gap brief `ntrt/2026-11-27.md`; Pre-market gapper `daily-screens/2026-11-27/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-27-reactions.md`; Asia pre-market `asia-pre-market/2026-11-27.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-27-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-27-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-27.md`; EU/UK settlement `earnings/2026-11-27-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-27.md`; Reversal bullish `daily-screens/2026-11-27/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-27/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-27-post-market.md`; Daily sweep `daily-screens/2026-11-27/daily-sweep.md`; Options flow `options-flow/2026-11-27.md`; International EOD `international-eod/2026-11-27/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

