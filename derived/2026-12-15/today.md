# Today — 2026-12-15

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-15/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-15 · 23 scheduled slot(s) · read-only · content through the last run record

**23 of 23 scheduled slots published** — 9 with degraded sources.
The names the most pre-market routines saw: **ORCL** (3), **ABSI** (2), **KMTS** (2), **SMHI** (2), **KOD** (2).
6 exception(s) need a look - see `derived/2026-12-15/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | DEGRADED 1 | Asia pre-market reactions · AI de-risking hits Korea hardest; HKEX register unreachable |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | OK | Oracle’s AI-cloud beat anchors the tape · biotech splits both ways, two cash deals carr... |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | DEGRADED 1 | NTRT gap brief · pre-open tape drivers unusable |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 3 | US stocks in play (open) · pace is a screen, not a measurement |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 29 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth snapshot · Cboe volatility CDN blocked, pair from Yahoo |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | DEGRADED 5 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | reversal-bullish-settled, no qualifying name · zero names cleared every gate on the set... |
| 16:30 | International EOD | DEGRADED 1 | 16 international markets · market_cap in USD, prices in the listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US large-cap end-of-day sweep · Cboe volatility CDN blocked; pair from Yahoo |
| 22:30 | Post-market brief | OK | US post-market brief · two-day slide, overnight futures partially reversing |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| ORCL | 3 | gap_brief, options_flow, reactions | +4.38 | +9.91 | Oracle announces Strong Q2 Results, beating revenue guidance by nearly $1 bil... |
| ABSI | 2 | gap_brief, reactions | -46.16 | -33.25 | HEADLINE Phase 1/2a proof-of-concept data (Dec 15): +30.6 hairs/cm2 placebo-a... |
| KMTS | 2 | gap_brief, reactions | -17.86 | -14.33 | Kestra Medical Technologies Reports Second Quarter Fiscal 2027 Financial Resu... |
| SMHI | 2 | gap_brief, reactions | +13.44 | +14.06 | Britoil to take SEACOR Marine private at $9.50 a share in cash; ~23% premium... |
| KOD | 2 | gap_brief, reactions | +13.41 | +3.36 | PEAK Phase 3 met its primary endpoint; Keyzelody KSI-101 +15.2 letters BCVA a... |
| PYXS | 2 | gap_brief, reactions | -10.55 | -8.29 | MICVO plus pembrolizumab Phase 1/2 preliminary data: 70% cORR HPV-positive, 5... |
| MU | 2 | options_flow, reactions | +3.13 | +0.65 | — |
| LSCC | 2 | gap_brief, reactions | +2.78 | +2.34 | — |
| SNDK | 2 | options_flow, reactions | +2.55 | -4.61 | — |
| RPD | 2 | screen, reactions | +2.52 | -0.16 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-15/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-14**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 4: LAES, LQDA, ORKA, VCYT | 2: LSCC, SHOP | 0 |
| focus | 12 | 11: CTRI, DMRA, IRD, KODK, LAES, LQDA, ORKA, PRCT ... | 11: ARQT, BBNX, CAL, JBLU, LSCC, SEZL, SFIX, SHOP ... | 1: IQMX |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **ABSI** moved -46.2% pre-market and the earnings scanner did not look it up.
- **IEP** settled -24.8% and no routine published a catalyst.
- **SLS** settled -19.6% and no routine published a catalyst.
- **XTND** settled +19.3% and no routine published a catalyst.
- 4 name(s) carry opposite-signed pre-market moves in different routines (SNWV, NA, COPR, TPET).

Full list, with every conflict between routines: `derived/2026-12-15/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-15-pre-market.md`; NTRT gap brief `ntrt/2026-12-15.md`; Pre-market gapper `daily-screens/2026-12-15/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-15-reactions.md`; Asia pre-market `asia-pre-market/2026-12-15.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-15-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-15-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-15.md`; EU/UK settlement `earnings/2026-12-15-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-15.md`; Reversal bullish `daily-screens/2026-12-15/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-15/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-15-post-market.md`; Daily sweep `daily-screens/2026-12-15/daily-sweep.md`; Options flow `options-flow/2026-12-15.md`; International EOD `international-eod/2026-12-15/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-15-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

