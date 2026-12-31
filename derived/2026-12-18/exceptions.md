# Exceptions — 2026-12-18

**Source:** derived read of the session's artifacts, `derived/2026-12-18/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-31 · **Covers:** session 2026-12-18 · 14 exception(s), 89 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 03:30 | Earnings reminders | status disagrees | scan line `OK`, artifact `earnings/2026-12-18-reminders.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 1`, artifact `daily-briefs/2026-12-18-pre-market.md` |
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-18-reactions-settled.md` |
| 22:30 | Post-market brief | status disagrees | scan line `DEGRADED 2`, artifact `daily-briefs/2026-12-18-post-market.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 8 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| MU | 3 | gap_brief, options_flow, reactions |
| SNDK | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| LIS | LIS Technologies Inc | +54.82 | $1.0B |
| YSS | York Space Systems Inc | +36.88 | $566M |
| IEP | Icahn Enterprises L P | +29.44 | $2.0B |
| CD | Chaince DigitalHoldings Inc | -24.63 | $394M |
| INDP | Indaptus Therapeutics Inc | -24.59 | $552M |
| BRUN | Boost Run Inc | +20.78 | $370M |
| TRLV | Trulieve Cannabis Corp (Sub Voting) | -19.33 | $1.7B |
| VOYG | Voyager Technologies Inc - Class A | +19.00 | $1.4B |
| RGTI | Rigetti Computing Inc | +17.42 | $4.4B |
| PWP | Perella Weinberg Partners - Class A | -16.84 | $743M |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| MMA | 16.68 (sign flip) | NTRT #25 -5.38; brief #26 +11.30 |
| DDC | 10.78 (sign flip) | NTRT #25 +4.90; brief #26 -5.88 |
| OMSW | 31.33 | NTRT #25 +92.97; brief #26 +61.64; pre-open #92a +66.80 |
| WFF | 28.15 | NTRT #25 +46.90; brief #26 +21.12; pre-open #92a +18.75 |
| TAOP | 11.10 | NTRT #25 -18.49; brief #26 -7.39 |
| WATR | 9.61 | NTRT #25 +16.19; brief #26 +6.58 |
| LVWR | 9.48 | NTRT #25 -3.67; brief #26 -13.15; pre-open #92a -11.07 |
| TVGN | 8.54 | NTRT #25 +5.34; brief #26 +13.88 |
| FBLG | 7.60 | NTRT #25 -7.13; brief #26 -14.61; pre-open #92a -14.73 |
| VOGX | 6.35 | NTRT #25 +5.54; brief #26 +11.89 |
| WIMI | 6.11 | NTRT #25 -8.73; brief #26 -2.62 |
| INAB | 6.04 | NTRT #25 +6.26; brief #26 +0.22 |

... and 62 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| CGTL | 29.43 | NTRT #25: watchlist (not checked) | pre-open #92a |
| PMAX | 24.71 | NTRT #25: watchlist (not checked) | pre-open #92a |
| TROO | 14.45 | NTRT #25: FTF subsidiary lays out the 247paddock AI horse-racing plan and a proposed HKGolden partne | earnings #15, pre-open #92a |
| PRGS | 13.31 | NTRT #25: Preliminary Q4 revenue $288M vs $297-305M guided, GAAP EPS loss ~$0.74 on sales delays and | earnings #15 |
| ASST | 8.93 | NTRT #25: Bitcoin pullback (BTC -1.8% pre-market) after the 14 Dec disclosure of 768 BTC bought; SAT | earnings #15, pre-open #92a |
| DGXX | 8.28 | NTRT #25: Five-year, $171.6M AI inference contract with a leading AI compute platform on NVIDIA Vera | earnings #15, pre-open #92a |
| NEXT | 7.94 | NTRT #25: TotalEnergies to co-develop three more Rio Grande LNG trains, taking 22.8% and buying 21.2 | earnings #15 |
| GTE | 7.88 | NTRT #25: $80M modified Dutch auction tender offer at $9.95-$10.95, commencing today after the Maure | earnings #15, pre-open #92a |
| WGO | 7.70 | NTRT #25: Q1 FY27 revenue $633.1M (-9.9%), adj EPS $0.22 vs $0.38; FY27 adj EPS guided to $1.40-$2.0 | earnings #15, pre-open #92a |
| MSTR | 6.38 | NTRT #25: Bitcoin pullback (BTC -1.8% pre-market) as per-share BTC value keeps eroding; holdings +27 | earnings #15, pre-open #92a |

**What this means.** The routines pull at different minutes, so some spread is the tape
moving, not an error. What a reader should take from it: the same name will appear with
different numbers in different files, and the file with the later pull is the fresher one.
A sign flip is worth checking, because it usually means one routine measured from the
wrong reference close.

## Method and caveats

| Rule | Threshold |
|---|---|
| gap conflict | at least two routines priced the name, one moved >= 3%; spread >= max(1.5 pp, 15% of the move), or opposite signs both beyond 1% |
| unexplained settled move | `us-eod` absolute change >= 15%, cap >= $300M, ADV >= $2M, no catalyst in any routine |
| not looked up | `earnings/<date>-reactions.md` catalyst cell says no lookup, absolute pre-market move >= 15% |
| confirmed | `confirmation.csv` n_families >= 3 |
| fleet | `_fleetview.fleet_status`: the schedule in `scripts/build_run_ledger.py`, the skip markers, the run records |

