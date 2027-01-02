# Today — 2026-12-28

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-28/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-28 · 24 scheduled slot(s) · read-only · content through 2026-12-28T18:35:55-0500

**24 of 24 scheduled slots published** — 11 with degraded sources, 1 late.
The names the most pre-market routines saw: **USAR** (3), **UUUU** (3), **LAES** (3), **IREN** (3), **MP** (3).
2 exception(s) need a look - see `derived/2026-12-28/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK | 19-earnings-reminder-daily · empty roster, first session after Christmas |
| 06:30 | Asia pre-market | DEGRADED 1 | Asia pre-market reactions · HK ex-date register partly unreachable |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 3 | US pre-market brief · rare earths bid, chips sold, published 22 min late |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | DEGRADED 2 | US pre-market gap board · no executed tape, so the Focus book is unmeasured |
| 08:45 | NTRT gap brief | OK · LATE 21 min | NTRT gap brief 2026-12-28 · 8 names cleared the four-leg gate |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK | cron #07 focus-rvol 09:45 ET · broad tape, 11.79% of names above 1.5x |
| 09:50 | Stocks in play (open) | DEGRADED 3 | US stocks in play (open) · the chip bill takes AI hardware down and rare earths up |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK | cross-asset correlation snapshot · regime unchanged, no pair past the 0.07 threshold |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 4 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 3 | intraday breadth & regime snapshot · Cboe volatility feed blocked, Yahoo fallback bar o... |
| 15:40 | Reversal bullish | OK | Bonde reversal-bullish 15:40 ET · no candidate; thin tape, no washout |
| 15:50 | Stocks in play (pre-close) | DEGRADED 4 | US stocks in play (preclose) · the chip bill takes AI hardware down and rare earths up |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | DEGRADED 1 | EU/UK earnings-reaction settlement, 4 rows · US gap path is the settled 16:00 close |
| 16:25 | Reversal settled | OK | Bonde reversal-bullish settled 16:25 ET · no candidate; thin post-holiday tape |
| 16:30 | International EOD | OK | 13 international EOD markets traded, 3 closed for Boxing Day - caps in USD, prices in l... |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume re-read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 2 | US end-of-day screener sweep · Cboe 403; shibui holiday bar forced the session back to... |
| 22:30 | Post-market brief | DEGRADED 1 | US post-market brief · no S&P 500 earnings after the bell, CBOE page blocked |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| USAR | 3 | screen, gap_brief, reactions | +9.11 | +13.13 | Trump said he would let the China chip bill pass and is allowing the Export C... |
| UUUU | 3 | gap_brief, options_flow, reactions | +6.52 | +5.78 | Australian monazite purchase agreement to feed the White Mesa rare-earth magn... |
| LAES | 3 | gap_brief, options_flow, reactions | -6.36 | — | Announced a $150M strategic capital allocation for 2027 to accelerate Made in... |
| IREN | 3 | screen, options_flow, reactions | -5.60 | — | — |
| MP | 3 | gap_brief, options_flow, reactions | +4.64 | +1.27 | Rare-earth group rallied after Trump said he would let the chip bill pass (Re... |
| MSTR | 3 | screen, options_flow, reactions | -4.37 | -3.49 | — |
| SNDK | 3 | screen, options_flow, reactions | -4.36 | +0.27 | — |
| AGLT | 3 | screen, gap_brief, reactions | -4.12 | -11.20 | — |
| NVDA | 3 | screen, options_flow, reactions | -2.38 | +0.07 | — |
| ANT | 3 | screen, options_flow, reactions | -1.70 | -1.85 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-28/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-24**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: AGLT, ONDS, SNDK, USAR | 5: ALM, ERAS, NUAI, SHAZ, UUUU | 0 |
| focus | 12 | 12: AGLT, ANT, CMRC, GLXY, IREN, MSTR, NVDA, ONDS ... | 12: ABVX, ALM, ALOY, BHF, BRUN, CRWV, ERAS, HYMC ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **PDX** settled -17.6% and no routine published a catalyst.
- 7 name(s) carry opposite-signed pre-market moves in different routines (NSPR, OMSW, NXB, FFR, SMSI).

Full list, with every conflict between routines: `derived/2026-12-28/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-28-pre-market.md`; NTRT gap brief `ntrt/2026-12-28.md`; Pre-market gapper `daily-screens/2026-12-28/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-28-reactions.md`; Asia pre-market `asia-pre-market/2026-12-28.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-28-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-28-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-28.md`; EU/UK settlement `earnings/2026-12-28-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-28.md`; Reversal bullish `daily-screens/2026-12-28/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-28/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-28-post-market.md`; Daily sweep `daily-screens/2026-12-28/daily-sweep.md`; Options flow `options-flow/2026-12-28.md`; International EOD `international-eod/2026-12-28/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-28-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

