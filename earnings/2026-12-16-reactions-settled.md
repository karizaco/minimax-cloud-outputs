# Earnings reaction scanner — 2026-12-16 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 29 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-16 12:16:42 Wed
- Run type: `settlement_pass` — the EU/UK session has closed, so the same rows as
  the 08:00 ET scan are republished with their SETTLED close and move.
- Source: TradingView public screener; Yahoo chart API as the independent
  reference-close source.
- Method: the EU/UK cash session closed at 11:30 ET (16:30 CET in winter; 10:30
  ET in summer). The 08:00 ET scan's move is carried alongside each settled move
  so the reaction can be read as a measurement, not an impression. The US session
  is OPEN at 12:15 ET, so no US CLOSE row is published here - a live intraday
  price presented as a close would be a fabricated settle. The `US gap path` section
  below publishes each morning name's measured PATH instead - never a close.
- artifact_contract: REACTION_ARTIFACT_V3
- morning_artifact: earnings/2026-12-16-reactions.md
- Status: `ok`

## TL;DR

- 29 EU/UK rows republished with their SETTLED close and move.
- 16 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.41pp and a maximum of
  4.19pp; 10 of 16 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: ABSO (+30.05%, sweden).
- US gap path: 72 of 95 US names opened with a real gap; 33 have given back more than 25% of it, 21 more than half and 12 reversed outright (median give-back +17.44%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ABSO | sweden | OMXSTO | 238 | +30.05 | +28.96 | +1.09 | SEK | 11.5x | n/a | 183.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-03 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| KTY | poland | GPW | 1081 | -12.82 | -8.63 | -4.19 | PLN | 5.7x | n/a | 1240.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-26 (51d ago) | — | no catalyst lookup (outside the per-run budget) |
| RSW | uk | LSE | 5325 | +12.11 | +14.21 | -2.10 | GBX | 4.5x | n/a | 4750.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-09-23 (84d ago) | N | FY2027 trading update: revenue growth expected above 30%, adjusted operating margin mid-20% vs 19% previously (2026-12-16) |
| FRVIA | france | EURONEXT | 7.974 | -11.26 | -9.61 | -1.65 | EUR | 3.7x | n/a | 8.99 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-31 (138d ago) | — | no catalyst lookup (outside the per-run budget) |
| BC | italy | MIL | 72 | -8.93 | -6.05 | -2.88 | EUR | 5.0x | n/a | 79.06 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-31 (138d ago) | — | no catalyst lookup (outside the per-run budget) |
| GIL | germany | XETR | 22.5 | -8.54 | -6.50 | -2.04 | EUR | 2.1x | n/a | 24.60 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BMA | norway | OSL | 25.8 | +8.40 | — | — | NOK | 2.6x | n/a | 23.80 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 27.7 | +7.99 | +7.80 | +0.19 | NOK | 1.5x | n/a | 25.65 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2024-05-30 (930d ago) | — | no catalyst lookup (outside the per-run budget) |
| MIL | poland | GPW | 19.925 | -7.33 | -4.88 | -2.45 | PLN | 3.4x | n/a | 21.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-27 (50d ago) | N | no fresh catalyst found - no company release in the window; sector weakness (Reuters: MIL crossed below its 200-day average, 2026-12-16) |
| MDV | poland | GPW | 109.95 | -7.22 | -7.76 | +0.54 | PLN | 2.3x | n/a | 118.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-27 (19d ago) | — | no catalyst lookup (outside the per-run budget) |
| TKMS | germany | XETR | 79.2 | -6.71 | -5.30 | -1.41 | EUR | 2.8x | n/a | 84.90 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | US line (OTC:TKMSF) | 2026-12-07 (9d ago) | N | Citi downgrades to Neutral/High Risk from Buy/High Risk on valuation concerns (2026-12-16) |
| HEM | sweden | OMXSTO | 45.82 | -6.57 | -7.71 | +1.14 | SEK | 1.6x | n/a | 49.04 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-22 (55d ago) | N | Preliminary November net revenue -26% y/y to SEK 90.3m (2026-12-14); Citadel Advisors disclosed a 0.52% short position (2026-12-15) |
| YSN | germany | XETR | 276.5 | -6.43 | — | — | EUR | 1.8x | n/a | 295.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-08-13 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| KER | france | EURONEXT | 152.74 | -6.24 | — | — | EUR | 3.8x | n/a | 162.90 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-28 (141d ago) | N | no fresh catalyst found - luxury weakness in a broad European selloff (Reuters, 2026-12-16: European shares at a three-week low on weak eurozone business activity data ahead of the ECB meeting) |
| PCELL | sweden | OMXSTO | 18.31 | -6.10 | — | — | SEK | 0.9x | n/a | 19.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-22 (55d ago) | — | pending catalyst lookup |
| JM | sweden | OMXSTO | 138.6 | +6.04 | — | — | SEK | 3.6x | n/a | 130.70 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-21 (56d ago) | — | pending catalyst lookup |
| NGS | norway | OSL | 29.5 | +5.81 | +6.71 | -0.90 | NOK | 1.8x | n/a | 27.88 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| AMV0 | germany | XETR | 28.5 | -5.63 | — | — | EUR | 2.7x | n/a | 30.20 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-05 (41d ago) | — | no catalyst lookup (outside the per-run budget) |
| FR | france | EURONEXT | 11 | -5.38 | — | — | EUR | 2.8x | n/a | 11.62 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-22 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| KCC | norway | OSL | 102.2 | -5.37 | -5.37 | -0.00 | NOK | 3.8x | n/a | 108.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-27 (50d ago) | — | no catalyst lookup (outside the per-run budget) |
| CHG | uk | LSE | 597 | -5.31 | — | — | GBX | 2.0x | n/a | 630.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-12-08 (8d ago) | — | no catalyst lookup (outside the per-run budget) |
| ING | poland | GPW | 426.2 | -5.29 | — | — | PLN | 3.4x | n/a | 450.00 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | ADR (NYSE:ING) | 2026-10-29 (48d ago) | — | pending catalyst lookup |
| VWS | denmark | OMXCOP | 164.45 | +5.01 | +8.11 | -3.10 | DKK | 1.3x | n/a | 156.60 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-11 (35d ago) | N | Root-cause analysis finds the Hollandse Kust West blade failure was handling damage, not a design fault; buyback announced (2026-12-16) |
| DBG | france | EURONEXT | 7.65 | -4.97 | — | — | EUR | 2.8x | n/a | 8.05 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-12-03 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| BITTI | finland | OMXHEX | 35.5 | -4.83 | — | — | EUR | 1.4x | n/a | 37.30 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2022-02-10 (1770d ago) | — | pending catalyst lookup |
| MONC | italy | MIL | 34.74 | -4.43 | — | — | EUR | 3.1x | n/a | 36.35 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-07-22 (147d ago) | — | pending catalyst lookup |
| BRBY | uk | LSE | 1018 | -4.37 | -3.57 | -0.80 | GBX | 2.3x | n/a | 1064.50 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-11-12 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| COLR | belgium | EURONEXT | 36.66 | -3.68 | -4.20 | +0.52 | EUR | 4.1x | n/a | 38.06 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-12-14 (2d ago) | — | no catalyst lookup (outside the per-run budget) |
| TEMN | switzerland | SIX | 68.25 | -3.47 | — | — | CHF | 2.0x | n/a | 70.70 | yahoo_chart_daily | 2026-12-15 | 2026-12-16 | settled | none | 2026-10-27 (50d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-16 12:19:36 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 95 of 95 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published. Both columns are measured against the SAME base -
  the prior session’s close - so the difference between them is what was already
  gone BEFORE the bell.
- Of the 72 names that opened with a real gap (open move at or beyond
  the 2% noise band), 33 have given back more than
  25% of it, 21 more than half, and 12
  reversed outright. Median give-back +17.44%, max +100.00%.
- 23 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper’s arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| ANNX | -38.59 | -38.27 | -45.10 | -38.81 | -41.70 | +0.00 | held | — |
| LAES | -24.09 | -22.10 | -22.10 | -27.39 | -28.42 | +0.00 | held | — |
| XENE | +19.32 | +26.27 | +23.58 | +23.95 | +24.52 | +6.66 | held | — |
| GYRE | +17.59 | +18.71 | +8.32 | -0.67 | -0.53 | +100.00 | reverse | fading in progress; reversed |
| ALKS | +15.45 | +14.25 | +18.00 | +23.30 | +23.26 | +0.00 | held | — |
| EXK | +14.03 | +16.12 | +12.54 | +13.66 | +13.06 | +18.98 | held | — |
| JBL | +13.85 | +20.85 | +13.90 | +13.96 | +13.53 | +35.11 | held | fading in progress |
| PRAX | -13.82 | -15.99 | -9.15 | -6.70 | -7.49 | +53.16 | faded | fading in progress |
| ALMR | -13.59 | +1.66 | +0.36 | +2.27 | +2.00 | +0.00 | no_move | no gap at the open |
| AG | -10.88 | -10.20 | -14.23 | -13.04 | -13.21 | +0.00 | held | — |
| GRAL | +7.73 | +7.75 | +7.99 | +12.30 | +12.79 | +0.00 | held | — |
| LPTH | +5.90 | +8.51 | +4.34 | +3.04 | +2.08 | +75.56 | faded | fading in progress |
| MXL | +5.64 | +7.96 | +6.50 | +7.75 | +6.52 | +18.09 | held | — |
| FLEX | +5.57 | +9.39 | +7.44 | +6.01 | +6.30 | +32.91 | held | fading in progress |
| CBRS | +5.52 | +8.47 | +11.87 | +11.32 | +11.38 | +0.00 | held | — |
| AMD | +5.45 | +6.95 | +4.01 | +5.39 | +5.11 | +26.47 | held | fading in progress |
| AEHR | +5.38 | +7.98 | +7.91 | +7.89 | +6.64 | +16.79 | held | — |
| ABSI | +5.34 | +4.16 | -6.05 | +10.87 | +12.84 | +0.00 | held | — |
| CRDO | +5.33 | +6.60 | +6.48 | +6.13 | +5.63 | +14.70 | held | — |
| TSEM | +5.24 | +7.40 | +7.49 | +8.26 | +7.44 | +0.00 | held | — |
| PENG | +5.24 | +6.34 | +5.28 | +3.82 | +3.43 | +45.90 | held | fading in progress |
| CLS | +5.20 | +7.92 | +7.66 | +8.13 | +7.84 | +1.01 | held | — |
| WYFI | +5.14 | +4.32 | +6.02 | +0.66 | +0.66 | +84.72 | faded | fading in progress |
| NUAI | +5.06 | +4.75 | +1.48 | -6.54 | -7.22 | +100.00 | reverse | fading in progress; reversed |
| CRWV | +4.90 | +5.94 | +5.60 | +7.23 | +7.19 | +0.00 | held | — |
| FRNM | -4.67 | +0.00 | +0.38 | +0.48 | +1.14 | — | no_move | no gap at the open |
| NGVT | +4.45 | +6.19 | +4.05 | +2.92 | +2.73 | +55.90 | faded | fading in progress |
| KLAC | +4.45 | +6.44 | +5.95 | +4.57 | +4.54 | +29.50 | held | fading in progress |
| MRVL | +4.38 | +5.67 | +3.61 | +3.86 | +3.47 | +38.80 | held | fading in progress |
| MU | +4.38 | +7.00 | +5.87 | +5.17 | +5.31 | +24.14 | held | — |
| STX | +4.28 | +8.58 | +7.90 | +6.82 | +7.41 | +13.64 | held | — |
| WDC | +4.27 | +5.70 | +8.39 | +6.53 | +6.82 | +0.00 | held | — |
| WOLF | +4.22 | +8.33 | +1.47 | +0.69 | -0.34 | +100.00 | reverse | fading in progress; reversed |
| SANM | +4.20 | +7.41 | +5.79 | +4.41 | +3.95 | +46.69 | held | fading in progress |
| AAOI | +4.19 | +6.46 | +1.13 | +0.14 | -0.06 | +100.00 | reverse | fading in progress; reversed |
| LRCX | +4.10 | +5.65 | +7.15 | +6.28 | +6.33 | +0.00 | held | — |
| LIFE | +3.99 | -2.52 | -4.91 | -2.42 | -2.84 | +0.00 | held | — |
| AMAT | +3.96 | +5.47 | +5.13 | +3.88 | +3.91 | +28.52 | held | fading in progress |
| FN | +3.95 | +5.60 | +3.65 | +4.68 | +4.19 | +25.18 | held | fading in progress |
| IRDM | +3.93 | +2.72 | -0.18 | -0.61 | -1.19 | +100.00 | reverse | fading in progress; reversed |
| INTC | +3.88 | +5.90 | +3.16 | +1.49 | +1.68 | +71.53 | faded | fading in progress |
| ANT | +3.88 | +2.75 | +2.63 | -0.46 | -0.46 | +100.00 | reverse | fading in progress; reversed |
| SNDK | +3.79 | +5.68 | +8.21 | +7.83 | +7.64 | +0.00 | held | — |
| DELL | +3.66 | +4.53 | +4.54 | +6.30 | +5.83 | +0.00 | held | — |
| GLW | +3.58 | +3.85 | +3.12 | +3.53 | +3.41 | +11.43 | held | — |
| RELY | +3.46 | +1.18 | -0.17 | +2.15 | +2.45 | +0.00 | no_move | no gap at the open |
| ANET | +3.42 | +4.13 | +2.64 | +4.95 | +5.12 | +0.00 | held | — |
| AMBA | +3.34 | +4.61 | +1.86 | +1.70 | +0.78 | +83.08 | faded | fading in progress |
| RRC | +3.12 | +0.48 | +0.54 | -0.35 | -0.53 | +100.00 | no_move | no gap at the open |
| CAT | +2.95 | +3.49 | +2.96 | +2.01 | +1.78 | +49.00 | held | fading in progress |
| QNT | +2.94 | +2.06 | -4.11 | -4.25 | -4.35 | +100.00 | reverse | fading in progress; reversed |
| GEV | +2.93 | +4.37 | +5.92 | +7.13 | +7.25 | +0.00 | held | — |
| WULF | +2.93 | +4.34 | +2.66 | +0.11 | +0.27 | +93.78 | faded | fading in progress |
| GO | -2.91 | -0.62 | -1.24 | -0.84 | -0.44 | +29.03 | no_move | no gap at the open |
| RDWR | +2.80 | +2.50 | +0.58 | +2.71 | +2.48 | +0.80 | held | — |
| QCOM | +2.79 | +3.23 | +3.75 | +5.26 | +5.40 | +0.00 | held | — |
| TXN | +2.74 | +3.36 | +3.68 | +4.46 | +4.61 | +0.00 | held | — |
| INFQ | +2.64 | +2.86 | -1.81 | -2.20 | -3.41 | +100.00 | reverse | fading in progress; reversed |
| APH | +2.64 | +2.54 | +1.40 | +2.50 | +2.44 | +3.94 | held | — |
| ADI | +2.59 | +4.71 | +3.36 | +3.76 | +4.01 | +14.86 | held | — |
| BLSH | -2.58 | -0.81 | +1.76 | +1.58 | +2.13 | +100.00 | no_move | no gap at the open |
| FTNT | +2.56 | +2.20 | +1.16 | +0.82 | -0.25 | +100.00 | reverse | fading in progress; reversed |
| HAFN | +2.52 | +1.61 | +1.49 | +3.15 | +3.56 | +0.00 | no_move | no gap at the open |
| AVGO | +2.50 | +3.87 | +2.34 | +2.24 | +2.06 | +46.77 | held | fading in progress |
| ETN | +2.36 | +1.94 | +0.45 | +1.46 | +1.48 | +23.71 | no_move | no gap at the open |
| PANW | +2.36 | +2.36 | +2.38 | +2.95 | +2.12 | +10.17 | held | — |
| FFIV | +2.27 | +2.12 | +3.13 | +6.63 | +5.75 | +0.00 | held | — |
| VIA | -2.24 | -0.13 | -3.72 | -1.91 | -2.06 | +0.00 | no_move | no gap at the open |
| GOOGM | +2.22 | +0.76 | -0.47 | +0.20 | +0.02 | +97.37 | no_move | no gap at the open |
| FRVO | +2.21 | +9.56 | +15.41 | +22.30 | +20.07 | +0.00 | held | — |
| PWR | +2.18 | +2.09 | +2.04 | +1.69 | +1.42 | +32.06 | held | fading in progress |
| BB | +2.18 | +1.79 | +0.09 | +1.03 | +0.63 | +64.80 | no_move | no gap at the open |
| RBRK | +2.12 | +2.08 | +1.57 | +5.58 | +4.99 | +0.00 | held | — |
| APP | +2.11 | +4.73 | +2.72 | +1.40 | +1.32 | +72.09 | faded | fading in progress |
| S | +2.10 | +1.51 | -1.10 | +0.27 | -0.50 | +100.00 | no_move | no gap at the open |
| FSLY | +2.07 | +2.39 | +3.83 | +3.46 | +2.18 | +8.79 | held | — |
| NTSK | +2.06 | +2.82 | +3.54 | +5.87 | +4.32 | +0.00 | held | — |
| NAT | +2.03 | +1.69 | +1.69 | +4.57 | +4.83 | +0.00 | no_move | no gap at the open |
| TWST | +2.03 | +2.03 | +8.69 | +11.07 | +9.73 | +0.00 | held | — |
| AEM | -2.00 | -1.71 | -2.34 | -1.25 | -1.08 | +36.84 | no_move | no gap at the open |
| EFOR | +1.95 | -1.49 | -4.27 | — | -0.99 | +33.56 | no_move | no gap at the open |
| CVI | +1.94 | +2.11 | +0.30 | -2.31 | -3.20 | +100.00 | reverse | fading in progress; reversed |
| FLNG | +1.93 | +1.05 | +2.48 | +4.36 | +4.86 | +0.00 | no_move | no gap at the open |
| LMND | +1.93 | +1.61 | +0.89 | +5.26 | +4.84 | +0.00 | no_move | no gap at the open |
| TRLV | -1.88 | -0.09 | -2.24 | -2.61 | -2.52 | +0.00 | no_move | no gap at the open |
| NEXA | +1.86 | +2.30 | +1.86 | +2.25 | +2.85 | +0.00 | held | — |
| DIS | -1.84 | -2.36 | -3.06 | -2.67 | -2.83 | +0.00 | held | — |
| IBKR | +1.84 | +1.14 | +1.26 | +1.29 | +1.32 | +0.00 | no_move | no gap at the open |
| IOVA | +1.82 | +0.17 | +0.91 | -1.48 | -1.98 | +100.00 | no_move | no gap at the open |
| CDLR | +1.80 | +0.80 | — | +1.10 | +1.60 | +0.00 | no_move | no gap at the open |
| NVDA | +1.74 | +1.94 | +1.74 | +0.26 | +0.69 | +64.43 | no_move | no gap at the open |
| UUUU | +1.73 | +2.12 | +0.26 | -2.50 | -2.70 | +100.00 | reverse | fading in progress; reversed |
| KMTS | +1.73 | -0.37 | -0.62 | -5.99 | -5.52 | +0.00 | no_move | no gap at the open |
| NEM | -1.72 | -2.18 | -1.74 | -1.03 | -0.82 | +62.39 | faded | fading in progress |
| UNH | -1.71 | -3.20 | +0.72 | +0.10 | +0.70 | +100.00 | reverse | fading in progress; reversed |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 5 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 2 (rows published because a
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
- scan_to_settle: 16 rows compared with the 08:00 ET scan, median drift 1.41pp, max 4.19pp, 10 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=29 mismatch=1 unverified=3 stale_reference=1
- rows_dropped_stale_ref: 1 | rows_dropped_unresolved_ref: 3
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US CLOSE row (the US gap path below carries no earnings date at all), so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 1 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| belgium | 1 | 0 | 2d | 1 | 1 |
| denmark | 1 | 0 | 35d | 0 | 0 |
| finland | 1 | 0 | 1770d | 0 | 0 |
| france | 4 | 0 | 141d | 0 | 1 |
| germany | 4 | 1 | 41d | 0 | 1 |
| italy | 2 | 0 | 147d | 0 | 0 |
| norway | 4 | 2 | 930d | 0 | 0 |
| poland | 4 | 0 | 50d | 0 | 1 |
| sweden | 4 | 0 | 55d | 0 | 0 |
| switzerland | 1 | 0 | 50d | 0 | 0 |
| uk | 3 | 0 | 34d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 33 | yahoo_429: 0 | yahoo_errors: 3 | yahoo_breaker: closed
- us_gap_path: 95 of 95 US names measured from Yahoo 5-minute bars, read 2026-12-16 12:19:36 ET (0 failed); the 16:00 bell is NOT read - the path is a mid-session snapshot, not a close
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — MDV-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (MDV-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-16 eu_rows=29 scan_matched=16 scan_to_settle_median_pp=1.4137809187279187 catalyst_lookups=17 rows_dropped_stale_ref=1 degraded_sources=1`
