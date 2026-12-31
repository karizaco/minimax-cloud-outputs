# Earnings reaction scanner — 2026-12-31 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 21 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-31 12:16:24 Thu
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
- morning_artifact: earnings/2026-12-31-reactions.md
- Status: `degraded`

## TL;DR

- 21 EU/UK rows republished with their SETTLED close and move.
- 20 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.00pp and a maximum of
  0.00pp; 0 of 20 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: ENEA (-22.11%, sweden).
- US gap path: 73 US names from the 08:00 ET scan carry their pre-market move, their open and the share of the opening move still standing at the read; 11 of the 53 that opened with a real gap have given back more than 25% of it. The US session is open, so this is a mid-session path, not a close.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENEA | sweden | OMXSTO | 54.6 | -22.11 | -22.11 | -0.00 | SEK | 5.0x | n/a | 70.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-22 (70d ago) | N | Enea initiates restructuring program (2026-12-30) |
| PRS | norway | OSL | 5.2 | +8.79 | +8.79 | -0.00 | NOK | 3.2x | n/a | 4.78 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-20 (41d ago) | N | no fresh catalyst found |
| GREEN | sweden | OMXSTO | 11.54 | +8.66 | +8.66 | +0.00 | SEK | 2.1x | n/a | 10.62 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (NASDAQ:HTOO) | 2026-10-23 (69d ago) | N | no fresh catalyst found - standing driver is the SEK 452m rights issue at SEK 8.00/share and DNB Carnegie's note of 2026-12-23 |
| ORRON | sweden | OMXSTO | 9.27 | +6.67 | +6.67 | +0.00 | SEK | 2.9x | n/a | 8.69 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (OTC:LNDNF) | 2026-11-04 (57d ago) | N | Orrön accepts 4 GW of German grid connections and raises 2026 capex to EUR 16m (2026-12-30) |
| AGLX | norway | OSL | 13.5 | +6.30 | +6.30 | -0.00 | NOK | 3.9x | n/a | 12.70 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-27 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 34.65 | +6.29 | +6.29 | -0.00 | NOK | 1.5x | n/a | 32.60 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2024-05-30 (945d ago) | N | no fresh catalyst found |
| ANTO | uk | LSE | 3083 | +6.24 | +6.24 | -0.00 | GBX | 4.9x | n/a | 2902.00 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | settled | none | 2026-08-13 (140d ago) | N | Copper tariff decision - Trump's refined-copper import tariff lifted copper prices and the FTSE 100 miners (2026-12-30) |
| ANDF | norway | OSL | 29.8 | +6.05 | +6.05 | -0.00 | NOK | 4.6x | n/a | 28.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-17 (44d ago) | N | Andfjord Salmon reports continued strong performance after completing Phase 1 of the Kvalnes farm (2026-12-28) - operational update, no earnings event |
| SSIC | uk | LSE | 79.6 | +5.85 | +5.85 | +0.00 | GBX | 2.4x | n/a | 75.20 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| UNIBAP | sweden | OMXSTO | 14.2 | +5.19 | +5.19 | -0.00 | SEK | 2.7x | n/a | 13.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| WAS | poland | GPW | 12.95 | +4.86 | +4.86 | -0.00 | PLN | 0.8x | n/a | 12.35 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AAL | uk | LSE | 3355 | +4.81 | — | — | GBX | 2.7x | n/a | 3201.00 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | settled | none | 2026-07-30 (154d ago) | — | pending catalyst lookup |
| CALT | italy | MIL | 9.93 | +4.53 | +4.53 | -0.00 | EUR | 4.1x | n/a | 9.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| S92 | germany | XETR | 54.15 | -4.16 | -4.16 | +0.00 | EUR | 2.2x | n/a | 56.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-12 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| BYG | uk | LSE | 900.5 | -3.02 | -3.02 | +0.00 | GBX | 2.7x | n/a | 928.50 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | settled | none | 2026-11-16 (45d ago) | — | no catalyst lookup (outside the per-run budget) |
| DRW8 | germany | XETR | 91.8 | +2.91 | +2.91 | +0.00 | EUR | 2.7x | n/a | 89.20 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-29 (63d ago) | N | Dräger receives Frost & Sullivan's 2026 product-leadership recognition for integrated ventilation monitoring (2026-12-30) |
| IQMX | finland | OMXHEX | 12.09 | +2.89 | +2.89 | +0.00 | EUR | 0.5x | n/a | 11.75 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-05 (56d ago) | — | no catalyst lookup (outside the per-run budget) |
| SNT | poland | GPW | 346.2 | -2.75 | -2.75 | -0.00 | PLN | 2.1x | n/a | 356.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-18 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENA | poland | GPW | 21.46 | -2.72 | -2.72 | +0.00 | PLN | 1.2x | n/a | 22.06 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-03 (58d ago) | — | no catalyst lookup (outside the per-run budget) |
| JSW | poland | GPW | 27.39 | -2.70 | -2.70 | +0.00 | PLN | 1.5x | n/a | 28.15 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-19 (42d ago) | — | pending catalyst lookup |
| AG1 | germany | XETR | 15.86 | -2.52 | -2.52 | +0.00 | EUR | 1.4x | n/a | 16.27 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-04 (57d ago) | N | no fresh catalyst found |

## US gap path

- Read at 2026-12-31 12:17 ET from 5-minute bars (Yahoo chart API). The US cash session is
  OPEN at 12:15 ET, so this is a PATH - measured points along the session - and
  never a close. The 16:00 bell has NOT been read: the 'Now %' column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the
  path must be recomputed at the bell before it is read as the settled outcome.
- 73 of 73 US names from the 08:00 ET scan are measured here,
  in the scan's own order. 'Pre-mkt % @08:00' is the move the MORNING BOARD
  published, not a live scanner print taken at read time, so this table and the
  morning board reconcile.
- Of the 53 names that opened with a REAL gap (open move at or beyond
  the 2% noise band), 11 have given back more than 25% of it, 8
  more than half, and 4 reversed outright. Median give-back 0.0%, max
  100.0%.
- Across all 73 measured names the count is 17 - the extra
  6 opened inside the noise band, where the give-back cell is the
  helper's arithmetic and not a fade. Those names are marked 'no gap at the open'.
- 12 names had more than a quarter of the PRE-MARKET move already gone at
  the open ('Gone before the bell'): that is what the morning board's gap lost
  BEFORE the session started.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Gone before the bell % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TGB | +18.83 | +18.48 | +24.01 | +24.27 | +25.30 | 0.0 | 1.9 | held | — |
| IE | +15.72 | +15.53 | +17.42 | +18.75 | +19.03 | 0.0 | 1.2 | held | — |
| JLHL | +15.06 | +14.17 | +22.46 | +44.19 | +46.18 | 0.0 | 5.9 | held | — |
| FCX | +11.73 | +11.53 | +12.95 | +12.69 | +12.97 | 0.0 | 1.7 | held | — |
| HBM | +10.90 | +10.34 | +11.26 | +12.78 | +12.94 | 0.0 | 5.1 | held | — |
| CYPH | +9.47 | +8.52 | +3.11 | +0.60 | -0.85 | 100.0 | 10.0 | reverse | fading in progress; reversed |
| ERO | +7.49 | +7.12 | +5.51 | +5.77 | +5.93 | 16.7 | 4.9 | held | — |
| SCCO | +6.99 | +6.02 | +5.47 | +5.51 | +5.63 | 6.5 | 13.9 | held | — |
| PURR | +6.80 | +6.01 | +5.88 | +3.91 | +3.40 | 43.4 | 11.6 | held | fading in progress |
| GSBD | -6.71 | -6.03 | -5.62 | -5.14 | -5.21 | 13.6 | 10.1 | held | — |
| MSTR | +6.14 | +6.12 | +7.31 | +3.17 | +2.68 | 56.2 | 0.3 | faded | fading in progress |
| XXI | +6.10 | +6.59 | +8.29 | +9.63 | +9.51 | 0.0 | 0.0 | held | — |
| ASST | +5.73 | +5.23 | +5.48 | +1.39 | +0.93 | 82.2 | 8.7 | faded | fading in progress |
| TECK | +5.40 | +5.48 | +4.84 | +4.82 | +4.61 | 15.9 | 0.0 | held | — |
| BMNR | +5.18 | +5.26 | +4.82 | +0.40 | +0.00 | 100.0 | 0.0 | faded | fading in progress |
| ZJYL | -5.13 | +4.23 | — | — | -4.62 | 100.0 | 100.0 | reverse | fading in progress; reversed |
| HYMC | +5.03 | +4.90 | +6.65 | +5.67 | +5.47 | 0.0 | 2.6 | held | — |
| SES | -5.00 | -4.84 | -11.33 | -15.16 | -14.85 | 0.0 | 3.2 | held | — |
| IIPR | -4.77 | -4.81 | -6.46 | -7.11 | -7.43 | 0.0 | 0.0 | held | — |
| NLY | -4.67 | -4.78 | -3.88 | -4.45 | -4.56 | 4.6 | 0.0 | held | — |
| CHRN | +4.59 | -0.99 | -2.14 | -3.46 | -2.88 | 0.0 | 100.0 | no_move | no gap at the open |
| EOG | +4.53 | +1.27 | +0.26 | +0.03 | -0.10 | 100.0 | 72.0 | no_move | no gap at the open |
| BXSL | -4.24 | -4.06 | -4.38 | -4.72 | -4.79 | 0.0 | 4.2 | held | — |
| OTF | -4.22 | -4.57 | -4.57 | -4.33 | -4.39 | 3.9 | 0.0 | held | — |
| HL | +4.08 | +3.81 | +3.58 | +3.72 | +3.46 | 9.2 | 6.6 | held | — |
| OBDC | -3.92 | -3.54 | -3.35 | -3.35 | -3.39 | 4.2 | 9.7 | held | — |
| EXK | +3.92 | +3.41 | +4.05 | +3.67 | +3.54 | 0.0 | 13.0 | held | — |
| BXMT | -3.85 | -3.56 | -4.60 | -4.36 | -4.50 | 0.0 | 7.5 | held | — |
| STWD | -3.81 | -3.63 | -3.76 | -4.03 | -4.17 | 0.0 | 4.7 | held | — |
| COIN | +3.71 | +3.43 | +3.99 | +1.53 | +0.94 | 72.6 | 7.5 | faded | fading in progress |
| CDE | +3.66 | +3.66 | +4.37 | +4.46 | +4.28 | 0.0 | 0.0 | held | — |
| ULCC | -3.58 | -3.70 | -7.63 | -10.46 | -10.35 | 0.0 | 0.0 | held | — |
| MSDL | -3.45 | -4.07 | -4.74 | -4.62 | -4.42 | 0.0 | 0.0 | held | — |
| PAAS | +3.32 | +2.89 | +4.12 | +3.76 | +3.54 | 0.0 | 13.0 | held | — |
| ARE | -3.31 | -2.61 | -3.01 | -3.73 | -4.42 | 0.0 | 21.1 | held | — |
| UAL | -3.31 | -3.20 | -3.94 | -4.53 | -4.78 | 0.0 | 3.3 | held | — |
| RITM | -3.31 | -3.54 | -3.36 | -3.07 | -3.42 | 3.4 | 0.0 | held | — |
| AG | +3.19 | +3.10 | +3.56 | +3.19 | +2.98 | 3.9 | 2.8 | held | — |
| RBRK | +3.18 | +2.96 | +3.26 | -0.22 | -0.20 | 100.0 | 6.9 | reverse | fading in progress; reversed |
| SVM | +3.10 | +2.94 | +4.18 | +3.87 | +3.79 | 0.0 | 5.2 | held | — |
| ALK | -3.08 | -3.13 | -4.79 | -5.74 | -6.02 | 0.0 | 0.0 | held | — |
| LBRT | +2.95 | +2.60 | -2.53 | -5.51 | -5.02 | 100.0 | 11.9 | reverse | fading in progress; reversed |
| CGAU | +2.73 | +2.84 | +3.66 | +3.98 | +3.60 | 0.0 | 0.0 | held | — |
| FSM | +2.67 | +1.53 | +3.50 | +2.48 | +2.42 | 0.0 | 42.7 | no_move | no gap at the open |
| ELE | +2.64 | +1.82 | +2.91 | +2.06 | +1.89 | 0.0 | 31.1 | no_move | no gap at the open |
| NEXA | +2.63 | +2.93 | +3.74 | +3.34 | +3.34 | 0.0 | 0.0 | held | — |
| NCLH | -2.45 | -2.11 | -4.12 | -5.59 | -5.76 | 0.0 | 13.9 | held | — |
| CCL | -2.45 | -1.92 | -3.24 | -4.73 | -4.91 | 0.0 | 21.6 | no_move | no gap at the open |
| AEM | +2.43 | +2.38 | +1.62 | +1.34 | +1.32 | 44.5 | 2.1 | held | fading in progress |
| AAL | -2.43 | -2.43 | -3.67 | -4.04 | -4.08 | 0.0 | 0.0 | held | — |
| NEM | +2.37 | +2.19 | +2.05 | +1.60 | +1.50 | 31.5 | 7.6 | held | fading in progress |
| WOLF | -2.36 | -2.72 | -4.25 | -5.70 | -6.46 | 0.0 | 0.0 | held | — |
| CBRS | -2.35 | -2.43 | -3.20 | -3.66 | -4.04 | 0.0 | 0.0 | held | — |
| DAL | -2.33 | -2.21 | -2.91 | -3.53 | -3.65 | 0.0 | 5.2 | held | — |
| PSX | +2.21 | +1.10 | +0.71 | +0.15 | -0.02 | 100.0 | 50.2 | no_move | no gap at the open |
| AXTI | -2.14 | -2.48 | -3.78 | -4.27 | -4.74 | 0.0 | 0.0 | held | — |
| AVEX | -2.09 | -0.84 | -3.21 | -4.35 | -4.38 | 0.0 | 59.8 | no_move | no gap at the open |
| LUV | -2.08 | -2.70 | -2.83 | -3.82 | -3.88 | 0.0 | 0.0 | held | — |
| TNGX | +1.94 | -0.25 | -3.80 | -1.20 | -1.01 | 0.0 | 100.0 | no_move | no gap at the open |
| AGLT | +1.88 | +0.90 | +4.96 | +1.39 | +1.65 | 0.0 | 52.1 | no_move | no gap at the open |
| ANDE | +1.86 | +2.12 | +4.83 | +5.07 | +4.92 | 0.0 | 0.0 | held | — |
| MU | -1.78 | -1.81 | -0.39 | -2.24 | -2.48 | 0.0 | 0.0 | no_move | no gap at the open |
| BLSH | +1.78 | +1.78 | +4.94 | +4.48 | +4.37 | 0.0 | 0.0 | no_move | no gap at the open |
| CNQ | +1.77 | +1.66 | +1.29 | +1.12 | +1.00 | 39.8 | 6.2 | no_move | no gap at the open |
| QXO | -1.76 | -0.20 | -2.64 | -2.84 | -3.08 | 0.0 | 88.6 | no_move | no gap at the open |
| FBK | -1.71 | -2.19 | -4.34 | -4.75 | -4.25 | 0.0 | 0.0 | held | — |
| SU | +1.71 | +1.05 | +0.91 | +0.66 | +0.54 | 48.6 | 38.6 | no_move | no gap at the open |
| RGTI | -1.62 | -1.86 | -3.39 | -5.92 | -6.06 | 0.0 | 0.0 | no_move | no gap at the open |
| MPC | +1.59 | +1.56 | +1.49 | +0.97 | +0.77 | 50.6 | 1.9 | no_move | no gap at the open |
| QBTS | -1.59 | -1.89 | -3.06 | -4.82 | -5.11 | 0.0 | 0.0 | no_move | no gap at the open |
| RCL | -1.56 | -1.74 | -2.04 | -3.53 | -3.66 | 0.0 | 0.0 | no_move | no gap at the open |
| FLY | -1.56 | -1.08 | -2.64 | -2.69 | -2.53 | 0.0 | 30.8 | no_move | no gap at the open |
| COP | +1.56 | +1.25 | +0.24 | +0.35 | +0.07 | 94.4 | 19.9 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-27.1
- eu_venue_duplicates_dropped: 0 (rows that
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
- scan_to_settle: 20 rows compared with the 08:00 ET scan, median drift 0.00pp, max 0.00pp, 0 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=21 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 21. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 7 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| finland | 1 | 0 | 56d | 0 | 0 |
| germany | 3 | 0 | 57d | 0 | 0 |
| italy | 1 | 1 | n/a | 0 | 0 |
| norway | 4 | 0 | 126d | 0 | 0 |
| poland | 4 | 1 | 43d | 0 | 0 |
| sweden | 4 | 1 | 69d | 0 | 0 |
| uk | 4 | 1 | 140d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 22 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 1 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - TPE-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (TPE-C.WA) - a PERMANENT mapping gap, not a source outage

- venue_closures: 17 of the 21 published rows come from venues that were CLOSED on
  2026-12-31 (sweden, norway, poland, germany, italy, finland - their last
  session was 2026-12-30), so their `Session asof` reads 2026-12-30 and their
  settled move is THAT session's own move. Only the 4 uk rows traded today
  (session 2026-12-31). Derived from Yahoo daily bars by the same two-liquid-names
  rule the checker's venue calendar uses: a date counts as a closure only if BOTH
  names missed it; the LSE, Euronext Paris, Athens, Amsterdam, Brussels, Madrid and
  Lisbon all carry a 2026-12-31 bar, which proves the data path was live.
  CONSEQUENCE FOR THE DRIFT MEASUREMENT: a row whose venue had no session between
  the morning read and this fire CANNOT drift, so the scan_to_settle figure below
  is not a like-for-like test of the 08:00 ET snapshot on those rows.
## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-31 eu_rows=21 scan_matched=20 scan_to_settle_median_pp=0.0028089887640478928 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=1`
