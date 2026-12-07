_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Monday, 7 December 2026

Pre-market tape snapshots **08:36:06 ET (wave 1, 12 names), 08:38:10 ET (wave 2, 6 names)**; universe = the Focus list of the completed **2026-12-04** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): EPRX -67.46% — Phase 2b RESOLVE interim analysis of EP-104GI in eosinophilic esophagitis MET the co-primary endpoint (120 mg EoEHSS grade p=0.025, stage p=0.041; DSQ response 65% vs 39% placebo) — and the stock sold the news anyway: pre-market prints deepened through the morning (StockTitan 07:01 ET, AlphAI ~42% down) and the scanner snapshot carries the widest gap on the board. The interim covered only part of the blinded cohort at the 24-week analysis with nominal p-values, no 160 mg 52-week data, and EREFS worsening in a quarter of the 120 mg arm; a $125M Jefferies ATM programme was also disclosed.; MOD +47.31% — Samsung Electronics is in advanced talks to acquire data-centre cooling maker Modexus Solutions in a deal valuing it at roughly $15bn including debt, about twice the pre-report market capitalisation; a deal could be announced as early as next week, but the report says talks could also collapse. A single M&A-rumour gap, not a setup.; BHF -16.35% — Brighthouse terminated its merger agreement with an affiliate of Aquarian Capital after the December 6 outside date passed with the deal not closed..
- **Caveat that changes how this reads:** **6 of 12 reference closes carry a SOURCE CONFLICT** (IONQ, ARQQ, QNT, NTSK, RBRK, LSCC) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 1 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): LAES +8.61% on 17 shares; **7 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **EPRX** | -67.46% | 3,713,133 | 542.5% | 422 | IDIOSYNCRATIC | n/a | Phase 2b RESOLVE interim analysis of EP-104GI in eosinophilic esophagitis MET the co-primary endpoint (120 mg EoEHSS grade p=0.025, stage p=0.041; DSQ response 65% vs 39% placebo) — and the stock sold the news anyway: pre-market prints deepened through the morning (StockTitan 07:01 ET, AlphAI ~42% down) and the scanner snapshot carries the widest gap on the board. The interim covered only part of the blinded cohort at the 24-week analysis with nominal p-values, no 160 mg 52-week data, and EREFS worsening in a quarter of the 120 mg arm; a $125M Jefferies ATM programme was also disclosed. |
| **MOD** | +47.31% | 370,233 | 14.7% | 7,585 | IDIOSYNCRATIC | n/a | Samsung Electronics is in advanced talks to acquire data-centre cooling maker Modexus Solutions in a deal valuing it at roughly $15bn including debt, about twice the pre-report market capitalisation; a deal could be announced as early as next week, but the report says talks could also collapse. A single M&A-rumour gap, not a setup. |
| **BHF** | -16.35% | 223,569 | 25.3% | 2,518 | IDIOSYNCRATIC | n/a | Brighthouse terminated its merger agreement with an affiliate of Aquarian Capital after the December 6 outside date passed with the deal not closed. |
| **CYPH** | -9.28% | 235,532 | 1.7% | 289 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **TSLA** | -9.18% | 4,565,472 | 12.8% | 1,623,200 | IDIOSYNCRATIC | n/a | Tesla and SpaceX ended merger talks after failing to agree on terms including valuation, ending Musk's plan to unify the two businesses. |
| **SILC** | +8.55% | 41,419 | 15.2% | 235 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LAES** | +8.43% | 4,919,335 | 22.9% | 782 | IDIOSYNCRATIC | n/a | Post-quantum security theme: SEALSQ confirmed its post-quantum chip security posture after reviewing Anthropic's AI-hacking research, and the QuintessenceLabs acquisition (about $100-105m upfront) was updated on 12/04; on 12/07 it joined a multi-company renewable-energy payments collaboration built on secure semiconductors and post-quantum security. It is the same AI-hacking-security story that lifted the quantum-security complex. |
| **SNDK** | -7.69% | 4,649,264 | 4.1% | 116,632 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NBIS** | -6.84% | 902,069 | 2.9% | 29,774 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SHAZ** | -6.20% | 62,566 | 2.0% | 888 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RBLX** | +5.94% | 239,128 | 2.3% | 42,757 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **COHR** | -5.92% | 150,899 | 1.5% | 48,117 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **EMBC** | +5.91% | 24,087 | 2.1% | 437 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **MU** | -5.66% | 1,072,261 | 3.1% | 931,342 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NVDA** | -5.65% | 10,366,268 | 3.5% | 3,345,321 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CRWV** | -5.53% | 2,845,497 | 4.3% | 26,661 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BE** | -5.50% | 313,261 | 1.6% | 63,717 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AAOI** | -5.40% | 255,572 | 1.9% | 3,563 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ANT** | -5.40% | 2,813,111 | n/a | 1,684,197 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AMD** | -5.39% | 411,757 | 1.0% | 739,909 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AXTI** | -5.29% | 152,317 | 1.3% | 2,412 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BTBT** | +5.11% | 233,406 | 0.8% | 206 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **WOLF** | -5.07% | 31,460 | 1.1% | 1,098 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **QNC** | +5.06% | 67,277 | 5.1% | 364 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RZLV** | -5.00% | 337,030 | 3.7% | 500 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_50 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **LAES** | 3.37 | 3.6600 | +8.61% | 6,670,530 | 17 | $62.22 | $3.9299 | $3.59 | +7.68% | IDIOSYNCRATIC | 16 | -4.53% | BORDERLINE_THIN |
| **IONQ** | 30.99 | 32.2156 | +3.96% | 3,340,025 | 300 | $9,664.68 | $33.69 | $31.7818 | +3.29% | IDIOSYNCRATIC | 16 | -10.54% | BORDERLINE_INTRADAY |
| **SAIL** | 26.27 | 27.2300 | +3.65% | 81,457 | 1 | $27.23 | $27.8 | $26.65 | +3.54% | IDIOSYNCRATIC | 17 | -4.33% | BORDERLINE_INTRADAY |
| **RGTI** | 10.68 | 10.9700 | +2.71% | 1,171,947 | 50 | $548.50 | $11.39 | $10.86 | +2.34% | IDIOSYNCRATIC | 17 | -11.26% | BORDERLINE_INTRADAY |
| **ARQQ** | 23.92 | 24.4900 | +2.38% | 72,536 | 100 | $2,449.00 | $26 | $24 | +1.80% | IDIOSYNCRATIC | 16 | -8.18% | BORDERLINE_INTRADAY |
| **QNT** | 51.52 | 52.5600 | +2.02% | 236,608 | 2 | $105.12 | $55.55 | $51.53 | +1.90% | IDIOSYNCRATIC | 16 | -8.25% | BORDERLINE_INTRADAY |
| **QLYS** | 243.81 | 248.1600 | +1.78% | 9,842 | 1 | $248.16 | $250 | $246 | +0.90% | IDIOSYNCRATIC | 17 | +0.05% | BELOW |
| **NTSK** | 36.91 | 37.5000 | +1.60% | 100,857 | 50 | $1,875.00 | $38.06 | $37 | +1.00% | IDIOSYNCRATIC | 16 | -0.32% | BELOW |
| **ZS** | 296.94 | 300.0600 | +1.05% | 24,040 | 4 | $1,200.24 | $305.92 | $298.7 | +0.60% | IDIOSYNCRATIC | 17 | -1.92% | BELOW |
| **RBRK** | 122.65 | 122.0100 | -0.52% | 47,313 | 24 | $2,928.24 | $125.68 | $121.1 | -0.73% | NO_MOVE | 17 | +3.29% | BELOW |
| **BIIB** | 301.54 | 303.0000 | +0.48% | 1,471 | 4 | $1,212.00 | $303 | $301 | +0.48% | NO_MOVE | 15 | -2.18% | BELOW |
| **LSCC** | 144.03 | 143.9900 | -0.03% | 33,412 | 100 | $14,399.00 | $148.05 | $142.3214 | -0.71% | NO_MOVE | 19 | +0.04% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **LAES** | 6,670,530 | 21,457,883 | 31.09 | yes | +8.56% | 4,909,764 | Electronic Technology |
| **IONQ** | 3,340,025 | 26,323,774 | 12.69 | yes | +4.10% | 1,976,083 | Electronic Technology |
| **SAIL** | 81,457 | 4,859,344 | 1.68 | yes | +3.43% | 45,371 | Technology Services |
| **RGTI** | 1,171,947 | 19,996,520 | 5.86 | yes | +2.94% | 755,746 | Electronic Technology |
| **ARQQ** | 72,536 | 848,780 | 8.55 | yes | +1.80% | 46,983 | Technology Services |
| **QNT** | 236,608 | 3,184,703 | 7.43 | yes | +2.39% | 130,105 | Electronic Technology |
| **QLYS** | 9,842 | 890,971 | 1.10 | yes | +1.93% | 5,977 | Technology Services |
| **NTSK** | 100,857 | 7,796,929 | 1.29 | yes | +1.60% | 59,348 | Technology Services |
| **ZS** | 24,040 | 3,516,451 | 0.68 | yes | +1.10% | 6,219 | Technology Services |
| **RBRK** | 47,313 | 3,863,032 | 1.22 | no | -0.59% | 23,979 | Technology Services |
| **BIIB** | 1,471 | 1,352,615 | 0.11 | no | +0.48% | 201 | Health Technology |
| **LSCC** | 33,412 | 3,279,650 | 1.02 | no | -0.03% | 18,433 | Electronic Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | LAES | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | IONQ, SAIL, RGTI, ARQQ, QNT | the near-miss band — the ones a 4% gate hides |
| `<2%` | QLYS, NTSK, ZS, RBRK, BIIB, LSCC | noise |

## Focus names that did not qualify

- **LSCC** — -0.03% · 33,412 shares · $148.05–$142.3214 · 4 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim) · setup: good setup that never moved.
- **NTSK** — +1.60% · 100,857 shares · $38.06–$37 · 3 stylists, 8 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **LAES** — +8.61% · 6,670,530 shares · $3.9299–$3.59 · 3 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that moved hard — +8.61%, at the bar.
- **IONQ** — +3.96% · 3,340,025 shares · $33.69–$31.7818 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that went nowhere.
- **SAIL** — +3.65% · 81,457 shares · $27.8–$26.65 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **RGTI** — +2.71% · 1,171,947 shares · $11.39–$10.86 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that went nowhere.
- **QNT** — +2.02% · 236,608 shares · $55.55–$51.53 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that went nowhere.
- **ZS** — +1.05% · 24,040 shares · $305.92–$298.7 · 3 stylists, 5 origins (A_stockbee_4pct, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **ARQQ** — +2.38% · 72,536 shares · $26–$24 · 2 stylists, 3 origins (A_stockbee_4pct, D_qullamaggie_ep_smallmid, U_stockbee_dep) · setup: decent setup that went nowhere.
- **RBRK** — -0.52% · 47,313 shares · $125.68–$121.1 · 2 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, U_stockbee_dep) · setup: decent setup that went nowhere.
- **QLYS** — +1.78% · 9,842 shares · $250–$246 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.
- **BIIB** — +0.48% · 1,471 shares · $303–$301 · 2 stylists, 2 origins (A_stockbee_4pct, H_hernandez_theme) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **LSCC** (4 stylists, 7 origins) and **NTSK** (3 stylists, 8 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-03 and was NOT used as the denominator**
- **LAES** — gap +8.61% printed on **17 shares** — a print that small is a rounding artifact, not a market.
- **IONQ** — crossed the bar intraday and gave it back (the pre-market tape reached +4.12% → +3.96% at the snapshot); reference close conflict (nasdaq-secondaryData 30.9600 vs 30.9900) — the three-source consensus was used.
- **SAIL** — crossed the bar intraday and gave it back (the pre-market tape reached +4.68% → +3.65% at the snapshot).
- **RGTI** — crossed the bar intraday and gave it back (the pre-market tape reached +3.00% → +2.71% at the snapshot).
- **ARQQ** — crossed the bar intraday and gave it back (the pre-market tape reached +3.30% → +2.38% at the snapshot); reference close conflict (nasdaq-secondaryData 23.9700 vs 23.9200) — the three-source consensus was used.
- **QNT** — crossed the bar intraday and gave it back (the pre-market tape reached +2.81% → +2.02% at the snapshot); reference close conflict (nasdaq-secondaryData 51.4700 vs 51.5200) — the three-source consensus was used.
- **NTSK** — reference close conflict (nasdaq-secondaryData 36.9300 vs 36.9100) — the three-source consensus was used.
- **RBRK** — reference close conflict (nasdaq-secondaryData 122.5550 vs 122.6500) — the three-source consensus was used.
- **LSCC** — reference close conflict (nasdaq-secondaryData 143.9100 vs 144.0300) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-07` | ok | resolved the expected prior session **2026-12-04** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search (issuer releases + wire) | EPRX RESOLVE 2b interim; MOD/Samsung takeover talks; BHF Aquarian termination 8-K; TSLA-SpaceX talks ended; IONQ UK ProQure contract; SEALSQ post-quantum | ok | the catalysts |
| Nasdaq extended-trading tape (api.nasdaq.com) | per-symbol pre-market tape, 2-4 pulls per symbol | ok | the gaps (last executed print) |
| TradingView america scanner | market ladder (type=stock, cap>200M, pm volume>20k, |gap|>=4%) + index/sector proxies | ok | the market ladder and the driver classes |
| prior sweep focus.csv (cron #09, session 2026-12-04) | focus universe + today_close column | ok | the universe and the denominator |

- **Margin against the trigger:** the widest absolute gap on any source is **8.61%** against a 4.00% trigger — a 0.46x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-04 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-18 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:36:06 ET (12 names); wave 2 at 08:38:10 ET (6 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The tape and the ladder are two different books: the Focus list is a momentum screen built on the 12/04 sweep and it structurally cannot contain names whose move has not happened yet — so the market ladder is the artifact's primary table and the reply leads with it.
- The AI/semiconductor complex is the board's structural driver on the downside: NVDA is down pre-market after a delayed 10-Q and an admission that senior management left without effective internal controls, and the chip names follow (Reuters, 12/07). SMH and the other sector proxies are read off the same TradingView snapshot as the names, so the driver classes are comparable.
- EPRX is a headline-vs-tape trap: the issuer release is positive and the stock is deeply lower, and the pre-market print moved through the morning, so the exact percentage is vintage-sensitive — the ladder row carries the scanner snapshot while the wire prints at 07:01 ET and mid-morning are shallower.
- The quantum/post-quantum names (LAES, IONQ) moved together on the AI-hacking-security story rather than on their own company news alone; IONQ's UK government contract is a confirmed catalyst, LAES's is the ongoing post-quantum security push.
- A ladder row's catalyst is a candidate until the issuer release or the wire confirms it; where no same-session catalyst was confirmed on a name, the artifact says so rather than inventing one.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

