# Earnings reaction scanner — 2026-12-28

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-28 08:10:00 Mon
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
- Status: `degraded`

## TL;DR

- 0 AMC reactions, 61 pre-market gaps, 61 without extended-hours data; 4 EU/UK and 0 ASX movers, 14 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 22 names (6 up, 17 down); 5 were already a Pass A/B row and are recorded as dedupes, and 17 reached a table.
- Biggest US extended-hours move: CRML PRE_GAP (14.08%).
- Biggest EU/UK move: IMB (+4.87%, uk).
- Biggest APAC/Gulf move: 301053 (+20.01%, china).
- 4 of the 4 EU/UK rows are SETTLED and 0 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 76 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 4 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  CRML — +14.08%, 6.63% mean absolute daily move over the last 20 completed sessions, 2.1x that average, reference close 2.88 dated 2026-12-23, US access: US-listed, the move now (+14.08%) is larger than the move it follows (+2.08%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  CMCX — +3.29%, 1.29% mean absolute daily move over the last 20 completed sessions, 2.5x that average, reference close 638.00 dated 2026-12-23, US access: none, the move now (+3.29%) is larger than the move it follows (+0.95%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX):** no published row carries the
  average daily move needed to judge this, so no candidate is named.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRML | NASDAQ | 2.94 | 2.08 | 14.08 | — | 2.1x | n/a | 2.88 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-09-25 (94d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAR | NASDAQ | 6.095 | 4.73 | 9.11 | — | 1.3x | n/a | 5.82 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-09 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CYPH | NASDAQ | 13.59 | 12.50 | -7.30 | — | 0.8x | n/a | 12.08 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-16 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UAMY | NYSE | 2.74 | 1.48 | 6.93 | — | 1.0x | n/a | 2.70 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-12 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | 6.75 | 3.05 | 6.52 | — | 1.6x | n/a | 6.55 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-04 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTDR | NASDAQ | 3.45 | 11.65 | -6.38 | — | 0.7x | n/a | 3.09 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-10 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LAES | NASDAQ | 2.36 | -2.88 | -6.36 | — | 0.5x | n/a | 2.43 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-09-10 (109d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMCI | NASDAQ | 27.68 | 1.02 | -6.29 | — | 1.6x | n/a | 27.40 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-03 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | 12.15 | 7.33 | -6.20 | — | 0.9x | n/a | 11.32 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-06 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NB | NASDAQ | 2.47 | 0.82 | 6.07 | — | 1.3x | n/a | 2.45 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-16 (73d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BRUN | NASDAQ | 4.96 | 5.53 | -6.05 | — | 0.6x | n/a | 4.70 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-12 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XNDU | NASDAQ | 3.53 | 12.42 | -5.95 | — | 0.8x | n/a | 3.14 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-11 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABTC | NASDAQ | 4.72 | 2.61 | -5.72 | — | 0.8x | n/a | 4.60 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-04 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 31.73 | 2.06 | -5.61 | — | 0.7x | n/a | 31.09 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-16 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 13.74 | 8.62 | -5.60 | — | 1.0x | n/a | 12.65 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-05 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 35.21 | -3.80 | -5.48 | — | 0.9x | n/a | 36.60 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-29 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 131.31 | 0.78 | -5.41 | — | 0.8x | n/a | 130.30 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-12 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCAT | NASDAQ | 2.44 | 7.96 | 5.30 | — | 0.8x | n/a | 2.26 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-16 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 26.2 | 1.55 | -5.27 | — | 1.3x | n/a | 25.80 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-18 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ATER | NASDAQ | 2.29 | -31.85 | -5.24 | — | 0.5x | n/a | 3.36 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-16 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DC | AMEX | 4.23 | 0.24 | -5.20 | — | 1.7x | n/a | 4.22 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-10 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 8.77 | 6.69 | -5.10 | — | 0.8x | n/a | 8.22 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-12 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 10.78 | 1.13 | -5.01 | — | 0.8x | n/a | 10.66 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-10 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 47.25 | -4.39 | -4.99 | — | 0.9x | n/a | 49.42 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-22 (67d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 10.7 | 8.85 | -4.86 | — | 0.9x | n/a | 9.83 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-27 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 41.56 | 3.69 | 4.64 | — | 1.1x | n/a | 40.08 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-05 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.29 | 6.44 | -4.48 | — | 0.7x | n/a | 4.97 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-24 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSTR | NASDAQ | 65.9 | 7.31 | -4.37 | — | 0.8x | n/a | 61.41 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-29 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 87.46 | 0.17 | -4.36 | — | 0.9x | n/a | 87.31 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-29 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 50.7 | -3.69 | -4.32 | — | 0.7x | n/a | 52.64 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-02 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COIN | NASDAQ | 101.72 | 3.55 | -4.21 | — | 1.0x | n/a | 98.23 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-29 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 17.86 | 22.83 | -4.12 | — | 0.5x | n/a | 14.54 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-16 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 13.7 | 3.40 | -4.09 | — | 1.0x | n/a | 13.25 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-10 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 133.07 | -3.71 | -4.04 | — | 0.8x | n/a | 138.20 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-02 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 369.71 | 2.48 | -4.01 | — | 1.0x | n/a | 360.77 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-24 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMTC | NASDAQ | 112.11 | -3.75 | -3.94 | — | 1.0x | n/a | 116.48 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-23 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSQL | NASDAQ | 6.01 | 6.18 | 3.84 | — | 0.5x | n/a | 5.66 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-06 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FORM | NASDAQ | 73.4 | -3.14 | -3.81 | — | 0.9x | n/a | 75.78 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-28 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 10.75 | 7.39 | -3.81 | — | 0.7x | n/a | 10.01 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-12 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 160.61 | -2.41 | -3.66 | — | 1.0x | n/a | 164.58 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-12-01 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 359.77 | -0.79 | -3.49 | — | 0.8x | n/a | 362.62 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-22 (67d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRK | NASDAQ | 65.57 | 3.10 | -3.45 | — | 0.8x | n/a | 63.60 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-29 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 107.11 | -1.82 | -3.40 | — | 1.1x | n/a | 109.10 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-27 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 601.03 | -0.84 | -3.39 | — | 0.8x | n/a | 606.11 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-27 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHU | NASDAQ | 38.79 | -3.22 | -3.27 | — | 0.9x | n/a | 40.08 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-28 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 120.04 | 1.88 | -3.17 | — | 1.1x | n/a | 117.82 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-12-14 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCL | NYSE | 309.44 | -0.05 | -3.14 | — | 1.7x | n/a | 309.61 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-27 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 57.07 | -1.60 | -2.87 | — | 0.8x | n/a | 58.00 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-29 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 481.1 | -1.34 | -2.75 | — | 0.6x | n/a | 487.62 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-03 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 138.6 | -1.40 | -2.74 | — | 0.7x | n/a | 140.57 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-28 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRNA | NASDAQ | 250.86 | -0.50 | -2.72 | — | 0.9x | n/a | 252.12 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-06 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SA | NYSE | 23.88 | -3.12 | -2.64 | — | 0.8x | n/a | 24.65 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-13 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 179.05 | -1.23 | -2.61 | — | 0.7x | n/a | 181.28 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-21 (68d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSAT | NASDAQ | 60.96 | -4.63 | -2.56 | — | 0.8x | n/a | 63.92 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-05 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 396.92 | 0.39 | -2.56 | — | 0.6x | n/a | 395.37 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-05 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 813.74 | -0.13 | -2.39 | — | 0.8x | n/a | 814.77 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-28 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 141.83 | 0.72 | -2.38 | — | 0.7x | n/a | 140.81 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-17 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 297.52 | -1.52 | -2.32 | — | 0.6x | n/a | 302.12 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-11-12 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCCO | NYSE | 142.69 | -0.70 | -2.24 | — | 1.3x | n/a | 143.69 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-21 (68d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 171.45 | 0.70 | -2.15 | — | 1.2x | n/a | 170.26 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-28 (61d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 108.69 | 0.83 | -2.03 | — | 1.2x | n/a | 107.80 | yahoo_chart_daily | 2026-12-23 | US-listed | 2026-10-22 (67d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUN | NASDAQ | 3.27 | -1.99 | — | 1.3x | n/a | 7.95 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 1.17 | -1.96 | — | 0.4x | n/a | 231.83 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ETN | NYSE | -0.18 | -1.84 | — | 0.1x | n/a | 335.89 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | 3.00 | -1.83 | — | 0.6x | n/a | 7.99 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | -0.13 | -1.80 | — | 0.1x | n/a | 394.02 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MNST | NASDAQ | 0.27 | 1.73 | — | 0.2x | n/a | 44.40 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| U | NYSE | 4.11 | -1.73 | — | 1.3x | n/a | 51.38 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PWR | NYSE | 0.45 | -1.65 | — | 0.2x | n/a | 664.85 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IBKR | NASDAQ | 0.90 | -1.64 | — | 0.5x | n/a | 82.13 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GOOGL | NASDAQ | 1.21 | -1.64 | — | 0.6x | n/a | 289.42 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | -0.91 | -1.63 | — | 0.3x | n/a | 362.62 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 0.41 | -1.63 | — | 0.2x | n/a | 586.40 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 2.71 | -1.62 | — | 0.5x | n/a | 152.91 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GOOG | NASDAQ | 1.30 | -1.62 | — | 0.7x | n/a | 285.50 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GRAL | NASDAQ | 3.30 | -1.54 | — | 0.9x | n/a | 87.50 | yahoo_chart_daily | 2026-12-23 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IMB | uk | LSE | 3835 | +4.87 | GBX | 2.7x | n/a | 3657.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-17 (41d ago) | — | pending catalyst lookup |
| CMCX | uk | LSE | 659 | +3.29 | GBX | 2.5x | n/a | 638.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-26 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| BTRW | uk | LSE | 293.3 | +2.55 | GBX | 1.6x | n/a | 286.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-09-16 (103d ago) | N | Michael Burry discloses a stake in Barratt Redrow and calls the housebuilder a buy; Barratt closed 2.6% higher in holiday-shortened pre-Christmas trading with the homebuilder index +1.4% (Reuters, 24/12/2026) |
| SER | uk | LSE | 199.2 | -2.54 | GBX | 1.1x | n/a | 204.40 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-08-06 (144d ago) | N | BP North Sea acquisition (up to $3.6bn) funded by a GBP 339m equity raise - 1-for-3 rights issue at 118p opened 21/12/2026 with nil-paid rights (SERN) admitted, deadline 11 Jan 2027 (aNewFN, 23/12/2026) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 301053 | china | SZSE | 22.13 | +20.01 | CNY | 5.9x | n/a | 18.44 | yahoo_chart_daily | 2026-12-24 | 2026-12-27 | settled | none | — | N | First limit-up of the year: pulled straight to the 20% ChiNext board on 28/12/2026 with 47,000 lots of buy orders and a CNY 2.92bn market cap (Securities Times, 28/12/2026) |
| ONEPOINT | india | NSE | 75.92 | -20.00 | INR | 7.1x | n/a | 94.90 | yahoo_chart_daily | 2026-12-23 | 2026-12-27 | settled | none | — | N | no fresh catalyst found |
| ALSL | india | BSE | 32.56 | -20.00 | INR | 6.2x | n/a | 40.70 | yahoo_chart_daily | 2026-12-23 | 2026-12-27 | settled | none | — | N | Stock-specific sell-off to a new 52-week low of Rs 32.56 even as the broader market rallied; the latest quarterly print showed shrinking sales and widening operating losses (MarketsMojo, 28/12/2026) |
| GCSL | india | NSE | 703.05 | -20.00 | INR | 9.0x | n/a | 878.80 | yahoo_chart_daily | 2026-12-23 | 2026-12-27 | settled | none | — | N | no fresh catalyst found |
| 688635 | china | SSE | 157.27 | +20.00 | CNY | 4.7x | n/a | 131.06 | yahoo_chart_daily | 2026-12-24 | 2026-12-27 | settled | none | — | N | Hit the 20% STAR Market limit up on 28/12/2026 as the glass and specialty-fibre names led the ChiNext higher; no company announcement since the 22/12/2026 EGM notice (Zhitong Finance, 28/12/2026) |
| 301560 | china | SZSE | 30.8 | +19.98 | CNY | 4.5x | n/a | 25.67 | yahoo_chart_daily | 2026-12-24 | 2026-12-27 | settled | none | — | N | Limit-up at CNY 30.80 (+19.98%) against a 1.84% fall in the auto-parts sector; the exchange trading disclosure shows net buying of CNY 40.57m, Guotai Haitong Shanghai CNY 19.98m (Sina Finance, 28/12/2026) |
| BIZ | thailand | SET | 5.2 | -12.46 | THB | 11.1x | n/a | 5.94 | yahoo_chart_daily | 2026-12-24 | 2026-12-27 | settled | none | — | N | no fresh catalyst found |
| 6017 | ksa | TADAWUL | 7.98 | +9.77 | SAR | 5.0x | n/a | 7.27 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | 2026-11-10 (48d ago) | N | no fresh catalyst found |
| 9544 | ksa | TADAWUL | 1.26 | -8.03 | SAR | 2.7x | n/a | 1.37 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 2110 | ksa | TADAWUL | 175 | -6.67 | SAR | 2.6x | n/a | 187.50 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| JTS | thailand | SET | 9.04 | -6.42 | THB | 2.5x | n/a | 9.66 | yahoo_chart_daily | 2026-12-24 | 2026-12-27 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CH | thailand | SET | 1.4 | +6.06 | THB | 8.1x | n/a | 1.32 | yahoo_chart_daily | 2026-12-24 | 2026-12-27 | settled | none | 2024-08-09 (871d ago) | N | no fresh catalyst found |
| W05 | singapore | SGX | 1.35 | -2.88 | SGD | 2.5x | n/a | 1.39 | yahoo_chart_daily | 2026-12-23 | 2026-12-27 | settled | none | 2024-08-26 (854d ago) | N | Board and committee changes effective 1 Jan 2027: directors Guy Daniel Harvey-Samuel and Tan Sri Zulkurnain Bin Awang retire on 31 Dec 2026, Simon Nigel Cooper and Tan Sri Mohd Hassan Bin Marican appointed (SGX filing, 28/12/2026) |
| H22 | singapore | SGX | 1.89 | +2.72 | SGD | 1.6x | n/a | 1.84 | yahoo_chart_daily | 2026-12-23 | 2026-12-27 | settled | none | 2026-08-12 (138d ago) | N | CEO Francis Yuen, four months into the job, sets out a five-year overhaul to reposition HLA's home appliances, diesel engines, building materials and industrial packaging for more sustainable earnings (The Edge Malaysia, 26/12/2026) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-27.1
- eu_venue_duplicates_dropped: 0 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 2 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 144 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=94 mismatch=38 unverified=2 stale_reference=38
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 94} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.00pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "MU", "tv": -0.02, "yahoo": -1.406, "delta": 1.386, "ref_delta_pct": -1.406, "tv_implied_ref": 760.19, "yahoo_ref": 771.03, "yahoo_date": "2026-12-24", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "norway", "symbol": "NRC.OL", "tv": 9.239, "yahoo": 9.036, "delta": 0.203, "ref_delta_pct": null, "tv_implied_ref": 9.85, "yahoo_ref": 9.85, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "finland", "symbol": "IQMX.HE", "tv": -6.353, "yahoo": -6.275, "delta": -0.078, "ref_delta_pct": null, "tv_implied_ref": 12.75, "yahoo_ref": 12.75, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "WAS.WA", "tv": 5.785, "yahoo": 5.785, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 12.1, "yahoo_ref": 12.1, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "VICO.ST", "tv": 5.604, "yahoo": 5.954, "delta": -0.35, "ref_delta_pct": null, "tv_implied_ref": 11.42, "yahoo_ref": 11.42, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "norway", "symbol": "CRNA.OL", "tv": -5.326, "yahoo": -5.435, "delta": 0.109, "ref_delta_pct": null, "tv_implied_ref": 9.2, "yahoo_ref": 9.2, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "PGE.WA", "tv": 5.045, "yahoo": 5.045, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 16.55, "yahoo_ref": 16.55, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "uk", "symbol": "0A9M.L", "tv": -4.955, "yahoo": -4.357, "delta": -0.598, "ref_delta_pct": 5.214, "tv_implied_ref": 53.8484, "yahoo_ref": 51.18, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-16", "verdict": "stale_reference"}, {"region": "sweden", "symbol": "CTEK.ST", "tv": 4.785, "yahoo": 4.785, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 16.3, "yahoo_ref": 16.3, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "ENA.WA", "tv": 4.373, "yahoo": 4.373, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 20.58, "yahoo_ref": 20.58, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "norway", "symbol": "HUNT.OL", "tv": 4.369, "yahoo": 4.693, "delta": -0.324, "ref_delta_pct": null, "tv_implied_ref": 30.9, "yahoo_ref": 30.9, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "CHEF.ST", "tv": 4.255, "yahoo": 4.631, "delta": -0.376, "ref_delta_pct": null, "tv_implied_ref": 79.9, "yahoo_ref": 79.9, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "norway", "symbol": "MORLD.OL", "tv": 3.896, "yahoo": 3.896, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 30.8, "yahoo_ref": 30.8, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "LEA.ST", "tv": 3.756, "yahoo": 3.599, "delta": 0.157, "ref_delta_pct": null, "tv_implied_ref": 12.78, "yahoo_ref": 12.78, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "germany", "symbol": "CBK.DE", "tv": 3.564, "yahoo": 2.48, "delta": 1.084, "ref_delta_pct": -1.076, "tv_implied_ref": 33.11, "yahoo_ref": 33.47, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "germany", "symbol": "GXI.DE", "tv": 3.437, "yahoo": 3.437, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 37.82, "yahoo_ref": 37.82, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "italy", "symbol": "NWL.MI", "tv": 2.903, "yahoo": 2.903, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 27.56, "yahoo_ref": 27.56, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "germany", "symbol": "RHM.DE", "tv": 2.839, "yahoo": 2.79, "delta": 0.049, "ref_delta_pct": null, "tv_implied_ref": 824.3, "yahoo_ref": 824.3, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "germany", "symbol": "R3NK.DE", "tv": 2.662, "yahoo": 1.765, "delta": 0.897, "ref_delta_pct": -0.812, "tv_implied_ref": 38.5, "yahoo_ref": 38.815, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "norway", "symbol": "NGS.OL", "tv": 3.862, "yahoo": 3.862, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 30.81, "yahoo_ref": 30.81, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "norway", "symbol": "OKEA.OL", "tv": 3.727, "yahoo": 3.727, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 48.3, "yahoo_ref": 48.3, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "norway", "symbol": "DFENS.OL", "tv": -3.188, "yahoo": -3.188, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 17.25, "yahoo_ref": 17.25, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "norway", "symbol": "REACH.OL", "tv": 3.178, "yahoo": 3.178, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 5.35, "yahoo_ref": 5.35, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "NWG.WA", "tv": -2.888, "yahoo": -2.888, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 100.4, "yahoo_ref": 100.4, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "DOM.WA", "tv": 2.863, "yahoo": 2.863, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 262.0, "yahoo_ref": 262.0, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "CMP.WA", "tv": 2.755, "yahoo": 2.755, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 123.4, "yahoo_ref": 123.4, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "poland", "symbol": "PKN.WA", "tv": 2.616, "yahoo": 2.648, "delta": -0.032, "ref_delta_pct": null, "tv_implied_ref": 124.62, "yahoo_ref": 124.62, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "SF.ST", "tv": 3.609, "yahoo": 3.383, "delta": 0.226, "ref_delta_pct": null, "tv_implied_ref": 6.65, "yahoo_ref": 6.65, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "HNSA.ST", "tv": -3.564, "yahoo": -3.564, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 29.18, "yahoo_ref": 29.18, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "ADVE.ST", "tv": 3.34, "yahoo": 3.34, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 23.95, "yahoo_ref": 23.95, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "sweden", "symbol": "SIVE.ST", "tv": -3.276, "yahoo": -3.649, "delta": 0.373, "ref_delta_pct": null, "tv_implied_ref": 13.43, "yahoo_ref": 13.43, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "AU", "symbol": "FMG.AX", "tv": 6.509, "yahoo": 0.0, "delta": 6.509, "ref_delta_pct": -6.111, "tv_implied_ref": 13.52, "yahoo_ref": 14.4, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "AU", "symbol": "OBM.AX", "tv": 6.007, "yahoo": 0.0, "delta": 6.007, "ref_delta_pct": -5.667, "tv_implied_ref": 1.415, "yahoo_ref": 1.5, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "AU", "symbol": "SRL.AX", "tv": -5.543, "yahoo": 0.0, "delta": -5.543, "ref_delta_pct": 5.868, "tv_implied_ref": 17.5, "yahoo_ref": 16.53, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "AU", "symbol": "EOS.AX", "tv": -4.447, "yahoo": 0.0, "delta": -4.447, "ref_delta_pct": 4.654, "tv_implied_ref": 7.87, "yahoo_ref": 7.52, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference"}, {"region": "indonesia", "symbol": "HADE.JK", "tv": 33.333, "yahoo": 33.333, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 15.0, "yahoo_ref": 15.0, "yahoo_date": "2026-12-27", "yahoo_ref_date": "2026-12-22", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-22 -> session 2026-12-27, 5 days)"}, {"region": "indonesia", "symbol": "GMTD.JK", "tv": 25, "yahoo": 25.0, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 492.0, "yahoo_ref": 492.0, "yahoo_date": "2026-12-27", "yahoo_ref_date": "2026-12-22", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-22 -> session 2026-12-27, 5 days)"}, {"region": "indonesia", "symbol": "GOLD.JK", "tv": 24.845, "yahoo": 24.845, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 322.0, "yahoo_ref": 322.0, "yahoo_date": "2026-12-27", "yahoo_ref_date": "2026-12-22", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-22 -> session 2026-12-27, 5 days)"}]
- rows_dropped_stale_ref: 38 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=9 within_3pp=9 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "CYPH", "tv": -7.303, "yahoo": -3.311, "delta": 3.992, "yahoo_asof": "08:08"}]
- markets_with_lt5_rows: ['uk:egreater=3', 'uk:less=3', 'germany:less=0', 'france:egreater=0', 'france:less=0', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=1', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=0', 'spain:less=0', 'norway:less=2', 'denmark:egreater=0', 'denmark:less=0', 'finland:egreater=0', 'finland:less=1', 'poland:less=1', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=0', 'greece:less=0', 'singapore:egreater=1', 'singapore:less=1', 'newzealand:egreater=0', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=22 deduped_against_pass_a_b=5 published=17 (up=6 down=17)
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
- bod_no_extended_hours: 61 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Budget: 0 US + 3 EU + 2 AU + 11 APAC/Gulf = 16 lookups (cap 16), allocated by the evidence gap. Every row below was researched: headline harvest (news_rss.py, Bing News RSS, 3-day window) first, web_search as the fallback for names the harvest left empty or wrong, and the issuer's own release for the date.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 0 US + 3 EU + 2 AU + 11 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows; 0 of the US lookups are the outlier reserve (the largest US movers that no dated earnings event explains, |move| >= 15%)
- earnings_calendar: Nasdaq public earnings calendar (calls=2 errors=2 symbols=0, 6 date(s) not called after the origin was proven unreachable) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the bulk earnings calendar did not answer, so the screener's field COULD NOT be cross-checked against it - a stale date in the US table is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 79. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- earnings_calendar_fallback: none (0 US row(s) got their earnings event from the screener's own fields because the bulk calendar had no record for them, of which 0 are FRESH - the calendar is the source of record when it answers and this screen stands in when it does not; the tier only decides who gets looked up, the research publishes the verdict)
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 7 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| china | 3 | 3 | n/a | 0 | 0 |
| india | 3 | 3 | n/a | 0 | 0 |
| ksa | 3 | 2 | 48d | 0 | 0 |
| singapore | 2 | 0 | 854d | 0 | 0 |
| thailand | 3 | 2 | 871d | 0 | 0 |
| uk | 4 | 0 | 103d | 0 | 0 |
| us | 61 | 0 | 53d | 0 | 2 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 18 settled, 0 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'uk': 4} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'china': 3, 'india': 3, 'thailand': 3, 'ksa': 3, 'singapore': 2}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 2 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - SERN.L: Yahoo carries no prior session for this symbol (1 daily bar(s) in the requested window) - there is no base to measure the move against
  - TOR-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (TOR-C.WA) - a PERMANENT mapping gap, not a source outage

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-28 candidates=297 amc_reactions=0 pre_gaps=61 eu_reactions=2 asx_reactions=0 apac_reactions=12 catalyst_lookups=14 bod=61 pass_b2_candidates=22 pass_b2_dedup=5 pass_b2_published=17 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 calendar_fallback_rows=0 calendar_fallback_fresh=0 suspect_stale_field_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=38 rows_dropped_unresolved_ref=2 degraded_sources=1`
