# Earnings reaction scanner — 2026-12-15 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 29 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-15 12:16:24 Tue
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
- morning_artifact: earnings/2026-12-15-reactions.md
- Status: `ok`

## TL;DR

- 29 EU/UK rows republished with their SETTLED close and move.
- 14 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.76pp and a maximum of
  6.44pp; 10 of 14 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: ASE (+18.55%, poland).
- 17 US names opened with a real gap; 3 have given back more than 25% of it, 3 more than half and 1 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ASE | poland | GPW | 81.8 | +18.55 | — | — | PLN | 6.2x | n/a | 69.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-10-26 (50d ago) | — | pending catalyst lookup |
| SECARE | sweden | OMXSTO | 17.2 | -16.10 | -17.46 | +1.36 | SEK | 8.4x | n/a | 20.50 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-10-21 (55d ago) | Y | Swedencare warns of weak fourth quarter, shares plunge (MarketScreener, 2026-12-15) - a pre-year-end-report update issued ahead of the quiet period; no results were published today |
| IQMX | finland | OMXHEX | 11.5 | +12.63 | — | — | EUR | 1.7x | n/a | 10.21 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-05 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| ABE | poland | GPW | 142.2 | +12.50 | — | — | PLN | 4.9x | n/a | 126.40 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-12-02 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| ABVX | france | EURONEXT | 74.2 | +11.16 | +4.72 | +6.44 | EUR | 2.9x | n/a | 66.75 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-12-14 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 119.6 | +10.74 | — | — | PLN | 6.0x | n/a | 108.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-20 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 25.65 | +10.56 | +6.90 | +3.66 | NOK | 2.0x | n/a | 23.20 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2024-05-30 (929d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 16.8 | +8.39 | +9.68 | -1.29 | NOK | 3.2x | n/a | 15.50 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-26 (19d ago) | — | pending catalyst lookup |
| LYKO_A | sweden | OMXSTO | 123.8 | +8.22 | +6.12 | +2.10 | SEK | 4.0x | n/a | 114.40 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-10-22 (54d ago) | — | no fresh catalyst found (latest company release: outsourcing of own-brand production and closure of the in-house facilities, 2026-12-02, with a SEK 13m one-off provision for Q4 2026) |
| SUS | sweden | OMXSTO | 77.85 | +7.23 | +5.03 | +2.20 | SEK | 3.7x | n/a | 72.60 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-12 (33d ago) | — | pending catalyst lookup |
| HEI | germany | XETR | 169.05 | -7.12 | -5.71 | -1.41 | EUR | 4.3x | n/a | 182.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-07-29 (139d ago) | — | no catalyst lookup (outside the per-run budget) |
| FLAT_B | sweden | OMXSTO | 10 | -7.06 | — | — | SEK | 2.0x | n/a | 10.76 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 26.14 | +6.17 | +5.61 | +0.56 | EUR | 1.5x | n/a | 24.62 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-09-03 (103d ago) | — | no catalyst lookup (outside the per-run budget) |
| AUTO | norway | OSL | 16.87 | +6.10 | +7.99 | -1.89 | NOK | 2.7x | n/a | 15.90 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | ADR (NASDAQ:LI) | 2026-11-05 (40d ago) | N | StrongPoint to deliver an AutoStore facility worth approximately NOK 23 million for UK retailer (2026-12-15) - a partner announcement, alongside the buy-back programme completion disclosed on 2026-12-14 |
| FLS | denmark | OMXCOP | 463.6 | -6.08 | -3.65 | -2.43 | DKK | 3.0x | n/a | 493.60 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-11 (34d ago) | — | pending catalyst lookup |
| DVL | poland | GPW | 8.81 | +5.76 | — | — | PLN | 4.0x | n/a | 8.33 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-19 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| GF | switzerland | SIX | 58.4 | -5.73 | — | — | CHF | 3.4x | n/a | 61.95 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-07-17 (151d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 49.12 | -5.36 | — | — | EUR | 2.0x | n/a | 52.05 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-24 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| 1SXP | germany | XETR | 21.15 | +5.22 | — | — | EUR | 2.2x | n/a | 20.10 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-12-10 (5d ago) | — | pending catalyst lookup |
| SOI | france | EURONEXT | 101.5 | -4.92 | -6.68 | +1.76 | EUR | 1.0x | n/a | 106.75 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-18 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| CURY | uk | LSE | 137.2 | -4.72 | — | — | GBX | 2.7x | n/a | 144.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-07-02 (166d ago) | — | pending catalyst lookup |
| CRNA | norway | OSL | 9 | +4.65 | — | — | NOK | 1.6x | n/a | 8.60 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HOLN | switzerland | SIX | 72.02 | -4.63 | -4.82 | +0.19 | CHF | 4.2x | n/a | 75.52 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-07-31 (137d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 15.54 | -4.55 | — | — | EUR | 2.4x | n/a | 16.22 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-12 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| STERV | finland | OMXHEX | 8.634 | -4.39 | — | — | EUR | 3.7x | n/a | 9.03 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-10-30 (46d ago) | — | pending catalyst lookup |
| RAND | netherlands | EURONEXT | 42.99 | +4.37 | +4.13 | +0.24 | EUR | 4.0x | n/a | 41.19 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-10-21 (55d ago) | — | pending catalyst lookup |
| III | uk | LSE | 2527 | -4.35 | — | — | GBX | 2.9x | n/a | 2642.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | US line (NASDAQ:CHEC) | 2026-11-12 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| PGHN | switzerland | SIX | 561.4 | -4.23 | -5.15 | +0.92 | CHF | 2.9x | n/a | 586.20 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-09-01 (105d ago) | — | no catalyst lookup (outside the per-run budget) |
| PPC | greece | ATHEX | 20.44 | -3.77 | — | — | EUR | 2.2x | n/a | 21.26 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-16 (29d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-15 12:17:27 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 55 of 55 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published. Both columns are measured against the SAME base -
  the prior session's close - so the difference between them is what was already
  gone BEFORE the bell.
- Of the 17 names that opened with a real gap (open move at or beyond
  the 2% noise band), 3 have given back more than
  25% of it, 3 more than half, and 1
  reversed outright. Median give-back +0.00%, max +100.00%.
- 38 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| ABSI | -46.16 | -39.01 | -28.32 | -33.29 | -32.60 | +16.43 | held | — |
| KMTS | -17.86 | -14.37 | -14.17 | -17.86 | -19.12 | +0.00 | held | — |
| SMHI | +13.44 | +13.69 | +14.86 | +14.30 | +14.43 | +0.00 | held | — |
| KOD | +13.41 | +8.79 | +8.65 | +6.98 | +7.80 | +11.26 | held | — |
| PYXS | -10.55 | -12.84 | -9.17 | -8.03 | -10.32 | +19.63 | held | — |
| AGXI | -8.97 | -1.45 | -9.79 | -11.03 | -13.38 | +0.00 | no_move | no gap at the open |
| NET | +6.92 | +6.02 | +3.66 | +10.11 | +10.31 | +0.00 | held | — |
| OCUL | +6.63 | +4.40 | +9.75 | +8.41 | +9.93 | +0.00 | held | — |
| VIK | +5.87 | +0.54 | +0.81 | -0.47 | -0.46 | +100.00 | no_move | no gap at the open |
| AGLT | +4.73 | +1.98 | -1.02 | +3.25 | +2.60 | +0.00 | no_move | no gap at the open |
| ORCL | +4.38 | +4.49 | +8.23 | +10.91 | +10.34 | +0.00 | held | — |
| ROAD | +3.51 | +0.42 | -1.17 | -0.82 | -1.62 | +100.00 | no_move | no gap at the open |
| MU | +3.13 | +2.42 | +2.33 | +4.04 | +3.86 | +0.00 | held | — |
| AUGO | +3.10 | +0.86 | +0.54 | — | +0.29 | +66.28 | no_move | no gap at the open |
| SRPT | +2.93 | +2.85 | +2.39 | +2.00 | +2.31 | +18.95 | held | — |
| LSCC | +2.78 | +2.41 | +2.33 | +4.00 | +3.78 | +0.00 | held | — |
| TECK | +2.77 | -0.41 | +0.81 | -0.39 | -0.34 | +17.07 | no_move | no gap at the open |
| STNE | +2.71 | +0.14 | +0.00 | -0.43 | -0.50 | +100.00 | no_move | no gap at the open |
| SSRM | +2.66 | +1.18 | +3.24 | +2.66 | +2.87 | +0.00 | no_move | no gap at the open |
| PINS | -2.60 | -1.02 | -2.81 | -0.26 | -0.51 | +50.00 | no_move | no gap at the open |
| SNDK | +2.55 | +0.71 | -1.83 | -2.42 | -2.30 | +100.00 | no_move | no gap at the open |
| MRVL | +2.55 | +1.99 | +2.67 | +3.64 | +3.18 | +0.00 | no_move | no gap at the open |
| CMCSA | +2.53 | +2.95 | +0.57 | -0.84 | -1.30 | +100.00 | reverse | fading in progress; reversed |
| RPD | +2.52 | +1.56 | -3.06 | +2.39 | +1.77 | +0.00 | no_move | no gap at the open |
| AVGO | +2.44 | +1.11 | +1.56 | +2.31 | +1.92 | +0.00 | no_move | no gap at the open |
| MBC | +2.42 | -0.56 | -2.05 | -4.93 | -4.75 | +0.00 | no_move | no gap at the open |
| WELL | +2.41 | +0.56 | +1.41 | -0.15 | -0.19 | +100.00 | no_move | no gap at the open |
| TSLA | +2.35 | +3.63 | +3.51 | +1.90 | +1.75 | +51.79 | faded | fading in progress |
| CRDO | +2.33 | +1.89 | +2.18 | +4.09 | +3.64 | +0.00 | no_move | no gap at the open |
| ARIS | +2.33 | +0.68 | +2.03 | +1.58 | +1.73 | +0.00 | no_move | no gap at the open |
| EQX | +2.32 | +0.66 | +1.77 | +2.59 | +2.92 | +0.00 | no_move | no gap at the open |
| HL | +2.31 | +1.03 | +1.11 | +0.73 | +0.72 | +30.10 | no_move | no gap at the open |
| IAG | +2.30 | +0.77 | +1.91 | +0.59 | +0.88 | +0.00 | no_move | no gap at the open |
| AAOI | +2.27 | +0.30 | -3.69 | -2.73 | -3.12 | +100.00 | no_move | no gap at the open |
| RBRK | +2.26 | +2.71 | +2.28 | +8.24 | +8.23 | +0.00 | held | — |
| XE | +2.22 | +0.64 | -0.53 | +1.58 | +1.63 | +0.00 | no_move | no gap at the open |
| ULCC | +2.20 | +3.47 | +0.46 | +0.58 | +0.69 | +80.12 | faded | fading in progress |
| IAM | +2.13 | +0.05 | +0.38 | -6.78 | -8.01 | +100.00 | no_move | no gap at the open |
| OUST | +2.13 | +0.93 | +0.62 | +2.99 | +2.02 | +0.00 | no_move | no gap at the open |
| WULF | +2.02 | +0.57 | +2.35 | +5.11 | +4.59 | +0.00 | no_move | no gap at the open |
| NEM | +1.99 | +1.50 | +0.63 | +0.15 | +0.23 | +84.67 | no_move | no gap at the open |
| WDC | +1.98 | +0.81 | +3.03 | +3.08 | +2.70 | +0.00 | no_move | no gap at the open |
| KLAC | +1.97 | +1.18 | +0.02 | +0.33 | +0.00 | +100.00 | no_move | no gap at the open |
| LBRT | +1.96 | -1.30 | +0.19 | -1.40 | -1.86 | +0.00 | no_move | no gap at the open |
| RCL | +1.95 | +0.63 | -1.11 | -1.93 | -1.84 | +100.00 | no_move | no gap at the open |
| NVTS | +1.95 | +0.45 | +2.85 | +3.00 | +2.33 | +0.00 | no_move | no gap at the open |
| ANET | +1.94 | +1.50 | -0.55 | +2.01 | +1.20 | +20.00 | no_move | no gap at the open |
| TTE | -1.93 | -2.36 | -1.75 | -2.39 | -2.43 | +0.00 | held | — |
| AMAT | +1.91 | +0.81 | -0.84 | -0.44 | -0.95 | +100.00 | no_move | no gap at the open |
| QXO | +1.87 | +0.27 | +0.62 | -2.85 | -3.38 | +100.00 | no_move | no gap at the open |
| PURR | +1.87 | -0.27 | +1.69 | +0.13 | +0.67 | +100.00 | no_move | no gap at the open |
| RDW | +1.86 | +0.81 | -0.08 | +0.16 | -0.81 | +100.00 | no_move | no gap at the open |
| KGC | +1.86 | +0.33 | +0.93 | +0.08 | +0.08 | +75.76 | no_move | no gap at the open |
| EROC | +1.85 | +2.56 | +4.84 | +2.99 | +2.85 | +0.00 | held | — |
| AMD | +1.84 | +0.60 | -0.44 | +1.67 | +1.76 | +0.00 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 7 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 4 (rows published because a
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
- scan_to_settle: 14 rows compared with the 08:00 ET scan, median drift 1.76pp, max 6.44pp, 10 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=29 mismatch=5 unverified=1 stale_reference=5
- rows_dropped_stale_ref: 5 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=1 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| denmark | 1 | 0 | 34d | 0 | 0 |
| finland | 3 | 0 | 46d | 0 | 0 |
| france | 2 | 0 | 27d | 1 | 2 |
| germany | 2 | 0 | 139d | 1 | 1 |
| greece | 3 | 0 | 29d | 0 | 2 |
| netherlands | 1 | 0 | 55d | 0 | 0 |
| norway | 4 | 1 | 40d | 0 | 1 |
| poland | 4 | 0 | 26d | 0 | 3 |
| sweden | 4 | 1 | 54d | 0 | 0 |
| switzerland | 3 | 0 | 137d | 0 | 0 |
| uk | 2 | 0 | 166d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 35 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — 8GC.SW: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (8GC.SW) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-15 eu_rows=29 scan_matched=14 scan_to_settle_median_pp=1.7619672131147537 catalyst_lookups=16 rows_dropped_stale_ref=5 degraded_sources=1`
