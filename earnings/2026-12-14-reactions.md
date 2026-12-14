# Earnings reaction scanner — 2026-12-14

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-14 08:10:02 Mon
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

- 0 AMC reactions, 38 pre-market gaps, 224 without extended-hours data; 30 EU/UK and 4 ASX movers, 18 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 9 names (6 up, 3 down); 2 were already a Pass A/B row and are recorded as dedupes, and 7 reached a table.
- Biggest US extended-hours move: FISN PRE_GAP (21.76%).
- Biggest EU/UK move: IQMX (+19.69%, finland).
- Biggest ASX move: SRL (+22.12%).
- Biggest APAC/Gulf move: PEACE (+28.57%, thailand).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 53 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 33 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  KODK — +13.97%, 2.06% mean absolute daily move over the last 20 completed sessions, 6.8x that average, reference close 8.09 dated 2026-12-10, US access: US-listed, the move now (+13.97%) is larger than the move it follows (+1.73%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  ARG — -14.08%, 0.73% mean absolute daily move over the last 20 completed sessions, 19.4x that average, reference close 71.00 dated 2026-12-11, US access: none, the move now (-14.08%) is larger than the move it follows (+0.42%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  MGH — +14.29%, 2.83% mean absolute daily move over the last 20 completed sessions, 5.0x that average, reference close 3.36 dated 2026-12-10, US access: none, the move now (+14.29%) is larger than the move it follows (-1.18%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FISN | NASDAQ | 5.1 | 51.79 | -21.76 | — | 1.7x | n/a | 3.36 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-12-02 (12d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KODK | NYSE | 8.23 | 1.73 | 13.97 | — | 6.8x | n/a | 8.09 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-03 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORKA | NASDAQ | 94.07 | -0.69 | 13.62 | — | 5.5x | n/a | 94.72 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-09 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRMD | NASDAQ | 5.31 | 2.12 | 12.97 | — | 3.8x | n/a | 5.20 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-12 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSQL | NASDAQ | 4.81 | 7.85 | 10.81 | — | 1.4x | n/a | 4.46 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-06 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BHF | NASDAQ | 26.835 | -15.90 | 9.00 | — | 2.1x | n/a | 31.91 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMY | NYSE | 59.9 | -1.80 | -8.12 | — | 4.8x | n/a | 61.00 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-29 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| METC | NASDAQ | 5.55 | -0.72 | 6.13 | — | 1.1x | n/a | 5.59 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-03 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TK | NYSE | 13.24 | -5.36 | 5.89 | — | 5.1x | n/a | 13.99 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-11 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PRM | NYSE | 28.25 | 4.63 | 5.88 | — | 2.2x | n/a | 27.00 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VNDA | NASDAQ | 5.82 | 3.65 | -5.00 | — | 1.0x | n/a | 5.62 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-28 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INVX | NYSE | 21.15 | -7.16 | -4.96 | — | 2.0x | n/a | 22.78 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-29 (46d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIR | NASDAQ | 10 | -3.66 | 4.60 | — | 1.7x | n/a | 10.38 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-04 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SVV | NYSE | 9.5 | 5.32 | 4.53 | — | 1.8x | n/a | 9.02 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HROW | NASDAQ | 35.6 | 4.86 | -4.16 | — | 1.5x | n/a | 33.95 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-09 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LNC | NYSE | 34.22 | -4.84 | 3.89 | — | 2.0x | n/a | 35.96 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PFG | NASDAQ | 89.64 | -8.63 | 3.84 | — | 1.9x | n/a | 98.11 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-26 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BA | NYSE | 159.87 | 1.16 | -3.83 | — | 2.3x | n/a | 158.04 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-27 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CTY | NASDAQ | 24.13 | -7.41 | 3.65 | — | 0.5x | n/a | 26.06 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-23 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 121.64 | 4.68 | -3.54 | — | 0.7x | n/a | 116.20 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-10 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AUGO | NASDAQ | 70.42 | 3.97 | -3.27 | — | 0.8x | n/a | 67.73 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARHS | NASDAQ | 10.645 | 4.26 | 3.24 | — | 1.1x | n/a | 10.21 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ESLT | NASDAQ | 791.51 | 3.85 | 3.03 | — | 1.3x | n/a | 762.20 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-17 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACHC | NASDAQ | 33.26 | -4.07 | 2.98 | — | 1.1x | n/a | 34.67 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-04 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IMNM | NASDAQ | 16.41 | -5.91 | 2.93 | — | 0.8x | n/a | 17.44 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-09 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 255.83 | 6.96 | 2.90 | — | 0.5x | n/a | 239.19 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-04 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 149.03 | 8.98 | 2.73 | — | 0.5x | n/a | 136.75 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-02 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GE | NYSE | 346.19 | 3.34 | -2.68 | — | 1.5x | n/a | 335.00 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-20 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XPRO | NYSE | 11.3 | -6.69 | 2.65 | — | 1.2x | n/a | 12.11 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-03 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCCO | NYSE | 143.75 | -0.35 | -2.50 | — | 0.8x | n/a | 144.25 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-21 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 684.93 | -0.99 | 2.49 | — | 0.7x | n/a | 691.76 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-28 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TGTX | NASDAQ | 64.7 | -4.18 | 2.24 | — | 0.8x | n/a | 67.52 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-09 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VCEL | NASDAQ | 61.55 | 3.41 | 2.11 | — | 1.3x | n/a | 59.52 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCS | NYSE | 30.37 | 3.90 | 2.07 | — | 0.9x | n/a | 29.23 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PBT | NYSE | 27.68 | -5.91 | 2.06 | — | 0.8x | n/a | 29.42 | yahoo_chart_daily | 2026-12-10 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HBAN | NASDAQ | 12.64 | -6.65 | 2.06 | — | 1.2x | n/a | 13.54 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-10-22 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTAM | NYSE | 10.29 | 3.63 | 2.04 | — | 0.9x | n/a | 9.93 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-04 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AFRM | NASDAQ | 66.17 | 7.35 | 2.01 | — | 0.7x | n/a | 61.64 | yahoo_chart_daily | 2026-12-10 | US-listed | 2026-11-05 (39d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SEI | NYSE | -4.53 | 1.96 | — | 0.9x | n/a | 63.99 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 2.54 | 1.94 | — | 0.5x | n/a | 145.17 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KARD | NASDAQ | -7.63 | 1.94 | — | 1.7x | n/a | 12.85 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PBF | NYSE | -5.47 | 1.92 | — | 2.3x | n/a | 59.56 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MGY | NYSE | -5.97 | 1.89 | — | 4.0x | n/a | 22.45 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IOND | NASDAQ | -5.26 | -1.89 | — | 1.1x | n/a | 54.60 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FRO | NYSE | -6.48 | -1.88 | — | 2.7x | n/a | 47.84 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CNQ | NYSE | -5.10 | 1.88 | — | 3.0x | n/a | 46.64 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| HAFN | NYSE | -7.14 | -1.87 | — | 3.8x | n/a | 9.80 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 0.43 | 1.70 | — | 0.1x | n/a | 96.76 | yahoo_chart_daily | 2026-12-10 | US-listed | — | Q4 2026 results, report date today (Nasdaq earnings calendar; no headline lookup), consensus EPS $1.56 |
| MSI | NYSE | 0.80 | -1.64 | — | 0.9x | n/a | 544.66 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PTRN | NASDAQ | -4.71 | 1.63 | — | 1.2x | n/a | 21.21 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| Z | NASDAQ | 3.59 | 1.63 | — | 1.5x | n/a | 28.45 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NOW | NYSE | -5.50 | 1.52 | — | 2.2x | n/a | 79.95 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TRMD | NASDAQ | -6.01 | -1.52 | — | 2.9x | n/a | 37.77 | yahoo_chart_daily | 2026-12-10 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IQMX | finland | OMXHEX | 9.36 | +19.69 | EUR | 3.5x | n/a | 7.82 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-05 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| A3M | spain | BME | 5.36 | -15.32 | EUR | 15.7x | n/a | 6.33 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2025-07-23 (509d ago) | N | Cash dividend of EUR 0.83 per share on 2026 results goes ex today (ex-date 2026-12-14, payment 2026-12-16, approved at the extraordinary general meeting of 2026-11-18) - the fall is the ex-dividend adjustment on the EUR 6.33 close |
| ARG | france | EURONEXT | 61 | -14.08 | EUR | 19.4x | n/a | 71.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-07-20 (147d ago) | N | Exceptional EUR 11.00 per share distribution goes ex today (ex-date 2026-12-14, payment 2026-12-16) in the WDP cross-border merger announced 2026-12-04 - the fall is the ex-distribution adjustment on the EUR 71.00 close, not a change in the business |
| BTS_B | sweden | OMXSTO | 319 | +13.52 | SEK | 9.6x | n/a | 281.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-06 (38d ago) | Y | Press release (2026-12-14): BTS Group expects AI enablement and implementation revenue above USD 23m in Q1 2027 after a significant increase in order intake |
| PUM | germany | XETR | 20.03 | -12.76 | EUR | 7.1x | n/a | 22.96 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-10-30 (45d ago) | Y | Profit warning (2026-12-14): the 2026 operating loss will exceed the prior guidance range of -EUR 80m to -EUR 130m after an approx. EUR 30m receivables impairment tied to payment problems at a North American licensing partner |
| YSN | germany | XETR | 285 | +10.68 | EUR | 3.7x | n/a | 257.50 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-08-13 (123d ago) | — | no catalyst lookup (outside the per-run budget) |
| HEM | sweden | OMXSTO | 52 | +9.52 | SEK | 2.3x | n/a | 47.48 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-12-14 (0d ago) | Y | Hemnet Group AB reports unaudited sales results for the month and year to date ended November 2026 (reported 2026-12-14): net sales SEK 90.3m vs SEK 121.6m (-26% y/y), revenue per paid listing +11% to SEK 9,227 |
| PXM | poland | GPW | 7.26 | +8.04 | PLN | 4.0x | n/a | 6.72 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-23 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| DYVOX | sweden | OMXSTO | 82.3 | +7.09 | SEK | 5.1x | n/a | 76.85 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-10-21 (54d ago) | N | no fresh catalyst found (latest company release 2026-11-24: Allbright diversity award; no company news in the window) |
| GIL | germany | XETR | 24.1 | -6.95 | EUR | 2.2x | n/a | 25.90 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| GPP | poland | GPW | 58.5 | +6.95 | PLN | 4.6x | n/a | 54.70 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-17 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| GXI | germany | XETR | 36.34 | +6.69 | EUR | 2.7x | n/a | 34.06 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-10-30 (45d ago) | N | Portfolio reset: about EUR 1.4bn of net inflow from the plastics and Centor disposals, a new CEO from 2027-01-01 and the SDAX return on 2026-12-21 (STOXX decision 2026-12-03, DZ Bank note 2026-12-08) |
| CLAV | sweden | OMXSTO | 6.87 | +6.68 | SEK | 1.7x | n/a | 6.44 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-12 (32d ago) | N | 20 MSEK order from an existing defence customer for Clavister CyberArmour (2026-12-10) |
| CENER | belgium | EURONEXT | 19.3 | -6.49 | EUR | 3.3x | n/a | 20.64 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-08-04 (132d ago) | — | no catalyst lookup (outside the per-run budget) |
| IWS | norway | OSL | 67.4 | +6.31 | NOK | 3.9x | n/a | 63.40 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-20 (24d ago) | N | Charter backlog build-up continues: 435 new charter days secured, backlog +EUR 22m (+18%) and 98% commercial utilisation expected for 2026 (release 2026-12-03); SEB lifted its target to NOK 77 and reiterated Buy (2026-12-08) |
| EYDAP | greece | ATHEX | 11.64 | -6.13 | EUR | 3.1x | n/a | 12.40 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-09-24 (81d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENS | switzerland | SIX | 83.7 | +5.95 | CHF | 2.6x | n/a | 79.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-08-19 (117d ago) | — | no catalyst lookup (outside the per-run budget) |
| TITC | belgium | EURONEXT | 41.12 | -5.90 | EUR | 4.9x | n/a | 43.70 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-05 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| AKTR | greece | ATHEX | 7.59 | -5.71 | EUR | 3.2x | n/a | 8.05 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| PPC | greece | ATHEX | 20.94 | -5.59 | EUR | 4.3x | n/a | 22.18 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-16 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| PHM | spain | BME | 51.7 | -5.31 | EUR | 2.7x | n/a | 54.60 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-10-29 (46d ago) | N | no fresh catalyst found (CNMV filings in the window show only the monthly buyback notification of 2026-12-01 and a Zepzelca regulatory update; no dated headline explains the fall) |
| OPL | poland | GPW | 17.98 | +5.24 | PLN | 4.5x | n/a | 17.09 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-10-26 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 24.6 | -5.02 | EUR | 1.3x | n/a | 25.90 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-09-03 (102d ago) | — | no catalyst lookup (outside the per-run budget) |
| METK | greece | ATHEX | 8.909 | -4.95 | EUR | 4.2x | n/a | 9.37 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| ZEG | uk | LSE | 1962 | +4.58 | GBX | 4.3x | n/a | 1876.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-17 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| MRB | poland | GPW | 13.7 | +4.34 | PLN | 1.8x | n/a | 13.13 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-20 (24d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 15.45 | +4.04 | NOK | 2.0x | n/a | 14.85 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-26 (18d ago) | N | Deputy CEO appointed (2026-12-14); the NOK 10m buyback launched on 2026-12-04 closed with 684,372 shares bought (2026-12-11) |
| LUVE | italy | MIL | 65.2 | +3.99 | EUR | 1.8x | n/a | 62.70 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-11-12 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| FRAS | uk | LSE | 1071 | +3.98 | GBX | 2.8x | n/a | 1030.00 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | none | 2026-12-10 (4d ago) | — | no catalyst lookup (outside the per-run budget) |
| AMP | italy | MIL | 12.96 | +3.80 | EUR | 2.1x | n/a | 12.48 | yahoo_chart_daily | 2026-12-11 | 2026-12-14 | live | US line (OTC:AMLTF) | 2026-10-29 (46d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SRL | ASX | 17.17 | +22.12 | AUD | 2.9x | n/a | 14.06 | yahoo_chart_daily | 2026-12-10 | 2026-12-14 | settled | none | 2026-09-07 (98d ago) | N | FIRB approval for the proposed US redomiciliation and Nasdaq listing extended the scandium developer's December rally (approval announced 2026-12-11, IBTimes AU 2026-12-13) |
| MGH | ASX | 3.84 | +14.29 | AUD | 5.0x | n/a | 3.36 | yahoo_chart_daily | 2026-12-10 | 2026-12-14 | settled | none | — | N | Unsolicited, non-binding indicative proposal of A$4.25 per share in cash from an entity associated with chief executive Wes Maas to buy the 49.86% of MAAS Group he does not own (announcement 2026-12-13) |
| BMN | ASX | 4.16 | +12.43 | AUD | 4.4x | n/a | 3.70 | yahoo_chart_daily | 2026-12-10 | 2026-12-14 | settled | none | 2026-09-23 (82d ago) | — | no catalyst lookup (outside the per-run budget) |
| VUL | ASX | 1.275 | +10.87 | AUD | 2.3x | n/a | 1.15 | yahoo_chart_daily | 2026-12-10 | 2026-12-14 | settled | none | 2026-09-08 (97d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PEACE | thailand | SET | 2.16 | +28.57 | THB | 7.9x | n/a | 1.68 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NEST | indonesia | IDX | 342 | +24.82 | IDR | 6.0x | n/a | 274.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300977 | china | SZSE | 20.98 | +20.02 | CNY | 3.7x | n/a | 17.48 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2024-08-30 (836d ago) | — | no catalyst lookup (outside the per-run budget) |
| 301287 | china | SZSE | 52.98 | +20.00 | CNY | 4.0x | n/a | 44.15 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300258 | china | SZSE | 10.2 | +20.00 | CNY | 3.9x | n/a | 8.50 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-08-25 (111d ago) | — | no catalyst lookup (outside the per-run budget) |
| MODTHREAD | india | NSE | 57.74 | +19.99 | INR | 4.8x | n/a | 48.12 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SNLK | indonesia | IDX | 156 | +19.08 | IDR | 5.2x | n/a | 131.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CNT | thailand | SET | 2.02 | +18.13 | THB | 3.1x | n/a | 1.71 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 62 | +14.18 | SAR | 2.0x | n/a | 54.30 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PRI | thailand | SET | 2.86 | -13.86 | THB | 4.1x | n/a | 3.32 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| THL | newzealand | NZX | 3 | +12.78 | NZD | 5.0x | n/a | 2.66 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-08-24 (112d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4220 | ksa | TADAWUL | 6.61 | -7.94 | SAR | 4.8x | n/a | 7.18 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AWX | singapore | SGX | 4.75 | +5.79 | SGD | 1.1x | n/a | 4.49 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-08-12 (124d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4280 | ksa | TADAWUL | 12.53 | -4.71 | SAR | 3.6x | n/a | 13.15 | yahoo_chart_daily | 2026-12-13 | 2026-12-14 | settled | none | 2026-08-06 (130d ago) | — | no catalyst lookup (outside the per-run budget) |
| U96 | singapore | SGX | 6.07 | +3.94 | SGD | 3.1x | n/a | 5.84 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-08-12 (124d ago) | N | Sembcorp to pay USD 441m for a 33% interest in B.Grimm Power units to serve Thailand's AI-driven power build-out, plus an over-USD 100m Wilton land revaluation gain (2026-12-14) |
| SCL | newzealand | NZX | 6.55 | +3.64 | NZD | 2.7x | n/a | 6.32 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-08-25 (111d ago) | N | no fresh catalyst found (no company announcement in the window; the NZX 50 rose 0.88% on 2026-12-14) |
| H22 | singapore | SGX | 1.71 | +3.64 | SGD | 1.7x | n/a | 1.65 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-08-12 (124d ago) | N | Strategy overhaul interview (The Edge Malaysia, 2026-12-14): new chief executive Francis Yuen is rebuilding the group around a five-year plan after weak China home-appliance demand |
| FCG | newzealand | NZX | 5.37 | -3.59 | NZD | 2.2x | n/a | 5.57 | yahoo_chart_daily | 2026-12-10 | 2026-12-13 | settled | none | 2026-03-23 (266d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 11 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 119 | yahoo_429: 0 | yahoo_errors: 3 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=105 mismatch=1 unverified=3 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 75, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.17pp (expected on a live market)
- cross_check mismatches: [{"region": "indonesia", "symbol": "VOKS.JK", "tv": 15.385, "yahoo": 0.0, "delta": 15.385, "ref_delta_pct": -13.333, "tv_implied_ref": 585.0, "yahoo_ref": 675.0, "yahoo_date": "2026-12-10", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 3 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=6 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['uk:egreater=3', 'uk:less=3', 'france:egreater=4', 'france:less=2', 'netherlands:egreater=1', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=3', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:less=0', 'switzerland:egreater=3', 'switzerland:less=0', 'spain:egreater=1', 'spain:less=2', 'sweden:less=4', 'norway:less=2', 'denmark:egreater=1', 'denmark:less=1', 'finland:less=1', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=0', 'thailand:less=3', 'singapore:less=1', 'newzealand:less=1', 'ksa:egreater=3']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=9 deduped_against_pass_a_b=2 published=7 (up=6 down=3)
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
- bod_no_extended_hours: 224 (deferred to the next scan; not in the headline table)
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
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=119) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 1 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "ORCL", "screener": "2026-09-10", "calendar": "2026-12-14"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 0, asx 0, screener 89. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 21 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 1 | 97d | 0 | 0 |
| belgium | 2 | 0 | 132d | 0 | 0 |
| china | 3 | 1 | 836d | 0 | 0 |
| finland | 2 | 0 | 102d | 0 | 0 |
| france | 1 | 0 | 147d | 0 | 0 |
| germany | 4 | 1 | 45d | 0 | 0 |
| greece | 4 | 2 | 81d | 0 | 1 |
| india | 1 | 1 | n/a | 0 | 0 |
| indonesia | 2 | 2 | n/a | 0 | 0 |
| italy | 2 | 0 | 46d | 0 | 0 |
| ksa | 3 | 2 | 130d | 0 | 0 |
| newzealand | 3 | 0 | 112d | 0 | 0 |
| norway | 2 | 0 | 24d | 0 | 2 |
| poland | 4 | 0 | 27d | 0 | 3 |
| singapore | 3 | 0 | 124d | 0 | 0 |
| spain | 2 | 0 | 509d | 0 | 0 |
| sweden | 4 | 0 | 38d | 1 | 1 |
| switzerland | 1 | 0 | 117d | 0 | 0 |
| thailand | 3 | 3 | n/a | 0 | 0 |
| uk | 2 | 0 | 27d | 1 | 2 |
| us | 38 | 1 | 39d | 0 | 3 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 22 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'finland': 2, 'spain': 2, 'france': 1, 'sweden': 4, 'germany': 4, 'poland': 4, 'belgium': 2, 'norway': 2, 'greece': 4, 'switzerland': 1, 'uk': 2, 'italy': 2} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'india': 3, 'thailand': 3, 'indonesia': 3, 'china': 3, 'ksa': 3, 'newzealand': 3, 'singapore': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — KGH-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (KGH-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-14 candidates=572 amc_reactions=0 pre_gaps=38 eu_reactions=30 asx_reactions=4 apac_reactions=18 catalyst_lookups=16 bod=224 pass_b2_candidates=9 pass_b2_dedup=2 pass_b2_published=7 earnings_calendar_rows=119 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=1 earnings_dates_catalog=1 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=3 degraded_sources=1`
