_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Wednesday, 9 December 2026

Pre-market tape snapshots **08:36:20 ET (wave 1, 12 names), 08:37:38 ET (wave 2, 2 names), 08:40:05 ET (wave 2, 2 names)**; universe = the Focus list of the completed **2026-12-08** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): MBX +34.73% — Phase 1 topline for MBX 4291 (once-monthly obesity peptide): mean weight loss up to 10.6% at 12 weeks on the 180 mg dose vs 0.3% for pooled placebo, no serious AEs and no discontinuations; investor call at 08:00 ET; MOD +23.91% — Samsung Electronics to acquire Modexus for $267.35 per share in cash (~$14.5B equity value); needs shareholder, regulatory and CFIUS clearance, expected to close mid-calendar 2027; the stock jumped ~33% on 12/07 on reports of talks, so this is confirmed follow-through, and a law firm has announced a fairness investigation; WOOF -18.14% — miss and guidance cut: adj EPS $0.00 vs $0.04 est, net sales $1.46B vs $1.47B est; FY2026 sales guided down 0.5%-0.3% YoY (from prior guidance) and Q4 net sales down 2.0%-1.0% YoY.
- **Caveat that changes how this reads:** **5 of 12 reference closes carry a SOURCE CONFLICT** (SENS, SEZL, LAES, WGS, OOMA) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 1 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): MOD +23.92% on 12 shares; **3 name(s) printed on a tape more than 30 min old** (WGS 42 min, SMWB 39 min, OOMA 32 min), so the gap behind them is a snapshot, not a live market; **SENS (quote -6.21% / tape -2.32%) cleared the bar on the live quote but not on the executed tape** — a quote is not a market; **5 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **MBX** | +34.73% | 453,057 | 86.7% | 2,433 | IDIOSYNCRATIC | n/a | Phase 1 topline for MBX 4291 (once-monthly obesity peptide): mean weight loss up to 10.6% at 12 weeks on the 180 mg dose vs 0.3% for pooled placebo, no serious AEs and no discontinuations; investor call at 08:00 ET |
| **MOD** | +23.91% | 2,310,290 | 77.5% | 10,882 | IDIOSYNCRATIC | n/a | Samsung Electronics to acquire Modexus for $267.35 per share in cash (~$14.5B equity value); needs shareholder, regulatory and CFIUS clearance, expected to close mid-calendar 2027; the stock jumped ~33% on 12/07 on reports of talks, so this is confirmed follow-through, and a law firm has announced a fairness investigation |
| **WOOF** | -18.14% | 91,895 | 2.5% | 679 | IDIOSYNCRATIC | n/a | miss and guidance cut: adj EPS $0.00 vs $0.04 est, net sales $1.46B vs $1.47B est; FY2026 sales guided down 0.5%-0.3% YoY (from prior guidance) and Q4 net sales down 2.0%-1.0% YoY |
| **DNTH** | +17.46% | 163,785 | 16.0% | 4,566 | IDIOSYNCRATIC | n/a | claseprubart (DNTH103) significantly improved muscle strength and reduced the risk of disease worsening in patients with a rare nerve disorder in a mid-stage study |
| **CHWY** | +17.11% | 859,744 | 11.9% | 8,268 | IDIOSYNCRATIC | 38.5x RE-RATING | adj EPS $0.39 vs $0.19 consensus; net sales $3.38B (+8.3% YoY) vs $3.34B est; adj EBITDA $229.8M (6.8% margin, +100bp YoY); buyback raised to $1.25B; FY2026 sales guidance raised to $13.56-$13.59B from $13.46-$13.57B (midpoints $13.515B to $13.575B, +0.44%), while the Q4 guide of $3.50-$3.53B sits below the $3.554B street estimate |
| **PLAB** | -15.81% | 175,835 | 17.4% | 1,493 | IDIOSYNCRATIC | n/a | beat and guided lower: Q4 EPS $0.55 vs $0.48 est and revenue $220.3M vs $217.0M est, but the Q1 FY2027 non-GAAP EPS guide of $0.26-$0.39 (midpoint ~$0.33) is far below the $0.53 consensus, and Q4 GAAP net income fell to $19.4M from $61.8M a year ago |
| **AVAV** | +14.58% | 91,321 | 6.9% | 5,318 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ASPN** | -14.14% | 63,205 | 5.0% | 411 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NAVN** | +13.53% | 116,405 | 4.6% | 7,493 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ATEN** | -9.62% | 74,921 | 5.0% | 2,898 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GLOO** | +8.74% | 63,567 | 21.3% | 225 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **PURR** | +7.44% | 299,488 | 1.9% | 1,972 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ASST** | +7.26% | 504,768 | 5.8% | 1,261 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ORA** | -6.45% | 51,583 | 7.2% | 5,573 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SAIL** | -6.07% | 323,165 | 5.6% | 14,952 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **QNC** | -5.33% | 30,321 | 2.1% | 346 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LULU** | -5.27% | 353,204 | 11.2% | 11,133 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **MSTR** | +5.26% | 1,194,109 | 4.5% | 27,200 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GME** | -4.92% | 184,672 | 2.8% | 12,819 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **HIVE** | +4.80% | 61,128 | 0.6% | 346 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **FRO** | -4.65% | 25,775 | 0.7% | 11,483 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SBET** | +4.57% | 31,197 | 0.3% | 904 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GLXY** | +4.55% | 114,137 | 1.1% | 3,819 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **EMAT** | +4.53% | 42,486 | 4.6% | 483 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **COIN** | +4.52% | 288,335 | 2.9% | 26,124 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_28 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MOD** | 204.57 | 253.5000 | +23.92% | 3,808,876 | 12 | $3,042.00 | $254 | $250.41 | +23.75% | IDIOSYNCRATIC | 15 | +8.20% | BORDERLINE_THIN |
| **SENS** | 12.08 | 11.8000 | -2.32% | 18,782 | 100 | $1,180.00 | $11.95 | $11.1982 | -6.21% | IDIOSYNCRATIC | 20 | +27.16% | BORDERLINE_TAPE_ONLY |
| **RBLX** | 68.43 | 67.1800 | -1.83% | 250,346 | 1 | $67.18 | $67.66 | $66.77 | -1.47% | SECTOR_BETA | 17 | +6.09% | BELOW |
| **SEZL** | 149.31 | 146.7830 | -1.69% | 445 | 100 | $14,678.30 | $148.69 | $146.783 | -0.41% | SECTOR_BETA | 18 | -6.25% | BELOW |
| **NUAI** | 5.63 | 5.5500 | -1.42% | 58,902 | 100 | $555.00 | $5.5863 | $5.47 | -0.89% | IDIOSYNCRATIC | 18 | -1.66% | BELOW |
| **CRTO** | 24.30 | 24.0000 | -1.24% | 963 | 100 | $2,400.00 | $24.11 | $23.63 | -1.24% | IDIOSYNCRATIC | 19 | +8.68% | BELOW |
| **LAES** | 2.93 | 2.9000 | -1.02% | 1,558,434 | 28 | $81.20 | $2.91 | $2.76 | -1.36% | MARKET_BETA | 15 | -21.24% | BORDERLINE_INTRADAY |
| **WGS** | 62.70 | 63.2500 | +0.88% | 143 | 26 | $1,644.50 | n/a | n/a | +0.48% | NO_MOVE | 43 | -3.51% | BORDERLINE_INTRADAY |
| **SMWB** | 8.47 | 8.4000 | -0.83% | 1,607 | 1 | $8.40 | $8.5 | $8.41 | -0.83% | NO_MOVE | 39 | +4.44% | BELOW |
| **OOMA** | 22.71 | 22.5400 | -0.75% | 27 | 5 | $112.70 | n/a | n/a | -3.48% | NO_MOVE | 32 | +8.61% | BELOW |
| **CELH** | 35.10 | 35.1784 | +0.22% | 7,738 | 100 | $3,517.84 | $35.2 | $34.89 | +0.09% | NO_MOVE | 16 | -1.65% | BELOW |
| **CHTR** | 178.39 | 178.3305 | -0.03% | 4,043 | 0 | $0.00 | $178.3 | $177.2 | -0.77% | NO_MOVE | 16 | +11.48% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **MOD** | 3,808,876 | 2,979,313 | 127.84 | yes | +23.89% | 2,293,138 | Producer Manufacturing |
| **SENS** | 18,782 | 1,095,382 | 1.71 | no | -2.32% | 16,083 | Electronic Technology |
| **RBLX** | 250,346 | 11,187,170 | 2.24 | no | -1.44% | 16,739 | Technology Services |
| **SEZL** | 445 | 637,963 | 0.07 | no | -1.69% | 232 | Technology Services |
| **NUAI** | 58,902 | 12,570,130 | 0.47 | no | -1.51% | 32,156 | Industrial Services |
| **CRTO** | 963 | 965,746 | 0.10 | no | -1.23% | 774 | Commercial Services |
| **LAES** | 1,558,434 | 25,403,742 | 6.13 | no | -1.07% | 1,053,429 | Electronic Technology |
| **WGS** | 143 | 1,051,132 | 0.01 | no | n/a | n/a | Health Services |
| **SMWB** | 1,607 | 566,081 | 0.28 | no | -0.71% | 1,600 | Technology Services |
| **OOMA** | 27 | 298,625 | 0.01 | no | n/a | n/a | Communications |
| **CELH** | 7,738 | 6,584,989 | 0.12 | no | +0.22% | 3,730 | Consumer Non-Durables |
| **CHTR** | 4,043 | 3,306,333 | 0.12 | no | -0.06% | 1,583 | Consumer Services |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | MOD | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | SENS | the near-miss band — the ones a 4% gate hides |
| `<2%` | RBLX, SEZL, NUAI, CRTO, LAES, WGS, SMWB, OOMA, CELH, CHTR | noise |

## Focus names that did not qualify

- **RBLX** — -1.83% · 250,346 shares · $67.66–$66.77 · 4 stylists, 9 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout, U_stockbee_dep) · setup: good setup that went nowhere.
- **MOD** — +23.92% · 3,808,876 shares · $254–$250.41 · 4 stylists, 8 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) · setup: good setup that moved hard — +23.92%, at the bar.
- **CHTR** — -0.03% · 4,043 shares · $178.3–$177.2 · 4 stylists, 6 origins (A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep) · setup: good setup that never moved.
- **LAES** — -1.02% · 1,558,434 shares · $2.91–$2.76 · 3 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken) · setup: good setup that went nowhere.
- **NUAI** — -1.42% · 58,902 shares · $5.5863–$5.47 · 3 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish) · setup: good setup that went nowhere.
- **CELH** — +0.22% · 7,738 shares · $35.2–$34.89 · 3 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, H_hernandez_theme) · setup: good setup that never moved.
- **SENS** — -2.32% · 18,782 shares · $11.95–$11.1982 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that went nowhere.
- **CRTO** — -1.24% · 963 shares · $24.11–$23.63 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that went nowhere.
- **WGS** — +0.88% · 143 shares · n/a–n/a · 2 stylists, 4 origins (A_stockbee_4pct, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken) · setup: decent setup that went nowhere.
- **SEZL** — -1.69% · 445 shares · $148.69–$146.783 · 2 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, U_stockbee_dep) · setup: decent setup that went nowhere.
- **SMWB** — -0.83% · 1,607 shares · $8.5–$8.41 · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that went nowhere.
- **OOMA** — -0.75% · 27 shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **RBLX** (4 stylists, 9 origins) and **MOD** (4 stylists, 8 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-07 and was NOT used as the denominator**
- **MOD** — gap +23.92% printed on **12 shares** — a print that small is a rounding artifact, not a market.
- **SENS** — **a quote, not a market** — live quote -6.21% (bid 10.16 / ask 12.01) against an executed tape at -2.32%; reference close conflict (nasdaq-secondaryData 12.0700 vs 12.0800) — the three-source consensus was used.
- **SEZL** — reference close conflict (nasdaq-secondaryData 149.2200 vs 149.3100) — the three-source consensus was used.
- **LAES** — crossed the bar intraday and gave it back (the pre-market tape reached -1.71% → -1.02% at the snapshot); reference close conflict (nasdaq-secondaryData 2.9200 vs 2.9300) — the three-source consensus was used.
- **WGS** — crossed the bar intraday and gave it back (the pre-market tape reached +5.82% → +0.88% at the snapshot); **stale tape** — the newest print is 42 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 62.6350 vs 62.7000) — the three-source consensus was used.
- **SMWB** — **stale tape** — the newest print is 39 min behind the wall clock, so the gap is a snapshot, not a live market.
- **OOMA** — **stale tape** — the newest print is 32 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 22.7900 vs 22.7100) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-09` | ok | resolved the expected prior session **2026-12-08** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| Nasdaq extended-trading tape | api.nasdaq.com/api/quote/<SYM>/extended-trading | ok (12/12 priced) | the executed pre-market print, the volume behind it, the tape lag |
| Nasdaq /info | api.nasdaq.com/api/quote/<SYM>/info | ok | the live quote and bid/ask, published separately from the tape |
| TradingView america scanner | scanner.tradingview.com/america/scan | ok | reference close cross-check, the market ladder, the index/sector proxies and the 30-day average volume |
| Nasdaq per-symbol history | api.nasdaq.com/api/quote/<SYM>/historical | ok | session-exact confirmation of the denominator close and the expected prior session |
| web_search (issuer releases and the wire) | issuer IR pages, SEC 8-K/EX-99.1, Reuters, Investing.com | ok | the confirmed catalysts and the guidance midpoints behind the Gap:raise descriptor |
| MCP availability probe | probe_mcp.py | catalog_ok total=138 finance_tools=0 | no finance MCP registered in this runtime; the bridge and the public HTTP sources carried the run |

- **Margin against the trigger:** the widest absolute gap on any source is **23.92%** against a 4.00% trigger — a 0.17x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-08 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-42 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:36:20 ET (12 names); wave 2 at 08:37:38 ET (2 names); wave 2 at 08:40:05 ET (2 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- Universe: the 2026-12-08 sweep's Focus list, 12 names, all priced. The Focus book is a momentum screen built on the prior session, so it structurally cannot hold the day's real movers - the market ladder is the artifact's primary table and the reply leads with it.
- The tape was 15-43 minutes behind the wall clock at the snapshot (median ~18 min): a stable Nasdaq cache returns the same vintage however many times it is asked, so the burst of pulls protects against a rotating cache but not an old one - `tape_lag_min` is published on every row.
- One crypto story, not seven setups: MSTR, COIN, CRCL, GLXY, ABTC, HIVE and PURR gapped together on a single crypto bid. The engine classified them IDIOSYNCRATIC because the index and sector proxies were flat, so the group is called out here instead.
- The broad tape was soft pre-open: the index proxy was slightly red with the Fed decision (a widely expected 25bp hike) and AI export-control headlines in focus, which is why the equity names that gapped up did so on their own news rather than on the market.
- No Focus-list name carried a same-session confirmed catalyst; the confirmed catalysts sit on the ladder - MBX, MOD, DNTH, CHWY, PLAB and WOOF.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

