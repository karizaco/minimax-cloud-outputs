# Earnings reaction scanner — 2026-12-23

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-23 08:24:01 Wed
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

- 0 AMC reactions, 26 pre-market gaps, 130 without extended-hours data; 29 EU/UK and 4 ASX movers, 17 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 14 names (12 up, 2 down); 4 were already a Pass A/B row and are recorded as dedupes, and 10 reached a table.
- Biggest US extended-hours move: NUAI PRE_GAP (20.96%).
- Biggest EU/UK move: RF (-9.51%, france).
- Biggest ASX move: SRL (+10.27%).
- Biggest APAC/Gulf move: CBPE (+23.62%, indonesia).
- 0 of the 29 EU/UK rows are SETTLED and 29 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 41 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 30 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  HUBG — -12.37%, 3.23% mean absolute daily move over the last 20 completed sessions, 3.8x that average, reference close 20.18 dated 2026-12-21, US access: US-listed, the move now (-12.37%) is larger than the move it follows (+1.78%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  RF — -9.51%, 1.33% mean absolute daily move over the last 20 completed sessions, 7.2x that average, reference close 53.20 dated 2026-12-22, US access: US line (NASDAQ:RFAI), the move now (-9.51%) is larger than the move it follows (+1.33%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  BRE — +8.10%, 4.88% mean absolute daily move over the last 20 completed sessions, 1.7x that average, reference close 2.10 dated 2026-12-21, US access: none, the move now (+8.10%) is larger than the move it follows (-2.33%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NUAI | NASDAQ | 5.11 | 2.20 | 20.96 | — | 3.5x | n/a | 5.00 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-12 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRML | NASDAQ | 2.52 | 6.78 | 16.63 | — | 2.5x | n/a | 2.36 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-09-25 (89d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZJYL | NASDAQ | 4.94 | 4.00 | -14.98 | — | 1.9x | n/a | 4.75 | yahoo_chart_daily | 2026-12-21 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUBG | NASDAQ | 20.54 | 1.78 | -12.37 | — | 3.8x | n/a | 20.18 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-10-22 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALOY | NASDAQ | 3.95 | 15.16 | 10.40 | — | 1.8x | n/a | 3.43 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-13 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NB | NASDAQ | 2.54 | 17.05 | 9.98 | — | 2.1x | n/a | 2.17 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-10-16 (68d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SA | NYSE | 21.52 | -1.01 | 8.41 | — | 2.6x | n/a | 21.74 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-13 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLSI | NASDAQ | 15.01 | -7.69 | 8.13 | — | 1.5x | n/a | 16.26 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-16 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAR | NASDAQ | 5.58 | 7.31 | 7.88 | — | 1.2x | n/a | 5.20 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-09 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CODI | NYSE | 13.68 | -4.27 | 7.02 | — | 2.9x | n/a | 14.29 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-04 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 40.83 | 13.95 | 6.77 | — | 1.6x | n/a | 35.83 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-05 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALM | NASDAQ | 8.35 | 0.60 | 6.53 | — | 1.7x | n/a | 8.30 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-12 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | 6.09 | 4.64 | 5.58 | — | 1.4x | n/a | 5.82 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-04 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MDXG | NASDAQ | 2.92 | -4.89 | 5.48 | — | 2.1x | n/a | 3.07 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-10-28 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FEIM | NASDAQ | 99.88 | -4.35 | 5.13 | — | 1.0x | n/a | 104.42 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-12-09 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GENB | NASDAQ | 12.25 | -3.77 | 4.24 | — | 0.9x | n/a | 12.73 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-12 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TECK | NYSE | 47.24 | -5.95 | 3.73 | — | 1.6x | n/a | 50.23 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-10-29 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KOD | NASDAQ | 110.21 | -6.04 | 3.44 | — | 1.2x | n/a | 117.30 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-12 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIR | NASDAQ | 8.84 | -4.33 | 2.83 | — | 1.4x | n/a | 9.24 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-04 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSQL | NASDAQ | 6 | -6.10 | 2.67 | — | 0.3x | n/a | 6.39 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-06 (47d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VERA | NASDAQ | 28.3 | -4.36 | 2.47 | — | 0.7x | n/a | 29.59 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-05 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 137.85 | -7.17 | 2.33 | — | 0.4x | n/a | 148.50 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-10 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UTI | NYSE | 26.93 | 3.06 | 2.26 | — | 0.7x | n/a | 26.13 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-18 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRO | NYSE | 50.45 | 4.26 | -2.16 | — | 0.7x | n/a | 48.39 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-20 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXE | NASDAQ | 85.89 | 4.96 | -2.13 | — | 1.3x | n/a | 81.83 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-10-27 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INSW | NYSE | 107.22 | 3.13 | -2.06 | — | 0.8x | n/a | 103.97 | yahoo_chart_daily | 2026-12-21 | US-listed | 2026-11-05 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIGR | NASDAQ | -4.14 | 1.92 | — | 1.2x | n/a | 26.06 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CRK | NYSE | 3.20 | 1.88 | — | 1.1x | n/a | 10.32 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMR | NYSE | 5.34 | 1.87 | — | 1.9x | n/a | 142.33 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | -3.16 | -1.85 | — | 0.9x | n/a | 368.22 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ECO | NYSE | 4.20 | -1.80 | — | 1.4x | n/a | 84.08 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DRTS | NASDAQ | 4.33 | 1.79 | — | 1.7x | n/a | 11.77 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MTZ | NYSE | -4.32 | 1.78 | — | 1.1x | n/a | 191.11 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KBR | NYSE | 5.87 | 1.77 | — | 3.5x | n/a | 35.78 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SPCX | NASDAQ | -0.94 | 1.74 | — | 0.4x | n/a | 151.77 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | -8.27 | -1.59 | — | 1.6x | n/a | 52.84 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RCL | NYSE | -2.92 | 1.59 | — | 1.5x | n/a | 318.11 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NCLH | NYSE | -4.37 | 1.57 | — | 1.7x | n/a | 19.24 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BELFB | NASDAQ | -4.95 | -1.56 | — | 1.8x | n/a | 211.87 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DHT | NYSE | 4.59 | -1.41 | — | 1.8x | n/a | 22.45 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMRZ | NYSE | 4.34 | 1.35 | — | 2.3x | n/a | 43.34 | yahoo_chart_daily | 2026-12-21 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RF | france | EURONEXT | 48.14 | -9.51 | EUR | 7.2x | n/a | 53.20 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | US line (NASDAQ:RFAI) | 2026-07-23 (153d ago) | — | no catalyst lookup (outside the per-run budget) |
| VISC | sweden | OMXSTO | 16.24 | +6.56 | SEK | 4.1x | n/a | 15.24 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-05 (48d ago) | N | Chairman Per Colleen buys 200,000 shares at SEK 16.12 (2026-12-23); Viscaria wins USD 535m project financing credit approval (2026-12-22) |
| RHIM | austria | VIE | 29.8 | +6.43 | EUR | 1.9x | n/a | 28.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-07-31 (145d ago) | — | no catalyst lookup (outside the per-run budget) |
| ALO | france | EURONEXT | 9.178 | +6.40 | EUR | 3.5x | n/a | 8.63 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-17 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| CLA_B | sweden | OMXSTO | 60.4 | -6.28 | SEK | 6.0x | n/a | 64.45 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-04 (49d ago) | N | Handelsbanken cuts Cloetta to hold from buy, target price SEK 67 unchanged (2026-12-23) |
| ENDUR | norway | OSL | 169.4 | +5.61 | NOK | 5.1x | n/a | 160.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-12 (41d ago) | N | Agreement to acquire Backstrom Anlaggning AB, base enterprise value SEK 620m (2026-12-18) |
| KFAST_B | sweden | OMXSTO | 10.18 | +5.60 | SEK | 4.1x | n/a | 9.64 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-02-18 (308d ago) | N | Sells 126-apartment Gothenburg project to Hokerum Fastigheter, SEK 294m (2026-12-23) |
| MRB | poland | GPW | 14.93 | +5.51 | PLN | 2.4x | n/a | 14.15 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-20 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 31 | +5.44 | NOK | 1.2x | n/a | 29.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2024-05-30 (937d ago) | — | no catalyst lookup (outside the per-run budget) |
| PCELL | sweden | OMXSTO | 22.3 | +5.39 | SEK | 1.0x | n/a | 21.16 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-10-22 (62d ago) | N | Signs definitive collaboration agreement with Bosch; SEK 56.5m licensing recognised in Q4 2026 revenue (2026-12-22) |
| REACH | norway | OSL | 5.24 | +4.80 | NOK | 2.1x | n/a | 5.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-02-12 (314d ago) | N | Reach Remote 1 and 2 awarded DNV's first AROS class notations (2026-12-18) |
| CHG | germany | XETR | 53.3 | +4.72 | EUR | 2.7x | n/a | 50.90 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2025-10-13 (436d ago) | — | no catalyst lookup (outside the per-run budget) |
| NGS | norway | OSL | 31.365 | +4.55 | NOK | 1.9x | n/a | 30.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 51.2 | -4.39 | EUR | 1.6x | n/a | 53.55 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-24 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 124.95 | +4.13 | PLN | 1.2x | n/a | 120.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-27 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| METK | greece | ATHEX | 8.497 | -3.99 | EUR | 2.8x | n/a | 8.85 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| AAL | uk | LSE | 3194.6754 | +3.82 | GBX | 1.9x | n/a | 3077.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-07-30 (146d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENRGY | belgium | EURONEXT | 22.7 | -3.81 | EUR | 1.1x | n/a | 23.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-09-03 (111d ago) | N | no fresh catalyst found |
| ENO | spain | BME | 30.55 | +3.74 | EUR | 2.1x | n/a | 29.45 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-07-27 (149d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOLAR_B | denmark | OMXCOP | 202 | +3.59 | DKK | 4.0x | n/a | 195.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | US line (OTC:CSOL) | 2026-11-02 (51d ago) | N | Solar A/S major shareholder announcement No 18 2026: Nordea Funds' Solar B holding reaches 10.03% (2026-12-18) |
| EGL | portugal | EURONEXT | 5.475 | +3.40 | EUR | 2.4x | n/a | 5.29 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2023-08-31 (1210d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKA | germany | XETR | 10.93 | +3.36 | EUR | 1.4x | n/a | 10.57 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-12-07 (16d ago) | N | thyssenkrupp names Miguel Angel Lopez Borrego chairman of nucera supervisory board from 2027-01-01 (2026-12-22) |
| NWG | poland | GPW | 98.1 | +3.26 | PLN | 1.6x | n/a | 95.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-20 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| ERA | france | EURONEXT | 17.74 | +3.14 | EUR | 1.4x | n/a | 17.20 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-07-29 (147d ago) | N | no fresh catalyst found |
| HOME | spain | BME | 20.48 | +3.07 | EUR | 4.4x | n/a | 19.87 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | US line (NASDAQ:EJH) | 2026-07-27 (149d ago) | N | Amortises 1.65m own shares and will pay EUR 80m to shareholders on 31 December (2026-12-22) |
| BFG | italy | MIL | 8.84 | +3.03 | EUR | 1.9x | n/a | 8.58 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| DEZ | germany | XETR | 9.695 | +2.97 | EUR | 1.8x | n/a | 9.41 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-05 (48d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENR | germany | XETR | 136.64 | +2.97 | EUR | 1.4x | n/a | 132.70 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-11 (42d ago) | N | Siemens Energy publishes Q4 FY2026 pre-close call transcript (2026-12-21) |
| TXT | poland | GPW | 42.24 | -2.90 | PLN | 1.6x | n/a | 43.50 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | live | none | 2026-11-25 (28d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SRL | ASX | 17.5 | +10.27 | AUD | 1.4x | n/a | 15.87 | yahoo_chart_daily | 2026-12-21 | 2026-12-23 | settled | none | 2026-09-07 (107d ago) | N | Registers scheme booklet ahead of the February 2027 shareholder vote on US redomiciliation (2026-12-21) |
| GLF | ASX | 2.81 | -8.47 | AUD | 3.1x | n/a | 3.07 | yahoo_chart_daily | 2026-12-21 | 2026-12-23 | settled | none | 2026-08-23 (122d ago) | N | Sells 43 display homes to LDR Capital for $33.7M; shares hit a 52-week low (2026-12-21) |
| BRE | ASX | 2.27 | +8.10 | AUD | 1.7x | n/a | 2.10 | yahoo_chart_daily | 2026-12-21 | 2026-12-23 | settled | none | 2026-08-27 (118d ago) | — | no catalyst lookup (outside the per-run budget) |
| VUL | ASX | 1.485 | +7.61 | AUD | 1.5x | n/a | 1.38 | yahoo_chart_daily | 2026-12-21 | 2026-12-23 | settled | none | 2026-09-08 (106d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CBPE | indonesia | IDX | 492 | +23.62 | IDR | 5.7x | n/a | 398.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BAPI | indonesia | IDX | 16 | +23.08 | IDR | 6.8x | n/a | 13.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BKDP | indonesia | IDX | 119 | +20.20 | IDR | 4.6x | n/a | 99.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PASURA | india | BSE | 4.98 | +20.00 | INR | 4.1x | n/a | 4.15 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| COMSYN | india | NSE | 157.4 | -20.00 | INR | 6.3x | n/a | 196.75 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HUBTOWN | india | BSE | 176.8 | -20.00 | INR | 4.3x | n/a | 221.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301655 | china | SZSE | 21.38 | +19.98 | CNY | 5.9x | n/a | 17.82 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300056 | china | SZSE | 11.72 | +19.96 | CNY | 3.4x | n/a | 9.77 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301259 | china | SZSE | 7.35 | -18.06 | CNY | 2.7x | n/a | 8.97 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 60.9 | +10.73 | SAR | 1.3x | n/a | 55.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4005 | ksa | TADAWUL | 94.35 | -9.97 | SAR | 4.2x | n/a | 104.80 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-10-29 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| APCS | thailand | SET | 1.23 | +7.89 | THB | 2.1x | n/a | 1.14 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2021-08-11 (1960d ago) | N | no fresh catalyst found |
| 5E2 | singapore | SGX | 1.45 | +7.41 | SGD | 3.0x | n/a | 1.35 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-30 (146d ago) | N | Daily share buy-back notice: 1,470,000 shares bought at SGD 1.3479 (2026-12-22) |
| BEYOND | thailand | SET | 6.02 | -7.10 | THB | 2.8x | n/a | 6.48 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2024-08-09 (866d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4009 | ksa | TADAWUL | 21.4 | -7.00 | SAR | 3.8x | n/a | 23.01 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-08 (45d ago) | N | no fresh catalyst found |
| F03 | singapore | SGX | 1.83 | +2.81 | SGD | 2.0x | n/a | 1.78 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-08-11 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| FCG | newzealand | NZX | 5.66 | +2.72 | NZD | 2.0x | n/a | 5.51 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-03-23 (275d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 2 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 104 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=92 mismatch=1 unverified=1 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 63, "live": 29} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.53pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "0A9M.L", "tv": -4.955, "yahoo": -6.402, "delta": 1.447, "ref_delta_pct": -1.522, "tv_implied_ref": 53.8484, "yahoo_ref": 54.6806, "yahoo_date": "2026-12-16", "yahoo_ref_date": "2026-12-09", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- cross_region_rows_dropped: ['SA@thailand'] (the same name on a US venue and a foreign venue - the US row is kept so the name appears exactly once)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=5 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "NUAI", "tv": 20.959, "yahoo": 10.573, "delta": 10.386, "yahoo_asof": "08:23"}, {"symbol": "ZJYL", "tv": -14.98, "yahoo": -11.943, "delta": 3.037, "yahoo_asof": "08:05"}]
- markets_with_lt5_rows: ['uk:egreater=1', 'uk:less=1', 'germany:less=0', 'france:egreater=3', 'france:less=1', 'netherlands:egreater=1', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=1', 'portugal:egreater=2', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=1', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=4', 'spain:less=0', 'sweden:less=3', 'norway:less=2', 'denmark:egreater=3', 'denmark:less=1', 'finland:egreater=0', 'finland:less=0', 'poland:less=1', 'austria:egreater=3', 'austria:less=0', 'greece:egreater=0', 'greece:less=3', 'singapore:egreater=2', 'singapore:less=0', 'newzealand:egreater=1', 'newzealand:less=0', 'ksa:egreater=4']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=14 deduped_against_pass_a_b=4 published=10 (up=12 down=2)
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
- bod_no_extended_hours: 130 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: none
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 0 US + 11 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=8 symbols=0) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 76. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 22 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 118d | 0 | 0 |
| austria | 1 | 0 | 145d | 0 | 0 |
| belgium | 1 | 0 | 111d | 0 | 0 |
| china | 3 | 3 | n/a | 0 | 0 |
| denmark | 1 | 0 | 51d | 0 | 0 |
| france | 3 | 0 | 147d | 0 | 0 |
| germany | 4 | 0 | 48d | 0 | 1 |
| greece | 2 | 1 | 29d | 0 | 1 |
| india | 3 | 3 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 1 | 1 | n/a | 0 | 0 |
| ksa | 3 | 1 | 55d | 0 | 0 |
| newzealand | 1 | 0 | 275d | 0 | 0 |
| norway | 4 | 1 | 314d | 0 | 0 |
| poland | 4 | 0 | 33d | 0 | 2 |
| portugal | 1 | 0 | 1210d | 0 | 0 |
| singapore | 2 | 0 | 146d | 0 | 0 |
| spain | 2 | 0 | 149d | 0 | 0 |
| sweden | 4 | 0 | 62d | 0 | 0 |
| thailand | 2 | 0 | 1960d | 0 | 0 |
| uk | 1 | 0 | 146d | 0 | 0 |
| us | 26 | 1 | 47d | 0 | 1 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 21 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'france': 3, 'sweden': 4, 'austria': 1, 'norway': 4, 'poland': 4, 'germany': 4, 'greece': 2, 'uk': 1, 'belgium': 1, 'spain': 2, 'denmark': 1, 'portugal': 1, 'italy': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'thailand': 3, 'indonesia': 3, 'india': 3, 'china': 3, 'ksa': 3, 'singapore': 2, 'newzealand': 1}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — XTB-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (XTB-C.WA) - a PERMANENT mapping gap, not a transient failure
  2. nasdaq_earnings_calendar — 2026-12-23: the earnings calendar did not answer

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-23 candidates=449 amc_reactions=0 pre_gaps=26 eu_reactions=26 asx_reactions=4 apac_reactions=15 catalyst_lookups=19 bod=130 pass_b2_candidates=14 pass_b2_dedup=4 pass_b2_published=10 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=1 degraded_sources=2`
