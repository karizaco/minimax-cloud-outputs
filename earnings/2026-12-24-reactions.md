# Earnings reaction scanner — 2026-12-24

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-24 08:16:08 Thu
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

- 0 AMC reactions, 21 pre-market gaps, 148 without extended-hours data; 30 EU/UK and 4 ASX movers, 14 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 11 names (4 up, 7 down); 2 were already a Pass A/B row and are recorded as dedupes, and 9 reached a table.
- Biggest US extended-hours move: XIFR PRE_GAP (93.74%).
- Biggest EU/UK move: KABE_B (-12.37%, sweden).
- Biggest ASX move: FMG (+6.51%).
- Biggest APAC/Gulf move: CBPE (+23.62%, indonesia).
- 22 of the 30 EU/UK rows are SETTLED and 8 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 36 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 32 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  XIFR — +93.74%, 2.18% mean absolute daily move over the last 20 completed sessions, 42.9x that average, reference close 5.50 dated 2026-12-22, US access: US-listed, the move now (+93.74%) is larger than the move it follows (+0.18%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  KABE_B — -12.37%, 1.97% mean absolute daily move over the last 20 completed sessions, 6.3x that average, reference close 291.00 dated 2026-12-22, US access: none, the move now (-12.37%) is larger than the move it follows (+1.39%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  FMG — +6.51%, 1.50% mean absolute daily move over the last 20 completed sessions, 4.3x that average, reference close 13.52 dated 2026-12-22, US access: none, the move now (+6.51%) is larger than the move it follows (-0.29%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| XIFR | NYSE | 5.51 | 0.18 | 93.74 | — | 42.9x | n/a | 5.50 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-03 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CMRC | NASDAQ | 3.25 | -5.39 | 26.46 | — | 8.8x | n/a | 3.44 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-05 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WYFI | NASDAQ | 9.17 | 3.27 | -13.30 | — | 1.9x | n/a | 8.88 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-10 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RLMD | NASDAQ | 3.34 | -1.47 | 10.18 | — | 2.1x | n/a | 3.39 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-12 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAR | NASDAQ | 5.82 | 4.30 | -9.75 | — | 1.5x | n/a | 5.58 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-09 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALOY | NASDAQ | 4.68 | 18.48 | -9.19 | — | 1.4x | n/a | 3.95 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-13 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UAMY | NYSE | 2.7 | -9.09 | -8.89 | — | 1.3x | n/a | 2.97 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-12 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRML | NASDAQ | 2.88 | 14.29 | -7.67 | — | 1.1x | n/a | 2.52 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-09-25 (90d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GFUZ | NASDAQ | 5.15 | 10.04 | 7.57 | — | 1.4x | n/a | 4.68 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-16 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 40.08 | -1.84 | -5.61 | — | 1.3x | n/a | 40.83 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-05 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | 6.55 | 7.55 | -5.50 | — | 1.3x | n/a | 6.09 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-04 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | 11.32 | 4.81 | 4.41 | — | 0.7x | n/a | 10.80 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-06 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 14.54 | -8.09 | 4.39 | — | 0.6x | n/a | 15.82 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-16 (38d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSQL | NASDAQ | 5.66 | -5.67 | 4.24 | — | 0.5x | n/a | 6.00 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-06 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 13.25 | 4.08 | 2.94 | — | 0.7x | n/a | 12.73 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-10 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALM | NASDAQ | 9.21 | 10.30 | -2.82 | — | 0.7x | n/a | 8.35 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-12 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CHKP | NASDAQ | 185.06 | 3.45 | -2.73 | — | 1.2x | n/a | 178.88 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-02 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GDYN | NASDAQ | 15.15 | -3.19 | 2.64 | — | 1.4x | n/a | 15.65 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-10-29 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SIBN | NASDAQ | 25.4 | 3.17 | -2.56 | — | 1.7x | n/a | 24.62 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-11-02 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KBR | NYSE | 35.84 | -5.39 | 2.19 | — | 1.2x | n/a | 37.88 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-10-29 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 117.82 | -0.20 | 2.14 | — | 0.7x | n/a | 118.06 | yahoo_chart_daily | 2026-12-22 | US-listed | 2026-12-14 (10d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BRVE | NASDAQ | -7.05 | 1.98 | — | 1.3x | n/a | 35.34 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 3.20 | 1.94 | — | 0.8x | n/a | 25.00 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IAM | NASDAQ | 8.70 | 1.72 | — | 1.1x | n/a | 20.35 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ASAN | NYSE | -3.28 | 1.63 | — | 1.0x | n/a | 7.62 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ABCL | NASDAQ | -3.11 | 1.47 | — | 0.9x | n/a | 11.25 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SA | NYSE | 14.54 | 1.38 | — | 3.8x | n/a | 21.52 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TECK | NYSE | 3.03 | -1.34 | — | 1.2x | n/a | 47.24 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 1.71 | 1.33 | — | 0.8x | n/a | 167.39 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RVMD | NASDAQ | 4.49 | -1.33 | — | 2.2x | n/a | 175.41 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 1.21 | 1.18 | — | 0.6x | n/a | 106.51 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 6.66 | -1.16 | — | 0.8x | n/a | 29.15 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| HUBG | NASDAQ | -11.59 | -1.16 | — | 3.1x | n/a | 20.54 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | -4.20 | 1.13 | — | 0.7x | n/a | 8.34 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BLK | NYSE | 1.00 | 1.10 | — | 1.0x | n/a | 1118.57 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BFLY | NYSE | -3.32 | 1.08 | — | 0.9x | n/a | 5.73 | yahoo_chart_daily | 2026-12-22 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KABE_B | sweden | OMXSTO | 255 | -12.37 | SEK | 6.3x | n/a | 291.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BMA | norway | OSL | 27.6 | +10.40 | NOK | 2.7x | n/a | 25.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ENEA | sweden | OMXSTO | 66.7 | +10.07 | SEK | 3.2x | n/a | 60.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-10-22 (63d ago) | N | North American Tier-1 operator exercises a USD 4.3m option on Enea's Stratum Network Data Layer contract (2026-12-23) |
| CHG | germany | XETR | 54.7 | +7.47 | EUR | 3.6x | n/a | 50.90 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2025-10-13 (437d ago) | — | no catalyst lookup (outside the per-run budget) |
| KFAST_B | sweden | OMXSTO | 10.34 | +7.26 | SEK | 4.2x | n/a | 9.64 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-02-18 (309d ago) | N | K-Fastigheter signs sale of the 126-apartment Gothenburg project Gardsten 7:5 at SEK 294m (2026-12-23) |
| REACH | norway | OSL | 5.35 | +7.00 | NOK | 3.2x | n/a | 5.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-02-12 (315d ago) | N | DNV awards its first AROS class notations to uncrewed vessels Reach Remote 1 and 2 (2026-12-23) |
| VISC | sweden | OMXSTO | 16.3 | +6.96 | SEK | 4.0x | n/a | 15.24 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (49d ago) | N | Viscaria obtains credit approval for USD 535m underwritten project financing and announces intended share issues (2026-12-22) |
| MRB | poland | GPW | 15.05 | +6.36 | PLN | 2.6x | n/a | 14.15 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (34d ago) | N | Mirbud's Kobylarnia unit wins a PLN 54.6mn Wadowice bypass contract, after a PLN 683.5mn Kalisz bypass award (2026-12-23) |
| NWG | poland | GPW | 100.4 | +5.68 | PLN | 2.5x | n/a | 95.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENDUR | norway | OSL | 169.4 | +5.61 | NOK | 4.4x | n/a | 160.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-12 (42d ago) | N | Endur registers new share capital after the Romarheim acquisition and issues consideration shares for Notech AS (2026-12-23) |
| HUNT | norway | OSL | 30.9 | +5.10 | NOK | 1.1x | n/a | 29.40 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2024-05-30 (938d ago) | — | no catalyst lookup (outside the per-run budget) |
| ROB | poland | GPW | 31.25 | +5.04 | PLN | 2.4x | n/a | 29.75 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-20 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| IMB | uk | LSE | 3835 | +4.87 | GBX | 3.0x | n/a | 3657.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-11-17 (37d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATT | poland | GPW | 14.32 | +4.45 | PLN | 2.5x | n/a | 13.71 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-19 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 51.25 | -4.30 | EUR | 1.6x | n/a | 53.55 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-24 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| AEVS | switzerland | SIX | 14.8 | +4.23 | CHF | 1.8x | n/a | 14.20 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-09-17 (98d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFG | italy | MIL | 8.9 | +3.73 | EUR | 2.3x | n/a | 8.58 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ABVX | france | EURONEXT | 76.9 | +3.71 | EUR | 1.4x | n/a | 74.15 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-12-14 (10d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 110.65 | +3.70 | EUR | 1.1x | n/a | 106.70 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-11-18 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOLAR_B | denmark | OMXCOP | 202 | +3.59 | DKK | 3.7x | n/a | 195.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | US line (OTC:MAXNQ) | 2026-11-02 (52d ago) | N | Solar joins atNorth and University of Southern Denmark carbon-capture pilot study on data-centre surplus heat (2026-12-22) |
| RHM | germany | XETR | 824.3 | +3.56 | EUR | 1.7x | n/a | 796.00 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 16.58 | -3.49 | EUR | 1.5x | n/a | 17.18 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-12 (42d ago) | N | HELLENiQ ENERGY to acquire 100% of the South West Crete offshore concession, taking ExxonMobil's 70% stake (2026-12-23) |
| CMCX | uk | LSE | 659 | +3.29 | GBX | 2.4x | n/a | 638.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-11-26 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENR | germany | XETR | 136.84 | +3.12 | EUR | 1.5x | n/a | 132.70 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-11 (43d ago) | N | Omterra (formerly Siemens Energy) CEO says the industrial unit will be sold as a whole rather than split; shares +2.3% on the day (2026-12-23) |
| NDX1 | germany | XETR | 40.86 | +3.08 | EUR | 1.9x | n/a | 39.64 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-11-05 (49d ago) | N | Nordex secures about 550 MW of new US turbine orders including its largest North American project (2026-12-22) |
| AKTR | greece | ATHEX | 7.48 | -2.98 | EUR | 1.2x | n/a | 7.71 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| RF | france | EURONEXT | 48.72 | +2.96 | EUR | 1.7x | n/a | 47.32 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | US line (NASDAQ:RFAI) | 2026-07-23 (154d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENO | spain | BME | 31.7 | +2.76 | EUR | 1.6x | n/a | 30.85 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-07-27 (150d ago) | — | no catalyst lookup (outside the per-run budget) |
| BTRW | uk | LSE | 293.3 | +2.55 | GBX | 1.7x | n/a | 286.00 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-09-16 (99d ago) | N | Welsh government secures outline planning permission for Cosmeston Farm - up to 576 homes, 50% affordable (2026-12-24) |
| SER | uk | LSE | 199.2 | -2.54 | GBX | 1.1x | n/a | 204.40 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | live | none | 2026-08-06 (140d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FMG | ASX | 14.4 | +6.51 | AUD | 4.3x | n/a | 13.52 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-08-19 (127d ago) | N | Fortescue concludes iron-ore sales contract talks with China Mineral Resources Group and reaffirms FY27 shipment guidance (2026-12-24) |
| OBM | ASX | 1.5 | +6.01 | AUD | 2.4x | n/a | 1.42 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-08-25 (121d ago) | N | no fresh catalyst found |
| SRL | ASX | 16.53 | -5.54 | AUD | 0.8x | n/a | 17.50 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-09-07 (108d ago) | N | no fresh catalyst found |
| EOS | ASX | 7.52 | -4.45 | AUD | 0.9x | n/a | 7.87 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-08-24 (122d ago) | N | Netherlands MoD HELW contract amendment lifts the scope to EUR 44m (~A$73m) of 100kW work across 2027-28 (2026-12-21) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CBPE | indonesia | IDX | 492 | +23.62 | IDR | 5.7x | n/a | 398.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BAPI | indonesia | IDX | 16 | +23.08 | IDR | 6.8x | n/a | 13.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BKDP | indonesia | IDX | 119 | +20.20 | IDR | 4.6x | n/a | 99.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688265 | china | SSE | 47.56 | +20.01 | CNY | 4.8x | n/a | 39.63 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2022-10-29 (1517d ago) | — | no catalyst lookup (outside the per-run budget) |
| CRAZY | india | BSE | 44.08 | -20.00 | INR | 7.7x | n/a | 55.10 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301261 | china | SZSE | 88.2 | +20.00 | CNY | 5.8x | n/a | 73.50 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-10-27 (58d ago) | — | no catalyst lookup (outside the per-run budget) |
| EA | thailand | SET | 2.66 | +19.82 | THB | 7.2x | n/a | 2.22 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | ADR (OTC:EDNMY) | 2025-02-28 (664d ago) | N | EA and BYD shareholders approve Thai Samyoul Bus debt-to-equity conversion, still pending SEC review; EA +13.51% in morning trade (2026-12-24) |
| SHALPAINTS | india | BSE | 105 | -18.98 | INR | 4.6x | n/a | 129.60 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 70 | +14.94 | SAR | 1.8x | n/a | 60.90 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| APCS | thailand | SET | 1.09 | -11.38 | THB | 2.7x | n/a | 1.23 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2021-08-11 (1961d ago) | N | no fresh catalyst found |
| BEYOND | thailand | SET | 5.54 | -7.97 | THB | 2.8x | n/a | 6.02 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2024-08-09 (867d ago) | N | no fresh catalyst found |
| 4005 | ksa | TADAWUL | 89.55 | -5.09 | SAR | 2.0x | n/a | 94.35 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-10-29 (56d ago) | N | no fresh catalyst found |
| 6001 | ksa | TADAWUL | 27.04 | +4.81 | SAR | 2.5x | n/a | 25.80 | yahoo_chart_daily | 2026-12-23 | 2026-12-24 | settled | none | 2026-11-01 (53d ago) | N | no fresh catalyst found |
| AWX | singapore | SGX | 4.6 | -2.75 | SGD | 0.7x | n/a | 4.73 | yahoo_chart_daily | 2026-12-22 | 2026-12-23 | settled | none | 2026-08-12 (134d ago) | N | no fresh catalyst found |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-24.1
- eu_venue_duplicates_dropped: 0 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 3 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 99 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=84 mismatch=3 unverified=2 stale_reference=3
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 76, "live": 8} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=0.68pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "0A9M.L", "tv": -4.955, "yahoo": -4.357, "delta": -0.598, "ref_delta_pct": 5.214, "tv_implied_ref": 53.8484, "yahoo_ref": 51.18, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-16", "verdict": "stale_reference"}, {"region": "germany", "symbol": "BMW.DE", "tv": 3.218, "yahoo": 2.284, "delta": 0.934, "ref_delta_pct": -0.653, "tv_implied_ref": 60.9, "yahoo_ref": 61.3, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-22", "verdict": "stale_reference"}, {"region": "india", "symbol": "SUPREME.BO", "tv": 20.0, "yahoo": 17.604, "delta": 2.396, "ref_delta_pct": -1.996, "tv_implied_ref": 27.0, "yahoo_ref": 27.55, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-22", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 3 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 2 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=0 within_1pp=0 within_3pp=0 unavailable=10
- markets_with_lt5_rows: ['uk:egreater=3', 'uk:less=3', 'germany:less=0', 'france:egreater=4', 'france:less=0', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=3', 'italy:less=0', 'switzerland:egreater=1', 'switzerland:less=0', 'spain:egreater=1', 'spain:less=0', 'norway:less=3', 'denmark:egreater=1', 'denmark:less=0', 'finland:egreater=1', 'finland:less=0', 'poland:less=2', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=0', 'greece:less=4', 'singapore:egreater=0', 'singapore:less=1', 'newzealand:egreater=0', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=11 deduped_against_pass_a_b=2 published=9 (up=4 down=7)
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
- bod_no_extended_hours: 148 (deferred to the next scan; not in the headline table)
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
- earnings_calendar: Nasdaq public earnings calendar (calls=2 errors=2 symbols=0, 6 date(s) not called after the origin was proven unreachable) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the bulk earnings calendar did not answer, so the screener's field COULD NOT be cross-checked against it - a stale date in the US table is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 69. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- earnings_calendar_fallback: none (0 US row(s) got their earnings event from the screener's own fields because the bulk calendar had no record for them, of which 0 are FRESH - the calendar is the source of record when it answers and this screen stands in when it does not; the tier only decides who gets looked up, the research publishes the verdict)
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 19 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 122d | 0 | 0 |
| china | 2 | 0 | 1517d | 0 | 0 |
| denmark | 1 | 0 | 52d | 0 | 0 |
| france | 3 | 0 | 36d | 0 | 1 |
| germany | 4 | 0 | 49d | 0 | 0 |
| greece | 3 | 1 | 42d | 0 | 1 |
| india | 2 | 2 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 1 | 1 | n/a | 0 | 0 |
| ksa | 3 | 1 | 56d | 0 | 0 |
| norway | 4 | 1 | 315d | 0 | 0 |
| poland | 4 | 0 | 34d | 0 | 0 |
| singapore | 1 | 0 | 134d | 0 | 0 |
| spain | 1 | 0 | 150d | 0 | 0 |
| sweden | 4 | 1 | 63d | 0 | 0 |
| switzerland | 1 | 0 | 98d | 0 | 0 |
| thailand | 3 | 0 | 867d | 0 | 0 |
| uk | 4 | 0 | 99d | 0 | 1 |
| us | 21 | 0 | 48d | 0 | 1 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 40 settled, 8 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'norway': 4, 'germany': 4, 'poland': 4, 'uk': 4, 'greece': 3, 'switzerland': 1, 'italy': 1, 'france': 3, 'denmark': 1, 'spain': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'china': 3, 'india': 3, 'thailand': 3, 'ksa': 3, 'singapore': 1}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_premarket_check.unavailable — XIFR: Yahoo's 1-minute pre-market feed returned no usable print
  2. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 2 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - SERN.L: Yahoo carries no prior session for this symbol (1 daily bar(s) in the requested window) - there is no base to measure the move against
  - 301639.SZ: Yahoo carries no prior session for this symbol (1 daily bar(s) in the requested window) - there is no base to measure the move against

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-24 candidates=376 amc_reactions=0 pre_gaps=21 eu_reactions=25 asx_reactions=4 apac_reactions=13 catalyst_lookups=22 bod=148 pass_b2_candidates=11 pass_b2_dedup=2 pass_b2_published=9 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 calendar_fallback_rows=0 calendar_fallback_fresh=0 suspect_stale_field_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=3 rows_dropped_unresolved_ref=2 degraded_sources=2`
