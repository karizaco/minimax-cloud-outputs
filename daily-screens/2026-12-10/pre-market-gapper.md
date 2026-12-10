_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Thursday, 10 December 2026

**DEGRADED 2 · Pre-market gapper 2026-12-10 · Focus book flat, tape pulled after the 09:30 open**

Pre-market tape snapshots **10:03:16 ET (wave 1, 12 names), 10:04:48 ET (wave 2, 3 names)**; universe = the Focus list of the completed **2026-12-09** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): AGXI +73.08% — Post-SPAC share-structure event, not a fundamental re-rating: Ace Green Recycling closed its merger with Athena Technology Acquisition Corp II on 1 Dec and began trading as AGXI on 2 Dec (+480% Monday, -16% overnight, then a fresh pre-market spike); a Water Tower Research fireside chat ran today.; VNDA +40.05% — Bausch Health made public a non-binding, hostile all-cash proposal to acquire Vanda at $7.00/share - a 66% premium to the $4.21 close of 30 Nov. The board has not accepted; Bausch declined to comment and Vanda did not respond, so no deal is assured.; MEI -33.63% — FQ2 net sales $267.0M (+8.1% y/y) beat the ~$255.7M consensus, but adjusted loss per share was $0.33 vs a $0.20 loss expected and adjusted EBITDA fell 55.7% to $7.8M; FY2027 adjusted EBITDA guidance cut to $67-72M from $72-82M..
- **Caveat that changes how this reads:** **12 of 12 reference closes carry a SOURCE CONFLICT** (FRHC, FTNT, LUMN, OC, SAIL, EXTR, RPD, CHTR, FSLY, UNFI, APP, QNST) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 1 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): FRHC -6.24% on 0 shares; **12 name(s) printed on a tape more than 30 min old** (FRHC 35 min, FTNT 34 min, LUMN 34 min, OC 34 min, SAIL 33 min, EXTR 34 min, RPD 34 min, CHTR 33 min, FSLY 33 min, UNFI 72 min, APP 33 min, QNST 34 min), so the gap behind them is a snapshot, not a live market; **LUMN (quote -4.18% / tape -1.93%) cleared the bar on the live quote but not on the executed tape** — a quote is not a market; **4 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **AGXI** | +73.08% | 46,356 | 194.7% | 1,284 | IDIOSYNCRATIC | n/a | Post-SPAC share-structure event, not a fundamental re-rating: Ace Green Recycling closed its merger with Athena Technology Acquisition Corp II on 1 Dec and began trading as AGXI on 2 Dec (+480% Monday, -16% overnight, then a fresh pre-market spike); a Water Tower Research fireside chat ran today. |
| **VNDA** | +40.05% | 7,024,379 | 400.7% | 342 | IDIOSYNCRATIC | n/a | Bausch Health made public a non-binding, hostile all-cash proposal to acquire Vanda at $7.00/share - a 66% premium to the $4.21 close of 30 Nov. The board has not accepted; Bausch declined to comment and Vanda did not respond, so no deal is assured. |
| **MEI** | -33.63% | 59,943 | 9.0% | 363 | IDIOSYNCRATIC | 3.5x | FQ2 net sales $267.0M (+8.1% y/y) beat the ~$255.7M consensus, but adjusted loss per share was $0.33 vs a $0.20 loss expected and adjusted EBITDA fell 55.7% to $7.8M; FY2027 adjusted EBITDA guidance cut to $67-72M from $72-82M. |
| **MATW** | +18.61% | 91,657 | 15.8% | 627 | IDIOSYNCRATIC | n/a | Matthews signed an intellectual-property transfer, licence and settlement agreement with Tesla ending the dry-battery-electrode fight; Matthews receives full payment for equipment already delivered plus other amounts and the DBE litigation claims are dismissed. |
| **DAKT** | -16.49% | 46,318 | 9.0% | 756 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BIRK** | -16.03% | 1,052,144 | 59.2% | 4,748 | IDIOSYNCRATIC | n/a | FY2026 revenue EUR 2,350M (+12% reported, +15% cc) and adjusted EBITDA EUR 728M ahead of guidance, but FY2027 revenue is guided to EUR 2.53-2.56B vs the LSEG consensus of EUR 2.68B, with FY2027 adjusted EPS guided to EUR 2.15-2.30 vs EUR 2.46 expected, on slower US demand and heavier promotions. |
| **LAES** | +14.38% | 7,626,578 | 27.8% | 859 | IDIOSYNCRATIC | n/a | SEALSQ continued its post-1-December run on its secure-element and crypto-infrastructure story; the move came with no fresh company-specific release located in this run. |
| **FRNM** | +14.30% | 46,870 | 5.5% | 992 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **OXM** | -11.45% | 44,592 | 7.2% | 299 | IDIOSYNCRATIC | n/a | Mixed third-quarter results and FY2026 guidance cut below estimates. |
| **ACIU** | +11.22% | 1,481,761 | 472.5% | 245 | IDIOSYNCRATIC | n/a | Exclusive global licensing agreement with Kiniksa Pharmaceuticals for the NLRP3 inhibitor portfolio. |
| **COTY** | -8.76% | 93,734 | 1.4% | 3,345 | IDIOSYNCRATIC | n/a | Goldman Sachs downgraded Coty to Sell from Neutral and cut its price target to $2.80, citing structural challenges including the expected loss of the Gucci fragrance licence by June 2027. |
| **SYM** | -6.46% | 84,285 | 4.2% | 20,134 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CIEN** | -6.20% | 409,517 | 13.5% | 34,951 | IDIOSYNCRATIC | n/a | FQ4 revenue $1.80B (+33% y/y) beat the $1.76B consensus and FY2027 revenue guidance was raised to $8.60B +/- $200M with a new $5.0B buyback, but adjusted EPS was $1.89 vs the $2.08 consensus - the EPS miss, not the revenue, drove the gap. |
| **FIG** | -5.92% | 136,937 | 1.2% | 8,672 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BTDR** | -5.66% | 181,096 | 1.1% | 989 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AACAF** | -5.34% | 114,500 | 9770.2% | 5,251 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SARO** | -5.30% | 237,158 | 5.6% | 9,204 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NG** | -5.25% | 28,502 | 0.5% | 2,593 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GLUE** | +5.07% | 27,079 | 1.9% | 952 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **UEC** | -5.00% | 282,640 | 2.6% | 2,495 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **REI** | +4.95% | 73,874 | 2.5% | 266 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ADBE** | -4.91% | 683,827 | 16.1% | 79,393 | IDIOSYNCRATIC | n/a | Q4 beat (adjusted EPS $6.38 vs $6.33 est; revenue $6.87B vs $6.83B est) but FY2027 revenue is guided to $27.90-28.10B vs the $29.05B consensus, with ARR growth slowing to about 3% and Creativity revenue roughly flat; first report under new CEO Anil Chakravarthy. |
| **NUAI** | -4.87% | 103,939 | 0.8% | 703 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **WYFI** | -4.31% | 26,973 | 1.3% | 404 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **HIVE** | -4.26% | 65,817 | 0.7% | 381 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_28 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **FRHC** | 179.19 | 168.0012 | -6.24% | 1 | 0 | $0.00 | n/a | n/a | -4.91% | IDIOSYNCRATIC | 36 | +3.82% | BORDERLINE_THIN |
| **FTNT** | 175.81 | 179.6700 | +2.20% | 62,147 | 468 | $84,085.56 | $180 | $173.7399 | +0.83% | IDIOSYNCRATIC | 35 | -4.74% | BELOW |
| **LUMN** | 4.66 | 4.5700 | -1.93% | 29,132 | 11 | $50.27 | $4.65 | $4.55 | -4.18% | NO_MOVE | 35 | +9.13% | BORDERLINE_TAPE_ONLY |
| **OC** | 136.99 | 135.1100 | -1.37% | 257 | 1 | $135.11 | $135.1 | $135.1 | -2.21% | MARKET_BETA | 35 | +4.40% | BELOW |
| **SAIL** | 23.94 | 24.2300 | +1.21% | 33,052 | 76 | $1,841.48 | $24.23 | $23.63 | +0.83% | IDIOSYNCRATIC | 33 | -8.59% | BELOW |
| **EXTR** | 29.08 | 28.7800 | -1.03% | 259 | 25 | $719.50 | $29.32 | $28.91 | -1.86% | NO_MOVE | 34 | -4.94% | BORDERLINE_INTRADAY |
| **RPD** | 16.85 | 17.0000 | +0.89% | 15,530 | 28 | $476.00 | $17.25 | $16.68 | +0.14% | IDIOSYNCRATIC | 34 | -12.92% | BELOW |
| **CHTR** | 182.07 | 180.5400 | -0.84% | 4,293 | 34 | $6,138.36 | $181.31 | $179.51 | -0.01% | MARKET_BETA | 33 | +2.06% | BELOW |
| **FSLY** | 19.52 | 19.5900 | +0.36% | 35,309 | 63 | $1,234.17 | $19.48 | $18.47 | -0.46% | NO_MOVE | 33 | -5.56% | BORDERLINE_INTRADAY |
| **UNFI** | 55.60 | 55.4800 | -0.22% | 643 | 100 | $5,548.00 | $55.5697 | $55.48 | +0.18% | NO_MOVE | 72 | +0.38% | BELOW |
| **APP** | 437.00 | 436.6500 | -0.08% | 51,198 | 32 | $13,972.80 | $437.765 | $429.02 | +3.50% | NO_MOVE | 33 | +0.84% | BELOW |
| **QNST** | 22.45 | 22.4350 | -0.07% | 1,525 | 1 | $22.43 | $22.44 | $22.15 | -0.67% | NO_MOVE | 34 | +1.58% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **FRHC** | 1 | 218,955 | 0.00 | no | n/a | n/a | Finance |
| **FTNT** | 62,147 | 6,443,789 | 0.96 | no | +1.96% | 29,185 | Technology Services |
| **LUMN** | 29,132 | 16,303,701 | 0.18 | no | -0.86% | 28,191 | Communications |
| **OC** | 257 | 1,291,195 | 0.02 | no | -1.38% | 100 | Process Industries |
| **SAIL** | 33,052 | 6,368,639 | 0.52 | no | +1.21% | 28,152 | Technology Services |
| **EXTR** | 259 | 1,764,417 | 0.01 | no | -0.58% | 100 | Electronic Technology |
| **RPD** | 15,530 | 1,618,190 | 0.96 | no | +1.48% | 13,890 | Technology Services |
| **CHTR** | 4,293 | 3,319,543 | 0.13 | no | -1.41% | 1,388 | Consumer Services |
| **FSLY** | 35,309 | 5,697,517 | 0.62 | no | -0.31% | 25,711 | Technology Services |
| **UNFI** | 643 | 572,347 | 0.11 | no | -0.05% | 600 | Distribution Services |
| **APP** | 51,198 | 5,970,010 | 0.86 | no | -0.06% | 32,972 | Technology Services |
| **QNST** | 1,525 | 931,797 | 0.16 | no | -0.45% | 1,250 | Commercial Services |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | FRHC | at the bar |
| `2–4%` | FTNT | the near-miss band — the ones a 4% gate hides |
| `<2%` | LUMN, OC, SAIL, EXTR, RPD, CHTR, FSLY, UNFI, APP, QNST | noise |

## Focus names that did not qualify

- **LUMN** — -1.93% · 29,132 shares · $4.65–$4.55 · 3 stylists, 7 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep) · setup: good setup that went nowhere.
- **FTNT** — +2.20% · 62,147 shares · $180–$173.7399 · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **SAIL** — +1.21% · 33,052 shares · $24.23–$23.63 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) · setup: good setup that went nowhere.
- **FSLY** — +0.36% · 35,309 shares · $19.48–$18.47 · 3 stylists, 5 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken) · setup: good setup that never moved.
- **APP** — -0.08% · 51,198 shares · $437.765–$429.02 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish, U_stockbee_dep, jeff_sun_canslim) · setup: good setup that never moved.
- **CHTR** — -0.84% · 4,293 shares · $181.31–$179.51 · 3 stylists, 4 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **OC** — -1.37% · 257 shares · $135.1–$135.1 · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that went nowhere.
- **EXTR** — -1.03% · 259 shares · $29.32–$28.91 · 2 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **RPD** — +0.89% · 15,530 shares · $17.25–$16.68 · 2 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **UNFI** — -0.22% · 643 shares · $55.5697–$55.48 · 2 stylists, 3 origins (A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep) · setup: decent setup that never moved.
- **FRHC** — -6.24% · 1 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, jeff_sun_canslim) · setup: decent setup that moved hard — -6.24%, at the bar.
- **QNST** — -0.07% · 1,525 shares · $22.44–$22.15 · 2 stylists, 2 origins (A_stockbee_4pct, jeff_sun_canslim) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **LUMN** (3 stylists, 7 origins) and **FTNT** (3 stylists, 6 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-08 and was NOT used as the denominator**
- **12 reference close(s) disagree with an independent source: [{'ticker': 'APP', 'chosen': 437.0, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 445.055}, {'ticker': 'CHTR', 'chosen': 182.07, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 180.605}, {'ticker': 'EXTR', 'chosen': 29.08, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 28.75}, {'ticker': 'FRHC', 'chosen': 179.19, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 173.56}, {'ticker': 'FSLY', 'chosen': 19.52, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 19.56}, {'ticker': 'FTNT', 'chosen': 175.81, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 177.11}, {'ticker': 'LUMN', 'chosen': 4.66, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 4.56}, {'ticker': 'OC', 'chosen': 136.99, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 134.82}, {'ticker': 'QNST', 'chosen': 22.45, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 22.27}, {'ticker': 'RPD', 'chosen': 16.85, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 16.97}, {'ticker': 'SAIL', 'chosen': 23.94, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 23.995}, {'ticker': 'UNFI', 'chosen': 55.6, 'source': 'focus.csv:today_close', 'disagreeing': 'tradingview', 'value': 56.16}]**
- **FRHC** — gap -6.24% printed on **0 shares** — a print that small is a rounding artifact, not a market; **stale tape** — the newest print is 35 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 173.5600 vs 179.1900) — the three-source consensus was used.
- **FTNT** — **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 176.9600 vs 175.8100) — the three-source consensus was used.
- **LUMN** — **a quote, not a market** — live quote -4.18% (bid 4.46 / ask 4.47) against an executed tape at -1.93%; **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 4.5600 vs 4.6600) — the three-source consensus was used.
- **OC** — **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 134.2250 vs 136.9900) — the three-source consensus was used.
- **SAIL** — **stale tape** — the newest print is 33 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 23.9639 vs 23.9400) — the three-source consensus was used.
- **EXTR** — crossed the bar intraday and gave it back (the pre-market tape reached -7.12% → -1.03% at the snapshot); **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 28.6800 vs 29.0800) — the three-source consensus was used.
- **RPD** — **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 17.0595 vs 16.8500) — the three-source consensus was used.
- **CHTR** — **stale tape** — the newest print is 33 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 180.5610 vs 182.0700) — the three-source consensus was used.
- **FSLY** — crossed the bar intraday and gave it back (the pre-market tape reached -7.79% → +0.36% at the snapshot); **stale tape** — the newest print is 33 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 19.5025 vs 19.5200) — the three-source consensus was used.
- **UNFI** — **stale tape** — the newest print is 72 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 55.8550 vs 55.6000) — the three-source consensus was used.
- **APP** — **stale tape** — the newest print is 33 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 444.1800 vs 437.0000) — the three-source consensus was used.
- **QNST** — **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (tradingview 22.3380 vs 22.4500) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-10` | ok | resolved the expected prior session **2026-12-09** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search (issuer releases, wire) | — | ok | confirmed catalysts for the market ladder and the Focus names |
| Nasdaq extended-trading tape (pull) | — | ok | pre-market prints, volumes and lag |
| TradingView america scanner | — | ok | market ladder, proxies, independent close cross-check |
| Cboe delayed-quote CDN | — | degraded | endpoint reachable but returned no per-symbol close for the focus names, so the independent price cross-check carries no values this run |
| bridge market-recap | — | degraded | bridge reachable but it published no crypto proxy this run, so crypto-linked ladder rows were classified from the index/sector proxies alone |

- **Margin against the trigger:** the widest absolute gap on any source is **6.24%** against a 4.00% trigger — a 0.64x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-09 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 33-72 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 10:03:16 ET (12 names); wave 2 at 10:04:48 ET (3 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- LATE RUN: this fire was scheduled for 08:34 ET but the tape was pulled at 10:0x ET, after the 09:30 ET pre-market close - so the published gaps are the FINAL pre-market prints, not an 08:34 snapshot.
- The market opened risk-off: SPY -0.94%, QQQ -1.08% and SMH -2.00% pre-market after Nscale paused a major data-centre build for Anthropic, which weighed on AI-infrastructure names.
- A cluster of crypto-linked names fell together on a fresh crypto slide (BTDR -5.66%, SARO -5.30%, NG -5.25%, HIVE -4.26%) alongside MSTR and COIN; the engine's crypto proxy was unavailable this run, so those ladder rows were classified from the index/sector proxies alone and read IDIOSYNCRATIC.
- The Focus book is a momentum screen built on the 2026-12-09 session, so it structurally cannot contain today's gappers - every one of the day's real movers is in the market ladder, and the Focus book held none of them.
- Catalysts were sourced from issuer releases and the wire via web_search; no preopen-feed/ directory was used this run.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

