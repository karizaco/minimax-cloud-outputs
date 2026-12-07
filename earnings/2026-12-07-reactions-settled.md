# Earnings reaction scanner — 2026-12-07 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-07 12:17:58 Mon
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
- morning_artifact: earnings/2026-12-07-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 18 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.63pp and a maximum of
  2.94pp; 8 of 18 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: HNSA (-21.08%, sweden).
- 124 US names opened with a real gap; 22 have given back more than 25% of it, 9 more than half and 5 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HNSA | sweden | OMXSTO | 36.92 | -21.08 | -20.78 | -0.30 | SEK | 4.3x | n/a | 46.78 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-11 (26d ago) | N | Danske Bank downgraded Hansa Biopharma to hold from buy and cut its price target to SEK 51 from SEK 55, with the FDA manufacturing concerns at partner Simtra's Halle site still unresolved ahead of the 2026-12-19 PDUFA date for imlifidase (news dated 2026-12-07) |
| VWS | denmark | OMXCOP | 151.8 | -18.50 | -16.89 | -1.61 | DKK | 5.0x | n/a | 186.25 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-11 (26d ago) | N | a turbine blade broke at a recently completed Dutch offshore wind farm (developer Ecowende), the second such incident for Vestas this year; shares fell as much as 15% in early Copenhagen trading (news dated 2026-12-07) |
| ENEA | sweden | OMXSTO | 62 | +10.12 | +10.66 | -0.54 | SEK | 5.5x | n/a | 56.30 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-10-22 (46d ago) | N | Swedish cybersecurity re-rating - Clavister +9%, Advenica +12% and Enea +11% moved together in a sector-wide bid |
| AZT | norway | OSL | 24.3 | +9.95 | +9.50 | +0.45 | NOK | 3.9x | n/a | 22.10 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-05 (32d ago) | N | ArcticZymes launched a tender offer to buy back its own shares on 2026-12-07 (up to 2,000,000 shares, application period 7-9 December, under the AGM authorisation of 2026-05-28) |
| GMAB | denmark | OMXCOP | 3784 | -9.34 | -6.42 | -2.92 | DKK | 4.6x | n/a | 4174.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-05 (32d ago) | — | pending catalyst lookup |
| ACT0 | germany | XETR | 145 | -7.53 | — | — | EUR | 2.8x | n/a | 156.80 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-10-28 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| CLAV | sweden | OMXSTO | 5.85 | +6.95 | +8.32 | -1.37 | SEK | 1.9x | n/a | 5.47 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-12 (25d ago) | — | pending catalyst lookup |
| GIL | germany | XETR | 43.5 | -6.85 | — | — | EUR | 10.7x | n/a | 46.70 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| R3NK | germany | XETR | 35.05 | -6.37 | -5.89 | -0.48 | EUR | 2.6x | n/a | 37.44 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-05 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| XANO_B | sweden | OMXSTO | 43.55 | +6.09 | — | — | SEK | 2.9x | n/a | 41.05 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ABVX | france | EURONEXT | 70.1 | -5.97 | -4.16 | -1.81 | EUR | 1.7x | n/a | 74.55 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-09-21 (77d ago) | N | no fresh catalyst found - Abivax ended the SBF 120 down 3.5% at midday with no company release; Q3 2026 results are expected after the close on 2026-12-14 |
| OHB | germany | XETR | 205.5 | -5.73 | — | — | EUR | 1.8x | n/a | 218.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | US line (OTC:OHBTF) | 2026-11-12 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| BITTI | finland | OMXHEX | 37.3 | -5.45 | -5.07 | -0.38 | EUR | 1.8x | n/a | 39.45 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2022-02-10 (1761d ago) | — | pending catalyst lookup |
| APR | norway | OSL | 40 | +5.26 | +3.42 | +1.84 | NOK | 1.4x | n/a | 38.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-10-29 (39d ago) | — | pending catalyst lookup |
| GNS | poland | GPW | 13.85 | -5.14 | -5.14 | +0.00 | PLN | 2.1x | n/a | 14.60 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-30 (7d ago) | — | no catalyst lookup (outside the per-run budget) |
| GUBRA | denmark | OMXCOP | 296 | -5.13 | -3.91 | -1.22 | DKK | 2.0x | n/a | 312.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-08-20 (109d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 8.74 | +4.86 | +7.80 | -2.94 | EUR | 0.9x | n/a | 8.34 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-05 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| GRE | spain | BME | 55.2 | -4.50 | -3.98 | -0.52 | EUR | 1.4x | n/a | 57.80 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-25 (12d ago) | — | no catalyst lookup (outside the per-run budget) |
| AIA | greece | ATHEX | 12.32 | -4.35 | — | — | EUR | 2.6x | n/a | 12.88 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-12-02 (5d ago) | — | no catalyst lookup (outside the per-run budget) |
| VPK | netherlands | EURONEXT | 58.4 | +4.29 | +4.20 | +0.09 | EUR | 3.2x | n/a | 56.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PFD | uk | LSE | 197.6 | +4.11 | +4.74 | -0.63 | GBX | 3.5x | n/a | 189.80 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-12 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| NANO | france | EURONEXT | 30.68 | +4.00 | — | — | EUR | 1.2x | n/a | 29.50 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | US line (NASDAQ:NA) | 2026-09-24 (74d ago) | — | no catalyst lookup (outside the per-run budget) |
| PLT | norway | OSL | 14.14 | +3.97 | — | — | NOK | 1.1x | n/a | 13.60 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-08-06 (123d ago) | — | pending catalyst lookup |
| VONN | switzerland | SIX | 84.7 | -3.97 | -5.22 | +1.25 | CHF | 3.5x | n/a | 88.20 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-07-24 (136d ago) | N | Swiss regulator FINMA opened a probe into Vontobel's Eastern European client book (Bloomberg/Reuters, news dated 2026-12-04); shares fell more than 3% in pre-market |
| TPRO | italy | MIL | 18.7 | -3.91 | -3.49 | -0.42 | EUR | 0.9x | n/a | 19.46 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-08-05 (124d ago) | — | no catalyst lookup (outside the per-run budget) |
| AERO | switzerland | SIX | 22.45 | -3.85 | — | — | CHF | 1.8x | n/a | 23.35 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | US line (OTC:MTUAF) | 2026-11-12 (25d ago) | — | no catalyst lookup (outside the per-run budget) |
| SLR | spain | BME | 13.82 | -3.83 | — | — | EUR | 1.5x | n/a | 14.37 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-19 (18d ago) | — | no catalyst lookup (outside the per-run budget) |
| CIRSA | spain | BME | 20.75 | +3.75 | — | — | EUR | 2.2x | n/a | 20.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-04 (33d ago) | — | no catalyst lookup (outside the per-run budget) |
| MPE | uk | LSE | 1856 | -3.73 | — | — | GBX | 2.2x | n/a | 1928.00 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-09-14 (84d ago) | — | no catalyst lookup (outside the per-run budget) |
| LTMC | italy | MIL | 28.98 | +3.72 | — | — | EUR | 2.2x | n/a | 27.94 | yahoo_chart_daily | 2026-12-04 | 2026-12-07 | settled | none | 2026-11-02 (35d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-07 12:20:41 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 150 of 150 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 124 names that opened with a real gap (open move at or beyond
  the 2% noise band), 22 have given back more than
  25% of it, 9 more than half, and 5
  reversed outright. Median give-back +0.00%, max +100.00%.
- 26 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| MOD | +47.23 | +42.37 | +39.21 | +37.79 | +36.37 | +14.16 | held | — |
| EPRX | -44.82 | -62.04 | -61.88 | -61.64 | -61.08 | +1.55 | held | — |
| BHF | -14.87 | -16.26 | -18.64 | -20.97 | -19.88 | +0.00 | held | — |
| SILC | +9.44 | +5.13 | +4.43 | +12.23 | +15.65 | +0.00 | held | — |
| TSLA | -8.65 | -9.75 | -12.23 | -10.49 | -10.70 | +0.00 | held | — |
| FRHC | -8.40 | -2.60 | +0.38 | +0.56 | +1.13 | +100.00 | reverse | fading in progress; reversed |
| LAES | +7.97 | +7.27 | +4.11 | +16.17 | +16.37 | +0.00 | held | — |
| SNDK | -7.12 | -12.36 | -11.32 | -11.87 | -11.67 | +5.58 | held | — |
| COHR | -6.47 | -7.10 | -5.13 | -3.34 | -2.36 | +66.76 | faded | fading in progress |
| CRWV | -6.30 | -3.92 | -5.36 | -4.26 | -4.13 | +0.00 | held | — |
| SHAZ | -6.29 | -4.42 | -6.81 | -6.35 | -6.16 | +0.00 | held | — |
| RBLX | +6.14 | +10.50 | +7.98 | +5.13 | +4.40 | +58.10 | faded | fading in progress |
| MU | -5.99 | -7.98 | -9.33 | -7.15 | -7.07 | +11.40 | held | — |
| NBIS | -5.93 | -5.20 | -6.46 | -7.55 | -7.48 | +0.00 | held | — |
| AEHR | -5.62 | -6.46 | -8.59 | -9.47 | -8.87 | +0.00 | held | — |
| BE | -5.57 | -8.52 | -10.02 | -9.59 | -8.82 | +0.00 | held | — |
| NVDA | -5.46 | -6.63 | -6.95 | -5.60 | -5.59 | +15.69 | held | — |
| AAOI | -5.43 | -5.63 | -9.38 | -9.16 | -9.02 | +0.00 | held | — |
| AMD | -5.42 | -5.72 | -6.55 | -5.43 | -5.01 | +12.41 | held | — |
| COHU | -5.26 | -4.66 | -5.84 | -5.10 | -4.56 | +2.15 | held | — |
| TTMI | -5.24 | -5.24 | -7.17 | -7.40 | -6.79 | +0.00 | held | — |
| ADIG | -5.17 | -2.03 | +2.16 | -3.65 | -4.56 | +0.00 | held | — |
| AXTI | -5.15 | -7.14 | -10.41 | -8.99 | -8.26 | +0.00 | held | — |
| LITE | -5.14 | -6.36 | -6.72 | -5.88 | -5.02 | +21.07 | held | — |
| STRK | +5.05 | +3.17 | +1.66 | +2.42 | +2.93 | +7.57 | held | — |
| QBTS | +5.04 | +1.21 | +1.31 | +3.68 | +2.90 | +0.00 | no_move | no gap at the open |
| WOLF | -5.02 | -4.88 | -6.29 | -8.15 | -7.37 | +0.00 | held | — |
| GEV | -4.99 | -7.15 | -7.61 | -7.52 | -7.39 | +0.00 | held | — |
| APLD | -4.76 | -4.35 | -7.76 | -5.31 | -5.62 | +0.00 | held | — |
| MXL | -4.74 | -5.60 | -6.62 | -6.98 | -6.31 | +0.00 | held | — |
| VRT | -4.67 | -7.51 | -6.71 | -8.40 | -8.59 | +0.00 | held | — |
| PENG | -4.66 | -5.11 | -6.76 | -6.07 | -5.89 | +0.00 | held | — |
| WDC | -4.65 | -4.94 | -6.71 | -5.70 | -5.91 | +0.00 | held | — |
| STX | -4.63 | -5.60 | -7.66 | -6.71 | -6.59 | +0.00 | held | — |
| VICR | -4.62 | -4.44 | -4.90 | -5.86 | -5.32 | +0.00 | held | — |
| MRVL | -4.61 | -5.48 | -5.85 | -4.50 | -3.78 | +31.02 | held | fading in progress |
| IONQ | +4.55 | +1.65 | +1.90 | +0.79 | +0.71 | +56.97 | no_move | no gap at the open |
| ALAB | -4.46 | -5.36 | -10.15 | -7.96 | -7.15 | +0.00 | held | — |
| CRDO | -4.45 | -5.10 | -6.50 | -7.49 | -7.16 | +0.00 | held | — |
| ANT | -4.18 | -5.72 | -6.11 | -8.09 | -7.84 | +0.00 | held | — |
| FORM | -4.17 | -5.34 | -6.05 | -4.53 | -4.64 | +13.11 | held | — |
| SMTC | -4.15 | -4.99 | -5.33 | -4.57 | -4.18 | +16.23 | held | — |
| CIFR | -4.14 | -5.29 | -7.43 | -3.16 | -3.57 | +32.51 | held | fading in progress |
| UCTT | -4.14 | -4.41 | -5.93 | -5.22 | -4.63 | +0.00 | held | — |
| ENTG | -4.10 | -4.36 | -4.80 | -3.58 | -3.43 | +21.33 | held | — |
| OUST | -4.06 | -4.73 | -7.13 | -5.80 | -4.83 | +0.00 | held | — |
| USAR | -3.99 | -3.73 | -8.06 | -11.32 | -11.36 | +0.00 | held | — |
| RGTI | +3.98 | +0.89 | +1.55 | +1.59 | +1.03 | +0.00 | no_move | no gap at the open |
| DELL | -3.98 | -5.97 | -7.49 | -6.39 | -5.65 | +5.36 | held | — |
| NVTS | -3.96 | -4.94 | -6.98 | -6.18 | -6.43 | +0.00 | held | — |
| INTC | -3.95 | -4.33 | -5.89 | -5.90 | -5.83 | +0.00 | held | — |
| ALM | -3.95 | -3.90 | -4.01 | -4.56 | -4.56 | +0.00 | held | — |
| ACMR | -3.94 | -5.02 | -7.23 | -6.37 | -5.48 | +0.00 | held | — |
| P | -3.93 | -5.37 | -6.20 | -4.36 | -3.83 | +28.68 | held | fading in progress |
| GLW | -3.92 | -5.23 | -5.67 | -5.88 | -5.23 | +0.00 | held | — |
| CLS | -3.86 | -5.90 | -9.24 | -9.50 | -8.73 | +0.00 | held | — |
| SHOP | +3.83 | +5.17 | +9.96 | +7.26 | +6.61 | +0.00 | held | — |
| CIEN | -3.76 | -5.22 | -4.68 | -3.24 | -2.96 | +43.30 | held | fading in progress |
| SAIL | +3.73 | +3.84 | -1.94 | -3.88 | -4.19 | +100.00 | reverse | fading in progress; reversed |
| VSH | -3.73 | -4.90 | -6.12 | -5.39 | -5.06 | +0.00 | held | — |
| VIAV | -3.72 | -5.14 | -4.23 | -2.29 | -1.68 | +67.32 | faded | fading in progress |
| IREN | -3.66 | -3.30 | -8.29 | -6.70 | -6.91 | +0.00 | held | — |
| TER | -3.66 | -4.18 | -6.37 | -5.02 | -4.58 | +0.00 | held | — |
| SMCI | -3.63 | -4.08 | -5.50 | -5.44 | -4.96 | +0.00 | held | — |
| SANM | -3.60 | -3.62 | -4.90 | -2.77 | -2.21 | +38.95 | held | fading in progress |
| CBRS | -3.59 | -3.72 | -8.71 | -6.86 | -6.68 | +0.00 | held | — |
| EROC | -3.57 | -3.85 | -3.57 | -4.26 | -3.50 | +9.09 | held | — |
| AAON | +3.54 | +0.75 | +5.62 | +5.33 | +5.12 | +0.00 | no_move | no gap at the open |
| NLST | -3.54 | -3.36 | -10.00 | -12.30 | -11.95 | +0.00 | held | — |
| HUT | -3.53 | -4.82 | -6.39 | -3.86 | -3.75 | +22.20 | held | — |
| TSEM | -3.39 | -4.02 | -6.62 | -6.77 | -6.41 | +0.00 | held | — |
| SATA | +3.37 | +0.50 | +2.41 | -0.99 | -0.86 | +100.00 | no_move | no gap at the open |
| JCI | -3.36 | -3.15 | -5.72 | -4.72 | -5.05 | +0.00 | held | — |
| FLEX | -3.35 | -3.60 | -5.62 | -5.45 | -4.79 | +0.00 | held | — |
| STRL | -3.33 | -3.26 | -6.55 | -6.74 | -6.17 | +0.00 | held | — |
| CAMT | -3.31 | -4.24 | -4.25 | -2.96 | -2.92 | +31.13 | held | fading in progress |
| OCUL | +3.29 | -1.04 | -1.12 | +0.00 | -0.43 | +58.65 | no_move | no gap at the open |
| BELFB | -3.27 | -3.63 | -4.44 | — | -4.90 | +0.00 | held | — |
| MKSI | -3.27 | -3.84 | -5.23 | -4.13 | -3.87 | +0.00 | held | — |
| WULF | -3.26 | -5.49 | -7.71 | -5.53 | -5.53 | +0.00 | held | — |
| AMKR | -3.24 | -3.75 | -5.85 | -4.62 | -4.20 | +0.00 | held | — |
| ABSI | -3.23 | -4.17 | -5.91 | -5.73 | -6.63 | +0.00 | held | — |
| MTSI | -3.16 | -4.30 | -4.49 | -2.17 | -2.20 | +48.84 | held | fading in progress |
| ANET | -3.10 | -4.41 | -2.90 | -2.71 | -1.73 | +60.77 | faded | fading in progress |
| GLXY | -3.09 | -0.58 | -3.28 | -3.52 | -4.20 | +0.00 | no_move | no gap at the open |
| ONTO | -3.09 | -4.50 | -6.79 | -5.71 | -5.07 | +0.00 | held | — |
| CORZ | -3.07 | -2.48 | -5.04 | -3.80 | -3.93 | +0.00 | held | — |
| AEIS | -3.03 | -3.70 | -5.00 | -4.88 | -4.50 | +0.00 | held | — |
| DIOD | -3.01 | -3.58 | -4.73 | -4.57 | -4.11 | +0.00 | held | — |
| LRCX | -3.00 | -3.69 | -6.17 | -4.33 | -3.80 | +0.00 | held | — |
| MCHP | -2.96 | -1.82 | -3.17 | -2.64 | -2.63 | +0.00 | no_move | no gap at the open |
| FPS | -2.92 | -5.57 | -5.66 | -6.99 | -6.85 | +0.00 | held | — |
| FN | -2.87 | -4.65 | -6.71 | -4.78 | -4.57 | +1.72 | held | — |
| GFS | -2.85 | -3.37 | -4.59 | -5.10 | -4.85 | +0.00 | held | — |
| FIX | -2.80 | -3.23 | -4.20 | -4.35 | -4.24 | +0.00 | held | — |
| AMSC | -2.79 | -4.99 | -6.02 | -5.46 | -5.35 | +0.00 | held | — |
| PANW | +2.73 | +1.64 | -0.29 | -3.13 | -3.00 | +100.00 | no_move | no gap at the open |
| ECG | -2.70 | -3.80 | -4.37 | -5.02 | -4.65 | +0.00 | held | — |
| ICHR | -2.69 | -5.42 | -5.92 | -4.64 | -4.64 | +14.39 | held | — |
| ON | -2.68 | -2.74 | -4.76 | -3.66 | -3.10 | +0.00 | held | — |
| AMAT | -2.67 | -3.29 | -4.72 | -3.31 | -2.70 | +17.93 | held | — |
| PI | -2.66 | -1.39 | — | -2.92 | -2.66 | +0.00 | no_move | no gap at the open |
| MPWR | -2.65 | -3.34 | -3.77 | -2.74 | -2.36 | +29.34 | held | fading in progress |
| PDFS | -2.63 | -4.55 | -4.48 | -3.55 | -2.78 | +38.90 | held | fading in progress |
| INIO | -2.62 | -4.70 | -5.64 | -4.97 | -4.37 | +7.02 | held | — |
| IESC | -2.58 | -3.01 | -3.38 | -4.43 | -4.22 | +0.00 | held | — |
| Q | -2.57 | -4.03 | -3.84 | -3.97 | -3.52 | +12.66 | held | — |
| AMBA | -2.57 | -3.50 | -6.28 | -8.77 | -8.89 | +0.00 | held | — |
| KLAC | -2.51 | -2.77 | -5.05 | -4.40 | -3.91 | +0.00 | held | — |
| NSIT | -2.48 | -0.57 | +0.36 | -2.94 | -3.67 | +0.00 | no_move | no gap at the open |
| QUBT | +2.48 | -0.89 | -0.98 | -2.75 | -3.05 | +0.00 | no_move | no gap at the open |
| CON | +2.47 | +0.70 | +0.65 | -0.11 | -0.22 | +100.00 | no_move | no gap at the open |
| NET | -2.47 | -2.09 | -2.35 | -4.50 | -4.66 | +0.00 | held | — |
| PLAB | -2.47 | -3.05 | -3.61 | -3.74 | -3.38 | +0.00 | held | — |
| XE | -2.46 | -2.34 | -7.62 | -9.79 | -9.79 | +0.00 | held | — |
| ORCL | -2.46 | -3.14 | -3.35 | -4.38 | -4.44 | +0.00 | held | — |
| RIOT | -2.44 | -3.61 | -5.48 | -4.24 | -4.56 | +0.00 | held | — |
| POWL | -2.40 | -3.61 | -6.00 | -4.72 | -4.84 | +0.00 | held | — |
| ETN | -2.40 | -3.42 | -3.82 | -3.59 | -3.48 | +0.00 | held | — |
| META | +2.40 | +1.97 | +3.60 | +4.61 | +4.43 | +0.00 | no_move | no gap at the open |
| PLPC | -2.39 | -3.47 | -3.84 | — | -3.83 | +0.00 | held | — |
| PLXS | -2.35 | -1.87 | -2.86 | -2.56 | -2.41 | +0.00 | no_move | no gap at the open |
| CAT | -2.30 | -3.14 | -3.31 | -3.91 | -3.90 | +0.00 | held | — |
| MP | -2.29 | -3.21 | -1.60 | -4.82 | -4.99 | +0.00 | held | — |
| STRD | +2.24 | +2.06 | +1.64 | -0.37 | -1.04 | +100.00 | reverse | fading in progress; reversed |
| ACLS | -2.23 | -3.43 | -3.80 | -1.98 | -2.06 | +39.94 | held | fading in progress |
| NVMI | -2.23 | -3.27 | -3.08 | -1.93 | -1.67 | +48.93 | held | fading in progress |
| INOD | -2.22 | -2.74 | -3.86 | -5.79 | -5.58 | +0.00 | held | — |
| TXN | -2.19 | -2.01 | -2.92 | -3.15 | -2.69 | +0.00 | held | — |
| BELFA | -2.15 | -3.98 | -5.03 | — | -4.86 | +0.00 | held | — |
| TWST | -2.07 | -4.34 | -3.34 | -3.27 | -2.57 | +40.78 | held | fading in progress |
| MYRG | -2.07 | -3.04 | -3.82 | -4.35 | -4.02 | +0.00 | held | — |
| NN | +2.06 | -0.47 | -1.17 | -2.55 | -4.26 | +0.00 | no_move | no gap at the open |
| AVGO | -2.06 | -3.33 | -3.44 | -2.27 | -2.15 | +35.44 | held | fading in progress |
| AMPX | -2.05 | -3.82 | -5.39 | -7.91 | -7.98 | +0.00 | held | — |
| IBM | +1.98 | +3.11 | +1.50 | -0.63 | -0.70 | +100.00 | reverse | fading in progress; reversed |
| UEC | -1.97 | -1.32 | -2.96 | -2.55 | -2.80 | +0.00 | no_move | no gap at the open |
| GOOGM | +1.92 | +1.09 | +0.81 | +0.76 | +0.79 | +27.52 | no_move | no gap at the open |
| BMNR | -1.90 | -1.30 | -1.59 | -2.44 | -2.45 | +0.00 | no_move | no gap at the open |
| FLYW | +1.90 | +0.00 | -0.12 | -1.49 | -1.65 | — | no_move | no gap at the open |
| ELV | +1.82 | +0.80 | +1.00 | +0.14 | -0.07 | +100.00 | no_move | no gap at the open |
| CHKP | +1.79 | +2.25 | -0.51 | -1.44 | -1.44 | +100.00 | reverse | fading in progress; reversed |
| FRO | +1.76 | +2.11 | +2.72 | +1.95 | +1.97 | +6.64 | held | — |
| NXPI | -1.71 | -0.97 | -1.53 | -3.23 | -3.11 | +0.00 | no_move | no gap at the open |
| UUUU | -1.70 | -2.72 | -5.02 | -4.25 | -4.17 | +0.00 | held | — |
| CRS | -1.69 | -1.80 | -3.63 | -3.95 | -3.93 | +0.00 | no_move | no gap at the open |
| APH | -1.68 | -1.68 | -3.86 | -3.04 | -3.10 | +0.00 | no_move | no gap at the open |
| SNEX | -1.67 | -1.17 | -2.02 | -1.12 | -0.46 | +60.68 | no_move | no gap at the open |
| METAM | -1.61 | +0.48 | +2.99 | +3.45 | +3.89 | +0.00 | no_move | no gap at the open |
| AMBQ | -1.59 | -4.54 | -3.87 | -4.63 | -3.93 | +13.44 | held | — |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-03.1
- eu_venue_duplicates_dropped: 6 (rows that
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
- scan_to_settle: 18 rows compared with the 08:00 ET scan, median drift 0.63pp, max 2.94pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=0 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 2 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| denmark | 3 | 0 | 32d | 0 | 1 |
| finland | 2 | 0 | 1761d | 0 | 0 |
| france | 2 | 0 | 77d | 0 | 0 |
| germany | 4 | 1 | 32d | 0 | 1 |
| greece | 1 | 0 | 5d | 1 | 1 |
| italy | 2 | 0 | 124d | 0 | 0 |
| netherlands | 1 | 1 | n/a | 0 | 0 |
| norway | 3 | 0 | 39d | 0 | 0 |
| poland | 1 | 0 | 7d | 1 | 1 |
| spain | 3 | 0 | 18d | 0 | 2 |
| sweden | 4 | 1 | 26d | 0 | 2 |
| switzerland | 2 | 0 | 136d | 0 | 1 |
| uk | 2 | 0 | 84d | 0 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 30 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- us_gap_path: 150 of 150 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-07 12:20:41 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 26 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 0
  (none - every source answered for every published row)

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-07 eu_rows=30 scan_matched=18 scan_to_settle_median_pp=0.6304109589041191 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=0`
