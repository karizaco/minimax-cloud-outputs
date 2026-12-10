# Earnings reaction scanner — 2026-12-10 (EU settlement pass)

**OK · EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session; the 16:00 bell is not read yet**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-10 12:17:50 Thu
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
- morning_artifact: earnings/2026-12-10-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 16 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.08pp and a maximum of
  8.72pp; 8 of 16 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: GIL (-13.42%, germany).
- 61 US names opened with a real gap; 10 have given back more than 25% of it, 7 more than half and 4 reversed outright (median give-back +0.00%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GIL | germany | XETR | 25.8 | -13.42 | -4.70 | -8.72 | EUR | 4.3x | n/a | 29.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SF | sweden | OMXSTO | 7.485 | +9.03 | +10.42 | -1.39 | SEK | 4.3x | n/a | 6.87 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-10-23 (48d ago) | N | Divestment of the North American games portfolio to Embracer's DECA Games for SEK311m (about $30m) plus a strategic review; CEO Marcus Jacobs to concentrate resources on six core franchises and cut debt; special call 2026-12-10 |
| OVS | italy | MIL | 5.525 | -7.69 | -6.93 | -0.76 | EUR | 5.3x | n/a | 5.99 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-09-23 (78d ago) | — | no catalyst lookup (outside the per-run budget) |
| MSON_B | sweden | OMXSTO | 10.6 | +7.51 | — | — | SEK | 5.2x | n/a | 9.86 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-10-22 (49d ago) | — | pending catalyst lookup |
| AKER | norway | OSL | 981 | -7.45 | -5.09 | -2.36 | NOK | 4.9x | n/a | 1060.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | US line (OTC:AKAAF) | 2022-08-17 (1576d ago) | — | pending catalyst lookup |
| SYSR | sweden | OMXSTO | 80.2 | -6.85 | — | — | SEK | 4.0x | n/a | 86.10 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-12-10 (0d ago) | — | no catalyst lookup (outside the per-run budget) |
| BFG | italy | MIL | 8.4 | +6.60 | +5.84 | +0.76 | EUR | 3.4x | n/a | 7.88 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| XVIVO | sweden | OMXSTO | 195 | -6.16 | -5.73 | -0.43 | SEK | 3.1x | n/a | 207.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-10-22 (49d ago) | N | New public short seller Newtyn Management entered the Swedish short-position register on 2026-12-10; six short sellers now and 8.93% of capital shorted; no company announcement |
| VWS | denmark | OMXCOP | 162.15 | +6.12 | — | — | DKK | 1.7x | n/a | 152.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-11 (29d ago) | — | pending catalyst lookup |
| SENSO | finland | OMXHEX | 25 | -5.87 | — | — | EUR | 1.6x | n/a | 26.56 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-09-03 (98d ago) | — | no catalyst lookup (outside the per-run budget) |
| TEMN | switzerland | SIX | 72.05 | -5.82 | — | — | CHF | 3.4x | n/a | 76.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-10-27 (44d ago) | — | pending catalyst lookup |
| INVP | uk | LSE | 550.5 | -5.66 | -4.20 | -1.46 | GBX | 3.3x | n/a | 583.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-19 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| CHG | uk | LSE | 628 | +5.55 | — | — | GBX | 2.3x | n/a | 595.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-12-08 (2d ago) | — | no catalyst lookup (outside the per-run budget) |
| NEM | germany | XETR | 52.1 | -5.53 | — | — | EUR | 2.0x | n/a | 55.15 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-05 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| KGH | poland | GPW | 235.75 | -5.32 | — | — | PLN | 1.6x | n/a | 249.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-17 (23d ago) | — | no catalyst lookup (outside the per-run budget) |
| PUUILO | finland | OMXHEX | 17.48 | +5.30 | +4.22 | +1.08 | EUR | 3.8x | n/a | 16.60 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-09-10 (91d ago) | — | no catalyst lookup (outside the per-run budget) |
| FRAS | uk | LSE | 975 | +5.18 | +6.74 | -1.56 | GBX | 4.6x | n/a | 927.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-12-10 (0d ago) | Y | H1 FY2027 results (reported 2026-12-10): revenue +6.2% at GBP2.70bn for the 26 weeks to Oct 25 and adjusted PBT GBP380.7m +30.9%; FY2027 adjusted pretax profit guidance reinstated at GBP600m-GBP650m vs GBP538m made last financial year; Hugo Boss consolidated from Oct 23 and Panmure Liberum appointed for up to GBP33.3m of buybacks |
| LXS | germany | XETR | 11.25 | -5.14 | -3.46 | -1.68 | EUR | 2.2x | n/a | 11.86 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-05 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| WPP | uk | LSE | 411.5 | -5.10 | — | — | GBX | 2.9x | n/a | 433.60 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | ADR (NYSE:WPP) | 2026-08-06 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| NEX | france | EURONEXT | 103.6 | +5.07 | +4.26 | +0.81 | EUR | 1.5x | n/a | 98.60 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-07-29 (134d ago) | — | pending catalyst lookup |
| AZE | belgium | EURONEXT | 11.8 | -5.07 | — | — | EUR | 4.1x | n/a | 12.43 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-07-30 (133d ago) | — | pending catalyst lookup |
| SLR | spain | BME | 14.31 | +4.91 | — | — | EUR | 1.9x | n/a | 13.64 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-19 (21d ago) | — | no catalyst lookup (outside the per-run budget) |
| MDV | poland | GPW | 119.15 | -4.68 | -3.60 | -1.08 | PLN | 1.6x | n/a | 125.00 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-27 (13d ago) | — | no catalyst lookup (outside the per-run budget) |
| NCOD | norway | OSL | 20.5 | -4.65 | -3.72 | -0.93 | NOK | 1.7x | n/a | 21.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2025-02-13 (665d ago) | — | no catalyst lookup (outside the per-run budget) |
| DAE | switzerland | SIX | 124.2 | -4.61 | -3.99 | -0.62 | CHF | 4.0x | n/a | 130.20 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-07-23 (140d ago) | — | pending catalyst lookup |
| TEP | france | EURONEXT | 62.98 | -4.40 | — | — | EUR | 2.0x | n/a | 65.88 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-07-30 (133d ago) | — | no catalyst lookup (outside the per-run budget) |
| NANO | france | EURONEXT | 27.3 | -4.21 | — | — | EUR | 1.2x | n/a | 28.50 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | US line (NASDAQ:NA) | 2026-09-24 (77d ago) | — | no catalyst lookup (outside the per-run budget) |
| PGE | poland | GPW | 16 | -4.19 | -3.53 | -0.66 | PLN | 1.7x | n/a | 16.70 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-24 (16d ago) | — | no catalyst lookup (outside the per-run budget) |
| IQMX | finland | OMXHEX | 7.95 | +4.13 | — | — | EUR | 0.7x | n/a | 7.63 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-05 (35d ago) | — | no catalyst lookup (outside the per-run budget) |
| ATS | austria | VIE | 106 | +4.13 | +4.32 | -0.19 | EUR | 0.8x | n/a | 101.80 | yahoo_chart_daily | 2026-12-09 | 2026-12-10 | settled | none | 2026-11-05 (35d ago) | N | Long-term agreement with a major US hyperscaler to invest more than $400M in AT&S IC substrate capacity at Kulim and Chongqing, with access to Leoben capacity and a seven-year purchase commitment; announced 2026-12-10 |

## US gap path

- Read at 2026-12-10 12:19:04 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 81 of 81 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 61 names that opened with a real gap (open move at or beyond
  the 2% noise band), 10 have given back more than
  25% of it, 7 more than half, and 4
  reversed outright. Median give-back +0.00%, max +100.00%.
- 20 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| AGXI | +69.23 | +69.26 | +29.35 | +8.49 | +7.02 | +89.86 | faded | fading in progress |
| VNDA | +39.11 | +39.58 | +30.89 | +34.43 | +32.82 | +17.08 | held | — |
| MEI | -29.89 | -33.63 | -51.38 | -54.23 | -54.97 | +0.00 | held | — |
| OXM | -18.12 | -10.44 | -6.21 | +2.21 | +2.35 | +100.00 | reverse | fading in progress; reversed |
| LAES | +17.97 | +14.38 | +26.47 | +18.95 | +16.67 | +0.00 | held | — |
| ACIU | +17.56 | +12.20 | +3.87 | -2.92 | -3.41 | +100.00 | reverse | fading in progress; reversed |
| BIRK | -14.37 | -15.17 | -19.42 | -21.78 | -21.92 | +0.00 | held | — |
| COTY | -7.37 | -8.76 | -10.71 | -11.98 | -12.43 | +0.00 | held | — |
| CIEN | -7.00 | -6.53 | -7.94 | -11.02 | -11.16 | +0.00 | held | — |
| GLUE | +6.93 | +5.18 | +16.67 | +16.15 | +15.84 | +0.00 | held | — |
| ROMA | -6.36 | -7.89 | -1.32 | — | +2.08 | +100.00 | reverse | fading in progress; reversed |
| ADBE | -5.79 | -4.99 | -2.01 | -3.20 | -3.70 | +25.85 | held | fading in progress |
| AUGO | -5.62 | -3.51 | -5.02 | -7.58 | -7.01 | +0.00 | held | — |
| SYM | -5.06 | -6.57 | -6.63 | -7.53 | -7.64 | +0.00 | held | — |
| ASST | -4.94 | -2.79 | -3.99 | -7.60 | -7.32 | +0.00 | held | — |
| MSTR | -3.50 | -3.42 | -3.84 | -7.35 | -7.53 | +0.00 | held | — |
| HYMC | -3.29 | -2.19 | -4.14 | -5.29 | -5.72 | +0.00 | held | — |
| FIG | -3.23 | -5.39 | -5.04 | -5.57 | -6.54 | +0.00 | held | — |
| CLSK | -3.19 | -3.19 | -0.38 | -2.44 | -2.81 | +11.91 | held | — |
| CHRN | -3.15 | -2.93 | +4.88 | +1.41 | +1.30 | +100.00 | reverse | fading in progress; reversed |
| MARA | -3.08 | -3.26 | +0.36 | -3.80 | -4.26 | +0.00 | held | — |
| AYA | -3.05 | -3.25 | -4.61 | -5.97 | -6.03 | +0.00 | held | — |
| CRWV | -2.96 | -3.66 | +0.04 | -2.67 | -3.32 | +9.29 | held | — |
| AEHR | -2.96 | -3.09 | +1.14 | -2.41 | -1.80 | +41.75 | held | fading in progress |
| ALM | -2.91 | -2.58 | -0.65 | -3.36 | -3.55 | +0.00 | held | — |
| CORZ | -2.87 | -2.87 | +1.73 | -2.03 | -2.96 | +0.00 | held | — |
| NBIS | -2.83 | -3.66 | -1.46 | -6.47 | -6.75 | +0.00 | held | — |
| EXK | -2.83 | -2.83 | -4.04 | -5.59 | -5.73 | +0.00 | held | — |
| IREN | -2.81 | -3.29 | +0.14 | -0.49 | -1.41 | +57.14 | faded | fading in progress |
| AAOI | -2.76 | -2.59 | +1.24 | -3.78 | -3.92 | +0.00 | held | — |
| CIFR | -2.65 | -1.99 | +5.03 | +0.79 | -0.41 | +79.40 | no_move | no gap at the open |
| INTC | -2.58 | -3.11 | -2.59 | -5.32 | -5.31 | +0.00 | held | — |
| BMNR | -2.54 | -3.12 | -4.00 | -5.76 | -5.72 | +0.00 | held | — |
| SSRM | -2.48 | -2.44 | -3.23 | -4.62 | -4.39 | +0.00 | held | — |
| DYN | -2.46 | -1.50 | +0.43 | +2.35 | +1.71 | +100.00 | no_move | no gap at the open |
| SNDK | -2.45 | -2.23 | -0.01 | -5.12 | -5.20 | +0.00 | held | — |
| COIN | -2.45 | -2.76 | -1.97 | -6.00 | -6.79 | +0.00 | held | — |
| WOLF | -2.45 | -4.54 | -0.69 | -3.78 | -4.11 | +9.47 | held | — |
| AMAT | -2.39 | -3.35 | -1.71 | -6.21 | -5.93 | +0.00 | held | — |
| PPTA | -2.38 | -2.16 | -4.45 | -4.21 | -4.83 | +0.00 | held | — |
| AMD | -2.36 | -1.88 | +1.02 | -4.59 | -4.41 | +0.00 | no_move | no gap at the open |
| RVMD | -2.34 | -0.79 | -1.91 | -1.10 | -1.52 | +0.00 | no_move | no gap at the open |
| UCTT | -2.33 | -3.20 | -0.22 | -2.83 | -3.45 | +0.00 | held | — |
| LIME | +2.33 | -0.69 | +0.57 | -0.69 | -0.57 | +17.39 | no_move | no gap at the open |
| MAAS | -2.31 | +1.41 | +0.54 | +3.89 | +2.62 | +0.00 | no_move | no gap at the open |
| LRCX | -2.28 | -3.04 | -0.20 | -4.69 | -4.29 | +0.00 | held | — |
| RIOT | -2.28 | -2.65 | -0.53 | -4.34 | -5.30 | +0.00 | held | — |
| GLW | -2.28 | -2.07 | -1.99 | -6.28 | -6.05 | +0.00 | held | — |
| WULF | -2.26 | -3.66 | -0.71 | -3.57 | -4.83 | +0.00 | held | — |
| ABSI | -2.26 | -1.79 | +1.32 | +0.56 | +0.19 | +100.00 | no_move | no gap at the open |
| HOOD | -2.25 | -1.78 | -1.14 | -4.34 | -4.90 | +0.00 | no_move | no gap at the open |
| WDC | -2.23 | -2.40 | +0.58 | -2.45 | -2.47 | +0.00 | held | — |
| AVGO | +2.17 | +4.49 | +8.17 | +3.26 | +3.30 | +26.50 | held | fading in progress |
| BLSH | -2.17 | -2.22 | -2.17 | -4.61 | -6.00 | +0.00 | held | — |
| ANT | +2.15 | +1.44 | +4.07 | +1.62 | +2.02 | +0.00 | no_move | no gap at the open |
| STX | -2.14 | -2.70 | +0.60 | -2.31 | -2.25 | +16.67 | held | — |
| NEM | -2.12 | -1.68 | -3.16 | -4.76 | -4.55 | +0.00 | no_move | no gap at the open |
| CAMT | -2.11 | -3.47 | -0.70 | -3.26 | -2.83 | +18.44 | held | — |
| FLNC | -2.10 | -2.65 | -2.19 | -5.48 | -6.30 | +0.00 | held | — |
| KLAC | -2.05 | -2.48 | -0.31 | -3.64 | -3.53 | +0.00 | held | — |
| MPWR | -2.05 | -2.31 | -1.38 | -3.43 | -3.26 | +0.00 | held | — |
| CBRS | -2.05 | -2.05 | +1.02 | -0.68 | -0.82 | +60.00 | faded | fading in progress |
| QCOM | -2.04 | -2.61 | -1.43 | -3.82 | -3.96 | +0.00 | held | — |
| TTMI | -2.02 | -2.93 | -0.69 | -2.98 | -3.31 | +0.00 | held | — |
| RACE | -2.01 | -1.91 | -1.79 | -2.44 | -2.57 | +0.00 | no_move | no gap at the open |
| MRVL | -2.00 | -1.31 | +0.91 | -3.05 | -2.97 | +0.00 | no_move | no gap at the open |
| SITM | -1.96 | -1.89 | -0.14 | -2.36 | -2.47 | +0.00 | no_move | no gap at the open |
| EROC | -1.96 | -2.22 | -4.71 | -6.01 | -4.18 | +0.00 | held | — |
| MXL | -1.94 | -1.90 | +0.43 | -3.41 | -3.61 | +0.00 | no_move | no gap at the open |
| KRMN | +1.91 | +1.56 | +2.38 | +6.81 | +5.37 | +0.00 | no_move | no gap at the open |
| MU | -1.89 | -1.67 | +4.10 | +0.04 | -0.06 | +96.41 | no_move | no gap at the open |
| HCA | +1.86 | -0.96 | -0.59 | +0.07 | -0.08 | +91.67 | no_move | no gap at the open |
| GLXY | -1.85 | -3.01 | -0.83 | -4.36 | -5.19 | +0.00 | held | — |
| AGLT | +1.85 | -1.65 | -2.88 | -0.34 | -0.05 | +96.97 | no_move | no gap at the open |
| AEM | -1.82 | -2.23 | -4.46 | -5.95 | -6.02 | +0.00 | held | — |
| VAC | +1.80 | +2.76 | +5.25 | +3.61 | +3.27 | +0.00 | held | — |
| LITE | -1.80 | -1.24 | +1.32 | -2.23 | -2.05 | +0.00 | no_move | no gap at the open |
| TEAM | -1.77 | -1.19 | -2.31 | -3.81 | -4.13 | +0.00 | no_move | no gap at the open |
| RMBS | -1.76 | -2.73 | -1.26 | -4.08 | -3.51 | +0.00 | held | — |
| MCHP | -1.76 | -2.48 | -2.12 | -4.01 | -4.06 | +0.00 | held | — |
| INOD | -1.73 | -3.13 | -2.25 | -3.65 | -4.65 | +0.00 | held | — |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 5 (rows that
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
- scan_to_settle: 16 rows compared with the 08:00 ET scan, median drift 1.08pp, max 8.72pp, 8 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=0 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 0
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 1, calendar 0, asx 0, screener 29. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=2 near=0 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 1 | 0 | 35d | 0 | 0 |
| belgium | 1 | 0 | 133d | 0 | 0 |
| denmark | 1 | 0 | 29d | 0 | 1 |
| finland | 3 | 0 | 91d | 0 | 0 |
| france | 3 | 0 | 133d | 0 | 0 |
| germany | 3 | 1 | 35d | 0 | 0 |
| italy | 2 | 1 | 78d | 0 | 0 |
| norway | 2 | 0 | 1576d | 0 | 0 |
| poland | 3 | 0 | 16d | 0 | 3 |
| spain | 1 | 0 | 21d | 0 | 1 |
| sweden | 4 | 0 | 49d | 1 | 1 |
| switzerland | 2 | 0 | 140d | 0 | 0 |
| uk | 4 | 0 | 21d | 2 | 3 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 30 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- us_gap_path: 81 US names measured from 5-minute bars (Yahoo chart API) at 2026-12-10 12:19:04 EST - a PATH read, not a settle; the 16:00 bell was not read.
- degraded_sources: 0
  (none - every source answered for every published row)

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-10 eu_rows=30 scan_matched=16 scan_to_settle_median_pp=1.0799999999999952 catalyst_lookups=17 rows_dropped_stale_ref=0 degraded_sources=0`
