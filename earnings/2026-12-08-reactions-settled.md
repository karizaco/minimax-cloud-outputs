# Earnings reaction scanner — 2026-12-08 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-08 12:16:45 Tue
- Run type: `settlement_pass` — the EU/UK session has closed, so the same rows as
  the 08:00 ET scan are republished with their SETTLED close and move.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US session
  is OPEN at 12:15 ET, so no US rows are published here - a live intraday price
  presented as a close would be a fabricated settle.
- artifact_contract: REACTION_ARTIFACT_V3
- morning_artifact: earnings/2026-12-08-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 18 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 2.07pp and a maximum of
  8.50pp; 12 of 18 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: RUSTA (+16.75%, sweden).
- 23 US names opened with a real gap; 15 have given back more than 25% of it, 15 more than half and 7 reversed outright (median give-back +60.13%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RUSTA | sweden | OMXSTO | 89.9 | +16.75 | +9.48 | +7.27 | SEK | 10.4x | n/a | 77.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-12-08 (0d ago) | Y | Q2 2026/27 interim report (reported 2026-12-08): sales +15.7%, adjusted EBITDA +25%, margin expansion across all segments and a record ten quarterly store openings |
| 0Z1Q | uk | LSE | 24.86 | +16.39 | — | — | USD | 6.1x | n/a | 21.32 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-19 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| DUE | germany | XETR | 13.76 | -16.30 | -14.23 | -2.07 | EUR | 5.8x | n/a | 16.44 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-12 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 37.6 | -13.56 | -5.06 | -8.50 | EUR | 10.2x | n/a | 43.50 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 1SXP | germany | XETR | 18.18 | -13.43 | — | — | EUR | 7.2x | n/a | 21.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-08-12 (118d ago) | — | pending catalyst lookup |
| SSPG | uk | LSE | 156.9 | -13.31 | -14.32 | +1.01 | GBX | 4.4x | n/a | 181.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-12-08 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| NCOD | norway | OSL | 21.6 | +11.05 | — | — | NOK | 4.0x | n/a | 19.45 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2025-02-13 (663d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKA | germany | XETR | 9.952 | -10.86 | -7.34 | -3.52 | EUR | 4.3x | n/a | 11.16 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-12-08 (0d ago) | Y | FY2025/2026 annual report (reported 2026-12-08): thyssenkrupp reports stronger operating performance and progress on its transformation, but projects free cash flow before M&A of up to -EUR700M for the year as sales rise |
| GAW | uk | LSE | 15140 | -10.57 | -5.43 | -5.14 | GBX | 6.5x | n/a | 16930.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-12-08 (0d ago) | Y | Trading update (reported 2026-12-08): core revenue of not less than GBP345.0m for the six months to 29 November 2026 (2025/26: GBP316.1m), licensing revenue of not less than GBP16.0m and profit before tax up at least 6.5% |
| IQMX | finland | OMXHEX | 7.85 | -10.18 | -8.70 | -1.48 | EUR | 1.8x | n/a | 8.74 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-05 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 26.32 | +9.94 | +5.76 | +4.18 | EUR | 2.9x | n/a | 23.94 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-09-03 (96d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 125 | -9.58 | -4.74 | -4.84 | PLN | 3.5x | n/a | 138.25 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-27 (11d ago) | — | no catalyst lookup (outside the per-run budget) |
| IDEX | norway | OSL | 12.4 | -9.49 | -10.58 | +1.09 | NOK | 1.8x | n/a | 13.70 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2025-02-27 (649d ago) | — | no catalyst lookup (outside the per-run budget) |
| HNSA | sweden | OMXSTO | 33.7 | -8.72 | — | — | SEK | 1.9x | n/a | 36.92 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-11 (27d ago) | — | pending catalyst lookup |
| HUNT | norway | OSL | 23.75 | +8.20 | +4.56 | +3.64 | NOK | 1.7x | n/a | 21.95 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2024-05-30 (922d ago) | — | no catalyst lookup (outside the per-run budget) |
| MNDI | uk | LSE | 715.4 | -7.93 | — | — | GBX | 5.1x | n/a | 777.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-07-30 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| RUG | sweden | OMXSTO | 89.4 | +7.71 | +7.71 | +0.00 | SEK | 5.3x | n/a | 83.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-04 (34d ago) | N | Largest shareholder Madhat bought 60,000 RugVista shares for SEK 5.1M, days after a board member sold shares (8 Dec 2026) |
| ECH | poland | GPW | 5.32 | -7.64 | -7.64 | +0.00 | PLN | 5.8x | n/a | 5.76 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-26 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| AMBU_B | denmark | OMXCOP | 91.45 | -7.63 | -4.60 | -3.03 | DKK | 4.3x | n/a | 99.00 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | ADR (OTC:AMBBY) | 2026-11-05 (33d ago) | N | no fresh catalyst found |
| NTECH | sweden | OMXSTO | 73.85 | -7.22 | — | — | SEK | 2.8x | n/a | 79.60 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-05 (33d ago) | — | pending catalyst lookup |
| BEKB | belgium | EURONEXT | 45.6 | +6.92 | +7.15 | -0.23 | EUR | 2.9x | n/a | 42.65 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-07-30 (131d ago) | — | no catalyst lookup (outside the per-run budget) |
| XPLRA | norway | OSL | 26.55 | +6.63 | +5.82 | +0.81 | NOK | 2.1x | n/a | 24.90 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-12 (26d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 56.2 | -5.47 | — | — | EUR | 2.3x | n/a | 59.45 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-24 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| NESTE | finland | OMXHEX | 23.33 | -4.46 | — | — | EUR | 2.7x | n/a | 24.42 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | US line (OTC:NTOIF) | 2026-10-29 (40d ago) | — | pending catalyst lookup |
| MMT | france | EURONEXT | 12.3 | +4.41 | +4.92 | -0.51 | EUR | 3.6x | n/a | 11.78 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2024-07-23 (868d ago) | — | pending catalyst lookup |
| AMP | italy | MIL | 13 | +4.21 | — | — | EUR | 2.3x | n/a | 12.47 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | US line (OTC:AMLTF) | 2026-10-29 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| APR | poland | GPW | 27.85 | -3.80 | — | — | PLN | 2.3x | n/a | 28.95 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-04 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| BELA | greece | ATHEX | 27.14 | -3.76 | — | — | EUR | 3.0x | n/a | 28.20 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-09-24 (75d ago) | — | no catalyst lookup (outside the per-run budget) |
| BITTI | finland | OMXHEX | 35.95 | -3.62 | -4.16 | +0.54 | EUR | 1.1x | n/a | 37.30 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2022-02-10 (1762d ago) | N | no fresh catalyst found |
| TITC | belgium | EURONEXT | 44.32 | -3.57 | — | — | EUR | 2.8x | n/a | 45.96 | yahoo_chart_daily | 2026-12-07 | 2026-12-08 | settled | none | 2026-11-05 (33d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-08 12:17:37 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 87 of 87 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 23 names that opened with a real gap (open move at or beyond
  the 2% noise band), 15 have given back more than
  25% of it, 15 more than half, and 7
  reversed outright. Median give-back +60.13%, max +100.00%.
- 64 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| COGT | -30.86 | -31.76 | -33.30 | -28.52 | -28.72 | +9.57 | held | — |
| USNA | +20.92 | +25.51 | +19.77 | +12.67 | +10.17 | +60.13 | faded | fading in progress |
| BKV | +15.12 | +8.92 | -1.01 | +1.49 | +1.79 | +79.93 | faded | fading in progress |
| JLHL | +13.48 | +7.96 | +0.46 | +2.34 | +2.87 | +63.94 | faded | fading in progress |
| THO | -9.34 | -4.98 | -7.49 | -10.23 | -10.55 | +0.00 | held | — |
| MEI | +8.13 | +8.02 | +2.88 | +4.01 | +3.91 | +51.25 | faded | fading in progress |
| DBI | +7.80 | +21.22 | +18.54 | +6.83 | +9.76 | +54.01 | faded | fading in progress |
| OLLI | -7.27 | -5.05 | -1.90 | -0.55 | +1.58 | +100.00 | reverse | fading in progress; reversed |
| TOL | -6.62 | -4.77 | -4.66 | -4.56 | -4.68 | +1.89 | held | — |
| EIKN | +6.35 | +0.00 | -2.38 | -0.50 | -0.50 | — | no_move | no gap at the open |
| TMC | +5.63 | +4.23 | +1.88 | +1.64 | +1.17 | +72.34 | faded | fading in progress |
| GLXY | +5.45 | +4.04 | +1.97 | -3.03 | -2.62 | +100.00 | reverse | fading in progress; reversed |
| ZBIO | +5.33 | +6.38 | +2.35 | +3.27 | +4.88 | +23.51 | held | — |
| OCUL | +5.03 | +3.82 | +0.35 | -1.82 | -2.17 | +100.00 | reverse | fading in progress; reversed |
| MOD | +4.70 | +2.31 | +2.05 | +5.66 | +6.37 | +0.00 | held | — |
| LIME | -4.28 | -9.86 | -4.79 | -4.51 | -4.45 | +54.87 | faded | fading in progress |
| T | -4.00 | -4.83 | -2.96 | -2.33 | -2.18 | +54.87 | faded | fading in progress |
| ACMR | +3.83 | +1.36 | -0.26 | -0.71 | -0.83 | +100.00 | no_move | no gap at the open |
| AXTI | +3.68 | +1.88 | +0.30 | -1.19 | -1.19 | +100.00 | no_move | no gap at the open |
| AAOI | +3.56 | +1.00 | -1.89 | -3.84 | -3.76 | +100.00 | no_move | no gap at the open |
| BHVN | +3.52 | +4.44 | -3.33 | -4.57 | -4.99 | +100.00 | reverse | fading in progress; reversed |
| ALGM | +3.37 | +1.85 | +0.46 | +0.94 | +0.79 | +57.30 | no_move | no gap at the open |
| UCTT | +3.36 | +1.36 | -0.63 | -1.81 | -2.62 | +100.00 | no_move | no gap at the open |
| SITM | +3.19 | +1.83 | -0.37 | +0.97 | +1.38 | +24.59 | no_move | no gap at the open |
| VICR | +3.15 | +1.36 | +0.76 | +0.78 | +0.24 | +82.35 | no_move | no gap at the open |
| TSEM | +3.09 | +0.76 | +1.05 | +0.34 | +0.05 | +93.42 | no_move | no gap at the open |
| BE | +3.04 | +0.71 | -4.19 | -5.62 | -5.88 | +100.00 | no_move | no gap at the open |
| NVTS | +3.03 | +1.22 | -1.83 | -2.31 | -1.97 | +100.00 | no_move | no gap at the open |
| MXL | +3.03 | +1.55 | -1.80 | -2.37 | -2.51 | +100.00 | no_move | no gap at the open |
| SM | +2.96 | +0.88 | +0.85 | -0.91 | -0.79 | +100.00 | no_move | no gap at the open |
| PENG | +2.82 | +1.89 | -0.12 | -2.04 | -1.97 | +100.00 | no_move | no gap at the open |
| BELFB | +2.75 | +2.11 | -1.29 | -0.89 | -2.05 | +100.00 | reverse | fading in progress; reversed |
| WOLF | +2.74 | +0.58 | -3.85 | -3.95 | -4.45 | +100.00 | no_move | no gap at the open |
| CRWV | +2.70 | +1.39 | +0.42 | -0.99 | -0.99 | +100.00 | no_move | no gap at the open |
| STRL | +2.68 | -0.15 | -2.61 | -1.86 | -2.26 | +0.00 | no_move | no gap at the open |
| AMKR | +2.66 | +1.17 | -0.54 | -0.60 | -0.73 | +100.00 | no_move | no gap at the open |
| AMD | +2.64 | +0.31 | -2.50 | -2.71 | -2.69 | +100.00 | no_move | no gap at the open |
| TTMI | +2.59 | +1.96 | -1.61 | -0.48 | -0.98 | +100.00 | no_move | no gap at the open |
| ECG | +2.58 | +0.31 | -1.74 | -1.68 | -2.55 | +100.00 | no_move | no gap at the open |
| MTZ | +2.56 | +0.49 | -0.75 | -0.86 | -1.15 | +100.00 | no_move | no gap at the open |
| AAON | +2.55 | +2.83 | +1.67 | +3.37 | +2.89 | +0.00 | held | — |
| MRVL | +2.54 | +1.36 | -0.81 | -0.70 | -0.75 | +100.00 | no_move | no gap at the open |
| CLS | +2.53 | +0.75 | +0.06 | -2.34 | -1.93 | +100.00 | no_move | no gap at the open |
| FLEX | +2.50 | +1.21 | -0.35 | -1.37 | -1.64 | +100.00 | no_move | no gap at the open |
| BELFA | +2.50 | — | — | — | -2.30 | — | unknown | — |
| ACCV | +2.47 | +2.56 | -3.16 | -0.84 | -1.38 | +100.00 | reverse | fading in progress; reversed |
| OUST | +2.46 | +1.32 | -0.57 | -1.25 | -1.14 | +100.00 | no_move | no gap at the open |
| META | +2.43 | +1.38 | +1.64 | +1.81 | +2.01 | +0.00 | no_move | no gap at the open |
| AEHR | +2.40 | +0.61 | -2.14 | -6.54 | -6.55 | +100.00 | no_move | no gap at the open |
| TER | +2.38 | +1.60 | -0.14 | -0.69 | -0.82 | +100.00 | no_move | no gap at the open |
| KRMN | +2.38 | +0.67 | +0.03 | +1.34 | +0.94 | +0.00 | no_move | no gap at the open |
| IREN | +2.33 | +0.23 | -2.07 | -3.01 | -2.37 | +100.00 | no_move | no gap at the open |
| CRDO | +2.33 | -1.31 | -5.26 | -5.39 | -5.90 | +0.00 | no_move | no gap at the open |
| FRVO | +2.28 | -0.17 | -2.11 | -0.42 | -0.08 | +52.94 | no_move | no gap at the open |
| ONTO | +2.27 | +1.73 | -0.07 | -0.47 | -0.53 | +100.00 | no_move | no gap at the open |
| ALAB | +2.27 | -0.06 | -0.70 | -2.41 | -2.36 | +0.00 | no_move | no gap at the open |
| INTC | +2.26 | +1.05 | -1.78 | -2.50 | -2.40 | +100.00 | no_move | no gap at the open |
| PL | +2.23 | +1.77 | -0.65 | -1.12 | -0.76 | +100.00 | no_move | no gap at the open |
| VRT | +2.23 | +0.58 | -1.51 | -1.30 | -1.20 | +100.00 | no_move | no gap at the open |
| LRCX | +2.20 | +2.41 | -0.32 | -2.03 | -2.16 | +100.00 | reverse | fading in progress; reversed |
| XE | +2.16 | +0.67 | -3.63 | -4.18 | -4.39 | +100.00 | no_move | no gap at the open |
| MU | +2.14 | +0.64 | -1.49 | -2.34 | -2.31 | +100.00 | no_move | no gap at the open |
| LUNR | +2.13 | +0.30 | -1.27 | -1.87 | -1.11 | +100.00 | no_move | no gap at the open |
| LEU | +2.12 | +1.00 | -2.29 | -1.68 | -1.50 | +100.00 | no_move | no gap at the open |
| NBIS | +2.10 | -1.01 | -2.44 | -3.76 | -3.35 | +0.00 | no_move | no gap at the open |
| RBRK | +2.07 | +0.82 | +5.84 | +8.83 | +8.08 | +0.00 | no_move | no gap at the open |
| INOD | +2.07 | +0.64 | +0.95 | +1.39 | +1.76 | +0.00 | no_move | no gap at the open |
| BAH | +2.06 | +2.02 | +4.66 | +4.96 | +4.38 | +0.00 | held | — |
| RIOT | +2.05 | +0.57 | -3.33 | -3.93 | -2.39 | +100.00 | no_move | no gap at the open |
| APLD | +2.05 | +0.15 | -2.81 | -5.46 | -4.59 | +100.00 | no_move | no gap at the open |
| KLAC | +2.01 | +1.79 | +0.09 | -0.78 | -1.20 | +100.00 | no_move | no gap at the open |
| FTNT | +2.00 | +0.96 | +7.10 | +8.36 | +8.85 | +0.00 | no_move | no gap at the open |
| OKLO | +1.98 | -0.05 | -1.89 | -2.81 | -1.84 | +0.00 | no_move | no gap at the open |
| VIA | +1.97 | +1.01 | +2.07 | +1.93 | +1.48 | +0.00 | no_move | no gap at the open |
| SEI | +1.96 | +0.06 | -3.35 | -2.84 | -2.35 | +100.00 | no_move | no gap at the open |
| GFS | +1.95 | +1.02 | +1.51 | +1.87 | +1.85 | +0.00 | no_move | no gap at the open |
| AMRC | +1.95 | +1.58 | -3.07 | -4.30 | -4.60 | +100.00 | no_move | no gap at the open |
| ANET | +1.92 | +0.94 | +1.49 | +2.14 | +1.71 | +0.00 | no_move | no gap at the open |
| OKTA | +1.92 | +0.66 | +9.17 | +10.86 | +9.70 | +0.00 | no_move | no gap at the open |
| CBRS | +1.89 | -0.27 | -1.16 | -0.41 | -0.58 | +0.00 | no_move | no gap at the open |
| VSH | +1.89 | +1.62 | -0.13 | +0.00 | -0.43 | +100.00 | no_move | no gap at the open |
| NN | +1.89 | +0.80 | +0.40 | -0.40 | -0.30 | +100.00 | no_move | no gap at the open |
| HPE | +1.89 | +1.43 | +3.57 | +4.91 | +5.42 | +0.00 | no_move | no gap at the open |
| CRS | +1.88 | +1.34 | +1.60 | +1.46 | +1.24 | +7.46 | no_move | no gap at the open |
| FRNM | +1.87 | +1.10 | -1.41 | -5.18 | -6.06 | +100.00 | no_move | no gap at the open |
| DOCN | +1.87 | +1.99 | +2.30 | +2.35 | +1.61 | +19.10 | no_move | no gap at the open |
| AMAT | +1.87 | +1.72 | +1.76 | +0.50 | +0.30 | +82.56 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 5 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a
  market's slot was freed by a row that died at the reference-close gate - a dead
  row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose
  Yahoo symbol does not exist, resolved through another spelling of the SAME company
  - checked against Yahoo's own name for it, never a guess)
- settlement: the EU/UK session is CLOSED at this fire, so every row's `Settle`
  cell reads `settled` and its move is the session's own move.
- morning_artifact: found locally
- catalyst_catalog: found locally
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN
  region; the same ticker on another venue is a different company and is not used.
- scan_to_settle: 18 rows compared with the 08:00 ET scan, median drift 2.07pp, max 8.50pp, 12 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=1 unverified=0 stale_reference=1
- rows_dropped_stale_ref: 1 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 3, calendar 0, asx 0, screener 27. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=4 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 1 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 2 | 0 | 131d | 0 | 0 |
| denmark | 1 | 0 | 33d | 0 | 0 |
| finland | 4 | 0 | 96d | 0 | 0 |
| france | 1 | 0 | 868d | 0 | 0 |
| germany | 4 | 1 | 26d | 1 | 2 |
| greece | 2 | 0 | 75d | 0 | 1 |
| italy | 1 | 0 | 40d | 0 | 0 |
| norway | 4 | 0 | 663d | 0 | 1 |
| poland | 3 | 0 | 12d | 0 | 2 |
| sweden | 4 | 0 | 33d | 1 | 2 |
| uk | 4 | 0 | 19d | 2 | 3 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- us_gap_path: 87 of 87 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-08 12:17:37 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 64 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 0
  (none - every source answered for every published row)

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-08 eu_rows=30 scan_matched=18 scan_to_settle_median_pp=2.0717031630170375 catalyst_lookups=16 rows_dropped_stale_ref=1 degraded_sources=0`
