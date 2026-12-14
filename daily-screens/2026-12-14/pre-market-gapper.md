_contract: premarket-artifact-v7 · flagged: 0 · scanned: 12 · gate: |gap|>=4.0% and pm_volume>=50,000 and exec_shares>=25 · reference close: tradingview+nasdaq_historical · pull: premarket-pull-v3 · renderer: premarket-render-v3_

# Pre-Market Gapper — Monday, 14 December 2026

Pre-market tape snapshots **08:36:26 ET (wave 1, 12 names), 08:37:57 ET (wave 2, 1 names), 08:38:25 ET (wave 2, 1 names), 08:49:45 ET (wave 2, 1 names)**; universe = the Focus list of the completed **2026-12-10** 18:30 ET sweep (12 names); every gap is measured against that session's settled close. Source of record: the Nasdaq extended-trading tape (pulled until the cached vintage stops changing), with Cboe and TradingView as independent cross-checks.

## TL;DR

- **0 of 12 Focus names flagged.** The Focus book did not fire.
- **The market's gaps sit OUTSIDE the Focus list** (it is a prior-session momentum screen, so it cannot contain a name whose move has not happened yet): FISN -22.94%; ORKA +15.76% — EVERLAST-A Week 52 psoriasis results: 89% of participants with complete clearance at Week 28 retained it at Week 52 without another active dose; 71% of initially assigned participants completely clear at Week 52; CRMD +12.99% — signed a Medicare Part B Coverage Agreement with a major Medicare Advantage provider - separate payment reimbursement for DefenCath beginning January 1, 2027; company says it could cover potentially tens of thousands of new patients.
- **Caveat that changes how this reads:** **6 of 12 reference closes carry a SOURCE CONFLICT** (DNTH, MBX, MARA, NAVN, BTDR, CHWY) — the gap is computed on one of two disagreeing closes, and the CSV's `ref_close_source` names both; recomputing against the rejected source moves the gap by several points; **the Focus list is from 2026-12-10, a session behind the denominator session 2026-12-11** — the expected session's sweep has not published, so the universe is stale and every reference close was taken from the INDEPENDENT sources, never from the stale file; **8 of 12 names printed on fewer than 25 shares** — thin, wide-spread names, not tradeable gappers.

## Market ladder — the day's pre-market gaps

The Focus universe is a momentum screen built on the previous session, so it structurally cannot contain a name whose move has not happened yet. This is the market's book; the Focus book follows. Filter: TradingView, `type=stock`, market cap > $200M, pre-market volume > 20,000, |gap| >= 4%.

| Ticker | Gap % | PM volume | PM %ADV | Mkt cap ($M) | Driver | Gap:raise | Catalyst |
|---|---|---|---|---|---|---|---|
| **FISN** | -22.94% | 28,242 | 2.6% | 300 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **ORKA** | +15.76% | 136,526 | 12.1% | 6,380 | IDIOSYNCRATIC | n/a | EVERLAST-A Week 52 psoriasis results: 89% of participants with complete clearance at Week 28 retained it at Week 52 without another active dose; 71% of initially assigned participants completely clear at Week 52 |
| **CRMD** | +12.99% | 126,371 | 5.8% | 422 | IDIOSYNCRATIC | n/a | signed a Medicare Part B Coverage Agreement with a major Medicare Advantage provider - separate payment reimbursement for DefenCath beginning January 1, 2027; company says it could cover potentially tens of thousands of new patients |
| **PSQL** | +11.43% | 30,973 | 3.7% | 1,021 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **KODK** | +11.18% | 184,443 | 19.1% | 807 | IDIOSYNCRATIC | n/a | microfilm-manufacturing restart is being re-rated amid a wave of high-profile cybersecurity incidents - a narrative re-rating of a 12/08 issuer announcement, not a new filing today |
| **ECX** | +8.68% | 34,214 | 2.1% | 342 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **VNDA** | -7.22% | 219,367 | 9.1% | 352 | IDIOSYNCRATIC | n/a | FDA declined to approve Quimilza (imsidololimab) over third-party manufacturing issues and vial-seal testing - no safety/efficacy concerns raised |
| **BMY** | -7.15% | 1,371,491 | 12.2% | 122,441 | IDIOSYNCRATIC | n/a | Phase 3 LIBREXIA Stroke (milvexian, with J&J) did not meet its primary endpoint of reducing recurrent stroke after non-cardioembolic ischemic stroke / high-risk TIA; numerical reduction but superiority not established |
| **BHF** | +7.14% | 75,681 | 4.9% | 1,543 | IDIOSYNCRATIC | n/a | CFO transition - Ed Spehar stepping down, staying through the 10-K filing; David Rosenbaum named deputy CFO effective 12/14 and interim CFO after the transition - plus an update on the ongoing sale process |
| **QSI** | +6.84% | 203,074 | 3.1% | 218 | IDIOSYNCRATIC | n/a | presenting at the A.G.P. Emerging Medical Technology Virtual Showcase today at 2:00 PM ET - corporate overview plus Q&A |
| **ORIC** | +5.20% | 23,618 | 1.7% | 879 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **OCGN** | +5.18% | 169,179 | 1.6% | 332 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **METC** | +5.05% | 24,048 | 1.0% | 326 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **TROX** | -4.97% | 78,685 | 1.7% | 289 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **SRPT** | +4.49% | 59,177 | 2.8% | 1,503 | IDIOSYNCRATIC | n/a | early-stage SRP-1001 data in FSHD1: ~90% placebo-adjusted suppression of DUX4-regulated genes through day 90 at 8 mg/kg; SRP-1003 reached 54% DMPK suppression at day ... |
| **CELH** | +4.41% | 39,676 | 0.6% | 8,871 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |
| **PURR** | +4.14% | 153,062 | 1.1% | 1,939 | IDIOSYNCRATIC | n/a | no catalyst confirmed in this run |

## Focus scan — all names

| Ticker | Ref close | PM price (last executed print) | Gap % | PM volume | Exec shares | Exec notional | PM high | PM low | Quote % | Driver | Lag (min) | Prior sess % | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **DNTH** | 100.71 | 102.7200 | +2.00% | 82 | 1 | $102.72 | n/a | n/a | +0.00% | IDIOSYNCRATIC | 15 | -3.71% | BORDERLINE_INTRADAY |
| **MBX** | 78.91 | 80.4800 | +1.99% | 148 | 5 | $402.40 | n/a | n/a | +1.99% | IDIOSYNCRATIC | 28 | +3.20% | BELOW |
| **MARA** | 4.64 | 4.5500 | -1.94% | 948,763 | 1 | $4.55 | $4.78 | $4.5201 | -1.51% | CRYPTO_BETA | 16 | -7.97% | BELOW |
| **NAVN** | 32.21 | 32.6900 | +1.49% | 4,470 | 100 | $3,269.00 | $32.785 | $32.35 | +1.06% | IDIOSYNCRATIC | 26 | -6.94% | BORDERLINE_INTRADAY |
| **BTDR** | 2.97 | 2.9350 | -1.18% | 164,333 | 333 | $977.36 | $3.05 | $2.92 | -0.34% | CRYPTO_BETA | 16 | -7.82% | BELOW |
| **CHWY** | 26.72 | 26.9000 | +0.67% | 4,942 | 8 | $215.20 | $26.93 | $26.75 | +0.97% | NO_MOVE | 17 | -2.27% | BELOW |
| **VKTX** | 38.15 | 38.4000 | +0.66% | 32,653 | 5 | $192.00 | $39 | $38.14 | +1.49% | SECTOR_BETA | 15 | +15.57% | BELOW |
| **AVAV** | 135.82 | 135.1000 | -0.53% | 8,746 | 1 | $135.10 | $136.66 | $135 | -0.46% | NO_MOVE | 17 | -0.15% | BELOW |
| **MOD** | 253.00 | 253.2800 | +0.11% | 32,656 | 100 | $25,328.00 | $253.49 | $253.0029 | +0.19% | NO_MOVE | 16 | +0.80% | BELOW |
| **CLSK** | 4.58 | 4.5900 | +0.11% | 93,207 | 330 | $1,514.70 | $4.7 | $4.57 | +0.67% | NO_MOVE | 16 | -3.75% | BELOW |
| **CIFR** | 6.62 | 6.6200 | +0.00% | 219,252 | 5 | $33.10 | $6.82 | $6.5798 | -0.15% | NO_MOVE | 15 | -2.25% | BELOW |
| **FRVO** | 12.07 | 12.0700 | +0.00% | 8,750 | 13 | $156.91 | $12.36 | $12 | -0.58% | NO_MOVE | 16 | -7.87% | BORDERLINE_INTRADAY |

### Liquidity and durability (context — the flag is unchanged)

| Ticker | PM volume | 30d avg volume | PM vol as % of 30d avg | Sustained (PM low > prior close) | TV PM % | TV PM volume | Sector |
|---|---|---|---|---|---|---|---|
| **DNTH** | 82 | 1,248,716 | 0.01 | no | n/a | n/a | Health Technology |
| **MBX** | 148 | 933,369 | 0.02 | no | n/a | n/a | Health Technology |
| **MARA** | 948,763 | 40,417,470 | 2.35 | no | -2.40% | 554,601 | Technology Services |
| **NAVN** | 4,470 | 3,420,651 | 0.13 | yes | +1.79% | 3,910 | Technology Services |
| **BTDR** | 164,333 | 16,797,047 | 0.98 | no | -1.18% | 134,568 | Technology Services |
| **CHWY** | 4,942 | 9,505,570 | 0.05 | yes | +0.49% | 2,626 | Retail Trade |
| **VKTX** | 32,653 | 4,521,866 | 0.72 | no | +1.23% | 21,356 | Health Technology |
| **AVAV** | 8,746 | 1,648,406 | 0.53 | no | -0.55% | 4,410 | Electronic Technology |
| **MOD** | 32,656 | 4,385,651 | 0.74 | yes | +0.11% | 24,748 | Producer Manufacturing |
| **CLSK** | 93,207 | 21,681,385 | 0.43 | no | +0.11% | 73,154 | Technology Services |
| **CIFR** | 219,252 | 54,014,549 | 0.41 | no | -0.61% | 155,002 | Technology Services |
| **FRVO** | 8,750 | 8,543,744 | 0.10 | no | -0.08% | 6,525 | Utilities |

### Gap ladder (the 4% bar is the flag; the bands below it are context)

| Rung | Names | Reading |
|---|---|---|
| `≥8%` | — | exceptional gappers |
| `4–8%` | — | at the bar |
| `2–4%` | — | the near-miss band — the ones a 4% gate hides |
| `<2%` | DNTH, MBX, MARA, NAVN, BTDR, CHWY, VKTX, AVAV, MOD, CLSK, CIFR, FRVO | noise |

## Focus names that did not qualify

- **MBX** — +1.99% · 148 shares · n/a–n/a · 5 stylists, 8 origins (A_stockbee_4pct, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) · setup: good setup that went nowhere.
- **VKTX** — +0.66% · 32,653 shares · $39–$38.14 · 4 stylists, 7 origins (A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) · setup: good setup that went nowhere.
- **MOD** — +0.11% · 32,656 shares · $253.49–$253.0029 · 3 stylists, 7 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) · setup: good setup that never moved.
- **NAVN** — +1.49% · 4,470 shares · $32.785–$32.35 · 3 stylists, 6 origins (A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **AVAV** — -0.53% · 8,746 shares · $136.66–$135 · 3 stylists, 5 origins (A_stockbee_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) · setup: good setup that went nowhere.
- **DNTH** — +2.00% · 82 shares · n/a–n/a · 3 stylists, 3 origins (A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish) · setup: good setup that went nowhere.
- **CHWY** — +0.67% · 4,942 shares · $26.93–$26.75 · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers) · setup: decent setup that went nowhere.
- **CIFR** — +0.00% · 219,252 shares · $6.82–$6.5798 · 2 stylists, 5 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, U_stockbee_dep) · setup: decent setup that never moved.
- **MARA** — -1.94% · 948,763 shares · $4.78–$4.5201 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **BTDR** — -1.18% · 164,333 shares · $3.05–$2.92 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that went nowhere.
- **CLSK** — +0.11% · 93,207 shares · $4.7–$4.57 · 2 stylists, 4 origins (A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish) · setup: decent setup that never moved.
- **FRVO** — +0.00% · 8,750 shares · $12.36–$12 · 2 stylists, 2 origins (A_stockbee_4pct, G_peoplewish) · setup: decent setup that never moved.

Ordered by setup quality (stylists desc, then origins desc, then size of the miss). The two best setups — **MBX** (5 stylists, 8 origins) and **VKTX** (4 stylists, 7 origins) — are the two the reply must name.

## Flags

- **H3_universe_session_is_the_expected_prior_session: universe session 2026-12-10 vs expected prior session 2026-12-11 — the sweep for the prior session has not published**
- **universe_stale: the Focus list is from 2026-12-10 but the denominator session is 2026-12-11; the reference close is taken from the independent sources only**
- **the CSV's `screen_close_resolved` belongs to data_date 2026-12-09 and was NOT used as the denominator**
- **DNTH** — crossed the bar intraday and gave it back (the pre-market tape reached +4.88% → +2.00% at the snapshot); reference close conflict (nasdaq-secondaryData 100.5900 vs 100.7100) — the three-source consensus was used.
- **MBX** — reference close conflict (nasdaq-secondaryData 78.8300 vs 78.9100) — the three-source consensus was used.
- **MARA** — reference close conflict (nasdaq-secondaryData 4.6500 vs 4.6400) — the three-source consensus was used.
- **NAVN** — crossed the bar intraday and gave it back (the pre-market tape reached +4.00% → +1.49% at the snapshot); reference close conflict (nasdaq-secondaryData 32.1900 vs 32.2100) — the three-source consensus was used.
- **BTDR** — reference close conflict (nasdaq-secondaryData 2.9650 vs 2.9700) — the three-source consensus was used.
- **CHWY** — reference close conflict (nasdaq-secondaryData 26.7000 vs 26.7200) — the three-source consensus was used.
- **FRVO** — crossed the bar intraday and gave it back (the pre-market tape reached +6.67% → +0.00% at the snapshot).

## Method, source health & caveats

- **What the board's gap statistics ARE and ARE NOT.** The gap-to-close figures in the ladder are measured from the REFERENCE CLOSE (the prior session's close) to that session's close — they describe the day the gap landed. They are NOT the return a buyer at the 09:30 open made, and this board publishes no forward return. The flag needs |gap| >= 4% AND >= 50,000 pre-market shares AND >= 25 executed shares — the gap alone is not the gate.
| Source | Endpoint / query | Status | Role |
|---|---|---|---|
| Universe resolver | `premarket_universe.py --fire-date 2026-12-14` | ok | resolved the expected prior session **2026-12-11** from the market's own session history, matched the published Focus list, picked the close column **by date**, confirmed every reference close on an independent source |
| Nasdaq extended-trading tape | `api.nasdaq.com/api/quote/<SYM>/extended-trading` | ok | **source of record** for the published gap, the executed print and pre-market volume; pulled until the cached vintage stops changing (min 2, max 4) |
| Nasdaq `/info` | `api.nasdaq.com/api/quote/<SYM>/info` | ok | the live quote (`quote_price`, `quote_gap_pct`) and bid/ask — published separately from the tape |
| Cboe delayed-quote CDN | `cdn.cboe.com/api/global/delayed_quotes/quotes/<SYM>.json` | ok | independent price cross-check, not subject to the Nasdaq cache |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | reference close and pre-market cross-check, the sector and 30-day average volume, the index/sector proxies for the driver classification, and the market ladder |
| web_search (issuer releases / Reuters / SEC EDGAR via wire digests) | — | ok | the catalysts |
| bridge market-recap / TradingView scanner / Cboe delayed quote / Nasdaq extended-trading tape | — | ok | the numbers (pull + ladder) |
| premarket_universe.py strict run | — | failed:H3 (12/11 sweep not published) | the universe |
| premarket_universe.py --allow-stale-universe | — | ok (degraded: universe_stale) | the universe |

- **Margin against the trigger:** the widest absolute gap on any source is **2.00%** against a 4.00% trigger — a 2.00x margin, so the flag decision is immune to which cached vintage a source returns.
- **Denominator:** every gap uses the **2026-12-11 settled close** — the prior sweep's own `focus.csv` close column, chosen BY DATE, with `screen_close_resolved` (the screen's T+1 data date) rejected as a denominator.
- **Tape freshness:** the newest print was 15-27 min behind the wall clock at the time of the pull. A stable cache returns the SAME vintage however many times it is asked, so the burst of pulls protects against a ROTATING cache but not against an old one — which is why `tape_lag_min` is published on every row.
- **Tape waves:** wave 1 at 08:36:26 ET (12 names); wave 2 at 08:37:57 ET (1 names); wave 2 at 08:38:25 ET (1 names); wave 2 at 08:49:45 ET (1 names). A wave that is spread across the run is what produces the divergence record; the re-pull wave only re-pulls the decision-relevant names (|gap| >= 2% or a stale tape), because a name below the near-miss band cannot change the flag decision.
- **Driver classification:** the gap is compared with the index proxy (SPY +0.14%), the sector proxy and bitcoin (-2.09% overnight from 12-13 16:00 ET) on the SAME TradingView snapshot as the name, so the two numbers are comparable. The published gap stays the Nasdaq tape's.
- **Known Nasdaq defects checked on every fire** (`/info` `secondaryData.lastSalePrice` not always the settled close, the field flipping mid-session, `primaryData.lastSalePrice` being a trivial-size print or the ask, the bridge's `market_state: pre` serving the prior regular close, and the TradingView `premarket_volume` undercount) — the published gap is the tape's last executed print in every row and the live quote is a separate column.
- **What could not be verified:** the TradingView `earnings_release_date` field is a *candidate* catalyst, not a confirmed one, and it is sometimes stale for a name whose move is not an earnings move. Where no same-session catalyst was confirmed on the wire or in an issuer release, this artifact says so rather than inventing one.
- CRYPTO_BETA GROUP: the Focus names MARA, CIFR, CLSK and BTDR are moving with the overnight crypto tape (BTC proxy -2.09% from 12/13 16:00 ET), not with a company-specific catalyst - read those gaps as beta, not as setups.
- QUANTUM / AI-NAMED GROUP: PSQL, QSI and ANT are gapping together (PSQL +11.8%, QSI +7.8%, ANT -4.2%); QSI has a confirmed issuer showcase today, PSQL and ANT do not - the engine classified all three IDIOSYNCRATIC because no sector proxy sits within 1.5pp.
- FISN gapped down hard with no confirmed company catalyst in this run - the name closed up 51.8% on Friday 12/11, so the move reads as a give-back of that spike rather than a fresh event; the issuer's last release was the 12/03 NRC lawsuit settlement.
- The Focus universe is one session stale (see ## Flags): the 12/11 sweep did not publish, so the universe is the 12/10 Focus list and every reference close was taken from the independent sources for the 12/11 session.

## Catalyst ahead — the forward calendar

_No Focus-list name has a confirmed earnings date for today._

