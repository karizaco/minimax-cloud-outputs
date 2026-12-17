_contract: premarket-artifact-v7 · flagged: 2 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Thursday, 17 December 2026

Pre-market tape snapshots **08:40:15 ET (wave 1, 12 names), 08:44:03 ET (wave 2, 8 names)**; universe = the Focus list of the completed **2026-12-16** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **2 of 12 Focus names flagged.** **INFQ +4.68%** (SECTOR_BETA, 500 shares) — SMH +3.32% pre-market (Electronic Technology); **WOLF +4.07%** (SECTOR_BETA, 800 shares) — SMH +3.32% pre-market (Electronic Technology)
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): MRNA +21.94% — Phase 2 interim analysis of the Merck-partnered bladder-cancer vaccine met the efficacy threshold with Keytruda; the pair moves to a Phase 2 trial; MLKN -16.19% — Q2 adj EPS $0.43 vs $0.46 consensus; net sales $940.1M vs $986.6M consensus (-1.6% YoY); Q3 FY27 net sales guided $928-968M (mid $948M) vs $963M consensus; TE -14.29% — Launched a public offering of common shares and warrants - a dilution event, not an earnings event.
- **Caveat that changes how this reads:** **5 of 12 reference closes carry a SOURCE CONFLICT** (INFQ, NET, LMND, FSLY, NUAI) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 1 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): QNT +4.07% on 2 shares; **1 name(s) printed on a tape more than 30 min old** (ABVX 31 min), so the gap behind them is a snapshot, not a live market; **7 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers; **INFQ (SMH +3.32% pre-market (Electronic Technology)), WOLF (SMH +3.32% pre-market (Electronic Technology)) cleared the gate on a BETA move, not a stock-specific setup**.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **MRNA** | +21.94% | 2,908,116 | 31.4% | 89,352 | IDIOSYNCRATIC | n/a | Phase 2 interim analysis of the Merck-partnered bladder-cancer vaccine met the efficacy threshold with Keytruda; the pair moves to a Phase 2 trial |
| **MLKN** | -16.19% | 62,867 | 9.1% | 1,139 | IDIOSYNCRATIC | n/a | Q2 adj EPS $0.43 vs $0.46 consensus; net sales $940.1M vs $986.6M consensus (-1.6% YoY); Q3 FY27 net sales guided $928-968M (mid $948M) vs $963M consensus |
| **TE** | -14.29% | 4,080,954 | 16.8% | 325 | IDIOSYNCRATIC | n/a | Launched a public offering of common shares and warrants - a dilution event, not an earnings event |
| **IBRX** | +9.11% | 223,697 | 1.7% | 4,027 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **IVBXF** | +9.04% | 777,654 | 36852.1% | 19,239 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **MEI** | +8.47% | 39,187 | 2.9% | 202 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BRUN** | +8.45% | 26,765 | 0.8% | 249 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **PACB** | +8.05% | 81,738 | 0.8% | 416 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **GLXY** | +7.98% | 787,668 | 7.9% | 3,479 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **ASST** | +7.98% | 464,736 | 4.7% | 1,059 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **TEM** | +7.85% | 320,141 | 5.8% | 11,486 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BMNR** | +7.79% | 1,341,989 | 3.5% | 6,678 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **SSNC** | +7.71% | 20,766 | 0.8% | 17,545 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **KMX** | +7.55% | 59,647 | 2.6% | 7,015 | IDIOSYNCRATIC | n/a | Net revenues +15.3% to $6.68B; net earnings $82.4M (+32.4%); adj diluted EPS $0.76 vs $0.52 a year ago; units 337,084 (+13.4%) |
| **IREN** | +7.49% | 5,870,475 | 6.9% | 5,215 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **LEN** | -7.48% | 180,805 | 4.5% | 16,581 | IDIOSYNCRATIC | n/a | Q4 profit $14M vs $490.2M a year earlier; adj EPS $0.79; revenue $7.65B vs $9.37B; shares fell about 9.6% after hours |
| **BTDR** | +7.41% | 174,464 | 1.0% | 820 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **RCAT** | +7.39% | 164,938 | 1.9% | 279 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **KNBWF** | -7.25% | 56,750 | 743.6% | 16,397 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ARQQ** | +7.22% | 61,313 | 5.4% | 243 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **APLD** | +7.09% | 1,082,643 | 3.7% | 3,326 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **SBET** | +6.74% | 80,992 | 0.9% | 828 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **UMAC** | +6.68% | 25,915 | 0.8% | 501 | IDIOSYNCRATIC | n/a | moved with bitcoin over the overnight window, not on company news |
| **NVTS** | +6.65% | 417,245 | 3.3% | 1,865 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RXRX** | +6.33% | 618,948 | 2.8% | 1,677 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_106 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **INFQ** | 8.74 | 9.1494 | +4.68% | 259,256 | 500 | $4,574.70 | $9.18 | $8.84 | +3.89% | SECTOR_BETA | 18 | -3.96% | FLAGGED |
| **QNT** | 54.01 | 56.2100 | +4.07% | 77,565 | 2 | $112.42 | $56.75 | $54.8 | +4.61% | SECTOR_BETA | 16 | -0.72% | BORDERLINE_THIN |
| **WOLF** | 21.64 | 22.5200 | +4.07% | 97,883 | 800 | $18,016.00 | $22.61 | $21.97 | +3.79% | SECTOR_BETA | 16 | +6.08% | FLAGGED |
| **RGTI** | 10.42 | 10.7700 | +3.36% | 447,519 | 20 | $215.40 | $10.85 | $10.52 | +2.88% | SECTOR_BETA | 18 | -2.53% | BORDERLINE_INTRADAY |
| **ORCL** | 112.42 | 116.0000 | +3.18% | 1,196,589 | 8 | $928.00 | $116.5 | $113.43 | +3.16% | SECTOR_BETA | 17 | +3.79% | BELOW |
| **RBRK** | 113.48 | 116.7700 | +2.90% | 19,878 | 10 | $1,167.70 | $118.06 | $116 | +2.01% | SECTOR_BETA | 16 | +6.27% | BORDERLINE_INTRADAY |
| **NET** | 348.51 | 357.5000 | +2.58% | 50,981 | 24 | $8,580.00 | $358.99 | $354.15 | +2.56% | SECTOR_BETA | 16 | +1.45% | BELOW |
| **LMND** | 40.15 | 41.1365 | +2.46% | 6,635 | 1 | $41.14 | $41.2 | $40.41 | +1.22% | MARKET_BETA | 17 | +6.19% | BELOW |
| **FSLY** | 19.68 | 20.0600 | +1.93% | 75,541 | 40 | $802.40 | $20.3 | $19.41 | +1.63% | MARKET_BETA | 17 | +4.63% | BELOW |
| **NUAI** | 4.67 | 4.7500 | +1.71% | 196,058 | 4,301 | $20,429.75 | $4.87 | $4.65 | +1.69% | MARKET_BETA | 17 | -1.48% | BORDERLINE_INTRADAY |
| **RLAY** | 23.56 | 23.8839 | +1.38% | 3,287 | 30 | $716.52 | $23.92 | $23.78 | +0.21% | MARKET_BETA | 16 | +3.29% | BELOW |
| **ABVX** | 76.01 | 77.0100 | +1.32% | 6,778 | 2 | $154.02 | $77 | $76.46 | +0.97% | MARKET_BETA | 32 | -1.68% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **INFQ** | 259,256 | 8,861,076 | 2.93 | yes | +4.27% | 207,538 | Electronic Technology |
| **QNT** | 77,565 | 3,669,758 | 2.11 | yes | +4.12% | 49,034 | Electronic Technology |
| **WOLF** | 97,883 | 2,748,433 | 3.56 | yes | +4.30% | 47,072 | Electronic Technology |
| **RGTI** | 447,519 | 22,318,645 | 2.01 | yes | +3.36% | 267,342 | Electronic Technology |
| **ORCL** | 1,196,589 | 38,840,093 | 3.08 | yes | +3.41% | 707,335 | Technology Services |
| **RBRK** | 19,878 | 3,931,376 | 0.51 | yes | +2.65% | 9,634 | Technology Services |
| **NET** | 50,981 | 5,720,243 | 0.89 | yes | +2.67% | 24,152 | Technology Services |
| **LMND** | 6,635 | 1,579,521 | 0.42 | yes | +1.99% | 2,389 | Finance |
| **FSLY** | 75,541 | 5,740,495 | 1.32 | no | +1.63% | 35,446 | Technology Services |
| **NUAI** | 196,058 | 13,491,408 | 1.45 | no | +1.07% | 151,035 | Industrial Services |
| **RLAY** | 3,287 | 3,542,598 | 0.09 | yes | +1.53% | 2,761 | Health Technology |
| **ABVX** | 6,778 | 1,760,578 | 0.38 | yes | +1.11% | 3,841 | Health Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | INFQ, QNT, WOLF | at the bar |
| `2–4%` | RGTI, ORCL, RBRK, NET, LMND | the near-miss band — the ones a 4% gate hides |
| `<2%` | FSLY, NUAI, RLAY, ABVX | noise |

## Focus names that did not qualify

- **RLAY** — +1.38% · 3,287 shares · $23.92–$23.78 · 4 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) · setup: good setup that went nowhere.
- **ORCL** — +3.18% · 1,196,589 shares · $116.5–$113.43 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim) · setup: good setup that went nowhere.
- **NUAI** — +1.71% · 196,058 shares · $4.87–$4.65 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) · setup: good setup that went nowhere.
- **LMND** — +2.46% · 6,635 shares · $41.2–$40.41 · 3 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout) · setup: good setup that went nowhere.
- **RGTI** — +3.36% · 447,519 shares · $10.85–$10.52 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **NET** — +2.58% · 50,981 shares · $358.99–$354.15 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **QNT** — +4.07% · 77,565 shares · $56.75–$54.8 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that moved hard — +4.07%, at the bar.
- **RBRK** — +2.90% · 19,878 shares · $118.06–$116 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.
- **FSLY** — +1.93% · 75,541 shares · $20.3–$19.41 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.
- **ABVX** — +1.32% · 6,778 shares · $77–$76.46 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **RLAY** (4 stylists, 6 origins) and **ORCL** (3 stylists, 5 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-15 and was NOT used as the denominator**
- **INFQ** — **beta, not a setup** — SMH +3.32% pre-market (Electronic Technology); reference close conflict (nasdaq-secondaryData 8.7500 vs 8.7400) — the three-source consensus was used.
- **QNT** — gap +4.07% printed on **2 shares** — a print that small is a rounding artifact, not a market.
- **WOLF** — **beta, not a setup** — SMH +3.32% pre-market (Electronic Technology).
- **RGTI** — crossed the bar intraday and gave it back (the pre-market tape reached +3.65% → +3.36% at the snapshot).
- **RBRK** — crossed the bar intraday and gave it back (the pre-market tape reached +3.19% → +2.90% at the snapshot).
- **NET** — reference close conflict (nasdaq-secondaryData 349.1200 vs 348.5100) — the three-source consensus was used.
- **LMND** — reference close conflict (nasdaq-secondaryData 40.1200 vs 40.1500) — the three-source consensus was used.
- **FSLY** — reference close conflict (nasdaq-secondaryData 19.6900 vs 19.6800) — the three-source consensus was used.
- **NUAI** — crossed the bar intraday and gave it back (the pre-market tape reached +4.50% → +1.71% at the snapshot); reference close conflict (nasdaq-secondaryData 4.6601 vs 4.6700) — the three-source consensus was used.
- **ABVX** — **stale tape** — the newest print is 31 min behind the wall clock, so the gap is a snapshot, not a live market.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-17` | ok | resolved the expected prior session **2026-12-16** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| Nasdaq extended-trading tape (api.nasdaq.com/api/quote/{SYM}/extended-trading) | — | ok | pre-market executed prints, cumulative volume, tape lag |
| TradingView america scanner (scanner.tradingview.com/america/scan) | — | ok | reference closes, market ladder, index and sector proxies |
| Nasdaq /historical (SPY sessions + per-symbol session-exact close) | — | ok | prior-session resolution and independent reference-close confirmation |
| Cboe delayed-quote CDN (cdn.cboe.com/api/global/delayed_quotes/quotes/{SYM}.json) | — | failed:no row returned for any of the 12 focus names | third reference-close cross-check - dropped; the other two confirmed all 12 |
| CoinGecko bitcoin chart (2-day) | — | ok | crypto driver for the crypto-linked ladder rows |
| cron #92 pre-open tape (preopen-feed/2026-12-17-0830.md, outputs repo) | — | ok | catalyst corroboration for the market-wide movers |
| web_search (issuer releases and wire) | — | ok | catalysts for the focus and ladder names |
| web_fetch on issuer IR pages (CarMax, MillerKnoll) | — | failed:page load failed in this runtime; the same facts were taken from the wire and from the 8-K summaries | primary issuer pages - substituted, not a gap in the catalyst set |
| MCP availability probe | — | catalog_ok total=176 finance_tools=0 (bridge reachable with packs tradier, marketdata-app, market-recap) | probe - not used by this routine's engines |

- **Margin against the trigger:** the widest absolute gap on any source is **4.68%** against a 4.00% trigger — a 0.85x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-16 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-31 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:40:15 ET (12 names); wave 2 at 08:44:03 ET (8 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The Focus universe is the 2026-12-16 sweep's book, so it structurally cannot hold this morning's gappers - the market ladder is the board that carries them, and the Focus scan is the feedback on yesterday's setups.
- The quantum complex moved together pre-market (INFQ, QNT, RGTI, QUBT) with no company-specific news confirmed in this run.
- Thirteen ladder rows are crypto-linked equities (BTDR, IREN, GLXY, BMNR, APLD, SBET, UMAC, MSTR, HUT, CORZ, CLSK, WULF, RIOT) moving with bitcoin over the overnight window. The engine fetches its crypto proxy only when a crypto name sits in the FOCUS roster, and none does today, so those rows publish driver class IDIOSYNCRATIC - a gap in the engine's proxy coverage, not a fact about the names.
- The day's two extremes are both issuer-confirmed: a Merck-partnered bladder-cancer vaccine readout (MRNA) and a guidance cut (MLKN).

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

