_contract: premarket-artifact-v6 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData · pull: premarket-pull-v2 · renderer: premarket-render-v1_

# Pre-Market Gapper — Monday, 30 November 2026

Pre-market tape snapshots **08:36:57 ET (wave 1, 12 names), 08:38:33 ET (wave 2, 2 names)**; universe = the Focus list of the completed **2026-11-27** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): SMMT +71.12% — HARMONi-3 squamous cohort hit the primary endpoint: ivonescimab + chemo vs pembrolizumab + chemo, hazard ratio 0.70 and +4.0 months median PFS; management call 8:00 AM ET; AEHL +47.29%; CBIO +43.09%.
- **Caveat that changes how this reads:** **3 name(s) printed on a tape more than 30 min old** (INIO 37 min, CHTR 36 min, SHLS 32 min), so the gap behind them is a snapshot, not a live market; **4 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | Mkt cap ($M) | Driver | Catalyst |
|---|---|---|---|---|---|
| **SMMT** | +71.12% | 4,519,452 | 8,501 | IDIOSYNCRATIC | HARMONi-3 squamous cohort hit the primary endpoint: ivonescimab + chemo vs pembrolizumab + chemo, hazard ratio 0.70 and +4.0 months median PFS; management call 8:00 AM ET |
| **AEHL** | +47.29% | 731,788 | 245 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **CBIO** | +43.09% | 383,558 | 508 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **CADL** | -42.98% | 616,884 | 471 | IDIOSYNCRATIC | FDA Type B minutes: the planned BLA for aglatimagene besadenovec is insufficient to support filing (uncollected biopsies may have masked DFS events); company disagrees, BLA still targeted for mid-2027 |
| **LAES** | +37.09% | 31,833,020 | 316 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **LIND** | +24.10% | 261,229 | 2,133 | IDIOSYNCRATIC | Definitive agreement to be acquired by Advance for $41.00 per share in cash, a 26% premium to the 11/27 close, ~$3.2B enterprise value; expected to close Spring 2027 |
| **ARQQ** | +13.84% | 101,278 | 240 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **SHAZ** | +12.91% | 269,812 | 665 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **BRAI** | +8.81% | 478,870 | 328 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **SERV** | +8.16% | 648,003 | 215 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **STX** | +7.90% | 89,292 | 116,998 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **GILT** | +7.20% | 176,924 | 385 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **KNTK** | -7.13% | 46,528 | 9,705 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **SNDK** | +6.77% | 6,311,676 | 97,167 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **AGLT** | +6.77% | 63,267 | 1,610 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **ANT** | +6.38% | 5,461,539 | 1,228,127 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **WDC** | +6.25% | 97,085 | 109,344 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **NAK** | +5.27% | 30,579 | 262 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **ZIM** | -5.13% | 21,781 | 3,694 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **AXTI** | +5.06% | 330,771 | 2,390 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **PHAT** | +4.92% | 130,789 | 454 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **LVWR** | -4.79% | 29,007 | 343 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **COHR** | +4.79% | 198,309 | 44,077 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **MU** | +4.54% | 1,151,094 | 828,700 | IDIOSYNCRATIC | no catalyst confirmed in this run |
| **LFTO** | -4.44% | 43,440 | 4,429 | IDIOSYNCRATIC | no catalyst confirmed in this run |

_29 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CAR** | 144.54 | 141.1820 | -2.32% | 576 | 25 | $3,529.55 | $145 | $143.25 | -0.89% | NO_MOVE | 23 | +1.92% | BELOW |
| **ASTS** | 26.85 | 27.4179 | +2.12% | 442,143 | 120 | $3,290.15 | $28.1273 | $27.23 | +1.68% | IDIOSYNCRATIC | 15 | +3.19% | BORDERLINE_INTRADAY |
| **INIO** | 13.02 | 13.2500 | +1.77% | 15,677 | 70 | $927.50 | $13.62 | $13.17 | +1.77% | SECTOR_BETA | 38 | +0.27% | BORDERLINE_INTRADAY |
| **QXO** | 12.17 | 12.2880 | +0.97% | 17,052 | 12 | $147.46 | $12.42 | $12.2 | +0.25% | MARKET_BETA | 19 | +1.67% | BELOW |
| **BTDR** | 3.10 | 3.1300 | +0.97% | 92,232 | 2 | $6.26 | $3.28 | $3.13 | +1.29% | SECTOR_BETA | 16 | +1.64% | BORDERLINE_INTRADAY |
| **AADX** | 7.48 | 7.4200 | -0.80% | 1,052 | 100 | $742.00 | $7.62 | $7.39 | -1.20% | NO_MOVE | 30 | +5.95% | BELOW |
| **ARRY** | 4.44 | 4.4670 | +0.61% | 2,166 | 1,188 | $5,306.80 | $4.49 | $4.43 | +1.13% | NO_MOVE | 16 | +6.73% | BELOW |
| **CHTR** | 153.87 | 153.0000 | -0.56% | 816 | 1 | $153.00 | $154 | $152.5 | -0.89% | NO_MOVE | 36 | +4.48% | BELOW |
| **JOBY** | 4.05 | 4.0700 | +0.49% | 318,922 | 100 | $407.00 | $4.15 | $4.04 | +0.00% | NO_MOVE | 16 | +3.85% | BELOW |
| **LI** | 12.42 | 12.4800 | +0.48% | 60,346 | 400 | $4,992.00 | $12.52 | $12.3 | +0.32% | NO_MOVE | 16 | +4.55% | BELOW |
| **SHLS** | 7.48 | 7.5100 | +0.40% | 6,487 | 300 | $2,253.00 | $7.66 | $7.5 | +0.56% | NO_MOVE | 33 | +5.35% | BELOW |
| **RH** | 111.10 | 111.5000 | +0.36% | 275 | 2 | $223.00 | n/a | n/a | -0.01% | NO_MOVE | 16 | -1.17% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **CAR** | 576 | 468,779 | 0.12 | no | +0.32% | 100 | Finance |
| **ASTS** | 442,143 | 17,855,693 | 2.48 | yes | +2.09% | 259,010 | Communications |
| **INIO** | 15,677 | 6,323,162 | 0.25 | yes | +1.69% | 14,952 | Producer Manufacturing |
| **QXO** | 17,052 | 20,250,798 | 0.08 | yes | +1.07% | 12,020 | Distribution Services |
| **BTDR** | 92,232 | 14,391,600 | 0.64 | yes | +1.61% | 82,715 | Technology Services |
| **AADX** | 1,052 | 2,357,750 | 0.04 | no | -0.80% | 503 | Electronic Technology |
| **ARRY** | 2,166 | 10,940,675 | 0.02 | no | +0.61% | 3,229 | Producer Manufacturing |
| **CHTR** | 816 | 2,933,833 | 0.03 | no | -0.89% | 373 | Consumer Services |
| **JOBY** | 318,922 | 21,386,092 | 1.49 | no | +0.49% | 256,960 | Electronic Technology |
| **LI** | 60,346 | 3,239,047 | 1.86 | no | +0.48% | 46,592 | Consumer Durables |
| **SHLS** | 6,487 | 6,891,361 | 0.09 | yes | +0.40% | 5,143 | Electronic Technology |
| **RH** | 275 | 788,901 | 0.03 | no | n/a | n/a | Retail Trade |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | CAR, ASTS | the near-miss band — the ones a 4% gate hides |
| `<2%` | INIO, QXO, BTDR, AADX, ARRY, CHTR, JOBY, LI, SHLS, RH | noise |

## Focus names that did not qualify

- **CAR** — -2.32% · 576 shares · $145–$143.25 · 3 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) · setup: good setup that went nowhere.
- **INIO** — +1.77% · 15,677 shares · $13.62–$13.17 · 3 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, jeff_sun_canslim) · setup: good setup that went nowhere.
- **CHTR** — -0.56% · 816 shares · $154–$152.5 · 3 stylists, 3 origins (A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) · setup: good setup that went nowhere.
- **SHLS** — +0.40% · 6,487 shares · $7.66–$7.5 · 3 stylists, 3 origins (A_stockbee_4pct, G_peoplewish, jeff_sun_canslim) · setup: good setup that went nowhere.
- **ASTS** — +2.12% · 442,143 shares · $28.1273–$27.23 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **QXO** — +0.97% · 17,052 shares · $12.42–$12.2 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **BTDR** — +0.97% · 92,232 shares · $3.28–$3.13 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **JOBY** — +0.49% · 318,922 shares · $4.15–$4.04 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **LI** — +0.48% · 60,346 shares · $12.52–$12.3 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, TV_volume_breakout) · setup: decent setup that went nowhere.
- **ARRY** — +0.61% · 2,166 shares · $4.49–$4.43 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **AADX** — -0.80% · 1,052 shares · $7.62–$7.39 · 2 stylists, 2 origins (A_stockbee_4pct, jeff_sun_canslim) · setup: decent setup that went nowhere.
- **RH** — +0.36% · 275 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that went nowhere.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **CAR** (3 stylists, 3 origins) and **INIO** (3 stylists, 3 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-11-25 and was NOT used as the denominator**
- **ASTS** — crossed the bar intraday and gave it back (the pre-market tape reached +3.31% → +2.12% at the snapshot).
- **INIO** — crossed the bar intraday and gave it back (the pre-market tape reached +4.68% → +1.77% at the snapshot); **stale tape** — the newest print is 37 min behind the wall clock, so the gap is a snapshot, not a live market.
- **QXO** — reference close conflict (nasdaq-secondaryData 12.1800 vs 12.1700) — the three-source consensus was used.
- **BTDR** — crossed the bar intraday and gave it back (the pre-market tape reached +4.19% → +0.97% at the snapshot).
- **AADX** — reference close conflict (nasdaq-secondaryData 7.5100 vs 7.4800) — the three-source consensus was used.
- **CHTR** — **stale tape** — the newest print is 36 min behind the wall clock, so the gap is a snapshot, not a live market.
- **SHLS** — **stale tape** — the newest print is 32 min behind the wall clock, so the gap is a snapshot, not a live market.
- **RH** — reference close conflict (nasdaq-secondaryData 110.7300 vs 111.1000) — the three-source consensus was used.

## Method, source health & caveats

| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-11-30` | ok | resolved the expected prior session **2026-11-27** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search (issuer releases, Reuters, MT Newswires) | — | ok | catalyst confirmation for SMMT, CADL, LIND |
| preopen-feed/2026-11-30-0830 (cron #92 pre-open tape) | — | ok | candidate catalyst source; 21 of 175 records carried a catalyst |
| Yahoo chart API | — | ok | session calendar - the 2026-11-27 session Nasdaq omits; without it the resolver would have used 2026-11-25 as the denominator |

- **Margin against the trigger:** the widest absolute gap on any source is **2.32%** against a 4.00% trigger — a 1.72x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-11-27 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-37 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:36:57 ET (12 names); wave 2 at 08:38:33 ET (2 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY +0.37%), the sector proxy and bitcoin (-1.37% overnight from 11-29 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap stays the Nasdaq tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- Session calendar: the shared resolver's session source (Nasdaq SPY daily history) omits the 2026-11-27 session - a Nasdaq-wide gap that also affects per-stock history (SPY and every Focus name stop at 11/25). The calendar was therefore rebuilt from a data-derived union of Yahoo and Nasdaq SPY daily bars, which shows 11/27 as the last session. Left as the resolver had it, the prior session would have resolved to 2026-11-25: a two-session-old universe and a two-session-old denominator on every gap.
- Reference close: the prior sweep's own focus.csv close for 2026-11-27, confirmed by the TradingView scanner (both agree on all 12 names). Nasdaq's secondaryData still serves a 11/25-session close for several names, so it is reported as a conflict rather than used.
- Tape: Nasdaq extended-trading pulls (min 2, max 4 per symbol, newest internal timestamp wins). The newest print lagged the wall clock by 16-38 minutes on the 12 Focus names; the re-pull wave was applied to the decision-relevant names.
- Catalyst sourcing: cron #92's pre-open tape (preopen-feed/2026-11-30-0830) was used as the candidate source and every published catalyst was confirmed against the issuer release or the wire. AEHL, CBIO, LAES, ARQQ, SHAZ, BRAI, SERV, STX, GILT and every Focus name had no confirmed same-session catalyst.
- Theme: LAES and ARQQ moved together on speculation that a 21-strong cryptography group may report that an AI lab can break widely used encryption - the statement itself is unconfirmed and neither issuer announced related orders. Treat the pair as theme beta, not a company event.
- Ladder filter: the market ladder is TradingView type=stock, market cap > $200M, pre-market volume > 20,000 shares, |gap| >= 4%. That floor excludes the day's three biggest movers - SLGL +235.9% (mcap $179M), VESI +53.5% (mcap $7M) and ZYN -54.3% (mcap $15M) - so the ladder is not a full movers list.
- No Focus name cleared the flag gate: 0 of 12 flagged, 0 borderline-on-tape, 12 below the 4% bar. The Focus book is a momentum screen built on the 11/27 session, so it structurally cannot contain a name whose move has not happened yet - the ladder is the primary table.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

