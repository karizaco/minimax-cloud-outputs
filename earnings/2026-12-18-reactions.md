# Earnings reaction scanner — 2026-12-18

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-18 08:10:22 Fri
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
- Pass B2 (the US pre-market gap scan) met the filter on 12 names (6 up, 6 down); 4 were already a Pass A/B row and are recorded as dedupes, and 8 reached a table.
- Biggest US extended-hours move: PRGS PRE_GAP (13.31%).
- Biggest EU/UK move: NANO (-30.68%, france).
- Biggest ASX move: PME (+11.33%).
- Biggest APAC/Gulf move: 9649 (+29.95%, ksa).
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
  (the `US tradeable` column carries the ticker); 30 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  PRGS — -13.31%, 2.46% mean absolute daily move over the last 20 completed sessions, 5.4x that average, reference close 36.60 dated 2026-12-16, US access: US-listed, the move now (-13.31%) is larger than the move it follows (+1.80%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  NANO — -30.68%, 2.62% mean absolute daily move over the last 20 completed sessions, 11.7x that average, reference close 29.20 dated 2026-12-17, US access: US line (NASDAQ:NA), the move now (-30.68%) is larger than the move it follows (+2.75%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  PME — +11.33%, 2.16% mean absolute daily move over the last 20 completed sessions, 5.2x that average, reference close 223.90 dated 2026-12-16, US access: none, the move now (+11.33%) is larger than the move it follows (+2.09%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PRGS | NASDAQ | 37.26 | 1.80 | -13.31 | — | 5.4x | n/a | 36.60 | yahoo_chart_daily | 2026-12-16 | US-listed | 2027-01-19 | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TROO | NASDAQ | 3.495 | 19.28 | 12.73 | — | 1.1x | n/a | 2.93 | yahoo_chart_daily | 2026-12-16 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DGXX | NASDAQ | 2.04 | 3.03 | 8.28 | — | 1.3x | n/a | 1.98 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-13 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEXT | NASDAQ | 5.67 | 1.80 | 7.94 | — | 3.7x | n/a | 5.57 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-28 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ELRY | NASDAQ | 3.05 | -0.33 | 7.54 | — | 0.5x | n/a | 3.06 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-13 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GTE | AMEX | 9.52 | -2.56 | 7.04 | — | 3.2x | n/a | 9.77 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-05 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | 9.18 | 12.64 | -6.75 | — | 1.0x | n/a | 8.15 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-06 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LIS | NASDAQ | 9.03 | 28.45 | 6.53 | — | n/a | n/a | 7.03 | yahoo_chart_daily | 2026-12-16 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 859.81 | 7.24 | -5.56 | — | 0.8x | n/a | 801.79 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-12-17 (1d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WGO | NYSE | 22.99 | -4.01 | -5.52 | — | 1.9x | n/a | 23.95 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-12-18 (0d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 96.55 | 4.93 | -5.32 | — | 0.8x | n/a | 92.01 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-29 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSTR | NASDAQ | 58.8 | 9.64 | -5.27 | — | 0.9x | n/a | 53.63 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-29 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 12.51 | 17.35 | -4.88 | — | 0.9x | n/a | 10.66 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-10 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRCL | NYSE | 44.86 | 10.19 | -4.73 | — | 1.1x | n/a | 40.71 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-04 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RY | NYSE | 178.67 | 0.78 | -4.30 | — | 3.9x | n/a | 177.29 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-12-03 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COIN | NASDAQ | 92.87 | 7.28 | -3.59 | — | 0.7x | n/a | 86.57 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-29 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 349.76 | 8.39 | -3.51 | — | 0.6x | n/a | 322.70 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-24 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 37.24 | 12.00 | -3.41 | — | 0.5x | n/a | 33.25 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-05 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IAM | NASDAQ | 24.46 | 29.90 | 3.31 | — | 0.4x | n/a | 18.83 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-16 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KMX | NYSE | 56.29 | 13.90 | 3.22 | — | 1.1x | n/a | 49.42 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-12-17 (1d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADRX | NASDAQ | 17.72 | 16.12 | 2.88 | — | 0.5x | n/a | 15.26 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-12 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HOOD | NASDAQ | 72.43 | 12.12 | -2.83 | — | 0.7x | n/a | 64.60 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-27 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 58.59 | 9.21 | -2.72 | — | 0.5x | n/a | 53.65 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-29 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 465.99 | 2.35 | 2.68 | — | 0.8x | n/a | 455.27 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-18 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 7.66 | 10.69 | -2.64 | — | 0.4x | n/a | 6.92 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-03 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 54.82 | 13.62 | -2.63 | — | 0.4x | n/a | 48.25 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-22 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICHR | NASDAQ | 32.85 | 11.32 | -2.59 | — | 0.4x | n/a | 29.51 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-02 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 43.29 | 14.07 | -2.59 | — | 0.4x | n/a | 37.95 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-06 (73d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 8.22 | 10.34 | -2.55 | — | 0.4x | n/a | 7.45 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-12 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMKR | NASDAQ | 33.56 | 8.33 | -2.43 | — | 0.4x | n/a | 30.98 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-26 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIAV | NASDAQ | 36.94 | 11.03 | -2.41 | — | 0.4x | n/a | 33.27 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-04 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBQ | NYSE | 51.41 | 13.71 | -2.35 | — | 0.4x | n/a | 45.21 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-10 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IONQ | NYSE | 33.05 | 10.28 | -2.33 | — | 0.4x | n/a | 29.97 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-05 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 176.8 | 13.89 | -2.31 | — | 0.3x | n/a | 155.24 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-04 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 74.09 | 11.97 | -2.29 | — | 0.3x | n/a | 66.17 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-10-22 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 699.42 | 10.94 | -2.29 | — | 0.4x | n/a | 630.44 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-02 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 393.01 | 8.75 | -2.25 | — | 0.4x | n/a | 361.38 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-02 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 107.14 | 15.66 | -2.24 | — | 0.3x | n/a | 92.63 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-12-01 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 9.95 | 13.84 | -2.23 | — | 0.3x | n/a | 8.74 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-16 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STDN | NYSE | 8.15 | 13.99 | 2.21 | — | 0.4x | n/a | 7.15 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-12 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMCI | NASDAQ | 25.44 | 10.42 | -2.12 | — | 0.4x | n/a | 23.04 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-03 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | 241.1 | 2.54 | 2.11 | — | 0.5x | n/a | 235.13 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-23 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SATA | NASDAQ | 74.86 | 10.77 | -2.08 | — | 0.6x | n/a | 67.58 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-06 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 31.3 | 11.91 | -2.08 | — | 0.2x | n/a | 27.97 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-16 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.075 | 13.79 | -2.07 | — | 0.3x | n/a | 4.46 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-24 (24d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 29 | 9.97 | -2.07 | — | 0.3x | n/a | 26.37 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-03 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSTS | NYSE | 17.05 | 6.83 | 2.05 | — | 0.7x | n/a | 15.96 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-12-01 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LEU | NYSE | 74.11 | 7.10 | -2.04 | — | 0.5x | n/a | 69.20 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-04 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABSI | NASDAQ | 8.88 | 12.83 | -2.03 | — | 0.3x | n/a | 7.87 | yahoo_chart_daily | 2026-12-16 | US-listed | 2026-11-12 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MRVL | NASDAQ | 11.02 | -1.97 | — | 2.0x | n/a | 159.15 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 13.12 | -1.93 | — | 1.6x | n/a | 48.63 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ASTS | NASDAQ | 12.77 | -1.93 | — | 2.5x | n/a | 23.02 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 10.88 | -1.91 | — | 1.3x | n/a | 127.61 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 10.96 | -1.91 | — | 1.8x | n/a | 258.98 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 6.83 | -1.91 | — | 1.2x | n/a | 22.10 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 6.06 | -1.90 | — | 1.3x | n/a | 105.59 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 9.44 | -1.90 | — | 1.3x | n/a | 47.16 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ACN | NYSE | -3.13 | 1.88 | — | 1.2x | n/a | 220.90 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 9.27 | -1.87 | — | 1.6x | n/a | 347.80 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 1.58 | -1.85 | — | 0.6x | n/a | 165.00 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NLST | NASDAQ | 10.75 | -1.85 | — | 1.6x | n/a | 4.89 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 7.25 | -1.82 | — | 1.1x | n/a | 8.69 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UEC | AMEX | 6.99 | -1.81 | — | 1.6x | n/a | 5.15 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 9.57 | -1.81 | — | 1.2x | n/a | 93.40 | yahoo_chart_daily | 2026-12-16 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NANO | france | EURONEXT | 20.24 | -30.68 | EUR | 11.7x | n/a | 29.20 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | US line (NASDAQ:NA) | 2026-09-24 (85d ago) | — | no catalyst lookup (outside the per-run budget) |
| CAI | austria | VIE | 19.38 | -8.37 | EUR | 7.7x | n/a | 21.15 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-25 (23d ago) | — | no catalyst lookup (outside the per-run budget) |
| CLAV | sweden | OMXSTO | 7.35 | +7.14 | SEK | 1.6x | n/a | 6.86 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-12 (36d ago) | N | Feedback from ABGSC Investor Days (2026-12-18) |
| VU | france | EURONEXT | 164.1 | +6.91 | EUR | 2.8x | n/a | 153.50 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-09-21 (88d ago) | — | no catalyst lookup (outside the per-run budget) |
| SIVI | sweden | OMXSTO | 122.6 | -6.70 | SEK | 6.1x | n/a | 131.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2025-08-29 (476d ago) | N | Warrant redemption day: the year's largest warrant redemption falls on 18 December (IR listing, 2026-12-17) |
| DYVOX | sweden | OMXSTO | 79 | -6.40 | SEK | 3.9x | n/a | 84.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-10-21 (58d ago) | N | no fresh catalyst found for today's fall (SEB raised its target to SEK 130 from 120 and reiterated buy, 2026-12-17) |
| SER | uk | LSE | 212.6 | -5.93 | GBX | 3.5x | n/a | 226.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-08-06 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| YCA | uk | LSE | 554 | +5.52 | GBX | 4.0x | n/a | 525.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-12-02 (16d ago) | — | no catalyst lookup (outside the per-run budget) |
| FLERIE | sweden | OMXSTO | 13.55 | +5.45 | SEK | 3.6x | n/a | 12.85 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2023-05-24 (1304d ago) | N | no fresh catalyst found (latest company release: portfolio company AnaCardio doses first patient in Phase 2b, 2026-12-14) |
| TKMS | germany | XETR | 82.4 | +5.37 | EUR | 2.3x | n/a | 78.20 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | US line (OTC:TKMSF) | 2026-12-07 (11d ago) | N | Warburg Research takes a positive view (2026-12-18) |
| AG1 | germany | XETR | 14.11 | -4.53 | EUR | 1.8x | n/a | 14.78 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-04 (44d ago) | — | pending catalyst lookup |
| GNS | poland | GPW | 14.9 | -4.49 | PLN | 2.4x | n/a | 15.60 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-30 (18d ago) | — | no catalyst lookup (outside the per-run budget) |
| XPLRA | norway | OSL | 29.15 | +4.48 | NOK | 1.9x | n/a | 27.90 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-12 (36d ago) | N | no fresh catalyst found (latest: CEO stands firm on subscription targets, 2026-12-03) |
| JAREN | norway | OSL | 320 | -4.48 | NOK | 5.0x | n/a | 335.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-05 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATT | poland | GPW | 13.76 | +4.08 | PLN | 1.8x | n/a | 13.22 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-19 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| SMDS | uk | LSE | 158 | +3.66 | GBX | 0.7x | n/a | 152.42 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-12-10 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| RBW | poland | GPW | 123.7 | -3.66 | PLN | 1.7x | n/a | 128.40 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-10-30 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| CAP | france | EURONEXT | 127.7 | +3.65 | EUR | 2.4x | n/a | 123.20 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | US line (OTC:BKCPF) | 2026-07-30 (141d ago) | N | Capgemini reduces its share count to 168,156,596, down 1.1% (2026-12-17) |
| CMP | poland | GPW | 117.6 | -3.61 | PLN | 1.9x | n/a | 122.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-20 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| EYDAP | greece | ATHEX | 10.98 | -3.51 | EUR | 1.4x | n/a | 11.38 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-09-24 (85d ago) | — | no catalyst lookup (outside the per-run budget) |
| DNORD | denmark | OMXCOP | 367 | +3.44 | DKK | 2.1x | n/a | 354.80 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-10-28 (51d ago) | N | Motortramp Holding's indirect stake in NORDEN rises to 29.17% (2026-12-15) |
| SL | italy | MIL | 37.66 | -3.44 | EUR | 2.5x | n/a | 39.00 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-12 (36d ago) | N | Sanlorenzo submits a binding offer for the entire Italian Sea Group business, incl. Marina di Carrara and La Spezia (2026-12-17) |
| OVS | italy | MIL | 5.725 | +3.43 | EUR | 1.7x | n/a | 5.54 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-09-23 (86d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 108.8 | -3.37 | EUR | 0.7x | n/a | 112.60 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-05 (43d ago) | N | no fresh catalyst found (latest release: USD 400m+ US hyperscaler secures AT&S IC-substrate capacity, 2026-12-10) |
| FCT | italy | MIL | 13.67 | +3.36 | EUR | 1.5x | n/a | 13.22 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-07-29 (142d ago) | — | no catalyst lookup (outside the per-run budget) |
| GBF | germany | XETR | 55.6 | +3.35 | EUR | 2.2x | n/a | 53.80 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-11-11 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFG | italy | MIL | 8.66 | +3.34 | EUR | 2.2x | n/a | 8.38 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| VIG | austria | VIE | 84.8 | +3.04 | EUR | 1.4x | n/a | 82.30 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-08-25 (115d ago) | — | no catalyst lookup (outside the per-run budget) |
| HOC | uk | LSE | 403.4 | -2.70 | GBX | 1.1x | n/a | 414.60 | yahoo_chart_daily | 2026-12-17 | 2026-12-18 | live | none | 2026-08-26 (114d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PME | ASX | 249.26 | +11.33 | AUD | 5.2x | n/a | 223.90 | yahoo_chart_daily | 2026-12-16 | 2026-12-18 | settled | none | 2026-08-17 (123d ago) | N | Pro Medicus signs an A$185M, 10-year Northwell Health contract for the Visage 7 platform (2026-12-17) |
| DGT | ASX | 2.47 | +10.27 | AUD | 3.6x | n/a | 2.24 | yahoo_chart_daily | 2026-12-16 | 2026-12-18 | settled | none | 2026-08-20 (120d ago) | N | L1 Capital files an initial substantial holding notice at 5.00% in DigiCo Infrastructure REIT (2026-12-17) |
| KCN | ASX | 4.02 | -9.05 | AUD | 3.4x | n/a | 4.42 | yahoo_chart_daily | 2026-12-16 | 2026-12-18 | settled | none | 2026-08-30 (110d ago) | — | no catalyst lookup (outside the per-run budget) |
| VUL | ASX | 1.325 | +8.16 | AUD | 1.7x | n/a | 1.23 | yahoo_chart_daily | 2026-12-16 | 2026-12-18 | settled | none | 2026-09-08 (101d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9649 | ksa | TADAWUL | 115.4 | +29.95 | SAR | 8.7x | n/a | 88.80 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-12-15 (3d ago) | Y | FY2026 annual results: net profit SAR107.03m (+2.01%), revenue SAR793.17m (+11.56%); board recommends SAR8.08/share dividend (reported 2026-12-15) |
| RATU | indonesia | IDX | 3150 | +25.00 | IDR | 5.1x | n/a | 2520.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-03-13 (280d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300078 | china | SZSE | 2.74 | +20.18 | CNY | 6.1x | n/a | 2.28 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300081 | china | SZSE | 2.22 | -20.14 | CNY | 8.7x | n/a | 2.78 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300086 | china | SZSE | 5.5 | +20.09 | CNY | 3.4x | n/a | 4.58 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KVTOYS | india | BSE | 262.9 | +19.99 | INR | 7.3x | n/a | 219.10 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| RAJA | indonesia | IDX | 458 | +15.66 | IDR | 3.3x | n/a | 396.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-04-30 (232d ago) | — | no catalyst lookup (outside the per-run budget) |
| 3080 | ksa | TADAWUL | 25.48 | +9.92 | SAR | 6.7x | n/a | 23.18 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-25 (54d ago) | — | no catalyst lookup (outside the per-run budget) |
| RSP | thailand | SET | 1.04 | -7.96 | THB | 2.7x | n/a | 1.13 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KGEN | thailand | SET | 1.81 | +7.10 | THB | 2.0x | n/a | 1.69 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.51 | -6.21 | SGD | 1.2x | n/a | 1.61 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-23 (56d ago) | — | no catalyst lookup (outside the per-run budget) |
| GST | thailand | SET | 8.56 | +6.20 | THB | 3.6x | n/a | 8.06 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-05 (43d ago) | N | Board approves a ~THB 131m GET acquisition and loan novation (2026-12-17) |
| SUM | newzealand | NZX | 5.84 | +4.85 | NZD | 2.2x | n/a | 5.57 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-08-26 (114d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4322 | ksa | TADAWUL | 6.07 | -4.71 | SAR | 2.6x | n/a | 6.37 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-04 (44d ago) | — | no catalyst lookup (outside the per-run budget) |
| VCT | newzealand | NZX | 4.71 | +4.67 | NZD | 4.0x | n/a | 4.50 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-08-17 (123d ago) | N | no fresh catalyst found (no company release since the FY2026 result in August) |
| POT | newzealand | NZX | 8.3 | +4.40 | NZD | 3.4x | n/a | 7.95 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-08-28 (112d ago) | — | no catalyst lookup (outside the per-run budget) |
| F99 | singapore | SGX | 1.26 | -3.82 | SGD | 3.3x | n/a | 1.31 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| C52 | singapore | SGX | 1.2 | +3.45 | SGD | 2.5x | n/a | 1.16 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-08-14 (126d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 1 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 2 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 131 | yahoo_429: 0 | yahoo_errors: 2 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=115 mismatch=4 unverified=2 stale_reference=4
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 86, "live": 29} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=29.95pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "0A9M.L", "tv": -4.955, "yahoo": -6.402, "delta": 1.447, "ref_delta_pct": -1.522, "tv_implied_ref": 53.8484, "yahoo_ref": 54.6806, "yahoo_date": "2026-12-16", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}, {"region": "indonesia", "symbol": "PRDA.JK", "tv": -80.719, "yahoo": -3.595, "delta": -77.124, "ref_delta_pct": 400.0, "tv_implied_ref": 3060.0, "yahoo_ref": 612.0, "yahoo_date": "2026-12-17", "yahoo_ref_date": "2026-12-16", "verdict": "stale_reference"}, {"region": "india", "symbol": "CCCL.BO", "tv": 20, "yahoo": 18.778, "delta": 1.222, "ref_delta_pct": -1.018, "tv_implied_ref": 8.75, "yahoo_ref": 8.84, "yahoo_date": "2026-12-17", "yahoo_ref_date": "2026-12-16", "verdict": "stale_reference"}, {"region": "india", "symbol": "MEGATHERM.NS", "tv": 19.991, "yahoo": 5.851, "delta": 14.14, "ref_delta_pct": 5.851, "tv_implied_ref": 221.6, "yahoo_ref": 209.35, "yahoo_date": "2026-12-16", "yahoo_ref_date": "2026-12-15", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 4 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=7 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['uk:egreater=2', 'germany:egreater=2', 'germany:less=3', 'france:egreater=3', 'france:less=1', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=4', 'italy:less=1', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=0', 'spain:less=0', 'norway:egreater=3', 'norway:less=3', 'denmark:egreater=1', 'denmark:less=0', 'finland:egreater=1', 'finland:less=1', 'poland:egreater=3', 'poland:less=4', 'austria:egreater=1', 'austria:less=2', 'greece:egreater=2', 'greece:less=1', 'singapore:egreater=4', 'singapore:less=2', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=12 deduped_against_pass_a_b=4 published=8 (up=6 down=6)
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
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 0, asx 0, screener 99. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 19 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 120d | 0 | 0 |
| austria | 3 | 0 | 43d | 0 | 1 |
| china | 3 | 3 | n/a | 0 | 0 |
| denmark | 1 | 0 | 51d | 0 | 0 |
| france | 3 | 0 | 88d | 0 | 0 |
| germany | 3 | 0 | 37d | 0 | 1 |
| greece | 1 | 0 | 85d | 0 | 0 |
| india | 1 | 1 | n/a | 0 | 0 |
| indonesia | 2 | 0 | 280d | 0 | 0 |
| italy | 4 | 1 | 86d | 0 | 0 |
| ksa | 3 | 0 | 44d | 1 | 1 |
| newzealand | 3 | 0 | 114d | 0 | 0 |
| norway | 2 | 0 | 43d | 0 | 0 |
| poland | 4 | 0 | 29d | 0 | 3 |
| singapore | 3 | 1 | 126d | 0 | 0 |
| sweden | 4 | 0 | 476d | 0 | 0 |
| thailand | 3 | 2 | 43d | 0 | 0 |
| uk | 4 | 0 | 114d | 0 | 2 |
| us | 49 | 2 | 42d | 4 | 11 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 22 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'france': 3, 'austria': 3, 'sweden': 4, 'uk': 4, 'germany': 3, 'poland': 4, 'norway': 2, 'greece': 1, 'denmark': 1, 'italy': 4} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'ksa': 3, 'china': 3, 'india': 3, 'thailand': 3, 'singapore': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — PKN-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (PKN-C.WA) - a PERMANENT mapping gap, not a transient failure
  2. nasdaq_earnings_calendar — 2026-12-18: the earnings calendar did not answer

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-18 candidates=401 amc_reactions=0 pre_gaps=49 eu_reactions=28 asx_reactions=4 apac_reactions=18 catalyst_lookups=16 bod=107 pass_b2_candidates=12 pass_b2_dedup=4 pass_b2_published=8 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=1 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=4 rows_dropped_unresolved_ref=2 degraded_sources=2`
