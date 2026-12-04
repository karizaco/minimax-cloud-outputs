# Earnings reaction scanner — 2026-12-04

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-04 08:07:11 Fri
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

- 0 AMC reactions, 139 pre-market gaps, 124 without extended-hours data; 30 EU/UK and 4 ASX movers, 18 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 42 names (6 up, 36 down); 20 were already a Pass A/B row and are recorded as dedupes, and 22 reached a table.
- Biggest US extended-hours move: CURV PRE_GAP (26.09%).
- Biggest EU/UK move: IG (+7.05%, denmark).
- Biggest ASX move: PMV (-12.68%).
- Biggest APAC/Gulf move: POLA (+31.58%, indonesia).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 154 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 2 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 30 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  CURV — -26.09%, 3.40% mean absolute daily move over the last 20 completed sessions, 7.7x that average, reference close 2.33 dated 2026-12-02, US access: US-listed, the move now (-26.09%) is larger than the move it follows (-1.29%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  SREN — -5.54%, 0.84% mean absolute daily move over the last 20 completed sessions, 6.6x that average, reference close 152.60 dated 2026-12-03, US access: none, the move now (-5.54%) is larger than the move it follows (-2.02%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  PMV — -12.68%, 1.88% mean absolute daily move over the last 20 completed sessions, 6.8x that average, reference close 13.56 dated 2026-12-02, US access: none, the move now (-12.68%) is larger than the move it follows (-2.09%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CURV | NYSE | 2.3 | -1.29 | -26.09 | — | 7.7x | n/a | 2.33 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | Torrid Holdings Q3 FY2026: net sales $219.7M, -6.6% y/y; net loss $5.9M, diluted loss per share $0.06 vs $0.01 consensus (Nasdaq earnings calendar); FY26 guidance net sales $926-931M, adj. EBITDA $54-57M (reported 2026-12-03) |
| CHPT | NYSE | 8.44 | -4.74 | 20.85 | — | 4.5x | n/a | 8.86 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | ChargePoint Q3 FY2027: revenue $120.7M vs $110.8M consensus; first positive adjusted EBITDA; Q4 revenue guide $110-120M vs $115.6M consensus (reported 2026-12-03) |
| ALVO | NASDAQ | 3.53 | -7.11 | 17.26 | — | 4.0x | n/a | 3.80 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-11 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZUMZ | NASDAQ | 13.28 | -5.01 | -13.86 | — | 5.0x | n/a | 13.98 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | Zumiez Q3 FY2026 (ended Oct 31): net sales $223.2M, -6.7% y/y; comparable sales -6.0%; EPS $0.27 vs $0.55 a year earlier; Q4-to-date sales -11.6% through Dec 1 (reported 2026-12-03) |
| PD | NYSE | 14.69 | -1.74 | 13.14 | — | 6.4x | n/a | 14.95 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | PagerDuty Q3 FY2027: revenue $126.0M, +1.2% y/y; ARR $504M; non-GAAP EPS $0.42 vs $0.19 consensus (Nasdaq earnings calendar); sixth consecutive quarter of GAAP profitability (reported 2026-12-03) |
| PATH | NYSE | 11.41 | -4.12 | -10.96 | — | 4.0x | n/a | 11.90 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | UiPath Q3 FY2027: revenue $461.4M, +12% y/y; ARR $1.998B, +12%; GAAP operating income $79.9M; Q4 FY27 revenue guide $502-507M with no full-year revenue or ARR guidance given (reported 2026-12-03) |
| SWBI | NASDAQ | 16.43 | 3.86 | 10.47 | — | 4.8x | n/a | 15.82 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | Smith & Wesson Brands Q2 FY2027: net sales $151.8M, +21.8% y/y; gross margin 28.0% vs 24.3%; adjusted EPS $0.15 vs $0.04 a year earlier; adjusted EBITDA $21.5M (reported 2026-12-03) |
| S | NYSE | 26.58 | 3.71 | 9.82 | — | 3.0x | n/a | 25.63 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | SentinelOne Q3 FY2027: revenue $314.7M, +22% y/y; ARR $1.276B, +21%; EPS $0.11 vs $0.09 consensus; raised FY2027 revenue, non-GAAP operating income and EPS outlook (reported 2026-12-03) |
| AXTI | NASDAQ | 41.37 | 7.51 | -7.78 | — | 0.9x | n/a | 38.48 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 128.03 | 4.69 | -7.74 | — | 1.0x | n/a | 122.29 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SSMR | NYSE | 14.15 | 3.59 | -7.70 | — | 1.4x | n/a | 13.66 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 54.62 | 4.82 | -7.62 | — | 1.0x | n/a | 52.11 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-10 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHU | NASDAQ | 46.88 | 4.64 | -7.47 | — | 1.4x | n/a | 44.80 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCU | NASDAQ | 76.72 | -5.40 | 7.39 | — | 3.7x | n/a | 81.10 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | Y | DocuSign Q3 FY2027: adjusted EPS $1.25 vs $1.17 consensus; revenue $896.9M vs $888.7M consensus; net income $110.6M; Q4 revenue guide $910-912M and full-year revenue $3.51-3.52B (reported 2026-12-03) |
| NBIS | NASDAQ | 114.85 | 12.25 | -7.06 | — | 0.8x | n/a | 102.32 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 270.04 | 3.61 | -7.00 | — | 1.0x | n/a | 260.64 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CHRN | NASDAQ | 12.23 | 6.91 | -6.46 | — | 1.0x | n/a | 11.44 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-15 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 40.41 | 3.62 | -6.41 | — | 1.1x | n/a | 39.00 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 57.18 | 6.22 | -6.33 | — | 0.8x | n/a | 53.83 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 113.55 | 0.47 | -6.21 | — | 1.0x | n/a | 113.02 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-01 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.03 |
| SHAZ | NASDAQ | 26.7 | -1.55 | -6.14 | — | 0.6x | n/a | 27.12 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-16 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 217.5 | 4.80 | -6.14 | — | 0.9x | n/a | 207.54 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-03 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMTC | NASDAQ | 113.37 | 5.92 | -6.06 | — | 0.8x | n/a | 107.03 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-23 (11d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 17.86 | 5.12 | -6.05 | — | 1.0x | n/a | 16.99 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 145.12 | 2.63 | -6.01 | — | 1.0x | n/a | 141.40 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 107.69 | 0.47 | -5.97 | — | 1.7x | n/a | 107.19 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-09-10 (85d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LAES | NASDAQ | 3.53 | 17.28 | -5.95 | — | 0.5x | n/a | 3.01 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-09-10 (85d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FORM | NASDAQ | 86.63 | 6.63 | -5.93 | — | 1.1x | n/a | 81.24 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAS | AMEX | 2.27 | 1.79 | -5.90 | — | 1.2x | n/a | 2.23 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-13 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 472.5 | 4.35 | -5.82 | — | 0.9x | n/a | 452.80 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 612.64 | 4.31 | -5.82 | — | 0.9x | n/a | 587.32 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 34.11 | 2.46 | -5.69 | — | 0.8x | n/a | 33.29 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-03 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 22.12 | 3.61 | -5.67 | — | 0.9x | n/a | 21.35 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 254.92 | 5.78 | -5.64 | — | 1.1x | n/a | 241.00 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 43.73 | 1.70 | -5.63 | — | 0.8x | n/a | 43.00 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 16.17 | 3.06 | -5.59 | — | 0.8x | n/a | 15.69 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-07 (58d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 10.1 | 10.02 | -5.54 | — | 0.8x | n/a | 9.18 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-16 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 8.74 | 5.94 | -5.47 | — | 0.7x | n/a | 8.25 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-03 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MTSI | NASDAQ | 247.85 | 5.73 | -5.47 | — | 0.9x | n/a | 234.42 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 46.39 | 2.61 | -5.36 | — | 0.8x | n/a | 45.21 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-06 (59d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARQQ | NASDAQ | 26.05 | 39.12 | -5.30 | — | 0.5x | n/a | 18.73 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-05-21 (197d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 161.45 | 4.89 | -5.30 | — | 0.9x | n/a | 153.92 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-01 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.79 |
| INIO | NASDAQ | 15.82 | 0.38 | -5.25 | — | 1.0x | n/a | 15.76 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 230.19 | 0.13 | -5.18 | — | 1.2x | n/a | 229.88 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-26 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 16.3 | 0.25 | -5.15 | — | 0.7x | n/a | 16.26 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENTG | NASDAQ | 170.78 | 11.13 | -5.14 | — | 0.9x | n/a | 153.67 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IONQ | NYSE | 34.64 | 20.32 | -5.14 | — | 0.7x | n/a | 28.79 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 227.18 | 0.62 | -5.13 | — | 0.7x | n/a | 225.79 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-22 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTDR | NASDAQ | 3.85 | -6.10 | -5.06 | — | 0.5x | n/a | 4.10 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-10 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POWI | NASDAQ | 44.76 | 4.26 | -5.05 | — | 1.1x | n/a | 42.93 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FCEL | NASDAQ | 11.12 | 1.09 | -5.04 | — | 0.6x | n/a | 11.00 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-09-02 (93d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONTO | NYSE | 203.13 | 4.32 | -5.03 | — | 0.9x | n/a | 194.71 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-09 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 63.06 | 4.23 | -4.93 | — | 1.0x | n/a | 60.50 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 12.03 | 16.12 | -4.90 | — | 0.6x | n/a | 10.36 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-10 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 7.39 | 4.97 | -4.87 | — | 0.8x | n/a | 7.04 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1458.09 | 6.31 | -4.84 | — | 0.8x | n/a | 1371.60 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 154.29 | 4.99 | -4.80 | — | 1.0x | n/a | 146.96 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 150.57 | -0.76 | -4.80 | — | 0.9x | n/a | 151.72 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-17 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QNT | NASDAQ | 56.15 | 27.64 | -4.72 | — | 0.5x | n/a | 43.99 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 210.94 | 5.94 | -4.71 | — | 0.9x | n/a | 199.11 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-21 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 841.39 | 2.70 | -4.70 | — | 1.4x | n/a | 819.28 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 581.69 | 0.75 | -4.67 | — | 0.9x | n/a | 577.38 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 36.24 | 4.53 | -4.66 | — | 0.8x | n/a | 34.67 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-26 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PDFS | NASDAQ | 38.28 | 4.70 | -4.65 | — | 0.8x | n/a | 36.56 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 344.08 | 3.88 | -4.62 | — | 0.9x | n/a | 331.23 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICHR | NASDAQ | 29.04 | 3.64 | -4.61 | — | 0.8x | n/a | 28.02 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 51.27 | 5.62 | -4.58 | — | 0.6x | n/a | 48.54 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-22 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 24.01 | 5.17 | -4.50 | — | 0.6x | n/a | 22.83 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VECO | NASDAQ | 41.37 | 4.95 | -4.50 | — | 1.1x | n/a | 39.42 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 490.43 | 7.14 | -4.44 | — | 0.7x | n/a | 457.75 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-03 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 119.63 | 3.37 | -4.41 | — | 0.9x | n/a | 115.73 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 205.54 | 1.27 | -4.40 | — | 0.9x | n/a | 202.97 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSXY | NYSE | 69.26 | -28.32 | 4.39 | — | 1.0x | n/a | 96.63 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-03 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.05 |
| QUBT | NASDAQ | 6.21 | 11.89 | -4.35 | — | 0.7x | n/a | 5.55 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-09 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 119.32 | 6.90 | -4.29 | — | 0.9x | n/a | 111.62 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-18 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACLS | NASDAQ | 110.75 | 5.35 | -4.29 | — | 0.9x | n/a | 105.13 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 64.25 | -5.50 | -4.20 | — | 0.6x | n/a | 67.99 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CGON | NASDAQ | 85.69 | -8.55 | 4.17 | — | 0.9x | n/a | 93.70 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-06 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 101.12 | 12.27 | -4.13 | — | 0.6x | n/a | 90.07 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEIS | NASDAQ | 236.24 | 3.91 | -4.12 | — | 0.9x | n/a | 227.36 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 344.08 | 1.09 | -4.07 | — | 1.1x | n/a | 340.36 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-09-02 (93d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MKSI | NASDAQ | 223.27 | 6.08 | -4.06 | — | 0.8x | n/a | 210.47 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 376.18 | 5.33 | -4.05 | — | 0.7x | n/a | 357.15 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-24 (10d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLNC | NASDAQ | 5.56 | -5.12 | -3.98 | — | 0.7x | n/a | 5.86 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-23 (11d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 761.1 | 5.78 | -3.96 | — | 0.6x | n/a | 719.51 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-09-30 (65d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HPE | NYSE | 48.01 | 4.08 | -3.92 | — | 0.9x | n/a | 46.13 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-23 (11d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MCHP | NASDAQ | 66.835 | 8.09 | -3.88 | — | 0.9x | n/a | 61.83 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 10.64 | 13.43 | -3.85 | — | 0.5x | n/a | 9.38 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-10 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 143.97 | 18.09 | -3.81 | — | 0.6x | n/a | 121.92 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AYA | NASDAQ | 23.52 | 3.75 | -3.77 | — | 0.8x | n/a | 22.67 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALGM | NASDAQ | 33.57 | 6.40 | -3.77 | — | 0.8x | n/a | 31.55 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.61 | -3.44 | -3.74 | — | 0.7x | n/a | 5.81 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-24 (10d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MLYS | NASDAQ | 14.94 | -3.30 | 3.68 | — | 1.1x | n/a | 15.45 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 201.15 | 1.14 | -3.67 | — | 0.8x | n/a | 198.88 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-03 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RMBS | NASDAQ | 84.07 | 7.36 | -3.65 | — | 0.7x | n/a | 78.31 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-26 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | 365.89 | 4.01 | -3.60 | — | 0.8x | n/a | 351.77 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-24 (10d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRVO | NASDAQ | 12.92 | 4.79 | -3.48 | — | 0.5x | n/a | 12.33 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-09 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QCOM | NASDAQ | 169.03 | 1.46 | -3.44 | — | 1.1x | n/a | 166.60 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NXPI | NASDAQ | 286.82 | 8.85 | -3.42 | — | 1.0x | n/a | 263.51 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 7.92 | 7.61 | -3.28 | — | 0.5x | n/a | 7.36 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ERO | NYSE | 22.74 | 4.36 | -3.25 | — | 0.8x | n/a | 21.79 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LILA | NASDAQ | 9.54 | -3.93 | -3.25 | — | 1.2x | n/a | 9.93 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVMI | NASDAQ | 341.75 | 3.96 | -3.15 | — | 0.7x | n/a | 328.73 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LFTO | NASDAQ | 25.28 | -3.55 | -3.09 | — | 0.6x | n/a | 26.21 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PAGS | NYSE | 7.98 | -3.97 | -3.07 | — | 1.1x | n/a | 8.31 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-16 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BHVN | NYSE | 14.44 | -6.78 | -3.05 | — | 0.8x | n/a | 15.49 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVEX | NYSE | 16.73 | 4.69 | -2.99 | — | 0.4x | n/a | 15.98 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-11 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXN | NASDAQ | 294.63 | 3.43 | -2.99 | — | 0.8x | n/a | 284.85 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-21 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INOD | NASDAQ | 34.27 | 3.50 | -2.98 | — | 0.7x | n/a | 33.11 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 11.78 | -5.31 | -2.97 | — | 0.6x | n/a | 12.44 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-27 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LASR | NASDAQ | 42.93 | 6.03 | -2.87 | — | 0.4x | n/a | 40.49 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LBRT | NYSE | 14.39 | 3.82 | -2.78 | — | 0.7x | n/a | 13.86 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-21 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALM | NASDAQ | 8.15 | -3.32 | -2.76 | — | 0.5x | n/a | 8.43 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-12 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FSLY | NASDAQ | 19.21 | 8.65 | -2.71 | — | 0.6x | n/a | 17.68 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VOYG | NYSE | 22.19 | 6.22 | -2.66 | — | 0.4x | n/a | 20.89 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BDC | NYSE | 113.62 | 5.25 | -2.66 | — | 0.8x | n/a | 107.95 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 178.79 | 2.52 | -2.65 | — | 0.8x | n/a | 174.39 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SA | NYSE | 23.06 | 4.34 | -2.65 | — | 0.4x | n/a | 22.10 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-13 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 121.04 | 8.28 | -2.61 | — | 0.4x | n/a | 111.78 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-10 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| Q | NYSE | 121.69 | 3.88 | -2.54 | — | 0.7x | n/a | 117.15 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-04 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HLIT | NASDAQ | 11.09 | 4.03 | -2.52 | — | 0.7x | n/a | 10.66 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-02 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGI | NYSE | 29.21 | 3.62 | -2.50 | — | 0.8x | n/a | 28.19 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 596.11 | 1.70 | -2.42 | — | 0.9x | n/a | 586.16 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SAIL | NASDAQ | 27.46 | 17.65 | -2.40 | — | 0.6x | n/a | 23.34 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-09-09 (86d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSFT | NASDAQ | 467.11 | -1.98 | -2.37 | — | 1.7x | n/a | 476.54 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTAP | NASDAQ | 175.19 | 4.56 | -2.33 | — | 0.7x | n/a | 167.55 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-01 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $2.14 |
| ETN | NYSE | 356.01 | 1.11 | -2.29 | — | 0.8x | n/a | 352.11 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-03 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | 82.08 | 0.27 | -2.29 | — | 0.7x | n/a | 81.86 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-28 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CUBI | NYSE | 73.42 | -7.20 | 2.29 | — | 1.7x | n/a | 79.12 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-22 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSQL | NASDAQ | 5.1 | 12.58 | -2.25 | — | 0.3x | n/a | 4.53 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-06 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 5.82 | -8.92 | -2.23 | — | 0.4x | n/a | 6.39 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-09 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CME | NASDAQ | 317.08 | -2.02 | 2.18 | — | 2.1x | n/a | 323.63 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-21 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SECZ | NYSE | 6.47 | -8.74 | -2.16 | — | 0.4x | n/a | 7.09 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-09 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PVH | NYSE | 100.11 | 6.06 | -2.11 | — | 0.9x | n/a | 94.39 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-03 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-03 (Nasdaq earnings calendar; no headline lookup), consensus EPS $2.60 |
| CPRT | NASDAQ | 27.77 | -6.37 | 2.09 | — | 1.1x | n/a | 29.66 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-01 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.40 |
| LLY | NYSE | 1390.95 | -1.39 | 2.07 | — | 1.5x | n/a | 1410.55 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-10-29 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRL | NASDAQ | 72.26 | -4.65 | 2.07 | — | 0.8x | n/a | 75.78 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-12-02 (2d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0 |
| AGLT | NASDAQ | 8.77 | 4.03 | 2.05 | — | 0.3x | n/a | 8.43 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-16 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DIOD | NASDAQ | 88.57 | 5.25 | -2.02 | — | 0.3x | n/a | 84.15 | yahoo_chart_daily | 2026-12-02 | US-listed | 2026-11-05 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PLTR | NASDAQ | -1.13 | -2.00 | — | 0.4x | n/a | 183.84 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PGR | NYSE | -0.44 | 1.99 | — | 0.4x | n/a | 229.37 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | -12.66 | -1.98 | — | 2.5x | n/a | 19.90 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CEG | NASDAQ | 0.90 | -1.98 | — | 0.3x | n/a | 261.14 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPCX | NASDAQ | -0.81 | -1.92 | — | 0.3x | n/a | 139.87 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DOCS | NYSE | -4.79 | -1.89 | — | 2.6x | n/a | 29.44 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 16.40 | -1.89 | — | 3.5x | n/a | 102.01 | yahoo_chart_daily | 2026-12-02 | US-listed | — | Q4 2026 results, report date 2026-11-30 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.38) |
| NEM | NYSE | 2.38 | -1.88 | — | 0.8x | n/a | 108.26 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SHOP | NASDAQ | -1.15 | -1.86 | — | 0.4x | n/a | 142.56 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SWKS | NASDAQ | 6.00 | -1.86 | — | 1.8x | n/a | 77.30 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SNOW | NYSE | -5.07 | -1.80 | — | 1.7x | n/a | 298.75 | yahoo_chart_daily | 2026-12-02 | US-listed | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.32) |
| MBLY | NASDAQ | 3.92 | -1.79 | — | 1.1x | n/a | 4.85 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SHLS | NASDAQ | -3.34 | -1.76 | — | 0.5x | n/a | 7.63 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 13.23 | -1.76 | — | 2.7x | n/a | 329.98 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SYK | NYSE | -0.73 | 1.75 | — | 0.5x | n/a | 315.97 | yahoo_chart_daily | 2026-12-02 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IG | denmark | OMXCOP | 14.88 | +7.05 | DKK | 4.6x | n/a | 13.90 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | US line (OTC:IGDFF) | — | — | no catalyst lookup (outside the per-run budget) |
| CYNCA | sweden | OMXSTO | 33.45 | +7.04 | SEK | 5.9x | n/a | 31.25 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-10-22 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| NRC | norway | OSL | 9.31 | +6.77 | NOK | 5.8x | n/a | 8.72 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-05 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| CLAS_B | sweden | OMXSTO | 544.5 | +6.14 | SEK | 4.6x | n/a | 513.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-12-03 (1d ago) | Y | Clas Ohlson Q2 2027 (ended Oct 31): operating profit slightly below expectations; Pareto expects to raise estimates after strong November sales; broker Alandsbanken negative on the report (reported 2026-12-03) |
| SENSO | finland | OMXHEX | 23.72 | +5.89 | EUR | 1.7x | n/a | 22.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-09-03 (92d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 104.4 | -5.86 | EUR | 1.0x | n/a | 110.90 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-18 (16d ago) | — | no catalyst lookup (outside the per-run budget) |
| DBG | france | EURONEXT | 8.385 | +5.74 | EUR | 3.6x | n/a | 7.93 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-12-03 (1d ago) | Y | Derichebourg FY2026 (ended Sep 30): revenue EUR 4.17bn, +25%; net income EUR 148.1M; proposes doubling the dividend to EUR 0.26/share and raises its 2027 ambitions (reported 2026-12-03) |
| TRUE_B | sweden | OMXSTO | 26.59 | +5.73 | SEK | 2.1x | n/a | 25.15 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-03 (31d ago) | — | no catalyst lookup (outside the per-run budget) |
| SREN | switzerland | SIX | 144.15 | -5.54 | CHF | 6.6x | n/a | 152.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-08-06 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| NOKIA | finland | OMXHEX | 7.298 | -5.39 | EUR | 1.4x | n/a | 7.71 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | ADR (NYSE:NOK) | 2026-10-22 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| ABVX | france | EURONEXT | 74.9 | -5.37 | EUR | 1.7x | n/a | 79.15 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-09-21 (74d ago) | N | Piper Sandler 38th Annual Healthcare Conference presentation: obefazimod ulcerative-colitis data (48% endoscopic remission at week 52 on the high dose vs 10% on placebo) and the regulatory/commercial timeline for a US launch |
| VITR | sweden | OMXSTO | 122.9 | +5.22 | SEK | 4.8x | n/a | 116.80 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-10-22 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 105.8 | -5.20 | EUR | 0.9x | n/a | 111.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-05 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| ACP | poland | GPW | 247.6 | +5.05 | PLN | 2.6x | n/a | 235.70 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-26 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 14 | +4.87 | NOK | 2.8x | n/a | 13.35 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-26 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| GXI | germany | XETR | 35.02 | +4.60 | EUR | 1.9x | n/a | 33.48 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-10-30 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 8.11 | -4.59 | EUR | 0.8x | n/a | 8.50 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-05 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAF | germany | XETR | 53.1 | -4.50 | EUR | 1.1x | n/a | 55.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-04 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| APR | norway | OSL | 37.8 | +4.42 | NOK | 1.2x | n/a | 36.20 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-10-29 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| KGH | poland | GPW | 247.4 | -4.22 | PLN | 1.3x | n/a | 258.30 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-17 (17d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASM | netherlands | EURONEXT | 636.8 | -3.95 | EUR | 1.1x | n/a | 663.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | US line (OTC:ASMXF) | 2026-10-27 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| PHO | norway | OSL | 43.5 | +3.94 | NOK | 1.6x | n/a | 41.85 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-10-28 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 107.4 | +3.87 | PLN | 2.4x | n/a | 103.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-20 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| AJB | uk | LSE | 607.5 | +3.85 | GBX | 2.8x | n/a | 585.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-12-03 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| ART | spain | BME | 28.3 | -3.74 | EUR | 1.8x | n/a | 29.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | ADR (OTC:SURRY) | 2026-07-28 (129d ago) | — | no catalyst lookup (outside the per-run budget) |
| AG1 | germany | XETR | 14.67 | +3.67 | EUR | 1.1x | n/a | 14.15 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-04 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| KNOS | uk | LSE | 1073 | +3.57 | GBX | 1.8x | n/a | 1036.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-09 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| REL | uk | LSE | 3208 | +3.52 | GBX | 3.3x | n/a | 3099.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-07-23 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| RHM | germany | XETR | 792 | +3.48 | EUR | 1.5x | n/a | 765.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-11-05 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| DIE | belgium | EURONEXT | 176.4 | -3.40 | EUR | 2.7x | n/a | 182.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | live | none | 2026-09-09 (86d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PMV | ASX | 11.84 | -12.68 | AUD | 6.8x | n/a | 13.56 | yahoo_chart_daily | 2026-12-02 | 2026-12-04 | settled | none | 2026-09-23 (72d ago) | — | no catalyst lookup (outside the per-run budget) |
| SRL | ASX | 13.87 | -12.66 | AUD | 1.8x | n/a | 15.88 | yahoo_chart_daily | 2026-12-02 | 2026-12-04 | settled | none | 2026-09-07 (88d ago) | N | no fresh catalyst found (Dec 4 ASX filing was a Letter to Option Holders released after the session; the move follows a run from A$9.93 on Nov 25 to A$15.88 on Dec 2) |
| WBT | ASX | 2.04 | -12.07 | AUD | 3.1x | n/a | 2.32 | yahoo_chart_daily | 2026-12-02 | 2026-12-04 | settled | none | 2026-08-28 (98d ago) | N | no fresh catalyst found (the ASX filings in the window are housekeeping: a substantial-holder notice and an application for quotation of securities, both Dec 1) |
| BRE | ASX | 2.27 | -10.63 | AUD | 2.4x | n/a | 2.54 | yahoo_chart_daily | 2026-12-02 | 2026-12-04 | settled | none | 2026-08-27 (99d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| POLA | indonesia | IDX | 125 | +31.58 | IDR | 8.5x | n/a | 95.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688709 | china | SSE | 25.24 | +20.02 | CNY | 4.8x | n/a | 21.03 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2025-08-29 (462d ago) | — | no catalyst lookup (outside the per-run budget) |
| 688489 | china | SSE | 49.61 | +20.00 | CNY | 2.9x | n/a | 41.34 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-10-26 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| 688656 | china | SSE | 121.48 | +20.00 | CNY | 4.7x | n/a | 101.23 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2025-10-30 (400d ago) | — | no catalyst lookup (outside the per-run budget) |
| CSMI | indonesia | IDX | 206 | +17.05 | IDR | 2.5x | n/a | 176.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NDR | thailand | SET | 1.66 | +15.28 | THB | 6.0x | n/a | 1.44 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SMIL | indonesia | IDX | 398 | +15.03 | IDR | 5.7x | n/a | 346.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ZAA | thailand | SET | 1.03 | -10.43 | THB | 4.4x | n/a | 1.15 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 2281 | ksa | TADAWUL | 54.1 | +9.96 | SAR | 3.9x | n/a | 49.20 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-08 (26d ago) | N | no company-specific catalyst found - Tanmiah Food was the top Tadawul performer at the Dec 3 close (+9.96% to SAR 54.10), with sector gains led by Energy & Utilities, Media & Publishing and Agriculture & Food |
| WPH | thailand | SET | 6.72 | +9.45 | THB | 7.9x | n/a | 6.14 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2025-08-14 (477d ago) | N | no fresh catalyst found (no company release or SET news item found for the session) |
| THL | newzealand | NZX | 2.75 | +9.13 | NZD | 4.9x | n/a | 2.52 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-24 (102d ago) | — | no catalyst lookup (outside the per-run budget) |
| 2287 | ksa | TADAWUL | 20.66 | +9.02 | SAR | 4.6x | n/a | 18.95 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-04 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| 9517 | ksa | TADAWUL | 12.5 | -8.42 | SAR | 2.4x | n/a | 13.65 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CC3 | singapore | SGX | 1.17 | +4.46 | SGD | 3.6x | n/a | 1.12 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-12 (114d ago) | N | StarHub to sell its remaining 38.92% stake in cybersecurity unit Ensign Infosecurity to a Temasek-owned unit for S$330M, a gain on disposal of about S$10.1M, while it is acquiring M1 from Keppel in an all-share deal |
| U10 | singapore | SGX | 2.86 | -3.70 | SGD | 1.6x | n/a | 2.97 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-07 (119d ago) | — | no catalyst lookup (outside the per-run budget) |
| EB5 | singapore | SGX | 2.79 | -3.46 | SGD | 1.1x | n/a | 2.89 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-13 (113d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLG | newzealand | NZX | 13.12 | -3.17 | NZD | 2.4x | n/a | 13.55 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-03-27 (252d ago) | — | no catalyst lookup (outside the per-run budget) |
| FCG | newzealand | NZX | 5.47 | +3.01 | NZD | 1.8x | n/a | 5.31 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-03-23 (256d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 4 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 0 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 220 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=206 mismatch=3 unverified=1 stale_reference=3
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 176, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.96pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "WDC", "tv": -0.053, "yahoo": 2.036, "delta": -2.089, "ref_delta_pct": 2.036, "tv_implied_ref": 329.78, "yahoo_ref": 323.2, "yahoo_date": "2026-12-03", "yahoo_ref_date": "2026-12-02", "verdict": "stale_reference"}, {"region": "india", "symbol": "DIGIKORE.NS", "tv": 20.0, "yahoo": 19.87, "delta": 0.13, "ref_delta_pct": 19.87, "tv_implied_ref": 27.75, "yahoo_ref": 23.15, "yahoo_date": "2026-12-02", "yahoo_ref_date": "2026-12-01", "verdict": "stale_reference"}, {"region": "india", "symbol": "RBMINFRA.NS", "tv": -19.989, "yahoo": -5.216, "delta": -14.773, "ref_delta_pct": -5.216, "tv_implied_ref": 175.35, "yahoo_ref": 185.0, "yahoo_date": "2026-12-02", "yahoo_ref_date": "2026-12-01", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 3 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=4 within_3pp=9 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "CURV", "tv": -26.087, "yahoo": -30.435, "delta": 4.348, "yahoo_asof": "08:03"}]
- markets_with_lt5_rows: ['uk:less=2', 'france:egreater=4', 'france:less=2', 'netherlands:egreater=1', 'netherlands:less=1', 'belgium:egreater=0', 'belgium:less=1', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=1', 'italy:egreater=0', 'italy:less=2', 'switzerland:egreater=0', 'switzerland:less=2', 'spain:egreater=2', 'spain:less=1', 'norway:less=1', 'denmark:egreater=1', 'denmark:less=1', 'finland:egreater=1', 'finland:less=2', 'poland:egreater=2', 'poland:less=3', 'austria:egreater=0', 'austria:less=2', 'greece:egreater=2', 'greece:less=0', 'singapore:egreater=2', 'newzealand:egreater=3', 'newzealand:less=3', 'ksa:less=4']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=42 deduped_against_pass_a_b=20 published=22 (up=6 down=36)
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
- bod_no_extended_hours: 124 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 8 US + 3 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 8 US + 3 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=121) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 10, calendar 7, asx 0, screener 174. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 21 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 98d | 0 | 0 |
| austria | 1 | 0 | 29d | 0 | 1 |
| belgium | 1 | 0 | 86d | 0 | 0 |
| china | 3 | 0 | 400d | 0 | 0 |
| denmark | 1 | 1 | n/a | 0 | 0 |
| finland | 3 | 0 | 43d | 0 | 1 |
| france | 3 | 0 | 16d | 1 | 2 |
| germany | 4 | 0 | 30d | 0 | 3 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| ksa | 3 | 1 | 30d | 0 | 2 |
| netherlands | 1 | 0 | 38d | 0 | 0 |
| newzealand | 3 | 0 | 252d | 0 | 0 |
| norway | 4 | 0 | 36d | 0 | 2 |
| poland | 3 | 0 | 14d | 0 | 3 |
| singapore | 3 | 0 | 114d | 0 | 0 |
| spain | 1 | 0 | 129d | 0 | 0 |
| sweden | 4 | 0 | 43d | 1 | 1 |
| switzerland | 1 | 0 | 120d | 0 | 0 |
| thailand | 3 | 2 | 477d | 0 | 0 |
| uk | 3 | 0 | 25d | 1 | 2 |
| us | 139 | 0 | 30d | 15 | 76 |
- earnings_tiers: fresh=0 near=10 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 22 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'denmark': 1, 'sweden': 4, 'norway': 4, 'finland': 3, 'france': 3, 'switzerland': 1, 'austria': 1, 'poland': 3, 'germany': 4, 'netherlands': 1, 'uk': 3, 'spain': 1, 'belgium': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'china': 3, 'india': 3, 'thailand': 3, 'ksa': 3, 'newzealand': 3, 'singapore': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — SAKSOFT.BO: the reference close could not be resolved (429 or a bad body)

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-04 candidates=554 amc_reactions=0 pre_gaps=139 eu_reactions=30 asx_reactions=4 apac_reactions=18 catalyst_lookups=16 bod=124 pass_b2_candidates=42 pass_b2_dedup=20 pass_b2_published=22 earnings_calendar_rows=121 earnings_tiers_fresh=0 earnings_tiers_near=10 earnings_field_stale_rows=0 earnings_dates_catalog=10 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=3 rows_dropped_unresolved_ref=1 degraded_sources=1`
