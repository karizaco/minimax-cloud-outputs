# Earnings reaction scanner — 2026-12-14 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-14 12:16:17 Mon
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
- morning_artifact: earnings/2026-12-14-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 21 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.04pp and a maximum of
  10.87pp; 11 of 21 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: IQMX (+30.56%, finland).
- 25 US names opened with a real gap; 10 have given back more than 25% of it, 5 more than half and 2 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IQMX | finland | OMXHEX | 10.21 | +30.56 | +19.69 | +10.87 | EUR | 4.3x | n/a | 7.82 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-05 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| A3M | spain | BME | 5.27 | -16.75 | -15.32 | -1.43 | EUR | 9.2x | n/a | 6.33 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2025-07-23 (509d ago) | N | Cash dividend of EUR 0.83 per share on 2026 results goes ex today (ex-date 2026-12-14, payment 2026-12-16, approved at the extraordinary general meeting of 2026-11-18) - the fall is the ex-dividend adjustment on the EUR 6.33 close |
| BTS_B | sweden | OMXSTO | 322.5 | +14.77 | +13.52 | +1.25 | SEK | 7.4x | n/a | 281.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-06 (38d ago) | Y | Press release (2026-12-14): BTS Group expects AI enablement and implementation revenue above USD 23m in Q1 2027 after a significant increase in order intake |
| ARG | france | EURONEXT | 60.6 | -14.65 | -14.08 | -0.57 | EUR | 10.3x | n/a | 71.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-07-20 (147d ago) | N | Exceptional EUR 11.00 per share distribution goes ex today (ex-date 2026-12-14, payment 2026-12-16) in the WDP cross-border merger announced 2026-12-04 - the fall is the ex-distribution adjustment on the EUR 71.00 close, not a change in the business |
| PUM | germany | XETR | 19.63 | -14.50 | -12.76 | -1.74 | EUR | 5.8x | n/a | 22.96 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-30 (45d ago) | Y | Profit warning (2026-12-14): the 2026 operating loss will exceed the prior guidance range of -EUR 80m to -EUR 130m after an approx. EUR 30m receivables impairment tied to payment problems at a North American licensing partner |
| YSN | germany | XETR | 288 | +11.84 | +10.68 | +1.16 | EUR | 3.6x | n/a | 257.50 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-08-13 (123d ago) | — | no catalyst lookup (outside the per-run budget) |
| PXM | poland | GPW | 7.37 | +9.67 | +8.04 | +1.63 | PLN | 4.1x | n/a | 6.72 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-23 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENS | switzerland | SIX | 86.1 | +8.99 | +5.95 | +3.04 | CHF | 3.3x | n/a | 79.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-08-19 (117d ago) | — | no catalyst lookup (outside the per-run budget) |
| OPL | poland | GPW | 18.47 | +8.11 | +5.24 | +2.87 | PLN | 5.3x | n/a | 17.09 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-26 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| LBW | poland | GPW | 9.9 | +7.73 | — | — | PLN | 4.0x | n/a | 9.19 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-30 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| SAGA | uk | LSE | 922 | -7.15 | — | — | GBX | 3.2x | n/a | 993.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-09-30 (75d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 24.1 | -6.95 | -6.95 | +0.00 | EUR | 2.0x | n/a | 25.90 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GPP | poland | GPW | 58.5 | +6.95 | +6.95 | -0.00 | PLN | 3.7x | n/a | 54.70 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-17 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| CENER | belgium | EURONEXT | 19.23 | -6.83 | -6.49 | -0.34 | EUR | 3.0x | n/a | 20.64 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-08-04 (132d ago) | — | no catalyst lookup (outside the per-run budget) |
| IWS | norway | OSL | 67.6 | +6.62 | +6.31 | +0.31 | NOK | 3.4x | n/a | 63.40 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-20 (24d ago) | N | Charter backlog build-up continues: 435 new charter days secured, backlog +EUR 22m (+18%) and 98% commercial utilisation expected for 2026 (release 2026-12-03); SEB lifted its target to NOK 77 and reiterated Buy (2026-12-08) |
| AKTR | greece | ATHEX | 7.53 | -6.46 | -5.71 | -0.75 | EUR | 3.1x | n/a | 8.05 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HEM | sweden | OMXSTO | 50.4 | +6.15 | +9.52 | -3.37 | SEK | 1.5x | n/a | 47.48 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-12-14 (0d ago) | Y | Hemnet Group AB reports unaudited sales results for the month and year to date ended November 2026 (reported 2026-12-14): net sales SEK 90.3m vs SEK 121.6m (-26% y/y), revenue per paid listing +11% to SEK 9,227 |
| BYGGP | sweden | OMXSTO | 41.7 | +6.11 | — | — | SEK | 4.2x | n/a | 39.30 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2022-02-24 (1754d ago) | N | no fresh catalyst found (latest company release 2026-11-26: SEK 140m veterinary-centre order in Linkoping) |
| DYVOX | sweden | OMXSTO | 81.5 | +6.05 | +7.09 | -1.04 | SEK | 3.7x | n/a | 76.85 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-21 (54d ago) | N | no fresh catalyst found (latest company release 2026-11-24: Allbright diversity award; no company news in the window) |
| GEKTERNA | greece | ATHEX | 41.2 | -5.76 | — | — | EUR | 2.9x | n/a | 43.72 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-09-15 (90d ago) | — | no catalyst lookup (outside the per-run budget) |
| PHM | spain | BME | 51.5 | -5.68 | -5.31 | -0.37 | EUR | 2.7x | n/a | 54.60 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-29 (46d ago) | N | no fresh catalyst found (CNMV filings in the window show only the monthly buyback notification of 2026-12-01 and a Zepzelca regulatory update; no dated headline explains the fall) |
| GXI | germany | XETR | 35.98 | +5.64 | +6.69 | -1.05 | EUR | 2.1x | n/a | 34.06 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-30 (45d ago) | N | Portfolio reset: about EUR 1.4bn of net inflow from the plastics and Centor disposals, a new CEO from 2027-01-01 and the SDAX return on 2026-12-21 (STOXX decision 2026-12-03, DZ Bank note 2026-12-08) |
| APR | norway | OSL | 41.5 | +5.60 | — | — | NOK | 1.6x | n/a | 39.30 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-29 (46d ago) | — | pending catalyst lookup |
| GMAB | denmark | OMXCOP | 3676 | -5.57 | — | — | DKK | 2.4x | n/a | 3893.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-05 (39d ago) | — | pending catalyst lookup |
| VGP | belgium | EURONEXT | 61.1 | -5.56 | — | — | EUR | 4.3x | n/a | 64.70 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | US line (OTC:VGPBF) | 2026-02-19 (298d ago) | N | no fresh catalyst found (last company item is the ten-month 2026 trading update, about five weeks old; no news in the window) |
| ZEG | uk | LSE | 1980 | +5.54 | +4.58 | +0.96 | GBX | 4.2x | n/a | 1876.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-17 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| TITC | belgium | EURONEXT | 41.32 | -5.45 | -5.90 | +0.45 | EUR | 3.8x | n/a | 43.70 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-11-05 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| PLT | norway | OSL | 14.82 | +5.26 | — | — | NOK | 1.8x | n/a | 14.08 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-08-06 (130d ago) | — | pending catalyst lookup |
| EYDAP | greece | ATHEX | 11.76 | -5.16 | -6.13 | +0.97 | EUR | 2.4x | n/a | 12.40 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-09-24 (81d ago) | — | no catalyst lookup (outside the per-run budget) |
| KNIN | switzerland | SIX | 215.3 | -3.45 | — | — | CHF | 3.4x | n/a | 223.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | settled | none | 2026-10-22 (53d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-14 12:19:14 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 53 of 53 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 25 names that opened with a real gap (open move at or beyond
  the 2% noise band), 10 have given back more than
  25% of it, 5 more than half, and 2
  reversed outright. Median give-back +0.00%, max +100.00%.
- 28 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| FISN | -21.76 | -25.49 | -23.53 | -24.22 | -24.34 | +4.51 | held | — |
| KODK | +13.97 | +12.27 | +7.78 | +11.79 | +8.26 | +32.68 | held | fading in progress |
| ORKA | +13.62 | +10.62 | +23.29 | +18.39 | +18.61 | +0.00 | held | — |
| CRMD | +12.97 | +8.10 | +6.40 | +7.15 | +7.16 | +11.60 | held | — |
| PSQL | +10.81 | +20.37 | +22.14 | +24.53 | +24.32 | +0.00 | held | — |
| BHF | +9.00 | +3.48 | +7.47 | +7.01 | +6.69 | +0.00 | held | — |
| BMY | -8.12 | -7.45 | -8.65 | -7.66 | -8.55 | +0.00 | held | — |
| METC | +6.13 | +4.23 | +0.90 | +3.96 | +3.06 | +27.66 | held | fading in progress |
| TK | +5.89 | -0.30 | -2.11 | -3.63 | -3.93 | +0.00 | no_move | no gap at the open |
| PRM | +5.88 | +6.73 | +12.87 | +15.68 | +14.50 | +0.00 | held | — |
| VNDA | -5.00 | -7.39 | -7.39 | -10.14 | -10.05 | +0.00 | held | — |
| INVX | -4.96 | +1.37 | +1.80 | +2.60 | +2.29 | +0.00 | no_move | no gap at the open |
| VIR | +4.60 | +0.70 | +2.00 | -1.05 | -1.30 | +100.00 | no_move | no gap at the open |
| SVV | +4.53 | +8.11 | +6.74 | +2.74 | +2.42 | +70.16 | faded | fading in progress |
| HROW | -4.16 | -0.39 | +1.01 | -0.79 | -0.66 | +0.00 | no_move | no gap at the open |
| LNC | +3.89 | +5.44 | +8.07 | +7.04 | +6.75 | +0.00 | held | — |
| PFG | +3.84 | +0.96 | +2.72 | +1.71 | +1.23 | +0.00 | no_move | no gap at the open |
| BA | -3.83 | -3.79 | -5.48 | -4.35 | -4.73 | +0.00 | held | — |
| CTY | +3.65 | -0.46 | +5.47 | +8.62 | +10.77 | +100.00 | no_move | no gap at the open |
| ANT | -3.54 | -2.83 | +2.23 | +4.27 | +3.09 | +100.00 | reverse | fading in progress; reversed |
| AUGO | -3.27 | -3.00 | -3.65 | -4.16 | -5.01 | +0.00 | held | — |
| ARHS | +3.24 | +0.80 | -2.87 | -7.47 | -7.47 | +100.00 | no_move | no gap at the open |
| ESLT | +3.03 | +2.81 | +1.45 | +1.00 | +0.87 | +69.04 | faded | fading in progress |
| ACHC | +2.98 | +2.25 | +0.44 | +1.07 | +0.90 | +60.00 | faded | fading in progress |
| IMNM | +2.93 | +1.46 | -1.83 | -6.40 | -6.51 | +100.00 | no_move | no gap at the open |
| COHR | +2.90 | +2.09 | +6.16 | +1.79 | +1.10 | +47.37 | held | fading in progress |
| LSCC | +2.73 | +0.94 | +5.47 | +8.27 | +7.65 | +0.00 | no_move | no gap at the open |
| GE | -2.68 | -1.79 | -1.99 | -1.93 | -2.34 | +0.00 | no_move | no gap at the open |
| XPRO | +2.65 | +0.09 | -5.40 | -8.14 | -8.59 | +100.00 | no_move | no gap at the open |
| SCCO | -2.50 | -3.18 | -3.18 | -4.42 | -4.69 | +0.00 | held | — |
| GEV | +2.49 | +2.35 | +4.74 | +3.11 | +3.03 | +0.00 | held | — |
| TGTX | +2.24 | +0.32 | -0.15 | -0.90 | -0.36 | +100.00 | no_move | no gap at the open |
| VCEL | +2.11 | +0.67 | +0.09 | -0.15 | -0.58 | +100.00 | no_move | no gap at the open |
| DOCS | +2.07 | +1.12 | -0.10 | -3.49 | -4.15 | +100.00 | no_move | no gap at the open |
| PBT | +2.06 | +2.53 | +1.63 | — | +1.45 | +42.69 | held | fading in progress |
| HBAN | +2.06 | +2.29 | +4.11 | +2.02 | +1.66 | +27.51 | held | fading in progress |
| TTAM | +2.04 | +1.55 | -0.24 | -2.48 | -2.92 | +100.00 | no_move | no gap at the open |
| AFRM | +2.01 | +1.93 | +1.11 | -2.44 | -3.22 | +100.00 | no_move | no gap at the open |
| SEI | +1.96 | -0.31 | +1.77 | -1.00 | -2.21 | +0.00 | no_move | no gap at the open |
| MRVL | +1.94 | +1.93 | +5.62 | +3.02 | +1.84 | +4.66 | no_move | no gap at the open |
| KARD | +1.94 | +1.85 | +8.30 | +11.16 | +10.15 | +0.00 | no_move | no gap at the open |
| PBF | +1.92 | +0.94 | -0.20 | -2.89 | -2.54 | +100.00 | no_move | no gap at the open |
| MGY | +1.89 | +1.09 | +1.71 | +0.85 | +1.09 | +0.00 | no_move | no gap at the open |
| IOND | -1.89 | -1.89 | -0.95 | -0.88 | -1.05 | +44.44 | no_move | no gap at the open |
| FRO | -1.88 | -2.50 | -3.76 | -5.32 | -5.45 | +0.00 | held | — |
| CNQ | +1.88 | +0.37 | +0.88 | -0.50 | -0.14 | +100.00 | no_move | no gap at the open |
| HAFN | -1.87 | -1.43 | -2.47 | -5.00 | -5.00 | +0.00 | no_move | no gap at the open |
| ORCL | +1.70 | +2.46 | +5.62 | +3.65 | +2.95 | +0.00 | held | — |
| MSI | -1.64 | +0.27 | +1.41 | +1.15 | +0.87 | +0.00 | no_move | no gap at the open |
| PTRN | +1.63 | +1.14 | +0.69 | -0.74 | -1.88 | +100.00 | no_move | no gap at the open |
| Z | +1.63 | +2.10 | +0.39 | -1.02 | -1.02 | +100.00 | reverse | fading in progress; reversed |
| NOW | +1.52 | +1.16 | +2.06 | +2.79 | +2.21 | +0.00 | no_move | no gap at the open |
| TRMD | -1.52 | -1.27 | -1.89 | -4.41 | -4.45 | +0.00 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 10 (rows that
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
- scan_to_settle: 21 rows compared with the 08:00 ET scan, median drift 1.04pp, max 10.87pp, 11 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=1 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 12 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 3 | 0 | 132d | 0 | 0 |
| denmark | 1 | 0 | 39d | 0 | 0 |
| finland | 1 | 0 | 39d | 0 | 0 |
| france | 1 | 0 | 147d | 0 | 0 |
| germany | 4 | 1 | 45d | 0 | 0 |
| greece | 3 | 1 | 90d | 0 | 0 |
| norway | 3 | 0 | 46d | 0 | 1 |
| poland | 4 | 0 | 27d | 0 | 3 |
| spain | 2 | 0 | 509d | 0 | 0 |
| sweden | 4 | 0 | 54d | 1 | 1 |
| switzerland | 2 | 0 | 117d | 0 | 0 |
| uk | 2 | 0 | 75d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- us_gap_path: 53 of 53 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-14 12:19:14 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 28 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — 8GC.SW: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (8GC.SW) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-14 eu_rows=30 scan_matched=21 scan_to_settle_median_pp=1.0392517891997324 catalyst_lookups=20 rows_dropped_stale_ref=0 degraded_sources=1`
