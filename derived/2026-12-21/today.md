# Today — 2026-12-21

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-21/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-21 · 23 scheduled slot(s) · read-only · content through the last run record

**23 of 23 scheduled slots published** — 9 with degraded sources.
The names the most pre-market routines saw: **ONDS** (3), **GOOGL** (3), **ANT** (3), **CSBR** (2), **ZJYL** (2).
17 exception(s) need a look - see `derived/2026-12-21/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | DEGRADED 2 · status disagrees | Earnings reminder 2026-12-21 · empty roster, two calendar sources blocked |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · one Hong Kong print needed a corporate-action check |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 1 · status disagrees | a satellite JV and three cash deals · cron #19's earnings roster is degraded |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK | NTRT gap brief 2026-12-21 · 16 names cleared the four-leg gate |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) - the chip complex is sold on export controls while Anthropic... |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement · US gap path is mid-session, not a settled close |
| 14:00 | Breadth | DEGRADED 1 | intraday breadth & regime snapshot - Cboe volatility feed blocked, pair served by the Y... |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | DEGRADED 3 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | Bonde reversal bullish (settled) · no name passed the full gate set |
| 16:30 | International EOD | OK | 16 international EOD markets - caps in USD, prices in listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 3 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · VIX pair from the Yahoo fallback |
| 22:30 | Post-market brief | DEGRADED 3 · status disagrees | Post-market brief 2026-12-21 · Asia leg, futures roll, after-hours vendor gap |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| ONDS | 3 | gap_brief, options_flow, reactions | +7.31 | +10.04 | Cyberhawk wins a nationwide FAA BVLOS waiver (17 Dec) - no same-day release f... |
| GOOGL | 3 | options_flow, reminders, reactions | +3.51 | +2.73 | — |
| ANT | 3 | screen, options_flow, reactions | -2.24 | -4.25 | Anthropic's sharp rally ahead of its Nasdaq-100 inclusion has put index-fund... |
| CSBR | 2 | gap_brief, options_flow | +80.59 | +94.07 | Q2 results: revenue +7.6%, data licensing revenue surged, oncology services m... |
| ZJYL | 2 | gap_brief, reactions | -33.50 | — | — |
| CARS | 2 | gap_brief, reactions | +30.71 | +31.96 | Capital One agreed to acquire Cars.com in a definitive agreement (Business Wi... |
| VKTX | 2 | gap_brief, reactions | -17.64 | -27.72 | AbbVie buyout speculation unwinds after a 28% four-session rally (21 Dec) |
| KNOP | 2 | gap_brief, reactions | +16.50 | — | Buyout offer from Knutsen NYK Offshore Tankers at $12.50 per unit (21 Dec) |
| XE | 2 | gap_brief, reactions | +16.07 | +9.25 | X-energy, Amazon and Vistra announce a 1 GW advanced SMR project in Pennsylva... |
| VRXA | 2 | gap_brief, reactions | +12.68 | — | Johnson & Johnson signs a $1.1bn T-cell engager collaboration with Veraxa (21... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-21/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-18**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: ANT, LAES, QNT, RGTI | 2: ALAB, WOLF | 0 |
| focus | 12 | 12: AMPX, ANT, ARQQ, BTDR, CHPT, FLY, JOBY, LAES ... | 12: AGLT, ALAB, BGIN, BRUN, CMPS, CRDO, GLXY, PENG ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reminders**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **ZJYL** moved -33.5% pre-market and the earnings scanner did not look it up.
- **CARS** moved +30.7% pre-market and the earnings scanner did not look it up.
- **VKTX** moved -17.6% pre-market and the earnings scanner did not look it up.
- **NAVI** settled +18.1% and no routine published a catalyst.
- **CTY** settled -18.1% and no routine published a catalyst.
- **INDP** settled -17.1% and no routine published a catalyst.
- 11 name(s) carry opposite-signed pre-market moves in different routines (GMHS, RVLV, ENGS, INUV, ITOC).

Full list, with every conflict between routines: `derived/2026-12-21/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-21-pre-market.md`; NTRT gap brief `ntrt/2026-12-21.md`; Pre-market gapper `daily-screens/2026-12-21/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-21-reactions.md`; Asia pre-market `asia-pre-market/2026-12-21.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-21-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-21-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-21.md`; EU/UK settlement `earnings/2026-12-21-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-21.md`; Reversal bullish `daily-screens/2026-12-21/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-21/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-21-post-market.md`; Daily sweep `daily-screens/2026-12-21/daily-sweep.md`; Options flow `options-flow/2026-12-21.md`; International EOD `international-eod/2026-12-21/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-21-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

