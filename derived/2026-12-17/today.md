# Today — 2026-12-17

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-17/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-17 · 23 scheduled slot(s) · read-only · content through the last run record

**23 of 23 scheduled slots published** — 8 with degraded sources.
The names the most pre-market routines saw: **MRNA** (3), **ICHR** (3), **ORCL** (3), **MU** (3), **MLKN** (2).
13 exception(s) need a look - see `derived/2026-12-17/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | DEGRADED 1 · status disagrees | US earnings calendar 2026-12-17 · implied move blocked at Cboe |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · all four markets traded on 17 Dec |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 1 · status disagrees | Moderna prints and the chip bid extend · the Philadelphia Fed release page was unreachable |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK | US pre-market gap screen · 12 of 721 names clear all four gate legs |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) · the 09:50 state, published 40 hours late |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | OK |  |
| 14:00 | Breadth | OK |  |
| 15:40 | Reversal bullish | DEGRADED 1 | Bonde reversal bullish 17 Dec · no candidates; Nasdaq fallback timed out |
| 15:50 | Stocks in play (pre-close) | DEGRADED 6 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | Bonde reversal bullish settled 17 Dec · zero passers; entry is the next session's open |
| 16:30 | International EOD | DEGRADED 1 | 16 international EOD markets · two index closes from wires, not the quote vendor |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 3 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · VIX pair from the Yahoo fallback |
| 22:30 | Post-market brief | OK | US post-market brief 17 Dec · semiconductor melt-up, Micron -6.6% after hours |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| MRNA | 3 | gap_brief, options_flow, reactions | +22.95 | +9.65 | Moderna/Merck: personalised mRNA-4157 + Keytruda met the primary endpoint in... |
| ICHR | 3 | screen, gap_brief, reactions | +6.74 | +11.36 | — |
| ORCL | 3 | gap_brief, options_flow, reactions | +3.33 | +6.85 | Q4 2026 results, report date 2026-12-14 (Nasdaq earnings calendar; no headlin... |
| MU | 3 | options_flow, reminders, reactions | +2.66 | +7.37 | no earnings headline yet - Micron's fiscal Q1 2027 results are due after toda... |
| MLKN | 2 | gap_brief, reactions | -18.43 | -21.64 | Q2 FY2027 (quarter ended 28 Nov 2026): net sales $940.1m, -1.6% y/y, diluted... |
| IBRX | 2 | gap_brief, reactions | +10.83 | +5.02 | Founder Patrick Soon-Shiong's NantX won FINRA approval to trade Nasdaq and NY... |
| TEM | 2 | gap_brief, reactions | +9.65 | +12.65 | — |
| MEI | 2 | gap_brief, reactions | +8.96 | +37.85 | Definitive agreement to sell the Hetronic business to Allgon, proceeds to cut... |
| ARQQ | 2 | gap_brief, reactions | +8.12 | — | FY2026 results (year ended 30 Sep 2026): revenue $990,000 vs $530,000 in FY20... |
| ASST | 2 | gap_brief, reactions | +8.10 | +12.78 | Bitcoin +3.4% overnight; VanEck flags Strive's common has only a ~15% book cu... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-17/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-16**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 8 | 8: CBRS, EXK, FLNC, FRVO, ORKA, SHAZ, TXG, XENE | 4: LMND, NUAI, ORCL, RLAY | 0 |
| focus | 12 | 12: ALKS, CBRS, EXK, FLNC, FRVO, ICHR, JBL, ORKA ... | 12: ABVX, FSLY, INFQ, LMND, NET, NUAI, ORCL, QNT ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Earnings reminders**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **MRNA** moved +22.9% pre-market and the earnings scanner did not look it up.
- **WOLF** settled +36.8% and no routine published a catalyst.
- **BLSM** settled +30.6% and no routine published a catalyst.
- **BRUN** settled +30.1% and no routine published a catalyst.
- 3 name(s) carry opposite-signed pre-market moves in different routines (LGCL, IA, NWCL).

Full list, with every conflict between routines: `derived/2026-12-17/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-17-pre-market.md`; NTRT gap brief `ntrt/2026-12-17.md`; Pre-market gapper `daily-screens/2026-12-17/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-17-reactions.md`; Asia pre-market `asia-pre-market/2026-12-17.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-17-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-17-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-17.md`; EU/UK settlement `earnings/2026-12-17-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-17.md`; Reversal bullish `daily-screens/2026-12-17/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-17/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-17-post-market.md`; Daily sweep `daily-screens/2026-12-17/daily-sweep.md`; Options flow `options-flow/2026-12-17.md`; International EOD `international-eod/2026-12-17/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-17-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

