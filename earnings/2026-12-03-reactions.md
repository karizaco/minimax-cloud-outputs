# Earnings reaction scanner — 2026-12-03

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-03 08:13:23 Thu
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

- 0 AMC reactions, 170 pre-market gaps, 110 without extended-hours data; 30 EU/UK and 4 ASX movers, 18 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 72 names (31 up, 41 down); 21 were already a Pass A/B row and are recorded as dedupes, and 51 reached a table.
- Biggest US extended-hours move: LAES PRE_GAP (44.19%).
- Biggest EU/UK move: YUBICO (+18.46%, sweden).
- Biggest ASX move: SRL (+10.28%).
- Biggest APAC/Gulf move: TURTLE (-24.67%, thailand).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 185 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 33 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  BLBD — -23.32%, 2.13% mean absolute daily move over the last 20 completed sessions, 11.0x that average, reference close 58.21 dated 2026-12-01, US access: US-listed, the move now (-23.32%) is larger than the move it follows (-0.76%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  MONY — +9.16%, 1.05% mean absolute daily move over the last 20 completed sessions, 8.8x that average, reference close 205.20 dated 2026-12-02, US access: none, the move now (+9.16%) is larger than the move it follows (+1.38%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  SXE — +9.09%, 2.89% mean absolute daily move over the last 20 completed sessions, 3.1x that average, reference close 3.74 dated 2026-12-01, US access: none, the move now (+9.09%) is larger than the move it follows (+0.54%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LAES | NASDAQ | 3.01 | 35.59 | 44.19 | — | 3.7x | n/a | 2.22 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-09-10 (84d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARQQ | NASDAQ | 18.725 | 20.03 | 43.12 | — | 4.3x | n/a | 15.60 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-05-21 (196d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BBW | NYSE | 26.88 | 0.22 | -25.30 | — | 8.2x | n/a | 26.82 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | Y | Q4 FY2026 EPS $0.27 vs $0.45 est and revenue $112.5M vs $117.95M est; FY2027 revenue guidance $475M-$490M set below consensus (reported 2026-12-03) |
| BLBD | NASDAQ | 57.77 | -0.76 | -23.32 | — | 11.0x | n/a | 58.21 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | Y | Fiscal Q4 adj EPS $1.48 vs $1.47 est and revenue $603M vs $551M est, but shares fell 18.6% after hours to $47.05 (reported 2026-12-02) |
| VSXY | NYSE | 96.63 | -2.45 | -20.83 | — | 6.9x | n/a | 99.06 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | Y | Q3 FY2026 net sales +11% ($1.637B), above guidance, operating income $12M; FY2026 net sales guidance raised (reported 2026-12-03) |
| AI | NYSE | 10.97 | 1.67 | -19.78 | — | 5.8x | n/a | 10.79 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.58) |
| ASST | NASDAQ | 14.64 | -5.55 | -19.13 | — | 3.4x | n/a | 15.50 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-06 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSTR | NASDAQ | 83.97 | -1.66 | -18.66 | — | 3.8x | n/a | 85.39 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 12.44 | -1.89 | -16.96 | — | 3.1x | n/a | 12.68 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTSK | NASDAQ | 28.32 | 2.28 | 15.25 | — | 3.8x | n/a | 27.69 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.21) |
| COIN | NASDAQ | 108.1 | -1.36 | -15.09 | — | 3.9x | n/a | 109.59 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRCL | NYSE | 50.39 | 1.76 | -14.45 | — | 3.6x | n/a | 49.52 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FWDI | NASDAQ | 3.67 | -2.65 | -13.62 | — | 2.5x | n/a | 3.77 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-08-12 (113d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PURR | NASDAQ | 8.02 | -3.37 | -13.47 | — | 3.0x | n/a | 8.30 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XXI | NYSE | 4.37 | -1.35 | -13.04 | — | 3.5x | n/a | 4.43 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SBET | NASDAQ | 4.92 | -0.61 | -13.03 | — | 3.1x | n/a | 4.95 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QNT | NASDAQ | 43.99 | 12.19 | 13.00 | — | 1.7x | n/a | 39.21 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTDR | NASDAQ | 4.1 | 4.06 | -12.70 | — | 1.2x | n/a | 3.94 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 14.04 | -1.20 | -12.32 | — | 2.4x | n/a | 14.21 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RMBS | NASDAQ | 78.31 | -1.05 | 12.09 | — | 2.3x | n/a | 79.14 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-26 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 329.98 | -0.76 | 11.37 | — | 2.4x | n/a | 332.50 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 9.38 | 6.59 | 11.19 | — | 1.4x | n/a | 8.80 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 404.58 | 1.76 | 10.85 | — | 3.0x | n/a | 397.57 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-18 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 6.39 | 3.57 | -10.64 | — | 1.8x | n/a | 6.17 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HOOD | NASDAQ | 75.42 | 2.15 | -10.49 | — | 2.6x | n/a | 73.83 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.81 | 7.79 | -10.33 | — | 1.7x | n/a | 5.39 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-24 (9d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 19.9 | 0.66 | -10.30 | — | 2.1x | n/a | 19.77 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-18 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 121.92 | 0.09 | 9.91 | — | 1.6x | n/a | 121.81 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRM | NYSE | 192.37 | -1.09 | -8.92 | — | 4.1x | n/a | 194.49 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS $2.41 |
| CRWD | NASDAQ | 239.25 | 2.70 | 8.82 | — | 2.5x | n/a | 232.97 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-23 (10d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABTC | NASDAQ | 5.93 | 1.72 | -8.77 | — | 1.1x | n/a | 5.83 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IONQ | NYSE | 28.79 | 3.23 | 8.57 | — | 1.2x | n/a | 27.89 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAS | AMEX | 2.23 | 0.45 | 8.52 | — | 1.7x | n/a | 2.22 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-13 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZS | NASDAQ | 264.94 | 2.73 | 8.44 | — | 2.2x | n/a | 257.89 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-23 (10d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 10.36 | 4.44 | 8.30 | — | 1.0x | n/a | 9.92 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DJT | NASDAQ | 4.69 | -0.74 | -8.23 | — | 1.4x | n/a | 4.72 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FIGR | NASDAQ | 27.5 | -0.40 | -7.96 | — | 1.7x | n/a | 27.61 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OKTA | NASDAQ | 210.34 | 1.97 | 7.92 | — | 2.0x | n/a | 206.28 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-01 (2d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.43 |
| AEO | NYSE | 21.01 | -4.76 | -7.90 | — | 3.1x | n/a | 22.06 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.49 |
| STRD | NASDAQ | 65.12 | -0.50 | -7.86 | — | 4.0x | n/a | 65.45 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DGXX | NASDAQ | 2.43 | 1.67 | -7.79 | — | 1.2x | n/a | 2.39 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-13 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CSIQ | NASDAQ | 5.49 | 3.58 | -7.71 | — | 1.2x | n/a | 5.30 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | Y | Reports Q3 2026 results for the quarter ended September 30, 2026; no numbers read off the release (reported 2026-12-03) |
| FTNT | NASDAQ | 147.84 | 1.61 | 7.54 | — | 2.8x | n/a | 145.50 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SGHC | NYSE | 10.53 | 0.19 | 7.50 | — | 4.0x | n/a | 10.51 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| S | NYSE | 25.63 | -1.31 | 7.41 | — | 2.1x | n/a | 25.97 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | Y | Q3 FY2027 results dated 2026-12-03 in the bulk earnings calendar; no issuer release located in search - no fresh catalyst found |
| ADTN | NASDAQ | 5.14 | 4.05 | 7.00 | — | 1.5x | n/a | 4.94 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 7.04 | 2.47 | -6.88 | — | 1.0x | n/a | 6.87 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SECZ | NYSE | 7.09 | 3.81 | -6.77 | — | 1.2x | n/a | 6.83 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FFIV | NASDAQ | 331.72 | -0.47 | 6.72 | — | 3.4x | n/a | 333.29 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WYFI | NASDAQ | 9.75 | 12.72 | -6.67 | — | 0.7x | n/a | 8.65 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FSLY | NASDAQ | 17.68 | -0.90 | 6.50 | — | 1.2x | n/a | 17.84 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HRL | NYSE | 22.07 | -0.59 | -6.43 | — | 5.0x | n/a | 22.20 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | Y | Q4 FY2026 adj EPS $0.34 vs $0.38 consensus with a revenue miss; FY2027 guidance below consensus, shares -3.4% (reported 2026-12-03) |
| XRPN | NASDAQ | 7.79 | -2.62 | -6.42 | — | 1.1x | n/a | 8.00 | yahoo_chart_daily | 2026-12-01 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBIO | NASDAQ | 26.48 | 23.45 | -6.34 | — | 0.9x | n/a | 21.45 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FROG | NASDAQ | 116.66 | 3.14 | 6.29 | — | 1.0x | n/a | 113.11 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SAIL | NASDAQ | 23.34 | -0.34 | 6.26 | — | 2.0x | n/a | 23.42 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-09-09 (85d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TENB | NASDAQ | 49.89 | 2.78 | 6.21 | — | 1.5x | n/a | 48.54 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SATS | NASDAQ | 89.23 | -0.28 | -6.20 | — | 3.6x | n/a | 89.48 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-06 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CSHR | NASDAQ | 3.72 | -2.87 | -6.18 | — | 1.9x | n/a | 3.83 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-18 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTGO | NYSE | 3.72 | -2.11 | -6.18 | — | 1.1x | n/a | 3.80 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IBM | NYSE | 252.66 | 2.48 | 6.05 | — | 3.5x | n/a | 246.54 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-21 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVI | NASDAQ | 7.56 | 9.88 | -6.00 | — | 1.6x | n/a | 6.88 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RPD | NASDAQ | 17.63 | 2.56 | 5.96 | — | 1.7x | n/a | 17.19 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 20.71 | 4.12 | -5.84 | — | 1.3x | n/a | 19.89 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 27.12 | 4.35 | -5.83 | — | 0.5x | n/a | 25.99 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-16 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 67.99 | 4.73 | -5.83 | — | 0.8x | n/a | 64.92 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENLT | NASDAQ | 73.3 | 4.86 | 5.77 | — | 1.8x | n/a | 69.90 | yahoo_chart_daily | 2026-12-01 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 9.18 | 13.90 | 5.56 | — | 0.8x | n/a | 8.06 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-16 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 16.99 | 0.30 | 5.36 | — | 0.9x | n/a | 16.94 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QUBT | NASDAQ | 5.55 | 4.13 | 5.23 | — | 0.9x | n/a | 5.33 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 102.01 | 1.15 | 5.22 | — | 1.2x | n/a | 100.85 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-30 (3d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-11-30 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.38) |
| IREN | NASDAQ | 16.26 | 3.04 | -5.16 | — | 0.6x | n/a | 15.78 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BULL | NASDAQ | 4.32 | 1.17 | -5.09 | — | 1.4x | n/a | 4.27 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-19 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARVN | NASDAQ | 7.57 | 4.13 | 5.02 | — | 1.5x | n/a | 7.27 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| URGN | NASDAQ | 33.85 | 12.05 | 4.87 | — | 1.1x | n/a | 30.21 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LYCA | NASDAQ | 37.81 | 10.69 | -4.79 | — | 1.3x | n/a | 34.16 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | Q3 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup) |
| CTAS | NASDAQ | 223.65 | -0.22 | -4.76 | — | 5.8x | n/a | 224.15 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-09-23 (71d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | 151.72 | -3.16 | -4.32 | — | 0.8x | n/a | 156.67 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-17 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UNF | NYSE | 216.17 | -5.60 | -4.24 | — | 2.0x | n/a | 229.00 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-21 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WGS | NASDAQ | 62.9 | 12.46 | -4.21 | — | 0.7x | n/a | 55.93 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNOW | NYSE | 298.75 | -0.32 | 4.10 | — | 1.3x | n/a | 299.72 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-02 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-02 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.32) |
| NG | NYSE | 5.28 | 7.32 | 3.98 | — | 0.9x | n/a | 4.92 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-08 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABSI | NASDAQ | 10.77 | 7.59 | -3.79 | — | 0.6x | n/a | 10.01 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IBKR | NASDAQ | 76.61 | 0.80 | -3.78 | — | 1.3x | n/a | 76.00 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-15 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BB | NYSE | 10.63 | 5.88 | 3.65 | — | 0.9x | n/a | 10.04 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-09-24 (70d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 174.39 | 2.82 | 3.58 | — | 1.1x | n/a | 169.61 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CSCO | NASDAQ | 101.44 | -0.24 | 3.56 | — | 1.3x | n/a | 101.68 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 108.26 | 2.06 | 3.50 | — | 1.2x | n/a | 106.07 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-22 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SEZL | NASDAQ | 155.15 | 3.49 | -3.44 | — | 1.0x | n/a | 149.92 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BAC | NYSE | 48.5 | -0.41 | -3.42 | — | 3.0x | n/a | 48.70 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-14 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 8.43 | -3.88 | -3.38 | — | 0.5x | n/a | 8.77 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-16 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ELE | NASDAQ | 14.02 | 5.26 | 3.35 | — | 0.8x | n/a | 13.32 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NSIT | NASDAQ | 159.75 | 3.71 | -3.35 | — | 0.9x | n/a | 154.04 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FTRE | NASDAQ | 22.23 | 5.66 | -3.33 | — | 1.0x | n/a | 21.04 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| C | NYSE | 119.17 | 0.07 | -3.27 | — | 2.0x | n/a | 119.09 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-13 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 38.48 | -3.87 | -3.20 | — | 0.3x | n/a | 40.03 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RY | NYSE | 188.4 | 1.64 | -3.13 | — | 2.4x | n/a | 185.36 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | N | Biogen announced positive, statistically significant Phase 3 Amethyst results for litifilimab in cutaneous lupus erythematosus (Royalty Pharma 8-K, 2026-12-03) |
| ON | NASDAQ | 69.76 | -3.67 | -3.10 | — | 0.7x | n/a | 72.42 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAMT | NASDAQ | 104.75 | -4.14 | -2.99 | — | 0.6x | n/a | 109.27 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PNC | NYSE | 219.56 | 0.64 | -2.99 | — | 2.5x | n/a | 218.17 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-15 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EMR | NYSE | 167.8 | -1.41 | -2.97 | — | 1.4x | n/a | 170.20 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NOW | NYSE | 90.04 | -0.60 | -2.93 | — | 1.4x | n/a | 90.58 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAR | NASDAQ | 8.14 | 11.66 | -2.88 | — | 0.5x | n/a | 7.29 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APP | NASDAQ | 422.37 | -1.27 | -2.87 | — | 0.5x | n/a | 427.82 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHOP | NASDAQ | 142.56 | 1.19 | -2.85 | — | 0.9x | n/a | 140.88 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 577.38 | -2.74 | -2.84 | — | 0.5x | n/a | 593.65 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 141.4 | -4.74 | -2.83 | — | 0.4x | n/a | 148.43 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCU | NASDAQ | 81.1 | 4.20 | -2.82 | — | 1.6x | n/a | 77.83 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-03 (0d ago) | PRE_GAP | Y | Q3 FY2027 results due after the close on 2026-12-03; consensus adj EPS $1.17-1.18 on revenue near $889M |
| SDGR | NASDAQ | 28.81 | 5.45 | -2.81 | — | 0.6x | n/a | 27.32 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BX | NYSE | 122.49 | 1.40 | -2.80 | — | 1.5x | n/a | 120.80 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-22 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 122.29 | 4.73 | -2.79 | — | 0.4x | n/a | 116.77 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BEAM | NASDAQ | 27.78 | 6.11 | -2.77 | — | 0.7x | n/a | 26.18 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DASH | NASDAQ | 175.69 | 3.86 | -2.76 | — | 1.2x | n/a | 169.16 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICE | NYSE | 179.86 | 0.62 | -2.74 | — | 2.7x | n/a | 178.76 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JPM | NYSE | 325.1 | 0.31 | -2.73 | — | 2.1x | n/a | 324.11 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-13 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KKR | NYSE | 96.16 | -0.17 | -2.71 | — | 1.6x | n/a | 96.32 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADBE | NASDAQ | 222.81 | -0.15 | -2.67 | — | 1.5x | n/a | 223.14 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-09-10 (84d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LFTO | NASDAQ | 26.21 | 9.35 | -2.67 | — | 0.5x | n/a | 23.97 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RNG | NYSE | 74.03 | 5.16 | -2.61 | — | 1.2x | n/a | 70.40 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-22 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 107.19 | -1.87 | -2.60 | — | 0.7x | n/a | 109.23 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-09-10 (84d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 21.35 | -4.22 | -2.58 | — | 0.4x | n/a | 22.29 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BLK | NYSE | 1167.61 | 0.10 | -2.57 | — | 1.8x | n/a | 1166.45 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-14 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MS | NYSE | 174.79 | -0.02 | -2.53 | — | 1.3x | n/a | 174.82 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-14 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| META | NASDAQ | 646.3 | -0.26 | -2.52 | — | 1.0x | n/a | 647.97 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-21 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NU | NYSE | 12.5 | -3.10 | -2.52 | — | 0.8x | n/a | 12.90 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-12 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 111.78 | 0.92 | 2.50 | — | 0.4x | n/a | 110.76 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCHW | NYSE | 92.36 | -1.22 | -2.49 | — | 2.6x | n/a | 93.50 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-15 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GS | NYSE | 846.95 | -0.24 | -2.47 | — | 1.1x | n/a | 849.02 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-13 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SKE | NYSE | 30.7 | 4.81 | 2.44 | — | 0.6x | n/a | 29.29 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-16 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TXG | NASDAQ | 62.12 | 9.52 | -2.40 | — | 0.5x | n/a | 56.72 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | 25.27 | -5.95 | -2.39 | — | 0.4x | n/a | 26.87 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RACE | NYSE | 402.09 | 1.41 | -2.39 | — | 1.4x | n/a | 396.51 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMZN | NASDAQ | 262.47 | -0.00 | -2.38 | — | 1.1x | n/a | 262.48 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVEX | NYSE | 15.98 | 3.90 | -2.38 | — | 0.3x | n/a | 15.38 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-11 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | 351.77 | -4.72 | -2.36 | — | 0.5x | n/a | 369.19 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-24 (9d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COF | NYSE | 182.88 | 0.19 | -2.36 | — | 2.0x | n/a | 182.54 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-20 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSFT | NASDAQ | 476.54 | 0.23 | -2.36 | — | 1.6x | n/a | 475.46 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MBX | NASDAQ | 64.11 | 5.58 | -2.36 | — | 0.6x | n/a | 60.72 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-09 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTLA | NASDAQ | 11.495 | 5.85 | -2.35 | — | 0.6x | n/a | 10.86 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXP | NYSE | 320.43 | 1.88 | -2.34 | — | 2.2x | n/a | 314.51 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-23 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 113.02 | -3.42 | -2.34 | — | 0.3x | n/a | 117.02 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-01 (2d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.03 |
| V | NYSE | 433.11 | 1.92 | -2.33 | — | 2.0x | n/a | 424.97 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDNS | NASDAQ | 307.1 | -1.61 | -2.31 | — | 0.8x | n/a | 312.13 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-26 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 39 | -3.18 | -2.31 | — | 0.4x | n/a | 40.28 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INIO | NASDAQ | 15.76 | 3.75 | -2.28 | — | 0.4x | n/a | 15.19 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SPGI | NYSE | 468 | 1.64 | -2.27 | — | 2.0x | n/a | 460.46 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BAM | NYSE | 55.26 | 1.60 | -2.26 | — | 1.5x | n/a | 54.39 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-06 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 153.92 | 0.16 | -2.26 | — | 0.4x | n/a | 153.67 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-12-01 (2d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.79 |
| INTC | NASDAQ | 60.5 | -3.26 | -2.25 | — | 0.4x | n/a | 62.54 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BNY | NYSE | 150.37 | -0.38 | -2.24 | — | 1.7x | n/a | 150.94 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-15 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WMB | NYSE | 72.29 | 2.63 | 2.24 | — | 1.3x | n/a | 70.44 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAR | NYSE | 14.75 | 5.28 | -2.24 | — | 0.6x | n/a | 14.01 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-17 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VKTX | NASDAQ | 34.63 | 5.48 | -2.22 | — | 0.5x | n/a | 32.83 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLTR | NASDAQ | 183.84 | 1.82 | -2.20 | — | 0.6x | n/a | 180.55 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-02 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACMR | NASDAQ | 45.14 | -4.43 | -2.19 | — | 0.3x | n/a | 47.23 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-05 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PAYC | NYSE | 247.08 | 4.07 | -2.18 | — | 1.1x | n/a | 237.42 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOG | NASDAQ | 288.49 | -2.73 | -2.17 | — | 1.0x | n/a | 296.60 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 207.54 | -8.30 | -2.16 | — | 0.3x | n/a | 226.33 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDNA | NASDAQ | 87.01 | 10.07 | -2.16 | — | 0.6x | n/a | 79.05 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BKNG | NASDAQ | 151.4 | 0.41 | -2.15 | — | 1.5x | n/a | 150.78 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-03 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCUS | NYSE | 20.02 | 4.16 | 2.15 | — | 0.6x | n/a | 19.22 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MA | NYSE | 672.19 | 1.63 | -2.11 | — | 1.9x | n/a | 661.42 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-29 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PTRN | NASDAQ | 23.75 | 11.19 | -2.11 | — | 0.5x | n/a | 21.36 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 241 | -3.08 | -2.07 | — | 0.4x | n/a | 248.67 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-27 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSCI | NYSE | 667.9 | 3.49 | -2.07 | — | 1.3x | n/a | 645.36 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-20 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TMUS | NASDAQ | 173.62 | 1.94 | -2.05 | — | 1.7x | n/a | 170.31 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMMT | NASDAQ | 27.69 | 17.93 | -2.04 | — | 0.2x | n/a | 23.48 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-04 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 146.96 | -3.73 | -2.01 | — | 0.4x | n/a | 152.66 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOGL | NASDAQ | 291.63 | -2.78 | -2.01 | — | 0.9x | n/a | 299.98 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-10-28 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | 7.5 | -3.97 | -2.00 | — | 0.3x | n/a | 7.81 | yahoo_chart_daily | 2026-12-01 | US-listed | 2026-11-10 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CRSR | NASDAQ | -3.55 | -2.00 | — | 0.9x | n/a | 12.96 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPCX | NASDAQ | 1.72 | -1.99 | — | 0.5x | n/a | 137.50 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | 0.03 | -1.98 | — | 0.0x | n/a | 424.46 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MRNA | NASDAQ | 5.93 | -1.98 | — | 1.3x | n/a | 238.53 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| APPF | NASDAQ | 4.73 | -1.97 | — | 2.8x | n/a | 205.51 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SG | NYSE | 7.55 | -1.95 | — | 2.0x | n/a | 13.38 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | -0.44 | -1.94 | — | 0.1x | n/a | 341.86 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PRGO | NYSE | 4.83 | -1.93 | — | 2.0x | n/a | 15.32 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BSP | NASDAQ | -5.09 | -1.89 | — | 1.3x | n/a | 45.21 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 3.75 | -1.88 | — | 1.0x | n/a | 39.23 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QURE | NASDAQ | 12.12 | -1.84 | — | 2.9x | n/a | 21.78 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | -3.88 | -1.84 | — | 0.7x | n/a | 207.14 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RSI | NYSE | -7.20 | -1.83 | — | 3.5x | n/a | 11.80 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| WFC | NYSE | 0.45 | -1.81 | — | 0.4x | n/a | 81.49 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| USB | NYSE | 0.53 | -1.80 | — | 0.4x | n/a | 58.18 | yahoo_chart_daily | 2026-12-01 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YUBICO | sweden | OMXSTO | 227.2 | +18.46 | SEK | 5.0x | n/a | 191.80 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | US line (OTC:YUBCF) | 2026-11-05 (28d ago) | N | Yubico phases out order bookings as a core reporting metric from Q1 2027, shifting to sales, recurring revenue and retention (itbrief, 2026-12-01) |
| YSN | germany | XETR | 229 | +14.84 | EUR | 5.1x | n/a | 199.40 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-08-13 (112d ago) | — | no catalyst lookup (outside the per-run budget) |
| MONY | uk | LSE | 224 | +9.16 | GBX | 8.8x | n/a | 205.20 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-21 (135d ago) | — | no catalyst lookup (outside the per-run budget) |
| AXVIK | sweden | OMXSTO | 58.7 | +7.90 | SEK | 3.7x | n/a | 54.40 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 104 | +6.34 | PLN | 4.3x | n/a | 97.80 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-20 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| XTB | poland | GPW | 115.36 | -6.30 | PLN | 2.0x | n/a | 123.12 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-19 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| HO | france | EURONEXT | 262.1 | +6.29 | EUR | 4.5x | n/a | 246.60 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-22 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| UMI | belgium | EURONEXT | 18.26 | +5.86 | EUR | 2.1x | n/a | 17.25 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-31 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| STORY_B | sweden | OMXSTO | 133.5 | -5.85 | SEK | 4.6x | n/a | 141.80 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-10-27 (37d ago) | N | no fresh catalyst found |
| CLAV | sweden | OMXSTO | 5.16 | +5.56 | SEK | 1.6x | n/a | 4.89 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-12 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| JMT | portugal | EURONEXT | 18.72 | -5.26 | EUR | 6.4x | n/a | 19.76 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-10-28 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| SQN | switzerland | SIX | 32.6 | -4.96 | CHF | 3.2x | n/a | 34.30 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-08-13 (112d ago) | — | no catalyst lookup (outside the per-run budget) |
| N91 | uk | LSE | 160.7 | -4.91 | GBX | 2.3x | n/a | 169.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-16 (17d ago) | — | no catalyst lookup (outside the per-run budget) |
| ONT | uk | LSE | 204.7594 | -4.59 | GBX | 2.1x | n/a | 214.60 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-08-19 (106d ago) | — | no catalyst lookup (outside the per-run budget) |
| FCT | italy | MIL | 12.86 | +4.51 | EUR | 1.9x | n/a | 12.30 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-29 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| R3NK | germany | XETR | 37.59 | +4.42 | EUR | 1.9x | n/a | 36.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-05 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| ZAP | norway | OSL | 62.5 | +4.34 | NOK | 2.0x | n/a | 59.90 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-04 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| LDO | italy | MIL | 55.87 | +4.29 | EUR | 2.4x | n/a | 53.57 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2025-07-30 (491d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLUN_B | denmark | OMXCOP | 74.15 | +4.29 | DKK | 1.5x | n/a | 71.10 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-10 (23d ago) | N | Bexicaserin cut monthly seizure frequency 47% from baseline vs 4% for placebo in a late-stage epilepsy trial; shares jumped (Reuters, 2026-12-01) |
| AM | france | EURONEXT | 329.2 | +4.24 | EUR | 3.6x | n/a | 315.80 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-21 (135d ago) | — | no catalyst lookup (outside the per-run budget) |
| GXI | germany | XETR | 33.56 | -4.22 | EUR | 1.9x | n/a | 35.04 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-10-30 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| BWY | uk | LSE | 2060 | -4.19 | GBX | 3.4x | n/a | 2150.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-10-13 (51d ago) | — | no catalyst lookup (outside the per-run budget) |
| BRE | italy | MIL | 9.48 | +4.18 | EUR | 2.7x | n/a | 9.10 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-28 (128d ago) | — | no catalyst lookup (outside the per-run budget) |
| EYDAP | greece | ATHEX | 12.94 | -4.15 | EUR | 2.5x | n/a | 13.50 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-09-24 (70d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLUN_A | denmark | OMXCOP | 70 | +4.01 | DKK | 1.2x | n/a | 67.30 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| DB1 | germany | XETR | 309.1 | -3.92 | EUR | 3.5x | n/a | 321.70 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-04-27 (220d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 8.275 | +3.83 | EUR | 0.7x | n/a | 7.97 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-05 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| EMEIS | france | EURONEXT | 11.17 | -3.79 | EUR | 1.9x | n/a | 11.61 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-07-29 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| SUNN | switzerland | SIX | 38.9 | -3.76 | CHF | 2.8x | n/a | 40.42 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-10 (23d ago) | — | no catalyst lookup (outside the per-run budget) |
| CRI | poland | GPW | 689 | +3.30 | PLN | 1.0x | n/a | 667.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | live | none | 2026-11-26 (7d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SRL | ASX | 15.88 | +10.28 | AUD | 1.5x | n/a | 14.40 | yahoo_chart_daily | 2026-12-01 | 2026-12-03 | settled | none | 2026-09-07 (87d ago) | N | no fresh catalyst found |
| DRO | ASX | 1.45 | +9.85 | AUD | 2.8x | n/a | 1.32 | yahoo_chart_daily | 2026-12-01 | 2026-12-03 | settled | none | 2026-08-25 (100d ago) | N | DroneShield rose after a positive revenue outlook disclosure (MT Newswires, 2026-12-03) |
| ELV | ASX | 3.45 | +9.18 | AUD | 2.0x | n/a | 3.16 | yahoo_chart_daily | 2026-12-01 | 2026-12-03 | settled | none | 2026-08-27 (98d ago) | — | no catalyst lookup (outside the per-run budget) |
| SXE | ASX | 4.08 | +9.09 | AUD | 3.1x | n/a | 3.74 | yahoo_chart_daily | 2026-12-01 | 2026-12-03 | settled | none | 2026-08-17 (108d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TURTLE | thailand | SET | 2.26 | -24.67 | THB | 6.8x | n/a | 3.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| VOKS | indonesia | IDX | 540 | +24.42 | IDR | 2.4x | n/a | 434.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ZAA | thailand | SET | 1.15 | -21.77 | THB | 11.9x | n/a | 1.47 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300641 | china | SZSE | 13.42 | +20.04 | CNY | 7.3x | n/a | 11.18 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688171 | china | SSE | 25.06 | +20.02 | CNY | 4.3x | n/a | 20.88 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2022-04-27 (1681d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300520 | china | SZSE | 25.79 | +20.01 | CNY | 4.4x | n/a | 21.49 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NDLVENTURE | india | NSE | 130.57 | +20.00 | INR | 6.7x | n/a | 108.81 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SOLEX | india | BSE | 715.6 | +20.00 | INR | 6.0x | n/a | 596.35 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| FUTR | indonesia | IDX | 182 | +17.42 | IDR | 2.7x | n/a | 155.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KDTN | indonesia | IDX | 292 | +16.80 | IDR | 2.8x | n/a | 250.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NAT | thailand | SET | 2.28 | +10.68 | THB | 2.2x | n/a | 2.06 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2024-11-12 (751d ago) | N | no fresh catalyst found |
| 2281 | ksa | TADAWUL | 54.1 | +9.96 | SAR | 3.9x | n/a | 49.20 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-08 (25d ago) | N | no fresh catalyst found |
| 2287 | ksa | TADAWUL | 20.66 | +9.02 | SAR | 4.6x | n/a | 18.95 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-04 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| 9517 | ksa | TADAWUL | 12.5 | -8.42 | SAR | 2.4x | n/a | 13.65 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 5.98 | +4.55 | SGD | 0.7x | n/a | 5.72 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-08-12 (113d ago) | — | no catalyst lookup (outside the per-run budget) |
| OU8 | singapore | SGX | 1.26 | +4.13 | SGD | 2.2x | n/a | 1.21 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-08-11 (114d ago) | — | no catalyst lookup (outside the per-run budget) |
| 5E2 | singapore | SGX | 1.29 | +4.03 | SGD | 1.3x | n/a | 1.24 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-07-30 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| SUM | newzealand | NZX | 5.63 | -3.76 | NZD | 1.9x | n/a | 5.85 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-08-26 (99d ago) | N | no fresh catalyst found |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-03.1
- pipeline_patch: this run used a LOCAL build of the shared pipeline. Repo main (2026-12-02.1) emits the `Move vs guidance change` cell two-to-three times in the US and EU/UK rows and omits it in the AU/APAC rows, which shifts every later column (269 contract violations on the first build of this fire). The local build emits it once per row, names the US move column `prior sess %`, and states which rows are US-actionable. The shared repo copy still carries the defect and must be fixed upstream.
- eu_venue_duplicates_dropped: 10 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 250 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=237 mismatch=2 unverified=1 stale_reference=2
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 207, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.63pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "QCOM", "tv": -0.552, "yahoo": -2.385, "delta": 1.833, "ref_delta_pct": -2.385, "tv_implied_ref": 166.6, "yahoo_ref": 170.67, "yahoo_date": "2026-12-02", "yahoo_ref_date": "2026-12-01", "verdict": "stale_reference"}, {"region": "india", "symbol": "DIGIKORE.NS", "tv": 19.87, "yahoo": -4.339, "delta": 24.209, "ref_delta_pct": -4.339, "tv_implied_ref": 23.15, "yahoo_ref": 24.2, "yahoo_date": "2026-12-01", "yahoo_ref_date": "2026-11-30", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 2 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=3 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['france:less=2', 'netherlands:egreater=2', 'netherlands:less=1', 'belgium:egreater=2', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=1', 'ireland:egreater=1', 'ireland:less=1', 'italy:egreater=3', 'switzerland:egreater=0', 'switzerland:less=4', 'spain:egreater=1', 'spain:less=3', 'norway:less=3', 'denmark:egreater=4', 'denmark:less=0', 'finland:egreater=2', 'finland:less=2', 'poland:egreater=4', 'austria:egreater=0', 'austria:less=3', 'greece:egreater=0', 'greece:less=2', 'singapore:less=0', 'newzealand:egreater=0', 'newzealand:less=1', 'ksa:less=4']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=72 deduped_against_pass_a_b=21 published=51 (up=31 down=41)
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
- bod_no_extended_hours: 110 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Researched catalyst cells for the 2026-12-03 scan (16 lookups, the per-run cap).
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 8 US + 3 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=120) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 4 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "CSIQ", "screener": "2026-08-27", "calendar": "2026-12-03"}, {"ticker": "S", "screener": "2026-08-27", "calendar": "2026-12-03"}, {"ticker": "RY", "screener": "2026-08-27", "calendar": "2026-12-03"}, {"ticker": "DOCU", "screener": "2026-09-03", "calendar": "2026-12-03"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 7, calendar 11, asx 0, screener 204. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 22 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 100d | 0 | 0 |
| belgium | 1 | 0 | 125d | 0 | 0 |
| china | 3 | 2 | 1681d | 0 | 0 |
| denmark | 2 | 1 | 23d | 0 | 1 |
| finland | 1 | 0 | 28d | 0 | 1 |
| france | 3 | 0 | 134d | 0 | 0 |
| germany | 4 | 0 | 112d | 0 | 1 |
| greece | 1 | 0 | 70d | 0 | 0 |
| india | 2 | 2 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 3 | 0 | 128d | 0 | 0 |
| ksa | 3 | 1 | 29d | 0 | 2 |
| newzealand | 1 | 0 | 99d | 0 | 0 |
| norway | 1 | 0 | 29d | 0 | 1 |
| poland | 3 | 0 | 13d | 1 | 3 |
| portugal | 1 | 0 | 36d | 0 | 0 |
| singapore | 3 | 0 | 114d | 0 | 0 |
| sweden | 4 | 1 | 28d | 0 | 2 |
| switzerland | 2 | 0 | 112d | 0 | 1 |
| thailand | 3 | 2 | 751d | 0 | 0 |
| uk | 4 | 0 | 106d | 0 | 1 |
| us | 170 | 2 | 29d | 19 | 100 |
- earnings_tiers: fresh=7 near=7 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 22 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'germany': 4, 'uk': 4, 'poland': 3, 'france': 3, 'belgium': 1, 'portugal': 1, 'switzerland': 2, 'italy': 3, 'norway': 1, 'denmark': 2, 'greece': 1, 'finland': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'thailand': 3, 'indonesia': 3, 'china': 3, 'india': 3, 'ksa': 3, 'singapore': 3, 'newzealand': 1}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — XTB-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (XTB-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-03 candidates=544 amc_reactions=0 pre_gaps=170 eu_reactions=30 asx_reactions=4 apac_reactions=18 catalyst_lookups=16 bod=110 pass_b2_candidates=72 pass_b2_dedup=21 pass_b2_published=51 earnings_calendar_rows=120 earnings_tiers_fresh=7 earnings_tiers_near=7 earnings_field_stale_rows=4 earnings_dates_catalog=7 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=2 rows_dropped_unresolved_ref=1 degraded_sources=1`
