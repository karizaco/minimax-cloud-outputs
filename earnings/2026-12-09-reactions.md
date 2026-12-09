# Earnings reaction scanner — 2026-12-09

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-09 08:06:11 Wed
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

- 0 AMC reactions, 49 pre-market gaps, 169 without extended-hours data; 30 EU/UK and 4 ASX movers, 21 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 19 names (9 up, 10 down); 8 were already a Pass A/B row and are recorded as dedupes, and 11 reached a table.
- Biggest US extended-hours move: MBX PRE_GAP (30.67%).
- Biggest EU/UK move: MRO (+22.55%, uk).
- Biggest ASX move: MP1 (+12.74%).
- Biggest APAC/Gulf move: VICO (+25.78%, indonesia).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 64 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 30 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  MAMA — -18.42%, 1.97% mean absolute daily move over the last 20 completed sessions, 9.3x that average, reference close 11.50 dated 2026-12-07, US access: US-listed, the move now (-18.42%) is larger than the move it follows (+3.30%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  MRO — +22.55%, 1.85% mean absolute daily move over the last 20 completed sessions, 12.2x that average, reference close 537.40 dated 2026-12-08, US access: none, the move now (+22.55%) is larger than the move it follows (+1.51%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  NXT — +8.70%, 2.73% mean absolute daily move over the last 20 completed sessions, 3.2x that average, reference close 9.54 dated 2026-12-07, US access: none, the move now (+8.70%) is larger than the move it follows (+0.00%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MBX | NASDAQ | 48.99 | -15.64 | 30.67 | — | 7.7x | n/a | 58.07 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-09 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MOD | NYSE | 204.57 | 8.20 | 24.00 | — | 3.6x | n/a | 189.06 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-03 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DNTH | NASDAQ | 81.09 | -4.40 | 20.66 | — | 6.6x | n/a | 84.82 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-04 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MAMA | NASDAQ | 11.88 | 3.30 | -18.42 | — | 9.3x | n/a | 11.50 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | Y | Q3 FY2027 results (reported 2026-12-08): EPS -$0.02 vs +$0.07 est (miss); revenue $53.9M, +14% y/y, but a -2.58% profit margin |
| WOOF | NASDAQ | 2.37 | -4.05 | -17.72 | — | 7.5x | n/a | 2.47 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | Y | Q3 2026 results (reported 2026-12-08): net sales $1.5B, -0.3%, comps +0.2%, net loss $1.0M vs +$9.3M a year ago; FY26 net-sales outlook cut to -0.5% to +0.3% and adjusted EBITDA trimmed to $415-419M |
| PLAB | NASDAQ | 25.3 | 1.04 | -14.52 | — | 3.6x | n/a | 25.04 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-09 (0d ago) | PRE_GAP | Y | Q4 FY2026 results (reported 2026-12-09): revenue $220.3M, +2.1% y/y, GAAP diluted EPS $0.33 vs $0.47 consensus; gross margin contracted and expansion capex rose |
| AVAV | NASDAQ | 104.64 | 5.07 | 14.20 | — | 3.6x | n/a | 99.59 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | Y | Q2 FY2027 results (reported 2026-12-08): record revenue $549.5M, +16% y/y, bookings $1.2B (book-to-bill 2.2), funded backlog $2.0B, +80% y/y; net income $12.8M or $0.25 diluted EPS vs $0.46 consensus |
| ASPN | NYSE | 4.95 | -3.13 | -13.13 | — | 3.0x | n/a | 5.11 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-05 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLOO | NASDAQ | 2.46 | -4.28 | 12.73 | — | 2.8x | n/a | 2.57 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | Y | Q3 FY2026 results (reported 2026-12-08): revenue $60.7M beat, diluted EPS -$0.14, operating loss $10.6M |
| NAVN | NASDAQ | 28.75 | -1.57 | 12.52 | — | 5.0x | n/a | 29.21 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | Y | Q3 FY2027 results (reported 2026-12-08): revenue $273M, +40% y/y, on the 8-K filed the same day |
| CHWY | NYSE | 20.57 | 0.83 | 10.70 | — | 5.0x | n/a | 20.40 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-09 (0d ago) | PRE_GAP | Y | Q3 FY2026 results (reported 2026-12-09): net sales $3.38B, +8.3% y/y, gross margin 30.1%, diluted EPS $0.19, adjusted EBITDA $229.8M (+$48.9M y/y) - sales growth and EBITDA margin above the high end of guidance |
| NRIX | NASDAQ | 14.26 | -4.62 | 9.57 | — | 3.4x | n/a | 14.95 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-12 (58d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGXI | NASDAQ | 75 | -42.31 | -9.33 | — | 0.2x | n/a | 130.00 | yahoo_chart_daily | 2026-12-07 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ATEN | NYSE | 40.22 | 9.71 | -8.50 | — | 2.5x | n/a | 36.66 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-05 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LULU | NASDAQ | 96.12 | -0.79 | -7.41 | — | 3.2x | n/a | 96.89 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | Y | Q3 FY2026 results (reported 2026-12-08): net revenue -9% to $2.3B, comparable sales -13%, diluted EPS $1.74 (incl. $0.56 of tariff refunds); announces a plan to exit the footwear category and updates the FY26 outlook on softer Cyber Five sales |
| ASST | NASDAQ | 9.78 | -5.05 | 6.34 | — | 0.9x | n/a | 10.30 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-06 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORA | NYSE | 90.61 | 0.08 | -6.17 | — | 3.5x | n/a | 90.54 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-04 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SAIL | NASDAQ | 26.19 | 11.12 | -6.01 | — | 1.4x | n/a | 23.57 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-08 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.08 |
| ANNX | NASDAQ | 2.36 | -30.59 | 5.93 | — | 1.2x | n/a | 3.40 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-09 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 376 | 3.78 | -5.32 | — | 1.2x | n/a | 362.30 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-05 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GME | NYSE | 25.41 | -1.13 | -5.01 | — | 3.6x | n/a | 25.70 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-08 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.20 |
| AVEX | NYSE | 16.5 | 8.55 | -4.88 | — | 0.7x | n/a | 15.20 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-11 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNPS | NASDAQ | 419.81 | 4.98 | 4.24 | — | 1.6x | n/a | 399.90 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-08 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-08 (Nasdaq earnings calendar; no headline lookup), consensus EPS $3.09 |
| BHVN | NYSE | 14.31 | -6.59 | 4.00 | — | 1.0x | n/a | 15.32 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-29 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LYFT | NASDAQ | 15.41 | -6.89 | -3.83 | — | 1.5x | n/a | 16.55 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-05 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAON | NASDAQ | 86.49 | 6.11 | 3.77 | — | 1.2x | n/a | 81.51 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-09 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 20.81 | 4.15 | 3.56 | — | 0.7x | n/a | 19.98 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-18 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OPRA | NASDAQ | 13.78 | 3.92 | -2.90 | — | 1.2x | n/a | 13.26 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-17 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | 257.23 | 4.79 | -2.89 | — | 0.7x | n/a | 245.47 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-23 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FSLY | NASDAQ | 20.67 | 9.31 | -2.85 | — | 0.6x | n/a | 18.91 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-04 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSFT | NASDAQ | 476.88 | 3.99 | -2.66 | — | 1.6x | n/a | 458.57 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-28 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| S | NYSE | 33.68 | 4.53 | -2.61 | — | 0.6x | n/a | 32.22 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-12-03 (6d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-03 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.11) |
| TENB | NASDAQ | 57.54 | 6.16 | -2.57 | — | 0.6x | n/a | 54.20 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-28 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZS | NASDAQ | 287.36 | 4.93 | -2.56 | — | 0.6x | n/a | 273.85 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-23 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NLST | NASDAQ | 5.12 | 5.03 | -2.54 | — | 0.3x | n/a | 4.88 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-10 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 112.43 | 3.91 | -2.53 | — | 0.5x | n/a | 108.20 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-18 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RPD | NASDAQ | 19.35 | 10.70 | -2.53 | — | 0.6x | n/a | 17.48 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-04 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OC | NYSE | 131.22 | 9.52 | 2.50 | — | 1.1x | n/a | 119.81 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-04 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 119.79 | 8.44 | -2.50 | — | 0.5x | n/a | 110.47 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-30 (9d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FTNT | NASDAQ | 184.555 | 9.60 | -2.47 | — | 0.6x | n/a | 168.39 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-28 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 471.11 | 3.51 | -2.44 | — | 0.6x | n/a | 455.14 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-18 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FROG | NASDAQ | 119.79 | 7.62 | -2.42 | — | 0.6x | n/a | 111.31 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-05 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCN | NYSE | 78.89 | 3.86 | -2.41 | — | 0.4x | n/a | 75.96 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-03 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OBX | NASDAQ | 17.79 | -3.18 | 2.36 | — | 0.7x | n/a | 18.38 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-12 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SLM | NASDAQ | 16.02 | 3.62 | 2.31 | — | 1.0x | n/a | 15.46 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-22 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENTG | NASDAQ | 147.31 | -3.55 | -2.24 | — | 0.4x | n/a | 152.73 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-29 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 230.5 | -3.54 | -2.24 | — | 0.4x | n/a | 238.95 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-11-04 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 179.89 | 0.12 | 2.19 | — | 0.8x | n/a | 179.67 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-28 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 89.6 | -1.35 | -2.11 | — | 0.3x | n/a | 90.83 | yahoo_chart_daily | 2026-12-07 | US-listed | 2026-10-29 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEDG | NASDAQ | -5.71 | -1.98 | — | 1.5x | n/a | 21.38 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ACCV | NASDAQ | 4.44 | 1.98 | — | 0.6x | n/a | 10.14 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RSI | NYSE | -3.96 | -1.98 | — | 1.4x | n/a | 13.14 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CDNS | NASDAQ | 5.81 | 1.95 | — | 2.3x | n/a | 290.14 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | -5.67 | -1.82 | — | 0.7x | n/a | 45.89 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PHM | NYSE | -3.97 | 1.77 | — | 2.7x | n/a | 128.21 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DDOG | NASDAQ | 8.15 | -1.76 | — | 2.2x | n/a | 174.64 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| REGN | NASDAQ | 2.44 | -1.73 | — | 1.5x | n/a | 1035.23 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GENB | NASDAQ | -3.71 | -1.72 | — | 0.8x | n/a | 12.68 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UBER | NYSE | -2.32 | -1.72 | — | 1.7x | n/a | 63.86 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IP | NYSE | -4.06 | -1.66 | — | 1.3x | n/a | 32.05 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| OKTA | NASDAQ | 7.06 | -1.61 | — | 1.5x | n/a | 208.74 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | -4.04 | -1.60 | — | 0.6x | n/a | 7.18 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NVDA | NASDAQ | -0.77 | 1.59 | — | 0.1x | n/a | 130.87 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMPL | NASDAQ | 4.47 | -1.57 | — | 1.9x | n/a | 19.45 | yahoo_chart_daily | 2026-12-07 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MRO | uk | LSE | 658.6 | +22.55 | GBX | 12.2x | n/a | 537.40 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-07-31 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| NEX | france | EURONEXT | 96.2 | -22.54 | EUR | 10.0x | n/a | 124.20 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-07-29 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 32.4 | -13.83 | EUR | 10.4x | n/a | 37.60 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| TUI1 | germany | XETR | 7.578 | +11.31 | EUR | 8.1x | n/a | 6.81 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-12-09 (0d ago) | Y | FY26 full-year results to 30 September 2026 (reported 2026-12-09): group underlying EBIT EUR 1,280m at constant currency, towards the upper end of the EUR 1.2-1.3bn adjusted guidance; dividend proposed EUR 0.18, +80%; FY27 set for further growth |
| SENSO | finland | OMXHEX | 24.22 | -7.98 | EUR | 2.3x | n/a | 26.32 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-09-03 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| IHP | uk | LSE | 393.5 | +7.51 | GBX | 5.4x | n/a | 366.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-12-09 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| SAX | germany | XETR | 44 | +7.21 | EUR | 4.1x | n/a | 41.04 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-12 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATRLJ_B | sweden | OMXSTO | 25.5 | +6.47 | SEK | 6.4x | n/a | 23.95 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-10-09 (61d ago) | N | Company announcement 9 Dec 2026: continues the strategic review of its property portfolio and pivots the residential development business toward selling building rights (Nobelberget, Sickla, more than 40,000 sq m GFA) once the detailed development plan is complete |
| KMAR | norway | OSL | 63.64 | +6.07 | NOK | 3.8x | n/a | 60.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-10-30 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| NANO | france | EURONEXT | 28.42 | -5.64 | EUR | 1.7x | n/a | 30.12 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | US line (NASDAQ:NA) | 2026-09-24 (76d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 118 | -5.60 | PLN | 2.0x | n/a | 125.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-27 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| PKN | poland | GPW | 118.38 | -5.07 | PLN | 2.8x | n/a | 124.70 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-05 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| LMGAB | sweden | OMXSTO | 58.4 | +5.04 | SEK | 1.8x | n/a | 55.60 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-10-30 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| TANGEN_B | sweden | OMXSTO | 91.4 | -4.79 | SEK | 3.0x | n/a | 96.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-10-29 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| PDX | sweden | OMXSTO | 136.3 | -4.75 | SEK | 2.7x | n/a | 143.10 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-10-29 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| NCOD | norway | OSL | 20.6 | -4.63 | NOK | 1.7x | n/a | 21.60 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2025-02-13 (664d ago) | — | no catalyst lookup (outside the per-run budget) |
| ABVX | france | EURONEXT | 65.75 | -4.50 | EUR | 1.3x | n/a | 68.85 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-09-21 (79d ago) | N | Continued fallout from the short-seller report of 20 Nov 2026 on obefazimod: the shares eased toward their EUR 63 support level intraday on 9 Dec 2026; the company stands by its Phase 3 ABTECT data and still plans an FDA filing by end-2026 |
| WEIR | uk | LSE | 2387.84 | +4.36 | GBX | 2.4x | n/a | 2288.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | US line (OTC:WEIGF) | 2026-07-29 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| R3NK | germany | XETR | 36.845 | +4.35 | EUR | 1.9x | n/a | 35.31 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-05 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| GSF | norway | OSL | 22.8 | +4.11 | NOK | 2.7x | n/a | 21.90 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-08-27 (104d ago) | — | no catalyst lookup (outside the per-run budget) |
| JET2 | uk | LSE | 1332 | +4.06 | GBX | 2.4x | n/a | 1280.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | US line (OTC:DRTGF) | 2026-11-18 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| SNT | poland | GPW | 305.4 | -3.66 | PLN | 2.5x | n/a | 317.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-18 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| HLUN_A | denmark | OMXCOP | 72.3 | +3.58 | DKK | 1.2x | n/a | 69.80 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 7.57 | -3.57 | EUR | 0.6x | n/a | 7.85 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-05 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| CPS | poland | GPW | 12.085 | -3.40 | PLN | 2.7x | n/a | 12.51 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-18 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 14.3 | -3.38 | NOK | 1.6x | n/a | 14.80 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-26 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASM | netherlands | EURONEXT | 608 | -2.91 | EUR | 0.8x | n/a | 626.20 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | US line (OTC:ASMXF) | 2026-10-27 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| MEDCL | france | EURONEXT | 27.9 | -2.86 | EUR | 1.7x | n/a | 28.72 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-06-16 (176d ago) | — | pending catalyst lookup |
| CAF | spain | BME | 69.7 | +2.80 | EUR | 2.4x | n/a | 67.80 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-07-30 (132d ago) | — | no catalyst lookup (outside the per-run budget) |
| COLUM | denmark | OMXCOP | 8.48 | -2.75 | DKK | 2.3x | n/a | 8.72 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | live | none | 2026-11-05 (34d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MP1 | ASX | 13.63 | +12.74 | AUD | 2.6x | n/a | 12.09 | yahoo_chart_daily | 2026-12-07 | 2026-12-09 | settled | none | 2026-08-19 (112d ago) | N | Confirmed cyberattack on its Latitude.sh platform (20 servers accessed, five compromised, back-office customer database reached); the company says no material financial or operational impact is expected, and the shares rebounded from Tuesday's 14% plunge |
| NST | ASX | 23.8 | -9.16 | AUD | 3.1x | n/a | 26.20 | yahoo_chart_daily | 2026-12-07 | 2026-12-09 | settled | none | 2026-08-19 (112d ago) | N | Gold Fields abandoned its US$39.3bn takeover bid; the shares fell about 10% on 9 Dec 2026 |
| NXT | ASX | 10.37 | +8.70 | AUD | 3.2x | n/a | 9.54 | yahoo_chart_daily | 2026-12-07 | 2026-12-09 | settled | none | 2026-08-27 (104d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELV | ASX | 2.73 | -7.14 | AUD | 1.7x | n/a | 2.94 | yahoo_chart_daily | 2026-12-07 | 2026-12-09 | settled | none | 2026-08-27 (104d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VICO | indonesia | IDX | 161 | +25.78 | IDR | 10.9x | n/a | 128.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MMIX | indonesia | IDX | 260 | +25.00 | IDR | 4.2x | n/a | 208.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NIITMTS | india | BSE | 210.3 | +20.00 | INR | 6.8x | n/a | 175.25 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-10-29 (41d ago) | N | Proposed first-ever share buyback to be considered at a board meeting; the stock locked at its 20% upper circuit at Rs 209.89 on 9 Dec 2026; revenue visibility said to have risen to $510M on new contracts and the Bluewater Learning acquisition |
| ORCHASP | india | NSE | 1.8 | +20.00 | INR | 3.3x | n/a | 1.50 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688698 | china | SSE | 43.92 | +20.00 | CNY | 2.7x | n/a | 36.60 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-10-30 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300215 | china | SZSE | 6 | +20.00 | CNY | 6.2x | n/a | 5.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2021-08-27 (1930d ago) | — | no catalyst lookup (outside the per-run budget) |
| EMAMIREAL | india | NSE | 79.09 | +20.00 | INR | 10.0x | n/a | 65.91 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301252 | china | SZSE | 52.63 | +20.00 | CNY | 2.7x | n/a | 43.86 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-10-28 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| BEKS | indonesia | IDX | 31 | +14.81 | IDR | 7.6x | n/a | 27.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 5 | -13.94 | SGD | 2.7x | n/a | 5.81 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-08-12 (119d ago) | — | no catalyst lookup (outside the per-run budget) |
| STI | thailand | SET | 1.08 | -12.20 | THB | 4.3x | n/a | 1.23 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BE8 | thailand | SET | 4.1 | +12.02 | THB | 4.1x | n/a | 3.66 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-05-08 (215d ago) | — | no catalyst lookup (outside the per-run budget) |
| RBF | thailand | SET | 5.2 | +8.33 | THB | 3.7x | n/a | 4.80 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-06 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4323 | ksa | TADAWUL | 30 | +6.08 | SAR | 3.9x | n/a | 28.28 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 8280 | ksa | TADAWUL | 14.84 | +5.85 | SAR | 3.4x | n/a | 14.02 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HLG | newzealand | NZX | 13.2 | +5.52 | NZD | 3.1x | n/a | 12.51 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-03-27 (257d ago) | — | no catalyst lookup (outside the per-run budget) |
| EB5 | singapore | SGX | 2.59 | +4.86 | SGD | 1.6x | n/a | 2.47 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-08-13 (118d ago) | — | no catalyst lookup (outside the per-run budget) |
| CNU | newzealand | NZX | 8.61 | +4.11 | NZD | 4.1x | n/a | 8.27 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-08-24 (107d ago) | N | Market update on the Commerce Commission's cost-of-capital methodology review (decision from November 2026, recap published 8 Dec 2026): the vanilla WACC stays at 7.68% through 2028, with the next price-quality period from 1 Jan 2029 |
| 4144 | ksa | TADAWUL | 80.75 | +3.99 | SAR | 0.9x | n/a | 77.65 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| VGL | newzealand | NZX | 2.53 | -3.80 | NZD | 2.1x | n/a | 2.63 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-08-02 (129d ago) | — | no catalyst lookup (outside the per-run budget) |
| P52 | singapore | SGX | 1.55 | -3.13 | SGD | 1.4x | n/a | 1.60 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-08-13 (118d ago) | N | no fresh catalyst found |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 5 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 2 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 1 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 132 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=119 mismatch=1 unverified=1 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 89, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.91pp (expected on a live market)
- cross_check mismatches: [{"region": "germany", "symbol": "SHA.DE", "tv": 5.378, "yahoo": 3.74, "delta": 1.638, "ref_delta_pct": -1.181, "tv_implied_ref": 5.02, "yahoo_ref": 5.08, "yahoo_date": "2026-12-09", "yahoo_ref_date": "2026-12-08", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=5 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['uk:less=0', 'germany:less=1', 'france:egreater=0', 'netherlands:egreater=0', 'netherlands:less=2', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=1', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=2', 'spain:less=0', 'norway:egreater=3', 'norway:less=2', 'denmark:egreater=1', 'denmark:less=2', 'finland:egreater=0', 'finland:less=2', 'poland:egreater=1', 'austria:egreater=0', 'austria:less=1', 'greece:egreater=0', 'greece:less=0', 'singapore:egreater=1', 'singapore:less=3', 'newzealand:less=1']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=19 deduped_against_pass_a_b=8 published=11 (up=9 down=10)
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
- bod_no_extended_hours: 169 (deferred to the next scan; not in the headline table)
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
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=154) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 9, calendar 4, asx 0, screener 91. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 19 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 112d | 0 | 0 |
| china | 3 | 0 | 42d | 0 | 0 |
| denmark | 2 | 1 | 34d | 0 | 0 |
| finland | 2 | 0 | 97d | 0 | 0 |
| france | 4 | 0 | 133d | 0 | 0 |
| germany | 4 | 1 | 27d | 1 | 2 |
| india | 3 | 2 | 41d | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| ksa | 3 | 3 | n/a | 0 | 0 |
| netherlands | 1 | 0 | 43d | 0 | 0 |
| newzealand | 3 | 0 | 129d | 0 | 0 |
| norway | 4 | 0 | 104d | 0 | 1 |
| poland | 4 | 0 | 21d | 0 | 3 |
| singapore | 3 | 0 | 118d | 0 | 0 |
| spain | 1 | 0 | 132d | 0 | 0 |
| sweden | 4 | 0 | 41d | 0 | 0 |
| thailand | 3 | 1 | 215d | 0 | 0 |
| uk | 4 | 0 | 131d | 1 | 2 |
| us | 49 | 1 | 30d | 12 | 25 |
- earnings_tiers: fresh=2 near=9 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 25 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'uk': 4, 'france': 4, 'germany': 4, 'finland': 2, 'sweden': 4, 'norway': 4, 'poland': 4, 'denmark': 2, 'netherlands': 1, 'spain': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'india': 3, 'china': 3, 'singapore': 3, 'thailand': 3, 'ksa': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — SMDS.L: the reference close could not be resolved (429 or a bad body)

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-09 candidates=511 amc_reactions=0 pre_gaps=49 eu_reactions=26 asx_reactions=4 apac_reactions=21 catalyst_lookups=16 bod=169 pass_b2_candidates=19 pass_b2_dedup=8 pass_b2_published=11 earnings_calendar_rows=154 earnings_tiers_fresh=2 earnings_tiers_near=9 earnings_field_stale_rows=0 earnings_dates_catalog=9 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=1 degraded_sources=1`
