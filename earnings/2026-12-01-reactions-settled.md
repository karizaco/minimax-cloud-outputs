# Earnings reaction scanner — 2026-12-01 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-01 15:33:23 Tue
- Run type: `settlement_pass` — the EU/UK session has closed, so the same rows as
  the 08:00 ET scan are republished with their SETTLED close and move.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US session
  is OPEN at 12:15 ET, so no US rows are published here - a live intraday price
  presented as a close would be a fabricated settle.
- artifact_contract: REACTION_ARTIFACT_V2
- morning_artifact: earnings/2026-12-01-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 23 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.99pp and a maximum of
  3.81pp; 11 of 23 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: HLUN_B (+14.19%, denmark).

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HLUN_B | denmark | OMXCOP | 69.6 | +14.19 | +15.67 | -1.48 | DKK | 4.9x | 60.95 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-10 (21d ago) | N | Bexicaserin delivers positive Phase III headline results in the DEEp OCEAN trial across developmental and epileptic encephalopathies, announced 1 Dec |
| HLUN_A | denmark | OMXCOP | 65.8 | +12.86 | +14.41 | -1.55 | DKK | 4.1x | 58.30 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GXI | germany | XETR | 33.98 | +11.63 | +7.82 | +3.81 | EUR | 5.4x | 30.44 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-30 (32d ago) | — | pending catalyst lookup |
| MDATA | norway | OSL | 15 | +11.61 | +12.20 | -0.59 | NOK | 4.1x | 13.44 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-30 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| FLAT_B | sweden | OMXSTO | 9.27 | -10.95 | -9.22 | -1.73 | SEK | 3.1x | 10.41 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| FNAC | france | EURONEXT | 32 | -10.86 | — | — | EUR | 7.3x | 35.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | US line (OTC:GRUPF) | 2026-07-22 (132d ago) | — | no catalyst lookup (outside the per-run budget) |
| NWG | poland | GPW | 87.5 | +9.38 | +8.38 | +0.99 | PLN | 3.9x | 80.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-20 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| MGN | norway | OSL | 20.2 | +8.37 | +8.10 | +0.27 | NOK | 4.2x | 18.64 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-30 (32d ago) | N | Magnora's 52%-owned subsidiary Magnora Data Center ASA says power supply for its Hämeenlinna data-centre project near Helsinki is accelerated to Q1 2028, earlier than previously communicated (regulatory release, 1 Dec 07:12 CET) |
| VWS | denmark | OMXCOP | 176.8 | +8.33 | +7.23 | +1.10 | DKK | 2.8x | 163.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-11 (20d ago) | N | BofA Global Research double-upgrades Vestas to Buy from Underperform and lifts its price target 33% to DKK 220, citing stronger US orders and better offshore margins; the shares top the STOXX 600 |
| SPM | italy | MIL | 5.058 | +7.89 | — | — | EUR | 3.9x | 4.69 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2024-07-24 (860d ago) | — | no catalyst lookup (outside the per-run budget) |
| LMGAB | sweden | OMXSTO | 54 | -7.69 | -5.90 | -1.79 | SEK | 2.8x | 58.50 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-30 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| APR | norway | OSL | 36 | -7.46 | -6.94 | -0.52 | NOK | 1.9x | 38.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-29 (33d ago) | — | pending catalyst lookup |
| GN | denmark | OMXCOP | 129.4 | +7.21 | +6.67 | +0.54 | DKK | 3.1x | 120.70 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | ADR (OTC:GNNDY) | 2026-11-05 (26d ago) | N | GN Store Nord initiates a DKK 1bn share buyback running to 9 Mar 2027 after the sale of its Hearing business to Amplifon closed, with a further DKK 3bn of buybacks to be sought at the March 2027 AGM |
| VOLO | sweden | OMXSTO | 23.1 | +7.19 | — | — | SEK | 3.6x | 21.55 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-23 (39d ago) | — | pending catalyst lookup |
| LUMI | norway | OSL | 16.2 | -6.90 | — | — | NOK | 1.9x | 17.40 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-08-27 (96d ago) | — | pending catalyst lookup |
| KFAST_B | sweden | OMXSTO | 9.13 | +6.78 | +8.54 | -1.76 | SEK | 3.4x | 8.55 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-02-18 (286d ago) | N | no fresh catalyst found |
| ONT | uk | LSE | 213.6 | +6.69 | — | — | GBX | 2.9x | 200.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-08-19 (104d ago) | — | no catalyst lookup (outside the per-run budget) |
| DBG | france | EURONEXT | 7.87 | +6.57 | +5.75 | +0.82 | EUR | 4.0x | 7.38 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-05-28 (187d ago) | N | TP ICAP Midcap defends the Scholz acquisition, raises its target to EUR 11.50 from EUR 11.30 and reiterates Buy, ahead of FY2026 results on 3 Dec |
| EMG | uk | LSE | 284.6 | -6.44 | -5.59 | -0.85 | GBX | 2.6x | 304.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-07-28 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| S92 | germany | XETR | 51.65 | +6.19 | +4.85 | +1.34 | EUR | 1.6x | 48.64 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-12 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| ART | spain | BME | 28.6 | +5.93 | +8.89 | -2.96 | EUR | 2.7x | 27.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | ADR (OTC:SURRY) | 2026-07-28 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAF | germany | XETR | 54.9 | +5.78 | +5.78 | +0.00 | EUR | 1.3x | 51.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-04 (27d ago) | N | no fresh company catalyst found; Siltronic rides the European chip rally on AI wafer-demand optimism after the 18 Nov Berenberg upgrade |
| ENA | poland | GPW | 22.08 | +5.65 | +5.26 | +0.39 | PLN | 2.8x | 20.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-03 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRF | spain | BME | 10.8 | -5.64 | -4.50 | -1.14 | EUR | 4.6x | 11.45 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-02 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| PGE | poland | GPW | 17.17 | +5.63 | +5.57 | +0.06 | PLN | 2.5x | 16.25 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-24 (7d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELI | belgium | EURONEXT | 139.9 | +5.58 | +6.64 | -1.06 | EUR | 4.2x | 132.50 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-07-29 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| PNN | uk | LSE | 351.4 | +5.15 | +5.15 | -0.00 | GBX | 3.6x | 334.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-12-01 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| DEC | france | EURONEXT | 26.76 | -4.97 | -5.04 | +0.07 | EUR | 3.3x | 28.16 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-07-30 (124d ago) | — | no catalyst lookup (outside the per-run budget) |
| RBW | poland | GPW | 122.9 | +4.95 | — | — | PLN | 2.4x | 117.10 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-30 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| MTRO | uk | LSE | 160.8 | -3.94 | — | — | GBX | 1.5x | 167.40 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-08-03 (120d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-01.1
- eu_venue_duplicates_dropped: 11 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a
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
- scan_to_settle: 23 rows compared with the 08:00 ET scan, median drift 0.99pp, max 3.81pp, 11 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=1 unverified=0 stale_reference=1
- rows_dropped_stale_ref: 1 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=1 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 10 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 1 | 0 | 125d | 0 | 0 |
| denmark | 4 | 1 | 21d | 0 | 3 |
| france | 3 | 0 | 132d | 0 | 0 |
| germany | 3 | 0 | 27d | 0 | 2 |
| italy | 1 | 0 | 860d | 0 | 0 |
| norway | 4 | 0 | 33d | 0 | 0 |
| poland | 4 | 0 | 28d | 1 | 3 |
| spain | 2 | 0 | 126d | 0 | 1 |
| sweden | 4 | 1 | 39d | 0 | 0 |
| uk | 4 | 0 | 120d | 1 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- degraded_sources: 0
  (none - every source answered for every published row)

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-01 eu_rows=30 scan_matched=23 scan_to_settle_median_pp=0.9949999999999992 catalyst_lookups=16 rows_dropped_stale_ref=1 degraded_sources=0`
