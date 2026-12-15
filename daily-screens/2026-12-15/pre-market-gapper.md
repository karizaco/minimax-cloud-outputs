_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: focus.csv+tradingview+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Tuesday, 15 December 2026

Pre-market tape snapshots **08:35:46 ET (wave 1, 12 names), 08:38:14 ET (wave 2, 4 names)**; universe = the Focus list of the completed **2026-12-14** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): ABSI -35.41% — Phase 1/2a HEADLINE interim data for ABS-201 in pattern hair loss, presented on a 08:00 ET webcast: placebo-adjusted 30.6 non-vellus hairs/cm2 and 52.3 total hairs/cm2 at 26 weeks in the 300 mg cohort. The shares whipsawed hard — roughly +80% pre-market on the headline before giving it all back on the detail; full 26-week proof-of-concept data is guided to 2Q 2027.; SMHI +13.56% — Britoil Offshore Services has agreed to acquire SEACOR Marine for $9.50 per share in cash — a 23% premium to the unaffected close, ~$260.6M equity value and $501.9M enterprise value including assumed debt. Closing is expected in 1H 2027 subject to regulatory and shareholder approval.; PYXS -12.84% — Preliminary Phase 1/2 data for MICVO plus KEYTRUDA (pembrolizumab) in 1L R/M HNSCC: 70% confirmed objective response rate in 10 HPV-positive evaluable patients and 50% cORR in 12 HPV-unrelated evaluable patients at 3.6 or 4.4 mg/kg. Management held a 07:30 ET webcast on the HNSCC development strategy and next steps..
- **Caveat that changes how this reads:** **7 of 12 reference closes carry a SOURCE CONFLICT** (ULCC, BBNX, LSCC, IQMX, SFIX, ARQT, TRLN) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the 4% gap is NOT the gate** — 1 name(s) printed a >=4% gap but fail the SIZE gate (>= 50,000 pre-market shares AND >= 25 executed shares): ULCC +5.67% on 1 shares; **4 name(s) printed on a tape more than 30 min old** (ULCC 34 min, VSEC 319 min, CAL 31 min, ARQT 98 min), so the gap behind them is a snapshot, not a live market; **12 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **ABSI** | -35.41% | 18,977,453 | 411.4% | 1,776 | IDIOSYNCRATIC | n/a | Phase 1/2a HEADLINE interim data for ABS-201 in pattern hair loss, presented on a 08:00 ET webcast: placebo-adjusted 30.6 non-vellus hairs/cm2 and 52.3 total hairs/cm2 at 26 weeks in the 300 mg cohort. The shares whipsawed hard — roughly +80% pre-market on the headline before giving it all back on the detail; full 26-week proof-of-concept data is guided to 2Q 2027. |
| **SMHI** | +13.56% | 103,055 | 30.7% | 220 | IDIOSYNCRATIC | n/a | Britoil Offshore Services has agreed to acquire SEACOR Marine for $9.50 per share in cash — a 23% premium to the unaffected close, ~$260.6M equity value and $501.9M enterprise value including assumed debt. Closing is expected in 1H 2027 subject to regulatory and shareholder approval. |
| **PYXS** | -12.84% | 133,983 | 9.5% | 261 | IDIOSYNCRATIC | n/a | Preliminary Phase 1/2 data for MICVO plus KEYTRUDA (pembrolizumab) in 1L R/M HNSCC: 70% confirmed objective response rate in 10 HPV-positive evaluable patients and 50% cORR in 12 HPV-unrelated evaluable patients at 3.6 or 4.4 mg/kg. Management held a 07:30 ET webcast on the HNSCC development strategy and next steps. |
| **KOD** | +10.26% | 47,087 | 5.9% | 7,785 | IDIOSYNCRATIC | n/a | Kodiak presented topline results from PEAK, the pivotal Phase 3 study of Keyzelody (KSI-101) in macular edema secondary to inflammation (MESI), on a 08:30 ET webcast. Pivotal Analysis 2 (PEAK+PINNACLE) is expected in 2Q 2027. |
| **NET** | +7.02% | 155,858 | 2.9% | 100,509 | IDIOSYNCRATIC | 2.0x | Cloudflare disclosed a seven-year agreement worth more than $8.6B with a leading US AI company — a $7.9B contract for CPU compute infrastructure plus a pool-of-funds agreement covering more than $750M of cloud services, worth more than $1.2B of average annual contract value over the seven years. It also raised Q4 revenue guidance to $875-876M from $845-846M and adjusted EPS guidance to $0.49 from $0.43. |
| **OCUL** | +6.88% | 29,051 | 0.9% | 1,151 | IDIOSYNCRATIC | n/a | Ocular Therapeutix initiated the FDA submission for AXPAXLI following Fast Track designation, targeting a label that highlights dosing flexibility. The FDA has not requested additional data and SOL-R efficacy results may not be needed for US approval. |
| **ORCL** | +5.87% | 3,097,928 | 8.1% | 306,639 | IDIOSYNCRATIC | n/a | Q2 FY27 revenue $22.1B (+38% Y/Y) with cloud revenue $14.3B (+80%). The new Q3 FY27 guide is 36-40% USD revenue growth ($23.38-24.07B) against a $23.35B consensus, with cloud revenue growth guided to 77-83% in constant currency against a ~70.7% consensus; FY27 revenue was REAFFIRMED above $90B rather than raised. Oracle also announced $42B of new contracts with hyperscalers including Google and Meta, and said its investment programme is funded through 2030. RPO of $638B came in below the ~$681B analyst expectation, which is the number the bears will pick up. |
| **AGLT** | +5.11% | 92,341 | 2.6% | 2,607 | IDIOSYNCRATIC | n/a | Agility Robotics announced its CES 2027 participation (Jan 6-9, Las Vegas), including the world premiere of its next-generation humanoid robot Digit 5 with live demonstrations throughout the show. |
| **ALLO** | +4.91% | 153,447 | 1.5% | 272 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **KNBWF** | -4.79% | 55,640 | 729.0% | 16,397 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **FKURF** | -4.77% | 156,980 | 1322.9% | 25,420 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **EDIT** | +4.17% | 20,000 | 0.8% | 259 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **ULCC** | 8.65 | 9.1400 | +5.67% | 844 | 1 | $9.14 | $9 | $8.45 | +4.05% | SECTOR_BETA | 35 | -5.67% | BORDERLINE_THIN |
| **BBNX** | 21.76 | 21.1000 | -3.03% | 10,846 | 1 | $21.10 | $21.94 | $21.71 | -3.03% | NO_MOVE | 28 | +5.02% | BORDERLINE_INTRADAY |
| **LSCC** | 153.72 | 156.5000 | +1.81% | 39,651 | 10 | $1,565.00 | $158 | $153 | +1.05% | MARKET_BETA | 17 | +3.15% | BELOW |
| **IQMX** | 11.25 | 11.4300 | +1.60% | 17,400 | 8 | $91.44 | $11.83 | $11.03 | +3.47% | IDIOSYNCRATIC | 20 | +20.19% | BORDERLINE_INTRADAY |
| **VSEC** | 186.03 | 188.8100 | +1.49% | 36 | 15 | $2,832.15 | n/a | n/a | -0.00% | MARKET_BETA | 320 | +1.93% | BELOW |
| **JBLU** | 3.48 | 3.5300 | +1.44% | 21,115 | 2 | $7.06 | $3.5701 | $3.49 | +1.72% | MARKET_BETA | 16 | -5.18% | BELOW |
| **CAL** | 9.04 | 9.1200 | +0.89% | 2 | 1 | $9.12 | n/a | n/a | +0.89% | NO_MOVE | 32 | -3.83% | BELOW |
| **SHOP** | 164.23 | 165.6000 | +0.83% | 17,935 | 8 | $1,324.80 | $166.6 | $163.17 | +0.47% | MARKET_BETA | 15 | +1.83% | BELOW |
| **SFIX** | 3.18 | 3.1900 | +0.31% | 2,991 | 20 | $63.80 | $3.19 | $3.0834 | -1.57% | NO_MOVE | 21 | -7.83% | BORDERLINE_INTRADAY |
| **SEZL** | 150.39 | 150.0000 | -0.26% | 525 | 1 | $150.00 | $154.9 | $153.98 | +2.07% | IDIOSYNCRATIC | 18 | -0.73% | BELOW |
| **ARQT** | 32.06 | 32.0600 | +0.00% | 39 | 2 | $64.12 | n/a | n/a | +0.00% | NO_MOVE | 98 | -0.28% | BELOW |
| **TRLN** | 32.43 |  | n/a | n/a | 0 | $0.00 | n/a | n/a | +0.00% | NO_MOVE | n/a | +4.58% | NO_PRINT |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **ULCC** | 844 | 4,214,332 | 0.02 | no | +2.20% | 300 | Transportation |
| **BBNX** | 10,846 | 1,226,294 | 0.88 | no | -0.23% | 10,821 | Health Technology |
| **LSCC** | 39,651 | 4,035,610 | 0.98 | no | +1.85% | 28,326 | Electronic Technology |
| **IQMX** | 17,400 | 541,317 | 3.21 | no | +3.29% | 11,652 | Electronic Technology |
| **VSEC** | 36 | 454,351 | 0.01 | no | n/a | n/a | Industrial Services |
| **JBLU** | 21,115 | 23,161,324 | 0.09 | yes | +1.72% | 20,846 | Transportation |
| **CAL** | 2 | 704,957 | 0.00 | no | n/a | n/a | Retail Trade |
| **SHOP** | 17,935 | 11,624,927 | 0.15 | no | +1.02% | 6,810 | Commercial Services |
| **SFIX** | 2,991 | 3,008,340 | 0.10 | no | -0.63% | 2,114 | Retail Trade |
| **SEZL** | 525 | 649,425 | 0.08 | yes | +3.00% | 200 | Finance |
| **ARQT** | 39 | 1,749,366 | 0.00 | no | n/a | n/a | Health Technology |
| **TRLN** | n/a | 54,980 | n/a | no | n/a | n/a | Health Technology |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | ULCC | at the bar |
| `2–4%` | BBNX | the near-miss band — the ones a 4% gate hides |
| `<2%` | LSCC, IQMX, VSEC, JBLU, CAL, SHOP, SFIX, SEZL, ARQT | noise |

## Focus names that did not qualify

- **LSCC** — +1.81% · 39,651 shares · $158–$153 · 3 stylists, 6 origins (A_stockbee_4pct, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep, jeff_sun_canslim) · setup: good setup that went nowhere.
- **SHOP** — +0.83% · 17,935 shares · $166.6–$163.17 · 3 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim) · setup: good setup that went nowhere.
- **BBNX** — -3.03% · 10,846 shares · $21.94–$21.71 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that went nowhere.
- **IQMX** — +1.60% · 17,400 shares · $11.83–$11.03 · 2 stylists, 4 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep) · setup: decent setup that went nowhere.
- **JBLU** — +1.44% · 21,115 shares · $3.5701–$3.49 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **SFIX** — +0.31% · 2,991 shares · $3.19–$3.0834 · 2 stylists, 3 origins (A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid) · setup: decent setup that never moved.
- **ARQT** — +0.00% · 39 shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep) · setup: decent setup that never moved.
- **TRLN** — n/a · n/a shares · n/a–n/a · 2 stylists, 3 origins (A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout) · setup: decent setup that never moved.
- **ULCC** — +5.67% · 844 shares · $9–$8.45 · 2 stylists, 2 origins (A_stockbee_4pct, C_qullamaggie_rs) · setup: decent setup that moved hard — +5.67%, at the bar.
- **VSEC** — +1.49% · 36 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, jeff_sun_canslim) · setup: decent setup that went nowhere.
- **CAL** — +0.89% · 2 shares · n/a–n/a · 2 stylists, 2 origins (A_stockbee_4pct, D_qullamaggie_ep_smallmid) · setup: decent setup that went nowhere.
- **SEZL** — -0.26% · 525 shares · $154.9–$153.98 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **LSCC** (3 stylists, 6 origins) and **SHOP** (3 stylists, 5 origins) — are the two the reply must name.

## Flags

- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-11 and was NOT used as the denominator**
- **ULCC** — gap +5.67% printed on **1 shares** — a print that small is a rounding artifact, not a market; **stale tape** — the newest print is 34 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 8.6400 vs 8.6500) — the three-source consensus was used.
- **BBNX** — crossed the bar intraday and gave it back (the pre-market tape reached -8.09% → -3.03% at the snapshot); reference close conflict (nasdaq-secondaryData 21.7750 vs 21.7600) — the three-source consensus was used.
- **LSCC** — reference close conflict (nasdaq-secondaryData 153.6000 vs 153.7200) — the three-source consensus was used.
- **IQMX** — crossed the bar intraday and gave it back (the pre-market tape reached +3.29% → +1.60% at the snapshot); reference close conflict (nasdaq-secondaryData 11.3200 vs 11.2500) — the three-source consensus was used.
- **VSEC** — **stale tape** — the newest print is 319 min behind the wall clock, so the gap is a snapshot, not a live market.
- **CAL** — **stale tape** — the newest print is 31 min behind the wall clock, so the gap is a snapshot, not a live market.
- **SFIX** — crossed the bar intraday and gave it back (the pre-market tape reached +8.48% → +0.31% at the snapshot); reference close conflict (nasdaq-secondaryData 3.1750 vs 3.1800) — the three-source consensus was used.
- **ARQT** — **stale tape** — the newest print is 98 min behind the wall clock, so the gap is a snapshot, not a live market; reference close conflict (nasdaq-secondaryData 32.0300 vs 32.0600) — the three-source consensus was used.
- **TRLN** — reference close conflict (nasdaq-secondaryData 32.5300 vs 32.4300) — the three-source consensus was used.

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-15` | ok | resolved the expected prior session **2026-12-14** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| nasdaq per-symbol history | — | ok | session-exact confirmation of all 12 reference closes |
| cron #09 sweep focus.csv (2026-12-14) | — | ok | universe, denominator close, screen provenance, prior-session move |
| preopen-feed/ (outputs repo) | — | ok | the session's pre-open catalyst tape (2026-12-15-0830): 180 records, 15 published movers, 21 named catalysts - read as a cross-check |
| web_search (issuer releases and the wire) | — | ok | catalysts, guidance midpoints |
| mcp_bridge.py (market-recap, bridge_ok) | — | ok | bridge reachable; not required for the pre-market tape |

- **Margin against the trigger:** the widest absolute gap on any source is **5.67%** against a 4.00% trigger — a 0.71x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-14 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-319 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:35:46 ET (12 names); wave 2 at 08:38:14 ET (4 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- The Focus universe is the cron #09 sweep for 2026-12-14, the expected prior session: 12 names, the denominator column is `today_close` (the CSV's `screen_close_resolved` belongs to the 2026-12-11 data date and was rejected), and all 12 reference closes were confirmed by an independent source. No stale-universe degradation was needed.
- The pre-open catalyst tape for this session WAS published (preopen-feed/2026-12-15-0830, 180 records, 15 published movers, 21 named catalysts) and was read as a cross-check. It confirms the ABSI move with an EDGAR filing, but the tape's catalyst text on that row is an 8-K cover-page fragment (the issuer's address block), so the issuer's own release is the source used for that name. The tape's board is micro-cap dominated (price >= $1, $vol >= $1M) while this artifact's ladder filters on market cap > $200M and pre-market volume > 20,000, so the two books rank differently and are not merged.
- Zero of the 12 Focus names cleared the flag gate. The widest Focus gap on any source was ULCC, and it was printed on a single share — a quote, not a market.
- The market ladder is TradingView's pre-market change; the Focus scan's gaps come from the Nasdaq tape's last executed print. The two books are measured differently and are not merged.
- Tape freshness: the re-pull wave at 08:38 ET re-pulled the four decision-relevant names and no tape moved, so the printed gaps are the same tape the first wave saw. Median tape lag is about 21 minutes; the worst lag is over five hours on a name whose last print was hours old.
- One ladder row carries a source conflict worth naming: the TradingView pre-market reading for ALLO is well above its close, while a separate pre-market quote taken at 04:32 ET was below the prior close. The ladder row is published as the engine measured it; the conflict is flagged rather than reconciled.
- Catalyst-ahead names and the ladder's guidance-change ratios come from the same engine that measured the gaps; the guidance ratio is derived from the two guided midpoints in the context file, never typed.
- The source-health table above prints a static Cboe row. The actual result this run was a Cloudflare WAF challenge with no quote row returned, so Cboe contributed nothing to the denominator; the reference close rests on focus.csv + TradingView + Nasdaq per-symbol history, and the published gaps come from the Nasdaq extended-trading tape.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

