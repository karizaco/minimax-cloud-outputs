---
status: degraded
degraded_sources: 4
run_status: late
lag_min: 89
session_close_et: "16:00"
---
_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+nasdaq_historical+ref_close_file · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Thursday, 31 December 2026

**DEGRADED 4 · US pre-market gap board · the tape origin was blocked, so print size is unevidenced**

Pre-market tape snapshots **11:46:00 ET (wave 1, 12 names)**; universe = the Focus list of the completed **2026-12-30** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. **DEGRADED TAPE - the Nasdaq extended-trading origin answered HTTP 403 on every symbol this fire, so the tape leg was served from Yahoo's 1-minute pre-market bars (the pre-market session's traded minute closes, with real print timestamps). Those bars publish no pre-market VOLUME, so `exec_shares` is UNEVIDENCED (0 = not evidenced, NOT no-trade), the 25-share leg of the gate cannot be met, and NO name can be FLAGGED on this fire.** TradingView's pre-market aggregate and Nasdaq's session-exact daily history both answered and are published as cross-checks.

## TL;DR

- **0 of 12 Focus names flagged - and the Focus book could not fire on SIZE either.** No Focus name printed a >= 4% gap at the snapshot, and the 25-share leg of the gate could not be measured at all: the Nasdaq tape answered HTTP 403 and the Yahoo minute bars publish no pre-market volume, so `exec_shares` is published as 0 = UNEVIDENCED (not no-trade).
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): TGB +18.83% — the 15% tariff on refined copper imports announced Wednesday takes effect 2027-01-01 (30% on 2028-01-01); copper futures jumped as much as 19% intraday; IE +15.72% — moved with the copper complex on the refined-copper tariff, not on company news - the wire notes no company-specific announcement; JLHL +15.06% — no company-specific news - the wire notes the move has no identified cause.
- **Caveat that changes how this reads:** **10 name(s) printed on a tape more than 30 min old** (ARQQ 138 min, RXRX 137 min, QMCO 149 min, RPD 148 min, S 152 min, ALLT 167 min, USAR 137 min, IONQ 152 min, UTI 179 min, OKTA 137 min), so the gap behind them is a snapshot, not a live market; **12 of 12 names have UNEVIDENCED print size** (`exec_shares` = 0) because the Nasdaq tape answered HTTP 403 and the Yahoo minute bars publish no pre-market volume - the size leg of the gate could NOT be measured, which is not the same as a thin print.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **TGB** | +18.83% | 524,202 | 12.2% | 2,124 | CATALYST | n/a | the 15% tariff on refined copper imports announced Wednesday takes effect 2027-01-01 (30% on 2028-01-01); copper futures jumped as much as 19% intraday |
| **IE** | +15.72% | 246,825 | 9.5% | 843 | CATALYST | n/a | moved with the copper complex on the refined-copper tariff, not on company news - the wire notes no company-specific announcement |
| **JLHL** | +15.06% | 183,825 | 16.6% | 467 | IDIOSYNCRATIC | n/a | no company-specific news - the wire notes the move has no identified cause |
| **FCX** | +11.73% | 1,673,983 | 11.2% | 71,790 | CATALYST | n/a | the refined-copper tariff is a direct US-supply story: FCX produces about 70% of US refined copper |
| **HBM** | +10.90% | 275,003 | 5.9% | 8,018 | CATALYST | n/a | Hudbay broke ground on its Copper World project in Arizona and is read as a US-supply beneficiary of the tariff |
| **CYPH** | +9.47% | 257,585 | 14.9% | 297 | CRYPTO_BETA | n/a | no catalyst confirmed in this run - the crypto-complex bid on bitcoin above $51,000 |
| **TMQ** | +7.87% | 218,910 | 10.6% | 229 | CATALYST | n/a | copper complex on the refined-copper tariff; no company-specific catalyst confirmed for this name |
| **ERO** | +7.49% | 129,001 | 7.5% | 2,009 | CATALYST | n/a | copper complex on the refined-copper tariff |
| **SCCO** | +6.99% | 113,051 | 7.0% | 119,120 | CATALYST | n/a | the refined-copper tariff is a direct US-supply story for the US-listed copper producers |
| **PURR** | +6.80% | 368,006 | 2.9% | 2,119 | CRYPTO_BETA | n/a | no catalyst confirmed in this run - the crypto-complex bid on bitcoin above $51,000 |
| **MSTR** | +6.14% | 988,094 | 2.9% | 26,363 | CRYPTO_BETA | n/a | bitcoin traded above $51,000 and the crypto-treasury names rose against a lower tape: MSTR +7.33%, ASST +6.91%, BMNR +5.34% |
| **XXI** | +6.10% | 24,954 | 1.4% | 2,671 | CRYPTO_BETA | n/a | bitcoin-treasury name; bitcoin above $51,000 overnight |
| **ASST** | +5.73% | 263,541 | 2.3% | 1,576 | CRYPTO_BETA | n/a | bitcoin above $51,000 lifted the crypto-treasury complex |
| **TECK** | +5.40% | 55,695 | 1.8% | 23,700 | CATALYST | n/a | copper complex on the refined-copper tariff |
| **BMNR** | +5.18% | 929,097 | 2.4% | 7,862 | CRYPTO_BETA | n/a | bitcoin above $51,000 lifted the crypto-treasury complex |
| **HYMC** | +5.03% | 44,567 | 1.9% | 1,464 | CATALYST | n/a | copper and precious-metals complex on the refined-copper tariff; no company-specific catalyst confirmed for this name |
| **NLY** | -4.67% | 193,233 | 1.3% | 14,000 | CATALYST | n/a | hawkish December Fed minutes point to further rate hikes; the 10-year yield held above 5.1%. NLY also trades ex its $0.75 quarterly dividend today |
| **SBET** | +4.65% | 88,165 | 1.1% | 935 | CRYPTO_BETA | n/a | no catalyst confirmed in this run - an ETH treasury in the crypto-complex bid |
| **OTF** | -4.22% | 23,309 | 0.5% | 3,865 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run - a direct-lending BDC in the same rate-sensitive group as NLY under the hawkish Fed minutes |
| **HL** | +4.08% | 435,255 | 1.2% | 7,410 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run - a precious-metals producer in a weaker tape |

## Focus scan — all names

| Ticker | Ref close | PM price (last pre-market print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ARQQ** | 22.73 | 22.0579 | -2.96% | 48,561 | 0 | $0.00 | $23.6541 | $22.0579 | n/a | IDIOSYNCRATIC | 138 | +17.89% | BORDERLINE_INTRADAY |
| **RXRX** | 2.93 | 2.8900 | -1.36% | 162,556 | 0 | $0.00 | $2.9698 | $2.8900 | n/a | SECTOR_BETA | 137 | -3.30% | BELOW |
| **QMCO** | 22.96 | 23.2462 | +1.25% | 6,987 | 0 | $0.00 | $23.3000 | $22.5600 | n/a | IDIOSYNCRATIC | 149 | +3.89% | BELOW |
| **RPD** | 23.90 | 24.1700 | +1.13% | 25,442 | 0 | $0.00 | $24.9000 | $23.9900 | n/a | NO_MOVE | 148 | +5.01% | BORDERLINE_INTRADAY |
| **S** | 39.41 | 39.7000 | +0.74% | 334,448 | 0 | $0.00 | $40.7200 | $39.4100 | n/a | NO_MOVE | 152 | +7.74% | BELOW |
| **ALLT** | 10.90 | 10.9484 | +0.44% | 3,987 | 0 | $0.00 | $10.9900 | $10.8500 | n/a | NO_MOVE | 167 | +9.66% | BELOW |
| **USAR** | 6.63 | 6.6500 | +0.30% | 2,346,675 | 0 | $0.00 | $6.7500 | $6.5700 | n/a | NO_MOVE | 137 | -8.43% | BELOW |
| **IONQ** | 33.92 | 33.8600 | -0.18% | 910,947 | 0 | $0.00 | $34.3400 | $33.5100 | n/a | NO_MOVE | 152 | +5.83% | BELOW |
| **UTI** | 27.76 | 27.8000 | +0.14% | 464 | 0 | $0.00 | $28.3300 | $27.8000 | n/a | NO_MOVE | 179 | -3.58% | BELOW |
| **OKTA** | 254.05 | 254.0000 | -0.02% | 70,534 | 0 | $0.00 | $263.1300 | $252.6010 | n/a | NO_MOVE | 137 | +4.76% | BELOW |
| **FEIM** | 96.29 |  | n/a | 0 | 0 | $0.00 | n/a | n/a | n/a | NO_MOVE | n/a | -2.23% | NO_PRINT |
| **NGL** | 16.89 |  | n/a | 0 | 0 | $0.00 | n/a | n/a | n/a | NO_MOVE | n/a | -2.31% | NO_PRINT |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **ARQQ** | 48,561 | 1,480,939 | 3.28 | no | -3.17% | 48,561 | Technology Services |
| **RXRX** | 162,556 | 21,042,370 | 0.77 | no | -1.37% | 162,556 | Health Technology |
| **QMCO** | 6,987 | 1,694,225 | 0.41 | no | +1.25% | 6,987 | Electronic Technology |
| **RPD** | 25,442 | 2,111,735 | 1.20 | yes | +0.42% | 25,442 | Technology Services |
| **S** | 334,448 | 13,221,124 | 2.53 | no | +0.30% | 334,448 | Technology Services |
| **ALLT** | 3,987 | 383,882 | 1.04 | no | +0.37% | 3,987 | Electronic Technology |
| **USAR** | 2,346,675 | 40,051,947 | 5.86 | no | +0.23% | 2,346,675 | Producer Manufacturing |
| **IONQ** | 910,947 | 31,821,065 | 2.86 | no | -0.35% | 910,947 | Electronic Technology |
| **UTI** | 464 | 1,553,329 | 0.03 | yes | +0.14% | 464 | Commercial Services |
| **OKTA** | 70,534 | 3,707,339 | 1.90 | no | -0.02% | 70,534 | Technology Services |
| **FEIM** | 0 | 269,730 | 0.00 | no | n/a | n/a | Electronic Technology |
| **NGL** | 0 | 199,510 | 0.00 | no | n/a | n/a | Industrial Services |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | ARQQ | the near-miss band — the ones a 4% gate hides |
| `<2%` | RXRX, QMCO, RPD, S, ALLT, USAR, IONQ, UTI, OKTA | noise |

## Focus names that did not qualify

- **IONQ** — -0.18% · 910,947 shares · $34.3400–$33.5100 · 4 stylists, 7 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout) · setup: good setup that never moved.
- **S** — +0.74% · 334,448 shares · $40.7200–$39.4100 · 3 stylists, 6 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, TV_volume_breakout) · setup: good setup that went nowhere.
- **USAR** — +0.30% · 2,346,675 shares · $6.7500–$6.5700 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that never moved.
- **OKTA** — -0.02% · 70,534 shares · $263.1300–$252.6010 · 3 stylists, 5 origins (A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep) · setup: good setup that never moved.
- **RPD** — +1.13% · 25,442 shares · $24.9000–$23.9900 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **ALLT** — +0.44% · 3,987 shares · $10.9900–$10.8500 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that never moved.
- **ARQQ** — -2.96% · 48,561 shares · $23.6541–$22.0579 · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs) · setup: decent setup that went nowhere.
- **RXRX** — -1.36% · 162,556 shares · $2.9698–$2.8900 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **QMCO** — +1.25% · 6,987 shares · $23.3000–$22.5600 · 2 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **NGL** — n/a · 0 shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep) · setup: decent setup that never moved.
- **UTI** — +0.14% · 464 shares · $28.3300–$27.8000 · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that never moved.
- **FEIM** — n/a · 0 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **IONQ** (4 stylists, 7 origins) and **S** (3 stylists, 6 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-29 and was NOT used as the denominator**
- **the live sources now serve session 2026-12-31, not the denominator session 2026-12-30, so the TradingView/Cboe close is NOT used as a confirmation; the session-exact Nasdaq per-symbol history is used instead**
- **ARQQ** — crossed the bar intraday and gave it back (the pre-market tape reached +4.07% → -2.96% at the snapshot); **stale tape** — the newest print is 138 min behind the wall clock, so the gap is a snapshot, not a live market.
- **RXRX** — **stale tape** — the newest print is 137 min behind the wall clock, so the gap is a snapshot, not a live market.
- **QMCO** — **stale tape** — the newest print is 149 min behind the wall clock, so the gap is a snapshot, not a live market.
- **RPD** — crossed the bar intraday and gave it back (the pre-market tape reached +4.18% → +1.13% at the snapshot); **stale tape** — the newest print is 148 min behind the wall clock, so the gap is a snapshot, not a live market.
- **S** — **stale tape** — the newest print is 152 min behind the wall clock, so the gap is a snapshot, not a live market.
- **ALLT** — **stale tape** — the newest print is 167 min behind the wall clock, so the gap is a snapshot, not a live market.
- **USAR** — **stale tape** — the newest print is 137 min behind the wall clock, so the gap is a snapshot, not a live market.
- **IONQ** — **stale tape** — the newest print is 152 min behind the wall clock, so the gap is a snapshot, not a live market.
- **UTI** — **stale tape** — the newest print is 179 min behind the wall clock, so the gap is a snapshot, not a live market.
- **OKTA** — **stale tape** — the newest print is 137 min behind the wall clock, so the gap is a snapshot, not a live market.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-31` | ok | resolved the expected prior session **2026-12-30** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | failed: HTTP 403 | **source of record** for the published gap, the executed print and pre-market volume - **BLOCKED this fire** (Akamai 'Access Denied' on every request for every symbol, plain Mozilla/5.0 UA over urllib, with and without a Referer, with and without a cache-bust param, and for markettype=pre and markettype=post). The tape leg was served from Yahoo's 1-minute pre-market bars instead, so `exec_shares` is UNEVIDENCED (0) and no name can clear the 25-share leg of the gate. |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | answers, but the regular session is OPEN, so its price is a regular-session print - it is not a pre-market quote and not a candidate for the 2026-12-30 denominator |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | failed: HTTP 403 | independent price cross-check - **BLOCKED this fire** (Cloudflare WAF); the reference close was confirmed by the sweep's own focus.csv + session-exact Nasdaq daily history instead |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | the independent cross-check on every published gap, the pre-market volume, the index and sector proxies for the driver classification, and the market ladder |
| Yahoo chart API (1-minute, includePrePost) | query1.finance.yahoo.com/v8/finance/chart/<SYM>?interval=1m&includePrePost=true | ok for prices, no pre-market volume | the tape of record on this fire - the pre-market session's traded minute closes with real print timestamps |
| Nasdaq extended-trading tape | api.nasdaq.com/api/quote/<SYM>/extended-trading | failed: HTTP 403 | the source of record for the executed print and pre-market volume - BLOCKED this fire (Akamai 'Access Denied' on every request, every UA, every param combination) |
| Nasdaq /info | api.nasdaq.com/api/quote/<SYM>/info | ok | answers, but the session is OPEN, so its price is a regular-session print - not a pre-market quote, and not a close candidate |
| Cboe delayed-quote CDN | cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json | failed: HTTP 403 | independent price cross-check - BLOCKED this fire (Cloudflare WAF) |
| TradingView america scanner | scanner.tradingview.com/america/scan | ok | the independent cross-check on every gap, the pre-market volume, the index and sector proxies for the driver classification, and the market ladder |
| Nasdaq daily history | api.nasdaq.com/api/quote/<SYM>/historical | ok | the session-exact 2026-12-30 settled close that confirms 12/12 reference closes |
| web_search | issuer releases and the wire, 12/31 | ok | the catalysts, the ladder drivers and the tape's non-trading context |

- **Margin against the trigger:** the widest absolute gap on the Focus book is **2.96%** and the widest on the market-wide ladder is **18.83%**, against a 4.00% trigger. The Focus book never printed a gap near the bar, and the ladder names sit outside it by construction, so the flag decision could not have flipped on a different cached vintage.
- **Denominator:** every gap uses the **2026-12-30 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 137-179 min behind the wall clock at the time of the pull. Every print here carries a REAL timestamp from the pre-market session itself, so `tape_lag_min` is the age of that print against the wall clock - a large number on this fire because the platform stalled the fire and the board was reassembled after the 09:30 open, not because the tape was stale.
- **Tape waves:** wave 1 at 11:46:00 ET (12 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY -0.18%), the sector proxy and bitcoin (+5.54% overnight from 12-30 16:00 ET (the pre-market window, 12/31 09:30 ET)) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap is the Yahoo minute tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the Yahoo minute tape's last pre-market print in every row, and no live quote is published on this fire because the regular session was already open when the board was reassembled.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- **Tape origin degraded.** The Nasdaq extended-trading tape answered HTTP 403 (Akamai 'Access Denied') from this egress on every symbol, with a plain Mozilla/5.0 UA over urllib, with and without a Referer, with and without a cache-bust param, and for markettype=pre and markettype=post; the Cboe delayed-quote CDN answered HTTP 403 (Cloudflare WAF). The tape leg was therefore served from Yahoo's 1-minute pre-market bars - the pre-market session 04:00-09:30 ET as real traded minute closes with real print timestamps. That source publishes no pre-market VOLUME (every pre-market bar reads volume 0, including on AAPL and QQQ, while the regular-session bars carry real volume), so `exec_shares` is published as **0 = UNEVIDENCED (not no-trade)**: the 25-share leg of the gate could NOT be measured and **no Focus name can be FLAGGED** on this fire.
- **The published snapshot is the 08:34 ET slot, reconstructed late.** The platform stalled this fire (stall_min 89 min: the previous turn ended on '42212: Token Plan usage limit reached', 2056), so the run was reassembled at ~11:50 ET, after the 09:30 open. Every gap, range and volume below is the pre-market session's own reading: the last pre-market print at or before 09:30 ET for each Focus name, measured against the 2026-12-30 settled close. Yahoo's minute feed is the printed tape; TradingView's pre-market aggregate is the independent cross-check, and the two agree name by name (mean absolute difference 0.38pp, worst 2.07pp on TGB, where the two sources sampled different prints of the same session).
- **The denominator.** TradingView's `close` field now serves the OPEN 2026-12-31 session, so it is not a candidate for the 2026-12-30 denominator; the resolver excludes it for that reason. Every gap uses the 2026-12-30 settled close from the prior sweep's own `focus.csv` column, confirmed for 12/12 names against session-exact Nasdaq daily history.
- **One story behind a group of names.** Ten of the twenty market-wide gap leaders are the copper complex on the refined-copper tariff (TGB, IE, FCX, HBM, SCCO, ERO, TECK, TMQ, HYMC). The engine classes them IDIOSYNCRATIC because the sector ETFs were flat overnight (XLB +0.54%), so the policy driver is named here rather than inferred from the class.
- **Crypto beta in the ladder.** Bitcoin traded above $51,000 overnight and the crypto-treasury names rose against a lower tape (MSTR, ASST, BMNR, XXI, PURR, SBET, CYPH). The engine's CRYPTO_BASKET lists the miners, not the treasury names, so those rows are extended into the basket locally (the same extension cron #08 made on 2026-12-24) and are classed CRYPTO_BETA on the bitcoin proxy.
- **Rates drove the two downside names.** The December Fed minutes were read as hawkish - nearly all policymakers saw further hikes in 2027 - and the 10-year yield rose to about 5.14% from 5.06%. NLY (-4.67%) and OTF (-4.22%) are the rate-sensitive direct-lending group, and NLY also trades ex a $0.75 quarterly dividend today.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

