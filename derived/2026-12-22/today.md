# Today — 2026-12-22

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-22/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-22 · 23 scheduled slot(s) · read-only · content through the last run record

**22 of 23 scheduled slots published** — 8 with degraded sources, **1 missing**.
The names the most pre-market routines saw: **UAMY** (3), **MP** (3), **NVDA** (3), **ONDS** (3), **ANT** (3).
10 exception(s) need a look - see `derived/2026-12-22/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK · status disagrees | Earnings reminder · one in-scope US name reports today |
| 06:30 | Asia pre-market | OK · status disagrees | Asia pre-market reactions · chip-export-control shock hit the AI complex; autos and pro... |
| 08:00 | Earnings reactions | DEGRADED 1 · status disagrees | US chip export-control selloff · EU rows are live mid-session, not settled |
| 08:30 | Pre-market brief | DEGRADED 1 · status disagrees | the chip complex is repriced by a vote - cron #19's option-chain leg is stale upstream |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | MISSING |  |
| 08:45 | NTRT gap brief | OK | NTRT gap brief 2026-12-22 - 8 names cleared the four-leg gate |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 3 | US stocks in play (open) - the House passes the chip-export package 331-0 and the semic... |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | OK |  |
| 14:00 | Breadth | DEGRADED 2 | intraday breadth & regime snapshot - Cboe volatility feed blocked and the fallback pair... |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | DEGRADED 4 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | Bonde reversal bullish settled read · no name cleared every gate on the settled close |
| 16:30 | International EOD | OK | 16 international EOD markets - caps in USD, prices in listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · VIX pair from the Yahoo fallback |
| 22:30 | Post-market brief | DEGRADED 3 · status disagrees | chip-export bill split the tape · index down but equal-weight up |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| UAMY | 3 | gap_brief, options_flow, reactions | +14.68 | +36.24 | China critical-minerals retaliation risk after the House chip-export vote; an... |
| MP | 3 | gap_brief, options_flow, reactions | +5.08 | +13.95 | China critical-minerals curbs and the Pentagon 1 Jan rare-earth magnet ban li... |
| NVDA | 3 | options_flow, reminders, reactions | -4.96 | -4.60 | — |
| ONDS | 3 | screen, options_flow, reactions | -4.07 | -8.54 | — |
| ANT | 3 | gap_brief, options_flow, reactions | -3.03 | -7.14 | — |
| RIVN | 3 | screen, options_flow, reactions | -1.66 | -5.20 | — |
| PEPG | 2 | gap_brief, reactions | +17.58 | +7.76 | — |
| CGEM | 2 | gap_brief, reactions | -10.61 | -15.69 | Phase 1 CLN-978 autoimmune data (8-K, 07:03 ET) disclosed one Grade 3 ICANS e... |
| AXTI | 2 | gap_brief, reactions | -8.53 | -15.04 | Chip-export-control selloff (House 331-0, 22 Dec) plus a research note on Chi... |
| AGLT | 2 | gap_brief, reactions | -8.41 | -2.17 | Gives back part of a 57% three-day rally after the $300M-plus Digit 5 order u... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-22/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-21**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: ASTS, ONDS, RBLX, XE | 4: ANT, LAES, QNT, RGTI | 0 |
| focus | 12 | 12: ASTS, BLSM, CARS, CHWY, COMP, MLYS, ONDS, QMCO ... | 12: AMPX, ANT, ARQQ, BTDR, CHPT, FLY, JOBY, LAES ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Pre-market gapper** (08:34) is missing - no artifact and no marker.
- **Earnings reminders**: the banner and the front matter disagree about its status.
- **Asia pre-market**: the banner and the front matter disagree about its status.
- **Earnings reactions**: the banner and the front matter disagree about its status.
- **PEPG** moved +17.6% pre-market and the earnings scanner did not look it up.
- **LIS** settled -26.7% and no routine published a catalyst.
- **NB** settled +17.1% and no routine published a catalyst.
- **KOS** settled +15.5% and no routine published a catalyst.
- 5 name(s) carry opposite-signed pre-market moves in different routines (CIGL, EOSE, NWTG, BFRI, LUCY).

Full list, with every conflict between routines: `derived/2026-12-22/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-22-pre-market.md`; NTRT gap brief `ntrt/2026-12-22.md`; Earnings reactions `earnings/2026-12-22-reactions.md`; Asia pre-market `asia-pre-market/2026-12-22.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-22-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-22-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-22.md`; EU/UK settlement `earnings/2026-12-22-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-22.md`; Reversal bullish `daily-screens/2026-12-22/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-22/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-22-post-market.md`; Daily sweep `daily-screens/2026-12-22/daily-sweep.md`; Options flow `options-flow/2026-12-22.md`; International EOD `international-eod/2026-12-22/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-22-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

