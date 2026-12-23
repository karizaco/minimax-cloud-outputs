_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+cboe+cnbc-previous_day_closing · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Wednesday, 23 December 2026

Pre-market tape snapshots **08:54:11 ET (wave 1, 12 names), 08:54:12 ET (wave 2, 0 names), 08:54:38 ET (wave 2, 7 names)**; universe = the Focus list of the completed **2026-12-22** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the SUBSTITUTED tape - CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA) | Nasdaq extended-trading tape - because api.nasdaq.com was UNREACHABLE from this egress (TimeoutError: The read operation timed out); every published gap, executed print and pre-market volume comes from that substitute, not from Nasdaq, with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): NUAI +16.60% — subsidiary Texas Critical Data Centers signed a 15-year triple-net powered land lease with an unnamed AI company for all 180 MW of Phase 1 at its Ector County, Texas campus; about $5.2B contracted revenue over the initial term (~$348M average annual rent including escalators); powered pads targeted for September 2027; CRML +14.68% — named by Reuters as a winner of the report that Beijing is weighing broader rare-earth export curbs, possibly an outright ban, in response to the US Export Controls Modernization Act; no company-specific news confirmed for this name; IHICF +13.49% — an unsponsored OTC ADR line whose last regular print is stale (17 December close); the Japanese parent IHI (7013.T) moved only a fraction of a percent on 23 December, so this gap is an illiquid-OTC quote, not a tradable market.
- **Caveat that changes how this reads:** **1 name(s) printed on a tape more than 30 min old** (BLSM 35 min), so the gap behind them is a snapshot, not a live market; **1 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **NUAI** | +16.60% | 4,040,310 | 32.3% | 718 | CATALYST | n/a | subsidiary Texas Critical Data Centers signed a 15-year triple-net powered land lease with an unnamed AI company for all 180 MW of Phase 1 at its Ector County, Texas campus; about $5.2B contracted revenue over the initial term (~$348M average annual rent including escalators); powered pads targeted for September 2027 |
| **CRML** | +14.68% | 3,331,057 | 35.0% | 607 | CATALYST | n/a | named by Reuters as a winner of the report that Beijing is weighing broader rare-earth export curbs, possibly an outright ban, in response to the US Export Controls Modernization Act; no company-specific news confirmed for this name |
| **IHICF** | +13.49% | 23,116 | 365.0% | 18,070 | IDIOSYNCRATIC | n/a | an unsponsored OTC ADR line whose last regular print is stale (17 December close); the Japanese parent IHI (7013.T) moved only a fraction of a percent on 23 December, so this gap is an illiquid-OTC quote, not a tradable market |
| **HUBG** | -11.95% | 60,676 | 4.7% | 1,256 | CATALYST | n/a | Raymond James downgraded to Market Perform from Outperform and withdrew its $40 target, citing continued uncertainty around the accounting review; Ernst & Young will not seek reappointment for FY2026; the Nasdaq filing deadline was extended to 26 February 2027 |
| **NB** | +10.24% | 177,481 | 7.4% | 372 | CATALYST | n/a | named by Seeking Alpha and the wire in the report that Beijing is weighing broader rare-earth export curbs in response to the US chip-export legislation |
| **ALOY** | +8.86% | 154,151 | 8.1% | 275 | IDIOSYNCRATIC | n/a | critical-minerals read-through - the rare-earth complex moved on the Reuters report that Beijing is weighing broader export curbs; no company-specific news confirmed for this name in this run |
| **USAR** | +7.68% | 5,077,244 | 21.5% | 2,094 | CATALYST | n/a | named by Reuters in the report that Beijing is weighing broader rare-earth export curbs in response to the US chip-export legislation |
| **MDXG** | +7.53% | 31,906 | 2.0% | 426 | CATALYST | n/a | the FTC terminated the Hart-Scott-Rodino waiting period for the proposed acquisition of Sanara MedTech, clearing the final condition to close the deal within days; the company also received FDA 510(k) clearance for AXIOFILL NXT |
| **SA** | +7.34% | 22,332 | 1.7% | 2,320 | IDIOSYNCRATIC | n/a | critical-minerals read-through - the rare-earth complex moved on the Reuters report that Beijing is weighing broader export curbs; no company-specific news confirmed for this name in this run |
| **ALM** | +5.99% | 204,097 | 3.0% | 2,379 | IDIOSYNCRATIC | n/a | critical-minerals read-through - the rare-earth complex moved on the Reuters report that Beijing is weighing broader export curbs; no company-specific news confirmed for this name in this run |
| **UUUU** | +5.89% | 968,324 | 8.8% | 1,613 | CATALYST | n/a | named by Reuters in the report that Beijing is weighing broader rare-earth export curbs in response to the US chip-export legislation |
| **MP** | +5.76% | 1,431,624 | 18.3% | 7,279 | CATALYST | n/a | named by Reuters in the report that Beijing is weighing broader rare-earth export curbs in response to the US chip-export legislation; China's Commerce Ministry has threatened countermeasures and the October curbs stay suspended only until 10 January 2027 |
| **EVGO** | +5.24% | 142,655 | 3.9% | 391 | CATALYST | n/a | Soros Fund Management disclosed an 8,279,424-share position, 5.8% of Class A stock, and said it is reviewing LS Power's $2.00 per share takeover offer for EVgo |
| **EOSE** | +4.58% | 444,792 | 2.3% | 480 | IDIOSYNCRATIC | n/a | critical-minerals read-through - the rare-earth complex moved on the Reuters report that Beijing is weighing broader export curbs; no company-specific news confirmed for this name in this run |
| **TMQ** | +4.37% | 37,523 | 1.9% | 231 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **RBLX** | 75.43 | 74.5700 | -1.14% | 56,755 | 56,755 | $4,232,220.35 | $75.0000 | $74.5700 | -1.14% | CATALYST | 2 | -3.39% | BELOW |
| **ONDS** | 4.71 | 4.7600 | +1.06% | 1,468,335 | 1,468,335 | $6,989,274.60 | $4.8000 | $4.6350 | +1.06% | IDIOSYNCRATIC | 1 | -8.54% | BELOW |
| **BLSM** | 12.78 | 12.7000 | -0.63% | 450 | 450 | $5,715.00 | $12.7000 | $12.7000 | -0.63% | NO_MOVE | 36 | -0.16% | BELOW |
| **XE** | 9.84 | 9.7800 | -0.61% | 99,972 | 99,972 | $977,726.16 | $9.9200 | $9.7500 | -0.61% | CATALYST | 2 | -5.29% | BELOW |
| **CHWY** | 27.18 | 27.3300 | +0.55% | 2,496 | 2,496 | $68,215.68 | $27.8179 | $27.2553 | +0.55% | MARKET_BETA | 4 | -3.27% | BELOW |
| **ASTS** | 30.12 | 29.9600 | -0.53% | 413,039 | 413,039 | $12,374,648.44 | $30.4000 | $29.8700 | -0.53% | CATALYST | 1 | -8.25% | BELOW |
| **QMCO** | 18.90 | 18.8000 | -0.53% | 2,906 | 2,906 | $54,632.80 | $19.1257 | $18.8000 | -0.53% | NO_MOVE | 21 | -7.22% | BELOW |
| **COMP** | 10.39 | 10.3500 | -0.39% | 505 | 505 | $5,226.75 | n/a | n/a | -0.39% | NO_MOVE | 10 | -3.62% | BELOW |
| **MLYS** | 13.10 | 13.0500 | -0.38% | 7,082 | 7,082 | $92,420.10 | $13.1907 | $13.0000 | -0.38% | CATALYST | 5 | -4.24% | BELOW |
| **RIVN** | 13.14 | 13.1100 | -0.23% | 191,791 | 191,791 | $2,514,380.01 | $13.2216 | $13.1400 | -0.23% | NO_MOVE | 0 | -5.19% | BELOW |
| **U** | 51.50 | 51.6000 | +0.19% | 252,084 | 252,084 | $13,007,534.40 | $51.9500 | $51.4000 | +0.19% | NO_MOVE | 4 | -4.86% | BELOW |
| **CARS** | 16.93 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +0.24% | NO_MOVE | n/a | +0.00% | NO_PRINT |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **RBLX** | 56,755 | 10,720,215 | 0.53 | no | -0.95% | 28,740 | Technology Services |
| **ONDS** | 1,468,335 | 41,300,268 | 3.56 | no | +1.27% | 768,222 | Electronic Technology |
| **BLSM** | 450 | 358,625 | 0.13 | no | -0.63% | 450 | Health Technology |
| **XE** | 99,972 | 8,252,525 | 1.21 | no | -0.58% | 55,746 | Producer Manufacturing |
| **CHWY** | 2,496 | 10,364,649 | 0.02 | no | +1.03% | 1,300 | Retail Trade |
| **ASTS** | 413,039 | 17,971,032 | 2.30 | no | -0.02% | 127,220 | Communications |
| **QMCO** | 2,906 | 1,746,288 | 0.17 | no | -0.53% | 1,536 | Electronic Technology |
| **COMP** | 505 | 13,444,251 | 0.00 | no | n/a | n/a | Finance |
| **MLYS** | 7,082 | 1,967,211 | 0.36 | no | -0.07% | 3,335 | Health Technology |
| **RIVN** | 191,791 | 31,705,548 | 0.60 | no | +0.08% | 113,779 | Consumer Durables |
| **U** | 252,084 | 10,197,590 | 2.47 | no | +0.00% | 11,704 | Technology Services |
| **CARS** | n/a | 1,180,928 | n/a | no | n/a | n/a | Technology Services |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | — | the near-miss band — the ones a 4% gate hides |
| `<2%` | RBLX, ONDS, BLSM, XE, CHWY, ASTS, QMCO, COMP, MLYS, RIVN, U | noise |

## Focus names that did not qualify

- **ASTS** — -0.53% · 413,039 shares · $30.4000–$29.8700 · 4 stylists, 8 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) · setup: good setup that went nowhere.
- **RBLX** — -1.14% · 56,755 shares · $75.0000–$74.5700 · 4 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme) · setup: good setup that went nowhere.
- **ONDS** — +1.06% · 1,468,335 shares · $4.8000–$4.6350 · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that went nowhere.
- **XE** — -0.61% · 99,972 shares · $9.9200–$9.7500 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish) · setup: good setup that went nowhere.
- **COMP** — -0.39% · 505 shares · n/a–n/a · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that never moved.
- **RIVN** — -0.23% · 191,791 shares · $13.2216–$13.1400 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that never moved.
- **U** — +0.19% · 252,084 shares · $51.9500–$51.4000 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that never moved.
- **CHWY** — +0.55% · 2,496 shares · $27.8179–$27.2553 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs) · setup: decent setup that went nowhere.
- **MLYS** — -0.38% · 7,082 shares · $13.1907–$13.0000 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid) · setup: decent setup that never moved.
- **CARS** — n/a · n/a shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid) · setup: decent setup that never moved.
- **BLSM** — -0.63% · 450 shares · $12.7000–$12.7000 · 2 stylists, 2 origins (A_stockbee_4pct, V_peoplewish_shoryuken) · setup: decent setup that went nowhere.
- **QMCO** — -0.53% · 2,906 shares · $19.1257–$18.8000 · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **ASTS** (4 stylists, 8 origins) and **RBLX** (4 stylists, 5 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-21 and was NOT used as the denominator**
- **BLSM** — **stale tape** — the newest print is 35 min behind the wall clock, so the gap is a snapshot, not a live market.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-23` | ok | resolved the expected prior session **2026-12-22** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | failed:UNREACHABLE from this egress (TimeoutError: The read operation timed out) | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | failed:UNREACHABLE from this egress (TimeoutError: The read operation timed out) | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| CNBC extended-hours quote | `quote.cnbc.com/quote-html-webservice/restQuote/...` | ok | **substituted source of record** for the published gap, the executed print and the CTA pre-market volume (CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA) | Nasdaq extended-trading tape); it carries its own clock, so `tape_lag_min` is measured, not inferred |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| Wire / web search | Reuters, Investing.com, Seeking Alpha, TheFly, SEPT Investing, 23 Dec 2026 | ok | the catalysts |
| MCP bridge | probe_mcp.py + market-recap | catalog_ok total=178 finance_tools=0; bridge_ok | reachable, but it serves the prior regular close rather than a pre-market print |
| Yahoo JSON | query1.finance.yahoo.com/v7/finance/quote | failed:429 rate-limited | not used - no fallback was needed |

- **Margin against the trigger:** the widest absolute gap on any source is **1.14%** against a 4.00% trigger — a 3.51x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-22 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 0-35 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:54:11 ET (12 names); wave 2 at 08:54:12 ET (0 names); wave 2 at 08:54:38 ET (7 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **The Nasdaq-specific defects could NOT be exercised on this fire**: `api.nasdaq.com` was UNREACHABLE from this egress (TimeoutError: The read operation timed out), so neither `/info` nor the extended-trading endpoint could be read, let alone checked. The published gap is the substituted tape's last executed print in every row; the bid/ask and the independent `/info` quote are absent, and the pre-market range comes from TradingView instead of from the tape.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- api.nasdaq.com was UNREACHABLE from this egress on this fire: curl HTTP/2 exit 92 (INTERNAL_ERROR, 0 bytes), curl --http1.1 exit 28 (timeout, 0 bytes), Python urllib read timeout, and the bare host root failed identically - host-wide, not a probe-shape failure. The tape of record is therefore the CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA), which carries the executed print, the CTA pre-market volume and its own clock. Bid/ask and the independent /info quote are absent, and the pre-market high/low come from TradingView instead of from the tape.
- The Cboe delayed-quote CDN answers only with a cboe.com Referer and a JSON Accept header; a plain request returns a 403 challenge page. With those headers it answered for every Focus name, and its close agreed with TradingView and with the prior sweep's own close column.
- The denominator is the 2026-12-22 settled close: the prior sweep's focus.csv column chosen BY DATE (today_close), confirmed on TradingView for all 12 names - the resolver's session-exact Nasdaq-history leg could not run because the host was unreachable - and on Cboe where the CDN answered.
- IHICF is an unsponsored OTC ADR line whose last regular print is stale (17 December close, about $15.10); its ladder gap is an illiquid-OTC quote rather than a tradable market, and its Japanese parent (IHI, 7013.T) moved only a fraction of a percent on 23 December.
- The rare-earth and critical-minerals complex moved on ONE story - the Reuters report that Beijing is weighing broader export curbs, possibly an outright ban, in response to the US Export Controls Modernization Act, with the October curbs suspended only until 10 January 2027. The wire named MP, USAR, CRML, NB and UUUU; the rest of the complex moved on the read-through.
- The Focus book held NONE of the day's real movers again. It is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet - which is why the market ladder, not the Focus count, is the headline.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

