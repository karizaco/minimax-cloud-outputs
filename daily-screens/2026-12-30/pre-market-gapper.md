---
status: degraded
degraded_sources: 3
run_status: on_time
session_close_et: "16:00"
---
_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Wednesday, 30 December 2026

**DEGRADED 3 · US pre-market gap board · the tape of record was substituted, so print size is unevidenced**

Pre-market tape snapshots **08:49:21 ET (wave 1, 12 names)**; universe = the Focus list of the completed **2026-12-29** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. **DEGRADED TAPE - the Nasdaq extended-trading tape answered HTTP 403 this fire, so the tape leg was served from TradingView's live pre-market aggregate: `exec_shares` is UNEVIDENCED (0 = not evidenced, NOT no-trade), the size leg of the gate cannot be met and no name can be FLAGGED.** Nasdaq `/info` and the TradingView scanner answered.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): JLHL +28.33% — no catalyst confirmed in this run - the wire notes the move has no identified cause on a $264M market cap and thin holiday volume; SHAZ +11.75% — $330M private placement at $38.14/unit (about 25% above the 12/29 close) plus a 4.75-year GPU compute agreement for ~10.6 MW valued near $920M; the placement closes in early January 2027; CYPH +10.16% — no company announcement - a leveraged echo of the Zcash rebound (about +5.25% in 24h to roughly $826); Cypherpunk holds 349,261 ZEC.
- **Caveat that changes how this reads:** **the 4% gap is NOT the gate** - 1 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): CRML +6.93% with unevidenced print size; **API (quote +7.99% / pre-market aggregate +2.06%) cleared the bar on the live quote but not on the pre-market aggregate** - a quote is not a market; **12 of 12 names have UNEVIDENCED print size** (`exec_shares` = 0) because the Nasdaq tape answered HTTP 403 - the size leg of the gate could NOT be measured, which is not the same as a thin print.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **JLHL** | +28.33% | 816,875 | 103.6% | 264 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run - the wire notes the move has no identified cause on a $264M market cap and thin holiday volume |
| **SHAZ** | +11.75% | 277,321 | 8.3% | 1,174 | IDIOSYNCRATIC | n/a | $330M private placement at $38.14/unit (about 25% above the 12/29 close) plus a 4.75-year GPU compute agreement for ~10.6 MW valued near $920M; the placement closes in early January 2027 |
| **CYPH** | +10.16% | 84,234 | 5.2% | 239 | IDIOSYNCRATIC | n/a | no company announcement - a leveraged echo of the Zcash rebound (about +5.25% in 24h to roughly $826); Cypherpunk holds 349,261 ZEC |
| **CRML** | +6.93% | 3,765,322 | 19.8% | 1,007 | IDIOSYNCRATIC | n/a | the rare-earth complex re-rated after the China chip ban became law; CRML itself jumped 17% on 12/29 and is still down 41% year-to-date with no sales before 2029 |
| **TMQ** | +6.35% | 138,743 | 6.5% | 230 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run - a copper explorer moving with the critical-minerals complex |
| **BB** | +5.56% | 716,086 | 4.6% | 7,575 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **XRX** | -5.23% | 1,181,786 | 5.5% | 210 | IDIOSYNCRATIC | n/a | no corporate catalyst - a retail-driven trade in legacy printing and analog record-keeping after a 35% surge, up 140% over a month, with elevated short interest |
| **ALLT** | +4.73% | 23,245 | 6.3% | 490 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RPD** | +4.48% | 36,939 | 1.8% | 1,560 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RSKD** | +4.25% | 52,361 | 2.5% | 1,446 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

## Focus scan — all names

| Ticker | Ref close | PM price (pre-market reading) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CRML** | 4.18 | 4.4698 | +6.93% | 3,765,322 | 0 | $0.00 | $4.5300 | $4.1800 | +5.25% | IDIOSYNCRATIC | 0 | +19.09% | BORDERLINE_THIN |
| **ANT** | 150.34 | 153.5400 | +2.13% | 1,651,836 | 0 | $0.00 | $154.2800 | $152.1114 | +1.96% | SECTOR_BETA | 0 | -2.48% | BELOW |
| **API** | 3.88 | 3.9600 | +2.06% | 120 | 0 | $0.00 | $3.9600 | $3.9600 | +7.99% | SECTOR_BETA | 0 | -4.32% | BORDERLINE_TAPE_ONLY |
| **SNDK** | 86.52 | 88.0400 | +1.76% | 1,372,756 | 0 | $0.00 | $88.3800 | $87.2200 | +1.73% | SECTOR_BETA | 0 | -1.35% | BELOW |
| **UAMY** | 3.06 | 3.1100 | +1.63% | 137,033 | 0 | $0.00 | $3.1390 | $3.0400 | +3.27% | IDIOSYNCRATIC | 0 | -1.92% | BELOW |
| **CIFR** | 6.85 | 6.9110 | +0.89% | 172,261 | 0 | $0.00 | $6.9500 | $6.8500 | +1.31% | NO_MOVE | 0 | -5.91% | BELOW |
| **BSP** | 42.64 | 43.0000 | +0.84% | 1,341 | 0 | $0.00 | $43.0400 | $42.8000 | +0.84% | NO_MOVE | 0 | -0.87% | BELOW |
| **YOU** | 59.76 | 60.1300 | +0.62% | 6,801 | 0 | $0.00 | $61.8800 | $59.8000 | +0.10% | NO_MOVE | 0 | +2.82% | BELOW |
| **WHR** | 20.47 | 20.5500 | +0.39% | 4,306 | 0 | $0.00 | $20.6500 | $20.5300 | +0.44% | NO_MOVE | 0 | -9.46% | BELOW |
| **ALOY** | 5.34 | 5.3500 | +0.19% | 68,393 | 0 | $0.00 | $5.7000 | $5.3500 | -0.84% | NO_MOVE | 0 | +5.74% | BORDERLINE_INTRADAY |
| **USAR** | 7.24 | 7.2516 | +0.16% | 1,718,052 | 0 | $0.00 | $7.3300 | $7.2200 | +0.14% | NO_MOVE | 0 | +5.00% | BELOW |
| **UUUU** | 6.69 | 6.6950 | +0.07% | 234,335 | 0 | $0.00 | $6.7400 | $6.6700 | -0.28% | NO_MOVE | 0 | -6.30% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **CRML** | 3,765,322 | 19,009,751 | 19.81 | no | +6.93% | 3,765,322 | Non-Energy Minerals |
| **ANT** | 1,651,836 | n/a | n/a | yes | +2.13% | 1,651,836 | Technology Services |
| **API** | 120 | 189,979 | 0.06 | yes | +2.06% | 120 | Technology Services |
| **SNDK** | 1,372,756 | 108,076,265 | 1.27 | yes | +1.76% | 1,372,756 | Electronic Technology |
| **UAMY** | 137,033 | 8,056,975 | 1.70 | no | +1.63% | 137,033 | Non-Energy Minerals |
| **CIFR** | 172,261 | 46,775,207 | 0.37 | no | +0.89% | 172,261 | Technology Services |
| **BSP** | 1,341 | 4,078,764 | 0.03 | yes | +0.84% | 1,341 | Technology Services |
| **YOU** | 6,801 | 1,887,470 | 0.36 | yes | +0.62% | 6,801 | Technology Services |
| **WHR** | 4,306 | 4,674,980 | 0.09 | yes | +0.39% | 4,306 | Consumer Durables |
| **ALOY** | 68,393 | 2,281,836 | 3.00 | yes | +0.19% | 68,393 | Non-Energy Minerals |
| **USAR** | 1,718,052 | 37,943,498 | 4.53 | no | +0.16% | 1,718,052 | Producer Manufacturing |
| **UUUU** | 234,335 | 13,493,188 | 1.74 | no | +0.07% | 234,335 | Non-Energy Minerals |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | CRML | at the bar |
| `2–4%` | ANT, API | the near-miss band — the ones a 4% gate hides |
| `<2%` | SNDK, UAMY, CIFR, BSP, YOU, WHR, ALOY, USAR, UUUU | noise |

## Focus names that did not qualify

- **CRML** — +6.93% · 3,765,322 shares · $4.5300–$4.1800 · 4 stylists, 9 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout, U_stockbee_dep) · setup: good setup that moved hard — +6.93%, at the bar.
- **USAR** — +0.16% · 1,718,052 shares · $7.3300–$7.2200 · 4 stylists, 7 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) · setup: good setup that never moved.
- **CIFR** — +0.89% · 172,261 shares · $6.9500–$6.8500 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) · setup: good setup that went nowhere.
- **UUUU** — +0.07% · 234,335 shares · $6.7400–$6.6700 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) · setup: good setup that never moved.
- **YOU** — +0.62% · 6,801 shares · $61.8800–$59.8000 · 3 stylists, 4 origins (A_stockbee_4pct, G_peoplewish, U_stockbee_dep, jeff_sun_canslim) · setup: good setup that went nowhere.
- **UAMY** — +1.63% · 137,033 shares · $3.1390–$3.0400 · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, U_stockbee_dep) · setup: decent setup that went nowhere.
- **ALOY** — +0.19% · 68,393 shares · $5.7000–$5.3500 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that never moved.
- **ANT** — +2.13% · 1,651,836 shares · $154.2800–$152.1114 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **SNDK** — +1.76% · 1,372,756 shares · $88.3800–$87.2200 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **WHR** — +0.39% · 4,306 shares · $20.6500–$20.5300 · 2 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, U_stockbee_dep) · setup: decent setup that never moved.
- **API** — +2.06% · 120 shares · $3.9600–$3.9600 · 2 stylists, 2 origins (A_stockbee_4pct, V_peoplewish_shoryuken) · setup: decent setup that went nowhere.
- **BSP** — +0.84% · 1,341 shares · $43.0400–$42.8000 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **CRML** (4 stylists, 9 origins) and **USAR** (4 stylists, 7 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-28 and was NOT used as the denominator**
- **CRML** — gap +6.93% cleared the bar, but the print size is **UNEVIDENCED** (`exec_shares` = 0 because the Nasdaq tape answered HTTP 403) - the size leg of the gate could NOT be checked, which is not the same as a thin print.
- **API** — **a quote, not a market** - live quote +7.99% (bid 3.88 / ask 4.29) against the pre-market aggregate at +2.06%.
- **ALOY** — crossed the bar intraday and gave it back (the pre-market tape reached +6.74% → +0.19% at the snapshot).

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-30` | ok | resolved the expected prior session **2026-12-29** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | failed: HTTP 403 | **source of record** for the published gap, the executed print and pre-market volume - **BLOCKED this fire** (HTTP 403 from this egress on every request, plain Mozilla/5.0 UA over urllib, with and without a Referer, 0.07 s per request). The tape leg was served from TradingView's live pre-market aggregate instead, so `exec_shares` is UNEVIDENCED (0) and no name can clear the 25-share leg of the gate. |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask - published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | failed: HTTP 403 | independent price cross-check - **BLOCKED this fire** (Cloudflare WAF); the reference close was confirmed by the sweep's own focus.csv + TradingView + session-exact Nasdaq history instead |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | the live pre-market aggregate (the tape leg this fire), the reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search | issuer releases and the pre-market tape (12/30) | ok | the catalysts, the ladder drivers and the tape's non-trading context |
| Yahoo chart API | query1.finance.yahoo.com/v8/finance/chart/<SYM>?interval=1m&includePrePost=true | failed: HTTP 200 with 0 bars for the current session | the tape fallback probe - a content failure, not a fetch failure |

- **Margin against the trigger:** the widest absolute gap on any source is **6.93%** against a 4.00% trigger — a 0.58x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-29 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the Nasdaq tape was unavailable this fire, so `tape_lag_min` is the age of the TradingView READING (a live pull), not of a print: TradingView publishes no internal timestamp for its pre-market aggregate, so the staleness of the underlying prints is NOT observable on this fire.
- **Tape waves:** wave 1 at 08:49:21 ET (12 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY +0.14%), the sector proxy and bitcoin (+1.62% overnight from 12-29 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap is the TradingView pre-market aggregate's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the TradingView pre-market aggregate measured against the same reference close, and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- **Tape origin degraded.** The Nasdaq extended-trading tape answered HTTP 403 from this egress on every request (plain Mozilla/5.0 UA over urllib, with and without a Referer, 0.07 s per request) while /info answered HTTP 200 in 0.17-0.24 s; the Cboe delayed-quote CDN answered HTTP 403 (Cloudflare WAF); the Yahoo chart API answered HTTP 200 but carried ZERO bars for the current session. The tape leg was therefore served from TradingView's live pre-market aggregate - the documented substitution in docs/IMPROVEMENTS-2026-12-24-cron08-nasdaq-tape-origin-unreachable.md. exec_shares is published as **0 = UNEVIDENCED (not no-trade)**, so the 25-share leg of the gate cannot be met and **no name can be FLAGGED** on this fire.
- **The published snapshot is the 08:49 ET wave.** The re-pull wave was not taken: this run's turn ran past the 09:30 ET open, and after the open TradingView's pre-market fields carry the live session rather than the pre-open print, so a re-pull would have replaced the pre-market board with regular-session data instead of refreshing it.
- **Assembled after the open** (10:0x ET): this board reconstructs the 08:34 ET pre-market slot from its 08:49 ET wave. Every gap, volume and range below is the pre-open reading.
- **One story behind a group of names.** The critical-minerals complex moved together on the China chip-ban story (CRML +17% on 12/29, rare-earth retaliation fears); the engine classifies CRML IDIOSYNCRATIC because the sector ETFs were flat overnight, so the policy driver is named here rather than inferred from the class.
- **Crypto beta in the ladder.** Bitcoin rose overnight from the 12/29 16:00 ET close and Zcash rebounded with it; CYPH is a leveraged echo of that move, not a company event. The engine's CRYPTO_BASKET does not include CYPH, so the class reads IDIOSYNCRATIC - the beta is named here instead.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

