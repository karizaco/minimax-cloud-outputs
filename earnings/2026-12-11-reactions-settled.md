# Earnings reaction scanner — 2026-12-11 (EU settlement pass)

**DEGRADED 1 · EU/UK earnings-reaction settlement, 30 rows · US gap path is mid-session, not a settled close**

- Cron: `15 12 * * 1-5` America/New_York (weekdays, 12:15 ET)
- Fire time (ET): 2026-12-11 12:17:45 Fri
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
- morning_artifact: earnings/2026-12-11-reactions.md
- Status: `ok`

## TL;DR

- 30 EU/UK rows republished with their SETTLED close and move.
- 17 of them also appear in the 08:00 ET scan: the settled move
  differs from the scan move by a median of 1.78pp and a maximum of
  4.05pp; 12 of 17 rows moved more than 1pp
  between the scan and the close.
- Biggest settled EU/UK move: WIZZ (+8.70%, uk).
- 45 US names opened with a real gap; 17 have given back more than 25% of it, 8 more than half and 2 reversed outright (median give-back +1.54%, max +100.00%). Published as a PATH, not a close - the US session is open at 12:15 ET and the 16:00 bell is not read yet.

## EU/UK — Settled table

| Ticker | Market | Venue | Close | Chg % | Move @08:00 | Δ vs scan | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WIZZ | uk | LSE | 1225 | +8.70 | +5.28 | +3.42 | GBX | 4.5x | n/a | 1127.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | US line (OTC:WZZAF) | 2026-11-12 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| FIA1S | finland | OMXHEX | 6.275 | +8.66 | +5.63 | +3.03 | EUR | 3.7x | n/a | 5.78 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-27 (45d ago) | — | no catalyst lookup (outside the per-run budget) |
| KGN | poland | GPW | 100 | -7.92 | — | — | PLN | 3.6x | n/a | 108.60 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2023-09-12 (1186d ago) | — | no catalyst lookup (outside the per-run budget) |
| TGS | norway | OSL | 134.4 | -7.37 | -5.31 | -2.06 | NOK | 3.2x | n/a | 145.10 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | ADR (OTC:TGSGY) | 2026-10-22 (50d ago) | N | TGS announced the Walvis Basin multi-client 3D seismic survey offshore Namibia on 2026-12-10 (about 10,500 sq km, roughly 135 days, Ramform Hyperion, industry-funded) and on 2026-12-11 an offshore wind site characterisation contract in Europe (Ramform Vanguard, Q2 2027, about 50 days); no negative company announcement was found and the decline coincides with Brent falling 2% |
| RYA | ireland | EURONEXT | 27.35 | +7.34 | +4.83 | +2.51 | EUR | 5.9x | n/a | 25.48 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-02 (39d ago) | N | no fresh catalyst found - no company announcement in the last three days; the only recent company news is the 39 new Spain routes for summer 2027 with ticket prices set to rise, announced 2026-12-10, and the move tracks the airline complex after Brent fell 2% on the US House vote to curb the Iran war |
| AF | france | EURONEXT | 16.245 | +7.23 | +4.22 | +3.01 | EUR | 3.7x | n/a | 15.15 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-05 (36d ago) | — | no catalyst lookup (outside the per-run budget) |
| OKEA | norway | OSL | 44.85 | -7.14 | -5.28 | -1.86 | NOK | 4.4x | n/a | 48.30 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-03 (38d ago) | — | pending catalyst lookup |
| KRU | poland | GPW | 329.7 | +6.70 | +2.65 | +4.05 | PLN | 4.3x | n/a | 309.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-27 (45d ago) | — | no catalyst lookup (outside the per-run budget) |
| VAR | norway | OSL | 42.09 | -6.47 | -4.69 | -1.78 | NOK | 4.1x | n/a | 45.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | ADR (OTC:VARRY) | 2026-10-21 (51d ago) | N | no fresh catalyst found - no fresh company announcement today; the move follows the oil complex after Brent fell 2% to $88.38 on the US House vote to curb the Iran war, on top of the dry Anabelle well on 2026-12-08 where Var Energi is operator, and the EU approval of its BlueNord takeover on 2026-12-09 |
| BWE | norway | OSL | 48.65 | -6.44 | — | — | NOK | 3.2x | n/a | 52.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-29 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| ITH | uk | LSE | 227.2 | -6.27 | -4.85 | -1.42 | GBX | 3.4x | n/a | 242.40 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-19 (22d ago) | — | no catalyst lookup (outside the per-run budget) |
| MAU | france | EURONEXT | 6.115 | -5.78 | -5.39 | -0.39 | EUR | 3.9x | n/a | 6.49 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-08-06 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| GVS | italy | MIL | 6.32 | +5.69 | — | — | EUR | 4.0x | n/a | 5.98 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-11 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| FRAS | uk | LSE | 1030 | +5.64 | +5.03 | +0.61 | GBX | 4.0x | n/a | 975.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-12-10 (1d ago) | — | no catalyst lookup (outside the per-run budget) |
| DNORD | denmark | OMXCOP | 356.2 | -5.62 | -4.19 | -1.43 | DKK | 4.2x | n/a | 377.40 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-28 (44d ago) | N | A/S Motortramp is selling NORDEN shares pro rata under the company's ongoing buy-back programme to keep its just-under 32% stake, and NORDEN published weekly buy-back report announcement 288/2026 on 2026-12-11; the buy-back runs to 2027-02-04 for up to about USD15M of shares |
| INTEA_B | sweden | OMXSTO | 76.4 | +5.38 | — | — | SEK | 4.1x | n/a | 72.50 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-22 (50d ago) | — | pending catalyst lookup |
| OMV | austria | VIE | 66 | -5.38 | -4.01 | -1.37 | EUR | 3.9x | n/a | 69.75 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | ADR (OTC:OMVKY) | 2026-10-29 (43d ago) | N | no fresh catalyst found - the move tracks the oil complex after Brent fell 2% to $88.38 a barrel on the US House vote to curb the Iran war, and on 2026-12-11 Putin directed the confiscation of OMV's stakes in the Yuzhno Ruskoye field and the Akimov projects in the Russian Arctic; OMV also appointed a new chemicals board member effective 2027-02-01 |
| HBR | uk | LSE | 246 | -5.17 | — | — | GBX | 3.3x | n/a | 259.40 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-08-06 (127d ago) | — | no catalyst lookup (outside the per-run budget) |
| AGN | netherlands | EURONEXT | 7.448 | -5.05 | -4.33 | -0.72 | EUR | 3.7x | n/a | 7.84 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-08-20 (113d ago) | — | no catalyst lookup (outside the per-run budget) |
| NTG | denmark | OMXCOP | 325 | -4.97 | — | — | DKK | 2.6x | n/a | 342.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-09 (32d ago) | — | no catalyst lookup (outside the per-run budget) |
| VOLCAR_B | sweden | OMXSTO | 8.9 | -4.91 | -8.76 | +3.85 | SEK | 2.4x | n/a | 9.36 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-23 (49d ago) | N | no fresh catalyst found - no company announcement in the last three days; the session sits inside a broad risk-off selloff (Wall Street closed roughly 3% lower on AI-investment concerns and the Stockholm OMXS30 opened 1.9% down) on top of Volvo Cars' own overhang - a Q3 operating loss, 2,500 job cuts and November sales down 17% |
| MOH | greece | ATHEX | 53.2 | -4.74 | — | — | EUR | 1.9x | n/a | 55.85 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-24 (17d ago) | — | no catalyst lookup (outside the per-run budget) |
| VK | france | EURONEXT | 15.25 | -4.69 | — | — | EUR | 1.7x | n/a | 16.00 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GALP | portugal | EURONEXT | 17.965 | -4.67 | -3.95 | -0.72 | EUR | 3.8x | n/a | 18.84 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | US line (OTC:GLPEF) | 2026-10-26 (46d ago) | — | no catalyst lookup (outside the per-run budget) |
| ETE | greece | ATHEX | 16.45 | -4.61 | -4.29 | -0.32 | EUR | 2.2x | n/a | 17.25 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-03 (38d ago) | — | no catalyst lookup (outside the per-run budget) |
| VERT_B | sweden | OMXSTO | 73 | +4.58 | — | — | SEK | 3.0x | n/a | 69.80 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-21 (51d ago) | — | pending catalyst lookup |
| TTE | france | EURONEXT | 76.13 | -4.56 | — | — | EUR | 3.8x | n/a | 79.77 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-10-29 (43d ago) | — | pending catalyst lookup |
| DFDS | denmark | OMXCOP | 154.9 | -4.56 | — | — | DKK | 3.0x | n/a | 162.30 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-11 (30d ago) | — | no catalyst lookup (outside the per-run budget) |
| VWS | denmark | OMXCOP | 154.8 | -4.53 | — | — | DKK | 1.2x | n/a | 162.15 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-11 (30d ago) | — | pending catalyst lookup |
| PKN | poland | GPW | 112.74 | -4.21 | — | — | PLN | 2.1x | n/a | 117.70 | yahoo_chart_daily | 2026-12-10 | 2026-12-11 | settled | none | 2026-11-05 (36d ago) | — | no catalyst lookup (outside the per-run budget) |

## US gap path

- Read at 2026-12-11 12:18:02 EST from 5-minute bars (Yahoo chart API). The US cash session
  is OPEN at 12:15 ET, so this is a PATH - measured points along the session -
  and never a close. The 16:00 bell has NOT been read: the `Now %` column is a
  MID-SESSION SNAPSHOT (the last 5-minute bar at or before the read), and the path
  must be recomputed at the bell before it is read as the settled outcome.
- 73 of 73 US names from the 08:00 ET scan are measured here. The
  give-back is measured from the 09:30 OPEN, and `Pre-mkt % @08:00` is the gap the
  morning board published - the difference between that column and `09:30 %` is
  what was already gone BEFORE the bell.
- Of the 45 names that opened with a real gap (open move at or beyond
  the 2% noise band), 17 have given back more than
  25% of it, 8 more than half, and 2
  reversed outright. Median give-back +1.54%, max +100.00%.
- 28 names opened inside the noise band - no gap to give back - and
  are marked `no gap at the open`; their give-back cell is the helper's arithmetic,
  not a fade.
- The give-back is a DESCRIPTOR: no name is dropped or re-ranked for a high
  give-back. A name that faded out of the session may still be the morning move
  worth reviewing, so it stays published with its trajectory.

| Ticker | Pre-mkt % @08:00 | 09:30 % | 10:00 % | 12:00 % | Now % | Give-back % | Verdict | Note |
|---|---|---|---|---|---|---|---|---|
| SFIX | +17.12 | +19.59 | +39.41 | +44.60 | +47.97 | +0.00 | held | — |
| GME | -14.82 | -14.11 | -12.60 | -12.21 | -12.21 | +13.47 | held | — |
| PL | -14.24 | -10.28 | -14.81 | -7.45 | -4.38 | +57.39 | faded | fading in progress |
| RH | -10.34 | -7.28 | -12.64 | -17.35 | -17.64 | +0.00 | held | — |
| MITK | +8.25 | +8.48 | -0.06 | -0.48 | -1.93 | +100.00 | reverse | fading in progress; reversed |
| NAT | -6.86 | -7.62 | -8.86 | -8.38 | -8.03 | +0.00 | held | — |
| IOND | +6.23 | +0.51 | -6.20 | -5.48 | -5.48 | +100.00 | no_move | no gap at the open |
| PFG | -5.97 | -3.14 | -5.77 | -5.57 | -6.30 | +0.00 | held | — |
| TRLV | +5.96 | +6.07 | +6.76 | +6.76 | +5.96 | +1.81 | held | — |
| RY | +5.74 | +0.27 | -0.57 | +0.35 | +0.52 | +0.00 | no_move | no gap at the open |
| JBLU | +5.62 | +7.50 | +8.28 | +15.00 | +15.16 | +0.00 | held | — |
| DELL | -5.40 | -8.41 | -8.52 | -6.69 | -6.91 | +17.84 | held | — |
| UAL | +5.13 | +5.01 | +7.68 | +11.03 | +11.24 | +0.00 | held | — |
| APP | +4.71 | +3.15 | +0.88 | +2.66 | +2.17 | +31.11 | held | fading in progress |
| NET | +4.26 | +3.21 | -1.25 | -1.61 | -1.86 | +100.00 | reverse | fading in progress; reversed |
| MPC | -3.69 | -2.32 | -4.32 | -3.32 | -2.99 | +0.00 | held | — |
| RCL | +3.62 | +4.00 | +3.47 | +3.09 | +2.96 | +26.00 | held | fading in progress |
| VLO | -3.61 | -2.91 | -4.59 | -3.68 | -3.52 | +0.00 | held | — |
| HYMC | +3.54 | +2.84 | -0.30 | +4.50 | +3.91 | +0.00 | held | — |
| ABNB | +3.49 | +2.78 | +2.30 | +3.23 | +3.22 | +0.00 | held | — |
| CNQ | -3.41 | -3.30 | -4.89 | -4.01 | -4.10 | +0.00 | held | — |
| TTE | -3.27 | -3.38 | -4.44 | -4.26 | -4.29 | +0.00 | held | — |
| ELE | +3.25 | +2.02 | +0.36 | +2.17 | +1.52 | +24.75 | held | — |
| AU | +3.24 | +3.51 | +0.40 | +2.28 | +2.07 | +41.03 | held | fading in progress |
| WMB | -3.08 | -2.40 | -2.55 | -1.87 | -1.78 | +25.83 | held | fading in progress |
| COP | -3.07 | -4.56 | -5.07 | -4.39 | -4.49 | +1.54 | held | — |
| EOG | -2.99 | -4.86 | -5.63 | -4.72 | -4.98 | +0.00 | held | — |
| PPTA | +2.99 | +3.47 | -2.59 | +3.56 | +2.93 | +15.56 | held | — |
| SU | -2.99 | -3.56 | -5.34 | -5.04 | -5.31 | +0.00 | held | — |
| XOM | -2.95 | -4.04 | -4.99 | -5.20 | -5.16 | +0.00 | held | — |
| MU | +2.94 | +2.55 | +1.67 | +6.72 | +6.78 | +0.00 | held | — |
| EGO | +2.93 | +2.04 | -0.68 | +3.23 | +2.91 | +0.00 | held | — |
| AEM | +2.80 | +2.49 | -0.85 | +1.50 | +1.44 | +42.17 | held | fading in progress |
| VKTX | -2.78 | -4.26 | +0.27 | -0.72 | -0.59 | +86.15 | faded | fading in progress |
| CVX | -2.78 | -4.18 | -5.04 | -5.06 | -5.15 | +0.00 | held | — |
| EXK | +2.77 | +2.19 | -2.99 | +1.17 | +0.73 | +66.67 | faded | fading in progress |
| SA | +2.76 | +2.01 | -3.14 | +1.64 | +1.45 | +27.86 | held | fading in progress |
| WPM | +2.75 | +2.12 | -1.74 | +1.00 | +1.09 | +48.58 | held | fading in progress |
| PRU | +2.71 | -0.99 | -1.80 | -1.87 | -2.19 | +0.00 | no_move | no gap at the open |
| GLXY | +2.61 | +1.40 | -6.72 | -5.02 | -5.02 | +100.00 | no_move | no gap at the open |
| AG | +2.57 | +2.36 | -1.82 | +1.41 | +1.04 | +55.93 | faded | fading in progress |
| CEG | +2.50 | +1.68 | -2.33 | -1.04 | -1.27 | +100.00 | no_move | no gap at the open |
| PSX | -2.50 | -3.32 | -4.82 | -4.15 | -4.04 | +0.00 | held | — |
| EQX | +2.43 | +2.33 | -0.95 | +1.38 | +0.90 | +61.37 | faded | fading in progress |
| LBRT | -2.43 | -3.86 | -7.13 | -4.09 | -4.70 | +0.00 | held | — |
| CDE | +2.38 | +2.62 | -2.22 | +1.47 | +1.24 | +52.67 | faded | fading in progress |
| NEM | +2.38 | +2.35 | -0.47 | +1.25 | +1.19 | +49.36 | held | fading in progress |
| MARA | +2.36 | +0.98 | -7.11 | -7.28 | -7.38 | +100.00 | no_move | no gap at the open |
| SKE | +2.33 | +1.70 | -2.47 | +0.56 | +0.54 | +68.24 | no_move | no gap at the open |
| XRAY | +2.31 | +0.13 | +2.44 | +4.36 | +3.65 | +0.00 | no_move | no gap at the open |
| AAON | -2.30 | +1.21 | +0.96 | +4.87 | +4.80 | +0.00 | no_move | no gap at the open |
| RACE | +2.26 | +1.95 | +2.56 | +2.54 | +2.47 | +0.00 | no_move | no gap at the open |
| KLAC | +2.26 | +1.83 | +0.62 | +4.25 | +4.20 | +0.00 | no_move | no gap at the open |
| NWL | +2.23 | -0.18 | -0.36 | +1.88 | +1.70 | +100.00 | no_move | no gap at the open |
| UEC | +2.18 | +0.99 | +0.94 | +0.10 | +3.07 | +0.00 | no_move | no gap at the open |
| APLD | +2.15 | +0.69 | -8.08 | -5.41 | -5.84 | +100.00 | no_move | no gap at the open |
| WHR | +2.10 | +3.32 | +2.34 | +3.71 | +3.37 | +0.00 | held | — |
| VICR | +2.07 | +1.50 | -1.98 | +1.93 | +1.64 | +0.00 | no_move | no gap at the open |
| HL | +2.06 | +1.62 | -3.12 | +0.36 | +0.00 | +100.00 | no_move | no gap at the open |
| STRL | +1.98 | +1.77 | -1.73 | +3.45 | +3.41 | +0.00 | no_move | no gap at the open |
| ASST | -1.97 | -1.61 | -7.56 | -5.94 | -6.26 | +0.00 | no_move | no gap at the open |
| SNDK | +1.97 | +1.36 | -2.96 | +0.85 | +0.47 | +65.44 | no_move | no gap at the open |
| GOOGL | -1.83 | -1.78 | -3.43 | -1.40 | -1.25 | +29.78 | no_move | no gap at the open |
| UCTT | +1.79 | +1.67 | +0.36 | +4.77 | +4.75 | +0.00 | no_move | no gap at the open |
| GOOG | -1.78 | -2.00 | -3.23 | -1.50 | -1.32 | +34.00 | held | fading in progress |
| COF | +1.75 | -0.14 | +0.63 | +0.83 | +0.42 | +100.00 | no_move | no gap at the open |
| QXO | +1.72 | +2.93 | +3.32 | +6.85 | +6.38 | +0.00 | held | — |
| NEXA | +1.72 | +1.62 | +0.51 | +3.04 | +2.74 | +0.00 | no_move | no gap at the open |
| INIO | +1.70 | +0.00 | -1.86 | -0.08 | -0.31 | — | no_move | no gap at the open |
| TGB | +1.70 | +0.51 | -1.53 | +2.12 | +1.87 | +0.00 | no_move | no gap at the open |
| EROC | +1.69 | +1.69 | -0.46 | +2.00 | +0.85 | +49.70 | no_move | no gap at the open |
| WULF | +1.60 | +0.39 | -8.97 | -5.91 | -6.52 | +100.00 | no_move | no gap at the open |
| SPGI | +1.59 | -0.41 | -0.08 | +0.43 | +0.37 | +100.00 | no_move | no gap at the open |

## Source health

- scanner_calls: 36 | scanner_errors: 0
- pipeline_version: 2026-12-09.1
- eu_venue_duplicates_dropped: 9 (rows that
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
- scan_to_settle: 17 rows compared with the 08:00 ET scan, median drift 1.78pp, max 4.05pp, 12 rows more than 1pp apart
- reference_close (screener vs Yahoo, resolved BEFORE the table was built): agree=30 mismatch=0 unverified=1 stale_reference=0
- rows_dropped_stale_ref: 0 | rows_dropped_unresolved_ref: 1
- earnings_field_stale_rows: 0 (the bulk earnings calendar reaches the US only, and this artifact publishes no US row, so the screener's own field is the only source for its dates - a stale date here is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 30. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags. This pass publishes the EU/UK rows only, so its dates come from the researched catalog and the screener's field; no bulk calendar or ASX feed reaches a European venue - each bulk feed is consulted only for its own market.
- catalyst_budget: 0 US + 0 EU + 0 AU + 0 APAC/Gulf = 0 lookups - the settlement pass performs NO new catalyst lookups (no research happens in this slot); every catalyst cell is merged from the 08:00 ET run's catalog, and a row may only use a catalog entry from its OWN region.
- earnings_tiers: fresh=0 near=1 (fresh = the row's earnings event is dated on the session that just settled, near = the previous session; measured over THIS table's rows - the 08:00 scan ranks the US rows by the same key)
- earnings_date_quality: 0 of 13 markets that publish rows here publish a FRESH earnings date (median age <= 14d); `us` and `au` publish 0 rows BY DESIGN (the US session is open at 12:15 ET and the AU rows belong to the 08:00 scan), not by a failed scan. The table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| austria | 1 | 0 | 43d | 0 | 0 |
| denmark | 4 | 0 | 32d | 0 | 2 |
| finland | 1 | 0 | 45d | 0 | 0 |
| france | 4 | 1 | 43d | 0 | 0 |
| greece | 2 | 0 | 38d | 0 | 1 |
| ireland | 1 | 0 | 39d | 0 | 0 |
| italy | 1 | 0 | 30d | 0 | 1 |
| netherlands | 1 | 0 | 113d | 0 | 0 |
| norway | 4 | 0 | 50d | 0 | 0 |
| poland | 3 | 0 | 45d | 0 | 0 |
| portugal | 1 | 0 | 46d | 0 | 0 |
| sweden | 3 | 0 | 50d | 0 | 0 |
| uk | 4 | 0 | 29d | 1 | 3 |
| us | 0 | 0 | n/a | 0 | 0 |
- yahoo_calls: 31 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- us_gap_path: 73 of 73 names measured from 5-minute bars; the `Now %` mark is a mid-session snapshot at 2026-12-11 12:18:02 EST, the 16:00 bell was NOT read; the give-back is measured from the 09:30 open, and the 28 names that opened inside the 2% noise band carry no gap to give back
- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. yahoo_chart_api.symbol_missing — KGH-C.WA: Yahoo has no such symbol (HTTP 404) and no other spelling of this company resolved (KGH-C.WA) - a PERMANENT mapping gap, not a transient failure

## Audit line

`earnings-reaction mode=settle target=earnings-reactions:2026-12-11 eu_rows=30 scan_matched=17 scan_to_settle_median_pp=1.7766666666666593 catalyst_lookups=16 rows_dropped_stale_ref=0 degraded_sources=1`
