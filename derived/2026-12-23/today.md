# Today — 2026-12-23

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-23/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-23 · 24 scheduled slot(s) · read-only · content through the last run record

**23 of 24 scheduled slots published** — 9 with degraded sources, 1 declined with a marker.
The names the most pre-market routines saw: **USAR** (4), **MP** (4), **UUUU** (4), **CRML** (3), **ANT** (3).
10 exception(s) need a look - see `derived/2026-12-23/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK · status disagrees | Earnings reminder · no in-scope name reports today |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · Taiwan AI-hardware limit-down cluster; index moves from sam... |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 2 · status disagrees | US pre-market brief · rare earths lead, semis digesting |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK | NTRT gap brief 2026-12-23 · 7 names cleared the four-leg gate |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 4 | US stocks in play (open) - China's rare-earth export curbs rip the critical minerals wh... |
| 09:50 | Pre-open feed 09:50 | SKIPPED | the market is closed - the scanner's pre-market anchor is stale: 47/547 priced rows mat... |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 29 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 2 | intraday breadth & regime snapshot - Cboe volatility feed blocked and the fallback pair... |
| 14:00 | Macro midweek | DEGRADED 2 | US macro calendar Dec 23–25 · two agency pages via search index |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | DEGRADED 4 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | DEGRADED 1 | Bonde reversal bullish, settled read · one history gap, zero passers |
| 16:30 | International EOD | OK | 16 international EOD markets - caps in USD, prices in listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo fallback served the pair |
| 22:30 | Post-market brief | OK · status disagrees | post-market brief 2026-12-23 · futures settled firm, no overnight follow-through |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| USAR | 4 | screen, gap_brief, options_flow, reactions | +7.88 | +4.30 | China's threatened rare-earth export curbs lift domestic magnet names; no new... |
| MP | 4 | screen, gap_brief, options_flow, reactions | +6.77 | -1.84 | China weighs broader rare-earth export curbs in retaliation for the US chip b... |
| UUUU | 4 | screen, gap_brief, options_flow, reactions | +5.58 | +7.55 | Adds Australian monazite feedstock for the White Mesa mill (21 Dec) on top of... |
| CRML | 3 | gap_brief, options_flow, reactions | +16.63 | — | China weighs broader rare-earth export curbs (Reuters, 23 Dec); the Velta tit... |
| ANT | 3 | screen, options_flow, reactions | +2.33 | +10.88 | — |
| NVDA | 3 | screen, options_flow, reminders | +0.70 | +4.37 | — |
| NUAI | 2 | gap_brief, reactions | +20.96 | +11.94 | 8-K at 08:02 ET: 15-year triple-net lease of 180 MW at its Texas campus to a... |
| ZJYL | 2 | gap_brief, reactions | -14.98 | — | Dismisses Enrome LLP as auditor and names Audit Alliance (22 Dec), two days a... |
| HUBG | 2 | gap_brief, reactions | -12.37 | -11.59 | EY steps down as auditor and BDO is appointed, with a January filing roadmap... |
| ALOY | 2 | gap_brief, reactions | +10.40 | +18.48 | Rides the China rare-earth export-curb trade (Reuters, 23 Dec) after a 15.2%... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-23/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-22**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: ASST, FLO, USAR, UUUU | 4: ASTS, ONDS, RBLX, XE | 0 |
| focus | 12 | 12: ANT, ASST, BAND, DHT, FLO, MP, MSTR, NVDA ... | 12: ASTS, BLSM, CARS, CHWY, COMP, MLYS, ONDS, QMCO ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Pre-open feed 09:50** skipped a trading day saying "the market is closed - the scanner's pre-market anchor is stale: 47/54".
- **Earnings reminders**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **NUAI** moved +21.0% pre-market and the earnings scanner did not look it up.
- **CRML** moved +16.6% pre-market and the earnings scanner did not look it up.
- **STK** settled -23.8% and no routine published a catalyst.
- **FRMI** settled +19.8% and no routine published a catalyst.
- **CTY** settled -16.0% and no routine published a catalyst.
- 3 name(s) carry opposite-signed pre-market moves in different routines (VTGN, LASE, RMSG).

Full list, with every conflict between routines: `derived/2026-12-23/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-23-pre-market.md`; NTRT gap brief `ntrt/2026-12-23.md`; Pre-market gapper `daily-screens/2026-12-23/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-23-reactions.md`; Asia pre-market `asia-pre-market/2026-12-23.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-23-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-23-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-23.md`; EU/UK settlement `earnings/2026-12-23-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-23.md`; Reversal bullish `daily-screens/2026-12-23/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-23/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-23-post-market.md`; Daily sweep `daily-screens/2026-12-23/daily-sweep.md`; Options flow `options-flow/2026-12-23.md`; International EOD `international-eod/2026-12-23/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-23-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

