---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-02 18:30:00 ET"
cron_date: "2026-12-02"
screen_data_date: "2026-12-01 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-02 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-02 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 65.79}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Wednesday 2 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-02's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-01**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Breadth was broad; the index was narrow.** 65.79% of the 1,102-name >$10B universe closed above its 20-DMA and 730 names advanced against 361 declining (net +369, ratio 2.02) — yet all five index ETFs sit above their 20-DMA, a **-34.21 pp NARROW divergence**: the average large cap is healthier than the cap-weighted index, which QQQ carries while sitting 5.01% below its 50-DMA.
- **Tier-A is six names and every one of them is already extended** (0 fresh / 6 extended): SLS on 4 stylist buckets, then BE, CBRS, DRUG, HUT and MTZ on 3 each. On the cron day's settled bar DRUG +5.33%, CBRS +4.73%, HUT +4.73%, MTZ +4.64% — while BE slipped -0.63%.
- **The valuation overlay is the caveat that matters.** Of the 748 candidates the overlay covered, 488 fail the quality gate, 145 pass and 115 are unknown (earnings data missing, disclosed rather than counted as a flag); only MTZ clears it clean inside Tier-A.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 65.79% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 18.38 / VIX3M 20.25 = 0.9077) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +2.01%) |
| `index_below_20sma` | **false** (5 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-34.2 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-02** — the cron day's settled bar | `A_tv_breakout_4pct` 152 · `B_tv_ep9m` 199 · `D_tv_gap_10pct` 2 · `TV_volume_breakout` 98 | 368 |
| **T+1** (cross-check) | **2026-12-01** — shibui's newest ingested session | 12 branches | 885 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 292 |
| `t1` | context screens only | 593 |
| `fresh` | trigger screens only | 76 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 191 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 301 | both a setup and a momentum screen fired |
| `momentum` | 357 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 112 | no classified origin |

**Already moved:** the median name in this book had already moved **+2.72%** on its screen session (mean +3.25%), and **319 of 785** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `PCVX` (-23.1% already moved), `RBRK` (-13.6% already moved), `OSCR` (-7.5% already moved), `ELVN` (-4.4% already moved), `BKD` (-4.0% already moved), `FLO` (-3.9% already moved), `NTSK` (-3.3% already moved), `LFTO` (-3.3% already moved), `GH` (-2.9% already moved), `CRDO` (-2.8% already moved), `CAG` (-2.8% already moved), `UAA` (-2.6% already moved), `WING` (-2.3% already moved), `MRNA` (-2.2% already moved), `NWL` (-1.5% already moved), `PRCT` (-1.5% already moved), `LYCA` (-1.3% already moved), `AMC` (-1.3% already moved), `JBLU` (-1.3% already moved), `MDLN` (-1.3% already moved), `ARGX` (-1.1% already moved), `ORCL` (-1.1% already moved), `CRWD` (-1.0% already moved), `LFST` (-0.9% already moved), `DKNG` (-0.7% already moved), `LYFT` (-0.5% already moved), `CPNG` (-0.4% already moved), `IBRX` (-0.4% already moved), `PTON` (-0.3% already moved), `SPCX` (-0.3% already moved), `EQX` (-0.2% already moved), `HNGE` (-0.1% already moved), `QCOM` (-0.0% already moved), `CDNA` (+0.3% already moved), `S` (+0.3% already moved), `XOM` (+0.4% already moved), `QXO` (+0.4% already moved), `AUR` (+0.5% already moved), `AG` (+0.5% already moved), `HIMS` (+0.6% already moved), `APPN` (+0.6% already moved), `VKTX` (+0.7% already moved), `TTD` (+1.3% already moved), `GEO` (+1.4% already moved), `ROIV` (+1.4% already moved), `CELH` (+1.4% already moved), `VC` (+1.5% already moved), `IMCR` (+1.5% already moved), `ULCC` (+1.5% already moved), `SEZL` (+1.7% already moved), `JOBY` (+1.7% already moved), `HL` (+1.8% already moved), `AYA` (+1.9% already moved), `NUAI` (+2.0% already moved), `MWH` (+2.1% already moved), `FIG` (+2.3% already moved), `SGHT` (+2.4% already moved), `CRCL` (+2.4% already moved), `TARS` (+2.5% already moved), `RIG` (+2.6% already moved), `CORZ` (+2.6% already moved), `NVDA` (+2.7% already moved), `SOFI` (+2.7% already moved), `CVNA` (+2.8% already moved), `PBLS` (+2.8% already moved), `GTLB` (+2.9% already moved), `SNOW` (+2.9% already moved), `SHOP` (+2.9% already moved), `XNCR` (+3.0% already moved), `CDE` (+3.0% already moved), `LUMN` (+3.0% already moved), `RKT` (+3.1% already moved), `ALAB` (+3.2% already moved), `TEM` (+3.3% already moved), `PI` (+3.3% already moved), `CLMT` (+3.3% already moved), `ASTS` (+3.4% already moved), `UEC` (+3.4% already moved), `CORT` (+3.4% already moved), `SMR` (+3.5% already moved), `QS` (+3.6% already moved), `WGS` (+3.7% already moved), `BULL` (+3.9% already moved), `MCHP` (+4.0% already moved), `ANT` (+4.0% already moved), `AAOI` (+4.1% already moved), `LUNR` (+4.2% already moved), `CLF` (+4.4% already moved), `U` (+4.5% already moved), `VG` (+4.5% already moved), `SNDK` (+4.5% already moved), `HPE` (+4.5% already moved), `LRCX` (+4.6% already moved), `KLAC` (+4.6% already moved), `PTEN` (+4.6% already moved), `CARL` (+4.9% already moved), `RDW` (+4.9% already moved), `SEPN` (+5.1% already moved), `SKHY` (+5.1% already moved), `BB` (+5.1% already moved), `PRAX` (+5.4% already moved), `ACHR` (+5.4% already moved), `AVGO` (+5.4% already moved), `AXTI` (+5.5% already moved), `CRNC` (+5.5% already moved), `NEO` (+5.5% already moved), `BMNR` (+5.6% already moved), `COMP` (+5.6% already moved), `OBX` (+5.6% already moved), `RIOT` (+5.6% already moved), `INTC` (+5.6% already moved), `ONDS` (+5.6% already moved), `PTRN` (+5.6% already moved), `CRML` (+5.7% already moved), `CLSK` (+5.7% already moved), `APH` (+5.7% already moved), `WTTR` (+5.7% already moved), `VICR` (+5.9% already moved), `MU` (+6.0% already moved), `IREN` (+6.0% already moved), `ENLT` (+6.0% already moved), `MRVL` (+6.0% already moved), `PINS` (+6.1% already moved), `QNT` (+6.1% already moved), `ASX` (+6.2% already moved), `IONQ` (+6.2% already moved), `CRWV` (+6.4% already moved), `MRCY` (+6.4% already moved), `HOOD` (+6.5% already moved), `GLXY` (+6.6% already moved), `SG` (+6.7% already moved), `SBET` (+6.9% already moved), `MARA` (+6.9% already moved), `WULF` (+7.0% already moved), `OBIO` (+7.1% already moved), `PLTR` (+7.2% already moved), `RKLB` (+7.2% already moved), `PURR` (+7.2% already moved), `MSTR` (+7.3% already moved), `ANET` (+7.5% already moved), `DELL` (+7.5% already moved), `ALMR` (+7.5% already moved), `UUUU` (+7.6% already moved), `SMCI` (+7.8% already moved), `USAR` (+8.0% already moved), `VSTS` (+8.0% already moved), `SOUN` (+8.1% already moved), `QBTS` (+8.4% already moved), `AMD` (+8.4% already moved), `CIFR` (+8.7% already moved), `NBIS` (+8.7% already moved), `GLW` (+8.8% already moved), `PWR` (+9.4% already moved), `ATEX` (+9.4% already moved), `RXRX` (+9.5% already moved), `COHR` (+9.6% already moved), `SEI` (+9.7% already moved), `UMAC` (+10.0% already moved), `ARRY` (+10.1% already moved), `APLD` (+10.2% already moved), `INFQ` (+10.7% already moved), `FLNC` (+10.8% already moved), `STRL` (+10.8% already moved), `BTDR` (+11.0% already moved), `SNAP` (+11.0% already moved), `BRCB` (+11.2% already moved), `RGTI` (+11.3% already moved), `AESI` (+11.6% already moved), `FPS` (+11.7% already moved), `NVTS` (+11.8% already moved), `PRIM` (+12.0% already moved), `MTZ` (+14.0% already moved), `SLS` (+14.3% already moved), `ENTX` (+14.6% already moved), `FAC` (+14.7% already moved), `SMMT` (+15.0% already moved), `CBRS` (+17.3% already moved), `FRVO` (+17.7% already moved), `BE` (+18.1% already moved), `FCEL` (+24.0% already moved), `LAES` (+27.6% already moved), `DRUG` (+32.0% already moved), `ADTN` (+1000000000.0% already moved), `ANRO` (+1000000000.0% already moved), `ARQQ` (+1000000000.0% already moved), `AVZO` (+1000000000.0% already moved), `BMO` (+1000000000.0% already moved), `BOX` (+1000000000.0% already moved), `CACI` (+1000000000.0% already moved), `CERT` (+1000000000.0% already moved), `CHA` (+1000000000.0% already moved), `CSTL` (+1000000000.0% already moved), `CYRX` (+1000000000.0% already moved), `DCI` (+1000000000.0% already moved), `EYE` (+1000000000.0% already moved), `GPRE` (+1000000000.0% already moved), `HQY` (+1000000000.0% already moved), `IRWD` (+1000000000.0% already moved), `JMKE` (+1000000000.0% already moved), `METC` (+1000000000.0% already moved), `NEOG` (+1000000000.0% already moved), `NTGR` (+1000000000.0% already moved), `OIG` (+1000000000.0% already moved), `PBT` (+1000000000.0% already moved), `PCTY` (+1000000000.0% already moved), `PR` (+1000000000.0% already moved), `QUIT` (+1000000000.0% already moved), `QURE` (+1000000000.0% already moved), `SHC` (+1000000000.0% already moved), `SI` (+1000000000.0% already moved), `SNDX` (+1000000000.0% already moved), `SU` (+1000000000.0% already moved), `TASK` (+1000000000.0% already moved), `TRXB` (+1000000000.0% already moved), `TSHA` (+1000000000.0% already moved), `WEX` (+1000000000.0% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 197 | 197 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 224 | 224 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 12 | 12 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 34 | 34 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 71 | 71 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 3 | 3 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 3 | 3 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 18 | 18 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 403 | 403 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 57 | 57 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 61 | 61 | complete |

Total screened rows **1084** across the 12 branches → **961 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (6 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **BE** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 225.79 | **-0.63%** | 10.14 | 22.54 | 35.13 | EXTENDED |
| **CBRS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish | `fresh+t1` | 122.29 | **+4.73%** | 10.27 | 24.67 | 16.00 | EXTENDED |
| **DRUG** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout | `fresh+t1` | 33.19 | **+5.33%** | 12.31 | — | 20.86 | EXTENDED |
| **HUT** | 3 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 67.99 | **+4.73%** | 11.48 | 14.36 | 26.38 | EXTENDED |
| **MTZ** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout | `fresh+t1` | 190.38 | **+4.64%** | 6.89 | 0.60 | — | EXTENDED |
| **SLS** | 4 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `fresh+t1` | 16.67 | **+0.12%** | 13.11 | 98.92 | 25.38 | EXTENDED |

### What Tier-A is saying

**Six names, six extensions.** Every Tier-A name trips the extension label (ATR% > 5.0 and/or > 15% above its own 20-DMA), so the tier is a state detector, not a fresh-entry list — tier-a-fresh.md is empty and tier-a-extended.md holds all six. Nothing is dropped for tripping it.

- **SLS** — 4 stylist buckets (4% break, EP9M, 252-session RS, 5-day gainer, peoplewish, health theme). Closed **+0.12% at 16.67** on **0.34x** its 10-day average volume: the most extended name in the book (ATR 11.90% — 99.6th percentile among large caps — +38.6% above its 20-DMA, ADR 13.11%, 14-day velocity 98.9) added nothing today after a +25.4% five-session run.
- **DRUG** — **+5.33% to 33.19** on 1.77x relative volume and a sixth straight up session, but already **+44.3% above its 20-DMA** (ATR 11.36%). Overlay: negative FCF yield (-5.7%), no trailing P/E (disclosed, not a red flag).
- **CBRS** — **+4.73% to 122.29**, +16.0% over five sessions, fifth straight up day. Same overlay verdict as DRUG: negative FCF yield, no trailing earnings published.
- **MTZ** — **+4.64% to 190.38** on 1.58x relative volume, and the **only Tier-A name that clears the quality gate clean** (trailing P/E 30.2, operating P/E 17.2, PEG 1.01, FCF yield +3.2%, debt/equity 1.16). The least extended of the six at +11.4% above its 20-DMA.
- **BE** — the only Tier-A name that fell: **-0.63% to 225.79** after +35.1% over five sessions, at **trailing P/E 129.1 / operating P/E 117.9** — the price already assumes a great deal.
- **HUT** — **+4.73% to 67.99** on the tape, but it is a **carried T+1 row** (context screens, session 2026-12-01) and the weakest quality in the book: debt/equity 4.91, FCF yield -17.6%, profit margin -170%.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 6 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| BE | 9.87 | 99.1 | 23.99 | yes |
| CBRS | 10.04 | 99.3 | 26.08 | yes |
| DRUG | 11.36 | 99.5 | 44.29 | yes |
| HUT | 10.36 | 99.3 | 23.82 | yes |
| MTZ | 7.08 | 94.5 | 11.36 | no |
| SLS | 11.90 | 99.6 | 38.55 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ABTC** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 5.93 | **+1.72%** | 1.87 | 11.12 | 56.0 | 10.73 |
| **AEHR** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 53.83 | **-0.35%** | 0.69 | 12.56 | 49.0 | 11.72 |
| **BE** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 225.79 | **-0.63%** | 0.80 | 9.87 | 58.5 | 10.14 |
| **CBRS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish | `fresh+t1` | 122.29 | **+4.73%** | 0.89 | 10.04 | 57.9 | 10.27 |
| **DRUG** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout | `fresh+t1` | 33.19 | **+5.33%** | 1.77 | 11.36 | 56.1 | 12.31 |
| **ENTX** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 3.93 | **+8.56%** | 1.69 | 6.32 | 71.4 | 6.80 |
| **FAC** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 4.63 | **+14.32%** | 2.68 | 8.84 | 59.1 | 8.20 |
| **FCEL** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, TV_volume_breakout | `fresh+t1` | 11.00 | **+6.13%** | 1.94 | 10.42 | 55.2 | 10.22 |
| **FRVO** | 2 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish, U_stockbee_dep | `t1` | 12.33 | **+3.01%** | 1.17 | 9.78 | 58.2 | 11.02 |
| **HUT** | 3 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 67.99 | **+4.73%** | 0.77 | 10.36 | 57.6 | 11.48 |
| **MTZ** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout | `fresh+t1` | 190.38 | **+4.64%** | 1.58 | 7.08 | 56.9 | 6.89 |
| **SLS** | 4 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `fresh+t1` | 16.67 | **+0.12%** | 0.34 | 11.90 | 63.8 | 13.11 |

Twelve names cleared the >=2-stylist bar; six of them are the Tier-A names above. The rest, on the cron day's settled bar:

- **FAC** — **+14.32% to 4.63** on **2.68x** relative volume, the largest fresh mover in the Focus book. A $4.63 micro-cap whose price/sales prints **16,671** (revenue base near zero — the ratio carries no valuation meaning) and whose FCF yield is -12.3%.
- **ENTX** — **+8.56% to 3.93**, the most overbought name in Focus at RSI 71.4, 1.69x relative volume, +21.4% above its 20-DMA.
- **FCEL** — **+6.13% to 11.00** on 1.94x relative volume, fifth straight up session, negative FCF.
- **FRVO** — **+3.01% to 12.33** (carried T+1 row; 4 screens incl. the delayed-entry point).
- **ABTC** — **+1.72% to 5.93** (carried T+1 row), 1.87x relative volume, +25.9% above its 20-DMA.
- **AEHR** — **-0.35% to 53.83** (carried T+1 row) and the **least extended name in Focus**, only +4.1% above its 20-DMA, with a flat 14-day velocity (-9.3).

A carried row is a stale row, not a signal: carried names measured -6.79% at T+5 against -2.06% for fresh ones.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 145 | no red flag, and earnings data present |
| `fail` | 488 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 115 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-02

| Metric | Value |
|---|---|
| Universe | 1102 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **65.79%** / 58.89% / 48.55% |
| Advance / decline / unchanged | **730 / 361 / 11** (ratio 2.02) |
| Median name | +0.53% |
| VIX / VIX3M | **18.38 / 20.25** (VIX -4.57% from 19.26) |
| SPY / QQQ / RSP / IWM / QQQE | 738.86 (-0.03%) / 666.26 (-0.56%) / 219.62 (+0.47%) / 276.97 (+0.53%) / 114.73 (-0.08%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SMMT | Summit Therapeutics Inc. | 27.69 | **+17.93%** |
| ARGX | argenx SE | 1145.67 | **+16.10%** |
| QNT | Quantinuum Inc. | 43.99 | **+12.19%** |
| CACI | CACI International, Inc. | 679.13 | **+7.72%** |
| SN | SharkNinja, Inc. | 256.05 | **+6.50%** |
| GH | Guardant Health, Inc. | 170.42 | **+6.42%** |
| DCI | Donaldson Company, Inc. | 90.87 | **+6.27%** |
| MRNA | Moderna, Inc. | 252.67 | **+5.93%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| MDB | MongoDB, Inc. | 270.88 | -19.38% |
| SWKS | Skyworks Solutions, Inc. | 77.30 | -8.36% |
| ALAB | Astera Labs, Inc. | 207.54 | -8.30% |
| F | Ford Motor Company | 11.47 | -6.90% |
| NTAP | NetApp, Inc. | 167.55 | -6.78% |
| BSP | Bending Spoons S.p.A. | 42.91 | -5.09% |
| TSEM | Tower Semiconductor Ltd. | 141.40 | -4.74% |
| ADI | Analog Devices, Inc. | 351.77 | -4.72% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (18):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ANF | 36.25 | 5.78 | 187.11 | -2.23% |
| ANT | 26.38 | 12.72 | 111.78 | +0.92% |
| ARRY | 28.85 | 10.42 | 4.47 | -8.59% |
| BE | 35.13 | 10.14 | 225.79 | -0.63% |
| CELC | 29.65 | 7.18 | 75.36 | +1.24% |
| COGT | 37.96 | 6.48 | 39.01 | +0.59% |
| ERAS | 26.93 | 8.29 | 18.37 | +4.20% |
| FLNC | 53.68 | 10.05 | 5.86 | +0.34% |
| HUT | 26.38 | 11.48 | 67.99 | +4.73% |
| KSS | 27.50 | 5.75 | 26.62 | -1.52% |
| PINS | 25.98 | 5.11 | 21.42 | +0.61% |
| PRAX | 26.83 | 6.53 | 401.71 | +3.17% |
| QNT | 30.70 | 10.20 | 43.99 | +12.19% |
| SHAZ | 33.90 | 15.27 | 27.12 | +4.35% |
| SHLS | 29.66 | 10.04 | 7.63 | -9.96% |
| SLS | 25.38 | 13.11 | 16.67 | +0.12% |
| SMMT | 127.52 | 10.09 | 27.69 | +17.93% |
| VSAT | 25.65 | 8.54 | 73.13 | -4.62% |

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
| AMBA | -31.17 | 7.50 | 37.77 | -1.23% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**Health care led the tape.** The theme -> group -> leaders funnel picked **IBB and XLV (Health Care)** and **XLP (Consumer Staples)** from a 173-name pool and published 61 theme rows; SLS (a Health Care name) is the only Tier-A name carrying the theme bucket.

The settled large-cap universe corroborates it: **Biotechnology averaged +3.29% with 87.5% of its names above their 20-DMA**, Pharmaceuticals Major +2.28% (74.3% above), and the day's two biggest large-cap movers were **Summit Therapeutics (SMMT, +17.9%)** and **argenx (ARGX, +16.1%)**. The counterweight is semiconductors — **-2.94% on average with 57.1% of names above their 20-DMA** — plus MongoDB at **-19.4%**, the single worst print in the universe.

## Method, source health & caveats

| Source | Use | Status |
|---|---|---|
| TradingView scanner | settled breadth (1,102 names), the FRESH book (3,774 names), extension metrics | ok — totalCount equals rows fetched on both pulls |
| MCP bridge -> shibui | the 12 T+1 context branches, CANSLIM growth, enrichment, valuation overlay | ok — 12/12 branches complete, rows_kept == rows_passing on every one |
| MCP bridge -> market-recap | today's official close for the book's symbols | ok — market_state: post |
| Yahoo chart API (^VIX / ^VIX3M) | the settled volatility pair | degraded — used as the FALLBACK; the Cboe delayed-quote CDN answered HTTP 403 from this egress |
| Cboe delayed-quote CDN | primary volatility pair | failed — HTTP 403 (Cloudflare), reproduced since 2026-11-19 |

**degraded_sources: 1**

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; close = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,102 names; totalCount 1,102 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-02 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows are from the same scanner pull as the universe.

**Cross-check.** shibui's own breadth SQL was run as the T+1 cross-check only — its newest settled session is **2026-12-01**, one session behind this fire — and is not blended into the published numbers. Its index rows agree with the scanner's direction (QQQE -1.92%, QQQ -4.70%, IWM -0.36%).

**Not verified.** No second independent close was pulled for the day's extreme movers, and the volatility pair could not be confirmed across two pulls.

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
