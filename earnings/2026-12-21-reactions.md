# Earnings reaction scanner — 2026-12-21

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-21 08:13:19 Mon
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

- 0 AMC reactions, 49 pre-market gaps, 107 without extended-hours data; 29 EU/UK and 4 ASX movers, 18 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 15 names (12 up, 3 down); 6 were already a Pass A/B row and are recorded as dedupes, and 9 reached a table.
- Biggest US extended-hours move: ZJYL PRE_GAP (33.50%).
- Biggest EU/UK move: BONEX (-13.74%, sweden).
- Biggest ASX move: EOS (+20.39%).
- Biggest APAC/Gulf move: BOLT (+24.81%, indonesia).
- 0 of the 29 EU/UK rows are SETTLED and 29 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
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
  (the `US tradeable` column carries the ticker); 32 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  CARS — +30.71%, 1.71% mean absolute daily move over the last 20 completed sessions, 17.9x that average, reference close 12.68 dated 2026-12-17, US access: US-listed, the move now (+30.71%) is larger than the move it follows (+1.18%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  KWS — -11.55%, 0.83% mean absolute daily move over the last 20 completed sessions, 13.9x that average, reference close 60.60 dated 2026-12-18, US access: none, the move now (-11.55%) is larger than the move it follows (-1.14%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  PME — +13.00%, 2.67% mean absolute daily move over the last 20 completed sessions, 4.9x that average, reference close 249.26 dated 2026-12-17, US access: none, the move now (+13.00%) is larger than the move it follows (+11.33%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ZJYL | NASDAQ | 5.85 | 39.95 | -33.50 | — | 4.5x | n/a | 4.18 | yahoo_chart_daily | 2026-12-17 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CARS | NYSE | 12.83 | 1.18 | 30.71 | — | 17.9x | n/a | 12.68 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-05 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VKTX | NASDAQ | 38.78 | -2.66 | -17.64 | — | 3.6x | n/a | 39.84 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KNOP | NYSE | 10 | -0.70 | 16.50 | — | 4.6x | n/a | 10.07 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-12-03 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 9.51 | 8.31 | 16.07 | — | 2.8x | n/a | 8.78 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-12 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRXA | NASDAQ | 2.84 | -1.05 | 12.68 | — | 1.7x | n/a | 2.87 | yahoo_chart_daily | 2026-12-17 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MLYS | NASDAQ | 12.64 | -5.88 | 9.18 | — | 2.8x | n/a | 13.43 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TWST | NASDAQ | 130.38 | 6.61 | 9.16 | — | 2.2x | n/a | 122.30 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-12 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LIS | NASDAQ | 13.98 | 54.82 | 8.48 | — | 0.2x | n/a | 9.03 | yahoo_chart_daily | 2026-12-17 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCAT | NASDAQ | 2.51 | 11.06 | 8.35 | — | 1.1x | n/a | 2.26 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-16 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DNA | NYSE | 7.27 | 4.01 | 7.98 | — | 1.9x | n/a | 6.99 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-05 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONDS | NASDAQ | 4.68 | 10.90 | 7.31 | — | 1.7x | n/a | 4.22 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-12 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 13.49 | 5.97 | 7.26 | — | 1.0x | n/a | 12.73 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-16 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADAM | NASDAQ | 4.62 | -6.10 | -5.49 | — | 2.2x | n/a | 4.91 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | 5.91 | 5.91 | 5.25 | — | 1.3x | n/a | 5.58 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COCO | NASDAQ | 62.98 | 5.97 | -4.73 | — | 1.6x | n/a | 59.43 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-22 (60d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| U | NYSE | 49.94 | 5.43 | 4.37 | — | 1.5x | n/a | 47.37 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-05 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IMC | AMEX | 11.02 | 16.99 | 3.90 | — | 0.8x | n/a | 9.42 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-24 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 120.46 | 0.37 | 3.60 | — | 0.9x | n/a | 120.01 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-12-14 (7d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SUN | AMEX | 63.66 | -3.38 | 3.60 | — | 2.4x | n/a | 65.89 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-03 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SDGR | NASDAQ | 24.43 | -5.31 | 3.56 | — | 1.0x | n/a | 25.80 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOG | NASDAQ | 278.61 | 1.21 | 3.51 | — | 1.6x | n/a | 275.29 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOGL | NASDAQ | 282.49 | 0.92 | 3.51 | — | 1.6x | n/a | 279.92 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IOND | NASDAQ | 58.99 | 5.10 | 3.41 | — | 0.8x | n/a | 56.13 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GENB | NASDAQ | 12.41 | -8.28 | 3.30 | — | 0.6x | n/a | 13.53 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-12 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NSIT | NASDAQ | 173.86 | 4.60 | 3.24 | — | 0.9x | n/a | 166.21 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-05 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RDWR | NASDAQ | 47.5 | 6.03 | 3.09 | — | 0.9x | n/a | 44.80 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GOOGN | NASDAQ | 41.9 | 0.96 | 3.05 | — | 2.0x | n/a | 41.50 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OKTA | NASDAQ | 223.88 | 5.22 | 3.04 | — | 0.7x | n/a | 212.77 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-12-01 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WGS | NASDAQ | 56.31 | 7.26 | 3.00 | — | 0.6x | n/a | 52.50 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-09 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 131.25 | 9.67 | 2.80 | — | 0.4x | n/a | 119.68 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-30 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RPD | NASDAQ | 20.34 | 7.39 | 2.69 | — | 0.6x | n/a | 18.94 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QLYS | NASDAQ | 240.47 | 6.50 | 2.61 | — | 0.7x | n/a | 225.80 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-09 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| S | NYSE | 34.01 | 6.08 | 2.52 | — | 0.7x | n/a | 32.06 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-12-03 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADRX | NASDAQ | 15.96 | -9.93 | 2.51 | — | 0.4x | n/a | 17.72 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-12 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CNXC | NASDAQ | 29.16 | 6.77 | -2.47 | — | 0.7x | n/a | 27.31 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-09-29 (83d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OKLO | NYSE | 21.89 | 8.26 | 2.47 | — | 0.5x | n/a | 20.22 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-06 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NOW | NYSE | 79.49 | 0.44 | 2.39 | — | 1.1x | n/a | 79.14 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SLS | NASDAQ | 10.81 | -5.67 | 2.37 | — | 0.4x | n/a | 11.46 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-12 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 5.04 | 7.23 | -2.35 | — | 0.4x | n/a | 4.70 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-09 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TENB | NASDAQ | 57.18 | 7.83 | 2.31 | — | 0.7x | n/a | 53.03 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-10-28 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | 255.14 | 5.82 | 2.30 | — | 0.6x | n/a | 241.10 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-23 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 155.07 | 12.78 | -2.24 | — | 0.4x | n/a | 137.50 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-10 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCUS | NYSE | 16.05 | -6.58 | 2.18 | — | 0.6x | n/a | 17.18 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 55.51 | 7.56 | 2.14 | — | 0.3x | n/a | 51.61 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-10 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SAIL | NASDAQ | 27.39 | 6.66 | 2.12 | — | 0.4x | n/a | 25.68 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-12-08 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LEU | NYSE | 79.69 | 7.53 | 2.05 | — | 0.5x | n/a | 74.11 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIR | NASDAQ | 9.33 | -5.47 | 2.04 | — | 0.8x | n/a | 9.87 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-04 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FIVN | NASDAQ | 26.45 | 4.55 | 2.00 | — | 0.7x | n/a | 25.30 | yahoo_chart_daily | 2026-12-17 | US-listed | 2026-11-05 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GOOGM | NASDAQ | 0.81 | 1.96 | — | 0.5x | n/a | 42.08 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 4.61 | 1.95 | — | 1.4x | n/a | 465.99 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| META | NASDAQ | 1.23 | 1.92 | — | 0.5x | n/a | 703.80 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 5.96 | 1.87 | — | 0.9x | n/a | 11.58 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FTNT | NASDAQ | 5.76 | 1.87 | — | 1.5x | n/a | 179.48 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BBWI | NYSE | 4.52 | 1.86 | — | 1.7x | n/a | 14.37 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ATEN | NYSE | 9.08 | 1.79 | — | 2.6x | n/a | 40.51 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LIFE | NASDAQ | 6.80 | 1.75 | — | 2.0x | n/a | 42.19 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | 4.60 | 1.75 | — | 1.5x | n/a | 376.03 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BNY | NYSE | 0.93 | 1.70 | — | 0.5x | n/a | 139.32 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| YOU | NYSE | 5.07 | 1.69 | — | 1.7x | n/a | 52.22 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TTE | NYSE | 0.88 | 1.69 | — | 0.7x | n/a | 80.87 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 5.75 | 1.68 | — | 1.6x | n/a | 33.20 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| HAWK | NYSE | 6.03 | 1.67 | — | 1.9x | n/a | 19.25 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NTLA | NASDAQ | -3.19 | 1.65 | — | 0.9x | n/a | 10.02 | yahoo_chart_daily | 2026-12-17 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BONEX | sweden | OMXSTO | 280 | -13.74 | SEK | 7.4x | n/a | 324.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-10-22 (60d ago) | N | FDA notification - the CERAMENT V De Novo request cannot be positively concluded and needs supplemental data (2026-12-20); the company withdrew information it published on 2026-12-21 |
| ENO | spain | BME | 28.6 | -13.07 | EUR | 11.4x | n/a | 32.90 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-07-27 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| SER | uk | LSE | 186.536 | -12.67 | GBX | 6.5x | n/a | 213.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-08-06 (137d ago) | — | no catalyst lookup (outside the per-run budget) |
| KWS | germany | XETR | 53.6 | -11.55 | EUR | 13.9x | 0.5x revenue | 60.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-11 (40d ago) | Y | cuts its 2026/27 organic sales growth forecast from 3-5 to 2-4 (percent) after Russia suspended sugarbeet seed import quotas, with a low double-digit million EUR Ebitda hit (ad-hoc, 2026-12-21) |
| SZG | germany | XETR | 49.68 | +9.72 | EUR | 3.8x | n/a | 45.28 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-12 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| HNSA | sweden | OMXSTO | 29.68 | -9.68 | SEK | 2.3x | n/a | 32.86 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-11 (40d ago) | N | FDA Complete Response Letter for the imlifidase BLA (2026-12-18); SEB and Wedbush cut target prices on 2026-12-21 |
| LOG | spain | BME | 36 | -9.46 | EUR | 7.9x | n/a | 39.76 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-04-30 (235d ago) | — | no catalyst lookup (outside the per-run budget) |
| SSIC | uk | LSE | 72 | +7.46 | GBX | 4.0x | n/a | 67.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| MVC | spain | BME | 10.04 | -7.38 | EUR | 7.9x | n/a | 10.84 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-07-22 (152d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENG | spain | BME | 17.62 | -7.21 | EUR | 9.5x | n/a | 18.99 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-10-19 (63d ago) | — | pending catalyst lookup |
| MTX | germany | XETR | 322.6 | +6.79 | EUR | 3.2x | n/a | 302.10 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2023-07-26 (1244d ago) | N | MTU confirms bid interest in Melrose Industries; Advent and Bain propose up to 705.4p a share, about GBP 8.8bn (2026-12-18) |
| OPTIMA | greece | ATHEX | 14.4 | -6.49 | EUR | 2.5x | n/a | 15.40 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-11 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| DTG | germany | XETR | 46.78 | +6.22 | EUR | 3.5x | n/a | 44.04 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-06 (45d ago) | — | no catalyst lookup (outside the per-run budget) |
| BGEO | uk | LSE | 13540 | +6.20 | GBX | 3.4x | n/a | 12750.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-04 (47d ago) | N | Lion Finance Group agrees to acquire up to 90% of Latvia's Citadele Bank for about EUR 580m (2026-12-21) |
| BICO | sweden | OMXSTO | 19.56 | +6.19 | SEK | 4.4x | n/a | 18.42 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | US line (OTC:CLLKF) | 2026-11-11 (40d ago) | N | no fresh catalyst found - no company release in the window; nearest item is the BICO AI Labs inauguration in Freiburg (2026-12-18) |
| MLG | poland | GPW | 88 | +6.02 | PLN | 4.4x | n/a | 83.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-13 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| ALLEI | sweden | OMXSTO | 96.45 | +5.99 | SEK | 5.2x | n/a | 91.00 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-10-25 (57d ago) | N | DNB Carnegie upgrades Alleima to Buy from Hold, target price reiterated at SEK 110 (2026-12-21) |
| XPLRA | norway | OSL | 27.45 | -5.67 | NOK | 2.3x | n/a | 29.10 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-12 (39d ago) | N | no fresh catalyst found - no company release in the window; nearest item is the CEO's subscription-target interview (2026-12-18) |
| AKTR | greece | ATHEX | 7.44 | +5.53 | EUR | 2.5x | n/a | 7.05 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| FRVIA | france | EURONEXT | 8.34 | +5.44 | EUR | 2.4x | n/a | 7.91 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-07-31 (143d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 17.85 | +5.31 | NOK | 2.0x | n/a | 16.95 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-26 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| VOE | austria | VIE | 34.3 | +4.96 | EUR | 3.3x | n/a | 32.68 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-11 (40d ago) | N | Herbert Ortner nominated supervisory board chairman to succeed Wolfgang Eder; ad-hoc dated 2026-12-16, picked up in the press on 2026-12-18 |
| MBK | poland | GPW | 1459.5 | +4.66 | PLN | 2.5x | n/a | 1394.50 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-10-27 (55d ago) | N | no fresh catalyst found - Polish banks led WIG 20 higher on Monday (WIG 20 +0.56%); no fresh mBank release in the window |
| OPM | france | EURONEXT | 9.995 | +4.39 | EUR | 3.5x | n/a | 9.57 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-07-22 (152d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENRGY | belgium | EURONEXT | 23 | -4.37 | EUR | 1.5x | n/a | 24.05 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-09-03 (109d ago) | — | no catalyst lookup (outside the per-run budget) |
| PRX | netherlands | EURONEXT | 34.04 | +4.31 | EUR | 2.6x | n/a | 32.63 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-25 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| FCT | italy | MIL | 14.365 | +4.28 | EUR | 2.0x | n/a | 13.78 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-07-29 (145d ago) | — | no catalyst lookup (outside the per-run budget) |
| LDO | italy | MIL | 59.29 | +4.13 | EUR | 2.9x | n/a | 56.94 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2025-07-30 (509d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 114.1 | +4.11 | PLN | 1.3x | n/a | 109.60 | yahoo_chart_daily | 2026-12-18 | 2026-12-21 | live | none | 2026-11-27 (24d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EOS | ASX | 7.97 | +20.39 | AUD | 4.1x | n/a | 6.62 | yahoo_chart_daily | 2026-12-17 | 2026-12-21 | settled | none | 2026-08-24 (119d ago) | — | no catalyst lookup (outside the per-run budget) |
| PME | ASX | 281.67 | +13.00 | AUD | 4.9x | n/a | 249.26 | yahoo_chart_daily | 2026-12-17 | 2026-12-21 | settled | none | 2026-08-17 (126d ago) | N | Visage Imaging signs seven-year A$288m contract with US health provider Advocate Health (2026-12-20); co-founders sold about A$338m of stock after the close |
| DRO | ASX | 1.545 | +9.96 | AUD | 2.1x | n/a | 1.41 | yahoo_chart_daily | 2026-12-17 | 2026-12-21 | settled | none | 2026-08-25 (118d ago) | N | launches the RfUpdate counter-drone kit; repeat orders build and a delivery to US Air Forces Central completes (2026-12-20) |
| SRL | ASX | 16.23 | -9.83 | AUD | 1.3x | n/a | 18.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-21 | settled | none | 2026-09-07 (105d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BOLT | indonesia | IDX | 830 | +24.81 | IDR | 7.6x | n/a | 665.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300465 | china | SZSE | 11.8 | +20.04 | CNY | 5.0x | n/a | 9.83 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300921 | china | SZSE | 16.06 | +20.03 | CNY | 3.9x | n/a | 13.38 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688225 | china | SSE | 17.86 | +20.03 | CNY | 4.2x | n/a | 14.88 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2024-10-31 (781d ago) | — | no catalyst lookup (outside the per-run budget) |
| DEEP | india | BSE | 43.92 | +20.00 | INR | 6.3x | n/a | 36.60 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | US line (OTC:DYLLF) | — | — | no catalyst lookup (outside the per-run budget) |
| CBPE | indonesia | IDX | 398 | +19.88 | IDR | 5.8x | n/a | 332.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SA | thailand | SET | 5.7 | -7.77 | THB | 5.9x | n/a | 6.18 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2022-11-08 (1504d ago) | — | no catalyst lookup (outside the per-run budget) |
| BBIK | thailand | SET | 20.5 | +6.77 | THB | 2.8x | n/a | 19.20 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-11-12 (39d ago) | N | no fresh catalyst found - no SET disclosure or company news in the window |
| PRAKIT | thailand | SET | 10 | -6.54 | THB | 3.3x | n/a | 10.70 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 558 | singapore | SGX | 1.71 | +4.91 | SGD | 1.8x | n/a | 1.63 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-11-11 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| G92 | singapore | SGX | 1.11 | +4.72 | SGD | 2.6x | n/a | 1.06 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-11-12 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| U10 | singapore | SGX | 2.82 | +4.44 | SGD | 2.4x | n/a | 2.70 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-08-07 (136d ago) | — | no catalyst lookup (outside the per-run budget) |
| 3007 | ksa | TADAWUL | 2.5 | +4.17 | SAR | 2.5x | n/a | 2.40 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4325 | ksa | TADAWUL | 15.27 | -4.08 | SAR | 2.8x | n/a | 15.92 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2026-11-02 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4322 | ksa | TADAWUL | 6.16 | -3.90 | SAR | 1.9x | n/a | 6.41 | yahoo_chart_daily | 2026-12-20 | 2026-12-21 | settled | none | 2026-11-04 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| VSL | newzealand | NZX | 7 | +2.94 | NZD | 2.8x | n/a | 6.80 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-08-24 (119d ago) | N | no fresh catalyst found - no NZX announcement since 2026-11-20; the NZ market hit an all-time high on 2026-12-21 |
| FBU | newzealand | NZX | 3.58 | +2.87 | NZD | 1.8x | n/a | 3.48 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-08-18 (125d ago) | N | Fletcher Building resets the residential division to a lower-capital model (2026-12-18) |
| RYM | newzealand | NZX | 1.615 | +2.54 | NZD | 1.5x | n/a | 1.57 | yahoo_chart_daily | 2026-12-17 | 2026-12-20 | settled | none | 2026-11-24 (27d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 10 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 0 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 130 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=116 mismatch=3 unverified=1 stale_reference=3
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 87, "live": 29} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=6.30pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "0A9M.L", "tv": -4.955, "yahoo": -6.402, "delta": 1.447, "ref_delta_pct": -1.522, "tv_implied_ref": 53.8484, "yahoo_ref": 54.6806, "yahoo_date": "2026-12-16", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}, {"region": "india", "symbol": "PASURA.BO", "tv": 20.979, "yahoo": 19.723, "delta": 1.256, "ref_delta_pct": -1.038, "tv_implied_ref": 2.86, "yahoo_ref": 2.89, "yahoo_date": "2026-12-20", "yahoo_ref_date": "2026-12-17", "verdict": "stale_reference"}, {"region": "india", "symbol": "WTICAB.NS", "tv": 20, "yahoo": -0.568, "delta": 20.568, "ref_delta_pct": -0.568, "tv_implied_ref": 105.0, "yahoo_ref": 105.6, "yahoo_date": "2026-12-17", "yahoo_ref_date": "2026-12-16", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 3 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- cross_region_rows_dropped: ['COCO@indonesia'] (the same name on a US venue and a foreign venue - the US row is kept so the name appears exactly once)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=8 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['germany:less=4', 'france:less=2', 'netherlands:egreater=2', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=1', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=4', 'italy:less=0', 'switzerland:egreater=2', 'switzerland:less=1', 'spain:egreater=2', 'spain:less=4', 'norway:less=2', 'denmark:egreater=2', 'denmark:less=1', 'finland:egreater=1', 'finland:less=0', 'austria:egreater=1', 'austria:less=0', 'greece:egreater=2', 'greece:less=2', 'singapore:less=0', 'newzealand:egreater=3', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=15 deduped_against_pass_a_b=6 published=9 (up=12 down=3)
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
- bod_no_extended_hours: 107 (deferred to the next scan; not in the headline table)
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
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 100. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 1 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 21 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 119d | 0 | 0 |
| austria | 1 | 0 | 40d | 0 | 0 |
| belgium | 1 | 0 | 109d | 0 | 0 |
| china | 3 | 2 | 781d | 0 | 0 |
| france | 2 | 0 | 152d | 0 | 0 |
| germany | 4 | 0 | 45d | 0 | 0 |
| greece | 2 | 1 | 40d | 0 | 0 |
| india | 1 | 1 | n/a | 0 | 0 |
| indonesia | 2 | 2 | n/a | 0 | 0 |
| italy | 2 | 0 | 509d | 0 | 0 |
| ksa | 3 | 1 | 49d | 0 | 0 |
| netherlands | 1 | 0 | 26d | 0 | 1 |
| newzealand | 3 | 0 | 119d | 0 | 1 |
| norway | 2 | 0 | 39d | 0 | 1 |
| poland | 3 | 0 | 38d | 0 | 1 |
| singapore | 3 | 0 | 40d | 0 | 0 |
| spain | 4 | 0 | 152d | 0 | 0 |
| sweden | 4 | 0 | 57d | 0 | 0 |
| thailand | 3 | 1 | 1504d | 0 | 0 |
| uk | 3 | 1 | 137d | 0 | 0 |
| us | 49 | 3 | 46d | 1 | 8 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 22 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'spain': 4, 'uk': 3, 'germany': 4, 'greece': 2, 'poland': 3, 'norway': 2, 'france': 2, 'austria': 1, 'belgium': 1, 'netherlands': 1, 'italy': 2} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'india': 3, 'china': 3, 'thailand': 3, 'singapore': 3, 'ksa': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — QQ..L: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (QQ..L) - a PERMANENT mapping gap, not a transient failure
  2. nasdaq_earnings_calendar — 2026-12-21: the earnings calendar did not answer

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-21 candidates=472 amc_reactions=0 pre_gaps=49 eu_reactions=29 asx_reactions=4 apac_reactions=15 catalyst_lookups=16 bod=107 pass_b2_candidates=15 pass_b2_dedup=6 pass_b2_published=9 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=1 rows_dropped_stale_ref=3 rows_dropped_unresolved_ref=1 degraded_sources=2`
