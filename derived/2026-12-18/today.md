# Today — 2026-12-18

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-18/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-18 · 23 scheduled slot(s) · read-only · content through the last run record

**23 of 23 scheduled slots published** — 8 with degraded sources.
The names the most pre-market routines saw: **MU** (3), **SNDK** (3), **PRGS** (2), **TROO** (2), **DGXX** (2).
14 exception(s) need a look - see `derived/2026-12-18/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK · status disagrees | Carnival and Darden are the only S&P 500 names reporting - a thin pre-holiday session |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · all four markets traded on 18 Dec |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 1 · status disagrees | a tender offer on a thin tape · Yahoo's news API was rate-limited from this egress |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK | NTRT gap brief 2026-12-18 · five names cleared the four-leg gate |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 3 | US stocks in play (open) · Micron's guidance is dragging the whole chip complex |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement · US gap path is mid-session, not a settled close |
| 14:00 | Breadth | OK |  |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | DEGRADED 4 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | DEGRADED 1 | Bonde reversal-bullish settled read · one survivor could not be evaluated |
| 16:30 | International EOD | OK | 16 international EOD markets - caps in USD, prices in listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 3 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · VIX pair from the Yahoo fallback |
| 22:30 | Post-market brief | DEGRADED 2 · status disagrees | US post-market brief 18 Dec · three-day melt-up, Micron -6.2% on a soft guide |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| MU | 3 | gap_brief, options_flow, reactions | -5.56 | -6.21 | Q2 results: export controls, weak China consumer demand and data-centre regul... |
| SNDK | 3 | gap_brief, options_flow, reactions | -5.32 | -4.38 | Fell with the memory complex after Micron's report; -5.9% at $90.90 at 08:05... |
| PRGS | 2 | gap_brief, reactions | -13.31 | -21.74 | Preliminary Q4 revenue $288M vs $297-305M guided, GAAP EPS loss ~$0.74 on sal... |
| TROO | 2 | gap_brief, reactions | +12.73 | — | FTF subsidiary lays out the 247paddock AI horse-racing plan and a proposed HK... |
| DGXX | 2 | gap_brief, reactions | +8.28 | — | Five-year, $171.6M AI inference contract with a leading AI compute platform o... |
| NEXT | 2 | gap_brief, reactions | +7.94 | +8.47 | TotalEnergies to co-develop three more Rio Grande LNG trains, taking 22.8% an... |
| DRI | 2 | gap_brief, reminders | +7.81 | +5.82 | Q2 FY27 sales +6.0% to $3.29B, comps +3.0%, diluted EPS $2.21 (+6.3%); FY27 o... |
| ELRY | 2 | gap_brief, reactions | +7.54 | +2.62 | — |
| GTE | 2 | gap_brief, reactions | +7.04 | — | $80M modified Dutch auction tender offer at $9.95-$10.95, commencing today af... |
| ASST | 2 | gap_brief, reactions | -6.75 | +2.40 | Bitcoin pullback (BTC -1.8% pre-market) after the 14 Dec disclosure of 768 BT... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-18/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-17**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 2 | 2: ALAB, WOLF | 8: CBRS, EXK, FLNC, FRVO, ORKA, SHAZ, TXG, XENE | 0 |
| focus | 12 | 12: AGLT, ALAB, BGIN, BRUN, CMPS, CRDO, GLXY, PENG ... | 12: ALKS, CBRS, EXK, FLNC, FRVO, ICHR, JBL, ORKA ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reminders**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **LIS** settled +54.8% and no routine published a catalyst.
- **YSS** settled +36.9% and no routine published a catalyst.
- **IEP** settled +29.4% and no routine published a catalyst.
- 2 name(s) carry opposite-signed pre-market moves in different routines (MMA, DDC).

Full list, with every conflict between routines: `derived/2026-12-18/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-18-pre-market.md`; NTRT gap brief `ntrt/2026-12-18.md`; Pre-market gapper `daily-screens/2026-12-18/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-18-reactions.md`; Asia pre-market `asia-pre-market/2026-12-18.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-18-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-18-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-18.md`; EU/UK settlement `earnings/2026-12-18-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-18.md`; Reversal bullish `daily-screens/2026-12-18/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-18/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-18-post-market.md`; Daily sweep `daily-screens/2026-12-18/daily-sweep.md`; Options flow `options-flow/2026-12-18.md`; International EOD `international-eod/2026-12-18/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-18-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

