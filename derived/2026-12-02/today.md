# Today — 2026-12-02

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-02/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-02 · 22 scheduled slot(s) · read-only · content through the last run record

**22 of 22 scheduled slots published** — 1 with degraded sources.
The names the most pre-market routines saw: **RKT** (4), **BE** (3), **GTLB** (2), **CXM** (2), **MDB** (2).
6 exception(s) need a look - see `derived/2026-12-02/exceptions.md`.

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
| 14:00 | Macro midweek | DEGRADED 3 | macro calendar midweek · Dec 2 forward calendar, rebuilt nine days late |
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
| RKT | 4 | gap_brief, options_flow, reminders, reactions | +5.71 | +3.32 | S&P Dow Jones Indices said Rocket Companies joins the S&P 500 before the open... |
| BE | 3 | screen, gap_brief, reactions | -4.01 | -0.66 | — |
| GTLB | 2 | gap_brief, reactions | +27.05 | +12.91 | GitLab Q3 FY2027 (reported 2026-12-01): adjusted EPS $0.24 versus the $0.20 c... |
| CXM | 2 | gap_brief, reactions | -17.19 | -4.36 | Sprinklr Q3 FY2027 (reported 2026-12-02): total revenue $215.5M, down 2% year... |
| MDB | 2 | gap_brief, reactions | -12.63 | -19.38 | MongoDB Q3 FY2027 (reported 2026-12-01): revenue $781.7M up 24% and non-GAAP... |
| CRNC | 2 | gap_brief, reactions | +12.43 | +9.08 | Cerence Q4 and full-year FY2026 (reported 2026-12-01): FY26 revenue $312M up... |
| INN | 2 | gap_brief, reactions | -9.89 | -8.34 | Priced an underwritten offering of 24.0M shares at $6.55 for $157.2M gross, p... |
| CRDO | 2 | gap_brief, reactions | -9.46 | -3.42 | Credo Q2 FY2027 (reported 2026-12-01): revenue $540.2M up 101.5% year over ye... |
| ALAB | 2 | gap_brief, reactions | -9.20 | -8.31 | Marvell CEO Matt Murphy said leading customers have decisively shifted to Eth... |
| SIG | 2 | gap_brief, reactions | -9.14 | -1.76 | Signet Jewelers Q3 FY2027 (reported 2026-12-02): sales $1.35B fell short of t... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-02/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-01**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 6 | 5: CBRS, DRUG, HUT, MTZ, SLS | 6: AGLT, LIND, SHAZ, SLGL, SMMT, VSAT | 1: BE |
| focus | 12 | 11: ABTC, AEHR, CBRS, DRUG, ENTX, FAC, FCEL, FRVO ... | 11: AGLT, ANT, BTDR, CBIO, LIND, RXRX, SHAZ, SLGL ... | 1: BE |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **ASPI** settled +51.9% and no routine published a catalyst.
- **CBIO** settled +23.4% and no routine published a catalyst.
- **SMMT** settled +17.9% and no routine published a catalyst.
- 6 name(s) carry opposite-signed pre-market moves in different routines (CPOP, CJMB, MDXH, OBAI, AGRZ).

Full list, with every conflict between routines: `derived/2026-12-02/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-02-pre-market.md`; NTRT gap brief `ntrt/2026-12-02.md`; Pre-market gapper `daily-screens/2026-12-02/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-02-reactions.md`; Asia pre-market `asia-pre-market/2026-12-02.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-02-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-02-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-02.md`; EU/UK settlement `earnings/2026-12-02-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-02.md`; Reversal bullish `daily-screens/2026-12-02/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-02/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-02-post-market.md`; Daily sweep `daily-screens/2026-12-02/daily-sweep.md`; Options flow `options-flow/2026-12-02.md`; International EOD `international-eod/2026-12-02/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

