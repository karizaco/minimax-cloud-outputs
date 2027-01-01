# Today — 2026-12-04

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-04/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-04 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published**.
The names the most pre-market routines saw: **LAES** (4), **IONQ** (4), **PATH** (3), **ARQQ** (3), **RGTI** (3).
5 exception(s) need a look - see `derived/2026-12-04/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK |  |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | OK |  |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK |  |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | OK |  |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | OK |  |
| 14:00 | Breadth | OK |  |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | OK |  |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | not started | the routine had not started publishing yet |
| 16:30 | International EOD | OK |  |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | OK |  |
| 18:30 | Daily sweep | OK |  |
| 22:30 | Post-market brief | OK |  |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| LAES | 4 | screen, gap_brief, options_flow, reactions | -5.95 | — | LOI update on QuintessenceLabs: ~$100-105M consideration ($55M cash, $45-50M... |
| IONQ | 4 | screen, gap_brief, options_flow, reactions | -5.14 | -10.62 | Giving back Thursday's ~20% NSA post-quantum pop; no new company release; qua... |
| PATH | 3 | gap_brief, options_flow, reactions | -10.96 | -8.50 | UiPath Q3 FY2027: revenue $461.4M, +12% y/y; ARR $1.998B, +12%; GAAP operatin... |
| ARQQ | 3 | screen, gap_brief, reactions | -5.30 | — | Giving back a +38.8% prior session; Dec 4 partner programme with cyber consul... |
| RGTI | 3 | screen, options_flow, reactions | -4.90 | -11.22 | not published (not checked) |
| QNT | 3 | screen, gap_brief, reactions | -4.72 | -8.34 | Giving back a 5-day quantum rally after the NSA post-quantum advisory; no new... |
| POLA | 2 | gap_brief, reactions | +95.22 | — | watchlist (not checked) |
| CHPT | 2 | gap_brief, reactions | +20.85 | +11.49 | ChargePoint Q3 FY2027: revenue $120.7M vs $110.8M consensus; first positive a... |
| ALVO | 2 | gap_brief, reactions | +17.26 | — | FDA approved AVT06 as JYELEI, an interchangeable biosimilar to Eylea (Dec 4);... |
| PD | 2 | gap_brief, reactions | +13.14 | +5.85 | PagerDuty Q3 FY2027: revenue $126.0M, +1.2% y/y; ARR $504M; non-GAAP EPS $0.4... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-04/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-03**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 6: IONQ, LSCC, NTSK, RGTI, SAIL, ZS | 4: ARGX, GTLB, LYCA, SMMT | 2: LAES, QNT |
| focus | 12 | 10: ARQQ, BIIB, IONQ, LSCC, NTSK, QLYS, RBRK, RGTI ... | 10: ARGX, FAC, GTLB, LYCA, MAAS, NWL, PBLS, PTRN ... | 2: LAES, QNT |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **ALVO** moved +17.3% pre-market and the earnings scanner did not look it up.
- **ATRC** settled +23.9% and no routine published a catalyst.
- **CTY** settled +23.6% and no routine published a catalyst.
- **IEP** settled -18.4% and no routine published a catalyst.
- 3 name(s) carry opposite-signed pre-market moves in different routines (BETR, PAGS, OMH).

Full list, with every conflict between routines: `derived/2026-12-04/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-04-pre-market.md`; NTRT gap brief `ntrt/2026-12-04.md`; Pre-market gapper `daily-screens/2026-12-04/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-04-reactions.md`; Asia pre-market `asia-pre-market/2026-12-04.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-04-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-04-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-04.md`; EU/UK settlement `earnings/2026-12-04-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-04.md`; Reversal bullish `daily-screens/2026-12-04/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-04/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-04-post-market.md`; Daily sweep `daily-screens/2026-12-04/daily-sweep.md`; Options flow `options-flow/2026-12-04.md`; International EOD `international-eod/2026-12-04/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-04-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

