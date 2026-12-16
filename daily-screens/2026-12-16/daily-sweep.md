---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-16 18:30 ET (fire slot 18:30:01 ET)"
cron_date: "2026-12-16"
screen_data_date: "2026-12-15 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-16 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-16 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 50, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 24.55}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Wednesday 16 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · end-of-day sweep and breadth · Cboe VIX CDN 403, Yahoo fallback used**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-16's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-15**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape rebounded and the book did not follow.** 809 candidates cleared the screens, Tier-A is 4 names, and Tier-A is **0 fresh / 4 extended** — every Tier-A name is already stretched (ATR% 6.0–13.4%, RLAY 24.4% above its own 20-DMA).
- **Two catalysts led the tape, both sourced.** **ALKS +27.20%** — alixorexton met the primary and secondary endpoints of the Phase 2 Vibrance-3 study in idiopathic hypersomnia (a Phase 3 is planned for 2027). **JBL +20.99%** — Q1 FY27 core EPS $4.96 vs $4.05 est, revenue $12.55B vs $11.03B est, and FY27 guidance raised to $50.4B revenue / $22.25 core EPS.
- **Semis carried the move while the index stayed broken.** Industry average: Semiconductors +6.57%, Computer Peripherals +8.70%, Electronic Production Equipment +8.42%. But only **24.55%** of the large-cap universe closed above its 20-DMA and **0 of 5** index ETFs are above theirs — the size cut is **ON**.
- **Trust the fresh rows, discount the carried ones.** RLAY (4 stylists, the widest convergence in the book) and 6 of the 12 Focus names are T+1 rows dated 2026-12-15. Carried names measured −6.79% at T+5 against −2.06% for fresh ones, so a carried row is stale, not a signal.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **50** (size cut is ON - the index is below its 20-DMA and breadth 24.55% is UNDER the 40% trigger) |
| `uncertainty` | **false** (VIX 23.77 / VIX3M 24.51 = 0.9698) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -3.32%) |
| `index_below_20sma` | **true** (0 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+24.6 pp — BROAD** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-16** — the cron day's settled bar | `A_tv_breakout_4pct` 219 · `B_tv_ep9m` 242 · `D_tv_gap_10pct` 3 · `TV_volume_breakout` 91 | 457 |
| **T+1** (cross-check) | **2026-12-15** — shibui's newest ingested session | 12 branches | 696 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 344 |
| `t1` | context screens only | 352 |
| `fresh` | trigger screens only | 113 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 212 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 323 | both a setup and a momentum screen fired |
| `momentum` | 202 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 72 | no classified origin |

**Already moved:** the median name in this book had already moved **-0.51%** on its screen session (mean +0.07%), and **93 of 582** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `ABSI` (-33.3% already moved), `SLS` (-19.6% already moved), `USAR` (-13.3% already moved), `GRAL` (-11.2% already moved), `IBRX` (-9.8% already moved), `KVYO` (-7.4% already moved), `JOBY` (-7.1% already moved), `CRCL` (-6.0% already moved), `RDW` (-5.7% already moved), `QXO` (-5.5% already moved), `SKHY` (-5.4% already moved), `PRM` (-5.4% already moved), `CHWY` (-5.3% already moved), `LYFT` (-5.0% already moved), `UUUU` (-5.0% already moved), `COIN` (-4.6% already moved), `JBLU` (-4.6% already moved), `SNDK` (-4.6% already moved), `HOOD` (-4.5% already moved), `AUR` (-4.3% already moved), `ASX` (-4.0% already moved), `BMNR` (-4.0% already moved), `U` (-3.9% already moved), `MSTR` (-3.9% already moved), `AAOI` (-3.8% already moved), `ORKA` (-3.7% already moved), `UEC` (-3.7% already moved), `NVDA` (-3.6% already moved), `APH` (-3.2% already moved), `BULL` (-3.2% already moved), `UPST` (-3.2% already moved), `TTD` (-3.1% already moved), `FIG` (-2.9% already moved), `STX` (-2.9% already moved), `NXT` (-2.9% already moved), `OSCR` (-2.8% already moved), `IP` (-2.8% already moved), `LBRT` (-2.6% already moved), `RIVN` (-2.6% already moved), `AMKR` (-2.5% already moved), `UAA` (-2.5% already moved), `ONDS` (-2.4% already moved), `AMAT` (-2.4% already moved), `DAVE` (-2.4% already moved), `XMTR` (-2.3% already moved), `AXTI` (-2.2% already moved), `POWL` (-2.1% already moved), `CIFR` (-2.0% already moved), `LEGN` (-2.0% already moved), `ASTS` (-1.9% already moved), `KLAC` (-1.9% already moved), `DOCN` (-1.9% already moved), `TSEM` (-1.9% already moved), `SNAP` (-1.9% already moved), `LRCX` (-1.9% already moved), `TSM` (-1.8% already moved), `PATH` (-1.7% already moved), `MARA` (-1.6% already moved), `W` (-1.6% already moved), `ALGM` (-1.5% already moved), `MKSI` (-1.5% already moved), `TTMI` (-1.4% already moved), `CDNA` (-1.4% already moved), `CTRI` (-1.4% already moved), `VRT` (-1.4% already moved), `PINS` (-1.3% already moved), `CAI` (-1.2% already moved), `ASST` (-1.2% already moved), `CAMT` (-1.1% already moved), `GLW` (-1.1% already moved), `INTC` (-1.0% already moved), `OKLO` (-1.0% already moved), `TER` (-1.0% already moved), `ECG` (-0.8% already moved), `WDC` (-0.7% already moved), `ON` (-0.6% already moved), `MPWR` (-0.6% already moved), `COMP` (-0.6% already moved), `LUMN` (-0.6% already moved), `VSH` (-0.5% already moved), `SMCI` (-0.5% already moved), `PENG` (-0.5% already moved), `CDE` (-0.3% already moved), `ONTO` (-0.3% already moved), `AI` (-0.2% already moved), `META` (-0.2% already moved), `GDS` (-0.1% already moved), `HIMS` (-0.1% already moved), `MTSI` (-0.0% already moved), `ALKS` (+0.1% already moved), `MCHP` (+0.2% already moved), `RKLB` (+0.2% already moved), `DKNG` (+0.2% already moved), `SEI` (+0.2% already moved), `FORM` (+0.2% already moved), `APLD` (+0.3% already moved), `CLF` (+0.3% already moved), `NVTS` (+0.3% already moved), `PL` (+0.4% already moved), `MU` (+0.5% already moved), `AVGO` (+0.5% already moved), `AEIS` (+0.6% already moved), `ANET` (+0.7% already moved), `RIOT` (+0.7% already moved), `CRDO` (+0.7% already moved), `GH` (+0.8% already moved), `FCEL` (+0.8% already moved), `XE` (+0.8% already moved), `BE` (+0.8% already moved), `LAES` (+0.9% already moved), `P` (+1.0% already moved), `EXK` (+1.1% already moved), `TXG` (+1.1% already moved), `CLS` (+1.1% already moved), `MRVL` (+1.1% already moved), `PLTR` (+1.2% already moved), `ERAS` (+1.4% already moved), `NBIS` (+1.4% already moved), `CORZ` (+1.5% already moved), `SPCX` (+1.6% already moved), `ENTG` (+1.6% already moved), `RBLX` (+1.6% already moved), `QBTS` (+1.7% already moved), `JBL` (+1.8% already moved), `AMD` (+1.8% already moved), `TVTX` (+1.8% already moved), `ALAB` (+1.9% already moved), `XENE` (+2.0% already moved), `FIGS` (+2.0% already moved), `LSCC` (+2.3% already moved), `CLSK` (+2.4% already moved), `IREN` (+2.6% already moved), `SHOP` (+2.6% already moved), `PURR` (+2.7% already moved), `HPE` (+2.9% already moved), `ARM` (+3.0% already moved), `FN` (+3.4% already moved), `KOD` (+3.4% already moved), `AMC` (+3.5% already moved), `NTSK` (+3.8% already moved), `OFRM` (+4.0% already moved), `FFIV` (+4.2% already moved), `CRWV` (+4.3% already moved), `FLEX` (+4.4% already moved), `BB` (+4.7% already moved), `FRVO` (+4.7% already moved), `IONQ` (+4.8% already moved), `ANT` (+4.9% already moved), `DFTX` (+4.9% already moved), `S` (+5.0% already moved), `WULF` (+5.7% already moved), `RDWR` (+5.9% already moved), `PVLA` (+6.1% already moved), `CBRS` (+6.8% already moved), `FLNC` (+6.9% already moved), `RGTI` (+7.1% already moved), `LMND` (+8.5% already moved), `NUAI` (+8.7% already moved), `ORCL` (+9.9% already moved), `NET` (+10.3% already moved), `WOLF` (+13.1% already moved), `RLAY` (+16.5% already moved), `ADI`, `AVLN`, `AVT`, `CALX`, `CEG`, `CEVA`, `CRTO`, `DHR`, `DIOD`, `EE`, `EMR`, `ENOV`, `ETRA`, `EVH`, `EVMN`, `FBYD`, `FICO`, `FIX`, `FLNG`, `GEV`, `GFS`, `GHRS`, `HRB`, `ICHR`, `KEYS`, `KLIC`, `KYTX`, `LPG`, `MYE`, `NRC`, `NTRA`, `NVT`, `NX`, `PTEN`, `PWP`, `PWR`, `QCOM`, `RELY`, `RSVR`, `RVTY`, `SNX`, `SONO`, `STM`, `TATT`, `TBI`, `TFIN`, `TITN`, `TPB`, `TRMB`, `TXN`, `WOR`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 73 | 73 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 217 | 217 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 7 | 7 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 17 | 17 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 48 | 48 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 5 | 5 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 5 | 5 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 311 | 311 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 45 | 45 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 35 | 35 | complete |

Total screened rows **764** across the 12 branches → **809 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **LMND** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout | `fresh+t1` | 40.15 | **+6.19%** | 6.17 | 5.23 | — | EXTENDED |
| **NUAI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 4.67 | **-1.48%** | 13.03 | 15.33 | — | EXTENDED |
| **ORCL** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim | `fresh+t1` | 112.42 | **+3.79%** | 5.23 | -1.08 | — | EXTENDED |
| **RLAY** | 4 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `t1` | 23.56 | **+3.29%** | 5.63 | 25.88 | 27.89 | EXTENDED |

### What Tier-A is saying

**LMND** (3 stylists, fresh+t1, $40.15, **+6.19%** on 1.53x 10-day RVOL) is the one Tier-A name that fired a trigger screen on today's own bar and still had volume behind it — the most actionable name on the list. It is EXTENDED on ATR% (6.02, 92.5th percentile of the $10B+ universe) and its valuation gate is **unknown**: no trailing P/E, profit margin −13.0%, ROIC −20.5%, so the growth half of the CANSLIM case is unproven rather than satisfied.

**NUAI** (3 stylists, $4.67, **−1.48%**) is the weakest Tier-A setup. Price-to-sales 568x, free-cash-flow yield −6.06%, ATR% 13.38 (100th percentile of the large-cap universe), and the overlay marks it **fail** on negative free cash flow. It closed down on 0.92x relative volume — a screen artefact more than a trade.

**ORCL** (3 stylists, $112.42, **+3.79%**, 1.30x RVOL, 4 up-days streak) is the most conventional name here: trailing P/E 16.5, PEG 0.56, revenue growth carrying the screen. It still trips the overlay twice — free-cash-flow yield −9.2% and debt/equity 2.34 — so its gate is **flagged**, not clean. Extended on ATR% (6.42, 93.0th percentile).

**RLAY** (4 stylists — the widest convergence in the book) is the one to distrust: source t1, data_as_of 2026-12-15, so it is a carried row, not today's signal, and it is the most extended name on the list (+24.4% above its 20-DMA, five-session move +27.9%, RSI 71.3). P/S 483x, FCF yield −4.3%, overlay **fail**.

**Read the book as a state detector.** 0 of 4 Tier-A names are fresh, and the audited cohorts diverge sharply: the setup cohort returned +3.25% at T+5 while the momentum cohort gave −3.28% back. Nothing here is a fresh breakout to chase — these are names that already fired, published with the session they fired on.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| LMND | 6.02 | 92.5 | 5.13 | no |
| NUAI | 13.38 | 100.0 | -1.17 | no |
| ORCL | 6.42 | 93.0 | 7.24 | no |
| RLAY | 5.45 | 89.9 | 24.38 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ABVX** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 76.01 | **-1.68%** | 0.99 | 6.34 | 44.5 | 6.49 |
| **FSLY** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 19.68 | **+4.63%** | 0.85 | 8.22 | 53.9 | 8.14 |
| **INFQ** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 8.74 | **-3.96%** | 0.70 | 8.98 | 51.2 | 8.97 |
| **LMND** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout | `fresh+t1` | 40.15 | **+6.19%** | 1.53 | 6.02 | 52.3 | 6.17 |
| **NET** | 2 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish | `t1` | 348.51 | **+1.45%** | 0.61 | 7.54 | 55.6 | 7.17 |
| **NUAI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 4.67 | **-1.48%** | 0.92 | 13.38 | 53.2 | 13.03 |
| **ORCL** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim | `fresh+t1` | 112.42 | **+3.79%** | 1.30 | 6.42 | 53.1 | 5.23 |
| **QNT** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 54.01 | **-0.72%** | 0.63 | 9.72 | 64.3 | 11.79 |
| **RBRK** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 113.48 | **+6.27%** | 0.69 | 8.19 | 51.8 | 7.58 |
| **RGTI** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 10.42 | **-2.53%** | 0.56 | 9.51 | 50.2 | 9.62 |
| **RLAY** | 4 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `t1` | 23.56 | **+3.29%** | 1.49 | 5.45 | 71.3 | 5.63 |
| **WOLF** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish | `fresh+t1` | 21.64 | **+6.08%** | 1.43 | 9.65 | 52.0 | 8.83 |

- **The Focus book (12 names) splits 5 fresh / 7 carried.** Fresh on today's bar: LMND, NUAI, ORCL, RGTI, WOLF. Carried T+1 rows (2026-12-15): ABVX, FSLY, INFQ, NET, QNT, RBRK, RLAY.
- **Only two Focus names are up on the day on real volume.** WOLF +6.08% (1.43x RVOL, 3 up-days, FCF yield +43.1%) and RBRK +6.27% — but RBRK's move came on 0.69x relative volume. LMND (1.53x) and ORCL (1.30x) carry the volume; NUAI (0.92x) and RGTI (0.56x) do not.
- **The long-reversal cohort is bouncing, unevenly.** ABSI +14.81% off a −32.5% five-session slide, RH +4.66% off −36.8%, BIRK +5.91% off −25.8% — while SLS fell −5.80% off −31.9% and USAR −4.90% off −26.4%. The first bounce is showing in names that are not yet confirming.
- **Quality overlay across the book: 364 of 561 checked names fail, 124 pass, 73 unknown.** Inside Focus, NET (debt/equity 3.21), WOLF (1.82), RGTI (negative FCF) and ABVX (P/S 1,236x) each carry a flag; LMND is unknown because it reports no trailing earnings.
- **RVOL is the honest tie-breaker inside Focus:** LMND 1.53 > WOLF 1.43 > ORCL 1.30 > NUAI 0.92 > RGTI 0.56. The names with volume are also the names that are already extended — that is the trade-off this book publishes rather than hides.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 124 | no red flag, and earnings data present |
| `fail` | 364 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 73 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-16

| Metric | Value |
|---|---|
| Universe | 1063 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **24.55%** / 27.85% / 36.03% |
| Advance / decline / unchanged | **593 / 465 / 5** (ratio 1.28) |
| Median name | +0.18% |
| VIX / VIX3M | **23.77 / 24.51** (VIX -6.42% from 25.4) |
| SPY / QQQ / RSP / IWM / QQQE | 696.15 (+1.10%) / 638.94 (+1.98%) / 208.96 (+0.73%) / 258.54 (+0.77%) / 110.41 (+1.67%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ALKS | Alkermes plc | 67.91 | **+27.20%** |
| JBL | Jabil Inc. | 287.42 | **+20.99%** |
| CBRS | Cerebras Systems Inc. | 127.61 | **+17.11%** |
| CRWV | CoreWeave, Inc. | 47.16 | **+14.35%** |
| CIEN | Ciena Corporation | 279.42 | **+13.68%** |
| CLS | Celestica, Inc. | 230.11 | **+13.12%** |
| ENTG | Entegris, Inc. | 151.25 | **+12.20%** |
| P | Everpure, Inc. | 121.16 | **+11.88%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| STLA | Stellantis N.V. | 2.73 | -9.60% |
| STRD | Strategy Inc - 10.00% Series A Perpetual Str | 51.31 | -7.90% |
| KRYS | Krystal Biotech, Inc. | 339.30 | -6.39% |
| LVS | Las Vegas Sands Corp. | 34.24 | -6.09% |
| HEI | Heico Corporation | 336.55 | -5.86% |
| FLUT | Flutter Entertainment plc | 66.52 | -5.75% |
| RKLB | Rocket Lab Corporation | 53.79 | -5.66% |
| MSTR | Strategy Inc | 53.63 | -5.51% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (5):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| CHWY | 26.88 | 4.87 | 25.53 | -2.18% |
| LAES | 36.69 | 18.26 | 3.00 | -25.09% |
| MBX | 69.10 | 8.34 | 83.49 | +0.78% |
| RLAY | 27.89 | 5.63 | 23.56 | +3.29% |
| VKTX | 29.83 | 7.11 | 39.15 | -2.44% |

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

**Long / mean-reversion candidates (5):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ABSI | -32.53 | 10.05 | 7.87 | +14.81% |
| BIRK | -25.79 | 4.94 | 25.26 | +5.91% |
| RH | -36.83 | 7.70 | 59.01 | +4.66% |
| SLS | -31.86 | 13.10 | 10.72 | -5.80% |
| USAR | -26.43 | 10.36 | 4.46 | -4.90% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The theme branch (Hernandez: theme → group → leaders) resolved to **Health Care (IBB, XLV)** and **Consumer Staples (XLP)** from a 99-name pool — and it is *not* what the tape did today. Healthcare's strength today was one catalyst (ALKS +27.20% on the alixorexton Phase 2), while the actual leadership was semiconductors and AI hardware (ALKS aside: Computer Peripherals +8.70% average, Electronic Production Equipment +8.42%, Semiconductors +6.57%). Read the theme branch as a relative-strength ranking, not as the day's driver.

## Method, source health & caveats

| Source | Used for | Status |
|---|---|---|
| TradingView scanner (scanner.tradingview.com/america/scan) | fresh book, breadth universe, index ETFs, industry map | ok — universe 3,712 names fetched / totalCount 3,712; breadth universe 1,063 / 1,063, no truncation |
| shibui MCP bridge (mcp_bridge.py shibui stock_data_query) | 12 context branches, enrichment, CANSLIM growth half, valuation overlay | ok — screen session 2026-12-15 (T+1), 12/12 branches complete |
| Bridge market-recap (get_quotes) | official 16:00 ET closes for the book | ok — market_state: post |
| Cboe delayed-quote CDN | VIX / VIX3M (primary) | **failed: HTTP 403 (Cloudflare) from this egress** — fallback used |
| Yahoo chart API (^VIX, ^VIX3M) | VIX / VIX3M (fallback) | ok — both symbols from the same 16:15:01 ET session bar, 1 pull, identical |
| MCP catalog probe (probe_mcp.py) | capability check | catalog_ok total=176 finance_tools=0; bridge bridge_ok (tradier, marketdata-app, market-recap) |
| web_search | catalysts behind the movers (ALKS, JBL and the AI/semi complex) | ok |

degraded_sources: 1 — the Cboe delayed-quote CDN (HTTP 403); the volatility pair was served by the Yahoo chart API fallback, with both symbols from one session bar.

shibui was T+1 on this run: its newest ingested session was **2026-12-15**, so the CONTEXT screens describe the previous session while the TRIGGER screens describe 2026-12-16's own settled bar. The two are published separately and never blended.

- **Two sessions, never blended.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-16's own settled bar** from the TradingView scanner (457 names); the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) ran on shibui's newest ingested session, **2026-12-15** (T+1, 696 names). Every row publishes data_as_of and source (fresh / t1 / fresh+t1); a carried row is stale, not a signal.
- **Coverage is asserted, not assumed.** Each of the 12 branches was fetched as its own uncapped query and paged until rows collected = rows passing — **12/12 complete, no per-branch LIMIT**. 809 distinct candidates after dedup and merge with the fresh book.
- **One volatility pair, everywhere.** VIX 23.77 / VIX3M 24.51 from a single source (Yahoo chart API, after the Cboe CDN returned HTTP 403), both symbols from the same 16:15:01 ET session bar; the 0.9698 ratio drives uncertainty in every section of this document.
- **Breadth is the settled close, not T+1.** 1,063 names (NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B) from the TradingView scanner, close = the official 16:00 ET print, totalCount 1,063 = rows fetched. The intraday counterpart is cron #10's breadth-snapshot.md (14:00 ET) — different quote times and a different population, so the two are expected to differ.
- **The overlay is a label, not a filter.** 364 of 561 checked names fail at least one red flag, 124 pass, 73 unknown (no trailing earnings — disclosed, never counted as a flag). Nothing is dropped for tripping a rule; the extension label is published on every row and Tier-A splits 0 fresh / 4 extended.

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
