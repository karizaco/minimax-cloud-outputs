_contract: premarket-artifact-v7 · flagged: 1 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Thursday, 3 December 2026

Pre-market tape snapshots **08:35:45 ET (wave 1, 12 names), 08:37:01 ET (wave 2, 5 names)**; universe = the Focus list of the completed **2026-12-02** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **1 of 12 Focus names flagged.** **ABTC -7.67%** (IDIOSYNCRATIC, 500 shares) — no proxy within 1.5pp of -7.85%
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): ARQQ +41.31% — post-quantum cryptography shift urged by the NSA and eight tech giants — quantum-security bid; LAES +41.20% — sells post-quantum cryptography — the theme's direct play; no company-specific release; QNC +28.47% — NSA accelerates the post-quantum security transition — quantum-hardware bid.
- **Caveat that changes how this reads:** **1 of 12 reference closes carry a SOURCE CONFLICT** (AEHR) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **4 name(s) printed on a tape more than 30 min old** (FAC 36 min, DRUG 41 min, MTZ 32 min, ENTX 33 min), so the gap behind them is a snapshot, not a live market; **5 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **ARQQ** | +41.31% | 669,003 | 148.3% | 326 | IDIOSYNCRATIC | n/a | post-quantum cryptography shift urged by the NSA and eight tech giants — quantum-security bid |
| **LAES** | +41.20% | 41,728,449 | 307.8% | 695 | IDIOSYNCRATIC | n/a | sells post-quantum cryptography — the theme's direct play; no company-specific release |
| **QNC** | +28.47% | 968,707 | 114.0% | 332 | IDIOSYNCRATIC | n/a | NSA accelerates the post-quantum security transition — quantum-hardware bid |
| **BBW** | -25.60% | 94,162 | 22.2% | 331 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BLBD** | -23.87% | 56,629 | 11.3% | 1,811 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AI** | -18.63% | 227,735 | 5.4% | 1,725 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **VSXY** | -17.73% | 563,981 | 37.2% | 7,708 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ASST** | -17.55% | 2,965,564 | 39.9% | 1,870 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **MSTR** | -16.99% | 8,776,657 | 41.6% | 35,465 | IDIOSYNCRATIC | n/a | crypto beta — bitcoin to a two-year low below $51,000 on quantum-security fears |
| **GLXY** | -16.56% | 1,067,838 | 11.1% | 4,799 | CRYPTO_BETA | n/a | crypto beta — bitcoin to a two-year low below $51,000 on quantum-security fears |
| **NTSK** | +13.35% | 304,826 | 4.4% | 11,571 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **COIN** | -12.49% | 1,981,809 | 22.6% | 28,621 | IDIOSYNCRATIC | n/a | crypto beta — bitcoin to a two-year low below $51,000 on quantum-security fears |
| **CRCL** | -12.18% | 2,176,754 | 21.3% | 12,928 | IDIOSYNCRATIC | n/a | crypto beta — bitcoin to a two-year low below $51,000 on quantum-security fears |
| **FWDI** | -11.99% | 203,312 | 11.5% | 280 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **XXI** | -11.67% | 141,105 | 10.4% | 2,847 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CLSK** | -11.67% | 1,231,136 | 5.9% | 1,514 | IDIOSYNCRATIC | n/a | crypto beta — bitcoin to a two-year low below $51,000 on quantum-security fears |
| **BTDR** | -11.46% | 807,222 | 5.3% | 1,132 | CRYPTO_BETA | n/a | crypto beta — bitcoin to a two-year low below $51,000 on quantum-security fears |
| **SBET** | -11.38% | 580,211 | 5.9% | 1,069 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **PURR** | -10.85% | 1,107,805 | 7.2% | 2,222 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NET** | +10.60% | 243,717 | 5.9% | 117,445 | IDIOSYNCRATIC | n/a | one of the eight signatories urging an accelerated post-quantum migration |
| **BLSH** | -10.55% | 124,278 | 7.4% | 2,991 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **QBTS** | +10.34% | 3,606,146 | 21.9% | 3,565 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **QNT** | +10.25% | 392,812 | 15.3% | 11,693 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **BMNR** | -10.19% | 4,278,469 | 13.0% | 8,795 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CYPH** | -10.16% | 706,419 | 5.1% | 264 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_116 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ABTC** | 5.93 | 5.4749 | -7.67% | 220,053 | 500 | $2,737.45 | $5.92 | $5.2079 | -7.76% | IDIOSYNCRATIC | 16 | +1.72% | FLAGGED |
| **HUT** | 67.99 | 65.4500 | -3.74% | 211,573 | 5 | $327.25 | $69.47 | $63.5 | -3.72% | CRYPTO_BETA | 15 | +4.73% | BORDERLINE_INTRADAY |
| **FAC** | 4.63 | 4.7800 | +3.24% | 9,388 | 68 | $325.04 | $4.8 | $4.67 | +3.02% | IDIOSYNCRATIC | 37 | +14.32% | BELOW |
| **SLS** | 16.67 | 16.2600 | -2.46% | 115,719 | 61 | $991.86 | $16.75 | $16.13 | -2.73% | IDIOSYNCRATIC | 16 | +0.12% | BELOW |
| **FCEL** | 11.00 | 10.7700 | -2.09% | 148,304 | 1 | $10.77 | $11.22 | $10.6121 | -1.59% | SECTOR_BETA | 17 | +6.13% | BELOW |
| **DRUG** | 33.19 | 33.8400 | +1.96% | 151 | 1 | $33.84 | $33 | $33 | +2.44% | IDIOSYNCRATIC | 41 | +5.33% | BELOW |
| **CBRS** | 122.29 | 120.1000 | -1.79% | 327,613 | 1 | $120.10 | $124.98 | $118.63 | -0.96% | MARKET_BETA | 15 | +4.73% | BELOW |
| **AEHR** | 53.83 | 53.0362 | -1.48% | 94,813 | 10 | $530.36 | $55.89 | $52 | -1.47% | MARKET_BETA | 15 | -0.35% | BELOW |
| **FRVO** | 12.33 | 12.1741 | -1.26% | 40,837 | 250 | $3,043.52 | $12.55 | $12 | -1.46% | MARKET_BETA | 15 | +3.01% | BELOW |
| **MTZ** | 190.38 | 188.8800 | -0.79% | 6,883 | 80 | $15,110.40 | $192.57 | $188.99 | -0.06% | NO_MOVE | 32 | +4.64% | BELOW |
| **BE** | 225.79 | 225.8400 | +0.02% | 946,988 | 40 | $9,033.60 | $235.77 | $220.48 | +0.49% | NO_MOVE | 16 | -0.63% | BORDERLINE_INTRADAY |
| **ENTX** | 3.93 | 3.9300 | +0.00% | 100 | 100 | $393.00 | $3.93 | $3.93 | +0.00% | NO_MOVE | 33 | +8.56% | BORDERLINE_INTRADAY |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **ABTC** | 220,053 | 1,336,550 | 16.46 | no | -7.85% | 176,395 | Technology Services |
| **HUT** | 211,573 | 6,464,169 | 3.27 | no | -3.88% | 159,532 | Technology Services |
| **FAC** | 9,388 | 449,036 | 2.09 | yes | +3.24% | 8,456 | Finance |
| **SLS** | 115,719 | 14,079,042 | 0.82 | no | -2.28% | 103,042 | Health Technology |
| **FCEL** | 148,304 | 5,998,352 | 2.47 | no | -2.09% | 130,172 | Electronic Technology |
| **DRUG** | 151 | 263,271 | 0.06 | no | n/a | n/a | Health Technology |
| **CBRS** | 327,613 | 13,293,532 | 2.46 | no | -1.63% | 182,831 | Technology Services |
| **AEHR** | 94,813 | 2,787,054 | 3.40 | no | -1.08% | 54,800 | Electronic Technology |
| **FRVO** | 40,837 | 8,296,787 | 0.49 | no | -1.14% | 33,340 | Utilities |
| **MTZ** | 6,883 | 1,928,743 | 0.36 | no | -0.73% | 3,983 | Industrial Services |
| **BE** | 946,988 | 19,270,513 | 4.91 | no | +0.02% | 537,540 | Electronic Technology |
| **ENTX** | 100 | 367,590 | 0.03 | no | +0.00% | 100 | Health Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | ABTC | at the bar |
| `2–4%` | HUT, FAC, SLS, FCEL | the near-miss band — the ones a 4% gate hides |
| `<2%` | DRUG, CBRS, AEHR, FRVO, MTZ, BE, ENTX | noise |

## Focus names that did not qualify

- **SLS** — -2.46% · 115,719 shares · $16.75–$16.13 · 4 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) · setup: good setup that went nowhere.
- **CBRS** — -1.79% · 327,613 shares · $124.98–$118.63 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish) · setup: good setup that went nowhere.
- **BE** — +0.02% · 946,988 shares · $235.77–$220.48 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that never moved.
- **DRUG** — +1.96% · 151 shares · $33–$33 · 3 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout) · setup: good setup that went nowhere.
- **MTZ** — -0.79% · 6,883 shares · $192.57–$188.99 · 3 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout) · setup: good setup that went nowhere.
- **HUT** — -3.74% · 211,573 shares · $69.47–$63.5 · 3 stylists, 3 origins (A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that went nowhere.
- **FCEL** — -2.09% · 148,304 shares · $11.22–$10.6121 · 2 stylists, 5 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, TV_volume_breakout) · setup: decent setup that went nowhere.
- **FRVO** — -1.26% · 40,837 shares · $12.55–$12 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish, U_stockbee_dep) · setup: decent setup that went nowhere.
- **FAC** — +3.24% · 9,388 shares · $4.8–$4.67 · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that went nowhere.
- **ENTX** — +0.00% · 100 shares · $3.93–$3.93 · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that never moved.
- **AEHR** — -1.48% · 94,813 shares · $55.89–$52 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **SLS** (4 stylists, 7 origins) and **CBRS** (3 stylists, 5 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-01 and was NOT used as the denominator**
- **HUT** — crossed the bar intraday and gave it back (the pre-market tape reached -4.70% → -3.74% at the snapshot).
- **FAC** — **stale tape** — the newest print is 36 min behind the wall clock, so the gap is a snapshot, not a live market.
- **DRUG** — **stale tape** — the newest print is 41 min behind the wall clock, so the gap is a snapshot, not a live market.
- **AEHR** — reference close conflict (nasdaq-secondaryData 53.3200 vs 53.8300) — the three-source consensus was used.
- **MTZ** — **stale tape** — the newest print is 32 min behind the wall clock, so the gap is a snapshot, not a live market.
- **BE** — crossed the bar intraday and gave it back (the pre-market tape reached -0.24% → +0.02% at the snapshot).
- **ENTX** — crossed the bar intraday and gave it back (the pre-market tape reached -4.33% → +0.00% at the snapshot); **stale tape** — the newest print is 33 min behind the wall clock, so the gap is a snapshot, not a live market.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-03` | ok | resolved the expected prior session **2026-12-02** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search (CNBC, Benzinga, GuruFocus, Blockonomi, Bitcoin Magazine) | — | ok | the catalysts and the story behind the gaps |
| Nasdaq extended-trading tape (api.nasdaq.com) | — | ok | the pre-market prints, volumes and the executed size behind each gap |
| Cboe delayed-quote CDN | — | ok | independent price cross-check |
| TradingView america scanner | — | ok | the market-wide gap-leader ladder and the reference-close cross-check |
| Nasdaq /historical (session-exact) | — | ok | session-exact reference close confirmation |

- **Margin against the trigger:** the widest absolute gap on any source is **7.67%** against a 4.00% trigger — a 0.52x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-02 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-41 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:45 ET (12 names); wave 2 at 08:37:01 ET (5 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY -1.00%), the sector proxy and bitcoin (-12.92% overnight from 12-02 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap stays the Nasdaq tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- ONE story drove both sides of the tape. On Wednesday 12/02 the NSA, CISA and the White House cyber office warned that AI companies had disclosed discoveries that 'impact the security of some cryptography currently in use' and urged an accelerated migration to NIST post-quantum standards; on Thursday 12/03 eight tech giants (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) issued a joint statement backing the NSA guidance.
- The crypto complex read the SAME news the other way: bitcoin fell to a two-year low below $51,000 overnight and more than $2bn of leveraged crypto positions were liquidated. The engine's driver_class is computed from the index/sector proxies alone, so some of the crypto names are printed as IDIOSYNCRATIC — the structural driver for that whole group, including American Bitcoin (ABTC), is CRYPTO_BETA.
- The reference close for every Focus name is the 2026-12-02 sweep's own focus.csv (today_close column), confirmed for all 12 names by Nasdaq's session-exact history plus TradingView. The CSV's screen_close_resolved column belongs to the 2026-12-01 data date and was deliberately NOT used as the denominator.
- Every gap in the Focus table comes from the last EXECUTED print on the Nasdaq extended-trading tape; the live quote is published separately in the Quote % column, so a name above the bar on the quote but below it on the tape is visible as BORDERLINE_TAPE_ONLY.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

