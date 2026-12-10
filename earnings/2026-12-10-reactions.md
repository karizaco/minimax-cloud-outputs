# Earnings reaction scanner — 2026-12-10

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-10 08:19:30 Thu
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

- 0 AMC reactions, 66 pre-market gaps, 160 without extended-hours data; 29 EU/UK and 4 ASX movers, 21 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 13 names (5 up, 8 down); 1 were already a Pass A/B row and are recorded as dedupes, and 12 reached a table.
- Biggest US extended-hours move: AGXI PRE_GAP (69.23%).
- Biggest EU/UK move: SF (+10.42%, sweden).
- Biggest ASX move: NXT (+16.68%).
- Biggest APAC/Gulf move: 688203 (+20.02%, china).
- 0 of the 29 EU/UK rows are SETTLED and 29 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 81 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 30 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  VNDA — +39.11%, 3.59% mean absolute daily move over the last 20 completed sessions, 10.9x that average, reference close 4.02 dated 2026-12-08, US access: US-listed, the move now (+39.11%) is larger than the move it follows (+6.22%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  FRAS — +6.74%, 0.90% mean absolute daily move over the last 20 completed sessions, 7.5x that average, reference close 927.00 dated 2026-12-09, US access: none, the move now (+6.74%) is larger than the move it follows (+0.00%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  NXT — +16.68%, 3.42% mean absolute daily move over the last 20 completed sessions, 4.9x that average, reference close 10.37 dated 2026-12-08, US access: none, the move now (+16.68%) is larger than the move it follows (+8.70%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AGXI | NASDAQ | 32.5 | -56.67 | 69.23 | — | 1.4x | n/a | 75.00 | yahoo_chart_daily | 2026-12-08 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VNDA | NASDAQ | 4.27 | 6.22 | 39.11 | — | 10.9x | n/a | 4.02 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-28 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MEI | NYSE | 10.17 | 0.99 | -29.89 | — | 6.3x | n/a | 10.07 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-09 (1d ago) | PRE_GAP | Y | Q2 FY2027 results (reported 2026-12-09): a wider net loss of $21.1m (-$0.59/sh) for the quarter and $32.5m for the half; FY27 adjusted EBITDA guidance cut from $72M-$82M to $67M-$72M on first-half results and inflation, net sales guidance reaffirmed at $1.025B-$1.075B; calendar consensus EPS $0.32 |
| OXM | NYSE | 21.74 | -2.16 | -18.12 | — | 6.0x | 0.4x EPS | 22.22 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-09 (1d ago) | PRE_GAP | Y | Q3 FY2026 results (reported 2026-12-09): net sales $293.8m -4.4% and an adjusted loss of $1.47/sh against the guided $1.20-$1.40 loss, Lilly Pulitzer -17% and Johnny Was -19.2%; FY26 adjusted EPS guidance cut from $1.60-$2.00 to $0.80-$1.00 with net sales $1.42B-$1.44B, plus a three-year Project Catalyst restructuring; calendar consensus EPS $1.30 |
| LAES | NASDAQ | 3.06 | 4.44 | 17.97 | — | 1.4x | n/a | 2.93 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-09-10 (91d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACIU | NASDAQ | 2.05 | 1.99 | 17.56 | — | 4.7x | n/a | 2.01 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BIRK | NYSE | 32.5 | 1.12 | -14.37 | — | 6.4x | n/a | 32.14 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-10 (0d ago) | PRE_GAP | Y | Q4 FY2026 results (reported 2026-12-10): Q4 revenue EUR610M +16% and adj EPS EUR0.49 beat, but FY2027 guidance misses the street - revenue EUR2.53B-2.56B vs EUR2.68B consensus and adj EPS EUR2.15-2.30 vs EUR2.45 consensus; weak US holiday season, clogs concentration and elevated Boston Taupe inventory, up to $200M of buybacks; calendar consensus EPS $0.51 |
| COTY | NYSE | 4.34 | -1.36 | -7.37 | — | 3.9x | n/a | 4.40 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIEN | NYSE | 264.25 | 0.19 | -7.00 | — | 1.5x | n/a | 263.74 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-10 (0d ago) | PRE_GAP | Y | Q4 FY2026 results (reported 2026-12-10): adj EPS $1.89 missed the calendar consensus EPS $1.76 while revenue rose 33.3% at $1.8B; the board authorised a new $5B buyback and guidance and the buyback point to AI buildout demand strength |
| GLUE | NASDAQ | 9.66 | 2.99 | 6.93 | — | 1.8x | n/a | 9.38 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-05 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ROMA | NASDAQ | 4.56 | -1.72 | -6.36 | — | 1.0x | n/a | 4.64 | yahoo_chart_daily | 2026-12-08 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ADBE | NASDAQ | 208.1 | -5.66 | -5.79 | — | 2.7x | n/a | 220.58 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-09 (1d ago) | PRE_GAP | Y | Q4 FY2026 results (reported 2026-12-09): record revenue $6.87B +11% but FY26 ARR of $28.10B grew 9.5%, below the 10.2% ARR guidance; FY2027 revenue guidance $27.90B-$28.10B vs $29.0B consensus and FY27 ARR growth near 3% vs 8.2% consensus; calendar consensus EPS $5.11 |
| AUGO | NASDAQ | 73.67 | 4.93 | -5.62 | — | 1.4x | n/a | 70.21 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-05 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SYM | NASDAQ | 35.59 | -2.63 | -5.06 | — | 1.3x | n/a | 36.55 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-23 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | 10.52 | 7.57 | -4.94 | — | 0.7x | n/a | 9.78 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-06 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSTR | NASDAQ | 70.1 | 8.85 | -3.50 | — | 0.6x | n/a | 64.40 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-29 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 18.71 | 4.82 | -3.29 | — | 0.7x | n/a | 17.85 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-27 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FIG | NYSE | 17.06 | -3.18 | -3.23 | — | 1.1x | n/a | 17.62 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.33 | 12.80 | -3.19 | — | 0.6x | n/a | 4.72 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-24 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CHRN | NASDAQ | 9.22 | -18.04 | -3.15 | — | 0.5x | n/a | 11.25 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-15 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 5.52 | 16.58 | -3.08 | — | 0.5x | n/a | 4.74 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-09 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AYA | NASDAQ | 24.29 | 4.07 | -3.05 | — | 0.7x | n/a | 23.34 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-12 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 46.94 | 4.61 | -2.96 | — | 0.5x | n/a | 44.87 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-10 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 46.63 | 7.72 | -2.96 | — | 0.4x | n/a | 43.29 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-02 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALM | NASDAQ | 7.74 | 6.76 | -2.91 | — | 0.5x | n/a | 7.25 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-12 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CORZ | NASDAQ | 11.84 | 6.38 | -2.87 | — | 0.6x | n/a | 11.13 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-05 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 100.11 | 8.19 | -2.83 | — | 0.3x | n/a | 92.53 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-12 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXK | NYSE | 7.42 | 3.92 | -2.83 | — | 0.7x | n/a | 7.14 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-09 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 14.29 | 7.04 | -2.81 | — | 0.4x | n/a | 13.35 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-05 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAOI | NASDAQ | 37.02 | 5.10 | -2.76 | — | 0.4x | n/a | 35.23 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-05 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 7.55 | 14.74 | -2.65 | — | 0.4x | n/a | 6.58 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-02 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 57.55 | 3.97 | -2.58 | — | 0.6x | n/a | 55.35 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-29 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 12.5 | 7.30 | -2.54 | — | 0.5x | n/a | 11.65 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-10 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SSRM | NASDAQ | 26.63 | 5.84 | -2.48 | — | 0.8x | n/a | 25.16 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-03 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DYN | NASDAQ | 18.71 | 6.73 | -2.46 | — | 0.8x | n/a | 17.53 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-05 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SNDK | NASDAQ | 93.42 | 4.26 | -2.45 | — | 0.4x | n/a | 89.60 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-29 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COIN | NASDAQ | 107.39 | 8.84 | -2.45 | — | 0.5x | n/a | 98.67 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-29 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 19.6 | 6.75 | -2.45 | — | 0.4x | n/a | 18.36 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 325.98 | 3.03 | -2.39 | — | 0.5x | n/a | 316.38 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-12 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PPTA | NASDAQ | 18.52 | 4.40 | -2.38 | — | 0.7x | n/a | 17.74 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-13 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 437.85 | 4.51 | -2.36 | — | 0.4x | n/a | 418.96 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-03 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RVMD | NASDAQ | 185.34 | 5.24 | -2.34 | — | 0.9x | n/a | 176.11 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 35.64 | 4.30 | -2.33 | — | 0.4x | n/a | 34.17 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-27 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LIME | NASDAQ | 15.91 | -3.05 | 2.33 | — | 0.6x | n/a | 16.41 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-03 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MAAS | NASDAQ | 14.92 | 5.00 | -2.31 | — | 0.4x | n/a | 14.21 | yahoo_chart_daily | 2026-12-08 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 191.72 | 1.46 | -2.28 | — | 0.5x | n/a | 188.97 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-21 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 18.88 | 10.09 | -2.28 | — | 0.5x | n/a | 17.15 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 108.51 | 1.55 | -2.28 | — | 0.5x | n/a | 106.85 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-27 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 11.19 | 6.02 | -2.26 | — | 0.4x | n/a | 10.56 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-06 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABSI | NASDAQ | 10.63 | 4.63 | -2.26 | — | 0.4x | n/a | 10.16 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-12 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HOOD | NASDAQ | 74.35 | 7.16 | -2.25 | — | 0.6x | n/a | 69.38 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-27 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 315.12 | 5.56 | -2.23 | — | 0.4x | n/a | 298.52 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-22 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 316.37 | 1.39 | 2.17 | — | 0.6x | n/a | 312.04 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-09 (1d ago) | PRE_GAP | Y | Q4 FY2026 results (reported 2026-12-09): revenue $35.4B +97% and non-GAAP EPS $3.91 beat the calendar consensus EPS $3.45, AI semiconductor revenue $22.3B +245%; Q1 FY2027 revenue guidance of about $38.7B (+100% yoy) with Q1 AI semiconductor revenue expected at $26.0B, and the fiscal 2027 AI revenue outlook raised to $125B; quarterly dividend announced |
| BLSH | NYSE | 21.67 | 4.13 | -2.17 | — | 0.4x | n/a | 20.81 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-18 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 118.47 | 1.43 | 2.15 | — | 0.4x | n/a | 116.80 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-10 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 537.92 | 4.70 | -2.14 | — | 0.4x | n/a | 513.79 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-27 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 114.58 | 2.89 | -2.12 | — | 0.7x | n/a | 111.36 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-22 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAMT | NASDAQ | 87.5 | -8.84 | -2.11 | — | 0.5x | n/a | 95.98 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLNC | NASDAQ | 5.475 | 6.52 | -2.10 | — | 0.3x | n/a | 5.14 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-23 (17d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 143.6 | 2.78 | -2.05 | — | 0.5x | n/a | 139.71 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-28 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1357.8 | 4.50 | -2.05 | — | 0.4x | n/a | 1299.29 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-29 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 106.02 | 10.22 | -2.05 | — | 0.3x | n/a | 96.19 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-12 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QCOM | NASDAQ | 160.97 | 2.72 | -2.04 | — | 0.7x | n/a | 156.70 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-04 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 63.79 | 4.88 | -2.02 | — | 0.3x | n/a | 60.82 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-10-22 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RACE | NYSE | 413.25 | 0.73 | -2.01 | — | 1.3x | n/a | 410.25 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-11-03 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 153.88 | 4.83 | -2.00 | — | 0.4x | n/a | 146.79 | yahoo_chart_daily | 2026-12-08 | US-listed | 2026-12-01 (9d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SITM | NASDAQ | 6.02 | -1.96 | — | 1.0x | n/a | 133.64 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 11.03 | -1.96 | — | 1.7x | n/a | 6.89 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 7.49 | -1.94 | — | 1.1x | n/a | 41.77 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KRMN | NYSE | 11.55 | 1.91 | — | 2.3x | n/a | 30.55 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 11.11 | -1.89 | — | 1.8x | n/a | 665.15 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| HCA | NYSE | 1.98 | 1.86 | — | 0.9x | n/a | 466.82 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 8.99 | -1.85 | — | 1.7x | n/a | 9.90 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 9.83 | 1.85 | — | 1.5x | n/a | 8.85 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 2.98 | -1.82 | — | 1.0x | n/a | 179.89 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| VAC | NYSE | 10.50 | 1.80 | — | 4.5x | n/a | 109.19 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 4.56 | -1.80 | — | 0.8x | n/a | 557.22 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TEAM | NASDAQ | -4.26 | -1.77 | — | 1.9x | n/a | 139.53 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RMBS | NASDAQ | 4.34 | -1.76 | — | 1.0x | n/a | 78.53 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MCHP | NASDAQ | 3.94 | -1.76 | — | 1.0x | n/a | 58.60 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| INOD | NASDAQ | 5.26 | -1.73 | — | 1.2x | n/a | 30.21 | yahoo_chart_daily | 2026-12-08 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SF | sweden | OMXSTO | 7.58 | +10.42 | SEK | 6.3x | n/a | 6.87 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-10-23 (48d ago) | N | Divestment of the North American games portfolio to Embracer's DECA Games for SEK311m (about $30m) plus a strategic review; CEO Marcus Jacobs to concentrate resources on six core franchises and cut debt; special call 2026-12-10 |
| HUNT | norway | OSL | 25.9 | +9.28 | NOK | 2.0x | n/a | 23.70 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2024-05-30 (924d ago) | — | no catalyst lookup (outside the per-run budget) |
| OVS | italy | MIL | 5.57 | -6.93 | EUR | 6.0x | n/a | 5.99 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-09-23 (78d ago) | — | no catalyst lookup (outside the per-run budget) |
| FRAS | uk | LSE | 989.5 | +6.74 | GBX | 7.5x | n/a | 927.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-12-10 (0d ago) | Y | H1 FY2027 results (reported 2026-12-10): revenue +6.2% at GBP2.70bn for the 26 weeks to Oct 25 and adjusted PBT GBP380.7m +30.9%; FY2027 adjusted pretax profit guidance reinstated at GBP600m-GBP650m vs GBP538m made last financial year; Hugo Boss consolidated from Oct 23 and Panmure Liberum appointed for up to GBP33.3m of buybacks |
| BFG | italy | MIL | 8.34 | +5.84 | EUR | 3.4x | n/a | 7.88 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| XVIVO | sweden | OMXSTO | 195.9 | -5.73 | SEK | 3.3x | n/a | 207.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-10-22 (49d ago) | N | New public short seller Newtyn Management entered the Swedish short-position register on 2026-12-10; six short sellers now and 8.93% of capital shorted; no company announcement |
| AKER | norway | OSL | 1006 | -5.09 | NOK | 4.2x | n/a | 1060.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | US line (OTC:AKRBF) | 2022-08-17 (1576d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 28.4 | -4.70 | EUR | 2.0x | n/a | 29.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 106.2 | +4.32 | EUR | 0.9x | n/a | 101.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-05 (35d ago) | N | Long-term agreement with a major US hyperscaler to invest more than $400M in AT&S IC substrate capacity at Kulim and Chongqing, with access to Leoben capacity and a seven-year purchase commitment; announced 2026-12-10 |
| OCDO | uk | LSE | 306.6 | +4.29 | GBX | 1.9x | n/a | 294.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-07-16 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| NEX | france | EURONEXT | 102.8 | +4.26 | EUR | 1.3x | n/a | 98.60 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-07-29 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| PUUILO | finland | OMXHEX | 17.3 | +4.22 | EUR | 3.8x | n/a | 16.60 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-09-10 (91d ago) | — | no catalyst lookup (outside the per-run budget) |
| INVP | uk | LSE | 559 | -4.20 | GBX | 2.9x | n/a | 583.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-19 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| BYGGP | sweden | OMXSTO | 39.8 | +4.19 | SEK | 4.4x | n/a | 38.20 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2022-02-24 (1750d ago) | — | no catalyst lookup (outside the per-run budget) |
| NOBI | sweden | OMXSTO | 13.48 | +4.09 | SEK | 2.0x | n/a | 12.95 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-04 (36d ago) | N | no fresh catalyst found - no company announcement and no fresh headline in the last three days; the Q3 2026 interim report was published on 2026-11-04 |
| SRP | uk | LSE | 280.4 | -4.04 | GBX | 2.7x | n/a | 292.20 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-08-06 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| DAE | switzerland | SIX | 125 | -3.99 | CHF | 4.2x | n/a | 130.20 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-07-23 (140d ago) | — | no catalyst lookup (outside the per-run budget) |
| TOR | poland | GPW | 61.5 | +3.89 | PLN | 1.5x | n/a | 59.20 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-12 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| NGS | norway | OSL | 27.49 | +3.74 | NOK | n/a | n/a | 26.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| NCOD | norway | OSL | 20.7 | -3.72 | NOK | 1.4x | n/a | 21.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2025-02-13 (665d ago) | — | no catalyst lookup (outside the per-run budget) |
| CPS | poland | GPW | 12.685 | +3.64 | PLN | 2.8x | n/a | 12.24 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-18 (22d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 120.5 | -3.60 | PLN | 1.3x | n/a | 125.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-27 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| AF | france | EURONEXT | 15.13 | +3.56 | EUR | 2.4x | n/a | 14.61 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-05 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| PGE | poland | GPW | 16.11 | -3.53 | PLN | 1.6x | n/a | 16.70 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-24 (16d ago) | — | no catalyst lookup (outside the per-run budget) |
| LXS | germany | XETR | 11.45 | -3.46 | EUR | 1.7x | n/a | 11.86 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-05 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| EVD | germany | XETR | 70.75 | +3.21 | EUR | 2.6x | n/a | 68.55 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-13 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| OPTIMA | greece | ATHEX | 16.5 | +3.12 | EUR | 2.0x | n/a | 16.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | none | 2026-11-11 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| CAP | france | EURONEXT | 126.2 | -3.00 | EUR | 2.0x | n/a | 130.10 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | US line (OTC:MHEYF) | 2026-07-30 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| NESTE | finland | OMXHEX | 22.37 | -2.99 | EUR | 1.8x | n/a | 23.06 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | live | US line (OTC:NTOIF) | 2026-12-10 (0d ago) | Y | Q4 FY2026 profit update (reported 2026-12-10): core profit for Q4 fell below expectations, a company poll had analysts expecting EUR308m of Q4 EBITDA, and 600 jobs are to be cut; the CEO says current financial performance is not sustainable, with renewable-products sales margin still the pressure point |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NXT | ASX | 12.1 | +16.68 | AUD | 4.9x | n/a | 10.37 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | none | 2026-08-27 (105d ago) | — | no catalyst lookup (outside the per-run budget) |
| SRL | ASX | 14.05 | +12.94 | AUD | 1.8x | n/a | 12.44 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | none | 2026-09-07 (94d ago) | N | Proposed US relocation and Nasdaq listing for the scandium developer; the shares jumped 15.51%, closing at A$14.37, on the plan |
| LLC | ASX | 1.72 | +8.86 | AUD | 2.0x | n/a | 1.58 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | none | 2026-08-16 (116d ago) | N | Starwood Capital emerged as one of two private-equity suitors for control of Lendlease as the company faces more than $4bn of debt and falling bond prices; BlackRock also disclosed a 5.87% initial substantial holding |
| ELV | ASX | 2.97 | +8.79 | AUD | 1.9x | n/a | 2.73 | yahoo_chart_daily | 2026-12-08 | 2026-12-10 | settled | none | 2026-08-27 (105d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 688203 | china | SSE | 20.74 | +20.02 | CNY | 2.6x | n/a | 17.28 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2024-08-12 (850d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300859 | china | SZSE | 24.53 | +20.01 | CNY | 5.6x | n/a | 20.44 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2025-04-28 (591d ago) | — | no catalyst lookup (outside the per-run budget) |
| ODYSSEY | india | BSE | 55.8 | +20.00 | INR | 6.6x | n/a | 46.50 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688797 | china | SSE | 212.16 | +20.00 | CNY | 3.5x | n/a | 176.80 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HPL | india | NSE | 288.4 | +20.00 | INR | 9.5x | n/a | 240.34 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2024-11-11 (759d ago) | N | no fresh catalyst found - the stock hit the 20% upper circuit at INR288.40 on momentum buying with no fresh company announcement |
| ABMKNO | india | NSE | 170.59 | +19.87 | INR | 8.0x | n/a | 142.31 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CSMI | indonesia | IDX | 202 | +16.09 | IDR | 2.3x | n/a | 174.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| VOKS | indonesia | IDX | 675 | +15.38 | IDR | 1.5x | n/a | 585.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GSMF | indonesia | IDX | 78 | +13.04 | IDR | 4.5x | n/a | 69.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| STI | thailand | SET | 1.08 | -12.20 | THB | 4.3x | n/a | 1.23 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BE8 | thailand | SET | 4.1 | +12.02 | THB | 4.1x | n/a | 3.66 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-05-08 (216d ago) | N | no fresh catalyst found - no company announcement is listed on the SET news feed for the +12.02% session |
| RBF | thailand | SET | 5.2 | +8.33 | THB | 3.7x | n/a | 4.80 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-06 (34d ago) | N | Kasikorn Securities sees strong buying in the F&B sector with RBF still a laggard; it expects a recovery in Q4/69 profit and a high dividend yield; no company announcement |
| 4147 | ksa | TADAWUL | 7.2 | +7.46 | SAR | 2.6x | n/a | 6.70 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-08-10 (122d ago) | — | no catalyst lookup (outside the per-run budget) |
| C6L | singapore | SGX | 6.74 | +6.48 | SGD | 4.9x | n/a | 6.33 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-11 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4020 | ksa | TADAWUL | 15 | +5.93 | SAR | 4.1x | n/a | 14.16 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-11 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| 1214 | ksa | TADAWUL | 8.8 | +5.77 | SAR | 4.3x | n/a | 8.32 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-02 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| EB5 | singapore | SGX | 2.46 | -5.02 | SGD | 1.5x | n/a | 2.59 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-08-13 (119d ago) | — | no catalyst lookup (outside the per-run budget) |
| SPG | newzealand | NZX | 1.065 | +3.40 | NZD | 2.7x | n/a | 1.03 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-11-25 (15d ago) | — | no catalyst lookup (outside the per-run budget) |
| SUM | newzealand | NZX | 5.7 | -3.39 | NZD | 1.4x | n/a | 5.90 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-08-26 (106d ago) | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 4.85 | -3.00 | SGD | 0.6x | n/a | 5.00 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-08-12 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| CHI | newzealand | NZX | 3.12 | +2.63 | NZD | 2.2x | n/a | 3.04 | yahoo_chart_daily | 2026-12-08 | 2026-12-09 | settled | none | 2026-08-27 (105d ago) | — | no catalyst lookup (outside the per-run budget) |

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
- yahoo_calls: 148 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=136 mismatch=0 unverified=2 stale_reference=0
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 106, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.48pp (expected on a live market)
- rows_dropped_stale_ref: 0 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- cross_region_rows_dropped: ['NEM@germany'] (the same name on a US venue and a foreign venue - the US row is kept so the name appears exactly once)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=5 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "AGXI", "tv": 69.231, "yahoo": 63.077, "delta": 6.154, "yahoo_asof": "08:18"}, {"symbol": "VNDA", "tv": 39.11, "yahoo": 42.389, "delta": 3.279, "yahoo_asof": "08:19"}]
- markets_with_lt5_rows: ['germany:egreater=3', 'france:egreater=2', 'france:less=2', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=1', 'italy:less=1', 'switzerland:egreater=0', 'switzerland:less=2', 'spain:egreater=0', 'spain:less=0', 'norway:less=3', 'denmark:egreater=1', 'denmark:less=2', 'finland:egreater=1', 'finland:less=3', 'poland:less=2', 'austria:egreater=1', 'austria:less=0', 'greece:egreater=1', 'greece:less=0', 'singapore:egreater=1', 'singapore:less=3', 'newzealand:egreater=2', 'newzealand:less=1', 'ksa:less=3']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=13 deduped_against_pass_a_b=1 published=12 (up=5 down=8)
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
- bod_no_extended_hours: 160 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 5 US + 6 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 6 US + 5 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=156) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 1 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "BIRK", "screener": "2026-08-13", "calendar": "2026-12-10"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 8, calendar 0, asx 0, screener 112. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 1 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 20 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 105d | 0 | 0 |
| austria | 1 | 0 | 35d | 0 | 0 |
| china | 3 | 1 | 850d | 0 | 0 |
| finland | 2 | 0 | 91d | 1 | 1 |
| france | 3 | 0 | 133d | 0 | 0 |
| germany | 3 | 1 | 35d | 0 | 1 |
| greece | 1 | 0 | 29d | 0 | 1 |
| india | 3 | 2 | 759d | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 2 | 1 | 78d | 0 | 0 |
| ksa | 3 | 0 | 38d | 0 | 1 |
| newzealand | 3 | 0 | 105d | 0 | 1 |
| norway | 4 | 1 | 924d | 0 | 0 |
| poland | 4 | 0 | 22d | 0 | 4 |
| singapore | 3 | 0 | 119d | 0 | 1 |
| sweden | 4 | 0 | 49d | 0 | 0 |
| switzerland | 1 | 0 | 140d | 0 | 0 |
| thailand | 3 | 1 | 216d | 0 | 0 |
| uk | 4 | 0 | 126d | 1 | 2 |
| us | 66 | 3 | 36d | 6 | 21 |
- earnings_tiers: fresh=2 near=4 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 25 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'norway': 4, 'italy': 2, 'uk': 4, 'germany': 4, 'austria': 1, 'france': 3, 'finland': 2, 'switzerland': 1, 'poland': 4, 'greece': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'china': 3, 'india': 3, 'indonesia': 3, 'thailand': 3, 'ksa': 3, 'singapore': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — SMDS.L: the reference close could not be resolved (429 or a bad body)
  2. yahoo_chart_api.symbol_missing — CBF-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (CBF-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-10 candidates=502 amc_reactions=0 pre_gaps=66 eu_reactions=27 asx_reactions=4 apac_reactions=20 catalyst_lookups=17 bod=160 pass_b2_candidates=13 pass_b2_dedup=1 pass_b2_published=12 earnings_calendar_rows=156 earnings_tiers_fresh=2 earnings_tiers_near=4 earnings_field_stale_rows=1 earnings_dates_catalog=8 earnings_dates_asx=0 asx_ann_rows=1 rows_dropped_stale_ref=0 rows_dropped_unresolved_ref=2 degraded_sources=2`
