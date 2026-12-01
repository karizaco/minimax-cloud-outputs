# Earnings reaction scanner — 2026-12-01

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-01 08:12:25 Tue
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

- 0 AMC reactions, 158 pre-market gaps, 132 without extended-hours data; 29 EU/UK and 4 ASX movers, 19 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 44 names (41 up, 3 down); 15 were already a Pass A/B row and are recorded as dedupes, and 29 reached a table.
- Biggest US extended-hours move: CBRS PRE_GAP (21.56%).
- Biggest EU/UK move: HLUN_B (+15.67%, denmark).
- Biggest ASX move: SRL (+22.98%).
- Biggest APAC/Gulf move: DOID (+34.91%, indonesia).
- 0 of the 29 EU/UK rows are SETTLED and 29 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-listed and tradeable vs foreign-only.** 173 published US rows are on a
  US venue; 2 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 30 are foreign-only and
  cannot be bought directly by a US reader.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  RBRK — -16.77%, 3.77% mean absolute daily move over the last 20 completed sessions, 4.4x that average, reference close 112.89 dated 2026-11-27, US access: US-listed, the move now (-16.77%) is larger than the move it follows (+3.40%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  HLUN_B — +15.67%, 2.18% mean absolute daily move over the last 20 completed sessions, 7.2x that average, reference close 60.95 dated 2026-11-30, US access: none, the move now (+15.67%) is larger than the move it follows (+0.25%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  MGH — +11.11%, 3.13% mean absolute daily move over the last 20 completed sessions, 3.6x that average, reference close 3.06 dated 2026-11-29, US access: none, the move now (+11.11%) is larger than the move it follows (-6.42%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | Chg % | Pre-mkt % | Post-mkt % | Move vs avg daily | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | NASDAQ | 99.56 | 5.65 | 21.56 | — | 3.0x | 94.24 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 116.73 | 3.40 | -16.77 | — | 4.4x | 112.89 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-30 (1d ago) | PRE_GAP | Y | Rubrik FQ3 FY27 (reported 2026-11-30): non-GAAP EPS $0.27 vs $0.08 consensus and revenue $461.5M vs $430.4M, subscription ARR $1.78B (+32%) and raised FY27 guidance - but Q4 revenue guided to $456-458M, below the Q3 print, and the shares fall 16.6% pre-market |
| INFQ | NYSE | 7.28 | 3.26 | 15.80 | — | 2.6x | 7.05 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-16 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DRUG | NASDAQ | 23.87 | 0.82 | 15.21 | — | 2.8x | 23.68 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-08-17 (106d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VICR | NASDAQ | 138.35 | 5.47 | 13.16 | — | 2.1x | 131.17 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-20 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHL | NASDAQ | 13 | 0.78 | -11.85 | — | 0.6x | 12.90 | yahoo_chart_daily | 2026-11-27 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | 46.35 | 6.31 | 11.31 | — | 1.2x | 43.60 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | 14.87 | -4.62 | 10.49 | — | 1.8x | 15.59 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-06 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BRUN | NASDAQ | 4.28 | 18.89 | 10.28 | — | 1.0x | 3.60 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HUT | NASDAQ | 56.35 | 7.42 | 9.41 | — | 1.2x | 52.46 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSTR | NASDAQ | 79.55 | -2.54 | 9.37 | — | 1.9x | 81.62 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BE | NYSE | 192.42 | 18.03 | 9.32 | — | 1.2x | 163.02 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-22 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SBET | NASDAQ | 4.63 | -2.11 | 9.07 | — | 2.1x | 4.73 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | 11.89 | 1.71 | 9.06 | — | 1.3x | 11.69 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ABTC | NASDAQ | 4.03 | 5.77 | 8.93 | — | 1.5x | 3.81 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FWDI | NASDAQ | 3.6 | 1.12 | 8.61 | — | 1.6x | 3.56 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-08-12 (111d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PURR | NASDAQ | 7.74 | -0.77 | 8.40 | — | 1.9x | 7.80 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EROC | NYSE | 5.63 | 4.84 | 7.82 | — | 1.1x | 5.37 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FCEL | NASDAQ | 8.36 | 4.50 | 7.78 | — | 1.0x | 8.00 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-02 (90d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COIN | NASDAQ | 103.91 | -2.92 | 7.72 | — | 1.9x | 107.04 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 13.46 | -3.03 | 7.58 | — | 1.4x | 13.88 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SECZ | NYSE | 6.71 | -1.47 | 7.45 | — | 1.3x | 6.81 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PCVX | NASDAQ | 65.04 | 2.55 | -7.36 | — | 2.1x | 63.42 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRCL | NYSE | 48.35 | -1.91 | 7.34 | — | 1.8x | 49.29 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RCAT | NASDAQ | 2.32 | 23.40 | 6.90 | — | 0.7x | 1.88 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-16 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HOOD | NASDAQ | 69.31 | 2.05 | 6.85 | — | 1.8x | 67.92 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WYFI | NASDAQ | 7.68 | 16.72 | 6.77 | — | 0.7x | 6.58 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BTDR | NASDAQ | 3.55 | 14.52 | 6.76 | — | 0.6x | 3.10 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| USAS | AMEX | 2.22 | -0.45 | 6.76 | — | 1.1x | 2.23 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-13 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIFR | NASDAQ | 6.32 | 11.27 | 6.33 | — | 0.8x | 5.68 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STDN | NYSE | 8.23 | 4.97 | 6.32 | — | 1.3x | 7.84 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MARA | NASDAQ | 5.77 | 3.22 | 6.07 | — | 1.0x | 5.59 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ICL | NYSE | 4.32 | 1.89 | 6.04 | — | 3.6x | 4.24 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DGXX | NASDAQ | 2.16 | 10.77 | 6.02 | — | 0.9x | 1.95 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-13 (18d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FPS | NYSE | 20.73 | 5.44 | 5.82 | — | 0.7x | 19.66 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UCTT | NASDAQ | 38.54 | 6.20 | 5.76 | — | 0.9x | 36.29 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 8.12 | 22.11 | 5.70 | — | 0.7x | 6.65 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-16 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MTSI | NASDAQ | 223.85 | 6.82 | 5.56 | — | 0.8x | 209.55 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 16.66 | 5.64 | 5.55 | — | 0.8x | 15.77 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 21.62 | 25.12 | 5.50 | — | 0.5x | 17.28 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-16 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLSK | NASDAQ | 5.1 | -0.97 | 5.49 | — | 0.8x | 5.15 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-24 (7d ago) | PRE_GAP | — | Q3 2026 results, report date 2026-11-24 (Nasdaq earnings calendar; no headline lookup), consensus EPS ($0.36) |
| AXTI | NASDAQ | 37.96 | 4.37 | 5.48 | — | 0.6x | 36.37 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MXL | NASDAQ | 47.17 | 5.22 | 5.47 | — | 0.6x | 44.83 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-22 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XXI | NYSE | 4.21 | -4.75 | 5.46 | — | 1.5x | 4.42 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-02 (90d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VECO | NASDAQ | 40.06 | 4.87 | 5.34 | — | 1.3x | 38.20 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 18.75 | -5.87 | 5.33 | — | 1.1x | 19.92 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-18 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POET | NASDAQ | 4.04 | 4.12 | 5.17 | — | 0.7x | 3.88 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-16 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IREN | NASDAQ | 14.89 | 9.40 | 5.10 | — | 0.5x | 13.61 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UUUU | AMEX | 5.91 | 3.50 | 5.06 | — | 1.1x | 5.71 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CORZ | NASDAQ | 12.31 | 8.36 | 4.96 | — | 0.7x | 11.36 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMTC | NASDAQ | 102.66 | 5.44 | 4.91 | — | 0.6x | 97.36 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-23 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SITM | NASDAQ | 440.95 | 6.69 | 4.89 | — | 0.7x | 413.31 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LSCC | NASDAQ | 114.41 | 10.41 | 4.89 | — | 0.8x | 103.62 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FORM | NASDAQ | 80.57 | 8.31 | 4.88 | — | 0.7x | 74.39 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TEM | NASDAQ | 59.87 | 7.08 | 4.86 | — | 1.0x | 55.91 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LITE | NASDAQ | 550.74 | 7.02 | 4.85 | — | 0.7x | 514.63 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KEN | NYSE | 58.62 | 5.91 | 4.78 | — | 1.9x | 55.35 | yahoo_chart_daily | 2026-11-27 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APLD | NASDAQ | 13.88 | 6.85 | 4.77 | — | 0.6x | 12.99 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-07 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TWST | NASDAQ | 116.55 | 6.07 | 4.68 | — | 0.9x | 109.88 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TTMI | NASDAQ | 67.03 | 6.13 | 4.58 | — | 0.6x | 63.16 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-22 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IESC | NASDAQ | 191.25 | 7.06 | 4.58 | — | 0.9x | 178.64 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-20 (11d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ONTO | NYSE | 189.46 | 6.19 | 4.51 | — | 0.7x | 178.42 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COHR | NYSE | 242.64 | 8.42 | 4.44 | — | 0.6x | 223.79 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CPRT | NASDAQ | 31.95 | -3.77 | -4.38 | — | 2.9x | 33.20 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-12-01 (0d ago) | PRE_GAP | Y | Copart FQ1 FY27 (reported 2026-12-01): GAAP diluted EPS $0.35 vs $0.41 a year earlier, non-GAAP $0.37 vs ~$0.40 consensus (miss); revenue $1.21B vs $1.19B consensus (beat); gross profit -6.5% and net income -19%, with $32M of ACV revenue and $17.3M of acquisition/integration costs after the 16 Oct ACV close |
| NBIS | NASDAQ | 95.33 | 6.56 | 4.36 | — | 0.5x | 89.46 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRVL | NASDAQ | 144.93 | 3.12 | 4.36 | — | 0.7x | 140.54 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-12-01 (0d ago) | PRE_GAP | Y | Fiscal Q3 2027 results are due after the US close today, 1:30 p.m. PT call (report date 2026-12-01); consensus ~$3.73B of revenue and ~$1.36 of EPS, with the Q4 outlook the focus |
| ACMR | NASDAQ | 45.62 | 5.07 | 4.34 | — | 0.7x | 43.42 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WULF | NASDAQ | 11.91 | 10.58 | 4.28 | — | 0.6x | 10.77 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-06 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CTRI | NYSE | 21.76 | -3.29 | 4.27 | — | 1.0x | 22.50 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FN | NYSE | 326.07 | 6.01 | 4.27 | — | 0.6x | 307.59 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ACCV | NASDAQ | 11.54 | 10.33 | 4.25 | — | 0.5x | 10.46 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | 8.12 | 7.12 | 4.19 | — | 0.6x | 7.58 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AU | NYSE | 79.38 | -3.22 | 4.16 | — | 1.1x | 82.02 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MP | NYSE | 37.14 | 3.71 | 4.15 | — | 1.1x | 35.81 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRDO | NASDAQ | 120.43 | 4.21 | 4.12 | — | 0.5x | 115.57 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-12-01 (0d ago) | PRE_GAP | Y | Fiscal Q2 2027 results are due after the US close today, 2:00 p.m. PT call (report date 2026-12-01); consensus adj EPS $1.29 vs $0.67 a year ago and revenue ~$530M against guidance of $525-535M |
| NVDA | NASDAQ | 152.55 | 1.37 | 4.08 | — | 0.7x | 150.49 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-17 (14d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AYA | NASDAQ | 22.03 | -3.55 | 4.07 | — | 0.7x | 22.84 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XE | NASDAQ | 8.65 | 4.09 | 4.05 | — | 0.7x | 8.31 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OUST | NASDAQ | 29.54 | 4.64 | 4.03 | — | 0.5x | 28.23 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LUNR | NASDAQ | 10.96 | 9.60 | 4.01 | — | 0.5x | 10.00 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CIEN | NYSE | 276.41 | 7.73 | 3.98 | — | 0.6x | 256.58 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-03 (89d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FLEX | NASDAQ | 75.27 | 7.88 | 3.96 | — | 0.7x | 69.77 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OKLO | NYSE | 21.64 | 3.79 | 3.93 | — | 0.6x | 20.85 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-06 (25d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RDW | NYSE | 6.73 | 4.67 | 3.86 | — | 0.5x | 6.43 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | 219.25 | 6.00 | 3.75 | — | 0.5x | 206.84 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | 563.59 | 10.58 | 3.73 | — | 0.6x | 509.66 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RIOT | NASDAQ | 18.83 | 6.69 | 3.72 | — | 0.7x | 17.65 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PENG | NASDAQ | 41.94 | 6.58 | 3.72 | — | 0.5x | 39.35 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-06 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 8.91 | 4.45 | 3.70 | — | 0.5x | 8.53 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GLW | NYSE | 108.6 | 3.35 | 3.70 | — | 0.7x | 105.08 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEIS | NASDAQ | 218.61 | 5.61 | 3.69 | — | 0.6x | 207.01 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 236.6 | 6.12 | 3.65 | — | 0.6x | 222.96 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MKSI | NASDAQ | 198.45 | 4.70 | 3.63 | — | 0.7x | 189.55 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| KLIC | NASDAQ | 62.78 | 5.37 | 3.52 | — | 0.7x | 59.58 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-18 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DOCN | NYSE | 76.93 | 4.70 | 3.49 | — | 0.6x | 73.48 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VIAV | NASDAQ | 30.44 | 8.13 | 3.48 | — | 0.6x | 28.15 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| POWL | NASDAQ | 164.56 | 3.78 | 3.48 | — | 0.7x | 158.57 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-16 (15d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RMBS | NASDAQ | 76.15 | 3.73 | 3.48 | — | 0.6x | 73.41 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-26 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVMI | NASDAQ | 321.78 | 4.87 | 3.44 | — | 0.8x | 306.85 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMPX | NYSE | 7.02 | 13.96 | 3.42 | — | 0.5x | 6.16 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SANM | NASDAQ | 151.45 | 4.28 | 3.40 | — | 0.6x | 145.23 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMAT | NASDAQ | 331.63 | 2.98 | 3.40 | — | 0.6x | 322.04 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NVT | NYSE | 112.7 | 4.87 | 3.37 | — | 0.7x | 107.47 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-30 (32d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 19.68 | 5.64 | 3.36 | — | 0.5x | 18.63 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VRT | NYSE | 187.74 | 5.05 | 3.36 | — | 0.6x | 178.71 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 169.95 | -1.93 | 3.34 | — | 0.9x | 173.30 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 198.08 | 2.80 | 3.33 | — | 0.6x | 192.69 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-21 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CLS | NYSE | 220.35 | 8.42 | 3.31 | — | 0.6x | 203.24 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-26 (36d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAON | NASDAQ | 79.85 | 5.20 | 3.28 | — | 0.7x | 75.90 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WDC | NASDAQ | 321.63 | 10.11 | 3.26 | — | 0.5x | 292.11 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-22 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DELL | NYSE | 328.4 | 3.61 | 3.24 | — | 0.5x | 316.96 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-24 (7d ago) | PRE_GAP | — | Q4 2026 results, report date 2026-11-24 (Nasdaq earnings calendar; no headline lookup), consensus EPS $6.55 |
| KLAC | NASDAQ | 145.97 | 3.63 | 3.22 | — | 0.6x | 140.86 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| P | NYSE | 106.15 | 4.62 | 3.18 | — | 0.6x | 101.46 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-18 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QUBT | NASDAQ | 5.07 | 4.97 | 3.16 | — | 0.6x | 4.83 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMD | NASDAQ | 427.78 | 0.76 | 3.14 | — | 0.5x | 424.54 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANET | NYSE | 182.13 | 4.24 | 3.09 | — | 0.6x | 174.73 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RAPP | NASDAQ | 26.67 | 3.81 | 3.07 | — | 1.0x | 25.69 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COMP | NYSE | 10.53 | -3.84 | 3.04 | — | 0.7x | 10.95 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZBIO | NASDAQ | 26.35 | -4.56 | 3.00 | — | 0.9x | 27.61 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ENTG | NASDAQ | 146.33 | 7.60 | 2.99 | — | 0.5x | 135.99 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMSC | NASDAQ | 23.94 | 4.18 | 2.97 | — | 0.6x | 22.98 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PL | NYSE | 11.75 | 4.91 | 2.89 | — | 0.6x | 11.20 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-03 (89d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEO | NASDAQ | 16.34 | 9.74 | 2.88 | — | 1.1x | 14.89 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SMMT | NASDAQ | 20.41 | 92.00 | -2.86 | — | 0.3x | 10.63 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 105.56 | -1.23 | 2.85 | — | 0.9x | 106.87 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-22 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GEV | NYSE | 776.26 | 5.57 | 2.84 | — | 0.7x | 735.31 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IONQ | NYSE | 26.26 | 5.17 | 2.78 | — | 0.4x | 24.97 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | 324.3 | 3.83 | 2.78 | — | 0.6x | 312.34 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-02 (90d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ETN | NYSE | 330.46 | 1.39 | 2.73 | — | 0.7x | 325.92 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SDGR | NASDAQ | 26.03 | 6.20 | 2.73 | — | 0.6x | 24.51 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DIOD | NASDAQ | 83.28 | 4.40 | 2.67 | — | 0.4x | 79.77 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PWR | NYSE | 596.25 | 2.70 | 2.64 | — | 0.6x | 580.60 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 331.75 | 11.78 | -2.64 | — | 0.5x | 296.79 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HPE | NYSE | 44.65 | 4.42 | 2.62 | — | 0.5x | 42.76 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-23 (8d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INIO | NASDAQ | 14.14 | 8.60 | 2.55 | — | 0.4x | 13.02 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-27 (35d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| QNT | NASDAQ | 36.95 | 8.61 | 2.54 | — | 0.4x | 34.02 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | 690.46 | 6.73 | 2.51 | — | 0.4x | 646.95 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-30 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MPWR | NASDAQ | 1315.85 | 4.02 | 2.50 | — | 0.4x | 1265.02 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BFLY | NYSE | 6.02 | 3.97 | 2.49 | — | 0.5x | 5.79 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWV | NASDAQ | 47.96 | 8.63 | 2.48 | — | 0.3x | 44.15 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-10 (21d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 59.2 | 3.14 | 2.47 | — | 0.5x | 57.40 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASTS | NASDAQ | 28.59 | 6.48 | 2.46 | — | 0.3x | 26.85 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| VSAT | NASDAQ | 73.82 | 14.27 | 2.41 | — | 0.4x | 64.60 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-05 (26d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CAT | NYSE | 572.28 | 1.88 | 2.40 | — | 0.8x | 561.74 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BELFA | NASDAQ | 176.77 | 3.71 | 2.39 | — | 0.4x | 170.44 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TRMD | NASDAQ | 35.07 | 3.88 | 2.37 | — | 0.9x | 33.76 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-04 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BETA | NYSE | 18.08 | 5.36 | 2.32 | — | 0.4x | 17.16 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-03 (28d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RKLB | NASDAQ | 54.27 | 6.66 | 2.28 | — | 0.3x | 50.88 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCCO | NYSE | 145.75 | -0.84 | 2.23 | — | 0.6x | 146.99 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-21 (41d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| APH | NYSE | 79.28 | 5.51 | 2.22 | — | 0.6x | 75.14 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-28 (34d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LFTO | NASDAQ | 24.79 | -5.16 | -2.18 | — | 0.4x | 26.14 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-12 (19d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| JBL | NYSE | 245.94 | 4.25 | 2.09 | — | 0.6x | 235.91 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-30 (62d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EFXT | NYSE | 20.39 | 5.37 | 2.06 | — | 0.6x | 19.35 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-29 (33d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ORCL | NYSE | 110.44 | 3.09 | 2.04 | — | 0.5x | 107.13 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-09-10 (82d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LMT | NYSE | 610.65 | 0.79 | -2.03 | — | 1.1x | 605.88 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-10-22 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WGS | NASDAQ | 53.94 | 9.79 | 2.02 | — | 0.4x | 49.13 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WWB | NASDAQ | 29.89 | 15.32 | -2.01 | — | 0.3x | 25.92 | yahoo_chart_daily | 2026-11-27 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CEG | NASDAQ | 239.7 | 0.67 | 2.00 | — | 0.6x | 238.10 | yahoo_chart_daily | 2026-11-27 | US-listed | 2026-11-09 (22d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | Chg % | Pre-mkt % | Post-mkt % | Move vs avg daily | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SEI | NYSE | 5.08 | 1.99 | — | 0.8x | 61.58 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SLS | NASDAQ | 6.59 | 1.99 | — | 0.5x | 13.66 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TXN | NASDAQ | 0.92 | 1.95 | — | 0.2x | 281.85 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| VSH | NYSE | 5.05 | 1.95 | — | 0.8x | 23.97 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AVAV | NASDAQ | 4.68 | 1.93 | — | 0.9x | 95.78 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AVEX | NYSE | 3.71 | 1.93 | — | 0.5x | 14.00 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| IOND | NASDAQ | 5.23 | 1.85 | — | 0.9x | 55.06 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PDFS | NASDAQ | 4.76 | 1.84 | — | 0.7x | 34.68 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| PLTR | NASDAQ | -2.20 | 1.84 | — | 0.7x | 172.17 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DXCM | NASDAQ | -3.10 | -1.83 | — | 1.3x | 85.15 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GH | NASDAQ | 5.67 | 1.82 | — | 2.0x | 156.04 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ADI | NASDAQ | 1.41 | 1.80 | — | 0.3x | 346.00 | yahoo_chart_daily | 2026-11-27 | US-listed | — | Q4 2026 results, report date 2026-11-24 (Nasdaq earnings calendar; no headline lookup), consensus EPS $3.89 |
| ZG | NASDAQ | -5.50 | -1.76 | — | 1.5x | 31.26 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GD | NYSE | -0.08 | 1.74 | — | 0.1x | 363.36 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ZS | NASDAQ | 8.76 | -1.73 | — | 2.4x | 239.49 | yahoo_chart_daily | 2026-11-27 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HLUN_B | denmark | OMXCOP | 70.5 | +15.67 | DKK | 7.2x | 60.95 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-10 (21d ago) | N | Bexicaserin delivers positive Phase III headline results in the DEEp OCEAN trial across developmental and epileptic encephalopathies, announced 1 Dec |
| HLUN_A | denmark | OMXCOP | 66.7 | +14.41 | DKK | 5.7x | 58.30 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| MDATA | norway | OSL | 15.08 | +12.20 | NOK | 5.4x | 13.44 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-10-30 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| FLAT_B | sweden | OMXSTO | 9.45 | -9.22 | SEK | 2.9x | 10.41 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| ART | spain | BME | 29.4 | +8.89 | EUR | 4.5x | 27.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | ADR (OTC:SURRY) | 2026-07-28 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| KFAST_B | sweden | OMXSTO | 9.28 | +8.54 | SEK | 4.7x | 8.55 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-02-18 (286d ago) | N | no fresh catalyst found |
| NWG | poland | GPW | 86.7 | +8.38 | PLN | 4.3x | 80.00 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-20 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| MGN | norway | OSL | 20.15 | +8.10 | NOK | 4.5x | 18.64 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-10-30 (32d ago) | N | Magnora's 52%-owned subsidiary Magnora Data Center ASA says power supply for its Hämeenlinna data-centre project near Helsinki is accelerated to Q1 2028, earlier than previously communicated (regulatory release, 1 Dec 07:12 CET) |
| GXI | germany | XETR | 32.82 | +7.82 | EUR | 5.0x | 30.44 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-10-30 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| FNOVA_B | sweden | OMXSTO | 24.2 | +7.56 | SEK | 5.0x | 22.50 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| ROB | poland | GPW | 28.15 | +7.24 | PLN | 4.6x | 26.25 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-20 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| VWS | denmark | OMXCOP | 175 | +7.23 | DKK | 2.7x | 163.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-11 (20d ago) | N | BofA Global Research double-upgrades Vestas to Buy from Underperform and lifts its price target 33% to DKK 220, citing stronger US orders and better offshore margins; the shares top the STOXX 600 |
| APR | norway | OSL | 36.2 | -6.94 | NOK | 2.0x | 38.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-10-29 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| GN | denmark | OMXCOP | 128.75 | +6.67 | DKK | 3.1x | 120.70 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | ADR (OTC:GNNDY) | 2026-11-05 (26d ago) | N | GN Store Nord initiates a DKK 1bn share buyback running to 9 Mar 2027 after the sale of its Hearing business to Amplifon closed, with a further DKK 3bn of buybacks to be sought at the March 2027 AGM |
| ELI | belgium | EURONEXT | 141.3 | +6.64 | EUR | 5.9x | 132.50 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-07-29 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 22.1 | -6.16 | NOK | 1.2x | 23.55 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2024-05-30 (915d ago) | — | no catalyst lookup (outside the per-run budget) |
| SZG | germany | XETR | 47.64 | +5.91 | EUR | 1.8x | 44.98 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-12 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| LMGAB | sweden | OMXSTO | 55.05 | -5.90 | SEK | 2.4x | 58.50 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-10-30 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAF | germany | XETR | 54.9 | +5.78 | EUR | 1.3x | 51.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-04 (27d ago) | N | no fresh company catalyst found; Siltronic rides the European chip rally on AI wafer-demand optimism after the 18 Nov Berenberg upgrade |
| DBG | france | EURONEXT | 7.81 | +5.75 | EUR | 4.2x | 7.38 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-05-28 (187d ago) | N | TP ICAP Midcap defends the Scholz acquisition, raises its target to EUR 11.50 from EUR 11.30 and reiterates Buy, ahead of FY2026 results on 3 Dec |
| EMG | uk | LSE | 287.2 | -5.59 | GBX | 2.5x | 304.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-07-28 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| PGE | poland | GPW | 17.16 | +5.57 | PLN | 2.7x | 16.25 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-24 (7d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENA | poland | GPW | 22 | +5.26 | PLN | 3.0x | 20.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-03 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| PNN | uk | LSE | 351.4 | +5.15 | GBX | 4.0x | 334.20 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-12-01 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASRNL | netherlands | EURONEXT | 82.98 | +5.12 | EUR | 5.5x | 78.94 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-08-19 (104d ago) | — | no catalyst lookup (outside the per-run budget) |
| DEC | france | EURONEXT | 26.74 | -5.04 | EUR | 3.7x | 28.16 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-07-30 (124d ago) | — | no catalyst lookup (outside the per-run budget) |
| S92 | germany | XETR | 51 | +4.85 | EUR | 1.2x | 48.64 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-12 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRF | spain | BME | 10.93 | -4.50 | EUR | 4.8x | 11.45 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | none | 2026-11-02 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| LAND | switzerland | SIX | 57.3 | -4.34 | CHF | 2.6x | 59.90 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | live | US line (OTC:BRLAF) | 2026-10-29 (33d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SRL | ASX | 13.7 | +22.98 | AUD | 3.3x | 11.14 | yahoo_chart_daily | 2026-11-29 | 2026-12-01 | settled | none | 2026-09-07 (85d ago) | N | Sunrise Energy Metals moves the Syerston scandium project from planning to procurement while pursuing US government debt funding and a Nasdaq primary listing; no ASX announcement since Monday, and the four-day rally has run to 52.9% |
| SLX | ASX | 3.18 | +16.91 | AUD | 3.2x | 2.72 | yahoo_chart_daily | 2026-11-29 | 2026-12-01 | settled | none | 2026-08-27 (96d ago) | N | The US Nuclear Regulatory Commission grants 51%-owned joint venture Global Laser Enrichment a construction and operating licence for the Paducah laser enrichment facility in Kentucky, two months ahead of schedule (ASX release 1 Dec, 8:23 a.m. AEDT) |
| MGH | ASX | 3.4 | +11.11 | AUD | 3.6x | 3.06 | yahoo_chart_daily | 2026-11-29 | 2026-12-01 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CU6 | ASX | 1.95 | +8.33 | AUD | 1.5x | 1.80 | yahoo_chart_daily | 2026-11-29 | 2026-12-01 | settled | none | 2026-08-26 (97d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DOID | indonesia | IDX | 143 | +34.91 | IDR | 8.9x | 106.00 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2022-05-23 (1653d ago) | — | no catalyst lookup (outside the per-run budget) |
| FUTR | indonesia | IDX | 155 | +31.36 | IDR | 5.6x | 118.00 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| TFCO | indonesia | IDX | 1700 | +25.00 | IDR | 3.6x | 1360.00 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300563 | china | SZSE | 24.6 | +20.00 | CNY | 4.5x | 20.50 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2025-10-25 (402d ago) | — | no catalyst lookup (outside the per-run budget) |
| 301141 | china | SZSE | 38.1 | +20.00 | CNY | 4.6x | 31.75 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MTARTECH | india | BSE | 7039.05 | +20.00 | INR | 5.5x | 5865.90 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-10-29 (33d ago) | N | Shares lock at the 20% upper circuit after a Bloomberg report that SpaceX plans ~4.3GW of Bloom Energy fuel cells for a $24bn AI data centre at Starbase, Texas; MTAR supplies Bloom with hot boxes and told the exchanges on 1 Dec that it is not a party to the deal |
| HEGAM | india | BSE | 332.35 | +19.74 | INR | 5.2x | 277.55 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-07-22 (132d ago) | N | Postal-ballot results filed 30 Nov approve the appointment of Riju Jhunjhunwala as Managing Director and CEO, and an ESOP 2026 e-vote plus a Replus Engitech related-party transaction opened on 1 Dec |
| TTL | india | NSE | 7.51 | +17.71 | INR | 4.8x | 6.38 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9541 | ksa | TADAWUL | 6.84 | +10.86 | SAR | 4.7x | 6.17 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2025-09-29 (428d ago) | — | no catalyst lookup (outside the per-run budget) |
| 6001 | ksa | TADAWUL | 25.84 | +9.96 | SAR | 5.0x | 23.50 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-01 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| APCO | thailand | SET | 3 | +9.49 | THB | 7.1x | 2.74 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4300 | ksa | TADAWUL | 19.17 | -7.30 | SAR | 3.7x | 20.68 | yahoo_chart_daily | 2026-11-30 | 2026-12-01 | settled | none | 2026-11-04 (27d ago) | — | no catalyst lookup (outside the per-run budget) |
| RSP | thailand | SET | 1.08 | -6.90 | THB | 2.8x | 1.16 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| VSL | newzealand | NZX | 7 | +6.87 | NZD | 3.1x | 6.55 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-08-24 (99d ago) | N | Vulcan Steel leads the NZX 50, up 6.87% to NZ$7.00, as the kiwi dollar falls below 82 Australian cents and MSCI rebalancing pulls money into Tasman-exposed names; no company announcement on either exchange |
| AWX | singapore | SGX | 5.76 | +6.08 | SGD | 1.0x | 5.43 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-08-12 (111d ago) | — | no catalyst lookup (outside the per-run budget) |
| 558 | singapore | SGX | 1.79 | +4.68 | SGD | 1.0x | 1.71 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-11-11 (20d ago) | — | no catalyst lookup (outside the per-run budget) |
| AGS | singapore | SGX | 2.77 | -3.82 | SGD | 2.7x | 2.88 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-11-03 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| SKL | newzealand | NZX | 7.9 | +3.27 | NZD | 2.0x | 7.65 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-08-20 (103d ago) | — | no catalyst lookup (outside the per-run budget) |
| TRA | newzealand | NZX | 7.49 | +2.60 | NZD | 2.7x | 7.30 | yahoo_chart_daily | 2026-11-29 | 2026-11-30 | settled | none | 2026-11-19 (12d ago) | — | no catalyst lookup (outside the per-run budget) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-11-20.1
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 239 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=225 mismatch=4 unverified=0 stale_reference=4
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 196, "live": 29} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=4.45pp (expected on a live market)
- cross_check mismatches: [{"region": "US", "symbol": "IBKR", "tv": -0.19, "yahoo": 1.048, "delta": -1.238, "ref_delta_pct": 1.048, "tv_implied_ref": 79.05, "yahoo_ref": 78.23, "yahoo_date": "2026-11-30", "yahoo_ref_date": "2026-11-27", "verdict": "stale_reference"}, {"region": "uk", "symbol": "GFIN.L", "tv": 49900.0, "yahoo": -4.143, "delta": 49904.143, "ref_delta_pct": -99.8, "tv_implied_ref": 0.042, "yahoo_ref": 21.0, "yahoo_date": "2026-12-01", "yahoo_ref_date": "2026-11-30", "verdict": "stale_reference"}, {"region": "china", "symbol": "300663.SZ", "tv": 20.03, "yahoo": 0.0, "delta": 20.03, "ref_delta_pct": -16.688, "tv_implied_ref": 6.64, "yahoo_ref": 7.97, "yahoo_date": "2026-11-30", "yahoo_ref_date": "2026-11-29", "verdict": "stale_reference"}, {"region": "thailand", "symbol": "COLOUR.BK", "tv": 6.383, "yahoo": 0.0, "delta": 6.383, "ref_delta_pct": -6.0, "tv_implied_ref": 0.94, "yahoo_ref": 1.0, "yahoo_date": "2026-11-30", "yahoo_ref_date": "2026-11-29", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 4 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 0 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=5 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "VICR", "tv": 13.162, "yahoo": 17.42, "delta": 4.258, "yahoo_asof": "08:11"}, {"symbol": "BRUN", "tv": 10.28, "yahoo": 0.0, "delta": 10.28, "yahoo_asof": "08:03"}]
- markets_with_lt5_rows: ['uk:less=4', 'germany:less=0', 'france:less=3', 'netherlands:egreater=3', 'netherlands:less=0', 'belgium:egreater=1', 'belgium:less=1', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=1', 'ireland:less=0', 'italy:less=0', 'switzerland:less=2', 'spain:egreater=2', 'spain:less=2', 'norway:less=4', 'denmark:less=3', 'finland:egreater=2', 'finland:less=0', 'poland:less=0', 'austria:egreater=3', 'austria:less=0', 'greece:egreater=4', 'greece:less=1', 'thailand:less=4', 'singapore:egreater=3', 'singapore:less=4', 'newzealand:egreater=3', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=44 deduped_against_pass_a_b=15 published=29 (up=41 down=3)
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
- bod_no_extended_hours: 132 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 4 US + 7 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 4 US + 7 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows
- earnings_calendar: Nasdaq public earnings calendar (calls=8 errors=0 symbols=104) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 2 (the screener's earnings_release_date disagreed with the calendar; the calendar's date is published)
- earnings_field_stale_detail: [{"ticker": "MRVL", "screener": "2026-08-27", "calendar": "2026-12-01"}, {"ticker": "CRDO", "screener": "2026-09-01", "calendar": "2026-12-01"}]
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 4, calendar 2, asx 0, screener 204. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- asx_announcements: 2 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 1 of 20 markets publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 1 | 96d | 0 | 0 |
| belgium | 1 | 0 | 125d | 0 | 0 |
| china | 2 | 1 | 402d | 0 | 0 |
| denmark | 4 | 1 | 21d | 0 | 3 |
| france | 2 | 0 | 187d | 0 | 0 |
| germany | 4 | 0 | 27d | 0 | 3 |
| india | 3 | 1 | 132d | 0 | 0 |
| indonesia | 3 | 2 | 1653d | 0 | 0 |
| ksa | 3 | 0 | 30d | 0 | 2 |
| netherlands | 1 | 0 | 104d | 0 | 0 |
| newzealand | 3 | 0 | 99d | 0 | 1 |
| norway | 4 | 0 | 33d | 0 | 0 |
| poland | 4 | 0 | 11d | 1 | 4 |
| singapore | 3 | 0 | 28d | 0 | 2 |
| spain | 2 | 0 | 126d | 0 | 1 |
| sweden | 4 | 2 | 286d | 0 | 0 |
| switzerland | 1 | 0 | 33d | 0 | 0 |
| thailand | 2 | 2 | n/a | 0 | 0 |
| uk | 2 | 0 | 126d | 1 | 1 |
| us | 158 | 3 | 27d | 6 | 104 |
- earnings_tiers: fresh=3 near=1 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 23 settled, 29 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'uk': 4, 'denmark': 4, 'norway': 4, 'sweden': 4, 'spain': 4, 'poland': 4, 'germany': 4, 'belgium': 2, 'france': 4, 'netherlands': 3, 'switzerland': 4, 'austria': 3, 'italy': 4, 'finland': 2, 'greece': 4, 'ireland': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'china': 3, 'india': 3, 'ksa': 3, 'thailand': 3, 'newzealand': 3, 'singapore': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 0
  (none - every source answered for every published row)

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-01 candidates=567 amc_reactions=0 pre_gaps=158 eu_reactions=29 asx_reactions=4 apac_reactions=18 catalyst_lookups=16 bod=132 pass_b2_candidates=44 pass_b2_dedup=15 pass_b2_published=29 earnings_calendar_rows=104 earnings_tiers_fresh=3 earnings_tiers_near=1 earnings_field_stale_rows=2 earnings_dates_catalog=4 earnings_dates_asx=0 asx_ann_rows=2 rows_dropped_stale_ref=4 rows_dropped_unresolved_ref=0 degraded_sources=0`
