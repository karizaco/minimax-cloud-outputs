# Earnings reaction scanner — 2026-12-22 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-22 12:16:40 Tue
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
- morning_artifact: earnings/2026-12-22-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 20 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.74pp and a maximum of
  8.32pp; 8 of 20 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: BKW (-11.14%, switzerland).
- US gap path: 123 US names from the 08:00 ET scan carry their pre-market gap, their open and the share of the opening move still standing at the current mark; 16 are fading in progress. The US session is open, so this is a mid-session path, not a close.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BKW | switzerland | SIX | 114.9 | -11.14 | -10.52 | -0.62 | CHF | 7.5x | n/a | 129.30 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | US line (OTC:BKWAF) | 2026-08-19 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| PCELL | sweden | OMXSTO | 21.16 | +10.55 | +11.08 | -0.53 | SEK | 1.9x | n/a | 19.14 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-10-22 (61d ago) | N | signs a definitive collaboration agreement with Bosch for large-scale stationary power generation, with an order worth SEK 56.5m (2026-12-22) |
| BOOZT_DKK | denmark | OMXCOP | 124.7 | +9.00 | +8.39 | +0.61 | DKK | 5.1x | n/a | 114.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-03 (49d ago) | N | DNB Carnegie upgrades Boozt to Buy from Hold and lifts its target price to SEK 210 from SEK 170 (2026-12-22) |
| SOI | france | EURONEXT | 105.4 | -8.43 | -7.69 | -0.74 | EUR | 2.2x | n/a | 115.10 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-18 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| YUBICO | sweden | OMXSTO | 296.4 | +7.94 | +5.46 | +2.48 | SEK | 2.1x | n/a | 274.60 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | US line (OTC:YUBCF) | 2026-11-05 (47d ago) | N | beta distribution of next-generation YubiKeys with post-quantum cryptography for enterprise security teams, announced at the YubiNation event (2026-12-22) |
| GENO | norway | OSL | 14.56 | +7.85 | +7.11 | +0.74 | NOK | 5.9x | n/a | 13.50 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-12 (40d ago) | N | opens a Singapore sales office to grow Asia-Pacific sales, and announces two new Executive Vice Presidents (2026-12-22) |
| RKT | uk | LSE | 5042 | -7.72 | -7.65 | -0.07 | GBX | 6.9x | n/a | 5464.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-29 (146d ago) | — | no catalyst lookup (outside the per-run budget) |
| CYNCA | sweden | OMXSTO | 39.15 | +7.70 | +5.64 | +2.06 | SEK | 3.3x | n/a | 36.35 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-10-22 (61d ago) | N | no fresh catalyst found - last release was the Isodrän acquisition, and the Vestum-to-Cynca rename with updated financial targets; nothing since 2026-12-03 |
| HUNT | norway | OSL | 29.4 | +7.30 | +3.28 | +4.02 | NOK | 1.6x | n/a | 27.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2024-05-30 (936d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 100.4 | -6.86 | -5.57 | -1.29 | EUR | 1.9x | n/a | 107.80 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-05 (47d ago) | N | no fresh catalyst found - no AT&S release since 2026-11-12; the -5.6% move sits in the European semiconductor selloff after the House passed the MATCH Act export-control package (2026-12-21) |
| CENER | belgium | EURONEXT | 21.54 | +6.74 | +6.84 | -0.10 | EUR | 3.0x | n/a | 20.18 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-08-04 (140d ago) | — | no catalyst lookup (outside the per-run budget) |
| IDEX | norway | OSL | 12.8 | -6.57 | -5.47 | -1.10 | NOK | 1.2x | n/a | 13.70 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2025-02-27 (663d ago) | — | no catalyst lookup (outside the per-run budget) |
| VER | sweden | OMXSTO | 8.18 | +6.23 | — | — | SEK | 2.2x | n/a | 7.70 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-23 (29d ago) | — | pending catalyst lookup |
| AAL | uk | LSE | 3077 | -6.05 | — | — | GBX | 3.1x | n/a | 3275.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-30 (145d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAS | poland | GPW | 12 | -5.14 | -7.51 | +2.37 | PLN | 0.8x | n/a | 12.65 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| KTN | austria | VIE | 19.38 | +4.64 | — | — | EUR | 2.4x | n/a | 18.52 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-05 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| FQT | austria | VIE | 79.1 | +4.49 | — | — | EUR | 2.5x | n/a | 75.70 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-08-11 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| AIXA | germany | XETR | 30.14 | -4.38 | -4.57 | +0.19 | EUR | 1.8x | n/a | 31.52 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-10-29 (54d ago) | — | no catalyst lookup (outside the per-run budget) |
| CE | italy | MIL | 21.16 | +4.13 | +3.74 | +0.39 | EUR | 3.0x | n/a | 20.32 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-05 (47d ago) | N | binding agreement with Mediocredito Centrale to acquire about 97% of BdM Banca, valuing 100% of the bank at EUR 450m, completion expected in H1 2027 (2026-12-22) |
| AG1 | germany | XETR | 15.58 | +3.94 | — | — | EUR | 1.8x | n/a | 14.99 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-04 (48d ago) | — | pending catalyst lookup |
| ERA | france | EURONEXT | 17.2 | +3.93 | — | — | EUR | 1.8x | n/a | 16.55 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-29 (146d ago) | — | pending catalyst lookup |
| IQMX | finland | OMXHEX | 12.99 | +3.92 | -4.40 | +8.32 | EUR | 0.6x | n/a | 12.50 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-05 (47d ago) | — | no catalyst lookup (outside the per-run budget) |
| BESI | netherlands | EURONEXT | 137 | -3.76 | -3.55 | -0.21 | EUR | 1.8x | n/a | 142.35 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-10-21 (62d ago) | — | no catalyst lookup (outside the per-run budget) |
| PNOR | norway | OSL | 11.7 | +3.72 | — | — | NOK | 2.2x | n/a | 11.28 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-20 (32d ago) | — | pending catalyst lookup |
| SIGN | switzerland | SIX | 16.1 | +3.60 | +3.93 | -0.33 | CHF | 3.9x | n/a | 15.54 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-28 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| COTN | switzerland | SIX | 269.6 | -3.58 | — | — | CHF | 1.7x | n/a | 279.60 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-31 (144d ago) | — | no catalyst lookup (outside the per-run budget) |
| BRE | italy | MIL | 10.18 | +3.56 | — | — | EUR | 2.4x | n/a | 9.83 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-07-28 (147d ago) | — | no catalyst lookup (outside the per-run budget) |
| SSIC | uk | LSE | 68.6 | -3.38 | — | — | GBX | 1.8x | n/a | 71.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CMP | poland | GPW | 121 | +3.07 | +4.60 | -1.53 | PLN | 1.4x | n/a | 117.40 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | 2026-11-20 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| CGEO | uk | LSE | 4875 | -2.89 | -2.79 | -0.10 | GBX | 1.7x | n/a | 5020.00 | yahoo_chart_daily | 2026-12-21 | 2026-12-22 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- 123 US names the 08:00 ET scan covered, in the scan's own order - the give-back is a DESCRIPTOR, so no name is dropped or re-ranked for it.
- The bell has NOT printed: the US cash session is open, so the last point is a mid-session mark, not the settled outcome. The path is recomputed from the same 5-minute series at the 16:00 close (last bar at or before 16:00).
- Verdict over the path: 88 held, 2 faded, 1 reversed, 32 no move (the verdict asks "did half survive?"; the give-back below is the trajectory).
- 16 of 123 names have given back more than a quarter of the opening move - **fading in progress**. Give-back is measured against the 09:30 open; a name whose opening move was inside the 2% noise band reads `no_move` and its ratio is arithmetically large on a small base.
- Source: Yahoo chart API 5-minute bars (path marks and the prior close), TradingView public screener (the last pre-market print). Verdict and give-back are the shared helper's own functions.

| Ticker | Pre-mkt % | Open 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Flag |
|---|---|---|---|---|---|---|---|---|
| PEPG | +19.41 | +19.86 | +11.64 | +11.99 | +12.56 | 36.8 | held | fading in progress |
| UAMY | +9.17 | +7.80 | +11.47 | +17.43 | +18.58 | 0.0 | held |  |
| CGEM | -17.61 | -18.74 | -14.50 | -18.28 | -18.17 | 3.0 | held |  |
| AXTI | -7.79 | -8.08 | -15.26 | -15.37 | -15.56 | 0.0 | held |  |
| AGLT | -4.58 | -4.58 | -2.85 | -0.06 | -0.53 | 88.4 | faded | fading in progress |
| AEHR | -7.63 | -7.93 | -9.70 | -10.03 | -10.50 | 0.0 | held |  |
| COHR | -9.91 | -9.90 | -11.19 | -14.06 | -14.76 | 0.0 | held |  |
| ICHR | -6.23 | -7.63 | -8.03 | -7.15 | -7.77 | 0.0 | held |  |
| MXL | -8.69 | -9.16 | -10.67 | -10.56 | -10.43 | 0.0 | held |  |
| ALAB | -6.99 | -6.88 | -9.20 | -8.20 | -8.60 | 0.0 | held |  |
| NVMI | -7.17 | -7.26 | -7.30 | -7.27 | -7.54 | 0.0 | held |  |
| BTGO | +7.76 | +7.76 | -0.30 | -2.01 | -1.66 | 100.0 | reverse | reversed, fading in progress |
| CRDO | -6.57 | -6.56 | -7.43 | -8.46 | -8.83 | 0.0 | held |  |
| CAMT | -7.68 | -8.15 | -7.97 | -7.96 | -7.83 | 3.9 | held |  |
| AAOI | -6.74 | -6.57 | -8.55 | -10.20 | -10.64 | 0.0 | held |  |
| LRCX | -6.80 | -6.78 | -7.09 | -7.42 | -8.00 | 0.0 | held |  |
| LITE | -6.46 | -6.50 | -8.19 | -10.01 | -10.54 | 0.0 | held |  |
| FORM | -7.07 | -6.70 | -7.79 | -8.31 | -8.49 | 0.0 | held |  |
| PENG | -5.36 | -6.07 | -7.20 | -7.39 | -7.52 | 0.0 | held |  |
| UCTT | -7.48 | -6.79 | -8.22 | -6.59 | -6.92 | 0.0 | held |  |
| MRVL | -5.82 | -5.94 | -7.88 | -9.26 | -9.72 | 0.0 | held |  |
| AMAT | -6.46 | -6.32 | -6.88 | -7.15 | -7.42 | 0.0 | held |  |
| ACMR | -6.55 | -6.50 | -7.97 | -8.44 | -8.90 | 0.0 | held |  |
| AMRZ | +5.12 | +4.83 | +4.25 | +3.75 | +3.69 | 23.6 | held |  |
| NVTS | -5.37 | -5.63 | -6.84 | -9.72 | -9.21 | 0.0 | held |  |
| VRT | -5.27 | -5.35 | -5.70 | -7.56 | -7.66 | 0.0 | held |  |
| CBRS | -4.99 | -5.31 | -8.19 | -9.60 | -10.48 | 0.0 | held |  |
| OUST | -5.46 | -5.61 | -5.76 | -4.49 | -5.07 | 9.6 | held |  |
| WOLF | -5.17 | -5.82 | -3.24 | -7.30 | -6.89 | 0.0 | held |  |
| KLAC | -5.28 | -5.86 | -6.74 | -6.81 | -7.49 | 0.0 | held |  |
| SNDK | -7.24 | -7.50 | -6.23 | -6.58 | -6.86 | 8.5 | held |  |
| AMD | -5.09 | -5.08 | -7.23 | -6.77 | -7.16 | 0.0 | held |  |
| BE | -4.43 | -4.41 | -3.50 | -4.24 | -4.93 | 0.0 | held |  |
| FPS | -4.11 | -4.62 | -4.19 | -8.26 | -8.10 | 0.0 | held |  |
| VVVV | +5.59 | -0.22 | — | -3.07 | -2.85 | 0.0 | no_move |  |
| GLW | -5.19 | -5.35 | -4.43 | -4.53 | -4.75 | 11.2 | held |  |
| AMKR | -5.95 | -5.95 | -7.03 | -7.93 | -7.93 | 0.0 | held |  |
| WDC | -3.77 | -4.17 | -4.85 | -5.30 | -5.72 | 0.0 | held |  |
| SHAZ | -3.28 | -3.72 | -5.92 | -8.88 | -8.96 | 0.0 | held |  |
| CLS | -4.68 | -4.73 | -6.36 | -7.79 | -8.46 | 0.0 | held |  |
| DELL | -3.14 | -3.64 | -4.69 | -3.71 | -3.90 | 0.0 | held |  |
| HWM | -1.83 | -0.77 | -0.65 | -1.40 | -1.24 | 0.0 | no_move |  |
| LSCC | -4.78 | -4.45 | -2.97 | -3.74 | -3.15 | 29.2 | held | fading in progress |
| MP | +7.34 | +6.82 | +11.67 | +10.16 | +11.50 | 0.0 | held |  |
| FN | -5.20 | -6.23 | -7.06 | -8.24 | -8.47 | 0.0 | held |  |
| STX | -5.18 | -5.36 | -5.82 | -4.73 | -4.90 | 8.6 | held |  |
| XNDU | -3.94 | -5.32 | -5.04 | -7.98 | -8.54 | 0.0 | held |  |
| SMCI | -3.74 | -3.74 | -3.33 | -2.65 | -3.35 | 10.4 | held |  |
| NVDA | -4.64 | -4.95 | -3.59 | -4.31 | -4.69 | 5.3 | held |  |
| VICR | -3.95 | -5.43 | -6.19 | -6.70 | -6.61 | 0.0 | held |  |
| EROC | -3.82 | -4.81 | -2.96 | -4.81 | -4.93 | 0.0 | held |  |
| AGX | -3.25 | -1.90 | -3.27 | -3.92 | -3.68 | 0.0 | no_move |  |
| GILD | +2.86 | +3.18 | +3.99 | +4.18 | +3.96 | 0.0 | held |  |
| MU | -5.19 | -5.81 | -4.26 | -3.75 | -3.84 | 33.9 | held | fading in progress |
| GLXY | -3.36 | -2.98 | -5.67 | -9.61 | -10.57 | 0.0 | held |  |
| GEV | -3.88 | -3.78 | -3.74 | -3.73 | -3.73 | 1.3 | held |  |
| APLD | -4.04 | -3.69 | -4.66 | -8.00 | -8.08 | 0.0 | held |  |
| IREN | -3.63 | -3.78 | -6.74 | -9.96 | -10.04 | 0.0 | held |  |
| LUNR | -2.32 | -2.72 | -5.58 | -8.18 | -8.35 | 0.0 | held |  |
| NBIS | -3.48 | -3.76 | -4.63 | -6.59 | -6.91 | 0.0 | held |  |
| ONDS | -2.14 | -2.62 | -4.37 | -7.38 | -7.03 | 0.0 | held |  |
| TXN | -2.96 | -3.06 | -4.45 | -3.79 | -4.05 | 0.0 | held |  |
| FLY | -2.44 | -2.85 | -4.83 | -6.46 | -6.46 | 0.0 | held |  |
| RGTI | -3.21 | -3.75 | -6.06 | -9.59 | -9.63 | 0.0 | held |  |
| AVGO | -3.63 | -3.80 | -4.37 | -3.93 | -3.93 | 0.0 | held |  |
| ADI | -3.45 | -3.60 | -4.53 | -3.66 | -3.92 | 0.0 | held |  |
| INTC | -3.46 | -3.20 | -5.52 | -5.69 | -5.79 | 0.0 | held |  |
| XE | -2.79 | -2.69 | -3.81 | -5.44 | -5.68 | 0.0 | held |  |
| WULF | -3.47 | -3.47 | -3.66 | -5.30 | -5.59 | 0.0 | held |  |
| ETN | -2.98 | -3.00 | -2.21 | -2.86 | -3.09 | 0.0 | held |  |
| DOCN | -3.15 | -4.89 | -4.21 | -3.60 | -3.69 | 24.5 | held |  |
| CIFR | -2.72 | -3.28 | -5.37 | -10.75 | -10.88 | 0.0 | held |  |
| ANET | -2.46 | -3.33 | -3.10 | -2.80 | -2.99 | 10.2 | held |  |
| APH | -2.61 | -2.94 | -2.56 | -3.28 | -3.36 | 0.0 | held |  |
| TD | -3.60 | +0.17 | -0.19 | -0.04 | -0.23 | 100.0 | no_move | fading in progress |
| SLVM | +5.77 | +2.86 | +3.63 | +5.23 | +4.39 | 0.0 | held |  |
| CORZ | -2.56 | -2.83 | -3.27 | -4.68 | -4.99 | 0.0 | held |  |
| PL | -2.83 | -3.18 | -3.89 | -6.06 | -6.08 | 0.0 | held |  |
| MDA | -1.88 | -1.88 | -3.27 | -5.25 | -5.15 | 0.0 | no_move |  |
| CAT | -3.08 | -2.31 | -2.15 | -2.00 | -2.10 | 9.1 | held |  |
| QCOM | -2.20 | -2.39 | -4.03 | -3.27 | -3.36 | 0.0 | held |  |
| CECO | -2.99 | -1.72 | -5.60 | -3.42 | -3.47 | 0.0 | no_move |  |
| IAM | +1.66 | -0.25 | -9.08 | -13.24 | -13.96 | 0.0 | no_move |  |
| ANT | -3.36 | -2.78 | -4.41 | -7.25 | -7.54 | 0.0 | held |  |
| HUT | -3.01 | -3.42 | -3.79 | -7.12 | -7.34 | 0.0 | held |  |
| TEM | -1.57 | -2.13 | -1.54 | -4.24 | -4.41 | 0.0 | held |  |
| RIOT | -2.28 | -2.56 | -3.59 | -3.96 | -3.62 | 0.0 | held |  |
| HUN | +0.06 | -0.37 | -1.28 | -2.07 | -2.25 | 0.0 | no_move |  |
| TWST | -2.31 | -2.60 | -5.03 | -8.16 | -8.81 | 0.0 | held |  |
| PWR | -1.81 | -2.68 | -0.83 | -1.67 | -1.71 | 36.2 | held | fading in progress |
| ASTS | -0.97 | -0.88 | -7.13 | -7.37 | -7.66 | 0.0 | no_move |  |
| MYRG | -3.18 | -0.89 | -1.60 | -1.44 | -1.77 | 0.0 | no_move |  |
| CLSK | -2.35 | -3.13 | -5.09 | -8.31 | -8.71 | 0.0 | held |  |
| BB | -2.54 | -2.17 | -2.31 | -1.61 | -1.90 | 12.4 | held |  |
| VOYG | +2.66 | -0.67 | -4.51 | -6.41 | -6.03 | 0.0 | no_move |  |
| RDDT | -1.71 | -1.71 | -0.13 | -0.89 | -1.04 | 39.2 | no_move | fading in progress |
| VST | -1.27 | -1.09 | -1.45 | -0.95 | -1.09 | 0.0 | no_move |  |
| ORCL | -2.66 | -2.67 | -2.77 | -3.39 | -3.66 | 0.0 | held |  |
| TLN | -2.16 | -0.93 | -1.10 | -0.23 | -0.63 | 32.3 | no_move | fading in progress |
| PLTR | -1.49 | -1.32 | -1.21 | -1.10 | -1.27 | 3.8 | no_move |  |
| WGS | -3.01 | -3.31 | -3.35 | -3.41 | -3.86 | 0.0 | held |  |
| TECK | -2.91 | -2.77 | -3.98 | -6.05 | -5.73 | 0.0 | held |  |
| NOVT | -3.33 | -1.45 | -2.73 | -3.03 | -3.49 | 0.0 | no_move |  |
| AEM | -1.50 | -1.00 | +0.19 | -0.51 | -0.65 | 35.0 | no_move | fading in progress |
| NG | -1.89 | -1.89 | -3.40 | -6.52 | -6.52 | 0.0 | no_move |  |
| SCCO | -2.95 | -2.09 | -0.76 | -0.80 | -0.88 | 57.9 | faded | fading in progress |
| CAR | -2.06 | -0.35 | -2.42 | -6.78 | -6.04 | 0.0 | no_move |  |
| SNPS | -2.67 | -1.85 | -5.94 | -10.72 | -9.91 | 0.0 | no_move |  |
| CDNS | -2.30 | -2.30 | -6.50 | -12.38 | -12.29 | 0.0 | held |  |
| NET | -2.33 | -2.33 | -2.67 | -2.43 | -2.56 | 0.0 | held |  |
| LLY | +1.50 | +1.40 | +0.04 | +0.75 | +0.59 | 57.9 | no_move | fading in progress |
| MAIR | -1.93 | -1.76 | -1.14 | -0.66 | -0.50 | 71.6 | no_move | fading in progress |
| KTOS | -1.93 | -1.58 | -2.29 | -2.93 | -2.50 | 0.0 | no_move |  |
| CEG | -0.50 | -0.87 | -0.29 | -0.28 | -0.38 | 56.3 | no_move | fading in progress |
| MRK | +1.48 | +1.03 | +1.48 | +0.82 | +0.49 | 52.4 | no_move | fading in progress |
| SSMR | -1.75 | -2.25 | -3.13 | -2.81 | -2.65 | 0.0 | held |  |
| SPXC | -2.87 | -1.24 | +0.10 | -1.38 | -1.55 | 0.0 | no_move |  |
| NOG | +3.23 | +1.74 | +2.94 | +1.47 | +1.09 | 37.4 | no_move | fading in progress |
| U | -1.68 | -1.83 | -2.30 | -3.18 | -3.82 | 0.0 | no_move |  |
| OCUL | -0.17 | -0.87 | -1.39 | -3.81 | -4.07 | 0.0 | no_move |  |
| RIVN | -1.15 | -1.37 | -2.02 | -2.53 | -2.71 | 0.0 | no_move |  |
| SBGI | +1.72 | +1.33 | +2.06 | +2.61 | +2.95 | 0.0 | no_move |  |
| ECG | -2.53 | -1.67 | -2.83 | -2.83 | -2.76 | 0.0 | no_move |  |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 4 (rows that
  carried one company quoted on several venues of the same market; the market's
  PRIMARY venue is kept - its print is the official close and the only one whose
  implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 3 (rows published because a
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
- scan_to_settle: 20 rows compared with the 08:00 ET scan, median drift 0.74pp, max 8.32pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=1 unverified=2 stale_reference=1
- rows_dropped_stale_ref: 1 | rows_dropped_unresolved_ref: 2
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 3 | 0 | 47d | 0 | 0 |
| belgium | 1 | 0 | 140d | 0 | 0 |
| denmark | 1 | 0 | 49d | 0 | 0 |
| finland | 1 | 0 | 47d | 0 | 0 |
| france | 2 | 0 | 146d | 0 | 0 |
| germany | 2 | 0 | 54d | 0 | 0 |
| italy | 2 | 0 | 147d | 0 | 0 |
| netherlands | 1 | 0 | 62d | 0 | 0 |
| norway | 4 | 0 | 663d | 0 | 0 |
| poland | 2 | 1 | 32d | 0 | 0 |
| sweden | 4 | 0 | 61d | 0 | 1 |
| switzerland | 3 | 0 | 144d | 0 | 0 |
| uk | 4 | 2 | 146d | 0 | 0 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 33 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 3
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.reference_close_unresolved — SERN.L: the reference close could not be resolved (429 or a bad body)
  2. yahoo_chart_api.symbol_missing — XTB-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (XTB-C.WA) - a PERMANENT mapping gap, not a transient failure
  3. nasdaq_earnings_calendar — 2026-12-22: the earnings calendar did not answer

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-22 eu_rows=30 scan_matched=20 scan_to_settle_median_pp=0.7374543874891311 catalyst_lookups=16 rows_dropped_stale_ref=1 degraded_sources=3`
