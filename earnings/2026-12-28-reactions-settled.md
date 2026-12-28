# Earnings reaction scanner — 2026-12-28 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 4 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-28 12:16:46 Mon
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
- morning_artifact: earnings/2026-12-28-reactions.md
- Status: `degraded`

## TL;DR

- 4 EU/UK rows republished with their SETTLED close and move.
- 4 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.00pp and a maximum of
  0.00pp; 0 of 4 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: IMB (+4.87%, uk).
- US gap path: 76 US names from the 08:00 ET scan carry their pre-market move, their open and the share of the opening move still standing at the read; 21 of the 41 that opened with a real gap have given back more than 25% of it. The US session is open, so this is a mid-session path, not a close.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IMB | uk | LSE | 3835 | +4.87 | +4.87 | -0.00 | GBX | 2.7x | n/a | 3657.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-17 (41d ago) | — | pending catalyst lookup |
| CMCX | uk | LSE | 659 | +3.29 | +3.29 | +0.00 | GBX | 2.5x | n/a | 638.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-26 (32d ago) | — | pending catalyst lookup |
| BTRW | uk | LSE | 293.3 | +2.55 | +2.55 | +0.00 | GBX | 1.6x | n/a | 286.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-09-16 (103d ago) | N | Michael Burry discloses a stake in Barratt Redrow and calls the housebuilder a buy; Barratt closed 2.6% higher in holiday-shortened pre-Christmas trading with the homebuilder index +1.4% (Reuters, 24/12/2026) |
| SER | uk | LSE | 199.2 | -2.54 | -2.54 | -0.00 | GBX | 1.1x | n/a | 204.40 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-08-06 (144d ago) | N | BP North Sea acquisition (up to $3.6bn) funded by a GBP 339m equity raise - 1-for-3 rights issue at 118p opened 21/12/2026 with nil-paid rights (SERN) admitted, deadline 11 Jan 2027 (aNewFN, 23/12/2026) |

## US gap path

- Read at 2026-12-28 12:17 ET from 5-minute bars (Yahoo chart API). The US cash session is
  OPEN at 12:15 ET, so this is a PATH - measured points along the session - and
  never a close. The 16:00 bell has NOT been read: the 'Now %' column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the
  path must be recomputed at the bell before it is read as the settled outcome.
- 76 of 76 US names from the 08:00 ET scan are measured here,
  in the scan's own order. 'Pre-mkt % @08:00' is the move the MORNING BOARD
  published, not a live scanner print taken at read time, so this table and the
  morning board reconcile.
- Of the 41 names that opened with a REAL gap (open move at or beyond
  the 2% noise band), 21 have given back more than 25% of it, 12
  more than half, and 1 reversed outright. Median give-back 40.0%, max
  100.0%.
- Across all 76 measured names the count is 43 - the extra
  22 opened inside the noise band, where the give-back cell is the
  helper's arithmetic and not a fade. Those names are marked 'no gap at the open'.
- 40 names had more than a quarter of the PRE-MARKET move already gone at
  the open ('Gone before the bell'): that is what the morning board's gap lost
  BEFORE the session started.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Gone before the bell % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| CRML | +14.08 | +13.95 | +5.53 | +20.74 | +22.53 | 0.0 | 0.9 | held | — |
| USAR | +9.11 | +10.34 | +7.14 | +7.96 | +9.60 | 7.2 | 0.0 | held | — |
| CYPH | -7.30 | -5.56 | -5.67 | +0.59 | +0.22 | 100.0 | 23.8 | reverse | fading in progress; reversed |
| UAMY | +6.93 | +9.12 | +7.66 | +7.12 | +10.04 | 0.0 | 0.0 | held | — |
| UUUU | +6.52 | +7.41 | +7.82 | +4.89 | +5.56 | 25.0 | 0.0 | held | — |
| BTDR | -6.38 | -6.23 | -3.48 | -0.58 | -1.08 | 82.7 | 2.4 | faded | fading in progress |
| LAES | -6.36 | -6.36 | -5.93 | -4.87 | -5.39 | 15.3 | 0.0 | held | — |
| SMCI | -6.29 | -4.44 | -3.29 | -3.59 | -3.56 | 19.8 | 29.4 | held | — |
| ASST | -6.20 | -5.56 | -1.48 | -0.86 | -0.99 | 82.2 | 10.3 | faded | fading in progress |
| NB | +6.07 | +7.29 | +2.43 | +2.43 | +3.44 | 52.8 | 0.0 | faded | fading in progress |
| BRUN | -6.05 | -6.05 | -1.92 | -4.74 | -3.63 | 40.0 | 0.0 | held | fading in progress |
| XNDU | -5.95 | -4.82 | -5.10 | -3.12 | -2.41 | 50.0 | 19.0 | held | fading in progress |
| ABTC | -5.72 | -4.66 | -3.39 | -5.08 | -4.45 | 4.5 | 18.5 | held | — |
| SHAZ | -5.61 | -5.14 | -3.88 | -3.07 | -2.58 | 49.8 | 8.4 | held | fading in progress |
| IREN | -5.60 | -5.09 | -1.02 | -1.46 | -1.46 | 71.3 | 9.1 | faded | fading in progress |
| AXTI | -5.48 | -4.77 | -5.06 | -5.68 | -5.93 | 0.0 | 13.0 | held | — |
| CBRS | -5.41 | -4.96 | -8.20 | -7.17 | -7.44 | 0.0 | 8.3 | held | — |
| RCAT | +5.30 | +3.69 | +6.56 | +0.61 | +1.64 | 55.6 | 30.4 | faded | fading in progress |
| BLSH | -5.27 | -2.33 | -2.84 | -2.39 | -1.82 | 21.9 | 55.8 | held | — |
| ATER | -5.24 | -1.75 | -16.16 | -23.99 | -23.14 | 0.0 | 66.6 | no_move | no gap at the open |
| DC | -5.20 | -1.42 | -0.83 | -0.35 | -0.03 | 97.9 | 72.7 | no_move | no gap at the open |
| EROC | -5.10 | -3.08 | -4.45 | -3.82 | -3.99 | 0.0 | 39.6 | held | — |
| RGTI | -5.01 | -4.08 | -5.98 | -6.68 | -6.49 | 0.0 | 18.6 | held | — |
| MXL | -4.99 | -2.80 | -0.92 | -2.73 | -3.37 | 0.0 | 43.9 | held | — |
| GLXY | -4.86 | -5.61 | -1.87 | -3.08 | -2.85 | 49.2 | 0.0 | held | fading in progress |
| MP | +4.64 | +3.46 | -0.41 | +1.59 | +2.59 | 25.1 | 25.4 | held | fading in progress |
| CLSK | -4.48 | -3.97 | -0.66 | +0.00 | -0.00 | 100.0 | 11.4 | faded | fading in progress |
| MSTR | -4.37 | -4.28 | -4.34 | -4.57 | -4.17 | 2.6 | 2.1 | held | — |
| SNDK | -4.36 | -4.57 | -2.86 | -0.68 | -1.06 | 76.8 | 0.0 | faded | fading in progress |
| AEHR | -4.32 | -4.48 | -1.78 | -0.97 | -1.26 | 71.9 | 0.0 | faded | fading in progress |
| COIN | -4.21 | -4.41 | -3.95 | -3.96 | -3.88 | 12.0 | 0.0 | held | — |
| AGLT | -4.12 | -1.79 | -5.90 | -6.66 | -5.99 | 0.0 | 56.6 | no_move | no gap at the open |
| BMNR | -4.09 | -3.87 | -2.74 | -2.59 | -2.81 | 27.4 | 5.4 | held | fading in progress |
| TSEM | -4.04 | -2.38 | -2.97 | -2.58 | -2.87 | 0.0 | 41.1 | held | — |
| DELL | -4.01 | -2.48 | -3.16 | -4.15 | -4.33 | 0.0 | 38.2 | held | — |
| SMTC | -3.94 | -1.88 | -2.43 | -2.77 | -2.60 | 0.0 | 52.3 | no_move | no gap at the open |
| PSQL | +3.84 | +0.33 | +1.66 | -5.48 | -6.16 | 100.0 | 91.4 | no_move | no gap at the open |
| FORM | -3.81 | -1.59 | +0.14 | +0.00 | -0.18 | 88.7 | 58.3 | no_move | no gap at the open |
| XE | -3.81 | -3.72 | -4.56 | -3.30 | -2.56 | 31.2 | 2.4 | held | fading in progress |
| MRVL | -3.66 | -2.39 | -1.30 | -1.04 | -1.21 | 49.4 | 34.7 | held | fading in progress |
| WDC | -3.49 | -2.34 | -1.36 | -1.03 | -1.13 | 51.7 | 33.0 | faded | fading in progress |
| STRK | -3.45 | -1.10 | -1.11 | — | -0.26 | 76.4 | 68.1 | no_move | no gap at the open |
| GLW | -3.40 | -1.97 | -0.93 | -0.49 | -0.76 | 61.4 | 42.1 | no_move | no gap at the open |
| STX | -3.39 | -2.67 | -0.56 | +0.01 | -0.17 | 93.6 | 21.2 | faded | fading in progress |
| COHU | -3.27 | -1.39 | +0.90 | -0.06 | -0.19 | 86.3 | 57.5 | no_move | no gap at the open |
| ORCL | -3.17 | -2.45 | -3.24 | -2.77 | -2.89 | 0.0 | 22.7 | held | — |
| RCL | -3.14 | -3.78 | -3.29 | -2.13 | -2.20 | 41.8 | 0.0 | held | fading in progress |
| INTC | -2.87 | -1.95 | -1.21 | +0.21 | -0.11 | 94.4 | 32.1 | no_move | no gap at the open |
| AMD | -2.75 | -1.58 | -1.93 | -1.93 | -2.05 | 0.0 | 42.5 | no_move | no gap at the open |
| KLAC | -2.74 | -1.11 | +0.03 | +0.55 | +0.16 | 100.0 | 59.5 | no_move | no gap at the open |
| MRNA | -2.72 | -3.43 | -7.63 | -8.16 | -8.24 | 0.0 | 0.0 | held | — |
| SA | -2.64 | -2.26 | -2.39 | -3.98 | -3.81 | 0.0 | 14.4 | held | — |
| LRCX | -2.61 | -1.16 | +0.86 | +2.02 | +1.44 | 100.0 | 55.6 | no_move | no gap at the open |
| VSAT | -2.56 | -0.43 | -0.97 | -2.85 | -3.08 | 0.0 | 83.2 | no_move | no gap at the open |
| NET | -2.56 | -0.86 | -1.01 | -1.28 | -1.28 | 0.0 | 66.4 | no_move | no gap at the open |
| GEV | -2.39 | -0.94 | -0.73 | -0.65 | -0.68 | 27.7 | 60.7 | no_move | no gap at the open |
| NVDA | -2.38 | -2.79 | -1.86 | -0.77 | -1.05 | 62.4 | 0.0 | faded | fading in progress |
| AMAT | -2.32 | -1.00 | +0.10 | +1.19 | +0.74 | 100.0 | 56.9 | no_move | no gap at the open |
| SCCO | -2.24 | -1.32 | -0.76 | -0.33 | -0.28 | 78.8 | 41.1 | no_move | no gap at the open |
| AEM | -2.15 | -1.17 | -1.63 | -1.46 | -1.41 | 0.0 | 45.6 | no_move | no gap at the open |
| NEM | -2.03 | -1.41 | -1.37 | -1.21 | -1.04 | 26.2 | 30.5 | no_move | no gap at the open |
| RUN | -1.99 | -1.46 | -0.85 | +0.61 | +0.66 | 100.0 | 26.6 | no_move | no gap at the open |
| ANET | -1.96 | -0.84 | -0.14 | -0.20 | -0.15 | 82.1 | 57.1 | no_move | no gap at the open |
| ETN | -1.84 | -0.68 | -0.73 | +0.21 | +0.10 | 100.0 | 63.0 | no_move | no gap at the open |
| AMPX | -1.83 | -1.70 | -0.97 | -0.18 | +0.49 | 100.0 | 7.1 | no_move | no gap at the open |
| TSLA | -1.80 | -1.17 | -3.35 | -2.78 | -2.87 | 0.0 | 35.0 | no_move | no gap at the open |
| MNST | +1.73 | -0.02 | -0.52 | -0.21 | -0.31 | 0.0 | 100.0 | no_move | no gap at the open |
| U | -1.73 | -0.74 | -0.28 | +0.29 | +0.54 | 100.0 | 57.2 | no_move | no gap at the open |
| PWR | -1.65 | -0.28 | +0.03 | +0.13 | +0.16 | 100.0 | 83.0 | no_move | no gap at the open |
| IBKR | -1.64 | -1.91 | -1.59 | -1.64 | -1.53 | 19.9 | 0.0 | no_move | no gap at the open |
| GOOGL | -1.64 | -1.25 | -1.54 | -1.31 | -1.24 | 0.8 | 23.8 | no_move | no gap at the open |
| ADI | -1.63 | -0.60 | -0.74 | +0.16 | +0.03 | 100.0 | 63.2 | no_move | no gap at the open |
| CAT | -1.63 | -0.90 | -1.04 | -0.23 | -0.37 | 58.9 | 44.8 | no_move | no gap at the open |
| ANT | -1.62 | +0.40 | -0.26 | -1.10 | -1.12 | 100.0 | 100.0 | no_move | no gap at the open |
| GOOG | -1.62 | -1.35 | -1.69 | -1.42 | -1.36 | 0.0 | 16.7 | no_move | no gap at the open |
| GRAL | -1.54 | -1.43 | -0.89 | -2.19 | -2.09 | 0.0 | 7.1 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-27.1
- eu_venue_duplicates_dropped: 2 (rows that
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
- venue_closure: the LSE did NOT trade on 2026-12-28 - Boxing Day fell on
  Saturday 26 December 2026, so the substitute bank holiday is Monday the 28th
  - so the last LSE session is 2026-12-24 and every UK row reports THAT
  session's settled move. Verified on the data: Yahoo carries no 2026-12-28
  daily bar and no 2026-12-28 intraday bar for IMB.L, SER.L, CMCX.L, BTRW.L,
  BP.L, SHEL.L or HSBA.L (7 names), while AAPL carries 98 intraday bars that
  day, which proves the data path was live. The 08:00 ET scan published the
  same 2026-12-24 prints (at 08:00 ET that session had not closed yet), so the
  scan_to_settle drift below is 0.00pp because NO NEW SESSION EXISTED TO
  SETTLE - not because a moving market was re-measured and found exact.
- morning_artifact: found locally
- catalyst_catalog: found locally
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN
  region; the same ticker on another venue is a different company and is not used.
- scan_to_settle: 4 rows compared with the 08:00 ET scan, median drift 0.00pp, max 0.00pp, 0 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=4 mismatch=41 unverified=2 stale_reference=41
- rows_dropped_stale_ref: 41 | rows_dropped_unresolved_ref: 2
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 4. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 1 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| uk | 4 | 0 | 103d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 47 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 2 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - SERN.L: Yahoo carries no prior session for this symbol (1 daily bar(s) in the requested window) - there is no base to measure the move against
  - SHA.DE: Yahoo has no such symbol and no other spelling of this company resolved (SHA.DE) - a PERMANENT mapping gap, not a source outage

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-28 eu_rows=4 scan_matched=4 scan_to_settle_median_pp=0.002622368061252267 catalyst_lookups=14 rows_dropped_stale_ref=41 degraded_sources=1`
