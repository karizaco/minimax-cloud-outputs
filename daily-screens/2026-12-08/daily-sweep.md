---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-08 18:30:01 ET"
cron_date: "2026-12-08"
screen_data_date: "2026-12-07 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-08 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-08 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 48.66}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Tuesday 08 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-08's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-07**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Six names cleared Tier-A** (>= 3 distinct stylists) out of **902 candidates** from 12 branches: `CELH`, `CHTR`, `LAES`, `MOD`, `NUAI`, `RBLX`; **12 names** in Focus. Coverage is clean - every one of the 12 shibui branches came back `rows_kept == rows_passing`, and the fresh book's scanner pull fetched **3,736 of 3,736** universe names with no truncation.
- **`CHTR` is the day's standout: +11.48% to 178.39**, and it is one of only three Tier-A names carried in BOTH books (fresh + T+1) with four stylists - Charter closed its Cox/Liberty Broadband acquisition and the CEO's broadband-turnaround / "free cash flow explosion" comments moved the stock (Seeking Alpha Dec 7; unusualwhales Dec 8). `SENS` +27.16% (Q3 revenue growth, expanded AID integration - RTTNews Dec 8) is the day's largest Focus move but never reached Tier-A.
- **The caveat that changes how to read it: the book is a state detector, and it is T+1.** The 8 CONTEXT branches describe shibui's **2026-12-07** session; only the 4 TRIGGER branches run on 2026-12-08's settled bar. The median name in the book had **already moved -2.69%** on its own screen session, and **Tier-A is 0 fresh / 6 extended** - every Tier-A name trips at least one extension rule (ATR% > 5, RSI > 75, or >15% above its own 20-DMA). The setup is behind you; what is left is the move, not the idea.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 48.66% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 21.83 / VIX3M 22.82 = 0.9566) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +0.85%) |
| `index_below_20sma` | **true** (2 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+8.7 pp — MATCHED** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-08** — the cron day's settled bar | `A_tv_breakout_4pct` 85 · `B_tv_ep9m` 184 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 63 | 278 |
| **T+1** (cross-check) | **2026-12-07** — shibui's newest ingested session | 12 branches | 852 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 228 |
| `t1` | context screens only | 624 |
| `fresh` | trigger screens only | 50 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 349 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 208 | both a setup and a momentum screen fired |
| `momentum` | 229 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 116 | no classified origin |

**Already moved:** the median name in this book had already moved **-2.69%** on its screen session (mean -3.11%), and **68 of 765** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `ARQQ` (-13.2% already moved), `SNDK` (-11.3% already moved), `USAR` (-10.8% already moved), `LEU` (-10.7% already moved), `SAIL` (-10.3% already moved), `VVVV` (-10.0% already moved), `BW` (-9.6% already moved), `BE` (-9.4% already moved), `AI` (-9.4% already moved), `APLD` (-9.0% already moved), `SMR` (-9.0% already moved), `OKTA` (-8.6% already moved), `JBLU` (-8.4% already moved), `IREN` (-8.4% already moved), `ANT` (-8.2% already moved), `CRWD` (-8.2% already moved), `FRMI` (-8.1% already moved), `NBIS` (-7.8% already moved), `FROG` (-7.3% already moved), `CRDO` (-7.1% already moved), `MU` (-6.7% already moved), `BTDR` (-6.5% already moved), `MARA` (-6.4% already moved), `DDOG` (-6.4% already moved), `OKLO` (-6.3% already moved), `ONDS` (-6.2% already moved), `STX` (-6.2% already moved), `RPD` (-6.1% already moved), `AUR` (-6.0% already moved), `ACHR` (-5.9% already moved), `SMCI` (-5.9% already moved), `RIOT` (-5.8% already moved), `BBWI` (-5.8% already moved), `SKHY` (-5.8% already moved), `NVDA` (-5.7% already moved), `CRWV` (-5.7% already moved), `ZETA` (-5.6% already moved), `NUVB` (-5.6% already moved), `FTNT` (-5.5% already moved), `BLLN` (-5.5% already moved), `IBRX` (-5.4% already moved), `NTSK` (-5.3% already moved), `TTD` (-5.2% already moved), `AMD` (-5.0% already moved), `INTC` (-4.9% already moved), `PTON` (-4.9% already moved), `HPE` (-4.9% already moved), `CLSK` (-4.8% already moved), `FSLY` (-4.7% already moved), `QLYS` (-4.7% already moved), `BB` (-4.5% already moved), `GLXY` (-4.3% already moved), `AVAV` (-4.3% already moved), `UNFI` (-4.2% already moved), `CORZ` (-4.2% already moved), `APH` (-4.0% already moved), `PURR` (-3.9% already moved), `WULF` (-3.9% already moved), `APPN` (-3.9% already moved), `COGT` (-3.8% already moved), `ASTS` (-3.8% already moved), `KLAC` (-3.8% already moved), `QCOM` (-3.7% already moved), `ON` (-3.7% already moved), `BMNR` (-3.5% already moved), `MRVL` (-3.4% already moved), `TENB` (-3.4% already moved), `RDW` (-3.4% already moved), `RXRX` (-3.1% already moved), `LRCX` (-3.1% already moved), `PRCT` (-3.0% already moved), `JOBY` (-2.9% already moved), `SPCX` (-2.9% already moved), `FLO` (-2.9% already moved), `CIFR` (-2.9% already moved), `UEC` (-2.8% already moved), `PINS` (-2.8% already moved), `QXO` (-2.8% already moved), `MLTX` (-2.8% already moved), `EXTR` (-2.6% already moved), `RKLB` (-2.6% already moved), `PTRN` (-2.5% already moved), `FIG` (-2.5% already moved), `LUMN` (-2.5% already moved), `PANW` (-2.5% already moved), `CLF` (-2.4% already moved), `AVGO` (-2.2% already moved), `COHR` (-2.2% already moved), `BIIB` (-2.2% already moved), `SMMT` (-1.9% already moved), `SOFI` (-1.9% already moved), `CAI` (-1.9% already moved), `BULL` (-1.8% already moved), `INFQ` (-1.5% already moved), `AKAM` (-1.5% already moved), `COMP` (-1.4% already moved), `AADX` (-1.2% already moved), `PATH` (-1.1% already moved), `IBM` (-0.9% already moved), `SNAP` (-0.9% already moved), `AMC` (-0.9% already moved), `ESTC` (-0.6% already moved), `ASST` (-0.4% already moved), `AMPL` (-0.4% already moved), `PLTR` (-0.2% already moved), `XOM` (-0.1% already moved), `FFIV` (-0.0% already moved), `PR` (+0.0% already moved), `HOOD` (+0.0% already moved), `HNGE` (+0.3% already moved), `CDE` (+0.3% already moved), `APP` (+0.4% already moved), `IONQ` (+0.7% already moved), `RSKD` (+0.8% already moved), `S` (+1.0% already moved), `MSTR` (+1.0% already moved), `LFST` (+1.4% already moved), `SCHW` (+1.5% already moved), `RGTI` (+1.9% already moved), `CRCL` (+1.9% already moved), `CMCSA` (+2.9% already moved), `AXON` (+3.6% already moved), `QBTS` (+3.7% already moved), `SHOP` (+3.8% already moved), `AAON` (+3.9% already moved), `META` (+4.0% already moved), `ATEN` (+4.1% already moved), `LPG` (+4.5% already moved), `SMWB` (+4.5% already moved), `NUAI` (+5.1% already moved), `OOMA` (+6.3% already moved), `CHTR` (+6.5% already moved), `SENS` (+7.3% already moved), `COIN` (+7.9% already moved), `RBLX` (+8.0% already moved), `WGS` (+8.0% already moved), `LAES` (+10.4% already moved), `CRTO` (+12.4% already moved), `MOD` (+32.6% already moved), `ARXS` (+1000000000.0% already moved), `BKD` (+1000000000.0% already moved), `BNED` (+1000000000.0% already moved), `BR` (+1000000000.0% already moved), `CVNA` (+1000000000.0% already moved), `DOLE` (+1000000000.0% already moved), `FIVN` (+1000000000.0% already moved), `FRHC` (+1000000000.0% already moved), `LAZ` (+1000000000.0% already moved), `MANU` (+1000000000.0% already moved), `NESR` (+1000000000.0% already moved), `OC` (+1000000000.0% already moved), `PKX` (+1000000000.0% already moved), `QNST` (+1000000000.0% already moved), `RRX` (+1000000000.0% already moved), `SNPS` (+1000000000.0% already moved), `USNA` (+1000000000.0% already moved), `VRSK` (+1000000000.0% already moved), `WLY` (+1000000000.0% already moved), `WNC` (+1000000000.0% already moved), `YEXT` (+1000000000.0% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 48 | 48 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 181 | 181 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 19 | 19 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 43 | 43 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 78 | 78 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 2 | 2 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 4 | 4 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 318 | 318 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 234 | 234 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 51 | 51 | complete |

Total screened rows **981** across the 12 branches → **902 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (6 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **CELH** | 3 | A_stockbee_4pct, G_peoplewish, H_hernandez_theme | `t1` | 35.10 | **-1.65%** | 5.58 | 13.05 | — | EXTENDED |
| **CHTR** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 178.39 | **+11.48%** | 5.51 | 15.16 | — | EXTENDED |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 2.93 | **-21.24%** | 15.59 | — | 113.79 | EXTENDED |
| **MOD** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 204.57 | **+8.20%** | 6.86 | 44.82 | 32.06 | EXTENDED |
| **NUAI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 5.63 | **-1.66%** | 13.09 | 84.24 | — | EXTENDED |
| **RBLX** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 68.43 | **+6.09%** | 5.76 | 39.85 | 10.50 | EXTENDED |

### What Tier-A is saying

- **`CHTR` (Charter Communications, 4 stylists / 6 origins, `fresh+t1`) - +11.48% to 178.39.** The Cox/Liberty Broadband acquisition has closed and the CEO's broadband-turnaround and "free cash flow explosion" comments drove the move (Seeking Alpha Dec 7; unusualwhales Dec 8). The screen rows are **extended** (RSI 77.1, 24.1% above its own 20-DMA, ATR% 5.02) and the quality overlay flags **debt/equity 9.90** - a leveraged balance sheet behind a re-rating.
- **`MOD` (Modexus Solutions, 4 stylists / 8 origins, `fresh+t1`) - +8.20% to 204.57, the most over-owned name in the book.** It fires on six branches at once, including the 10% gap screen and the 5-day gainers book, with a 5-session move of **+32.06%** and 47.7% above its own 20-DMA. The overlay **fails** it: trailing P/E **77.4** and negative free cash flow (-0.10%). The screen asks for growth and strength; the price already assumes a lot of it.
- **`RBLX` (Roblox, 4 stylists / 9 origins - the widest origin set in the book, `fresh+t1`) - +6.09% to 68.43**, extended on two rules (RSI 75.6, 27.2% above its own 20-DMA). It is in both the EP9M and the 10% gap screens, so the fresh book and the shibui book agree on it. Valuation is **disclosed, not cleared**: no trailing P/E reported.
- **`CELH` (Celsius Holdings, 3 stylists, `t1` only) - 35.10, -1.65% on the day.** Its rows come from the T+1 breakout screen, peoplewish and the Hernandez theme branch and it is **not** in the fresh book, so nothing about today's price is inside its screen metrics. Extended (ATR% 5.35, 88th percentile) but quality-clean (P/E 28.5, no flags).
- **`LAES` (SEALSQ, 3 stylists / 7 origins, `t1` only) - the most violent name in the book.** A 5-session move of **+113.79%** put it in the parabolic short book; on 2026-12-08 it then fell **-21.24% to 2.93** on 56.8M shares. ATR% **14.70** (99.9th percentile of the large-cap set) and 63.4% above its own 20-DMA. No trailing P/E - earnings data **missing, disclosed not cleared**. Read the row and the print as two different sessions.
- **`NUAI` (New Era Energy & Digital, 3 stylists, `t1` only) - 5.63, -1.66%.** Fires the breakout, EP9M, RS-leader and peoplewish screens on the 2026-12-07 session, with a 14-day velocity of **84.24** and ADR 13.09%. Extended (ATR% 9.49, 98.3rd percentile, 34.5% above its 20-DMA) and the overlay flags **negative free cash flow (-5.0%)** with no trailing P/E.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 6 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| CELH | 5.35 | 88.0 | 10.50 | no |
| CHTR | 5.02 | 86.1 | 24.14 | yes |
| LAES | 14.70 | 99.9 | 63.36 | yes |
| MOD | 7.45 | 95.0 | 47.68 | yes |
| NUAI | 9.49 | 98.3 | 34.48 | yes |
| RBLX | 5.31 | 87.9 | 27.16 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **CELH** | 3 | A_stockbee_4pct, G_peoplewish, H_hernandez_theme | `t1` | 35.10 | **-1.65%** | 0.90 | 5.35 | 63.4 | 5.58 |
| **CHTR** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 178.39 | **+11.48%** | 1.61 | 5.02 | 77.1 | 5.51 |
| **CRTO** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 24.30 | **+8.68%** | 4.93 | 5.15 | 76.7 | 6.78 |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 2.93 | **-21.24%** | 0.92 | 14.70 | 63.5 | 15.59 |
| **MOD** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 204.57 | **+8.20%** | 2.54 | 7.45 | 74.7 | 6.86 |
| **NUAI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 5.63 | **-1.66%** | 0.71 | 9.49 | 68.8 | 13.09 |
| **OOMA** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 22.71 | **+8.61%** | 2.35 | 4.41 | 77.0 | 4.57 |
| **RBLX** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 68.43 | **+6.09%** | 1.70 | 5.31 | 75.6 | 5.76 |
| **SENS** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 12.08 | **+27.16%** | 3.66 | 8.18 | 69.1 | 11.04 |
| **SEZL** | 2 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep | `t1` | 149.31 | **-6.25%** | 1.34 | 7.54 | 51.9 | 6.58 |
| **SMWB** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 8.47 | **+4.44%** | 1.91 | 5.89 | 53.4 | 5.63 |
| **WGS** | 2 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 62.70 | **-3.51%** | 1.13 | 8.74 | 55.1 | 8.94 |

The six Focus names that did NOT reach Tier-A, and what the book says about them:

- **`CRTO` (Criteo, 2 stylists, `fresh+t1`) - +8.68% to 24.30.** A fresh-book breakout on **4.93x** relative volume against its own 10-day average, but RSI **76.7** and 26.0% above its 20-DMA - extended on both counts. The overlay **clears** it (P/E 15.2, no flags): the cleanest valuation in the Focus book and the most stretched.
- **`OOMA` (Ooma, 2 stylists, `fresh+t1`) - +8.61% to 22.71 on 811,699 shares.** Six consecutive up sessions and RSI 77.0; the overlay flags **operating P/E 40.8**. Thin volume for a $6.3B name - the move is real, but there is less size behind it than the percentage suggests.
- **`SENS` (Senseonics, 2 stylists, `fresh+t1`) - +27.16% to 12.08, the day's largest Focus move.** Q3 revenue growth and expanded automated-insulin-delivery integration (RTTNews Dec 8). ADR 11.04%, ATR% 8.18 (90th percentile), 27.1% above its 20-DMA. The overlay flags **free cash flow yield -22.7%** and reports no trailing P/E.
- **`SEZL` (Sezzle, 2 stylists, `t1` only) - -6.25% to 149.31.** A Focus name down on the day that is not in the fresh book, so its rows describe 2026-12-07. ATR% 7.54 is extended, but RSI is only 51.9 and valuation is clean (P/E 29.4, no flags) - the least stretched name in the book.
- **`SMWB` (Similarweb, 2 stylists, `fresh+t1`) - +4.44% to 8.47 on 1.24M shares.** A fresh breakout plus a volume breakout, and the least extended name in Focus: RSI 53.4, ATR% 5.89, no trailing P/E reported (disclosed, not cleared).
- **`WGS` (GeneDx, 2 stylists, `t1` only) - -3.51% to 62.70.** Fires the peoplewish and shoryuken screens on 2026-12-07; ATR% 8.74 (91.5th percentile) and 16.3% above its 20-DMA. The overlay flags **negative free cash flow (-5.2%)** with no trailing P/E.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 132 | no red flag, and earnings data present |
| `fail` | 476 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 125 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-08

| Metric | Value |
|---|---|
| Universe | 1081 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **48.66%** / 49.49% / 46.62% |
| Advance / decline / unchanged | **468 / 605 / 8** (ratio 0.77) |
| Median name | -0.24% |
| VIX / VIX3M | **21.83 / 22.82** (VIX -6.15% from 23.26) |
| SPY / QQQ / RSP / IWM / QQQE | 724.36 (+0.45%) / 649.73 (+0.86%) / 217.78 (+0.00%) / 270.49 (-0.35%) / 113.13 (+0.85%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| FRHC | Freedom Holding Corp. | 172.60 | **+20.68%** |
| CHTR | Charter Communications, Inc. | 178.39 | **+11.48%** |
| APP | Applovin Corporation | 433.38 | **+11.40%** |
| SAIL | SailPoint, Inc. | 26.19 | **+11.12%** |
| FTNT | Fortinet, Inc. | 184.56 | **+9.60%** |
| OC | Owens Corning Inc | 131.22 | **+9.52%** |
| CMCSA | Comcast Corporation | 27.31 | **+8.55%** |
| RBRK | Rubrik, Inc. | 119.79 | **+8.44%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SMMT | Summit Therapeutics Inc. | 25.54 | -10.35% |
| AZO | AutoZone, Inc. | 3018.95 | -6.74% |
| JKHY | Jack Henry & Associates, Inc. | 162.39 | -6.47% |
| LI | Li Auto Inc. | 10.72 | -6.21% |
| PRAX | Praxis Precision Medicines, Inc. | 371.00 | -5.57% |
| TOL | Toll Brothers, Inc. | 136.71 | -5.48% |
| OTIS | Otis Worldwide Corporation | 73.54 | -5.41% |
| W | Wayfair Inc. | 93.46 | -5.22% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (4):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| LAES | 113.79 | 15.59 | 2.93 | -21.24% |
| MOD | 32.06 | 6.86 | 204.57 | +8.20% |
| QNT | 36.59 | 11.45 | 51.96 | +2.95% |
| SMMT | 39.59 | 9.91 | 25.54 | -10.35% |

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

**Long / mean-reversion candidates (2):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AI | -41.68 | 6.97 | 5.85 | -4.10% |
| ASST | -30.73 | 10.03 | 9.78 | -5.05% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**Theme -> group -> leaders.** The theme list is **SECTOR ETFs only** - a single stock with a strong relative-strength reading would otherwise displace a real theme. Today's top three by composite 1M/3M/6M relative strength were **IBB** and **XLV** (both mapping to the **Health Care** GICS bucket) and **XLP** (**Consumer Staples**), which together map to a **168-name** candidate pool drawn from the fresh book's universe. The branch published **51 names**: 46 Health Care and 5 Consumer Staples. The leaders are **UNFI** (Consumer Staples Distribution & Retail, **+13.85%** on its screen session, 3 stylists - the strongest theme name in the book) and **VVVV** (Health Care Equipment & Supplies, **+9.50%**, 2 stylists), followed by **GH** (+3.72%), **VCYT** (+3.52%) and **AZTA** (+2.65%). Most theme rows carry the **2026-12-07** screen date, so this branch is a CONTEXT read - a week-long construct measured on the prior session - not a same-day trigger book.

## Method, source health & caveats

| Source | What it served | Status |
|---|---|---|
| TradingView america scanner (`scanner.tradingview.com/america/scan`) | the fresh book (4 TRIGGER branches), the 3,736-name universe, the breadth read (1,081 names, settled close), the 5 index-ETF rows, the industry breadth, the movers | ok - `totalCount` = rows fetched on both pulls (3,736 and 1,081), no truncation, no filter drop |
| shibui-finance over the MCP-over-HTTP bridge (`mcp_bridge.py`) | the 8 CONTEXT branches (2026-12-07), the ADR% / GICS enrichment, the CANSLIM growth half, the valuation-quality overlay (733 symbols, 476 flagged) | ok - 12/12 branches complete, `rows_kept == rows_passing` |
| MCP catalog probe (`probe_mcp.py`) | which tools are registered in this runtime | ok - `catalog_ok total=138 finance_tools=0`; bridge answered `bridge_ok packs=tradier,marketdata-app,market-recap` |
| bridge `market-recap get_quotes` | the official 16:00 ET close for the book names (`market_state: post`) | ok - 16 names, published in `same-day-prints.md` |
| Cboe delayed-quote CDN | the VIX/VIX3M pair (primary) | **failed: HTTP 403** (Cloudflare interstitial from this egress) - fallback used |
| Yahoo chart API (`^VIX`, `^VIX3M`) | the VIX/VIX3M pair (fallback) | ok - both symbols from the same session bar, 16:15:01 ET |
| web_search | the CHTR and SENS catalysts quoted above (Seeking Alpha / unusualwhales / RTTNews, Dec 7-8) | ok |
| shibui large-cap breadth SQL | the T+1 cross-check (2026-12-07, 893 names, 54.42% above the 20-DMA) | ok |

`degraded_sources: 1` - the Cboe delayed-quote CDN (HTTP 403). The volatility pair itself is present and internally consistent, so the artifact is not volatility-less; the source that served it is named above.

**Run method.** The end-of-day breadth read is computed from the **cron day's settled close**: the TradingView america scanner, read post-close, with `close` = the official 16:00 ET print, filtered to `exchange in_range [NYSE,NASDAQ,AMEX]`, `type in_range [stock, dr]`, `market_cap_basic > $10B` - **1,081 names, `totalCount` 1,081 = rows fetched**, no truncation. The sweep in `daily-sweep.md` runs on a **dual book**: the 4 TRIGGER branches (4% breakout, EP9M, 10% gap, volume breakout) on **2026-12-08's own settled bar** via the scanner (**3,736 names, `totalCount` 3,736 = rows fetched**), and the 8 multi-session CONTEXT branches on shibui's newest ingested session, **2026-12-07** (T+1). Every published row carries `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`).

**The volatility pair.** ONE VIX/VIX3M pair is used everywhere in this document: **VIX 21.83 / VIX3M 22.82**, quoted at **2026-12-08 16:15:01 ET**, ratio **0.9566**, `vix_stable: true`. The primary source is the Cboe delayed-quote CDN; it answered **HTTP 403** from this egress (Cloudflare interstitial - first observed 2026-11-19, reproduced 2026-11-25), so the pair was served by the **Yahoo chart API** fallback with **both symbols read from the same session bar**. The published `source` names the source that actually served the numbers.

**Coverage.** All 12 shibui branches returned `rows_kept == rows_passing` (981 screened rows -> 902 distinct candidates); no branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200), so no book is silently truncated.

**Populations differ - do not read them as one series.** The breadth universe is **1,081 names** (TradingView, $10B+ by `market_cap_basic`); the shibui T+1 cross-check is **893 names** (large-cap proxy, `valuation.market_cap`) and reads **54.42% above the 20-DMA on 2026-12-07**; the fresh book's universe is **3,736 names** ($300M+). Three populations, two sessions, one document - each number carries its own date and population.

**Caveats.** (1) The screen metrics in `daily-sweep.md` are **T+1 (2026-12-07)** while the breadth read and the same-day prints are **2026-12-08** - they are never blended. (2) The T+1 cross-check's index-ETF reading (20% above the 20-DMA on 2026-12-07) and the TradingView reading (40% on 2026-12-08) describe **different sessions**. (3) The volatility pair was pulled **once** (`pulls: 1`) - `stable: true` here means the two symbols agreed on one bar, not that the print was confirmed by a second pull. (4) The book is a state detector: the median name had already moved **-2.69%** on its own screen session, and Tier-A is **0 fresh / 6 extended**. (5) 21 names in the setup cohort print `+1000000000.0% already moved` - that is the pipeline's **sentinel for a branch row with no screen-session change recorded**, not a real move; read those rows' moves as absent. (6) The platform **stalled this fire before its first tool call**: `stall_min: 0` - this artifact is a live read, not a reconstruction.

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
