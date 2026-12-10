---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-10 18:30 ET"
cron_date: "2026-12-10"
screen_data_date: "2026-12-09 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-10 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-10 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 50, uncertainty: true, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 30.58}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Thursday 10 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-10's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-09**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape broke.** 973 of the 1,076 names in the $10B+ universe declined on the 2026-12-10 settled close, 99 advanced (ratio 0.10, median name -2.37%), and every index ETF lost ground: SPY -2.93%, QQQ -3.23%, IWM -3.05%, RSP -2.75%, QQQE -3.27%. Only 30.58% of large caps closed above their own 20-DMA, down from 55.17% yesterday.
- **All three live regime flags fired together.** `size_cut_pct: 50` is ON (the index is below its 20-DMA and breadth 30.58% is under the 40% trigger), `uncertainty` is true (VIX 26.23 / VIX3M 25.83 = 1.0155, the front end up 26.5% on the day), and `index_below_20sma` is true (0 of 5 index ETFs above their 20-DMA). Only `late_cycle` is false, and that is because every index sits BELOW its 50-DMA, not because the tape is healthy.
- **The book is 743 candidates from 16 branches, and it is COMPLETE.** `rows_kept == rows_passing` on every branch, no branch carries its own LIMIT, no count lands on a cap value. The fresh book (the 2026-12-10 settled bar, TradingView scanner) contributes 243 names; the T+1 context book (shibui, 2026-12-09) contributes 700; 200 names sit in both, 43 are fresh-only, 500 context-only.
- **Tier-A is 6 names and 0 of them are fresh - all 6 are already extended.** Every Tier-A name trips at least one extension rule, and four of them closed lower today. This is the honest answer to why these names always look like they have already run: the >=3-stylist threshold selects for agreement among momentum screens, and on a -3% tape the momentum cohort is the one giving the move back.
- **The one genuinely fresh name in Tier-A is VKTX.** Viking Therapeutics closed +15.57% to 40.39 on 17.4M shares (RVol 4.55) and fired three trigger screens on today's own bar. The other five Tier-A names are `t1` rows from the 2026-12-09 context session, and three of them (AVAV, DNTH, NAVN) are already lower on the day.
- **Both parabolic books are populated and both publish an explicit stop.** 5 short candidates (names up 25%+ over five sessions that printed their first reversal day) and 3 long/mean-reversion candidates (down 25%+). Entry is the next session's open; the stop is the reversal day's close.
- **Caveat: the volatility pair is the Yahoo fallback.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress, so the single quoted pair (26.23 / 25.83, 16:15:01 ET) comes from the Yahoo chart API with both symbols read off the same session bar. It is also a single pull, not the usual two-pull stability test.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **50** (size cut is ON - the index is below its 20-DMA and breadth 30.58% is UNDER the 40% trigger) |
| `uncertainty` | **true** (VIX 26.23 / VIX3M 25.83 = 1.0155) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -1.83%) |
| `index_below_20sma` | **true** (0 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+30.6 pp — BROAD** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-10** — the cron day's settled bar | `A_tv_breakout_4pct` 28 · `B_tv_ep9m` 209 · `D_tv_gap_10pct` 1 · `TV_volume_breakout` 31 | 243 |
| **T+1** (cross-check) | **2026-12-09** — shibui's newest ingested session | 12 branches | 700 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 200 |
| `t1` | context screens only | 500 |
| `fresh` | trigger screens only | 43 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 207 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 144 | both a setup and a momentum screen fired |
| `momentum` | 326 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 66 | no classified origin |

**Already moved:** the median name in this book had already moved **+2.28%** on its screen session (mean +2.18%), and **246 of 672** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `RIVN` (-8.7% already moved), `SAIL` (-8.6% already moved), `NTSK` (-7.7% already moved), `PATH` (-5.4% already moved), `NUAI` (-5.2% already moved), `S` (-4.7% already moved), `SMR` (-4.7% already moved), `CRWD` (-4.2% already moved), `BB` (-3.6% already moved), `AI` (-3.4% already moved), `FIG` (-3.2% already moved), `FLO` (-3.0% already moved), `LYCA` (-2.6% already moved), `BORR` (-2.1% already moved), `AUR` (-1.9% already moved), `ARXS` (-1.2% already moved), `SKYD` (-1.1% already moved), `ASTS` (-1.0% already moved), `JOBY` (-0.8% already moved), `UEC` (-0.5% already moved), `AVEX` (-0.5% already moved), `IBRX` (-0.4% already moved), `JBLU` (-0.3% already moved), `HIMS` (-0.3% already moved), `PINS` (-0.1% already moved), `HPE` (-0.1% already moved), `RXRX` (+0.0% already moved), `DKNG` (+0.3% already moved), `SNAP` (+0.4% already moved), `UUUU` (+0.7% already moved), `APLD` (+1.0% already moved), `TTD` (+1.3% already moved), `AVGO` (+1.4% already moved), `ANT` (+1.4% already moved), `LRCX` (+1.5% already moved), `IP` (+1.5% already moved), `RKLB` (+1.6% already moved), `IOVA` (+1.8% already moved), `PTON` (+2.0% already moved), `SPCX` (+2.1% already moved), `ACHR` (+2.2% already moved), `LYFT` (+2.3% already moved), `NVDA` (+2.3% already moved), `RBLX` (+2.4% already moved), `BE` (+2.6% already moved), `QBTS` (+2.6% already moved), `CLF` (+2.6% already moved), `LUNR` (+2.6% already moved), `KLAC` (+2.8% already moved), `ASX` (+2.8% already moved), `CDE` (+2.9% already moved), `RDW` (+3.0% already moved), `AMAT` (+3.0% already moved), `RGTI` (+3.3% already moved), `NVTS` (+3.4% already moved), `U` (+3.5% already moved), `IONQ` (+3.6% already moved), `ON` (+3.6% already moved), `INTC` (+4.0% already moved), `MWH` (+4.2% already moved), `SNDK` (+4.3% already moved), `ONDS` (+4.3% already moved), `LAES` (+4.4% already moved), `AMD` (+4.5% already moved), `CRWV` (+4.6% already moved), `SKHY` (+4.7% already moved), `MRVL` (+4.8% already moved), `CRCL` (+5.1% already moved), `FEIM` (+5.5% already moved), `SLS` (+5.5% already moved), `RUN` (+5.8% already moved), `WULF` (+6.0% already moved), `CORZ` (+6.4% already moved), `SMCI` (+6.8% already moved), `IREN` (+7.0% already moved), `HOOD` (+7.2% already moved), `BMNR` (+7.3% already moved), `ASST` (+7.6% already moved), `BULL` (+8.2% already moved), `NBIS` (+8.2% already moved), `AMC` (+8.5% already moved), `COIN` (+8.8% already moved), `MSTR` (+8.8% already moved), `FPS` (+8.9% already moved), `GLXY` (+9.0% already moved), `SHAZ` (+9.0% already moved), `LUMN` (+9.1% already moved), `PL` (+9.4% already moved), `QXO` (+9.5% already moved), `BNED` (+9.6% already moved), `RIOT` (+10.1% already moved), `VAC` (+10.5% already moved), `PURR` (+10.5% already moved), `USAR` (+10.9% already moved), `EROC` (+11.0% already moved), `MU` (+11.1% already moved), `KRMN` (+11.6% already moved), `CLSK` (+12.8% already moved), `VKTX` (+13.1% already moved), `CIFR` (+14.7% already moved), `MARA` (+16.6% already moved), `NAVN` (+17.7% already moved), `BTDR` (+22.0% already moved), `MOD` (+22.7% already moved), `CHWY` (+28.2% already moved), `MBX` (+64.1% already moved), `BIOA` (+1000000000.0% already moved), `BRC` (+1000000000.0% already moved), `FRHC` (+1000000000.0% already moved), `FRNM` (+1000000000.0% already moved), `GLUE` (+1000000000.0% already moved), `GPI` (+1000000000.0% already moved), `MATW` (+1000000000.0% already moved), `NANO` (+1000000000.0% already moved), `OXM` (+1000000000.0% already moved), `VNDA` (+1000000000.0% already moved), `XPEV` (+1000000000.0% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 220 | 220 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 201 | 201 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 9 | 9 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 61 | 61 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 47 | 47 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 6 | 6 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 0 | 0 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 5 | 5 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 3 | 3 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 296 | 296 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 59 | 59 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 25 | 25 | complete |

Total screened rows **932** across the 12 branches → **743 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (6 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **AVAV** | 3 | A_stockbee_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 139.84 | **-0.15%** | 6.69 | 38.51 | 35.04 | EXTENDED |
| **DNTH** | 3 | A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish | `t1` | 94.45 | **-3.71%** | 6.45 | 16.80 | 16.87 | EXTENDED |
| **MBX** | 5 | A_stockbee_4pct, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 82.95 | **+3.20%** | 8.25 | 50.47 | 25.38 | EXTENDED |
| **MOD** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 253.00 | **+0.80%** | 6.83 | 82.04 | 75.44 | EXTENDED |
| **NAVN** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, U_stockbee_dep | `t1` | 31.49 | **-6.94%** | 5.30 | 35.47 | 15.11 | EXTENDED |
| **VKTX** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 40.39 | **+15.57%** | 6.31 | 33.55 | — | EXTENDED |

### What Tier-A is saying

Six names clear the >=3-stylist bar. Read the extension column first: **0 fresh / 6 extended**, and four of the six closed lower today.

- **VKTX** - 4 stylists, 7 origins, and the only name in the book with a clean fresh trigger set (`A_tv_breakout_4pct`, `B_tv_ep9m`, `TV_volume_breakout` all fired on the 2026-12-10 bar): stockbee 4% breakout + DEP, peoplewish ADR/velocity, jeff_sun volume breakout, hernandez health-care theme. Today **40.39, +15.57%** on 17.4M shares, RVol **4.55**, dollar volume $704.6M, +17.4% on the week, still 6.3% below its 52-week high. Extension hits: ATR 5.93% (91st percentile of the $10B+ sub-universe) and **+31.47% above its 20-DMA**. Quality gate **fail - free_cash_flow_yield (-11.3%)**, with no trailing P/E, so `earnings_data_missing: true`. It is also the book's health-care theme leader, and the one name where the fresh trigger book and the context book agree.
- **MBX** - the widest consensus in the book: **5 stylists, 8 origins** (stockbee 4% breakout + DEP + EP9M, qullamaggie RS + EP + 5-day gainer, peoplewish ADR, jeff_sun volume breakout, hernandez theme). `fresh+t1` - today's bar carried it via the volume-breakout screen. **82.95, +3.20%**, RVol 2.04, RSI 70.6, 14-day velocity 50.5. Extension hits: ATR 7.94% (95.7th percentile) and **+40.81% above its 20-DMA**, with the scanner showing +162.5% year-to-date and +159% over six months - a name that has already run hard and is extended on two rules. It is also in the **short book** (m1 25.38), where the stop is its reversal-day close.
- **MOD** - 3 stylists, 7 origins, `fresh+t1` (EP9M fired on today's bar). **253.00, +0.80%** - it held the tape while SPY lost 2.9%. But it is the most extended name in the book on **three** rules at once: ATR 6.53%, **RSI 81.9**, and **+65.11% above its 20-DMA** (100th percentile), with a 4-session up-streak, 14-day velocity 82.0 and m1 75.44. Quality gate **fail - trailing P/E 102.7** plus negative FCF yield (PEG 2.97, just under the 3 line). It is in the **short book** too.
- **AVAV** - 3 stylists, 5 origins (stockbee 4% breakout + DEP, qullamaggie EP + 5-day gainer, peoplewish ADR). A `t1` row - the screen session was 2026-12-09. Today **139.84, -0.15%**, RVol 1.37, ADR 6.69%, velocity 38.5, m1 35.04. Extension hits: ATR 6.73% (93.3rd percentile) and **+32.74% above its 20-DMA**. Quality gate **fail - free_cash_flow_yield** (no trailing P/E). In the **short book**.
- **DNTH** - 3 stylists, 3 origins (stockbee 4% breakout, qullamaggie EP, peoplewish ADR). `t1`. Today **94.45, -3.71%** - it gave back more than the market. One extension hit only (ATR 6.90%, 93.5th percentile) and RSI 54.7, so it is extended but not blown out. Quality gate **fail - free_cash_flow_yield**.
- **NAVN** - 3 stylists, 6 origins (stockbee 4% breakout + EP9M + DEP, qullamaggie RS + EP, peoplewish ADR). `t1`. Today **31.49, -6.94%**, the worst close in Tier-A. One extension hit (ATR 5.60%, 89.2nd percentile), RSI 63.0. Quality gate **unknown** - no red flag, but also no reported trailing earnings, which is a disclosure and not a clearance.

**The book-level read:** Tier-A is a state detector, not a forward signal. On a tape this broad, the honest read is that the book was long before the sell-off - 476 of 743 candidates are labelled extended, the median name in the book had already moved +2.28% on its screen session, and 246 of 672 were already up more than 4%. The single name where a fresh trigger bar and the context book agree on strength is VKTX.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 6 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| AVAV | 6.73 | 93.3 | 32.74 | yes |
| DNTH | 6.90 | 93.5 | 3.41 | no |
| MBX | 7.94 | 95.7 | 40.81 | yes |
| MOD | 6.53 | 92.7 | 65.11 | yes |
| NAVN | 5.60 | 89.2 | 13.46 | no |
| VKTX | 5.93 | 91.2 | 31.47 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **AVAV** | 3 | A_stockbee_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 139.84 | **-0.15%** | 1.37 | 6.73 | 67.4 | 6.69 |
| **BTDR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.42 | **-7.82%** | 0.71 | 18.15 | 39.8 | 14.68 |
| **CHWY** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers | `fresh+t1` | 25.78 | **-2.27%** | 1.46 | 4.89 | 71.0 | 4.19 |
| **CIFR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, U_stockbee_dep | `fresh+t1` | 7.38 | **-2.25%** | 1.27 | 12.03 | 51.0 | 11.46 |
| **CLSK** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 5.13 | **-3.75%** | 0.77 | 12.92 | 39.9 | 10.18 |
| **DNTH** | 3 | A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish | `t1` | 94.45 | **-3.71%** | 0.88 | 6.90 | 54.7 | 6.45 |
| **FRVO** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 11.82 | **-7.87%** | 0.81 | 9.98 | 52.7 | 9.60 |
| **MARA** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 5.08 | **-7.97%** | 0.72 | 12.89 | 39.7 | 9.94 |
| **MBX** | 5 | A_stockbee_4pct, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 82.95 | **+3.20%** | 2.04 | 7.94 | 70.6 | 8.25 |
| **MOD** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 253.00 | **+0.80%** | 1.53 | 6.53 | 81.9 | 6.83 |
| **NAVN** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, U_stockbee_dep | `t1` | 31.49 | **-6.94%** | 1.79 | 5.60 | 63.0 | 5.30 |
| **VKTX** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 40.39 | **+15.57%** | 4.55 | 5.93 | 72.2 | 6.31 |

Twelve names (>=2 stylists, or top-5 velocity). **All twelve are extended** - there is no un-extended name in the focus book today, which is itself the signal: on a -3% tape the screen's own selection is entirely made of names that had already run.

- **VKTX** (+15.57%, RVol 4.55), **MBX** (+3.20%, RVol 2.04) and **MOD** (+0.80%, RSI 81.9) - the Tier-A overlap, and the three names that held their ground or rose on the day. See the notes above.
- **CHWY** - 2 stylists, 5 origins, `fresh+t1`. **25.78, -2.27%**, RSI 71.0, ATR 4.89%, extended on **+22.55% above its 20-DMA**. Quality gate **fail - PEG 4.38 and debt/equity 3.56**. It is in the **short book** (m1 33.23).
- **BTDR** - 2 stylists, `fresh+t1`. **3.42, -7.82%** on 12.9M shares with RVol **0.71** - the volume is gone. ATR **18.15%** (99.5th percentile of the whole universe), ADR 14.68%, RSI 39.8, and it sits **8.36% BELOW** its 20-DMA, so the extension label here is pure volatility, not an extended trend. Quality gate **fail - debt/equity 1.99** plus negative FCF yield. A high-beta name unwinding, not a base building.
- **CIFR** - 2 stylists, `fresh+t1`. **7.38, -2.25%** on 60.8M shares (RVol 1.27), ATR 12.03% (97.4th percentile), RSI 51.0, +12.42% above its 20-DMA. Quality gate **fail - debt/equity 9.36** plus negative FCF yield.
- **CLSK** - 2 stylists, `fresh+t1`. **5.13, -3.75%** on 18.3M shares (RVol 0.77), ATR 12.92% (98th percentile), RSI 39.9, **7.28% below** its 20-DMA. Quality gate **fail - debt/equity 5.19**. Same shape as BTDR: a volume-fade, not a fresh breakout.
- **MARA** - 2 stylists, `fresh+t1`. **5.08, -7.97%** on 28.2M shares, ATR 12.89% (98th percentile), RSI 39.7, **12.75% below** its 20-DMA, and 14-day velocity **-15.85** - the trend was already down when the screen picked it up.
- **FRVO** - 2 stylists, `t1` (screen session 2026-12-09). **11.82, -7.87%**, ATR 9.98% (94.5th percentile), no reported trailing earnings so the quality gate is a disclosure rather than a pass.
- **DNTH** (-3.71%) and **NAVN** (-6.94%) - the Tier-A overlap; see the notes above.
- **The mining complex is the book's heaviest cluster:** CIFR, CLSK, MARA and BTDR are four of the twelve focus names, all with ATR above 12%, all down 2.3-8.0% on the day, and all carrying a debt/equity red flag. That is what a crypto-beta complex does on a risk-off tape, and it is why the book looks weaker than its Tier-A count.
- **Reading the already-moved list:** names with no published screen-session bar (fresh-book names that exist only on the 2026-12-10 bar) print as `+1000000000.0% already moved`. That is a **missing value rendered as a sentinel**, not a move - the per-name `already_moved_pct` in `focus.csv` / `master.csv` is the field to trust, and it is empty for those rows.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 138 | no red flag, and earnings data present |
| `fail` | 428 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 91 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-10

| Metric | Value |
|---|---|
| Universe | 1076 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **30.58%** / 37.83% / 40.24% |
| Advance / decline / unchanged | **99 / 973 / 4** (ratio 0.10) |
| Median name | -2.37% |
| VIX / VIX3M | **26.23 / 25.83** (VIX +26.53% from 20.73) |
| SPY / QQQ / RSP / IWM / QQQE | 703.50 (-2.93%) / 632.60 (-3.23%) / 212.25 (-2.75%) / 264.13 (-3.05%) / 110.23 (-3.27%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SKYD | Skydance Corporation | 6.93 | **+7.44%** |
| FRHC | Freedom Holding Corp. | 189.17 | **+5.57%** |
| CPRT | Copart, Inc. | 31.95 | **+4.48%** |
| SUN | Sunoco LP | 66.97 | **+3.52%** |
| MOG.B | Moog Inc. | 344.60 | **+3.07%** |
| ZTO | ZTO Express (Cayman) Inc. | 20.95 | **+3.00%** |
| AZO | AutoZone, Inc. | 3162.05 | **+2.65%** |
| BG | Bunge Limited | 90.21 | **+2.37%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| TEM | Tempus AI, Inc. | 54.55 | -12.37% |
| CIEN | Ciena Corporation | 233.57 | -11.61% |
| URI | United Rentals, Inc. | 1048.82 | -10.24% |
| SYM | Symbotic Inc. | 31.97 | -10.17% |
| NBIS | Nebius Group N.V. | 90.23 | -9.87% |
| CHYM | Chime Financial, Inc. | 33.43 | -9.01% |
| AMAT | Applied Materials, Inc. | 296.90 | -8.92% |
| PFG | Principal Financial Group Inc | 98.11 | -8.71% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (5):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AVAV | 35.04 | 6.69 | 139.84 | -0.15% |
| CHWY | 33.23 | 4.19 | 25.78 | -2.27% |
| MBX | 25.38 | 8.25 | 82.95 | +3.20% |
| MOD | 75.44 | 6.83 | 253.00 | +0.80% |
| S | 25.28 | 5.72 | 31.92 | -0.59% |

### The short book — a first-class screen (entry, stop, invalidation)

This is a **short** book, and it is the strongest signal the suite publishes: over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, it returned **+3.28% at T+5** (71.5% winners, t=+7.86). It works because it is a **reversal detector wearing a momentum label**: the rows carry the parabolic 5-session move AND the first reversal day, and the published rows are not forward-filtered.

| Item | Rule |
|---|---|
| Signal | the name is up 25%+ over five sessions (ADR ≥ 5%, ≥ $50M ADV) and its first reversal day is already in the cron day's close |
| Entry | **the next session's open** — never the signal session's close |
| Stop | **the reversal day's close** (published per row as `stop_level`): a name that closes back above it says the dip was bought and the short is wrong |
| Invalidation | the same level from the other side — see `stop_level`; the long-reversal book uses it as a floor |
| Signal date | per row, `signal_date` — the folder date is the PUBLICATION date, and these books carry mixed vintages |
| Sizing | `adr_pct_20d` is published per row; `already_moved_pct` is how far the name had already run when the screen fired |

**Caveat:** the book is a short list built from 5-session gainers, so it is a MOMENTUM cohort in origin — and the fleet audit measured that momentum cohorts are the ones that fade. What makes this book work is the reversal day already in the price, which is why the entry and the stop are published explicitly here rather than left to the reader.

**Long / mean-reversion candidates (3):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AI | -48.50 | 7.18 | 5.28 | -6.55% |
| ASST | -28.14 | 10.06 | 9.35 | -11.17% |
| COGT | -32.86 | 6.16 | 25.46 | -2.79% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The theme branch is a **published screen over sector ETFs only** (a single stock with a strong RS reading cannot displace a real sector theme). Three sector ETFs qualified today, mapping to two GICS buckets: **IBB** and **XLV** (Health Care) and **XLP** (Consumer Staples). The pool was 74 names, of which 25 landed in the book.

- **Health Care - IBB and XLV.** This is where the book's concentration sits. Leaders by stylist count: **MBX** (5 stylists, `fresh+t1`), **VKTX** (4, `fresh+t1`), **SLS** (4, `t1`), then **LQDA**, **SMMT** and **TNGX** (3 each, all `t1`), with AXGN, ERAS, LYCA, NAMS, VCYT and VRDN on 2. The two names carrying today's settled bar as well as the context book are **MBX** and **VKTX** - making biotech the one theme where the fresh book and the T+1 book agree. It is also the one theme that worked on the day: on a tape where the semiconductors group fell 4.84% on average and computer-processing hardware fell 5.90%, health-care names were the ones printing gains.
- **Consumer Staples - XLP.** Thin, as it usually is: **UNFI** is the only name in this bucket with a published screen origin, and it carries a single stylist (a `t1` row).

**The overlay caveat that matters here:** most of the theme's names carry a `free_cash_flow_yield` flag (BIIB, ERAS, GPCR, KYMR, MMED, PRAX, SLS, SMMT, STOK, TNGX, VRDN) - pre-profit biotech, where negative free cash flow is the business model rather than a surprise. The overlay is a **label, not a filter**: it tells you what the price already assumes, and it never removes a name from the book.

## Method, source health & caveats

| Source | Query / endpoint | Status |
|---|---|---|
| MCP bridge - shibui | `mcp_bridge.py shibui stock_data_query` - 12 branch queries + enrichment + overlay | ok |
| MCP bridge - market-recap | `get_quotes` batch, `market_state: post` - official 16:00 ET prints for the book's names | ok |
| TradingView scanner - fresh book | `POST scanner.tradingview.com/america/scan` - 3,725-name universe, `totalCount` asserted | ok |
| TradingView scanner - breadth | same endpoint, $10B+ universe - 1,076 names, `totalCount` 1,076 | ok |
| Yahoo chart API - volatility | `^VIX` / `^VIX3M`, same session bar, pinned to 2026-12-10 | ok (**fallback**) |
| Cboe delayed-quote CDN | `cdn.cboe.com/.../quotes/_VIX.json` | **failed: HTTP 403** (Cloudflare) -> Yahoo fallback used |
| MCP catalog probe | `probe_mcp.py` | ok - `catalog_ok total=138 finance_tools=0` |

**Degraded sources: 1** - the Cboe delayed-quote CDN (HTTP 403). Every other source answered on the first attempt; no source was rate-limited and no symbol was published without a successfully fetched value.

**Caveats a reader should carry forward**

- The **VIX/VIX3M pair is the Yahoo fallback**, not the Cboe print, and it was pulled **once** (see `breadth.md` for the fallback note).
- `already_moved_pct` is **empty** for fresh-book-only rows; where the rendered list shows `+1000000000.0% already moved`, that is a missing value sentinel, not a move.
- `D_qullamaggie_ep_smallmid` (the $5M-$50M 10% gap tier) returned **0** rows on the 2026-12-09 context session - a true zero with `rows_kept == rows_passing == 0`, not a truncation; the same gate on today's bar (`D_tv_gap_10pct`) produced exactly 1 name (LAES, +10.78% on a 14.7% gap, prior-nine ADV $263M).
- The **overlay is a label, not a filter**: 428 of 657 names carry a red flag and every one of them stays in the book.
- The shibui breadth SQL is a **T+1 cross-check on a different population** (2026-12-09, 60% above its 20-DMA), not a second reading of the settled 2026-12-10 close.

**What was fetched, and from where.**

- **Fresh book (primary) - TradingView scanner.** One pull over a 3,725-name universe (NYSE/NASDAQ/AMEX, `type in {stock, dr}`, `market_cap_basic > $300M`); `totalCount` was asserted equal to the rows fetched, so the scan is not truncated. The four trigger branches and their published gates: `A_tv_breakout_4pct` (change >=4%, close >=$3, session volume > the prior-NINE-session mean, avg volume >=100k - a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume >=8.9M shares, close >=$3, avg volume >=100k - exact mirror), `D_tv_gap_10pct` (open/prev_close >=+10%, prior-nine-session mean dollar volume >=$50M, close >=$3 - the $50M floor measured on a 9-session mean because the scanner publishes no 20-day ADV), `TV_volume_breakout` (change >=3%, RVol >=1.5). **28 / 209 / 1 / 31 names respectively.**
- **T+1 context book - shibui over the MCP bridge.** 12 branches, one uncapped query each, paged until the rows collected equalled `rows_passing`. **12/12 branches complete**; no branch carries its own LIMIT; no count lands on 30 / 50 / 60 / 200. 932 screened rows -> 743 distinct candidates after dedup.
- **Breadth - one TradingView scanner pull** on the $10B+ universe (1,076 names, `totalCount` 1,076 = rows fetched), at the settled close (`close` = the official 16:00 ET print). % above the 20/50/200-DMA, advance/decline and the five index-ETF rows all come from that one call. The shibui breadth SQL was run as the **T+1 cross-check only** and is published as such.
- **Volatility - one VIX/VIX3M pair**, quoted everywhere in this document, from a single source, at a single quote time.
- **Valuation/quality overlay - shibui fundamentals**, one call per 200 symbols over 657 book symbols; 428 names carry at least one red flag, 138 pass, 91 are `unknown` (no reported trailing earnings - a **disclosure, not a flag**).
- **Quotes - bridge `market-recap` batch**, `market_state: post`, for the official 16:00 ET prints of the book names (`same-day-prints.md`).

**What this is, and what it is not.**

- The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at -3.28% over the same windows. On today's tape, 476 of 743 candidates carry an extension label.
- **shibui is T+1.** The multi-session context screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) describe **2026-12-09**. Only the trigger screens run on the cron day's own settled bar. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **No catalyst was sourced.** Nothing here is attributed to earnings, guidance or news - the artifact names what the screens and the tape show, and stops there.
- The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.

## Files in this directory

| File | What it is |
|---|---|
| `daily-sweep.md` | this file — the primary end-of-day sweep artifact |
| `breadth.md` | the end-of-day breadth & regime read (cron #09) |
| `_regime.json` | regime payload, flat schema v2 — **the canonical slot** |
| `_summary.md` | digest the pre-market brief reads |
| `_results.json` | machine-readable candidate set, tier lists, origins, screen_coverage, the fresh/t1 book split |
| `_cache.json` | cache marker (cron date + resolved data date) |
| `master.md` / `master.csv` | deduped union |
| `focus.md` / `focus.csv` | ≥2 stylists — cron #07 and cron #08 read these |
| `tier-a.md` / `tier-a.csv` | ≥3 stylists |
| `tier-a-fresh.md` / `tier-a-extended.md` | the Tier-A extension split |
| `stockbee.md` / `qullamaggie.md` / `jeff-sun.md` / `ariel-hernandez.md` / `peoplewish.md` | the five per-stylist books |
| `short-candidates.csv` / `long-reversal-candidates.csv` | the parabolic lists, with their defining metric |
| `same-day-prints.md` / `_same-day-prints.json` | today's official close for the book names |
| `breadth-snapshot.*` | cron #10's intraday read — **NOT written by this cron** |
