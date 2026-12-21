# Earnings reaction scanner — 2026-12-21 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-21 12:16:31 Mon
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
- morning_artifact: earnings/2026-12-21-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 21 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.18pp and a maximum of
  5.23pp; 12 of 21 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: BONEX (-12.63%, sweden).
- US gap path: 38 of 64 US names opened with a real gap; 20 have given back more than 25% of it, 14 more than half and 5 reversed outright (median give-back +26.67%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BONEX | sweden | OMXSTO | 283.6 | -12.63 | -13.74 | +1.11 | SEK | 5.4x | n/a | 324.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-10-22 (60d ago) | N | FDA notification - the CERAMENT V De Novo request cannot be positively concluded and needs supplemental data (2026-12-20); the company withdrew information it published on 2026-12-21 |
| ENO | spain | BME | 28.75 | -12.61 | -13.07 | +0.46 | EUR | 7.5x | n/a | 32.90 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-07-27 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| XPLRA | norway | OSL | 26.35 | -9.45 | -5.67 | -3.78 | NOK | 3.2x | n/a | 29.10 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-12 (39d ago) | N | no fresh catalyst found - no company release in the window; nearest item is the CEO's subscription-target interview (2026-12-18) |
| LOG | spain | BME | 36.1 | -9.21 | -9.46 | +0.25 | EUR | 5.5x | n/a | 39.76 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-04-30 (235d ago) | — | no catalyst lookup (outside the per-run budget) |
| BGEO | uk | LSE | 13850 | +8.63 | +6.20 | +2.43 | GBX | 4.2x | n/a | 12750.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-04 (47d ago) | N | Lion Finance Group agrees to acquire up to 90% of Latvia's Citadele Bank for about EUR 580m (2026-12-21) |
| SZG | germany | XETR | 48.96 | +8.13 | +9.72 | -1.59 | EUR | 3.6x | n/a | 45.28 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-12 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| HNSA | sweden | OMXSTO | 30.2 | -8.09 | -9.68 | +1.59 | SEK | 1.8x | n/a | 32.86 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-11 (40d ago) | N | FDA Complete Response Letter for the imlifidase BLA (2026-12-18); SEB and Wedbush cut target prices on 2026-12-21 |
| MVC | spain | BME | 10 | -7.75 | -7.38 | -0.37 | EUR | 6.4x | n/a | 10.84 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-07-22 (152d ago) | — | pending catalyst lookup |
| ELTEL | sweden | OMXSTO | 16.7 | +7.74 | — | — | SEK | 3.9x | n/a | 15.50 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-10-29 (53d ago) | — | pending catalyst lookup |
| SF | sweden | OMXSTO | 6.365 | -7.69 | — | — | SEK | 3.1x | n/a | 6.89 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-10-23 (59d ago) | — | pending catalyst lookup |
| SER | uk | LSE | 197.7 | -7.44 | -12.67 | +5.23 | GBX | 3.3x | n/a | 213.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-08-06 (137d ago) | — | no catalyst lookup (outside the per-run budget) |
| OPTIMA | greece | ATHEX | 14.32 | -7.01 | -6.49 | -0.52 | EUR | 2.5x | n/a | 15.40 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-11 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENG | spain | BME | 17.66 | -7.00 | -7.21 | +0.21 | EUR | 6.3x | n/a | 18.99 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-10-19 (63d ago) | — | pending catalyst lookup |
| MTX | germany | XETR | 323.1 | +6.95 | +6.79 | +0.16 | EUR | 2.9x | n/a | 302.10 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2023-07-26 (1244d ago) | N | MTU confirms bid interest in Melrose Industries; Advent and Bain propose up to 705.4p a share, about GBP 8.8bn (2026-12-18) |
| AKTR | greece | ATHEX | 7.54 | +6.95 | +5.53 | +1.42 | EUR | 3.0x | n/a | 7.05 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KWS | germany | XETR | 56.4 | -6.93 | -11.55 | +4.62 | EUR | 5.8x | 0.3x revenue | 60.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-11 (40d ago) | Y | cuts its 2026/27 organic sales growth forecast from 3-5 to 2-4 (percent) after Russia suspended sugarbeet seed import quotas, with a low double-digit million EUR Ebitda hit (ad-hoc, 2026-12-21) |
| CGEO | uk | LSE | 5020 | +6.58 | — | — | GBX | 3.8x | n/a | 4710.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 18.05 | +6.49 | +5.31 | +1.18 | NOK | 2.2x | n/a | 16.95 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-26 (25d ago) | — | pending catalyst lookup |
| GIL | germany | XETR | 21.7 | -6.47 | — | — | EUR | 1.4x | n/a | 23.20 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| WAS | poland | GPW | 12.65 | -6.30 | — | — | PLN | 1.0x | n/a | 13.50 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MLG | poland | GPW | 88 | +6.02 | +6.02 | +0.00 | PLN | 3.7x | n/a | 83.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-13 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| SSIC | uk | LSE | 71 | +5.97 | +7.46 | -1.49 | GBX | 2.8x | n/a | 67.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 116 | +5.84 | +4.11 | +1.73 | PLN | 1.7x | n/a | 109.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-27 (24d ago) | — | no catalyst lookup (outside the per-run budget) |
| OPM | france | EURONEXT | 10.12 | +5.69 | +4.39 | +1.30 | EUR | 3.9x | n/a | 9.57 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-07-22 (152d ago) | — | no catalyst lookup (outside the per-run budget) |
| MMK | austria | VIE | 69.7 | +5.61 | — | — | EUR | 3.4x | n/a | 66.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-08-20 (123d ago) | — | no catalyst lookup (outside the per-run budget) |
| FRVIA | france | EURONEXT | 8.324 | +5.23 | +5.44 | -0.21 | EUR | 2.2x | n/a | 7.91 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-07-31 (143d ago) | — | no catalyst lookup (outside the per-run budget) |
| JSW | poland | GPW | 27.3 | +5.16 | — | — | PLN | 2.4x | n/a | 25.96 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-19 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| CAI | austria | VIE | 18.28 | -4.79 | — | — | EUR | 2.8x | n/a | 19.20 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-25 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMBT | belgium | EURONEXT | 18.84 | +4.78 | — | — | EUR | 2.4x | n/a | 17.98 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2026-11-24 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| LDO | italy | MIL | 59.62 | +4.71 | +4.13 | +0.58 | EUR | 2.9x | n/a | 56.94 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | settled | none | 2025-07-30 (509d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-21 12:16:45 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 64 of 64 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published. Both columns are measured against the SAME base -
  the prior session’s close - so the difference between them is what was already
  gone BEFORE the bell.
- Of the 38 names that opened with a real gap (open move at or beyond
  the 2% noise band), 20 have given back more than
  25% of it, 14 more than half and 5
  reversed outright. Median give-back +26.67%, max +100.00%.
- 26 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper’s arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| ZJYL | -33.50 | -31.62 | -24.87 | -24.26 | -25.38 | +19.73 | held | — |
| CARS | +30.71 | +32.35 | +32.70 | +32.54 | +32.39 | +0.00 | held | — |
| VKTX | -17.64 | -16.19 | -19.66 | -26.60 | -25.63 | +0.00 | held | — |
| KNOP | +16.50 | +17.10 | +17.70 | +18.59 | +18.30 | +0.00 | held | — |
| XE | +16.07 | +11.15 | +7.99 | +6.36 | +5.68 | +49.06 | held | fading in progress |
| VRXA | +12.68 | +6.69 | -20.77 | -23.59 | -22.54 | +100.00 | reverse | fading in progress; reversed |
| MLYS | +9.18 | +13.53 | +4.24 | +5.54 | +5.10 | +62.31 | faded | fading in progress |
| TWST | +9.16 | +6.65 | +3.90 | +6.35 | +6.06 | +8.87 | held | — |
| LIS | +8.48 | +11.59 | +1.68 | -23.96 | -17.03 | +100.00 | reverse | fading in progress; reversed |
| RCAT | +8.35 | +9.56 | +7.37 | +3.39 | +2.19 | +77.09 | faded | fading in progress |
| DNA | +7.98 | +5.78 | +7.70 | +7.63 | +7.29 | +0.00 | held | — |
| ONDS | +7.31 | +10.47 | +10.04 | +9.62 | +8.44 | +19.39 | held | — |
| AGLT | +7.26 | +6.71 | +6.23 | +10.68 | +10.01 | +0.00 | held | — |
| ADAM | -5.49 | -7.11 | -6.20 | -4.57 | -5.18 | +27.14 | held | fading in progress |
| UUUU | +5.25 | +5.25 | +5.08 | +0.93 | +0.59 | +88.76 | faded | fading in progress |
| COCO | -4.73 | -3.23 | -7.96 | -10.70 | -11.32 | +0.00 | held | — |
| U | +4.37 | +3.12 | +1.47 | +9.43 | +9.57 | +0.00 | held | — |
| IMC | +3.90 | -9.98 | -18.60 | — | -12.43 | +0.00 | held | — |
| ORCL | +3.60 | +3.36 | +1.44 | +1.04 | +0.68 | +79.76 | faded | fading in progress |
| SUN | +3.60 | +1.68 | +2.30 | +3.16 | +3.34 | +0.00 | no_move | no gap at the open |
| SDGR | +3.56 | +1.80 | +4.18 | +8.43 | +11.05 | +0.00 | no_move | no gap at the open |
| GOOG | +3.51 | +4.17 | +3.84 | +2.57 | +2.52 | +39.57 | held | fading in progress |
| GOOGL | +3.51 | +4.24 | +3.86 | +2.73 | +2.62 | +38.21 | held | fading in progress |
| IOND | +3.41 | +4.03 | +1.02 | +1.00 | +0.66 | +83.62 | faded | fading in progress |
| GENB | +3.30 | +1.93 | +0.24 | +1.21 | +1.29 | +33.16 | no_move | no gap at the open |
| NSIT | +3.24 | +1.52 | -0.08 | -0.89 | -0.53 | +100.00 | no_move | no gap at the open |
| RDWR | +3.09 | +0.63 | -0.99 | +0.86 | -0.15 | +100.00 | no_move | no gap at the open |
| GOOGN | +3.05 | +2.63 | +2.55 | +1.71 | +1.69 | +35.74 | held | fading in progress |
| OKTA | +3.04 | +1.67 | +0.02 | -0.69 | -0.84 | +100.00 | no_move | no gap at the open |
| WGS | +3.00 | +3.00 | +7.37 | +6.07 | +6.18 | +0.00 | held | — |
| RBRK | +2.80 | +2.10 | +2.80 | +5.94 | +4.35 | +0.00 | held | — |
| RPD | +2.69 | +2.51 | +0.69 | +1.01 | +0.15 | +94.02 | faded | fading in progress |
| QLYS | +2.61 | +1.97 | -2.25 | -3.79 | -4.56 | +100.00 | no_move | no gap at the open |
| S | +2.52 | +1.35 | -1.28 | -0.69 | -0.62 | +100.00 | no_move | no gap at the open |
| ADRX | +2.51 | +0.31 | -0.22 | +0.00 | -2.38 | +100.00 | no_move | no gap at the open |
| CNXC | -2.47 | +0.14 | -1.29 | -0.87 | -0.89 | +100.00 | no_move | no gap at the open |
| OKLO | +2.47 | +4.25 | +4.36 | +2.42 | +1.87 | +56.00 | faded | fading in progress |
| NOW | +2.39 | +2.45 | -0.85 | -0.12 | -0.26 | +100.00 | reverse | fading in progress; reversed |
| SLS | +2.37 | +0.28 | -1.02 | -0.19 | -1.16 | +100.00 | no_move | no gap at the open |
| MARA | -2.35 | -2.18 | -6.25 | -5.16 | -5.95 | +0.00 | held | — |
| TENB | +2.31 | +1.63 | -2.57 | -2.46 | -3.53 | +100.00 | no_move | no gap at the open |
| CRWD | +2.30 | +0.76 | -1.28 | -0.45 | -0.47 | +100.00 | no_move | no gap at the open |
| ANT | -2.24 | -2.86 | -9.39 | -7.68 | -7.79 | +0.00 | held | — |
| RCUS | +2.18 | -0.62 | -0.31 | +0.25 | -0.28 | +54.84 | no_move | no gap at the open |
| CRWV | +2.14 | +3.22 | -2.36 | -1.69 | -2.11 | +100.00 | reverse | fading in progress; reversed |
| SAIL | +2.12 | +1.61 | +3.58 | +4.20 | +4.02 | +0.00 | no_move | no gap at the open |
| LEU | +2.05 | +3.21 | +1.87 | +0.97 | +0.63 | +80.37 | faded | fading in progress |
| VIR | +2.04 | +0.91 | -1.29 | +1.13 | +0.21 | +76.92 | no_move | no gap at the open |
| FIVN | +2.00 | +0.95 | -0.30 | +2.27 | +2.68 | +0.00 | no_move | no gap at the open |
| GOOGM | +1.96 | +2.73 | +2.85 | +2.19 | +2.24 | +17.95 | held | — |
| PANW | +1.95 | +2.16 | -0.53 | -0.19 | -0.40 | +100.00 | reverse | fading in progress; reversed |
| META | +1.92 | +1.77 | +2.85 | +2.29 | +2.10 | +0.00 | no_move | no gap at the open |
| APLD | +1.87 | +1.87 | -4.07 | -5.22 | -6.40 | +100.00 | no_move | no gap at the open |
| FTNT | +1.87 | +1.41 | +0.79 | +2.20 | +1.65 | +0.00 | no_move | no gap at the open |
| BBWI | +1.86 | -1.00 | -4.59 | -5.69 | -5.63 | +0.00 | no_move | no gap at the open |
| ATEN | +1.79 | +2.29 | +0.50 | +2.33 | +1.69 | +26.20 | held | fading in progress |
| LIFE | +1.75 | +1.98 | +0.02 | -1.24 | -0.96 | +100.00 | no_move | no gap at the open |
| TSLA | +1.75 | +2.08 | +0.20 | +0.10 | +0.02 | +99.04 | faded | fading in progress |
| BNY | +1.70 | +0.30 | -0.26 | -0.40 | -0.57 | +100.00 | no_move | no gap at the open |
| YOU | +1.69 | +2.70 | +1.02 | +2.92 | +2.99 | +0.00 | held | — |
| TTE | +1.69 | +1.78 | +2.14 | +2.19 | +1.89 | +0.00 | no_move | no gap at the open |
| MP | +1.68 | +1.65 | +3.42 | +3.10 | +2.81 | +0.00 | no_move | no gap at the open |
| HAWK | +1.67 | +2.65 | +6.42 | +6.96 | +6.96 | +0.00 | held | — |
| NTLA | +1.65 | +0.31 | +0.93 | +1.86 | +1.19 | +0.00 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 17 (rows that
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
- scan_to_settle: 21 rows compared with the 08:00 ET scan, median drift 1.18pp, max 5.23pp, 12 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=0 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 2 | 0 | 123d | 0 | 1 |
| belgium | 1 | 0 | 27d | 0 | 1 |
| france | 2 | 0 | 152d | 0 | 0 |
| germany | 4 | 1 | 40d | 0 | 0 |
| greece | 2 | 1 | 40d | 0 | 0 |
| italy | 1 | 0 | 509d | 0 | 0 |
| norway | 2 | 0 | 39d | 0 | 1 |
| poland | 4 | 1 | 32d | 0 | 1 |
| spain | 4 | 0 | 152d | 0 | 0 |
| sweden | 4 | 0 | 59d | 0 | 0 |
| uk | 4 | 2 | 137d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 30 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- us_gap_path: 64 of 64 US names measured from Yahoo 5-minute bars, read 2026-12-21 12:16:45 ET (0 failed); the 16:00 bell is NOT read - the path is a mid-session snapshot, not a close
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2026-12-21: the earnings calendar did not answer

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-21 eu_rows=30 scan_matched=21 scan_to_settle_median_pp=1.1796755162241972 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=1`
