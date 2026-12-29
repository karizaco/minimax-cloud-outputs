---
status: degraded
degraded_sources: 1
run_status: on_time
session_close_et: "16:00"
early_close: false
---
# Earnings reaction scanner — 2026-12-29

**DEGRADED 1 · earnings-reaction-scanner · Nasdaq earnings calendar degraded**


- Cron: `0 8 * * 1-5` America/New_York (weekdays, 08:00 ET)
- Fire time (ET): 2026-12-29 08:10:13 Tue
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

- 0 AMC reactions, 9 pre-market gaps, 99 without extended-hours data; 21 EU/UK and 0 ASX movers, 17 APAC/Gulf movers.
- Pass B2 (the US pre-market gap scan) met the filter on 2 names (2 up, 0 down); 1 were already a Pass A/B row and are recorded as dedupes, and 1 reached a table.
- Biggest US extended-hours move: LZM PRE_GAP (25.94%).
- Biggest EU/UK move: ADVE (+12.76%, sweden).
- Biggest APAC/Gulf move: GMTD (+24.39%, indonesia).
- 0 of the 21 EU/UK rows are SETTLED and 21 are LIVE (mid-session). The 12:15 ET settlement pass publishes where those
  live moves actually closed.
- EU/AU/APAC earnings-driven tagging is keyword-based on headlines (best-effort). A row
  whose lookup was not performed carries NO verdict — only a researched row does.

## Actionable read

- **Move vs this name's own history.** The `Move vs avg daily` column divides the
  reaction by the name's own mean absolute daily move over its last
  20 completed sessions. A -27% move in a name that averages +-3% is a
  different event from a -8% move in a name that averages +-7%.
- **US-actionable rows (US-returnable) vs foreign-only.** 24 published US rows are on a
  US venue and are the US-actionable rows of this artifact; 0 more foreign reactions have a US ADR line
  (the `US tradeable` column carries the ticker); 17 are foreign-only and
  cannot be bought directly by a US reader. The EU/UK rows are a mid-session LIVE snapshot at
  08:00 ET and the ASX/APAC rows are closed-session rows: none of them is a US-actionable entry.
- **Not yet fully priced — US (hypothesis, not a recommendation).**
  MRSH — +4.78%, 0.89% mean absolute daily move over the last 20 completed sessions, 5.4x that average, reference close 214.29 dated 2026-12-24, US access: US-listed, the move now (+4.78%) is larger than the move it follows (+0.21%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — EU/UK (hypothesis, not a recommendation).**
  CHEF — +6.13%, 0.99% mean absolute daily move over the last 20 completed sessions, 6.2x that average, reference close 80.00 dated 2026-12-28, US access: none, the move now (+6.13%) is larger than the move it follows (+0.12%); the reaction is still being repriced. Hypothesis only: this artifact states no
  direction and no trade.
- **Not yet fully priced — AU (ASX):** no published row carries the
  average daily move needed to judge this, so no candidate is named.

## US — Headline table

| Ticker | Venue | Close | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Last earnings | Tag | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LZM | NYSE | 4.24 | 10.99 | 25.94 | — | 5.1x | n/a | 3.82 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-10-29 (61d ago) | PRE_GAP | N | Exclusive MOU with Lygend Resources for the US$831m sale of Lifezone's 84% stake in Tembo Nickel, holder of the Kabanga Nickel licence (2026-12-28) |
| IONQ | NYSE | 29.57 | -4.67 | 5.78 | — | 1.0x | n/a | 31.02 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-05 (54d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| MRSH | NYSE | 214.74 | 0.21 | 4.78 | — | 5.4x | n/a | 214.29 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-10-15 (75d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| IAM | NASDAQ | 20.89 | -3.95 | 3.88 | — | 0.5x | n/a | 21.75 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-16 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| YOU | NYSE | 58.12 | 6.54 | 3.41 | — | 1.0x | n/a | 54.55 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-04 (55d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| PSQL | NASDAQ | 5.52 | -8.15 | 2.72 | — | 0.3x | n/a | 6.01 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-06 (53d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| LQDA | NASDAQ | 63.06 | -3.21 | -2.47 | — | 1.2x | n/a | 65.15 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-10 (49d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| AGLT | NASDAQ | 15.86 | -11.20 | 2.27 | — | 0.3x | n/a | 17.86 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-16 (43d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |
| DRTS | NASDAQ | 13.25 | 4.99 | 2.19 | — | 0.9x | n/a | 12.62 | yahoo_chart_daily | 2026-12-24 | US-listed | 2026-11-19 (40d ago) | PRE_GAP | — | no catalyst lookup (outside the per-run budget) |

## US — QUIET one-liners

| Ticker | Venue | prior sess % | Pre-mkt % | Post-mkt % | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | US tradeable | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AXTI | NASDAQ | -3.72 | -1.86 | — | 0.6x | n/a | 35.21 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SG | NYSE | 3.34 | -1.81 | — | 1.3x | n/a | 12.28 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| RGTI | NASDAQ | -5.10 | 1.76 | — | 0.8x | n/a | 10.78 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| QBTS | NASDAQ | -5.01 | 1.61 | — | 0.9x | n/a | 9.18 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NLST | NASDAQ | 17.04 | 1.60 | — | 3.9x | n/a | 5.34 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| CRWD | NASDAQ | -0.14 | 1.60 | — | 0.0x | n/a | 259.64 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| NUVB | NYSE | -4.07 | -1.54 | — | 1.5x | n/a | 5.40 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| KLAC | NASDAQ | 2.28 | -1.54 | — | 0.6x | n/a | 138.60 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| LRCX | NASDAQ | 3.84 | -1.52 | — | 1.0x | n/a | 179.05 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SNPS | NASDAQ | -1.24 | 1.51 | — | 0.4x | n/a | 425.73 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| TER | NASDAQ | 3.50 | -1.40 | — | 0.8x | n/a | 220.35 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| SA | NYSE | -3.35 | 1.39 | — | 1.0x | n/a | 23.88 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| INTC | NASDAQ | 2.40 | -1.37 | — | 0.6x | n/a | 57.07 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| BLSH | NYSE | -4.05 | -1.35 | — | 1.0x | n/a | 26.20 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |
| ADRX | NASDAQ | -3.29 | 1.35 | — | 0.6x | n/a | 14.59 | yahoo_chart_daily | 2026-12-24 | US-listed | — | no catalyst lookup (outside the per-run budget) |

## EU/UK — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADVE | sweden | OMXSTO | 27.4 | +12.76 | SEK | 3.0x | n/a | 24.30 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-10-23 (67d ago) | N | no fresh catalyst found - no company release since the SEK2.1m Data Diode order (2026-12-02); OMXS30 was +0.1% at 10:41 CET, so the move is idiosyncratic |
| CHG | germany | XETR | 60.8 | +7.80 | EUR | 3.6x | n/a | 56.40 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2025-10-13 (442d ago) | — | no catalyst lookup (outside the per-run budget) |
| CHEF | sweden | OMXSTO | 84.9 | +6.13 | SEK | 6.2x | n/a | 80.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-04 (55d ago) | N | Named one of next year's expected high-yield dividend payers (9.3% expected 2027 yield) in a market outlook piece (2026-12-28) |
| IDEX | norway | OSL | 12 | -4.76 | NOK | 1.0x | n/a | 12.60 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2025-02-27 (670d ago) | N | CFO Ingvill Tomt steps down effective 2027-01-31 with an interim successor named; Q4 2026 results stay scheduled for 2027-02-25 (2026-12-23) |
| NGS | norway | OSL | 33.28 | +4.56 | NOK | 1.8x | n/a | 31.83 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | — | — | no catalyst lookup (outside the per-run budget) |
| GNS | poland | GPW | 14.6 | +4.29 | PLN | 2.3x | n/a | 14.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-30 (29d ago) | — | no catalyst lookup (outside the per-run budget) |
| OVH | france | EURONEXT | 18.4 | +4.25 | EUR | 2.0x | n/a | 17.65 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | US line (OTC:OVHFF) | 2026-10-20 (70d ago) | — | no catalyst lookup (outside the per-run budget) |
| BEWI | norway | OSL | 18.12 | +3.90 | NOK | 2.5x | n/a | 17.44 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-04 (55d ago) | N | no fresh catalyst found - latest company item is a mandatory notification of trade (2026-12-07) |
| XTB | poland | GPW | 125.5 | +3.72 | PLN | 1.8x | n/a | 121.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-19 (40d ago) | — | no catalyst lookup (outside the per-run budget) |
| LINK | norway | OSL | 24.16 | +3.69 | NOK | 2.3x | n/a | 23.30 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-04 (55d ago) | N | Post-Q3 analysis: LINK Mobility Group reported higher revenue and a stronger net margin in Q3 2026, yet the shares told a very different story (2026-12-23) |
| MIL | poland | GPW | 21.66 | +3.64 | PLN | 2.3x | n/a | 20.90 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-10-27 (63d ago) | N | no fresh catalyst found - latest company item is the 2027 reporting schedule (2026-12-10); Q3 2026 report was 2026-10-27 |
| TXT | poland | GPW | 44.52 | +3.63 | PLN | 3.5x | n/a | 42.96 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-25 (34d ago) | — | no catalyst lookup (outside the per-run budget) |
| NANEXA | sweden | OMXSTO | 10.28 | +3.52 | SEK | 2.8x | n/a | 9.93 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2024-02-20 (1043d ago) | — | pending catalyst lookup |
| ELPE | greece | ATHEX | 17.5 | +3.49 | EUR | 1.5x | n/a | 16.91 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-12 (47d ago) | N | HELLENiQ ENERGY agreed to acquire ExxonMobil's 70% stake in the Southwest of Crete offshore concession on 2026-12-24; press coverage 2026-12-28 |
| NANO | france | EURONEXT | 21.2 | +3.21 | EUR | 0.8x | n/a | 20.54 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | US line (NASDAQ:NA) | 2026-09-24 (96d ago) | — | no catalyst lookup (outside the per-run budget) |
| EOLU_B | sweden | OMXSTO | 49.95 | +3.10 | SEK | 1.6x | n/a | 48.45 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-11-13 (46d ago) | N | no fresh catalyst found |
| VU | france | EURONEXT | 167.7 | +2.88 | EUR | 1.5x | n/a | 163.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-09-21 (99d ago) | — | no catalyst lookup (outside the per-run budget) |
| HOME | spain | BME | 19.67 | -2.82 | EUR | 4.2x | n/a | 20.24 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | US line (NASDAQ:EJH) | 2026-07-27 (155d ago) | N | Special dividend of EUR0.82294 goes ex on 2026-12-29 (annual EUR1.60, ~7.9% yield), so the price adjusts mechanically rather than on news |
| ART | spain | BME | 29.5 | +2.79 | EUR | 1.4x | n/a | 28.70 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | US line (OTC:SURRF) | 2026-07-28 (154d ago) | — | no catalyst lookup (outside the per-run budget) |
| FIA1S | finland | OMXHEX | 5.835 | -2.75 | EUR | 1.3x | n/a | 6.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-10-27 (63d ago) | N | no fresh catalyst found - latest company item is the Baltic network expansion to six destinations for summer 2027 (2026-12-23) |
| SENSO | finland | OMXHEX | 28.42 | +2.60 | EUR | 0.7x | n/a | 27.70 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | live | none | 2026-09-03 (117d ago) | — | no catalyst lookup (outside the per-run budget) |

## AU (ASX) — Headline table

| Ticker | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## APAC/Gulf — Headline table

| Ticker | Market | Venue | Close | Chg % | Currency | Move vs avg daily | Move vs guidance change | Ref close | Ref source | Ref asof | Session asof | Settle | US tradeable | Last earnings | Earn | Catalyst |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMTD | indonesia | IDX | 765 | +24.39 | IDR | 4.3x | n/a | 615.00 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GOLD | indonesia | IDX | 500 | +24.38 | IDR | 4.3x | n/a | 402.00 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | US line (OTC:GGSM) | — | — | no catalyst lookup (outside the per-run budget) |
| 9618 | ksa | TADAWUL | 60 | -21.00 | SAR | 2.5x | n/a | 75.95 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 300521 | china | SZSE | 19.72 | +20.02 | CNY | 5.4x | n/a | 16.43 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 301288 | china | SZSE | 21.1 | +20.02 | CNY | 4.0x | n/a | 17.58 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 688244 | china | SSE | 19.07 | +20.01 | CNY | 3.4x | n/a | 15.89 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | 2025-04-29 (609d ago) | — | no catalyst lookup (outside the per-run budget) |
| CHLOGIST | india | BSE | 6.06 | +20.00 | INR | 5.0x | n/a | 5.05 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GCSL | india | NSE | 562.45 | -20.00 | INR | 6.1x | n/a | 703.05 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| CLOUD | india | BSE | 41.06 | -19.99 | INR | 5.7x | n/a | 51.32 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | US line (NASDAQ:DSY) | — | — | no catalyst lookup (outside the per-run budget) |
| BIZ | thailand | SET | 5.78 | +11.15 | THB | 6.6x | n/a | 5.20 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| GRAMMY | thailand | SET | 4.54 | -8.84 | THB | 5.9x | n/a | 4.98 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| MIM | singapore | SGX | 1.63 | +7.95 | SGD | 2.1x | n/a | 1.51 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | 2026-10-23 (67d ago) | N | no fresh catalyst found - latest company item is the S$23m Singapore research centre funded from IPO proceeds (2026-12-14) |
| PLAT | thailand | SET | 1.76 | +5.39 | THB | 2.8x | n/a | 1.67 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| G92 | singapore | SGX | 1.18 | +5.36 | SGD | 2.9x | n/a | 1.12 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | 2026-11-12 (47d ago) | N | Cooperation framework agreement with WEPEC, the Dalian refinery, for long-term international jet-fuel and oil-product sales (2026-12-28) |
| 2110 | ksa | TADAWUL | 182.6 | +4.34 | SAR | 1.5x | n/a | 175.00 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | — | — | no catalyst lookup (outside the per-run budget) |
| 2084 | ksa | TADAWUL | 8.16 | +4.08 | SAR | 3.4x | n/a | 7.84 | yahoo_chart_daily | 2026-12-28 | 2026-12-29 | settled | none | 2026-11-05 (54d ago) | — | no catalyst lookup (outside the per-run budget) |
| G07 | singapore | SGX | 18.9 | +3.62 | SGD | 4.9x | n/a | 18.24 | yahoo_chart_daily | 2026-12-27 | 2026-12-28 | settled | none | 2023-08-02 (1245d ago) | N | no fresh catalyst found - the news harvest matched Great Eastern Shipping, a different company |

## Source health

- scanner_calls: 57 | scanner_errors: 0
- markets_scanned: US + 17 EU/UK + ASX + 7 APAC/Gulf (india, thailand, indonesia, china, singapore, newzealand, ksa)
- pipeline_version: 2026-12-27.1
- eu_venue_duplicates_dropped: 0 (rows that carried one company quoted on several venues of the same market; the market's PRIMARY venue is kept - its print is the official close and the only one whose implied reference base matches the venue's own prior close)
- eu_backfilled_rows: 0 (rows published because a market's slot was freed by a row that died at the reference-close gate - a dead row must not take its market's slot with it)
- reference_close_fallback_symbols: 0 (rows whose Yahoo symbol does not exist, resolved through another spelling of the SAME company - checked against Yahoo's own name for it, never a guess)
- et_clock: zoneinfo America/New_York (DST-aware; a fixed UTC-4 mislabels every winter fire)
- premarket_window: 04:00-09:30 ET, resolved with zoneinfo (09:00-14:30 UTC in winter, 08:00-13:30 UTC in summer)
- session_selection: by DATE and order, never by a modal time-of-day. Yahoo stamps a daily bar at the session open, so the ET stamp of the SAME session shifts by one hour across a DST boundary; a modal filter kept the OLDER bars and discarded the NEWEST ones, which rolled the base back to the prior-prior session (66 US + 21 ASX rows lost on 2026-11-03, 24 of 25 ASX rows lost on 2026-11-04).
- yahoo_calls: 86 | yahoo_429: 0 | yahoo_errors: 0 | yahoo_breaker: closed
- reference_close (screener vs Yahoo, resolved BEFORE the tables were built): agree=62 mismatch=15 unverified=0 stale_reference=15
  method: the screener's implied reference close (close / (1 + change/100)) is compared
  with Yahoo's own reference close. A match proves the move was measured against the
  TRUE prior close; a mismatch means the row sits on a STALE reference (phantom move).
  Coverage: every row of the US headline, US QUIET, EU/UK and ASX tables is checked.
  Yahoo bar mode: {"closed": 41, "live": 21} (closed = last completed session bar;
  live = in-progress EU/UK session bar, which is what a weekday 08:00 ET EU move needs)
  live drift between the screener snapshot and the later Yahoo print: median=0.00pp max=1.01pp (expected on a live market)
- cross_check mismatches: [{"region": "uk", "symbol": "SSIC.L", "tv": 6.944, "yahoo": 6.944, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 72.0, "yahoo_ref": 72.0, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-24", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-24 -> session 2026-12-29, 5 days)"}, {"region": "uk", "symbol": "0A9M.L", "tv": -4.357, "yahoo": -4.357, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 51.18, "yahoo_ref": 51.18, "yahoo_date": "2026-12-23", "yahoo_ref_date": "2026-12-16", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-16 -> session 2026-12-23, 7 days)"}, {"region": "uk", "symbol": "HBR.L", "tv": 3.947, "yahoo": 3.87, "delta": 0.077, "ref_delta_pct": null, "tv_implied_ref": 258.4, "yahoo_ref": 258.4, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-24", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-24 -> session 2026-12-29, 5 days)"}, {"region": "uk", "symbol": "RPI.L", "tv": 3.4, "yahoo": 3.445, "delta": -0.045, "ref_delta_pct": null, "tv_implied_ref": 580.5, "yahoo_ref": 580.5, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-24", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-24 -> session 2026-12-29, 5 days)"}, {"region": "uk", "symbol": "ENOG.L", "tv": 3.306, "yahoo": 3.08, "delta": 0.226, "ref_delta_pct": null, "tv_implied_ref": 665.5, "yahoo_ref": 665.5, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-24", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-24 -> session 2026-12-29, 5 days)"}, {"region": "uk", "symbol": "HAS.L", "tv": 3.269, "yahoo": 3.526, "delta": -0.257, "ref_delta_pct": null, "tv_implied_ref": 78.0, "yahoo_ref": 78.0, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-24", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-24 -> session 2026-12-29, 5 days)"}, {"region": "uk", "symbol": "KNOS.L", "tv": 2.53, "yahoo": 2.614, "delta": -0.084, "ref_delta_pct": null, "tv_implied_ref": 1186.0, "yahoo_ref": 1186.0, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-24", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-24 -> session 2026-12-29, 5 days)"}, {"region": "AU", "symbol": "VUL.AX", "tv": 10.197, "yahoo": 10.197, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 1.52, "yahoo_ref": 1.52, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-29, 6 days)"}, {"region": "AU", "symbol": "4DX.AX", "tv": 5.607, "yahoo": 5.607, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 2.14, "yahoo_ref": 2.14, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-29, 6 days)"}, {"region": "AU", "symbol": "ALK.AX", "tv": -5.367, "yahoo": -5.367, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 1.77, "yahoo_ref": 1.77, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-29, 6 days)"}, {"region": "AU", "symbol": "TEA.AX", "tv": 5.026, "yahoo": 5.026, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 9.55, "yahoo_ref": 9.55, "yahoo_date": "2026-12-29", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-29, 6 days)"}, {"region": "indonesia", "symbol": "PKPK.JK", "tv": -90.357, "yahoo": -3.571, "delta": -86.786, "ref_delta_pct": 900.0, "tv_implied_ref": 7000.0, "yahoo_ref": 700.0, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-27", "verdict": "stale_reference"}, {"region": "newzealand", "symbol": "HLG.NZ", "tv": -3.178, "yahoo": -3.178, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 13.53, "yahoo_ref": 13.53, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "newzealand", "symbol": "GNZ.NZ", "tv": -2.813, "yahoo": -2.813, "delta": -0.0, "ref_delta_pct": null, "tv_implied_ref": 1.955, "yahoo_ref": 1.955, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}, {"region": "newzealand", "symbol": "MEL.NZ", "tv": 2.792, "yahoo": 2.792, "delta": 0.0, "ref_delta_pct": null, "tv_implied_ref": 5.73, "yahoo_ref": 5.73, "yahoo_date": "2026-12-28", "yahoo_ref_date": "2026-12-23", "verdict": "stale_reference_date", "why": "the feed skipped a session (base 2026-12-23 -> session 2026-12-28, 5 days)"}]
- rows_dropped_stale_ref: 15 (rows whose screener-implied reference close disagreed with Yahoo's by more than 0.5%; they are dropped, not published)
- rows_dropped_unresolved_ref: 0 (rows whose reference close could not be resolved from Yahoo at all - the base of the move is unverifiable, so the row is dropped rather than published with a '—' base)
- us_premarket_check (Yahoo 1-min pre/post feed vs the screener pre-market column, base = the IMMEDIATELY prior session's close): checked=9 within_1pp=7 within_3pp=8 unavailable=0
  us_premarket outliers (>3pp; thin pre-market books, not a screener error): [{"symbol": "LZM", "tv": 25.943, "yahoo": 16.038, "delta": 9.905, "yahoo_asof": "08:09"}]
- markets_with_lt5_rows: ['uk:less=1', 'germany:egreater=1', 'germany:less=0', 'france:egreater=3', 'france:less=0', 'netherlands:egreater=0', 'netherlands:less=0', 'belgium:egreater=0', 'belgium:less=0', 'portugal:egreater=0', 'portugal:less=0', 'ireland:egreater=0', 'ireland:less=0', 'italy:egreater=0', 'italy:less=0', 'switzerland:egreater=0', 'switzerland:less=0', 'spain:egreater=1', 'spain:less=1', 'sweden:less=1', 'norway:egreater=3', 'norway:less=1', 'denmark:egreater=0', 'denmark:less=0', 'finland:egreater=1', 'finland:less=1', 'poland:less=0', 'austria:egreater=0', 'austria:less=0', 'greece:egreater=1', 'greece:less=0', 'thailand:less=4', 'singapore:less=0', 'newzealand:egreater=2', 'newzealand:less=2']
  NOTE: this fires per market AND direction, so it is NOT a coverage-failure signal on
  its own. A 'less' count of 0-3 means almost nothing fell more than 2.5% that session
  (a broad up-day); a small 'egreater' count usually means a small market with few
  names above the $1B market-cap floor. Check the median change before calling it a gap.
- filters: volume>10000 (removes stale-reference rows), country=home for EU/UK/AU,
  exchange drop-list for US, US venue allow-list, US preferred (slash ticker) excluded
- pass_b2 (US pre-market gap scan - "gapped today, flat yesterday"): candidates=2 deduped_against_pass_a_b=1 published=1 (up=2 down=0)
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
- bod_no_extended_hours: 99 (deferred to the next scan; not in the headline table)
- earnings_source: screener `earnings_release_date` (last FULL report) + `earnings_release_next_date` (next scheduled)
- earnings_caveat: `earnings_release_date` does NOT capture preliminary, guidance or
  restructuring releases. On 2026-10-23 LKQ fell 22.47% on a preliminary Q3 miss while
  the field still read 2026-07-30. ALWAYS confirm the earnings-driven flag against the
  headline itself; the calendar field is a screen, not a verdict.
- us_line_index: ok (US-listed lines for the 25 foreign home countries, both scanner types; the `US tradeable` column is ADR / US-listed / none)
- catalyst_note: Catalyst lookups: 0 US + 11 EU + 2 AU + 3 APAC/Gulf = 16 per run - the skill's cap, allocated by the evidence gap.
- catalyst_merge: region-matched - a row may only use a catalog entry from its OWN region;
  the same ticker on another venue is a different company and is not used.
- catalyst_budget: 1 US + 10 EU + 2 AU + 3 APAC/Gulf = 16 lookups per run (cap 16), allocated by the evidence gap: the US slice covers the rows whose earnings event can still explain today's move, the EU/AU/APAC floors are never squeezed because no bulk calendar reaches those markets, and whatever the US slice does not need goes to the region with the most unexplained rows; 1 of the US lookups are the outlier reserve (the largest US movers that no dated earnings event explains, |move| >= 15%: LZM)
- earnings_calendar: Nasdaq public earnings calendar (calls=2 errors=2 symbols=0, 6 date(s) not called after the origin was proven unreachable) - the source of record for the US earnings date, and the ranking key for the search budget
- earnings_field_stale_rows: 0 (the bulk earnings calendar did not answer, so the screener's field COULD NOT be cross-checked against it - a stale date in the US table is POSSIBLE and is not detected)
- earnings_dates: the published `Last earnings` date by source - catalog (researched) 0, calendar 0, asx 0, screener 47. The chain is researched -> calendar (US) -> ASX feed (AU) -> the screener's field, which is the FALLBACK and the one that lags (2026-11-12: NBIS carried the previous quarter's date on the morning it reported, and MEKO, NORBT and FG carried July and August dates on the morning they all reported).
- earnings_calendar_fallback: none (0 US row(s) got their earnings event from the screener's own fields because the bulk calendar had no record for them, of which 0 are FRESH - the calendar is the source of record when it answers and this screen stands in when it does not; the tier only decides who gets looked up, the research publishes the verdict)
- asx_announcements: 0 results-classified announcement(s) for the last ASX session (calls=1 errors=0); the announcement date IS the report date, and the meeting/AGM/offer/assay headlines are excluded because they are not reports
- earnings_date_quality: 0 of 15 markets that publish rows publish a FRESH earnings date (median age <= 14d); the table below gives each market's rows, the rows with NO date at all, the median age of the published date and the rows within 7 and 30 days - the reader sees the input quality instead of trusting it
| market | rows | no date | median age | <=7d | <=30d |
|---|---|---|---|---|---|
| au | 0 | 0 | n/a | 0 | 0 |
| china | 3 | 2 | 609d | 0 | 0 |
| finland | 2 | 0 | 117d | 0 | 0 |
| france | 3 | 0 | 96d | 0 | 0 |
| germany | 1 | 0 | 442d | 0 | 0 |
| greece | 1 | 0 | 47d | 0 | 0 |
| india | 3 | 3 | n/a | 0 | 0 |
| indonesia | 2 | 2 | n/a | 0 | 0 |
| ksa | 3 | 2 | 54d | 0 | 0 |
| norway | 4 | 1 | 55d | 0 | 0 |
| poland | 4 | 0 | 40d | 0 | 1 |
| singapore | 3 | 0 | 67d | 0 | 0 |
| spain | 2 | 0 | 155d | 0 | 0 |
| sweden | 4 | 0 | 67d | 0 | 0 |
| thailand | 3 | 3 | n/a | 0 | 0 |
| us | 9 | 0 | 53d | 0 | 0 |
- earnings_tiers: fresh=0 near=0 (fresh = the report is dated on the scan date, near = the previous session)
- one_table_rule: each name appears exactly once, in exactly one table, with its
  catalyst in that row's last column. There is no separate catalysts section.
- data_date: US regular session close of the prior trading day; extended-hours columns
  carry the prior session's prints
- settlement_state: 17 settled, 21 live (a live row's move is a mid-session snapshot, not the session's result)
- rows_per_market (EU/UK, cap 4/market): {'sweden': 4, 'germany': 1, 'norway': 4, 'poland': 4, 'france': 3, 'greece': 1, 'spain': 2, 'finland': 2} — the cap stops one thin market taking the table; the EU/UK table was 28% Sweden over nine runs (73 of 264 rows) while Belgium and Greece never appeared once.
- rows_per_market (APAC/Gulf, cap 3/market): {'indonesia': 3, 'ksa': 3, 'china': 3, 'india': 3, 'thailand': 3, 'singapore': 3, 'newzealand': 3}
- deprecations: mcp__tradingview-advanced__*, mcp__tradingview__*, mcp__financekit__*,
  mcp__stocktwits__* are ABSENT in Cloud sessions (tool_search 0 hits; connector catalog
  holds only media + credential tools). The public screener replaces them.

- degraded_sources: 1
  (the chat reply's `errors:` MUST equal this number - one entry per degraded
  source, not one per run)
  1. nasdaq_earnings_calendar — 2 of 2 called date(s) did not answer (TLS ok, HTTP/2 stream closed with INTERNAL_ERROR; the HTTP/1.1 retry also failed (timed out); 6 further date(s) were not called after the origin was proven unreachable); the US earnings dates fell back to the screener's own fields, whose LAST-report date can lag a quarter and whose NEXT-report date is only a SCREEN

## Audit line

`earnings-reaction target=earnings-reactions:2026-12-29 candidates=320 amc_reactions=0 pre_gaps=9 eu_reactions=16 asx_reactions=0 apac_reactions=17 catalyst_lookups=16 bod=99 pass_b2_candidates=2 pass_b2_dedup=1 pass_b2_published=1 earnings_calendar_rows=0 earnings_tiers_fresh=0 earnings_tiers_near=0 earnings_field_stale_rows=0 calendar_fallback_rows=0 calendar_fallback_fresh=0 suspect_stale_field_rows=0 earnings_dates_catalog=0 earnings_dates_asx=0 asx_ann_rows=0 rows_dropped_stale_ref=15 rows_dropped_unresolved_ref=0 degraded_sources=1`
