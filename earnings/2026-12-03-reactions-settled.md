# Earnings reaction scanner — 2026-12-03 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-03 12:16:35 Thu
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
- morning_artifact: earnings/2026-12-03-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 17 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.38pp and a maximum of
  4.31pp; 10 of 17 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: YUBICO (+22.73%, sweden).
- 112 US names opened with a real gap; 44 have given back more than 25% of it, 29 more than half and 7 reversed outright (median give-back +11.84%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| YUBICO | sweden | OMXSTO | 235.4 | +22.73 | +18.46 | +4.27 | SEK | 5.1x | n/a | 191.80 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | US line (OTC:YUBCF) | 2026-11-05 (28d ago) | N | Yubico phases out order bookings as a core reporting metric from Q1 2027, shifting to sales, recurring revenue and retention (itbrief, 2026-12-01) |
| YSN | germany | XETR | 230 | +15.35 | +14.84 | +0.51 | EUR | 4.2x | n/a | 199.40 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-13 (112d ago) | — | no catalyst lookup (outside the per-run budget) |
| MONY | uk | LSE | 227.2 | +10.72 | +9.16 | +1.56 | GBX | 7.5x | n/a | 205.20 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-07-21 (135d ago) | — | pending catalyst lookup |
| ENRGY | belgium | EURONEXT | 25.2 | +8.39 | — | — | EUR | 3.0x | n/a | 23.25 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-09-03 (91d ago) | — | pending catalyst lookup |
| HLUN_A | denmark | OMXCOP | 72.9 | +8.32 | +4.01 | +4.31 | DKK | 2.3x | n/a | 67.30 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CLAV | sweden | OMXSTO | 5.28 | +8.02 | +5.56 | +2.46 | SEK | 2.1x | n/a | 4.89 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-12 (21d ago) | — | pending catalyst lookup |
| ZAP | norway | OSL | 64.7 | +8.01 | +4.34 | +3.67 | NOK | 3.3x | n/a | 59.90 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-04 (29d ago) | — | pending catalyst lookup |
| AXVIK | sweden | OMXSTO | 58.7 | +7.90 | +7.90 | +0.00 | SEK | 3.4x | n/a | 54.40 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| UMI | belgium | EURONEXT | 18.54 | +7.48 | +5.86 | +1.62 | EUR | 2.3x | n/a | 17.25 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-07-31 (125d ago) | — | pending catalyst lookup |
| HLUN_B | denmark | OMXCOP | 76.1 | +7.03 | +4.29 | +2.74 | DKK | 2.2x | n/a | 71.10 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-10 (23d ago) | N | Bexicaserin cut monthly seizure frequency 47% from baseline vs 4% for placebo in a late-stage epilepsy trial; shares jumped (Reuters, 2026-12-01) |
| IQMX | finland | OMXHEX | 8.5 | +6.65 | +3.83 | +2.82 | EUR | 1.1x | n/a | 7.97 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-05 (28d ago) | — | no catalyst lookup (outside the per-run budget) |
| IWS | norway | OSL | 62.2 | +6.51 | — | — | NOK | 4.0x | n/a | 58.40 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-20 (13d ago) | — | pending catalyst lookup |
| XTB | poland | GPW | 115.16 | -6.47 | -6.30 | -0.17 | PLN | 1.9x | n/a | 123.12 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-19 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| LMGAB | sweden | OMXSTO | 57.35 | +6.11 | — | — | SEK | 2.3x | n/a | 54.05 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-10-30 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 103.4 | +5.73 | +6.34 | -0.61 | PLN | 3.5x | n/a | 97.80 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-20 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| SMOP | norway | OSL | 60.4 | +5.59 | — | — | NOK | 1.7x | n/a | 57.20 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-10-29 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 22.4 | +5.36 | — | — | EUR | 1.5x | n/a | 21.26 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-09-03 (91d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 110.9 | +5.32 | — | — | EUR | 0.9x | n/a | 105.30 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-18 (15d ago) | — | no catalyst lookup (outside the per-run budget) |
| NOKIA | finland | OMXHEX | 7.714 | +5.24 | — | — | EUR | 1.3x | n/a | 7.33 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | ADR (NYSE:NOK) | 2026-10-22 (42d ago) | — | pending catalyst lookup |
| CRNA | norway | OSL | 9.08 | +5.21 | — | — | NOK | 1.9x | n/a | 8.63 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| EMEIS | france | EURONEXT | 11.03 | -5.00 | -3.79 | -1.21 | EUR | 2.4x | n/a | 11.61 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-07-29 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| N91 | uk | LSE | 160.6 | -4.97 | -4.91 | -0.06 | GBX | 2.1x | n/a | 169.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-16 (17d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFT | poland | GPW | 6710 | -4.96 | — | — | PLN | 2.2x | n/a | 7060.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-19 (14d ago) | — | no catalyst lookup (outside the per-run budget) |
| TPRO | italy | MIL | 20.26 | +4.92 | — | — | EUR | 1.1x | n/a | 19.31 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-05 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| HO | france | EURONEXT | 258.7 | +4.91 | +6.29 | -1.38 | EUR | 3.1x | n/a | 246.60 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-07-22 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUBN | switzerland | SIX | 170.8 | +4.79 | — | — | CHF | 1.6x | n/a | 163.00 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-08-18 (107d ago) | — | no catalyst lookup (outside the per-run budget) |
| JMT | portugal | EURONEXT | 18.82 | -4.76 | -5.26 | +0.50 | EUR | 4.5x | n/a | 19.76 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-10-28 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| BRE | italy | MIL | 9.53 | +4.73 | +4.18 | +0.55 | EUR | 2.7x | n/a | 9.10 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-07-28 (128d ago) | — | no catalyst lookup (outside the per-run budget) |
| IFX | germany | XETR | 47.86 | +4.66 | — | — | EUR | 1.3x | n/a | 45.73 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | none | 2026-11-10 (23d ago) | — | pending catalyst lookup |
| ASML | netherlands | EURONEXT | 1263.8 | +4.65 | — | — | EUR | 1.3x | n/a | 1207.60 | yahoo_chart_daily | 2026-12-02 | 2026-12-03 | settled | ADR (NASDAQ:ASML) | 2026-10-14 (50d ago) | — | pending catalyst lookup |

## US gap path

- Read at 2026-12-03 12:18:21 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 185 of 185 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 112 names that opened with a real gap (open move at or beyond
  the 2% noise band), 44 have given back more than
  25% of it, 29 more than half, and 7
  reversed outright. Median give-back +11.84%, max +100.00%.
- 73 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| LAES | +44.19 | +31.73 | +22.76 | +30.73 | +28.90 | +8.92 | held | — |
| ARQQ | +43.12 | +45.85 | +36.18 | +53.00 | +55.78 | +0.00 | held | — |
| BBW | -25.30 | -23.74 | -32.44 | -35.83 | -35.79 | +0.00 | held | — |
| BLBD | -23.32 | -22.68 | -23.30 | -23.68 | -23.78 | +0.00 | held | — |
| VSXY | -20.83 | -18.76 | -21.01 | -22.67 | -23.23 | +0.00 | held | — |
| AI | -19.78 | -18.87 | -26.16 | -27.26 | -29.35 | +0.00 | held | — |
| ASST | -19.13 | -13.29 | -13.11 | -12.16 | -13.76 | +0.00 | held | — |
| MSTR | -18.66 | -12.90 | -15.34 | -12.90 | -13.15 | +0.00 | held | — |
| GLXY | -16.96 | -10.93 | -9.04 | -2.41 | -2.65 | +75.75 | faded | fading in progress |
| NTSK | +15.25 | +11.26 | +29.93 | +29.38 | +28.88 | +0.00 | held | — |
| COIN | -15.09 | -9.35 | -9.21 | -8.13 | -7.83 | +16.26 | held | — |
| CRCL | -14.45 | -8.06 | -9.66 | -8.45 | -7.88 | +2.23 | held | — |
| FWDI | -13.62 | -6.13 | -6.54 | -2.45 | -3.13 | +48.94 | held | fading in progress |
| PURR | -13.47 | -5.36 | -3.49 | -2.00 | -1.50 | +72.01 | faded | fading in progress |
| XXI | -13.04 | -10.30 | -11.56 | -12.36 | -12.93 | +0.00 | held | — |
| SBET | -13.03 | -7.72 | -7.32 | -6.10 | -5.90 | +23.58 | held | — |
| QNT | +13.00 | +9.62 | +11.48 | +24.02 | +23.28 | +0.00 | held | — |
| BTDR | -12.70 | -9.76 | -10.00 | -0.49 | -1.34 | +86.27 | faded | fading in progress |
| BMNR | -12.32 | -6.77 | -6.20 | -3.35 | -3.42 | +49.48 | held | fading in progress |
| RMBS | +12.09 | +9.73 | +9.35 | +7.44 | +7.48 | +23.12 | held | — |
| NET | +11.37 | +11.52 | +12.34 | +17.26 | +17.22 | +0.00 | held | — |
| QBTS | +11.19 | +5.89 | +8.10 | +14.39 | +13.17 | +0.00 | held | — |
| PANW | +10.85 | +10.29 | +14.98 | +17.10 | +16.92 | +0.00 | held | — |
| MARA | -10.64 | -7.82 | -9.94 | -4.46 | -4.69 | +40.03 | held | fading in progress |
| HOOD | -10.49 | -6.63 | -4.64 | -2.45 | -2.79 | +57.92 | faded | fading in progress |
| CLSK | -10.33 | -7.40 | -6.37 | +0.26 | -0.77 | +89.59 | faded | fading in progress |
| BLSH | -10.30 | -8.42 | -9.40 | -7.64 | -7.69 | +8.67 | held | — |
| LSCC | +9.91 | +13.46 | +21.19 | +16.36 | +17.70 | +0.00 | held | — |
| CRM | -8.92 | -10.36 | -10.25 | -8.10 | -7.91 | +23.65 | held | — |
| CRWD | +8.82 | +8.86 | +13.19 | +15.55 | +16.08 | +0.00 | held | — |
| ABTC | -8.77 | -8.01 | -24.28 | -15.43 | -14.84 | +0.00 | held | — |
| IONQ | +8.57 | +7.31 | +12.19 | +18.94 | +17.99 | +0.00 | held | — |
| USAS | +8.52 | +6.28 | +2.69 | +3.59 | +3.36 | +46.50 | held | fading in progress |
| ZS | +8.44 | +9.19 | +13.46 | +15.97 | +16.54 | +0.00 | held | — |
| RGTI | +8.30 | +5.12 | +8.59 | +16.31 | +15.44 | +0.00 | held | — |
| DJT | -8.23 | -7.04 | -10.34 | -7.46 | -7.36 | +0.00 | held | — |
| FIGR | -7.96 | -6.07 | -5.35 | -2.58 | -1.56 | +74.30 | faded | fading in progress |
| OKTA | +7.92 | +9.14 | +12.76 | +15.84 | +15.45 | +0.00 | held | — |
| AEO | -7.90 | -7.23 | -5.47 | -1.83 | -1.24 | +82.85 | faded | fading in progress |
| STRD | -7.86 | -6.33 | -6.47 | -6.79 | -6.85 | +0.00 | held | — |
| DGXX | -7.79 | -3.70 | -5.14 | +6.79 | +5.35 | +100.00 | reverse | fading in progress; reversed |
| CSIQ | -7.71 | -10.38 | -14.57 | -10.38 | -13.02 | +0.00 | held | — |
| FTNT | +7.54 | +7.57 | +11.36 | +15.07 | +14.45 | +0.00 | held | — |
| SGHC | +7.50 | +7.31 | +8.97 | +8.83 | +8.93 | +0.00 | held | — |
| S | +7.41 | +6.01 | +6.91 | +7.57 | +6.67 | +0.00 | held | — |
| ADTN | +7.00 | +4.28 | +8.75 | +13.23 | +13.81 | +0.00 | held | — |
| CIFR | -6.88 | -2.27 | -3.55 | +6.96 | +8.03 | +100.00 | reverse | fading in progress; reversed |
| SECZ | -6.77 | -4.23 | -5.36 | -2.61 | -2.89 | +31.68 | held | fading in progress |
| FFIV | +6.72 | +7.32 | +13.65 | +18.74 | +18.50 | +0.00 | held | — |
| WYFI | -6.67 | +0.62 | +1.95 | +17.18 | +13.13 | +0.00 | no_move | no gap at the open |
| FSLY | +6.50 | +4.07 | +7.47 | +8.26 | +8.31 | +0.00 | held | — |
| HRL | -6.43 | -10.22 | -13.59 | -14.34 | -13.03 | +0.00 | held | — |
| XRPN | -6.42 | -3.59 | -4.24 | +5.58 | +4.11 | +100.00 | reverse | fading in progress; reversed |
| CBIO | -6.34 | -10.80 | -11.44 | -4.74 | -5.29 | +51.02 | faded | fading in progress |
| FROG | +6.29 | +3.72 | +4.20 | +4.67 | +3.93 | +0.00 | held | — |
| SAIL | +6.26 | +6.26 | +10.06 | +13.80 | +14.95 | +0.00 | held | — |
| TENB | +6.21 | +2.31 | +7.84 | +12.67 | +12.17 | +0.00 | held | — |
| SATS | -6.20 | -5.29 | -2.32 | -3.16 | -3.18 | +39.89 | held | fading in progress |
| CSHR | -6.18 | -8.60 | -13.31 | -9.81 | -11.56 | +0.00 | held | — |
| BTGO | -6.18 | -4.84 | -7.53 | -2.42 | -2.42 | +50.00 | held | fading in progress |
| IBM | +6.05 | +4.88 | +6.06 | +7.33 | +7.52 | +0.00 | held | — |
| MRVI | -6.00 | +0.00 | -0.66 | +1.46 | +0.93 | — | no_move | no gap at the open |
| RPD | +5.96 | +4.65 | +8.00 | +5.30 | +6.78 | +0.00 | held | — |
| RIOT | -5.84 | -2.99 | -2.85 | +1.11 | +0.41 | +100.00 | reverse | fading in progress; reversed |
| SHAZ | -5.83 | -0.52 | -3.72 | +5.55 | +4.98 | +100.00 | no_move | no gap at the open |
| HUT | -5.83 | -1.25 | -3.81 | -0.71 | -2.81 | +0.00 | no_move | no gap at the open |
| ENLT | +5.77 | +6.22 | +6.22 | — | +6.83 | +0.00 | held | — |
| INFQ | +5.56 | +5.34 | +6.97 | +10.68 | +9.91 | +0.00 | held | — |
| HYMC | +5.36 | +5.21 | +4.12 | +5.00 | +4.41 | +15.36 | held | — |
| QUBT | +5.23 | +4.14 | +4.41 | +10.09 | +10.09 | +0.00 | held | — |
| RBRK | +5.22 | +4.44 | +10.26 | +16.07 | +16.28 | +0.00 | held | — |
| IREN | -5.16 | -1.48 | -0.62 | +4.83 | +3.94 | +100.00 | no_move | no gap at the open |
| BULL | -5.09 | -4.05 | -5.09 | -3.82 | -3.13 | +22.72 | held | — |
| ARVN | +5.02 | -0.92 | -1.45 | -0.13 | -0.33 | +64.13 | no_move | no gap at the open |
| URGN | +4.87 | +1.03 | -9.75 | -10.61 | -9.11 | +100.00 | no_move | no gap at the open |
| LYCA | -4.79 | -1.93 | -0.98 | +4.63 | +6.29 | +100.00 | no_move | no gap at the open |
| CTAS | -4.76 | -3.21 | -2.51 | -3.17 | -2.83 | +11.84 | held | — |
| NVDA | -4.32 | -2.65 | -1.71 | -0.48 | -0.48 | +81.89 | faded | fading in progress |
| UNF | -4.24 | -3.84 | -5.17 | -6.22 | -5.82 | +0.00 | held | — |
| WGS | -4.21 | -0.56 | +0.65 | +0.95 | -0.11 | +80.36 | no_move | no gap at the open |
| SNOW | +4.10 | +2.63 | -3.07 | -4.24 | -4.96 | +100.00 | reverse | fading in progress; reversed |
| NG | +3.98 | +3.22 | +3.79 | +2.46 | +2.94 | +8.70 | held | — |
| ABSI | -3.79 | -0.28 | -0.56 | +2.37 | +2.23 | +100.00 | no_move | no gap at the open |
| IBKR | -3.78 | -1.09 | +0.13 | +0.76 | +0.67 | +100.00 | no_move | no gap at the open |
| BB | +3.65 | +4.52 | +2.16 | +3.15 | +2.73 | +39.60 | held | fading in progress |
| AEM | +3.58 | +3.85 | +3.27 | +3.06 | +2.57 | +33.25 | held | fading in progress |
| CSCO | +3.56 | +4.89 | +7.68 | +9.61 | +9.54 | +0.00 | held | — |
| NEM | +3.50 | +3.81 | +4.02 | +2.91 | +2.69 | +29.40 | held | fading in progress |
| SEZL | -3.44 | -1.61 | -4.98 | -0.68 | -0.88 | +45.34 | no_move | no gap at the open |
| BAC | -3.42 | -2.70 | -1.90 | -1.77 | -1.56 | +42.22 | held | fading in progress |
| AGLT | -3.38 | +0.83 | -5.10 | +5.93 | +7.00 | +0.00 | no_move | no gap at the open |
| ELE | +3.35 | +3.17 | +2.21 | +1.75 | +1.36 | +57.10 | faded | fading in progress |
| NSIT | -3.35 | -0.14 | +1.94 | +5.57 | +6.93 | +100.00 | no_move | no gap at the open |
| FTRE | -3.33 | -0.81 | -1.10 | +0.40 | -0.31 | +61.73 | no_move | no gap at the open |
| C | -3.27 | -2.44 | -1.40 | -0.72 | -0.63 | +74.18 | faded | fading in progress |
| AXTI | -3.20 | +1.23 | +2.88 | +9.50 | +8.65 | +0.00 | no_move | no gap at the open |
| RY | -3.13 | -2.94 | -1.71 | -1.17 | -1.10 | +62.59 | faded | fading in progress |
| ON | -3.10 | +0.20 | -0.09 | +2.06 | +1.61 | +0.00 | no_move | no gap at the open |
| CAMT | -2.99 | -1.54 | -1.97 | -0.72 | -1.27 | +17.53 | no_move | no gap at the open |
| PNC | -2.99 | -2.73 | -2.62 | -2.43 | -2.08 | +23.81 | held | — |
| EMR | -2.97 | -0.24 | +1.17 | +2.25 | +2.33 | +100.00 | no_move | no gap at the open |
| NOW | -2.93 | -3.38 | -4.92 | -3.25 | -2.65 | +21.60 | held | — |
| USAR | -2.88 | +0.00 | -3.44 | -1.35 | -1.90 | — | no_move | no gap at the open |
| APP | -2.87 | -1.72 | -4.02 | -6.55 | -5.58 | +0.00 | no_move | no gap at the open |
| SHOP | -2.85 | -2.33 | -1.88 | -0.97 | -0.20 | +91.42 | faded | fading in progress |
| STX | -2.84 | -0.38 | -0.97 | +2.46 | +2.30 | +100.00 | no_move | no gap at the open |
| TSEM | -2.83 | -0.20 | -0.64 | +3.03 | +2.33 | +100.00 | no_move | no gap at the open |
| DOCU | -2.82 | -2.31 | -2.79 | -3.44 | -2.49 | +0.00 | held | — |
| SDGR | -2.81 | -1.04 | -3.47 | -4.72 | -4.93 | +0.00 | no_move | no gap at the open |
| BX | -2.80 | -2.03 | -0.76 | -0.44 | -0.26 | +87.19 | faded | fading in progress |
| CBRS | -2.79 | -0.18 | +0.27 | +6.10 | +5.66 | +100.00 | no_move | no gap at the open |
| BEAM | -2.77 | -1.01 | -1.33 | +0.07 | +0.29 | +100.00 | no_move | no gap at the open |
| DASH | -2.76 | -2.10 | -0.75 | -0.81 | -0.52 | +75.24 | faded | fading in progress |
| ICE | -2.74 | -2.11 | -1.69 | -1.83 | -1.68 | +20.38 | held | — |
| JPM | -2.73 | -2.33 | -1.55 | -1.06 | -0.97 | +58.37 | faded | fading in progress |
| KKR | -2.71 | -2.34 | -1.16 | -0.90 | -0.59 | +74.79 | faded | fading in progress |
| ADBE | -2.67 | -3.21 | -2.04 | -2.43 | -2.03 | +36.76 | held | fading in progress |
| LFTO | -2.67 | -1.15 | -3.43 | -3.36 | -3.20 | +0.00 | no_move | no gap at the open |
| RNG | -2.61 | -2.05 | -0.51 | -0.95 | -0.40 | +80.49 | faded | fading in progress |
| ORCL | -2.60 | -1.44 | -1.64 | +1.92 | +2.15 | +100.00 | no_move | no gap at the open |
| WOLF | -2.58 | +1.59 | +1.17 | +6.18 | +5.76 | +0.00 | no_move | no gap at the open |
| BLK | -2.57 | -2.08 | -1.04 | -1.11 | -1.08 | +48.08 | held | fading in progress |
| MS | -2.53 | -1.83 | -0.92 | -0.26 | -0.12 | +93.44 | no_move | no gap at the open |
| META | -2.52 | -1.51 | -2.29 | -2.23 | -1.98 | +0.00 | no_move | no gap at the open |
| NU | -2.52 | -2.16 | -3.16 | -1.64 | -2.00 | +7.41 | held | — |
| ANT | +2.50 | +4.56 | +4.78 | +7.27 | +6.12 | +0.00 | held | — |
| SCHW | -2.49 | -2.50 | -0.93 | -1.30 | -1.23 | +50.80 | faded | fading in progress |
| GS | -2.47 | -1.82 | -0.98 | -0.07 | -0.01 | +99.45 | no_move | no gap at the open |
| SKE | +2.44 | +3.75 | +3.11 | +2.64 | +2.25 | +40.00 | held | fading in progress |
| TXG | -2.40 | +0.05 | +1.32 | +0.63 | -0.97 | +100.00 | no_move | no gap at the open |
| VSH | -2.39 | +1.82 | +1.50 | +3.88 | +3.48 | +0.00 | no_move | no gap at the open |
| RACE | -2.39 | -2.02 | -0.94 | -0.82 | -0.72 | +64.36 | faded | fading in progress |
| AMZN | -2.38 | -1.65 | -1.78 | -1.24 | -0.98 | +40.61 | no_move | no gap at the open |
| AVEX | -2.38 | +0.75 | +0.75 | +6.07 | +5.48 | +0.00 | no_move | no gap at the open |
| ADI | -2.36 | +0.19 | +0.96 | +3.24 | +2.93 | +0.00 | no_move | no gap at the open |
| COF | -2.36 | -2.23 | -1.89 | -2.17 | -1.89 | +15.25 | held | — |
| MSFT | -2.36 | -1.46 | -1.58 | -1.74 | -1.42 | +2.74 | no_move | no gap at the open |
| MBX | -2.36 | +0.86 | -0.17 | +1.26 | +0.24 | +72.09 | no_move | no gap at the open |
| NTLA | -2.35 | -1.00 | -0.35 | +1.13 | +0.74 | +100.00 | no_move | no gap at the open |
| AXP | -2.34 | -2.16 | -1.75 | -2.08 | -1.91 | +11.57 | held | — |
| CRDO | -2.34 | +0.69 | +0.85 | +1.83 | +1.55 | +0.00 | no_move | no gap at the open |
| V | -2.33 | -2.11 | -1.55 | -0.79 | -0.63 | +70.14 | faded | fading in progress |
| CDNS | -2.31 | -1.46 | -0.21 | +0.91 | +0.51 | +100.00 | no_move | no gap at the open |
| UCTT | -2.31 | +1.79 | +2.36 | +5.74 | +4.95 | +0.00 | no_move | no gap at the open |
| INIO | -2.28 | +0.63 | +1.08 | +3.68 | +3.30 | +0.00 | no_move | no gap at the open |
| SPGI | -2.27 | -1.79 | -2.07 | -1.93 | -1.74 | +2.79 | no_move | no gap at the open |
| BAM | -2.26 | -1.76 | -1.59 | -0.58 | -0.09 | +94.89 | no_move | no gap at the open |
| MRVL | -2.26 | +1.49 | +5.03 | +6.49 | +5.74 | +0.00 | no_move | no gap at the open |
| INTC | -2.25 | +0.74 | +2.07 | +4.71 | +4.19 | +0.00 | no_move | no gap at the open |
| BNY | -2.24 | -1.58 | -1.28 | -1.00 | -0.91 | +42.41 | no_move | no gap at the open |
| WMB | +2.24 | +2.55 | +2.81 | +2.77 | +2.47 | +3.14 | held | — |
| KLAR | -2.24 | -0.75 | -1.49 | +0.81 | +0.81 | +100.00 | no_move | no gap at the open |
| VKTX | -2.22 | -0.69 | +0.38 | +1.67 | +1.88 | +100.00 | no_move | no gap at the open |
| PLTR | -2.20 | -0.08 | -0.14 | +0.32 | +0.10 | +100.00 | no_move | no gap at the open |
| ACMR | -2.19 | +1.20 | +1.10 | +2.97 | +2.33 | +0.00 | no_move | no gap at the open |
| PAYC | -2.18 | -2.87 | -0.76 | +0.09 | +0.58 | +100.00 | reverse | fading in progress; reversed |
| GOOG | -2.17 | -0.64 | -0.38 | -0.38 | -0.02 | +96.88 | no_move | no gap at the open |
| ALAB | -2.16 | +1.19 | +1.25 | +5.72 | +5.21 | +0.00 | no_move | no gap at the open |
| CDNA | -2.16 | -1.39 | -2.33 | -1.24 | -1.47 | +0.00 | no_move | no gap at the open |
| BKNG | -2.15 | -2.41 | -1.95 | -2.12 | -2.12 | +12.03 | held | — |
| RCUS | +2.15 | +0.05 | -2.10 | -0.05 | -0.10 | +100.00 | no_move | no gap at the open |
| MA | -2.11 | -1.73 | -1.95 | -1.39 | -1.14 | +34.10 | no_move | no gap at the open |
| PTRN | -2.11 | -1.60 | +0.13 | -1.35 | -0.55 | +65.62 | no_move | no gap at the open |
| TER | -2.07 | +1.33 | +2.37 | +7.29 | +6.79 | +0.00 | no_move | no gap at the open |
| MSCI | -2.07 | -2.16 | -1.13 | -1.50 | -1.22 | +43.52 | held | fading in progress |
| TMUS | -2.05 | -3.07 | -1.46 | -2.87 | -2.98 | +2.93 | held | — |
| SMMT | -2.04 | -1.34 | -5.09 | -0.51 | +1.16 | +100.00 | no_move | no gap at the open |
| KLAC | -2.01 | +0.73 | +2.98 | +5.81 | +5.27 | +0.00 | no_move | no gap at the open |
| GOOGL | -2.01 | -0.60 | -0.29 | -0.24 | +0.10 | +100.00 | no_move | no gap at the open |
| AMPX | -2.00 | +1.07 | -0.13 | +3.33 | +2.73 | +0.00 | no_move | no gap at the open |
| CRSR | -2.00 | +0.00 | -0.68 | -1.37 | -1.20 | — | no_move | no gap at the open |
| SPCX | -1.99 | -0.67 | -0.67 | -1.28 | -0.89 | +0.00 | no_move | no gap at the open |
| TSLA | -1.98 | -1.07 | +0.29 | +1.01 | +0.65 | +100.00 | no_move | no gap at the open |
| MRNA | -1.98 | -2.11 | -6.55 | -6.48 | -6.77 | +0.00 | held | — |
| APPF | -1.97 | -2.05 | -3.09 | -3.37 | -3.22 | +0.00 | held | — |
| SG | -1.95 | -0.63 | -2.15 | -3.41 | -3.31 | +0.00 | no_move | no gap at the open |
| AVGO | -1.94 | +0.77 | +0.13 | +0.86 | +1.05 | +0.00 | no_move | no gap at the open |
| PRGO | -1.93 | -1.06 | -1.49 | -0.06 | -0.16 | +84.91 | no_move | no gap at the open |
| BSP | -1.89 | -2.56 | -2.61 | +0.09 | +0.10 | +100.00 | reverse | fading in progress; reversed |
| MP | -1.88 | +0.29 | -1.57 | +2.09 | +1.25 | +0.00 | no_move | no gap at the open |
| QURE | -1.84 | +0.00 | -0.08 | +1.35 | +1.80 | — | no_move | no gap at the open |
| LRCX | -1.84 | +1.11 | +2.88 | +6.80 | +6.18 | +0.00 | no_move | no gap at the open |
| RSI | -1.83 | +8.40 | +17.35 | +17.81 | +17.08 | +0.00 | held | — |
| WFC | -1.81 | -2.46 | -1.77 | -1.15 | -0.87 | +64.63 | faded | fading in progress |
| USB | -1.80 | -2.74 | -3.08 | -2.75 | -2.43 | +11.31 | held | — |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 7 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 0 (rows published because a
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
- scan_to_settle: 17 rows compared with the 08:00 ET scan, median drift 1.38pp, max 4.31pp, 10 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=0 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 1 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 2 | 0 | 125d | 0 | 0 |
| denmark | 2 | 1 | 23d | 0 | 1 |
| finland | 3 | 0 | 42d | 0 | 1 |
| france | 3 | 0 | 127d | 0 | 1 |
| germany | 2 | 0 | 112d | 0 | 1 |
| italy | 2 | 0 | 128d | 0 | 0 |
| netherlands | 1 | 0 | 50d | 0 | 0 |
| norway | 4 | 1 | 29d | 0 | 2 |
| poland | 3 | 0 | 14d | 0 | 3 |
| portugal | 1 | 0 | 36d | 0 | 0 |
| sweden | 4 | 1 | 28d | 0 | 2 |
| switzerland | 1 | 0 | 107d | 0 | 0 |
| uk | 2 | 0 | 135d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 30 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- us_gap_path: 185 of 185 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-03 12:18:21 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 73 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 0
  (none - every source answered for every published row)

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-03 eu_rows=30 scan_matched=17 scan_to_settle_median_pp=1.383268450932687 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=0`
