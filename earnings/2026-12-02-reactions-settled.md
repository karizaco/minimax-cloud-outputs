# Earnings reaction scanner — 2026-12-02 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-02 12:15:00 Wed (REPLAY - the scheduled fire was blocked by the platform's Token Plan window; this run executed 2026-12-02 15:03:19 Wed, 168 min after the fire)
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
- morning_artifact: earnings/2026-12-02-reactions.md
- Status: `ok`

## TL;DR

- 29 EU/UK rows republished with their SETTLED close and move.
- 19 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.91pp and a maximum of
  2.91pp; 8 of 19 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: PCELL (+16.85%, sweden).

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PCELL | sweden | OMXSTO | 20.74 | +16.85 | +15.94 | +0.91 | SEK | 2.6x | 17.75 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-10-22 (41d ago) | — | pending catalyst lookup |
| EXENS | france | EURONEXT | 64.6 | +16.08 | +13.21 | +2.87 | EUR | 5.3x | 55.65 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-07-28 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| HNSA | sweden | OMXSTO | 52.85 | +12.59 | — | — | SEK | 3.3x | 46.94 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-11 (21d ago) | — | pending catalyst lookup |
| KEOC | sweden | OMXSTO | 5.17 | +11.30 | — | — | SEK | 2.7x | 4.64 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-24 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| BKG | uk | LSE | 2942 | -10.14 | -11.55 | +1.41 | GBX | 6.3x | 3274.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-06-24 (161d ago) | N | Berkeley Group issues a profit warning and cuts its FY27 pretax profit forecast to about GBP 265M from GBP 451.4M a year earlier, with near-term operating margins guided below their historic range and sale-price expectations trimmed by about 2%; an LSEG poll of 18 analysts had expected GBP 362.8M, so the shares tumble to their lowest since July 2016 |
| SIVE | sweden | OMXSTO | 11.96 | -10.08 | -7.82 | -2.26 | SEK | 1.4x | 13.30 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-30 (2d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRF | spain | BME | 9.81 | -9.17 | -10.26 | +1.09 | EUR | 5.4x | 10.80 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-02 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| ERA | france | EURONEXT | 17.03 | -7.95 | -10.86 | +2.91 | EUR | 1.3x | 18.50 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-07-29 (126d ago) | — | pending catalyst lookup |
| AZT | norway | OSL | 22 | +7.84 | +7.35 | +0.49 | NOK | 3.1x | 20.40 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-05 (27d ago) | N | no fresh catalyst found |
| BEWI | norway | OSL | 18.5 | -7.41 | -7.41 | +0.00 | NOK | 4.1x | 19.98 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-04 (28d ago) | — | pending catalyst lookup |
| BKS | austria | VIE | 23.6 | +7.27 | — | — | EUR | 19.0x | 22.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AERO | switzerland | SIX | 23.8 | +7.21 | +5.86 | +1.35 | CHF | 3.4x | 22.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | US line (OTC:MTUAF) | 2026-11-12 (20d ago) | — | no catalyst lookup (outside the per-run budget) |
| SCATC | norway | OSL | 91.1 | +6.92 | +6.75 | +0.17 | NOK | 4.3x | 85.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-10-30 (33d ago) | N | Arctic raises its Scatec target price to NOK 141 from NOK 128 and reiterates Buy; no company announcement of its own, with Q3 already showing weaker revenue and a cut FY EBITDA estimate |
| AGLX | norway | OSL | 13.2 | +6.45 | — | — | NOK | 3.6x | 12.40 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-08-27 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| XTB | poland | GPW | 123.12 | +6.45 | +5.72 | +0.73 | PLN | 2.1x | 115.66 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-19 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRE | spain | BME | 55.3 | +6.35 | +5.96 | +0.39 | EUR | 2.0x | 52.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-25 (7d ago) | — | no catalyst lookup (outside the per-run budget) |
| PUUILO | finland | OMXHEX | 16.78 | -5.52 | -5.29 | -0.23 | EUR | 5.5x | 17.76 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-03-25 (252d ago) | — | no catalyst lookup (outside the per-run budget) |
| ORSTED | denmark | OMXCOP | 147.1 | +4.92 | +5.92 | -1.00 | DKK | 2.9x | 140.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | US line (OTC:DOGEF) | 2026-11-05 (27d ago) | — | pending catalyst lookup |
| HAG | germany | XETR | 88.88 | +4.84 | +4.46 | +0.38 | EUR | 1.9x | 84.78 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-05 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| FAN | uk | LSE | 613 | -4.67 | -4.35 | -0.32 | GBX | 3.0x | 643.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-10-08 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| ORNAV | finland | OMXHEX | 104.8 | +4.59 | — | — | EUR | 4.4x | 100.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-10-28 (35d ago) | — | pending catalyst lookup |
| ORNBV | finland | OMXHEX | 105.7 | +4.45 | — | — | EUR | 4.2x | 101.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-10-28 (35d ago) | — | pending catalyst lookup |
| VIL | france | EURONEXT | 21.4 | +4.39 | +4.15 | +0.24 | EUR | 2.7x | 20.50 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NWG | poland | GPW | 91.3 | +4.34 | +5.37 | -1.03 | PLN | 1.6x | 87.50 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-20 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 7.97 | -4.32 | -5.76 | +1.44 | EUR | 0.8x | 8.33 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-05 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| ABDN | uk | LSE | 234.4 | +4.27 | — | — | GBX | 2.9x | 224.80 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-07-29 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| BION | switzerland | SIX | 60.1 | +4.16 | — | — | CHF | 3.0x | 57.70 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2024-10-25 (768d ago) | — | pending catalyst lookup |
| JEN | germany | XETR | 37.12 | +4.15 | — | — | EUR | 1.1x | 35.64 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-10 (22d ago) | — | no catalyst lookup (outside the per-run budget) |
| ACP | poland | GPW | 236.9 | +4.09 | — | — | PLN | 2.0x | 227.60 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-26 (6d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-01.1
- eu_venue_duplicates_dropped: 5 (rows that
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
- scan_to_settle: 19 rows compared with the 08:00 ET scan, median drift 0.91pp, max 2.91pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=29 mismatch=0 unverified=2 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 2
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 1 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 1 | 1 | n/a | 0 | 0 |
| denmark | 1 | 0 | 27d | 0 | 1 |
| finland | 4 | 0 | 35d | 0 | 1 |
| france | 3 | 1 | 127d | 0 | 0 |
| germany | 2 | 0 | 27d | 0 | 2 |
| norway | 4 | 0 | 33d | 0 | 2 |
| poland | 3 | 0 | 12d | 1 | 3 |
| spain | 2 | 0 | 30d | 1 | 2 |
| sweden | 4 | 0 | 21d | 1 | 3 |
| switzerland | 2 | 0 | 768d | 0 | 1 |
| uk | 3 | 0 | 126d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 2 | yahoo_breaker: closed
- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — GRF.P.MC: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (GRF.P.MC) - a PERMANENT mapping gap, not a transient failure
  2. platform.fire_blocked — the scheduled 12:15 ET settlement fire was blocked by the platform and this run executed 168 min after it

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-02 eu_rows=29 scan_matched=19 scan_to_settle_median_pp=0.9050704225352018 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=2`
