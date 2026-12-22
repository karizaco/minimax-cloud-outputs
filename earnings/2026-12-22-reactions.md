# Earnings reaction scanner — 2026-12-22

**DEGRADED 1 · US chip export-control selloff · EU rows are live mid-session, not settled**

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-22 08:07:15 Tue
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

- 0 AMC reactions, 108 pre-market gaps, 142 without extended-hours data; 30 EU/UK and 4 ASX movers, 19 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 39 names (5 up, 34 down); 16 were already a Pass A/B row and are recorded as dedupes, and 23 reached a table.
- Biggest US extended-hours move: PEPG PRE_GAP (17.58%).
- Biggest EU/UK move: PCELL (+11.08%, sweden).
- Biggest ASX move: GLF (-13.76%).
- Biggest APAC/Gulf move: ECII (+35.00%, indonesia).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 123 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 1 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 31 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  PEPG — +17.58%, 3.89% mean absolute daily move over the last 20 completed sessions, 4.5x that average, reference close 4.41 dated 2026-12-18, US access: US-listed, the move now (+17.58%) is larger than the move it follows (-0.68%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  BKW — -10.52%, 0.91% mean absolute daily move over the last 20 completed sessions, 11.6x that average, reference close 129.30 dated 2026-12-21, US access: none, the move now (-10.52%) is larger than the move it follows (+0.62%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  GLF — -13.76%, 2.28% mean absolute daily move over the last 20 completed sessions, 6.0x that average, reference close 3.56 dated 2026-12-20, US access: none, the move now (-13.76%) is larger than the move it follows (-2.47%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PEPG | NASDAQ | 4.38 | -0.68 | 17.58 | — | 4.5x | n/a | 4.41 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-10 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UAMY | NYSE | 2.18 | 0.46 | 14.68 | — | 2.9x | n/a | 2.17 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CGEM | NASDAQ | 8.86 | -0.23 | -10.61 | — | 2.6x | n/a | 8.88 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-10 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 40.7 | -1.26 | -8.53 | — | 1.3x | n/a | 41.22 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 16.17 | 19.87 | -8.41 | — | 1.0x | n/a | 13.49 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-16 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 57.82 | 1.37 | -8.34 | — | 1.3x | n/a | 57.04 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 284.54 | -3.00 | -8.03 | — | 1.6x | n/a | 293.34 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-04 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICHR | NASDAQ | 30.65 | -3.86 | -7.98 | — | 1.5x | n/a | 31.88 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 52.84 | -0.94 | -7.78 | — | 1.3x | n/a | 53.34 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-22 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 224.49 | -6.70 | -7.69 | — | 1.3x | n/a | 240.62 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVMI | NASDAQ | 313.71 | -3.99 | -7.23 | — | 1.9x | n/a | 326.74 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTGO | NYSE | 3.48 | -2.25 | 7.19 | — | 2.1x | n/a | 3.56 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-09 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 100.83 | -1.54 | -7.10 | — | 1.3x | n/a | 102.41 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-01 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAMT | NASDAQ | 89.54 | -3.21 | -7.04 | — | 2.0x | n/a | 92.51 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-04 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 34.4 | -2.82 | -6.98 | — | 1.4x | n/a | 35.40 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 191.13 | -3.07 | -6.92 | — | 1.6x | n/a | 197.18 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-21 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 688.78 | -0.35 | -6.79 | — | 1.5x | n/a | 691.19 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FORM | NASDAQ | 81.51 | -3.19 | -6.76 | — | 1.6x | n/a | 84.20 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 42 | -3.27 | -6.67 | — | 1.4x | n/a | 43.42 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-06 (77d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 39.16 | -4.88 | -6.56 | — | 1.3x | n/a | 41.17 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-27 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 174.9 | -0.17 | -6.55 | — | 1.7x | n/a | 175.20 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-01 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 317.75 | -3.20 | -6.15 | — | 1.5x | n/a | 328.26 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACMR | NASDAQ | 39.53 | -4.82 | -6.15 | — | 1.4x | n/a | 41.53 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMRZ | NYSE | 43.34 | 1.71 | 6.07 | — | 3.4x | n/a | 42.61 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 7.82 | -3.34 | -6.01 | — | 1.1x | n/a | 8.09 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 195.08 | 1.70 | -5.98 | — | 1.6x | n/a | 191.81 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 141.38 | -0.80 | -5.96 | — | 0.8x | n/a | 142.52 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 30.75 | 1.99 | -5.95 | — | 1.2x | n/a | 30.15 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 29.04 | -4.47 | -5.88 | — | 0.8x | n/a | 30.40 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-04 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 147.04 | -3.78 | -5.83 | — | 1.4x | n/a | 152.82 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 91.85 | -0.51 | -5.82 | — | 1.0x | n/a | 92.32 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 504.94 | -1.54 | -5.79 | — | 1.2x | n/a | 512.84 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 210.72 | -1.01 | -5.75 | — | 1.1x | n/a | 212.87 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-22 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 25.54 | 3.99 | -5.68 | — | 1.2x | n/a | 24.56 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VVVV | NYSE | 17.9 | 9.55 | 5.59 | — | 1.0x | n/a | 16.34 | yahoo_chart_daily | 2026-12-18 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 110.73 | -0.80 | -5.57 | — | 1.6x | n/a | 111.62 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-27 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 32.41 | -2.23 | -5.55 | — | 1.3x | n/a | 33.15 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-26 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 366.45 | 0.37 | -5.36 | — | 1.1x | n/a | 365.10 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-22 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 31.69 | 1.25 | -5.33 | — | 0.7x | n/a | 31.30 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-16 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 243.38 | -0.17 | -5.31 | — | 1.3x | n/a | 243.80 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-26 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 355.68 | 0.40 | -5.28 | — | 1.1x | n/a | 354.25 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-24 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HWM | NYSE | 246.51 | 2.55 | -5.22 | — | 2.9x | n/a | 240.38 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 190.08 | 2.70 | -5.18 | — | 1.0x | n/a | 185.09 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 35.83 | 2.05 | 5.08 | — | 1.4x | n/a | 35.11 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 375 | -3.20 | -5.07 | — | 1.0x | n/a | 387.40 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 611.68 | -0.31 | -5.05 | — | 1.0x | n/a | 613.57 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-27 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XNDU | NASDAQ | 3.57 | -4.03 | -5.04 | — | 0.8x | n/a | 3.72 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-11 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMCI | NASDAQ | 26.45 | 1.50 | -5.03 | — | 1.2x | n/a | 26.06 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 141.44 | 0.16 | -4.96 | — | 1.4x | n/a | 141.22 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-17 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 140.42 | -3.17 | -4.57 | — | 1.0x | n/a | 145.01 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-20 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 8.11 | -4.70 | -4.44 | — | 0.7x | n/a | 8.51 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGX | NYSE | 380.25 | 6.31 | -4.43 | — | 1.2x | n/a | 357.69 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-03 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GILD | NASDAQ | 155.66 | -0.57 | 4.39 | — | 3.3x | n/a | 156.56 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 800 | -0.79 | -4.38 | — | 0.8x | n/a | 806.37 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-17 (5d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 10.41 | -4.32 | -4.32 | — | 0.8x | n/a | 10.88 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-27 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 822.17 | 0.55 | -4.32 | — | 1.3x | n/a | 817.66 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 11.38 | -7.25 | -4.31 | — | 0.7x | n/a | 12.27 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-07 (76d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 13.5 | -4.80 | -4.30 | — | 0.7x | n/a | 14.18 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LUNR | NASDAQ | 11.2 | 3.51 | -4.26 | — | 0.8x | n/a | 10.82 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 99.37 | -6.40 | -4.10 | — | 0.6x | n/a | 106.17 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONDS | NASDAQ | 5.15 | 10.04 | -4.07 | — | 0.9x | n/a | 4.68 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXN | NASDAQ | 299.03 | -0.29 | -4.02 | — | 1.1x | n/a | 299.90 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-21 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLY | NASDAQ | 22.13 | 4.04 | -3.98 | — | 0.9x | n/a | 21.27 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-10 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 12.78 | -3.26 | -3.97 | — | 0.6x | n/a | 13.21 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-10 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 399.79 | 2.24 | -3.95 | — | 1.3x | n/a | 391.05 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-09 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | 368.22 | 0.29 | -3.90 | — | 0.9x | n/a | 367.15 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-24 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 59.2 | 0.68 | -3.87 | — | 0.9x | n/a | 58.80 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 10.39 | 9.25 | -3.85 | — | 0.7x | n/a | 9.51 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 10.38 | -7.65 | -3.76 | — | 0.6x | n/a | 11.24 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-06 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ETN | NYSE | 337.04 | 0.51 | -3.69 | — | 1.5x | n/a | 335.34 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCN | NYSE | 83.59 | -3.81 | -3.67 | — | 0.9x | n/a | 86.90 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 7.35 | -6.25 | -3.67 | — | 0.6x | n/a | 7.84 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 230.67 | 1.98 | -3.54 | — | 1.1x | n/a | 226.20 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | 79.21 | 0.75 | -3.33 | — | 1.1x | n/a | 78.62 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TD | NYSE | 107.88 | 0.27 | -3.33 | — | 3.3x | n/a | 107.59 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-03 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SLVM | NYSE | 34.99 | 4.45 | 3.29 | — | 1.5x | n/a | 33.50 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-06 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CORZ | NASDAQ | 11.32 | -5.35 | -3.27 | — | 0.7x | n/a | 11.96 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PL | NYSE | 14.14 | 6.88 | -3.25 | — | 0.9x | n/a | 13.23 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-10 (12d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MDA | NYSE | 33.59 | 4.54 | -3.25 | — | 1.3x | n/a | 32.13 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-05 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 581.44 | 1.81 | -3.21 | — | 1.6x | n/a | 571.11 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QCOM | NASDAQ | 165.15 | -2.19 | -3.20 | — | 1.0x | n/a | 168.85 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-04 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CECO | AMEX | 67 | -3.65 | -3.18 | — | 0.8x | n/a | 69.54 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-09 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IAM | NASDAQ | 23.56 | -4.15 | 3.14 | — | 0.4x | n/a | 24.58 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-16 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 148.5 | -4.24 | -3.03 | — | 0.6x | n/a | 155.07 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-10 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 60.82 | -4.83 | -2.99 | — | 0.5x | n/a | 63.91 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-04 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TEM | NASDAQ | 71.22 | 5.18 | -2.98 | — | 0.8x | n/a | 67.71 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 17.55 | -4.57 | -2.96 | — | 0.6x | n/a | 18.39 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-04 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUN | NYSE | 8.21 | 6.90 | -2.90 | — | 0.9x | n/a | 7.68 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TWST | NASDAQ | 139.03 | 6.63 | -2.90 | — | 0.7x | n/a | 130.38 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-12 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PWR | NYSE | 662.64 | 0.70 | -2.85 | — | 0.9x | n/a | 658.01 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASTS | NASDAQ | 32.83 | 16.75 | -2.77 | — | 0.5x | n/a | 28.12 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-09 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MYRG | NASDAQ | 315.02 | 3.56 | -2.74 | — | 0.8x | n/a | 304.19 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.11 | -7.09 | -2.70 | — | 0.5x | n/a | 5.50 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-24 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BB | NYSE | 13.39 | 5.27 | -2.65 | — | 0.7x | n/a | 12.72 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-17 (5d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VOYG | NYSE | 23.71 | 3.45 | 2.57 | — | 0.6x | n/a | 22.92 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RDDT | NYSE | 113.44 | 5.19 | -2.57 | — | 1.3x | n/a | 107.84 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VST | NYSE | 148.9 | 6.46 | -2.48 | — | 1.0x | n/a | 139.86 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-06 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 120.98 | 0.43 | -2.43 | — | 0.8x | n/a | 120.46 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-14 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TLN | NASDAQ | 422.12 | 3.17 | -2.39 | — | 0.9x | n/a | 409.15 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLTR | NASDAQ | 207.04 | 1.36 | -2.38 | — | 0.9x | n/a | 204.26 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-02 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WGS | NASDAQ | 58.87 | 4.55 | -2.33 | — | 0.5x | n/a | 56.31 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-09 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TECK | NYSE | 50.23 | -4.76 | -2.27 | — | 1.0x | n/a | 52.74 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-29 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NOVT | NASDAQ | 143.16 | 9.15 | -2.21 | — | 0.7x | n/a | 131.16 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-09 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 168.13 | 0.52 | -2.15 | — | 1.0x | n/a | 167.26 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-28 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NG | NYSE | 5.29 | 3.12 | -2.08 | — | 0.6x | n/a | 5.13 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-08 (75d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCCO | NYSE | 142.96 | 0.62 | -2.07 | — | 0.9x | n/a | 142.08 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-10-21 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAR | NASDAQ | 148.46 | 8.75 | -2.06 | — | 0.7x | n/a | 136.51 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-11-03 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNPS | NASDAQ | 472.57 | -1.73 | -2.03 | — | 0.7x | n/a | 480.88 | yahoo_chart_daily | 2026-12-18 | US-listed | 2026-12-08 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CDNS | NASDAQ | -0.59 | -1.99 | — | 0.3x | n/a | 324.33 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 6.18 | -1.95 | — | 1.3x | n/a | 374.83 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LLY | NYSE | -0.04 | 1.91 | — | 0.0x | n/a | 1315.00 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MAIR | NYSE | 4.17 | -1.91 | — | 2.2x | n/a | 26.15 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KTOS | NASDAQ | 3.85 | -1.89 | — | 1.5x | n/a | 33.49 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CEG | NASDAQ | 2.58 | -1.86 | — | 0.9x | n/a | 273.67 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MRK | NYSE | 0.04 | 1.82 | — | 0.0x | n/a | 136.02 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SSMR | NYSE | -7.22 | -1.75 | — | 1.4x | n/a | 13.43 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPXC | NYSE | 5.17 | -1.74 | — | 2.3x | n/a | 151.73 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NOG | NYSE | 3.02 | 1.74 | — | 1.4x | n/a | 19.51 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| U | NYSE | 8.39 | -1.74 | — | 2.7x | n/a | 49.94 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| OCUL | NASDAQ | -3.19 | 1.73 | — | 0.8x | n/a | 5.96 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RIVN | NASDAQ | 10.26 | -1.73 | — | 3.4x | n/a | 12.57 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SBGI | NASDAQ | 3.39 | 1.72 | — | 1.6x | n/a | 17.39 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ECG | NYSE | 3.00 | -1.72 | — | 0.9x | n/a | 89.94 | yahoo_chart_daily | 2026-12-18 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PCELL | sweden | OMXSTO | 21.26 | +11.08 | SEK | 2.1x | n/a | 19.14 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-10-22 (61d ago) | N | signs a definitive collaboration agreement with Bosch for large-scale stationary power generation, with an order worth SEK 56.5m (2026-12-22) |
| BKW | switzerland | SIX | 115.7 | -10.52 | CHF | 11.6x | n/a | 129.30 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-08-19 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| BOOZT_DKK | denmark | OMXCOP | 124 | +8.39 | DKK | 6.2x | n/a | 114.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-03 (49d ago) | N | DNB Carnegie upgrades Boozt to Buy from Hold and lifts its target price to SEK 210 from SEK 170 (2026-12-22) |
| SOI | france | EURONEXT | 106.25 | -7.69 | EUR | 2.1x | n/a | 115.10 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-18 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| RKT | uk | LSE | 5046 | -7.65 | GBX | 9.8x | n/a | 5464.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-07-29 (146d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAS | poland | GPW | 11.7 | -7.51 | PLN | 1.3x | n/a | 12.65 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| GENO | norway | OSL | 14.46 | +7.11 | NOK | 6.7x | n/a | 13.50 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-12 (40d ago) | N | opens a Singapore sales office to grow Asia-Pacific sales, and announces two new Executive Vice Presidents (2026-12-22) |
| CENER | belgium | EURONEXT | 21.56 | +6.84 | EUR | 3.7x | n/a | 20.18 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-08-04 (140d ago) | — | no catalyst lookup (outside the per-run budget) |
| CYNCA | sweden | OMXSTO | 38.4 | +5.64 | SEK | 2.8x | n/a | 36.35 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-10-22 (61d ago) | N | no fresh catalyst found - last release was the Isodrän acquisition, and the Vestum-to-Cynca rename with updated financial targets; nothing since 2026-12-03 |
| ATS | austria | VIE | 101.8 | -5.57 | EUR | 1.5x | n/a | 107.80 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-05 (47d ago) | N | no fresh catalyst found - no AT&S release since 2026-11-12; the -5.6% move sits in the European semiconductor selloff after the House passed the MATCH Act export-control package (2026-12-21) |
| IDEX | norway | OSL | 12.95 | -5.47 | NOK | 1.1x | n/a | 13.70 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2025-02-27 (663d ago) | — | no catalyst lookup (outside the per-run budget) |
| YUBICO | sweden | OMXSTO | 289.6 | +5.46 | SEK | 1.5x | n/a | 274.60 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | US line (OTC:YUBCF) | 2026-11-05 (47d ago) | N | beta distribution of next-generation YubiKeys with post-quantum cryptography for enterprise security teams, announced at the YubiNation event (2026-12-22) |
| BONEX | sweden | OMXSTO | 298.2 | +5.15 | SEK | 2.2x | n/a | 283.60 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-10-22 (61d ago) | N | no fresh company release - the shares rebound after Monday's drop on the CERAMENT V De Novo notification (FDA requires supplemental data, submission now estimated for H1 2028; decision published 2026-12-21, article updated 2026-12-22) |
| CMP | poland | GPW | 122.8 | +4.60 | PLN | 2.3x | n/a | 117.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-20 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| AIXA | germany | XETR | 30.08 | -4.57 | EUR | 1.9x | n/a | 31.52 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-10-29 (54d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 11.95 | -4.40 | EUR | 0.6x | n/a | 12.50 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-05 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| ROVI | spain | BME | 70.7 | +4.35 | EUR | 4.9x | n/a | 67.75 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-05 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| AZM | italy | MIL | 37.4 | +4.03 | EUR | 3.4x | n/a | 35.95 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-05 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| SIGN | switzerland | SIX | 16.15 | +3.93 | CHF | 5.0x | n/a | 15.54 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-07-28 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAF | germany | XETR | 49.32 | -3.86 | EUR | 1.3x | n/a | 51.30 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-04 (48d ago) | N | no fresh catalyst found - only a calendar release (group annual financial report set for 2027-03-11, published 2026-12-22); the -3.9% move sits in the European semiconductor selloff after the House passed the MATCH Act (2026-12-21) |
| CE | italy | MIL | 21.08 | +3.74 | EUR | 2.9x | n/a | 20.32 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-05 (47d ago) | N | binding agreement with Mediocredito Centrale to acquire about 97% of BdM Banca, valuing 100% of the bank at EUR 450m, completion expected in H1 2027 (2026-12-22) |
| AKTR | greece | ATHEX | 7.81 | +3.58 | EUR | 1.5x | n/a | 7.54 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| BESI | netherlands | EURONEXT | 137.3 | -3.55 | EUR | 1.6x | n/a | 142.35 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-10-21 (62d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASML | netherlands | EURONEXT | 1251.4 | -3.40 | EUR | 1.5x | n/a | 1295.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | ADR (NASDAQ:ASML) | 2026-10-14 (69d ago) | N | House passed the MATCH Act export-control package 331-0 on 2026-12-21; ASML warns it could disrupt supply chains and China sales, and says it still plans to expand DUV immersion capacity (2026-12-22) |
| BAMI | italy | MIL | 14.365 | +3.31 | EUR | 2.3x | n/a | 13.90 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-08-05 (139d ago) | N | up 3.4% in a banking-led Milan rally (FTSE MIB +0.67%, banking index +1.3%); Reuters attributes the move to M&A activity (2026-12-22) - no Banco BPM company release in the window |
| HUNT | norway | OSL | 28.3 | +3.28 | NOK | 0.8x | n/a | 27.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2024-05-30 (936d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASM | netherlands | EURONEXT | 621 | -3.27 | EUR | 1.5x | n/a | 642.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | US line (OTC:ASMXF) | 2026-10-27 (56d ago) | — | no catalyst lookup (outside the per-run budget) |
| SALM | norway | OSL | 564 | +3.01 | NOK | 1.9x | n/a | 547.50 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-11-03 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| BEKB | belgium | EURONEXT | 48 | +3.00 | EUR | 1.4x | n/a | 46.60 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | 2026-07-30 (145d ago) | — | no catalyst lookup (outside the per-run budget) |
| CGEO | uk | LSE | 4880 | -2.79 | GBX | 1.6x | n/a | 5020.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | live | none | — | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GLF | ASX | 3.07 | -13.76 | AUD | 6.0x | n/a | 3.56 | yahoo_chart_daily | 2026-12-20 | 2026-12-22 | settled | none | 2026-08-23 (121d ago) | N | trading update - sells 43 completed display homes to LDR Capital for A$33.7m and reaffirms FY26 earnings guidance; shares hit a 52-week low of A$3.03 intraday (2026-12-21) |
| G6M | ASX | 2.21 | -8.30 | AUD | 4.0x | n/a | 2.41 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2025-07-06 (534d ago) | — | no catalyst lookup (outside the per-run budget) |
| WBT | ASX | 2.43 | +4.74 | AUD | 1.2x | n/a | 2.32 | yahoo_chart_daily | 2026-12-20 | 2026-12-22 | settled | none | 2026-08-28 (116d ago) | N | State Street Corporation and subsidiaries disclose an initial substantial holding of about 5% in Weebit Nano (ASX filing 2026-12-21), with a 'ceasing to be a substantial holder' notice the next day (2026-12-22) |
| CU6 | ASX | 2.12 | +4.43 | AUD | 1.0x | n/a | 2.03 | yahoo_chart_daily | 2026-12-20 | 2026-12-22 | settled | none | 2026-08-26 (118d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ECII | indonesia | IDX | 135 | +35.00 | IDR | 9.7x | n/a | 100.00 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AYLS | indonesia | IDX | 166 | +27.69 | IDR | 8.1x | n/a | 130.00 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| TRUK | indonesia | IDX | 5175 | +25.00 | IDR | 6.1x | n/a | 4140.00 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AGIIL | india | NSE | 306.4 | -20.00 | INR | 6.0x | n/a | 383.00 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MOTISONS | india | BSE | 9.92 | -20.00 | INR | 7.8x | n/a | 12.40 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HUBTOWN | india | BSE | 221 | -20.00 | INR | 4.8x | n/a | 276.25 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301268 | china | SZSE | 11.04 | +20.00 | CNY | 5.7x | n/a | 9.20 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2025-08-28 (481d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300068 | china | SZSE | 1.51 | +19.84 | CNY | 3.6x | n/a | 1.26 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2025-08-14 (495d ago) | — | no catalyst lookup (outside the per-run budget) |
| 301148 | china | SZSE | 52.8 | +16.38 | CNY | 4.7x | n/a | 45.37 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SA | thailand | SET | 5 | -12.28 | THB | 6.4x | n/a | 5.70 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2022-11-08 (1505d ago) | N | no fresh catalyst found - no SET disclosure in the window; the shares fell a second session (5.70 on 2026-12-21, -7.77%, then 5.00 on 2026-12-22, -12.28%) on no company news |
| 4005 | ksa | TADAWUL | 104.8 | -9.97 | SAR | 5.0x | n/a | 116.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-10-29 (54d ago) | — | no catalyst lookup (outside the per-run budget) |
| PRIN | thailand | SET | 1.22 | -8.27 | THB | 10.0x | n/a | 1.33 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4007 | ksa | TADAWUL | 18.79 | -6.19 | SAR | 5.3x | n/a | 20.03 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-10 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| SUN | thailand | SET | 2.14 | +5.94 | THB | 5.6x | n/a | 2.02 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | US line (NASDAQ:GSUN) | 2026-05-11 (225d ago) | N | no fresh catalyst found - no SET disclosure or company news in the window for Sunsweet |
| 4344 | ksa | TADAWUL | 5.81 | -4.60 | SAR | 4.2x | n/a | 6.09 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 4.77 | -4.41 | SGD | 1.1x | n/a | 4.99 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2026-08-12 (132d ago) | N | no company-specific news - AEM was the biggest STI decliner, down 4.4% to S$4.77, as the Asian semiconductor index slipped 2% and Samsung Electronics and SK Hynix lost more than 3% (2026-12-22) |
| MIM | singapore | SGX | 1.51 | -3.82 | SGD | 0.9x | n/a | 1.57 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2026-10-23 (60d ago) | — | no catalyst lookup (outside the per-run budget) |
| MFT | newzealand | NZX | 71.85 | +3.72 | NZD | 3.5x | n/a | 69.27 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2026-11-11 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| SET | singapore | SGX | 1.46 | +3.55 | EUR | 4.2x | n/a | 1.41 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2026-08-12 (132d ago) | — | no catalyst lookup (outside the per-run budget) |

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
- yahoo_calls: 187 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=176 mismatch=1 unverified=0 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 146, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.58pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "0A9M.L", "tv": -4.955, "yahoo": -6.402, "delta": 1.447, "ref_delta_pct": -1.522, "tv_implied_ref": 53.8484, "yahoo_ref": 54.6806, "yahoo_date": "2026-12-16", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 0 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=7 within_3pp=9 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "UAMY", "tv": 14.679, "yahoo": 10.243, "delta": 4.436, "yahoo_asof": "08:06"}]
- markets_with_lt5_rows: ['uk:egreater=1', 'germany:egreater=1', 'france:egreater=3', 'france:less=1', 'netherlands:egreater=0', 'netherlands:less=3', 'belgium:egreater=2', 'belgium:less=0', 'portugal:egreater=1', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=3', 'italy:less=1', 'switzerland:egreater=1', 'switzerland:less=2', 'spain:egreater=1', 'spain:less=0', 'norway:less=1', 'denmark:egreater=1', 'denmark:less=0', 'finland:egreater=0', 'finland:less=2', 'poland:egreater=2', 'poland:less=2', 'austria:egreater=0', 'austria:less=1', 'greece:egreater=1', 'greece:less=1', 'singapore:egreater=3', 'singapore:less=3', 'newzealand:egreater=2', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=39 deduped_against_pass_a_b=16 published=23 (up=5 down=34)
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
- catalyst_note: Catalyst lookups: 0 US + 11 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 0 US + 11 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=8 symbols=0) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 161. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 1 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 24 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 121d | 0 | 0 |
| austria | 1 | 0 | 47d | 0 | 0 |
| belgium | 2 | 0 | 145d | 0 | 0 |
| china | 3 | 1 | 495d | 0 | 0 |
| denmark | 1 | 0 | 49d | 0 | 0 |
| finland | 1 | 0 | 47d | 0 | 0 |
| france | 1 | 0 | 34d | 0 | 0 |
| germany | 2 | 0 | 54d | 0 | 0 |
| greece | 1 | 1 | n/a | 0 | 0 |
| india | 3 | 3 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 3 | 0 | 47d | 0 | 0 |
| ksa | 3 | 1 | 54d | 0 | 0 |
| netherlands | 3 | 0 | 62d | 0 | 0 |
| newzealand | 1 | 0 | 41d | 0 | 0 |
| norway | 4 | 0 | 663d | 0 | 0 |
| poland | 2 | 1 | 32d | 0 | 0 |
| singapore | 3 | 0 | 132d | 0 | 0 |
| spain | 1 | 0 | 47d | 0 | 0 |
| sweden | 4 | 0 | 61d | 0 | 0 |
| switzerland | 2 | 0 | 147d | 0 | 0 |
| thailand | 3 | 1 | 1505d | 0 | 0 |
| uk | 2 | 1 | 146d | 0 | 0 |
| us | 108 | 1 | 48d | 2 | 13 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 23 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'switzerland': 2, 'denmark': 1, 'france': 1, 'uk': 2, 'poland': 2, 'norway': 4, 'belgium': 2, 'austria': 1, 'germany': 2, 'finland': 1, 'spain': 1, 'italy': 3, 'greece': 1, 'netherlands': 3} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'india': 3, 'china': 3, 'thailand': 3, 'ksa': 3, 'singapore': 3, 'newzealand': 1}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2026-12-22: the earnings calendar did not answer

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-22 candidates=511 amc_reactions=0 pre_gaps=108 eu_reactions=29 asx_reactions=4 apac_reactions=19 catalyst_lookups=16 bod=142 pass_b2_candidates=39 pass_b2_dedup=16 pass_b2_published=23 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=1 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=0 degraded_sources=1`
