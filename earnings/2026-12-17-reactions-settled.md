# Earnings reaction scanner — 2026-12-17 (EU settlement pass)

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-17 12:16:24 Thu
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
- morning_artifact: earnings/2026-12-17-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 21 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 0.79pp and a maximum of
  3.87pp; 6 of 21 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: SIVE (+15.54%, sweden).
- US gap path: 181 of 226 US names opened with a real gap; 17 have given back more than 25% of it, 11 more than half and 6 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SIVE | sweden | OMXSTO | 14.05 | +15.54 | +15.13 | +0.41 | SEK | 2.7x | n/a | 12.16 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-30 (17d ago) | — | pending catalyst lookup |
| WAS | poland | GPW | 12.7 | +15.45 | +16.82 | -1.37 | PLN | 2.7x | n/a | 11.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CURY | uk | LSE | 120.6 | -13.67 | -12.81 | -0.86 | GBX | 5.5x | n/a | 139.70 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-12-17 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| SOI | france | EURONEXT | 115.25 | +11.25 | +7.38 | +3.87 | EUR | 2.5x | n/a | 103.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-18 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| AQ | sweden | OMXSTO | 255.2 | +10.67 | +8.76 | +1.91 | SEK | 4.3x | n/a | 230.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-15 (63d ago) | — | pending catalyst lookup |
| AMS2 | austria | VIE | 19.4 | +10.23 | — | — | EUR | 2.0x | n/a | 17.60 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-13 (34d ago) | — | pending catalyst lookup |
| DAN | italy | MIL | 58.1 | +9.93 | — | — | EUR | 4.7x | n/a | 52.85 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-09-25 (83d ago) | — | no catalyst lookup (outside the per-run budget) |
| TPRO | italy | MIL | 20.22 | +9.77 | +8.79 | +0.98 | EUR | 2.8x | n/a | 18.42 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-08-05 (134d ago) | — | no catalyst lookup (outside the per-run budget) |
| DANR | italy | MIL | 41.5 | +9.73 | — | — | EUR | 5.0x | n/a | 37.82 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-09-25 (83d ago) | — | no catalyst lookup (outside the per-run budget) |
| ONT | uk | LSE | 228.4 | +9.70 | +10.85 | -1.15 | GBX | 4.0x | n/a | 208.20 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-08-19 (120d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 12.46 | +9.20 | +8.85 | +0.35 | EUR | 1.3x | n/a | 11.41 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-05 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| BONEX | sweden | OMXSTO | 332.2 | -8.74 | — | — | SEK | 4.8x | n/a | 364.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-22 (56d ago) | — | pending catalyst lookup |
| OVH | france | EURONEXT | 17.43 | +8.40 | — | — | EUR | 2.9x | n/a | 16.08 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | ADR (OTC:OVHGY) | 2026-10-20 (58d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 112.6 | +8.27 | +5.77 | +2.50 | EUR | 1.7x | n/a | 104.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-05 (42d ago) | N | no company release today - AT&S trades up with the European chip rebound ahead of the ECB decision (Reuters, 2026-12-17: STOXX 600 +0.8%, STMicroelectronics +5.4%, Infineon +4.4%); the last company report was Q2 2026/27, which fully confirmed the full-year outlook |
| RPI | uk | LSE | 560 | +8.00 | +7.04 | +0.96 | GBX | 2.5x | n/a | 518.50 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-09-24 (84d ago) | — | no catalyst lookup (outside the per-run budget) |
| WAF | germany | XETR | 51.3 | +7.41 | +7.10 | +0.31 | EUR | 2.0x | n/a | 47.76 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-04 (43d ago) | N | no company release today - Siltronic advances with the same European chip/tech rebound (Reuters, 2026-12-17); the FY2026 sales outlook was last raised on 2026-11-04 (flat versus the previous year instead of a low-to-mid single-digit decline) |
| PFS0 | germany | XETR | 67 | +7.37 | +7.53 | -0.16 | EUR | 3.1x | n/a | 62.40 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-18 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| NOKIA | finland | OMXHEX | 7.576 | +7.28 | — | — | EUR | 2.1x | n/a | 7.06 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | ADR (NYSE:NOK) | 2026-10-22 (56d ago) | — | pending catalyst lookup |
| VRC | poland | GPW | 148 | +7.25 | +7.10 | +0.15 | PLN | 4.1x | n/a | 138.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-16 (31d ago) | — | no catalyst lookup (outside the per-run budget) |
| ASM | netherlands | EURONEXT | 650 | +7.23 | +7.26 | -0.03 | EUR | 2.4x | n/a | 606.20 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | US line (OTC:ASMXF) | 2026-10-27 (51d ago) | — | pending catalyst lookup |
| OVS | italy | MIL | 5.535 | -7.05 | — | — | EUR | 3.4x | n/a | 5.96 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-09-23 (85d ago) | — | no catalyst lookup (outside the per-run budget) |
| MYCR | sweden | OMXSTO | 316.4 | +6.96 | +6.69 | +0.27 | SEK | 3.2x | n/a | 295.80 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-22 (56d ago) | N | second order for a Prexision 8000 Evo mask writer from an existing customer in Asia, USD 48-52m, delivery planned for Q2 2028 (Mycronic press release, 2026-12-17 08:00 CET) |
| PXM | poland | GPW | 8.1 | +6.65 | +5.86 | +0.79 | PLN | 2.8x | n/a | 7.59 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-23 (24d ago) | — | no catalyst lookup (outside the per-run budget) |
| BESI | netherlands | EURONEXT | 144.35 | +6.53 | +5.54 | +0.99 | EUR | 2.2x | n/a | 135.50 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-21 (57d ago) | — | no catalyst lookup (outside the per-run budget) |
| AIXA | germany | XETR | 30.49 | +6.42 | +6.18 | +0.24 | EUR | 1.9x | n/a | 28.65 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-29 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| ELPE | greece | ATHEX | 16.6 | +6.14 | +5.43 | +0.71 | EUR | 2.7x | n/a | 15.64 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-12 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| IFX | germany | XETR | 47.96 | +6.13 | — | — | EUR | 2.1x | n/a | 45.19 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-11-10 (37d ago) | — | pending catalyst lookup |
| ASML | netherlands | EURONEXT | 1299 | +5.95 | — | — | EUR | 2.1x | n/a | 1226.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | ADR (NASDAQ:ASML) | 2026-10-14 (64d ago) | — | pending catalyst lookup |
| HUNT | norway | OSL | 29.3 | +5.78 | +5.60 | +0.18 | NOK | 1.1x | n/a | 27.70 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2024-05-30 (931d ago) | — | no catalyst lookup (outside the per-run budget) |
| KTY | poland | GPW | 1140 | +5.46 | +4.44 | +1.02 | PLN | 2.2x | n/a | 1081.00 | yahoo_chart_daily | 2026-12-16 | 2026-12-17 | settled | none | 2026-10-26 (52d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-17 12:17:07 ET from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read),
  and the path must be recomputed at the bell before it is read as the settled
  outcome.
- 226 of 226 US names from the 08:00 ET scan are measured here.
  The give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is
  the gap the morning board published. Both columns are measured against the
  SAME base - the prior session's close - so the difference between them is
  what was already gone BEFORE the bell.
- Of the 181 names that opened with a real gap (open move at or beyond
  the 2% noise band), 17 have given back more than
  25% of it, 11 more than half and 6
  reversed outright. Median give-back +0.00%, max +100.00%.
- 45 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's
  arithmetic, not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| MRNA | +22.95 | +18.63 | +14.72 | +24.38 | +23.96 | +0.00 | held | — |
| MLKN | -18.43 | -14.51 | -21.75 | -22.81 | -23.44 | +0.00 | held | — |
| IBRX | +10.83 | +6.71 | +5.68 | +7.27 | +7.40 | +0.00 | held | — |
| TEM | +9.65 | +8.07 | +8.59 | +8.63 | +9.32 | +0.00 | held | — |
| SLS | +9.61 | +3.64 | +2.88 | +4.34 | +5.97 | +0.00 | held | — |
| MEI | +8.96 | +23.81 | +26.63 | +35.80 | +37.65 | +0.00 | held | — |
| BRUN | +8.45 | +9.46 | +14.53 | +15.88 | +16.55 | +0.00 | held | — |
| ARQQ | +8.12 | +5.30 | +3.08 | +4.80 | +5.05 | +4.72 | held | — |
| ASST | +8.10 | +6.99 | +10.12 | +6.87 | +7.61 | +0.00 | held | — |
| KMX | +7.85 | +7.24 | +12.40 | +16.94 | +15.84 | +0.00 | held | — |
| BMNR | +7.79 | +7.41 | +11.40 | +13.46 | +14.59 | +0.00 | held | — |
| SSNC | +7.71 | +4.75 | +4.70 | +4.64 | +4.48 | +5.68 | held | — |
| IREN | +7.65 | +8.30 | +11.59 | +11.84 | +10.29 | +0.00 | held | — |
| LEN | -7.62 | -7.54 | -5.05 | -2.55 | -2.27 | +69.89 | faded | fading in progress |
| SBET | +7.35 | +6.30 | +8.92 | +9.19 | +9.45 | +0.00 | held | — |
| NVTS | +7.23 | +8.38 | +12.79 | +10.26 | +9.75 | +0.00 | held | — |
| STRD | +7.19 | +3.06 | +5.13 | — | +5.96 | +0.00 | held | — |
| BTDR | +7.10 | +7.74 | +11.11 | +6.90 | +6.73 | +13.05 | held | — |
| APLD | +7.00 | +8.18 | +9.27 | +8.73 | +7.95 | +2.81 | held | — |
| ATEX | +6.99 | +6.22 | +8.41 | +11.49 | +10.12 | +0.00 | held | — |
| TWST | +6.98 | +6.71 | +5.72 | +5.02 | +5.24 | +21.91 | held | — |
| ICHR | +6.74 | +8.71 | +13.62 | +10.76 | +9.91 | +0.00 | held | — |
| USAR | +6.72 | +7.17 | +13.12 | +11.66 | +11.55 | +0.00 | held | — |
| ACN | +6.70 | +2.81 | -2.96 | -3.01 | -2.49 | +100.00 | reverse | fading in progress; reversed |
| MSTR | +6.68 | +5.67 | +8.20 | +8.50 | +9.05 | +0.00 | held | — |
| FORM | +6.62 | +5.85 | +7.89 | +8.40 | +8.04 | +0.00 | held | — |
| DNA | +6.59 | +7.38 | +7.54 | +9.42 | +9.11 | +0.00 | held | — |
| ONTO | +6.58 | +5.18 | +8.98 | +9.35 | +9.54 | +0.00 | held | — |
| VICR | +6.55 | +6.53 | +5.82 | +6.16 | +6.44 | +1.38 | held | — |
| MRVI | +6.52 | +4.93 | +2.46 | +5.86 | +5.06 | +0.00 | held | — |
| NVAX | +6.48 | +4.61 | +7.13 | +8.43 | +8.57 | +0.00 | held | — |
| SMTC | +6.43 | +5.33 | +8.09 | +7.80 | +7.84 | +0.00 | held | — |
| MXL | +6.36 | +5.84 | +7.52 | +10.63 | +11.35 | +0.00 | held | — |
| ARRY | +6.32 | +2.89 | +4.61 | +3.82 | +4.21 | +0.00 | held | — |
| RXRX | +6.30 | +5.20 | +7.99 | +10.59 | +9.85 | +0.00 | held | — |
| PENG | +6.06 | +6.38 | +8.92 | +11.55 | +11.83 | +0.00 | held | — |
| CRWV | +6.02 | +5.95 | +9.52 | +9.81 | +8.79 | +0.00 | held | — |
| CRML | +5.99 | +7.83 | +9.59 | +7.60 | +6.45 | +17.62 | held | — |
| UMAC | +5.80 | +5.18 | +11.19 | +8.91 | +8.19 | +0.00 | held | — |
| TTMI | +5.79 | +6.06 | +9.14 | +10.22 | +10.03 | +0.00 | held | — |
| HUT | +5.77 | +8.01 | +8.13 | +7.90 | +6.89 | +13.98 | held | — |
| ALAB | +5.73 | +6.41 | +10.50 | +12.23 | +12.73 | +0.00 | held | — |
| INOD | +5.68 | +5.55 | +4.81 | +7.03 | +7.06 | +0.00 | held | — |
| ASTS | +5.65 | +5.86 | +12.73 | +11.25 | +11.16 | +0.00 | held | — |
| BE | +5.60 | +5.88 | +10.69 | +12.00 | +11.33 | +0.00 | held | — |
| MARA | +5.52 | +5.66 | +12.41 | +9.54 | +9.77 | +0.00 | held | — |
| AEHR | +5.51 | +6.93 | +6.87 | +6.72 | +7.24 | +0.00 | held | — |
| AXTI | +5.50 | +7.90 | +8.59 | +9.47 | +8.93 | +0.00 | held | — |
| PURR | +5.47 | +4.34 | +6.44 | +6.18 | +6.70 | +0.00 | held | — |
| SECZ | +5.46 | +5.68 | +7.86 | +7.97 | +7.75 | +0.00 | held | — |
| CELC | +5.45 | +0.66 | +3.29 | +3.21 | +3.51 | +0.00 | no_move | no gap at the open |
| HBM | +5.43 | +3.96 | +4.19 | +4.41 | +4.81 | +0.00 | held | — |
| FPS | +5.43 | +5.88 | +6.79 | +7.33 | +7.01 | +0.00 | held | — |
| OUST | +5.42 | +4.95 | +6.60 | +8.76 | +8.36 | +0.00 | held | — |
| TER | +5.39 | +6.09 | +5.30 | +7.07 | +7.04 | +0.00 | held | — |
| CRCL | +5.38 | +4.10 | +6.44 | +9.01 | +8.79 | +0.00 | held | — |
| AMPX | +5.34 | +6.16 | +6.85 | +4.38 | +3.42 | +44.48 | held | fading in progress |
| ACMR | +5.33 | +5.51 | +6.00 | +6.13 | +6.26 | +0.00 | held | — |
| WULF | +5.32 | +7.16 | +5.47 | +4.42 | +3.18 | +55.59 | faded | fading in progress |
| SITM | +5.32 | +5.71 | +9.47 | +12.36 | +11.98 | +0.00 | held | — |
| LRCX | +5.30 | +5.43 | +6.18 | +7.02 | +6.65 | +0.00 | held | — |
| VRT | +5.27 | +5.31 | +6.97 | +6.22 | +6.15 | +0.00 | held | — |
| UCTT | +5.21 | +6.60 | +8.15 | +8.11 | +8.00 | +0.00 | held | — |
| RIOT | +5.20 | +7.41 | +7.95 | +7.65 | +6.63 | +10.53 | held | — |
| HOOD | +5.19 | +4.45 | +7.51 | +9.56 | +9.37 | +0.00 | held | — |
| TSEM | +5.18 | +5.68 | +7.11 | +8.03 | +7.87 | +0.00 | held | — |
| SHLS | +5.18 | +2.74 | +5.02 | +7.46 | +6.09 | +0.00 | held | — |
| CLS | +5.17 | +4.73 | +4.67 | +4.20 | +3.41 | +27.91 | held | fading in progress |
| AAOI | +5.15 | +5.35 | +8.42 | +9.95 | +9.50 | +0.00 | held | — |
| COIN | +5.12 | +3.72 | +5.36 | +6.56 | +6.81 | +0.00 | held | — |
| VIAV | +5.11 | +5.14 | +6.78 | +8.90 | +9.04 | +0.00 | held | — |
| DOCN | +5.05 | +6.24 | +7.80 | +6.60 | +6.26 | +0.00 | held | — |
| SNDK | +5.02 | +4.48 | +3.00 | +5.92 | +5.67 | +0.00 | held | — |
| KLAC | +5.02 | +4.93 | +5.39 | +6.54 | +6.02 | +0.00 | held | — |
| STX | +5.01 | +6.68 | +8.45 | +8.62 | +9.01 | +0.00 | held | — |
| VSH | +5.00 | +4.08 | +4.59 | +6.60 | +6.96 | +0.00 | held | — |
| ONDS | +5.00 | +5.36 | +9.12 | +7.91 | +6.97 | +0.00 | held | — |
| ADRX | -4.98 | +1.11 | +0.72 | +12.54 | +13.50 | +0.00 | no_move | no gap at the open |
| NBIS | +4.93 | +6.49 | +10.92 | +10.51 | +9.25 | +0.00 | held | — |
| RMBS | +4.92 | +5.12 | +7.71 | +7.53 | +7.22 | +0.00 | held | — |
| P | +4.91 | +5.54 | +4.42 | +4.51 | +4.42 | +20.22 | held | — |
| AMKR | +4.91 | +4.68 | +5.81 | +7.49 | +7.23 | +0.00 | held | — |
| FLEX | +4.90 | +4.53 | +4.77 | +4.61 | +4.80 | +0.00 | held | — |
| AMBQ | +4.87 | +4.62 | +8.38 | +9.18 | +9.82 | +0.00 | held | — |
| NVDA | +4.85 | +7.15 | +8.48 | +10.70 | +9.99 | +0.00 | held | — |
| WDC | +4.83 | +5.37 | +6.82 | +8.15 | +8.10 | +0.00 | held | — |
| RDW | +4.81 | +4.29 | +6.44 | +7.07 | +6.44 | +0.00 | held | — |
| STDN | +4.76 | +0.98 | +5.59 | +4.13 | +3.50 | +0.00 | no_move | no gap at the open |
| SHAZ | +4.76 | +7.47 | +13.82 | +14.35 | +11.10 | +0.00 | held | — |
| ALGM | +4.72 | +4.65 | +6.52 | +9.46 | +9.66 | +0.00 | held | — |
| CAMT | +4.70 | +5.19 | +5.32 | +6.58 | +6.69 | +0.00 | held | — |
| STRL | +4.63 | +6.08 | +9.07 | +6.97 | +7.22 | +0.00 | held | — |
| LITE | +4.62 | +3.78 | +5.90 | +8.46 | +8.59 | +0.00 | held | — |
| ABSI | +4.57 | +7.62 | +0.64 | +6.86 | +8.26 | +0.00 | held | — |
| MTSI | +4.52 | +6.94 | +7.08 | +7.54 | +7.77 | +0.00 | held | — |
| CRDO | +4.50 | +5.44 | +8.99 | +12.83 | +12.87 | +0.00 | held | — |
| AMAT | +4.49 | +4.96 | +5.07 | +6.35 | +6.32 | +0.00 | held | — |
| LGN | +4.45 | +5.90 | +6.08 | +6.01 | +5.96 | +0.00 | held | — |
| WOLF | +4.44 | +28.93 | +30.33 | +36.89 | +35.77 | +0.00 | held | — |
| FLY | +4.43 | +2.38 | +4.09 | +3.70 | +2.69 | +0.00 | held | — |
| AEIS | +4.37 | +4.01 | +5.86 | +6.19 | +6.09 | +0.00 | held | — |
| FIGR | +4.34 | +3.94 | +6.57 | +8.40 | +8.56 | +0.00 | held | — |
| TXG | +4.31 | +5.87 | +3.52 | -0.81 | -2.06 | +100.00 | reverse | fading in progress; reversed |
| SANM | +4.30 | +3.41 | +5.63 | +5.83 | +5.66 | +0.00 | held | — |
| BETA | +4.29 | +1.69 | +3.38 | +1.72 | +0.56 | +66.86 | no_move | no gap at the open |
| COHU | +4.27 | +5.66 | +5.00 | +7.04 | +6.92 | +0.00 | held | — |
| MKSI | +4.22 | +4.33 | +6.07 | +5.83 | +5.70 | +0.00 | held | — |
| KLIC | +4.20 | +4.36 | +4.50 | +3.99 | +4.28 | +1.83 | held | — |
| AMSC | +4.19 | +4.03 | +6.46 | +5.46 | +5.00 | +0.00 | held | — |
| FN | +4.18 | +4.28 | +6.89 | +8.29 | +7.56 | +0.00 | held | — |
| NTAP | +4.15 | +2.65 | +7.27 | +7.25 | +7.09 | +0.00 | held | — |
| MPWR | +4.15 | +4.51 | +6.90 | +9.31 | +9.02 | +0.00 | held | — |
| GLW | +4.11 | +4.17 | +5.23 | +5.68 | +5.49 | +0.00 | held | — |
| CIFR | +4.10 | +4.43 | +21.93 | +15.02 | +13.13 | +0.00 | held | — |
| HYMC | +4.08 | +2.90 | +1.24 | +1.18 | +1.30 | +55.17 | faded | fading in progress |
| MRVL | +4.00 | +3.58 | +5.98 | +8.74 | +8.55 | +0.00 | held | — |
| ECG | +4.00 | +3.66 | +4.39 | +3.73 | +3.86 | +0.00 | held | — |
| CIEN | +3.99 | +4.25 | +6.28 | +5.60 | +5.23 | +0.00 | held | — |
| AMD | +3.99 | +4.10 | +6.70 | +8.77 | +8.62 | +0.00 | held | — |
| POWI | +3.98 | +3.35 | +3.96 | +3.69 | +3.54 | +0.00 | held | — |
| SCCO | +3.96 | +3.44 | +3.64 | +3.35 | +3.61 | +0.00 | held | — |
| FLNC | +3.85 | +2.72 | +3.43 | +4.31 | +3.68 | +0.00 | held | — |
| DELL | +3.77 | +4.66 | +7.40 | +8.26 | +7.95 | +0.00 | held | — |
| INFQ | +3.76 | +4.23 | +9.95 | +8.24 | +9.55 | +0.00 | held | — |
| AVEX | +3.74 | +1.74 | +5.30 | +6.36 | +7.04 | +0.00 | no_move | no gap at the open |
| ILMN | +3.63 | +4.40 | +2.61 | +2.28 | +2.66 | +39.55 | held | fading in progress |
| LBRT | +3.63 | +4.96 | +5.14 | +5.14 | +5.14 | +0.00 | held | — |
| XE | +3.63 | +3.01 | +5.00 | +3.13 | +1.87 | +37.87 | held | fading in progress |
| FRVO | +3.63 | +4.23 | +7.13 | +7.61 | +5.38 | +0.00 | held | — |
| EROC | +3.62 | +4.30 | +5.64 | +10.07 | +9.93 | +0.00 | held | — |
| SMCI | +3.52 | +3.47 | +6.68 | +7.36 | +7.03 | +0.00 | held | — |
| NVT | +3.51 | +4.46 | +5.39 | +3.79 | +3.81 | +14.57 | held | — |
| MWH | +3.47 | +2.35 | +3.07 | +5.35 | +5.03 | +0.00 | held | — |
| GEV | +3.47 | +3.25 | +4.17 | +5.66 | +5.41 | +0.00 | held | — |
| NTSK | +3.42 | -2.54 | -1.02 | -0.06 | +1.08 | +100.00 | reverse | fading in progress; reversed |
| CDNA | +3.39 | +3.60 | +1.25 | +3.09 | +2.89 | +19.72 | held | — |
| LASR | +3.35 | +3.30 | +6.34 | +5.40 | +5.28 | +0.00 | held | — |
| SEI | +3.35 | +5.82 | +3.17 | +4.96 | +4.66 | +19.93 | held | — |
| AMBA | +3.33 | +2.73 | +3.45 | +5.21 | +5.36 | +0.00 | held | — |
| MRK | +3.33 | +2.44 | +1.45 | +2.02 | +2.38 | +2.46 | held | — |
| ORCL | +3.33 | +3.94 | +5.94 | +6.16 | +5.72 | +0.00 | held | — |
| ON | +3.33 | +3.81 | +4.80 | +6.06 | +6.05 | +0.00 | held | — |
| ANET | +3.28 | +3.38 | +4.21 | +5.61 | +5.40 | +0.00 | held | — |
| NVMI | +3.26 | +3.33 | +2.46 | +3.96 | +4.51 | +0.00 | held | — |
| ECO | +3.25 | +3.40 | +3.10 | +3.68 | +3.75 | +0.00 | held | — |
| AG | +3.24 | +1.24 | +4.58 | +4.44 | +4.91 | +0.00 | no_move | no gap at the open |
| ARHS | +3.22 | +3.41 | +1.28 | +2.37 | +1.80 | +47.21 | held | fading in progress |
| TRVI | +3.20 | +1.63 | +3.07 | +1.89 | +2.15 | +0.00 | no_move | no gap at the open |
| APH | +3.18 | +2.98 | +5.66 | +4.89 | +4.74 | +0.00 | held | — |
| GFS | +3.11 | +3.41 | +4.31 | +5.75 | +6.24 | +0.00 | held | — |
| ETN | +3.09 | +3.46 | +4.23 | +5.02 | +4.64 | +0.00 | held | — |
| METAM | +3.04 | +1.78 | +3.47 | +3.32 | +3.24 | +0.00 | no_move | no gap at the open |
| RBRK | +3.04 | +1.56 | +1.42 | +4.12 | +4.23 | +0.00 | no_move | no gap at the open |
| FFIV | +2.99 | +1.00 | +1.44 | +1.92 | +2.00 | +0.00 | no_move | no gap at the open |
| CVI | +2.97 | +1.19 | +3.05 | +6.57 | +6.74 | +0.00 | no_move | no gap at the open |
| ANT | +2.97 | +2.32 | +1.73 | +2.32 | +2.51 | +0.00 | held | — |
| TSLA | +2.95 | +2.61 | +4.57 | +3.87 | +3.41 | +0.00 | held | — |
| LSCC | +2.94 | +3.12 | +4.95 | +6.73 | +6.38 | +0.00 | held | — |
| SVM | +2.94 | +1.91 | +1.62 | +1.54 | +1.84 | +3.66 | no_move | no gap at the open |
| PWR | +2.94 | +5.87 | +6.15 | +6.75 | +6.59 | +0.00 | held | — |
| DAVE | +2.93 | +1.47 | +3.48 | +2.79 | +3.60 | +0.00 | no_move | no gap at the open |
| PDFS | +2.89 | +5.12 | +5.46 | +7.63 | +8.37 | +0.00 | held | — |
| CEG | +2.86 | +2.39 | +3.43 | +5.27 | +4.91 | +0.00 | held | — |
| VLO | +2.83 | +1.33 | +1.90 | +3.54 | +3.60 | +0.00 | no_move | no gap at the open |
| AGX | +2.79 | +3.86 | +5.48 | +4.52 | +4.47 | +0.00 | held | — |
| CRWD | +2.75 | +1.75 | +1.76 | +2.67 | +2.73 | +0.00 | no_move | no gap at the open |
| XENE | +2.72 | +2.95 | +1.78 | +4.41 | +3.61 | +0.00 | held | — |
| NXPI | +2.71 | +3.30 | +4.91 | +6.06 | +6.42 | +0.00 | held | — |
| SNOW | +2.69 | +1.99 | +2.72 | +3.20 | +2.75 | +0.00 | no_move | no gap at the open |
| MU | +2.66 | +1.81 | +2.77 | +4.67 | +4.58 | +0.00 | no_move | no gap at the open |
| ADI | +2.64 | +2.88 | +4.16 | +5.25 | +5.25 | +0.00 | held | — |
| NET | +2.63 | +2.80 | +3.99 | +3.52 | +3.40 | +0.00 | held | — |
| PANW | +2.62 | +1.34 | +0.35 | +1.13 | +1.35 | +0.00 | no_move | no gap at the open |
| Q | +2.62 | +3.58 | +3.66 | +4.16 | +4.09 | +0.00 | held | — |
| PLXS | +2.61 | +1.87 | +4.29 | +3.48 | +3.62 | +0.00 | no_move | no gap at the open |
| WGS | +2.60 | +3.27 | +0.66 | -1.54 | -1.63 | +100.00 | reverse | fading in progress; reversed |
| INTC | +2.58 | +3.68 | +6.73 | +7.74 | +7.89 | +0.00 | held | — |
| RKLB | +2.57 | +2.25 | +5.45 | +4.24 | +2.86 | +0.00 | held | — |
| GNRC | +2.54 | +2.87 | +2.54 | +3.83 | +3.86 | +0.00 | held | — |
| KKR | +2.54 | +0.99 | +2.51 | +3.37 | +3.33 | +0.00 | no_move | no gap at the open |
| NTRA | +2.53 | +2.52 | +0.59 | +0.73 | +0.46 | +81.75 | faded | fading in progress |
| HAFN | +2.52 | +1.97 | +2.74 | +4.27 | +4.38 | +0.00 | no_move | no gap at the open |
| PTEN | +2.51 | +3.34 | +3.44 | +3.13 | +3.60 | +0.00 | held | — |
| CAT | +2.47 | +2.56 | +3.42 | +4.30 | +4.21 | +0.00 | held | — |
| TXN | +2.46 | +2.60 | +3.68 | +4.81 | +4.72 | +0.00 | held | — |
| CYTK | +2.44 | +0.55 | +3.86 | +4.77 | +4.85 | +0.00 | no_move | no gap at the open |
| CLF | +2.43 | +2.24 | +0.42 | +1.35 | +1.54 | +31.25 | held | fading in progress |
| AEM | +2.42 | +0.96 | +1.30 | +0.83 | +1.15 | +0.00 | no_move | no gap at the open |
| SNPS | +2.41 | +3.10 | +3.48 | +4.74 | +4.79 | +0.00 | held | — |
| HLIT | +2.38 | +2.48 | +3.14 | +2.95 | +2.90 | +0.00 | held | — |
| AVT | +2.34 | +1.82 | +3.05 | +3.13 | +3.29 | +0.00 | no_move | no gap at the open |
| QCOM | +2.32 | +3.05 | +4.64 | +5.50 | +5.06 | +0.00 | held | — |
| JBL | +2.32 | +1.25 | +4.13 | +6.39 | +6.18 | +0.00 | no_move | no gap at the open |
| AZTA | +2.31 | +1.80 | +1.27 | +2.15 | +1.60 | +11.11 | no_move | no gap at the open |
| EXK | +2.25 | +1.16 | +5.26 | +4.56 | +4.81 | +0.00 | no_move | no gap at the open |
| WFC | +2.24 | +1.60 | +1.70 | +3.42 | +3.46 | +0.00 | no_move | no gap at the open |
| DHT | +2.20 | +3.80 | +3.22 | +3.12 | +2.85 | +25.00 | held | — |
| ATEN | +2.19 | +1.76 | +0.29 | +1.03 | +1.35 | +23.30 | no_move | no gap at the open |
| SSMR | +2.17 | +3.17 | +2.92 | +2.42 | +3.17 | +0.00 | held | — |
| NOW | +2.16 | +1.44 | +1.32 | +2.42 | +2.15 | +0.00 | no_move | no gap at the open |
| PLTR | +2.15 | +2.15 | +3.70 | +4.60 | +4.58 | +0.00 | held | — |
| AGLT | +2.14 | +0.00 | +6.23 | +19.94 | +20.62 | — | no_move | no gap at the open |
| VVVV | +2.13 | +2.36 | — | — | -4.41 | +100.00 | reverse | fading in progress; reversed |
| LMND | +2.12 | +1.96 | +3.59 | +4.20 | +3.44 | +0.00 | no_move | no gap at the open |
| GOOG | +2.10 | +2.06 | +3.68 | +4.55 | +4.60 | +0.00 | held | — |
| GOOGL | +2.09 | +1.91 | +3.64 | +4.48 | +4.50 | +0.00 | no_move | no gap at the open |
| KOD | +2.08 | +8.41 | +2.00 | +1.77 | +2.99 | +64.45 | faded | fading in progress |
| UPST | +2.07 | +0.85 | +5.55 | +4.74 | +4.92 | +0.00 | no_move | no gap at the open |
| EPD | +2.06 | +0.84 | +1.27 | +0.93 | +0.77 | +8.33 | no_move | no gap at the open |
| QXO | +2.06 | -0.20 | +1.57 | +1.67 | +2.35 | +100.00 | no_move | no gap at the open |
| CDNS | +2.04 | +3.65 | +4.07 | +5.13 | +5.19 | +0.00 | held | — |
| FTNT | +1.96 | +1.76 | +1.00 | +2.45 | +2.43 | +0.00 | no_move | no gap at the open |
| BLBD | +1.95 | +0.43 | +0.35 | +0.15 | +0.04 | +90.70 | no_move | no gap at the open |
| IBM | +1.95 | +0.70 | -0.97 | +0.61 | +0.71 | +0.00 | no_move | no gap at the open |
| AVGO | +1.93 | +2.56 | +6.02 | +5.41 | +5.69 | +0.00 | held | — |
| IBKR | +1.90 | +2.82 | +3.28 | +5.06 | +4.87 | +0.00 | held | — |
| FSLY | +1.87 | +1.93 | -0.08 | +0.46 | -0.03 | +100.00 | no_move | no gap at the open |
| CRL | +1.84 | +2.02 | +0.83 | +0.16 | -0.08 | +100.00 | reverse | fading in progress; reversed |
| NEM | +1.80 | +0.52 | +0.91 | +0.84 | +1.08 | +0.00 | no_move | no gap at the open |
| GS | +1.79 | +2.02 | +2.49 | +3.09 | +2.94 | +0.00 | held | — |
| SPCX | +1.75 | +0.91 | +2.34 | +1.90 | +1.98 | +0.00 | no_move | no gap at the open |
| BEAM | +1.75 | +4.20 | +5.59 | +6.57 | +5.77 | +0.00 | held | — |
| MS | +1.70 | +2.01 | +2.53 | +3.69 | +3.54 | +0.00 | held | — |
| BKV | +1.69 | +1.69 | +7.90 | +11.01 | +10.64 | +0.00 | no_move | no gap at the open |
| EMR | +1.68 | +1.35 | +2.12 | +1.47 | +1.28 | +5.19 | no_move | no gap at the open |
| RH | +1.68 | -0.36 | +2.00 | +1.61 | +1.51 | +100.00 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 8 (rows that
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
- scan_to_settle: 21 rows compared with the 08:00 ET scan, median drift 0.79pp, max 3.87pp, 6 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=1 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 11 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 2 | 0 | 42d | 0 | 0 |
| finland | 2 | 0 | 56d | 0 | 0 |
| france | 2 | 0 | 58d | 0 | 1 |
| germany | 4 | 0 | 43d | 0 | 1 |
| greece | 1 | 0 | 35d | 0 | 0 |
| italy | 4 | 0 | 85d | 0 | 0 |
| netherlands | 3 | 0 | 57d | 0 | 0 |
| norway | 1 | 0 | 931d | 0 | 0 |
| poland | 4 | 1 | 31d | 0 | 1 |
| sweden | 4 | 0 | 56d | 0 | 1 |
| uk | 3 | 0 | 84d | 1 | 1 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — PKN-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (PKN-C.WA) - a PERMANENT mapping gap, not a transient failure
  2. nasdaq_earnings_calendar — 2026-12-17: the earnings calendar did not answer

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-17 eu_rows=30 scan_matched=21 scan_to_settle_median_pp=0.7891112574061871 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=2`
