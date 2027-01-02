# Today — 2026-12-24

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-24/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-24 · 24 scheduled slot(s) · read-only · content through the last run record

**21 of 24 scheduled slots published** — 11 with degraded sources, 2 declined with a marker, **1 missing**.
The names the most pre-market routines saw: **UUUU** (4), **XIFR** (3), **CMRC** (3), **MP** (3), **WYFI** (2).
13 exception(s) need a look - see `derived/2026-12-24/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK | 19-earnings-reminder-daily · empty roster, Christmas Eve |
| 06:30 | Asia pre-market | DEGRADED 1 | Asia pre-market reactions · HK ex-date register unreachable |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 2 · status disagrees | US pre-market brief · XIFR merger, rare earths unwind |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | DEGRADED 1 | NTRT gap brief 2026-12-24 · 5 names cleared the four-leg gate |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 5 | US stocks in play (open) · cash M&A, a rare-earth give-back and a Bitcoin bid on a half... |
| 09:50 | Pre-open feed 09:50 | SKIPPED | the market is closed - the scanner's pre-market anchor is stale: 33/515 priced rows mat... |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 3 | intraday breadth & regime snapshot - Cboe volatility feed blocked, no second volatility... |
| 15:40 | Reversal bullish | DEGRADED 1 | Bonde reversal-bullish 15:40 ET · one quote leg rate-limited, screen data path ok |
| 15:50 | Stocks in play (pre-close) | MISSING |  |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 30 rows · US gap path is the settled 16:00 close |
| 16:25 | Reversal settled | DEGRADED 1 | Bonde reversal bullish, settled read · reconstruction of 24 Dec, zero passers |
| 16:30 | International EOD | OK | 10 international EOD markets traded, 6 closed for Christmas Eve - caps in USD, prices i... |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | SKIPPED | pre-close board us-stocks-in-play/2026-12-24.md was never published - cron #17's 15:50... |
| 18:30 | Daily sweep | DEGRADED 2 | US end-of-day screener sweep · Cboe 403 and bridge quota, Nasdaq/Yahoo fallbacks served |
| 22:30 | Post-market brief | DEGRADED 1 · status disagrees | US post-market brief · no overnight futures print before the holiday weekend |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| UUUU | 4 | screen, gap_brief, options_flow, reactions | -5.50 | +3.05 | — |
| XIFR | 3 | gap_brief, options_flow, reactions | +93.74 | +95.64 | Ares Management to acquire XPLR Infrastructure for $11.00/unit in cash - a ~1... |
| CMRC | 3 | gap_brief, options_flow, reactions | +26.46 | +28.00 | Haveli Investments to acquire Commerce.com for $4.15/share in cash (~$380M en... |
| MP | 3 | gap_brief, options_flow, reactions | -5.61 | +3.69 | Giving back Wednesday's China export-curb rally (Reuters, Dec 23); no company... |
| WYFI | 2 | gap_brief, reactions | -13.30 | -11.23 | Dec 23 filing cut its signed cloud-contract revenue forecast from ~$365M/yr a... |
| USAR | 2 | gap_brief, reactions | -9.75 | +4.72 | Giving back Wednesday's China export-curb rally (Reuters, Dec 23); separately... |
| ALOY | 2 | screen, reactions | -9.19 | -1.28 | — |
| CRML | 2 | gap_brief, reactions | -7.67 | — | Giving back Wednesday's China export-curb rally (Reuters, Dec 23); Velta tita... |
| ASST | 2 | gap_brief, reactions | +4.41 | +7.33 | — |
| BMNR | 2 | options_flow, reactions | +2.94 | +3.40 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-24/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-23**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 5 | 4: ALM, ERAS, NUAI, SHAZ | 3: ASST, FLO, USAR | 1: UUUU |
| focus | 12 | 11: ABVX, ALM, ALOY, BHF, BRUN, CRWV, ERAS, HYMC ... | 11: ANT, ASST, BAND, DHT, FLO, MP, MSTR, NVDA ... | 1: UUUU |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Stocks in play (pre-close)** (15:50) is missing - no artifact and no marker.
- **Pre-open feed 09:50** skipped a trading day saying "the market is closed - the scanner's pre-market anchor is stale: 33/51".
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **Earnings bell read**: the banner and the front matter disagree about its status.
- **XIFR** moved +93.7% pre-market and the earnings scanner did not look it up.
- **CMRC** moved +26.5% pre-market and the earnings scanner did not look it up.
- **ATER** settled -31.9% and no routine published a catalyst.
- **LIS** settled +25.2% and no routine published a catalyst.
- **AGLT** settled +22.8% and no routine published a catalyst.

Full list, with every conflict between routines: `derived/2026-12-24/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-24-pre-market.md`; NTRT gap brief `ntrt/2026-12-24.md`; Pre-market gapper `daily-screens/2026-12-24/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-24-reactions.md`; Asia pre-market `asia-pre-market/2026-12-24.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-24-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-24-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-24.md`; EU/UK settlement `earnings/2026-12-24-reactions-settled.md`
- **Into the close:** Reversal bullish `daily-screens/2026-12-24/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-24/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-24-post-market.md`; Daily sweep `daily-screens/2026-12-24/daily-sweep.md`; Options flow `options-flow/2026-12-24.md`; International EOD `international-eod/2026-12-24/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

