# Earnings reaction scanner — 2026-12-15

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-15 08:05:32 Tue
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

- 0 AMC reactions, 40 pre-market gaps, 205 without extended-hours data; 26 EU/UK and 4 ASX movers, 19 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 7 names (4 up, 3 down); 1 were already a Pass A/B row and are recorded as dedupes, and 6 reached a table.
- Biggest US extended-hours move: ABSI PRE_GAP (46.16%).
- Biggest EU/UK move: SECARE (-17.46%, sweden).
- Biggest ASX move: MAQ (+40.00%).
- Biggest APAC/Gulf move: PEACE (-25.46%, thailand).
- 0 of the 26 EU/UK rows are SETTLED and 26 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 55 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 2 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 27 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  ABSI — -46.16%, 4.56% mean absolute daily move over the last 20 completed sessions, 10.1x that average, reference close 10.53 dated 2026-12-11, US access: US-listed, the move now (-46.16%) is larger than the move it follows (-2.37%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  SECARE — -17.46%, 1.19% mean absolute daily move over the last 20 completed sessions, 14.7x that average, reference close 20.50 dated 2026-12-14, US access: none, the move now (-17.46%) is larger than the move it follows (-0.48%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  MAQ — +40.00%, 4.05% mean absolute daily move over the last 20 completed sessions, 9.9x that average, reference close 50.00 dated 2026-12-13, US access: none, the move now (+40.00%) is larger than the move it follows (-2.93%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABSI | NASDAQ | 10.28 | -2.37 | -46.16 | — | 10.1x | n/a | 10.53 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-12 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KMTS | NASDAQ | 28.61 | 5.18 | -17.86 | — | 6.8x | n/a | 27.20 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-12-14 (1d ago) | PRE_GAP | Y | Kestra Medical Technologies Reports Second Quarter Fiscal 2027 Financial Results (reported 2026-12-14) - revenue $33.8m, +50% y/y, gross margin 58.2%, FY27 revenue guidance raised to $143m; the shares fell ~13% after hours |
| SMHI | NYSE | 8.11 | -1.10 | 13.44 | — | 4.0x | n/a | 8.20 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-28 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KOD | NASDAQ | 119.04 | 0.33 | 13.41 | — | 5.4x | n/a | 118.65 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-12 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PYXS | NASDAQ | 2.18 | 12.95 | -10.55 | — | 1.9x | n/a | 1.93 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGXI | NASDAQ | 14.5 | -33.30 | -8.97 | — | 0.2x | n/a | 21.74 | yahoo_chart_daily | 2026-12-11 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 311.54 | 0.68 | 6.92 | — | 1.5x | n/a | 309.43 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OCUL | NASDAQ | 5.23 | -2.43 | 6.63 | — | 2.1x | n/a | 5.36 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-09 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIK | NYSE | 95.18 | -6.04 | 5.87 | — | 2.4x | n/a | 101.30 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-17 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 10.77 | 3.41 | 4.73 | — | 0.7x | n/a | 10.42 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-16 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 98.6 | 1.46 | 4.38 | — | 1.2x | n/a | 97.18 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-12-14 (1d ago) | PRE_GAP | Y | Oracle announces Strong Q2 Results, beating revenue guidance by nearly $1 billion (reported 2026-12-14) - Q2 revenue +38% to $22.1bn, non-GAAP EPS $2.04, RPO $638bn (+$115bn y/y); the shares rose ~4.5% pre-market |
| ROAD | NASDAQ | 72.455 | -4.84 | 3.51 | — | 1.0x | n/a | 76.14 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-19 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 739.65 | -2.26 | 3.13 | — | 0.5x | n/a | 756.75 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-09-30 (76d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AUGO | NASDAQ | 66.15 | -6.06 | 3.10 | — | 0.7x | n/a | 70.42 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SRPT | NASDAQ | 12.97 | -7.49 | 2.93 | — | 1.0x | n/a | 14.02 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 153.72 | 3.15 | 2.78 | — | 0.5x | n/a | 149.03 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-02 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TECK | NYSE | 50.91 | -5.72 | 2.77 | — | 0.9x | n/a | 54.00 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-29 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STNE | NASDAQ | 7 | -4.89 | 2.71 | — | 0.8x | n/a | 7.36 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-12 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SSRM | NASDAQ | 24.06 | -5.50 | 2.66 | — | 0.8x | n/a | 25.46 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-03 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PINS | NYSE | 19.6 | -4.39 | -2.60 | — | 0.9x | n/a | 20.50 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-29 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 86.2 | 0.71 | 2.55 | — | 0.4x | n/a | 85.59 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-29 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 147.51 | -0.91 | 2.55 | — | 0.5x | n/a | 148.86 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-12-01 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CMCSA | NASDAQ | 26.11 | -1.02 | 2.53 | — | 1.5x | n/a | 26.38 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-22 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RPD | NASDAQ | 18.62 | 8.26 | 2.52 | — | 0.5x | n/a | 17.20 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-04 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 348.12 | -0.76 | 2.44 | — | 0.7x | n/a | 350.80 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-12-09 (6d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-09 (Nasdaq earnings calendar; no headline lookup), consensus EPS $3.45 |
| MBC | NYSE | 5.37 | -8.21 | 2.42 | — | 0.7x | n/a | 5.85 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WELL | NYSE | 253.83 | 1.00 | 2.41 | — | 2.5x | n/a | 251.32 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-26 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSLA | NASDAQ | 362.57 | 3.84 | 2.35 | — | 0.8x | n/a | 349.17 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-21 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 83.7 | -5.31 | 2.33 | — | 0.4x | n/a | 88.39 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-12-01 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARIS | NYSE | 13.33 | -5.26 | 2.33 | — | 0.6x | n/a | 14.07 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-04 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EQX | AMEX | 9.06 | -4.63 | 2.32 | — | 0.7x | n/a | 9.50 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-09 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HL | NYSE | 11.67 | -3.87 | 2.31 | — | 0.7x | n/a | 12.14 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-03 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IAG | NYSE | 16.98 | -4.18 | 2.30 | — | 0.7x | n/a | 17.72 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 32.97 | -5.77 | 2.27 | — | 0.4x | n/a | 34.99 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-05 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 99.55 | -4.51 | 2.26 | — | 0.4x | n/a | 104.25 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-30 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 8.57 | 10.30 | 2.22 | — | 0.4x | n/a | 7.77 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-12 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ULCC | NASDAQ | 8.65 | -5.67 | 2.20 | — | 0.5x | n/a | 9.17 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-10-28 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IAM | NASDAQ | 21.09 | 17.30 | 2.13 | — | 0.3x | n/a | 17.98 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-16 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 25.73 | -7.58 | 2.13 | — | 0.3x | n/a | 27.84 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-03 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 8.71 | -5.74 | 2.02 | — | 0.3x | n/a | 9.24 | yahoo_chart_daily | 2026-12-11 | US-listed | 2026-11-06 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEM | NYSE | -4.35 | 1.99 | — | 1.4x | n/a | 108.16 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 3.77 | 1.98 | — | 0.8x | n/a | 303.89 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | -4.79 | 1.97 | — | 1.1x | n/a | 142.10 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LBRT | NYSE | -6.77 | 1.96 | — | 1.4x | n/a | 11.52 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RCL | NYSE | -4.51 | 1.95 | — | 1.9x | n/a | 330.94 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | -4.31 | 1.95 | — | 0.7x | n/a | 6.96 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | -0.17 | 1.94 | — | 0.1x | n/a | 189.56 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TTE | NYSE | -0.64 | -1.93 | — | 0.5x | n/a | 81.84 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | -4.07 | 1.91 | — | 0.9x | n/a | 309.87 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QXO | NYSE | -6.10 | 1.87 | — | 1.6x | n/a | 11.96 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PURR | NASDAQ | 5.86 | 1.87 | — | 1.1x | n/a | 7.00 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RDW | NYSE | -7.62 | 1.86 | — | 1.6x | n/a | 6.69 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KGC | NYSE | -4.33 | 1.86 | — | 1.5x | n/a | 19.15 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 7.34 | 1.85 | — | 1.1x | n/a | 6.54 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | -2.80 | 1.84 | — | 0.5x | n/a | 420.28 | yahoo_chart_daily | 2026-12-11 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SECARE | sweden | OMXSTO | 16.92 | -17.46 | SEK | 14.7x | n/a | 20.50 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-21 (55d ago) | Y | Swedencare warns of weak fourth quarter, shares plunge (MarketScreener, 2026-12-15) - a pre-year-end-report update issued ahead of the quiet period; no results were published today |
| DFENS | norway | OSL | 17 | +9.68 | NOK | 4.2x | n/a | 15.50 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-26 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| AUTO | norway | OSL | 17.17 | +7.99 | NOK | 4.0x | n/a | 15.90 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | ADR (NASDAQ:LI) | 2026-11-05 (40d ago) | N | StrongPoint to deliver an AutoStore facility worth approximately NOK 23 million for UK retailer (2026-12-15) - a partner announcement, alongside the buy-back programme completion disclosed on 2026-12-14 |
| HUNT | norway | OSL | 24.8 | +6.90 | NOK | 1.4x | n/a | 23.20 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2024-05-30 (929d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 99.62 | -6.68 | EUR | 1.4x | n/a | 106.75 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-18 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| LYKO_A | sweden | OMXSTO | 121.4 | +6.12 | SEK | 3.6x | n/a | 114.40 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-22 (54d ago) | — | no fresh catalyst found (latest company release: outsourcing of own-brand production and closure of the in-house facilities, 2026-12-02, with a SEK 13m one-off provision for Q4 2026) |
| VOLO | sweden | OMXSTO | 26.5 | +5.79 | SEK | 2.6x | n/a | 25.05 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-23 (53d ago) | — | no fresh catalyst found |
| HEI | germany | XETR | 171.6 | -5.71 | EUR | 4.4x | n/a | 182.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-07-29 (139d ago) | — | no catalyst lookup (outside the per-run budget) |
| GXI | germany | XETR | 38 | +5.61 | EUR | 2.1x | n/a | 35.98 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-30 (46d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 26 | +5.61 | EUR | 1.4x | n/a | 24.62 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-09-03 (103d ago) | — | no catalyst lookup (outside the per-run budget) |
| PGHN | switzerland | SIX | 556 | -5.15 | CHF | 4.0x | n/a | 586.20 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-09-01 (105d ago) | — | no catalyst lookup (outside the per-run budget) |
| KOMPL | norway | OSL | 6.66 | -5.13 | NOK | 2.4x | n/a | 7.02 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-22 (54d ago) | — | no fresh catalyst found (latest company news: the board extended the share buy-back programme to 31 March 2027, 2026-12-09) |
| SUS | sweden | OMXSTO | 76.25 | +5.03 | SEK | 3.0x | n/a | 72.60 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-12 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| HOLN | switzerland | SIX | 71.88 | -4.82 | CHF | 5.5x | n/a | 75.52 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-07-31 (137d ago) | — | no catalyst lookup (outside the per-run budget) |
| ABVX | france | EURONEXT | 69.9 | +4.72 | EUR | 1.4x | n/a | 66.75 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-12-14 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| RHM | germany | XETR | 837.9 | +4.55 | EUR | 2.1x | n/a | 801.40 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-05 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| ACX | spain | BME | 14.66 | +4.34 | EUR | 3.2x | n/a | 14.05 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2025-07-24 (509d ago) | — | no catalyst lookup (outside the per-run budget) |
| RAND | netherlands | EURONEXT | 42.89 | +4.13 | EUR | 4.3x | n/a | 41.19 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-21 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| VCT | france | EURONEXT | 63 | -4.11 | EUR | 3.0x | n/a | 65.70 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-07-29 (139d ago) | N | Vicat shares fall 4.5% after its oversubscribed EUR 350 million private placement (ideal-investisseur, 2026-12-15) - the Schuldschein placement of EUR 350m completed far above the EUR 100m indicative amount |
| MBK | poland | GPW | 1397 | -4.05 | PLN | 1.9x | n/a | 1456.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-27 (49d ago) | N | mBank Drops 10% in a Month as Street Stays Cautious (ORTEX News, 2026-12-14) - analyst consensus hold (four holds, two sells) on a fundamentals re-rating; no fresh company-specific release found for today |
| PKO | poland | GPW | 102.76 | -4.02 | PLN | 2.2x | n/a | 107.06 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-05 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| MRB | poland | GPW | 14.23 | +3.87 | PLN | 1.7x | n/a | 13.70 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-20 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| ADEN | switzerland | SIX | 26.02 | +3.67 | CHF | 2.6x | n/a | 25.10 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-12 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| FLS | denmark | OMXCOP | 475.6 | -3.65 | DKK | 1.9x | n/a | 493.60 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-11-11 (34d ago) | — | pending catalyst lookup |
| VACN | switzerland | SIX | 460.6 | -2.95 | CHF | 1.4x | n/a | 474.60 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-07-22 (146d ago) | — | no catalyst lookup (outside the per-run budget) |
| LLOY | uk | LSE | 89.48 | -2.78 | GBX | 2.8x | n/a | 92.04 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | live | none | 2026-10-29 (47d ago) | N | Lloyds and Close Brothers shares slide as FCA scraps car finance compensation scheme (2026-12-15) - the FCA abandoned its GBP 9bn motor-finance redress scheme |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MAQ | ASX | 70 | +40.00 | AUD | 9.9x | n/a | 50.00 | yahoo_chart_daily | 2026-12-13 | 2026-12-15 | settled | none | 2026-08-26 (111d ago) | N | Anthropic inks deal with Macquarie Technology for Sydney data centre (Australian Financial Review, 2026-12-15) - a 15-year lease with Anthropic as sole tenant of the IC3 SuperWest data centre, A$1.1bn build cost |
| REG | ASX | 5.1 | +10.15 | AUD | 6.2x | n/a | 4.63 | yahoo_chart_daily | 2026-12-13 | 2026-12-15 | settled | none | 2026-08-23 (114d ago) | — | no fresh catalyst found (no ASX announcement in the last session; the cyber-incident disclosure was 2026-12-04) |
| ING | ASX | 1.905 | -10.14 | AUD | 6.7x | n/a | 2.12 | yahoo_chart_daily | 2026-12-13 | 2026-12-15 | settled | ADR (NYSE:ING) | 2026-08-20 (117d ago) | — | no catalyst lookup (outside the per-run budget) |
| UNI | ASX | 6 | -9.09 | AUD | 4.4x | n/a | 6.60 | yahoo_chart_daily | 2026-12-13 | 2026-12-15 | settled | US line (NASDAQ:UFG) | 2026-08-19 (118d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PEACE | thailand | SET | 1.61 | -25.46 | THB | 5.3x | n/a | 2.16 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SAGE | indonesia | IDX | 20 | +25.00 | IDR | 5.1x | n/a | 16.00 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | US line (OTC:SGGEF) | — | — | no catalyst lookup (outside the per-run budget) |
| FILM | indonesia | IDX | 230 | +21.05 | IDR | 4.1x | n/a | 190.00 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300027 | china | SZSE | 1.02 | -20.31 | CNY | 7.6x | n/a | 1.28 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2025-03-31 (624d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300278 | china | SZSE | 4.13 | +20.06 | CNY | 4.2x | n/a | 3.44 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688130 | china | SSE | 11.43 | -20.01 | CNY | 3.9x | n/a | 14.29 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MANAKSIA | india | NSE | 63.78 | +20.00 | INR | 8.4x | n/a | 53.15 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AARNAV | india | NSE | 36.85 | +19.99 | INR | 5.8x | n/a | 30.71 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GRANDOAK | india | NSE | 34.27 | +19.99 | INR | 5.9x | n/a | 28.56 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SAFE | indonesia | IDX | 550 | +16.53 | IDR | 4.8x | n/a | 472.00 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 52 | -16.13 | SAR | 2.0x | n/a | 62.00 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| LTMH | thailand | SET | 10.7 | -8.94 | THB | 3.6x | n/a | 11.75 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-02-17 (301d ago) | — | no fresh catalyst found |
| BEYOND | thailand | SET | 7.06 | -8.31 | THB | 4.8x | n/a | 7.70 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2024-08-09 (858d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATM | newzealand | NZX | 7.1 | +5.50 | NZD | 3.0x | n/a | 6.73 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-08-16 (121d ago) | N | A2 Milk updates Platinum Toddler Milk with refreshed recipe and pack (Inside FMCG, 2026-12-14) - a same-day product relaunch; the issuer gave no explanation for the session move |
| 8250 | ksa | TADAWUL | 29.88 | -4.60 | SAR | 2.9x | n/a | 31.32 | yahoo_chart_daily | 2026-12-14 | 2026-12-15 | settled | none | 2026-11-02 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| OU8 | singapore | SGX | 1.19 | -3.25 | SGD | 2.0x | n/a | 1.23 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-08-11 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| MFT | newzealand | NZX | 71.8 | +3.09 | NZD | 2.4x | n/a | 69.65 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-11-11 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 4.61 | -2.95 | SGD | 0.6x | n/a | 4.75 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-08-12 (125d ago) | N | AEM Announces Chief Operating Officer Transition (AEM Holdings press release, 2026-12-14) - Vijayan S Chinnasami named COO effective 18 January 2027; the issuer gave no explanation for the session move |
| EB5 | singapore | SGX | 2.32 | -2.52 | SGD | 0.9x | n/a | 2.38 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-08-13 (124d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 0 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 3 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 123 | yahoo_429: 0 | yahoo_errors: 4 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=104 mismatch=5 unverified=4 stale_reference=5
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 78, "live": 26} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.39pp (expected on a live market)
- cross_check mismatches: [{"region": "greece", "symbol": "OPTIMA.AT", "tv": -4.762, "yahoo": -3.392, "delta": -1.37, "ref_delta_pct": 1.37, "tv_implied_ref": 15.54, "yahoo_ref": 15.33, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}, {"region": "greece", "symbol": "EYDAP.AT", "tv": -4.252, "yahoo": -2.931, "delta": -1.321, "ref_delta_pct": 1.379, "tv_implied_ref": 11.76, "yahoo_ref": 11.6, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}, {"region": "greece", "symbol": "TPEIR.AT", "tv": -3.805, "yahoo": -3.231, "delta": -0.574, "ref_delta_pct": 0.62, "tv_implied_ref": 9.094, "yahoo_ref": 9.038, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}, {"region": "uk", "symbol": "0A9M.L", "tv": 3.769, "yahoo": 5.372, "delta": -1.603, "ref_delta_pct": null, "tv_implied_ref": 51.8927, "yahoo_ref": 51.8927, "yahoo_date": "2026-12-09", "yahoo_ref_date": "2026-12-04", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-04 -> session 2026-12-09, 5 days)"}, {"region": "ksa", "symbol": "9541.SR", "tv": -12.371, "yahoo": 2.234, "delta": -14.605, "ref_delta_pct": 16.667, "tv_implied_ref": 6.79, "yahoo_ref": 5.82, "yahoo_date": "2026-12-15", "yahoo_ref_date": "2026-12-14", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 5 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 4 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=6 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "PYXS", "tv": -10.55, "yahoo": -15.138, "delta": 4.588, "yahoo_asof": "08:02"}, {"symbol": "AGXI", "tv": -8.966, "yahoo": -4.138, "delta": 4.828, "yahoo_asof": "08:03"}]
- markets_with_lt5_rows: ['uk:egreater=2', 'uk:less=4', 'germany:egreater=4', 'germany:less=4', 'france:egreater=2', 'france:less=2', 'netherlands:egreater=1', 'netherlands:less=1', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=0', 'italy:less=1', 'switzerland:egreater=1', 'spain:egreater=2', 'spain:less=0', 'denmark:egreater=1', 'denmark:less=3', 'finland:egreater=2', 'finland:less=0', 'austria:egreater=0', 'austria:less=2', 'greece:egreater=1', 'greece:less=3', 'singapore:egreater=0', 'singapore:less=3', 'newzealand:egreater=2', 'newzealand:less=0', 'ksa:egreater=3']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=7 deduped_against_pass_a_b=1 published=6 (up=4 down=3)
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
- bod_no_extended_hours: 205 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 2 US + 9 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 2 US + 9 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=127) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 2, calendar 1, asx 0, screener 86. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 3 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 20 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 117d | 0 | 0 |
| china | 3 | 2 | 624d | 0 | 0 |
| denmark | 1 | 0 | 34d | 0 | 0 |
| finland | 1 | 0 | 103d | 0 | 0 |
| france | 3 | 0 | 27d | 1 | 2 |
| germany | 3 | 0 | 46d | 0 | 0 |
| india | 3 | 3 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| ksa | 2 | 1 | 43d | 0 | 0 |
| netherlands | 1 | 0 | 55d | 0 | 0 |
| newzealand | 2 | 0 | 121d | 0 | 0 |
| norway | 4 | 0 | 54d | 0 | 1 |
| poland | 3 | 0 | 40d | 0 | 1 |
| singapore | 3 | 0 | 125d | 0 | 0 |
| spain | 1 | 0 | 509d | 0 | 0 |
| sweden | 4 | 0 | 54d | 0 | 0 |
| switzerland | 4 | 0 | 137d | 0 | 0 |
| thailand | 3 | 1 | 858d | 0 | 0 |
| uk | 1 | 0 | 47d | 0 | 0 |
| us | 40 | 1 | 40d | 3 | 10 |
- earnings_tiers: fresh=0 near=2 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 23 settled, 26 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'norway': 4, 'france': 3, 'germany': 3, 'finland': 1, 'switzerland': 4, 'spain': 1, 'netherlands': 1, 'poland': 3, 'denmark': 1, 'uk': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'thailand': 3, 'indonesia': 3, 'china': 3, 'india': 3, 'ksa': 3, 'newzealand': 2, 'singapore': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — BDX-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (BDX-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-15 candidates=509 amc_reactions=0 pre_gaps=40 eu_reactions=24 asx_reactions=4 apac_reactions=17 catalyst_lookups=16 bod=205 pass_b2_candidates=7 pass_b2_dedup=1 pass_b2_published=6 earnings_calendar_rows=127 earnings_tiers_fresh=0 earnings_tiers_near=2 earnings_field_stale_rows=0 earnings_dates_catalog=2 earnings_dates_asx=0 asx_ann_rows=3 rows_dropped_stale_ref=5 rows_dropped_unresolved_ref=4 degraded_sources=1`
