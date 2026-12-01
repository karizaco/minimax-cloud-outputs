_contract: premarket-artifact-v6 · flagged: 1 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v2 · renderer: premarket-render-v1_

# Pre-Market Gapper — Tuesday, 1 December 2026

Pre-market tape snapshots **08:35:46 ET (wave 1, 12 names), 08:36:48 ET (wave 2, 5 names)**; universe = the Focus list of the completed **2026-11-30** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **1 of 12 Focus names flagged.** **IREN +4.46%** (CRYPTO_BETA, 75 shares) — bitcoin +4.36% overnight (from 11-30 16:00 ET)
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): CBRS +19.02% — multiyear strategic collaboration with NVIDIA: NVIDIA GB300 NVL72 racks for prompt processing paired with Cerebras CS-3 systems for token generation, coordinated by NVIDIA Dynamo; first deployment inside Cerebras Cloud, customer data-centre deployments already underway; RBRK -17.03% — Q3 FY2027 beat and raise - revenue $461.5M (+32% y/y), adj EPS $0.27 vs $0.08 consensus, subscription ARR $1.78B (+32%) - but the Q4 revenue guide of $456-458M implies a sequential decline on lower hardware and material-rights revenue, and the shares sold off hard after the print; CYPH +14.36%.
- **Caveat that changes how this reads:** **6 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers; **IREN (bitcoin +4.36% overnight (from 11-30 16:00 ET)) cleared the gate on a BETA move, not a stock-specific setup**.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | Mkt cap ($M) | Driver | Catalyst |
|---|---|---|---|---|---|
| **CBRS** | +19.02% | 1,873,639 | 22,828 | IDIOSYNCRATIC | multiyear strategic collaboration with NVIDIA: NVIDIA GB300 NVL72 racks for prompt processing paired with Cerebras CS-3 systems for token generation, coordinated by NVIDIA Dynamo; first deployment inside Cerebras Cloud, customer data-centre deployments already underway |
| **RBRK** | -17.03% | 646,121 | 24,199 | IDIOSYNCRATIC | Q3 FY2027 beat and raise - revenue $461.5M (+32% y/y), adj EPS $0.27 vs $0.08 consensus, subscription ARR $1.78B (+32%) - but the Q4 revenue guide of $456-458M implies a sequential decline on lower hardware and material-rights revenue, and the shares sold off hard after the print |
| **CYPH** | +14.36% | 846,745 | 259 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **INFQ** | +13.42% | 1,498,536 | 1,647 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **AEHL** | -11.46% | 55,288 | 247 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **BRAI** | +11.19% | 500,780 | 276 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **BRUN** | +9.72% | 26,821 | 360 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **AEHR** | +9.60% | 128,147 | 1,520 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **ABTC** | +9.18% | 35,373 | 293 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **HUT** | +9.14% | 248,367 | 6,764 | CRYPTO_BETA | no catalyst confirmed in this run |
| **ASST** | +9.01% | 339,841 | 1,894 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **BE** | +8.07% | 1,281,996 | 56,890 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **MSTR** | +7.96% | 764,025 | 33,598 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **PURR** | +7.88% | 237,614 | 2,144 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **FWDI** | +7.78% | 81,815 | 275 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **GLXY** | +7.65% | 126,288 | 4,586 | CRYPTO_BETA | no catalyst confirmed in this run |
| **COIN** | +7.50% | 189,253 | 27,512 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **SBET** | +7.13% | 138,549 | 1,006 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **HOOD** | +6.90% | 623,413 | 62,413 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **SECZ** | +6.86% | 42,422 | 1,097 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **BMNR** | +6.76% | 856,982 | 8,432 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **KEEL** | +6.59% | 531,346 | 939 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **CRCL** | +6.58% | 285,541 | 12,404 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **EROC** | +6.57% | 63,808 | 1,235 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **FCEL** | +6.34% | 131,785 | 668 | IDIOSYNCRATIC | no catalyst confirmed in this run |

_68 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **IREN** | 14.89 | 15.5547 | +4.46% | 4,898,557 | 75 | $1,166.60 | $15.94 | $14.83 | +4.03% | CRYPTO_BETA | 16 | +9.40% | FLAGGED |
| **UUUU** | 5.91 | 6.1598 | +4.23% | 263,163 | 1 | $6.16 | $6.24 | $5.92 | +4.04% | IDIOSYNCRATIC | 16 | +3.50% | BORDERLINE_THIN |
| **RIG** | 5.08 | 5.2700 | +3.74% | 267,394 | 8,000 | $42,160.00 | $5.29 | $5.12 | +3.94% | IDIOSYNCRATIC | 18 | -1.93% | BORDERLINE_INTRADAY |
| **NVDA** | 152.55 | 157.4000 | +3.18% | 17,180,438 | 100 | $15,740.00 | $160.75 | $151.4185 | +3.39% | SECTOR_BETA | 15 | +1.37% | BORDERLINE_INTRADAY |
| **ANT** | 106.45 | 103.8380 | -2.45% | 5,915,792 | 2 | $207.68 | $106.45 | $101.97 | -2.72% | IDIOSYNCRATIC | 16 | +15.86% | BORDERLINE_INTRADAY |
| **CRWV** | 47.96 | 48.8900 | +1.94% | 1,646,436 | 25 | $1,222.25 | $50 | $47.13 | +1.75% | SECTOR_BETA | 16 | +8.63% | BORDERLINE_INTRADAY |
| **INTC** | 59.20 | 60.3476 | +1.94% | 2,534,251 | 10 | $603.48 | $61.07 | $58.6 | +1.74% | SECTOR_BETA | 16 | +3.14% | BELOW |
| **HLF** | 17.68 | 17.4000 | -1.58% | 13,615 | 1 | $17.40 | $17.61 | $17.2745 | +0.00% | IDIOSYNCRATIC | 21 | -0.51% | BELOW |
| **SNDK** | 89.83 | 90.6887 | +0.96% | 5,712,375 | 6 | $544.13 | $92.48 | $87.81 | +0.39% | NO_MOVE | 17 | +5.24% | BELOW |
| **FUTU** | 91.32 | 92.1100 | +0.86% | 13,893 | 100 | $9,211.00 | $92.5 | $91.21 | +1.07% | NO_MOVE | 18 | -0.75% | BELOW |
| **SPCX** | 137.92 | 138.9861 | +0.77% | 2,891,283 | 35 | $4,864.51 | $140.5 | $136.6 | +0.58% | NO_MOVE | 16 | +3.24% | BELOW |
| **VERA** | 34.92 | 34.9300 | +0.03% | 2,570 | 2 | $69.86 | $35 | $34.92 | +0.00% | NO_MOVE | 22 | +1.93% | BORDERLINE_INTRADAY |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **IREN** | 4,898,557 | 77,354,674 | 6.33 | no | +4.43% | 3,806,295 | Technology Services |
| **UUUU** | 263,163 | 9,512,287 | 2.77 | yes | +4.06% | 219,007 | Non-Energy Minerals |
| **RIG** | 267,394 | 53,417,578 | 0.50 | yes | +3.74% | 231,024 | Industrial Services |
| **NVDA** | 17,180,438 | 274,155,652 | 6.27 | no | +3.32% | 11,515,013 | Electronic Technology |
| **ANT** | 5,915,792 | n/a | n/a | no | -2.32% | 3,533,417 | Technology Services |
| **CRWV** | 1,646,436 | 71,534,676 | 2.30 | no | +1.83% | 1,185,738 | Technology Services |
| **INTC** | 2,534,251 | 139,068,431 | 1.82 | no | +1.93% | 1,443,994 | Electronic Technology |
| **HLF** | 13,615 | 1,617,835 | 0.84 | no | -1.58% | 13,265 | Consumer Non-Durables |
| **SNDK** | 5,712,375 | 102,187,071 | 5.59 | no | +0.87% | 4,198,353 | Electronic Technology |
| **FUTU** | 13,893 | 1,289,272 | 1.08 | no | +0.87% | 8,691 | Finance |
| **SPCX** | 2,891,283 | 109,488,315 | 2.64 | no | +0.70% | 1,791,774 | Communications |
| **VERA** | 2,570 | 1,524,575 | 0.17 | no | +0.09% | 1,278 | Health Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | IREN, UUUU | at the bar |
| `2–4%` | RIG, NVDA, ANT | the near-miss band — the ones a 4% gate hides |
| `<2%` | CRWV, INTC, HLF, SNDK, FUTU, SPCX, VERA | noise |

## Focus names that did not qualify

- **VERA** — +0.03% · 2,570 shares · $35–$34.92 · 3 stylists, 3 origins (A_stockbee_4pct, D_qullamaggie_ep_smallmid, H_hernandez_theme) · setup: good setup that went nowhere.
- **UUUU** — +4.23% · 263,163 shares · $6.24–$5.92 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **SNDK** — +0.96% · 5,712,375 shares · $92.48–$87.81 · 2 stylists, 4 origins (A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **RIG** — +3.74% · 267,394 shares · $5.29–$5.12 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **NVDA** — +3.18% · 17,180,438 shares · $160.75–$151.4185 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **CRWV** — +1.94% · 1,646,436 shares · $50–$47.13 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **INTC** — +1.94% · 2,534,251 shares · $61.07–$58.6 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **SPCX** — +0.77% · 2,891,283 shares · $140.5–$136.6 · 2 stylists, 3 origins (B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **ANT** — -2.45% · 5,915,792 shares · $106.45–$101.97 · 2 stylists, 2 origins (B_stockbee_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **HLF** — -1.58% · 13,615 shares · $17.61–$17.2745 · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that went nowhere.
- **FUTU** — +0.86% · 13,893 shares · $92.5–$91.21 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **VERA** (3 stylists, 3 origins) and **UUUU** (2 stylists, 4 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-11-27 and was NOT used as the denominator**
- **IREN** — **beta, not a setup** — bitcoin +4.36% overnight (from 11-30 16:00 ET).
- **UUUU** — gap +4.23% printed on **1 shares** — a print that small is a rounding artifact, not a market.
- **RIG** — crossed the bar intraday and gave it back (the pre-market tape reached +3.74% → +3.74% at the snapshot); reference close conflict (nasdaq-secondaryData 5.1100 vs 5.0800) — the three-source consensus was used.
- **NVDA** — crossed the bar intraday and gave it back (the pre-market tape reached +3.22% → +3.18% at the snapshot).
- **ANT** — crossed the bar intraday and gave it back (the pre-market tape reached -2.62% → -2.45% at the snapshot).
- **CRWV** — crossed the bar intraday and gave it back (the pre-market tape reached +2.17% → +1.94% at the snapshot).
- **VERA** — crossed the bar intraday and gave it back (the pre-market tape reached -8.36% → +0.03% at the snapshot).

## Method, source health & caveats

| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-01` | ok | resolved the expected prior session **2026-11-30** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| preopen-feed/2026-12-01-0830.md + .jsonl (cron #92, coverage contract preopen-coverage-v2) | — | ok | the catalysts for the market's gap leaders |
| web_search (issuer press releases, SEC EDGAR 8-K, wire) | — | ok | confirming the CBRS and RBRK catalysts |
| Nasdaq extended-trading tape (api.nasdaq.com) | — | ok | the executed pre-market prints |
| TradingView america scanner | — | ok | the market ladder, the proxies and the cross-check closes |
| MCP catalog probe (probe_mcp.py) | — | catalog_ok total=138 finance_tools=0, bridge packs tradier/marketdata-app/market-recap | confirming no finance MCP is registered on this runtime |

- **Margin against the trigger:** the widest absolute gap on any source is **4.46%** against a 4.00% trigger — a 0.90x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-11-30 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-21 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:46 ET (12 names); wave 2 at 08:36:48 ET (5 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY +0.38%), the sector proxy and bitcoin (+4.36% overnight from 11-30 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap stays the Nasdaq tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The tape's dominant story is an AI and semiconductor bid into Nvidia CEO Jensen Huang's closed-door House testimony at 9:00 ET today (the public Senate Banking hearing is on 12/03). The overnight Philadelphia Semiconductor index gained 2.74% with memory names SK Hynix and Micron leading, and the semiconductor proxy is higher pre-market; the Focus book's AI-linked names (NVDA, INTC, SNDK) are riding that bid.
- The second story is crypto beta: bitcoin rose overnight from the 11-30 16:00 ET mark and the crypto complex (HUT, MSTR, PURR, CYPH) gapped together. That is IREN's driver class, and IREN has no company-specific catalyst confirmed in this run.
- Outside the Focus book, the market's largest gaps are two confirmed catalysts - Cerebras (CBRS) on the NVIDIA collaboration announced pre-market today, and Rubrik (RBRK) down on the Q4 revenue guide after a beat-and-raise print. The Focus list structurally cannot contain either name.
- The tape's newest print is running behind the wall clock, so the gaps below are a snapshot of the pre-market session rather than a live quote; the re-pull wave found 4 of 5 decision-relevant tapes moving.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

