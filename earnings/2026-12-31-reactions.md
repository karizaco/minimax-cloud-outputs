---
status: degraded
degraded_sources: 2
run_status: late
lag_min: 132
session_close_et: "16:00"
early_close: false
---
# Earnings reaction scanner — 2026-12-31

**DEGRADED 2 · earnings-reaction scanner · late reconstruction of the 08:00 ET slot, 132 min after its fire**

- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-31 08:03:00 Thu (REPLAY - the scheduled fire was blocked by the platform's Token Plan window; this run executed 2026-12-31 10:12:20 Thu, 129 min after the fire)
- Run type: `validation_run_offcycle` — the fire was NOT at the canonical 08:00 ET
  weekday slot.
  It fired at 10:12 ET on a weekday. The pre-market columns are
  live only if the fire was before the 09:30 ET US open; after that they are
  frozen at the open. The 08:00 ET fire is the one the skill is designed for.
  The scheduled weekday fire at 08:00 ET produces the live version.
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

- Late run: this board is a RECONSTRUCTION of the 2026-12-31 08:00 ET slot, produced 132 min
  after that fire. The platform blocked the 08:00 fire (Token Plan quota, error 42212) and resumed
  this session in place. It is NOT a live 08:00 ET read: the pre-market columns carry prints through
  the 09:30 ET open, and the US session rows are in-progress bars.

## TL;DR

- 0 AMC reactions, 58 pre-market gaps, 63 without extended-hours data; 21 EU/UK and 4 ASX movers, 15 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 18 names (15 up, 3 down); 11 were already a Pass A/B row and are recorded as dedupes, and 7 reached a table.
- Biggest US extended-hours move: TGB PRE_GAP (18.83%).
- Biggest EU/UK move: ENEA (-22.11%, sweden).
- Biggest ASX move: DVP (+5.65%).
- Biggest APAC/Gulf move: CUPID (-32.15%, india).
- 17 of the 21 EU/UK rows are SETTLED and 4 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 73 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 22 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  GSBD — -6.71%, 1.50% mean absolute daily move over the last 20 completed sessions, 4.5x that average, reference close 7.30 dated 2026-12-30, US access: US-listed, the move now (-6.71%) is larger than the move it follows (-5.62%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  ANTO — +6.24%, 1.07% mean absolute daily move over the last 20 completed sessions, 5.8x that average, reference close 2902.00 dated 2026-12-30, US access: none, the move now (+6.24%) is larger than the move it follows (+0.03%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX) (hypothesis, not a recommendation).**
  GPT — -3.86%, 1.21% mean absolute daily move over the last 20 completed sessions, 3.2x that average, reference close 4.92 dated 2026-12-29, US access: US line (OTC:GPTGF), the move now (-3.86%) is larger than the move it follows (-2.38%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TGB | AMEX | 7.1899 | 24.18 | 18.83 | — | 5.5x | n/a | 5.79 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | N | Copper tariff decision - Trump set a 15% refined-copper import tariff from 2027-01-01 (30% from 2028); LME copper jumped as much as 9% and copper producers rallied (2026-12-30) |
| IE | AMEX | 6.205 | 17.52 | 15.72 | — | 4.1x | n/a | 5.28 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | pending catalyst lookup |
| JLHL | NASDAQ | 23.2 | 21.34 | 15.06 | — | 0.8x | n/a | 19.12 | yahoo_chart_daily | 2026-12-30 | US-listed | — | PRE_GAP | N | Zijin Mining confirms the Julong (Tibet) copper resource and reserve filing passed review - 5.80 Mt of resources and 5.49 Mt of reserves newly added (2026-12-30) |
| FCX | NYSE | 56.81 | 13.55 | 11.73 | — | 4.8x | n/a | 50.03 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-27 (65d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HBM | NYSE | 20.175 | 11.59 | 10.90 | — | 4.6x | n/a | 18.08 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-12 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CYPH | NASDAQ | 20.66 | 3.56 | 9.47 | — | 1.0x | n/a | 19.95 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-16 (45d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ERO | NYSE | 20.2 | 5.04 | 7.49 | — | 3.0x | n/a | 19.23 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-02 (59d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SCCO | NYSE | 147.43 | 5.66 | 6.99 | — | 3.7x | n/a | 139.60 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-21 (71d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PURR | NASDAQ | 8.035 | 5.03 | 6.80 | — | 1.8x | n/a | 7.65 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| GSBD | NYSE | 6.89 | -5.62 | -6.71 | — | 4.5x | n/a | 7.30 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSTR | NASDAQ | 66.765 | 6.96 | 6.14 | — | 1.4x | n/a | 62.42 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| XXI | NYSE | 4.41 | 7.56 | 6.10 | — | 1.1x | n/a | 4.10 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-12-02 (29d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ASST | NASDAQ | 12.4 | 4.55 | 5.73 | — | 1.1x | n/a | 11.86 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-06 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| TECK | NYSE | 50.41 | 4.30 | 5.40 | — | 2.3x | n/a | 48.33 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BMNR | NYSE | 13.065 | 4.10 | 5.18 | — | 1.3x | n/a | 12.55 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-10 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ZJYL | NASDAQ | 3.91 | 0.26 | -5.13 | — | 0.5x | n/a | 3.90 | yahoo_chart_daily | 2026-12-30 | US-listed | — | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HYMC | NASDAQ | 16.65 | 5.98 | 5.03 | — | 1.5x | n/a | 15.71 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-27 (65d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SES | NYSE | 5.6399 | -11.88 | -5.00 | — | 0.4x | n/a | 6.40 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-12 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IIPR | NYSE | 41.21 | -6.43 | -4.77 | — | 2.8x | n/a | 44.04 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-02 (59d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NLY | NYSE | 17.035 | -4.14 | -4.67 | — | 3.2x | n/a | 17.77 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-20 (72d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CHRN | NASDAQ | 5.8826 | -3.09 | 4.59 | — | 1.1x | n/a | 6.07 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-15 (77d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EOG | NYSE | 149.53 | 0.05 | 4.53 | — | 3.6x | n/a | 149.46 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BXSL | NYSE | 20.96 | -4.47 | -4.24 | — | 3.6x | n/a | 21.94 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OTF | NYSE | 8.145 | -4.63 | -4.22 | — | 3.3x | n/a | 8.54 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| HL | NYSE | 11.365 | 3.04 | 4.08 | — | 2.0x | n/a | 11.03 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-03 (58d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| OBDC | NYSE | 10.07 | -3.73 | -3.92 | — | 2.7x | n/a | 10.46 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| EXK | NYSE | 8.2 | 3.67 | 3.92 | — | 1.1x | n/a | 7.91 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-09 (52d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| BXMT | NYSE | 10.15 | -4.78 | -3.85 | — | 1.8x | n/a | 10.66 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| STWD | NYSE | 10.58 | -4.08 | -3.81 | — | 2.3x | n/a | 11.03 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-06 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| COIN | NASDAQ | 96.21 | 3.12 | 3.71 | — | 1.0x | n/a | 93.30 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CDE | NYSE | 11.6299 | 3.84 | 3.66 | — | 1.6x | n/a | 11.20 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ULCC | NASDAQ | 7.915 | -8.50 | -3.58 | — | 0.9x | n/a | 8.65 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-28 (64d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MSDL | NYSE | 12.16 | -4.78 | -3.45 | — | 2.3x | n/a | 12.77 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PAAS | NYSE | 33.05 | 3.67 | 3.32 | — | 2.0x | n/a | 31.88 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ARE | NYSE | 38.61 | -3.23 | -3.31 | — | 2.0x | n/a | 39.90 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-26 (66d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| UAL | NASDAQ | 105.275 | -4.24 | -3.31 | — | 1.3x | n/a | 109.94 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-20 (72d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RITM | NYSE | 8.165 | -3.60 | -3.31 | — | 1.8x | n/a | 8.47 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-23 (69d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AG | NYSE | 11.01 | 3.28 | 3.19 | — | 1.2x | n/a | 10.66 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| RBRK | NYSE | 169.71 | 3.09 | 3.18 | — | 0.6x | n/a | 164.62 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-30 (31d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| SVM | AMEX | 6.71 | 3.87 | 3.10 | — | 1.3x | n/a | 6.46 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-05 (56d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ALK | NYSE | 34.79 | -5.18 | -3.08 | — | 1.1x | n/a | 36.69 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-20 (72d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LBRT | NYSE | 12.65 | -3.14 | 2.95 | — | 0.7x | n/a | 13.06 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-21 (71d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CGAU | NYSE | 18.92 | 3.28 | 2.73 | — | 1.5x | n/a | 18.32 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| FSM | NYSE | 8.0995 | 3.18 | 2.67 | — | 1.6x | n/a | 7.85 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| ELE | NASDAQ | 15.255 | 3.07 | 2.64 | — | 1.2x | n/a | 14.80 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-10 (51d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEXA | NYSE | 10.24 | 3.54 | 2.63 | — | 0.8x | n/a | 9.89 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NCLH | NYSE | 17.245 | -4.03 | -2.45 | — | 1.0x | n/a | 17.97 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CCL | NYSE | 29.23 | -3.31 | -2.45 | — | 1.3x | n/a | 30.23 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-12-18 (13d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AEM | NYSE | 166.225 | 1.46 | 2.43 | — | 1.4x | n/a | 163.84 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-28 (64d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AAL | NASDAQ | 11.895 | -3.84 | -2.43 | — | 1.0x | n/a | 12.37 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-22 (70d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| NEM | NYSE | 106.7 | 1.84 | 2.37 | — | 1.4x | n/a | 104.77 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-22 (70d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| WOLF | NYSE | 26.2 | -4.90 | -2.36 | — | 0.4x | n/a | 27.55 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-04 (57d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| CBRS | NASDAQ | 109.5 | -4.10 | -2.35 | — | 0.4x | n/a | 114.18 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-12 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DAL | NYSE | 81.68 | -3.30 | -2.33 | — | 1.2x | n/a | 84.47 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-09 (83d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSX | NYSE | 261.34 | 0.46 | 2.21 | — | 1.6x | n/a | 260.14 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-28 (64d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AXTI | NASDAQ | 30.8 | -4.67 | -2.14 | — | 0.4x | n/a | 32.31 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-29 (63d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AVEX | NYSE | 18.375 | -4.10 | -2.09 | — | 0.5x | n/a | 19.16 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-11-11 (50d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LUV | NYSE | 42.295 | -3.35 | -2.08 | — | 0.9x | n/a | 43.76 | yahoo_chart_daily | 2026-12-30 | US-listed | 2026-10-21 (71d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TNGX | NASDAQ | -3.23 | 1.94 | — | 1.2x | n/a | 24.18 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 4.36 | 1.88 | — | 0.5x | n/a | 13.30 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ANDE | NASDAQ | 4.14 | 1.86 | — | 2.3x | n/a | 42.04 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MU | NASDAQ | -1.64 | -1.78 | — | 0.4x | n/a | 698.22 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | 3.62 | 1.78 | — | 1.0x | n/a | 23.09 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CNQ | NYSE | 1.08 | 1.77 | — | 0.8x | n/a | 46.29 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QXO | NYSE | -3.04 | -1.76 | — | 0.9x | n/a | 10.21 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FBK | NYSE | -4.39 | -1.71 | — | 2.9x | n/a | 43.75 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SU | NYSE | 0.70 | 1.71 | — | 0.5x | n/a | 68.48 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | -3.82 | -1.62 | — | 0.7x | n/a | 10.47 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| MPC | NYSE | 1.08 | 1.59 | — | 0.7x | n/a | 376.13 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | -3.58 | -1.59 | — | 0.8x | n/a | 8.81 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RCL | NYSE | -2.15 | -1.56 | — | 1.1x | n/a | 306.89 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| FLY | NASDAQ | -3.34 | -1.56 | — | 0.9x | n/a | 18.58 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| COP | NYSE | 0.08 | 1.56 | — | 0.1x | n/a | 138.39 | yahoo_chart_daily | 2026-12-30 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ENEA | sweden | OMXSTO | 54.6 | -22.11 | SEK | 5.0x | n/a | 70.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-22 (70d ago) | N | Enea initiates restructuring program (2026-12-30) |
| PRS | norway | OSL | 5.2 | +8.79 | NOK | 3.2x | n/a | 4.78 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-20 (41d ago) | N | no fresh catalyst found |
| GREEN | sweden | OMXSTO | 11.54 | +8.66 | SEK | 2.1x | n/a | 10.62 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (NASDAQ:HTOO) | 2026-10-23 (69d ago) | N | no fresh catalyst found - standing driver is the SEK 452m rights issue at SEK 8.00/share and DNB Carnegie's note of 2026-12-23 |
| ORRON | sweden | OMXSTO | 9.27 | +6.67 | SEK | 2.9x | n/a | 8.69 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (OTC:LNDNF) | 2026-11-04 (57d ago) | N | Orrön accepts 4 GW of German grid connections and raises 2026 capex to EUR 16m (2026-12-30) |
| AGLX | norway | OSL | 13.5 | +6.30 | NOK | 3.9x | n/a | 12.70 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-27 (126d ago) | — | no catalyst lookup (outside the per-run budget) |
| HUNT | norway | OSL | 34.65 | +6.29 | NOK | 1.5x | n/a | 32.60 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2024-05-30 (945d ago) | N | no fresh catalyst found |
| ANTO | uk | LSE | 3083 | +6.24 | GBX | 5.8x | n/a | 2902.00 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | live | none | 2026-08-13 (140d ago) | N | Copper tariff decision - Trump's refined-copper import tariff lifted copper prices and the FTSE 100 miners (2026-12-30) |
| ANDF | norway | OSL | 29.8 | +6.05 | NOK | 4.6x | n/a | 28.10 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-17 (44d ago) | N | Andfjord Salmon reports continued strong performance after completing Phase 1 of the Kvalnes farm (2026-12-28) - operational update, no earnings event |
| SSIC | uk | LSE | 79.6 | +5.85 | GBX | 2.7x | n/a | 75.20 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| UNIBAP | sweden | OMXSTO | 14.2 | +5.19 | SEK | 2.7x | n/a | 13.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| WAS | poland | GPW | 12.95 | +4.86 | PLN | 0.8x | n/a | 12.35 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CALT | italy | MIL | 9.93 | +4.53 | EUR | 4.1x | n/a | 9.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| S92 | germany | XETR | 54.15 | -4.16 | EUR | 2.2x | n/a | 56.50 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-12 (49d ago) | — | no catalyst lookup (outside the per-run budget) |
| BYG | uk | LSE | 900.5 | -3.02 | GBX | 3.0x | n/a | 928.50 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | live | none | 2026-11-16 (45d ago) | — | no catalyst lookup (outside the per-run budget) |
| DRW8 | germany | XETR | 91.8 | +2.91 | EUR | 2.7x | n/a | 89.20 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-29 (63d ago) | N | Dräger receives Frost & Sullivan's 2026 product-leadership recognition for integrated ventilation monitoring (2026-12-30) |
| IQMX | finland | OMXHEX | 12.09 | +2.89 | EUR | 0.5x | n/a | 11.75 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-05 (56d ago) | — | no catalyst lookup (outside the per-run budget) |
| SNT | poland | GPW | 346.2 | -2.75 | PLN | 2.1x | n/a | 356.00 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-18 (43d ago) | — | no catalyst lookup (outside the per-run budget) |
| ENA | poland | GPW | 21.46 | -2.72 | PLN | 1.2x | n/a | 22.06 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-03 (58d ago) | — | no catalyst lookup (outside the per-run budget) |
| JSW | poland | GPW | 27.39 | -2.70 | PLN | 1.5x | n/a | 28.15 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-19 (42d ago) | — | no catalyst lookup (outside the per-run budget) |
| AKTR | greece | ATHEX | 7.62 | +2.56 | EUR | 1.0x | n/a | 7.43 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| AG1 | germany | XETR | 15.86 | -2.52 | EUR | 1.4x | n/a | 16.27 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-11-04 (57d ago) | N | no fresh catalyst found |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| DVP | ASX | 2.43 | +5.65 | AUD | 2.1x | n/a | 2.30 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-03-08 (298d ago) | — | no catalyst lookup (outside the per-run budget) |
| FFM | ASX | 1.44 | +4.35 | AUD | 1.6x | n/a | 1.38 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-09-17 (105d ago) | — | no catalyst lookup (outside the per-run budget) |
| SFR | ASX | 19.66 | +4.08 | AUD | 2.7x | n/a | 18.89 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-25 (128d ago) | N | Copper prices soar on the Trump copper-tariff decision and miners lead the FTSE 100 higher (2026-12-30) |
| GPT | ASX | 4.73 | -3.86 | AUD | 3.2x | n/a | 4.92 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | US line (OTC:GPTGF) | 2026-08-16 (137d ago) | N | Went ex its 12.25c half-year distribution on 2026-12-30 (declared 2026-12-21); 2026 annual results due 2027-02-12 |

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CUPID | india | NSE | 198.15 | -32.15 | INR | 5.8x | n/a | 292.05 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| NVD | thailand | SET | 1.05 | +31.25 | THB | 11.2x | n/a | 0.80 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MBSS | indonesia | IDX | 2460 | +24.56 | IDR | 4.9x | n/a | 1975.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| ASPI | indonesia | IDX | 890 | +24.48 | IDR | 3.6x | n/a | 715.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| BIKE | indonesia | IDX | 4960 | +24.31 | IDR | 4.4x | n/a | 3990.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300020 | china | SZSE | 1.47 | -20.11 | CNY | 5.4x | n/a | 1.84 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2023-04-26 (1345d ago) | N | Hit the limit-down and was suspended intraday (2026-12-31); no fresh company release found |
| 301231 | china | SZSE | 31.3 | +20.02 | CNY | 4.7x | n/a | 26.08 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-10-27 (65d ago) | — | no catalyst lookup (outside the per-run budget) |
| 300768 | china | SZSE | 25.13 | +20.01 | CNY | 5.3x | n/a | 20.94 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-04-14 (261d ago) | N | Network-security sector limit-up wave - DPTech led a cybersecurity rally on fresh global cyber incidents and a Goldman Sachs sector forecast (2026-12-31) |
| KRATIKAL | india | BSE | 239.1 | +20.00 | INR | 3.1x | n/a | 199.25 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| UEL | india | NSE | 149.23 | +20.00 | INR | 6.2x | n/a | 124.36 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| PRAKIT | thailand | SET | 11 | +8.91 | THB | 4.1x | n/a | 10.10 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| SAAM | thailand | SET | 5.04 | +8.62 | THB | 11.5x | n/a | 4.64 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 8280 | ksa | TADAWUL | 15.03 | +6.60 | SAR | 2.5x | n/a | 14.10 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 9544 | ksa | TADAWUL | 1.29 | -4.44 | SAR | 1.4x | n/a | 1.35 | yahoo_chart_daily | 2026-12-30 | 2026-12-31 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| P52 | singapore | SGX | 1.55 | +2.65 | SGD | 2.1x | n/a | 1.51 | yahoo_chart_daily | 2026-12-29 | 2026-12-30 | settled | none | 2026-08-13 (140d ago) | N | no fresh catalyst found |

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
- yahoo_calls: 126 | yahoo_429: 0 | yahoo_errors: 1 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=114 mismatch=1 unverified=1 stale_reference=1
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 109, "live": 5} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.33pp max=4.23pp (expected on a live market)
- cross_check mismatches: [{"region": "ksa", "symbol": "1833.SR", "tv": -21.442, "yahoo": -1.803, "delta": -19.639, "ref_delta_pct": 25.0, "tv_implied_ref": 76.95, "yahoo_ref": 61.56, "yahoo_date": "2026-12-31", "yahoo_ref_date": "2026-12-30", "verdict": "stale_reference"}]
- rows_dropped_stale_ref: 1 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 1 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- cross_region_rows_dropped: ['AAL@uk'] (the same name on a US venue and a foreign venue - the US row is kept so the name appears exactly once)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=10 within_1pp=1 within_3pp=1 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "TGB", "tv": 18.826, "yahoo": -7.406, "delta": 26.232, "yahoo_asof": "09:14"}, {"symbol": "IE", "tv": 15.72, "yahoo": -3.759, "delta": 19.479, "yahoo_asof": "09:14"}, {"symbol": "JLHL", "tv": 15.063, "yahoo": -5.577, "delta": 20.64, "yahoo_asof": "09:29"}, {"symbol": "FCX", "tv": 11.733, "yahoo": -1.997, "delta": 13.73, "yahoo_asof": "09:14"}, {"symbol": "HBM", "tv": 10.896, "yahoo": -1.664, "delta": 12.56, "yahoo_asof": "09:14"}, {"symbol": "ERO", "tv": 7.488, "yahoo": 0.066, "delta": 7.422, "yahoo_asof": "09:14"}, {"symbol": "SCCO", "tv": 6.991, "yahoo": 0.832, "delta": 6.159, "yahoo_asof": "09:10"}, {"symbol": "PURR", "tv": 6.797, "yahoo": -0.54, "delta": 7.337, "yahoo_asof": "09:29"}, {"symbol": "GSBD", "tv": -6.712, "yahoo": 0.944, "delta": 7.656, "yahoo_asof": "08:03"}]
- markets_with_lt5_rows: ['uk:egreater=3', 'uk:less=1', 'germany:egreater=1', 'germany:less=2', 'france:egreater=0', 'france:less=0', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=1', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=0', 'spain:less=0', 'norway:less=2', 'denmark:egreater=0', 'denmark:less=0', 'finland:egreater=1', 'finland:less=0', 'poland:egreater=2', 'poland:less=3', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=1', 'greece:less=0', 'singapore:egreater=1', 'singapore:less=0', 'newzealand:egreater=0', 'newzealand:less=1']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=18 deduped_against_pass_a_b=11 published=7 (up=15 down=3)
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
- bod_no_extended_hours: 63 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 2 US + 9 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 2 US + 9 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows; 2 of the US lookups are the outlier reserve (the largest US movers that no dated earnings event explains, |move| >= 15%: TGB, IE)
- earnings_calendar: Nasdaq public earnings calendar (calls=2 errors=2 symbols=0, 6 date(s) not called after the origin was proven unreachable) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the bulk earnings calendar did not answer, so the screener's field COULD NOT be cross-checked against it - a stale date in the US table is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 98. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- earnings_calendar_fallback: none (0 US row(s) got their earnings event from the screener's own fields because the bulk calendar had no record for them, of which 0 are FRESH - the calendar is the source of record when it answers and this screen stands in when it does not; the tier only decides who gets looked up, the research publishes the verdict)
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 16 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 4 | 0 | 137d | 0 | 0 |
| china | 3 | 0 | 261d | 0 | 0 |
| finland | 1 | 0 | 56d | 0 | 0 |
| germany | 3 | 0 | 57d | 0 | 0 |
| greece | 1 | 1 | n/a | 0 | 0 |
| india | 3 | 3 | n/a | 0 | 0 |
| indonesia | 3 | 3 | n/a | 0 | 0 |
| italy | 1 | 1 | n/a | 0 | 0 |
| ksa | 2 | 2 | n/a | 0 | 0 |
| norway | 4 | 0 | 126d | 0 | 0 |
| poland | 4 | 1 | 43d | 0 | 0 |
| singapore | 1 | 0 | 140d | 0 | 0 |
| sweden | 4 | 1 | 69d | 0 | 0 |
| thailand | 3 | 3 | n/a | 0 | 0 |
| uk | 3 | 1 | 140d | 0 | 0 |
| us | 58 | 2 | 58d | 0 | 2 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 36 settled, 4 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'norway': 4, 'uk': 4, 'poland': 4, 'italy': 1, 'germany': 3, 'finland': 1, 'greece': 1} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'india': 3, 'thailand': 3, 'indonesia': 3, 'ksa': 3, 'china': 3, 'singapore': 1}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 2
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN
  2. platform.fire_blocked — the scheduled 08:00 ET scan fire was blocked by the platform and this run executed 132 min after it
- excluded_symbols: 1 (rows that cannot be published and are NOT source outages - structural gaps in the data itself. Each is dropped and counted in rows_dropped_unresolved_ref; none is published unverified):
  - TPE-C.WA: Yahoo has no such symbol and no other spelling of this company resolved (TPE-C.WA) - a PERMANENT mapping gap, not a source outage

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-31 candidates=306 amc_reactions=0 pre_gaps=58 eu_reactions=14 asx_reactions=4 apac_reactions=14 catalyst_lookups=16 bod=63 pass_b2_candidates=18 pass_b2_dedup=11 pass_b2_published=7 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 calendar_fallback_rows=0 calendar_fallback_fresh=0 suspect_stale_field_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=1 rows_dropped_unresolved_ref=1 degraded_sources=2`
