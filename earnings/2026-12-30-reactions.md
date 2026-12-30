# Earnings reaction scanner — 2026-12-30

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-30 08:08:17 Wed
- Run type: `scheduled_scan`
- Source: TradingView public screener (`scanner.tradingview.com/<market>/scan`);
  Yahoo chart API as the independent reference-close source.
- Method: 6 passes (US top-200 mcap, US prior-session movers, US pre-market gaps,
  EU/UK movers, ASX movers, APAC/Gulf movers). Volume floor 10,000 on every session-volume
  pass; Pass B2 floors PRE-market volume at 10,000 shares; `country` filter for
  primary listings; exchange drop-list applied.
- artifact_contract: REACTION_ARTIFACT_V3
- settlement_state: every foreign row carries a `Settle` cell - `live` when the row's
  session bar is an in-progress bar, `settled` when it is a completed session. The
  EU/UK session is still OPEN at the 08:00 ET fire (it closes 11:30 ET in winter), so
  its rows read `live`: the move is a mid-session snapshot, not the session's result.
- ref_close_source: yahoo_chart_daily (Yahoo Finance daily chart bars; the base
  every published row is measured against)
- Status: `degraded`

## TL;DR

- 0 AMC reactions, 24 pre-market gaps, 110 without extended-hours data; 17 EU/UK and 4 ASX movers, 17 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 4 names (4 up, 0 down); 1 were already a Pass A/B row and are recorded as dedupes, and 3 reached a table.
- Biggest US extended-hours move: JLHL PRE_GAP (36.11%).
- Biggest EU/UK move: ENEA (-21.83%, sweden).
- Biggest ASX move: CNI (-7.32%).
- Biggest APAC/Gulf move: NVD (+31.25%, thailand).
- 0 of the 17 EU/UK rows are SETTLED and 17 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 39 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 18 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  JLHL — +36.11%, 13.77% mean absolute daily move over the last 20 completed sessions, 2.6x that average, reference close 10.62 dated 2026-12-28, US access: US-listed, the move now (+36.11%) is larger than the move it follows (+1.69%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  RS1 — -7.65%, 0.83% mean absolute daily move over the last 20 completed sessions, 9.2x that average, reference close 804.00 dated 2026-12-29, US access: none, the move now (-7.65%) is larger than the move it follows (+0.44%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  CNI — -7.32%, 2.55% mean absolute daily move over the last 20 completed sessions, 2.9x that average, reference close 1.23 dated 2026-12-28, US access: none, the move now (-7.32%) is larger than the move it follows (+1.24%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JLHL | NASDAQ | 10.8 | 1.69 | 36.11 | — | 2.6x | n/a | 10.62 | yahoo_chart_daily | 2026-12-28 | US-listed | — | PRE_GAP | N | no fresh catalyst found - the nearest fresh item is parent Zijin Mining's Julong mining-area resource and reserve filing (2026-12-23, covered 2026-12-28); no item explains the +39.35% pre-market gap |
| CYPH | NASDAQ | 16.05 | 16.90 | 11.09 | — | 1.2x | n/a | 13.73 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-16 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SHAZ | NASDAQ | 30.51 | -3.36 | 9.44 | — | 1.6x | n/a | 31.57 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-16 (44d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRML | NASDAQ | 4.18 | 19.09 | 5.74 | — | 0.7x | n/a | 3.51 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-09-25 (96d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RPD | NASDAQ | 22.76 | 5.71 | 4.66 | — | 1.0x | n/a | 21.53 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-04 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AKAM | NASDAQ | 122 | 4.02 | 3.89 | — | 1.6x | n/a | 117.29 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-05 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| S | NYSE | 36.58 | 5.02 | 3.77 | — | 1.2x | n/a | 34.83 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-12-03 (27d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OKTA | NASDAQ | 242.5 | 4.99 | 3.76 | — | 1.1x | n/a | 230.97 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-12-01 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 149.42 | 3.96 | 3.43 | — | 0.7x | n/a | 143.73 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-30 (30d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | 263.13 | 1.48 | 3.32 | — | 1.0x | n/a | 259.28 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-23 (37d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PANW | NASDAQ | 507.71 | 1.52 | 3.07 | — | 1.2x | n/a | 500.11 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-18 (42d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 12.75 | -4.06 | 3.06 | — | 0.8x | n/a | 13.29 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-10 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FTNT | NASDAQ | 208.01 | 2.57 | 2.88 | — | 0.8x | n/a | 202.79 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-10-28 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IONQ | NYSE | 32.05 | 8.39 | 2.81 | — | 0.5x | n/a | 29.57 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-05 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OLED | NASDAQ | 74.27 | -3.31 | 2.77 | — | 1.2x | n/a | 76.81 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-10-28 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BCO | NYSE | 133.67 | 5.00 | 2.54 | — | 1.5x | n/a | 127.30 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-04 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NET | NYSE | 397.54 | 0.94 | 2.48 | — | 0.6x | n/a | 393.82 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-05 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FROG | NASDAQ | 120.58 | 3.69 | 2.42 | — | 0.8x | n/a | 116.29 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-05 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AMBQ | NYSE | 46.45 | -4.29 | 2.26 | — | 0.6x | n/a | 48.53 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-10 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ANT | NASDAQ | 150.34 | -2.48 | 2.20 | — | 0.5x | n/a | 154.16 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-10 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CSCO | NASDAQ | 134.95 | 2.08 | 2.13 | — | 1.0x | n/a | 132.20 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-11-12 (48d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PLBL | NASDAQ | 6.65 | -15.39 | 2.11 | — | 0.7x | n/a | 7.86 | yahoo_chart_daily | 2026-12-28 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BIRK | NYSE | 26.5 | -4.02 | 2.00 | — | 0.6x | n/a | 27.61 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-12-10 (20d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BOOT | NYSE | 129.5 | -3.21 | -2.00 | — | 0.7x | n/a | 133.79 | yahoo_chart_daily | 2026-12-28 | US-listed | 2026-10-28 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SNDK | NASDAQ | -1.35 | 2.00 | — | 0.3x | n/a | 87.70 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ABT | NYSE | -0.50 | 1.82 | — | 0.4x | n/a | 107.52 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | -3.89 | 1.78 | — | 0.6x | n/a | 26.96 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MTSI | NASDAQ | -3.82 | 1.68 | — | 1.1x | n/a | 239.69 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| STX | NASDAQ | -0.62 | 1.62 | — | 0.2x | n/a | 606.51 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | 3.23 | 1.61 | — | 0.5x | n/a | 10.23 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GLXY | NASDAQ | -6.29 | 1.60 | — | 1.1x | n/a | 10.65 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ALAB | NASDAQ | -5.31 | 1.54 | — | 1.0x | n/a | 208.85 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AVGO | NASDAQ | -1.52 | 1.50 | — | 0.6x | n/a | 404.12 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| DK | NYSE | 3.50 | -1.49 | — | 2.0x | n/a | 56.34 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| UTI | NYSE | 6.63 | 1.45 | — | 2.0x | n/a | 27.00 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | -4.49 | 1.42 | — | 0.7x | n/a | 124.55 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SO | NYSE | -0.36 | -1.39 | — | 0.6x | n/a | 94.43 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| GRAL | NASDAQ | -3.01 | 1.39 | — | 0.9x | n/a | 88.47 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AEHR | NASDAQ | -6.47 | 1.38 | — | 1.2x | n/a | 50.23 | yahoo_chart_daily | 2026-12-28 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENEA | sweden | OMXSTO | 54.8 | -21.83 | SEK | 6.7x | n/a | 70.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-10-22 (69d ago) | N | Enea Initiates Restructuring Program (2026-12-30): restructuring on geopolitical uncertainty and rising hardware prices delaying customer investment decisions |
| RS1 | uk | LSE | 742.5 | -7.65 | GBX | 9.2x | n/a | 804.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-11-05 (55d ago) | — | no catalyst lookup (outside the per-run budget) |
| GREEN | sweden | OMXSTO | 11.4 | +7.34 | SEK | 1.9x | n/a | 10.62 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | US line (NASDAQ:HTOO) | 2026-10-23 (68d ago) | N | no fresh catalyst found - live news flow is the ~SEK 452m rights issue (information document 2026-12-21 after the 2026-12-17 EGM approval); no 2026-12-30 announcement explains the +7.34% |
| LYKO_A | sweden | OMXSTO | 130.2 | +7.25 | SEK | 3.1x | n/a | 121.40 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-10-22 (69d ago) | — | no catalyst lookup (outside the per-run budget) |
| ORRON | sweden | OMXSTO | 9.27 | +6.67 | SEK | 3.4x | n/a | 8.69 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | US line (OTC:LNDNF) | 2026-11-04 (56d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 34.7 | +6.44 | NOK | 1.5x | n/a | 32.60 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2024-05-30 (944d ago) | — | no catalyst lookup (outside the per-run budget) |
| PRS | norway | OSL | 5.08 | +6.28 | NOK | 2.3x | n/a | 4.78 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-11-20 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| PHO | norway | OSL | 46.3 | +5.23 | NOK | 2.6x | n/a | 44.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-10-28 (63d ago) | — | no catalyst lookup (outside the per-run budget) |
| SENSO | finland | OMXHEX | 30 | +3.95 | EUR | 1.1x | n/a | 28.86 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-09-03 (118d ago) | — | no catalyst lookup (outside the per-run budget) |
| S92 | germany | XETR | 54.35 | -3.81 | EUR | 1.9x | n/a | 56.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-11-12 (48d ago) | — | no catalyst lookup (outside the per-run budget) |
| SBLK | greece | ATHEX | 28.29 | +3.44 | EUR | 2.7x | n/a | 27.35 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-11-18 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| SSIC | uk | LSE | 77.488 | +3.32 | GBX | 1.5x | n/a | 75.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| WAS | poland | GPW | 12.75 | +3.24 | PLN | 0.6x | n/a | 12.35 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| ODFB | norway | OSL | 138 | +3.14 | NOK | 2.5x | n/a | 133.80 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-11-04 (56d ago) | — | no catalyst lookup (outside the per-run budget) |
| KER | france | EURONEXT | 145.68 | -3.00 | EUR | 2.2x | n/a | 150.18 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-07-28 (155d ago) | N | Kering shares tumble after Gucci owner's CEO compares top clients to 'cows' - leaked video fallout (2026-12-30) |
| RPI | uk | LSE | 586 | -2.98 | GBX | 1.4x | n/a | 604.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-09-24 (97d ago) | — | no catalyst lookup (outside the per-run budget) |
| SER | uk | LSE | 199.178 | -2.65 | GBX | 1.1x | n/a | 204.60 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | live | none | 2026-08-06 (146d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CNI | ASX | 1.14 | -7.32 | AUD | 2.9x | n/a | 1.23 | yahoo_chart_daily | 2026-12-28 | 2026-12-30 | settled | none | 2026-08-26 (126d ago) | N | ResetData take-or-pay AI-infrastructure contract with new equity for an office fund reported (2026-12-29); no fresh announcement found that explains the -7.32% |
| CIA | ASX | 1.66 | -7.26 | AUD | 2.5x | n/a | 1.79 | yahoo_chart_daily | 2026-12-28 | 2026-12-30 | settled | US line (OTC:PGCSF) | 2026-10-28 (63d ago) | N | Champion Iron completes first commercial sale of DR pellet feed from the Bloom Lake upgrade (2026-12-30); no fresh negative announcement - the -7.26% came on A$7.7m turnover with materials -0.33% |
| 4DX | ASX | 2.1 | -7.08 | AUD | 2.2x | n/a | 2.26 | yahoo_chart_daily | 2026-12-28 | 2026-12-30 | settled | none | 2026-08-27 (125d ago) | — | no catalyst lookup (outside the per-run budget) |
| WBT | ASX | 2.17 | -6.06 | AUD | 1.5x | n/a | 2.31 | yahoo_chart_daily | 2026-12-28 | 2026-12-30 | settled | none | 2026-08-28 (124d ago) | — | no catalyst lookup (outside the per-run budget) |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NVD | thailand | SET | 1.05 | +31.25 | THB | 11.2x | n/a | 0.80 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | N | no fresh catalyst found - no company release or news item covers the +31.25% move |
| MBSS | indonesia | IDX | 2460 | +24.56 | IDR | 4.9x | n/a | 1975.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | N | MBSS builds 92 new barges with Gandasari Shipyard Bintan and Dok Perkapalan Gandasari to expand the fleet (2026-12-30) |
| ASPI | indonesia | IDX | 890 | +24.48 | IDR | 3.6x | n/a | 715.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | N | GMP Group Investama holds 51.18% and prepares a mandatory tender offer for ASPI shares (2026-12-30) |
| BIKE | indonesia | IDX | 4960 | +24.31 | IDR | 4.4x | n/a | 3990.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PATANJALI | india | BSE | 229 | -23.92 | INR | 6.5x | n/a | 301.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-14 (46d ago) | N | Record 23-27% selloff to a 52-week low ahead of the board meeting to reconsider the buyback proposal (2026-12-30) |
| CUPID | india | NSE | 292.05 | -23.00 | INR | 6.0x | n/a | 379.30 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300027 | china | SZSE | 1.07 | +20.22 | CNY | 3.3x | n/a | 0.89 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2025-03-31 (639d ago) | N | ST Huayi Brothers limits up as chairman Li Ruigang recruits talent and the stock returns above CNY1 (2026-12-30) |
| 300779 | china | SZSE | 32.39 | +20.01 | CNY | 4.8x | n/a | 26.99 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2025-10-28 (428d ago) | N | Convertible-bond abnormal-volatility announcement (2026-12-29); shares temporarily suspended (2026-12-30) after the +20.01% limit-up |
| 300430 | china | SZSE | 1.76 | -20.00 | CNY | 3.9x | n/a | 2.20 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2022-04-25 (1710d ago) | N | CSRC investigation notice for suspected disclosure violations (announcement 2026-12-29); 20% limit-down to a record low (2026-12-30) |
| SHEMAROO | india | BSE | 78 | +20.00 | INR | 5.9x | n/a | 65.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 68 | +13.33 | SAR | 1.5x | n/a | 60.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4050 | ksa | TADAWUL | 32 | +9.97 | SAR | 4.6x | n/a | 29.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-11 (49d ago) | N | SASCO targets cutting gross bank loans of SAR1.82bn by 30-50% by end-2027, funded by property sales and a maturing sukuk (2026-12-29) |
| 5E2 | singapore | SGX | 1.57 | +9.79 | SGD | 3.6x | n/a | 1.43 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-07-30 (153d ago) | N | Seatrium secures a US$2.3bn Amigo LNG EPCIC contract in Mexico, work from early 2027 (2026-12-30) |
| PRAKIT | thailand | SET | 11 | +8.91 | THB | 4.1x | n/a | 10.10 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SAAM | thailand | SET | 5.04 | +8.62 | THB | 11.5x | n/a | 4.64 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 4170 | ksa | TADAWUL | 10.88 | +6.77 | SAR | 3.5x | n/a | 10.19 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GNE | newzealand | NZX | 2.56 | +2.81 | NZD | 3.0x | n/a | 2.49 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-08-26 (126d ago) | N | no fresh catalyst found - the last company release is the Kaitawa generator lift (2026-12-21) and the two executive appointments (2026-12-07) |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-27.1
- eu_venue_duplicates_dropped: 0 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 1 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 91 | yahoo_429: 0 | yahoo_errors: 3 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=77 mismatch=1 unverified=3 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 60, "live": 17} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.13pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "SMDS.L", "tv": 2.982, "yahoo": 3.599, "delta": -0.617, "ref_delta_pct": 0.984, "tv_implied_ref": 169.3508, "yahoo_ref": 167.7, "yahoo_date": "2026-12-30", "yahoo_ref_date": "2026-12-29", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 3 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=7 within_3pp=9 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "JLHL", "tv": 36.111, "yahoo": 32.13, "delta": 3.981, "yahoo_asof": "08:07"}]
- markets_with_lt5_rows: ['uk:egreater=2', 'uk:less=3', 'germany:egreater=0', 'germany:less=1', 'france:egreater=0', 'france:less=1', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=0', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=0', 'spain:less=0', 'norway:less=1', 'denmark:egreater=0', 'denmark:less=0', 'finland:egreater=1', 'finland:less=0', 'poland:egreater=4', 'poland:less=0', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=1', 'greece:less=0', 'singapore:egreater=1', 'singapore:less=0', 'newzealand:egreater=2', 'newzealand:less=0']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=4 deduped_against_pass_a_b=1 published=3 (up=4 down=0)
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
- bod_no_extended_hours: 110 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 1 US + 3 EU + 2 AU + 10 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 1 US + 3 EU + 2 AU + 10 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows; 1 of the US lookups are the outlier reserve (the largest US movers that no dated earnings event explains, |move| >= 15%: JLHL)
- earnings_calendar: Nasdaq public earnings calendar (calls=2 errors=2 symbols=0, 6 date(s) not called after the origin was proven unreachable) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the bulk earnings calendar did not answer, so the screener's field COULD NOT be cross-checked against it - a stale date in the US table is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 62. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- earnings_calendar_fallback: none (0 US row(s) got their earnings event from the screener's own fields because the bulk calendar had no record for them, of which 0 are FRESH - the calendar is the source of record when it answers and this screen stands in when it does not; the tier only decides who gets looked up, the research publishes the verdict)
- asx_announcements: 1 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 17 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 125d | 0 | 0 |
| china | 3 | 0 | 639d | 0 | 0 |
| finland | 1 | 0 | 118d | 0 | 0 |
| france | 1 | 0 | 155d | 0 | 0 |
| germany | 1 | 0 | 48d | 0 | 0 |
| greece | 1 | 0 | 42d | 0 | 0 |
| india | 3 | 2 | 46d | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| ksa | 3 | 2 | 49d | 0 | 0 |
| newzealand | 1 | 0 | 126d | 0 | 0 |
| norway | 4 | 0 | 63d | 0 | 0 |
| poland | 1 | 1 | n/a | 0 | 0 |
| singapore | 1 | 0 | 153d | 0 | 0 |
| sweden | 4 | 0 | 69d | 0 | 0 |
| thailand | 3 | 3 | n/a | 0 | 0 |
| uk | 4 | 1 | 97d | 0 | 0 |
| us | 24 | 2 | 50d | 0 | 4 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 21 settled, 17 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'uk': 4, 'norway': 4, 'finland': 1, 'germany': 1, 'greece': 1, 'poland': 1, 'france': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'thailand': 3, 'indonesia': 3, 'india': 3, 'china': 3, 'ksa': 3, 'singapore': 1, 'newzealand': 1}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
- excluded_symbols: 3 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - PKN-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (PKN-C.WA) - a PERMANENT mapping gap, not a source outage
  - XTB-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (XTB-C.WA) - a PERMANENT mapping gap, not a source outage
  - PEO-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (PEO-C.WA) - a PERMANENT mapping gap, not a source outage

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-30 candidates=338 amc_reactions=0 pre_gaps=24 eu_reactions=14 asx_reactions=4 apac_reactions=16 catalyst_lookups=16 bod=110 pass_b2_candidates=4 pass_b2_dedup=1 pass_b2_published=3 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 calendar_fallback_rows=0 calendar_fallback_fresh=0 suspect_stale_field_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=1 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=3 degraded_sources=1`
