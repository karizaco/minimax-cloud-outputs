---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-07 18:30:01 ET"
cron_date: "2026-12-07"
screen_data_date: "2026-12-04 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-07 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-07 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 54.61}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Monday 07 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-07's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-04**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape was down; the structure is not.** The settled close was 338 advances against 742 declines (net -404, ratio 0.46) in the $10B+ universe, yet **54.61%** of those names are still above their own 20-DMA (569 above the 50-DMA, 500 above the 200-DMA). The weakness is in the index leg, not in participation: only **RSP** of the five index ETFs is above its 20-DMA, and QQQ closed **-7.49%** below its 50-DMA.
- **Breadth divergence is +34.61 pp — BROAD.** The average large cap is materially healthier than the index, so the cap-weighted index is the weak leg. This is NOT a megacap-led advance.
- **The book is five Tier-A names and not one of them is fresh.** AKAM, ETON, PBLS, RBLX and S are all EXTENDED. Across the 12-name Focus book only **DOCU** and **NP** carry no extension label — if you want a setup that has not already run, the whole list is two names.
- **Today's own bar carries the fresh half.** The four trigger screens on 2026-12-07's settled bar produced **254 names** (55 4% breakouts, 192 EP9M, 2 10% gaps, 37 volume breakouts); 42 names appear in the fresh book only, and **RBLX +7.97%**, **PD +8.62%** and **BAH +3.14%** are the Focus names where today's tape and the screen agree.
- **Caveat to carry into tomorrow:** the twelve CONTEXT screens are shibui T+1 and describe **2026-12-04**, so a T+1 row is a carried signal, not a fresh one — carried names measured -6.79% at T+5 against -2.06% for fresh ones.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 54.61% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 23.26 / VIX3M 23.8 = 0.9773) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +0.92%) |
| `index_below_20sma` | **true** (1 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+34.6 pp — BROAD** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-07** — the cron day's settled bar | `A_tv_breakout_4pct` 55 · `B_tv_ep9m` 192 · `D_tv_gap_10pct` 2 · `TV_volume_breakout` 37 | 254 |
| **T+1** (cross-check) | **2026-12-04** — shibui's newest ingested session | 12 branches | 799 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 212 |
| `t1` | context screens only | 587 |
| `fresh` | trigger screens only | 42 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 306 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 169 | both a setup and a momentum screen fired |
| `momentum` | 274 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 92 | no classified origin |

**Already moved:** the median name in this book had already moved **-1.11%** on its screen session (mean -1.93%), and **89 of 745** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort of the master book** (a setup screen fired, 2+ stylists; least-run first - the FOCUS book is the 12-name cap of this set): `CBRS` (-17.7% already moved), `BTDR` (-16.4% already moved), `WULF` (-14.5% already moved), `OKLO` (-13.0% already moved), `MARA` (-12.8% already moved), `CRWV` (-12.2% already moved), `GLXY` (-12.1% already moved), `ASST` (-11.8% already moved), `NBIS` (-11.5% already moved), `CLSK` (-11.4% already moved), `AXTI` (-11.3% already moved), `RGTI` (-11.3% already moved), `IREN` (-11.2% already moved), `QBTS` (-10.6% already moved), `IONQ` (-10.5% already moved), `APLD` (-10.4% already moved), `AAOI` (-10.2% already moved), `CRML` (-9.9% already moved), `COHR` (-9.5% already moved), `ORCL` (-9.4% already moved), `QUBT` (-9.3% already moved), `MSTR` (-9.2% already moved), `DJT` (-9.1% already moved), `INFQ` (-9.0% already moved), `SMR` (-8.9% already moved), `FPS` (-8.8% already moved), `RIOT` (-8.7% already moved), `QNT` (-8.2% already moved), `ASTS` (-8.1% already moved), `RXRX` (-8.0% already moved), `AMD` (-8.0% already moved), `AVGO` (-7.8% already moved), `NVDA` (-7.8% already moved), `QS` (-7.8% already moved), `LUMN` (-7.5% already moved), `NVTS` (-7.4% already moved), `UUUU` (-7.4% already moved), `CORZ` (-7.4% already moved), `INTC` (-7.2% already moved), `ON` (-7.2% already moved), `RKLB` (-7.0% already moved), `LRCX` (-6.8% already moved), `BMNR` (-6.8% already moved), `RDW` (-6.5% already moved), `MCHP` (-6.5% already moved), `AI` (-6.4% already moved), `COIN` (-6.2% already moved), `USAR` (-6.1% already moved), `MRVL` (-5.9% already moved), `BULL` (-5.8% already moved), `SKHY` (-5.8% already moved), `HOOD` (-5.7% already moved), `KLAC` (-5.6% already moved), `UEC` (-5.6% already moved), `SMCI` (-5.4% already moved), `CIFR` (-5.3% already moved), `MP` (-5.2% already moved), `BE` (-5.1% already moved), `JOBY` (-5.1% already moved), `SPCX` (-4.8% already moved), `ACHR` (-4.8% already moved), `LAES` (-4.5% already moved), `MU` (-4.5% already moved), `SAIL` (-4.3% already moved), `SNAP` (-4.3% already moved), `ASX` (-4.3% already moved), `SHLS` (-4.2% already moved), `QCOM` (-4.2% already moved), `WGS` (-3.9% already moved), `HPE` (-3.7% already moved), `MOD` (-3.7% already moved), `IBRX` (-3.6% already moved), `PINS` (-3.2% already moved), `JBLU` (-3.0% already moved), `ONDS` (-2.5% already moved), `CRCL` (-2.0% already moved), `NXST` (-1.8% already moved), `CDNA` (-1.7% already moved), `CRWD` (-1.6% already moved), `PURR` (-1.2% already moved), `BB` (-1.0% already moved), `FIG` (-0.9% already moved), `CHTR` (-0.5% already moved), `NTSK` (-0.3% already moved), `META` (-0.3% already moved), `AG` (+0.1% already moved), `QXO` (+0.2% already moved), `AUR` (+0.5% already moved), `CELH` (+0.8% already moved), `PANW` (+1.0% already moved), `SLGL` (+1.0% already moved), `FIGR` (+1.1% already moved), `TTD` (+1.3% already moved), `NUAI` (+1.3% already moved), `SNDK` (+1.3% already moved), `COMP` (+1.4% already moved), `BORR` (+1.5% already moved), `FLO` (+1.6% already moved), `ALMR` (+1.8% already moved), `CDE` (+2.0% already moved), `PTON` (+2.1% already moved), `ATEN` (+2.5% already moved), `SMMT` (+2.6% already moved), `IOT` (+2.9% already moved), `CLF` (+3.8% already moved), `ANT` (+4.1% already moved), `IRTC` (+4.2% already moved), `AD` (+4.4% already moved), `BAH` (+4.5% already moved), `RBLX` (+4.6% already moved), `LFST` (+4.7% already moved), `PD` (+5.8% already moved), `PBLS` (+6.1% already moved), `AKAM` (+7.3% already moved), `AMC` (+7.5% already moved), `FTNT` (+8.3% already moved), `DOCU` (+15.1% already moved), `ALVO` (+19.3% already moved), `S` (+20.0% already moved), `BBNX`, `BHFAN`, `BLSH`, `BWAY`, `CRTO`, `DASH`, `DXCM`, `ECO`, `EVMN`, `FRHC`, `IDT`, `INDP`, `LPG`, `LZ`, `MAT`, `MGNI`, `MMSI`, `NBTX`, `QDEL`, `SHOP`, `SM`, `SMWB`, `ZLAB`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 68 | 68 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 196 | 196 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 20 | 20 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 38 | 38 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 69 | 69 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 1 | 1 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 2 | 2 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 17 | 17 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 327 | 327 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 170 | 170 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 55 | 55 | complete |

Total screened rows **965** across the 12 branches → **841 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (5 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **AKAM** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `t1` | 107.22 | **-1.47%** | 5.18 | 27.42 | — | EXTENDED |
| **ETON** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 61.54 | **-14.72%** | 6.90 | 12.87 | — | EXTENDED |
| **PBLS** | 3 | A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 36.56 | **-12.70%** | 7.28 | — | — | EXTENDED |
| **RBLX** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_tv_gap_10pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 64.50 | **+7.97%** | 5.59 | 19.70 | — | EXTENDED |
| **S** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `fresh+t1` | 32.22 | **+1.03%** | 5.84 | 43.65 | 26.10 | EXTENDED |

### What Tier-A is saying

- **RBLX** — the only name four stylists agree on, and the only Tier-A row where the fresh and the T+1 books both fire (8 origins: Stockbee 4% + DEP, EP9M, the 10% gap, volume breakout, Qullamaggi RS, peoplewish). It closed **+7.97%** at 64.50 on 24.6M shares (RVOL 2.53, 14-day velocity 19.70, ADR 5.59%). It is EXTENDED (ATR 5.45%, RSI 71.9, +21.76% above its 20-DMA) and the overlay has no earnings for it (`quality_gate: unknown`) — a momentum row, not a quality row.
- **S** — 3 stylists, 7 origins, the highest 14-day velocity in the book (43.65) and a parabolic 5-session move of **+26.10%**. It trips every extension rule at once (ATR 5.45%, RSI 76.5, +30.28% above its 20-DMA) and had already moved **+19.98%** before this screen session — the cohort that historically gives the move back.
- **ETON** — 3 stylists (Stockbee 4%, Qullamaggi RS, peoplewish) but a **momentum-only** row that closed **-14.72%** at 61.54 on 3.04x RVOL after a +6.92% screen-session pop. `operating_pe` and `earnings_quality_flags` both fire. This is the clearest "the screen fired and the tape gave it straight back" name in Tier-A.
- **AKAM** — 3 stylists, 5 origins, ADR 5.18% and 14-day velocity 27.42, but only **0.92x** RVOL and -1.47% on the day. EXTENDED (+17.77% above its 20-DMA); `trailing_revenue_peg` and `debt_to_equity` fail the quality gate.
- **PBLS** — 3 stylists, 4 origins, the highest ADR% in Tier-A (7.28) on 6.07x RVOL, but it closed **-12.70%** at 36.56 after a +6.11% screen session, and `free_cash_flow_yield` fails. T+1 only — it did not fire on today's own bar.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 5 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| AKAM | 5.01 | 85.8 | 17.77 | yes |
| ETON | 7.54 | 94.8 | -5.27 | no |
| PBLS | 7.71 | 95.2 | 13.13 | no |
| RBLX | 5.45 | 88.4 | 21.76 | yes |
| S | 5.45 | 88.3 | 30.28 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **AKAM** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `t1` | 107.22 | **-1.47%** | 0.92 | 5.01 | 66.5 | 5.18 |
| **ALVO** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid | `t1` | 3.56 | **-15.32%** | 1.71 | 10.56 | 38.7 | 7.16 |
| **AMC** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.26 | **-0.91%** | 0.99 | 6.44 | 55.8 | 6.81 |
| **BAH** | 2 | A_stockbee_4pct, TV_volume_breakout | `fresh+t1` | 105.71 | **+3.14%** | 2.75 | 3.43 | 81.1 | 3.52 |
| **DFTX** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 34.62 | **-3.32%** | 0.53 | 6.04 | 54.8 | 5.92 |
| **DOCU** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep | `t1` | 87.96 | **-0.36%** | 1.23 | 4.96 | 64.3 | 4.08 |
| **ETON** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 61.54 | **-14.72%** | 3.04 | 7.54 | 48.8 | 6.90 |
| **NP** | 2 | A_stockbee_4pct, jeff_sun_canslim | `t1` | 27.75 | **+1.31%** | 0.53 | 4.09 | 47.5 | 3.76 |
| **PBLS** | 3 | A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 36.56 | **-12.70%** | 6.07 | 7.71 | 58.1 | 7.28 |
| **PD** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid | `fresh+t1` | 16.88 | **+8.62%** | 1.47 | 4.99 | 61.3 | 4.53 |
| **RBLX** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_tv_gap_10pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 64.50 | **+7.97%** | 2.53 | 5.45 | 71.9 | 5.59 |
| **S** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `fresh+t1` | 32.22 | **+1.03%** | 2.22 | 5.45 | 76.5 | 5.84 |

- **Three Focus names are today's tape, not last week's:** RBLX (+7.97%), PD (+8.62%) and BAH (+3.14%) are the `fresh+t1` rows where the 2026-12-07 bar and the screen agree; AMC (-0.91% on 20.7M shares) also carries both books.
- **Three Focus names closed red hard and are pure T+1 carry:** ETON -14.72%, ALVO -15.32%, PBLS -12.70%. None fired on today's bar, so their screen metrics are three sessions stale — treat them as a Friday book that has not been re-confirmed.
- **The only two Focus names with no extension label are DOCU and NP.** DOCU is a T+1 carry that closed -0.36% at 87.96 with `trailing_revenue_peg` failing; NP is a momentum-only row at 27.75 (+1.31%) with `trailing_pe` and `operating_pe` failing.
- **Quality is the binding constraint on the whole Focus book:** 9 of the 12 names carry at least one red flag (`fail`) and the other three — AMC, RBLX, S — have no reported earnings at all (`quality_gate: unknown`). **Not one Focus name clears the overlay.**

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 130 | no red flag, and earnings data present |
| `fail` | 472 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 114 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-07

| Metric | Value |
|---|---|
| Universe | 1095 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **54.61%** / 51.96% / 45.66% |
| Advance / decline / unchanged | **338 / 742 / 15** (ratio 0.46) |
| Median name | -0.59% |
| VIX / VIX3M | **23.26 / 23.8** (VIX +7.34% from 21.67) |
| SPY / QQQ / RSP / IWM / QQQE | 721.14 (-0.95%) / 644.16 (-1.57%) / 217.78 (-0.91%) / 271.44 (-1.58%) / 112.18 (-1.25%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| MOD | Modexus Solutions, Inc. | 189.06 | **+32.59%** |
| RBLX | Roblox Corporation | 64.50 | **+7.97%** |
| COIN | Coinbase Global, Inc. | 98.55 | **+7.92%** |
| CHTR | Charter Communications, Inc. | 160.02 | **+6.47%** |
| TCOM | Trip.com Group Limited | 42.19 | **+6.11%** |
| DASH | DoorDash, Inc. | 180.59 | **+5.37%** |
| DXCM | DexCom, Inc. | 76.23 | **+5.12%** |
| FRO | Frontline Plc | 50.43 | **+4.37%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SNDK | Sandisk Corporation | 90.83 | -11.35% |
| TSLA | Tesla, Inc. | 368.12 | -10.36% |
| SAIL | SailPoint, Inc. | 23.57 | -10.28% |
| RBRK | Rubrik, Inc. | 110.47 | -9.93% |
| BE | Bloom Energy Corporation | 195.27 | -9.39% |
| VRT | Vertiv Holdings, LLC | 174.77 | -8.76% |
| FIVE | Five Below, Inc. | 192.53 | -8.74% |
| OKTA | Okta, Inc. | 208.74 | -8.61% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (17):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ANT | 37.14 | 11.72 | 115.68 | -8.19% |
| BE | 32.20 | 9.12 | 195.27 | -9.39% |
| FCEL | 28.62 | 9.46 | 9.14 | -11.13% |
| FTNT | 27.80 | 4.79 | 168.39 | -5.53% |
| INFQ | 30.35 | 9.26 | 9.05 | -1.52% |
| LAES | 145.99 | 15.16 | 3.72 | +10.39% |
| LSCC | 39.00 | 7.34 | 139.93 | -2.85% |
| NET | 29.39 | 6.40 | 362.30 | -5.65% |
| NTSK | 29.51 | 8.08 | 34.96 | -5.28% |
| PANW | 27.22 | 5.44 | 455.14 | -2.46% |
| QBTS | 25.46 | 10.27 | 9.86 | +3.68% |
| QNT | 51.44 | 11.82 | 50.47 | -2.04% |
| RGTI | 25.15 | 10.30 | 10.88 | +1.92% |
| S | 26.10 | 5.84 | 32.22 | +1.03% |
| SHAZ | 33.51 | 14.91 | 21.57 | -6.50% |
| SLS | 32.36 | 13.03 | 17.27 | -4.48% |
| SMMT | 173.28 | 10.03 | 28.49 | -1.93% |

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
| AI | -34.15 | 6.77 | 6.10 | -9.36% |
| ASST | -33.64 | 10.06 | 10.30 | -0.43% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The theme screen picked **IBB, XLV and XLP** as the three leading sector ETFs, and those map to just two GICS buckets: Health Care (IBB + XLV) and Consumer Staples (XLP). The pool behind them is **159 names**, of which the branch published **55**, and the published set is overwhelmingly one group — biopharma and biotech (VKTX, REGN, BMRN, INSM, XERS, IMVT, KYMR, TMDX, VRDN, LQDA, PRAX, EWTX, CGON, COGT) — with a thin Consumer Staples leg. That makes it a **one-theme book**: the funnel found one strong group and one filler bucket, not two independent themes. The names this branch put into the tiered book (PBLS, GRDN, AZTA, BHC, SNY, ARGX) carry a third stylist opinion that is really **one** theme opinion — do not read it as independent confirmation.

## Method, source health & caveats

| Source | Query | Status |
|---|---|---|
| shibui-finance (MCP bridge, `stock_data_query`) | 12 sweep branches + CANSLIM growth half + merged enrichment | **ok** — screen session 2026-12-04 (T+1); all 12 branches `rows_kept == rows_passing` |
| TradingView scanner (`POST scanner.tradingview.com/america/scan`) | fresh book (4 trigger branches) + the $10B+ breadth universe | **ok** — 3740 names fetched against `totalCount` 3740; breadth universe 1095 fetched against `totalCount` 1095, no truncation |
| bridge `market-recap get_quotes` | official closes for the book names | **ok** — `market_state: post`; the official 16:00 ET close is used, not the after-hours print |
| bridge `market-recap top_movers` / the tape | largest movers in the $10B+ universe | **ok** |
| Yahoo chart API (`^VIX`, `^VIX3M`) | the volatility pair | **ok (fallback)** — the Cboe delayed-quote CDN answered **HTTP 403** (Cloudflare) from this egress, so the pair came from Yahoo with both symbols read from the same 2026-12-07 16:15:01 ET bar |
| Nasdaq public quote API | same-day official 4:00 PM prints | **ok** — `same-day-prints.md` / `_same-day-prints.json`, with `official_close` and `last_trade` distinguished per row |
| MCP availability probe | runtime catalog | **ok** — `catalog_ok total=138 finance_tools=0`: no financial MCP is registered on this runtime, so the MCP-over-HTTP bridge is the path used |

**One degraded source: the Cboe delayed-quote CDN (HTTP 403).** The VIX/VIX3M pair is a Yahoo fallback; the published pair is a single pair from one bar and is used everywhere in both artifacts — no second volatility reading appears anywhere in the artifact set.

- **Two artifacts, one rule — never blended.** `breadth.md` is the end-of-day read of the **cron day's settled close** (2026-12-07, TradingView scanner post-close, `close` = the official 16:00 ET print). `daily-sweep.md`'s screen metrics come from shibui's newest ingested session, **2026-12-04 (T+1)**. The four TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) were re-run on 2026-12-07's own bar; the twelve CONTEXT screens (5-day gainers/losers, 14-day velocity, the anticipation coil, the 252-session RS window, the theme branch) stay on the T+1 session. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`): 212 names in both books, 587 T+1 only, 42 fresh only.
- **Coverage is asserted, not assumed.** Every branch was fetched as its own uncapped query and paged until the rows collected equalled `rows_passing` — 965 screened rows over 12 branches, 841 distinct candidates after the merge — and `rows_kept == rows_passing` on every branch with no per-branch LIMIT, so no book is capped.
- **The fresh gates are published as variants, not as copies.** `A_tv_breakout_4pct` tests session volume against the prior-**nine**-session mean (the scanner publishes no prior-session volume) and `D_tv_gap_10pct` tests a prior-nine-session mean dollar volume against a $50M floor. Both are stricter variants of the shibui gates and are published as their own gates. The parabolic 5-session books stay on shibui and stay labelled T+1 — `Perf.W` is not re-expressed as a 5-session move.
- **The extension label and the quality overlay are labels, never filters.** `extended` (ATR% > 5, RSI > 75, > 15% above the 20-DMA, 3+ consecutive up sessions) is published on every row with its reasons; Tier-A is 0 fresh / 5 extended. The overlay is `pass` 130 / `fail` 472 / `unknown` 114 across 716 symbols, and a missing trailing P/E is published as `earnings_data_missing` with `quality_gate: unknown` — never as a pass and never as a red flag.
- **One local renderer fix on this fire.** The fetched `tools/sweep_pipeline.py` printed its sort sentinel (`1e9`) as the "already moved" figure for 23 setup-cohort names that have no resolvable 2026-12-04 screen close, and labelled that list as the FOCUS book when it is the master book filtered to 2+ stylists. Both were corrected in the copy this fire rendered from; the upstream file on the branch is unchanged, so the defect returns on the next fire unless it is fixed there.
- **Not verified.** No intraday tape is claimed anywhere in this artifact set — every number is a settled close. The parabolic rows carry their own `signal_date` (mixed vintages: 2026-12-07 and 2026-12-04) and the reader must use it; a row whose `signal_date` is 2026-12-04 is a Friday signal, not a Monday one. The 10-session percentile machinery belongs to cron #10's intraday contract (`breadth-snapshot.csv`) and is deliberately not restated here.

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
