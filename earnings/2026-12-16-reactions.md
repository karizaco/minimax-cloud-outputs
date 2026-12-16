# Earnings reaction scanner — 2026-12-16

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-16 08:13:21 Wed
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

- 0 AMC reactions, 80 pre-market gaps, 176 without extended-hours data; 29 EU/UK and 4 ASX movers, 16 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 22 names (18 up, 4 down); 5 were already a Pass A/B row and are recorded as dedupes, and 17 reached a table.
- Biggest US extended-hours move: ANNX PRE_GAP (38.59%).
- Biggest EU/UK move: ABSO (+28.96%, sweden).
- Biggest ASX move: VEA (-15.14%).
- Biggest APAC/Gulf move: FILM (+24.35%, indonesia).
- 0 of the 29 EU/UK rows are SETTLED and 29 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 95 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 1 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 29 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  XENE — +19.32%, 1.65% mean absolute daily move over the last 20 completed sessions, 11.7x that average, reference close 41.50 dated 2026-12-14, US access: US-listed, the move now (+19.32%) is larger than the move it follows (+2.00%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  ABSO — +28.96%, 1.11% mean absolute daily move over the last 20 completed sessions, 26.1x that average, reference close 183.00 dated 2026-12-15, US access: none, the move now (+28.96%) is larger than the move it follows (+1.67%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  VEA — -15.14%, 2.26% mean absolute daily move over the last 20 completed sessions, 6.7x that average, reference close 2.51 dated 2026-12-14, US access: none, the move now (-15.14%) is larger than the move it follows (+0.80%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ANNX | NASDAQ | 2.77 | -2.29 | -38.59 | — | 6.6x | n/a | 2.83 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LAES | NASDAQ | 4.005 | 0.88 | -24.09 | — | 1.8x | n/a | 3.97 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-09-10 (97d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XENE | NASDAQ | 42.33 | 2.00 | 19.32 | — | 11.7x | n/a | 41.50 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GYRE | NASDAQ | 4.49 | -0.22 | 17.59 | — | 5.3x | n/a | 4.50 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-05 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALKS | NASDAQ | 53.39 | 0.09 | 15.45 | — | 6.6x | n/a | 53.34 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-03 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXK | NYSE | 6.7 | 1.06 | 14.03 | — | 3.4x | n/a | 6.63 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JBL | NYSE | 237.56 | 1.75 | 13.85 | — | 4.7x | n/a | 233.47 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-12-16 (0d ago) | PRE_GAP | Y | Q1 FY2027 adj EPS $4.96 vs FactSet est $4.05; FY2027 net revenue outlook raised to $50.4bn vs $44.75bn est (reported 2026-12-16) |
| PRAX | NASDAQ | 388.65 | 7.04 | -13.82 | — | 4.0x | n/a | 363.10 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALMR | NASDAQ | 29.51 | 5.28 | -13.59 | — | 2.6x | n/a | 28.03 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-03 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AG | NYSE | 11.77 | 0.17 | -10.88 | — | 3.6x | n/a | 11.75 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-05 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GRAL | NASDAQ | 87 | -11.19 | 7.73 | — | 2.6x | n/a | 97.96 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LPTH | NASDAQ | 5.76 | -1.87 | 5.90 | — | 1.1x | n/a | 5.87 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-10 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 43.07 | 1.10 | 5.64 | — | 0.9x | n/a | 42.60 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-22 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLEX | NASDAQ | 74.68 | 4.39 | 5.57 | — | 1.1x | n/a | 71.54 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 108.97 | 6.80 | 5.52 | — | 0.7x | n/a | 102.03 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-12 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 415.79 | 1.78 | 5.45 | — | 1.0x | n/a | 408.50 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-03 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 43.36 | 0.21 | 5.38 | — | 0.8x | n/a | 43.27 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-02 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABSI | NASDAQ | 6.855 | -33.32 | 5.34 | — | 0.9x | n/a | 10.28 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-12 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 84.31 | 0.73 | 5.33 | — | 0.9x | n/a | 83.70 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-12-01 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 123.18 | -1.87 | 5.24 | — | 0.9x | n/a | 125.53 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-02 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 35.32 | -0.45 | 5.24 | — | 1.0x | n/a | 35.48 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-06 (71d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 203.42 | 1.12 | 5.20 | — | 1.1x | n/a | 201.17 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-26 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WYFI | NASDAQ | 9.14 | 6.78 | 5.14 | — | 0.6x | n/a | 8.56 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-10 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NUAI | NASDAQ | 4.74 | 8.72 | 5.06 | — | 0.6x | n/a | 4.36 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-12 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 41.24 | 4.27 | 4.90 | — | 0.7x | n/a | 39.55 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-10 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRNM | NASDAQ | 10.49 | 6.07 | -4.67 | — | 1.3x | n/a | 9.89 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-10 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NGVT | NYSE | 51.7 | -3.97 | 4.45 | — | 2.1x | n/a | 53.84 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 132.71 | -1.91 | 4.45 | — | 1.0x | n/a | 135.30 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 149.16 | 1.12 | 4.38 | — | 0.9x | n/a | 147.51 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-12-01 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 743.26 | 0.49 | 4.38 | — | 0.7x | n/a | 739.65 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-09-30 (77d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 510.69 | -2.86 | 4.28 | — | 0.8x | n/a | 525.71 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-27 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 313.16 | -0.69 | 4.27 | — | 0.9x | n/a | 315.35 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-22 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 20.4 | 13.08 | 4.22 | — | 0.7x | n/a | 18.04 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SANM | NASDAQ | 160.66 | 4.05 | 4.20 | — | 1.0x | n/a | 154.40 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 31.72 | -3.79 | 4.19 | — | 0.7x | n/a | 32.97 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-05 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 171.27 | -1.85 | 4.10 | — | 0.9x | n/a | 174.49 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-21 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LIFE | NASDAQ | 41.35 | 7.49 | 3.99 | — | 1.3x | n/a | 38.47 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-02 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 290.13 | -2.40 | 3.96 | — | 0.8x | n/a | 297.27 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-12 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 326.59 | 3.38 | 3.95 | — | 0.7x | n/a | 315.90 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-02 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IRDM | NASDAQ | 48.09 | 4.45 | 3.93 | — | 2.5x | n/a | 46.04 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-20 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 51.32 | -1.04 | 3.88 | — | 0.8x | n/a | 51.86 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-29 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 129.22 | 4.88 | 3.88 | — | 0.8x | n/a | 123.21 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-10 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 82.25 | -4.58 | 3.79 | — | 0.6x | n/a | 86.20 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-29 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 298.3 | -0.10 | 3.66 | — | 0.7x | n/a | 298.61 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-24 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 99.16 | -1.09 | 3.58 | — | 0.8x | n/a | 100.25 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-27 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RELY | NASDAQ | 23.72 | -6.36 | 3.46 | — | 1.6x | n/a | 25.33 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 190.48 | 0.66 | 3.42 | — | 1.0x | n/a | 189.23 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-03 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBA | NASDAQ | 31.45 | 5.54 | 3.34 | — | 0.6x | n/a | 29.80 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-24 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RRC | NYSE | 45.44 | -4.62 | 3.12 | — | 1.8x | n/a | 47.64 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-27 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 528.5 | -0.70 | 2.95 | — | 1.2x | n/a | 532.20 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-29 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QNT | NASDAQ | 54.4 | 7.11 | 2.94 | — | 0.4x | n/a | 50.79 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-05 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 706.16 | 0.37 | 2.93 | — | 0.8x | n/a | 703.58 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 9.21 | 5.74 | 2.93 | — | 0.5x | n/a | 8.71 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-06 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GO | NASDAQ | 11.33 | 4.33 | -2.91 | — | 1.1x | n/a | 10.86 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-10 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RDWR | NASDAQ | 42.8 | 5.91 | 2.80 | — | 0.8x | n/a | 40.41 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QCOM | NASDAQ | 145.98 | -1.60 | 2.79 | — | 0.8x | n/a | 148.35 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXN | NASDAQ | 259.04 | -1.07 | 2.74 | — | 0.7x | n/a | 261.85 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-21 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 9.1 | 7.31 | 2.64 | — | 0.5x | n/a | 8.48 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-16 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | 70.39 | -3.24 | 2.64 | — | 0.8x | n/a | 72.75 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | 323.19 | -1.11 | 2.59 | — | 0.6x | n/a | 326.83 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-24 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 22.11 | 3.85 | -2.58 | — | 0.5x | n/a | 21.29 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-18 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FTNT | NASDAQ | 171.6 | 1.92 | 2.56 | — | 0.6x | n/a | 168.37 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HAFN | NYSE | 8.72 | 3.07 | 2.52 | — | 1.1x | n/a | 8.46 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-18 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 349.95 | 0.53 | 2.50 | — | 0.7x | n/a | 348.12 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-12-09 (7d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-09 (Nasdaq earnings calendar; no headline lookup), consensus EPS $3.45 |
| ETN | NYSE | 306.34 | -3.50 | 2.36 | — | 0.8x | n/a | 317.45 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-03 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 439.64 | 2.21 | 2.36 | — | 0.6x | n/a | 430.13 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-18 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FFIV | NASDAQ | 410.68 | 4.18 | 2.27 | — | 0.7x | n/a | 394.22 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-27 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIA | NYSE | 39.28 | -6.30 | -2.24 | — | 0.8x | n/a | 41.92 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOGM | NASDAQ | 39.72 | -1.12 | 2.22 | — | 1.4x | n/a | 40.17 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRVO | NASDAQ | 13.5 | 4.73 | 2.21 | — | 0.4x | n/a | 12.89 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-09 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PWR | NYSE | 581.31 | -1.33 | 2.18 | — | 0.6x | n/a | 589.16 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-29 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BB | NYSE | 11.16 | 4.69 | 2.18 | — | 0.6x | n/a | 10.66 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-09-24 (83d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 106.78 | 7.26 | 2.12 | — | 0.3x | n/a | 99.55 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-30 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APP | NASDAQ | 432.54 | 0.14 | 2.11 | — | 0.6x | n/a | 431.93 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| S | NYSE | 31.83 | 4.95 | 2.10 | — | 0.5x | n/a | 30.33 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-12-03 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FSLY | NASDAQ | 18.81 | 8.67 | 2.07 | — | 0.4x | n/a | 17.31 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-04 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTSK | NASDAQ | 34.05 | 3.78 | 2.06 | — | 0.4x | n/a | 32.81 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-12-02 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NAT | NYSE | 5.9 | -4.38 | 2.03 | — | 0.8x | n/a | 6.17 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-30 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TWST | NASDAQ | 101.34 | 3.05 | 2.03 | — | 0.6x | n/a | 98.34 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-11-12 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 166.97 | 0.29 | -2.00 | — | 0.7x | n/a | 166.48 | yahoo_chart_daily | 2026-12-14 | US-listed | 2026-10-28 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EFOR | NYSE | -5.66 | 1.95 | — | 1.6x | n/a | 36.39 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CVI | NYSE | -5.55 | 1.94 | — | 2.0x | n/a | 26.13 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FLNG | NYSE | -5.95 | 1.93 | — | 3.0x | n/a | 20.34 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LMND | NYSE | 8.52 | 1.93 | — | 2.3x | n/a | 34.84 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TRLV | NYSE | 4.08 | -1.88 | — | 1.0x | n/a | 10.29 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NEXA | NYSE | -4.10 | 1.86 | — | 1.0x | n/a | 9.52 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DIS | NYSE | -1.88 | -1.84 | — | 1.4x | n/a | 132.21 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IBKR | NASDAQ | -3.63 | 1.84 | — | 1.5x | n/a | 77.97 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IOVA | NASDAQ | -3.81 | 1.82 | — | 1.5x | n/a | 6.30 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CDLR | NYSE | -5.47 | 1.80 | — | 2.2x | n/a | 5.30 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | -3.56 | 1.74 | — | 0.7x | n/a | 123.62 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | -4.95 | 1.73 | — | 1.2x | n/a | 5.46 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KMTS | NASDAQ | -14.23 | 1.73 | — | 4.3x | n/a | 28.61 | yahoo_chart_daily | 2026-12-14 | US-listed | — | Q4 2026 results, report date 2026-12-14 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.61) |
| NEM | NYSE | -0.39 | -1.72 | — | 0.1x | n/a | 103.45 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UNH | NYSE | -0.61 | -1.71 | — | 0.3x | n/a | 339.82 | yahoo_chart_daily | 2026-12-14 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABSO | sweden | OMXSTO | 236 | +28.96 | SEK | 26.1x | n/a | 183.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-03 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| RSW | uk | LSE | 5425 | +14.21 | GBX | 6.8x | n/a | 4750.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-09-23 (84d ago) | N | FY2027 trading update: revenue growth expected above 30%, adjusted operating margin mid-20% vs 19% previously (2026-12-16) |
| FRVIA | france | EURONEXT | 8.122 | -9.61 | EUR | 3.9x | n/a | 8.99 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-07-31 (138d ago) | — | no catalyst lookup (outside the per-run budget) |
| DVYSR | sweden | OMXSTO | 63.2 | -9.20 | SEK | 5.3x | n/a | 69.60 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-03 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| KTY | poland | GPW | 1133 | -8.63 | PLN | 5.2x | n/a | 1240.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-26 (51d ago) | — | no catalyst lookup (outside the per-run budget) |
| VWS | denmark | OMXCOP | 169.3 | +8.11 | DKK | 2.2x | n/a | 156.60 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-11 (35d ago) | N | Root-cause analysis finds the Hollandse Kust West blade failure was handling damage, not a design fault; buyback announced (2026-12-16) |
| HUNT | norway | OSL | 27.65 | +7.80 | NOK | 1.5x | n/a | 25.65 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2024-05-30 (930d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 109.3 | -7.76 | PLN | 2.6x | n/a | 118.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-27 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| HEM | sweden | OMXSTO | 45.26 | -7.71 | SEK | 2.0x | n/a | 49.04 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-22 (55d ago) | N | Preliminary November net revenue -26% y/y to SEK 90.3m (2026-12-14); Citadel Advisors disclosed a 0.52% short position (2026-12-15) |
| HMS | sweden | OMXSTO | 515.5 | +6.99 | SEK | 4.1x | n/a | 481.80 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-21 (56d ago) | N | HMS annual network analysis: industrial Ethernet in eight of ten new nodes, fieldbus decline accelerates (2026-12-16); DNB Carnegie cuts target to SEK 615 (654), reiterates Buy; ABG Sundal Collier upgrades to Buy, target SEK 560 |
| NGS | norway | OSL | 29.75 | +6.71 | NOK | 2.6x | n/a | 27.88 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 23 | -6.50 | EUR | 1.8x | n/a | 24.60 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| BC | italy | MIL | 74.28 | -6.05 | EUR | 4.3x | n/a | 79.06 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-07-31 (138d ago) | — | no catalyst lookup (outside the per-run budget) |
| KCC | norway | OSL | 102.2 | -5.37 | NOK | 4.4x | n/a | 108.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-27 (50d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKMS | germany | XETR | 80.4 | -5.30 | EUR | 2.5x | n/a | 84.90 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | US line (OTC:TKMSF) | 2026-12-07 (9d ago) | N | Citi downgrades to Neutral/High Risk from Buy/High Risk on valuation concerns (2026-12-16) |
| SOI | france | EURONEXT | 106.65 | +5.07 | EUR | 1.0x | n/a | 101.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-18 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIL | poland | GPW | 20.45 | -4.88 | PLN | 2.7x | n/a | 21.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-27 (50d ago) | N | no fresh catalyst found - no company release in the window; sector weakness (Reuters: MIL crossed below its 200-day average, 2026-12-16) |
| BNP | poland | GPW | 161.4 | -4.83 | PLN | 3.7x | n/a | 169.60 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | US line (OTC:BNPQF) | 2026-11-05 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| COLR | belgium | EURONEXT | 36.46 | -4.20 | EUR | 5.8x | n/a | 38.06 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-12-14 (2d ago) | — | no catalyst lookup (outside the per-run budget) |
| EL | france | EURONEXT | 158.75 | -4.11 | EUR | 3.7x | n/a | 165.55 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-07-28 (141d ago) | — | no catalyst lookup (outside the per-run budget) |
| STEAV | finland | OMXHEX | 8.64 | -4.00 | EUR | 3.9x | n/a | 9.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-30 (47d ago) | N | EGM approves the cross-border partial demerger of its Swedish forest assets (Bergslagets Skogar spin-off, plan signed 2026-10-30, resolution 2026-12-15); nomination-board composition change disclosed (2026-12-16) |
| ATS | austria | VIE | 105 | +3.96 | EUR | 0.8x | n/a | 101.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-05 (41d ago) | N | no fresh company release today - semiconductor read-across from STMicroelectronics' multibillion-dollar Amazon AWS AI laser-chip deal (2026-12-16); AT&S 2026/27 half-year report made available 2026-12-10 |
| IFX | germany | XETR | 46.415 | +3.94 | EUR | 1.3x | n/a | 44.66 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-10 (36d ago) | N | no fresh company release - sector read-across, STMicroelectronics' multibillion-dollar Amazon AWS laser-chip deal lifts European semis (2026-12-16) |
| HAS | uk | LSE | 71.65 | -3.89 | GBX | 2.2x | n/a | 74.55 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-08-20 (118d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLUN_B | denmark | OMXCOP | 75.6 | +3.85 | DKK | 1.4x | n/a | 72.80 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-10 (36d ago) | N | no fresh catalyst found - no company release in the window |
| PLT | norway | OSL | 14.4 | -3.74 | NOK | 1.3x | n/a | 14.96 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-08-06 (132d ago) | — | no catalyst lookup (outside the per-run budget) |
| PUM | germany | XETR | 18.275 | -3.71 | EUR | 1.4x | n/a | 18.98 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-10-30 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| BRBY | uk | LSE | 1026.5 | -3.57 | GBX | 2.1x | n/a | 1064.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | none | 2026-11-12 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| WPP | uk | LSE | 388.5 | -3.24 | GBX | 1.8x | n/a | 401.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | live | ADR (NYSE:WPP) | 2026-08-06 (132d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VEA | ASX | 2.13 | -15.14 | AUD | 6.7x | n/a | 2.51 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | none | 2026-08-24 (114d ago) | — | no catalyst lookup (outside the per-run budget) |
| EOS | ASX | 6.78 | +9.00 | AUD | 2.1x | n/a | 6.22 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | none | 2026-08-24 (114d ago) | — | no catalyst lookup (outside the per-run budget) |
| CBO | ASX | 2.75 | +8.27 | AUD | 4.2x | n/a | 2.54 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | none | 2026-08-27 (111d ago) | N | Harvest update: ~9.5-10m litre Californian olive oil harvest; Woolworths cyber incident cut local supermarket orders over the past 10 days (2026-12-15) |
| ALD | ASX | 32.33 | -8.23 | AUD | 5.0x | n/a | 35.23 | yahoo_chart_daily | 2026-12-14 | 2026-12-16 | settled | US line (OTC:ALLDF) | 2026-08-23 (115d ago) | N | Rival Viva Energy's sharply weaker refining margins spark read-across to Ampol's Lytton refinery (2026-12-15) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FILM | indonesia | IDX | 286 | +24.35 | IDR | 4.0x | n/a | 230.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688130 | china | SSE | 9.14 | -20.03 | CNY | 3.3x | n/a | 11.43 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GMPL | india | BSE | 81.06 | +20.00 | INR | 7.9x | n/a | 67.55 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300508 | china | SZSE | 54.96 | +20.00 | CNY | 2.7x | n/a | 45.80 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2024-07-23 (876d ago) | — | no catalyst lookup (outside the per-run budget) |
| JAIBALAJI | india | BSE | 68.17 | +20.00 | INR | 8.2x | n/a | 56.81 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2025-08-08 (495d ago) | N | Non-binding MoU with the Maharashtra government for a proposed ~INR 10,000 crore integrated steel plant, ~10,000 jobs (signed 2026-12-15) |
| 301391 | china | SZSE | 72.86 | +19.99 | CNY | 2.2x | n/a | 60.72 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-04-29 (231d ago) | — | no catalyst lookup (outside the per-run budget) |
| PTSP | indonesia | IDX | 1980 | +18.92 | IDR | 4.7x | n/a | 1665.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.48 | +12.98 | SGD | 2.6x | n/a | 1.31 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-10-23 (54d ago) | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 57.8 | +11.15 | SAR | 1.3x | n/a | 52.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 2287 | ksa | TADAWUL | 17.44 | -8.21 | SAR | 4.1x | n/a | 19.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-04 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4144 | ksa | TADAWUL | 64.25 | -8.02 | SAR | 2.2x | n/a | 69.85 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ATM | newzealand | NZX | 7.46 | +5.07 | NZD | 3.2x | n/a | 7.10 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-08-16 (122d ago) | N | Forsyth Barr upgrades a2 Milk to Outperform from Neutral, target price NZ$9.10 (2026-12-16) |
| TRA | newzealand | NZX | 7.92 | +3.66 | NZD | 3.1x | n/a | 7.64 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-19 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 4.77 | +3.47 | SGD | 0.7x | n/a | 4.61 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-08-12 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| S58 | singapore | SGX | 3.56 | -3.00 | SGD | 2.0x | n/a | 3.67 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-10 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| SCL | newzealand | NZX | 6.69 | +2.76 | NZD | 1.9x | n/a | 6.51 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-08-25 (113d ago) | N | no fresh catalyst found |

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
- yahoo_calls: 162 | yahoo_429: 0 | yahoo_errors: 3 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=144 mismatch=5 unverified=3 stale_reference=5
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 115, "live": 29} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.73pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "0A9M.L", "tv": 3.769, "yahoo": 5.372, "delta": -1.603, "ref_delta_pct": null, "tv_implied_ref": 51.8927, "yahoo_ref": 51.8927, "yahoo_date": "2026-12-09", "yahoo_ref_date": "2026-12-04", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-04 -> session 2026-12-09, 5 days)"}, {"region": "thailand", "symbol": "PEACE.BK", "tv": -25.463, "yahoo": -0.0, "delta": -25.463, "ref_delta_pct": 34.161, "tv_implied_ref": 2.16, "yahoo_ref": 1.61, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}, {"region": "indonesia", "symbol": "VOKS.JK", "tv": 15.385, "yahoo": 0.0, "delta": 15.385, "ref_delta_pct": -13.333, "tv_implied_ref": 585.0, "yahoo_ref": 675.0, "yahoo_date": "2026-12-14", "yahoo_ref_date": "2026-12-13", "verdict": "stale_reference"}, {"region": "thailand", "symbol": "LTMH.BK", "tv": -8.936, "yahoo": 0.0, "delta": -8.936, "ref_delta_pct": 9.813, "tv_implied_ref": 11.75, "yahoo_ref": 10.7, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}, {"region": "thailand", "symbol": "BEYOND.BK", "tv": -8.312, "yahoo": 0.0, "delta": -8.312, "ref_delta_pct": 9.065, "tv_implied_ref": 7.7, "yahoo_ref": 7.06, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 5 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 3 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=4 within_3pp=9 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "JBL", "tv": 13.853, "yahoo": 17.447, "delta": 3.594, "yahoo_asof": "08:12"}]
- markets_with_lt5_rows: ['france:egreater=2', 'netherlands:egreater=1', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=1', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=1', 'italy:egreater=1', 'italy:less=2', 'switzerland:egreater=0', 'switzerland:less=1', 'spain:egreater=0', 'spain:less=1', 'denmark:egreater=3', 'denmark:less=0', 'finland:egreater=0', 'finland:less=1', 'poland:egreater=3', 'austria:egreater=1', 'austria:less=0', 'greece:egreater=4', 'greece:less=0', 'singapore:egreater=3', 'singapore:less=1', 'newzealand:egreater=3', 'newzealand:less=1', 'ksa:egreater=3']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=22 deduped_against_pass_a_b=5 published=17 (up=18 down=4)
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
- bod_no_extended_hours: 176 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 1 US + 10 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 1 US + 10 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=114) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 1, asx 0, screener 127. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 3 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 19 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 114d | 0 | 0 |
| austria | 1 | 0 | 41d | 0 | 0 |
| belgium | 1 | 0 | 2d | 1 | 1 |
| china | 3 | 1 | 876d | 0 | 0 |
| denmark | 2 | 0 | 36d | 0 | 0 |
| finland | 1 | 0 | 47d | 0 | 0 |
| france | 3 | 0 | 138d | 0 | 1 |
| germany | 4 | 1 | 36d | 0 | 1 |
| india | 2 | 1 | 495d | 0 | 0 |
| indonesia | 2 | 2 | n/a | 0 | 0 |
| italy | 1 | 0 | 138d | 0 | 0 |
| ksa | 3 | 2 | 42d | 0 | 0 |
| newzealand | 3 | 0 | 113d | 0 | 1 |
| norway | 4 | 1 | 132d | 0 | 0 |
| poland | 4 | 0 | 50d | 0 | 1 |
| singapore | 3 | 0 | 54d | 0 | 0 |
| sweden | 4 | 0 | 55d | 0 | 0 |
| uk | 4 | 0 | 118d | 0 | 0 |
| us | 80 | 0 | 42d | 2 | 15 |
- earnings_tiers: fresh=1 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 20 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'uk': 4, 'france': 3, 'poland': 4, 'denmark': 2, 'norway': 4, 'germany': 4, 'italy': 1, 'belgium': 1, 'finland': 1, 'austria': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'india': 3, 'thailand': 3, 'indonesia': 3, 'china': 3, 'singapore': 3, 'ksa': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — 8GC.SW: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (8GC.SW) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-16 candidates=485 amc_reactions=0 pre_gaps=80 eu_reactions=29 asx_reactions=4 apac_reactions=14 catalyst_lookups=17 bod=176 pass_b2_candidates=22 pass_b2_dedup=5 pass_b2_published=17 earnings_calendar_rows=114 earnings_tiers_fresh=1 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=1 earnings_dates_asx=0 asx_ann_rows=3 rows_dropped_stale_ref=5 rows_dropped_unresolved_ref=3 degraded_sources=1`
