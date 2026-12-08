# Earnings reaction scanner — 2026-12-08

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-08 08:08:11 Tue
- Run type: `scheduled_scan`
- Source: TradingView public screener (`scanner.tradingview.com/<market>/scan`);
  Yahoo chart API as the independent reference-close source.
- Method: 6 passes (US top-200 mcap, US prior-session movers, US pre-market gaps,
  EU/UK movers, ASX movers, APAC/Gulf movers). Volume floor 10,000 on every session-volume
  pass; Pass B2 floors PRE-market volume at 10,000 shares; `country` filter for
  primary listings; exchange drop-list applied.
- artifact_contract: REACTION_ARTIFACT_V3
- settlement_state: every foreign row carries a `Settle` cell - `live` when the row's
  session bar is an in-progress bar, `settled` when it is a completed session. The
  EU/UK session is still OPEN at the 08:00 ET fire (it closes 11:30 ET in winter), so
  its rows read `live`: the move is a mid-session snapshot, not the session's result.
- ref_close_source: yahoo_chart_daily (Yahoo Finance daily chart bars; the base
  every published row is measured against)
- Status: `ok`

## TL;DR

- 0 AMC reactions, 72 pre-market gaps, 142 without extended-hours data; 30 EU/UK and 4 ASX movers, 19 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 14 names (10 up, 4 down); 2 were already a Pass A/B row and are recorded as dedupes, and 12 reached a table.
- Biggest US extended-hours move: COGT PRE_GAP (30.86%).
- Biggest EU/UK move: SSPG (-14.32%, uk).
- Biggest ASX move: MP1 (-14.13%).
- Biggest APAC/Gulf move: DOID (+34.31%, indonesia).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 87 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 32 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  COGT — -30.86%, 3.89% mean absolute daily move over the last 20 completed sessions, 7.9x that average, reference close 39.99 dated 2026-12-04, US access: US-listed, the move now (-30.86%) is larger than the move it follows (-3.80%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  RUSTA — +9.48%, 0.76% mean absolute daily move over the last 20 completed sessions, 12.5x that average, reference close 77.00 dated 2026-12-07, US access: none, the move now (+9.48%) is larger than the move it follows (+0.13%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  CKF — -10.54%, 1.71% mean absolute daily move over the last 20 completed sessions, 6.2x that average, reference close 9.49 dated 2026-12-06, US access: none, the move now (-10.54%) is larger than the move it follows (+0.42%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COGT | NASDAQ | 38.47 | -3.80 | -30.86 | — | 7.9x | n/a | 39.99 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USNA | NYSE | 15.15 | 10.58 | 20.92 | — | 6.3x | n/a | 13.70 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BKV | NYSE | 11.44 | -35.77 | 15.12 | — | 4.4x | n/a | 17.81 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JLHL | NASDAQ | 9.42 | 122.85 | 13.48 | — | 1.1x | n/a | 4.23 | yahoo_chart_daily | 2026-12-04 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| THO | NYSE | 73.34 | -1.35 | -9.34 | — | 5.3x | n/a | 74.34 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-12-08 (0d ago) | PRE_GAP | Y | Q1 FY2027 results (reported 2026-12-08): net sales $2,125.9M (-11.0%), gross margin 11.7% (-170bps), diluted EPS $0.03 vs $0.41, net income attributable to THOR $1.4M (-93.4%); FY2027 guidance net sales $8.5-9.0B and diluted EPS $2.00-3.00, assuming ~270,000 North American industry retail units in CY2027 |
| MEI | NYSE | 9.72 | -4.14 | 8.13 | — | 1.6x | n/a | 10.14 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-09-02 (97d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DBI | NYSE | 4.1 | -2.38 | 7.80 | — | 2.1x | n/a | 4.20 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-12-08 (0d ago) | PRE_GAP | Y | Q3 2026 results (reported 2026-12-08): net sales $755.4M (+0.4%), comparable sales -1.9%, gross margin 45.9% vs 45.1%, adjusted diluted EPS $0.31; FY2026 net sales guidance cut to flat to down 1% from flat to up 1%, adjusted diluted EPS guidance reaffirmed at $0.47-0.52 |
| OLLI | NASDAQ | 92.53 | -1.40 | -7.27 | — | 3.8x | 19.4x revenue RE-RATING | 93.84 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-12-08 (0d ago) | PRE_GAP | Y | Q3 FY2026 results (reported 2026-12-08): net sales $680.2M (+10.8%), comparable store sales +1.1%, diluted EPS $0.80 vs $0.75, 33 new stores opened; FY2026 adjusted diluted EPS guidance raised to $4.63-4.67 from $4.57-4.65 and net sales guidance raised to $2.942-2.949B from $2.928-2.941B |
| TOL | NYSE | 144.64 | -0.63 | -6.62 | — | 4.3x | n/a | 145.56 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-12-07 (1d ago) | PRE_GAP | Y | FY2026 fourth quarter results (reported 2026-12-07): Q4 diluted EPS $4.11 vs consensus $4.86, Q4 net income $381.4M vs $446.7M, home sales gross margin 23.0% vs 25.5%, signed contracts 2,217 homes vs 2,598; first FY2027 guidance 8,500-9,500 deliveries vs 10,484 in FY2026 at a 25.0% adjusted home sales gross margin |
| EIKN | NASDAQ | 5.04 | -13.55 | 6.35 | — | 1.2x | n/a | 5.83 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-12 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TMC | NASDAQ | 2.13 | -7.39 | 5.63 | — | 0.8x | n/a | 2.30 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-12 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 9.91 | -4.34 | 5.45 | — | 1.0x | n/a | 10.36 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-27 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZBIO | NASDAQ | 24.78 | -5.35 | 5.33 | — | 1.9x | n/a | 26.18 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OCUL | NASDAQ | 5.76 | -0.35 | 5.03 | — | 1.5x | n/a | 5.78 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-09 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MOD | NYSE | 189.06 | 32.59 | 4.70 | — | 0.7x | n/a | 142.59 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LIME | NASDAQ | 17.75 | -10.35 | -4.28 | — | 1.1x | n/a | 19.80 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| T | NYSE | 22.98 | 0.35 | -4.00 | — | 4.8x | n/a | 22.90 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-21 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACMR | NASDAQ | 39.7 | -4.61 | 3.83 | — | 0.7x | n/a | 41.62 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 33.72 | -8.12 | 3.68 | — | 0.4x | n/a | 36.70 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-29 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 35.45 | -9.68 | 3.56 | — | 0.5x | n/a | 39.25 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BHVN | NYSE | 15.32 | 6.24 | 3.52 | — | 1.0x | n/a | 14.42 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-29 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALGM | NASDAQ | 29.12 | -5.02 | 3.37 | — | 0.7x | n/a | 30.66 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-29 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 35.17 | -4.82 | 3.36 | — | 0.6x | n/a | 36.95 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-27 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 130.09 | -8.02 | 3.19 | — | 0.5x | n/a | 141.44 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-04 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 131.81 | -6.35 | 3.15 | — | 0.6x | n/a | 140.75 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-20 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 123.58 | -7.19 | 3.09 | — | 0.5x | n/a | 133.15 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-02 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 195.27 | -9.39 | 3.04 | — | 0.4x | n/a | 215.51 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-22 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 7.37 | -8.90 | 3.03 | — | 0.4x | n/a | 8.09 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 42.6 | -8.19 | 3.03 | — | 0.4x | n/a | 46.40 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-22 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SM | NYSE | 31.74 | 7.23 | 2.96 | — | 1.1x | n/a | 29.60 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 40.71 | -7.05 | 2.82 | — | 0.5x | n/a | 43.80 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-06 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFB | NASDAQ | 209.07 | -5.50 | 2.75 | — | 0.6x | n/a | 221.24 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 18.98 | -7.41 | 2.74 | — | 0.5x | n/a | 20.50 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-04 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 45.23 | -5.65 | 2.70 | — | 0.4x | n/a | 47.94 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-10 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRL | NASDAQ | 282.42 | -6.34 | 2.68 | — | 0.6x | n/a | 301.53 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 31.63 | -5.04 | 2.66 | — | 0.5x | n/a | 33.31 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-26 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 428.69 | -4.98 | 2.64 | — | 0.5x | n/a | 451.14 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 60.24 | -7.93 | 2.59 | — | 0.4x | n/a | 65.43 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-22 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ECG | NYSE | 83.79 | -5.21 | 2.58 | — | 0.7x | n/a | 88.40 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MTZ | NYSE | 170.13 | -6.04 | 2.56 | — | 0.6x | n/a | 181.06 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-29 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAON | NASDAQ | 81.51 | 3.91 | 2.55 | — | 0.7x | n/a | 78.44 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-09 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 146.71 | -3.42 | 2.54 | — | 0.5x | n/a | 151.91 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-12-01 (7d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.79 |
| CLS | NYSE | 188.73 | -7.98 | 2.53 | — | 0.5x | n/a | 205.10 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-26 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLEX | NASDAQ | 69.55 | -5.99 | 2.50 | — | 0.5x | n/a | 73.98 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFA | NASDAQ | 169.76 | -5.08 | 2.50 | — | 0.6x | n/a | 178.85 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACCV | NASDAQ | 10.14 | -10.19 | 2.47 | — | 0.3x | n/a | 11.29 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-12 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 29.64 | -5.87 | 2.46 | — | 0.4x | n/a | 31.49 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| META | NASDAQ | 650.6 | 3.98 | 2.43 | — | 1.1x | n/a | 625.70 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-21 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 45.89 | -10.77 | 2.40 | — | 0.3x | n/a | 51.43 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-02 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 221.81 | -5.85 | 2.38 | — | 0.5x | n/a | 235.60 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-27 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KRMN | NYSE | 29.8 | -5.07 | 2.38 | — | 0.5x | n/a | 31.39 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 13.27 | -8.36 | 2.33 | — | 0.3x | n/a | 14.48 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 94.99 | -7.10 | 2.33 | — | 0.4x | n/a | 102.25 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-12-01 (7d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.03 |
| FRVO | NASDAQ | 11.83 | -4.83 | 2.28 | — | 0.4x | n/a | 12.43 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-09 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONTO | NYSE | 178.15 | -5.66 | 2.27 | — | 0.5x | n/a | 188.83 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-09 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 186.61 | -7.36 | 2.27 | — | 0.3x | n/a | 201.43 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-03 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 55.64 | -4.91 | 2.26 | — | 0.5x | n/a | 58.51 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-29 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PL | NYSE | 10.75 | -4.95 | 2.23 | — | 0.6x | n/a | 11.31 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-09-03 (96d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 174.77 | -8.76 | 2.23 | — | 0.5x | n/a | 191.54 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 190.42 | -3.09 | 2.20 | — | 0.5x | n/a | 196.50 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-21 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 7.41 | -13.13 | 2.16 | — | 0.4x | n/a | 8.53 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-12 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 678.12 | -6.73 | 2.14 | — | 0.3x | n/a | 727.08 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-09-30 (69d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LUNR | NASDAQ | 9.87 | -5.73 | 2.13 | — | 0.4x | n/a | 10.47 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-12 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LEU | NYSE | 74.59 | -10.67 | 2.12 | — | 0.5x | n/a | 83.50 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-04 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 93.71 | -7.81 | 2.10 | — | 0.2x | n/a | 101.65 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-12 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 110.47 | -9.93 | 2.07 | — | 0.4x | n/a | 122.65 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-30 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INOD | NASDAQ | 29.5 | -5.92 | 2.07 | — | 0.4x | n/a | 31.36 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-05 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BAH | NYSE | 105.71 | 3.14 | 2.06 | — | 1.0x | n/a | 102.49 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-23 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 17.54 | -5.85 | 2.05 | — | 0.5x | n/a | 18.63 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-11-04 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 13.18 | -9.04 | 2.05 | — | 0.3x | n/a | 14.49 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-07 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 140.18 | -3.76 | 2.01 | — | 0.4x | n/a | 145.65 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FTNT | NASDAQ | 168.39 | -5.53 | 2.00 | — | 0.6x | n/a | 178.25 | yahoo_chart_daily | 2026-12-04 | US-listed | 2026-10-28 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OKLO | NYSE | -6.28 | 1.98 | — | 1.4x | n/a | 19.76 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| VIA | NYSE | -6.97 | 1.97 | — | 2.7x | n/a | 44.63 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SEI | NYSE | -9.96 | 1.96 | — | 2.1x | n/a | 72.71 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GFS | NASDAQ | -5.70 | 1.95 | — | 1.5x | n/a | 38.59 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMRC | NYSE | -7.12 | 1.95 | — | 1.3x | n/a | 23.18 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | -2.47 | 1.92 | — | 0.6x | n/a | 196.05 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| OKTA | NASDAQ | -8.61 | 1.92 | — | 2.0x | n/a | 228.41 | yahoo_chart_daily | 2026-12-04 | US-listed | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.43 |
| CBRS | NASDAQ | -6.72 | 1.89 | — | 0.9x | n/a | 105.36 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | -5.23 | 1.89 | — | 1.0x | n/a | 24.68 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NN | NASDAQ | -4.82 | 1.89 | — | 1.0x | n/a | 10.57 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| HPE | NYSE | -4.87 | 1.89 | — | 1.0x | n/a | 46.22 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CRS | NYSE | -5.50 | 1.88 | — | 1.4x | n/a | 305.38 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FRNM | NASDAQ | -5.82 | 1.87 | — | 1.8x | n/a | 9.63 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DOCN | NYSE | -6.08 | 1.87 | — | 1.1x | n/a | 80.88 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | -2.97 | 1.87 | — | 0.6x | n/a | 321.60 | yahoo_chart_daily | 2026-12-04 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SSPG | uk | LSE | 155.085 | -14.32 | GBX | 6.2x | n/a | 181.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-12-08 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| DUE | germany | XETR | 14.1 | -14.23 | EUR | 7.2x | n/a | 16.44 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-12 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| IDEX | norway | OSL | 12.25 | -10.58 | NOK | 2.1x | n/a | 13.70 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2025-02-27 (649d ago) | — | no catalyst lookup (outside the per-run budget) |
| RUSTA | sweden | OMXSTO | 84.3 | +9.48 | SEK | 12.5x | n/a | 77.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-12-08 (0d ago) | Y | Q2 2026/27 interim report (reported 2026-12-08): sales +15.7%, adjusted EBITDA +25%, margin expansion across all segments and a record ten quarterly store openings |
| IQMX | finland | OMXHEX | 7.98 | -8.70 | EUR | 1.6x | n/a | 8.74 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-05 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| RUG | sweden | OMXSTO | 89.4 | +7.71 | SEK | 7.0x | n/a | 83.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-04 (34d ago) | N | Largest shareholder Madhat bought 60,000 RugVista shares for SEK 5.1M, days after a board member sold shares (8 Dec 2026) |
| ECH | poland | GPW | 5.32 | -7.64 | PLN | 7.7x | n/a | 5.76 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-26 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKA | germany | XETR | 10.345 | -7.34 | EUR | 3.6x | n/a | 11.16 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-12-08 (0d ago) | Y | FY2025/2026 annual report (reported 2026-12-08): thyssenkrupp reports stronger operating performance and progress on its transformation, but projects free cash flow before M&A of up to -EUR700M for the year as sales rise |
| BEKB | belgium | EURONEXT | 45.7 | +7.15 | EUR | 3.6x | n/a | 42.65 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-07-30 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| SEYE | sweden | OMXSTO | 47.2 | +6.98 | SEK | 2.8x | n/a | 44.12 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-17 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| BOKUS | sweden | OMXSTO | 80.8 | +6.60 | SEK | 2.9x | n/a | 75.80 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-10-22 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| OHB | germany | XETR | 192.8 | -6.18 | EUR | 1.9x | n/a | 205.50 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | US line (OTC:OHBTF) | 2026-11-12 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| XPLRA | norway | OSL | 26.35 | +5.82 | NOK | 2.0x | n/a | 24.90 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-12 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 25.32 | +5.76 | EUR | 1.6x | n/a | 23.94 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-09-03 (96d ago) | — | no catalyst lookup (outside the per-run budget) |
| GAW | uk | LSE | 16010 | -5.43 | GBX | 4.8x | n/a | 16930.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-12-08 (0d ago) | Y | Trading update (reported 2026-12-08): core revenue of not less than GBP345.0m for the six months to 29 November 2026 (2025/26: GBP316.1m), licensing revenue of not less than GBP16.0m and profit before tax up at least 6.5% |
| CHG | uk | LSE | 547.5 | -5.11 | GBX | 2.4x | n/a | 577.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-06-02 (189d ago) | — | pending catalyst lookup |
| GIL | germany | XETR | 41.3 | -5.06 | EUR | 7.9x | n/a | 43.50 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| MMT | france | EURONEXT | 12.36 | +4.92 | EUR | 4.9x | n/a | 11.78 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2024-07-23 (868d ago) | — | no catalyst lookup (outside the per-run budget) |
| OCDO | uk | LSE | 285.6 | -4.80 | GBX | 2.1x | n/a | 300.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-07-16 (145d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 131.7 | -4.74 | PLN | 2.1x | n/a | 138.25 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-27 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| AMBU_B | denmark | OMXCOP | 94.45 | -4.60 | DKK | 3.2x | n/a | 99.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | US line (OTC:AMBFF) | 2026-11-05 (33d ago) | N | no fresh catalyst found |
| HUNT | norway | OSL | 22.95 | +4.56 | NOK | 1.0x | n/a | 21.95 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2024-05-30 (922d ago) | — | no catalyst lookup (outside the per-run budget) |
| BITTI | finland | OMXHEX | 35.75 | -4.16 | EUR | 1.4x | n/a | 37.30 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2022-02-10 (1762d ago) | N | no fresh catalyst found |
| REACH | norway | OSL | 5.45 | +3.81 | NOK | 1.1x | n/a | 5.25 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-02-12 (299d ago) | — | no catalyst lookup (outside the per-run budget) |
| ACP | poland | GPW | 244.3 | -3.48 | PLN | 1.6x | n/a | 253.10 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-26 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| BO | denmark | OMXCOP | 11.6 | +3.20 | DKK | 2.3x | n/a | 11.24 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-09-30 (69d ago) | N | no fresh catalyst found |
| SPM | italy | MIL | 5.146 | +3.19 | EUR | 1.5x | n/a | 4.99 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2024-07-24 (867d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 104.4 | +3.06 | EUR | 0.5x | n/a | 101.30 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-18 (20d ago) | — | no catalyst lookup (outside the per-run budget) |
| ANTIN | france | EURONEXT | 7.52 | +3.01 | EUR | 2.6x | n/a | 7.30 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-09-09 (90d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 104.2 | +2.96 | EUR | 0.5x | n/a | 101.20 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | live | none | 2026-11-05 (33d ago) | — | pending catalyst lookup |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MP1 | ASX | 12.09 | -14.13 | AUD | 3.3x | n/a | 14.08 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-08-19 (111d ago) | N | Security incident at Megaport's cloud computing platform; ASX halted trading in MP1 at 1:26pm AEDT on 8 Dec 2026 after a 14% plunge |
| CKF | ASX | 8.49 | -10.54 | AUD | 6.2x | n/a | 9.49 | yahoo_chart_daily | 2026-12-06 | 2026-12-08 | settled | none | 2026-12-07 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| WTC | ASX | 54.87 | -10.39 | AUD | 3.1x | n/a | 61.23 | yahoo_chart_daily | 2026-12-06 | 2026-12-08 | settled | none | 2026-08-25 (105d ago) | N | WiseTech founder Richard White's RealWise extended a Macquarie collar financing arrangement by 22 million shares worth about A$970M; his voting power held at 34.3% (8 Dec 2026) |
| OCL | ASX | 6.75 | +8.87 | AUD | 4.2x | n/a | 6.20 | yahoo_chart_daily | 2026-12-06 | 2026-12-08 | settled | none | 2026-08-26 (104d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DOID | indonesia | IDX | 184 | +34.31 | IDR | 5.4x | n/a | 137.00 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2022-05-23 (1660d ago) | — | no catalyst lookup (outside the per-run budget) |
| FUTR | indonesia | IDX | 226 | +22.83 | IDR | 3.0x | n/a | 184.00 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300809 | china | SZSE | 21.35 | +20.01 | CNY | 3.6x | n/a | 17.79 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-08-29 (101d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300991 | china | SZSE | 25.37 | +20.01 | CNY | 2.7x | n/a | 21.14 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688787 | china | SSE | 111.52 | +20.00 | CNY | 2.6x | n/a | 92.93 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-10-31 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| GOLDTECH | india | BSE | 46.8 | +20.00 | INR | 5.6x | n/a | 39.00 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PCAR | indonesia | IDX | 78 | +14.71 | IDR | 3.2x | n/a | 68.00 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 46.5 | +12.75 | SAR | 1.9x | n/a | 41.24 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| EB5 | singapore | SGX | 2.47 | -8.18 | SGD | 2.5x | n/a | 2.69 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-08-13 (117d ago) | — | no catalyst lookup (outside the per-run budget) |
| MADAME | thailand | SET | 1.6 | +6.67 | THB | 2.2x | n/a | 1.50 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ASTR | thailand | SET | 3.66 | +6.40 | THB | 4.5x | n/a | 3.44 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| III | thailand | SET | 4.66 | +6.39 | THB | 3.0x | n/a | 4.38 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | US line (NASDAQ:CHEC) | 2026-11-12 (26d ago) | N | no fresh catalyst found |
| RYM | newzealand | NZX | 1.63 | +5.16 | NZD | 2.9x | n/a | 1.55 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-11-24 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.32 | +4.76 | SGD | 0.7x | n/a | 1.26 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-10-23 (46d ago) | — | no catalyst lookup (outside the per-run budget) |
| 5E2 | singapore | SGX | 1.32 | +4.76 | SGD | 1.6x | n/a | 1.26 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-07-30 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| NZX | newzealand | NZX | 1.62 | +4.52 | NZD | 2.5x | n/a | 1.55 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-08-19 (111d ago) | N | no fresh catalyst found |
| SUM | newzealand | NZX | 5.76 | +4.16 | NZD | 1.9x | n/a | 5.53 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-08-26 (104d ago) | N | no fresh catalyst found |
| 4082 | ksa | TADAWUL | 7.82 | +3.99 | SAR | 2.2x | n/a | 7.52 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4018 | ksa | TADAWUL | 112.1 | +3.70 | SAR | 1.9x | n/a | 108.10 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-05 (33d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 5 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 153 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=140 mismatch=1 unverified=2 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 110, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.96pp (expected on a live market)
- cross_check mismatches: [{"region": "sweden", "symbol": "ATORX.ST", "tv": 95990.909, "yahoo": -3.909, "delta": 95994.818, "ref_delta_pct": -99.9, "tv_implied_ref": 0.0077, "yahoo_ref": 7.7, "yahoo_date": "2026-12-08", "yahoo_ref_date": "2026-12-07", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=7 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['uk:egreater=2', 'germany:egreater=2', 'france:egreater=4', 'france:less=0', 'netherlands:egreater=1', 'netherlands:less=1', 'belgium:egreater=1', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=3', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=0', 'spain:less=0', 'norway:less=1', 'denmark:egreater=3', 'denmark:less=1', 'finland:egreater=1', 'finland:less=2', 'poland:egreater=0', 'poland:less=3', 'austria:egreater=1', 'austria:less=0', 'greece:egreater=0', 'greece:less=1', 'singapore:egreater=3', 'singapore:less=1', 'newzealand:less=2', 'ksa:less=4']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=14 deduped_against_pass_a_b=2 published=12 (up=10 down=4)
  filter: US venues, market_cap_basic > $200,000,000, close > $2, |premarket_change| >= 5.0%, premarket_volume >= 10,000 shares; two scans (up and down) because a scanner filter is AND-ed
  why it exists: on 2026-11-13 a name that was FLAT in the prior session and is not a $20bn mega-cap fell through Pass A and Pass B, so LFTO (+30.63% on the day) and SBC (+37.64%) were both missed by the routine that exists to catch same-session earnings reactions
  column measurement (2026-11-15, market `america`, US stocks): `premarket_change` and `premarket_volume` are available as BOTH a column and a FILTER (an unknown field returns 200 with zero rows, so the counts are the proof); `gap` also exists but it is the REGULAR SESSION OPEN gap, which is not knowable at the 08:00 ET fire, so `premarket_change` is the column used
  the pre-market volume floor is a DIFFERENT measure from the session-volume floor: at the 08:00 ET fire the regular session has not opened, so `volume` is 0 for every candidate and no session-volume filter is applied to this pass
- volume_floor_note: volume>10000 removes MOST stale-reference rows, but a row can
  still sit on a stale reference when its only volume came from one thin day (verified
  2026-10-26: LSE 50GP cleared the floor on 12,000 shares dated 2026-10-15 while Yahoo
  showed no bar for the scan date). The reference-close cross-check is what catches
  those; rows that fail it are dropped from the tables, not published.
- us_preferred_dropped: 59
- bod_no_extended_hours: 142 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 4 US + 7 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 4 US + 7 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=143) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 1 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "THO", "screener": "2026-12-09", "calendar": "2026-12-08"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 7, calendar 2, asx 0, screener 116. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 20 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 105d | 1 | 1 |
| austria | 1 | 0 | 33d | 0 | 0 |
| belgium | 1 | 0 | 131d | 0 | 0 |
| china | 3 | 1 | 101d | 0 | 0 |
| denmark | 2 | 0 | 69d | 0 | 0 |
| finland | 3 | 0 | 96d | 0 | 0 |
| france | 3 | 0 | 90d | 0 | 1 |
| germany | 4 | 1 | 26d | 1 | 3 |
| india | 1 | 1 | n/a | 0 | 0 |
| indonesia | 3 | 2 | 1660d | 0 | 0 |
| italy | 1 | 0 | 867d | 0 | 0 |
| ksa | 3 | 2 | 33d | 0 | 0 |
| newzealand | 3 | 0 | 104d | 0 | 1 |
| norway | 4 | 0 | 649d | 0 | 1 |
| poland | 3 | 0 | 12d | 0 | 3 |
| singapore | 3 | 0 | 117d | 0 | 0 |
| sweden | 4 | 0 | 34d | 1 | 2 |
| thailand | 3 | 2 | 26d | 0 | 1 |
| uk | 4 | 0 | 145d | 2 | 2 |
| us | 72 | 1 | 35d | 6 | 18 |
- earnings_tiers: fresh=3 near=1 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 23 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'uk': 4, 'germany': 4, 'norway': 4, 'sweden': 4, 'finland': 3, 'poland': 3, 'belgium': 1, 'france': 3, 'denmark': 2, 'italy': 1, 'austria': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'india': 3, 'indonesia': 3, 'china': 3, 'ksa': 3, 'singapore': 3, 'thailand': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — CKKRETAIL.NS: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (CKKRETAIL.NS) - a PERMANENT mapping gap, not a transient failure
  2. yahoo_chart_api.reference_close_unresolved — AURIONPRO.BO: the reference close could not be resolved (429 or a bad body)

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-08 candidates=459 amc_reactions=0 pre_gaps=72 eu_reactions=29 asx_reactions=4 apac_reactions=19 catalyst_lookups=16 bod=142 pass_b2_candidates=14 pass_b2_dedup=2 pass_b2_published=12 earnings_calendar_rows=143 earnings_tiers_fresh=3 earnings_tiers_near=1 earnings_field_stale_rows=1 earnings_dates_catalog=7 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=2 degraded_sources=2`
