---
status: degraded
degraded_sources: 2
run_status: on_time
session_close_et: "16:00"
---
_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Monday, 28 December 2026

**DEGRADED 2 · US pre-market gap board · no executed tape, so the Focus book is unmeasured**

Pre-market snapshots **08:40:19 ET (wave 1, 12 names), 08:49:26 ET (wave 2, 0 names)**; universe = the Focus list of the completed **2026-12-24** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. **The Nasdaq extended-trading tape answered HTTP 403 from this egress, so the Focus book carries NO executed prints and the market ladder (TradingView) is the book.**

## TL;DR

- **0 of 12 Focus names flagged - and the Focus book COULD NOT fire: the executed pre-market tape was unavailable (HTTP 403 from this egress), so no Focus name can be qualified on size.** The quotes and the TradingView pre-market data are real; the executed gap, size and pre-market volume are absent for every Focus name.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): CRML +15.28% — group move on one policy story: Trump let the AI chip export bill become law and China weighs rare-earth export limits — CRML +14.3% pre-market; USAR +9.58% — Trump did not veto the Export Controls Modernization Act (it takes effect in 10 days) and Beijing weighs rare-earth limits — USAR gapped ~9% pre-market; UAMY +8.39% — group move, not an issuer release — antimony is on the same China-export-curb list (no UAMY release found).
- **Caveat that changes how this reads:** **the Focus book's tape was UNAVAILABLE** - api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Access Denied) from this egress for every symbol, so NO_PRINT on a Focus row means NO READABLE TAPE, not an inactive pre-market, and NO Focus name can clear the size gate; the market ladder below is the book; **12 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **CRML** | +15.28% | 2,831,424 | 21.9% | 708 | IDIOSYNCRATIC | n/a | group move on one policy story: Trump let the AI chip export bill become law and China weighs rare-earth export limits — CRML +14.3% pre-market |
| **USAR** | +9.58% | 6,226,663 | 21.1% | 2,625 | IDIOSYNCRATIC | n/a | Trump did not veto the Export Controls Modernization Act (it takes effect in 10 days) and Beijing weighs rare-earth limits — USAR gapped ~9% pre-market |
| **UAMY** | +8.39% | 457,780 | 6.1% | 409 | IDIOSYNCRATIC | n/a | group move, not an issuer release — antimony is on the same China-export-curb list (no UAMY release found) |
| **UUUU** | +7.85% | 557,905 | 4.5% | 1,788 | IDIOSYNCRATIC | n/a | the same policy story — UUUU jumped nearly 9% overnight on the rare-earth supply-chain re-rating |
| **LAES** | -7.19% | 1,492,443 | 3.3% | 548 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **XNDU** | -6.23% | 94,520 | 1.1% | 1,113 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **FITB/PK** | -6.01% | 20,565 | 32.1% | 42,715 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SMCI** | -5.71% | 612,208 | 1.7% | 18,309 | IDIOSYNCRATIC | n/a | Super Micro seeks approval for 750M more shares as its headroom runs low — dilution overhang, SMCI -5.8% pre-market |
| **NB** | +5.67% | 119,401 | 4.6% | 362 | IDIOSYNCRATIC | n/a | group move on the same rare-earth/critical-minerals policy story |
| **RZLV** | -5.39% | 242,869 | 2.3% | 521 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **IREN** | -5.24% | 1,889,185 | 2.3% | 5,831 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RCAT** | +5.23% | 672,098 | 7.5% | 373 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **MP** | +5.15% | 1,206,711 | 12.2% | 7,409 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AXTI** | -5.00% | 145,866 | 1.7% | 2,314 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SHAZ** | -4.98% | 33,662 | 1.0% | 1,221 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ALOY** | +4.98% | 120,565 | 5.8% | 322 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SMR** | -4.95% | 556,302 | 1.7% | 1,303 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BTDR** | -4.93% | 139,272 | 0.8% | 953 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **HIVE** | -4.73% | 43,546 | 0.4% | 468 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GLXY** | -4.67% | 67,933 | 0.7% | 4,127 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **EOSE** | -4.65% | 530,430 | 2.7% | 630 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ASST** | -4.61% | 294,075 | 2.7% | 1,585 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **WULF** | -4.49% | 128,397 | 0.3% | 5,356 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **FLNC** | -4.44% | 141,781 | 1.5% | 1,191 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BTBT** | -4.41% | 172,093 | 0.7% | 204 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_41 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ABVX** | 79.41 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +0.22% | NO_MOVE | n/a | -2.98% | NO_PRINT |
| **ALM** | 9.35 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +4.60% | IDIOSYNCRATIC | n/a | +1.52% | NO_PRINT |
| **ALOY** | 4.62 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +6.93% | IDIOSYNCRATIC | n/a | -1.28% | NO_PRINT |
| **BHF** | 28.43 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -1.51% | MARKET_BETA | n/a | +1.21% | NO_PRINT |
| **BRUN** | 4.96 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -6.80% | IDIOSYNCRATIC | n/a | +5.53% | NO_PRINT |
| **CRWV** | 57.05 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -4.10% | IDIOSYNCRATIC | n/a | +2.35% | NO_PRINT |
| **ERAS** | 19.61 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -1.63% | NO_MOVE | n/a | -0.15% | NO_PRINT |
| **HYMC** | 17.11 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -2.40% | IDIOSYNCRATIC | n/a | -0.75% | NO_PRINT |
| **MDXG** | 3.37 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -0.30% | NO_MOVE | n/a | -3.71% | NO_PRINT |
| **NUAI** | 5.63 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -3.02% | IDIOSYNCRATIC | n/a | -1.57% | NO_PRINT |
| **SHAZ** | 31.73 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | -4.79% | IDIOSYNCRATIC | n/a | +2.06% | NO_PRINT |
| **UUUU** | 6.75 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +7.85% | IDIOSYNCRATIC | n/a | +3.05% | NO_PRINT |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **ABVX** | n/a | 1,784,751 | 0.06 | no | +0.22% | 1,150 | Health Technology |
| **ALM** | n/a | 7,425,160 | 2.17 | no | +4.81% | 161,282 | Non-Energy Minerals |
| **ALOY** | n/a | 2,093,908 | 5.61 | no | +4.90% | 117,484 | Non-Energy Minerals |
| **BHF** | n/a | 2,118,882 | 0.04 | no | -1.51% | 794 | Finance |
| **BRUN** | n/a | 3,886,913 | 0.45 | no | -7.06% | 17,643 | Technology Services |
| **CRWV** | n/a | 59,475,158 | 0.68 | no | -4.35% | 405,053 | Technology Services |
| **ERAS** | n/a | 6,931,489 | n/a | no | n/a | n/a | Health Technology |
| **HYMC** | n/a | 2,521,703 | 0.19 | no | -1.93% | 4,731 | Non-Energy Minerals |
| **MDXG** | n/a | 1,774,017 | 0.01 | no | -0.89% | 102 | Health Technology |
| **NUAI** | n/a | 13,532,589 | 0.40 | no | -3.91% | 53,557 | Industrial Services |
| **SHAZ** | n/a | 3,447,407 | 0.90 | no | -5.58% | 30,972 | Technology Services |
| **UUUU** | n/a | 12,408,868 | 3.90 | no | +6.96% | 484,021 | Non-Energy Minerals |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | — | the near-miss band — the ones a 4% gate hides |
| `<2%` | — | noise |

## Focus names that did not qualify

- **ERAS** — n/a · n/a shares · n/a–n/a · 4 stylists, 5 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme, U_stockbee_dep) · setup: good setup that never moved.
- **UUUU** — n/a · n/a shares · n/a–n/a · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that never moved.
- **NUAI** — n/a · n/a shares · n/a–n/a · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish) · setup: good setup that never moved.
- **ALM** — n/a · n/a shares · n/a–n/a · 3 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish) · setup: good setup that never moved.
- **SHAZ** — n/a · n/a shares · n/a–n/a · 3 stylists, 4 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, V_peoplewish_shoryuken) · setup: good setup that never moved.
- **CRWV** — n/a · n/a shares · n/a–n/a · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, U_stockbee_dep) · setup: decent setup that never moved.
- **ABVX** — n/a · n/a shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, U_stockbee_dep) · setup: decent setup that never moved.
- **BRUN** — n/a · n/a shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, U_stockbee_dep, V_peoplewish_shoryuken) · setup: decent setup that never moved.
- **MDXG** — n/a · n/a shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, D_qullamaggie_ep_smallmid, U_stockbee_dep) · setup: decent setup that never moved.
- **ALOY** — n/a · n/a shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, D_qullamaggie_ep_smallmid) · setup: decent setup that never moved.
- **BHF** — n/a · n/a shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.
- **HYMC** — n/a · n/a shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **ERAS** (4 stylists, 5 origins) and **UUUU** (3 stylists, 6 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-23 and was NOT used as the denominator**
- **ABVX, ALM, ALOY, BHF, BRUN, CRWV, ERAS, HYMC, MDXG, NUAI, SHAZ, UUUU - the executed pre-market tape could not be read.** api.nasdaq.com/api/quote/<SYM>/extended-trading answers HTTP 403 (Akamai 'Access Denied') from this egress for every symbol, so every Focus row is published as NO_PRINT: that is an UNAVAILABLE SOURCE, not an inactive pre-market. The live quote and the TradingView pre-market volume are real; the executed gap, the executed size and the pre-market volume are absent.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-28` | ok | resolved the expected prior session **2026-12-24** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | failed:HTTP 403 Access Denied (the extended-trading path is blocked from this egress) | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | failed:HTTP 403 Forbidden (not reachable from this egress) | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| Nasdaq /historical (per symbol, session-exact) | api.nasdaq.com/api/quote/<SYM>/historical?assetclass=stocks (urllib, plain Mozilla/5.0 UA) | ok | session-exact confirmation of the 2026-12-24 reference close for all 12 Focus names |
| Bridge market-recap (Yahoo Finance keyless) | mcp_bridge.py market-recap get_quotes (batched, 7 symbols, 1 unit) | ok | independent confirmation of the prior regular-session close; serves the 2026-12-24 close, never a pre-market print |
| web_search / wire and pre-market coverage | Reuters, Stocktwits via Yahoo Finance, Seeking Alpha, Jin10 via Binance Square, Benzinga | ok | the confirmed catalysts and the group-move note |

- **The pre-market volume RATIO on every Focus row is the TRADINGVIEW pre-market volume over the name own 30-day average**, because the Nasdaq tape volume is absent (HTTP 403). The scanner UNDERCOUNTS the consolidated tape (measured 2026-12-02: GTLB read 285,932 on the scanner against 819,315 on the tape), so read every ratio on this board as a FLOOR.
- **Denominator:** every gap uses the **2026-12-24 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was n/a at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:40:19 ET (12 names); wave 2 at 08:49:26 ET (0 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — on a healthy run the published gap is the tape's last executed print in every row and the live quote is a separate column; on THIS run the tape answered for NO name, so no Focus row carries an executed gap, an executed size or a consolidated pre-market volume.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- **The driver class on the ladder is wrong for the biggest names, and this run says so.** The engine classified CRML, UAMY, USAR, UUUU, NB and ALM as IDIOSYNCRATIC because the materials ETFs were flat (XLB -0.30%), but the whole critical-minerals and rare-earth complex gapped on ONE policy story: Trump did not veto the Export Controls Modernization Act on Sunday night, so it takes effect in 10 days, and Beijing was weighing rare-earth export limits in response. A group moving on one story is a SECTOR/policy beta, not six independent setups.
- **The market backdrop is a second, opposite driver.** Reuters (Dec 28): US index futures slipped as tighter chip restrictions against China revived AI-trade worries and Washington's strikes on Cuba added geopolitical uncertainty — SPY -0.60% and QQQ -0.91% pre-market, SMH -1.94%. The lower half of the ladder (SMCI -5.8%, BTDR -5.8%, LAES -6.8%, XNDU -6.2%) is that backdrop plus any name-specific news; SMCI also carries its own dilution catalyst.
- **The denominator is confirmed three ways.** Every reference close is the 2026-12-24 settled close taken from the prior sweep's own focus.csv (close column chosen BY DATE; screen_close_resolved rejected as the T+1 data date) and confirmed independently by the TradingView scanner, the Nasdaq session-exact per-symbol history and the bridge's market-recap quotes (UUUU 6.75, CRML 2.94, UAMY 2.74, USAR 6.095 — all agreeing).
- **Two published defects were worked around at run time.** (1) The resolver sends a Chrome-like User-Agent to api.nasdaq.com, which this egress SILENTLY blocks (measured this run: plain Mozilla/5.0 -> HTTP 200 in 3.0 s; Chrome-like UA -> timeout to the 30 s deadline), so the run used a local copy with the plain UA and the session calendar was resolved from the market's own SPY history. (2) The renderer hard-coded 'ok' for the tape and Cboe in its source table; the local copy derives those statuses from the pull data instead of asserting them.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

