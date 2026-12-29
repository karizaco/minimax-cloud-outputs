# Earnings reaction scanner — 2026-12-29 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 26 rows · US gap path is the settled 16:00 close**

- Cron: `5 16 * * 1-5` America/New_York (weekdays, 16:05 ET) - cron #15c, the bell read of #15b's settlement pass
- Fire time (ET): 2026-12-29 16:06:49 Tue
- Run type: `settlement_pass` + `bell_read` — the EU/UK session has closed, so the same
  rows as the 08:00 ET scan are republished with their SETTLED close and move; the US
  section is the same 5-minute series re-read THROUGH the 16:00 bell, so its last point is
  the session's closing print.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US section
  is a PATH, not a table of closes: every US number in it is an intraday mark
  from the 5-minute series, and its last point is the 16:00 bell - the session's
  closing print. No US price is published as a close that it is not.
- artifact_contract: REACTION_ARTIFACT_V3
- morning_artifact: earnings/2026-12-29-reactions.md
- Status: `degraded`

## TL;DR

- 26 EU/UK rows republished with their SETTLED close and move.
- 15 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.59pp and a maximum of
  3.83pp; 8 of 15 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: ADVE (+15.84%, sweden).
- US gap path at the bell: 24 US names from the 08:00 ET scan, with the SETTLED 16:00 close beside the open; 3 of the 8 that opened with a real gap gave back more than 25% of it by the bell and 2 reversed outright.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADVE | sweden | OMXSTO | 28.15 | +15.84 | +12.76 | +3.08 | SEK | 3.1x | n/a | 24.30 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-10-23 (67d ago) | N | no fresh catalyst found - no company release since the SEK2.1m Data Diode order (2026-12-02); OMXS30 was +0.1% at 10:41 CET, so the move is idiosyncratic |
| NANEXA | sweden | OMXSTO | 10.66 | +7.35 | +3.52 | +3.83 | SEK | 4.7x | n/a | 9.93 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2024-02-20 (1043d ago) | — | pending catalyst lookup |
| NGS | norway | OSL | 34.015 | +6.86 | +4.56 | +2.30 | NOK | 2.4x | n/a | 31.83 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| YSN | germany | XETR | 304.5 | +6.84 | — | — | EUR | 1.9x | n/a | 285.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-08-13 (138d ago) | — | no catalyst lookup (outside the per-run budget) |
| SIVE | sweden | OMXSTO | 13.75 | +6.59 | — | — | SEK | 1.7x | n/a | 12.90 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-30 (29d ago) | — | pending catalyst lookup |
| IDEX | norway | OSL | 11.8 | -6.35 | -4.76 | -1.59 | NOK | 1.3x | n/a | 12.60 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2025-02-27 (670d ago) | N | CFO Ingvill Tomt steps down effective 2027-01-31 with an interim successor named; Q4 2026 results stay scheduled for 2027-02-25 (2026-12-23) |
| XANO_B | sweden | OMXSTO | 52 | +6.23 | — | — | SEK | 2.2x | n/a | 48.95 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BEWI | norway | OSL | 18.5 | +6.08 | +3.90 | +2.18 | NOK | 3.5x | n/a | 17.44 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-04 (55d ago) | N | no fresh catalyst found - latest company item is a mandatory notification of trade (2026-12-07) |
| CHG | germany | XETR | 59.5 | +5.50 | +7.80 | -2.30 | EUR | 2.3x | n/a | 56.40 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2025-10-13 (442d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 17.78 | +5.14 | +3.49 | +1.65 | EUR | 2.1x | n/a | 16.91 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-12 (47d ago) | N | HELLENiQ ENERGY agreed to acquire ExxonMobil's 70% stake in the Southwest of Crete offshore concession on 2026-12-24; press coverage 2026-12-28 |
| WAS | poland | GPW | 12.35 | -5.00 | — | — | PLN | 0.8x | n/a | 13.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| OVH | france | EURONEXT | 18.53 | +4.99 | +4.25 | +0.74 | EUR | 2.2x | n/a | 17.65 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | US line (OTC:OVHFF) | 2026-10-20 (70d ago) | — | no catalyst lookup (outside the per-run budget) |
| GNS | poland | GPW | 14.65 | +4.64 | +4.29 | +0.35 | PLN | 2.3x | n/a | 14.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-30 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| TXT | poland | GPW | 44.9 | +4.52 | +3.63 | +0.89 | PLN | 4.0x | n/a | 42.96 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-25 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 23.6 | +4.42 | — | — | EUR | 0.9x | n/a | 22.60 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| WPL | poland | GPW | 53 | +4.33 | — | — | PLN | 3.3x | n/a | 50.80 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-17 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 28.86 | +4.19 | +2.60 | +1.59 | EUR | 1.2x | n/a | 27.70 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-09-03 (117d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMBT | belgium | EURONEXT | 20.2 | +4.02 | — | — | EUR | 2.1x | n/a | 19.42 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-24 (35d ago) | — | pending catalyst lookup |
| MOH | greece | ATHEX | 53.3 | +3.70 | — | — | EUR | 1.4x | n/a | 51.40 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-24 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| LINK | norway | OSL | 24.16 | +3.69 | +3.69 | +0.00 | NOK | 2.0x | n/a | 23.30 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-04 (55d ago) | N | Post-Q3 analysis: LINK Mobility Group reported higher revenue and a stronger net margin in Q3 2026, yet the shares told a very different story (2026-12-23) |
| VU | france | EURONEXT | 169 | +3.68 | +2.88 | +0.80 | EUR | 1.8x | n/a | 163.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-09-21 (99d ago) | — | no catalyst lookup (outside the per-run budget) |
| CBRAIN | denmark | OMXCOP | 102.6 | +3.53 | — | — | DKK | 1.6x | n/a | 99.10 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-08-20 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| HOME | spain | BME | 19.54 | -3.46 | -2.82 | -0.64 | EUR | 4.2x | n/a | 20.24 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | US line (NASDAQ:EJH) | 2026-07-27 (155d ago) | N | Special dividend of EUR0.82294 goes ex on 2026-12-29 (annual EUR1.60, ~7.9% yield), so the price adjusts mechanically rather than on news |
| CHEMM | denmark | OMXCOP | 772.5 | +3.41 | — | — | DKK | 2.3x | n/a | 747.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-09-10 (110d ago) | — | pending catalyst lookup |
| ART | spain | BME | 29.6 | +3.14 | +2.79 | +0.35 | EUR | 1.7x | n/a | 28.70 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | US line (OTC:SURRF) | 2026-07-28 (154d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 101.6 | -3.05 | — | — | EUR | 1.0x | n/a | 104.80 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-05 (54d ago) | — | pending catalyst lookup |

## US gap path

- Read at 2026-12-29 16:06 ET from 5-minute bars (Yahoo chart API). The 16:00 bell HAS
  been read: the last point is the SETTLED session close (the last 5-minute bar
  at or before 16:00 ET), so the give-back below is the SETTLED OUTCOME - how much
  of the opening move survived the session - and not a mid-session snapshot.
- 24 of 24 US names from the 08:00 ET scan are measured here,
  in the scan's own order. 'Pre-mkt % @08:00' is the move the MORNING BOARD
  published, not a live scanner print taken at read time, so this table and the
  morning board reconcile.
- Of the 8 names that opened with a REAL gap (open move at or beyond
  the 2% noise band), 3 have given back more than 25% of it, 3
  more than half, and 2 reversed outright. Median give-back 0.0%, max
  100.0%.
- Across all 24 measured names the count is 7 - the extra
  4 opened inside the noise band, where the give-back cell is the
  helper's arithmetic and not a fade. Those names are marked 'no gap at the open'.
- 11 names had more than a quarter of the PRE-MARKET move already gone at
  the open ('Gone before the bell'): that is what the morning board's gap lost
  BEFORE the session started.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Bell % 16:00 | Give-back % | Gone before the bell % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| LZM | +25.94 | +4.72 | -4.01 | -7.55 | -8.02 | 100.0 | 81.8 | reverse | fading in progress; reversed |
| IONQ | +5.78 | +8.12 | +15.25 | +11.18 | +8.52 | 0.0 | 0.0 | held | — |
| MRSH | +4.78 | +0.01 | +0.31 | +0.17 | +0.37 | 0.0 | 99.8 | no_move | no gap at the open |
| IAM | +3.88 | +0.00 | +5.31 | +10.65 | +0.48 | — | 100.0 | no_move | no gap at the open |
| YOU | +3.41 | +7.19 | +4.54 | +3.39 | +2.82 | 60.8 | 0.0 | faded | fading in progress |
| PSQL | +2.72 | -0.36 | +0.09 | -3.99 | -5.80 | 0.0 | 100.0 | no_move | no gap at the open |
| LQDA | -2.47 | -0.29 | -1.47 | -0.03 | -0.94 | 0.0 | 88.3 | no_move | no gap at the open |
| AGLT | +2.27 | +2.99 | -2.74 | -5.45 | -7.25 | 100.0 | 0.0 | reverse | fading in progress; reversed |
| DRTS | +2.19 | -0.53 | +0.75 | -4.38 | -4.38 | 0.0 | 100.0 | no_move | no gap at the open |
| AXTI | -1.86 | -2.15 | -0.15 | -2.63 | -3.19 | 0.0 | 0.0 | held | — |
| SG | -1.81 | -1.42 | -0.32 | +0.47 | +2.29 | 100.0 | 21.5 | no_move | no gap at the open |
| RGTI | +1.76 | +3.18 | +9.97 | +3.71 | +3.23 | 0.0 | 0.0 | held | — |
| QBTS | +1.61 | +1.61 | +8.14 | +3.27 | +3.10 | 0.0 | 0.0 | no_move | no gap at the open |
| NLST | +1.60 | +4.80 | +2.24 | +4.21 | +4.32 | 10.0 | 0.0 | held | — |
| CRWD | +1.60 | +1.56 | +1.44 | +1.69 | +1.48 | 5.1 | 2.5 | no_move | no gap at the open |
| NUVB | -1.54 | -0.58 | -0.19 | +0.10 | -0.39 | 32.8 | 62.3 | no_move | no gap at the open |
| KLAC | -1.54 | -1.94 | -1.04 | -1.28 | -1.60 | 17.5 | 0.0 | no_move | no gap at the open |
| LRCX | -1.52 | -1.96 | -1.11 | -1.92 | -2.46 | 0.0 | 0.0 | no_move | no gap at the open |
| SNPS | +1.51 | -0.37 | -0.10 | -0.47 | -0.18 | 51.4 | 100.0 | no_move | no gap at the open |
| TER | -1.40 | -2.52 | -2.35 | -3.09 | -3.33 | 0.0 | 0.0 | held | — |
| SA | +1.39 | -0.26 | +0.35 | -1.13 | -2.82 | 0.0 | 100.0 | no_move | no gap at the open |
| INTC | -1.37 | -1.49 | -0.44 | -1.44 | -1.61 | 0.0 | 0.0 | no_move | no gap at the open |
| BLSH | -1.35 | -0.99 | -0.18 | -2.92 | -4.65 | 0.0 | 26.7 | no_move | no gap at the open |
| ADRX | +1.35 | -0.50 | +2.37 | -0.46 | +0.14 | 100.0 | 100.0 | no_move | no gap at the open |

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
- scan_to_settle: 15 rows compared with the 08:00 ET scan, median drift 1.59pp, max 3.83pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=26 mismatch=8 unverified=1 stale_reference=8
- rows_dropped_stale_ref: 8 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact's TABLE publishes no US row - the US gap path carries prices, not earnings dates - so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 26. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US names are published in the gap path, not in this table, and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 1 | 0 | 54d | 0 | 0 |
| belgium | 1 | 0 | 35d | 0 | 0 |
| denmark | 2 | 0 | 131d | 0 | 0 |
| finland | 1 | 0 | 117d | 0 | 0 |
| france | 2 | 0 | 99d | 0 | 0 |
| germany | 3 | 1 | 442d | 0 | 0 |
| greece | 2 | 0 | 47d | 0 | 0 |
| norway | 4 | 1 | 55d | 0 | 0 |
| poland | 4 | 1 | 34d | 0 | 1 |
| spain | 2 | 0 | 155d | 0 | 0 |
| sweden | 4 | 1 | 67d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 35 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 1 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - PKN-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (PKN-C.WA) - a PERMANENT mapping gap, not a source outage

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-29 eu_rows=26 scan_matched=15 scan_to_settle_median_pp=1.5877256317689539 catalyst_lookups=16 rows_dropped_stale_ref=8 degraded_sources=1`
