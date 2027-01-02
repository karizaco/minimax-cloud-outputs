# Today — 2026-12-16

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-16/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-16 · 24 scheduled slot(s) · read-only · content through the last run record

**24 of 24 scheduled slots published** — 12 with degraded sources.
The names the most pre-market routines saw: **ANNX** (3), **LAES** (3), **EXK** (3), **JBL** (3), **XENE** (2).
19 exception(s) need a look - see `derived/2026-12-16/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | DEGRADED 2 · status disagrees | Earnings reminder Dec 16 · no implied moves; Cboe stale, Yahoo 429 |
| 06:30 | Asia pre-market | DEGRADED 2 | Asia pre-market reactions · Taiwan's limit-up rebound is state-assisted; Korea's flat c... |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 1 · status disagrees | Jabil's beat anchors the AI bid · the Census release was unreachable from this run |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK | NTRT gap brief · screener fallback, 14 actionable names |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 3 | US stocks in play (open) · a late reconstruction of the 09:50 state |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 29 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth snapshot · Cboe volatility CDN blocked, pair from Yahoo |
| 14:00 | Macro midweek | DEGRADED 1 | macro calendar midweek · EIA weekly petroleum read from calendar aggregation, not the E... |
| 15:40 | Reversal bullish | DEGRADED 1 | Bonde reversal-bullish live read · feed 15 min stale, green body fails on the live tape |
| 15:50 | Stocks in play (pre-close) | DEGRADED 5 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | Bonde reversal-bullish settled read · entry is the next session's open |
| 16:30 | International EOD | OK |  |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 3 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | end-of-day sweep and breadth · Cboe VIX CDN 403, Yahoo fallback used |
| 22:30 | Post-market brief | DEGRADED 2 · status disagrees | US post-market brief 16 Dec · index prior closes stale in the quote feed |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| ANNX | 3 | gap_brief, options_flow, reactions | -38.59 | -44.48 | Phase 3 ARCHER II in geographic atrophy cleared the futility analysis but now... |
| LAES | 3 | gap_brief, options_flow, reactions | -24.09 | — | $150M registered direct offering priced at $3.00/share - dilution, led by a H... |
| EXK | 3 | gap_brief, options_flow, reactions | +14.03 | — | First Majestic to acquire Endeavour Silver in a $2.6B all-share deal announce... |
| JBL | 3 | gap_brief, reminders, reactions | +13.85 | +20.77 | Q1 FY2027 adj EPS $4.96 vs FactSet est $4.05; FY2027 net revenue outlook rais... |
| XENE | 2 | gap_brief, reactions | +19.32 | — | Phase 3 X-NOVA2 topline: azetukalner met the primary endpoint in major depres... |
| GYRE | 2 | gap_brief, reactions | +17.59 | -5.59 | — |
| ALKS | 2 | gap_brief, reactions | +15.45 | +27.10 | Mid-stage orexin-agonist trial cut daytime sleepiness in idiopathic hypersomn... |
| PRAX | 2 | gap_brief, reactions | -13.82 | -8.54 | FDA declined to approve relutrigine; complete response letter for the company... |
| ALMR | 2 | gap_brief, reactions | -13.59 | +6.44 | — |
| AG | 2 | gap_brief, reactions | -10.88 | — | Acquires Endeavour Silver for $2.6B in stock, creating an $8.5B primary-silve... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-16/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-15**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: LMND, NUAI, ORCL, RLAY | 4: LAES, LQDA, ORKA, VCYT | 0 |
| focus | 12 | 12: ABVX, FSLY, INFQ, LMND, NET, NUAI, ORCL, QNT ... | 12: CTRI, DMRA, IQMX, IRD, KODK, LAES, LQDA, ORKA ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reminders**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **ANNX** moved -38.6% pre-market and the earnings scanner did not look it up.
- **LAES** moved -24.1% pre-market and the earnings scanner did not look it up.
- **XENE** moved +19.3% pre-market and the earnings scanner did not look it up.
- **ETRA** settled +26.7% and no routine published a catalyst.
- **FRVO** settled +22.6% and no routine published a catalyst.
- **CD** settled +22.0% and no routine published a catalyst.
- 5 name(s) carry opposite-signed pre-market moves in different routines (ANTA, JTAI, LVWR, PLAG, BSEM).

Full list, with every conflict between routines: `derived/2026-12-16/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-16-pre-market.md`; NTRT gap brief `ntrt/2026-12-16.md`; Pre-market gapper `daily-screens/2026-12-16/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-16-reactions.md`; Asia pre-market `asia-pre-market/2026-12-16.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-16-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-16-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-16.md`; EU/UK settlement `earnings/2026-12-16-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-16.md`; Reversal bullish `daily-screens/2026-12-16/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-16/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-16-post-market.md`; Daily sweep `daily-screens/2026-12-16/daily-sweep.md`; Options flow `options-flow/2026-12-16.md`; International EOD `international-eod/2026-12-16/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-16-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

