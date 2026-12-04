# Earnings reaction scanner — 2026-12-04 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-04 12:16:52 Fri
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
- morning_artifact: earnings/2026-12-04-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 21 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.70pp and a maximum of
  2.30pp; 8 of 21 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: HNSA (-8.99%, sweden).
- 115 US names opened with a real gap; 31 have given back more than 25% of it, 20 more than half and 14 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HNSA | sweden | OMXSTO | 46.78 | -8.99 | — | — | SEK | 2.2x | n/a | 51.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-11 (23d ago) | — | pending catalyst lookup |
| CYNCA | sweden | OMXSTO | 33.85 | +8.32 | +7.04 | +1.28 | SEK | 5.4x | n/a | 31.25 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-10-22 (43d ago) | — | pending catalyst lookup |
| CLAS_B | sweden | OMXSTO | 549.5 | +7.12 | +6.14 | +0.98 | SEK | 4.4x | n/a | 513.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-12-03 (1d ago) | Y | Clas Ohlson Q2 2027 (ended Oct 31): operating profit slightly below expectations; Pareto expects to raise estimates after strong November sales; broker Alandsbanken negative on the report (reported 2026-12-03) |
| VITR | sweden | OMXSTO | 125.1 | +7.11 | +5.22 | +1.89 | SEK | 4.9x | n/a | 116.80 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-10-22 (43d ago) | — | pending catalyst lookup |
| SENSO | finland | OMXHEX | 23.78 | +6.16 | +5.89 | +0.27 | EUR | 1.7x | n/a | 22.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-09-03 (92d ago) | — | no catalyst lookup (outside the per-run budget) |
| DFENS | norway | OSL | 14.15 | +5.99 | +4.87 | +1.12 | NOK | 2.9x | n/a | 13.35 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-26 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 105 | -5.91 | -5.20 | -0.71 | EUR | 1.0x | n/a | 111.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-05 (29d ago) | — | pending catalyst lookup |
| ABVX | france | EURONEXT | 74.55 | -5.81 | -5.37 | -0.44 | EUR | 1.7x | n/a | 79.15 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-09-21 (74d ago) | N | Piper Sandler 38th Annual Healthcare Conference presentation: obefazimod ulcerative-colitis data (48% endoscopic remission at week 52 on the high dose vs 10% on placebo) and the regulatory/commercial timeline for a US launch |
| ART | spain | BME | 27.7 | -5.78 | -3.74 | -2.04 | EUR | 2.5x | n/a | 29.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | ADR (OTC:SURRY) | 2026-07-28 (129d ago) | — | no catalyst lookup (outside the per-run budget) |
| SREN | switzerland | SIX | 143.8 | -5.77 | -5.54 | -0.23 | CHF | 5.3x | n/a | 152.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-08-06 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| NRC | norway | OSL | 9.22 | +5.73 | +6.77 | -1.04 | NOK | 4.0x | n/a | 8.72 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-05 (29d ago) | — | pending catalyst lookup |
| ACP | poland | GPW | 249.1 | +5.69 | +5.05 | +0.64 | PLN | 2.6x | n/a | 235.70 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-26 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 105.1 | -5.23 | -5.86 | +0.63 | EUR | 0.9x | n/a | 110.90 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-18 (16d ago) | — | no catalyst lookup (outside the per-run budget) |
| DBG | france | EURONEXT | 8.335 | +5.11 | +5.74 | -0.63 | EUR | 2.9x | n/a | 7.93 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-12-03 (1d ago) | Y | Derichebourg FY2026 (ended Sep 30): revenue EUR 4.17bn, +25%; net income EUR 148.1M; proposes doubling the dividend to EUR 0.26/share and raises its 2027 ambitions (reported 2026-12-03) |
| APR | norway | OSL | 38 | +4.97 | +4.42 | +0.55 | NOK | 1.3x | n/a | 36.20 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-10-29 (36d ago) | — | pending catalyst lookup |
| HUNT | norway | OSL | 21.65 | -4.84 | — | — | NOK | 1.0x | n/a | 22.75 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2024-05-30 (918d ago) | — | no catalyst lookup (outside the per-run budget) |
| IG | denmark | OMXCOP | 14.56 | +4.75 | +7.05 | -2.30 | DKK | 2.8x | n/a | 13.90 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | US line (OTC:IGDFF) | — | — | no catalyst lookup (outside the per-run budget) |
| NOKIA | finland | OMXHEX | 7.352 | -4.69 | -5.39 | +0.70 | EUR | 1.2x | n/a | 7.71 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | ADR (NYSE:NOK) | 2026-10-22 (43d ago) | — | pending catalyst lookup |
| WAF | germany | XETR | 53 | -4.68 | -4.50 | -0.18 | EUR | 1.1x | n/a | 55.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-04 (30d ago) | — | pending catalyst lookup |
| ALR | poland | GPW | 133.75 | -4.63 | — | — | PLN | 2.1x | n/a | 140.25 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | US line (OTC:ALRTF) | 2026-10-26 (39d ago) | — | no catalyst lookup (outside the per-run budget) |
| WPP | uk | LSE | 418.3 | +4.63 | — | — | GBX | 3.3x | n/a | 399.80 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | ADR (NYSE:WPP) | 2026-08-06 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| REL | uk | LSE | 3241 | +4.58 | +3.52 | +1.06 | GBX | 3.7x | n/a | 3099.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-07-23 (134d ago) | — | pending catalyst lookup |
| RHM | germany | XETR | 800.2 | +4.55 | +3.48 | +1.07 | EUR | 1.9x | n/a | 765.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-05 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASM | netherlands | EURONEXT | 633 | -4.52 | -3.95 | -0.57 | EUR | 1.2x | n/a | 663.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | US line (OTC:ASMXF) | 2026-10-27 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| AJB | uk | LSE | 611 | +4.44 | +3.85 | +0.59 | GBX | 2.9x | n/a | 585.00 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-12-03 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| CAP | france | EURONEXT | 127.85 | +4.28 | — | — | EUR | 3.0x | n/a | 122.60 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | US line (OTC:MHEYF) | 2026-07-30 (127d ago) | — | pending catalyst lookup |
| SZG | germany | XETR | 49.5 | +4.25 | — | — | EUR | 1.3x | n/a | 47.48 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-12 (22d ago) | — | no catalyst lookup (outside the per-run budget) |
| MOH | greece | ATHEX | 61.65 | +4.23 | — | — | EUR | 2.1x | n/a | 59.15 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-24 (10d ago) | — | no catalyst lookup (outside the per-run budget) |
| FCT | italy | MIL | 13.09 | +4.18 | — | — | EUR | 1.7x | n/a | 12.56 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-07-29 (128d ago) | — | no catalyst lookup (outside the per-run budget) |
| ZEP | poland | GPW | 24.1 | +2.99 | — | — | PLN | 1.2x | n/a | 23.40 | yahoo_chart_daily | 2026-12-03 | 2026-12-04 | settled | none | 2026-11-27 (7d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-04 12:17:48 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 154 of 154 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 115 names that opened with a real gap (open move at or beyond
  the 2% noise band), 31 have given back more than
  25% of it, 20 more than half, and 14
  reversed outright. Median give-back +0.00%, max +100.00%.
- 39 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| CURV | -26.09 | -33.91 | -27.08 | — | -28.26 | +16.66 | held | — |
| CHPT | +20.85 | +29.38 | +37.56 | +18.60 | +19.14 | +34.85 | held | fading in progress |
| ALVO | +17.26 | +19.55 | +18.48 | +18.13 | +16.29 | +16.68 | held | — |
| ZUMZ | -13.86 | -3.92 | -0.68 | -4.74 | -1.96 | +50.00 | held | fading in progress |
| PD | +13.14 | +15.25 | +15.45 | +15.86 | +14.30 | +6.23 | held | — |
| PATH | -10.96 | -6.22 | -5.57 | -7.45 | -8.02 | +0.00 | held | — |
| SWBI | +10.47 | +4.70 | -1.58 | -3.10 | -2.68 | +100.00 | reverse | fading in progress; reversed |
| S | +9.82 | +9.89 | +16.63 | +16.76 | +16.44 | +0.00 | held | — |
| AXTI | -7.78 | -7.65 | -10.02 | -8.22 | -8.71 | +0.00 | held | — |
| CBRS | -7.74 | -8.97 | -14.35 | -15.08 | -15.35 | +0.00 | held | — |
| SSMR | -7.70 | +0.00 | +0.14 | +1.84 | +0.18 | — | no_move | no gap at the open |
| CRWV | -7.62 | -7.38 | -11.58 | -11.15 | -11.84 | +0.00 | held | — |
| COHU | -7.47 | -4.16 | -6.42 | -3.54 | -4.10 | +1.44 | held | — |
| DOCU | +7.39 | +12.37 | +19.56 | +15.82 | +16.08 | +0.00 | held | — |
| NBIS | -7.06 | -7.00 | -11.21 | -10.68 | -11.01 | +0.00 | held | — |
| COHR | -7.00 | -8.99 | -10.47 | -6.79 | -7.15 | +20.47 | held | — |
| CHRN | -6.46 | -2.13 | +0.86 | +1.88 | +2.62 | +100.00 | reverse | fading in progress; reversed |
| UCTT | -6.41 | -5.17 | -8.91 | -6.78 | -7.08 | +0.00 | held | — |
| AEHR | -6.33 | -6.59 | -9.23 | -6.65 | -7.10 | +0.00 | held | — |
| CRDO | -6.21 | -7.13 | -8.63 | -7.91 | -9.01 | +0.00 | held | — |
| SHAZ | -6.14 | -4.94 | -14.16 | -12.22 | -13.00 | +0.00 | held | — |
| ALAB | -6.14 | -7.45 | -7.35 | -5.59 | -6.83 | +8.32 | held | — |
| SMTC | -6.06 | -7.06 | -9.20 | -4.47 | -5.31 | +24.79 | held | — |
| HYMC | -6.05 | -0.11 | -1.74 | +3.73 | +2.58 | +100.00 | no_move | no gap at the open |
| TSEM | -6.01 | -7.43 | -8.35 | -7.15 | -7.46 | +0.00 | held | — |
| ORCL | -5.97 | -5.77 | -6.83 | -8.45 | -8.91 | +0.00 | held | — |
| LAES | -5.95 | -2.83 | -5.42 | +5.05 | +2.84 | +100.00 | reverse | fading in progress; reversed |
| FORM | -5.93 | -6.13 | -9.21 | -5.90 | -6.05 | +1.31 | held | — |
| USAS | -5.90 | -1.76 | -2.20 | +1.54 | +1.10 | +100.00 | no_move | no gap at the open |
| SITM | -5.82 | -6.67 | -8.41 | -5.70 | -6.46 | +3.15 | held | — |
| LITE | -5.82 | -6.34 | -6.06 | -4.01 | -4.60 | +27.44 | held | fading in progress |
| OUST | -5.69 | -5.55 | -6.39 | -3.61 | -3.94 | +29.01 | held | fading in progress |
| WOLF | -5.67 | -6.83 | -7.96 | -4.66 | -5.38 | +21.23 | held | — |
| TER | -5.64 | -5.85 | -7.76 | -5.51 | -5.62 | +3.93 | held | — |
| AAOI | -5.63 | -7.39 | -11.18 | -9.26 | -8.82 | +0.00 | held | — |
| APLD | -5.59 | -6.31 | -8.04 | -7.79 | -8.26 | +0.00 | held | — |
| INFQ | -5.54 | -5.05 | -1.58 | +2.48 | +0.25 | +100.00 | reverse | fading in progress; reversed |
| NVTS | -5.47 | -6.64 | -5.95 | -3.03 | -3.95 | +40.51 | held | fading in progress |
| MTSI | -5.47 | -5.66 | -7.75 | -5.77 | -6.53 | +0.00 | held | — |
| PENG | -5.36 | -6.23 | -7.93 | -5.22 | -5.45 | +12.52 | held | — |
| ARQQ | -5.30 | -3.05 | +2.88 | +1.04 | +0.96 | +100.00 | reverse | fading in progress; reversed |
| MRVL | -5.30 | -5.17 | -5.57 | -4.65 | -5.25 | +0.00 | held | — |
| INIO | -5.25 | -4.36 | -7.87 | -6.83 | -7.05 | +0.00 | held | — |
| CLS | -5.18 | -7.00 | -9.47 | -10.78 | -10.45 | +0.00 | held | — |
| IREN | -5.15 | -5.15 | -9.69 | -9.45 | -9.94 | +0.00 | held | — |
| ENTG | -5.14 | -6.29 | -7.13 | -4.40 | -4.99 | +20.67 | held | — |
| IONQ | -5.14 | -4.01 | -1.20 | +4.10 | +2.54 | +100.00 | reverse | fading in progress; reversed |
| BE | -5.13 | -5.37 | -5.07 | -3.60 | -4.13 | +23.09 | held | — |
| BTDR | -5.06 | -5.97 | -12.02 | -12.86 | -12.86 | +0.00 | held | — |
| POWI | -5.05 | -4.98 | -5.16 | -2.19 | -1.74 | +65.06 | faded | fading in progress |
| FCEL | -5.04 | -5.31 | -3.51 | -3.87 | -3.96 | +25.42 | held | fading in progress |
| ONTO | -5.03 | -5.97 | -8.17 | -5.26 | -5.40 | +9.55 | held | — |
| INTC | -4.93 | -5.26 | -6.72 | -5.33 | -5.63 | +0.00 | held | — |
| RGTI | -4.90 | -4.66 | -3.08 | +2.16 | +0.91 | +100.00 | reverse | fading in progress; reversed |
| CIFR | -4.87 | -6.09 | -7.85 | -4.33 | -3.38 | +44.50 | held | fading in progress |
| MPWR | -4.84 | -5.36 | -7.67 | -6.18 | -6.83 | +0.00 | held | — |
| KLAC | -4.80 | -5.39 | -5.65 | -4.14 | -4.47 | +17.07 | held | — |
| NVDA | -4.80 | -7.29 | -7.36 | -7.47 | -8.09 | +0.00 | held | — |
| QNT | -4.72 | -4.43 | -1.05 | +9.82 | +9.12 | +100.00 | reverse | fading in progress; reversed |
| LRCX | -4.71 | -5.75 | -6.65 | -5.31 | -5.41 | +5.91 | held | — |
| GEV | -4.70 | -4.57 | -6.52 | -6.09 | -6.32 | +0.00 | held | — |
| STX | -4.67 | -5.13 | -7.80 | -6.15 | -6.20 | +0.00 | held | — |
| AMKR | -4.66 | -5.55 | -6.46 | -5.93 | -6.18 | +0.00 | held | — |
| PDFS | -4.65 | -4.73 | -6.53 | — | -5.14 | +0.00 | held | — |
| AMAT | -4.62 | -5.52 | -6.00 | -5.04 | -5.25 | +4.89 | held | — |
| ICHR | -4.61 | -5.96 | -7.37 | -6.04 | -5.78 | +3.02 | held | — |
| MXL | -4.58 | -7.07 | -9.48 | -6.57 | -7.76 | +0.00 | held | — |
| FPS | -4.50 | -4.73 | -7.60 | -6.35 | -7.08 | +0.00 | held | — |
| VECO | -4.50 | -2.71 | -6.28 | -3.99 | -4.18 | +0.00 | held | — |
| AMD | -4.44 | -6.20 | -8.31 | -7.89 | -8.40 | +0.00 | held | — |
| GLW | -4.41 | -5.31 | -6.29 | -5.12 | -5.43 | +0.00 | held | — |
| VRT | -4.40 | -5.61 | -8.06 | -6.10 | -6.53 | +0.00 | held | — |
| VSXY | +4.39 | +5.07 | +9.92 | +10.09 | +9.55 | +0.00 | held | — |
| QUBT | -4.35 | -3.06 | -2.98 | +1.77 | +0.89 | +100.00 | reverse | fading in progress; reversed |
| P | -4.29 | -3.76 | -4.78 | -3.23 | -3.59 | +4.52 | held | — |
| ACLS | -4.29 | -3.47 | -5.59 | -4.34 | -4.54 | +0.00 | held | — |
| HUT | -4.20 | -4.04 | -7.30 | -6.21 | -6.38 | +0.00 | held | — |
| CGON | +4.17 | +4.17 | +1.02 | +0.75 | +0.36 | +91.37 | faded | fading in progress |
| SNDK | -4.13 | -4.40 | +0.29 | +2.30 | +2.46 | +100.00 | reverse | fading in progress; reversed |
| AEIS | -4.12 | -4.52 | -7.49 | -5.41 | -5.83 | +0.00 | held | — |
| AVGO | -4.07 | -4.67 | -6.85 | -7.41 | -7.80 | +0.00 | held | — |
| MKSI | -4.06 | -4.45 | -6.21 | -4.76 | -4.80 | +0.00 | held | — |
| DELL | -4.05 | -5.05 | -5.38 | -3.56 | -3.57 | +29.31 | held | fading in progress |
| FLNC | -3.98 | -4.68 | -4.68 | -5.40 | -5.58 | +0.00 | held | — |
| MU | -3.96 | -5.53 | -6.04 | -3.92 | -4.46 | +19.35 | held | — |
| HPE | -3.92 | -4.67 | -3.87 | -2.75 | -2.82 | +39.61 | held | fading in progress |
| MCHP | -3.88 | -3.73 | -3.78 | -3.98 | -4.35 | +0.00 | held | — |
| QBTS | -3.85 | -4.42 | -1.10 | +3.22 | +1.64 | +100.00 | reverse | fading in progress; reversed |
| LSCC | -3.81 | -3.34 | -3.81 | +1.51 | +1.61 | +100.00 | reverse | fading in progress; reversed |
| AYA | -3.77 | +0.21 | +0.04 | +2.89 | +2.13 | +0.00 | no_move | no gap at the open |
| ALGM | -3.77 | -5.33 | -7.79 | -5.97 | -6.46 | +0.00 | held | — |
| CLSK | -3.74 | -4.55 | -8.56 | -9.27 | -9.54 | +0.00 | held | — |
| MLYS | +3.68 | +0.87 | +2.41 | +1.07 | +0.80 | +8.05 | no_move | no gap at the open |
| ANET | -3.67 | -3.53 | -3.63 | -3.10 | -3.61 | +0.00 | held | — |
| RMBS | -3.65 | -5.07 | -7.37 | -5.31 | -6.04 | +0.00 | held | — |
| ADI | -3.60 | -3.34 | -3.10 | -2.21 | -2.48 | +25.75 | held | fading in progress |
| FRVO | -3.48 | -4.18 | -6.42 | -5.11 | -5.42 | +0.00 | held | — |
| QCOM | -3.44 | -3.76 | -2.65 | -1.02 | -1.73 | +53.99 | faded | fading in progress |
| NXPI | -3.42 | -3.55 | -3.42 | -3.15 | -3.56 | +0.00 | held | — |
| EROC | -3.28 | -3.79 | -9.47 | -5.37 | -5.37 | +0.00 | held | — |
| ERO | -3.25 | -1.23 | +0.35 | +2.46 | +1.61 | +100.00 | no_move | no gap at the open |
| LILA | -3.25 | +1.36 | +1.68 | — | +2.57 | +0.00 | no_move | no gap at the open |
| NVMI | -3.15 | -3.32 | -4.38 | -3.41 | -3.19 | +3.92 | held | — |
| LFTO | -3.09 | -0.08 | +1.15 | +0.93 | -0.03 | +62.50 | no_move | no gap at the open |
| PAGS | -3.07 | +0.00 | -0.75 | -0.63 | -0.79 | — | no_move | no gap at the open |
| BHVN | -3.05 | -0.35 | -0.55 | -0.93 | -1.25 | +0.00 | no_move | no gap at the open |
| AVEX | -2.99 | -1.61 | -2.09 | -0.30 | -1.08 | +32.92 | no_move | no gap at the open |
| TXN | -2.99 | -3.20 | -2.63 | -2.64 | -2.77 | +13.44 | held | — |
| INOD | -2.98 | -2.83 | -8.02 | -7.27 | -7.83 | +0.00 | held | — |
| GLXY | -2.97 | -3.82 | -7.39 | -9.04 | -10.18 | +0.00 | held | — |
| LASR | -2.87 | -5.33 | -4.26 | -3.75 | -4.88 | +8.44 | held | — |
| LBRT | -2.78 | -4.03 | -3.89 | -1.53 | -1.39 | +65.51 | faded | fading in progress |
| ALM | -2.76 | -1.86 | -5.03 | -5.77 | -5.58 | +0.00 | no_move | no gap at the open |
| FSLY | -2.71 | -1.67 | +0.32 | +0.29 | +0.83 | +100.00 | no_move | no gap at the open |
| VOYG | -2.66 | -3.06 | -2.19 | -0.45 | -1.25 | +59.15 | faded | fading in progress |
| BDC | -2.66 | -1.95 | +0.98 | +1.22 | +1.09 | +100.00 | no_move | no gap at the open |
| AEM | -2.65 | +1.45 | +1.36 | +3.56 | +3.15 | +0.00 | no_move | no gap at the open |
| SA | -2.65 | +0.09 | +0.69 | +3.30 | +2.65 | +0.00 | no_move | no gap at the open |
| ANT | -2.61 | -1.28 | -5.63 | -0.75 | +0.33 | +100.00 | no_move | no gap at the open |
| Q | -2.54 | -3.36 | -5.25 | -3.87 | -4.19 | +0.00 | held | — |
| HLIT | -2.52 | -2.89 | -3.56 | -3.25 | -3.70 | +0.00 | held | — |
| AGI | -2.50 | +0.79 | +0.94 | +3.39 | +3.24 | +0.00 | no_move | no gap at the open |
| CAT | -2.42 | -1.54 | -1.42 | -1.02 | -1.17 | +24.03 | no_move | no gap at the open |
| SAIL | -2.40 | -0.58 | -0.38 | +0.36 | -0.29 | +50.00 | no_move | no gap at the open |
| MSFT | -2.37 | -1.96 | -2.26 | -3.08 | -3.34 | +0.00 | no_move | no gap at the open |
| NTAP | -2.33 | -2.81 | +0.37 | -0.21 | +0.26 | +100.00 | reverse | fading in progress; reversed |
| ETN | -2.29 | -2.55 | -2.13 | -2.75 | -3.19 | +0.00 | held | — |
| APH | -2.29 | -2.78 | -3.90 | -2.75 | -3.07 | +0.00 | held | — |
| CUBI | +2.29 | +1.50 | +0.19 | -0.44 | -0.45 | +100.00 | no_move | no gap at the open |
| PSQL | -2.25 | -1.96 | -6.28 | -1.37 | -3.92 | +0.00 | no_move | no gap at the open |
| MARA | -2.23 | -3.44 | -4.29 | -7.13 | -7.30 | +0.00 | held | — |
| CME | +2.18 | +0.99 | +1.70 | +0.80 | +0.83 | +16.16 | no_move | no gap at the open |
| SECZ | -2.16 | -3.09 | -8.11 | -6.39 | -6.03 | +0.00 | held | — |
| PVH | -2.11 | -2.92 | -2.24 | -0.49 | -1.15 | +60.62 | faded | fading in progress |
| CPRT | +2.09 | +3.12 | +3.49 | +2.56 | +2.39 | +23.40 | held | — |
| LLY | +2.07 | +1.81 | +1.16 | +3.03 | +3.16 | +0.00 | no_move | no gap at the open |
| CBRL | +2.07 | +1.66 | +3.24 | +5.31 | +5.42 | +0.00 | no_move | no gap at the open |
| AGLT | +2.05 | +2.96 | +2.95 | +3.19 | +2.51 | +15.20 | held | — |
| DIOD | -2.02 | -5.37 | -5.28 | -3.47 | -3.25 | +39.48 | held | fading in progress |
| PLTR | -2.00 | -1.07 | -0.84 | -1.10 | -1.45 | +0.00 | no_move | no gap at the open |
| PGR | +1.99 | +1.79 | +2.05 | +0.56 | +0.46 | +74.30 | no_move | no gap at the open |
| BLSH | -1.98 | -1.84 | +4.26 | +2.04 | +2.65 | +100.00 | no_move | no gap at the open |
| CEG | -1.98 | -2.69 | -4.07 | -3.92 | -4.00 | +0.00 | held | — |
| SPCX | -1.92 | -1.96 | -4.45 | -4.69 | -5.02 | +0.00 | no_move | no gap at the open |
| DOCS | -1.89 | +0.00 | +3.85 | +4.55 | +4.07 | — | no_move | no gap at the open |
| RBRK | -1.89 | -3.15 | +1.92 | +2.29 | +1.21 | +100.00 | reverse | fading in progress; reversed |
| NEM | -1.88 | +1.62 | +1.36 | +3.85 | +3.64 | +0.00 | no_move | no gap at the open |
| SHOP | -1.86 | -1.29 | +0.70 | +0.57 | +0.63 | +100.00 | no_move | no gap at the open |
| SWKS | -1.86 | -1.16 | +2.49 | +3.12 | +2.64 | +100.00 | no_move | no gap at the open |
| SNOW | -1.80 | -0.93 | +3.54 | +5.17 | +4.75 | +100.00 | no_move | no gap at the open |
| MBLY | -1.79 | -1.98 | -3.67 | -4.76 | -5.65 | +0.00 | no_move | no gap at the open |
| SHLS | -1.76 | -1.76 | -1.63 | -2.24 | -2.91 | +0.00 | no_move | no gap at the open |
| NET | -1.76 | -1.31 | +0.29 | -1.08 | -1.55 | +0.00 | no_move | no gap at the open |
| SYK | +1.75 | +1.19 | +1.84 | +1.42 | +1.09 | +8.40 | no_move | no gap at the open |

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
- scan_to_settle: 21 rows compared with the 08:00 ET scan, median drift 0.70pp, max 2.30pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 2, calendar 0, asx 0, screener 28. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=3 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 2 of 14 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 1 | 0 | 29d | 0 | 1 |
| denmark | 1 | 1 | n/a | 0 | 0 |
| finland | 2 | 0 | 92d | 0 | 0 |
| france | 4 | 0 | 74d | 1 | 2 |
| germany | 3 | 0 | 29d | 0 | 3 |
| greece | 1 | 0 | 10d | 0 | 1 |
| italy | 1 | 0 | 128d | 0 | 0 |
| netherlands | 1 | 0 | 38d | 0 | 0 |
| norway | 4 | 0 | 36d | 0 | 2 |
| poland | 3 | 0 | 8d | 1 | 2 |
| spain | 1 | 0 | 129d | 0 | 0 |
| sweden | 4 | 0 | 43d | 1 | 2 |
| switzerland | 1 | 0 | 120d | 0 | 0 |
| uk | 3 | 0 | 120d | 1 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- us_gap_path: 154 of 154 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-04 12:17:48 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 39 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — XTB-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (XTB-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-04 eu_rows=30 scan_matched=21 scan_to_settle_median_pp=0.6972336012444895 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=1`
