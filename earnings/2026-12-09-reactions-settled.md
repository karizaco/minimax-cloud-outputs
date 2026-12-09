# Earnings reaction scanner — 2026-12-09 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-09 12:16:28 Wed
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
- morning_artifact: earnings/2026-12-09-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 12 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.40pp and a maximum of
  6.91pp; 8 of 12 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: MRO (+21.92%, uk).
- 35 US names opened with a real gap; 8 have given back more than 25% of it, 5 more than half and 5 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MRO | uk | LSE | 655.2 | +21.92 | +22.55 | -0.63 | GBX | 7.3x | n/a | 537.40 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-07-31 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 29.8 | -20.74 | -13.83 | -6.91 | EUR | 8.6x | n/a | 37.60 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NEX | france | EURONEXT | 98.6 | -20.61 | -22.54 | +1.93 | EUR | 6.3x | n/a | 124.20 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-07-29 (133d ago) | — | pending catalyst lookup |
| TUI1 | germany | XETR | 7.438 | +9.25 | +11.31 | -2.06 | EUR | 5.2x | n/a | 6.81 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-12-09 (0d ago) | Y | FY26 full-year results to 30 September 2026 (reported 2026-12-09): group underlying EBIT EUR 1,280m at constant currency, towards the upper end of the EUR 1.2-1.3bn adjusted guidance; dividend proposed EUR 0.18, +80%; FY27 set for further growth |
| IHP | uk | LSE | 398.5 | +8.88 | +7.51 | +1.37 | GBX | 4.9x | n/a | 366.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-12-09 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| TYRES | finland | OMXHEX | 13.99 | +8.79 | — | — | EUR | 4.8x | n/a | 12.86 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | ADR (OTC:NKRKY) | 2026-10-27 (43d ago) | — | pending catalyst lookup |
| ATRLJ_B | sweden | OMXSTO | 25.85 | +7.93 | +6.47 | +1.46 | SEK | 5.6x | n/a | 23.95 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-10-09 (61d ago) | N | Company announcement 9 Dec 2026: continues the strategic review of its property portfolio and pivots the residential development business toward selling building rights (Nobelberget, Sickla, more than 40,000 sq m GFA) once the detailed development plan is complete |
| SAX | germany | XETR | 43.9 | +6.97 | +7.21 | -0.24 | EUR | 3.5x | n/a | 41.04 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-12 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| SIVE | sweden | OMXSTO | 13.17 | +6.38 | — | — | SEK | 1.0x | n/a | 12.38 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-30 (9d ago) | — | no catalyst lookup (outside the per-run budget) |
| DVYSR | sweden | OMXSTO | 67.3 | +6.32 | — | — | SEK | 3.8x | n/a | 63.30 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-03 (36d ago) | — | pending catalyst lookup |
| PDX | sweden | OMXSTO | 134.3 | -6.15 | -4.75 | -1.40 | SEK | 3.1x | n/a | 143.10 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-10-29 (41d ago) | — | pending catalyst lookup |
| CHG | uk | LSE | 595 | +5.78 | — | — | GBX | 2.7x | n/a | 562.50 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-12-08 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| ROSE | uk | LSE | 351 | +5.72 | — | — | GBX | 2.8x | n/a | 332.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-09-03 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKA | germany | XETR | 10.505 | +5.56 | — | — | EUR | 2.0x | n/a | 9.95 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-12-07 (2d ago) | — | pending catalyst lookup |
| HLUN_A | denmark | OMXCOP | 73.6 | +5.44 | +3.58 | +1.86 | DKK | 1.8x | n/a | 69.80 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NANO | france | EURONEXT | 28.5 | -5.38 | -5.64 | +0.26 | EUR | 1.5x | n/a | 30.12 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | US line (NASDAQ:NA) | 2026-09-24 (76d ago) | — | no catalyst lookup (outside the per-run budget) |
| BWE | norway | OSL | 52 | +5.37 | — | — | NOK | 3.1x | n/a | 49.35 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-10-29 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| PKN | poland | GPW | 118.16 | -5.24 | -5.07 | -0.17 | PLN | 2.8x | n/a | 124.70 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-05 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| KMAR | norway | OSL | 63.02 | +5.03 | +6.07 | -1.04 | NOK | 2.8x | n/a | 60.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-10-30 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| TRE | spain | BME | 34.3 | +4.07 | — | — | EUR | 1.5x | n/a | 32.96 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-30 (9d ago) | — | no catalyst lookup (outside the per-run budget) |
| SAF | france | EURONEXT | 317 | +3.63 | — | — | EUR | 2.3x | n/a | 305.90 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-07-28 (134d ago) | — | pending catalyst lookup |
| TEP | france | EURONEXT | 65.88 | -3.57 | — | — | EUR | 1.7x | n/a | 68.32 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-07-30 (132d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLUN_B | denmark | OMXCOP | 76.2 | +3.53 | — | — | DKK | 1.2x | n/a | 73.60 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-10 (29d ago) | — | pending catalyst lookup |
| VIG | austria | VIE | 82.3 | +3.52 | — | — | EUR | 1.8x | n/a | 79.50 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-08-25 (106d ago) | — | no catalyst lookup (outside the per-run budget) |
| FCT | italy | MIL | 13.645 | +3.49 | — | — | EUR | 1.5x | n/a | 13.19 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-07-29 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| BESI | netherlands | EURONEXT | 135.1 | -3.47 | — | — | EUR | 1.1x | n/a | 139.95 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-10-21 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| GN | denmark | OMXCOP | 131.25 | +3.43 | — | — | DKK | 1.9x | n/a | 126.90 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | ADR (OTC:GNNDY) | 2026-11-05 (34d ago) | — | pending catalyst lookup |
| KIT | norway | OSL | 90.7 | +3.36 | — | — | NOK | 1.4x | n/a | 87.75 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-10-22 (48d ago) | — | pending catalyst lookup |
| BELA | greece | ATHEX | 28 | +3.17 | — | — | EUR | 2.5x | n/a | 27.14 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-09-24 (76d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 109 | +2.64 | — | — | PLN | 1.7x | n/a | 106.20 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-20 (19d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-09 12:16:53 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 64 of 64 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 35 names that opened with a real gap (open move at or beyond
  the 2% noise band), 8 have given back more than
  25% of it, 5 more than half, and 5
  reversed outright. Median give-back +0.00%, max +100.00%.
- 29 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| MBX | +30.67 | +39.83 | +45.88 | +58.48 | +57.32 | +0.00 | held | — |
| MOD | +24.00 | +23.70 | +23.31 | +23.21 | +23.25 | +1.90 | held | — |
| DNTH | +20.66 | +17.15 | +11.59 | +12.53 | +12.90 | +24.78 | held | — |
| MAMA | -18.42 | -22.10 | -26.64 | -27.94 | -27.82 | +0.00 | held | — |
| WOOF | -17.72 | -21.52 | -21.52 | -20.25 | -20.77 | +3.49 | held | — |
| PLAB | -14.52 | -14.84 | -18.91 | -21.26 | -21.94 | +0.00 | held | — |
| AVAV | +14.20 | +17.56 | +26.66 | +31.21 | +29.33 | +0.00 | held | — |
| ASPN | -13.13 | -12.12 | -14.75 | -15.56 | -15.56 | +0.00 | held | — |
| GLOO | +12.73 | +1.22 | -12.19 | -11.59 | -12.66 | +100.00 | no_move | no gap at the open |
| NAVN | +12.52 | +14.78 | +20.43 | +17.95 | +18.40 | +0.00 | held | — |
| CHWY | +10.70 | +20.08 | +27.52 | +28.97 | +29.87 | +0.00 | held | — |
| NRIX | +9.57 | +3.93 | +9.08 | +9.20 | +9.15 | +0.00 | held | — |
| AGXI | -9.33 | -12.13 | — | -46.67 | -50.13 | +0.00 | held | — |
| ATEN | -8.50 | -8.01 | -4.97 | -6.40 | -6.59 | +17.73 | held | — |
| LULU | -7.41 | -3.08 | -2.73 | +0.06 | +0.75 | +100.00 | reverse | fading in progress; reversed |
| ASST | +6.34 | +7.98 | +12.37 | +10.22 | +11.55 | +0.00 | held | — |
| ORA | -6.17 | -7.18 | -7.91 | -10.67 | -10.41 | +0.00 | held | — |
| SAIL | -6.01 | -6.61 | -5.84 | -7.48 | -7.03 | +0.00 | held | — |
| ANNX | +5.93 | +0.85 | +3.18 | +6.35 | +6.36 | +0.00 | no_move | no gap at the open |
| NET | -5.32 | -4.49 | -3.46 | -5.07 | -5.94 | +0.00 | held | — |
| GME | -5.01 | -2.13 | +3.38 | +0.08 | +0.63 | +100.00 | reverse | fading in progress; reversed |
| AVEX | -4.88 | +1.64 | +5.30 | +1.15 | +0.76 | +53.66 | no_move | no gap at the open |
| SNPS | +4.24 | +7.41 | +6.02 | +8.08 | +8.43 | +0.00 | held | — |
| BHVN | +4.00 | +4.54 | +6.08 | +3.07 | +3.21 | +29.30 | held | fading in progress |
| LYFT | -3.83 | -0.98 | +0.06 | -0.97 | -0.65 | +33.67 | no_move | no gap at the open |
| AAON | +3.77 | +3.34 | +4.67 | +2.30 | +2.00 | +40.12 | held | fading in progress |
| BLSH | +3.56 | +3.27 | +3.87 | +3.92 | +3.60 | +0.00 | held | — |
| OPRA | -2.90 | -1.31 | +0.29 | -0.40 | -0.36 | +72.52 | no_move | no gap at the open |
| CRWD | -2.89 | -3.64 | -2.15 | -2.51 | -2.52 | +30.77 | held | fading in progress |
| FSLY | -2.85 | -2.32 | -1.79 | -7.21 | -7.14 | +0.00 | held | — |
| MSFT | -2.66 | -2.33 | -2.17 | -4.00 | -4.05 | +0.00 | held | — |
| S | -2.61 | -1.60 | -1.40 | -4.08 | -4.31 | +0.00 | no_move | no gap at the open |
| TENB | -2.57 | -1.96 | -1.76 | -3.52 | -3.88 | +0.00 | no_move | no gap at the open |
| ZS | -2.56 | -3.67 | -2.28 | -2.71 | -2.76 | +24.80 | held | — |
| NLST | -2.54 | -3.32 | -1.61 | -0.59 | +0.20 | +100.00 | reverse | fading in progress; reversed |
| P | -2.53 | -1.34 | +2.73 | +1.53 | +1.52 | +100.00 | no_move | no gap at the open |
| RPD | -2.53 | -2.58 | -3.93 | -9.10 | -9.95 | +0.00 | held | — |
| OC | +2.50 | +0.49 | +3.86 | +2.04 | +2.37 | +0.00 | no_move | no gap at the open |
| RBRK | -2.50 | -4.52 | -5.03 | -5.00 | -5.19 | +0.00 | held | — |
| FTNT | -2.47 | -1.92 | -2.09 | -2.70 | -2.94 | +0.00 | no_move | no gap at the open |
| PANW | -2.44 | -2.72 | -1.58 | -2.56 | -2.56 | +5.88 | held | — |
| FROG | -2.42 | -2.01 | -3.97 | -4.60 | -6.05 | +0.00 | held | — |
| DOCN | -2.41 | -1.23 | +0.49 | +0.82 | +0.55 | +100.00 | no_move | no gap at the open |
| OBX | +2.36 | +0.51 | +0.84 | +0.22 | +0.45 | +11.76 | no_move | no gap at the open |
| SLM | +2.31 | +0.19 | +2.03 | -1.65 | -2.00 | +100.00 | no_move | no gap at the open |
| ENTG | -2.24 | -1.79 | -0.76 | -2.63 | -2.49 | +0.00 | no_move | no gap at the open |
| COHR | -2.24 | -2.00 | +1.36 | +2.89 | +3.12 | +100.00 | reverse | fading in progress; reversed |
| AEM | +2.19 | +1.38 | +1.49 | -0.19 | -0.15 | +100.00 | no_move | no gap at the open |
| SNDK | -2.11 | +0.27 | +0.33 | +2.34 | +2.51 | +0.00 | no_move | no gap at the open |
| SEDG | -1.98 | -0.20 | +1.74 | -5.16 | -4.32 | +0.00 | no_move | no gap at the open |
| ACCV | +1.98 | -0.94 | -0.14 | +6.09 | +8.45 | +100.00 | no_move | no gap at the open |
| RSI | -1.98 | +1.03 | +2.89 | +5.07 | +4.68 | +0.00 | no_move | no gap at the open |
| CDNS | +1.95 | +1.64 | +0.41 | +1.18 | +1.00 | +39.02 | no_move | no gap at the open |
| AEHR | -1.82 | -3.42 | +1.57 | +2.47 | +2.80 | +100.00 | reverse | fading in progress; reversed |
| PHM | +1.77 | +1.57 | +1.40 | +2.00 | +2.05 | +0.00 | no_move | no gap at the open |
| DDOG | -1.76 | -1.16 | -0.70 | -1.93 | -2.08 | +0.00 | no_move | no gap at the open |
| REGN | -1.73 | -0.52 | +0.04 | -1.33 | -1.53 | +0.00 | no_move | no gap at the open |
| GENB | -1.72 | -0.16 | +1.15 | -0.49 | -0.98 | +0.00 | no_move | no gap at the open |
| UBER | -1.72 | -0.95 | +0.27 | -2.06 | -2.16 | +0.00 | no_move | no gap at the open |
| IP | -1.66 | +0.88 | +0.20 | +1.95 | +1.20 | +0.00 | no_move | no gap at the open |
| OKTA | -1.61 | -3.00 | -1.30 | -4.93 | -5.31 | +0.00 | held | — |
| EROC | -1.60 | +0.29 | +4.21 | +6.46 | +5.81 | +0.00 | no_move | no gap at the open |
| NVDA | +1.59 | +0.08 | +1.66 | +1.49 | +2.09 | +0.00 | no_move | no gap at the open |
| AMPL | -1.57 | -1.50 | -1.87 | -5.31 | -5.88 | +0.00 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 11 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 2 (rows published because a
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
- scan_to_settle: 12 rows compared with the 08:00 ET scan, median drift 1.40pp, max 6.91pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=2 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 2
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=2 near=1 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 2 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 1 | 0 | 106d | 0 | 0 |
| denmark | 3 | 1 | 34d | 0 | 1 |
| finland | 1 | 0 | 43d | 0 | 0 |
| france | 4 | 0 | 133d | 0 | 0 |
| germany | 4 | 1 | 2d | 2 | 3 |
| greece | 1 | 0 | 76d | 0 | 0 |
| italy | 1 | 0 | 133d | 0 | 0 |
| netherlands | 1 | 0 | 49d | 0 | 0 |
| norway | 3 | 0 | 41d | 0 | 0 |
| poland | 2 | 0 | 34d | 0 | 1 |
| spain | 1 | 0 | 9d | 0 | 1 |
| sweden | 4 | 0 | 41d | 0 | 1 |
| uk | 4 | 0 | 97d | 2 | 2 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 32 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- us_gap_path: 64 of 64 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-09 12:16:53 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 29 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — SMDS.L: the reference close could not be resolved (429 or a bad body)
  2. yahoo_chart_api.symbol_missing — CBF-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (CBF-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-09 eu_rows=30 scan_matched=12 scan_to_settle_median_pp=1.3995457721872695 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=2`
