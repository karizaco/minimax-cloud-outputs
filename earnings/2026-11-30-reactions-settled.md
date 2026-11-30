# Earnings reaction scanner — 2026-11-30 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-11-30 12:17:45 Mon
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
- morning_artifact: earnings/2026-11-30-reactions.md
- Status: `ok`

## TL;DR

- 29 EU/UK rows republished with their SETTLED close and move.
- 13 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.04pp and a maximum of
  11.99pp; 7 of 13 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: IQMX (+16.57%, finland).

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IQMX | finland | OMXHEX | 8.265 | +16.57 | +4.58 | +11.99 | EUR | 2.6x | 7.09 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-05 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 23.55 | +14.04 | +12.35 | +1.69 | NOK | 2.7x | 20.65 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2024-05-30 (914d ago) | — | no catalyst lookup (outside the per-run budget) |
| RHIM | austria | VIE | 27 | -12.34 | — | — | EUR | 4.5x | 30.80 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-07-31 (122d ago) | — | no catalyst lookup (outside the per-run budget) |
| TOR | poland | GPW | 59.7 | +10.56 | +6.48 | +4.08 | PLN | 3.9x | 54.00 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-12 (18d ago) | — | no catalyst lookup (outside the per-run budget) |
| HEM | sweden | OMXSTO | 50.65 | -10.51 | -9.63 | -0.88 | SEK | 2.2x | 56.60 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-22 (39d ago) | N | no fresh catalyst found - sell-off continues with no headline dated 2026-11-30; last news 2026-11-25 BNP Paribas cuts target to SEK 45, reiterates underperform |
| VIG | austria | VIE | 78.5 | +9.79 | — | — | EUR | 4.7x | 71.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-08-25 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| OVH | france | EURONEXT | 14.72 | +9.69 | +4.32 | +5.37 | EUR | 2.7x | 13.42 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | US line (OTC:OVHFF) | 2026-10-20 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| PCELL | sweden | OMXSTO | 17.28 | -9.05 | — | — | SEK | 1.6x | 19.00 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-22 (39d ago) | N | no fresh catalyst found - short-register churn around the SEK 440m US order: Millennium a new public short seller (2026-11-26), a short seller exits (2026-11-27) |
| FLAT_B | sweden | OMXSTO | 10.41 | +8.83 | — | — | SEK | 2.8x | 9.56 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| LMGAB | sweden | OMXSTO | 58.5 | +8.74 | +8.83 | -0.09 | SEK | 3.5x | 53.80 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-30 (31d ago) | — | no catalyst lookup (outside the per-run budget) |
| APR | norway | OSL | 38.9 | +8.66 | — | — | NOK | 2.5x | 35.80 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-29 (32d ago) | — | pending catalyst lookup |
| PNOR | norway | OSL | 12.16 | +8.19 | +6.58 | +1.61 | NOK | 4.0x | 11.24 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-20 (10d ago) | N | no fresh catalyst found - no headline dated 2026-11-30; last news is the Q3 interim report (2026-11-20) with net output of 4,298 bopd and a workover backlog |
| HAS | uk | LSE | 73.85 | -7.69 | — | — | GBX | 1.9x | 80.00 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-08-20 (102d ago) | — | pending catalyst lookup |
| TEP | france | EURONEXT | 64.06 | -6.81 | -5.88 | -0.93 | EUR | 2.5x | 68.74 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-07-30 (123d ago) | N | UBS downgrades to sell and cuts its target to EUR 40 on a long-term organic decline driven by AI (2026-11-30) |
| KGN | poland | GPW | 103 | +6.74 | — | — | PLN | 4.2x | 96.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2023-09-12 (1175d ago) | — | no catalyst lookup (outside the per-run budget) |
| LUVE | italy | MIL | 63.4 | +6.55 | — | — | EUR | 2.7x | 59.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-12 (18d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 101.6 | +6.37 | — | — | EUR | 0.9x | 95.52 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-18 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| VU | france | EURONEXT | 145.3 | -6.32 | -5.93 | -0.39 | EUR | 1.8x | 155.10 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-09-21 (70d ago) | — | no catalyst lookup (outside the per-run budget) |
| ROB | poland | GPW | 26.25 | -6.25 | — | — | PLN | 3.9x | 28.00 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-20 (10d ago) | — | no catalyst lookup (outside the per-run budget) |
| MTRO | uk | LSE | 167.4 | -6.06 | — | — | GBX | 1.8x | 178.20 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-08-03 (119d ago) | — | no catalyst lookup (outside the per-run budget) |
| NOKIA | finland | OMXHEX | 7.318 | +5.63 | — | — | EUR | 1.4x | 6.93 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | ADR (NYSE:NOK) | 2026-10-22 (39d ago) | — | pending catalyst lookup |
| PUIG | spain | BME | 22.2 | +5.61 | +4.57 | +1.04 | EUR | 4.5x | 21.02 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | ADR (OTC:PUGBY) | 2026-07-30 (123d ago) | — | no catalyst lookup (outside the per-run budget) |
| AQUA | norway | OSL | 8.12 | -5.58 | -6.28 | +0.70 | NOK | 5.8x | 8.60 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-29 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| BTRW | uk | LSE | 293.8 | -5.47 | -4.12 | -1.35 | GBX | 3.7x | 310.80 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-09-16 (75d ago) | N | UBS flags a 12.1% fall in FY27 home completions over the first 17 weeks (2026-11-28) |
| LOGNE | switzerland | SIX | 82.44 | -5.39 | — | — | CHF | 2.2x | 87.14 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-27 (34d ago) | — | pending catalyst lookup |
| ATT | poland | GPW | 13.74 | -5.24 | — | — | PLN | 1.6x | 14.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-11-19 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| MTX | germany | XETR | 336 | -5.06 | — | — | EUR | 2.9x | 353.90 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2023-07-26 (1223d ago) | N | Capital Markets Day: 2030 targets of EUR 13-14bn revenue and EUR 1.3-1.5bn FCF, dividend payout ratio lifted to 40% (2026-11-30) |
| SENSO | finland | OMXHEX | 20.96 | +4.90 | +4.50 | +0.40 | EUR | 1.4x | 19.98 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-09-03 (88d ago) | — | no catalyst lookup (outside the per-run budget) |
| LOGN | switzerland | SIX | 82.5 | -4.69 | — | — | CHF | 1.9x | 86.56 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | settled | none | 2026-10-27 (34d ago) | — | pending catalyst lookup |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-11-20.1
- settlement: the EU/UK session is CLOSED at this fire, so every row's `Settle`
  cell reads `settled` and its move is the session's own move.
- morning_artifact: found locally
- catalyst_catalog: found locally
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN
  region; the same ticker on another venue is a different company and is not used.
- scan_to_settle: 13 rows compared with the 08:00 ET scan, median drift 1.04pp, max 11.99pp, 7 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=29 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 2 | 0 | 122d | 0 | 0 |
| finland | 3 | 0 | 39d | 0 | 1 |
| france | 4 | 0 | 70d | 0 | 1 |
| germany | 1 | 0 | 1223d | 0 | 0 |
| italy | 1 | 0 | 18d | 0 | 1 |
| norway | 4 | 0 | 32d | 0 | 1 |
| poland | 4 | 0 | 18d | 0 | 3 |
| spain | 1 | 0 | 123d | 0 | 0 |
| sweden | 4 | 1 | 39d | 0 | 0 |
| switzerland | 2 | 0 | 34d | 0 | 0 |
| uk | 3 | 0 | 102d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 30 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — TW..L: the reference close could not be resolved (429 or a bad body)

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-11-30 eu_rows=29 scan_matched=13 scan_to_settle_median_pp=1.0437012369172205 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=1`
