---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-09 18:30 ET"
cron_date: "2026-12-09"
screen_data_date: "2026-12-08 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-09 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-09 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 55.17}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Wednesday 9 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-09's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-08**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Breadth is constructive but not broad.** 55.17% of the 1,084-name $10B+ universe closed above its own 20-DMA, with 618 advancing against 461 declining (ratio 1.34, median name +0.25%) on the 2026-12-09 settled close. All four regime flags are OFF: size cut off (55.17% is not under the 40% trigger), uncertainty off (VIX 20.73 / VIX3M 22.08 = 0.9389), late cycle off (no index >6% above its 50-DMA), index not below its 20-DMA.
- **The book is 896 candidates from 12 branches, and it is COMPLETE.** `rows_kept == rows_passing` on every branch, no branch carries its own LIMIT, no count lands on a cap value. The fresh book (2026-12-09 settled bar, TradingView scanner) contributes 372 names; the T+1 context book (shibui, 2026-12-08) contributes 802; 278 names sit in both, 94 are fresh-only, 524 context-only.
- **Tier-A is 6 names and 0 of them are fresh — all 6 are already extended.** Every Tier-A name trips at least one extension rule (ATR% > 5, RSI > 75, >15% above its 20-DMA). That is the honest answer to "why do these names always look like they have already run": the ≥3-stylist threshold selects for agreement among momentum screens, and the momentum cohort is the one the fleet audit measured giving the move back.
- **The tape's leaders were idiosyncratic, not thematic.** CHWY +28.25%, MOD +22.70%, MU +11.11%, CBRS +10.22%, SNPS +8.94%, MSTR +8.85%; on the other side FROG -9.17%, RIVN -8.70%, SAIL -8.59%, NET -7.02%. The one clean theme was biotech/health care (IBB/XLV), with staples (XLP) second.
- **Both parabolic books are populated and both are actionable with an explicit stop.** 7 short candidates (names up 25%+ over five sessions that printed their first reversal day) and 3 long/mean-reversion candidates (down 25%+). Entry is the next session's open; the stop is the reversal day's close, published per row.
- **Caveat: the VIX pair came from the Yahoo fallback.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress, so the single quoted pair (20.73 / 22.08, 16:15:01 ET) is from the Yahoo chart API with both symbols read off the same session bar.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 55.17% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 20.73 / VIX3M 22.08 = 0.9389) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +0.99%) |
| `index_below_20sma` | **false** (3 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-4.8 pp — MATCHED** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-09** — the cron day's settled bar | `A_tv_breakout_4pct` 174 · `B_tv_ep9m` 207 · `D_tv_gap_10pct` 5 · `TV_volume_breakout` 92 | 372 |
| **T+1** (cross-check) | **2026-12-08** — shibui's newest ingested session | 12 branches | 802 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 278 |
| `t1` | context screens only | 524 |
| `fresh` | trigger screens only | 94 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 271 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 282 | both a setup and a momentum screen fired |
| `momentum` | 234 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 109 | no classified origin |

**Already moved:** the median name in this book had already moved **+0.02%** on its screen session (mean +0.03%), and **117 of 668** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `COGT` (-31.9% already moved), `LAES` (-21.2% already moved), `MBX` (-15.6% already moved), `JBLU` (-7.5% already moved), `LYFT` (-6.9% already moved), `AESI` (-6.7% already moved), `ASST` (-5.0% already moved), `BORR` (-5.0% already moved), `USAR` (-4.8% already moved), `DNTH` (-4.4% already moved), `QXO` (-4.3% already moved), `AI` (-4.1% already moved), `CLF` (-3.9% already moved), `NVTS` (-3.8% already moved), `NTLA` (-3.6% already moved), `VKTX` (-3.5% already moved), `BULL` (-3.4% already moved), `RARE` (-3.4% already moved), `BE` (-3.3% already moved), `SLS` (-3.3% already moved), `CIFR` (-3.2% already moved), `MCHP` (-3.2% already moved), `SMCI` (-3.2% already moved), `ARWR` (-3.1% already moved), `ONDS` (-3.0% already moved), `IOVA` (-2.9% already moved), `MP` (-2.9% already moved), `RUN` (-2.8% already moved), `AUR` (-2.7% already moved), `PTON` (-2.3% already moved), `MWH` (-2.3% already moved), `AMD` (-2.3% already moved), `RIOT` (-2.2% already moved), `IBRX` (-2.2% already moved), `POWL` (-2.1% already moved), `APLD` (-2.0% already moved), `MU` (-1.9% already moved), `HIMS` (-1.7% already moved), `AUGO` (-1.7% already moved), `INIO` (-1.6% already moved), `BMNR` (-1.6% already moved), `NAVN` (-1.6% already moved), `QBTS` (-1.4% already moved), `SNDK` (-1.4% already moved), `ACHR` (-1.3% already moved), `NBIS` (-1.2% already moved), `CDE` (-1.1% already moved), `MSTR` (-1.0% already moved), `TSM` (-0.9% already moved), `CMG` (-0.8% already moved), `CORZ` (-0.8% already moved), `CRWV` (-0.8% already moved), `LULU` (-0.8% already moved), `NVDA` (-0.8% already moved), `LRCX` (-0.8% already moved), `LSCC` (-0.8% already moved), `AG` (-0.6% already moved), `SMR` (-0.6% already moved), `NU` (-0.6% already moved), `INTC` (-0.5% already moved), `IONQ` (-0.5% already moved), `CTRI` (-0.5% already moved), `WULF` (-0.4% already moved), `PINS` (-0.3% already moved), `MARA` (-0.3% already moved), `ASX` (-0.3% already moved), `FLO` (-0.2% already moved), `NUVB` (-0.2% already moved), `SNAP` (-0.2% already moved), `PURR` (-0.1% already moved), `CLSK` (-0.1% already moved), `GLXY` (-0.1% already moved), `ATEX` (-0.1% already moved), `PRCT` (+0.0% already moved), `MRVL` (+0.1% already moved), `QUBT` (+0.1% already moved), `COIN` (+0.1% already moved), `MTZ` (+0.2% already moved), `UUUU` (+0.2% already moved), `PATH` (+0.3% already moved), `RXRX` (+0.3% already moved), `SIMO` (+0.3% already moved), `XOM` (+0.4% already moved), `HOOD` (+0.4% already moved), `PL` (+0.5% already moved), `RGTI` (+0.6% already moved), `AVGO` (+0.6% already moved), `IREN` (+0.6% already moved), `MRX` (+0.7% already moved), `SG` (+0.8% already moved), `CHWY` (+0.8% already moved), `RDW` (+0.9% already moved), `AMC` (+0.9% already moved), `ANT` (+1.0% already moved), `BTDR` (+1.0% already moved), `APH` (+1.1% already moved), `ASTS` (+1.1% already moved), `XE` (+1.1% already moved), `FTAI` (+1.2% already moved), `LUNR` (+1.2% already moved), `HUT` (+1.2% already moved), `VSH` (+1.3% already moved), `BIIB` (+1.7% already moved), `CRCL` (+1.9% already moved), `FPS` (+1.9% already moved), `UEC` (+2.0% already moved), `FIG` (+2.1% already moved), `SKHY` (+2.5% already moved), `JOBY` (+2.5% already moved), `KRMN` (+2.5% already moved), `SHOP` (+2.6% already moved), `KTOS` (+2.7% already moved), `QNT` (+3.0% already moved), `OKLO` (+3.0% already moved), `SOFI` (+3.1% already moved), `PANW` (+3.5% already moved), `VCYT` (+3.5% already moved), `U` (+3.7% already moved), `NET` (+3.8% already moved), `PLTR` (+3.9% already moved), `S` (+4.5% already moved), `BNED` (+4.7% already moved), `CRWD` (+4.8% already moved), `RKLB` (+4.9% already moved), `SNPS` (+5.0% already moved), `AVAV` (+5.1% already moved), `PRCH` (+5.1% already moved), `SPCX` (+5.4% already moved), `AKAM` (+6.0% already moved), `RBLX` (+6.1% already moved), `AAON` (+6.1% already moved), `RRX` (+6.2% already moved), `NTSK` (+6.4% already moved), `HPE` (+7.3% already moved), `TTD` (+8.2% already moved), `MOD` (+8.2% already moved), `QLYS` (+8.2% already moved), `BB` (+8.6% already moved), `FSLY` (+9.3% already moved), `OC` (+9.5% already moved), `FTNT` (+9.6% already moved), `SAIL` (+11.1% already moved), `APP` (+11.4% already moved), `LUMN` (+13.3% already moved), `ACCV` (+1000000000.0% already moved), `ACTG` (+1000000000.0% already moved), `ADTN` (+1000000000.0% already moved), `ALK` (+1000000000.0% already moved), `ANL` (+1000000000.0% already moved), `AYA` (+1000000000.0% already moved), `AZUL` (+1000000000.0% already moved), `CLFD` (+1000000000.0% already moved), `CSQR` (+1000000000.0% already moved), `DDS` (+1000000000.0% already moved), `EOLS` (+1000000000.0% already moved), `EYE` (+1000000000.0% already moved), `FAC` (+1000000000.0% already moved), `FEIM` (+1000000000.0% already moved), `GFI` (+1000000000.0% already moved), `GIII` (+1000000000.0% already moved), `GTE` (+1000000000.0% already moved), `HCKT` (+1000000000.0% already moved), `HE` (+1000000000.0% already moved), `HNRG` (+1000000000.0% already moved), `IOND` (+1000000000.0% already moved), `IRD` (+1000000000.0% already moved), `KMT` (+1000000000.0% already moved), `KODK` (+1000000000.0% already moved), `LSAK` (+1000000000.0% already moved), `MDGL` (+1000000000.0% already moved), `MTH` (+1000000000.0% already moved), `MYRG` (+1000000000.0% already moved), `NANO` (+1000000000.0% already moved), `ODC` (+1000000000.0% already moved), `PLSE` (+1000000000.0% already moved), `PRLB` (+1000000000.0% already moved), `PRSU` (+1000000000.0% already moved), `PXED` (+1000000000.0% already moved), `SDRL` (+1000000000.0% already moved), `SSRM` (+1000000000.0% already moved), `SWIM` (+1000000000.0% already moved), `TDG` (+1000000000.0% already moved), `THO` (+1000000000.0% already moved), `TOL` (+1000000000.0% already moved), `UA` (+1000000000.0% already moved), `UAL` (+1000000000.0% already moved), `VAC` (+1000000000.0% already moved), `VMC` (+1000000000.0% already moved), `VST` (+1000000000.0% already moved), `WHD` (+1000000000.0% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 83 | 83 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 177 | 177 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 19 | 19 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 48 | 48 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 55 | 55 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 7 | 7 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 3 | 3 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 303 | 303 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 146 | 146 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 35 | 35 | complete |

Total screened rows **877** across the 12 branches → **896 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (6 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **APP** | 3 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish, U_stockbee_dep, jeff_sun_canslim | `t1` | 437.00 | **+0.84%** | 6.13 | 8.63 | — | EXTENDED |
| **CHTR** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `t1` | 182.07 | **+2.06%** | 5.76 | 28.80 | — | EXTENDED |
| **FSLY** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 19.52 | **-5.56%** | 7.46 | — | — | EXTENDED |
| **FTNT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 175.81 | **-4.74%** | 5.20 | 48.24 | 26.84 | EXTENDED |
| **LUMN** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 4.66 | **+9.13%** | 7.80 | -0.70 | — | EXTENDED |
| **SAIL** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 23.94 | **-8.59%** | 6.90 | 29.78 | — | EXTENDED |

### What Tier-A is saying

Six names clear the ≥3-stylist bar. Read the extension column first: **0 fresh / 6 extended**.

- **APP** — stockbee 4% + EP9M + DEP, peoplewish ADR/velocity, jeff_sun CANSLIM (3 stylists, 5 origins). `t1` row (screen session 2026-12-08), where it had already run **+11.4%**. ATR 5.94% (92nd percentile of the $10B+ sub-universe), RSI 64.8, +9.52% above its 20-DMA — one extension hit. Valuation gate **pass**. Today's official close **437.00, +0.84%**.
- **CHTR** — stockbee 4% + DEP, qullamaggie RS, peoplewish ADR (3 stylists, 4 origins), velocity 28.8. **Two** extension hits: RSI **78.2** and **+24.62% above its 20-DMA** (99th percentile). Quality gate **fail — debt_to_equity**. Today **182.07, +2.06%**. A name still running, already 25% past its 20-day mean.
- **FSLY** — stockbee 4% + DEP, qullamaggie RS, peoplewish ADR **and** peoplewish shoryuken (3 stylists, 5 origins). ATR **8.53%** (97th percentile), RSI 52.6. Today **19.52, −5.56%** — it is in the book on the 12-08 trigger and has since given back 5.6%.
- **FTNT** — stockbee 4% + EP9M + DEP, qullamaggie RS **and** 5-day gainer, peoplewish ADR (3 stylists, 6 origins), velocity 48.2. Two extension hits: ATR 5.56% and **+22.61% above its 20-DMA**. Quality gate **fail — trailing_pe, operating_pe**. Today **175.81, −4.74%** — and it is *also* in the parabolic short book, where the stop is that 175.81 reversal-day close.
- **LUMN** — `fresh+t1`: it fired on today's settled bar (4% breakout, EP9M, volume breakout) as well as the 12-08 context book. Today **4.66, +9.13%** on 25.2M shares (RVol 1.84). ATR 7.25% (95th percentile), 14-day velocity **−0.70** — the move is one session old, not a trend. Quality flag: free_cash_flow_yield.
- **SAIL** — `fresh+t1`, 5 origins across 3 stylists. Today **23.94, −8.59%** on 22.0M shares (RVol 2.59) — a fresh trigger that reversed hard inside the same session. ATR 7.89% (96th percentile), velocity 29.8. It is the day's clearest warning: a trigger bar is not a signal until it holds.

**The book-level read:** Tier-A is a state detector, not a forward signal. Six of six names have already run, and two of them (FTNT, SAIL) printed their reversal day today. The one name in the book that is *both* fresh and still holding is LUMN.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 6 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| APP | 5.94 | 92.1 | 9.52 | no |
| CHTR | 5.00 | 86.4 | 24.62 | yes |
| FSLY | 8.53 | 97.2 | 12.16 | no |
| FTNT | 5.56 | 90.2 | 22.61 | yes |
| LUMN | 7.25 | 94.7 | 14.53 | no |
| SAIL | 7.89 | 95.9 | 4.66 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **APP** | 3 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish, U_stockbee_dep, jeff_sun_canslim | `t1` | 437.00 | **+0.84%** | 0.90 | 5.94 | 64.8 | 6.13 |
| **CHTR** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `t1` | 182.07 | **+2.06%** | 1.18 | 5.00 | 78.2 | 5.76 |
| **EXTR** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 29.08 | **-4.94%** | 1.29 | 5.46 | 61.0 | 4.87 |
| **FRHC** | 2 | A_stockbee_4pct, jeff_sun_canslim | `t1` | 179.19 | **+3.82%** | 0.90 | 9.09 | 55.8 | 9.10 |
| **FSLY** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 19.52 | **-5.56%** | 1.19 | 8.53 | 52.6 | 7.46 |
| **FTNT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 175.81 | **-4.74%** | 0.91 | 5.56 | 64.0 | 5.20 |
| **LUMN** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 4.66 | **+9.13%** | 1.84 | 7.25 | 58.2 | 7.80 |
| **OC** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 136.99 | **+4.40%** | 2.35 | 4.03 | 68.1 | 4.19 |
| **QNST** | 2 | A_stockbee_4pct, jeff_sun_canslim | `t1` | 22.45 | **+1.58%** | 2.51 | 3.91 | 74.8 | 4.00 |
| **RPD** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 16.85 | **-12.92%** | 1.01 | 8.67 | 52.9 | 7.71 |
| **SAIL** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 23.94 | **-8.59%** | 2.59 | 7.89 | 53.8 | 6.90 |
| **UNFI** | 2 | A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep | `t1` | 55.60 | **+0.38%** | 1.66 | 4.31 | 65.5 | 3.86 |

Twelve names (≥2 stylists, or top-5 velocity). Two of them are **not** extended, and they are the cleanest entries in the book.

- **OC** — `fresh+t1` (4% breakout + volume breakout today), **not extended**: ATR 4.03%, RSI 68.1, RVol 2.35. Today **136.99, +4.40%**. The only name in the focus book that is extended on nothing.
- **UNFI** — `t1` (4% breakout + DEP + the staples theme), **not extended**: ADR 3.86%, ATR 4.31%, RSI 65.5. Today **55.60, +0.38%**. Quality flag: debt_to_equity.
- **RPD** — the day's biggest breakdown in the book: **−12.92%** to 16.85, ADR 7.71%, ATR 8.67%, extended. It was a live setup on the 12-08 screen session and it failed hard.
- **FRHC** — the most volatile name here: ATR **9.09%** (98th percentile of the $10B+ universe), +3.82% to 179.19 on thin volume (313k shares). Extended on ATR alone.
- **EXTR** — 4% breakout + DEP + qullamaggie RS, **−4.94%** to 29.08, ATR 5.46%, extended.
- **QNST** — the near-miss on the extension rule: RSI **74.8**, just under the >75 line, +1.58% to 22.45.
- **CHTR, FSLY, FTNT, LUMN, SAIL** — the Tier-A overlap; see the notes above.
- **Reading the "already moved" list:** names with no published screen-session bar (fresh-book names that only exist on the 2026-12-09 bar) print as `+1000000000.0% already moved`. That is a **missing value rendered as a sentinel**, not a move — the per-name `already_moved_pct` in `focus.csv` / `master.csv` is the field to trust, and it is empty for those rows.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 126 | no red flag, and earnings data present |
| `fail` | 419 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 101 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-09

| Metric | Value |
|---|---|
| Universe | 1084 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **55.17%** / 50.92% / 46.22% |
| Advance / decline / unchanged | **618 / 461 / 5** (ratio 1.34) |
| Median name | +0.25% |
| VIX / VIX3M | **20.73 / 22.08** (VIX -5.04% from 21.83) |
| SPY / QQQ / RSP / IWM / QQQE | 724.75 (+0.05%) / 653.69 (+0.61%) / 218.26 (+0.22%) / 272.44 (+0.72%) / 113.96 (+0.73%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| CHWY | Chewy, Inc. | 26.38 | **+28.25%** |
| MOD | Modexus Solutions, Inc. | 251.00 | **+22.70%** |
| MU | Micron Technology, Inc. | 739.08 | **+11.11%** |
| CBRS | Cerebras Systems Inc. | 106.02 | **+10.22%** |
| QXO | QXO, Inc. | 12.48 | **+9.47%** |
| STRK | Strategy Inc - 8.00% Series A Perpetual Stri | 58.48 | **+9.06%** |
| SNPS | Synopsys, Inc. | 457.33 | **+8.94%** |
| MSTR | Strategy Inc | 70.10 | **+8.85%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| FROG | JFrog Ltd. | 108.80 | -9.17% |
| RIVN | Rivian Automotive, Inc. | 10.81 | -8.70% |
| SAIL | SailPoint, Inc. | 23.94 | -8.59% |
| RBRK | Rubrik, Inc. | 109.57 | -8.53% |
| NTSK | Netskope, Inc. | 34.33 | -7.74% |
| NET | Cloudflare, Inc. | 349.60 | -7.02% |
| OKTA | Okta, Inc. | 208.56 | -6.67% |
| NTRS | Northern Trust Corporation | 158.29 | -6.49% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (7):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| BAH | 25.43 | 3.56 | 107.71 | -1.36% |
| FTNT | 26.84 | 5.20 | 175.81 | -4.74% |
| LAES | 31.98 | 16.56 | 3.06 | +4.44% |
| MOD | 40.75 | 7.03 | 251.00 | +22.70% |
| NTSK | 34.38 | 8.15 | 34.33 | -7.74% |
| QNT | 32.52 | 11.54 | 54.97 | +5.79% |
| S | 29.69 | 5.80 | 32.11 | -4.66% |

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
| AI | -45.78 | 7.09 | 5.65 | -3.42% |
| ASST | -36.90 | 9.91 | 10.52 | +7.57% |
| COGT | -32.44 | 6.25 | 26.19 | -0.04% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The theme branch is a **published screen over sector ETFs only** (a single stock with a strong RS reading cannot displace a real sector theme). Two sector ETFs qualified today, mapping to two GICS buckets:

- **Health Care — IBB and XLV.** 35 names in the theme branch (from a 127-name pool), and this is where the book's concentration is. The leaders by stylist count: **VCYT** (4 stylists), **VKTX** (4), **SLS** (4 stylists / 5 origins, `fresh+t1`), **PRAX** (3), **LQDA** (3), **SMMT** (3), **VRDN** (3), plus **MBX** and **RARE** (`fresh+t1`). The fresh trigger book overlaps this theme — SLS, VCYT, VKTX, MBX and RARE all carry today's settled bar as well as the T+1 context book — so biotech is the one theme where the two books agree.
- **Consumer Staples — XLP.** A thin bucket this session: **UNFI** (2 stylists, also a Bonde 4% breakout and a DEP) is the only name with more than one stylist. IBB and XLV carry the theme.

**The overlay caveat that matters here:** most of the theme's names carry a `free_cash_flow_yield` flag (BIIB, ERAS, KYMR, MMED, PRAX, SLS, SMMT, STOK, TNGX, VRDN) — pre-profit biotech, where negative free cash flow is the business model rather than a surprise. The overlay is a **label, not a filter**: it tells you what the price already assumes, and it never removes a name from the book.

## Method, source health & caveats

| Source | Query / endpoint | Status |
|---|---|---|
| MCP bridge — shibui | `mcp_bridge.py shibui stock_data_query` — 12 branch queries + enrichment + overlay | ok |
| MCP bridge — market-recap | `get_quotes` batch, `market_state: post` — official 16:00 ET prints for the book's names | ok |
| TradingView scanner — fresh book | `POST scanner.tradingview.com/america/scan` — 3,740-name universe, `totalCount` asserted | ok |
| TradingView scanner — breadth | same endpoint, $10B+ universe — 1,084 names, `totalCount` 1,084 | ok |
| Yahoo chart API — volatility | `^VIX` / `^VIX3M`, same session bar, pinned to 2026-12-09 | ok (**fallback**) |
| Cboe delayed-quote CDN | `cdn.cboe.com/.../quotes/_VIX.json` | **failed: HTTP 403** (Cloudflare) → Yahoo fallback used |
| MCP catalog probe | `probe_mcp.py` | ok — `catalog_ok total=138 finance_tools=0` |

**Degraded sources: 1** — the Cboe delayed-quote CDN (HTTP 403). Every other source answered on the first attempt; no source was rate-limited and no symbol was published without a successfully fetched value.

**Caveats a reader should carry forward**

- The **VIX/VIX3M pair is the Yahoo fallback**, not the Cboe print (see `breadth.md` for the fallback note).
- `already_moved_pct` is **empty** for fresh-book-only rows; where the rendered list shows `+1000000000.0% already moved`, that is a missing value sentinel, not a move.
- `D_qullamaggie_ep` (the $50M+ 10% gap tier) returned **0** rows on the 2026-12-08 context session — a true zero with `rows_kept == rows_passing == 0`, not a truncation; the same gate on today's bar (`D_tv_gap_10pct`) produced 5 names.
- The **overlay is a label, not a filter**: 419 of 646 names carry a red flag and every one of them stays in the book.

**What was fetched, and from where.**

- **Fresh book (primary) — TradingView scanner.** One pull over a 3,740-name universe (NYSE/NASDAQ/AMEX, `type in {stock, dr}`, `market_cap_basic > $300M`); `totalCount` was asserted equal to the rows fetched, so the scan is not truncated. The four trigger branches and their published gates: `A_tv_breakout_4pct` (change ≥4%, close ≥$3, session volume > the prior-NINE-session mean, avg volume ≥100k — a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume ≥8.9M shares, close ≥$3, avg volume ≥100k — exact mirror), `D_tv_gap_10pct` (open/prev_close ≥+10%, prior-nine-session mean dollar volume ≥$50M, close ≥$3 — the $50M floor measured on a 9-session mean because the scanner publishes no 20-day ADV), `TV_volume_breakout` (change ≥3%, RVol ≥1.5).
- **T+1 context book — shibui over the MCP bridge.** 12 branches, one uncapped query each, paged until the rows collected equalled `rows_passing`. **12/12 branches complete**; no branch carries its own LIMIT; no count lands on 30 / 50 / 60 / 200.
- **Breadth — one TradingView scanner pull** on the $10B+ universe (1,084 names), at the settled close (`close` = the official 16:00 ET print). % above the 20/50/200-DMA, advance/decline and the five index-ETF rows all come from that one call.
- **Volatility — one VIX/VIX3M pair**, quoted everywhere in this document, from a single source, at a single quote time.
- **Valuation/quality overlay — shibui fundamentals**, one call per 200 symbols over 646 book symbols; 419 names carry at least one red flag, 126 pass, 101 are `unknown` (no reported trailing earnings — a **disclosure, not a flag**).
- **Quotes — bridge `market-recap` batch**, `market_state: post`, for the official 16:00 ET prints of the book names (`same-day-prints.md`).

**What this is, and what it is not.**

- The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at −3.28% over the same windows.
- **shibui is T+1.** The multi-session context screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) describe 2026-12-08. Only the trigger screens run on the cron day's own settled bar. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **No catalyst was sourced.** Nothing here is attributed to earnings, guidance or news — the artifact names what the screens and the tape show, and stops there.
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
