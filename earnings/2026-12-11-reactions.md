# Earnings reaction scanner — 2026-12-11

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-11 08:12:38 Fri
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

- 0 AMC reactions, 59 pre-market gaps, 101 without extended-hours data; 29 EU/UK and 4 ASX movers, 20 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 10 names (5 up, 5 down); 4 were already a Pass A/B row and are recorded as dedupes, and 6 reached a table.
- Biggest US extended-hours move: SFIX PRE_GAP (17.12%).
- Biggest EU/UK move: VOLCAR_B (-8.76%, sweden).
- Biggest ASX move: INA (-25.34%).
- Biggest APAC/Gulf move: GRIA (+34.82%, indonesia).
- 0 of the 29 EU/UK rows are SETTLED and 29 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 73 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 2 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 24 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  GME — -14.82%, 1.39% mean absolute daily move over the last 20 completed sessions, 10.7x that average, reference close 25.33 dated 2026-12-09, US access: US-listed, the move now (-14.82%) is larger than the move it follows (-0.39%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  RYA — +4.83%, 0.87% mean absolute daily move over the last 20 completed sessions, 5.6x that average, reference close 25.48 dated 2026-12-10, US access: none, the move now (+4.83%) is larger than the move it follows (+0.51%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  INA — -25.34%, 3.05% mean absolute daily move over the last 20 completed sessions, 8.3x that average, reference close 4.38 dated 2026-12-09, US access: none, the move now (-25.34%) is larger than the move it follows (+0.00%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SFIX | NASDAQ | 2.22 | -5.13 | 17.12 | — | 6.0x | n/a | 2.34 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-10 (1d ago) | PRE_GAP | Y | Q1 FY2027 results (reported 2026-12-10): revenue $329.4M beat estimates and adjusted earnings came in above expectations even as sales fell year over year and active clients edged lower; Q2 guidance $340M-$345M of revenue and $12M-$15M of adjusted EBITDA; the shares rose over 15% after hours; calendar consensus EPS $0.07 |
| GME | NYSE | 25.23 | -0.39 | -14.82 | — | 10.7x | n/a | 25.33 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-08 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-08 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.20 |
| PL | NYSE | 12.36 | 4.57 | -14.24 | — | 3.4x | n/a | 11.82 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-10 (1d ago) | PRE_GAP | Y | Q3 FY2027 results (reported 2026-12-10): the quarterly loss narrowed and a record EUR450M European defence contract was signed, but Q4 FY2027 revenue guidance of $113M-$118M and the cut to the FY2027 revenue outlook missed estimates, so the sales outlook overshadowed the contract; calendar consensus EPS $0.08 |
| RH | NYSE | 83.29 | -7.34 | -10.34 | — | 3.0x | n/a | 89.89 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-10 (1d ago) | PRE_GAP | Y | Q3 FY2026 results (reported 2026-12-10): revenue $909.12M +2.86% but a net loss of $7.81M (-$0.41 per diluted share) against $1.83 of net income a year earlier, gross margin down 3.2 points and SG&A up about $36M; adjusted EBITDA margin fell to 12.7% from 17.6%; FY2026 guidance lowered to revenue growth of 2.7%-3.2% and an adjusted EBITDA margin of 12.7%-13.2%, with the CEO blaming sluggish housing-market demand; calendar consensus EPS $0.67 |
| MITK | NASDAQ | 16.6 | -11.75 | 8.25 | — | 1.9x | n/a | 18.81 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-10 (1d ago) | PRE_GAP | Y | Q4 FY2026 results (reported 2026-12-10): revenue beat analyst estimates and guidance came in well above expectations, sending the shares up about 5.5% after hours; net income $3.9M, $0.08 per share; calendar consensus EPS $0.11 |
| NAT | NYSE | 7.22 | -2.17 | -6.86 | — | 4.1x | n/a | 7.38 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-30 (11d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IOND | NASDAQ | 54.6 | -7.05 | 6.23 | — | 1.3x | n/a | 58.74 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-04 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PFG | NASDAQ | 98.11 | -8.71 | -5.97 | — | 3.8x | n/a | 107.47 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-26 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TRLV | NYSE | 8.73 | -8.59 | 5.96 | — | 1.7x | n/a | 9.55 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RY | NYSE | 181.17 | -3.28 | 5.74 | — | 4.5x | n/a | 187.32 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-03 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JBLU | NASDAQ | 3.2 | -3.03 | 5.62 | — | 1.8x | n/a | 3.30 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-26 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 329.99 | -6.79 | -5.40 | — | 0.9x | n/a | 354.01 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-24 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UAL | NASDAQ | 102.15 | -3.92 | 5.13 | — | 2.0x | n/a | 106.32 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-20 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APP | NASDAQ | 438.37 | 0.31 | 4.71 | — | 1.3x | n/a | 437.00 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-04 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 330.87 | -5.36 | 4.26 | — | 0.9x | n/a | 349.60 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPC | NYSE | 358.23 | -2.10 | -3.69 | — | 2.0x | n/a | 365.90 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-03 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCL | NYSE | 326.47 | -2.93 | 3.62 | — | 1.7x | n/a | 336.33 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-27 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VLO | NYSE | 345.05 | -0.72 | -3.61 | — | 2.2x | n/a | 347.56 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-22 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 16.89 | -9.73 | 3.54 | — | 0.7x | n/a | 18.71 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-27 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABNB | NASDAQ | 184.07 | -2.91 | 3.49 | — | 2.0x | n/a | 189.58 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CNQ | NYSE | 46.64 | -2.24 | -3.41 | — | 2.3x | n/a | 47.71 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTE | NYSE | 85.82 | -1.90 | -3.27 | — | 2.9x | n/a | 87.48 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-29 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ELE | NASDAQ | 13.83 | -7.49 | 3.25 | — | 0.9x | n/a | 14.95 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-10 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AU | NYSE | 77.29 | -7.88 | 3.24 | — | 1.0x | n/a | 83.90 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WMB | NYSE | 71.18 | -2.95 | -3.08 | — | 2.1x | n/a | 73.34 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-02 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COP | NYSE | 135.2 | -0.68 | -3.07 | — | 2.6x | n/a | 136.12 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EOG | NYSE | 147.93 | -1.45 | -2.99 | — | 2.8x | n/a | 150.11 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PPTA | NASDAQ | 16.575 | -10.50 | 2.99 | — | 0.8x | n/a | 18.52 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-13 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SU | NYSE | 67.66 | -2.37 | -2.99 | — | 2.3x | n/a | 69.30 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-03 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XOM | NYSE | 161.01 | -1.41 | -2.95 | — | 3.1x | n/a | 163.31 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-30 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 709.77 | -3.97 | 2.94 | — | 0.5x | n/a | 739.08 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-09-30 (72d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EGO | NYSE | 29.34 | -7.24 | 2.93 | — | 0.8x | n/a | 31.63 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-28 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 172.47 | -6.90 | 2.80 | — | 0.9x | n/a | 185.25 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-28 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VKTX | NASDAQ | 40.39 | 15.57 | -2.78 | — | 0.5x | n/a | 34.95 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-28 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CVX | NYSE | 210.08 | -1.08 | -2.78 | — | 2.9x | n/a | 212.37 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-30 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXK | NYSE | 6.86 | -7.55 | 2.77 | — | 0.6x | n/a | 7.42 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-09 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SA | NYSE | 21.35 | -9.88 | 2.76 | — | 0.5x | n/a | 23.69 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-13 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WPM | NYSE | 132.85 | -7.50 | 2.75 | — | 0.9x | n/a | 143.62 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PRU | NYSE | 109.08 | -7.28 | 2.71 | — | 2.4x | n/a | 117.65 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-03 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 9.97 | -7.60 | 2.61 | — | 0.5x | n/a | 10.79 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-27 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AG | NYSE | 12.07 | -7.23 | 2.57 | — | 0.8x | n/a | 13.01 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CEG | NASDAQ | 233.16 | -3.78 | 2.50 | — | 0.9x | n/a | 242.32 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-09 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSX | NYSE | 246.03 | -1.46 | -2.50 | — | 2.0x | n/a | 249.67 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-28 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EQX | AMEX | 9.45 | -7.71 | 2.43 | — | 0.7x | n/a | 10.24 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-09 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LBRT | NYSE | 11.92 | -9.15 | -2.43 | — | 0.5x | n/a | 13.12 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-21 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDE | NYSE | 12.59 | -7.83 | 2.38 | — | 0.6x | n/a | 13.66 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-04 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 107.53 | -6.15 | 2.38 | — | 0.8x | n/a | 114.58 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-22 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 5.08 | -7.97 | 2.36 | — | 0.4x | n/a | 5.52 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-09 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SKE | NYSE | 28.78 | -8.26 | 2.33 | — | 0.6x | n/a | 31.37 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-16 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XRAY | NASDAQ | 7.8 | -7.03 | 2.31 | — | 0.7x | n/a | 8.39 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-05 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAON | NASDAQ | 82.69 | -8.07 | -2.30 | — | 0.7x | n/a | 89.95 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-09 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RACE | NYSE | 399.76 | -3.26 | 2.26 | — | 1.4x | n/a | 413.25 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-03 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 136.25 | -5.12 | 2.26 | — | 0.5x | n/a | 143.60 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-28 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NWL | NASDAQ | 5.595 | -10.34 | 2.23 | — | 0.6x | n/a | 6.24 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-30 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UEC | AMEX | 5.05 | -15.83 | 2.18 | — | 0.5x | n/a | 6.00 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-12-10 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-10 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.04) |
| APLD | NASDAQ | 11.64 | -10.80 | 2.15 | — | 0.3x | n/a | 13.05 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-07 (65d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WHR | NYSE | 20.49 | -9.62 | 2.10 | — | 0.6x | n/a | 22.67 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-26 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 122.94 | -7.43 | 2.07 | — | 0.4x | n/a | 132.81 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-10-20 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HL | NYSE | 12.33 | -7.15 | 2.06 | — | 0.6x | n/a | 13.28 | yahoo_chart_daily | 2026-12-09 | US-listed | 2026-11-03 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| STRL | NASDAQ | -8.13 | 1.98 | — | 1.6x | n/a | 298.91 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | -11.17 | -1.97 | — | 1.6x | n/a | 10.52 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | -8.55 | 1.97 | — | 1.2x | n/a | 93.42 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GOOGL | NASDAQ | -3.74 | -1.83 | — | 1.6x | n/a | 282.54 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | -7.66 | 1.79 | — | 1.4x | n/a | 35.64 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GOOG | NASDAQ | -3.68 | -1.78 | — | 1.7x | n/a | 278.59 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| COF | NYSE | -2.11 | 1.75 | — | 1.8x | n/a | 173.66 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QXO | NYSE | -7.05 | 1.72 | — | 2.0x | n/a | 12.48 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NEXA | NYSE | -8.61 | 1.72 | — | 2.3x | n/a | 10.80 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| INIO | NASDAQ | -11.62 | 1.70 | — | 2.3x | n/a | 14.63 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TGB | AMEX | -6.95 | 1.70 | — | 1.8x | n/a | 6.33 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | -15.16 | 1.69 | — | 2.2x | n/a | 7.65 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | -8.85 | 1.60 | — | 1.5x | n/a | 11.19 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPGI | NYSE | -3.02 | 1.59 | — | 2.3x | n/a | 474.97 | yahoo_chart_daily | 2026-12-09 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VOLCAR_B | sweden | OMXSTO | 8.54 | -8.76 | SEK | 4.3x | n/a | 9.36 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-10-23 (49d ago) | N | no fresh catalyst found - no company announcement in the last three days; the session sits inside a broad risk-off selloff (Wall Street closed roughly 3% lower on AI-investment concerns and the Stockholm OMXS30 opened 1.9% down) on top of Volvo Cars' own overhang - a Q3 operating loss, 2,500 job cuts and November sales down 17% |
| FIA1S | finland | OMXHEX | 6.1 | +5.63 | EUR | 3.0x | n/a | 5.78 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-10-27 (45d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 26.38 | +5.52 | EUR | 1.5x | n/a | 25.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-09-03 (99d ago) | — | no catalyst lookup (outside the per-run budget) |
| MAU | france | EURONEXT | 6.14 | -5.39 | EUR | 4.4x | n/a | 6.49 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-08-06 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| TGS | norway | OSL | 137.4 | -5.31 | NOK | 2.7x | n/a | 145.10 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | US line (OTC:TGSNF) | 2026-10-22 (50d ago) | N | TGS announced the Walvis Basin multi-client 3D seismic survey offshore Namibia on 2026-12-10 (about 10,500 sq km, roughly 135 days, Ramform Hyperion, industry-funded) and on 2026-12-11 an offshore wind site characterisation contract in Europe (Ramform Vanguard, Q2 2027, about 50 days); no negative company announcement was found and the decline coincides with Brent falling 2% |
| WIZZ | uk | LSE | 1186.5 | +5.28 | GBX | 3.5x | n/a | 1127.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | US line (OTC:WZZAF) | 2026-11-12 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| OKEA | norway | OSL | 45.75 | -5.28 | NOK | 4.2x | n/a | 48.30 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-11-03 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| FRAS | uk | LSE | 1024 | +5.03 | GBX | 4.5x | n/a | 975.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-12-10 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| DNO | norway | OSL | 19.91 | -5.01 | NOK | 4.8x | n/a | 20.96 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | US line (OTC:DTNOF) | 2026-10-29 (43d ago) | N | no fresh catalyst found - no company announcement today; the move follows the oil complex after Brent fell 2% to $88.38 a barrel on the US House vote to curb the Iran war, and the Anabelle prospect in the Norwegian North Sea came up dry on 2026-12-08 with DNO a partner |
| ITH | uk | LSE | 230.632 | -4.85 | GBX | 3.1x | n/a | 242.40 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-11-19 (22d ago) | — | no catalyst lookup (outside the per-run budget) |
| RYA | ireland | EURONEXT | 26.71 | +4.83 | EUR | 5.6x | n/a | 25.48 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-11-02 (39d ago) | N | no fresh catalyst found - no company announcement in the last three days; the only recent company news is the 39 new Spain routes for summer 2027 with ticket prices set to rise, announced 2026-12-10, and the move tracks the airline complex after Brent fell 2% on the US House vote to curb the Iran war |
| VAR | norway | OSL | 42.89 | -4.69 | NOK | 3.7x | n/a | 45.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | ADR (OTC:VARRY) | 2026-10-21 (51d ago) | N | no fresh catalyst found - no fresh company announcement today; the move follows the oil complex after Brent fell 2% to $88.38 on the US House vote to curb the Iran war, on top of the dry Anabelle well on 2026-12-08 where Var Energi is operator, and the EU approval of its BlueNord takeover on 2026-12-09 |
| OVH | france | EURONEXT | 14.64 | -4.63 | EUR | 1.8x | n/a | 15.35 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | US line (OTC:OVHFF) | 2026-10-20 (52d ago) | — | no catalyst lookup (outside the per-run budget) |
| AZE | belgium | EURONEXT | 11.26 | -4.58 | EUR | 3.7x | n/a | 11.80 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-07-30 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| STAN | uk | LSE | 1862 | -4.44 | GBX | 1.9x | n/a | 1948.50 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-10-28 (44d ago) | — | no catalyst lookup (outside the per-run budget) |
| BDB | italy | MIL | 15.58 | -4.42 | EUR | 2.6x | n/a | 16.30 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| AGN | netherlands | EURONEXT | 7.504 | -4.33 | EUR | 3.9x | n/a | 7.84 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-08-20 (113d ago) | — | no catalyst lookup (outside the per-run budget) |
| ETE | greece | ATHEX | 16.505 | -4.29 | EUR | 2.2x | n/a | 17.25 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-11-03 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| REP | spain | BME | 26.35 | -4.29 | EUR | 2.9x | n/a | 27.53 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-10-29 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| AF | france | EURONEXT | 15.79 | +4.22 | EUR | 2.5x | n/a | 15.15 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-11-05 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| DNORD | denmark | OMXCOP | 361.6 | -4.19 | DKK | 3.7x | n/a | 377.40 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-10-28 (44d ago) | N | A/S Motortramp is selling NORDEN shares pro rata under the company's ongoing buy-back programme to keep its just-under 32% stake, and NORDEN published weekly buy-back report announcement 288/2026 on 2026-12-11; the buy-back runs to 2027-02-04 for up to about USD15M of shares |
| SILEX | sweden | OMXSTO | 165.65 | +4.18 | SEK | 1.2x | n/a | 159.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | US line (OTC:SILXF) | 2026-11-04 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| MICC | netherlands | EURONEXT | 19.008 | +4.18 | EUR | 3.9x | n/a | 18.25 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-07-30 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| FLERIE | sweden | OMXSTO | 12.8 | +4.07 | SEK | 3.0x | n/a | 12.30 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2023-05-24 (1297d ago) | — | pending catalyst lookup |
| CMBT | belgium | EURONEXT | 17.1 | -4.04 | EUR | 2.4x | n/a | 17.82 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-11-24 (17d ago) | — | no catalyst lookup (outside the per-run budget) |
| OMV | austria | VIE | 66.95 | -4.01 | EUR | 3.5x | n/a | 69.75 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | ADR (OTC:OMVKY) | 2026-10-29 (43d ago) | N | no fresh catalyst found - the move tracks the oil complex after Brent fell 2% to $88.38 a barrel on the US House vote to curb the Iran war, and on 2026-12-11 Putin directed the confiscation of OMV's stakes in the Yuzhno Ruskoye field and the Akimov projects in the Russian Arctic; OMV also appointed a new chemicals board member effective 2027-02-01 |
| GALP | portugal | EURONEXT | 18.1 | -3.95 | EUR | 4.0x | n/a | 18.84 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | US line (OTC:GLPEF) | 2026-10-26 (46d ago) | — | no catalyst lookup (outside the per-run budget) |
| OVS | italy | MIL | 5.74 | +3.89 | EUR | 2.7x | n/a | 5.53 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-09-23 (79d ago) | — | no catalyst lookup (outside the per-run budget) |
| KRU | poland | GPW | 317.2 | +2.65 | PLN | 2.0x | n/a | 309.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | live | none | 2026-10-27 (45d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INA | ASX | 3.27 | -25.34 | AUD | 8.3x | n/a | 4.38 | yahoo_chart_daily | 2026-12-09 | 2026-12-11 | settled | none | 2026-08-25 (108d ago) | N | The Avid Property and Brookfield consortium confirmed it will not make a binding offer before the court deadline, so the takeover premium collapsed and the shares fell 25.34% to A$3.27; the company had requested a trading halt pending an AVID-related announcement, and Discovery Parks' fully funded AUD1.093bn offer for the Holidays assets remains |
| CIA | ASX | 1.785 | -10.30 | AUD | 3.1x | n/a | 1.99 | yahoo_chart_daily | 2026-12-09 | 2026-12-11 | settled | US line (OTC:PGCSF) | 2026-10-28 (44d ago) | N | no fresh catalyst found - no company announcement in the last three days; the session tracks the iron-ore complex after Singapore futures fell as much as 1.3% to $87.85 a tonne, a three-week low, and Dalian iron ore sank below CNY640 a tonne, a four-year low, on weak Chinese steel output and slow winter restocking |
| EOS | ASX | 6.61 | -9.95 | AUD | 2.5x | n/a | 7.34 | yahoo_chart_daily | 2026-12-09 | 2026-12-11 | settled | none | 2026-08-24 (109d ago) | — | no catalyst lookup (outside the per-run budget) |
| MSB | ASX | 1.63 | -9.19 | AUD | 3.8x | n/a | 1.79 | yahoo_chart_daily | 2026-12-09 | 2026-12-11 | settled | none | 2026-08-26 (107d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GRIA | indonesia | IDX | 151 | +34.82 | IDR | 10.7x | n/a | 112.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ALKA | indonesia | IDX | 4120 | +24.85 | IDR | 4.7x | n/a | 3300.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301287 | china | SZSE | 44.15 | +20.01 | CNY | 4.9x | n/a | 36.79 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300313 | china | SZSE | 11.4 | +20.00 | CNY | 5.3x | n/a | 9.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688798 | china | SSE | 66 | +20.00 | CNY | 4.2x | n/a | 55.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-04-28 (227d ago) | — | no catalyst lookup (outside the per-run budget) |
| AAYUSH | india | BSE | 32.82 | +20.00 | INR | 6.6x | n/a | 27.35 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PATANJALI | india | NSE | 333.5 | -15.47 | INR | 8.6x | n/a | 394.55 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-14 (27d ago) | N | no fresh catalyst found - a fourth consecutive session of declines to a 52-week low of Rs327.3 on no company announcement, with the Sensex up 0.97% on the day; the latest quarterly PAT of Rs419.77 crore is 22.6% below the prior four-quarter average |
| PIIND | india | NSE | 1348.1 | -15.27 | INR | 6.7x | n/a | 1591.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-04 (37d ago) | N | BofA Securities downgraded PI Industries to Underperform from Buy and cut its target price 37% to Rs1,520, citing weakening crop-protection demand, pricing pressure and a delayed industry recovery; 360 ONE WAM cut its 2027 sales forecast for the crop-protection segment by 33% on lower Axeev sales amid generic competition; the shares crashed 15% to a 52-week low |
| JTS | thailand | SET | 9.9 | -12.39 | THB | 1.9x | n/a | 11.30 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| TOP | thailand | SET | 52.25 | -9.52 | THB | 4.4x | n/a | 57.75 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | US line (AMEX:TOPS) | 2026-11-11 (30d ago) | N | no fresh catalyst found - no company announcement in the last three days; Thai Oil fell with the crude complex after Brent dropped 2% to $88.38 a barrel on the US House vote to curb the Iran war, with both benchmarks now down more than 3% on the week, while the SET closed 1.33% lower under electronics selling pressure |
| HANA | thailand | SET | 40.2 | -8.43 | THB | 2.6x | n/a | 43.90 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | none | 2026-11-11 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4147 | ksa | TADAWUL | 7.2 | +7.46 | SAR | 2.6x | n/a | 6.70 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-08-10 (123d ago) | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 4.49 | -7.42 | SGD | 1.4x | n/a | 4.85 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-08-12 (121d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4020 | ksa | TADAWUL | 15 | +5.93 | SAR | 4.1x | n/a | 14.16 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-11 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| 1214 | ksa | TADAWUL | 8.8 | +5.77 | SAR | 4.3x | n/a | 8.32 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-02 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| C52 | singapore | SGX | 1.15 | -5.74 | SGD | 4.3x | n/a | 1.22 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-08-14 (119d ago) | — | no catalyst lookup (outside the per-run budget) |
| 558 | singapore | SGX | 1.57 | -5.42 | SGD | 1.6x | n/a | 1.66 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-11 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| VGL | newzealand | NZX | 2.64 | +3.53 | NZD | 2.0x | n/a | 2.55 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-08-02 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| SAN | newzealand | NZX | 6.8 | +2.87 | NZD | 2.0x | n/a | 6.61 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-16 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| CHI | newzealand | NZX | 3.2 | +2.56 | NZD | 2.0x | n/a | 3.12 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-08-27 (106d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 5 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 2 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 141 | yahoo_429: 0 | yahoo_errors: 2 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=127 mismatch=2 unverified=2 stale_reference=2
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 97, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.73pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "BKNG", "tv": -0.277, "yahoo": -2.471, "delta": 2.194, "ref_delta_pct": -2.471, "tv_implied_ref": 151.58, "yahoo_ref": 155.42, "yahoo_date": "2026-12-10", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}, {"region": "indonesia", "symbol": "VOKS.JK", "tv": 15.385, "yahoo": 0.0, "delta": 15.385, "ref_delta_pct": -13.333, "tv_implied_ref": 585.0, "yahoo_ref": 675.0, "yahoo_date": "2026-12-10", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 2 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- cross_region_rows_dropped: ['TTE@france'] (the same name on a US venue and a foreign venue - the US row is kept so the name appears exactly once)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=6 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['france:egreater=3', 'netherlands:egreater=1', 'belgium:egreater=0', 'portugal:egreater=0', 'portugal:less=1', 'ireland:egreater=1', 'ireland:less=2', 'italy:egreater=2', 'switzerland:egreater=0', 'switzerland:less=3', 'spain:egreater=2', 'norway:egreater=2', 'denmark:egreater=0', 'denmark:less=4', 'finland:egreater=2', 'finland:less=3', 'poland:egreater=4', 'poland:less=1', 'austria:egreater=0', 'greece:egreater=0', 'singapore:egreater=0', 'newzealand:egreater=3', 'newzealand:less=0', 'ksa:less=2']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=10 deduped_against_pass_a_b=4 published=6 (up=5 down=5)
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
- bod_no_extended_hours: 101 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 4 US + 7 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 5 US + 6 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=114) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 4, calendar 2, asx 0, screener 106. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 24 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 108d | 0 | 0 |
| austria | 1 | 0 | 43d | 0 | 0 |
| belgium | 2 | 0 | 134d | 0 | 1 |
| china | 3 | 2 | 227d | 0 | 0 |
| denmark | 1 | 0 | 44d | 0 | 0 |
| finland | 2 | 0 | 99d | 0 | 0 |
| france | 3 | 0 | 52d | 0 | 0 |
| greece | 1 | 0 | 38d | 0 | 0 |
| india | 3 | 1 | 37d | 0 | 1 |
| indonesia | 2 | 2 | n/a | 0 | 0 |
| ireland | 1 | 0 | 39d | 0 | 0 |
| italy | 2 | 1 | 79d | 0 | 0 |
| ksa | 3 | 0 | 39d | 0 | 1 |
| netherlands | 2 | 0 | 134d | 0 | 0 |
| newzealand | 3 | 0 | 106d | 0 | 1 |
| norway | 4 | 0 | 50d | 0 | 0 |
| poland | 1 | 0 | 45d | 0 | 0 |
| portugal | 1 | 0 | 46d | 0 | 0 |
| singapore | 3 | 0 | 119d | 0 | 1 |
| spain | 1 | 0 | 43d | 0 | 0 |
| sweden | 3 | 0 | 49d | 0 | 0 |
| thailand | 3 | 1 | 30d | 0 | 2 |
| uk | 4 | 0 | 29d | 1 | 3 |
| us | 59 | 0 | 37d | 6 | 12 |
- earnings_tiers: fresh=0 near=5 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 24 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 3, 'finland': 2, 'france': 4, 'norway': 4, 'uk': 4, 'ireland': 1, 'belgium': 2, 'italy': 2, 'netherlands': 2, 'greece': 1, 'spain': 1, 'denmark': 1, 'austria': 1, 'portugal': 1, 'poland': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'china': 3, 'india': 3, 'thailand': 3, 'ksa': 3, 'singapore': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — BP..L: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (BP..L) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-11 candidates=407 amc_reactions=0 pre_gaps=59 eu_reactions=28 asx_reactions=4 apac_reactions=18 catalyst_lookups=16 bod=101 pass_b2_candidates=10 pass_b2_dedup=4 pass_b2_published=6 earnings_calendar_rows=114 earnings_tiers_fresh=0 earnings_tiers_near=5 earnings_field_stale_rows=0 earnings_dates_catalog=4 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=2 rows_dropped_unresolved_ref=2 degraded_sources=1`
