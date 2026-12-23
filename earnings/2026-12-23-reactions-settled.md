# Earnings reaction scanner — 2026-12-23 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 29 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-23 12:16:42 Wed
- Run type: `settlement_pass` — the EU/UK session has closed, so the same rows as
  the 08:00 ET scan are republished with their SETTLED close and move.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US session
  is OPEN at 12:15 ET, so no US rows are published here - a live intraday price
  presented as a close would be a fabricated settle.
- artifact_contract: REACTION_ARTIFACT_V3
- morning_artifact: earnings/2026-12-23-reactions.md
- Status: `ok`

## TL;DR

- 29 EU/UK rows republished with their SETTLED close and move.
- 16 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.85pp and a maximum of
  2.75pp; 7 of 16 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: KABE_B (-12.37%, sweden).
- US gap path: 41 US names from the 08:00 ET scan carry their pre-market move, their open and the share of the opening move still standing at the read; 7 of the 37 that opened with a real gap have given back more than 25% of it. The US session is open, so this is a mid-session path, not a close.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KABE_B | sweden | OMXSTO | 255 | -12.37 | — | — | SEK | 6.3x | n/a | 291.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| RF | france | EURONEXT | 47.32 | -11.05 | -9.51 | -1.54 | EUR | 6.3x | n/a | 53.20 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | US line (NASDAQ:RFAI) | 2026-07-23 (153d ago) | — | no catalyst lookup (outside the per-run budget) |
| BMA | norway | OSL | 27.6 | +10.40 | — | — | NOK | 2.7x | n/a | 25.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ENEA | sweden | OMXSTO | 66.7 | +10.07 | — | — | SEK | 3.2x | n/a | 60.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-10-22 (62d ago) | — | pending catalyst lookup |
| CHG | germany | XETR | 54.7 | +7.47 | +4.72 | +2.75 | EUR | 3.6x | n/a | 50.90 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2025-10-13 (436d ago) | — | no catalyst lookup (outside the per-run budget) |
| KFAST_B | sweden | OMXSTO | 10.34 | +7.26 | +5.60 | +1.66 | SEK | 4.2x | n/a | 9.64 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-02-18 (308d ago) | N | Sells 126-apartment Gothenburg project to Hokerum Fastigheter, SEK 294m (2026-12-23) |
| REACH | norway | OSL | 5.35 | +7.00 | +4.80 | +2.20 | NOK | 3.2x | n/a | 5.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-02-12 (314d ago) | N | Reach Remote 1 and 2 awarded DNV's first AROS class notations (2026-12-18) |
| VISC | sweden | OMXSTO | 16.3 | +6.96 | +6.56 | +0.40 | SEK | 4.0x | n/a | 15.24 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (48d ago) | N | Chairman Per Colleen buys 200,000 shares at SEK 16.12 (2026-12-23); Viscaria wins USD 535m project financing credit approval (2026-12-22) |
| IMB | uk | LSE | 3657 | +6.68 | — | — | GBX | 4.1x | n/a | 3428.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-17 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| MRB | poland | GPW | 15.05 | +6.36 | +5.51 | +0.85 | PLN | 2.6x | n/a | 14.15 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (33d ago) | — | pending catalyst lookup |
| ALO | france | EURONEXT | 9.168 | +6.28 | +6.40 | -0.12 | EUR | 3.5x | n/a | 8.63 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-17 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| SSIC | uk | LSE | 72.6 | +5.83 | — | — | GBX | 1.1x | n/a | 68.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NWG | poland | GPW | 100.4 | +5.68 | +3.26 | +2.42 | PLN | 2.5x | n/a | 95.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENDUR | norway | OSL | 169.4 | +5.61 | +5.61 | +0.00 | NOK | 4.4x | n/a | 160.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-12 (41d ago) | N | Agreement to acquire Backstrom Anlaggning AB, base enterprise value SEK 620m (2026-12-18) |
| HUNT | norway | OSL | 30.9 | +5.10 | +5.44 | -0.34 | NOK | 1.1x | n/a | 29.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2024-05-30 (937d ago) | — | no catalyst lookup (outside the per-run budget) |
| ROB | poland | GPW | 31.25 | +5.04 | — | — | PLN | 2.4x | n/a | 29.75 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| EGL | portugal | EURONEXT | 5.555 | +4.91 | +3.40 | +1.51 | EUR | 3.2x | n/a | 5.29 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2023-08-31 (1210d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENO | spain | BME | 30.85 | +4.75 | +3.74 | +1.01 | EUR | 2.7x | n/a | 29.45 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-07-27 (149d ago) | — | no catalyst lookup (outside the per-run budget) |
| SMDS | uk | LSE | 161.8 | +4.59 | — | — | GBX | 1.2x | n/a | 154.70 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-12-10 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATT | poland | GPW | 14.32 | +4.45 | — | — | PLN | 2.5x | n/a | 13.71 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-19 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 51.25 | -4.30 | -4.39 | +0.09 | EUR | 1.6x | n/a | 53.55 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-24 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| AEVS | switzerland | SIX | 14.8 | +4.23 | — | — | CHF | 1.8x | n/a | 14.20 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-09-17 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFG | italy | MIL | 8.9 | +3.73 | +3.03 | +0.70 | EUR | 2.3x | n/a | 8.58 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ENRGY | belgium | EURONEXT | 22.75 | -3.60 | -3.81 | +0.21 | EUR | 1.2x | n/a | 23.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-09-03 (111d ago) | N | no fresh catalyst found |
| SOLAR_B | denmark | OMXCOP | 202 | +3.59 | +3.59 | -0.00 | DKK | 3.7x | n/a | 195.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | US line (OTC:MAXNQ) | 2026-11-02 (51d ago) | N | Solar A/S major shareholder announcement No 18 2026: Nordea Funds' Solar B holding reaches 10.03% (2026-12-18) |
| RHM | germany | XETR | 824.3 | +3.56 | — | — | EUR | 1.7x | n/a | 796.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (48d ago) | — | no catalyst lookup (outside the per-run budget) |
| TRE | spain | BME | 36.02 | +3.51 | — | — | EUR | 1.9x | n/a | 34.80 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-30 (23d ago) | — | pending catalyst lookup |
| ELPE | greece | ATHEX | 16.58 | -3.49 | — | — | EUR | 1.5x | n/a | 17.18 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-12 (41d ago) | — | pending catalyst lookup |
| OPM | france | EURONEXT | 10.68 | +3.19 | — | — | EUR | 2.1x | n/a | 10.35 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-07-22 (154d ago) | — | pending catalyst lookup |

## US gap path

- Read at 2026-12-23 12:17 ET from 5-minute bars (Yahoo chart API). The US cash session is
  OPEN at 12:15 ET, so this is a PATH - measured points along the session - and
  never a close. The 16:00 bell has NOT been read: the 'Now %' column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the
  path must be recomputed at the bell before it is read as the settled outcome.
- 41 of 41 US names from the 08:00 ET scan are measured here,
  in the scan's own order. 'Pre-mkt % @08:00' is the move the MORNING BOARD
  published, not a live scanner print taken at read time, so this table and the
  morning board reconcile.
- Of the 37 names that opened with a REAL gap (open move at or beyond
  the 2% noise band), 7 have given back more than 25% of it, 5
  more than half, and 1 reversed outright. Median give-back 0.0%, max
  100.0%.
- Across all 41 measured names the count is 8 - the extra
  1 opened inside the noise band, where the give-back cell is the
  helper's arithmetic and not a fade. Those names are marked 'no gap at the open'.
- 20 names had more than a quarter of the PRE-MARKET move already gone at
  the open ('Gone before the bell'): that is what the morning board's gap lost
  BEFORE the session started.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Gone before the bell % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| NUAI | +20.96 | +20.40 | +15.80 | +13.50 | +10.20 | 50.0 | 2.7 | held | fading in progress |
| CRML | +16.63 | +22.37 | +33.69 | +44.70 | +44.07 | 0.0 | 0.0 | held | — |
| ZJYL | -14.98 | -17.26 | — | -16.63 | -16.42 | 4.9 | 0.0 | held | — |
| HUBG | -12.37 | -17.94 | -16.11 | -16.25 | -16.48 | 8.1 | 0.0 | held | — |
| ALOY | +10.40 | +27.41 | +36.30 | +42.57 | +43.88 | 0.0 | 0.0 | held | — |
| NB | +9.98 | +24.88 | +25.81 | +20.51 | +19.59 | 21.3 | 0.0 | held | — |
| SA | +8.41 | +4.05 | +9.38 | +10.49 | +11.04 | 0.0 | 51.8 | held | — |
| GLSI | +8.13 | +0.06 | +1.78 | — | -5.90 | 100.0 | 99.3 | no_move | no gap at the open |
| USAR | +7.88 | +15.00 | +27.88 | +28.94 | +28.37 | 0.0 | 0.0 | held | — |
| CODI | +7.02 | -4.13 | -3.46 | -4.20 | -4.04 | 2.2 | 100.0 | held | — |
| MP | +6.77 | +20.04 | +22.86 | +24.10 | +24.64 | 0.0 | 0.0 | held | — |
| ALM | +6.53 | +6.39 | +15.36 | +15.12 | +14.58 | 0.0 | 2.1 | held | — |
| UUUU | +5.58 | +10.65 | +17.10 | +14.52 | +14.86 | 0.0 | 0.0 | held | — |
| MDXG | +5.48 | +6.51 | +17.54 | +11.56 | +13.36 | 0.0 | 0.0 | held | — |
| FEIM | +5.13 | -5.30 | -5.12 | -5.04 | -5.11 | 3.6 | 100.0 | held | — |
| GENB | +4.24 | -4.24 | -5.18 | -4.20 | -4.20 | 0.9 | 100.0 | held | — |
| TECK | +3.73 | -3.32 | -2.49 | -4.22 | -3.92 | 0.0 | 100.0 | held | — |
| KOD | +3.44 | -5.23 | -5.51 | -5.22 | -5.69 | 0.0 | 100.0 | held | — |
| VIR | +2.83 | -4.09 | -4.49 | -5.03 | -4.87 | 0.0 | 100.0 | held | — |
| PSQL | +2.67 | -6.89 | -4.69 | -9.23 | -9.23 | 0.0 | 100.0 | held | — |
| VERA | +2.47 | -2.60 | -2.75 | -0.34 | -0.46 | 82.3 | 100.0 | faded | fading in progress |
| ANT | +2.33 | -5.38 | -0.21 | +1.72 | +1.72 | 100.0 | 100.0 | reverse | fading in progress; reversed |
| UTI | +2.26 | +2.87 | +2.03 | +0.73 | +0.57 | 80.1 | 0.0 | faded | fading in progress |
| FRO | -2.16 | +2.00 | +2.40 | +3.53 | +3.41 | 0.0 | 100.0 | held | — |
| EXE | -2.13 | +4.59 | +4.63 | +3.87 | +3.81 | 17.0 | 100.0 | held | — |
| INSW | -2.06 | +1.51 | +2.14 | +3.18 | +3.22 | 0.0 | 100.0 | no_move | no gap at the open |
| FIGR | +1.92 | -5.56 | -2.49 | -1.27 | -1.00 | 82.0 | 100.0 | faded | fading in progress |
| CRK | +1.88 | +2.42 | +3.39 | +2.08 | +2.37 | 2.1 | 0.0 | held | — |
| AMR | +1.87 | +6.41 | +8.49 | +7.13 | +7.63 | 0.0 | 0.0 | held | — |
| ADI | -1.85 | -4.40 | -3.90 | -2.99 | -3.07 | 30.2 | 0.0 | held | fading in progress |
| ECO | -1.80 | +1.83 | +2.75 | +4.23 | +4.34 | 0.0 | 100.0 | no_move | no gap at the open |
| DRTS | +1.79 | +5.52 | +7.14 | +6.84 | +7.05 | 0.0 | 0.0 | held | — |
| MTZ | +1.78 | -4.30 | -4.51 | -4.28 | -4.68 | 0.0 | 100.0 | held | — |
| KBR | +1.77 | +5.51 | +5.06 | +1.62 | +1.76 | 68.1 | 0.0 | faded | fading in progress |
| SPCX | +1.74 | +1.46 | +3.75 | +3.62 | +3.74 | 0.0 | 16.1 | no_move | no gap at the open |
| MXL | -1.59 | -10.56 | -9.12 | -8.88 | -8.93 | 15.4 | 0.0 | held | — |
| RCL | +1.59 | -2.05 | -2.78 | -2.92 | -3.03 | 0.0 | 100.0 | held | — |
| NCLH | +1.57 | -3.33 | -3.82 | -4.29 | -4.18 | 0.0 | 100.0 | held | — |
| BELFB | -1.56 | -6.01 | -6.48 | — | -6.60 | 0.0 | 0.0 | held | — |
| DHT | -1.41 | +2.72 | +3.18 | +3.61 | +3.67 | 0.0 | 100.0 | held | — |
| AMRZ | +1.35 | +5.61 | +5.72 | +5.05 | +5.00 | 10.9 | 0.0 | held | — |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-23.1
- eu_venue_duplicates_dropped: 1 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 0 (rows published because a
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
- scan_to_settle: 16 rows compared with the 08:00 ET scan, median drift 0.85pp, max 2.75pp, 7 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=29 mismatch=1 unverified=1 stale_reference=1
- rows_dropped_stale_ref: 1 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 1 | 0 | 111d | 0 | 0 |
| denmark | 1 | 0 | 51d | 0 | 0 |
| france | 3 | 0 | 153d | 0 | 0 |
| germany | 2 | 0 | 436d | 0 | 0 |
| greece | 2 | 0 | 41d | 0 | 1 |
| italy | 1 | 1 | n/a | 0 | 0 |
| norway | 4 | 1 | 314d | 0 | 0 |
| poland | 4 | 0 | 33d | 0 | 0 |
| portugal | 1 | 0 | 1210d | 0 | 0 |
| spain | 2 | 0 | 149d | 0 | 1 |
| sweden | 4 | 1 | 62d | 0 | 0 |
| switzerland | 1 | 0 | 97d | 0 | 0 |
| uk | 3 | 1 | 36d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2026-12-23: the earnings calendar did not answer
- excluded_symbols: 1 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - SERN.L: Yahoo carries no prior session for this symbol (1 daily bar(s) in the requested window) - there is no base to measure the move against

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-23 eu_rows=29 scan_matched=16 scan_to_settle_median_pp=0.850424028268554 catalyst_lookups=19 rows_dropped_stale_ref=1 degraded_sources=1`
