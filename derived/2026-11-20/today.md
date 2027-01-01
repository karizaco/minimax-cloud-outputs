# Today — 2026-11-20

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-11-20/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-11-20 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **NUAI** (3), **IREN** (3), **OKTA** (3), **NTSK** (3), **PANW** (3).
11 exception(s) need a look - see `derived/2026-11-20/exceptions.md`.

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
| NUAI | 3 | screen, gap_brief, reactions | -7.46 | -11.68 | Resale registration (S-3, 16 Nov) covering 23.3M private-placement shares, wi... |
| IREN | 3 | gap_brief, options_flow, reactions | -4.37 | — | yes |
| OKTA | 3 | screen, gap_brief, reactions | -4.25 | -7.44 | — |
| NTSK | 3 | screen, gap_brief, reactions | -2.91 | -3.51 | — |
| PANW | 3 | screen, gap_brief, reactions | -2.14 | -5.11 | Q4 2026 results, report date 2026-11-18 (Nasdaq earnings calendar; no headlin... |
| CAPR | 2 | gap_brief, reactions | +15.01 | +0.80 | Positioning into the 22 Nov FDA PDUFA for deramiocel in Duchenne muscular dys... |
| AXTI | 2 | gap_brief, reactions | -9.21 | -12.26 | yes |
| INTU | 2 | gap_brief, reactions | -8.07 | -12.77 | Q1 FY27 beat and the Mailchimp sale (reported 2026-11-19): revenue $4.4B +12%... |
| AAOI | 2 | gap_brief, reactions | -8.01 | -16.55 | yes |
| BJ | 2 | gap_brief, reactions | -7.00 | -5.15 | Q3 FY26 beat, but earnings quality (reported 2026-11-20): adj EPS $1.73, reve... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-11-20/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-19**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 4 | 2: INSM, VRDN | 3: BRBR, NUAI, PANW | 2: NTSK, OKTA |
| focus | 12 | 8: AMBA, DPC, INSM, IVR, P, PURR, TU, VRDN | 8: ATEN, BRBR, FSLY, GNRC, QLYS, S, SAIL, TENB | 4: NTSK, NUAI, OKTA, PANW |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **CAPR** moved +15.0% pre-market and the earnings scanner did not look it up.
- **VCX** settled -19.6% and no routine published a catalyst.
- **KEEL** settled -19.4% and no routine published a catalyst.
- **SHAZ** settled -18.1% and no routine published a catalyst.
- 5 name(s) carry opposite-signed pre-market moves in different routines (NIVF, FUFU, CISO, PODC, FFAI).

Full list, with every conflict between routines: `derived/2026-11-20/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-11-20-pre-market.md`; NTRT gap brief `ntrt/2026-11-20.md`; Pre-market gapper `daily-screens/2026-11-20/pre-market-gapper.md`; Earnings reactions `earnings/2026-11-20-reactions.md`; Asia pre-market `asia-pre-market/2026-11-20.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-11-20-open.md`; Brief refresh 09:20 `daily-briefs/2026-11-20-pre-market-refresh.md`; Cross-asset `cross-asset/2026-11-20.md`; EU/UK settlement `earnings/2026-11-20-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-11-20.md`; Reversal bullish `daily-screens/2026-11-20/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-11-20/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-11-20-post-market.md`; Daily sweep `daily-screens/2026-11-20/daily-sweep.md`; Options flow `options-flow/2026-11-20.md`; International EOD `international-eod/2026-11-20/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

