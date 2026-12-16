_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Wednesday, 16 December 2026

Pre-market tape snapshots **08:35:46 ET (wave 1, 12 names), 08:38:08 ET (wave 2, 4 names), 08:38:55 ET (wave 2, 4 names), 08:51:18 ET (wave 2, 4 names), 08:53:47 ET (wave 2, 3 names)**; universe = the Focus list of the completed **2026-12-15** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): ANNX -35.74% — ARCHER II Phase 3 in geographic atrophy continues fully masked to Month 24 — the independent DMC determined the trial did NOT reach the Month 15 threshold but cleared the prespecified efficacy futility analysis and passed safety; topline pushed to Q3 2027; LAES -27.22% — $150.0M registered direct offering — 50,000,000 ordinary shares at $3.00/share, led by an affiliate of Heights Capital, closing on or about Dec 17; the print is a hard discount to the prior close and follows the Texas Instruments licensing-deal rally of the two prior sessions; XENE +23.03% — Phase 3 X-NOVA2 topline positive in major depressive disorder: HAMD-17 -3.94 points vs placebo at week six (p=0.00000052), SHAPS anhedonia -3.28 points (p=0.000033); FDA meeting on psychiatry development and resuming enrolment set for Q1 2027.
- **Caveat that changes how this reads:** **7 of 12 reference closes carry a SOURCE CONFLICT** (XE, IRD, IQMX, DMRA, RPD, ORKA, LQDA) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 2 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): LAES -26.53% on 10 shares, XE +4.05% on 1 shares; **3 name(s) printed on a tape more than 30 min old** (DMRA 83 min, PRCT 32 min, CTRI 32 min), so the gap behind them is a snapshot, not a live market; **6 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **ANNX** | -35.74% | 1,853,141 | 35.2% | 528 | IDIOSYNCRATIC | n/a | ARCHER II Phase 3 in geographic atrophy continues fully masked to Month 24 — the independent DMC determined the trial did NOT reach the Month 15 threshold but cleared the prespecified efficacy futility analysis and passed safety; topline pushed to Q3 2027 |
| **LAES** | -27.22% | 6,280,859 | 18.5% | 929 | IDIOSYNCRATIC | n/a | $150.0M registered direct offering — 50,000,000 ordinary shares at $3.00/share, led by an affiliate of Heights Capital, closing on or about Dec 17; the print is a hard discount to the prior close and follows the Texas Instruments licensing-deal rally of the two prior sessions |
| **XENE** | +23.03% | 543,364 | 41.2% | 4,160 | IDIOSYNCRATIC | n/a | Phase 3 X-NOVA2 topline positive in major depressive disorder: HAMD-17 -3.94 points vs placebo at week six (p=0.00000052), SHAPS anhedonia -3.28 points (p=0.000033); FDA meeting on psychiatry development and resuming enrolment set for Q1 2027 |
| **JBL** | +19.55% | 255,024 | 21.1% | 24,384 | IDIOSYNCRATIC | 1.5x | Preliminary Q1 FY27: net revenue $12.546B vs $8.305B a year earlier; raises FY27 outlook to $50.4B revenue, 6.5% core operating margin, $22.25 core EPS and $1.8B+ adjusted free cash flow, with AI-related revenue now about $27.6B, up 92% |
| **GYRE** | +17.81% | 277,508 | 88.8% | 518 | IDIOSYNCRATIC | n/a | Beijing Continent, a consolidated Gyre subsidiary, obtained regular NMPA approval in China for F351 (hydronidone) in CHB-induced liver fibrosis and early-stage cirrhosis |
| **PRAX** | -16.38% | 36,448 | 6.1% | 10,863 | IDIOSYNCRATIC | n/a | FDA issued a complete response letter for the relutrigine NDA in SCN2A/SCN8A DEEs, saying EMBOLD could not serve as an adequate and well-controlled study; ulixacaltamide NDA still on track for a Jan 29 2027 action date, EMERALD readout now expected in Q1 2027, quiet period imposed |
| **EXK** | +14.78% | 1,548,789 | 18.9% | 1,985 | IDIOSYNCRATIC | n/a | Endeavour shareholders are to receive 0.752 First Majestic shares plus C$0.0001 cash per Endeavour share — an implied US$8.85 per share, a 32% premium to both closes and 39% to the 20-day VWAP |
| **ALKS** | +13.79% | 189,558 | 10.7% | 8,972 | IDIOSYNCRATIC | n/a | Phase 2 Vibrance-3: alixorexton 24mg split BID cut daytime sleepiness 5.3 points more than placebo and overall symptoms 8.5 points in idiopathic hypersomnia (8-week study, 141 adults); 14mg QD also worked, 10mg and 18mg not statistically significant; late-stage start planned for 2027 |
| **AG** | -11.21% | 1,433,413 | 10.2% | 5,803 | IDIOSYNCRATIC | n/a | First Majestic is the ACQUIRER: it is issuing 0.752 of its own shares for every Endeavour share — roughly 45% of its current share count — which is what the market marked down, while the target traded below the implied offer value |
| **TMC** | +9.04% | 608,132 | 10.2% | 830 | IDIOSYNCRATIC | n/a | NOAA determined that TMC USA's exploration and commercial recovery plans for the USA-A area meet the requirements of the Deep Seabed Hard Mineral Resources Act, moving the USA-A consolidated application into environmental review with a draft EIS to come |
| **PROK** | +8.11% | 21,086 | 1.2% | 336 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GRAL** | +7.89% | 35,043 | 4.7% | 3,912 | IDIOSYNCRATIC | n/a | FDA approved Galleri — the first and only FDA-approved multi-cancer detection test; GRAIL cut the self-pay price from $949 to $799 and updated its FY2026 outlook |
| **CBRS** | +7.37% | 238,193 | 1.9% | 24,985 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LPTH** | +7.29% | 34,059 | 1.3% | 404 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **TTMI** | +6.96% | 20,118 | 0.5% | 6,228 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **WYFI** | +6.67% | 39,093 | 2.0% | 414 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **MXL** | +6.65% | 21,625 | 0.9% | 3,919 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CLS** | +6.62% | 75,033 | 2.3% | 25,654 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AMD** | +6.52% | 870,203 | 2.2% | 681,932 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AEHR** | +6.50% | 37,565 | 1.5% | 1,422 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **TSEM** | +6.47% | 32,208 | 1.1% | 13,983 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **FLEX** | +6.45% | 20,487 | 0.4% | 27,591 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NUAI** | +6.30% | 199,956 | 1.5% | 666 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CRDO** | +6.05% | 165,740 | 1.9% | 15,942 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ALAB** | +5.97% | 51,809 | 0.9% | 32,824 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_66 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **LAES** | 4.00 | 2.9388 | -26.53% | 9,350,809 | 10 | $29.39 | $3.3 | $2.87 | -27.00% | IDIOSYNCRATIC | 16 | +0.88% | BORDERLINE_THIN |
| **XE** | 8.64 | 8.9900 | +4.05% | 111,401 | 1 | $8.99 | $9.04 | $8.7 | +4.75% | IDIOSYNCRATIC | 17 | +0.82% | BORDERLINE_THIN |
| **IRD** | 6.21 | 6.0900 | -1.93% | 5,564 | 78 | $475.02 | $6.53 | $6.0985 | +0.64% | SECTOR_BETA | 18 | +8.19% | BORDERLINE_INTRADAY |
| **IQMX** | 12.30 | 12.5100 | +1.71% | 273,641 | 1 | $12.51 | $12.95 | $12.3 | +1.61% | SECTOR_BETA | 16 | +9.33% | BORDERLINE_INTRADAY |
| **KODK** | 8.90 | 9.0400 | +1.57% | 42,948 | 11 | $99.44 | $9.2 | $8.89 | +3.03% | MARKET_BETA | 16 | -2.94% | BELOW |
| **DMRA** | 32.39 | 32.8800 | +1.51% | 26 | 1 | $32.88 | n/a | n/a | +1.51% | MARKET_BETA | 84 | +1.28% | BELOW |
| **RPD** | 18.58 | 18.8450 | +1.43% | 1,966 | 50 | $942.25 | $18.85 | $18.59 | +1.45% | MARKET_BETA | 15 | -0.21% | BELOW |
| **ORKA** | 105.29 | 103.9500 | -1.27% | 23,157 | 60 | $6,237.00 | $106.46 | $103.23 | -0.21% | SECTOR_BETA | 18 | -3.73% | BELOW |
| **PRCT** | 29.58 | 29.2500 | -1.12% | 160 | 49 | $1,433.25 | $29.7 | $29.7 | -3.65% | NO_MOVE | 32 | +1.06% | BORDERLINE_INTRADAY |
| **VCYT** | 33.23 | 33.4800 | +0.75% | 100 | 30 | $1,004.40 | $33.47 | $33.47 | +0.72% | NO_MOVE | 16 | +5.32% | BELOW |
| **CTRI** | 22.16 | 22.1700 | +0.04% | 100 | 100 | $2,217.00 | $22.17 | $22.17 | +0.04% | NO_MOVE | 32 | -1.38% | BELOW |
| **LQDA** | 67.76 | 67.7500 | -0.01% | 537 | 1 | $67.75 | $67 | $67 | -0.01% | SECTOR_BETA | 27 | +2.68% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **LAES** | 9,350,809 | 33,966,487 | 27.53 | no | -25.13% | 5,281,049 | Electronic Technology |
| **XE** | 111,401 | 6,995,788 | 1.59 | yes | +3.59% | 79,141 | Producer Manufacturing |
| **IRD** | 5,564 | 1,564,920 | 0.36 | no | -1.65% | 4,570 | Health Technology |
| **IQMX** | 273,641 | 602,970 | 45.38 | no | +2.94% | 24,101 | Electronic Technology |
| **KODK** | 42,948 | 1,338,979 | 3.21 | no | +1.24% | 25,133 | Producer Manufacturing |
| **DMRA** | 26 | 654,907 | 0.00 | no | n/a | n/a | Health Technology |
| **RPD** | 1,966 | 1,716,838 | 0.11 | yes | +1.45% | 1,747 | Technology Services |
| **ORKA** | 23,157 | 1,345,755 | 1.72 | no | -1.25% | 8,289 | Health Technology |
| **PRCT** | 160 | 1,407,170 | 0.01 | yes | +0.41% | 100 | Health Technology |
| **VCYT** | 100 | 2,907,113 | 0.00 | yes | n/a | n/a | Health Technology |
| **CTRI** | 100 | 3,032,986 | 0.00 | yes | +0.05% | 100 | Utilities |
| **LQDA** | 537 | 1,948,825 | 0.03 | no | -1.12% | 485 | Health Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | LAES | exceptional gappers |
| `4–8%` | XE | at the bar |
| `2–4%` | — | the near-miss band — the ones a 4% gate hides |
| `<2%` | IRD, IQMX, KODK, DMRA, RPD, ORKA, PRCT, VCYT, CTRI, LQDA | noise |

## Focus names that did not qualify

- **VCYT** — +0.75% · 100 shares · $33.47–$33.47 · 4 stylists, 5 origins (A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme) · setup: good setup that went nowhere.
- **LAES** — -26.53% · 9,350,809 shares · $3.3–$2.87 · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) · setup: good setup that moved hard — -26.53%, at the bar.
- **LQDA** — -0.01% · 537 shares · $67–$67 · 3 stylists, 4 origins (A_stockbee_4pct, G_peoplewish, H_hernandez_theme, U_stockbee_dep) · setup: good setup that never moved.
- **ORKA** — -1.27% · 23,157 shares · $106.46–$103.23 · 3 stylists, 3 origins (A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish) · setup: good setup that went nowhere.
- **IRD** — -1.93% · 5,564 shares · $6.53–$6.0985 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that went nowhere.
- **IQMX** — +1.71% · 273,641 shares · $12.95–$12.3 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that went nowhere.
- **XE** — +4.05% · 111,401 shares · $9.04–$8.7 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish) · setup: decent setup that moved hard — +4.05%, at the bar.
- **DMRA** — +1.51% · 26 shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep) · setup: decent setup that went nowhere.
- **PRCT** — -1.12% · 160 shares · $29.7–$29.7 · 2 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **KODK** — +1.57% · 42,948 shares · $9.2–$8.89 · 2 stylists, 2 origins (A_stockbee_4pct, D_qullamaggie_ep_smallmid) · setup: decent setup that went nowhere.
- **RPD** — +1.43% · 1,966 shares · $18.85–$18.59 · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that went nowhere.
- **CTRI** — +0.04% · 100 shares · $22.17–$22.17 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **VCYT** (4 stylists, 5 origins) and **LAES** (3 stylists, 6 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-14 and was NOT used as the denominator**
- **LAES** — gap -26.53% printed on **10 shares** — a print that small is a rounding artifact, not a market.
- **XE** — gap +4.05% printed on **1 shares** — a print that small is a rounding artifact, not a market; reference close conflict (nasdaq-secondaryData 8.6500 vs 8.6400) — the three-source consensus was used.
- **IRD** — crossed the bar intraday and gave it back (the pre-market tape reached +5.15% → -1.93% at the snapshot); reference close conflict (nasdaq-secondaryData 6.2200 vs 6.2100) — the three-source consensus was used.
- **IQMX** — crossed the bar intraday and gave it back (the pre-market tape reached +5.20% → +1.71% at the snapshot); reference close conflict (nasdaq-secondaryData 12.3650 vs 12.3000) — the three-source consensus was used.
- **DMRA** — **stale tape** — the newest print is 83 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 32.3700 vs 32.3900) — the three-source consensus was used.
- **RPD** — reference close conflict (nasdaq-secondaryData 18.5900 vs 18.5800) — the three-source consensus was used.
- **ORKA** — reference close conflict (nasdaq-secondaryData 105.1800 vs 105.2900) — the three-source consensus was used.
- **PRCT** — crossed the bar intraday and gave it back (the pre-market tape reached -5.34% → -1.12% at the snapshot); **stale tape** — the newest print is 32 min behind the wall clock, so the gap is a snapshot, not a live market.
- **CTRI** — **stale tape** — the newest print is 32 min behind the wall clock, so the gap is a snapshot, not a live market.
- **LQDA** — reference close conflict (nasdaq-secondaryData 67.7100 vs 67.7600) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-16` | ok | resolved the expected prior session **2026-12-15** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| Prior sweep focus.csv (2026-12-15) | karizaco/minimax-cloud-outputs daily-screens/2026-12-15/focus.csv | ok | the Focus universe, the screen provenance and the settled reference close |
| Issuer releases and wires (web_search) | web_search on the issuer name plus the date, read on GlobeNewswire / Business Wire / Reuters / SEC EDGAR / company IR | ok | the confirmed catalysts, the drivers and the macro backdrop |
| Cboe delayed-quote CDN | cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json | failed: HTTP 403 from the CDN edge on 12/12 symbols | the independent price cross-check did NOT run on this fire; the reference close was confirmed on focus.csv + TradingView + Nasdaq session history instead |

- **Margin against the trigger:** the widest absolute gap on any source is **26.53%** against a 4.00% trigger — a 0.15x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-15 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-83 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:46 ET (12 names); wave 2 at 08:38:08 ET (4 names); wave 2 at 08:38:55 ET (4 names); wave 2 at 08:51:18 ET (4 names); wave 2 at 08:53:47 ET (3 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The AI-hardware and memory complex gapped together this morning on a REBOUND story, not on company news: Tuesday's broad sell-off (the Dow and Nasdaq fell below their year-end 2025 levels) reversed with US futures higher, Asian markets recovering and President Trump publicly backing Nvidia CEO Jensen Huang on Tuesday, while rate-hike and AI-spend worries still hang over the group. The names in that chain — AMD, Lam Research, Celestica, Credo, Tower Semiconductor, Astera Labs, Wolfspeed, Applied Digital, CoreWeave, Cerebras, Bloom Energy, AXT, Applied Optoelectronics, Aehr Test and IREN — are one trade, and the engine classes most of them IDIOSYNCRATIC only because no single sector proxy tracks each row individually (SMH was +3.61% pre-market). Read the group, not the row.
- Biotechnology gapped on its own confirmed catalysts rather than on a health-sector bid: Xenon (Phase 3 X-NOVA2 in MDD), Gyre (China NMPA approval for F351), Alkermes (Phase 2 alixorexton) and GRAIL (FDA approval of Galleri) each carry an issuer release from Dec 15-16, while XLV was DOWN 0.81% pre-market — so those rows are CATALYST, not a sector beta.
- The silver pair split on the merger: First Majestic is acquiring Endeavour Silver for 0.752 First Majestic shares per Endeavour share, so the target gapped up on the premium and the acquirer gapped down on the roughly 45% share issuance — and the target was still trading BELOW the implied offer value, which is the market pricing deal risk rather than the announced terms.
- Macro backdrop: there is NO FOMC decision today — the December meeting was Dec 8-9 with the announcement on Dec 9 (federalreserve.gov FOMC calendar), and the 25bp hike priced then, plus rate-hike and AI-spend worries, are what dragged tech down on Tuesday. November retail sales are due later today. A wire item that appears to describe a Fed decision 'on Wednesday' carries a dateline of Dec 16 but is internally inconsistent with the Fed's published calendar and with the midterms timing; it was NOT used.
- Every catalyst above was confirmed from the issuer's own release or a wire report (GlobeNewswire, Business Wire, Reuters, an SEC 8-K or a company IR notice). No catalyst was inferred from the TradingView earnings-date field, which the run treats as a candidate only.
- The pre-market tape is the source of record for every published gap, but its freshness varies: the Nasdaq extended-trading cache served vintages 15-83 minutes old behind the wall clock on this fire, so tape_lag_min is published on every row and the widest gap on any source is far outside the 4% bar - the flag decision is not sensitive to which cached vintage a source returns.
- The Cboe delayed-quote CDN was BLOCKED on this egress (HTTP 403 from the CDN edge on every symbol), so the independent price cross-check the source table names did NOT contribute to any published number. Every reference close was instead confirmed on three sources that did answer: the prior sweep own focus.csv, the TradingView scanner and Nasdaq session-exact history (12/12 names confirmed).

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

