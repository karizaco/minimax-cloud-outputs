# Today — 2026-12-31

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-31/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-31 · 24 scheduled slot(s) · read-only · content through 2026-12-31T18:39:32-0500

**23 of 24 scheduled slots published** — 11 with degraded sources, 7 late, **1 missing**.
The names the most pre-market routines saw: **JLHL** (3), **MSTR** (3), **RBRK** (3), **TGB** (2), **IE** (2).
8 exception(s) need a look - see `derived/2026-12-31/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK | earnings reminder 2026-12-31 · year-end session, no S&P 500 or $50B reporter |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · Tokyo and Seoul shut for the year-end |
| 08:00 | Earnings reactions | DEGRADED 2 · LATE 136 min | earnings-reaction scanner · late reconstruction of the 08:00 ET slot, 132 min after its... |
| 08:30 | Pre-market brief | DEGRADED 4 · LATE | agentic pre-market brief 2026-12-31 · published 93 min late, after the open |
| 08:30 | Pre-open feed 08:30 | OK · LATE 109 min |  |
| 08:34 | Pre-market gapper | DEGRADED 4 · LATE 209 min | US pre-market gap board · the tape origin was blocked, so print size is unevidenced |
| 08:45 | NTRT gap brief | DEGRADED 3 · LATE 157 min | copper-tariff bid lifts the screen · published 78 min late, after the open |
| 09:20 | Brief refresh 09:20 | OK · LATE 68 min |  |
| 09:45 | Focus RVOL | OK · LATE |  |
| 09:50 | Stocks in play (open) | DEGRADED 4 | US stocks in play (open) · copper tariff re-rates the metals, oil jumps on Iran |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 21 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth, intraday 14:00 ET - Cboe volatility feed 403, Yahoo fallback |
| 15:40 | Reversal bullish | OK | reversal-bullish-3_55 live scan · provisional 15:40 ET read, no name cleared the volume... |
| 15:50 | Stocks in play (pre-close) | DEGRADED 3 | US stocks in play (preclose) · session volume is a floor, not settled |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | DEGRADED 1 | EU/UK earnings-reaction settlement, 21 rows · US gap path is mid-session, not a settled... |
| 16:25 | Reversal settled | OK | Bonde reversal bullish, settled read · one candidate, none promoted |
| 16:30 | International EOD | OK | 10 international EOD markets traded, 6 closed for the year-end holiday - caps in USD, p... |
| 16:35 | Options flow | OK | unusual options flow, top-60 relative screen · 6 name(s) without a listed options series |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume re-read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback |
| 22:30 | Post-market brief | MISSING |  |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| JLHL | 3 | screen, gap_brief, reactions | +15.06 | — | Zijin Mining confirms the Julong (Tibet) copper resource and reserve filing p... |
| MSTR | 3 | gap_brief, options_flow, reactions | +6.14 | +2.69 | Bitcoin back above $50,000 after +4.8% on Dec 30 to $49,938; Dec 28 8-K: no B... |
| RBRK | 3 | screen, gap_brief, reactions | +3.18 | +2.07 | Cybersecurity rally, third straight session, on Google's disclosure of code t... |
| TGB | 2 | gap_brief, reactions | +18.83 | — | Copper tariff decision - Trump set a 15% refined-copper import tariff from 20... |
| IE | 2 | gap_brief, reactions | +15.72 | +16.67 | Same refined-copper tariff: COMEX copper +11.3% to $6.10/lb overnight; Ivanho... |
| FCX | 2 | gap_brief, reactions | +11.73 | +12.53 | Copper tariff (15% from Jan 1, 2027) lifted COMEX copper ~11%; Freeport is th... |
| HBM | 2 | gap_brief, reactions | +10.90 | — | Copper-tariff beta: COMEX copper +11.3% to $6.10/lb overnight on the Dec 30 S... |
| CYPH | 2 | gap_brief, reactions | +9.47 | -1.70 | Zcash broke $1,000 (+12.7%) after Grayscale's ZCSH ETF took $27.7M on Dec 30;... |
| ERO | 2 | gap_brief, reactions | +7.49 | — | Copper-tariff beta: LME 3M copper up as much as 8.1% to $12,974/t on the Dec... |
| SCCO | 2 | gap_brief, reactions | +6.99 | +4.51 | Copper-tariff beta: front-month US copper +11.3% to $6.10/lb overnight after... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-31/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-30**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 7 | 6: BB, JLHL, NET, NTSK, RBRK, WOLF | 3: IONQ, OKTA, USAR | 1: S |
| focus | 12 | 9: BB, FSLY, JLHL, NET, NTSK, PLAY, RBRK, RDWR ... | 9: ALLT, FEIM, IONQ, NGL, OKTA, QMCO, RXRX, USAR ... | 3: ARQQ, RPD, S |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Post-market brief** (22:30) is missing - no artifact and no marker.

Full list, with every conflict between routines: `derived/2026-12-31/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-31-pre-market.md`; NTRT gap brief `ntrt/2026-12-31.md`; Pre-market gapper `daily-screens/2026-12-31/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-31-reactions.md`; Asia pre-market `asia-pre-market/2026-12-31.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-31-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-31-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-31.md`; EU/UK settlement `earnings/2026-12-31-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-31.md`; Reversal bullish `daily-screens/2026-12-31/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-31/breadth-snapshot.md`
- **After the close:** Daily sweep `daily-screens/2026-12-31/daily-sweep.md`; Options flow `options-flow/2026-12-31.md`; International EOD `international-eod/2026-12-31/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-31-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

