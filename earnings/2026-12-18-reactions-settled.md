# Earnings reaction scanner — 2026-12-18 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-18 12:16:24 Fri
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
- morning_artifact: earnings/2026-12-18-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 14 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.03pp and a maximum of
  3.98pp; 7 of 14 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: NANO (-34.66%, france).
- US gap path: 50 of 64 US names opened with a real gap; 36 have given back more than 25% of it, 32 more than half and 24 reversed outright (median give-back +97.32%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NANO | france | EURONEXT | 19.08 | -34.66 | -30.68 | -3.98 | EUR | 8.1x | n/a | 29.20 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | US line (NASDAQ:NA) | 2026-09-24 (85d ago) | — | no catalyst lookup (outside the per-run budget) |
| CLAV | sweden | OMXSTO | 7.59 | +10.64 | +7.14 | +3.50 | SEK | 2.2x | n/a | 6.86 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-12 (36d ago) | N | Feedback from ABGSC Investor Days (2026-12-18) |
| CAI | austria | VIE | 19.2 | -9.22 | -8.37 | -0.85 | EUR | 6.3x | n/a | 21.15 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-25 (23d ago) | — | no catalyst lookup (outside the per-run budget) |
| MTX | germany | XETR | 302.1 | -8.84 | — | — | EUR | 4.2x | n/a | 331.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2023-07-26 (1241d ago) | — | pending catalyst lookup |
| VU | france | EURONEXT | 166.5 | +8.47 | +6.91 | +1.56 | EUR | 3.2x | n/a | 153.50 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-09-21 (88d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLUN_A | denmark | OMXCOP | 75.9 | +7.81 | — | — | DKK | 2.3x | n/a | 70.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| INSTAL | sweden | OMXSTO | 46.36 | +7.66 | — | — | SEK | 4.7x | n/a | 43.06 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-23 (56d ago) | — | pending catalyst lookup |
| TKMS | germany | XETR | 84.1 | +7.54 | +5.37 | +2.17 | EUR | 3.0x | n/a | 78.20 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | US line (OTC:TKMSF) | 2026-12-07 (11d ago) | N | Warburg Research takes a positive view (2026-12-18) |
| DYVOX | sweden | OMXSTO | 78.75 | -6.69 | -6.40 | -0.29 | SEK | 3.4x | n/a | 84.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-21 (58d ago) | N | no fresh catalyst found for today's fall (SEB raised its target to SEK 130 from 120 and reiterated buy, 2026-12-17) |
| FAG | sweden | OMXSTO | 10.84 | -6.55 | — | — | SEK | 4.2x | n/a | 11.60 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-28 (51d ago) | — | pending catalyst lookup |
| WAS | poland | GPW | 13.5 | +6.30 | — | — | PLN | 1.1x | n/a | 12.70 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| JAREN | norway | OSL | 316.55 | -5.51 | -4.48 | -1.03 | NOK | 5.0x | n/a | 335.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-05 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| SER | uk | LSE | 213.6 | -5.49 | -5.93 | +0.44 | GBX | 2.8x | n/a | 226.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-08-06 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 23.2 | +5.45 | — | — | EUR | 1.2x | n/a | 22.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MLG | poland | GPW | 83 | -5.25 | — | — | PLN | 3.8x | n/a | 87.60 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-13 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| NWL | italy | MIL | 27.68 | +5.09 | — | — | EUR | 3.4x | n/a | 26.34 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-09 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 115.8 | -5.08 | -3.61 | -1.47 | PLN | 2.5x | n/a | 122.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-20 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| RBW | poland | GPW | 122.1 | -4.91 | -3.66 | -1.25 | PLN | 2.1x | n/a | 128.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-30 (49d ago) | — | pending catalyst lookup |
| AIXA | germany | XETR | 31.93 | +4.72 | — | — | EUR | 1.5x | n/a | 30.49 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-29 (50d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 27.95 | -4.61 | — | — | NOK | 1.0x | n/a | 29.30 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2024-05-30 (932d ago) | — | no catalyst lookup (outside the per-run budget) |
| CCC | uk | LSE | 4970 | +4.59 | — | — | GBX | 1.9x | n/a | 4752.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-09-08 (101d ago) | — | no catalyst lookup (outside the per-run budget) |
| KOMPL | norway | OSL | 6.98 | +4.49 | — | — | NOK | 1.9x | n/a | 6.68 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-22 (57d ago) | — | pending catalyst lookup |
| OVS | italy | MIL | 5.775 | +4.34 | +3.43 | +0.91 | EUR | 1.9x | n/a | 5.54 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-09-23 (86d ago) | — | no catalyst lookup (outside the per-run budget) |
| XPLRA | norway | OSL | 29.1 | +4.30 | +4.48 | -0.18 | NOK | 1.7x | n/a | 27.90 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-12 (36d ago) | N | no fresh catalyst found (latest: CEO stands firm on subscription targets, 2026-12-03) |
| FCT | italy | MIL | 13.775 | +4.16 | +3.36 | +0.80 | EUR | 1.9x | n/a | 13.22 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-07-29 (142d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFG | italy | MIL | 8.72 | +4.06 | +3.34 | +0.72 | EUR | 2.6x | n/a | 8.38 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| OPTIMA | greece | ATHEX | 15.4 | +4.05 | — | — | EUR | 1.6x | n/a | 14.80 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-11 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| EVN | austria | VIE | 27.2 | -3.89 | — | — | EUR | 3.1x | n/a | 28.30 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-12-17 (1d ago) | — | pending catalyst lookup |
| LOGN | switzerland | SIX | 84.26 | +3.87 | — | — | CHF | 2.0x | n/a | 81.12 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-10-27 (52d ago) | — | pending catalyst lookup |
| CMCX | uk | LSE | 637 | +3.75 | — | — | GBX | 1.9x | n/a | 614.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | settled | none | 2026-11-26 (22d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-18 12:16:40 ET from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read),
  and the path must be recomputed at the bell before it is read as the settled
  outcome.
- 64 of 64 US names from the 08:00 ET scan are measured here.
  The give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is
  the gap the morning board published. Both columns are measured against the
  SAME base - the prior session's close - so the difference between them is
  what was already gone BEFORE the bell.
- Of the 50 names that opened with a real gap (open move at or beyond
  the 2% noise band), 36 have given back more than
  25% of it, 32 more than half and 24
  reversed outright. Median give-back +97.32%, max +100.00%.
- 14 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's
  arithmetic, not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| PRGS | -13.31 | -12.38 | -18.40 | -18.92 | -19.87 | +0.00 | held | — |
| TROO | +12.73 | +14.00 | +13.95 | -13.71 | -19.71 | +100.00 | reverse | fading in progress; reversed |
| DGXX | +8.28 | +14.22 | +20.10 | +17.16 | +17.16 | +0.00 | held | — |
| NEXT | +7.94 | +2.47 | +6.26 | +5.82 | +6.08 | +0.00 | held | — |
| ELRY | +7.54 | +6.56 | +9.45 | +5.25 | +5.74 | +12.50 | held | — |
| GTE | +7.04 | +6.83 | +3.83 | +3.52 | +3.57 | +47.73 | held | fading in progress |
| ASST | -6.75 | -6.15 | +0.05 | +0.22 | +0.27 | +100.00 | reverse | fading in progress; reversed |
| LIS | +6.53 | +6.59 | +11.43 | +39.87 | +49.50 | +0.00 | held | — |
| MU | -5.56 | -7.21 | -9.41 | -8.28 | -7.90 | +0.00 | held | — |
| WGO | -5.52 | -7.66 | -2.24 | +1.00 | +1.83 | +100.00 | reverse | fading in progress; reversed |
| SNDK | -5.32 | -7.90 | -9.30 | -8.63 | -8.60 | +0.00 | held | — |
| MSTR | -5.27 | -5.77 | -3.38 | -1.48 | -1.83 | +68.28 | faded | fading in progress |
| BMNR | -4.88 | -4.48 | -1.76 | +0.00 | -0.21 | +95.31 | faded | fading in progress |
| CRCL | -4.73 | -4.48 | +0.33 | +1.20 | +1.27 | +100.00 | reverse | fading in progress; reversed |
| RY | -4.30 | +0.07 | +0.17 | +0.67 | +0.74 | +0.00 | no_move | no gap at the open |
| COIN | -3.59 | -3.24 | -0.76 | -0.59 | -0.60 | +81.48 | faded | fading in progress |
| DELL | -3.51 | -1.54 | -0.66 | +1.01 | +1.09 | +100.00 | no_move | no gap at the open |
| AAOI | -3.41 | -4.46 | -6.50 | -6.04 | -5.72 | +0.00 | held | — |
| IAM | +3.31 | +5.93 | +0.20 | +0.82 | +1.98 | +66.61 | faded | fading in progress |
| KMX | +3.22 | +3.93 | +7.85 | +9.13 | +8.02 | +0.00 | held | — |
| ADRX | +2.88 | -0.68 | -2.99 | -12.30 | -12.13 | +0.00 | no_move | no gap at the open |
| HOOD | -2.83 | -2.08 | -0.40 | +0.94 | +1.64 | +100.00 | reverse | fading in progress; reversed |
| INTC | -2.72 | -2.51 | -3.40 | -1.26 | -1.05 | +58.17 | faded | fading in progress |
| PANW | +2.68 | +3.20 | +5.33 | +5.82 | +5.23 | +0.00 | held | — |
| NVTS | -2.64 | -3.07 | -1.44 | +3.79 | +5.38 | +100.00 | reverse | fading in progress; reversed |
| MXL | -2.63 | -3.16 | -2.74 | -3.25 | -3.02 | +4.43 | held | — |
| ICHR | -2.59 | -2.68 | -1.92 | -1.67 | -1.46 | +45.52 | held | fading in progress |
| PENG | -2.59 | -3.00 | -3.07 | -0.37 | -0.02 | +99.33 | faded | fading in progress |
| EROC | -2.55 | -2.19 | +0.42 | +1.95 | +2.43 | +100.00 | reverse | fading in progress; reversed |
| AMKR | -2.43 | -1.97 | -3.37 | -1.55 | -1.29 | +34.52 | no_move | no gap at the open |
| VIAV | -2.41 | -1.16 | -0.66 | -1.14 | -1.30 | +0.00 | no_move | no gap at the open |
| AMBQ | -2.35 | -2.49 | -2.06 | +0.67 | +1.73 | +100.00 | reverse | fading in progress; reversed |
| IONQ | -2.33 | -2.69 | +3.78 | +7.32 | +9.83 | +100.00 | reverse | fading in progress; reversed |
| SITM | -2.31 | -1.62 | -2.26 | +0.65 | +0.92 | +100.00 | no_move | no gap at the open |
| TTMI | -2.29 | -2.48 | -1.61 | -0.61 | -0.23 | +90.73 | faded | fading in progress |
| LITE | -2.29 | -2.58 | -2.17 | -1.31 | -1.46 | +43.41 | held | fading in progress |
| FN | -2.25 | -1.68 | -1.41 | +0.13 | +0.02 | +100.00 | no_move | no gap at the open |
| CRDO | -2.24 | -3.39 | -5.90 | -4.38 | -4.13 | +0.00 | held | — |
| INFQ | -2.23 | -3.02 | +3.77 | +3.07 | +3.47 | +100.00 | reverse | fading in progress; reversed |
| STDN | +2.21 | -0.61 | -0.49 | +1.04 | +0.74 | +100.00 | no_move | no gap at the open |
| SMCI | -2.12 | -1.95 | -1.02 | +0.43 | +0.55 | +100.00 | no_move | no gap at the open |
| CRWD | +2.11 | +2.49 | +4.97 | +7.18 | +6.61 | +0.00 | held | — |
| SATA | -2.08 | -2.82 | -1.35 | +0.25 | +0.21 | +100.00 | reverse | fading in progress; reversed |
| SHAZ | -2.08 | -2.56 | +5.43 | +3.77 | +4.54 | +100.00 | reverse | fading in progress; reversed |
| CLSK | -2.07 | -2.66 | +1.67 | +2.07 | +2.96 | +100.00 | reverse | fading in progress; reversed |
| OUST | -2.07 | -2.41 | -4.09 | +0.69 | +1.24 | +100.00 | reverse | fading in progress; reversed |
| VSTS | +2.05 | -0.18 | +0.70 | +0.56 | +0.35 | +100.00 | no_move | no gap at the open |
| LEU | -2.04 | -2.17 | +1.47 | +2.60 | +3.54 | +100.00 | reverse | fading in progress; reversed |
| ABSI | -2.03 | +1.33 | -1.39 | +2.08 | +4.84 | +0.00 | no_move | no gap at the open |
| MRVL | -1.97 | -2.58 | -2.54 | -1.19 | -1.25 | +51.55 | faded | fading in progress |
| AEHR | -1.93 | -2.11 | -3.65 | +1.65 | +2.43 | +100.00 | reverse | fading in progress; reversed |
| ASTS | -1.93 | -2.85 | -0.27 | +0.19 | +0.77 | +100.00 | reverse | fading in progress; reversed |
| CBRS | -1.91 | -2.85 | -1.72 | +1.46 | +2.04 | +100.00 | reverse | fading in progress; reversed |
| COHR | -1.91 | -2.39 | -0.63 | +2.63 | +2.20 | +100.00 | reverse | fading in progress; reversed |
| FPS | -1.91 | -1.57 | +1.14 | +0.93 | +1.82 | +100.00 | no_move | no gap at the open |
| GLW | -1.90 | -1.78 | -2.17 | -0.60 | -0.54 | +69.66 | no_move | no gap at the open |
| CRWV | -1.90 | -2.28 | +3.18 | +4.71 | +5.13 | +100.00 | reverse | fading in progress; reversed |
| ACN | +1.88 | +2.35 | +2.24 | +6.28 | +5.82 | +0.00 | held | — |
| WDC | -1.87 | -1.95 | -4.92 | -5.03 | -4.90 | +0.00 | no_move | no gap at the open |
| AEM | -1.85 | -2.59 | -1.68 | +0.15 | +0.23 | +100.00 | reverse | fading in progress; reversed |
| NLST | -1.85 | -3.51 | -3.97 | -2.96 | -2.22 | +36.75 | held | fading in progress |
| QBTS | -1.82 | -2.41 | +5.96 | +7.83 | +8.80 | +100.00 | reverse | fading in progress; reversed |
| UEC | -1.81 | -2.18 | +1.63 | +1.72 | +2.54 | +100.00 | reverse | fading in progress; reversed |
| NBIS | -1.81 | -2.05 | +2.26 | +3.40 | +3.49 | +100.00 | reverse | fading in progress; reversed |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 7 (rows that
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
- scan_to_settle: 14 rows compared with the 08:00 ET scan, median drift 1.03pp, max 3.98pp, 7 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=1 unverified=0 stale_reference=1
- rows_dropped_stale_ref: 1 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=1 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 2 | 0 | 23d | 1 | 2 |
| denmark | 1 | 1 | n/a | 0 | 0 |
| france | 2 | 0 | 88d | 0 | 0 |
| germany | 4 | 1 | 50d | 0 | 1 |
| greece | 1 | 0 | 37d | 0 | 0 |
| italy | 4 | 1 | 86d | 0 | 0 |
| norway | 4 | 0 | 57d | 0 | 0 |
| poland | 4 | 1 | 35d | 0 | 1 |
| sweden | 4 | 0 | 56d | 0 | 0 |
| switzerland | 1 | 0 | 52d | 0 | 0 |
| uk | 3 | 0 | 101d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2026-12-18: the earnings calendar did not answer

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-18 eu_rows=30 scan_matched=14 scan_to_settle_median_pp=1.0274626865671603 catalyst_lookups=16 rows_dropped_stale_ref=1 degraded_sources=1`
