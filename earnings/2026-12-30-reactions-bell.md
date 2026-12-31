# Earnings reaction scanner — 2026-12-30 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 27 rows · US gap path read through the 16:00 bell**

- Cron: `5 16 * * 1-5` America/New_York (weekdays, 16:05 ET) - the bell read
- Fire time (ET): 2026-12-30 16:06:42 Wed
- Run type: `settlement_pass` + `bell_read` — the EU/UK session has closed, so the same
  rows as the 08:00 ET scan are republished with their SETTLED close and move; the US
  gap path is then re-read through the 16:00 bell.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US section
  below is a PATH measured through the 16:00 bell: every US number is an intraday
  mark from the 5-minute series and the last one is the session's closing print, so
  the give-back is a SETTLED OUTCOME and never a mid-session snapshot. No US price
  is published as a close that it is not.
- artifact_contract: REACTION_ARTIFACT_V3
- morning_artifact: earnings/2026-12-30-reactions.md
- Status: `degraded`

## TL;DR

- 27 EU/UK rows republished with their SETTLED close and move.
- 11 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.58pp and a maximum of
  2.51pp; 4 of 11 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: ENEA (-22.11%, sweden).
- US gap path at the bell: 39 US names from the 08:00 ET scan, with the SETTLED 16:00 close beside the open; 2 of the 14 that opened with a real gap gave back more than 25% of it by the bell and 2 reversed outright.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENEA | sweden | OMXSTO | 54.6 | -22.11 | -21.83 | -0.28 | SEK | 5.0x | n/a | 70.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-22 (69d ago) | N | Enea Initiates Restructuring Program (2026-12-30): restructuring on geopolitical uncertainty and rising hardware prices delaying customer investment decisions |
| PRS | norway | OSL | 5.2 | +8.79 | +6.28 | +2.51 | NOK | 3.2x | n/a | 4.78 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-20 (40d ago) | — | pending catalyst lookup |
| GREEN | sweden | OMXSTO | 11.54 | +8.66 | +7.34 | +1.32 | SEK | 2.1x | n/a | 10.62 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (NASDAQ:HTOO) | 2026-10-23 (68d ago) | N | no fresh catalyst found - live news flow is the ~SEK 452m rights issue (information document 2026-12-21 after the 2026-12-17 EGM approval); no 2026-12-30 announcement explains the +7.34% |
| RS1 | uk | LSE | 742 | -7.71 | -7.65 | -0.06 | GBX | 6.7x | n/a | 804.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-05 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| ORRON | sweden | OMXSTO | 9.27 | +6.67 | +6.67 | +0.00 | SEK | 2.9x | n/a | 8.69 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (OTC:LNDNF) | 2026-11-04 (56d ago) | — | pending catalyst lookup |
| AGLX | norway | OSL | 13.5 | +6.30 | — | — | NOK | 3.9x | n/a | 12.70 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-27 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 34.65 | +6.29 | +6.44 | -0.15 | NOK | 1.5x | n/a | 32.60 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2024-05-30 (944d ago) | — | no catalyst lookup (outside the per-run budget) |
| ANDF | norway | OSL | 29.8 | +6.05 | — | — | NOK | 4.6x | n/a | 28.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-17 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| LYKO_A | sweden | OMXSTO | 127.4 | +4.94 | +7.25 | -2.31 | SEK | 1.9x | n/a | 121.40 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-22 (69d ago) | — | pending catalyst lookup |
| WAS | poland | GPW | 12.95 | +4.86 | +3.24 | +1.62 | PLN | 0.8x | n/a | 12.35 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CALT | italy | MIL | 9.93 | +4.53 | — | — | EUR | 4.1x | n/a | 9.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SBLK | greece | ATHEX | 28.54 | +4.35 | +3.44 | +0.91 | EUR | 2.9x | n/a | 27.35 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-18 (42d ago) | — | pending catalyst lookup |
| S92 | germany | XETR | 54.15 | -4.16 | -3.81 | -0.35 | EUR | 2.2x | n/a | 56.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-12 (48d ago) | — | no catalyst lookup (outside the per-run budget) |
| ANTIN | france | EURONEXT | 7.11 | -3.53 | — | — | EUR | 3.3x | n/a | 7.37 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-09-09 (112d ago) | — | pending catalyst lookup |
| ABVX | france | EURONEXT | 72.35 | -3.40 | — | — | EUR | 1.2x | n/a | 74.90 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-12-14 (16d ago) | — | no catalyst lookup (outside the per-run budget) |
| SER | uk | LSE | 198 | -3.23 | -2.65 | -0.58 | GBX | 1.3x | n/a | 204.60 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-06 (146d ago) | — | no catalyst lookup (outside the per-run budget) |
| GEKTERNA | greece | ATHEX | 42.2 | +3.18 | — | — | EUR | 2.0x | n/a | 40.90 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-09-15 (106d ago) | — | no catalyst lookup (outside the per-run budget) |
| ONT | uk | LSE | 219 | -3.10 | — | — | GBX | 1.3x | n/a | 226.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-19 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMBT | belgium | EURONEXT | 20.8 | +2.97 | — | — | EUR | 1.5x | n/a | 20.20 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-24 (36d ago) | — | pending catalyst lookup |
| DRW8 | germany | XETR | 91.8 | +2.91 | — | — | EUR | 2.7x | n/a | 89.20 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-29 (62d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 12.09 | +2.89 | — | — | EUR | 0.5x | n/a | 11.75 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-05 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| SNT | poland | GPW | 346.2 | -2.75 | — | — | PLN | 2.1x | n/a | 356.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-18 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENA | poland | GPW | 21.46 | -2.72 | — | — | PLN | 1.2x | n/a | 22.06 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-03 (57d ago) | — | no catalyst lookup (outside the per-run budget) |
| JSW | poland | GPW | 27.39 | -2.70 | — | — | PLN | 1.5x | n/a | 28.15 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-19 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 17.32 | -2.59 | — | — | EUR | 1.1x | n/a | 17.78 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-12 (48d ago) | — | pending catalyst lookup |
| AG1 | germany | XETR | 15.86 | -2.52 | — | — | EUR | 1.4x | n/a | 16.27 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-04 (56d ago) | — | pending catalyst lookup |
| AF | france | EURONEXT | 16.145 | +2.51 | — | — | EUR | 1.5x | n/a | 15.75 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-05 (55d ago) | — | pending catalyst lookup |

## US gap path

- Read at 2026-12-31 05:23 ET from 5-minute bars (Yahoo chart API). The 16:00 bell HAS
  been read: the last point is the SETTLED session close (the last 5-minute bar
  at or before 16:00 ET), so the give-back below is the SETTLED OUTCOME - how much
  of the opening move survived the session - and not a mid-session snapshot.
- Read-out timing: this session resumed after the 16:05 ET fire, so the read was made
  at 05:23 ET on 2026-12-31 - after the bell, against the finished 2026-12-30 session.
  The bars are the session's own; only the read clock is late.
- 39 of 39 US names from the 08:00 ET scan are measured here,
  in the scan's own order. 'Pre-mkt % @08:00' is the move the MORNING BOARD
  published, not a live scanner print taken at read time, so this table and the
  morning board reconcile.
- Of the 14 names that opened with a REAL gap (open move at or beyond
  the 2% noise band), 2 have given back more than 25% of it, 2
  more than half, and 2 reversed outright. Median give-back 0.0%, max
  100.0%.
- Across all 39 measured names the count is 16 - the extra
  14 opened inside the noise band, where the give-back cell is the
  helper's arithmetic and not a fade. Those names are marked 'no gap at the open'.
- 25 names had more than a quarter of the PRE-MARKET move already gone at
  the open ('Gone before the bell'): that is what the morning board's gap lost
  BEFORE the session started.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Bell % 16:00 | Give-back % | Gone before the bell % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| JLHL | +36.11 | +50.00 | +17.50 | +48.15 | +77.04 | 0.0 | 0.0 | held | — |
| CYPH | +11.09 | +7.79 | +21.99 | +25.61 | +24.30 | 0.0 | 29.8 | held | — |
| SHAZ | +9.44 | +1.77 | +4.85 | -0.88 | -6.95 | 100.0 | 81.2 | no_move | no gap at the open |
| CRML | +5.74 | +4.43 | -7.66 | -6.94 | -13.16 | 100.0 | 22.8 | reverse | fading in progress; reversed |
| RPD | +4.66 | +1.93 | +9.45 | +7.64 | +5.05 | 0.0 | 58.6 | no_move | no gap at the open |
| AKAM | +3.89 | +3.14 | +5.74 | +5.57 | +2.72 | 13.4 | 19.3 | held | — |
| S | +3.77 | +2.98 | +8.12 | +11.95 | +7.79 | 0.0 | 21.0 | held | — |
| OKTA | +3.76 | +2.27 | +6.78 | +7.63 | +4.76 | 0.0 | 39.6 | held | — |
| RBRK | +3.43 | +2.40 | +8.97 | +10.56 | +10.17 | 0.0 | 30.0 | held | — |
| CRWD | +3.32 | +3.37 | +5.35 | +5.17 | +3.41 | 0.0 | 0.0 | held | — |
| PANW | +3.07 | +1.80 | +4.82 | +4.53 | +3.00 | 0.0 | 41.4 | no_move | no gap at the open |
| BMNR | +3.06 | +3.69 | +2.12 | +0.12 | -1.49 | 100.0 | 0.0 | reverse | fading in progress; reversed |
| FTNT | +2.88 | +1.92 | +3.54 | +4.81 | +3.27 | 0.0 | 33.3 | no_move | no gap at the open |
| IONQ | +2.81 | +3.12 | +4.09 | +5.85 | +6.68 | 0.0 | 0.0 | held | — |
| OLED | +2.77 | +1.10 | +0.31 | -0.78 | -1.05 | 100.0 | 60.3 | no_move | no gap at the open |
| BCO | +2.54 | +0.67 | -0.57 | -2.51 | -4.43 | 100.0 | 73.6 | no_move | no gap at the open |
| NET | +2.48 | +2.57 | +5.82 | +6.61 | +4.90 | 0.0 | 0.0 | held | — |
| FROG | +2.42 | +2.09 | +4.57 | +3.59 | +3.36 | 0.0 | 13.6 | held | — |
| AMBQ | +2.26 | +0.22 | +0.01 | -1.98 | -1.77 | 100.0 | 90.3 | no_move | no gap at the open |
| ANT | +2.20 | +1.72 | +2.74 | +1.23 | +2.07 | 0.0 | 21.8 | no_move | no gap at the open |
| CSCO | +2.13 | +0.96 | +2.31 | +2.93 | +1.80 | 0.0 | 54.9 | no_move | no gap at the open |
| PLBL | +2.11 | +0.90 | -4.96 | — | -10.00 | 100.0 | 57.3 | no_move | no gap at the open |
| BIRK | +2.00 | -0.11 | +1.32 | +0.00 | -1.58 | 0.0 | 100.0 | no_move | no gap at the open |
| BOOT | -2.00 | +0.01 | -0.94 | -1.78 | -2.00 | 100.0 | 100.0 | no_move | no gap at the open |
| SNDK | +2.00 | +1.69 | +2.94 | -0.24 | -1.12 | 100.0 | 15.5 | no_move | no gap at the open |
| ABT | +1.82 | +3.31 | +4.14 | +3.70 | +4.15 | 0.0 | 0.0 | held | — |
| WOLF | +1.78 | +1.20 | +3.80 | +3.24 | +6.41 | 0.0 | 32.6 | no_move | no gap at the open |
| MTSI | +1.68 | +0.82 | +0.67 | -0.41 | -0.60 | 100.0 | 51.2 | no_move | no gap at the open |
| STX | +1.62 | +0.33 | +1.95 | +0.67 | +0.63 | 0.0 | 79.6 | no_move | no gap at the open |
| RGTI | +1.61 | +0.38 | +2.18 | +0.76 | -0.85 | 100.0 | 76.4 | no_move | no gap at the open |
| GLXY | +1.60 | +1.30 | -1.60 | -4.72 | -5.81 | 100.0 | 18.8 | no_move | no gap at the open |
| ALAB | +1.54 | +0.58 | +1.39 | -0.36 | -1.44 | 100.0 | 62.3 | no_move | no gap at the open |
| AVGO | +1.50 | +0.44 | +0.50 | -0.43 | -1.13 | 100.0 | 70.7 | no_move | no gap at the open |
| DK | -1.49 | -0.27 | -1.69 | -2.02 | -2.14 | 0.0 | 81.9 | no_move | no gap at the open |
| UTI | +1.45 | +1.63 | -2.22 | -4.03 | -3.58 | 100.0 | 0.0 | no_move | no gap at the open |
| CBRS | +1.42 | +0.61 | -0.50 | -4.24 | -4.02 | 100.0 | 57.0 | no_move | no gap at the open |
| SO | -1.39 | -0.22 | -0.40 | -0.80 | -0.90 | 0.0 | 84.2 | no_move | no gap at the open |
| GRAL | +1.39 | -0.45 | +0.44 | -0.22 | -1.63 | 0.0 | 100.0 | no_move | no gap at the open |
| AEHR | +1.38 | -2.53 | -0.74 | -3.41 | -3.00 | 0.0 | 100.0 | held | — |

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
- scan_to_settle: 11 rows compared with the 08:00 ET scan, median drift 0.58pp, max 2.51pp, 4 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=27 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 27. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 10 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 1 | 0 | 36d | 0 | 0 |
| finland | 1 | 0 | 55d | 0 | 0 |
| france | 3 | 0 | 55d | 0 | 1 |
| germany | 3 | 0 | 56d | 0 | 0 |
| greece | 3 | 0 | 48d | 0 | 0 |
| italy | 1 | 1 | n/a | 0 | 0 |
| norway | 4 | 0 | 125d | 0 | 0 |
| poland | 4 | 1 | 42d | 0 | 0 |
| sweden | 4 | 0 | 69d | 0 | 0 |
| uk | 3 | 0 | 133d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 28 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 1 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - TPE-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (TPE-C.WA) - a PERMANENT mapping gap, not a source outage

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-30 eu_rows=27 scan_matched=11 scan_to_settle_median_pp=0.5758064516129004 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=1`
