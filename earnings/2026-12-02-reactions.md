# Earnings reaction scanner — 2026-12-02

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-02 08:13:41 Wed
- Run type: `scheduled_scan`
- Source: TradingView public screener (`scanner.tradingview.com/<market>/scan`);
  Yahoo chart API as the independent reference-close source.
- Method: 6 passes (US top-200 mcap, US prior-session movers, US pre-market gaps,
  EU/UK movers, ASX movers, APAC/Gulf movers). Volume floor 10,000 on every session-volume
  pass; Pass B2 floors PRE-market volume at 10,000 shares; `country` filter for
  primary listings; exchange drop-list applied.
- artifact_contract: REACTION_ARTIFACT_V2
- settlement_state: every foreign row carries a `Settle` cell - `live` when the row's
  session bar is an in-progress bar, `settled` when it is a completed session. The
  EU/UK session is still OPEN at the 08:00 ET fire (it closes 11:30 ET in winter), so
  its rows read `live`: the move is a mid-session snapshot, not the session's result.
- ref_close_source: yahoo_chart_daily (Yahoo Finance daily chart bars; the base
  every published row is measured against)
- Status: `ok`

## TL;DR

- 0 AMC reactions, 112 pre-market gaps, 119 without extended-hours data; 30 EU/UK and 4 ASX movers, 20 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 19 names (8 up, 11 down); 5 were already a Pass A/B row and are recorded as dedupes, and 14 reached a table.
- Biggest US extended-hours move: GTLB PRE_GAP (27.05%).
- Biggest EU/UK move: PCELL (+15.94%, sweden).
- Biggest ASX move: BRE (+15.96%).
- Biggest APAC/Gulf move: RANS (+34.88%, indonesia).
- 0 of the 30 EU/UK rows are SETTLED and 30 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-listed and tradeable vs foreign-only.** 127 published US rows are on a
  US venue; 1 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 31 are foreign-only and
  cannot be bought directly by a US reader.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  GTLB — +27.05%, 1.76% mean absolute daily move over the last 20 completed sessions, 15.4x that average, reference close 46.22 dated 2026-11-30, US access: US-listed, the move now (+27.05%) is larger than the move it follows (+2.92%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  BKG — -11.55%, 1.11% mean absolute daily move over the last 20 completed sessions, 10.4x that average, reference close 3274.00 dated 2026-12-01, US access: none, the move now (-11.55%) is larger than the move it follows (-1.09%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  STO — +11.92%, 1.51% mean absolute daily move over the last 20 completed sessions, 7.9x that average, reference close 8.98 dated 2026-11-30, US access: none, the move now (+11.92%) is larger than the move it follows (+3.81%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | Chg % | Pre-mkt % | Post-mkt % | Move vs avg daily | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GTLB | NASDAQ | 47.57 | 2.92 | 27.05 | — | 15.4x | 46.22 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | Y | GitLab Q3 FY2027 (reported 2026-12-01): adjusted EPS $0.24 versus the $0.20 consensus and revenue $293.6M up 20% year over year against $282.25M expected; Q4 revenue guided to $312-314M and FY27 revenue raised to $1.156-1.158B with adjusted EPS $0.90-0.91 - the shares gap up 26.7% pre-market |
| CXM | NYSE | 6.63 | -1.34 | -17.19 | — | 12.6x | 6.72 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-02 (0d ago) | PRE_GAP | Y | Sprinklr Q3 FY2027 (reported 2026-12-02): total revenue $215.5M, down 2% year over year, subscription revenue $196.2M up 3%; GAAP diluted EPS $0.03 versus $0.01 a year earlier and non-GAAP $0.11 versus $0.12; Q4 guidance total revenue $214.0-215.0M and non-GAAP EPS about $0.11, FY27 total revenue $862.8-863.8M - the shares fall 14% pre-market on the flat-to-down revenue outlook |
| MDB | NASDAQ | 336 | 2.47 | -12.63 | — | 3.9x | 327.89 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | Y | MongoDB Q3 FY2027 (reported 2026-12-01): revenue $781.7M up 24% and non-GAAP EPS $1.68 both beat the $762.5M and $1.61 consensus, and Q4 and FY27 guidance sit above consensus - but Atlas growth stayed at 29% for a sixth straight quarter with no re-acceleration and the company closed a $164M acquisition, so the shares fall 12% pre-market |
| CRNC | NASDAQ | 7.16 | 5.45 | 12.43 | — | 3.0x | 6.79 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | Y | Cerence Q4 and full-year FY2026 (reported 2026-12-01): FY26 revenue $312M up 24% with Q4 revenue $62.9M up 4% and GAAP net income $2.0M versus a $13.4M loss; FY27 outlook revenue $310-330M, GAAP net income $14-33M and roughly 700bp of adjusted EBITDA margin expansion - the shares gap up 13% pre-market on the FY27 profitability guide |
| INN | NYSE | 7.38 | 2.93 | -9.89 | — | 6.2x | 7.17 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 117.02 | -2.83 | -9.46 | — | 1.2x | 120.43 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | Y | Credo Q2 FY2027 (reported 2026-12-01): revenue $540.2M up 101.5% year over year and above the $531.8M consensus with non-GAAP EPS $1.36 versus $1.03 expected, but Q3 gross margin guidance of 65-67% came in below market estimates - the shares fall about 10% pre-market |
| ALAB | NASDAQ | 226.33 | 3.23 | -9.20 | — | 1.2x | 219.25 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SIG | NYSE | 107.97 | -4.70 | -9.14 | — | 2.5x | 113.30 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-02 (0d ago) | PRE_GAP | Y | Signet Jewelers Q3 FY2027 (reported 2026-12-02): sales $1.35B fell short of the $1.4B forecast with same-store sales down 2.2%, though adjusted EPS $1.32 beat the $0.89 consensus versus $0.63 a year earlier; Q4 sales guided to $2.25-2.35B against $2.38B expected and the FY27 sales range narrowed to $6.7-6.8B from $6.7-6.9B - a guidance cut that outweighs the beat |
| DNTH | NASDAQ | 98.33 | -1.55 | 8.51 | — | 2.8x | 99.88 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IEP | NASDAQ | 2.69 | -3.93 | 8.18 | — | 1.3x | 2.80 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NWL | NASDAQ | 5.86 | -1.51 | 6.99 | — | 2.6x | 5.95 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-30 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NP | NYSE | 27.2 | -3.68 | -6.25 | — | 4.7x | 28.24 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-20 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHL | NASDAQ | 11.12 | -14.46 | -5.94 | — | 0.3x | 13.00 | yahoo_chart_daily | 2026-11-30 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 153.67 | 6.03 | -5.85 | — | 0.9x | 144.93 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | Y | Marvell Q3 FY2027 (reported 2026-12-01): record net revenue $3.155B up 52% year over year and non-GAAP diluted EPS $1.11 versus the $0.79 consensus, with a raised long-term revenue forecast - but the proposed $115B Lumentum acquisition is an overhang on regulatory approval and the shares fall 7% pre-market |
| RKT | NYSE | 15.07 | 3.15 | 5.71 | — | 2.0x | 14.61 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 580.35 | 5.38 | -5.27 | — | 0.7x | 550.74 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDZI | NASDAQ | 3.68 | -3.41 | 5.23 | — | 0.9x | 3.81 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-16 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENLT | NASDAQ | 69.9 | 6.01 | 5.21 | — | 1.6x | 65.94 | yahoo_chart_daily | 2026-11-30 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UMAC | AMEX | 10.98 | 10.02 | 5.19 | — | 0.7x | 9.98 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 40.03 | 5.45 | -5.10 | — | 0.5x | 37.96 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BKD | NYSE | 9.07 | -4.02 | 4.74 | — | 1.4x | 9.45 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-06 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTAP | NASDAQ | 179.74 | 6.23 | -4.70 | — | 1.4x | 169.20 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $2.14 |
| DOCN | NYSE | 83.71 | 8.81 | -4.20 | — | 0.6x | 76.93 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 265.86 | 9.57 | -4.13 | — | 0.5x | 242.64 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 227.22 | 18.09 | -4.01 | — | 0.5x | 192.42 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-22 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 121.81 | 6.47 | -3.95 | — | 0.6x | 114.41 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 25.99 | 20.21 | -3.81 | — | 0.4x | 21.62 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-16 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSTS | NYSE | 15.78 | 8.01 | 3.80 | — | 1.7x | 14.61 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | — | Q3 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.17 |
| CRWV | NASDAQ | 51.03 | 6.40 | -3.78 | — | 0.5x | 47.96 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-10 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 33.04 | 11.85 | -3.78 | — | 0.5x | 29.54 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FRVO | NASDAQ | 11.97 | 17.70 | -3.63 | — | 0.4x | 10.17 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-09 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TSEM | NASDAQ | 148.43 | 11.03 | -3.60 | — | 0.5x | 133.69 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBQ | NYSE | 46.03 | 5.14 | -3.54 | — | 0.5x | 43.78 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-10 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ECG | NYSE | 88.44 | 6.48 | -3.53 | — | 0.6x | 83.06 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NBIS | NASDAQ | 103.64 | 8.72 | -3.52 | — | 0.4x | 95.33 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-12 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICHR | NASDAQ | 28.69 | 6.34 | -3.52 | — | 0.5x | 26.98 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 353.01 | 7.49 | -3.52 | — | 0.5x | 328.40 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-24 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 73.07 | 9.01 | -3.50 | — | 0.4x | 67.03 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-22 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVTS | NASDAQ | 8.34 | 11.80 | -3.48 | — | 0.4x | 7.46 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIEN | NYSE | 296.11 | 7.13 | -3.40 | — | 0.5x | 276.41 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-09-03 (90d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 361.99 | 11.02 | -3.37 | — | 0.5x | 326.07 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OKTA | NASDAQ | 206.28 | -4.59 | -3.33 | — | 0.8x | 216.20 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-01 (1d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-12-01 (Nasdaq earnings calendar; no headline lookup), consensus EPS $0.43 |
| WDC | NASDAQ | 337.22 | 4.85 | -3.33 | — | 0.5x | 321.63 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-22 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 22.29 | 13.26 | -3.32 | — | 0.5x | 19.68 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MTSI | NASDAQ | 238.13 | 6.38 | -3.30 | — | 0.5x | 223.85 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 44.96 | 7.20 | -3.29 | — | 0.4x | 41.94 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-06 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHU | NASDAQ | 43.48 | 5.38 | -3.29 | — | 0.5x | 41.26 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | 26.87 | 6.71 | -3.24 | — | 0.5x | 25.18 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 593.65 | 5.33 | -3.23 | — | 0.5x | 563.59 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-27 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 110.76 | 4.05 | -3.21 | — | 0.5x | 106.45 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-10 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 54.02 | 16.55 | -3.18 | — | 0.4x | 46.35 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 62.54 | 5.64 | -3.17 | — | 0.6x | 59.20 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 146.55 | 5.93 | -3.10 | — | 0.5x | 138.35 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-20 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENTG | NASDAQ | 155.19 | 6.05 | -3.10 | — | 0.5x | 146.33 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NTSK | NASDAQ | 27.69 | -3.32 | -3.07 | — | 0.7x | 28.64 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-12-02 (0d ago) | PRE_GAP | Y | Netskope reports fiscal Q3 2027 results after the US close today, with a 5:00 p.m. ET call (report date 2026-12-02); consensus EPS ($0.21), the quarter ended 31 October |
| SMCI | NASDAQ | 25.625 | 7.76 | -3.06 | — | 0.6x | 23.78 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 15.78 | 5.98 | -3.04 | — | 0.3x | 14.89 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 12.68 | 6.64 | -3.03 | — | 0.5x | 11.89 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-27 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RKLB | NASDAQ | 58.19 | 7.22 | -3.02 | — | 0.4x | 54.27 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-09 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IONQ | NYSE | 27.89 | 6.21 | -3.01 | — | 0.4x | 26.26 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POWL | NASDAQ | 182.48 | 10.89 | -3.00 | — | 0.6x | 164.56 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-16 (16d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RDW | NYSE | 7.06 | 4.90 | -2.97 | — | 0.4x | 6.73 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 9.92 | 11.34 | -2.97 | — | 0.4x | 8.91 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-10 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 49.49 | 4.92 | -2.97 | — | 0.3x | 47.17 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-22 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVMI | NASDAQ | 341.32 | 6.07 | -2.94 | — | 0.6x | 321.78 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 116.77 | 17.29 | -2.93 | — | 0.4x | 99.56 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-12 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 118.17 | 8.81 | -2.89 | — | 0.5x | 108.60 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-27 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PINS | NYSE | 21.29 | 6.08 | 2.87 | — | 0.9x | 20.07 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALGM | NASDAQ | 31.42 | 7.75 | -2.86 | — | 0.5x | 29.16 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 23.16 | 11.72 | -2.85 | — | 0.3x | 20.73 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-12 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SANM | NASDAQ | 165.77 | 9.46 | -2.81 | — | 0.5x | 151.45 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-09 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SEI | NYSE | 71 | 9.72 | -2.80 | — | 0.4x | 64.71 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANDG | NYSE | 53.49 | -6.44 | -2.79 | — | 1.3x | 57.17 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-12 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIAV | NASDAQ | 32.71 | 7.46 | -2.78 | — | 0.5x | 30.44 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAMT | NASDAQ | 109.27 | 6.82 | -2.77 | — | 0.5x | 102.29 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 6.87 | 8.70 | -2.77 | — | 0.4x | 6.32 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 463.7 | 8.40 | -2.69 | — | 0.4x | 427.78 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 111.49 | 5.03 | -2.68 | — | 0.5x | 106.15 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-18 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 463.5 | 5.11 | -2.68 | — | 0.4x | 440.95 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QNT | NASDAQ | 39.21 | 6.12 | -2.63 | — | 0.4x | 36.95 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MKSI | NASDAQ | 210.44 | 6.04 | -2.58 | — | 0.5x | 198.45 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | 7.81 | 11.25 | -2.56 | — | 0.4x | 7.02 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-10 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 6.61 | 17.41 | -2.54 | — | 0.3x | 5.63 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-12 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ON | NASDAQ | 72.42 | 6.05 | -2.51 | — | 0.6x | 68.29 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 8.8 | 8.37 | -2.50 | — | 0.3x | 8.12 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-10 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 731.58 | 5.96 | -2.48 | — | 0.4x | 690.46 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-09-30 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 15.29 | 10.16 | -2.48 | — | 0.3x | 13.88 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-07 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 248.67 | 5.10 | -2.48 | — | 0.4x | 236.60 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-27 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVEX | NYSE | 15.38 | 5.92 | -2.47 | — | 0.3x | 14.52 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-11 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLPC | NASDAQ | 293.15 | 6.01 | -2.44 | — | 0.5x | 276.53 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 12.75 | 7.05 | -2.35 | — | 0.3x | 11.91 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-06 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 152.66 | 4.58 | -2.35 | — | 0.4x | 145.97 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 345.56 | 4.20 | -2.34 | — | 0.4x | 331.63 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-12 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 202.65 | 7.94 | -2.32 | — | 0.4x | 187.74 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLXS | NASDAQ | 211.9 | 5.47 | -2.31 | — | 0.6x | 200.91 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVT | NYSE | 118.61 | 5.24 | -2.30 | — | 0.5x | 112.70 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-30 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PRIM | NYSE | 66.51 | 12.01 | -2.27 | — | 0.4x | 59.38 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-03 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 6.17 | 6.93 | -2.27 | — | 0.4x | 5.77 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-09 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DIOD | NASDAQ | 90.35 | 8.49 | -2.26 | — | 0.3x | 83.28 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QUBT | NASDAQ | 5.33 | 5.13 | -2.25 | — | 0.4x | 5.07 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-09 (23d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEIS | NASDAQ | 233.03 | 6.60 | -2.24 | — | 0.4x | 218.61 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-02 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STRL | NASDAQ | 312.41 | 10.83 | -2.20 | — | 0.3x | 281.88 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRTO | NASDAQ | 20.91 | 9.08 | -2.20 | — | 0.6x | 19.17 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POWI | NASDAQ | 46.05 | 5.94 | -2.19 | — | 0.4x | 43.47 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LASR | NASDAQ | 40.98 | 5.75 | -2.17 | — | 0.3x | 38.75 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1425.77 | 8.35 | -2.16 | — | 0.3x | 1315.85 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-29 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHLS | NASDAQ | 8.48 | 12.17 | -2.12 | — | 0.3x | 7.56 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-04 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSX | NYSE | 250.83 | 2.00 | 2.07 | — | 1.1x | 245.92 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-28 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PURR | NASDAQ | 8.3 | 7.24 | -2.05 | — | 0.4x | 7.74 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-05 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | 232.97 | -0.96 | -2.05 | — | 0.6x | 235.24 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-23 (9d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.39 | 5.69 | -2.04 | — | 0.3x | 5.10 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-11-24 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 106.07 | 0.48 | 2.01 | — | 0.6x | 105.56 | yahoo_chart_daily | 2026-11-30 | US-listed | 2026-10-22 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | Chg % | Pre-mkt % | Post-mkt % | Move vs avg daily | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AGLT | NASDAQ | 8.00 | -2.00 | — | 1.1x | 8.12 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| INFQ | NYSE | 10.71 | -1.99 | — | 1.6x | 7.28 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GFS | NASDAQ | 6.16 | -1.95 | — | 1.4x | 38.14 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AMGN | NASDAQ | 0.02 | 1.94 | — | 0.0x | 466.52 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CME | NASDAQ | 0.52 | 1.94 | — | 0.6x | 317.17 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | 5.71 | -1.93 | — | 1.4x | 79.28 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | -1.58 | -1.90 | — | 0.4x | 403.96 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SLS | NASDAQ | 14.35 | -1.86 | — | 1.0x | 14.56 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CGNX | NASDAQ | 4.96 | -1.85 | — | 1.3x | 49.83 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PS | NYSE | 12.50 | -1.82 | — | 2.4x | 32.16 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| EQPT | NASDAQ | 5.85 | -1.81 | — | 0.9x | 16.74 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NVCR | NASDAQ | -4.65 | 1.80 | — | 1.4x | 11.51 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FIX | NYSE | 5.99 | -1.80 | — | 1.1x | 1153.02 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | -13.60 | -1.80 | — | 3.1x | 116.73 | yahoo_chart_daily | 2026-11-30 | US-listed | — | Q4 2026 results, report date 2026-11-30 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.38) |
| FLY | NASDAQ | 11.27 | -1.79 | — | 1.4x | 20.06 | yahoo_chart_daily | 2026-11-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PCELL | sweden | OMXSTO | 20.58 | +15.94 | SEK | 2.8x | 17.75 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-10-22 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| EXENS | france | EURONEXT | 63 | +13.21 | EUR | 5.6x | 55.65 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-07-28 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| BKG | uk | LSE | 2896 | -11.55 | GBX | 10.4x | 3274.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-06-24 (161d ago) | N | Berkeley Group issues a profit warning and cuts its FY27 pretax profit forecast to about GBP 265M from GBP 451.4M a year earlier, with near-term operating margins guided below their historic range and sale-price expectations trimmed by about 2%; an LSEG poll of 18 analysts had expected GBP 362.8M, so the shares tumble to their lowest since July 2016 |
| ERA | france | EURONEXT | 16.49 | -10.86 | EUR | 1.9x | 18.50 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-07-29 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRF | spain | BME | 9.692 | -10.26 | EUR | 8.3x | 10.80 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-02 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| HASKO_B | sweden | OMXSTO | 48.1 | +8.58 | SEK | 6.2x | 44.30 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| SIVE | sweden | OMXSTO | 12.26 | -7.82 | SEK | 1.1x | 13.30 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-30 (2d ago) | — | no catalyst lookup (outside the per-run budget) |
| BEWI | norway | OSL | 18.5 | -7.41 | NOK | 4.5x | 19.98 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-04 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| AZT | norway | OSL | 21.9 | +7.35 | NOK | 3.5x | 20.40 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-05 (27d ago) | N | no fresh catalyst found |
| SCST | sweden | OMXSTO | 182.6 | +7.16 | SEK | 4.0x | 170.40 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-10-20 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| SCATC | norway | OSL | 90.95 | +6.75 | NOK | 5.0x | 85.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-10-30 (33d ago) | N | Arctic raises its Scatec target price to NOK 141 from NOK 128 and reiterates Buy; no company announcement of its own, with Q3 already showing weaker revenue and a cut FY EBITDA estimate |
| REACH | norway | OSL | 5.17 | +6.16 | NOK | 1.9x | 4.87 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-02-12 (293d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRE | spain | BME | 55.1 | +5.96 | EUR | 1.9x | 52.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-25 (7d ago) | — | no catalyst lookup (outside the per-run budget) |
| ORSTED | denmark | OMXCOP | 148.5 | +5.92 | DKK | 3.6x | 140.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | US line (OTC:DOGEF) | 2026-11-05 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| AERO | switzerland | SIX | 23.5 | +5.86 | CHF | 3.1x | 22.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | US line (OTC:MTUAF) | 2026-11-12 (20d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 7.85 | -5.76 | EUR | 1.0x | 8.33 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-05 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| XTB | poland | GPW | 122.28 | +5.72 | PLN | 2.0x | 115.66 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-19 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| PFS0 | germany | XETR | 64.5 | +5.39 | EUR | 2.0x | 61.20 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-18 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| NWG | poland | GPW | 92.2 | +5.37 | PLN | 2.2x | 87.50 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-20 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| PUUILO | finland | OMXHEX | 16.82 | -5.29 | EUR | 6.9x | 17.76 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-03-25 (252d ago) | — | no catalyst lookup (outside the per-run budget) |
| DTG | germany | XETR | 44.97 | +5.00 | EUR | 2.7x | 42.83 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-06 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| KGN | poland | GPW | 108.6 | +4.83 | PLN | 3.0x | 103.60 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2023-09-12 (1177d ago) | — | no catalyst lookup (outside the per-run budget) |
| SMG | switzerland | SIX | 29.7 | +4.76 | CHF | 2.3x | 28.35 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | ADR (OTC:SMGSY) | 2026-08-25 (99d ago) | — | no catalyst lookup (outside the per-run budget) |
| VWS | denmark | OMXCOP | 185.15 | +4.72 | DKK | 1.6x | 176.80 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-11 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| NDX1 | germany | XETR | 38.48 | +4.62 | EUR | 1.9x | 36.78 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-05 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| HAG | germany | XETR | 88.56 | +4.46 | EUR | 1.9x | 84.78 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-11-05 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| FAN | uk | LSE | 615 | -4.35 | GBX | 3.3x | 643.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-10-08 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| VIL | france | EURONEXT | 21.35 | +4.15 | EUR | 2.4x | 20.50 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| TPK | uk | LSE | 578.5 | -3.90 | GBX | 2.3x | 602.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-08-04 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| ITX | spain | BME | 59.44 | +3.02 | EUR | 3.1x | 57.70 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | live | none | 2026-12-02 (0d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BRE | ASX | 2.47 | +15.96 | AUD | 3.2x | 2.13 | yahoo_chart_daily | 2026-11-30 | 2026-12-02 | settled | none | 2026-08-27 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| STO | ASX | 10.05 | +11.92 | AUD | 7.9x | 8.98 | yahoo_chart_daily | 2026-11-30 | 2026-12-02 | settled | none | 2026-08-18 (106d ago) | N | MidOcean Energy acquires a 13.05% economic interest in Santos for about A$4.4B after its offer to build an existing stake to 9.99% was substantially oversubscribed, sending the shares to a 12-year high |
| ZIP | ASX | 8.34 | -9.05 | AUD | 2.4x | 9.17 | yahoo_chart_daily | 2026-11-30 | 2026-12-02 | settled | none | 2026-08-19 (105d ago) | N | Zip Co announces a proposed demerger that would split its Australian and US businesses into two separately listed companies, with Zip Australia staying on the ASX and the US business listing on the NASDAQ via CDIs, and gives a 2Q27 trading update for 1 October to 30 November 2026 - the first normal trading day under the ZIP code after the five-for-one consolidation - the shares fall 9% |
| ELV | ASX | 3.16 | +8.59 | AUD | 1.9x | 2.91 | yahoo_chart_daily | 2026-11-30 | 2026-12-02 | settled | none | 2026-08-27 (97d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RANS | indonesia | IDX | 116 | +34.88 | IDR | 7.7x | 86.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PRDL | indonesia | IDX | 144 | +34.58 | IDR | 8.4x | 107.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BNLI | indonesia | IDX | 1725 | +25.00 | IDR | 8.9x | 1380.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2024-02-13 (1023d ago) | — | no catalyst lookup (outside the per-run budget) |
| PRI | thailand | SET | 3.04 | +20.63 | THB | 7.5x | 2.52 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300366 | china | SZSE | 7.19 | +20.03 | CNY | 5.8x | 5.99 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688386 | china | SSE | 61.66 | +20.01 | CNY | 2.3x | 51.38 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-31 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300541 | china | SZSE | 11.34 | +20.00 | CNY | 4.3x | 9.45 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| STARIMAGIN | india | BSE | 66 | +20.00 | INR | 4.6x | 55.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| TNA | india | BSE | 51.72 | +20.00 | INR | 6.5x | 43.10 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 43.3 | +17.03 | SAR | 2.6x | 37.00 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NAT | thailand | SET | 2.06 | -8.85 | THB | 2.0x | 2.26 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2024-11-12 (750d ago) | N | no fresh catalyst found |
| 6014 | ksa | TADAWUL | 49.9 | +6.99 | SAR | 3.6x | 46.64 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | 2026-11-04 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| 4084 | ksa | TADAWUL | 20.74 | +6.69 | SAR | 4.5x | 19.44 | yahoo_chart_daily | 2026-12-01 | 2026-12-02 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GTK | newzealand | NZX | 5.3 | +6.00 | NZD | 1.5x | 5.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-22 (10d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUMAN | thailand | SET | 4.78 | +5.75 | THB | 3.5x | 4.52 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-11 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| C6L | singapore | SGX | 6.39 | -5.33 | SGD | 4.0x | 6.75 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-11 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.3 | -5.11 | SGD | 0.7x | 1.37 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-10-23 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| P52 | singapore | SGX | 1.55 | -3.73 | SGD | 1.7x | 1.61 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-08-13 (111d ago) | N | no fresh catalyst found |
| SUM | newzealand | NZX | 5.85 | -3.31 | NZD | 1.7x | 6.05 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-08-26 (98d ago) | N | no company announcement; FirstCape Group and Harbour Asset Management filed substantial product holder notices in Summerset on 1 December |
| AFT | newzealand | NZX | 5.25 | +2.94 | NZD | 1.8x | 5.10 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-25 (7d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-01.1
- eu_venue_duplicates_dropped: 3 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 195 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=181 mismatch=3 unverified=1 stale_reference=3
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 151, "live": 30} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=2.25pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "SNDK", "tv": 4.497, "yahoo": -0.556, "delta": 5.053, "ref_delta_pct": -4.836, "tv_implied_ref": 89.83, "yahoo_ref": 94.395, "yahoo_date": "2026-12-01", "yahoo_ref_date": "2026-11-19", "verdict": "stale_reference"}, {"region": "US", "symbol": "LRCX", "tv": -0.159, "yahoo": 4.574, "delta": -4.733, "ref_delta_pct": 4.574, "tv_implied_ref": 207.14, "yahoo_ref": 198.08, "yahoo_date": "2026-12-01", "yahoo_ref_date": "2026-11-30", "verdict": "stale_reference"}, {"region": "india", "symbol": "SHUKRAMED.NS", "tv": -19.996, "yahoo": -0.214, "delta": -19.782, "ref_delta_pct": 24.727, "tv_implied_ref": 104.97, "yahoo_ref": 84.16, "yahoo_date": "2026-12-01", "yahoo_ref_date": "2026-11-19", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 3 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=7 within_3pp=10 unavailable=0
- markets_with_lt5_rows: ['germany:less=0', 'france:less=1', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=1', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=1', 'italy:less=0', 'switzerland:less=1', 'spain:egreater=3', 'spain:less=2', 'sweden:less=3', 'norway:less=3', 'denmark:egreater=2', 'denmark:less=1', 'finland:egreater=1', 'finland:less=2', 'poland:less=2', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=2', 'greece:less=1', 'singapore:egreater=0', 'newzealand:egreater=2', 'newzealand:less=1', 'ksa:less=3']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=19 deduped_against_pass_a_b=5 published=14 (up=8 down=11)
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
- bod_no_extended_hours: 119 (deferred to the next scan; not in the headline table)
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
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=99) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 1 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "NTSK", "screener": "2026-09-02", "calendar": "2026-12-02"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 8, calendar 3, asx 0, screener 155. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 3 of 19 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 105d | 0 | 0 |
| china | 3 | 2 | 32d | 0 | 0 |
| denmark | 2 | 0 | 27d | 0 | 2 |
| finland | 2 | 0 | 252d | 0 | 1 |
| france | 3 | 1 | 127d | 0 | 0 |
| germany | 4 | 0 | 27d | 0 | 4 |
| india | 2 | 2 | n/a | 0 | 0 |
| indonesia | 3 | 2 | 1023d | 0 | 0 |
| ksa | 3 | 2 | 28d | 0 | 1 |
| newzealand | 3 | 0 | 10d | 1 | 2 |
| norway | 4 | 0 | 33d | 0 | 2 |
| poland | 3 | 0 | 13d | 0 | 2 |
| singapore | 3 | 0 | 40d | 0 | 1 |
| spain | 3 | 0 | 7d | 2 | 3 |
| sweden | 4 | 1 | 41d | 1 | 1 |
| switzerland | 2 | 0 | 99d | 0 | 1 |
| thailand | 3 | 1 | 750d | 0 | 1 |
| uk | 3 | 0 | 120d | 0 | 0 |
| us | 112 | 2 | 28d | 11 | 79 |
- earnings_tiers: fresh=3 near=8 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 24 settled, 30 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'france': 3, 'uk': 3, 'spain': 3, 'norway': 4, 'denmark': 2, 'switzerland': 2, 'finland': 2, 'poland': 3, 'germany': 4} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'thailand': 3, 'china': 3, 'india': 3, 'ksa': 3, 'newzealand': 3, 'singapore': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — GRF.P.MC: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (GRF.P.MC) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-02 candidates=501 amc_reactions=0 pre_gaps=112 eu_reactions=30 asx_reactions=4 apac_reactions=19 catalyst_lookups=16 bod=119 pass_b2_candidates=19 pass_b2_dedup=5 pass_b2_published=14 earnings_calendar_rows=99 earnings_tiers_fresh=3 earnings_tiers_near=8 earnings_field_stale_rows=1 earnings_dates_catalog=8 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=3 rows_dropped_unresolved_ref=1 degraded_sources=1`
