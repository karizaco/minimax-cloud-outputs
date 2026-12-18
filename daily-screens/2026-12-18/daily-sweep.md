---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-18 18:30 ET"
cron_date: "2026-12-18"
screen_data_date: "2026-12-17 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-18 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-18 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 41.31}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Friday 18 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-18's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-17**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape: a third straight index gain, led by tech.** S&P 500 +1.46% to 7,301.33, Nasdaq composite +1.92% to 24,888.18, Dow +1.23% to 49,574.63, Russell 2000 +0.72% to 2,687.17 — the S&P's best three-day stretch since two Aprils ago (AP / portfolio-terminal, 2026-12-18). In ETFs: SPY +1.15%, QQQ +1.57%, RSP +1.16%, IWM +0.71%.
- **Participation was real; the trend is still not repaired.** 809 advances / 265 declines / 8 unchanged on the same 1,082-name $10B+ universe (ratio 3.05, net +544, median +0.75%), yet only **41.31%** (447) sit above their own 20-DMA and the divergence is **-38.69 pp, NARROW**.
- **Leadership was the quantum / AI complex; the losers were single-name.** QNT +16.24% (a five-session run of +23%), ANT +12.78%, IONQ +11.10%, RBRK +9.67%, APP +9.25%; against that WSO.B -8.92%, NKE -6.65% (after a weak Thursday sales report and a hiring/travel freeze — lowest close since 2013, Reuters) and MU -6.22% (the post-earnings reversal).
- **The book: 1,236 candidates — 726 on the fresh 2026-12-18 bar, 1,082 in the T+1 cross-check.** 12 Focus names and only **2 Tier-A**, and Tier-A is **0 fresh / 2 extended**: ALAB (4 stylists) and WOLF (3) are both carried from the 2026-12-17 session and both had already run.
- **The caveat that changes how you read it:** the CONTEXT screens are shibui T+1 (2026-12-17) while the TRIGGER screens and the breadth read are today's settled bar; the Cboe volatility CDN answered HTTP 403, so VIX/VIX3M came from the Yahoo fallback; and the only book with a measured edge is the parabolic SHORT list (18 names — entry next session's open, stop = the reversal day's close).

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 41.31% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 17.39 / VIX3M 20.29 = 0.8571) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -0.55%) |
| `index_below_20sma` | **false** (4 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-38.7 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-18** — the cron day's settled bar | `A_tv_breakout_4pct` 284 · `B_tv_ep9m` 399 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 343 | 726 |
| **T+1** (cross-check) | **2026-12-17** — shibui's newest ingested session | 12 branches | 1082 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 572 |
| `t1` | context screens only | 510 |
| `fresh` | trigger screens only | 154 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 259 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 512 | both a setup and a momentum screen fired |
| `momentum` | 362 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 103 | no classified origin |

**Already moved:** the median name in this book had already moved **+4.83%** on its screen session (mean +5.07%), and **501 of 822** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `FCEL` (-6.5% already moved), `CAR` (-4.1% already moved), `ESTC` (-3.8% already moved), `LAES` (-3.3% already moved), `ACN` (-3.1% already moved), `CMG` (-2.5% already moved), `GRND` (-2.0% already moved), `MIRM` (-1.2% already moved), `SHOP` (-1.0% already moved), `AVPT` (-0.9% already moved), `YOU` (-0.6% already moved), `BAH` (-0.6% already moved), `FLNC` (-0.5% already moved), `CMCSA` (-0.2% already moved), `COMP` (-0.1% already moved), `ACI` (+0.1% already moved), `PATH` (+0.2% already moved), `UAA` (+0.2% already moved), `CAI` (+0.3% already moved), `JOBY` (+0.3% already moved), `RDWR` (+0.4% already moved), `APP` (+0.4% already moved), `CHTR` (+0.5% already moved), `RSKD` (+0.6% already moved), `CHWY` (+0.6% already moved), `IP` (+0.7% already moved), `S` (+0.7% already moved), `FIG` (+0.7% already moved), `QLYS` (+0.7% already moved), `BEP` (+0.8% already moved), `BSP` (+0.8% already moved), `BEPC` (+0.9% already moved), `FSLY` (+0.9% already moved), `SGRY` (+1.0% already moved), `NTSK` (+1.0% already moved), `CHKP` (+1.1% already moved), `MH` (+1.1% already moved), `SMR` (+1.1% already moved), `WING` (+1.2% already moved), `VZ` (+1.3% already moved), `W` (+1.3% already moved), `RIVN` (+1.5% already moved), `T` (+1.5% already moved), `OKTA` (+1.5% already moved), `GEN` (+1.6% already moved), `LUMN` (+1.7% already moved), `NSIT` (+1.7% already moved), `TENB` (+1.7% already moved), `JBLU` (+1.8% already moved), `AKAM` (+1.9% already moved), `LMND` (+1.9% already moved), `ATEN` (+2.0% already moved), `U` (+2.0% already moved), `CLF` (+2.0% already moved), `COCO` (+2.1% already moved), `NCLH` (+2.1% already moved), `KDK` (+2.1% already moved), `MP` (+2.1% already moved), `HPQ` (+2.2% already moved), `XOM` (+2.2% already moved), `CCL` (+2.3% already moved), `PANW` (+2.4% already moved), `BB` (+2.4% already moved), `CDNA` (+2.4% already moved), `VIA` (+2.4% already moved), `BKD` (+2.4% already moved), `IOVA` (+2.5% already moved), `WULF` (+2.5% already moved), `TTD` (+2.5% already moved), `CRWD` (+2.5% already moved), `RPD` (+2.5% already moved), `ZS` (+2.6% already moved), `RAL` (+2.6% already moved), `RELY` (+2.6% already moved), `CDE` (+2.6% already moved), `FOUR` (+2.7% already moved), `RDDT` (+2.8% already moved), `RBLX` (+2.9% already moved), `VG` (+3.0% already moved), `BTDR` (+3.0% already moved), `BKR` (+3.0% already moved), `FTNT` (+3.1% already moved), `LIFE` (+3.1% already moved), `CORZ` (+3.2% already moved), `MIR` (+3.4% already moved), `TSLA` (+3.4% already moved), `PUBM` (+3.5% already moved), `SPCX` (+3.5% already moved), `KSS` (+3.5% already moved), `SLB` (+3.6% already moved), `SEDG` (+3.6% already moved), `PRIM` (+3.8% already moved), `TLN` (+3.8% already moved), `ACHR` (+3.8% already moved), `META` (+3.8% already moved), `ERAS` (+3.8% already moved), `KKR` (+4.0% already moved), `WBTN` (+4.1% already moved), `NUE` (+4.1% already moved), `PL` (+4.2% already moved), `SSNC` (+4.2% already moved), `CSCO` (+4.2% already moved), `TEN` (+4.2% already moved), `PINS` (+4.3% already moved), `QXO` (+4.3% already moved), `HIMS` (+4.3% already moved), `SEZL` (+4.4% already moved), `IOND` (+4.5% already moved), `KRMN` (+4.5% already moved), `AMC` (+4.6% already moved), `IQMX` (+4.6% already moved), `INOD` (+4.6% already moved), `ANT` (+4.6% already moved), `MDA` (+4.6% already moved), `GILT` (+4.7% already moved), `RIOT` (+4.7% already moved), `LASR` (+4.7% already moved), `HRMY` (+4.8% already moved), `AMPX` (+4.8% already moved), `P` (+4.8% already moved), `SNDK` (+4.9% already moved), `SLGL` (+5.0% already moved), `HUT` (+5.0% already moved), `IBRX` (+5.0% already moved), `CVI` (+5.0% already moved), `PTON` (+5.1% already moved), `SNAP` (+5.1% already moved), `SDRL` (+5.1% already moved), `APH` (+5.2% already moved), `EVLV` (+5.2% already moved), `FET` (+5.2% already moved), `SOFI` (+5.3% already moved), `APLD` (+5.3% already moved), `LBTYB` (+5.3% already moved), `PURR` (+5.4% already moved), `RBRK` (+5.5% already moved), `RKLB` (+5.5% already moved), `TWST` (+5.5% already moved), `LOCO` (+5.5% already moved), `ETON` (+5.5% already moved), `CRSR` (+5.6% already moved), `MGNI` (+5.6% already moved), `EFOR` (+5.7% already moved), `XE` (+5.8% already moved), `AXON` (+6.0% already moved), `CWH` (+6.0% already moved), `MASS` (+6.0% already moved), `EXK` (+6.0% already moved), `RARE` (+6.1% already moved), `FLY` (+6.2% already moved), `AG` (+6.2% already moved), `HPE` (+6.3% already moved), `CEG` (+6.4% already moved), `TXN` (+6.5% already moved), `PLTR` (+6.5% already moved), `SKHY` (+6.6% already moved), `RIG` (+6.6% already moved), `FIGR` (+6.7% already moved), `ORCL` (+6.8% already moved), `FPS` (+6.8% already moved), `SLS` (+6.9% already moved), `AUR` (+7.0% already moved), `FLEX` (+7.0% already moved), `UEC` (+7.0% already moved), `PI` (+7.1% already moved), `LEU` (+7.1% already moved), `AMAT` (+7.1% already moved), `LFTO` (+7.1% already moved), `RUM` (+7.2% already moved), `MU` (+7.2% already moved), `MCHP` (+7.2% already moved), `QBTS` (+7.2% already moved), `COIN` (+7.3% already moved), `DOCN` (+7.3% already moved), `IREN` (+7.3% already moved), `KLAC` (+7.4% already moved), `NTAP` (+7.4% already moved), `WBI` (+7.4% already moved), `LBRT` (+7.5% already moved), `ANET` (+7.6% already moved), `TRXB` (+7.7% already moved), `XNDU` (+7.7% already moved), `QNT` (+7.8% already moved), `RUN` (+7.8% already moved), `BFLY` (+7.8% already moved), `AVGO` (+7.9% already moved), `RGTI` (+8.0% already moved), `LRCX` (+8.0% already moved), `MARA` (+8.1% already moved), `DKNG` (+8.2% already moved), `LEGN` (+8.2% already moved), `ADIG` (+8.3% already moved), `DELL` (+8.4% already moved), `UUUU` (+8.6% already moved), `NUAI` (+8.6% already moved), `NNE` (+8.6% already moved), `LUNR` (+8.7% already moved), `OKLO` (+8.7% already moved), `ASX` (+8.7% already moved), `AVEX` (+9.0% already moved), `MRAM` (+9.2% already moved), `INTC` (+9.2% already moved), `FRVO` (+9.2% already moved), `WDC` (+9.3% already moved), `BULL` (+9.3% already moved), `RDW` (+9.3% already moved), `AXTI` (+9.4% already moved), `CRWV` (+9.4% already moved), `ZETA` (+9.5% already moved), `ON` (+9.5% already moved), `NBIS` (+9.6% already moved), `MRNA` (+9.6% already moved), `MSTR` (+9.6% already moved), `DNA` (+9.7% already moved), `WHR` (+9.8% already moved), `OUST` (+10.0% already moved), `CRCL` (+10.2% already moved), `IONQ` (+10.3% already moved), `SMCI` (+10.4% already moved), `BE` (+10.5% already moved), `SKYD` (+10.6% already moved), `NVTS` (+10.7% already moved), `CBRS` (+10.9% already moved), `USAR` (+11.0% already moved), `MRVL` (+11.0% already moved), `KODK` (+11.1% already moved), `ZBIO` (+11.3% already moved), `NN` (+11.4% already moved), `QUBT` (+11.5% already moved), `INDP` (+11.6% already moved), `AMD` (+11.6% already moved), `ACCV` (+11.7% already moved), `NVDA` (+11.8% already moved), `AAOI` (+12.0% already moved), `HOOD` (+12.1% already moved), `ASST` (+12.6% already moved), `RXRX` (+12.6% already moved), `ARM` (+12.8% already moved), `ASTS` (+12.8% already moved), `ABSI` (+12.8% already moved), `CIFR` (+12.9% already moved), `ONDS` (+13.1% already moved), `CLSK` (+13.8% already moved), `INFQ` (+13.8% already moved), `KMX` (+13.9% already moved), `CRDO` (+15.7% already moved), `GLXY` (+16.2% already moved), `XXI` (+16.7% already moved), `BMNR` (+17.4% already moved), `UNIT` (+17.8% already moved), `AGLT` (+23.8% already moved), `BGIN` (+25.2% already moved), `BRUN` (+30.1% already moved), `WOLF` (+36.7% already moved), `AADX`, `ADEA`, `ADI`, `AESI`, `AEVA`, `AIP`, `AM`, `AMCX`, `AMR`, `APPF`, `ARKO`, `ARQQ`, `ASC`, `ASPN`, `ATER`, `ATNI`, `AVZO`, `BCO`, `BETA`, `BKNG`, `BKSY`, `BTU`, `BVS`, `BW`, `CDLR`, `CECO`, `CMBT`, `CMC`, `CNR`, `CNXC`, `COKE`, `COP`, `CRGY`, `CRK`, `CVNA`, `CVSA`, `CVX`, `DAN`, `DCH`, `DIN`, `DINO`, `DK`, `DRI`, `DTIL`, `ECO`, `EDN`, `EMBC`, `EOG`, `EVC`, `FA`, `FINV`, `FIVN`, `FLOC`, `FLR`, `GDYN`, `GO`, `GRPN`, `HAWK`, `HPK`, `IMO`, `INSW`, `KD`, `LZM`, `M`, `METC`, `METCB`, `MOS`, `NABL`, `NE`, `NESR`, `NEXT`, `NWCL`, `OKE`, `OMC`, `OMDA`, `OSPN`, `PAR`, `PLUS`, `PRG`, `PRGO`, `PRLD`, `PSQL`, `PTEN`, `QDEL`, `QVCG`, `RCL`, `REAL`, `RITM`, `RL`, `RPAY`, `SAIC`, `SCSC`, `SCZM`, `SECZ`, `SFIX`, `SIND`, `SMC`, `SPIR`, `SSMR`, `STLD`, `SUPN`, `SXC`, `SYY`, `TBI`, `TCPC`, `TDC`, `TLS`, `TMUS`, `TPC`, `TRIP`, `TSAT`, `UTI`, `VOYG`, `VTOL`, `VVX`, `WFRD`, `WGS`, `WRD`, `XPEV`, `XPRO`, `YSS`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 406 | 406 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 216 | 216 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 7 | 7 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 65 | 65 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 79 | 79 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 2 | 2 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 0 | 0 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 18 | 18 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 300 | 300 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 35 | 35 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 73 | 73 | complete |

Total screened rows **1203** across the 12 branches → **1236 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (2 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **ALAB** | 4 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim | `t1` | 240.62 | **+1.18%** | 9.09 | 14.97 | 32.48 | EXTENDED |
| **WOLF** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 30.40 | **+2.77%** | 9.35 | 58.78 | 59.98 | EXTENDED |

### What Tier-A is saying

Two names cleared the >=3-stylist bar, and **both are carried from the 2026-12-17 session** (`t1`):
- **ALAB** — 4 stylists (Stockbee 4% breakout, Qullamägi 5-day gainers, peoplewish ADR/velocity, Jeff Sun CANSLIM). Close 240.62, **+1.18%** today on 1.28x 10-day relative volume. ADR% 9.09, 14-day velocity 14.97, **m1 (5 sessions) +32.48%**. It had already moved **+14.66%** on its screen session, so it is also a parabolic-short candidate. Extension: ATR% 8.77 (99.4th percentile of the $10B+ universe), **18.90% above its 20-DMA**. Quality gate `fail` — trailing P/E and operating P/E flags.
- **WOLF** — 3 stylists across 6 branch hits (4% breakout, EP9M, RS leaders, 10% gap, 5-day gainers, peoplewish). Close 30.40, **+2.77%** today. ADR% 9.35, 14-day velocity 58.78, **m1 (5 sessions) +59.98%** — a ~60% five-session run. It had already moved **+36.69%** on its screen session. Extension: ATR% 8.46 (99.4th percentile), **46.89% above its 20-DMA**. Quality gate `fail` — debt/equity flag.
**The honest reading: Tier-A is 0 fresh / 2 extended.** The book is naming the names that already ran, not the names with room left. Both are `t1` — no trigger screen re-fired on the 2026-12-18 bar — and carried rows measured **-6.79% at T+5 against -2.06% for fresh ones**, so treat a carried Tier-A row as stale rather than as a signal. The trigger-side names to watch instead are in Focus: BRUN, BGIN, UNIT, AGLT, GLXY (all `fresh+t1`).

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 2 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| ALAB | 8.77 | 99.4 | 18.90 | yes |
| WOLF | 8.46 | 99.4 | 46.89 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 13.49 | **+5.97%** | 3.33 | 9.42 | 72.9 | 14.17 |
| **ALAB** | 4 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim | `t1` | 240.62 | **+1.18%** | 1.28 | 8.77 | 58.0 | 9.09 |
| **BGIN** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 6.93 | **+16.08%** | 1.84 | 11.19 | 67.5 | 14.25 |
| **BRUN** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, TV_volume_breakout | `fresh+t1` | 4.65 | **+20.78%** | 1.80 | 15.87 | 50.6 | 15.08 |
| **CMPS** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 11.20 | **-0.09%** | 1.46 | 6.60 | 64.7 | 7.27 |
| **CRDO** | 2 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish | `t1` | 102.41 | **-4.41%** | 1.06 | 10.82 | 45.8 | 8.57 |
| **GLXY** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 10.88 | **+3.82%** | 1.24 | 11.18 | 45.8 | 9.84 |
| **PENG** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 43.42 | **+0.30%** | 1.64 | 8.78 | 51.6 | 7.59 |
| **QMCO** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 19.10 | **+2.08%** | 0.93 | 8.92 | 66.0 | 10.06 |
| **UNIT** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 4.66 | **+9.39%** | 2.01 | 8.16 | 56.9 | 8.45 |
| **WOLF** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 30.40 | **+2.77%** | 1.68 | 8.46 | 68.7 | 9.35 |
| **XXI** | 2 | A_stockbee_4pct, V_peoplewish_shoryuken | `t1` | 4.66 | **-4.90%** | 1.75 | 8.00 | 54.4 | 7.47 |

Twelve names: the two Tier-A names plus **AGLT, BGIN, BRUN, CMPS, CRDO, GLXY, PENG, QMCO, UNIT, XXI**.
- **Fresh and carried (`fresh+t1`, the trigger screen re-fired on today's bar):** **BRUN** +20.78% (ADR% 15.08, ATR% 15.87 — the most extended name in Focus), **BGIN** +16.08% (RVOL 1.84), **UNIT** +9.39% (RVOL 2.01), **AGLT** +5.97% (RVOL 3.33 — the heaviest relative volume in the list), **GLXY** +3.82%.
- **Carried only (`t1`, fired on 2026-12-17):** ALAB +1.18%, WOLF +2.77%, QMCO +2.08%, PENG +0.30%, CMPS -0.09%, **CRDO -4.41%**, **XXI -4.90%**.
- **The carried cohort is the one that went backwards on the day.** CRDO -4.41% is also one of the eight largest decliners in the $10B+ universe (-4.41%, a $2.41 loss on a 102.41 close) and XXI -4.90% gave back a fifth of its close; both are the classic T+1 mis-read, and carried rows measured -6.79% at T+5 against -2.06% for fresh ones.
- **The valuation overlay on this cohort:** 159 pass / 519 fail / 97 unknown across 775 symbols — a missing earnings line is disclosed as `unknown`, never counted as a flag. ALAB fails on trailing P/E and operating P/E, WOLF on debt/equity.
- **How to read the cohort:** the SETUP cohort in Focus is the half with move left (+3.25% at T+5 over 53 sessions, 65.2% beat) against -3.28% for the momentum-only cohort — and `already_moved_pct` is published per row in `focus.csv`.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 159 | no red flag, and earnings data present |
| `fail` | 519 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 97 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-18

| Metric | Value |
|---|---|
| Universe | 1082 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **41.31%** / 38.26% / 40.76% |
| Advance / decline / unchanged | **809 / 265 / 8** (ratio 3.05) |
| Median name | +0.75% |
| VIX / VIX3M | **17.39 / 20.29** (VIX -14.67% from 20.38) |
| SPY / QQQ / RSP / IWM / QQQE | 727.39 (+1.15%) / 677.90 (+1.57%) / 215.04 (+1.16%) / 266.81 (+0.71%) / 115.85 (+1.51%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| QNT | Quantinuum Inc. | 67.70 | **+16.24%** |
| ANT | Anthropic, PBC Class A | 155.07 | **+12.78%** |
| IONQ | IonQ, Inc. | 36.72 | **+11.10%** |
| RBRK | Rubrik, Inc. | 131.25 | **+9.67%** |
| APP | Applovin Corporation | 491.71 | **+9.25%** |
| NTSK | Netskope, Inc. | 39.29 | **+9.02%** |
| BSP | Bending Spoons S.p.A. | 43.99 | **+8.89%** |
| ASTS | AST SpaceMobile, Inc. | 28.12 | **+8.32%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| WSO.B | Watsco, Inc. | 273.98 | -8.92% |
| NKE | Nike, Inc. | 31.75 | -6.65% |
| MU | Micron Technology, Inc. | 806.37 | -6.22% |
| KEP | Korea Electric Power Corporation | 9.75 | -6.07% |
| LEN.B | Lennar Corporation | 61.70 | -4.77% |
| TWLO | Twilio Inc. | 168.91 | -4.67% |
| CRDO | Credo Technology Group Holding Ltd | 102.41 | -4.41% |
| SNDK | Sandisk Corporation | 92.32 | -4.38% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (18):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ALAB | 32.48 | 9.09 | 240.62 | +1.18% |
| ALKS | 36.38 | 4.39 | 69.58 | +0.83% |
| ARM | 26.61 | 6.72 | 195.25 | +1.38% |
| CBRS | 40.53 | 9.48 | 142.52 | +0.72% |
| CIEN | 27.55 | 7.04 | 293.31 | -1.55% |
| FLEX | 30.87 | 6.47 | 88.81 | +1.85% |
| FRVO | 52.96 | 9.77 | 17.58 | -2.77% |
| JBL | 33.30 | 4.49 | 312.96 | +1.61% |
| LITE | 26.57 | 7.13 | 691.19 | -1.18% |
| LSCC | 32.62 | 7.71 | 185.09 | +2.06% |
| MXL | 29.23 | 8.05 | 53.34 | -2.70% |
| NUAI | 27.07 | 12.77 | 5.51 | +8.68% |
| RLAY | 29.63 | 5.65 | 25.01 | +2.08% |
| SITM | 30.09 | 7.80 | 175.14 | -0.94% |
| STX | 25.01 | 6.54 | 613.57 | -2.73% |
| WDC | 28.07 | 6.51 | 365.10 | -3.93% |
| WOLF | 59.98 | 9.35 | 30.40 | +2.77% |
| XENE | 39.10 | 3.68 | 52.14 | -7.17% |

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
| RH | -28.07 | 7.55 | 60.92 | +1.69% |
| SLS | -31.66 | 10.69 | 10.81 | -5.67% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The Hernandez theme → group → leaders branch selected the top-3 theme ETFs **IBB, XLV and XLC** (biotech, health care, communication services) and pulled its leaders from the **Health Care** and **Communication Services** buckets — 73 names from a 200-name pool, published as a screen in its own right (sector ETFs only; a single stock cannot displace a real sector theme).
- **The theme book is NOT today's tape.** Today's leadership was quantum and AI hardware: Computer Processing Hardware 80% above its 20-DMA at a **+4.65%** average, Packaged Software 59% above at +2.77%, Aerospace & Defense 69% above at +2.07%. Semiconductors sit 97.2% above their 20-DMA but averaged only **+0.31%** today — because MU -6.22% dragged the group that the breadth table counts as the strongest trend in the market.
- **The weak groups were housing and large-cap pharma:** Homebuilding **-2.24%** average, Building Products -1.97%, Pharmaceuticals: Other -3.36%, Pharmaceuticals: Major -0.47% average with only 32.4% of the group above its 20-DMA. Integrated Oil was the day's exception — +1.78% average on the day but only 13.6% of the group above its 20-DMA.
- **Why the theme branch still made the cut:** the funnel ranks on relative strength across periods, not on today's move, so it is deliberately slower than the trigger screens. Read it as the slow half of the book — the screens say what moved today, the theme book says which sector leaders are still in trend.

## Method, source health & caveats

| Source | What it served | Status |
|---|---|---|
| TradingView scanner (`scanner.tradingview.com/america/scan`) | the FRESH book, the 4 trigger branches, the 1,082-name breadth universe, the movers | ok — `totalCount` = rows fetched on every pull, no truncation |
| shibui MCP over the bridge (`/workspace/mcp_bridge.py`) | the 12 T+1 context branches, the CANSLIM growth half, the ADR% + GICS enrichment, the valuation overlay | ok — 12/12 branches, coverage asserted |
| Bridge `market-recap get_quotes` | the same-day official close for every book name | ok |
| Yahoo chart API (`^VIX`, `^VIX3M`) | the volatility pair | ok, but **FALLBACK** — the Cboe delayed-quote CDN returned **HTTP 403 (Cloudflare)** from this egress (first seen 2026-11-19, reproduced 2026-12-18). Both symbols read from the same 16:15:01 ET session bar, 1 pull, identical. |
| MCP availability probe (`probe_mcp.py`) | catalog state | `catalog_ok total=178 finance_tools=0` — no financial MCP is registered in this runtime; the bridge is the data path |
| Press — AP / portfolio-terminal / Reuters / GuruFocus, 2026-12-18 | the index closes, the NKE and MU catalysts, the QNT five-session run | ok |

**degraded_sources: 1** — the Cboe volatility CDN (HTTP 403). The Yahoo fallback served the pair, so no field is missing from the artifact; the source that actually served the numbers is named in `breadth.md`.

**Not verified here:** no per-name news catalyst is claimed for the screen names beyond the four names press covers (NKE, MU, QNT, and the index/AI-complex context). Everything else in the book is a screen outcome, not a story.

**Cross-reference:** the intraday counterpart `breadth-snapshot.md` (cron #10, 14:00 ET) was NOT modified by this run — its content hash is asserted against the run baseline.

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on the **2026-12-18 settled bar** from the TradingView scanner, where `close` is the official 16:00 ET print. The CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-17**. Every row publishes `data_as_of` + `source`; the two are never blended.
- **Coverage asserted.** 12/12 branches were fetched as their own uncapped query and paged to completion — `rows_kept == rows_passing` on every branch (1,203 rows) → **1,236 distinct candidates**. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200).
- **Same-day prints.** The bridge `market-recap get_quotes` batch supplies today's official close for every book name, and that print is the close the tables use. A stale print would carry its own date, so it is visible rather than silently presented as today's move.
- **The valuation overlay is a label, not a filter.** 775 symbols → 159 `pass` / 519 `fail` / 97 `unknown`; nothing is dropped from the book for tripping a flag, and a missing earnings line is disclosed as `unknown`, never as a silent pass.
- **Per-stylist files** are split on the BUCKET name and written under the SLUG (`stockbee`, `qullamaggie`, `jeff_sun` → `jeff-sun.md`, `hernandez` → `ariel-hernandez.md`, `peoplewish`); every one of the five files has at least one row.
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
- **The breadth numbers are the cron day's settled close** (TradingView scanner post-close), while the screen metrics in the same document describe the previous session. The shibui T+1 breadth read is kept as a cross-check, not as the published number — the populations differ (1,082 TV names vs shibui's large-cap proxy).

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
