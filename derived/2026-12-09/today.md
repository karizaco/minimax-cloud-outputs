# Today — 2026-12-09

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-09/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-09 · 23 scheduled slot(s) · read-only · content through the last run record

**23 of 23 scheduled slots published** — 5 with degraded sources.
The names the most pre-market routines saw: **MOD** (3), **CHWY** (3), **SAIL** (3), **MBX** (2), **DNTH** (2).
10 exception(s) need a look - see `derived/2026-12-09/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK · status disagrees | Asia pre-market reactions - chip-equipment rout, Taiwan AI-hardware limit-ups |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 4 · status disagrees | US pre-market brief 2026-12-09 · the 3% band is complete, the tail is a floor |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | DEGRADED 2 | NTRT gap brief 2026-12-09 · 13 of 411 names are tradeable |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | OK | US stocks in play, 09:50 open board · pace is a screen, not a measurement |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | OK |  |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth snapshot · Cboe volatility CDN blocked; pair recovered from Yahoo |
| 14:00 | Macro midweek | OK · status disagrees | macro calendar midweek · FOMC hiked 25bp at 2:00 PM ET today, CPI tomorrow |
| 15:40 | Reversal bullish | OK | Bonde reversal bullish 3:55 · zero passers, no trade today |
| 15:50 | Stocks in play (pre-close) | OK | US stocks in play · pre-close; session volume is a floor |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | not started | the routine had not started publishing yet |
| 16:30 | International EOD | OK | 16 international markets - market_cap in USD, prices in the listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · four degraded sources; volume settled from Yahoo |
| 18:30 | Daily sweep | OK |  |
| 22:30 | Post-market brief | DEGRADED 1 | 9 Dec post-market brief · one stale prior close in the volatility quote row |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| MOD | 3 | gap_brief, options_flow, reactions | +24.00 | +22.72 | Samsung to acquire for $267.35 per share in cash, about $14.5B equity value -... |
| CHWY | 3 | gap_brief, options_flow, reactions | +10.70 | +28.18 | Q3 FY2026 results (reported 2026-12-09): net sales $3.38B, +8.3% y/y, gross m... |
| SAIL | 3 | screen, gap_brief, reactions | -6.01 | -8.56 | Q4 2026 results, report date 2026-12-08 (Nasdaq earnings calendar; no headlin... |
| MBX | 2 | gap_brief, reactions | +30.67 | +63.87 | Phase 1 topline: up to 10.6% mean weight loss at 12 weeks vs 0.3% pooled plac... |
| DNTH | 2 | gap_brief, reactions | +20.66 | +20.97 | Phase 2 MoMeNtum: claseprubart 300mg +20.7 kPa and 600mg +27.1 kPa grip stren... |
| MAMA | 2 | gap_brief, reactions | -18.42 | -23.72 | Q3 FY2027 results (reported 2026-12-08): EPS -$0.02 vs +$0.07 est (miss); rev... |
| WOOF | 2 | gap_brief, reactions | -17.72 | -24.10 | Q3 2026 results (reported 2026-12-08): net sales $1.5B, -0.3%, comps +0.2%, n... |
| PLAB | 2 | gap_brief, reactions | -14.52 | -22.96 | Q4 FY2026 results (reported 2026-12-09): revenue $220.3M, +2.1% y/y, GAAP dil... |
| AVAV | 2 | gap_brief, reactions | +14.20 | +33.72 | Q2 FY2027 results (reported 2026-12-08): record revenue $549.5M, +16% y/y, bo... |
| ASPN | 2 | gap_brief, reactions | -13.13 | -9.31 | $45.1M public offering priced at $4.10 (11.0M shares plus a 1.65M option) to... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-09/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-08**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 6 | 5: APP, FSLY, FTNT, LUMN, SAIL | 5: CELH, LAES, MOD, NUAI, RBLX | 1: CHTR |
| focus | 12 | 11: APP, EXTR, FRHC, FSLY, FTNT, LUMN, OC, QNST ... | 11: CELH, CRTO, LAES, MOD, NUAI, OOMA, RBLX, SENS ... | 1: CHTR |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Asia pre-market**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **Macro midweek**: the banner and the front matter disagree about its status.
- **MBX** moved +30.7% pre-market and the earnings scanner did not look it up.
- **MOD** moved +24.0% pre-market and the earnings scanner did not look it up.
- **DNTH** moved +20.7% pre-market and the earnings scanner did not look it up.
- **CHRN** settled -18.2% and no routine published a catalyst.
- **PCT** settled +17.2% and no routine published a catalyst.
- **MPLT** settled +16.3% and no routine published a catalyst.
- 4 name(s) carry opposite-signed pre-market moves in different routines (FRTT, INTZ, ZBAO, EMAT).

Full list, with every conflict between routines: `derived/2026-12-09/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-09-pre-market.md`; NTRT gap brief `ntrt/2026-12-09.md`; Pre-market gapper `daily-screens/2026-12-09/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-09-reactions.md`; Asia pre-market `asia-pre-market/2026-12-09.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-09-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-09-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-09.md`; EU/UK settlement `earnings/2026-12-09-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-09.md`; Reversal bullish `daily-screens/2026-12-09/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-09/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-09-post-market.md`; Daily sweep `daily-screens/2026-12-09/daily-sweep.md`; Options flow `options-flow/2026-12-09.md`; International EOD `international-eod/2026-12-09/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-09-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

