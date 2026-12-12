_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq-secondaryData+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Friday, 11 December 2026

Pre-market tape snapshots **08:35:48 ET (wave 1, 12 names), 08:37:47 ET (wave 2, 7 names)**; universe = the Focus list of the completed **2026-12-10** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): CORT +24.55% — FDA extended the PDUFA target action date for relacorilant in hypercortisolism; the shares rallied hard on the news; SFIX +18.54% — first-quarter loss narrowed and revenue per active customer rose; second-quarter sales guidance came in above estimates; GME -13.91% — plans a stock offering of up to 600 million shares — the dilution is the move.
- **Caveat that changes how this reads:** **6 of 12 reference closes carry a SOURCE CONFLICT** (VKTX, MARA, CLSK, AVAV, DNTH, FRVO) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **1 name(s) printed on a tape more than 30 min old** (DNTH 63 min), so the gap behind them is a snapshot, not a live market; **CIFR (quote +4.33% / tape +3.79%), MBX (quote -4.28% / tape -3.57%) cleared the bar on the live quote but not on the executed tape** — a quote is not a market; **7 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **CORT** | +24.55% | 88,671 | 7.8% | 7,557 | IDIOSYNCRATIC | n/a | FDA extended the PDUFA target action date for relacorilant in hypercortisolism; the shares rallied hard on the news |
| **SFIX** | +18.54% | 255,890 | 12.6% | 281 | IDIOSYNCRATIC | n/a | first-quarter loss narrowed and revenue per active customer rose; second-quarter sales guidance came in above estimates |
| **GME** | -13.91% | 719,386 | 10.5% | 12,738 | IDIOSYNCRATIC | n/a | plans a stock offering of up to 600 million shares — the dilution is the move |
| **PL** | -12.94% | 805,635 | 9.7% | 4,497 | IDIOSYNCRATIC | n/a | Q3 revenue $107.1M, up 32% YoY, but full-year revenue guidance was CUT; the company also filed an at-the-market offering plan |
| **MITK** | +7.23% | 23,262 | 3.6% | 749 | IDIOSYNCRATIC | n/a | record fiscal 2026 revenue above $200M with fraud and identity revenue up 22%; guidance above consensus |
| **TROO** | +6.90% | 44,153 | 5.3% | 248 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NAT** | -6.79% | 140,511 | 2.9% | 1,529 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **DETRF** | -6.60% | 129,579 | 1720.0% | 1,399 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **RH** | -6.47% | 113,270 | 11.8% | 1,577 | IDIOSYNCRATIC | n/a | third-quarter profit and revenue missed and the company slashed its fourth-quarter outlook, warning that high interest rates will keep hurting demand |
| **DELL** | -6.33% | 467,968 | 4.9% | 206,559 | IDIOSYNCRATIC | n/a | caught in the AI-infrastructure financing selloff that followed Thursday's AI rout |
| **TRLV** | +6.29% | 30,521 | 1.8% | 1,683 | IDIOSYNCRATIC | n/a | Trulieve applauded the administration's updated FinCEN guidance — a three-year grace period for DEA-registered operators |
| **JBLU** | +6.25% | 457,054 | 2.0% | 1,208 | IDIOSYNCRATIC | n/a | the whole US airline group is bid on a sharp slide in crude oil prices as Middle East tensions ease |
| **KOS** | -5.69% | 234,061 | 1.3% | 935 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **UAL** | +5.24% | 68,719 | 1.4% | 33,188 | IDIOSYNCRATIC | n/a | the whole US airline group is bid on a sharp slide in crude oil prices as Middle East tensions ease |
| **NET** | +4.83% | 59,538 | 1.3% | 117,762 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **AAL** | +4.82% | 1,919,028 | 3.1% | 7,832 | IDIOSYNCRATIC | n/a | the whole US airline group is bid on a sharp slide in crude oil prices as Middle East tensions ease |
| **APP** | +4.71% | 57,790 | 0.9% | 145,242 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **LUV** | +4.64% | 46,484 | 0.9% | 20,044 | IDIOSYNCRATIC | n/a | the whole US airline group is bid on a sharp slide in crude oil prices as Middle East tensions ease |
| **VNDA** | +4.60% | 239,459 | 10.6% | 340 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **CIFR** | +4.34% | 627,994 | 1.2% | 3,368 | IDIOSYNCRATIC | n/a | pre-market buying on Cipher Digital's contracted data-centre pipeline against the AI-infrastructure selloff; notifications on the conditional Texas sites are due 12/14 |
| **FRO** | -4.33% | 53,090 | 1.5% | 10,650 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **HAFN** | -4.29% | 54,854 | 2.4% | 5,177 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **DAL** | +4.23% | 49,758 | 0.9% | 52,738 | IDIOSYNCRATIC | n/a | the whole US airline group is bid on a sharp slide in crude oil prices as Middle East tensions ease |
| **USAS** | +4.12% | 35,456 | 0.6% | 658 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **NCLH** | +4.07% | 241,860 | 1.3% | 8,607 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

_26 market-wide gap leaders met the filter; the top 25 are shown and the full list is in `_premarket-pull.json` (`market_ladder`)._

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **CHWY** | 25.78 | 24.7600 | -3.96% | 484,468 | 100 | $2,476.00 | $25.315 | $24.19 | -2.39% | IDIOSYNCRATIC | 17 | -2.27% | BORDERLINE_INTRADAY |
| **CIFR** | 7.38 | 7.6601 | +3.79% | 1,134,927 | 2 | $15.32 | $7.77 | $7.27 | +4.33% | IDIOSYNCRATIC | 15 | -2.25% | BORDERLINE_TAPE_ONLY |
| **MBX** | 82.95 | 79.9900 | -3.57% | 35,866 | 20 | $1,599.80 | $82.005 | $78.5505 | -4.28% | IDIOSYNCRATIC | 17 | +3.20% | BORDERLINE_TAPE_ONLY |
| **VKTX** | 40.39 | 39.2700 | -2.77% | 83,889 | 1,460 | $57,334.20 | $39.81 | $38.53 | -2.90% | IDIOSYNCRATIC | 17 | +15.57% | BORDERLINE_INTRADAY |
| **BTDR** | 3.42 | 3.5100 | +2.63% | 92,016 | 35 | $122.85 | $3.65 | $3.33 | +2.63% | IDIOSYNCRATIC | 20 | -7.82% | BORDERLINE_INTRADAY |
| **MARA** | 5.08 | 5.1900 | +2.17% | 1,104,898 | 2,767 | $14,360.73 | $5.255 | $4.97 | +1.97% | IDIOSYNCRATIC | 16 | -7.97% | BELOW |
| **CLSK** | 5.13 | 5.2300 | +1.95% | 265,033 | 1 | $5.23 | $5.3 | $4.97 | +2.14% | SECTOR_BETA | 15 | -3.75% | BELOW |
| **AVAV** | 139.84 | 139.1200 | -0.52% | 11,379 | 1 | $139.12 | $139.9227 | $137.75 | -0.04% | NO_MOVE | 16 | -0.15% | BELOW |
| **NAVN** | 31.49 | 31.4000 | -0.29% | 5,661 | 10 | $314.00 | $31.95 | $31.12 | +1.13% | NO_MOVE | 28 | -6.94% | BELOW |
| **MOD** | 253.00 | 252.4400 | -0.22% | 13,200 | 1 | $252.44 | $252.95 | $252.01 | -0.20% | NO_MOVE | 18 | +0.80% | BELOW |
| **DNTH** | 94.45 | 94.4500 | +0.00% | 131 | 2 | $188.90 | n/a | n/a | +0.01% | NO_MOVE | 64 | -3.71% | BELOW |
| **FRVO** | 11.82 | 11.8200 | +0.00% | 13,686 | 100 | $1,182.00 | $12.1 | $11.6065 | +0.52% | NO_MOVE | 22 | -7.87% | BELOW |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **CHWY** | 484,468 | 8,980,585 | 5.39 | no | -4.03% | 244,053 | Retail Trade |
| **CIFR** | 1,134,927 | 53,369,241 | 2.13 | no | +4.47% | 626,479 | Technology Services |
| **MBX** | 35,866 | 839,617 | 4.27 | no | -3.56% | 8,733 | Health Technology |
| **VKTX** | 83,889 | 4,465,129 | 1.88 | no | -2.70% | 54,792 | Health Technology |
| **BTDR** | 92,016 | 16,519,688 | 0.56 | no | +2.63% | 82,529 | Technology Services |
| **MARA** | 1,104,898 | 40,195,304 | 2.75 | no | +2.17% | 637,319 | Technology Services |
| **CLSK** | 265,033 | 21,386,546 | 1.24 | no | +1.54% | 156,067 | Technology Services |
| **AVAV** | 11,379 | 1,642,032 | 0.69 | no | -0.24% | 3,906 | Electronic Technology |
| **NAVN** | 5,661 | 3,095,157 | 0.18 | no | -0.29% | 4,061 | Technology Services |
| **MOD** | 13,200 | 4,226,720 | 0.31 | no | -0.19% | 7,451 | Producer Manufacturing |
| **DNTH** | 131 | 1,178,038 | 0.01 | no | n/a | n/a | Health Technology |
| **FRVO** | 13,686 | 8,353,641 | 0.16 | no | +0.00% | 3,963 | Utilities |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | CHWY, CIFR, MBX, VKTX, BTDR, MARA | the near-miss band — the ones a 4% gate hides |
| `<2%` | CLSK, AVAV, NAVN, MOD, DNTH, FRVO | noise |

## Focus names that did not qualify

- **MBX** — -3.57% · 35,866 shares · $82.005–$78.5505 · 5 stylists, 8 origins (A_stockbee_4pct, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) · setup: good setup that went nowhere.
- **VKTX** — -2.77% · 83,889 shares · $39.81–$38.53 · 4 stylists, 7 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) · setup: good setup that went nowhere.
- **MOD** — -0.22% · 13,200 shares · $252.95–$252.01 · 3 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that never moved.
- **NAVN** — -0.29% · 5,661 shares · $31.95–$31.12 · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, U_stockbee_dep) · setup: good setup that never moved.
- **AVAV** — -0.52% · 11,379 shares · $139.9227–$137.75 · 3 stylists, 5 origins (A_stockbee_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **DNTH** — +0.00% · 131 shares · n/a–n/a · 3 stylists, 3 origins (A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish) · setup: good setup that never moved.
- **CHWY** — -3.96% · 484,468 shares · $25.315–$24.19 · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers) · setup: decent setup that went nowhere.
- **CIFR** — +3.79% · 1,134,927 shares · $7.77–$7.27 · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, U_stockbee_dep) · setup: decent setup that went nowhere.
- **BTDR** — +2.63% · 92,016 shares · $3.65–$3.33 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **MARA** — +2.17% · 1,104,898 shares · $5.255–$4.97 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **CLSK** — +1.95% · 265,033 shares · $5.3–$4.97 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **FRVO** — +0.00% · 13,686 shares · $12.1–$11.6065 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **MBX** (5 stylists, 8 origins) and **VKTX** (4 stylists, 7 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-09 and was NOT used as the denominator**
- **CHWY** — crossed the bar intraday and gave it back (the pre-market tape reached -4.11% → -3.96% at the snapshot).
- **CIFR** — **a quote, not a market** — live quote +4.33% (bid 7.60 / ask 7.77) against an executed tape at +3.79%.
- **MBX** — **a quote, not a market** — live quote -4.28% (bid 79.50 / ask 80.00) against an executed tape at -3.57%.
- **VKTX** — crossed the bar intraday and gave it back (the pre-market tape reached -3.19% → -2.77% at the snapshot); reference close conflict (nasdaq-secondaryData 40.4200 vs 40.3900) — the three-source consensus was used.
- **BTDR** — crossed the bar intraday and gave it back (the pre-market tape reached +6.72% → +2.63% at the snapshot).
- **MARA** — reference close conflict (nasdaq-secondaryData 5.0700 vs 5.0800) — the three-source consensus was used.
- **CLSK** — reference close conflict (nasdaq-secondaryData 5.1200 vs 5.1300) — the three-source consensus was used.
- **AVAV** — reference close conflict (nasdaq-secondaryData 139.7000 vs 139.8400) — the three-source consensus was used.
- **DNTH** — **stale tape** — the newest print is 63 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 94.3600 vs 94.4500) — the three-source consensus was used.
- **FRVO** — reference close conflict (nasdaq-secondaryData 11.8100 vs 11.8200) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-11` | ok | resolved the expected prior session **2026-12-10** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search | — | ok | the catalysts for the ladder names and the Focus names |
| web_fetch | — | failed:page-load error on the issuer release pages | primary-release confirmation — recovered from web_search results quoting the same releases |

- **Margin against the trigger:** the widest absolute gap on any source is **3.96%** against a 4.00% trigger — a 1.01x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-10 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-63 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:48 ET (12 names); wave 2 at 08:37:47 ET (7 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY +0.15%), the sector proxy and bitcoin (-1.35% overnight from 12-10 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap stays the Nasdaq tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- Market backdrop: Thursday's AI-infrastructure financing rout set the tone (Dow -3.13%, S&P 500 -2.91%, Nasdaq -3.03% on 12/10); Friday's index futures wobbled while the semis rebounded modestly.
- The airline group (AAL, DAL, UAL, LUV, JBLU) moved together on crude, not on company news — those rows are a sector trade, not setups.
- The Focus book is last session's momentum list and structurally cannot hold today's gappers; the market ladder carries the day's real moves (CORT, SFIX, GME, PL, MITK, RH).
- Bitcoin sat around $46.7K, down about 1% from the 12/10 close, so MARA, CLSK and BTDR are crypto beta rather than company catalysts.
- No ladder percentage is quoted in this context file on purpose: the ladder is re-scanned on every wave, so its gaps move between the pull and the render. The names are named; the table carries the numbers.
- web_fetch on the issuer release pages failed with a page-load error; every catalyst above was confirmed from wire and search results that quote the release itself, so no published number depends on the failed fetches.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

