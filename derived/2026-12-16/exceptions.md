# Exceptions — 2026-12-16

**Source:** derived read of the session's artifacts, `derived/2026-12-16/confirmation.csv`, the ledger, the skip markers and the run records; no source file is modified · **Built:** 2026-12-27 · **Covers:** session 2026-12-16 · 19 exception(s), 111 routine conflict(s) · pre-market families read: NTRT #25, brief #26, earnings #15, gapper #08, pre-open #92a

> **Read this before the lists.** These are the items that are NOT routine. A conflict
> is a disagreement between routines that pulled at different minutes, not proof that
> either is wrong. An *unexplained* move means no routine published a catalyst for it -
> it does not mean there was none. Nothing here is a direction, a size or a recommendation.

## Fleet

| Slot | Routine | Exception | Detail |
|---|---|---|---|
| 03:30 | Earnings reminders | status disagrees | scan line `DEGRADED 2`, artifact `earnings/2026-12-16-reminders.md` |
| 08:30 | Pre-market brief | status disagrees | scan line `DEGRADED 1`, artifact `daily-briefs/2026-12-16-pre-market.md` |
| 12:15 | EU/UK settlement | status disagrees | scan line `DEGRADED 1`, artifact `earnings/2026-12-16-reactions-settled.md` |
| 22:30 | Post-market brief | status disagrees | scan line `DEGRADED 2`, artifact `daily-briefs/2026-12-16-post-market.md` |

**What this means.** A *missing* slot has neither an artifact nor a marker - the
repo cannot tell a failed run from a run that never fired. A *status disagreement* is
an artifact whose scan line and front matter (or body `Status:`) claim different
states; read its source-health section, not its banner. 12 artifact(s) published
with degraded sources and are not listed here - degradation is routine, a
contradiction is not.

## Names

**Seen by 3+ pre-market routines** (the session's `confirmation.md`):

| Ticker | Routines | Which |
|---|---|---|
| ANNX | 3 | gap_brief, options_flow, reactions |
| EXK | 3 | gap_brief, options_flow, reactions |
| JBL | 3 | gap_brief, reminders, reactions |
| LAES | 3 | gap_brief, options_flow, reactions |

**Large settled moves no routine explained** (absolute change >= 15%, cap >= $300M):

| Ticker | Name | Change % | Market cap |
|---|---|---|---|
| ETRA | Electra Therapeutics Inc | +26.71 | $667M |
| FRVO | Fervo Energy Co. - Class A | +22.56 | $4.9B |
| CD | Chaince DigitalHoldings Inc | +22.02 | $584M |
| TXG | 10x Genomics Inc - Class A | +17.43 | $9.3B |
| CBRS | Cerebras Systems Inc - Class A | +16.97 | $30.3B |
| SHAZ | SharonAI Holdings Inc - Class A | +16.62 | $1.0B |
| FLNC | Fluence Energy Inc - Class A | +15.89 | $1.2B |
| ORKA | Oruka Therapeutics Inc. | +15.87 | $8.1B |
| AESI | Atlas Energy Solutions Inc | +15.65 | $688M |
| IEP | Icahn Enterprises L P | -15.55 | $1.4B |

**Large pre-market moves the earnings scanner did not look up** (`earnings/2026-12-16-reactions.md`):

| Ticker | Pre-market % |
|---|---|
| ANNX | -38.59 |
| LAES | -24.09 |
| XENE | +19.32 |
| GYRE | +17.59 |
| ALKS | +15.45 |

**What this means.** A name on several routines is *corroborated* - it persisted across
their different clocks - not *recommended*. An unexplained move is a gap in the fleet's
research, worth a lookup before it is worth an opinion.

## Conflicts between routines

**Different pre-market moves for the same name** (spread >= the larger of 1.5 pp and 15% of the move, or opposite signs both beyond 1%):

| Ticker | Spread (pp) | Values by routine |
|---|---|---|
| ANTA | 29.62 (sign flip) | NTRT #25 +23.64; brief #26 -5.98 |
| JTAI | 26.74 (sign flip) | NTRT #25 +17.37; brief #26 -9.37 |
| LVWR | 14.35 (sign flip) | NTRT #25 +13.26; brief #26 -1.09 |
| PLAG | 8.54 (sign flip) | NTRT #25 -5.59; brief #26 +1.71; pre-open #92a +2.95 |
| BSEM | 6.47 (sign flip) | brief #26 -1.30; pre-open #92a +5.17 |
| OLB | 61.67 | NTRT #25 +72.11; brief #26 +85.18; pre-open #92a +23.51 |
| CSTE | 29.91 | NTRT #25 -34.82; brief #26 -40.28; pre-open #92a -10.37 |
| EVRL | 24.36 | NTRT #25 +8.02; brief #26 +12.17; pre-open #92a +32.38 |
| EJH | 21.87 | NTRT #25 -11.47; brief #26 -0.99; pre-open #92a -22.86 |
| OLOX | 15.78 | NTRT #25 +26.33; brief #26 +14.22; pre-open #92a +10.55 |
| TPST | 10.55 | NTRT #25 +4.66; brief #26 -0.47; pre-open #92a +10.08 |
| HCAI | 10.12 | NTRT #25 +34.01; brief #26 +38.06; pre-open #92a +44.13 |

... and 84 more in `exceptions.json`.

**Explained by one routine, unexplained in another:**

| Ticker | Move % | Explained by | Unexplained in |
|---|---|---|---|
| LIDR | 130.49 | NTRT #25: Five-year Anduril Industries supply agreement to deliver Apollo lidar for defence platform | pre-open #92a |
| AUUD | 45.83 | NTRT #25: Priced a $1.7M public offering (16 Dec, 08:02 ET) | pre-open #92a |
| CSTE | 40.28 | NTRT #25: Voluntary Chapter 11 in the US with up to $35M of DIP financing, after a $67.3M verdict (1 | pre-open #92a |
| ANNX | 38.59 | NTRT #25: Phase 3 ARCHER II in geographic atrophy cleared the futility analysis but now runs to mont | earnings #15 |
| LAES | 26.84 | NTRT #25: $150M registered direct offering priced at $3.00/share - dilution, led by a Heights Capita | earnings #15 |
| OLOX | 26.33 | NTRT #25: Engages Texas Land & Power to identify acquisitions and JVs across energy, power and digit | pre-open #92a |
| XENE | 22.97 | NTRT #25: Phase 3 X-NOVA2 topline: azetukalner met the primary endpoint in major depressive disorder | earnings #15, pre-open #92a |
| JBL | 19.77 | NTRT #25: Q1 FY27 revenue $12.5B; FY27 revenue outlook raised to $50.4B from $44.5B on AI/data-centr | pre-open #92a |
| PRAX | 16.38 | NTRT #25: FDA declined to approve relutrigine; complete response letter for the company's first drug | earnings #15 |
| ALKS | 15.45 | NTRT #25: Mid-stage orexin-agonist trial cut daytime sleepiness in idiopathic hypersomnia; company s | earnings #15, pre-open #92a |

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

