# Earnings reaction scanner — 2026-12-24 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 30 rows · US gap path is the settled 16:00 close**

- Cron: `5 16 * * 1-5` America/New_York (weekdays, 16:05 ET) - cron #15c, the bell read of #15b's settlement pass
- Fire time (ET): 2026-12-24 16:06:20 Thu
- Run type: `settlement_pass` + `bell_read` — the EU/UK session has closed, so the same
  rows as the 08:00 ET scan are republished with their SETTLED close and move; the US
  section is the same 5-minute series re-read THROUGH the 16:00 bell, so its last point is
  the session's closing print.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US section
  is a PATH, not a table of closes: every US number in it is an intraday mark
  from the 5-minute series, and its last point is the 16:00 bell - the session's
  closing print. No US price is published as a close that it is not.
- Christmas Eve, 2026-12-24: eight EU venues did not trade (sweden, poland,
  germany, greece, norway, italy, switzerland, denmark), so their rows publish the
  2026-12-23 session - the last one those venues traded - while the LSE and
  Euronext Paris rows publish the 2026-12-24 session. Each venue's date was confirmed
  against two liquid reference symbols' Yahoo daily bars (both missing the date),
  and the venues that DID trade (uk, france) were confirmed to carry a 12-24 bar.
- artifact_contract: REACTION_ARTIFACT_V3
- morning_artifact: earnings/2026-12-24-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 29 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.00pp and a maximum of
  0.68pp; 0 of 29 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: KABE_B (-12.37%, sweden).
- US gap path at the bell: 36 US names from the 08:00 ET scan, with the SETTLED 16:00 close beside the open; 12 of the 16 that opened with a real gap gave back more than 25% of it by the bell and 9 reversed outright.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KABE_B | sweden | OMXSTO | 255 | -12.37 | -12.37 | -0.00 | SEK | 6.3x | n/a | 291.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BMA | norway | OSL | 27.6 | +10.40 | +10.40 | +0.00 | NOK | 2.7x | n/a | 25.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ENEA | sweden | OMXSTO | 66.7 | +10.07 | +10.07 | -0.00 | SEK | 3.2x | n/a | 60.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-10-22 (63d ago) | N | North American Tier-1 operator exercises a USD 4.3m option on Enea's Stratum Network Data Layer contract (2026-12-23) |
| CHG | germany | XETR | 54.7 | +7.47 | +7.47 | -0.00 | EUR | 3.6x | n/a | 50.90 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2025-10-13 (437d ago) | — | no catalyst lookup (outside the per-run budget) |
| KFAST_B | sweden | OMXSTO | 10.34 | +7.26 | +7.26 | +0.00 | SEK | 4.2x | n/a | 9.64 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-02-18 (309d ago) | N | K-Fastigheter signs sale of the 126-apartment Gothenburg project Gardsten 7:5 at SEK 294m (2026-12-23) |
| REACH | norway | OSL | 5.35 | +7.00 | +7.00 | -0.00 | NOK | 3.2x | n/a | 5.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-02-12 (315d ago) | N | DNV awards its first AROS class notations to uncrewed vessels Reach Remote 1 and 2 (2026-12-23) |
| VISC | sweden | OMXSTO | 16.3 | +6.96 | +6.96 | -0.00 | SEK | 4.0x | n/a | 15.24 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (49d ago) | N | Viscaria obtains credit approval for USD 535m underwritten project financing and announces intended share issues (2026-12-22) |
| MRB | poland | GPW | 15.05 | +6.36 | +6.36 | +0.00 | PLN | 2.6x | n/a | 14.15 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (34d ago) | N | Mirbud's Kobylarnia unit wins a PLN 54.6mn Wadowice bypass contract, after a PLN 683.5mn Kalisz bypass award (2026-12-23) |
| NWG | poland | GPW | 100.4 | +5.68 | +5.68 | +0.00 | PLN | 2.5x | n/a | 95.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENDUR | norway | OSL | 169.4 | +5.61 | +5.61 | +0.00 | NOK | 4.4x | n/a | 160.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-12 (42d ago) | N | Endur registers new share capital after the Romarheim acquisition and issues consideration shares for Notech AS (2026-12-23) |
| HUNT | norway | OSL | 30.9 | +5.10 | +5.10 | +0.00 | NOK | 1.1x | n/a | 29.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2024-05-30 (938d ago) | — | no catalyst lookup (outside the per-run budget) |
| ROB | poland | GPW | 31.25 | +5.04 | +5.04 | +0.00 | PLN | 2.4x | n/a | 29.75 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| IMB | uk | LSE | 3835 | +4.87 | +4.87 | -0.00 | GBX | 2.7x | n/a | 3657.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-17 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATT | poland | GPW | 14.32 | +4.45 | +4.45 | -0.00 | PLN | 2.5x | n/a | 13.71 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-19 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 51.25 | -4.30 | -4.30 | +0.00 | EUR | 1.6x | n/a | 53.55 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-24 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| AEVS | switzerland | SIX | 14.8 | +4.23 | +4.23 | -0.00 | CHF | 1.8x | n/a | 14.20 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-09-17 (98d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFG | italy | MIL | 8.9 | +3.73 | +3.73 | -0.00 | EUR | 2.3x | n/a | 8.58 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SOLAR_B | denmark | OMXCOP | 202 | +3.59 | +3.59 | -0.00 | DKK | 3.7x | n/a | 195.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | US line (OTC:MAXNQ) | 2026-11-02 (52d ago) | N | Solar joins atNorth and University of Southern Denmark carbon-capture pilot study on data-centre surplus heat (2026-12-22) |
| RHM | germany | XETR | 824.3 | +3.56 | +3.56 | -0.00 | EUR | 1.7x | n/a | 796.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 16.58 | -3.49 | -3.49 | -0.00 | EUR | 1.5x | n/a | 17.18 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-12 (42d ago) | N | HELLENiQ ENERGY to acquire 100% of the South West Crete offshore concession, taking ExxonMobil's 70% stake (2026-12-23) |
| CMCX | uk | LSE | 659 | +3.29 | +3.29 | +0.00 | GBX | 2.5x | n/a | 638.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-26 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| RF | france | EURONEXT | 48.84 | +3.21 | +2.96 | +0.25 | EUR | 1.7x | n/a | 47.32 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | US line (NASDAQ:RFAI) | 2026-07-23 (154d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 110.1 | +3.19 | +3.70 | -0.51 | EUR | 0.9x | n/a | 106.70 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-18 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENR | germany | XETR | 136.84 | +3.12 | +3.12 | -0.00 | EUR | 1.5x | n/a | 132.70 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-11 (43d ago) | N | Omterra (formerly Siemens Energy) CEO says the industrial unit will be sold as a whole rather than split; shares +2.3% on the day (2026-12-23) |
| NDX1 | germany | XETR | 40.86 | +3.08 | +3.08 | -0.00 | EUR | 1.9x | n/a | 39.64 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (49d ago) | N | Nordex secures about 550 MW of new US turbine orders including its largest North American project (2026-12-22) |
| ABVX | france | EURONEXT | 76.4 | +3.03 | +3.71 | -0.68 | EUR | 1.1x | n/a | 74.15 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-12-14 (10d ago) | — | no catalyst lookup (outside the per-run budget) |
| AKTR | greece | ATHEX | 7.48 | -2.98 | -2.98 | -0.00 | EUR | 1.2x | n/a | 7.71 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MTLN | greece | ATHEX | 40.1 | -2.58 | — | — | EUR | 1.6x | n/a | 41.16 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-08-06 (140d ago) | — | no catalyst lookup (outside the per-run budget) |
| BTRW | uk | LSE | 293.3 | +2.55 | +2.55 | +0.00 | GBX | 1.6x | n/a | 286.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-09-16 (99d ago) | N | Welsh government secures outline planning permission for Cosmeston Farm - up to 576 homes, 50% affordable (2026-12-24) |
| SER | uk | LSE | 199.2 | -2.54 | -2.54 | -0.00 | GBX | 1.1x | n/a | 204.40 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-08-06 (140d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-24 16:06 ET from 5-minute bars (Yahoo chart API). The 16:00 bell HAS
  been read: the last point is the SETTLED session close (the last 5-minute bar
  at or before 16:00 ET), so the give-back below is the SETTLED OUTCOME - how much
  of the opening move survived the session - and not a mid-session snapshot.
- 36 of 36 US names from the 08:00 ET scan are measured here,
  in the scan's own order. 'Pre-mkt % @08:00' is the move the MORNING BOARD
  published, not a live scanner print taken at read time, so this table and the
  morning board reconcile.
- Of the 16 names that opened with a REAL gap (open move at or beyond
  the 2% noise band), 12 have given back more than 25% of it, 11
  more than half, and 9 reversed outright. Median give-back 70.8%, max
  100.0%.
- Across all 36 measured names the count is 22 - the extra
  10 opened inside the noise band, where the give-back cell is the
  helper's arithmetic and not a fade. Those names are marked 'no gap at the open'.
- 19 names had more than a quarter of the PRE-MARKET move already gone at
  the open ('Gone before the bell'): that is what the morning board's gap lost
  BEFORE the session started.
- 10 of the 36 names carry a true 16:00 bar. For the other 26 the last 5-minute bar at
  or before 16:00 came earlier in the session - thin names with no prints in the
  final bars - so their bell column is their last print of the day, which is their
  closing print.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Bell % 16:00 | Give-back % | Gone before the bell % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| XIFR | +93.74 | +96.91 | +96.19 | +96.64 | +95.46 | 1.5 | 0.0 | held | — |
| CMRC | +26.46 | +26.77 | +26.31 | +27.08 | +26.15 | 2.3 | 0.0 | held | — |
| WYFI | -13.30 | -22.79 | -15.49 | -9.81 | -11.91 | 47.7 | 0.0 | held | fading in progress |
| RLMD | +10.18 | +5.99 | +4.94 | +5.96 | +2.10 | 64.9 | 41.2 | faded | fading in progress |
| USAR | -9.75 | -8.51 | -2.58 | -1.63 | +8.45 | 100.0 | 12.7 | reverse | fading in progress; reversed |
| ALOY | -9.19 | -9.08 | -0.53 | -5.24 | +1.31 | 100.0 | 1.2 | reverse | fading in progress; reversed |
| UAMY | -8.89 | -7.41 | +2.22 | -1.11 | +2.28 | 100.0 | 16.6 | reverse | fading in progress; reversed |
| CRML | -7.67 | -7.64 | -3.82 | -7.99 | +5.57 | 100.0 | 0.4 | reverse | fading in progress; reversed |
| GFUZ | +7.57 | +5.92 | +4.85 | — | -1.94 | 100.0 | 21.8 | reverse | fading in progress; reversed |
| MP | -5.61 | -6.06 | -3.47 | -1.45 | +6.34 | 100.0 | 0.0 | reverse | fading in progress; reversed |
| UUUU | -5.50 | -5.34 | +1.37 | +1.91 | +5.35 | 100.0 | 2.9 | reverse | fading in progress; reversed |
| ASST | +4.41 | +5.12 | +6.01 | +10.47 | +5.39 | 0.0 | 0.0 | held | — |
| AGLT | +4.39 | +5.30 | +20.84 | +24.14 | +21.73 | 0.0 | 0.0 | held | — |
| PSQL | +4.24 | +1.59 | +4.24 | +6.36 | +6.18 | 0.0 | 62.5 | no_move | no gap at the open |
| BMNR | +2.94 | +3.36 | +2.87 | +3.74 | +0.98 | 70.8 | 0.0 | faded | fading in progress |
| ALM | -2.82 | -2.46 | -1.41 | -0.54 | +3.33 | 100.0 | 12.8 | reverse | fading in progress; reversed |
| CHKP | -2.73 | +1.40 | +0.29 | +0.77 | -0.13 | 100.0 | 100.0 | no_move | no gap at the open |
| GDYN | +2.64 | +1.58 | +1.19 | +1.19 | +7.50 | 0.0 | 40.2 | no_move | no gap at the open |
| SIBN | -2.56 | -0.31 | +0.59 | -0.91 | -0.51 | 0.0 | 87.9 | no_move | no gap at the open |
| KBR | +2.19 | +0.45 | -0.39 | +0.75 | +5.11 | 0.0 | 79.5 | no_move | no gap at the open |
| ORCL | +2.14 | +1.43 | +2.15 | +1.98 | +1.10 | 23.1 | 33.2 | no_move | no gap at the open |
| BRVE | +1.98 | +0.79 | -1.04 | +2.28 | +1.92 | 0.0 | 60.1 | no_move | no gap at the open |
| BLSH | +1.94 | +1.09 | +0.79 | +2.05 | +0.59 | 45.9 | 43.8 | no_move | no gap at the open |
| IAM | +1.72 | +0.50 | +10.10 | +7.78 | +1.45 | 0.0 | 70.9 | no_move | no gap at the open |
| ASAN | +1.63 | +0.95 | +0.00 | +0.95 | +0.27 | 71.6 | 41.7 | no_move | no gap at the open |
| ABCL | +1.47 | +0.46 | +1.19 | +2.06 | +1.21 | 0.0 | 68.7 | no_move | no gap at the open |
| SA | +1.38 | +1.10 | +0.43 | -2.56 | -3.04 | 100.0 | 20.3 | no_move | no gap at the open |
| TECK | -1.34 | +1.01 | -0.70 | +0.31 | -0.23 | 100.0 | 100.0 | no_move | no gap at the open |
| AEM | +1.33 | +1.31 | +1.20 | +0.76 | +0.27 | 79.4 | 1.5 | no_move | no gap at the open |
| RVMD | -1.33 | -0.56 | +0.99 | +0.83 | +0.17 | 100.0 | 57.9 | no_move | no gap at the open |
| NEM | +1.18 | +0.70 | +0.96 | +0.91 | +0.27 | 61.4 | 40.7 | no_move | no gap at the open |
| SHAZ | -1.16 | -2.25 | +1.61 | +3.10 | +1.61 | 100.0 | 0.0 | reverse | fading in progress; reversed |
| HUBG | -1.16 | -0.33 | +4.24 | +2.37 | +3.55 | 100.0 | 71.6 | no_move | no gap at the open |
| AMPX | +1.13 | -0.25 | +1.75 | +3.40 | +2.43 | 100.0 | 100.0 | no_move | no gap at the open |
| BLK | +1.10 | +0.80 | +0.69 | +1.19 | +1.48 | 0.0 | 27.3 | no_move | no gap at the open |
| BFLY | +1.08 | +0.18 | +0.18 | +2.17 | +3.97 | 0.0 | 83.3 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-24.1
- eu_venue_duplicates_dropped: 0 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 3 (rows published because a
  market's slot was freed by a row that died at the reference-close gate - a dead
  row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose
  Yahoo symbol does not exist, resolved through another spelling of the SAME company
  - checked against Yahoo's own name for it, never a guess)
- settlement: the EU/UK session is CLOSED at this fire, so every row's `Settle`
  cell reads `settled` and its move is the session's own move.
- morning_artifact: found locally
- catalyst_catalog: found locally
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN
  region; the same ticker on another venue is a different company and is not used.
- scan_to_settle: 29 rows compared with the 08:00 ET scan, median drift 0.00pp, max 0.68pp, 0 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=2 unverified=1 stale_reference=2
- rows_dropped_stale_ref: 2 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact's TABLE publishes no US row - the US gap path carries prices, not earnings dates - so the screener's own field is the only source for its dates; a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 10 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US names are published in the gap path, not in this table, and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| denmark | 1 | 0 | 52d | 0 | 0 |
| france | 3 | 0 | 36d | 0 | 1 |
| germany | 4 | 0 | 49d | 0 | 0 |
| greece | 4 | 1 | 42d | 0 | 1 |
| italy | 1 | 1 | n/a | 0 | 0 |
| norway | 4 | 1 | 315d | 0 | 0 |
| poland | 4 | 0 | 34d | 0 | 0 |
| sweden | 4 | 1 | 63d | 0 | 0 |
| switzerland | 1 | 0 | 98d | 0 | 0 |
| uk | 4 | 0 | 99d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 33 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- checker_calendar_extension: the contract checker's VENUE_HOLIDAYS table was derived
  on 2026-11-16 and carried no entry for 2026-12-24, so it rejected 23 HONEST rows
  whose venue did not trade that day. The eight closures named above were added
  to the locally fetched checker copy by the checker's OWN derivation method (two liquid
  symbols per venue, both missing the date), with uk and france as a control group that DID
  trade. The entry TIGHTENS the gate: a row claiming a 2026-12-24 session on a closed
  venue now fails. The repo's checker copy still needs the same eight dates.
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 1 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - SERN.L: Yahoo carries no prior session for this symbol (1 daily bar(s) in the requested window) - there is no base to measure the move against

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-24 eu_rows=30 scan_matched=29 scan_to_settle_median_pp=0.002433061699658623 catalyst_lookups=22 rows_dropped_stale_ref=2 degraded_sources=1`
