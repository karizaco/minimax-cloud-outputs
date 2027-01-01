# Today — 2026-12-11

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-11/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-11 · 23 scheduled slot(s) · read-only · content through the last run record

**19 of 23 scheduled slots published** — 8 with degraded sources, **4 missing**.
12 exception(s) need a look - see `derived/2026-12-11/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | MISSING |  |
| 06:30 | Asia pre-market | DEGRADED 1 · status disagrees | Asia pre-market reactions · AI-capex rout, chips limit-down |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 3 · status disagrees | US pre-market brief 2026-12-11 · tail tier is a floor, no 08:30 macro print |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | MISSING |  |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 5 | US stocks in play (open) · pace is a screen, not a measurement |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth snapshot · Cboe volatility CDN blocked; pair from Yahoo |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | DEGRADED 5 | US stocks in play (preclose) - the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | Bonde reversal-bullish settled - 2026-12-11 rebuilt late, entry is Monday's open |
| 16:30 | International EOD | DEGRADED 1 | 16 international markets - market_cap in USD, prices in the listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | MISSING |  |
| 18:30 | Daily sweep | MISSING |  |
| 22:30 | Post-market brief | DEGRADED 3 | US post-market tape · no overnight print, substituted universe |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

No name was published by two or more pre-market routines (or the confirmation
view has not been built for this session).

## What changed since the previous board

Compared with the boards of **2026-12-10**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 0 | 0 | 6: AVAV, DNTH, MBX, MOD, NAVN, VKTX | 0 |
| focus | 0 | 0 | 12: AVAV, BTDR, CHWY, CIFR, CLSK, DNTH, FRVO, MARA ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reminders** (03:30) is missing - no artifact and no marker.
- **NTRT gap brief** (08:45) is missing - no artifact and no marker.
- **Stocks in play (settled)** (17:10) is missing - no artifact and no marker.
- **Daily sweep** (18:30) is missing - no artifact and no marker.
- **Asia pre-market**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **ALMS** settled +27.2% and no routine published a catalyst.
- **ANNX** settled +17.1% and no routine published a catalyst.
- **IEP** settled +16.7% and no routine published a catalyst.

Full list, with every conflict between routines: `derived/2026-12-11/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-11-pre-market.md`; Pre-market gapper `daily-screens/2026-12-11/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-11-reactions.md`; Asia pre-market `asia-pre-market/2026-12-11.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-11-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-11-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-11.md`; EU/UK settlement `earnings/2026-12-11-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-11.md`; Reversal bullish `daily-screens/2026-12-11/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-11/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-11-post-market.md`; Options flow `options-flow/2026-12-11.md`; International EOD `international-eod/2026-12-11/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

