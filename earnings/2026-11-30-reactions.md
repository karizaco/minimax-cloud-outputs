# Earnings reaction scanner — 2026-11-30

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-11-30 08:08:22 Mon
- Run type: `scheduled_scan`
- Source: TradingView public screener (`scanner.tradingview.com/<market>/scan`);
  Yahoo chart API as the independent reference-close source.
- Method: 6 passes (US top-200 mcap, US prior-session movers, US pre-market gaps,
  EU/UK movers, ASX movers, APAC/Gulf movers). Volume floor 10,000 on every session-volume
  pass; Pass B2 floors PRE-market volume at 10,000 shares; `country` filter for
  primary listings; exchange drop-list applied.
- artifact_contract: REACTION_ARTIFACT_V2
- settlement_state: every foreign row carries a `Settle` cell - `live` when the row's
  session bar is an in-progress bar, `settled` when it is a completed session. The
  EU/UK session is still OPEN at the 08:00 ET fire (it closes 11:30 ET in winter), so
  its rows read `live`: the move is a mid-session snapshot, not the session's result.
- ref_close_source: yahoo_chart_daily (Yahoo Finance daily chart bars; the base
  every published row is measured against)
- Status: `ok`

## TL;DR

- 0 AMC reactions, 99 pre-market gaps, 68 without extended-hours data; 25 EU/UK and 4 ASX movers, 21 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 20 names (16 up, 4 down); 7 were already a Pass A/B row and are recorded as dedupes, and 13 reached a table.
- Biggest US extended-hours move: SMMT PRE_GAP (75.92%).
- Biggest EU/UK move: HUNT (+12.35%, norway).
- Biggest ASX move: GMD (+14.22%).
- Biggest APAC/Gulf move: KRAS (+25.48%, indonesia).
- 1 of the 25 EU/UK rows are SETTLED and 24 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-listed and tradeable vs foreign-only.** 114 published US rows are on a
  US venue; 1 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 26 are foreign-only and
  cannot be bought directly by a US reader.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  CBIO — +45.69%, 3.41% mean absolute daily move over the last 20 completed sessions, 13.4x that average, reference close 12.70 dated 2026-11-25, US access: US-listed, the move now (+45.69%) is larger than the move it follows (+2.80%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  AQUA — -6.28%, 0.80% mean absolute daily move over the last 20 completed sessions, 7.8x that average, reference close 8.60 dated 2026-11-27, US access: none, the move now (-6.28%) is larger than the move it follows (+0.00%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  CDA — +12.49%, 3.21% mean absolute daily move over the last 20 completed sessions, 3.9x that average, reference close 49.70 dated 2026-11-26, US access: none, the move now (+12.49%) is larger than the move it follows (+2.10%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | Chg % | Pre-mkt % | Post-mkt % | Move vs avg daily | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SMMT | NASDAQ | 10.63 | 0.38 | 75.92 | — | 12.4x | 10.59 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBIO | NASDAQ | 13.055 | 2.80 | 45.69 | — | 13.4x | 12.70 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CADL | NASDAQ | 6 | 4.90 | -43.68 | — | 7.0x | 5.72 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHL | NASDAQ | 12.9 | 80.67 | 37.21 | — | 1.8x | 7.14 | yahoo_chart_daily | 2026-11-25 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LIND | NASDAQ | 32.49 | 2.30 | 23.82 | — | 6.5x | 31.76 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 17.28 | 3.41 | 14.29 | — | 1.5x | 16.71 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-16 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARQQ | NASDAQ | 13.765 | 24.12 | 12.31 | — | 1.4x | 11.09 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-05-21 (193d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 509.66 | 7.90 | 8.39 | — | 1.4x | 472.33 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-27 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GILT | NASDAQ | 5 | 4.38 | 8.12 | — | 1.8x | 4.79 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EGG | AMEX | 10.84 | 2.12 | 7.93 | — | 1.0x | 10.62 | yahoo_chart_daily | 2026-11-25 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KNTK | NYSE | 59.76 | 9.25 | -7.46 | — | 2.9x | 54.70 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 292.11 | 7.22 | 6.80 | — | 1.2x | 272.45 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-22 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 6.65 | 2.47 | 6.79 | — | 0.9x | 6.49 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-16 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IPGP | NASDAQ | 63.69 | 5.19 | 6.63 | — | 1.4x | 60.55 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 36.37 | 13.73 | 6.57 | — | 0.7x | 31.98 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-29 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LFTO | NASDAQ | 26.14 | 9.88 | -5.81 | — | 1.1x | 23.79 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRSR | NASDAQ | 12.275 | 3.94 | 5.80 | — | 1.4x | 11.81 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZIM | NYSE | 30.62 | -0.84 | -5.75 | — | 3.5x | 30.88 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-18 (12d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 91.88 | 10.98 | 5.51 | — | 1.0x | 82.79 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KOPN | NASDAQ | 2.815 | 6.43 | 5.51 | — | 0.8x | 2.65 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OCUL | NASDAQ | 5.87 | -3.77 | 5.45 | — | 1.5x | 6.10 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-09 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 646.95 | 7.60 | 4.83 | — | 0.7x | 601.25 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-09-30 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 223.79 | 14.07 | 4.80 | — | 0.6x | 196.19 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 514.63 | 7.98 | 4.79 | — | 0.6x | 476.58 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACCV | NASDAQ | 10.46 | 9.87 | 4.68 | — | 0.5x | 9.52 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 39.35 | 6.27 | 4.60 | — | 0.6x | 37.03 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-06 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 40.9 | 10.48 | 4.60 | — | 0.6x | 37.02 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 43.6 | 5.21 | 4.59 | — | 0.5x | 41.44 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSAT | NASDAQ | 64.6 | 5.88 | 4.57 | — | 0.8x | 61.01 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 413.31 | 7.04 | 4.43 | — | 0.6x | 386.13 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 44.83 | 6.61 | 4.39 | — | 0.5x | 42.05 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-22 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SLS | NASDAQ | 13.66 | 6.97 | 4.20 | — | 0.3x | 12.77 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VOYG | NYSE | 19.42 | 6.12 | 4.12 | — | 0.6x | 18.30 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 5.37 | -4.11 | 4.10 | — | 0.5x | 5.60 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 129.89 | 6.69 | 3.94 | — | 0.6x | 121.74 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACMR | NASDAQ | 43.42 | 7.80 | 3.94 | — | 0.6x | 40.28 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 163.02 | 6.63 | 3.94 | — | 0.5x | 152.89 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-22 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 28.23 | 9.55 | 3.86 | — | 0.5x | 25.77 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIEN | NYSE | 256.58 | 5.68 | 3.68 | — | 0.6x | 242.79 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-09-03 (88d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 206.84 | 8.67 | 3.60 | — | 0.5x | 190.34 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 222.96 | 5.10 | 3.59 | — | 0.6x | 212.15 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-27 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 115.57 | 8.22 | 3.57 | — | 0.4x | 106.80 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-09-01 (90d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | 400 | 5.22 | 3.53 | — | 1.0x | 380.14 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-21 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 192.69 | 4.15 | 3.43 | — | 0.6x | 185.01 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-21 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 105.08 | 4.83 | 3.40 | — | 0.7x | 100.24 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-27 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 140.54 | 7.34 | 3.32 | — | 0.5x | 130.93 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-08-27 (95d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 63.16 | 8.58 | 3.29 | — | 0.4x | 58.17 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-22 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 34.33 | 7.21 | 3.23 | — | 0.5x | 32.02 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-26 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CORZ | NASDAQ | 11.36 | 4.99 | 3.22 | — | 0.5x | 10.82 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 7.26 | 6.76 | 3.17 | — | 0.4x | 6.80 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FROG | NASDAQ | 111.52 | 6.36 | 3.12 | — | 0.5x | 104.85 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RMBS | NASDAQ | 73.41 | 6.61 | 3.12 | — | 0.6x | 68.86 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-26 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEXA | NYSE | 10.96 | 5.18 | 3.10 | — | 0.9x | 10.42 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-29 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 307.59 | 6.18 | 3.07 | — | 0.4x | 289.70 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PDFS | NASDAQ | 34.68 | 5.64 | 3.00 | — | 0.5x | 32.83 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | 5.71 | 9.60 | 2.98 | — | 0.6x | 5.21 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 52.46 | 7.43 | 2.94 | — | 0.4x | 48.83 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 140.86 | 4.96 | 2.91 | — | 0.6x | 134.20 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-28 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACLS | NASDAQ | 103 | 6.26 | 2.88 | — | 0.6x | 96.93 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SSMR | NYSE | 12.24 | 10.87 | 2.86 | — | 0.5x | 11.04 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 103.62 | 5.49 | 2.83 | — | 0.5x | 98.23 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SEDG | NASDAQ | 21 | 6.60 | 2.81 | — | 0.5x | 19.70 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1265.02 | 5.89 | 2.77 | — | 0.4x | 1194.63 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-29 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SEI | NYSE | 61.58 | 5.75 | 2.73 | — | 0.4x | 58.23 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMSC | NASDAQ | 22.98 | 8.24 | 2.70 | — | 0.5x | 21.23 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRK | NYSE | 141.32 | 0.73 | -2.68 | — | 1.6x | 140.29 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-29 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 312.34 | 3.82 | 2.66 | — | 0.6x | 300.86 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-09-02 (89d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 8.53 | 8.66 | 2.64 | — | 0.4x | 7.85 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | 23.97 | 4.90 | 2.63 | — | 0.4x | 22.85 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 322.04 | 3.49 | 2.63 | — | 0.5x | 311.18 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-12 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXTR | NASDAQ | 25.77 | 6.14 | 2.60 | — | 0.7x | 24.28 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-28 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENTG | NASDAQ | 135.99 | 5.94 | 2.58 | — | 0.5x | 128.37 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-29 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEIS | NASDAQ | 207.005 | 5.06 | 2.58 | — | 0.5x | 197.03 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 7.05 | 8.63 | 2.55 | — | 0.4x | 6.49 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-16 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRVO | NASDAQ | 10.24 | 7.00 | 2.54 | — | 0.3x | 9.57 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-09 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 316.96 | 6.70 | 2.54 | — | 0.4x | 297.06 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-24 (6d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-11-24 (Nasdaq earnings calendar; no headline lookup), consensus EPS $6.55 |
| UEC | AMEX | 5.98 | 5.10 | 2.51 | — | 0.5x | 5.69 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-09-29 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 424.54 | 4.56 | 2.50 | — | 0.4x | 406.03 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRNA | NASDAQ | 228.64 | 3.53 | 2.46 | — | 0.5x | 220.84 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-06 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ATEX | NASDAQ | 83.67 | 10.57 | 2.45 | — | 0.4x | 75.67 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 174.73 | 6.55 | 2.44 | — | 0.5x | 163.99 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 296.79 | 4.76 | 2.43 | — | 0.5x | 283.30 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 203.24 | 5.88 | 2.42 | — | 0.4x | 191.95 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-26 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AU | NYSE | 82.02 | 5.23 | -2.40 | — | 0.6x | 77.94 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-05 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 735.31 | 2.84 | 2.29 | — | 0.6x | 715.00 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-28 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNOW | NYSE | 276.29 | 3.20 | 2.29 | — | 0.7x | 267.72 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-09-02 (89d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFA | NASDAQ | 170.44 | 4.98 | 2.26 | — | 0.4x | 162.36 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-28 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BFLY | NYSE | 5.79 | 5.46 | 2.25 | — | 0.4x | 5.49 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-29 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 7.58 | 8.29 | 2.24 | — | 0.3x | 7.00 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHOP | NASDAQ | 141.78 | 6.28 | -2.17 | — | 0.6x | 133.40 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLAB | NASDAQ | 26.75 | 6.87 | 2.17 | — | 0.5x | 25.03 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-08-26 (96d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VECO | NASDAQ | 38.2 | 5.41 | 2.15 | — | 0.5x | 36.24 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-04 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ON | NASDAQ | 66.24 | 6.02 | 2.13 | — | 0.5x | 62.48 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-02 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RACE | NYSE | 414.11 | 1.10 | -2.07 | — | 1.1x | 409.59 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RKLB | NASDAQ | 50.88 | 8.21 | 2.06 | — | 0.3x | 47.02 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-09 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 150.49 | 0.80 | -2.05 | — | 0.4x | 149.30 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-17 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFB | NASDAQ | 215.93 | 4.90 | 2.02 | — | 0.4x | 205.85 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-28 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | 346 | 3.87 | 2.02 | — | 0.5x | 333.11 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-11-24 (6d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-11-24 (Nasdaq earnings calendar; no headline lookup), consensus EPS $3.89 |
| PSX | NYSE | 242.12 | 2.56 | 2.02 | — | 1.0x | 236.08 | yahoo_chart_daily | 2026-11-25 | US-listed | 2026-10-28 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | Chg % | Pre-mkt % | Post-mkt % | Move vs avg daily | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T | NYSE | 1.04 | -1.98 | — | 1.2x | 22.97 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PWR | NYSE | 2.68 | 1.96 | — | 0.6x | 565.47 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 7.15 | 1.96 | — | 1.3x | 94.69 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FLY | NASDAQ | 7.17 | 1.95 | — | 0.9x | 18.14 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GRND | NYSE | 7.84 | -1.95 | — | 2.6x | 13.78 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPCX | NASDAQ | 4.83 | -1.94 | — | 1.3x | 127.44 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 5.91 | 1.91 | — | 0.6x | 12.85 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ETN | NYSE | 2.55 | 1.87 | — | 0.7x | 317.81 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AADX | NYSE | 5.95 | 1.87 | — | 0.9x | 7.06 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RDW | NYSE | 9.17 | 1.87 | — | 1.3x | 5.89 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 7.38 | 1.86 | — | 1.1x | 10.03 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 5.26 | 1.83 | — | 0.6x | 84.99 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 5.08 | 1.83 | — | 0.7x | 89.68 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GOOG | NASDAQ | 0.54 | 1.79 | — | 0.3x | 270.98 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LYFT | NASDAQ | 5.19 | -1.79 | — | 1.6x | 16.97 | yahoo_chart_daily | 2026-11-25 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HUNT | norway | OSL | 23.2 | +12.35 | NOK | 2.7x | 20.65 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2024-05-30 (914d ago) | — | no catalyst lookup (outside the per-run budget) |
| HEM | sweden | OMXSTO | 51.15 | -9.63 | SEK | 2.2x | 56.60 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-10-22 (39d ago) | N | no fresh catalyst found - sell-off continues with no headline dated 2026-11-30; last news 2026-11-25 BNP Paribas cuts target to SEK 45, reiterates underperform |
| LMGAB | sweden | OMXSTO | 58.55 | +8.83 | SEK | 4.3x | 53.80 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-10-30 (31d ago) | — | pending catalyst lookup |
| RAY_B | sweden | OMXSTO | 184 | +8.81 | SEK | 4.3x | 169.10 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-03 (27d ago) | N | Danske Bank initiates coverage with a buy rating and a SEK 380 target (2026-11-30) |
| BMA | norway | OSL | 21.4 | -6.96 | NOK | 3.6x | 23.00 | yahoo_chart_daily | 2026-11-26 | 2026-11-27 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PNOR | norway | OSL | 11.98 | +6.58 | NOK | 4.0x | 11.24 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-20 (10d ago) | N | no fresh catalyst found - no headline dated 2026-11-30; last news is the Q3 interim report (2026-11-20) with net output of 4,298 bopd and a workover backlog |
| TOR | poland | GPW | 57.5 | +6.48 | PLN | 2.8x | 54.00 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-12 (18d ago) | — | no catalyst lookup (outside the per-run budget) |
| AQUA | norway | OSL | 8.06 | -6.28 | NOK | 7.8x | 8.60 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-10-29 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELAN_B | sweden | OMXSTO | 66.2 | +6.09 | SEK | 3.0x | 62.40 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-10-23 (38d ago) | — | pending catalyst lookup |
| VU | france | EURONEXT | 145.9 | -5.93 | EUR | 1.8x | 155.10 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-09-21 (70d ago) | — | no catalyst lookup (outside the per-run budget) |
| TEP | france | EURONEXT | 64.7 | -5.88 | EUR | 2.4x | 68.74 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-07-30 (123d ago) | N | UBS downgrades to sell and cuts its target to EUR 40 on a long-term organic decline driven by AI (2026-11-30) |
| UCB | belgium | EURONEXT | 304.7 | +5.25 | EUR | 4.2x | 289.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | US line (OTC:UCBJF) | 2026-07-30 (123d ago) | N | no fresh catalyst found - no company headline dated 2026-11-30; last company news is the BIMZELX week 24 data release (2026-11-09) |
| TUB | belgium | EURONEXT | 249.4 | +4.70 | EUR | 3.5x | 238.20 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 7.415 | +4.58 | EUR | 0.8x | 7.09 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-05 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| PUIG | spain | BME | 21.98 | +4.57 | EUR | 4.9x | 21.02 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | ADR (OTC:PUGBY) | 2026-07-30 (123d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 20.88 | +4.50 | EUR | 1.3x | 19.98 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-09-03 (88d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFDS | denmark | OMXCOP | 162.4 | +4.44 | DKK | 3.0x | 155.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-11 (19d ago) | N | CEO Michael Hansen interview on the rebuilt top team (2026-11-30) - no new results |
| OVH | france | EURONEXT | 14 | +4.32 | EUR | 1.4x | 13.42 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | US line (OTC:OVHFF) | 2026-10-20 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENRGY | belgium | EURONEXT | 22.75 | +4.12 | EUR | 1.9x | 21.85 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-09-03 (88d ago) | N | Completed the acquisition of OCTA+'s electricity and gas activities, adding ~130,000 supply points and making it Flanders' fourth-largest supplier (2026-11-26) |
| BTRW | uk | LSE | 298 | -4.12 | GBX | 2.9x | 310.80 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-09-16 (75d ago) | N | UBS flags a 12.1% fall in FY27 home completions over the first 17 weeks (2026-11-28) |
| AG1 | germany | XETR | 15.07 | -4.07 | EUR | 1.1x | 15.71 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-04 (26d ago) | N | no fresh catalyst found - no headline dated 2026-11-30; last news is Deutsche Bank keeping Buy (2026-11-26) and the November price index showing the used-car price decline moderating |
| NWL | italy | MIL | 26.52 | +4.00 | EUR | 1.9x | 25.50 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-09 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 55.5 | +3.84 | EUR | 2.4x | 53.45 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-11-24 (6d ago) | — | no catalyst lookup (outside the per-run budget) |
| PRY | italy | MIL | 105 | +3.81 | EUR | 1.1x | 101.15 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-10-29 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRG | uk | LSE | 2140 | -3.69 | GBX | 3.0x | 2222.00 | yahoo_chart_daily | 2026-11-27 | 2026-11-30 | live | none | 2026-07-29 (124d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMD | ASX | 7.79 | +14.22 | AUD | 2.9x | 6.82 | yahoo_chart_daily | 2026-11-26 | 2026-11-30 | settled | none | 2026-08-20 (102d ago) | N | Completed the A$5.6bn Vault Minerals takeover, Vault delisted 2026-11-27, creating a top-three ASX gold producer at 625-675koz (2026-11-26) |
| CDA | ASX | 55.91 | +12.49 | AUD | 3.9x | 49.70 | yahoo_chart_daily | 2026-11-26 | 2026-11-30 | settled | none | 2026-08-19 (103d ago) | — | no catalyst lookup (outside the per-run budget) |
| EOS | ASX | 7.82 | +10.14 | AUD | 2.7x | 7.10 | yahoo_chart_daily | 2026-11-26 | 2026-11-30 | settled | none | 2026-08-24 (98d ago) | — | no catalyst lookup (outside the per-run budget) |
| WTC | ASX | 58 | +7.67 | AUD | 2.5x | 53.87 | yahoo_chart_daily | 2026-11-26 | 2026-11-30 | settled | none | 2026-08-25 (97d ago) | N | FY27 trading update at the AGM: CargoWise revenue +11% to end-October, FY27 guidance A$1.48-1.50bn maintained, AI said to save clients over US$11.8bn a year (2026-11-27) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KRAS | indonesia | IDX | 197 | +25.48 | IDR | 7.9x | 157.00 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KONI | indonesia | IDX | 2030 | +24.92 | IDR | 5.7x | 1625.00 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| TFCO | indonesia | IDX | 1360 | +24.77 | IDR | 4.5x | 1090.00 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300663 | china | SZSE | 7.97 | +20.03 | CNY | 4.5x | 6.64 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300873 | china | SZSE | 12.95 | +20.02 | CNY | 4.1x | 10.79 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-04-22 (222d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300652 | china | SZSE | 36.47 | +20.01 | CNY | 2.8x | 30.39 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GOYALALUM | india | NSE | 8.28 | +20.00 | INR | 6.1x | 6.90 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KITEX | india | NSE | 153.58 | +19.99 | INR | 5.1x | 127.99 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SHALIWIR | india | BSE | 22.39 | +19.99 | INR | 4.6x | 18.66 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 5.43 | -10.84 | SGD | 1.8x | 6.09 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-08-12 (110d ago) | N | Cohu and Delta Design sue AEM and three subsidiaries in the US District Court for the Southern District of California over trade-secret misappropriation (2026-11-30) |
| 4310 | ksa | TADAWUL | 20.84 | +9.97 | SAR | 3.9x | 18.95 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9601 | ksa | TADAWUL | 48.18 | -9.94 | SAR | 4.3x | 53.50 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9541 | ksa | TADAWUL | 6.17 | -9.93 | SAR | 5.8x | 6.85 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2025-09-29 (427d ago) | — | no catalyst lookup (outside the per-run budget) |
| RSP | thailand | SET | 1.16 | +9.43 | THB | 4.5x | 1.06 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CFRESH | thailand | SET | 1.43 | +7.52 | THB | 2.4x | 1.33 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MGC | thailand | SET | 5.94 | +7.22 | THB | 2.3x | 5.54 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-11-10 (20d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.35 | +6.30 | SGD | 0.8x | 1.27 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HLG | newzealand | NZX | 13.99 | +4.79 | NZD | 4.8x | 13.35 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-03-27 (248d ago) | — | no catalyst lookup (outside the per-run budget) |
| MCY | newzealand | NZX | 6.94 | +4.36 | NZD | 2.6x | 6.65 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-08-17 (105d ago) | N | no fresh catalyst found - no company announcement or media headline dated 2026-11-30 |
| 558 | singapore | SGX | 1.71 | +4.27 | SGD | 0.9x | 1.64 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-11-11 (19d ago) | N | no fresh catalyst found - no company announcement or media headline dated 2026-11-30 |
| MEL | newzealand | NZX | 5.39 | -3.58 | NZD | 1.9x | 5.59 | yahoo_chart_daily | 2026-11-26 | 2026-11-29 | settled | none | 2026-08-25 (97d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-11-20.1
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 180 | yahoo_429: 0 | yahoo_errors: 4 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=164 mismatch=2 unverified=4 stale_reference=2
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 140, "live": 24} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=3.03pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "SNDK", "tv": 15.963, "yahoo": -9.571, "delta": 25.534, "ref_delta_pct": -22.019, "tv_implied_ref": 73.61, "yahoo_ref": 94.395, "yahoo_date": "2026-11-27", "yahoo_ref_date": "2026-11-19", "verdict": "stale_reference"}, {"region": "germany", "symbol": "PUM.DE", "tv": -3.668, "yahoo": -0.73, "delta": -2.938, "ref_delta_pct": 3.006, "tv_implied_ref": 23.99, "yahoo_ref": 23.29, "yahoo_date": "2026-11-30", "yahoo_ref_date": "2026-11-27", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 2 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 4 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=4 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "SMMT", "tv": 75.917, "yahoo": 70.273, "delta": 5.644, "yahoo_asof": "08:07"}, {"symbol": "CBIO", "tv": 45.691, "yahoo": 39.521, "delta": 6.17, "yahoo_asof": "08:07"}]
- markets_with_lt5_rows: ['uk:egreater=3', 'germany:less=4', 'france:egreater=2', 'france:less=3', 'netherlands:egreater=1', 'netherlands:less=0', 'belgium:egreater=3', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=4', 'italy:less=0', 'switzerland:egreater=4', 'switzerland:less=2', 'spain:egreater=2', 'spain:less=1', 'denmark:egreater=1', 'denmark:less=1', 'finland:egreater=3', 'finland:less=0', 'poland:less=1', 'austria:egreater=3', 'austria:less=1', 'greece:egreater=2', 'greece:less=0', 'singapore:egreater=4', 'singapore:less=4', 'newzealand:less=1']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=20 deduped_against_pass_a_b=7 published=13 (up=16 down=4)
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
- bod_no_extended_hours: 68 (deferred to the next scan; not in the headline table)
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
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=135) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 2, asx 0, screener 147. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 7 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 21 markets publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 102d | 0 | 0 |
| belgium | 3 | 1 | 123d | 0 | 0 |
| china | 3 | 2 | 222d | 0 | 0 |
| denmark | 1 | 0 | 19d | 0 | 1 |
| finland | 2 | 0 | 88d | 0 | 1 |
| france | 3 | 0 | 70d | 0 | 0 |
| germany | 1 | 0 | 26d | 0 | 1 |
| greece | 1 | 0 | 6d | 1 | 1 |
| india | 3 | 3 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 2 | 0 | 32d | 0 | 1 |
| ksa | 3 | 2 | 427d | 0 | 0 |
| newzealand | 3 | 0 | 105d | 0 | 0 |
| norway | 4 | 1 | 32d | 0 | 1 |
| poland | 1 | 0 | 18d | 0 | 1 |
| singapore | 3 | 1 | 110d | 0 | 1 |
| spain | 1 | 0 | 123d | 0 | 0 |
| sweden | 4 | 0 | 38d | 0 | 1 |
| thailand | 3 | 2 | 20d | 0 | 1 |
| uk | 2 | 0 | 124d | 0 | 0 |
| us | 99 | 2 | 27d | 2 | 63 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 26 settled, 24 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'norway': 4, 'sweden': 4, 'poland': 4, 'france': 4, 'belgium': 3, 'finland': 3, 'spain': 3, 'denmark': 2, 'uk': 4, 'germany': 4, 'italy': 4, 'greece': 2, 'switzerland': 4, 'austria': 4, 'netherlands': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'china': 3, 'india': 3, 'singapore': 3, 'ksa': 3, 'thailand': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — MRB-C.WA: the reference close could not be resolved (429 or a bad body)

## Audit line

`earnings-reaction target=earnings-reactions:2026-11-30 candidates=395 amc_reactions=0 pre_gaps=99 eu_reactions=25 asx_reactions=4 apac_reactions=21 catalyst_lookups=16 bod=68 pass_b2_candidates=20 pass_b2_dedup=7 pass_b2_published=13 earnings_calendar_rows=135 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=7 rows_dropped_stale_ref=2 rows_dropped_unresolved_ref=4 degraded_sources=1`
