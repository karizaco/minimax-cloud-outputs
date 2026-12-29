---
status: degraded
degraded_sources: 1
run_status: on_time
session_close_et: "16:00"
---
_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+cboe+nasdaq-secondaryData · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Tuesday, 29 December 2026

**DEGRADED 1 · US pre-market gap board · the tape of record was substituted, so size is a stand-in reading**

Pre-market tape snapshots **08:52:33 ET (wave 1, 12 names), 08:54:48 ET (wave 2, 2 names)**; universe = the Focus list of the completed **2026-12-28** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. **Source of record: the CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA)** - api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Access Denied) from this egress, so the Nasdaq tape was SUBSTITUTED; TradingView is the independent cross-check.

## TL;DR

- **the Focus roster turned over COMPLETELY since the 2026-12-28 board - 0 of 12 names carried over (yesterday's board was the 2026-12-24 sweep: ABVX, ALM, ALOY, BHF, BRUN, CRWV, ERAS, HYMC, MDXG, NUAI, SHAZ, UUUU), so this morning's book is a different 12 setups, not yesterday's winners carried forward**
- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): XRX +9.60% — AI-powered cyberattack concerns push companies back toward paper-based recordkeeping; +35.1% Monday to $1.77 and +18.1% pre-market at the article's print - the gap has already given back about a third. Elevated short interest adds volatility; no issuer release.; IONQ +7.06% — S&P MidCap 400 inclusion effective Jan 4, 2027, replacing Equitable Holdings (acquired by Corebridge Financial) - index demand ahead of the rebalance.; LAES +6.79% — $100M of a $150M 2027 capital plan earmarked for US expansion (Dallas chip design/testing, post-quantum security) plus $50M into quantum technology and M&A; FY2027 revenue guided $45-55M against FY2026's at least $28.5M..
- **Caveat that changes how this reads:** **the Focus book's tape came from a SUBSTITUTE** - api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Access Denied) from this egress for every symbol, so the published gap, the executed size and the pre-market volume come from the CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA) instead - a stand-in reading, not the source of record; **1 name(s) printed on a tape more than 30 min old** (CMRC 294 min), so the gap behind them is a snapshot, not a live market.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **XRX** | +9.60% | 9,352,175 | 49.6% | 243 | IDIOSYNCRATIC | n/a | AI-powered cyberattack concerns push companies back toward paper-based recordkeeping; +35.1% Monday to $1.77 and +18.1% pre-market at the article's print - the gap has already given back about a third. Elevated short interest adds volatility; no issuer release. |
| **IONQ** | +7.06% | 1,604,770 | 5.5% | 13,687 | IDIOSYNCRATIC | n/a | S&P MidCap 400 inclusion effective Jan 4, 2027, replacing Equitable Holdings (acquired by Corebridge Financial) - index demand ahead of the rebalance. |
| **LAES** | +6.79% | 1,369,430 | 3.0% | 508 | IDIOSYNCRATIC | 0.1x | $100M of a $150M 2027 capital plan earmarked for US expansion (Dallas chip design/testing, post-quantum security) plus $50M into quantum technology and M&A; FY2027 revenue guided $45-55M against FY2026's at least $28.5M. |
| **CRML** | +6.33% | 1,879,517 | 11.5% | 845 | IDIOSYNCRATIC | n/a | group move on one POLICY story - China weighs broad new rare-earth export limits after the US AI-chip export bill became law; CRML +19.4% Monday and the same story carried USAR +13.1%. Not an issuer release. |
| **LZM** | +6.13% | 3,646,780 | 916.7% | 383 | IDIOSYNCRATIC | n/a | exclusive Memorandum of Agreement with Lygend for the US$831M sale of its 84% stake in Tembo Nickel (the Kabanga Nickel Project); the Board judged it the most attractive risk-adjusted, post-tax value outcome. |
| **GPRO** | +4.84% | 4,178,246 | 15.5% | 200 | IDIOSYNCRATIC | n/a | meme-stock momentum: influencer 'Togi' (Shane Stoffer) disclosed a ~2.58M-share (~1.87% of Class A) position after buying more than 1M shares; +30% Monday and doubled on the week, still below $1. |
| **YOU** | +4.09% | 27,768 | 1.6% | 7,631 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **USAR** | 6.89 | 7.0900 | +2.90% | 4,925,648 | 4,925,648 | $34,922,844.32 | n/a | n/a | +3.05% | IDIOSYNCRATIC | 0 | +13.13% | BELOW |
| **AGLT** | 15.86 | 16.1500 | +1.83% | 479,535 | 479,535 | $7,744,490.25 | $17.3100 | $16.0010 | +1.58% | IDIOSYNCRATIC | 1 | -11.20% | BELOW |
| **SNDK** | 87.70 | 86.1000 | -1.82% | 3,747,908 | 3,747,908 | $322,694,878.80 | $88.2400 | $86.2300 | -1.79% | SECTOR_BETA | 0 | +0.27% | BELOW |
| **ONDS** | 4.94 | 5.0000 | +1.22% | 1,503,103 | 1,503,103 | $7,515,515.00 | $5.0300 | $4.9200 | +1.42% | IDIOSYNCRATIC | 0 | -4.45% | BELOW |
| **MSTR** | 63.60 | 62.9000 | -1.10% | 1,479,880 | 1,479,880 | $93,084,452.00 | $63.9900 | $62.7400 | -1.07% | SECTOR_BETA | 0 | -3.49% | BELOW |
| **QMCO** | 20.24 | 20.4400 | +0.99% | 7,693 | 7,693 | $157,244.92 | $20.5800 | $20.1000 | +1.11% | IDIOSYNCRATIC | 10 | -2.97% | BELOW |
| **ANT** | 154.16 | 155.6300 | +0.95% | 3,005,804 | 3,005,804 | $467,793,276.52 | $156.2500 | $154.4580 | +0.98% | SECTOR_BETA | 0 | -1.84% | BELOW |
| **GLXY** | 10.65 | 10.6000 | -0.47% | 19,975 | 19,975 | $211,735.00 | $10.7100 | $10.3900 | -0.47% | NO_MOVE | 5 | -0.47% | BELOW |
| **IREN** | 13.97 | 14.0200 | +0.36% | 4,284,915 | 4,284,915 | $60,074,508.30 | $14.1700 | $13.8100 | +0.35% | NO_MOVE | 0 | +1.67% | BELOW |
| **CMRC** | 4.12 | 4.1100 | -0.24% | 226 | 226 | $928.86 | $4.1100 | $4.1100 | -0.24% | NO_MOVE | 295 | -0.96% | BELOW |
| **NVDA** | 141.85 | 141.8100 | -0.03% | 6,028,000 | 6,028,000 | $854,830,680.00 | $142.8800 | $141.0500 | -0.01% | NO_MOVE | 0 | +0.01% | BELOW |
| **XIFR** | 10.74 | 10.7400 | +0.00% | 9,144 | 9,144 | $98,206.56 | $10.7500 | $10.7300 | +0.00% | NO_MOVE | 5 | -0.37% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **USAR** | 4,925,648 | 33,546,929 | 14.68 | no | +2.68% | 2,150,198 | Producer Manufacturing |
| **AGLT** | 479,535 | 4,896,887 | 9.79 | no | +2.21% | 336,529 | Producer Manufacturing |
| **SNDK** | 3,747,908 | 109,009,200 | 3.44 | no | -1.37% | 1,667,230 | Electronic Technology |
| **ONDS** | 1,503,103 | 40,138,061 | 3.74 | no | +1.82% | 694,206 | Electronic Technology |
| **MSTR** | 1,479,880 | 34,225,967 | 4.32 | no | -1.12% | 260,592 | Finance |
| **QMCO** | 7,693 | 1,651,270 | 0.47 | no | +1.68% | 4,437 | Electronic Technology |
| **ANT** | 3,005,804 | n/a | n/a | no | +1.22% | 1,270,118 | Technology Services |
| **GLXY** | 19,975 | 9,285,787 | 0.22 | no | -0.01% | 9,687 | Finance |
| **IREN** | 4,284,915 | 80,981,040 | 5.29 | no | +0.78% | 1,668,428 | Technology Services |
| **CMRC** | 226 | 1,541,868 | 0.01 | no | -0.24% | 100 | Technology Services |
| **NVDA** | 6,028,000 | 311,891,067 | 1.93 | no | +0.27% | 2,321,189 | Electronic Technology |
| **XIFR** | 9,144 | 3,482,883 | 0.26 | no | +0.09% | 4,539 | Utilities |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | USAR | the near-miss band — the ones a 4% gate hides |
| `<2%` | AGLT, SNDK, ONDS, MSTR, QMCO, ANT, GLXY, IREN, CMRC, NVDA, XIFR | noise |

## Focus names that did not qualify

- **ONDS** — +1.22% · 1,503,103 shares · $5.0300–$4.9200 · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **USAR** — +2.90% · 4,925,648 shares · n/a–n/a · 3 stylists, 5 origins (A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout) · setup: good setup that went nowhere.
- **AGLT** — +1.83% · 479,535 shares · $17.3100–$16.0010 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **SNDK** — -1.82% · 3,747,908 shares · $88.2400–$86.2300 · 3 stylists, 4 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim) · setup: good setup that went nowhere.
- **MSTR** — -1.10% · 1,479,880 shares · $63.9900–$62.7400 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **IREN** — +0.36% · 4,284,915 shares · $14.1700–$13.8100 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that never moved.
- **QMCO** — +0.99% · 7,693 shares · $20.5800–$20.1000 · 2 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **ANT** — +0.95% · 3,005,804 shares · $156.2500–$154.4580 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **CMRC** — -0.24% · 226 shares · $4.1100–$4.1100 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid) · setup: decent setup that never moved.
- **NVDA** — -0.03% · 6,028,000 shares · $142.8800–$141.0500 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, jeff_sun_canslim) · setup: decent setup that never moved.
- **XIFR** — +0.00% · 9,144 shares · $10.7500–$10.7300 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid) · setup: decent setup that never moved.
- **GLXY** — -0.47% · 19,975 shares · $10.7100–$10.3900 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **ONDS** (3 stylists, 6 origins) and **USAR** (3 stylists, 5 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-24 and was NOT used as the denominator**
- **Every Focus row's tape came from a SUBSTITUTE source.** api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Akamai 'Access Denied') from this egress for every symbol, so the published gap, the executed size and the pre-market volume come from the CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA). The quote and its clock are real; the attribution is a SUBSTITUTION for the source of record.
- **CMRC** — **stale tape** — the newest print is 294 min behind the wall clock, so the gap is a snapshot, not a live market.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-29` | ok | resolved the expected prior session **2026-12-28** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | substituted: CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA) - api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Access Denied) from this egress | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| CNBC extended-hours quote | quote.cnbc.com/quote-html-webservice/restQuote/symbolType/symbol?exthrs=1 | ok (substitute for the tape of record) | the pre-market print, its CTA volume and its clock for every Focus name |
| web_search / wire and issuer releases | Reuters, CNBC, Benzinga, Business Wire, Yahoo Finance, TheStreet, stockanalysis | ok | the confirmed catalysts and the group-move notes |

- **Margin against the trigger:** the widest absolute gap on any source is **2.90%** against a 4.00% trigger — a 1.38x margin, so the flag decision is immune to which cached vintage a source returns.
- **The tape was SUBSTITUTED.** The source of record - api.nasdaq.com/api/quote/<SYM>/extended-trading - answers HTTP 403 (Akamai 'Access Denied') from this egress for every symbol, so the published gap, the executed size and the pre-market volume come from the CNBC extended-hours quote (Last NASDAQ LS, VOL From CTA), and the pre-market RANGE comes from TradingView because the substitute carries no range. The substitute prints the consolidated last trade with its CTA volume and its own clock, so the size and the lag are measured - on a stand-in source, not on the source of record.
- **Denominator:** every gap uses the **2026-12-28 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 0-294 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:52:33 ET (12 names); wave 2 at 08:54:48 ET (2 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY -0.05%), the sector proxy and bitcoin (-0.87% overnight from 12-28 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap stays the Nasdaq tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- **The tape of record was SUBSTITUTED.** api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Akamai 'Access Denied') from this egress for every symbol, so the published gap, the executed size and the pre-market volume come from the CNBC extended-hours quote, which carries the consolidated last trade with its CTA volume and its own clock. Its volume is the CUMULATIVE extended-hours volume of the session rather than the size of the single last print - read `Exec shares` as the session's pre-market size.
- **The pre-market RANGE on every Focus row comes from TradingView**, because the substitute source carries no range; the substitute's price, volume and clock are its own.
- **One story moves two rows.** CRML (ladder) and USAR (Focus) are the same POLICY trade - China's rare-earth export limits against the US AI-chip export bill - not two independent setups; CRML +19.4% and USAR +13.1% on Monday, +5.7% and +2.9% pre-market today.
- **The quantum complex is three separate catalysts, one complex.** IONQ (S&P MidCap 400 inclusion), LAES ($100M US expansion) and XNDU (Rosenblatt's Quantum Computing Series) each have their own confirmed news, and the sector ETF proxies were flat, so the engine classifies them IDIOSYNCRATIC.
- **The tape's own fade is published, not hidden.** Xerox was +18.1% pre-market at 06:14 ET and is +11.2% at this snapshot; LZM printed +9.4% on the first pull and is +5.4% now. The ladder is re-scanned on every wave, so its gaps MOVE between the pull and the render.
- **Macro backdrop:** index futures lower on geopolitical tension (US strikes on Cuba), tighter AI-chip export controls and caution ahead of the FOMC minutes on Dec 30 - SPY -0.01%, QQQ -0.17%, IWM -0.14% pre-market; bitcoin -0.87% overnight from 12-28 16:00 ET, so the crypto-beta names in the Focus book (IREN, GLXY, MSTR) did not move.
- **Agility Robotics (AGLT)** fell ~11% Monday into a major January reveal and is +1.8% pre-market - a five-origin, three-stylist setup that went nowhere, and the top non-qualifying name on this board.
- **Cboe answered this run** (it needs a www.cboe.com Referer header; the universe resolver did not send one, so the resolver's Cboe confirmation was empty while the pull's cross-check succeeded) - the reference close is therefore confirmed by four sources on every Focus name: the sweep's own focus.csv, TradingView, Cboe and Nasdaq's secondaryData.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

