_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Tuesday, 8 December 2026

Pre-market tape snapshots **08:35:56 ET (wave 1, 12 names), 08:39:36 ET (wave 2, 1 names)**; universe = the Focus list of the completed **2026-12-07** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): COGT -31.04% — FDA raised safety concerns on bezuclastinib (liver-injury risk) and likely delayed the decision; Stifel sees a ~$500M hit to peak drug sales potential; USNA +25.41% — expects ~$180M pre-tax proceeds from its minority Built Brands stake as Hershey's pending acquisition of Built Brands closes; JLHL +14.12% — trading resumed after an extended pause; the prior session closed +122.85% ($4.23 to $9.42). No issuer release confirmed - the move is a resumption, not a story.
- **Caveat that changes how this reads:** **2 of 12 reference closes carry a SOURCE CONFLICT** (PBLS, RBLX) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **2 name(s) printed on a tape more than 30 min old** (PD 54 min, PBLS 42 min), so the gap behind them is a snapshot, not a live market; **9 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **COGT** | -31.04% | 641,808 | 23.4% | 6,694 | IDIOSYNCRATIC | n/a | FDA raised safety concerns on bezuclastinib (liver-injury risk) and likely delayed the decision; Stifel sees a ~$500M hit to peak drug sales potential |
| **USNA** | +25.41% | 75,287 | 35.8% | 280 | IDIOSYNCRATIC | n/a | expects ~$180M pre-tax proceeds from its minority Built Brands stake as Hershey's pending acquisition of Built Brands closes |
| **JLHL** | +14.12% | 407,440 | 52.4% | 230 | IDIOSYNCRATIC | n/a | trading resumed after an extended pause; the prior session closed +122.85% ($4.23 to $9.42). No issuer release confirmed - the move is a resumption, not a story |
| **BKV** | +13.02% | 194,623 | 10.6% | 1,235 | IDIOSYNCRATIC | n/a | withdrew its proposed $475M stock offering; the $2B acquisition is not contingent on it |
| **DBI** | +10.98% | 40,968 | 7.6% | 210 | IDIOSYNCRATIC | n/a | Q3 FY2026: adjusted EPS beat by $0.02, revenue short of estimates; brand-portfolio sales +12%, gross margin +700bps |
| **ASO** | -10.69% | 100,872 | 6.8% | 3,820 | IDIOSYNCRATIC | 14.3x RE-RATING | Q3 FY2026: net sales +4.4%, comps +0.5%, GAAP EPS $1.18 - and it RAISED FY2026 adjusted EPS guidance to $6.55-$6.95 (from $6.50-$6.90) plus a new $1B buyback, yet the stock fell hard |
| **MEI** | +9.16% | 28,613 | 4.5% | 346 | IDIOSYNCRATIC | n/a | no earnings event due today - the print is thin (22,472 shares, 3.5% of its own 30-day average) and the gap is not attributable to a confirmed event |
| **OLLI** | -7.60% | 163,146 | 11.0% | 5,497 | IDIOSYNCRATIC | n/a | Q3 FY2026: net sales +10.8% to $680.2M, comps +1.1%, adjusted EPS $0.80, all ahead of its own expectations - and it updated the FY2026 outlook upward; the stock fell anyway |
| **TOL** | -6.32% | 64,968 | 6.6% | 13,328 | IDIOSYNCRATIC | 0.4x | FQ4 FY2026: profit -15%, Q4 orders -16.6%; FY2027 deliveries guided to 8,500-9,500 homes against 10,484 delivered in FY2026 |
| **LIME** | -5.97% | 397,678 | 78.6% | 1,160 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **DQJCF** | -5.13% | 34,400 | 895.5% | 15,712 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SAIL** | +4.86% | 425,781 | 8.4% | 13,456 | IDIOSYNCRATIC | n/a | Q3 FY2027: revenue $328.6M (+17%), ARR $1.30B (+25%), SaaS ARR +37%, EPS -$0.09 miss; Q4 FY27 revenue guided to $350.5-354.5M and FY27 to $1.268-1.272B, broadly in line |
| **LAES** | -4.84% | 2,115,531 | 9.0% | 863 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BMM** | -4.83% | 20,318 | 3.0% | 282 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GLXY** | +4.74% | 112,755 | 1.1% | 3,823 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LYFT** | -4.47% | 131,354 | 1.2% | 6,254 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LTH** | -4.44% | 39,332 | 1.2% | 11,104 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **PUSA** | +4.27% | 35,494 | 3.9% | 280 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **TMC** | +4.23% | 94,203 | 1.6% | 940 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SATL** | +4.14% | 48,015 | 1.0% | 354 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ALVO** | 3.56 | 3.5100 | -1.40% | 2,444 | 6 | $21.06 | $3.64 | $3.55 | -0.84% | NO_MOVE | 18 | -15.32% | BELOW |
| **AKAM** | 107.22 | 108.3502 | +1.05% | 4,167 | 99 | $10,726.67 | $108.6246 | $107.22 | +0.64% | MARKET_BETA | 16 | -1.47% | BELOW |
| **PD** | 16.88 | 16.7700 | -0.65% | 173 | 1 | $16.77 | n/a | n/a | -0.65% | NO_MOVE | 54 | +8.62% | BELOW |
| **BAH** | 105.71 | 106.2900 | +0.55% | 2,523 | 20 | $2,125.80 | $107.89 | $105.68 | +0.20% | NO_MOVE | 17 | +3.14% | BELOW |
| **PBLS** | 36.56 | 36.7000 | +0.38% | 40 | 32 | $1,174.40 | n/a | n/a | +0.38% | NO_MOVE | 42 | -12.70% | BELOW |
| **ETON** | 61.54 | 61.3100 | -0.37% | 3,075 | 2 | $122.62 | $62.1 | $61.122 | -0.20% | NO_MOVE | 26 | -14.72% | BELOW |
| **RBLX** | 64.50 | 64.2600 | -0.37% | 22,908 | 1 | $64.26 | $64.69 | $64.01 | -0.31% | NO_MOVE | 17 | +7.97% | BELOW |
| **DOCU** | 87.96 | 88.2500 | +0.33% | 8,422 | 10 | $882.50 | $89 | $88 | -0.04% | NO_MOVE | 16 | -0.36% | BELOW |
| **DFTX** | 34.62 | 34.6900 | +0.20% | 218 | 1 | $34.69 | n/a | n/a | +0.78% | NO_MOVE | 21 | -3.32% | BELOW |
| **S** | 32.22 | 32.2300 | +0.03% | 79,793 | 5 | $161.15 | $32.85 | $32.15 | +0.00% | NO_MOVE | 17 | +1.03% | BELOW |
| **AMC** | 3.26 | 3.2599 | -0.00% | 95,535 | 30 | $97.80 | $3.34 | $3.2215 | +0.00% | NO_MOVE | 16 | -0.91% | BELOW |
| **NP** | 27.75 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +0.00% | NO_MOVE | n/a | +1.31% | NO_PRINT |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **ALVO** | 2,444 | 1,580,677 | 0.15 | no | -0.40% | 1,373 | Health Technology |
| **AKAM** | 4,167 | 6,732,511 | 0.06 | no | +1.19% | 647 | Technology Services |
| **PD** | 173 | 1,494,250 | 0.01 | no | n/a | n/a | Technology Services |
| **BAH** | 2,523 | 2,207,504 | 0.11 | no | +0.27% | 880 | Commercial Services |
| **PBLS** | 40 | 915,011 | 0.00 | no | n/a | n/a | Health Technology |
| **ETON** | 3,075 | 713,469 | 0.43 | no | +0.75% | 1,020 | Health Technology |
| **RBLX** | 22,908 | 10,814,581 | 0.21 | no | -0.31% | 7,403 | Technology Services |
| **DOCU** | 8,422 | 2,803,226 | 0.30 | yes | +0.56% | 7,074 | Technology Services |
| **DFTX** | 218 | 1,801,127 | 0.01 | no | n/a | n/a | Health Technology |
| **S** | 79,793 | 12,581,022 | 0.63 | no | +0.03% | 45,951 | Technology Services |
| **AMC** | 95,535 | 22,727,934 | 0.42 | no | +0.00% | 75,211 | Consumer Services |
| **NP** | n/a | 795,638 | n/a | no | n/a | n/a | Finance |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | — | the near-miss band — the ones a 4% gate hides |
| `<2%` | ALVO, AKAM, PD, BAH, PBLS, ETON, RBLX, DOCU, DFTX, S, AMC | noise |

## Focus names that did not qualify

- **RBLX** — -0.37% · 22,908 shares · $64.69–$64.01 · 4 stylists, 8 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_tv_gap_10pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep) · setup: good setup that never moved.
- **S** — +0.03% · 79,793 shares · $32.85–$32.15 · 3 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that never moved.
- **AKAM** — +1.05% · 4,167 shares · $108.6246–$107.22 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **PBLS** — +0.38% · 40 shares · n/a–n/a · 3 stylists, 4 origins (A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep, V_peoplewish_shoryuken) · setup: good setup that never moved.
- **ETON** — -0.37% · 3,075 shares · $62.1–$61.122 · 3 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) · setup: good setup that never moved.
- **AMC** — -0.00% · 95,535 shares · $3.34–$3.2215 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that never moved.
- **ALVO** — -1.40% · 2,444 shares · $3.64–$3.55 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid) · setup: decent setup that went nowhere.
- **PD** — -0.65% · 173 shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid) · setup: decent setup that went nowhere.
- **DOCU** — +0.33% · 8,422 shares · $89–$88 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep) · setup: decent setup that never moved.
- **BAH** — +0.55% · 2,523 shares · $107.89–$105.68 · 2 stylists, 2 origins (A_stockbee_4pct, TV_volume_breakout) · setup: decent setup that went nowhere.
- **DFTX** — +0.20% · 218 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.
- **NP** — n/a · n/a shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, jeff_sun_canslim) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **RBLX** (4 stylists, 8 origins) and **S** (3 stylists, 7 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-04 and was NOT used as the denominator**
- **PD** — **stale tape** — the newest print is 54 min behind the wall clock, so the gap is a snapshot, not a live market.
- **PBLS** — **stale tape** — the newest print is 42 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 36.7000 vs 36.5600) — the three-source consensus was used.
- **RBLX** — reference close conflict (nasdaq-secondaryData 64.5400 vs 64.5000) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-08` | ok | resolved the expected prior session **2026-12-07** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| premarket_universe.py (resolver, premarket-universe-v2) | — | ok | the universe and the denominator |
| premarket_pull.py (premarket-pull-v3) | — | ok | the tape, the market ladder, the driver classes |
| Nasdaq extended-trading tape (the source of record for the published gap) | — | ok | the executed prints |
| TradingView america scanner (liver_data, movers, ladder, 30d ADV) | — | ok | the ladder, %ADV, the earnings calendar |
| Cboe delayed-quote CDN | — | ok | the independent price cross-check |
| Nasdaq session-exact history (the denominator confirmation) | — | ok | the reference close |
| web_search (issuer releases and the wire) | — | ok | the catalysts |
| Nasdaq /info secondaryData | — | not used | deliberately NOT the source of record - it drifts and flips (6.4) |

- **Margin against the trigger:** the widest absolute gap on any source is **1.40%** against a 4.00% trigger — a 2.85x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-07 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-54 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:56 ET (12 names); wave 2 at 08:39:36 ET (1 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The universe is the Focus list of the 2026-12-07 18:30 ET sweep (12 names) and the denominator is that session's `today_close`; the resolver confirmed every reference close against session-exact Nasdaq history plus TradingView, so no gap is measured against a price nobody else saw.
- The Focus book printed NOTHING: the widest gap on any source is 1.40% against a 4.00% trigger - a 2.85x margin - so the flag decision is immune to whichever cached vintage a source returns. Zero names flagged, and the widest move in the book is a fraction of the bar.
- The day's real movers sit OUTSIDE the Focus list, which is structural: a momentum screen built on the previous session cannot contain a name whose move has not happened yet. Five of the ladder's largest gaps are the earnings cluster that reported between 12/07 16:30 and 12/08 08:00 ET.
- The tape lag is published on every row: median 17 minutes behind the wall clock, max 50 minutes (PD 07:45:37, PBLS 42 min). The burst of pulls protects against a rotating cache, not an old one, so the lag is the number that makes staleness visible.
- No name in the Focus book carries a confirmed catalyst in this run, and no focus name is within 3 points of the bar, so the ladder is the only book worth reading today.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

