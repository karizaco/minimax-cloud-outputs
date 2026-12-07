# Earnings reaction scanner — 2026-12-07

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-07 08:10:29 Mon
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

- 0 AMC reactions, 135 pre-market gaps, 124 without extended-hours data; 30 EU/UK and 4 ASX movers, 19 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 24 names (5 up, 19 down); 17 were already a Pass A/B row and are recorded as dedupes, and 7 reached a table.
- Biggest US extended-hours move: MOD PRE_GAP (47.23%).
- Biggest EU/UK move: HNSA (-20.78%, sweden).
- Biggest ASX move: INA (-17.46%).
- Biggest APAC/Gulf move: 688845 (-21.55%, china).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 150 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 33 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  EPRX — -44.82%, 4.59% mean absolute daily move over the last 20 completed sessions, 9.8x that average, reference close 6.43 dated 2026-12-03, US access: US-listed, the move now (-44.82%) is larger than the move it follows (-2.49%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  ENEA — +10.66%, 1.41% mean absolute daily move over the last 20 completed sessions, 7.6x that average, reference close 56.30 dated 2026-12-04, US access: none, the move now (+10.66%) is larger than the move it follows (-1.92%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  INA — -17.46%, 1.62% mean absolute daily move over the last 20 completed sessions, 10.8x that average, reference close 5.27 dated 2026-12-03, US access: none, the move now (-17.46%) is larger than the move it follows (+0.38%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MOD | NYSE | 142.59 | -3.66 | 47.23 | — | 9.1x | n/a | 148.01 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EPRX | NASDAQ | 6.27 | -2.49 | -44.82 | — | 9.8x | n/a | 6.43 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BHF | NASDAQ | 43.78 | -2.36 | -14.87 | — | 7.0x | n/a | 44.84 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SILC | NASDAQ | 40.97 | 7.82 | 9.44 | — | 1.3x | n/a | 38.00 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | 410.65 | -3.32 | -8.65 | — | 3.1x | n/a | 424.76 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-21 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRHC | NASDAQ | 131.01 | -25.40 | -8.40 | — | 1.9x | n/a | 175.62 | yahoo_chart_daily | 2026-12-03 | US-listed | 2023-08-04 (1221d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LAES | NASDAQ | 3.37 | -4.53 | 7.97 | — | 0.7x | n/a | 3.53 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-09-10 (88d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 102.46 | 1.33 | -7.12 | — | 1.0x | n/a | 101.12 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 244.3 | -9.53 | -6.47 | — | 0.9x | n/a | 270.04 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 47.94 | -12.23 | -6.30 | — | 0.8x | n/a | 54.62 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 23.07 | -13.60 | -6.29 | — | 0.6x | n/a | 26.70 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-16 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBLX | NYSE | 59.74 | 4.62 | 6.14 | — | 1.7x | n/a | 57.10 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 727.08 | -4.47 | -5.99 | — | 1.0x | n/a | 761.10 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-09-30 (68d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 101.65 | -11.49 | -5.93 | — | 0.7x | n/a | 114.85 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 51.43 | -10.06 | -5.62 | — | 0.7x | n/a | 57.18 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 215.51 | -5.14 | -5.57 | — | 0.7x | n/a | 227.18 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-22 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 138.81 | -7.81 | -5.46 | — | 1.0x | n/a | 150.57 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-17 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 39.25 | -10.24 | -5.43 | — | 0.8x | n/a | 43.73 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 451.14 | -8.01 | -5.42 | — | 0.9x | n/a | 490.43 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHU | NASDAQ | 44.33 | -5.44 | -5.26 | — | 1.0x | n/a | 46.88 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 65.43 | -10.96 | -5.24 | — | 0.8x | n/a | 73.48 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-22 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADIG | NYSE | 9.86 | -1.00 | -5.17 | — | 0.9x | n/a | 9.96 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 36.7 | -11.29 | -5.15 | — | 0.6x | n/a | 41.37 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 577.87 | -5.68 | -5.14 | — | 0.8x | n/a | 612.64 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRK | NASDAQ | 53.31 | -8.57 | 5.05 | — | 1.8x | n/a | 58.31 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 9.51 | -10.62 | 5.04 | — | 0.7x | n/a | 10.64 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 20.5 | -7.32 | -5.02 | — | 0.8x | n/a | 22.12 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 785.17 | -6.68 | -4.99 | — | 1.3x | n/a | 841.39 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 14.49 | -10.39 | -4.76 | — | 0.7x | n/a | 16.17 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-07 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 46.4 | -9.50 | -4.74 | — | 0.7x | n/a | 51.27 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-22 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 191.54 | -6.81 | -4.67 | — | 1.0x | n/a | 205.54 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 43.8 | -5.58 | -4.66 | — | 0.8x | n/a | 46.39 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-06 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 315.64 | -4.29 | -4.65 | — | 0.9x | n/a | 329.78 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-22 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 543.12 | -6.63 | -4.63 | — | 0.8x | n/a | 581.69 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 140.75 | -10.34 | -4.62 | — | 0.8x | n/a | 156.99 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-20 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 151.91 | -5.91 | -4.61 | — | 0.8x | n/a | 161.45 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-12-01 (6d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.79 |
| IONQ | NYSE | 30.99 | -10.54 | 4.55 | — | 0.6x | n/a | 34.64 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 201.43 | -7.39 | -4.46 | — | 0.6x | n/a | 217.50 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 102.25 | -9.95 | -4.45 | — | 0.7x | n/a | 113.55 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-12-01 (6d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.03 |
| ANT | NASDAQ | 126 | 4.10 | -4.18 | — | 0.7x | n/a | 121.04 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FORM | NASDAQ | 79.83 | -7.85 | -4.17 | — | 0.8x | n/a | 86.63 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMTC | NASDAQ | 105.37 | -7.06 | -4.15 | — | 0.6x | n/a | 113.37 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-23 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 7 | -5.28 | -4.14 | — | 0.7x | n/a | 7.39 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 36.95 | -8.56 | -4.14 | — | 0.7x | n/a | 40.41 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENTG | NASDAQ | 159.35 | -6.69 | -4.10 | — | 0.7x | n/a | 170.78 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 31.49 | -7.68 | -4.06 | — | 0.6x | n/a | 34.11 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAR | NASDAQ | 7.51 | -6.13 | -3.99 | — | 0.7x | n/a | 8.00 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-09 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 10.675 | -11.26 | 3.98 | — | 0.5x | n/a | 12.03 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 355.17 | -5.59 | -3.98 | — | 0.7x | n/a | 376.18 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-24 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 8.09 | -7.44 | -3.96 | — | 0.5x | n/a | 8.74 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 58.51 | -7.22 | -3.95 | — | 0.8x | n/a | 63.06 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALM | NASDAQ | 7.35 | -9.82 | -3.95 | — | 0.7x | n/a | 8.15 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACMR | NASDAQ | 41.62 | -9.42 | -3.94 | — | 0.7x | n/a | 45.95 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 112.41 | -5.79 | -3.93 | — | 0.8x | n/a | 119.32 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-18 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 112.93 | -5.60 | -3.92 | — | 0.8x | n/a | 119.63 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 205.1 | -10.90 | -3.86 | — | 0.8x | n/a | 230.19 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-26 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHOP | NASDAQ | 141.67 | 0.53 | 3.83 | — | 1.4x | n/a | 140.92 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIEN | NYSE | 278.01 | -5.25 | -3.76 | — | 0.7x | n/a | 293.40 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-09-03 (95d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SAIL | NASDAQ | 26.27 | -4.33 | 3.73 | — | 1.0x | n/a | 27.46 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-09-09 (89d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | 24.68 | -5.33 | -3.73 | — | 0.7x | n/a | 26.07 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIAV | NASDAQ | 30.95 | -6.27 | -3.72 | — | 0.7x | n/a | 33.02 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 14.48 | -11.17 | -3.66 | — | 0.5x | n/a | 16.30 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 235.6 | -7.58 | -3.66 | — | 0.7x | n/a | 254.92 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMCI | NASDAQ | 24.53 | -5.40 | -3.63 | — | 0.8x | n/a | 25.93 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SANM | NASDAQ | 153.94 | -7.07 | -3.60 | — | 0.7x | n/a | 165.65 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-09 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 105.36 | -17.71 | -3.59 | — | 0.5x | n/a | 128.03 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 7.28 | -8.08 | -3.57 | — | 0.5x | n/a | 7.92 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAON | NASDAQ | 78.44 | -7.20 | 3.54 | — | 0.9x | n/a | 84.53 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-09 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NLST | NASDAQ | 5.65 | 5.41 | -3.54 | — | 0.5x | n/a | 5.36 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 59.13 | -7.97 | -3.53 | — | 0.5x | n/a | 64.25 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 133.15 | -8.25 | -3.39 | — | 0.5x | n/a | 145.12 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SATA | NASDAQ | 75.65 | -9.40 | 3.37 | — | 1.4x | n/a | 83.50 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-06 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JCI | NYSE | 144.29 | -2.27 | -3.36 | — | 1.7x | n/a | 147.64 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLEX | NASDAQ | 73.98 | -7.69 | -3.35 | — | 0.7x | n/a | 80.14 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRL | NASDAQ | 301.53 | -7.24 | -3.33 | — | 0.7x | n/a | 325.08 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAMT | NASDAQ | 99.21 | -5.15 | -3.31 | — | 0.7x | n/a | 104.60 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OCUL | NASDAQ | 5.78 | -9.12 | 3.29 | — | 0.9x | n/a | 6.36 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-09 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFB | NASDAQ | 221.24 | -5.43 | -3.27 | — | 0.7x | n/a | 233.95 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MKSI | NASDAQ | 208.82 | -6.47 | -3.27 | — | 0.7x | n/a | 223.27 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 11.03 | -14.50 | -3.26 | — | 0.5x | n/a | 12.90 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-06 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 33.31 | -8.08 | -3.24 | — | 0.6x | n/a | 36.24 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-26 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABSI | NASDAQ | 11.16 | 5.18 | -3.23 | — | 0.5x | n/a | 10.61 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MTSI | NASDAQ | 226.35 | -8.67 | -3.16 | — | 0.5x | n/a | 247.85 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 196.05 | -2.54 | -3.10 | — | 0.7x | n/a | 201.15 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 10.36 | -12.05 | -3.09 | — | 0.5x | n/a | 11.78 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONTO | NYSE | 188.83 | -7.04 | -3.09 | — | 0.6x | n/a | 203.13 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-09 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CORZ | NASDAQ | 11.71 | -7.36 | -3.07 | — | 0.6x | n/a | 12.64 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEIS | NASDAQ | 221.64 | -6.18 | -3.03 | — | 0.6x | n/a | 236.24 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DIOD | NASDAQ | 84.18 | -4.96 | -3.01 | — | 0.5x | n/a | 88.57 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 196.5 | -6.85 | -3.00 | — | 0.6x | n/a | 210.94 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-21 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MCHP | NASDAQ | 62.5 | -6.49 | -2.96 | — | 0.7x | n/a | 66.84 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 21.9 | -8.79 | -2.92 | — | 0.4x | n/a | 24.01 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 323.13 | -10.47 | -2.87 | — | 0.5x | n/a | 360.91 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GFS | NASDAQ | 38.59 | -6.15 | -2.85 | — | 0.8x | n/a | 41.12 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FIX | NYSE | 1183.17 | -5.40 | -2.80 | — | 0.7x | n/a | 1250.67 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-22 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMSC | NASDAQ | 25.26 | -5.89 | -2.79 | — | 0.6x | n/a | 26.84 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 466.61 | 1.02 | 2.73 | — | 0.7x | n/a | 461.91 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-18 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ECG | NYSE | 88.4 | -5.77 | -2.70 | — | 0.7x | n/a | 93.81 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICHR | NASDAQ | 27.13 | -6.58 | -2.69 | — | 0.5x | n/a | 29.04 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ON | NASDAQ | 66.39 | -7.21 | -2.68 | — | 0.6x | n/a | 71.55 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-02 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 321.6 | -6.53 | -2.67 | — | 0.5x | n/a | 344.08 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PI | NASDAQ | 184.3 | -5.84 | -2.66 | — | 0.7x | n/a | 195.73 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1339.74 | -8.12 | -2.65 | — | 0.4x | n/a | 1458.09 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PDFS | NASDAQ | 34.93 | -8.75 | -2.63 | — | 0.5x | n/a | 38.28 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INIO | NASDAQ | 14.89 | -5.88 | -2.62 | — | 0.5x | n/a | 15.82 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-27 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IESC | NASDAQ | 193.52 | -4.79 | -2.58 | — | 0.7x | n/a | 203.25 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-20 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| Q | NYSE | 115.47 | -5.11 | -2.57 | — | 0.7x | n/a | 121.69 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBA | NASDAQ | 35.47 | -7.10 | -2.57 | — | 0.4x | n/a | 38.18 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-24 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 145.65 | -5.60 | -2.51 | — | 0.5x | n/a | 154.29 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NSIT | NASDAQ | 170.5 | 3.22 | -2.48 | — | 0.7x | n/a | 165.18 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QUBT | NASDAQ | 5.63 | -9.34 | 2.48 | — | 0.4x | n/a | 6.21 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-09 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CON | NYSE | 44.48 | 3.73 | 2.47 | — | 1.7x | n/a | 42.88 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 384.01 | 2.77 | -2.47 | — | 0.5x | n/a | 373.65 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLAB | NASDAQ | 26.33 | -5.49 | -2.47 | — | 0.6x | n/a | 27.86 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-08-26 (103d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 8.53 | -9.16 | -2.46 | — | 0.5x | n/a | 9.39 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 97.52 | -9.44 | -2.46 | — | 0.6x | n/a | 107.69 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-09-10 (88d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 18.63 | -8.72 | -2.44 | — | 0.6x | n/a | 20.41 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-04 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POWL | NASDAQ | 168.85 | -7.80 | -2.40 | — | 0.6x | n/a | 183.13 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-16 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ETN | NYSE | 342.78 | -3.72 | -2.40 | — | 0.9x | n/a | 356.01 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-03 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| META | NASDAQ | 625.7 | -0.29 | 2.40 | — | 1.0x | n/a | 627.51 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-21 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLPC | NASDAQ | 278.66 | -4.26 | -2.39 | — | 0.6x | n/a | 291.06 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLXS | NASDAQ | 200.93 | -4.21 | -2.35 | — | 0.8x | n/a | 209.75 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 586.44 | -1.62 | -2.30 | — | 0.9x | n/a | 596.11 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 39.66 | -5.16 | -2.29 | — | 0.6x | n/a | 41.82 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRD | NASDAQ | 56.73 | -5.21 | 2.24 | — | 0.9x | n/a | 59.85 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-29 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACLS | NASDAQ | 105.62 | -4.63 | -2.23 | — | 0.5x | n/a | 110.75 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVMI | NASDAQ | 326.21 | -4.55 | -2.23 | — | 0.5x | n/a | 341.75 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INOD | NASDAQ | 31.355 | -8.51 | -2.22 | — | 0.5x | n/a | 34.27 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-05 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXN | NASDAQ | 282.19 | -4.22 | -2.19 | — | 0.5x | n/a | 294.63 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-21 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFA | NASDAQ | 178.85 | -5.17 | -2.15 | — | 0.5x | n/a | 188.60 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TWST | NASDAQ | 110.08 | -6.85 | -2.07 | — | 0.4x | n/a | 118.18 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-12 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MYRG | NASDAQ | 294.12 | -4.28 | -2.07 | — | 0.6x | n/a | 307.27 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-10-28 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NN | NASDAQ | 10.57 | -4.60 | 2.06 | — | 0.4x | n/a | 11.08 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 317.18 | -7.82 | -2.06 | — | 0.5x | n/a | 344.08 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-09-02 (96d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | 7.33 | -4.56 | -2.05 | — | 0.3x | n/a | 7.68 | yahoo_chart_daily | 2026-12-03 | US-listed | 2026-11-10 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IBM | NYSE | -1.48 | 1.98 | — | 0.7x | n/a | 274.67 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UEC | AMEX | -5.59 | -1.97 | — | 1.3x | n/a | 6.44 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GOOGM | NASDAQ | -1.59 | 1.92 | — | 1.0x | n/a | 42.82 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | -6.83 | -1.90 | — | 1.4x | n/a | 13.17 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FLYW | NASDAQ | 4.08 | 1.90 | — | 1.8x | n/a | 23.29 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ELV | NYSE | 0.38 | 1.82 | — | 0.2x | n/a | 387.47 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CHKP | NASDAQ | 3.10 | 1.79 | — | 1.8x | n/a | 176.28 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FRO | NYSE | 3.03 | 1.76 | — | 1.6x | n/a | 46.90 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NXPI | NASDAQ | -6.35 | -1.71 | — | 1.8x | n/a | 286.82 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | -7.40 | -1.70 | — | 1.5x | n/a | 6.35 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CRS | NYSE | -5.13 | -1.69 | — | 1.3x | n/a | 321.89 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | -3.35 | -1.68 | — | 1.0x | n/a | 82.08 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SNEX | NASDAQ | -4.94 | -1.67 | — | 1.2x | n/a | 39.05 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| METAM | NASDAQ | -0.20 | -1.61 | — | 0.1x | n/a | 50.53 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMBQ | NYSE | -5.03 | -1.59 | — | 0.8x | n/a | 47.10 | yahoo_chart_daily | 2026-12-03 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HNSA | sweden | OMXSTO | 37.06 | -20.78 | SEK | 5.0x | n/a | 46.78 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-11 (26d ago) | N | Danske Bank downgraded Hansa Biopharma to hold from buy and cut its price target to SEK 51 from SEK 55, with the FDA manufacturing concerns at partner Simtra's Halle site still unresolved ahead of the 2026-12-19 PDUFA date for imlifidase (news dated 2026-12-07) |
| VWS | denmark | OMXCOP | 154.8 | -16.89 | DKK | 5.7x | n/a | 186.25 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-11 (26d ago) | N | a turbine blade broke at a recently completed Dutch offshore wind farm (developer Ecowende), the second such incident for Vestas this year; shares fell as much as 15% in early Copenhagen trading (news dated 2026-12-07) |
| ENEA | sweden | OMXSTO | 62.3 | +10.66 | SEK | 7.6x | n/a | 56.30 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-10-22 (46d ago) | N | Swedish cybersecurity re-rating - Clavister +9%, Advenica +12% and Enea +11% moved together in a sector-wide bid |
| AZT | norway | OSL | 24.2 | +9.50 | NOK | 4.1x | n/a | 22.10 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-05 (32d ago) | N | ArcticZymes launched a tender offer to buy back its own shares on 2026-12-07 (up to 2,000,000 shares, application period 7-9 December, under the AGM authorisation of 2026-05-28) |
| PCELL | sweden | OMXSTO | 21.54 | +8.84 | SEK | 1.4x | n/a | 19.79 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-10-22 (46d ago) | — | no catalyst lookup (outside the per-run budget) |
| CLAV | sweden | OMXSTO | 5.925 | +8.32 | SEK | 2.1x | n/a | 5.47 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-12 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 8.985 | +7.80 | EUR | 1.4x | n/a | 8.34 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-05 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| GMAB | denmark | OMXCOP | 3906 | -6.42 | DKK | 3.9x | n/a | 4174.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-05 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| R3NK | germany | XETR | 35.23 | -5.89 | EUR | 2.7x | n/a | 37.44 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-05 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| VONN | switzerland | SIX | 83.6 | -5.22 | CHF | 5.1x | n/a | 88.20 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-07-24 (136d ago) | N | Swiss regulator FINMA opened a probe into Vontobel's Eastern European client book (Bloomberg/Reuters, news dated 2026-12-04); shares fell more than 3% in pre-market |
| GNS | poland | GPW | 13.85 | -5.14 | PLN | 2.3x | n/a | 14.60 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-30 (7d ago) | — | no catalyst lookup (outside the per-run budget) |
| BITTI | finland | OMXHEX | 37.45 | -5.07 | EUR | 1.8x | n/a | 39.45 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2022-02-10 (1761d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKMS | germany | XETR | 81.2 | -4.81 | EUR | 2.4x | n/a | 85.30 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-12-07 (0d ago) | Y | FY 2025/26 results presented 2026-12-07 (reported 2026-12-07): revenue +24% to EUR 2.7bn, adjusted EBIT +35% to EUR 176m, record order backlog EUR 24.6bn, first dividend of EUR 0.70 proposed - the shares still fell 4.7% |
| PFD | uk | LSE | 198.8 | +4.74 | GBX | 4.7x | n/a | 189.80 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-12 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| VPK | netherlands | EURONEXT | 58.35 | +4.20 | EUR | 3.8x | n/a | 56.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 100.6 | -4.19 | EUR | 0.7x | n/a | 105.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-05 (32d ago) | N | no fresh catalyst found - AT&S fell 4.0% with European AI-linked names lower on renewed AI-financing worries (ASML -0.5%, ASM International -0.9%, Infineon -1.5%); no company-specific release found |
| ABVX | france | EURONEXT | 71.45 | -4.16 | EUR | 1.2x | n/a | 74.55 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-09-21 (77d ago) | N | no fresh catalyst found - Abivax ended the SBF 120 down 3.5% at midday with no company release; Q3 2026 results are expected after the close on 2026-12-14 |
| NDX1 | germany | XETR | 36.94 | -4.00 | EUR | 1.6x | n/a | 38.48 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-05 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRE | spain | BME | 55.5 | -3.98 | EUR | 1.3x | n/a | 57.80 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-25 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| GUBRA | denmark | OMXCOP | 299.8 | -3.91 | DKK | 1.5x | n/a | 312.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-08-20 (109d ago) | — | no catalyst lookup (outside the per-run budget) |
| IFX | germany | XETR | 45.345 | -3.58 | EUR | 1.1x | n/a | 47.03 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-10 (27d ago) | N | European semiconductor names lower as AI-financing worries dragged the sector (ASML -0.5%, ASM International -0.9%); no company release - several managers sold shares on 2026-12-03 to cover bonus tax |
| DFENS | norway | OSL | 14.65 | +3.53 | NOK | 1.7x | n/a | 14.15 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-26 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| TPRO | italy | MIL | 18.78 | -3.49 | EUR | 0.8x | n/a | 19.46 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-08-05 (124d ago) | — | no catalyst lookup (outside the per-run budget) |
| DIG | poland | GPW | 299 | +3.46 | PLN | 2.0x | n/a | 289.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-23 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| APR | norway | OSL | 39.3 | +3.42 | NOK | 0.9x | n/a | 38.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-10-29 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| JSW | poland | GPW | 27.91 | +3.41 | PLN | 1.6x | n/a | 26.99 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-19 (18d ago) | — | no catalyst lookup (outside the per-run budget) |
| KESKOB | finland | OMXHEX | 26.16 | +3.40 | EUR | 3.5x | n/a | 25.30 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-10-29 (39d ago) | N | Kesko B-share rights issue completed - final results published 2026-12-02, the new shares were registered 2026-12-03 and merged into trading from 2026-12-04 |
| ORSTED | denmark | OMXCOP | 144.2 | -3.29 | DKK | 2.0x | n/a | 149.10 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | US line (OTC:DOGEF) | 2026-11-05 (32d ago) | N | the US administration ordered construction on Orsted's Revolution Wind offshore project off Rhode Island to stop (news dated 2026-12-06); Orsted said it will continue with its planned rights issue |
| DBG | france | EURONEXT | 8.6 | +3.18 | EUR | 1.8x | n/a | 8.34 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-05-28 (193d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENA | poland | GPW | 21.08 | -2.77 | PLN | 1.4x | n/a | 21.68 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | live | none | 2026-11-03 (34d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INA | ASX | 4.35 | -17.46 | AUD | 10.8x | n/a | 5.27 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | none | 2026-08-25 (104d ago) | N | Warburg Pincus withdrew its A$2.28bn takeover bid for Ingenia Communities, leaving AVID Property as the sole suitor (news dated 2026-12-07); biggest intraday percentage drop since February 2023 |
| DRO | ASX | 1.29 | -11.34 | AUD | 2.9x | n/a | 1.46 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | none | 2026-08-25 (104d ago) | N | no fresh catalyst found - DroneShield gave back the 2026-12-03 rally that followed its FY27 trading update; no company announcement located for the 2026-12-07 session |
| CU6 | ASX | 1.65 | -9.34 | AUD | 1.9x | n/a | 1.82 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | none | 2026-08-26 (103d ago) | — | no catalyst lookup (outside the per-run budget) |
| AEL | ASX | 1.875 | +9.33 | AUD | 3.9x | n/a | 1.72 | yahoo_chart_daily | 2026-12-03 | 2026-12-07 | settled | none | 2026-08-17 (112d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 688845 | china | SSE | 55.5 | -21.55 | CNY | 1.7x | n/a | 70.75 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| RMKO | indonesia | IDX | 206 | +20.47 | IDR | 6.2x | n/a | 171.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301311 | china | SZSE | 20.2 | +20.02 | CNY | 3.4x | n/a | 16.83 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300741 | china | SZSE | 19.55 | +20.01 | CNY | 4.3x | n/a | 16.29 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| DOLLEX | india | BSE | 49.71 | +19.99 | INR | 6.1x | n/a | 41.43 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ASPI | indonesia | IDX | 850 | +18.06 | IDR | 4.6x | n/a | 720.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NDR | thailand | SET | 1.66 | +15.28 | THB | 6.0x | n/a | 1.44 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| LABA | indonesia | IDX | 113 | +13.00 | IDR | 3.9x | n/a | 100.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ZAA | thailand | SET | 1.03 | -10.43 | THB | 4.4x | n/a | 1.15 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| WPH | thailand | SET | 6.72 | +9.45 | THB | 7.9x | n/a | 6.14 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2025-08-14 (480d ago) | N | no fresh catalyst found - no company announcement located for the SET session in which Wattanapat Hospital Trang rose 9.45% (session dated 2026-12-04) |
| 9618 | ksa | TADAWUL | 41.24 | +7.12 | SAR | 1.1x | n/a | 38.50 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 2110 | ksa | TADAWUL | 215 | +6.91 | SAR | 3.0x | n/a | 201.10 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4147 | ksa | TADAWUL | 6.65 | -6.47 | SAR | 2.6x | n/a | 7.11 | yahoo_chart_daily | 2026-12-06 | 2026-12-07 | settled | none | 2026-08-10 (119d ago) | N | no fresh catalyst found - Consolidated Grunenfelder Saady gave back the previous session's 9.89% surge (7.11 SAR on 2026-12-06, 6.65 SAR on 2026-12-07); no company announcement located |
| G92 | singapore | SGX | 1.08 | -5.26 | SGD | 2.0x | n/a | 1.14 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | 2026-11-12 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| GTK | newzealand | NZX | 4.99 | -5.13 | NZD | 1.2x | n/a | 5.26 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | 2026-11-22 (15d ago) | — | no catalyst lookup (outside the per-run budget) |
| FBU | newzealand | NZX | 3.6 | -4.51 | NZD | 2.5x | n/a | 3.77 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | 2026-08-18 (111d ago) | N | Fletcher Building abandoned a full sale of its residential/development division after a sale review disappointed (news dated 2026-12-06) |
| FCG | newzealand | NZX | 5.71 | +4.39 | NZD | 2.3x | n/a | 5.47 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | 2026-03-23 (259d ago) | — | no catalyst lookup (outside the per-run budget) |
| EB5 | singapore | SGX | 2.69 | -3.58 | SGD | 1.2x | n/a | 2.79 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | 2026-08-13 (116d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.26 | -3.08 | SGD | 0.5x | n/a | 1.30 | yahoo_chart_daily | 2026-12-03 | 2026-12-06 | settled | none | 2026-10-23 (45d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 4 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 217 | yahoo_429: 0 | yahoo_errors: 2 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=203 mismatch=2 unverified=2 stale_reference=2
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 173, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.91pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "ADI", "tv": -0.314, "yahoo": -4.318, "delta": 4.004, "ref_delta_pct": -4.318, "tv_implied_ref": 350.09, "yahoo_ref": 365.89, "yahoo_date": "2026-12-04", "yahoo_ref_date": "2026-12-03", "verdict": "stale_reference"}, {"region": "india", "symbol": "PHANTOMFX.NS", "tv": 19.987, "yahoo": 0.785, "delta": 19.202, "ref_delta_pct": 0.785, "tv_implied_ref": 77.05, "yahoo_ref": 76.45, "yahoo_date": "2026-12-03", "yahoo_ref_date": "2026-12-02", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 2 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=5 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "EPRX", "tv": -44.817, "yahoo": -52.472, "delta": 7.655, "yahoo_asof": "08:10"}, {"symbol": "CRWV", "tv": -6.3, "yahoo": -10.2, "delta": 3.9, "yahoo_asof": "08:10"}]
- markets_with_lt5_rows: ['uk:egreater=2', 'uk:less=3', 'germany:egreater=3', 'france:less=2', 'netherlands:egreater=1', 'netherlands:less=1', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=4', 'italy:less=1', 'switzerland:egreater=0', 'switzerland:less=2', 'spain:egreater=2', 'spain:less=3', 'norway:less=0', 'denmark:egreater=0', 'finland:egreater=2', 'finland:less=1', 'poland:egreater=3', 'poland:less=3', 'austria:egreater=1', 'austria:less=1', 'greece:egreater=0', 'greece:less=1', 'singapore:egreater=0', 'newzealand:egreater=2']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=24 deduped_against_pass_a_b=17 published=7 (up=5 down=19)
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
- catalyst_note: none
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 0 US + 11 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=122) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 2, asx 0, screener 185. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 22 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 104d | 0 | 0 |
| austria | 1 | 0 | 32d | 0 | 0 |
| china | 3 | 3 | n/a | 0 | 0 |
| denmark | 4 | 0 | 32d | 0 | 1 |
| finland | 3 | 0 | 39d | 0 | 0 |
| france | 2 | 0 | 193d | 0 | 0 |
| germany | 4 | 0 | 32d | 1 | 2 |
| india | 1 | 1 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 1 | 0 | 124d | 0 | 0 |
| ksa | 3 | 2 | 119d | 0 | 0 |
| netherlands | 1 | 1 | n/a | 0 | 0 |
| newzealand | 3 | 0 | 111d | 0 | 1 |
| norway | 3 | 0 | 32d | 0 | 1 |
| poland | 4 | 0 | 18d | 1 | 3 |
| singapore | 3 | 0 | 45d | 0 | 1 |
| spain | 1 | 0 | 12d | 0 | 1 |
| sweden | 4 | 0 | 46d | 0 | 2 |
| switzerland | 1 | 0 | 136d | 0 | 0 |
| thailand | 3 | 2 | 480d | 0 | 0 |
| uk | 1 | 0 | 25d | 0 | 1 |
| us | 135 | 0 | 34d | 2 | 35 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 23 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'denmark': 4, 'norway': 3, 'finland': 3, 'germany': 4, 'switzerland': 1, 'poland': 4, 'uk': 1, 'netherlands': 1, 'austria': 1, 'france': 2, 'spain': 1, 'italy': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'china': 3, 'indonesia': 3, 'india': 3, 'thailand': 3, 'ksa': 3, 'singapore': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — XTB-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (XTB-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-07 candidates=514 amc_reactions=0 pre_gaps=135 eu_reactions=29 asx_reactions=4 apac_reactions=19 catalyst_lookups=16 bod=124 pass_b2_candidates=24 pass_b2_dedup=17 pass_b2_published=7 earnings_calendar_rows=122 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=1 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=2 rows_dropped_unresolved_ref=2 degraded_sources=1`
