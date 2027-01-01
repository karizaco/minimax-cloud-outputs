# Today — 2026-11-19

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-19/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-19 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **SLS** (3), **PANW** (3), **IREN** (3), **COHR** (2), **UMAC** (2).
3 exception(s) need a look - see `derived/2026-11-19/exceptions.md`.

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
| 17:10 | Stocks in play (settled) | not started | the routine had not started publishing yet |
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
| SLS | 3 | gap_brief, options_flow, reactions | -20.89 | -17.21 | Q3 2026 results, report date 2026-11-12 (Nasdaq earnings calendar; no headlin... |
| PANW | 3 | screen, gap_brief, reactions | +9.64 | +6.44 | Q1 FY2027 results (reported 2026-11-18): revenue USD3.44bn, up 39% y/y, NGS A... |
| IREN | 3 | gap_brief, options_flow, reactions | +5.84 | — | yes |
| COHR | 2 | gap_brief, reactions | +7.62 | +1.08 | yes |
| UMAC | 2 | gap_brief, reactions | +7.28 | +5.84 | Oppenheimer initiated coverage at Outperform with a $30 price target at 07:37... |
| NBIS | 2 | options_flow, reactions | +6.76 | — | Q3 2026 results, report date 2026-11-12 (Nasdaq earnings calendar; no headlin... |
| WSM | 2 | reminders, reactions | +5.79 | -15.08 | Q3 FY2026 results (reported 2026-11-19): net revenues USD1,991.2m, up 5.8% y/... |
| RIOT | 2 | options_flow, reactions | +5.76 | -2.80 | — |
| WULF | 2 | options_flow, reactions | +5.42 | -3.50 | — |
| ALAB | 2 | gap_brief, reactions | +5.22 | -2.40 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-19/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-18**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 5 | 4: NTSK, NUAI, OKTA, PANW | 3: ALAB, RYTM, SLS | 1: BRBR |
| focus | 12 | 11: ATEN, FSLY, GNRC, NTSK, NUAI, OKTA, PANW, QLYS ... | 11: ALAB, ARM, ENR, LUMN, RARE, RYTM, SHAZ, SLS ... | 1: BRBR |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **VCX** settled -19.6% and no routine published a catalyst.
- **RMIX** settled -16.3% and no routine published a catalyst.
- **FRMI** settled -16.3% and no routine published a catalyst.
- 11 name(s) carry opposite-signed pre-market moves in different routines (CHSN, MODD, ALP, WSM, SLBT).

Full list, with every conflict between routines: `derived/2026-11-19/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-19-pre-market.md`; NTRT gap brief `ntrt/2026-11-19.md`; Pre-market gapper `daily-screens/2026-11-19/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-19-reactions.md`; Asia pre-market `asia-pre-market/2026-11-19.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-19-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-19-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-19.md`; EU/UK settlement `earnings/2026-11-19-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-19.md`; Reversal bullish `daily-screens/2026-11-19/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-19/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-19-post-market.md`; Daily sweep `daily-screens/2026-11-19/daily-sweep.md`; Options flow `options-flow/2026-11-19.md`; International EOD `international-eod/2026-11-19/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

