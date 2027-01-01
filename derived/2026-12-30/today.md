# Today — 2026-12-30

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-30/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-30 · 25 scheduled slot(s) · read-only · content through 2026-12-31T05:26:09-0500

**24 of 25 scheduled slots published** — 12 with degraded sources, **1 missing**.
The names the most pre-market routines saw: **CRML** (3), **IONQ** (3), **USAR** (3), **JLHL** (2), **CYPH** (2).
5 exception(s) need a look - see `derived/2026-12-30/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | DEGRADED 3 | earnings reminder 2026-12-30 · no in-scope reporter; three source paths blocked |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · four markets open; HK AI names hit by lock-up expiries |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 1 | . US pre-market brief 2026-12-30 . cyber bid on thin books, FOMC minutes mid-session |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | DEGRADED 3 | US pre-market gap board · the tape of record was substituted, so print size is unevidenced |
| 08:45 | NTRT gap brief | OK | JLHL +28.2% is the day's heavy book · no confirmed driver on the heaviest book |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) · cyber complex bid, rare-earth trade reverses |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 27 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth, intraday 14:00 ET · Cboe volatility feed 403, Yahoo fallback |
| 14:00 | Macro midweek | DEGRADED 6 | US macro calendar Dec 30 - Jan 1 · minutes printed, agency calendars blocked |
| 15:40 | Reversal bullish | OK | 0 candidates of 814 names scanned · year-end volume contraction blocks the volume-convi... |
| 15:50 | Stocks in play (pre-close) | DEGRADED 2 | US stocks in play (preclose) · session volume is a floor, not settled |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | DEGRADED 1 | EU/UK earnings-reaction settlement, 27 rows · US gap path read through the 16:00 bell |
| 16:25 | Reversal settled | OK | Bonde reversal bullish, settled read · year-end volume floor blocked every name |
| 16:30 | International EOD | MISSING |  |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume re-read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback |
| 22:30 | Post-market brief | DEGRADED 1 | US post-market brief · CBOE put/call page blocked from this egress |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| CRML | 3 | gap_brief, options_flow, reactions | +5.74 | — | China weighs broader rare-earth export curbs, possibly an outright ban, as Th... |
| IONQ | 3 | screen, options_flow, reactions | +2.81 | +5.83 | — |
| USAR | 3 | screen, gap_brief, options_flow | +0.41 | -8.43 | USAR is drawing attention as traders bet that China may restrict rare-earth e... |
| JLHL | 2 | gap_brief, reactions | +36.11 | — | no fresh catalyst found - the nearest fresh item is parent Zijin Mining's Jul... |
| CYPH | 2 | gap_brief, reactions | +11.09 | +24.30 | — |
| SHAZ | 2 | gap_brief, reactions | +9.44 | -6.95 | Oversubscribed US$330M strategic financing for the first 80MW at Albury, anch... |
| BB | 2 | gap_brief, options_flow | +5.41 | — | No company release - bid into Nvidia's CES showcase on a 'Physical AI' narrat... |
| RPD | 2 | screen, reactions | +4.66 | +5.01 | watchlist (not checked) |
| OKTA | 2 | screen, reactions | +3.76 | +4.78 | watchlist (not checked) |
| BMNR | 2 | options_flow, reactions | +3.06 | -1.57 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-30/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-29**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 3: IONQ, OKTA, S | 4: CIFR, CRML, UUUU, YOU | 1: USAR |
| focus | 12 | 11: ALLT, ARQQ, FEIM, IONQ, NGL, OKTA, QMCO, RPD ... | 11: ALOY, ANT, API, BSP, CIFR, CRML, SNDK, UAMY ... | 1: USAR |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **International EOD** (16:30) is missing - no artifact and no marker.
- **IRLA** settled -17.0% and no routine published a catalyst.
- **NUAI** settled -16.5% and no routine published a catalyst.
- **FRMI** settled -16.4% and no routine published a catalyst.
- 6 name(s) carry opposite-signed pre-market moves in different routines (CYCU, CHSN, PBM, AIDX, AQMS).

Full list, with every conflict between routines: `derived/2026-12-30/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-30-pre-market.md`; NTRT gap brief `ntrt/2026-12-30.md`; Pre-market gapper `daily-screens/2026-12-30/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-30-reactions.md`; Asia pre-market `asia-pre-market/2026-12-30.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-30-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-30-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-30.md`; EU/UK settlement `earnings/2026-12-30-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-30.md`; Reversal bullish `daily-screens/2026-12-30/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-30/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-30-post-market.md`; Daily sweep `daily-screens/2026-12-30/daily-sweep.md`; Options flow `options-flow/2026-12-30.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-30-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

