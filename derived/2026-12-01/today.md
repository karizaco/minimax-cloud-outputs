# Today — 2026-12-01

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-01/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-01 · **Covers:** session 2026-12-01 · 21 scheduled slot(s) · read-only · content through the last run record

**21 of 21 scheduled slots published**.
The names the most pre-market routines saw: **BE** (4), **CPRT** (3), **MRVL** (3), **CBRS** (2), **RBRK** (2).
10 exception(s) need a look - see `derived/2026-12-01/exceptions.md`.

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
| BE | 4 | screen, gap_brief, options_flow, reactions | +9.32 | +18.08 | Bloomberg reported SpaceX's Nov 13 Texas air permit seeks ~4.3 GW of Bloom fu... |
| CPRT | 3 | gap_brief, reminders, reactions | -4.38 | -5.38 | Copart FQ1 FY27 (reported 2026-12-01): GAAP diluted EPS $0.35 vs $0.41 a year... |
| MRVL | 3 | options_flow, reminders, reactions | +4.36 | +6.07 | Fiscal Q3 2027 results are due after the US close today, 1:30 p.m. PT call (r... |
| CBRS | 2 | gap_brief, reactions | +21.56 | +17.32 | Multiyear strategic collaboration with NVIDIA on disaggregated inference (GB3... |
| RBRK | 2 | gap_brief, reactions | -16.77 | -13.54 | Rubrik FQ3 FY27 (reported 2026-11-30): non-GAAP EPS $0.27 vs $0.08 consensus... |
| INFQ | 2 | gap_brief, reactions | +15.80 | +10.71 | Will install the first neutral-atom quantum computer (Sqale) at NVIDIA's Acce... |
| DRUG | 2 | gap_brief, reactions | +15.21 | — | — |
| VICR | 2 | gap_brief, reactions | +13.16 | +5.92 | Granted a new non-exclusive Vertical Power Delivery patent licence to a major... |
| AEHL | 2 | gap_brief, reactions | -11.85 | — | — |
| AEHR | 2 | gap_brief, reactions | +11.31 | +16.55 | First FOX-XP wafer-level burn-in production order from OpenLight Photonics, f... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-01/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-11-30**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 7 | 7: AGLT, BE, LIND, SHAZ, SLGL, SMMT, VSAT | 1: VERA | 0 |
| focus | 12 | 11: AGLT, BE, BTDR, CBIO, LIND, RXRX, SHAZ, SLGL ... | 11: CRWV, FUTU, HLF, INTC, IREN, NVDA, RIG, SNDK ... | 1: ANT |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **CBRS** moved +21.6% pre-market and the earnings scanner did not look it up.
- **INFQ** moved +15.8% pre-market and the earnings scanner did not look it up.
- **DRUG** moved +15.2% pre-market and the earnings scanner did not look it up.
- **LVWR** settled +28.4% and no routine published a catalyst.
- **CHRN** settled +20.0% and no routine published a catalyst.
- **FWRD** settled +18.1% and no routine published a catalyst.
- 5 name(s) carry opposite-signed pre-market moves in different routines (STEX, HUBC, CHGG, INLF, SDA).

Full list, with every conflict between routines: `derived/2026-12-01/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-01-pre-market.md`; NTRT gap brief `ntrt/2026-12-01.md`; Pre-market gapper `daily-screens/2026-12-01/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-01-reactions.md`; Asia pre-market `asia-pre-market/2026-12-01.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-01-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-01-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-01.md`; EU/UK settlement `earnings/2026-12-01-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-01.md`; Reversal bullish `daily-screens/2026-12-01/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-01/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-01-post-market.md`; Daily sweep `daily-screens/2026-12-01/daily-sweep.md`; Options flow `options-flow/2026-12-01.md`; International EOD `international-eod/2026-12-01/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

