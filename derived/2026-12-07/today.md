# Today — 2026-12-07

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-07/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-07 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published**.
The names the most pre-market routines saw: **TSLA** (3), **SNDK** (3), **RBLX** (3), **QBTS** (3), **IONQ** (3).
6 exception(s) need a look - see `derived/2026-12-07/exceptions.md`.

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
| TSLA | 3 | gap_brief, options_flow, reactions | -8.65 | -10.33 | Called off merger talks with SpaceX over price and other terms (SEC filing, D... |
| SNDK | 3 | gap_brief, options_flow, reactions | -7.12 | -11.35 | SanDisk's sharp rebound and relative strength versus other chip stocks are dr... |
| RBLX | 3 | screen, reminders, reactions | +6.14 | +8.00 | Roblox is gaining attention after Bank of America upgraded the stock to Buy a... |
| QBTS | 3 | gap_brief, options_flow, reactions | +5.04 | +3.58 | Quantum complex bid after OpenAI denied a quantum-breaking breakthrough claim... |
| IONQ | 3 | gap_brief, options_flow, reactions | +4.55 | +0.81 | Quantum complex bid after OpenAI denied a quantum-breaking breakthrough claim... |
| RGTI | 3 | gap_brief, options_flow, reactions | +3.98 | +1.87 | — |
| MOD | 2 | gap_brief, reactions | +47.23 | +32.38 | Samsung in advanced talks to acquire Modexus Solutions for ~$15B incl. debt (... |
| EPRX | 2 | gap_brief, reactions | -44.82 | — | Filed a 6-K with the SEC on 2026-12-07 (tape) |
| BHF | 2 | gap_brief, reactions | -14.87 | -18.42 | Terminated its merger agreement with an Aquarian Capital affiliate over fundi... |
| SILC | 2 | gap_brief, reactions | +9.44 | — | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-07/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-04**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 5 | 5: AKAM, ETON, PBLS, RBLX, S | 8: IONQ, LAES, LSCC, NTSK, QNT, RGTI, SAIL, ZS | 0 |
| focus | 12 | 12: AKAM, ALVO, AMC, BAH, DFTX, DOCU, ETON, NP ... | 12: ARQQ, BIIB, IONQ, LAES, LSCC, NTSK, QLYS, QNT ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **MOD** moved +47.2% pre-market and the earnings scanner did not look it up.
- **EPRX** moved -44.8% pre-market and the earnings scanner did not look it up.
- **XTND** settled +33.7% and no routine published a catalyst.
- **CD** settled +29.9% and no routine published a catalyst.
- **BLSM** settled -19.7% and no routine published a catalyst.
- 7 name(s) carry opposite-signed pre-market moves in different routines (VNTG, PSIG, DAIC, SUGP, DDC).

Full list, with every conflict between routines: `derived/2026-12-07/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-07-pre-market.md`; NTRT gap brief `ntrt/2026-12-07.md`; Pre-market gapper `daily-screens/2026-12-07/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-07-reactions.md`; Asia pre-market `asia-pre-market/2026-12-07.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-07-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-07-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-07.md`; EU/UK settlement `earnings/2026-12-07-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-07.md`; Reversal bullish `daily-screens/2026-12-07/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-07/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-07-post-market.md`; Daily sweep `daily-screens/2026-12-07/daily-sweep.md`; Options flow `options-flow/2026-12-07.md`; International EOD `international-eod/2026-12-07/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-07-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

