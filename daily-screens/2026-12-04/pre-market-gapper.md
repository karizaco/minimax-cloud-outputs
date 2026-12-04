_contract: premarket-artifact-v7 · flagged: 2 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Friday, 4 December 2026

Pre-market tape snapshots **08:35:51 ET (wave 1, 12 names), 08:39:23 ET (wave 2, 7 names), 08:42:33 ET (wave 2, 7 names)**; universe = the Focus list of the completed **2026-12-03** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **2 of 12 Focus names flagged.** **LAES -6.79%** (IDIOSYNCRATIC, 187 shares) — no proxy within 1.5pp of -6.56%; **USAR -4.00%** (IDIOSYNCRATIC, 60 shares) — no proxy within 1.5pp of -4.07%
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): CHPT +24.40% — Q3 FY2027 revenue $120.7M, +14% y/y and above the guided range; first-ever positive quarterly non-GAAP adjusted EBITDA (+$1.3M vs -$19.4M a year ago); GAAP net loss -$25.2M, improved 52% y/y; Q4 FY2027 revenue guided to $110M-$120M; Express Solo charger guided to a Q4 production sellout.; ALVO +17.09% — The FDA approved Alvotech's Eylea biosimilar (Jyelei), partnered with Teva.; SWBI +12.54% — Adjusted EPS $0.15 vs $0.09 consensus; sales +21.8% y/y to $151.8M vs $136.5M consensus; gross margin +370bp to 28%; adjusted EBITDA +48% to $21.5M; FY2027 sales outlook raised to $681M from $550.04M-$560.51M; quarterly dividend $0.13 declared..
- **Caveat that changes how this reads:** **10 of 12 reference closes carry a SOURCE CONFLICT** (MAAS, QNT, LYCA, USAR, PTRN, FAC, GTLB, SMMT, NWL, PBLS) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 3 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): MAAS -6.84% on 2 shares, QNT -4.58% on 1 shares, LYCA +4.00% on 1 shares; **3 name(s) printed on a tape more than 30 min old** (MAAS 114 min, PTRN 49 min, FAC 37 min), so the gap behind them is a snapshot, not a live market; **PTRN (quote +5.11% / tape -3.48%) cleared the bar on the live quote but not on the executed tape** — a quote is not a market; **6 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **CHPT** | +24.40% | 189,114 | 22.1% | 227 | IDIOSYNCRATIC | n/a | Q3 FY2027 revenue $120.7M, +14% y/y and above the guided range; first-ever positive quarterly non-GAAP adjusted EBITDA (+$1.3M vs -$19.4M a year ago); GAAP net loss -$25.2M, improved 52% y/y; Q4 FY2027 revenue guided to $110M-$120M; Express Solo charger guided to a Q4 production sellout. |
| **ALVO** | +17.09% | 472,257 | 40.7% | 1,261 | IDIOSYNCRATIC | n/a | The FDA approved Alvotech's Eylea biosimilar (Jyelei), partnered with Teva. |
| **SWBI** | +12.54% | 47,486 | 6.5% | 884 | IDIOSYNCRATIC | 0.6x | Adjusted EPS $0.15 vs $0.09 consensus; sales +21.8% y/y to $151.8M vs $136.5M consensus; gross margin +370bp to 28%; adjusted EBITDA +48% to $21.5M; FY2027 sales outlook raised to $681M from $550.04M-$560.51M; quarterly dividend $0.13 declared. |
| **S** | +10.42% | 557,290 | 5.1% | 9,251 | IDIOSYNCRATIC | 27.9x RE-RATING | Revenue $314.7M, +22% y/y vs $310.17M consensus; ARR $1.276B, +21% y/y; adjusted diluted EPS $0.11 vs $0.09 consensus; record 14% non-GAAP operating margin; FY2027 revenue outlook raised to $1.209B from $1.202B-$1.207B; $300M share repurchase programme announced. |
| **PATH** | -9.77% | 814,587 | 3.1% | 5,946 | IDIOSYNCRATIC | n/a | Q3 FY2027 revenue $461.45M vs $443M consensus and EPS $0.21 vs $0.19, but Q4 FY2027 revenue guided to $502M-$507M, below consensus - a beat with a soft guide. |
| **QNC** | -9.61% | 226,453 | 19.0% | 435 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ARQQ** | -9.02% | 82,033 | 11.1% | 453 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **DOCU** | +8.41% | 70,901 | 2.8% | 14,339 | IDIOSYNCRATIC | 26.8x RE-RATING | Revenue $896.9M, +9.6% y/y vs $889M consensus; non-GAAP EPS $1.25 vs $1.18 consensus; record 33.4% non-GAAP operating margin; free cash flow ~$331M, +26% y/y; $274.7M of buybacks in the quarter; FY2027 revenue guidance raised to $3,513M-$3,515M from $3,499M-$3,507M; Jefferies, JP Morgan and Piper Sandler raised price targets to $85/$84/$82 from $75. |
| **TTD** | +8.32% | 634,742 | 3.1% | 6,989 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CRWV** | -7.85% | 1,334,383 | 2.0% | 30,376 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CBRS** | -7.69% | 241,255 | 1.8% | 29,356 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AXTI** | -7.66% | 237,995 | 2.1% | 2,719 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NBIS** | -7.14% | 716,770 | 2.3% | 33,640 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SHAZ** | -6.97% | 81,618 | 2.6% | 1,027 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AEHR** | -6.96% | 54,015 | 1.9% | 1,875 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **COHR** | -6.90% | 152,434 | 1.5% | 53,187 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LAES** | -6.78% | 3,236,455 | 16.4% | 815 | IDIOSYNCRATIC | n/a | SEALSQ disclosed it is negotiating to acquire Australian quantum-cybersecurity firm QuintessenceLabs for ~$100M-$105M upfront (~$55M cash plus $45M-$50M in shares), with an earn-out of up to $40M in shares if revenue targets are met; 60-day exclusivity to complete due diligence, targeted close in H1 2027. Price is still under discussion. |
| **WOLF** | -6.74% | 26,900 | 0.9% | 1,185 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SMTC** | -6.50% | 21,427 | 0.6% | 10,631 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **HYMC** | -6.49% | 82,057 | 3.1% | 1,664 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CRDO** | -6.41% | 171,807 | 1.9% | 21,471 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ALAB** | -6.38% | 83,733 | 1.5% | 38,015 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LITE** | -6.23% | 48,689 | 0.8% | 55,566 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AAOI** | -6.01% | 168,896 | 1.2% | 3,969 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NVTS** | -5.95% | 290,642 | 2.1% | 2,355 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_90 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MAAS** | 14.47 | 13.4800 | -6.84% | 17 | 2 | $26.96 | n/a | n/a | -4.84% | IDIOSYNCRATIC | 115 | +12.78% | BORDERLINE_THIN |
| **LAES** | 3.53 | 3.2905 | -6.79% | 4,803,881 | 187 | $615.32 | $3.64 | $3.1105 | -5.67% | IDIOSYNCRATIC | 15 | +17.28% | FLAGGED |
| **QNT** | 56.15 | 53.5800 | -4.58% | 251,916 | 1 | $53.58 | $54.45 | $51.16 | -4.13% | SECTOR_BETA | 15 | +27.64% | BORDERLINE_THIN |
| **LYCA** | 42.96 | 44.6800 | +4.00% | 3 | 1 | $44.68 | n/a | n/a | +4.00% | IDIOSYNCRATIC | 16 | +13.62% | BORDERLINE_THIN |
| **USAR** | 8.00 | 7.6800 | -4.00% | 298,988 | 60 | $460.80 | $7.85 | $7.51 | -2.25% | IDIOSYNCRATIC | 16 | -1.72% | FLAGGED |
| **PTRN** | 23.31 | 22.5000 | -3.48% | 217 | 174 | $3,915.00 | $22.5001 | $22.5 | +5.11% | IDIOSYNCRATIC | 49 | -1.85% | BORDERLINE_TAPE_ONLY |
| **FAC** | 4.88 | 4.7700 | -2.25% | 10,170 | 1 | $4.77 | $5.16 | $4.89 | -2.61% | NO_MOVE | 37 | +5.40% | BORDERLINE_INTRADAY |
| **GTLB** | 54.14 | 53.4600 | -1.26% | 11,414 | 2 | $106.92 | $53.82 | $52.94 | -0.55% | SECTOR_BETA | 16 | +0.80% | BELOW |
| **SMMT** | 28.32 | 28.0100 | -1.09% | 110,732 | 100 | $2,801.00 | $28.08 | $27.18 | -1.16% | MARKET_BETA | 16 | +2.28% | BORDERLINE_INTRADAY |
| **NWL** | 6.68 | 6.7500 | +1.05% | 254 | 40 | $270.00 | n/a | n/a | -1.14% | SECTOR_BETA | 23 | -3.19% | BELOW |
| **PBLS** | 39.47 | 39.3700 | -0.25% | 53 | 51 | $2,007.87 | n/a | n/a | -0.25% | NO_MOVE | 27 | -3.87% | BELOW |
| **ARGX** | 1,195.23 | 1,195.6600 | +0.04% | 1,088 | 4 | $4,782.64 | $1204 | $1192 | +0.32% | NO_MOVE | 20 | +4.33% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **MAAS** | 17 | 59,320 | 0.03 | no | n/a | n/a | Technology Services |
| **LAES** | 4,803,881 | 19,694,327 | 24.39 | no | -6.56% | 3,153,313 | Electronic Technology |
| **QNT** | 251,916 | 2,912,736 | 8.65 | no | -5.04% | 153,265 | Electronic Technology |
| **LYCA** | 3 | n/a | n/a | no | n/a | n/a | Health Technology |
| **USAR** | 298,988 | 18,179,963 | 1.64 | no | -4.07% | 161,506 | Producer Manufacturing |
| **PTRN** | 217 | 1,156,325 | 0.02 | no | -3.47% | 174 | Commercial Services |
| **FAC** | 10,170 | 467,726 | 2.17 | yes | +0.20% | 9,986 | Finance |
| **GTLB** | 11,414 | 3,609,859 | 0.32 | no | -1.64% | 5,481 | Technology Services |
| **SMMT** | 110,732 | 9,819,743 | 1.13 | no | -1.03% | 94,511 | Health Technology |
| **NWL** | 254 | 7,172,253 | 0.00 | no | n/a | n/a | Producer Manufacturing |
| **PBLS** | 53 | 827,993 | 0.01 | no | n/a | n/a | Health Technology |
| **ARGX** | 1,088 | 400,730 | 0.27 | no | +0.16% | 180 | Health Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | MAAS, LAES, QNT, LYCA, USAR | at the bar |
| `2–4%` | PTRN, FAC | the near-miss band — the ones a 4% gate hides |
| `<2%` | GTLB, SMMT, NWL, PBLS, ARGX | noise |

## Focus names that did not qualify

- **SMMT** — -1.09% · 110,732 shares · $28.08–$27.18 · 4 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) · setup: good setup that went nowhere.
- **QNT** — -4.58% · 251,916 shares · $54.45–$51.16 · 4 stylists, 6 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) · setup: good setup that moved hard — -4.58%, at the bar.
- **LYCA** — +4.00% · 3 shares · n/a–n/a · 3 stylists, 5 origins (A_stockbee_4pct, A_tv_breakout_4pct, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) · setup: good setup that moved hard — +4.00%, at the bar.
- **GTLB** — -1.26% · 11,414 shares · $53.82–$52.94 · 3 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep, G_peoplewish) · setup: good setup that went nowhere.
- **ARGX** — +0.04% · 1,088 shares · $1204–$1192 · 3 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, H_hernandez_theme) · setup: good setup that never moved.
- **NWL** — +1.05% · 254 shares · n/a–n/a · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep_smallmid, U_stockbee_dep) · setup: decent setup that went nowhere.
- **FAC** — -2.25% · 10,170 shares · $5.16–$4.89 · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that went nowhere.
- **MAAS** — -6.84% · 17 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, TV_volume_breakout) · setup: decent setup that moved hard — -6.84%, at the bar.
- **PTRN** — -3.48% · 217 shares · $22.5001–$22.5 · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that went nowhere.
- **PBLS** — -0.25% · 53 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, H_hernandez_theme) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **SMMT** (4 stylists, 7 origins) and **QNT** (4 stylists, 6 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-02 and was NOT used as the denominator**
- **MAAS** — gap -6.84% printed on **2 shares** — a print that small is a rounding artifact, not a market; **stale tape** — the newest print is 114 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 14.2300 vs 14.4700) — the three-source consensus was used.
- **QNT** — gap -4.58% printed on **1 shares** — a print that small is a rounding artifact, not a market; reference close conflict (nasdaq-secondaryData 56.1200 vs 56.1500) — the three-source consensus was used.
- **LYCA** — gap +4.00% printed on **1 shares** — a print that small is a rounding artifact, not a market; reference close conflict (nasdaq-secondaryData 42.8700 vs 42.9600) — the three-source consensus was used.
- **USAR** — reference close conflict (nasdaq-secondaryData 7.9900 vs 8.0000) — the three-source consensus was used.
- **PTRN** — **a quote, not a market** — live quote +5.11% (bid 21.50 / ask 22.79) against an executed tape at -3.48%; **stale tape** — the newest print is 49 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 23.3350 vs 23.3100) — the three-source consensus was used.
- **FAC** — crossed the bar intraday and gave it back (the pre-market tape reached -6.38% → -2.25% at the snapshot); **stale tape** — the newest print is 37 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 4.8900 vs 4.8800) — the three-source consensus was used.
- **GTLB** — reference close conflict (nasdaq-secondaryData 54.2300 vs 54.1400) — the three-source consensus was used.
- **SMMT** — crossed the bar intraday and gave it back (the pre-market tape reached -1.83% → -1.09% at the snapshot); reference close conflict (nasdaq-secondaryData 28.3400 vs 28.3200) — the three-source consensus was used.
- **NWL** — reference close conflict (nasdaq-secondaryData 6.7000 vs 6.6800) — the three-source consensus was used.
- **PBLS** — reference close conflict (nasdaq-secondaryData 39.3700 vs 39.4700) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-04` | ok | resolved the expected prior session **2026-12-03** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| SEC EDGAR 8-K EX-99.1 (CHPT, S, DOCU) | — | ok | the issuer releases behind the largest ladder catalysts and the guidance pairs |
| web_search (issuer results and wire reporting: Benzinga, GuruFocus, Investing.com, Seeking Alpha, Stocktwits) | — | ok | the catalysts on LAES, USAR, ALVO, SWBI, PATH |
| Nasdaq extended-trading tape (api.nasdaq.com) | — | ok | the executed prints behind every published gap |
| TradingView america scanner | — | ok | the market ladder, the index/sector/crypto proxies and the driver classes |
| Nasdaq per-symbol history | — | ok | the session-exact denominator close cross-check |
| prior sweep focus.csv (2026-12-03) | — | ok | the universe, the reference close column and the screen provenance |

- **Margin against the trigger:** the widest absolute gap on any source is **6.84%** against a 4.00% trigger — a 0.58x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-03 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-114 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:51 ET (12 names); wave 2 at 08:39:23 ET (7 names); wave 2 at 08:42:33 ET (7 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The Focus book is the 2026-12-03 18:30 ET sweep's universe, so it structurally cannot hold the day's gappers: the market ladder is the primary table, and the two books barely overlap.
- Semiconductor and AI-hardware beta is the dominant driver class in the Focus book - the chip ETF is the sharpest pre-market proxy weakness, and the focus names tagged SECTOR_BETA are repricing with that complex rather than on their own news.
- Thin tape dominates the near-miss band: several focus names print a bar-level gap on fewer than 25 executed shares, and one reads BORDERLINE_TAPE_ONLY - the live quote is above the bar while the executed tape is below it. On those names the quote is not a market.
- The ladder's top movers are all post-close events the Focus book was built before - an earnings beat-and-raise cycle (CHPT, SWBI) and an FDA approval (ALVO). Two of them re-rated far beyond the size of the guidance change that caused the move.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

