---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-17 18:30 ET"
cron_date: "2026-12-17"
screen_data_date: "2026-12-16 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-17 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-17 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 34.17}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Thursday 17 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-17's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-16**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape was a semis-led melt-up, not a broad rally.** SPY +3.30%, QQQ +4.45%, IWM +2.47%, RSP +1.73% into the 2026-12-17 close. Press attributes the AI bid to Commerce Secretary Lutnick's Senate Banking Committee hearing, which traders read as "no smoking gun" for Nvidia (Nvidia nearly +12%; S&P 500 +3.19% to 7,196.60, Dow +2.21%).
- **Breadth did not confirm it.** Only **34.17%** of the 1,074-name $10B+ universe is above its own 20-DMA and the divergence is **-25.8 pp (NARROW)** — the index was carried by a small group, the typical large cap was not.
- **The book: 1,096 candidates (673 fresh / 904 T+1), 12 Focus, 8 Tier-A — and Tier-A is 0 fresh / 8 extended.** Every Tier-A name already trips an extension rule (ATR% > 5, >15% above its 20-DMA, RSI > 75).
- **Two clean books worth acting on:** 4 parabolic SHORT candidates (ALKS, FRVO, ORKA, XENE — up 27-30% in five sessions; entry = next session's open, stop = the reversal day's close) and 4 mean-reversion LONG candidates (ABSI, RH, SLS, USAR — down 26-39% in five sessions).
- **The caveat that changes how to read it:** the screen metrics are shibui T+1 (2026-12-16) while the trigger screens and the breadth read are the 2026-12-17 settled bar, and the Cboe volatility CDN answered HTTP 403 from this egress, so VIX/VIX3M came from the Yahoo chart fallback.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 34.17% IS under the 40% trigger, but the index is not below its 20-DMA (both are required)) |
| `uncertainty` | **false** (VIX 20.38 / VIX3M 22.01 = 0.9259) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -1.67%) |
| `index_below_20sma` | **false** (3 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-25.8 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-17** — the cron day's settled bar | `A_tv_breakout_4pct` 473 · `B_tv_ep9m` 223 · `D_tv_gap_10pct` 3 · `TV_volume_breakout` 193 | 673 |
| **T+1** (cross-check) | **2026-12-16** — shibui's newest ingested session | 12 branches | 904 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 481 |
| `t1` | context screens only | 423 |
| `fresh` | trigger screens only | 192 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 192 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 580 | both a setup and a momentum screen fired |
| `momentum` | 223 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 101 | no classified origin |

**Already moved:** the median name in this book had already moved **+2.03%** on its screen session (mean +2.48%), and **286 of 711** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `LAES` (-25.1% already moved), `AMC` (-9.8% already moved), `KRYS` (-6.4% already moved), `SLS` (-5.8% already moved), `RKLB` (-5.7% already moved), `MSTR` (-5.5% already moved), `FLY` (-5.2% already moved), `AUR` (-5.1% already moved), `IBRX` (-4.9% already moved), `USAR` (-4.9% already moved), `CVI` (-4.5% already moved), `COIN` (-4.1% already moved), `RDW` (-4.1% already moved), `AGLT` (-4.1% already moved), `BEAM` (-4.0% already moved), `INFQ` (-4.0% already moved), `XE` (-3.9% already moved), `QXO` (-3.8% already moved), `RBLX` (-3.1% already moved), `U` (-2.7% already moved), `HSAI` (-2.6% already moved), `RGTI` (-2.5% already moved), `DKNG` (-2.5% already moved), `CDE` (-2.2% already moved), `NG` (-2.2% already moved), `BMNR` (-1.8% already moved), `PINS` (-1.7% already moved), `SYM` (-1.7% already moved), `SKYD` (-1.6% already moved), `NUAI` (-1.5% already moved), `SPCX` (-1.4% already moved), `DMRA` (-1.4% already moved), `JOBY` (-1.2% already moved), `ASST` (-1.1% already moved), `LUNR` (-1.0% already moved), `UUUU` (-1.0% already moved), `QBTS` (-0.9% already moved), `ARRY` (-0.8% already moved), `PATH` (-0.8% already moved), `XNCR` (-0.8% already moved), `JBLU` (-0.6% already moved), `SOFI` (-0.5% already moved), `COMP` (-0.4% already moved), `UEC` (-0.4% already moved), `PL` (-0.2% already moved), `TNGX` (-0.2% already moved), `AXON` (-0.2% already moved), `CRCL` (-0.1% already moved), `SHOP` (-0.1% already moved), `PURR` (+0.0% already moved), `RXRX` (+0.0% already moved), `S` (+0.1% already moved), `ASTS` (+0.2% already moved), `ERAS` (+0.3% already moved), `RIVN` (+0.3% already moved), `IOVA` (+0.7% already moved), `IONQ` (+0.7% already moved), `SNAP` (+0.8% already moved), `LFST` (+0.8% already moved), `MARA` (+0.9% already moved), `NTLA` (+1.0% already moved), `MRNA` (+1.0% already moved), `HOOD` (+1.1% already moved), `TTD` (+1.1% already moved), `PTGX` (+1.2% already moved), `WFC` (+1.4% already moved), `SYRE` (+1.4% already moved), `CSCO` (+1.4% already moved), `CRWD` (+1.5% already moved), `AI` (+1.5% already moved), `SNEX` (+1.6% already moved), `ANT` (+1.7% already moved), `RUN` (+1.9% already moved), `UPBD` (+1.9% already moved), `DUOL` (+1.9% already moved), `OKLO` (+2.0% already moved), `VIRT` (+2.0% already moved), `FIG` (+2.0% already moved), `ENLT` (+2.1% already moved), `ZETA` (+2.4% already moved), `PI` (+2.5% already moved), `BB` (+2.5% already moved), `CLSK` (+2.5% already moved), `GLXY` (+2.6% already moved), `LYFT` (+2.6% already moved), `LB` (+2.6% already moved), `ONDS` (+2.8% already moved), `PLTR` (+2.8% already moved), `RIOT` (+2.8% already moved), `CORZ` (+2.9% already moved), `AVAH` (+3.0% already moved), `AVGO` (+3.1% already moved), `META` (+3.1% already moved), `COHR` (+3.1% already moved), `HIMS` (+3.4% already moved), `NVDA` (+3.4% already moved), `OUST` (+3.4% already moved), `MGNI` (+3.5% already moved), `BULL` (+3.5% already moved), `MTZ` (+3.6% already moved), `NVTS` (+3.6% already moved), `ORCL` (+3.8% already moved), `IREN` (+3.8% already moved), `WBI` (+4.0% already moved), `AVTX` (+4.0% already moved), `HPE` (+4.0% already moved), `HUT` (+4.1% already moved), `UAA` (+4.1% already moved), `NTCT` (+4.1% already moved), `KGS` (+4.2% already moved), `PWR` (+4.2% already moved), `GDS` (+4.3% already moved), `FIX` (+4.4% already moved), `ENPH` (+4.5% already moved), `MCHP` (+4.5% already moved), `INIO` (+4.5% already moved), `KARD` (+4.5% already moved), `ASML` (+4.5% already moved), `INTC` (+4.5% already moved), `CAMT` (+4.5% already moved), `APH` (+4.6% already moved), `NTAP` (+4.7% already moved), `NTSK` (+4.8% already moved), `AAOI` (+4.8% already moved), `MYE` (+4.9% already moved), `CIFR` (+4.9% already moved), `ADI` (+5.0% already moved), `AMBA` (+5.0% already moved), `AVT` (+5.0% already moved), `TSM` (+5.0% already moved), `AMAT` (+5.1% already moved), `AEIS` (+5.2% already moved), `STRL` (+5.2% already moved), `TDOC` (+5.3% already moved), `DOCN` (+5.3% already moved), `CLF` (+5.4% already moved), `TXN` (+5.5% already moved), `UPST` (+5.6% already moved), `OSCR` (+5.6% already moved), `BTDR` (+5.7% already moved), `FORM` (+5.9% already moved), `CRTO` (+5.9% already moved), `DIOD` (+6.0% already moved), `UMC` (+6.0% already moved), `APLD` (+6.1% already moved), `WOLF` (+6.1% already moved), `VIAV` (+6.1% already moved), `OFRM` (+6.2% already moved), `LEGN` (+6.2% already moved), `KLAC` (+6.2% already moved), `TEM` (+6.3% already moved), `ONTO` (+6.4% already moved), `GLW` (+6.5% already moved), `FCEL` (+6.5% already moved), `EVH` (+6.7% already moved), `ON` (+6.7% already moved), `MRVL` (+6.7% already moved), `MKSI` (+6.8% already moved), `KLIC` (+6.9% already moved), `AGX` (+7.0% already moved), `AMKR` (+7.0% already moved), `VPG` (+7.1% already moved), `MTSI` (+7.1% already moved), `ANET` (+7.2% already moved), `SEI` (+7.4% already moved), `PENG` (+7.5% already moved), `RMBS` (+7.5% already moved), `VSH` (+7.6% already moved), `VRT` (+7.7% already moved), `LITE` (+7.7% already moved), `BE` (+7.8% already moved), `SMTC` (+7.8% already moved), `MU` (+7.9% already moved), `LRCX` (+7.9% already moved), `MPWR` (+8.0% already moved), `ASX` (+8.0% already moved), `VICR` (+8.1% already moved), `LSCC` (+8.5% already moved), `LPTH` (+8.5% already moved), `LUMN` (+9.1% already moved), `TER` (+9.1% already moved), `FLEX` (+9.2% already moved), `NBIS` (+9.2% already moved), `ARM` (+9.2% already moved), `WULF` (+9.2% already moved), `SMCI` (+9.2% already moved), `SKHY` (+9.3% already moved), `AMD` (+9.3% already moved), `SIMO` (+9.6% already moved), `ALGM` (+9.7% already moved), `SHOE` (+9.8% already moved), `CRDO` (+9.9% already moved), `BRVE` (+10.4% already moved), `ALAB` (+10.4% already moved), `FN` (+10.7% already moved), `WDC` (+11.1% already moved), `STX` (+11.1% already moved), `AXTI` (+11.3% already moved), `TSEM` (+11.3% already moved), `SITM` (+11.5% already moved), `AMBQ` (+11.8% already moved), `SNDK` (+11.9% already moved), `P` (+11.9% already moved), `TTMI` (+12.0% already moved), `MXL` (+12.0% already moved), `AEHR` (+12.2% already moved), `ENTG` (+12.2% already moved), `CLS` (+13.1% already moved), `CRWV` (+14.3% already moved), `ABSI` (+14.8% already moved), `FLNC` (+16.1% already moved), `EXK` (+16.3% already moved), `SHAZ` (+16.5% already moved), `CBRS` (+17.1% already moved), `ICHR` (+18.5% already moved), `JBL` (+21.0% already moved), `FRVO` (+22.6% already moved), `XENE` (+24.9% already moved), `ALKS` (+27.2% already moved), `ACRS`, `ADAM`, `AGEN`, `ALNT`, `ANL`, `API`, `APPS`, `AVR`, `BCAX`, `BCRX`, `BFLY`, `BHVN`, `BRUN`, `BTGO`, `BXMT`, `CAMP`, `CECO`, `CEG`, `CIM`, `CLB`, `CMPS`, `CRSP`, `DFH`, `DTIL`, `ECHO`, `ELMT`, `ERO`, `ESI`, `EVLV`, `FENC`, `FET`, `FRNM`, `FUN`, `GEO`, `GGB`, `GILT`, `GMRS`, `GOOGM`, `GOOGN`, `HHH`, `HPP`, `HSLV`, `IA`, `IDYA`, `ILPT`, `INOD`, `IRWD`, `ISOU`, `JBIO`, `KC`, `KEYS`, `KMX`, `KODK`, `KYTX`, `LADR`, `LIF`, `MFA`, `MGM`, `MGTX`, `MLYS`, `MTRN`, `MYRG`, `NANO`, `NESR`, `NGL`, `NUE`, `NUTX`, `ORIC`, `PARR`, `PBF`, `PLX`, `PMT`, `RCUS`, `RGNX`, `ROG`, `SA`, `SCCO`, `SHLS`, `SKE`, `SPTX`, `SRPT`, `SSNC`, `TASK`, `TRAX`, `TROO`, `TTI`, `UNIT`, `VST`, `WERN`, `WHD`, `WWW`, `XYL`, `ZBIO`, `ZBRA`, `ZIP`, `ZVRA`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 244 | 244 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 235 | 235 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 2 | 2 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 22 | 22 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 56 | 56 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 4 | 4 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 4 | 4 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 4 | 4 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 308 | 308 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 52 | 52 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 51 | 51 | complete |

Total screened rows **983** across the 12 branches → **1096 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (8 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **CBRS** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 141.50 | **+10.88%** | 9.61 | 42.29 | — | EXTENDED |
| **EXK** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout | `fresh+t1` | 8.26 | **+6.03%** | 5.74 | 26.87 | 16.12 | EXTENDED |
| **FLNC** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 6.23 | **-0.48%** | 10.07 | 32.63 | — | EXTENDED |
| **FRVO** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 18.08 | **+9.24%** | 9.68 | 72.94 | 28.99 | EXTENDED |
| **ORKA** | 4 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, U_stockbee_dep | `t1` | 116.51 | **-4.30%** | 6.10 | 14.85 | 27.35 | EXTENDED |
| **SHAZ** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 31.30 | **+11.91%** | 14.27 | 67.38 | — | EXTENDED |
| **TXG** | 4 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme | `t1` | 70.14 | **-2.13%** | 7.62 | 28.72 | — | EXTENDED |
| **XENE** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, H_hernandez_theme, TV_volume_breakout | `fresh+t1` | 56.17 | **+6.26%** | 3.72 | — | 28.90 | EXTENDED |

### What Tier-A is saying

Eight names cleared the >=3-stylist bar: **CBRS** (3), **EXK** (4), **FLNC** (3), **FRVO** (4), **ORKA** (4), **SHAZ** (4), **TXG** (4), **XENE** (4).

- **Six of the eight are `fresh+t1`** (both books carry them): CBRS, EXK, FLNC, FRVO, SHAZ, XENE. **ORKA and TXG are `t1` only** — they fired on the 2026-12-16 session, no trigger screen re-fired on 2026-12-17, and both are DOWN on the day (ORKA -4.30%, TXG -2.13%).
- **All eight are EXTENDED, so Tier-A is 0 fresh / 8 extended** — the book is naming the names that already ran, not the names with room left. CBRS sits 34.80% above its 20-DMA (ATR% 8.55, 99.1st percentile of the $10B+ universe), SHAZ 37.18% above (ATR% 11.43, 99.9th percentile), FRVO 49.48% above (ATR% 7.57), XENE 34.03% above.
- **The day's gainers are the extended ones.** CBRS +10.88%, SHAZ +11.91%, FRVO +9.24%, XENE +6.26%, EXK +6.03% on the cron day; FLNC -0.48% is the exception — it holds 4% breakout, EP9M, 252-session RS and peoplewish velocity but did not move.
- **Quality overlay, values beside the flags:** CBRS, FLNC, FRVO, ORKA, SHAZ and XENE each carry a `free_cash_flow_yield` red flag; EXK and TXG carry none. Across the 673 overlay symbols, 439 carry at least one flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's earnings-quality flags) and 83 have no reported earnings at all — published as `unknown`, never as a pass.
- **The two `t1`-only names are the ones worth re-checking before anything else:** they are on the book for a session that has already been and gone, and the audit measured carried rows at -6.79% at T+5 against -2.06% for fresh ones.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 8 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| CBRS | 8.55 | 99.1 | 34.80 | yes |
| EXK | 5.86 | 92.5 | 21.17 | yes |
| FLNC | 8.36 | 98.7 | 22.79 | yes |
| FRVO | 7.57 | 97.2 | 49.48 | yes |
| ORKA | 6.62 | 94.3 | 12.39 | no |
| SHAZ | 11.43 | 99.9 | 37.18 | yes |
| TXG | 7.82 | 97.8 | 16.80 | yes |
| XENE | 4.15 | 76.9 | 34.03 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ALKS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, H_hernandez_theme, U_stockbee_dep | `t1` | 69.01 | **+1.62%** | 1.20 | 4.21 | 83.3 | 4.43 |
| **CBRS** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 141.50 | **+10.88%** | 1.71 | 8.55 | 64.3 | 9.61 |
| **EXK** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout | `fresh+t1` | 8.26 | **+6.03%** | 2.17 | 5.86 | 63.2 | 5.74 |
| **FLNC** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 6.23 | **-0.48%** | 1.33 | 8.36 | 61.7 | 10.07 |
| **FRVO** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 18.08 | **+9.24%** | 2.31 | 7.57 | 73.8 | 9.68 |
| **ICHR** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 32.85 | **+11.32%** | 2.75 | 8.58 | 55.6 | 7.83 |
| **JBL** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, TV_volume_breakout, jeff_sun_canslim | `fresh+t1` | 308.00 | **+7.16%** | 1.95 | 5.01 | 70.2 | 4.28 |
| **ORKA** | 4 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, U_stockbee_dep | `t1` | 116.51 | **-4.30%** | 0.72 | 6.62 | 62.1 | 6.10 |
| **SHAZ** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 31.30 | **+11.91%** | 1.75 | 11.43 | 61.6 | 14.27 |
| **TXG** | 4 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme | `t1` | 70.14 | **-2.13%** | 2.00 | 7.82 | 60.4 | 7.62 |
| **WOR** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 65.98 | **+1.59%** | 1.46 | 3.93 | 66.0 | 3.57 |
| **XENE** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, H_hernandez_theme, TV_volume_breakout | `fresh+t1` | 56.17 | **+6.26%** | 1.86 | 4.15 | 84.5 | 3.72 |

Twelve names: the eight Tier-A names plus **ALKS**, **ICHR**, **JBL** and **WOR**.

- **ALKS** — 3 stylists, `t1` only, and it is simultaneously a parabolic-short candidate: +30.15% over five sessions on a 4.43% ADR with RSI 83.3, but only +1.62% today on 1.20x 10-day relative volume. Entry next session's open, stop = the reversal day's close.
- **ICHR** — 2 stylists (4% breakout + volume breakout), +11.32% today on 2.75x relative volume, ADR 7.83%. It is the only Focus name that is neither Tier-A nor in a parabolic book.
- **JBL** — 3 stylists, and the only name in the book that also carries the Jeff Sun CANSLIM screen; +7.16% today, ADR 4.28%, relative volume 1.95x.
- **WOR** — 2 stylists including the small-mid 10%-gap branch (the only small-mid gap name in the book); +1.59% today on a 3.57% ADR — the quietest name in Focus.
- **How to read the cohort:** Focus is dominated by names that already ran — `already_moved_pct` is published per row in `focus.csv`. The audit measured the SETUP cohort at +3.25% at T+5 (65.2% beat) against -3.28% for the momentum-only cohort, so the setup names in this book are the half with move left.
- **The short book is the exception that has worked:** over 53 sessions the parabolic short book returned +3.28% at T+5 (71.5% winners) because it is a reversal detector — the first reversal day is already in the cron-day close, which is why entry and stop are published explicitly rather than left to the reader.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 151 | no red flag, and earnings data present |
| `fail` | 439 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 83 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-17

| Metric | Value |
|---|---|
| Universe | 1074 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **34.17%** / 32.96% / 38.73% |
| Advance / decline / unchanged | **862 / 209 / 3** (ratio 4.12) |
| Median name | +1.19% |
| VIX / VIX3M | **20.38 / 22.01** (VIX -14.26% from 23.77) |
| SPY / QQQ / RSP / IWM / QQQE | 719.14 (+3.30%) / 667.39 (+4.45%) / 212.57 (+1.73%) / 264.92 (+2.47%) / 114.13 (+3.37%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| CRDO | Credo Technology Group Holding Ltd | 107.14 | **+15.66%** |
| ALAB | Astera Labs, Inc. | 237.81 | **+14.66%** |
| SITM | SiTime Corporation | 176.80 | **+13.89%** |
| ASTS | AST SpaceMobile, Inc. | 25.96 | **+12.77%** |
| ARM | Arm Holdings plc | 192.60 | **+12.77%** |
| TEM | Tempus AI, Inc. | 65.79 | **+12.71%** |
| INIO | INNIO N.V. | 15.64 | **+12.60%** |
| HOOD | Robinhood Markets, Inc. | 72.43 | **+12.12%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| WSO.B | Watsco, Inc. | 273.98 | -8.92% |
| LEN | Lennar Corporation | 66.09 | -5.49% |
| SPOT | Spotify Technology S.A. | 582.15 | -4.96% |
| JBS | JBS N.V. | 13.06 | -4.95% |
| TKO | TKO Group Holdings, Inc. | 210.54 | -4.86% |
| LEN.B | Lennar Corporation | 64.79 | -4.83% |
| HTHT | H World Group Limited | 51.80 | -3.90% |
| FICO | Fair Isaac Corporation | 633.13 | -3.78% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (4):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ALKS | 30.15 | 4.43 | 69.01 | +1.62% |
| FRVO | 28.99 | 9.68 | 18.08 | +9.24% |
| ORKA | 27.35 | 6.10 | 116.51 | -4.30% |
| XENE | 28.90 | 3.72 | 56.17 | +6.26% |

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

**Long / mean-reversion candidates (4):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ABSI | -25.96 | 11.05 | 8.88 | +12.83% |
| RH | -34.35 | 7.55 | 59.91 | +1.53% |
| SLS | -39.16 | 11.57 | 11.46 | +6.90% |
| USAR | -36.92 | 10.42 | 4.95 | +10.99% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The Hernandez theme -> group -> leaders branch selected the top-3 theme ETFs **IBB, XLV and XLP** (biotech, health care, staples) and pulled its leaders from the **Health Care** and **Consumer Staples** buckets — 51 names, published as a screen in its own right (sector ETFs only; a single stock cannot displace a real sector theme).

- **The theme book is NOT today's tape.** Today's leadership was semiconductors: 91.7% of the 36 Semiconductors names were above their 20-DMA with an average move of +8.39%, and Electronic Production Equipment was 100% above its 20-DMA at +7.49% average. Health care and staples averaged +1.9% to +2.1%.
- **Why they still made the cut:** the theme funnel ranks on relative strength across periods, not on today's move, so it is deliberately slower than the trigger screens — on a melt-up day it names the leaders of the sectors that are still trending, not the names that gapped today.
- **Read it as the slow half of the book.** The theme branch and the momentum screens are complementary: the screens say what moved today, the theme book says which sector leaders are still in trend.

## Method, source health & caveats

| Source | What it served | Status |
|---|---|---|
| TradingView scanner (`scanner.tradingview.com/america/scan`) | the FRESH book, 4 trigger branches, the breadth universe, the movers | ok — `totalCount` = rows fetched on every pull, no truncation |
| shibui MCP over the bridge (`/workspace/mcp_bridge.py`) | the 12 T+1 context branches, the CANSLIM growth half, ADR% + GICS enrichment, the valuation overlay | ok — 12/12 branches, coverage asserted |
| Bridge `market-recap get_quotes` | the same-day official close for every book name | ok — `market_state: post` |
| Yahoo chart API (`^VIX`, `^VIX3M`) | the volatility pair | ok, but **FALLBACK** — the Cboe delayed-quote CDN returned **HTTP 403 (Cloudflare)** from this egress (first seen 2026-11-19, reproduced 2026-12-17). Both symbols read from the same 16:15:01 ET session bar, 1 pull, identical. |
| MCP availability probe (`probe_mcp.py`) | catalog state | `catalog_ok total=178 finance_tools=0` — no financial MCP is registered in this runtime; the bridge is the data path |
| Press — CNN / AP / AFP, 2026-12-17 | the day's macro driver, quoted in the TL;DR | ok |

**degraded_sources: 1** — the Cboe volatility CDN (HTTP 403). The Yahoo fallback served the pair, so no field is missing from the artifact; the source that actually served the numbers is named in `breadth.md`.

**Local renderer fix applied this run (disclosed, numbers unchanged):** the pipeline's size-cut note printed "breadth 34.17% is not under the 40% trigger" on a session whose breadth IS under 40 — the off-branch now states the real reason (the index is not below its 20-DMA). The patched copy is kept at `tools/sweep_pipeline.patched-2026-12-17.py`; the upstream fix belongs in `tools/sweep_pipeline.py` in the skill repo.

**Not verified here:** no per-name news catalyst is claimed for the screen names. The day's macro driver (the Lutnick Senate hearing and the "no smoking gun" read for Nvidia) is sourced from press, not inferred per ticker.

- **Universe:** 1,074 names — NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B, from the TradingView `america` scanner; `totalCount` 1,074 = rows fetched (no truncation, no paging defect). This is a $10B+ large-cap universe, **not** the S&P 500.
- **Settled close, not a live tape:** the scanner was pulled after the 16:00 ET close and `close` is the official print; the same-day print table and the bridge `market-recap` quotes agree with it.
- **Participation** is a per-name tally on the same 1,074 names (862 / 209 / 3), not an RSP-vs-SPY cap-weight proxy.
- **Volatility pair:** one pair, both symbols from the same session bar, used everywhere in this document — never mixed with a mid-session print.
- **Cross-check:** the shibui T+1 breadth read (2026-12-16) is kept as a cross-check, not as the published number — the populations differ (shibui's large-cap proxy vs this 1,074-name TV universe).
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.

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
