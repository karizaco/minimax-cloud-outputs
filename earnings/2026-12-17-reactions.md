# Earnings reaction scanner — 2026-12-17

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-17 08:14:39 Thu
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

- 0 AMC reactions, 211 pre-market gaps, 117 without extended-hours data; 30 EU/UK and 4 ASX movers, 21 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 60 names (58 up, 2 down); 27 were already a Pass A/B row and are recorded as dedupes, and 33 reached a table.
- Biggest US extended-hours move: MRNA PRE_GAP (22.95%).
- Biggest EU/UK move: WAS (+16.82%, poland).
- Biggest ASX move: SKS (+9.46%).
- Biggest APAC/Gulf move: 9649 (+29.95%, ksa).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 226 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 33 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  MLKN — -18.43%, 2.29% mean absolute daily move over the last 20 completed sessions, 8.0x that average, reference close 16.64 dated 2026-12-15, US access: US-listed, the move now (-18.43%) is larger than the move it follows (-0.54%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  CURY — -12.81%, 1.76% mean absolute daily move over the last 20 completed sessions, 7.3x that average, reference close 139.70 dated 2026-12-16, US access: none, the move now (-12.81%) is larger than the move it follows (+1.82%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  SKS — +9.46%, 3.90% mean absolute daily move over the last 20 completed sessions, 2.4x that average, reference close 6.45 dated 2026-12-15, US access: none, the move now (+9.46%) is larger than the move it follows (+3.20%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MRNA | NASDAQ | 220.83 | 1.01 | 22.95 | — | 6.6x | n/a | 218.63 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-06 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MLKN | NASDAQ | 16.55 | -0.54 | -18.43 | — | 8.0x | n/a | 16.64 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-16 (1d ago) | PRE_GAP | Y | Q2 FY2027 (quarter ended 28 Nov 2026): net sales $940.1m, -1.6% y/y, diluted EPS $0.30 vs $0.35, with the miss on soft orders; EPS met the low end of guidance but the FY2027 outlook was lowered and cost cuts announced (reported 2026-12-16) |
| IBRX | NASDAQ | 3.785 | -4.90 | 10.83 | — | 3.0x | n/a | 3.98 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TEM | NASDAQ | 58.37 | 6.30 | 9.65 | — | 2.7x | n/a | 54.91 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SLS | NASDAQ | 10.72 | -5.80 | 9.61 | — | 1.4x | n/a | 11.38 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MEI | NYSE | 5.67 | -0.18 | 8.96 | — | 1.0x | n/a | 5.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-09 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BRUN | NASDAQ | 2.96 | 11.28 | 8.45 | — | 0.9x | n/a | 2.66 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARQQ | NASDAQ | 13.97 | -11.30 | 8.12 | — | 0.7x | n/a | 15.75 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-17 (0d ago) | PRE_GAP | Y | FY2026 results (year ended 30 Sep 2026): revenue $990,000 vs $530,000 in FY2025, across 15 contracts; the print confirmed the preliminary range given on 8 October 2026 (reported 2026-12-17) |
| ASST | NASDAQ | 8.15 | -1.09 | 8.10 | — | 1.2x | n/a | 8.24 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-06 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KMX | NYSE | 49.42 | 2.85 | 7.85 | — | 3.6x | n/a | 48.05 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-17 (0d ago) | PRE_GAP | Y | Q3 FY2027 (quarter ended 30 Nov 2026): net revenue +15.3%, $6.7bn; combined retail and wholesale unit sales +13.4%, 337,084 units; adj EPS $0.76 vs $0.52 a year ago; FY2027 retail unit margin outlook improved (less than $150 per unit, previously less than $200) and EPP margin outlook raised (about $60 per unit, previously $35) (reported 2026-12-17) |
| BMNR | NYSE | 10.66 | -1.84 | 7.79 | — | 1.6x | n/a | 10.86 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SSNC | NASDAQ | 74.72 | 1.22 | 7.71 | — | 6.5x | n/a | 73.82 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-22 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 12.29 | 3.80 | 7.65 | — | 1.1x | n/a | 11.84 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LEN | NYSE | 69.93 | -2.14 | -7.62 | — | 3.4x | n/a | 71.46 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-16 (1d ago) | PRE_GAP | Y | Q4 FY2026: adjusted EPS $0.79 vs the $1.43 FactSet consensus, with revenue, deliveries, new orders and gross margin down y/y; the CEO said the housing market 'continued to materially deteriorate' (reported 2026-12-16) |
| SBET | NASDAQ | 3.81 | -2.31 | 7.35 | — | 1.8x | n/a | 3.90 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 6.92 | 3.59 | 7.23 | — | 1.1x | n/a | 6.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRD | NASDAQ | 51.31 | -7.90 | 7.19 | — | 2.2x | n/a | 55.71 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTDR | NASDAQ | 2.97 | 5.69 | 7.10 | — | 0.7x | n/a | 2.81 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 11 | 6.08 | 7.00 | — | 1.0x | n/a | 10.37 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-07 (71d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ATEX | NASDAQ | 99.13 | -4.11 | 6.99 | — | 1.3x | n/a | 103.38 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TWST | NASDAQ | 115.91 | 14.38 | 6.98 | — | 1.7x | n/a | 101.34 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICHR | NASDAQ | 29.51 | 18.51 | 6.74 | — | 1.1x | n/a | 24.90 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAR | NASDAQ | 4.46 | -4.90 | 6.72 | — | 1.0x | n/a | 4.69 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACN | NYSE | 220.9 | -3.02 | 6.70 | — | 2.5x | 3.5x EPS | 227.78 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-17 (0d ago) | PRE_GAP | Y | Q1 FY2027 (quarter ended 30 Nov 2026): revenue $19.44bn beat, bookings $21.5bn, GAAP diluted EPS $4.06, +15% y/y; FY2027 revenue growth guidance unchanged at 3-6% in local currency but FY2027 diluted EPS guidance cut from $14.39-$14.81 to $14.11-$14.53 on currency (ex-FX unchanged) (reported 2026-12-17) |
| MSTR | NASDAQ | 53.63 | -5.51 | 6.68 | — | 1.2x | n/a | 56.76 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FORM | NASDAQ | 77.47 | 5.89 | 6.62 | — | 1.4x | n/a | 73.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DNA | NYSE | 6.37 | 2.74 | 6.59 | — | 1.6x | n/a | 6.20 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONTO | NYSE | 175.66 | 6.36 | 6.58 | — | 1.4x | n/a | 165.15 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 137.01 | 8.06 | 6.55 | — | 1.2x | n/a | 126.79 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-20 (58d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVI | NASDAQ | 7.51 | 9.96 | 6.52 | — | 1.8x | n/a | 6.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVAX | NASDAQ | 6.94 | -3.48 | 6.48 | — | 3.0x | n/a | 7.19 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMTC | NASDAQ | 115.51 | 7.79 | 6.43 | — | 1.0x | n/a | 107.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-23 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 48.25 | 12.03 | 6.36 | — | 0.9x | n/a | 43.07 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-22 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARRY | NASDAQ | 3.8 | -0.78 | 6.32 | — | 1.6x | n/a | 3.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RXRX | NASDAQ | 2.69 | 0.00 | 6.30 | — | 1.5x | n/a | 2.69 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 37.95 | 7.45 | 6.06 | — | 1.1x | n/a | 35.32 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-06 (72d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 47.16 | 14.35 | 6.02 | — | 0.8x | n/a | 41.24 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRML | NASDAQ | 2.17 | 0.93 | 5.99 | — | 0.9x | n/a | 2.15 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-09-25 (83d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UMAC | AMEX | 9.65 | -0.62 | 5.80 | — | 0.8x | n/a | 9.71 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 66.17 | 11.96 | 5.79 | — | 0.9x | n/a | 59.10 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-22 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 57.2 | 4.08 | 5.77 | — | 0.9x | n/a | 54.96 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 207.41 | 10.44 | 5.73 | — | 0.8x | n/a | 187.80 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INOD | NASDAQ | 29.74 | 3.88 | 5.68 | — | 1.4x | n/a | 28.63 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASTS | NASDAQ | 23.02 | 0.17 | 5.65 | — | 1.3x | n/a | 22.98 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 192.02 | 7.78 | 5.60 | — | 0.8x | n/a | 178.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-22 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 4.35 | 0.93 | 5.52 | — | 0.9x | n/a | 4.31 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 48.63 | 12.15 | 5.51 | — | 0.7x | n/a | 43.36 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 35.26 | 11.30 | 5.50 | — | 0.7x | n/a | 31.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PURR | NASDAQ | 7.61 | 0.00 | 5.47 | — | 1.1x | n/a | 7.61 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SECZ | NYSE | 4.58 | -5.76 | 5.46 | — | 1.1x | n/a | 4.86 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CELC | NASDAQ | 62.59 | -4.54 | 5.45 | — | 1.3x | n/a | 65.57 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HBM | NYSE | 17.68 | 0.91 | 5.43 | — | 1.6x | n/a | 17.52 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 22.1 | 5.64 | 5.43 | — | 0.9x | n/a | 20.92 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 26.37 | 3.41 | 5.42 | — | 0.9x | n/a | 25.50 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 237.69 | 9.07 | 5.39 | — | 1.0x | n/a | 217.92 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRCL | NYSE | 40.71 | -0.15 | 5.38 | — | 1.4x | n/a | 40.77 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | 7.3 | 5.49 | 5.34 | — | 0.9x | n/a | 6.92 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACMR | NASDAQ | 38.47 | 6.57 | 5.33 | — | 1.0x | n/a | 36.10 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 10.06 | 9.23 | 5.32 | — | 0.8x | n/a | 9.21 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-06 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 155.24 | 11.50 | 5.32 | — | 0.8x | n/a | 139.23 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 184.87 | 7.94 | 5.30 | — | 1.0x | n/a | 171.27 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-21 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 181.13 | 7.67 | 5.27 | — | 1.1x | n/a | 168.22 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 38.02 | 11.99 | 5.21 | — | 0.9x | n/a | 33.95 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 16.74 | 2.83 | 5.20 | — | 1.1x | n/a | 16.28 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HOOD | NASDAQ | 64.6 | 1.05 | 5.19 | — | 1.5x | n/a | 63.93 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 137.1 | 11.30 | 5.18 | — | 0.8x | n/a | 123.18 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHLS | NASDAQ | 6.57 | 0.00 | 5.18 | — | 1.2x | n/a | 6.57 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 230.11 | 13.12 | 5.17 | — | 1.0x | n/a | 203.42 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-26 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 33.25 | 4.82 | 5.15 | — | 0.9x | n/a | 31.72 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COIN | NASDAQ | 86.57 | -4.13 | 5.12 | — | 1.1x | n/a | 90.30 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIAV | NASDAQ | 33.27 | 6.09 | 5.11 | — | 1.1x | n/a | 31.36 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCN | NYSE | 78.06 | 5.30 | 5.05 | — | 1.0x | n/a | 74.13 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 92.01 | 11.87 | 5.02 | — | 0.7x | n/a | 82.25 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 140.91 | 6.18 | 5.02 | — | 1.0x | n/a | 132.71 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 567.56 | 11.14 | 5.01 | — | 0.9x | n/a | 510.69 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | 24.38 | 7.64 | 5.00 | — | 1.0x | n/a | 22.65 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONDS | NASDAQ | 3.73 | 2.75 | 5.00 | — | 1.3x | n/a | 3.63 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADRX | NASDAQ | 15.26 | 10.10 | -4.98 | — | 0.9x | n/a | 13.86 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 93.4 | 9.15 | 4.93 | — | 0.6x | n/a | 85.57 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RMBS | NASDAQ | 87.92 | 7.47 | 4.92 | — | 0.9x | n/a | 81.81 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-26 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 121.16 | 11.88 | 4.91 | — | 0.9x | n/a | 108.29 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-18 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 30.98 | 6.98 | 4.91 | — | 0.9x | n/a | 28.96 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-26 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLEX | NASDAQ | 81.51 | 9.15 | 4.90 | — | 0.9x | n/a | 74.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBQ | NYSE | 45.21 | 11.85 | 4.87 | — | 0.9x | n/a | 40.42 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 123.28 | 3.41 | 4.85 | — | 0.9x | n/a | 119.22 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-17 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 347.8 | 11.06 | 4.83 | — | 0.9x | n/a | 313.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-22 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RDW | NYSE | 5.59 | -4.12 | 4.81 | — | 0.9x | n/a | 5.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STDN | NYSE | 7.15 | -3.51 | 4.76 | — | 1.0x | n/a | 7.41 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 27.97 | 16.49 | 4.76 | — | 0.5x | n/a | 24.01 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-16 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALGM | NASDAQ | 30.54 | 9.74 | 4.72 | — | 0.9x | n/a | 27.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAMT | NASDAQ | 86.65 | 4.55 | 4.70 | — | 1.2x | n/a | 82.88 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRL | NASDAQ | 299.15 | 5.20 | 4.63 | — | 0.9x | n/a | 284.35 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 630.44 | 7.72 | 4.62 | — | 0.8x | n/a | 585.28 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABSI | NASDAQ | 7.87 | 14.81 | 4.57 | — | 0.7x | n/a | 6.86 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MTSI | NASDAQ | 247.8 | 7.10 | 4.52 | — | 0.8x | n/a | 231.37 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 92.63 | 9.87 | 4.50 | — | 0.7x | n/a | 84.31 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-01 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 304.9 | 5.09 | 4.49 | — | 0.9x | n/a | 290.13 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LGN | NASDAQ | 37.77 | 8.85 | 4.45 | — | 0.9x | n/a | 34.70 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 21.64 | 6.08 | 4.44 | — | 0.7x | n/a | 20.40 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLY | NASDAQ | 17.85 | -5.20 | 4.43 | — | 1.1x | n/a | 18.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEIS | NASDAQ | 219.28 | 5.15 | 4.37 | — | 1.0x | n/a | 208.54 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FIGR | NASDAQ | 25.13 | -3.53 | 4.34 | — | 1.0x | n/a | 26.05 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXG | NASDAQ | 71.67 | 17.47 | 4.31 | — | 1.0x | n/a | 61.01 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SANM | NASDAQ | 172.57 | 7.41 | 4.30 | — | 1.0x | n/a | 160.66 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BETA | NYSE | 14.21 | -6.51 | 4.29 | — | 1.0x | n/a | 15.20 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHU | NASDAQ | 41.24 | 7.85 | 4.27 | — | 0.9x | n/a | 38.24 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MKSI | NASDAQ | 205.33 | 6.82 | 4.22 | — | 0.9x | n/a | 192.22 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLIC | NASDAQ | 59.41 | 6.91 | 4.20 | — | 0.9x | n/a | 55.57 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-18 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMSC | NASDAQ | 24.81 | 5.89 | 4.19 | — | 0.8x | n/a | 23.43 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 361.38 | 10.65 | 4.18 | — | 0.7x | n/a | 326.59 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTAP | NASDAQ | 177.62 | 4.67 | 4.15 | — | 1.1x | n/a | 169.69 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-01 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1382.66 | 7.99 | 4.15 | — | 0.7x | n/a | 1280.33 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 105.59 | 6.48 | 4.11 | — | 0.9x | n/a | 99.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 6.59 | 4.94 | 4.10 | — | 0.6x | n/a | 6.28 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 16.91 | -5.16 | 4.08 | — | 0.9x | n/a | 17.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 159.15 | 6.70 | 4.00 | — | 0.8x | n/a | 149.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-01 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ECG | NYSE | 86.06 | 6.14 | 4.00 | — | 1.0x | n/a | 81.08 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIEN | NYSE | 279.42 | 13.68 | 3.99 | — | 0.7x | n/a | 245.79 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-10 (7d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-10 (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.77 |
| AMD | NASDAQ | 454.45 | 9.30 | 3.99 | — | 0.7x | n/a | 415.79 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POWI | NASDAQ | 43.18 | 7.63 | 3.98 | — | 0.9x | n/a | 40.12 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCCO | NYSE | 133.9 | 0.68 | 3.96 | — | 1.5x | n/a | 133.00 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-21 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLNC | NASDAQ | 6.26 | 16.14 | 3.85 | — | 0.6x | n/a | 5.39 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-23 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 322.7 | 8.18 | 3.77 | — | 0.6x | n/a | 298.30 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-24 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 8.74 | -3.96 | 3.76 | — | 0.6x | n/a | 9.10 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-16 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVEX | NYSE | 16.05 | -4.63 | 3.74 | — | 0.7x | n/a | 16.83 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-11 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ILMN | NASDAQ | 224.83 | 6.72 | 3.63 | — | 1.2x | n/a | 210.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LBRT | NYSE | 11.29 | 7.93 | 3.63 | — | 0.7x | n/a | 10.46 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-21 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 8.3 | -3.94 | 3.63 | — | 0.6x | n/a | 8.64 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRVO | NASDAQ | 16.55 | 22.59 | 3.63 | — | 0.5x | n/a | 13.50 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 7.45 | 4.93 | 3.62 | — | 0.5x | n/a | 7.10 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMCI | NASDAQ | 23.04 | 9.25 | 3.52 | — | 0.7x | n/a | 21.09 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVT | NYSE | 115.46 | 5.63 | 3.51 | — | 1.0x | n/a | 109.31 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-30 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MWH | NASDAQ | 27.65 | 4.70 | 3.47 | — | 0.9x | n/a | 26.41 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 767.07 | 8.63 | 3.47 | — | 0.9x | n/a | 706.16 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTSK | NASDAQ | 35.68 | 4.79 | 3.42 | — | 0.7x | n/a | 34.05 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-02 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDNA | NASDAQ | 87.45 | 7.04 | 3.39 | — | 1.0x | n/a | 81.70 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LASR | NASDAQ | 41.5 | 7.07 | 3.35 | — | 0.6x | n/a | 38.76 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SEI | NYSE | 64.44 | 7.44 | 3.35 | — | 0.6x | n/a | 59.98 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBA | NASDAQ | 33.02 | 4.99 | 3.33 | — | 0.6x | n/a | 31.45 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-24 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRK | NYSE | 134.27 | -1.23 | 3.33 | — | 2.6x | n/a | 135.94 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 112.42 | 3.79 | 3.33 | — | 0.8x | n/a | 108.32 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-14 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-14 (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.56 |
| ON | NASDAQ | 64.65 | 6.67 | 3.33 | — | 0.7x | n/a | 60.61 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 204.11 | 7.16 | 3.28 | — | 0.9x | n/a | 190.48 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVMI | NASDAQ | 311.65 | 5.18 | 3.26 | — | 0.8x | n/a | 296.30 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ECO | NYSE | 76.36 | 4.79 | 3.25 | — | 1.1x | n/a | 72.87 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-11 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AG | NYSE | 10.48 | -10.96 | 3.24 | — | 1.0x | n/a | 11.77 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARHS | NASDAQ | 10.56 | 7.65 | 3.22 | — | 1.0x | n/a | 9.81 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TRVI | NASDAQ | 15.32 | 5.44 | 3.20 | — | 1.0x | n/a | 14.53 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | 73.61 | 4.57 | 3.18 | — | 0.9x | n/a | 70.39 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GFS | NASDAQ | 37.59 | 4.56 | 3.11 | — | 0.8x | n/a | 35.95 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ETN | NYSE | 315.24 | 2.91 | 3.09 | — | 1.0x | n/a | 306.34 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| METAM | NASDAQ | 53.92 | 2.67 | 3.04 | — | 1.4x | n/a | 52.52 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-21 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 113.48 | 6.27 | 3.04 | — | 0.5x | n/a | 106.78 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-30 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FFIV | NASDAQ | 436.95 | 6.40 | 2.99 | — | 0.9x | n/a | 410.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CVI | NYSE | 23.58 | -4.46 | 2.97 | — | 1.2x | n/a | 24.68 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 131.4 | 1.69 | 2.97 | — | 0.6x | n/a | 129.22 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | 363.56 | -0.72 | 2.95 | — | 0.9x | n/a | 366.18 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-21 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 170.5 | 8.47 | 2.94 | — | 0.5x | n/a | 157.19 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SVM | AMEX | 6.8 | -3.27 | 2.94 | — | 0.9x | n/a | 7.03 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PWR | NYSE | 606.01 | 4.25 | 2.94 | — | 0.8x | n/a | 581.31 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DAVE | NASDAQ | 233.56 | 5.19 | 2.93 | — | 0.8x | n/a | 222.04 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PDFS | NASDAQ | 35.97 | 6.04 | 2.89 | — | 0.6x | n/a | 33.92 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CEG | NASDAQ | 252 | 4.01 | 2.86 | — | 0.9x | n/a | 242.28 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VLO | NYSE | 333.48 | 1.92 | 2.83 | — | 1.9x | n/a | 327.20 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-22 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGX | NYSE | 327.36 | 6.97 | 2.79 | — | 0.7x | n/a | 306.03 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-03 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | 235.13 | 1.46 | 2.75 | — | 0.7x | n/a | 231.75 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-23 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XENE | NASDAQ | 52.86 | 24.88 | 2.72 | — | 1.0x | n/a | 42.33 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NXPI | NASDAQ | 252.66 | 4.55 | 2.71 | — | 0.7x | n/a | 241.66 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-27 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNOW | NYSE | 280.84 | -0.39 | 2.69 | — | 0.8x | n/a | 281.93 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-02 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 801.79 | 7.87 | 2.66 | — | 0.4x | n/a | 743.26 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-17 (0d ago) | PRE_GAP | N | no earnings headline yet - Micron's fiscal Q1 2027 results are due after today's US close (16:00 ET), so the pre-market move is not an earnings reaction; the pre-market bid sits in a chip-sector rally (Reuters: Wall St futures advance as chips extend the rally, 2026-12-17) after an Apple agreement worth about $8.5bn of financial commitments (2026-12-16), while Wells Fargo downgraded to Equal Weight with an $860 price target |
| ADI | NASDAQ | 339.24 | 4.97 | 2.64 | — | 0.6x | n/a | 323.19 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-24 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 348.51 | 1.45 | 2.63 | — | 0.5x | n/a | 343.54 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 455.27 | 3.56 | 2.62 | — | 0.7x | n/a | 439.64 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-18 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| Q | NYSE | 110.11 | 7.20 | 2.62 | — | 0.7x | n/a | 102.71 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLXS | NASDAQ | 193.16 | 5.06 | 2.61 | — | 0.8x | n/a | 183.86 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WGS | NASDAQ | 52.64 | 6.28 | 2.60 | — | 0.5x | n/a | 49.53 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 53.65 | 4.54 | 2.58 | — | 0.5x | n/a | 51.32 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RKLB | NASDAQ | 53.79 | -5.66 | 2.57 | — | 0.6x | n/a | 57.02 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GNRC | NYSE | 218.45 | 6.52 | 2.54 | — | 0.8x | n/a | 205.07 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KKR | NYSE | 85.97 | 1.09 | 2.54 | — | 1.4x | n/a | 85.04 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTRA | NASDAQ | 326.09 | 9.63 | 2.53 | — | 0.8x | n/a | 297.44 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HAFN | NYSE | 9.14 | 4.82 | 2.52 | — | 1.1x | n/a | 8.72 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-18 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PTEN | NASDAQ | 9.58 | 6.68 | 2.51 | — | 0.8x | n/a | 8.98 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 544.63 | 3.05 | 2.47 | — | 1.0x | n/a | 528.50 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXN | NASDAQ | 273.26 | 5.49 | 2.46 | — | 0.6x | n/a | 259.04 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-21 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CYTK | NASDAQ | 48.41 | -3.06 | 2.44 | — | 0.8x | n/a | 49.94 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLF | NYSE | 10.72 | 5.41 | 2.43 | — | 0.7x | n/a | 10.17 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-19 (59d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 165 | -1.18 | 2.42 | — | 0.9x | n/a | 166.97 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNPS | NASDAQ | 451.12 | 0.87 | 2.41 | — | 0.7x | n/a | 447.22 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-08 (9d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HLIT | NASDAQ | 10.5 | 4.58 | 2.38 | — | 0.6x | n/a | 10.04 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVT | NASDAQ | 75.48 | 4.99 | 2.34 | — | 0.8x | n/a | 71.89 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QCOM | NASDAQ | 157.21 | 7.69 | 2.32 | — | 0.6x | n/a | 145.98 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-04 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JBL | NYSE | 287.42 | 20.99 | 2.32 | — | 0.6x | n/a | 237.56 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-12-16 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-16 (Nasdaq earnings calendar; no headline lookup), consensus EPS $3.54 |
| AZTA | NASDAQ | 48.87 | 6.40 | 2.31 | — | 0.9x | n/a | 45.93 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-10 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXK | NYSE | 7.79 | 16.27 | 2.25 | — | 0.5x | n/a | 6.70 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WFC | NYSE | 74.24 | 1.38 | 2.24 | — | 1.9x | n/a | 73.23 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-13 (65d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DHT | NYSE | 20.5 | 5.02 | 2.20 | — | 1.0x | n/a | 19.52 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-09 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ATEN | NYSE | 39.71 | 4.67 | 2.19 | — | 0.7x | n/a | 37.94 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SSMR | NYSE | 11.99 | -3.62 | 2.17 | — | 0.4x | n/a | 12.44 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NOW | NYSE | 75.91 | -1.76 | 2.16 | — | 1.0x | n/a | 77.27 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLTR | NASDAQ | 182.96 | 2.81 | 2.15 | — | 0.7x | n/a | 177.96 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-02 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 10.28 | -4.10 | 2.14 | — | 0.3x | n/a | 10.72 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-16 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VVVV | NYSE | 17.82 | 8.72 | 2.13 | — | 0.4x | n/a | 16.39 | yahoo_chart_daily | 2026-12-15 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LMND | NYSE | 40.15 | 6.19 | 2.12 | — | 0.6x | n/a | 37.81 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-05 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOG | NASDAQ | 261.96 | 1.17 | 2.10 | — | 1.0x | n/a | 258.92 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOGL | NASDAQ | 266 | 1.31 | 2.09 | — | 1.0x | n/a | 262.57 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-28 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KOD | NASDAQ | 132.735 | 7.84 | 2.08 | — | 0.7x | n/a | 123.09 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UPST | NASDAQ | 16.46 | 5.58 | 2.07 | — | 0.7x | n/a | 15.59 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-03 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EPD | NYSE | 35.84 | 1.33 | 2.06 | — | 1.8x | n/a | 35.37 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-29 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QXO | NYSE | 10.21 | -3.77 | 2.06 | — | 0.5x | n/a | 10.61 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-11-12 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDNS | NASDAQ | 307.23 | 1.64 | 2.04 | — | 0.8x | n/a | 302.26 | yahoo_chart_daily | 2026-12-15 | US-listed | 2026-10-26 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FTNT | NASDAQ | 1.47 | 1.96 | — | 0.4x | n/a | 171.60 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BLBD | NASDAQ | -3.36 | 1.95 | — | 0.9x | n/a | 38.13 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IBM | NYSE | 0.80 | 1.95 | — | 0.4x | n/a | 265.64 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 3.07 | 1.93 | — | 0.9x | n/a | 349.95 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IBKR | NASDAQ | 1.34 | 1.90 | — | 0.6x | n/a | 75.14 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FSLY | NASDAQ | 4.63 | 1.87 | — | 0.9x | n/a | 18.81 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CRL | NYSE | 5.46 | 1.84 | — | 2.3x | n/a | 321.22 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | -0.18 | 1.80 | — | 0.1x | n/a | 103.05 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GS | NYSE | 2.48 | 1.79 | — | 1.2x | n/a | 773.76 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPCX | NASDAQ | -1.37 | 1.75 | — | 0.4x | n/a | 149.25 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BEAM | NASDAQ | -3.99 | 1.75 | — | 1.1x | n/a | 28.05 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MS | NYSE | 1.97 | 1.70 | — | 1.1x | n/a | 158.24 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BKV | NYSE | -12.05 | 1.69 | — | 2.6x | n/a | 10.79 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| EMR | NYSE | 4.38 | 1.68 | — | 2.0x | n/a | 150.33 | yahoo_chart_daily | 2026-12-15 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RH | NYSE | 4.66 | 1.68 | — | 1.0x | n/a | 56.38 | yahoo_chart_daily | 2026-12-15 | US-listed | — | Q4 2026 results, report date 2026-12-10 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.67 |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WAS | poland | GPW | 12.85 | +16.82 | PLN | 3.3x | n/a | 11.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| SIVE | sweden | OMXSTO | 14 | +15.13 | SEK | 2.6x | n/a | 12.16 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-30 (17d ago) | — | no catalyst lookup (outside the per-run budget) |
| CURY | uk | LSE | 121.8 | -12.81 | GBX | 7.3x | n/a | 139.70 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-12-17 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| ONT | uk | LSE | 230.8 | +10.85 | GBX | 4.9x | n/a | 208.20 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-08-19 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 12.42 | +8.85 | EUR | 1.2x | n/a | 11.41 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-05 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| TPRO | italy | MIL | 20.04 | +8.79 | EUR | 2.6x | n/a | 18.42 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-08-05 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| AQ | sweden | OMXSTO | 250.8 | +8.76 | SEK | 4.1x | n/a | 230.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-10-15 (63d ago) | — | no catalyst lookup (outside the per-run budget) |
| NANEXA | sweden | OMXSTO | 9.98 | +7.89 | SEK | 5.6x | n/a | 9.25 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2024-02-20 (1031d ago) | — | no catalyst lookup (outside the per-run budget) |
| PFS0 | germany | XETR | 67.1 | +7.53 | EUR | 3.1x | n/a | 62.40 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-18 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 111.25 | +7.38 | EUR | 1.7x | n/a | 103.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-18 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASM | netherlands | EURONEXT | 650.2 | +7.26 | EUR | 2.4x | n/a | 606.20 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | US line (OTC:ASMXF) | 2026-10-27 (51d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAVE | france | EURONEXT | 45 | +7.14 | EUR | 4.8x | n/a | 42.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-12-02 (15d ago) | — | no catalyst lookup (outside the per-run budget) |
| VRC | poland | GPW | 147.8 | +7.10 | PLN | 4.6x | n/a | 138.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-16 (31d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAF | germany | XETR | 51.15 | +7.10 | EUR | 2.0x | n/a | 47.76 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-04 (43d ago) | N | no company release today - Siltronic advances with the same European chip/tech rebound (Reuters, 2026-12-17); the FY2026 sales outlook was last raised on 2026-11-04 (flat versus the previous year instead of a low-to-mid single-digit decline) |
| RPI | uk | LSE | 555 | +7.04 | GBX | 2.1x | n/a | 518.50 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-09-24 (84d ago) | — | no catalyst lookup (outside the per-run budget) |
| SMDS | uk | LSE | 156.771 | +6.95 | GBX | 1.4x | n/a | 146.58 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-09-02 (106d ago) | — | no catalyst lookup (outside the per-run budget) |
| MYCR | sweden | OMXSTO | 315.6 | +6.69 | SEK | 3.2x | n/a | 295.80 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-10-22 (56d ago) | N | second order for a Prexision 8000 Evo mask writer from an existing customer in Asia, USD 48-52m, delivery planned for Q2 2028 (Mycronic press release, 2026-12-17 08:00 CET) |
| HUBN | switzerland | SIX | 174.2 | +6.48 | CHF | 2.5x | n/a | 163.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-08-18 (121d ago) | — | no catalyst lookup (outside the per-run budget) |
| OPTIMA | greece | ATHEX | 14.96 | +6.40 | EUR | 3.0x | n/a | 14.06 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-11 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| EVN | austria | VIE | 27.75 | -6.25 | EUR | 7.2x | n/a | 29.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-12-17 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| AIXA | germany | XETR | 30.42 | +6.18 | EUR | 1.7x | n/a | 28.65 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-10-29 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELG | germany | XETR | 118.6 | +6.08 | EUR | 2.0x | n/a | 111.80 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-10 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| BO | denmark | OMXCOP | 10.66 | -6.00 | DKK | 3.7x | n/a | 11.34 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-09-30 (78d ago) | N | DNB Carnegie downgrades Bang & Olufsen to Sell (Hold) and reiterates its DKK 9.60 price target (MarketScreener/Fortune, published 2026-12-17); no company release in the window |
| PXM | poland | GPW | 8.04 | +5.86 | PLN | 2.7x | n/a | 7.59 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-23 (24d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 110 | +5.77 | EUR | 1.1x | n/a | 104.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-05 (42d ago) | N | no company release today - AT&S trades up with the European chip rebound ahead of the ECB decision (Reuters, 2026-12-17: STOXX 600 +0.8%, STMicroelectronics +5.4%, Infineon +4.4%); the last company report was Q2 2026/27, which fully confirmed the full-year outlook |
| HUNT | norway | OSL | 29.25 | +5.60 | NOK | 1.0x | n/a | 27.70 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2024-05-30 (931d ago) | — | no catalyst lookup (outside the per-run budget) |
| PRY | italy | MIL | 105.15 | +5.59 | EUR | 1.8x | n/a | 99.58 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-10-29 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| BESI | netherlands | EURONEXT | 143 | +5.54 | EUR | 1.9x | n/a | 135.50 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-10-21 (57d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 16.49 | +5.43 | EUR | 2.8x | n/a | 15.64 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-11-12 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| KTY | poland | GPW | 1129 | +4.44 | PLN | 2.0x | n/a | 1081.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | live | none | 2026-10-26 (52d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SKS | ASX | 7.06 | +9.46 | AUD | 2.4x | n/a | 6.45 | yahoo_chart_daily | 2026-12-15 | 2026-12-17 | settled | none | 2026-08-17 (122d ago) | N | secures a AU$100m early-works contract with Stack Infrastructure for the MEL03C hyperscale data-centre campus in Melbourne's north-west; design and early procurement start immediately, on-site works from July 2027 (market release, 2026-12-17) |
| CU6 | ASX | 1.89 | +9.25 | AUD | 2.1x | n/a | 1.73 | yahoo_chart_daily | 2026-12-15 | 2026-12-17 | settled | none | 2026-08-26 (113d ago) | — | no catalyst lookup (outside the per-run budget) |
| MP1 | ASX | 14.73 | +8.39 | AUD | 1.9x | n/a | 13.59 | yahoo_chart_daily | 2026-12-15 | 2026-12-17 | settled | none | 2026-08-19 (120d ago) | N | completes the US$84m acquisition of Aryaka Networks, adding integrated SASE (ASX announcement, 2026-12-15); the shares are still recovering from the Latitude.sh cyber-attack sell-off |
| TUA | ASX | 1.645 | +7.87 | AUD | 1.7x | n/a | 1.52 | yahoo_chart_daily | 2026-12-15 | 2026-12-17 | settled | none | 2026-03-24 (268d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9649 | ksa | TADAWUL | 115.4 | +29.95 | SAR | 6.0x | n/a | 88.80 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-12-15 (2d ago) | Y | FY2026 annual results (year ended 30 Sep 2026): net profit SAR107.03m, +2% y/y; the board recommends a SAR8.08 per share cash dividend, 60% of par value, SAR64.2m in total (Tadawul announcement, 2026-12-15) (reported 2026-12-15) |
| FILM | indonesia | IDX | 352 | +23.08 | IDR | 3.3x | n/a | 286.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300068 | china | SZSE | 1.39 | -20.11 | CNY | 4.2x | n/a | 1.74 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2025-08-14 (490d ago) | — | no catalyst lookup (outside the per-run budget) |
| 688130 | china | SSE | 7.31 | -20.02 | CNY | 3.0x | n/a | 9.14 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301602 | china | SZSE | 14.57 | +20.02 | CNY | 6.0x | n/a | 12.14 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MANAKSIA | india | NSE | 78.48 | +20.00 | INR | 6.0x | n/a | 65.40 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AWHCL | india | BSE | 361.55 | +20.00 | INR | 6.9x | n/a | 301.30 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-12-16 (1d ago) | N | Q2 FY2027 results (reported 2026-12-16): revenue Rs 321.2 crore, +24.7% y/y, but a Rs 1.73 crore net loss; the shares hit the 20% upper circuit at Rs 361.55 on 88.5 lakh shares - the print does not explain a +20% session and no company release confirming the move was found |
| UNICHEMLAB | india | BSE | 560.25 | +19.99 | INR | 7.8x | n/a | 466.90 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| RLCO | indonesia | IDX | 2040 | +19.30 | IDR | 6.1x | n/a | 1710.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| LPIN | indonesia | IDX | 580 | +17.89 | IDR | 8.5x | n/a | 492.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 3080 | ksa | TADAWUL | 25.48 | +9.92 | SAR | 6.7x | n/a | 23.18 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-25 (53d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.61 | +8.78 | SGD | 1.8x | n/a | 1.48 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-23 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| C07 | singapore | SGX | 24.98 | +7.67 | SGD | 5.9x | n/a | 23.20 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-30 (140d ago) | — | no catalyst lookup (outside the per-run budget) |
| TLI | thailand | SET | 10.05 | -6.51 | THB | 7.2x | n/a | 10.75 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | none | 2026-11-13 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| MCOT | thailand | SET | 4.1 | +6.22 | THB | 3.1x | n/a | 3.86 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | none | 2021-05-13 (2044d ago) | N | no fresh catalyst found - no company release, broker note or dated news item for MCOT in the 3-day window; the +6.2% session has no sourced explanation |
| SA | thailand | SET | 6.52 | -6.05 | THB | 8.4x | n/a | 6.94 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | none | 2022-11-08 (1500d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4322 | ksa | TADAWUL | 6.07 | -4.71 | SAR | 2.6x | n/a | 6.37 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-04 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| SCL | newzealand | NZX | 7 | +4.63 | NZD | 3.0x | n/a | 6.69 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-08-25 (114d ago) | — | no catalyst lookup (outside the per-run budget) |
| GTK | newzealand | NZX | 5.2 | +3.59 | NZD | 0.9x | n/a | 5.02 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-22 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| 5E2 | singapore | SGX | 1.29 | -3.01 | SGD | 1.1x | n/a | 1.33 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-30 (140d ago) | — | no catalyst lookup (outside the per-run budget) |
| ARG | newzealand | NZX | 1.03 | -2.83 | NZD | 1.9x | n/a | 1.06 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-17 (30d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 3 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 292 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=281 mismatch=0 unverified=1 stale_reference=0
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 251, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.12pp (expected on a live market)
- rows_dropped_stale_ref: 0 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=5 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['uk:less=2', 'germany:less=0', 'france:less=1', 'netherlands:egreater=4', 'netherlands:less=1', 'belgium:egreater=4', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:less=1', 'switzerland:less=1', 'spain:egreater=3', 'spain:less=1', 'norway:less=2', 'denmark:less=2', 'finland:less=0', 'poland:less=1', 'austria:less=1', 'greece:less=0', 'singapore:egreater=3', 'singapore:less=1', 'newzealand:egreater=2', 'newzealand:less=1']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=60 deduped_against_pass_a_b=27 published=33 (up=58 down=2)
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
- bod_no_extended_hours: 117 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 7 US + 4 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 7 US + 4 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=111) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 2 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "ARQQ", "screener": "2026-05-21", "calendar": "2026-12-17"}, {"ticker": "MU", "screener": "2026-09-30", "calendar": "2026-12-17"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 7, calendar 4, asx 0, screener 255. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 22 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 122d | 0 | 0 |
| austria | 2 | 0 | 42d | 1 | 1 |
| china | 3 | 2 | 490d | 0 | 0 |
| denmark | 1 | 0 | 78d | 0 | 0 |
| finland | 1 | 0 | 42d | 0 | 0 |
| france | 2 | 0 | 29d | 0 | 2 |
| germany | 4 | 0 | 43d | 0 | 1 |
| greece | 2 | 0 | 36d | 0 | 0 |
| india | 3 | 2 | 1d | 1 | 1 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 2 | 0 | 134d | 0 | 0 |
| ksa | 3 | 0 | 43d | 1 | 1 |
| netherlands | 2 | 0 | 57d | 0 | 0 |
| newzealand | 3 | 0 | 30d | 0 | 2 |
| norway | 1 | 0 | 931d | 0 | 0 |
| poland | 4 | 1 | 31d | 0 | 1 |
| singapore | 3 | 0 | 140d | 0 | 0 |
| sweden | 4 | 0 | 63d | 0 | 1 |
| switzerland | 1 | 0 | 121d | 0 | 0 |
| thailand | 3 | 0 | 1500d | 0 | 0 |
| uk | 4 | 0 | 106d | 1 | 1 |
| us | 211 | 1 | 43d | 9 | 29 |
- earnings_tiers: fresh=4 near=3 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 25 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'poland': 4, 'sweden': 4, 'uk': 4, 'finland': 1, 'italy': 2, 'germany': 4, 'france': 2, 'netherlands': 2, 'switzerland': 1, 'greece': 2, 'austria': 2, 'denmark': 1, 'norway': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'ksa': 3, 'indonesia': 3, 'china': 3, 'india': 3, 'singapore': 3, 'thailand': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — MDV-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (MDV-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-17 candidates=512 amc_reactions=0 pre_gaps=211 eu_reactions=30 asx_reactions=4 apac_reactions=20 catalyst_lookups=16 bod=117 pass_b2_candidates=60 pass_b2_dedup=27 pass_b2_published=33 earnings_calendar_rows=111 earnings_tiers_fresh=4 earnings_tiers_near=3 earnings_field_stale_rows=2 earnings_dates_catalog=7 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=0 rows_dropped_unresolved_ref=1 degraded_sources=1`
