# Today — 2026-12-14

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-14/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-14 · 23 scheduled slot(s) · read-only · content through the last run record

**23 of 23 scheduled slots published** — 8 with degraded sources.
The names the most pre-market routines saw: **BMY** (3), **ORCL** (3), **FISN** (2), **KODK** (2), **ORKA** (2).
10 exception(s) need a look - see `derived/2026-12-14/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | DEGRADED 1 | Asia pre-market reactions · Friday’s AI rout reversed; the oil crash drives the split |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | OK | Quantum and biopharma lead the tape · gaps partly given back |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | OK |  |
| 08:45 | NTRT gap brief | OK | NTRT gap brief · screener fallback on a thin pre-market tape |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) · pace is a screen, not a measurement |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | DEGRADED 1 · status disagrees | EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth snapshot · Cboe volatility CDN blocked; pair from Yahoo |
| 15:40 | Reversal bullish | OK | Bonde reversal bullish 2026-12-14 · provisional 15:40 read, no name cleared every gate |
| 15:50 | Stocks in play (pre-close) | DEGRADED 3 | US stocks in play (preclose) · the session volume is a floor, not a settled figure |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | OK | Bonde reversal bullish 2026-12-14 settled · no name cleared every gate at the close |
| 16:30 | International EOD | DEGRADED 1 | 16 international markets · market_cap in USD, prices in the listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 3 | US stocks in play settlement · settled volume read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US large-cap end-of-day sweep · Cboe volatility CDN blocked; pair from Yahoo |
| 22:30 | Post-market brief | OK | US post-market · overnight futures bounce ~1.5%, Asia AI jitters unresolved |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| BMY | 3 | gap_brief, options_flow, reactions | -8.12 | -8.40 | Phase 3 LIBREXIA stroke trial of milvexian (with J&J) missed its primary endp... |
| ORCL | 3 | options_flow, reminders, reactions | +1.61 | +1.49 | Oracle's quarterly earnings report is the focus, with traders watching whethe... |
| FISN | 2 | gap_brief, reactions | -21.76 | -21.96 | Iceberg Research short report claiming Deep Fission, Inc.'s underground boreh... |
| KODK | 2 | gap_brief, reactions | +13.97 | +11.48 | Kodak to relaunch microfilm production in 2027, pitched as 500-year, hacker-p... |
| ORKA | 2 | gap_brief, reactions | +13.62 | +16.30 | Positive Week 52 EVERLAST-A psoriasis data: 89% PASI 100 at week 52; Phase 3... |
| CRMD | 2 | gap_brief, reactions | +12.97 | +6.50 | Medicare Advantage provider sets separate payment reimbursement for DefenCath... |
| PSQL | 2 | gap_brief, reactions | +10.81 | — | — |
| BHF | 2 | gap_brief, reactions | +9.00 | +9.87 | CFO Ed Spehar steps down for Aegon; Brighthouse updated the market on its ong... |
| IQMX | 2 | screen, reactions | +8.65 | — | — |
| VNDA | 2 | gap_brief, reactions | -5.00 | -10.65 | Vanda rejected Bausch Health's $454M cash bid and adopted a rights plan; FDA... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-14/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-10**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 2 | 2: LSCC, SHOP | 6: AVAV, DNTH, MBX, MOD, NAVN, VKTX | 0 |
| focus | 12 | 12: ARQT, BBNX, CAL, IQMX, JBLU, LSCC, SEZL, SFIX ... | 12: AVAV, BTDR, CHWY, CIFR, CLSK, DNTH, FRVO, MARA ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **EU/UK settlement**: the banner and the front matter disagree about its status.
- **FISN** moved -21.8% pre-market and the earnings scanner did not look it up.
- **KELYB** settled -32.0% and no routine published a catalyst.
- **TMCI** settled +28.9% and no routine published a catalyst.
- **BRVE** settled +24.8% and no routine published a catalyst.
- 4 name(s) carry opposite-signed pre-market moves in different routines (ITP, SMTK, BLIV, DDC).

Full list, with every conflict between routines: `derived/2026-12-14/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-14-pre-market.md`; NTRT gap brief `ntrt/2026-12-14.md`; Pre-market gapper `daily-screens/2026-12-14/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-14-reactions.md`; Asia pre-market `asia-pre-market/2026-12-14.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-14-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-14-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-14.md`; EU/UK settlement `earnings/2026-12-14-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-14.md`; Reversal bullish `daily-screens/2026-12-14/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-14/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-14-post-market.md`; Daily sweep `daily-screens/2026-12-14/daily-sweep.md`; Options flow `options-flow/2026-12-14.md`; International EOD `international-eod/2026-12-14/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-14-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

