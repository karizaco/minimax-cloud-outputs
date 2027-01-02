# Today — 2026-12-03

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-03/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-03 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published**.
The names the most pre-market routines saw: **LAES** (4), **AI** (3), **MSTR** (3), **QNT** (3), **BMNR** (3).
16 exception(s) need a look - see `derived/2026-12-03/exceptions.md`.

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
| LAES | 4 | screen, gap_brief, options_flow, reactions | +44.19 | — | Shipping QS7001 post-quantum evaluation kits as US industry urges a faster sh... |
| AI | 3 | gap_brief, options_flow, reactions | -19.78 | -34.46 | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headlin... |
| MSTR | 3 | gap_brief, options_flow, reactions | -18.66 | -15.49 | Bitcoin crashed ~13% overnight on an encryption alert; the 852,500 BTC now si... |
| QNT | 3 | screen, gap_brief, reactions | +13.00 | +27.64 | Quantinuum released a new paper and a fault-tolerant quantum-computation demo... |
| BMNR | 3 | gap_brief, options_flow, reactions | -12.32 | -6.13 | Crypto weakness, with bitcoin and ether lower, weighs on the ether-treasury p... |
| QBTS | 3 | gap_brief, options_flow, reactions | +11.19 | +13.43 | Quantum complex re-rated on the NSA post-quantum warning; a securities class-... |
| MARA | 3 | gap_brief, options_flow, reactions | -10.64 | -8.92 | Bitcoin miners squeezed as hashprice sinks nearly 30%; MARA has sold $3B of b... |
| CLSK | 3 | gap_brief, options_flow, reactions | -10.33 | -3.44 | Bitcoin-miner hashprice sinks nearly 30% as bitcoin crashes and a difficulty... |
| RGTI | 3 | gap_brief, options_flow, reactions | +8.30 | +16.12 | Quantum names soar as tech companies back a new cybersecurity standard (Yahoo... |
| ARQQ | 2 | gap_brief, reactions | +43.12 | — | Quantum-safe encryption read-across: the NSA and major tech firms renewed the... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-03/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-02**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 6 | 6: ARGX, GTLB, LAES, LYCA, QNT, SMMT | 6: BE, CBRS, DRUG, HUT, MTZ, SLS | 0 |
| focus | 12 | 11: ARGX, GTLB, LAES, LYCA, MAAS, NWL, PBLS, PTRN ... | 11: ABTC, AEHR, BE, CBRS, DRUG, ENTX, FCEL, FRVO ... | 1: FAC |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **LAES** moved +44.2% pre-market and the earnings scanner did not look it up.
- **ARQQ** moved +43.1% pre-market and the earnings scanner did not look it up.
- **ASST** moved -19.1% pre-market and the earnings scanner did not look it up.
- **BBTX** settled +21.1% and no routine published a catalyst.
- **KPLT** settled +19.8% and no routine published a catalyst.
- **LVWR** settled -18.4% and no routine published a catalyst.
- 6 name(s) carry opposite-signed pre-market moves in different routines (LBGJ, SLXN, INMB, MEGL, GELS).

Full list, with every conflict between routines: `derived/2026-12-03/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-03-pre-market.md`; NTRT gap brief `ntrt/2026-12-03.md`; Pre-market gapper `daily-screens/2026-12-03/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-03-reactions.md`; Asia pre-market `asia-pre-market/2026-12-03.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-03-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-03-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-03.md`; EU/UK settlement `earnings/2026-12-03-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-03.md`; Reversal bullish `daily-screens/2026-12-03/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-03/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-03-post-market.md`; Daily sweep `daily-screens/2026-12-03/daily-sweep.md`; Options flow `options-flow/2026-12-03.md`; International EOD `international-eod/2026-12-03/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-03-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

