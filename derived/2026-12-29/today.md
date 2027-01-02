# Today — 2026-12-29

**Source:** derived join of the session's artifacts, the skip markers, the run records, `derived/2026-12-29/{confirmation.csv,ledger.jsonl,exceptions.json}`; no source file is modified · **Built:** 2027-01-02 · **Covers:** session 2026-12-29 · 24 scheduled slot(s) · read-only · content through 2026-12-29T22:43:58-0500

**24 of 24 scheduled slots published** — 11 with degraded sources.
The names the most pre-market routines saw: **CRML** (3), **SNDK** (3), **USAR** (3), **LZM** (2), **XRX** (2).
3 exception(s) need a look - see `derived/2026-12-29/exceptions.md`.

> Every value below is copied from the artifact named beside it. A blank is *not
> measured*, never zero. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot (ET) | Routine | State | Note |
|---|---|---|---|
| 03:30 | Earnings reminders | OK | earnings reminder 2026-12-29 · thin holiday week, no S&P 500 or $50B reporter |
| 06:30 | Asia pre-market | OK | Asia pre-market reactions · KOSPI ex-dividend day, so 1.93% understates the move |
| 08:00 | Earnings reactions | DEGRADED 1 | earnings-reaction-scanner · Nasdaq earnings calendar degraded |
| 08:30 | Pre-market brief | OK | US pre-market brief · nickel sale leads, only 12 names clear both gates |
| 08:30 | Pre-open feed 08:30 | OK |  |
| 08:34 | Pre-market gapper | DEGRADED 1 | US pre-market gap board · the tape of record was substituted, so size is a stand-in rea... |
| 08:45 | NTRT gap brief | DEGRADED 1 | SEED +105.8% is the day's extreme · pre-open tape short at 83 rows |
| 09:20 | Brief refresh 09:20 | OK |  |
| 09:45 | Focus RVOL | OK |  |
| 09:50 | Stocks in play (open) | DEGRADED 2 | US stocks in play (open) · rare earths bid, Xerox squeeze unwinds |
| 09:50 | Pre-open feed 09:50 | OK |  |
| 10:00 | Cross-asset | OK | cross-asset correlation snapshot · TLT–GLD +0.0776 past the 0.07 threshold |
| 12:15 | EU/UK settlement | DEGRADED 1 | EU/UK earnings-reaction settlement, 26 rows · US gap path is mid-session, not a settled... |
| 14:00 | Breadth | DEGRADED 1 | US large-cap breadth, intraday 14:00 ET · Cboe volatility feed 403, Yahoo fallback |
| 15:40 | Reversal bullish | OK | none · thin tape, no name cleared the volume floor |
| 15:50 | Stocks in play (pre-close) | DEGRADED 2 | US stocks in play (preclose) · chips sold, quantum bid on an index inclusion |
| 16:00 | US EOD snapshot | OK |  |
| 16:05 | Earnings bell read | DEGRADED 1 | EU/UK earnings-reaction settlement, 26 rows · US gap path is the settled 16:00 close |
| 16:25 | Reversal settled | OK | none · settled read: the volume floor still empties the book |
| 16:30 | International EOD | OK | international EOD, 16 markets · caps in USD, prices in listing currency |
| 16:35 | Options flow | OK |  |
| 17:10 | Stocks in play (settled) | DEGRADED 4 | US stocks in play settlement · settled volume re-read from Yahoo's post-bell bar |
| 18:30 | Daily sweep | DEGRADED 1 | US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback |
| 22:30 | Post-market brief | DEGRADED 1 | US post-market brief · CBOE put/call page blocked from this egress |

**How to read it.** `DEGRADED n` is the artifact's own count of degraded sources -
open its source-health section before trusting a number from it. `status disagrees`
means the artifact's banner and its front matter claim different states. `MISSING`
means no artifact and no skip marker: the repo cannot tell a failed run from one that
never fired. `LATE` comes from the run records, which start with the 2026-12-27 push
helper - before that, lateness is only in the artifacts' prose.

## Names on the most routines

| Ticker | Routines | Which | Pre-mkt % | Settled % | First published catalyst |
|---|---|---|---|---|---|
| CRML | 3 | screen, gap_brief, options_flow | +4.27 | — | China rare-earth trade-retaliation fears lifted rare-earth names; CRML +25% M... |
| SNDK | 3 | screen, gap_brief, options_flow | -1.29 | -1.34 | — |
| USAR | 3 | screen, gap_brief, options_flow | -0.22 | +5.00 | USAR is drawing attention as traders bet that U.S. chip-export controls could... |
| LZM | 2 | gap_brief, reactions | +25.94 | — | Exclusive MOU with Lygend Resources for the US$831m sale of Lifezone's 84% st... |
| XRX | 2 | gap_brief, options_flow | +10.12 | -13.56 | Cyber-attack fears are reviving demand for paper records; retail buying and s... |
| IONQ | 2 | gap_brief, reactions | +5.78 | +8.39 | Added to the S&P MidCap 400, replacing Equitable Holdings, effective Jan 4 (B... |
| MRSH | 2 | gap_brief, reactions | +4.78 | +0.37 | — |
| LAES | 2 | gap_brief, options_flow | +3.65 | — | Commits $100M for US expansion, including $50M into quantum technologies (Dec... |
| YOU | 2 | screen, reactions | +3.41 | +2.82 | — |
| AGLT | 2 | gap_brief, reactions | +2.27 | -7.25 | — |

**What this shows.** How many of the pre-market routines (screen, gap brief, flow,
reminders, reactions) published each name - a name on several of them persisted
across their different clocks. It is a count of *corroboration*, not of quality.
The settled move is `us-eod`'s; a blank means the close was not in the EOD file.
Full table: `derived/2026-12-29/confirmation.md`.

## What changed since the previous board

Compared with the boards of **2026-12-28**.

| Board | Size | New | Dropped | Still on |
|---|---|---|---|---|
| tier-a | 5 | 4: CIFR, CRML, UUUU, YOU | 3: AGLT, ONDS, SNDK | 1: USAR |
| focus | 12 | 9: ALOY, API, BSP, CIFR, CRML, UAMY, UUUU, WHR ... | 9: AGLT, CMRC, GLXY, IREN, MSTR, NVDA, ONDS, QMCO ... | 3: ANT, SNDK, USAR |

**What this shows.** The day-over-day diff of the sweep's own boards. A name *still
on* has survived another screen; a *new* name has one day of history. Streaks over
more than two boards are in `derived/persistence.md`.

## Exceptions

- **TWN** settled -25.2% and no routine published a catalyst.
- **QSPC** settled +20.4% and no routine published a catalyst.
- **ABUS** settled -18.2% and no routine published a catalyst.
- 4 name(s) carry opposite-signed pre-market moves in different routines (SEED, DLXY, SAGT, NUR).

Full list, with every conflict between routines: `derived/2026-12-29/exceptions.md`.

## Where to read more

- **Before the open:** Pre-market brief `daily-briefs/2026-12-29-pre-market.md`; NTRT gap brief `ntrt/2026-12-29.md`; Pre-market gapper `daily-screens/2026-12-29/pre-market-gapper.md`; Earnings reactions `earnings/2026-12-29-reactions.md`; Asia pre-market `asia-pre-market/2026-12-29.md`
- **After the open:** Stocks in play (open) `us-stocks-in-play/2026-12-29-open.md`; Brief refresh 09:20 `daily-briefs/2026-12-29-pre-market-refresh.md`; Cross-asset `cross-asset/2026-12-29.md`; EU/UK settlement `earnings/2026-12-29-reactions-settled.md`
- **Into the close:** Stocks in play (pre-close) `us-stocks-in-play/2026-12-29.md`; Reversal bullish `daily-screens/2026-12-29/reversal-bullish-3_55.md`; Breadth `daily-screens/2026-12-29/breadth-snapshot.md`
- **After the close:** Post-market brief `daily-briefs/2026-12-29-post-market.md`; Daily sweep `daily-screens/2026-12-29/daily-sweep.md`; Options flow `options-flow/2026-12-29.md`; International EOD `international-eod/2026-12-29/summary.md`; Stocks in play (settled) `us-stocks-in-play/2026-12-29-settled.md`
- **Across sessions:** `derived/scorecard.md` (are the routines' calls holding up?), `derived/run-ledger.md` (who delivered, and when), `derived/dashboard/index.html` (the same, interactive).

