# Today — 2026-12-10

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-10/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-10 · 22 scheduled slot(s) · read-only · content through the last run record

**20 of 22 scheduled slots published** — 6 with degraded sources, 1 declined with a marker, **1 missing**.
The names the most pre-market routines saw: **LAES** (3), **CIEN** (3), **CIFR** (3), **AGXI** (2), **VNDA** (2).
10 exception(s) need a look - see `derived/2026-12-10/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK |  |
| 06:30 | Asia pre-market | OK · status disagrees | Asia pre-market reactions · chip-led rebound, Hong Kong flat |
| 08:00 | Earnings reactions | OK |  |
| 08:30 | Pre-market brief | DEGRADED 4 · status disagrees | US pre-market brief 2026-12-10 · the 3% band is complete, the tail is a floor |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | DEGRADED 2 | Pre-market gapper 2026-12-10 · Focus book flat, tape pulled after the 09:30 open |
| 08:45 | NTRT gap brief | DEGRADED 3 | NTRT gap brief 2026-12-10 · 17 of 501 names are tradeable |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 4 | US stocks in play (open) · pace is a screen, not a measurement |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK |  |
| 12:15 | EU/UK settlement | OK | EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session; the 16:00 bel... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth snapshot · Cboe volatility CDN blocked; pair from Yahoo |
| 15:40 | Reversal bullish | OK |  |
| 15:50 | Stocks in play (pre-close) | MISSING |  |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | not started | the routine had not started publishing yet |
| 16:25 | Reversal settled | not started | the routine had not started publishing yet |
| 16:30 | International EOD | OK | 16 international markets - market_cap in USD, prices in the listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | SKIPPED | pre-close board us-stocks-in-play/2026-12-10.md was never published - cron #17 15:50 ET... |
| 18:30 | Daily sweep | OK |  |
| 22:30 | Post-market brief | DEGRADED 2 | US post-market tape · two source conflicts |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| LAES | 3 | gap_brief, options_flow, reactions | +17.97 | — | SEALSQ signed long-term purchase, licence and development agreements with Tex... |
| CIEN | 3 | gap_brief, reminders, reactions | -7.00 | -11.68 | Q4 FY2026 results (reported 2026-12-10): adj EPS $1.89 missed the calendar co... |
| CIFR | 3 | screen, options_flow, reactions | -2.65 | -2.51 | — |
| AGXI | 2 | gap_brief, reactions | +69.23 | +4.18 | Ace Green Recycling closed its business combination with Athena Technology Ac... |
| VNDA | 2 | gap_brief, reactions | +39.11 | +31.07 | Bausch Health proposed to acquire Vanda for $7.00 a share in cash on Dec 10,... |
| MEI | 2 | gap_brief, reactions | -29.89 | -57.44 | Q2 FY2027 results (reported 2026-12-09): a wider net loss of $21.1m (-$0.59/s... |
| OXM | 2 | gap_brief, reactions | -18.12 | +6.14 | Q3 FY2026 results (reported 2026-12-09): net sales $293.8m -4.4% and an adjus... |
| ACIU | 2 | gap_brief, reactions | +17.56 | — | AC Immune licensed its NLRP3 portfolio (ACI-19764, now KPL-630) exclusively a... |
| BIRK | 2 | gap_brief, reactions | -14.37 | — | Q4 FY2026 results (reported 2026-12-10): Q4 revenue EUR610M +16% and adj EPS... |
| COTY | 2 | gap_brief, reactions | -7.37 | -16.94 | Goldman Sachs cut Coty to Sell from Neutral and took the target to $2.80 on D... |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-10/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-09**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 6 | 6: AVAV, DNTH, MBX, MOD, NAVN, VKTX | 6: APP, CHTR, FSLY, FTNT, LUMN, SAIL | 0 |
| focus | 12 | 12: AVAV, BTDR, CHWY, CIFR, CLSK, DNTH, FRVO, MARA ... | 12: APP, CHTR, EXTR, FRHC, FSLY, FTNT, LUMN, OC ... | 0 |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **Stocks in play (pre-close)** (15:50) is missing - no artifact and no marker.
- **Asia pre-market**: the banner and the front matter disagree about its status.
- **Pre-market brief**: the banner and the front matter disagree about its status.
- **AGXI** moved +69.2% pre-market and the earnings scanner did not look it up.
- **VNDA** moved +39.1% pre-market and the earnings scanner did not look it up.
- **LAES** moved +18.0% pre-market and the earnings scanner did not look it up.
- **BIOA** settled +26.5% and no routine published a catalyst.
- **WGS** settled -16.8% and no routine published a catalyst.
- **LCID** settled +15.4% and no routine published a catalyst.
- 10 name(s) carry opposite-signed pre-market moves in different routines (ICCM, YSXT, PLBY, WVVIP, SMTK).

Full list, with every conflict between routines: `derived/2026-12-10/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-10-pre-market.md`; NTRT gap brief `ntrt/2026-12-10.md`; Pre-market gapper `daily-screens/2026-12-10/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-10-reactions.md`; Asia pre-market `asia-pre-market/2026-12-10.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-10-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-10-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-10.md`; EU/UK settlement `earnings/2026-12-10-reactions-settled.md`
- **Into the close:** Reversal bullish `daily-screens/2026-12-10/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-10/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-10-post-market.md`; Daily sweep `daily-screens/2026-12-10/daily-sweep.md`; Options flow `options-flow/2026-12-10.md`; International EOD `international-eod/2026-12-10/summary.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

