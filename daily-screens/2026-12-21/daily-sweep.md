---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-21 18:30 ET"
cron_date: "2026-12-21"
screen_data_date: "2026-12-18 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-21 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-21 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 43.74}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Monday 21 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-21's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-18**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape: a fourth straight index gain, led by energy and communication services.** S&P 500 +0.66% to 7,349.16 (its longest winning streak since the early-October record), Dow +0.45% to 49,799.83, Nasdaq Composite +0.52% to 25,017.28, Russell 2000 +0.32% to 2,695.66 (AP / portfolio-terminal, 2026-12-21). In ETFs: SPY +0.56%, IWM +0.29%, QQQ +0.01%, QQQE -0.08%, RSP -0.12%.
- **Participation was real, but the trend is still unrepaired.** 677 advances / 399 declines / 10 unchanged on the same 1,086-name $10B+ universe (ratio 1.70, net +278, median +0.32%), yet only **43.74%** (475) sit above their own 20-DMA and the divergence is **-16.26 pp, NARROW** — narrower than Friday's -38.69 pp, still negative.
- **Leadership was single-name news, not the index.** ASTS +16.75% (the AT&T / Verizon / T-Mobile joint venture picked AST SpaceMobile as its first strategic direct-to-device satellite partner — WSJ / Yahoo Finance), RIVN +10.26% (autonomy push, the D2 robotaxi vehicle and a self-developed chip aimed at data centers — Benzinga / GuruFocus), CSGP +8.77%, RBLX +8.67%, U +8.39%. Against that the chip complex lagged: Semiconductors averaged **-0.77%** and ALAB fell 6.70%.
- **The book: 992 distinct candidates — 299 on the fresh 2026-12-21 bar, 946 in the T+1 cross-check.** 12 Focus names and only **4 Tier-A**, and Tier-A is **0 fresh / 4 extended**: ANT, LAES, QNT and RGTI all carry the extension label, and two of the four are carried from the 2026-12-18 session.
- **The caveat that changes how you read it:** the CONTEXT screens are shibui T+1 (2026-12-18) while the TRIGGER screens and the breadth read are today's settled bar; the Cboe volatility CDN answered HTTP 403, so VIX/VIX3M came from the Yahoo fallback; and the only book with a measured edge is the parabolic SHORT list (24 names — entry at the next session's open, stop = the reversal day's close).

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 43.74% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 17.0 / VIX3M 19.89 = 0.8547) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -0.68%) |
| `index_below_20sma` | **false** (3 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-16.3 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-21** — the cron day's settled bar | `A_tv_breakout_4pct` 105 · `B_tv_ep9m` 196 · `D_tv_gap_10pct` 3 · `TV_volume_breakout` 49 | 299 |
| **T+1** (cross-check) | **2026-12-18** — shibui's newest ingested session | 12 branches | 946 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 253 |
| `t1` | context screens only | 693 |
| `fresh` | trigger screens only | 46 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 289 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 249 | both a setup and a momentum screen fired |
| `momentum` | 320 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 134 | no classified origin |

**Already moved:** the median name in this book had already moved **+2.03%** on its screen session (mean +2.40%), and **297 of 876** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `FCEL` (-6.5% already moved), `MU` (-6.2% already moved), `SLS` (-5.7% already moved), `IBRX` (-5.2% already moved), `AAOI` (-4.9% already moved), `SNDK` (-4.4% already moved), `WDC` (-3.9% already moved), `SKHY` (-3.3% already moved), `FRVO` (-2.8% already moved), `VVVV` (-2.7% already moved), `VKTX` (-2.7% already moved), `IOVA` (-1.9% already moved), `FIG` (-1.9% already moved), `CDNA` (-1.6% already moved), `BULL` (-1.5% already moved), `LRCX` (-1.2% already moved), `SKYD` (-1.2% already moved), `CAI` (-1.0% already moved), `FIGR` (-0.9% already moved), `MRVL` (-0.8% already moved), `CORT` (-0.7% already moved), `NTST` (-0.6% already moved), `TSM` (-0.6% already moved), `SHOP` (-0.6% already moved), `MRNA` (-0.5% already moved), `WHR` (-0.5% already moved), `SNAP` (-0.4% already moved), `PINS` (-0.3% already moved), `MGNI` (-0.3% already moved), `COMP` (+0.0% already moved), `BE` (+0.3% already moved), `INTC` (+0.4% already moved), `ORCL` (+0.4% already moved), `DKNG` (+0.4% already moved), `AVGO` (+0.5% already moved), `AMAT` (+0.5% already moved), `RBLX` (+0.5% already moved), `COUR` (+0.5% already moved), `AMC` (+0.6% already moved), `MSTR` (+0.6% already moved), `ALNY` (+0.7% already moved), `ABSI` (+0.7% already moved), `OMC` (+0.7% already moved), `LBTYK` (+0.7% already moved), `CBRS` (+0.7% already moved), `COIN` (+0.9% already moved), `HOOD` (+1.0% already moved), `KLAC` (+1.0% already moved), `PR` (+1.0% already moved), `SPCX` (+1.0% already moved), `AMD` (+1.1% already moved), `ADI` (+1.2% already moved), `META` (+1.2% already moved), `VCYT` (+1.2% already moved), `BMNR` (+1.3% already moved), `DELL` (+1.3% already moved), `DINO` (+1.3% already moved), `OKE` (+1.3% already moved), `ON` (+1.4% already moved), `MCHP` (+1.4% already moved), `CDE` (+1.4% already moved), `JBLU` (+1.5% already moved), `APH` (+1.6% already moved), `CRCL` (+1.6% already moved), `TXG` (+1.7% already moved), `PURR` (+1.8% already moved), `FLEX` (+1.9% already moved), `HSAI` (+1.9% already moved), `CVX` (+1.9% already moved), `EOG` (+2.0% already moved), `CEG` (+2.1% already moved), `COP` (+2.2% already moved), `LYNX` (+2.2% already moved), `ERAS` (+2.2% already moved), `AG` (+2.2% already moved), `ASST` (+2.4% already moved), `CHWY` (+2.4% already moved), `SMCI` (+2.4% already moved), `HIMS` (+2.5% already moved), `HPE` (+2.5% already moved), `NVDA` (+2.5% already moved), `VSEC` (+2.7% already moved), `XOM` (+2.8% already moved), `JOYY` (+2.8% already moved), `USAR` (+2.8% already moved), `APA` (+2.9% already moved), `TEM` (+2.9% already moved), `CVNA` (+3.0% already moved), `ANET` (+3.0% already moved), `AGX` (+3.0% already moved), `VST` (+3.2% already moved), `UEC` (+3.5% already moved), `QXO` (+3.6% already moved), `NBIS` (+3.7% already moved), `GTLB` (+3.8% already moved), `CAR` (+3.8% already moved), `GLXY` (+3.8% already moved), `EXK` (+4.0% already moved), `AUR` (+4.5% already moved), `PANW` (+4.6% already moved), `PAYS` (+4.7% already moved), `WBTN` (+4.7% already moved), `PLTR` (+4.9% already moved), `INFQ` (+4.9% already moved), `RIOT` (+5.0% already moved), `CIFR` (+5.4% already moved), `U` (+5.4% already moved), `RUN` (+5.5% already moved), `RKLB` (+5.6% already moved), `NVTS` (+5.6% already moved), `TTD` (+5.7% already moved), `EVC` (+5.8% already moved), `MP` (+5.8% already moved), `FTNT` (+5.8% already moved), `SUPN` (+5.8% already moved), `CRWD` (+5.8% already moved), `UUUU` (+5.9% already moved), `APLD` (+6.0% already moved), `AGLT` (+6.0% already moved), `BKD` (+6.0% already moved), `METC` (+6.0% already moved), `HAWK` (+6.0% already moved), `S` (+6.1% already moved), `RIVN` (+6.3% already moved), `SMWB` (+6.5% already moved), `TWST` (+6.6% already moved), `AXTI` (+6.9% already moved), `MARA` (+7.2% already moved), `RXRX` (+7.3% already moved), `RDDT` (+7.3% already moved), `RPD` (+7.4% already moved), `NAVN` (+7.4% already moved), `IREN` (+7.5% already moved), `CRWV` (+7.6% already moved), `PL` (+7.7% already moved), `LEGN` (+7.8% already moved), `TENB` (+7.8% already moved), `CORZ` (+8.2% already moved), `OKLO` (+8.3% already moved), `XE` (+8.3% already moved), `ASTS` (+8.3% already moved), `CLSK` (+8.4% already moved), `BB` (+8.6% already moved), `NUAI` (+8.7% already moved), `CLF` (+8.9% already moved), `RDW` (+9.0% already moved), `NTSK` (+9.0% already moved), `WULF` (+9.0% already moved), `APP` (+9.2% already moved), `RBRK` (+9.7% already moved), `LUMN` (+9.7% already moved), `QUBT` (+9.8% already moved), `ONDS` (+10.9% already moved), `IONQ` (+11.1% already moved), `QBTS` (+11.8% already moved), `BTDR` (+12.1% already moved), `FLY` (+12.2% already moved), `LAES` (+12.4% already moved), `JOBY` (+12.5% already moved), `ANT` (+12.8% already moved), `CHPT` (+14.3% already moved), `LUNR` (+15.5% already moved), `SMR` (+15.7% already moved), `RGTI` (+17.4% already moved), `AMSF`, `BUUU`, `CARS`, `CENX`, `ERII`, `GHM`, `IMAX`, `IMTX`, `KNOP`, `MLYS`, `MRAM`, `MUX`, `REAX`, `SATL`, `SCHL`, `SPXC`, `TM`, `WGO`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 276 | 276 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 390 | 390 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 2 | 2 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 63 | 63 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 85 | 85 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 0 | 0 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 24 | 24 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 283 | 283 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 32 | 32 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 93 | 93 | complete |

Total screened rows **1249** across the 12 branches → **992 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **ANT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 148.50 | **-4.24%** | 9.33 | 45.67 | 27.48 | EXTENDED |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 2.95 | **-9.51%** | 18.84 | 87.36 | — | EXTENDED |
| **QNT** | 3 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 67.00 | **-1.03%** | 11.44 | 83.22 | 33.74 | EXTENDED |
| **RGTI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `fresh+t1` | 12.78 | **-3.26%** | 9.71 | 48.26 | 28.63 | EXTENDED |

### What Tier-A is saying

Four names cleared the >=3-stylist bar, and **every one of them is EXTENDED** — Tier-A is **0 fresh / 4 extended**:
- **ANT** (Anthropic) — 3 stylists across 5 branch hits (Stockbee 4% breakout, Stockbee EP9M, TV EP9M, Qullamägi 5-day gainers, peoplewish). Close 148.50, **-4.24%** today: its **first session as a Nasdaq-100 constituent**, where investors booked profits after a six-day rally and it traded as much as 11% lower intraday before closing off the lows (Reuters / Bloomberg). It had already moved **+12.78%** on its screen session. ADR% 9.33, 14-day velocity 45.67, **m1 (5 sessions) +27.48%**. Extension: ATR% 8.54 (99.4th percentile of the $10B+ universe), **27.25% above its 20-DMA**. Quality gate `fail` — negative free cash flow yield.
- **LAES** — 3 stylists, **carried** (`t1`, fired on 2026-12-18). Close 2.95, **-9.51%** today, ADR% 18.84, 14-day velocity 87.36. The most extended name in the list: ATR% **18.48** (100.0th percentile), 7.56% above its 20-DMA on a $3-or-less price. It is also a parabolic-short candidate (a 5-session move of +25%+ that has already reversed).
- **QNT** — 3 stylists across 4 branch hits (Stockbee 4% breakout, Qullamägi 5-day gainers, peoplewish, Stockbee delayed entry point), **carried** (`t1`). Close 67.00, -1.03% today. ADR% 11.44, 14-day velocity 83.22, **m1 +33.74%**. Extension: ATR% 8.20 (99.2nd percentile), **38.63% above its 20-DMA**. RSI 74.
- **RGTI** — 3 stylists across 7 branch hits (4% breakout, EP9M twice, RS leaders, 5-day gainers, peoplewish, delayed entry point), `fresh+t1`. Close 12.78, **-3.26%** today. ADR% 9.71, 14-day velocity 48.26, **m1 +28.63%**. Extension: ATR% 8.45 (99.3rd percentile), **23.87% above its 20-DMA**.
**The honest reading:** the tiering is a state detector, so it keeps naming names that already ran. Two of the four (LAES, QNT) are carried from the 2026-12-18 session and carried rows measured **-6.79% at T+5 against -2.06% for fresh ones** — treat a carried Tier-A row as stale, not as a signal. The trigger-side names with move left are in Focus: CHPT, FLY, LUNR, JOBY (all `fresh+t1`).

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| ANT | 8.54 | 99.4 | 27.25 | yes |
| LAES | 18.48 | 100.0 | 7.56 | no |
| QNT | 8.20 | 99.2 | 38.63 | yes |
| RGTI | 8.45 | 99.3 | 23.87 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **AMPX** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 8.75 | **+0.46%** | 1.30 | 7.33 | 62.0 | 7.94 |
| **ANT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 148.50 | **-4.24%** | 1.37 | 8.54 | 72.2 | 9.33 |
| **ARQQ** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 20.44 | **-3.49%** | 0.77 | 14.46 | 57.4 | 18.94 |
| **BTDR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.12 | **-9.04%** | 0.82 | 17.14 | 40.9 | 13.72 |
| **CHPT** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 12.88 | **+8.60%** | 1.80 | 8.97 | 69.5 | 11.66 |
| **FLY** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish | `fresh+t1` | 22.13 | **+4.04%** | 1.30 | 8.46 | 56.7 | 8.66 |
| **JOBY** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.82 | **+1.06%** | 1.26 | 7.94 | 46.2 | 7.45 |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 2.95 | **-9.51%** | 0.71 | 18.48 | 54.0 | 18.84 |
| **LUNR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 11.20 | **+3.51%** | 1.27 | 8.49 | 56.3 | 8.34 |
| **QNT** | 3 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 67.00 | **-1.03%** | 1.11 | 8.20 | 74.0 | 11.44 |
| **RGTI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `fresh+t1` | 12.78 | **-3.26%** | 0.95 | 8.45 | 61.3 | 9.71 |
| **SMR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.01 | **-2.90%** | 1.47 | 11.93 | 37.7 | 9.26 |

Twelve names: the four Tier-A names plus **AMPX, ARQQ, BTDR, CHPT, FLY, JOBY, LUNR, SMR**.
- **Fresh and carried (`fresh+t1`, the trigger screen re-fired on today's settled bar):** **CHPT +8.60%** (RVOL 1.80, ADR% 11.66 — the heaviest relative volume in the list), **FLY +4.04%**, **LUNR +3.51%**, **JOBY +1.06%**, and the two Tier-A names **ANT -4.24%** and **RGTI -3.26%**.
- **Carried only (`t1`, fired on the 2026-12-18 session):** **LAES -9.51%**, **BTDR -9.04%** (ADR% 13.72, ATR% 17.14), **ARQQ -3.49%**, **SMR -2.90%** (RVOL 1.47), **QNT -1.03%**, **AMPX +0.46%**.
- **The carried cohort is the one that went backwards on the day.** LAES -9.51% and BTDR -9.04% are the two worst names in Focus, and three of the four carried rows closed red — the classic T+1 mis-read, and carried rows measured -6.79% at T+5 against -2.06% for fresh ones.
- **The valuation overlay on this cohort:** 811 symbols → **206 `pass` / 502 `fail` / 103 `unknown`**. A missing earnings line is disclosed as `unknown`, never counted as a flag; ANT fails on negative free cash flow yield, LAES on operating P/E, AMPX on free cash flow yield.
- **How to read the cohort:** the SETUP cohort is the half with move left (+3.25% at T+5 over 53 sessions, 65.2% beat) against -3.28% for the momentum-only cohort — and `origin_class` and `already_moved_pct` are published per row in `focus.csv`.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 206 | no red flag, and earnings data present |
| `fail` | 502 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 103 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-21

| Metric | Value |
|---|---|
| Universe | 1086 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **43.74%** / 40.15% / 41.80% |
| Advance / decline / unchanged | **677 / 399 / 10** (ratio 1.70) |
| Median name | +0.32% |
| VIX / VIX3M | **17.0 / 19.89** (VIX -2.24% from 17.39) |
| SPY / QQQ / RSP / IWM / QQQE | 731.48 (+0.56%) / 677.99 (+0.01%) / 214.79 (-0.12%) / 267.59 (+0.29%) / 115.76 (-0.08%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ASTS | AST SpaceMobile, Inc. | 32.83 | **+16.75%** |
| RIVN | Rivian Automotive, Inc. | 13.86 | **+10.26%** |
| CSGP | CoStar Group, Inc. | 33.13 | **+8.77%** |
| RBLX | Roblox Corporation | 78.08 | **+8.67%** |
| U | Unity Software Inc. | 54.13 | **+8.39%** |
| PS | Pershing Square Inc. | 37.56 | **+8.18%** |
| STLA | Stellantis N.V. | 3.09 | **+7.67%** |
| GM | General Motors Company | 91.43 | **+7.44%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ALAB | Astera Labs, Inc. | 224.49 | -6.70% |
| HAS | Hasbro, Inc. | 105.07 | -6.50% |
| NBIS | Nebius Group N.V. | 99.37 | -6.40% |
| BSP | Bending Spoons S.p.A. | 41.50 | -5.66% |
| GME | GameStop Corporation | 20.32 | -5.18% |
| CHTR | Charter Communications, Inc. | 174.92 | -4.89% |
| TECK | Teck Resources Ltd | 50.23 | -4.76% |
| TGT | Target Corporation | 159.19 | -4.58% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (24):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AEHR | 27.38 | 9.11 | 57.82 | +1.37% |
| ALAB | 28.63 | 8.75 | 224.49 | -6.70% |
| ALKS | 30.19 | 4.34 | 66.60 | -4.28% |
| ANT | 27.48 | 9.33 | 148.50 | -4.24% |
| CBRS | 35.33 | 9.02 | 141.38 | -0.80% |
| CRWV | 36.22 | 9.15 | 54.86 | -1.17% |
| EXK | 25.58 | 5.76 | 8.77 | +2.10% |
| FLEX | 25.24 | 6.22 | 87.51 | -1.46% |
| FLNC | 31.10 | 9.83 | 6.61 | +0.84% |
| FRVO | 45.65 | 9.47 | 17.81 | +1.31% |
| IONQ | 26.62 | 9.29 | 36.23 | -1.33% |
| JBL | 34.31 | 4.36 | 311.46 | -0.48% |
| LFTO | 25.78 | 6.88 | 34.66 | +2.51% |
| NBIS | 25.96 | 9.60 | 99.37 | -6.40% |
| NUAI | 30.26 | 12.77 | 5.00 | -9.26% |
| ORKA | 27.15 | 6.22 | 118.08 | -1.28% |
| P | 27.02 | 6.17 | 137.17 | +2.63% |
| QNT | 33.74 | 11.44 | 67.00 | -1.03% |
| RBRK | 25.90 | 7.24 | 139.40 | +6.21% |
| RGTI | 28.63 | 9.71 | 12.78 | -3.26% |
| RLAY | 29.59 | 5.60 | 25.37 | +1.44% |
| TWST | 32.45 | 7.55 | 139.03 | +6.63% |
| WOLF | 70.50 | 9.33 | 29.04 | -4.47% |
| XENE | 26.19 | 3.95 | 51.53 | -1.17% |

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

**Long / mean-reversion candidates (1):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| SLS | -34.72 | 10.20 | 10.77 | -0.37% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The Hernandez theme → group → leaders branch selected the top-3 theme ETFs **IBB, XLV and XLC** (biotech, health care, communication services) and pulled its leaders from the **Health Care** and **Communication Services** buckets — 93 names published as a screen in its own right (sector ETFs only; a single stock cannot displace a real sector theme), off a 290-name candidate pool.
- **The theme book is NOT today's tape.** Today was energy and communication services: Oil & Gas Pipelines 86.7% above its 20-DMA at a **+1.39%** average, Oil Refining/Marketing 80.0% at +1.11%, Aerospace & Defense 82.8% at +1.73%, Motor Vehicles 88.9% at **+5.24%** (RIVN and GM). Semiconductors sit **91.7%** above their 20-DMA — the strongest trend in the table — but averaged only **-0.77%** on the day, because ALAB -6.70% dragged the group.
- **The weak groups were financials and housing:** Major Banks only **14.1%** above its 20-DMA (+0.32% average), Multi-Line Insurance 8.3%, Financial Conglomerates 16.7%, Property/Casualty Insurance 13.3%, Railroads 0.0%, Homebuilding -1.33%. Integrated Oil rose 1.20% on the day while only 22.7% of the group is above its 20-DMA.
- **Why the theme branch still made the cut:** the funnel ranks on relative strength across periods, not on today's move, so it is deliberately slower than the trigger screens. Read it as the slow half of the book — the screens say what moved today, the theme book says which sector leaders are still in trend.

## Method, source health & caveats

| Source | What it served | Status |
|---|---|---|
| TradingView scanner (`scanner.tradingview.com/america/scan`) | the FRESH book, the 4 trigger branches, the 1,086-name breadth universe, the movers | ok — `totalCount` = rows fetched on every pull, no truncation |
| shibui MCP over the bridge (`/workspace/mcp_bridge.py`) | the 12 T+1 context branches, the CANSLIM growth half, the ADR% + GICS enrichment, the valuation overlay | ok — 12/12 branches, coverage asserted |
| Bridge `market-recap get_quotes` | the same-day official close for every book name | ok |
| Yahoo chart API (`^VIX`, `^VIX3M`) | the volatility pair | ok, but **FALLBACK** — the Cboe delayed-quote CDN returned **HTTP 403 (Cloudflare)** from this egress (first seen 2026-11-19, reproduced 2026-12-21). Both symbols read from the same 16:15:01 ET session bar, 1 pull, identical. |
| MCP availability probe (`probe_mcp.py`) | catalog state | `catalog_ok total=178 finance_tools=0` — no financial MCP is registered in this runtime; the bridge is the data path |
| Press — AP / Reuters / Bloomberg / WSJ / Yahoo Finance / Benzinga / GuruFocus, 2026-12-21 | the index closes, the ASTS satellite-partnership deal, the ANT Nasdaq-100 debut, the RIVN autonomy story | ok |

**degraded_sources: 1** — the Cboe volatility CDN (HTTP 403). The Yahoo fallback served the pair, so no field is missing from the artifact; the source that actually served the numbers is named in `breadth.md`.

**Not verified here:** no per-name news catalyst is claimed for the screen names beyond the three names press covers (ASTS, ANT, RIVN) and the index/sector context. Everything else in the book is a screen outcome, not a story.

**Cross-reference:** the intraday counterpart `breadth-snapshot.md` (cron #10, 14:00 ET) was NOT modified by this run — its content hash is asserted against the run baseline.

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on the **2026-12-21 settled bar** from the TradingView scanner, where `close` is the official 16:00 ET print. The CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-18**. Every row publishes `data_as_of` + `source`; the two are never blended.
- **Coverage asserted.** 12/12 branches were fetched as their own uncapped query and paged to completion — `rows_kept == rows_passing` on every branch (1,249 rows) → **992 distinct candidates**. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200).
- **Same-day prints.** The bridge `market-recap get_quotes` batch supplies today's official close for every book name, and that print is the close the tables use. A stale print would carry its own date, so it is visible rather than silently presented as today's move.
- **The valuation overlay is a label, not a filter.** 811 symbols → 206 `pass` / 502 `fail` / 103 `unknown`; nothing is dropped from the book for tripping a flag, and a missing earnings line is disclosed as `unknown`, never as a silent pass.
- **Per-stylist files** are split on the BUCKET name and written under the SLUG (`stockbee`, `qullamaggie`, `jeff_sun` → `jeff-sun.md`, `hernandez` → `ariel-hernandez.md`, `peoplewish`); all five files carry rows (678 / 107 / 158 / 95 / 285 table rows).
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
- **The breadth numbers are the cron day's settled close** (TradingView scanner post-close), while the screen metrics in the same document describe the previous session. The shibui T+1 breadth read is kept as a cross-check, not as the published number — the populations differ (1,086 TV names vs shibui's large-cap proxy).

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
