# Today — 2026-11-30

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-30/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-11-30 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **SNDK** (3), **ANT** (3), **TSLA** (3), **SPCX** (3), **NVDA** (3).
10 exception(s) need a look - see `derived/2026-11-30/exceptions.md`.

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
| SNDK | 3 | screen, gap_brief, options_flow | +6.76 | +5.24 | Memory complex bid: SK Hynix +8.8% and Samsung +5.0% in Seoul after Kioxia's... |
| ANT | 3 | screen, options_flow, reactions | +5.51 | +15.91 | not published (not checked) |
| TSLA | 3 | gap_brief, options_flow, reactions | +3.53 | +3.42 | Reports of an all-stock Tesla-SpaceX merger, plus a CLSA upgrade assuming a 2... |
| SPCX | 3 | screen, options_flow, reactions | -2.16 | +3.22 | — |
| NVDA | 3 | screen, options_flow, reactions | -2.05 | +1.40 | — |
| SMMT | 2 | gap_brief, reactions | +75.92 | +92.00 | HARMONi-3 squamous cohort: ivonescimab+chemo cut progression or death risk 30... |
| CBIO | 2 | gap_brief, reactions | +45.69 | +45.25 | PD-1xVEGF sympathy bid on Summit's HARMONi-3 win - CR-001 is the same class;... |
| CADL | 2 | gap_brief, reactions | -43.68 | -60.17 | FDA Type B minutes say Candel's proposed aglatimagene BLA is insufficient to... |
| AEHL | 2 | gap_brief, reactions | +37.21 | — | — |
| LAES | 2 | gap_brief, options_flow | +35.04 | — | Euronext Paris approved a secondary listing from Dec 2; Friday's semiconducto... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-30/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-27**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 1 | 1: VERA | 4: CAR, CHTR, INIO, SHLS | 0 |
| focus | 12 | 12: ANT, CRWV, FUTU, HLF, INTC, IREN, NVDA, RIG ... | 12: AADX, ARRY, ASTS, BTDR, CAR, CHTR, INIO, JOBY ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **SMMT** moved +75.9% pre-market and the earnings scanner did not look it up.
- **CBIO** moved +45.7% pre-market and the earnings scanner did not look it up.
- **CADL** moved -43.7% pre-market and the earnings scanner did not look it up.
- **SHAZ** settled +25.1% and no routine published a catalyst.
- **RCAT** settled +23.4% and no routine published a catalyst.
- **CTY** settled +19.6% and no routine published a catalyst.
- 14 name(s) carry opposite-signed pre-market moves in different routines (QNME, VEEE, DFLI, AVAT, FBGL).

Full list, with every conflict between routines: `derived/2026-11-30/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-30-pre-market.md`; NTRT gap brief `ntrt/2026-11-30.md`; Pre-market gapper `daily-screens/2026-11-30/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-30-reactions.md`; Asia pre-market `asia-pre-market/2026-11-30.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-30-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-30-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-30.md`; EU/UK settlement `earnings/2026-11-30-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-30.md`; Reversal bullish `daily-screens/2026-11-30/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-30/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-30-post-market.md`; Daily sweep `daily-screens/2026-11-30/daily-sweep.md`; Options flow `options-flow/2026-11-30.md`; International EOD `international-eod/2026-11-30/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

