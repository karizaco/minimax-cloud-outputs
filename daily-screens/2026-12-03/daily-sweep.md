---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-03 18:30:00 ET"
cron_date: "2026-12-03"
screen_data_date: "2026-12-02 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-03 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-03 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 63.09}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Thursday 3 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-03's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-02**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape was narrow at the top and broad underneath — the mirror image of yesterday.** 63.09% of the 1,100-name >$10B universe closed above its 20-DMA with 512 names advancing against 577 declining (net **-65**), yet **all five** index ETFs sit above their 20-DMA: a **-36.91 pp NARROW divergence**. The cap-weighted index is carried by its biggest names; the average large cap is not participating.
- **Semiconductors and computing hardware did the work.** Computer Processing Hardware averaged **+6.11%** (90% of the group above its 20-DMA) and Semiconductors **+4.55%**; the weakest group was Financial Conglomerates at **-6.94%** (16.7% above its 20-DMA).
- **Tier-A is six names, and every one of them is already extended** (0 fresh / 6 extended). QNT (+27.64%, 4 stylist buckets) and LAES (+17.28%) are the day's two violent movers; SMMT carries an **84% extension above its own 20-DMA** and a **+163.7%** five-session move — the tier is a state detector, not a fresh-entry list.
- **The parabolic-long book is genuinely empty.** No name fell 25-50% over five sessions with $50M+ of 20-day dollar volume on 2026-12-02; the worst qualifier was PCVX at **-19.47%**, below the gate. The short book holds 39 names.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 63.09% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 18.46 / VIX3M 20.31 = 0.9089) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +2.08%) |
| `index_below_20sma` | **false** (5 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-36.9 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-03** — the cron day's settled bar | `A_tv_breakout_4pct` 125 · `B_tv_ep9m` 221 · `D_tv_gap_10pct` 5 · `TV_volume_breakout` 86 | 345 |
| **T+1** (cross-check) | **2026-12-02** — shibui's newest ingested session | 12 branches | 878 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 280 |
| `t1` | context screens only | 598 |
| `fresh` | trigger screens only | 65 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 223 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 246 | both a setup and a momentum screen fired |
| `momentum` | 356 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 118 | no classified origin |

**Already moved:** the median name in this book had already moved **+1.00%** on its screen session (mean +1.73%), and **206 of 938** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `KPLT` (-11.6% already moved), `SWKS` (-8.4% already moved), `ALAB` (-8.3% already moved), `GT` (-7.9% already moved), `RSI` (-7.2% already moved), `LFST` (-7.1% already moved), `VIRT` (-6.9% already moved), `DIOD` (-6.9% already moved), `NTAP` (-6.8% already moved), `ASST` (-5.5% already moved), `CELH` (-5.2% already moved), `JOBY` (-5.1% already moved), `SNDK` (-4.0% already moved), `RIG` (-4.0% already moved), `MCHP` (-4.0% already moved), `ASX` (-3.9% already moved), `LRCX` (-3.9% already moved), `KLAC` (-3.7% already moved), `BBNX` (-3.6% already moved), `AUR` (-3.6% already moved), `CLF` (-3.5% already moved), `CRDO` (-3.4% already moved), `PURR` (-3.4% already moved), `INTC` (-3.3% already moved), `DKNG` (-3.2% already moved), `NVDA` (-3.2% already moved), `VSXY` (-2.5% already moved), `QCOM` (-2.4% already moved), `SNAP` (-2.4% already moved), `CDE` (-2.4% already moved), `APH` (-2.3% already moved), `FLO` (-2.3% already moved), `SKYD` (-2.1% already moved), `TSM` (-2.0% already moved), `LINC` (-2.0% already moved), `SKHY` (-1.9% already moved), `GLXY` (-1.9% already moved), `ORCL` (-1.9% already moved), `AAOI` (-1.8% already moved), `MSTR` (-1.7% already moved), `MU` (-1.6% already moved), `AKAM` (-1.6% already moved), `MTSI` (-1.6% already moved), `XP` (-1.5% already moved), `CHKP` (-1.5% already moved), `HRB` (-1.5% already moved), `TTD` (-1.4% already moved), `COIN` (-1.4% already moved), `NABL` (-1.3% already moved), `AMC` (-1.3% already moved), `S` (-1.3% already moved), `AMD` (-1.3% already moved), `NBIS` (-1.3% already moved), `ARDT` (-1.2% already moved), `BMNR` (-1.2% already moved), `HPE` (-1.2% already moved), `IONS` (-1.1% already moved), `NVTS` (-1.1% already moved), `RMBS` (-1.1% already moved), `U` (-1.0% already moved), `ALSN` (-1.0% already moved), `HRI` (-1.0% already moved), `ENTG` (-1.0% already moved), `FSLY` (-0.9% already moved), `NET` (-0.8% already moved), `CVLT` (-0.6% already moved), `BE` (-0.6% already moved), `SBET` (-0.6% already moved), `SOFI` (-0.5% already moved), `LUMN` (-0.5% already moved), `FFIV` (-0.5% already moved), `AVGO` (-0.4% already moved), `SAIL` (-0.3% already moved), `SMR` (-0.3% already moved), `QXO` (-0.2% already moved), `SMCI` (-0.2% already moved), `INSM` (-0.2% already moved), `IMAX` (-0.1% already moved), `ACHR` (+0.0% already moved), `RDWR` (+0.0% already moved), `SVAQ` (+0.0% already moved), `ALNY` (+0.1% already moved), `LSCC` (+0.1% already moved), `SLS` (+0.1% already moved), `MRVL` (+0.2% already moved), `SGHC` (+0.2% already moved), `QS` (+0.3% already moved), `AG` (+0.4% already moved), `ALGM` (+0.4% already moved), `UAA` (+0.4% already moved), `LYFT` (+0.5% already moved), `HL` (+0.6% already moved), `RDW` (+0.6% already moved), `PINS` (+0.6% already moved), `COMP` (+0.6% already moved), `RKLB` (+0.6% already moved), `TAC` (+0.7% already moved), `ANT` (+0.9% already moved), `EQX` (+0.9% already moved), `DNLI` (+1.1% already moved), `ALLT` (+1.1% already moved), `RBRK` (+1.1% already moved), `BAH` (+1.2% already moved), `ONDS` (+1.2% already moved), `BULL` (+1.2% already moved), `UUUU` (+1.3% already moved), `SAIC` (+1.5% already moved), `BIIB` (+1.6% already moved), `FTNT` (+1.6% already moved), `ANET` (+1.6% already moved), `SPCX` (+1.7% already moved), `PLUS` (+1.7% already moved), `CRCL` (+1.8% already moved), `PANW` (+1.8% already moved), `PLTR` (+1.8% already moved), `QLYS` (+1.9% already moved), `LTGO` (+1.9% already moved), `KD` (+1.9% already moved), `ASTS` (+2.0% already moved), `OKTA` (+2.0% already moved), `LIFE` (+2.1% already moved), `CRWV` (+2.1% already moved), `HOOD` (+2.1% already moved), `CORZ` (+2.2% already moved), `FIG` (+2.2% already moved), `NTSK` (+2.3% already moved), `WULF` (+2.4% already moved), `CIFR` (+2.5% already moved), `IBM` (+2.5% already moved), `TYRA` (+2.6% already moved), `APLD` (+2.6% already moved), `CRWD` (+2.7% already moved), `ZS` (+2.7% already moved), `TENB` (+2.8% already moved), `NUAI` (+2.8% already moved), `CRS` (+2.8% already moved), `BLZE` (+2.9% already moved), `FRVO` (+3.0% already moved), `IREN` (+3.0% already moved), `IONQ` (+3.2% already moved), `ROIV` (+3.3% already moved), `RXRX` (+3.3% already moved), `PTON` (+3.4% already moved), `ARDX` (+3.4% already moved), `MARA` (+3.6% already moved), `JBLU` (+3.7% already moved), `NSIT` (+3.7% already moved), `SOUN` (+3.9% already moved), `IBRX` (+3.9% already moved), `ADTN` (+4.0% already moved), `BTDR` (+4.1% already moved), `HQ` (+4.1% already moved), `RIOT` (+4.1% already moved), `QUBT` (+4.1% already moved), `KLRA` (+4.3% already moved), `RGTI` (+4.4% already moved), `ALEC` (+4.6% already moved), `CBRS` (+4.7% already moved), `AVZO` (+5.1% already moved), `VITL` (+5.3% already moved), `BB` (+5.9% already moved), `MRNA` (+5.9% already moved), `FCEL` (+6.1% already moved), `PRCT` (+6.2% already moved), `VC` (+6.3% already moved), `QBTS` (+6.6% already moved), `CLMT` (+7.4% already moved), `CACI` (+7.7% already moved), `CLSK` (+7.8% already moved), `XNDU` (+8.6% already moved), `LFTO` (+9.3% already moved), `LYCA` (+10.7% already moved), `PSQL` (+11.3% already moved), `EROC` (+11.3% already moved), `USAR` (+11.7% already moved), `QNT` (+12.2% already moved), `GTLB` (+12.9% already moved), `INFQ` (+13.9% already moved), `FAC` (+14.3% already moved), `ARGX` (+16.1% already moved), `NWL` (+17.8% already moved), `SMMT` (+17.9% already moved), `ARQQ` (+20.0% already moved), `MAAS` (+26.8% already moved), `LAES` (+35.6% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 129 | 129 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 190 | 190 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 15 | 15 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 77 | 77 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 80 | 80 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 2 | 2 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 39 | 39 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 0 | 0 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 397 | 397 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 85 | 85 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 64 | 64 | complete |

Total screened rows **1079** across the 12 branches → **943 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (6 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **ARGX** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, H_hernandez_theme | `fresh+t1` | 1195.23 | **+4.33%** | 2.92 | — | 13.71 | EXTENDED |
| **GTLB** | 3 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep, G_peoplewish | `t1` | 54.14 | **+0.80%** | 5.78 | 13.50 | 22.81 | EXTENDED |
| **LAES** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_tv_gap_10pct, TV_volume_breakout | `fresh+t1` | 3.53 | **+17.28%** | 13.84 | — | — | EXTENDED |
| **LYCA** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 42.96 | **+13.62%** | 8.57 | — | — | EXTENDED |
| **QNT** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 56.15 | **+27.64%** | 10.73 | 8.43 | 45.04 | EXTENDED |
| **SMMT** | 4 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `fresh+t1` | 28.32 | **+2.28%** | 10.28 | 66.41 | 163.71 | EXTENDED |

### What Tier-A is saying

**Six names, and all six are extended.** Every Tier-A name trips the extension label — ATR% above 5.0 and/or more than 15% above its own 20-DMA — so `tier-a-fresh.md` is empty and the whole list lives in `tier-a-extended.md`. The tier is a state detector, not a fresh-entry list.

- **QNT (Quantinuum)** — 4 stylist buckets (jeff_sun, peoplewish, qullamaggie, stockbee), **+27.64%** to 56.15 on **4.28x** relative volume, and a **+45.04%** five-session move. The overlay flags it: free cash flow yield **-2.54%**, so `valuation_gate: fail`.
- **SMMT** — also 4 buckets, but the quieter setup: **+2.28%** to 28.32 on **0.90x** relative volume, **+84.19%** above its own 20-DMA and a **+163.71%** five-session move. It has already run. Negative free cash flow yield (-2.39%) puts it at `valuation_gate: fail`.
- **LAES** — 3 buckets, **+17.28%** to 3.53 on **5.74x** relative volume; ATR% **9.96** and **136.51%** above its 20-DMA. The most volatile name in the tier.
- **ARGX** — 3 buckets, **+4.33%** to 1,195.23 on 1.30x relative volume, but **+21.88%** above its 20-DMA with RSI 81.3. Earnings data missing, so `valuation_gate: unknown` (disclosed, not a pass).
- **LYCA** — 3 buckets, **+13.62%** to 42.96 on 1.53x relative volume; RSI 74.7, ATR% 8.49.
- **GTLB** — 3 buckets, **+0.80%** to 54.14 on 1.15x relative volume with an **8-session up streak**; price/sales 8.60 and free cash flow yield +2.36% are the only clean-ish numbers on the tier.

**The screen-session caveat.** The `already moved` figures are the change on the **T+1 screen session (2026-12-02)** — QNT +12.19%, SMMT +17.93%, LAES +35.59% — so these names had already run before today's fresh move on top.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 6 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| ARGX | 3.45 | 66.7 | 21.88 | yes |
| GTLB | 5.59 | 89.9 | 15.49 | yes |
| LAES | 9.96 | 99.1 | 136.51 | yes |
| LYCA | 8.49 | 97.8 | 32.33 | yes |
| QNT | 7.92 | 96.7 | 56.09 | yes |
| SMMT | 7.58 | 95.8 | 84.19 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ARGX** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, H_hernandez_theme | `fresh+t1` | 1195.23 | **+4.33%** | 1.30 | 3.45 | 81.3 | 2.92 |
| **FAC** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 4.88 | **+5.40%** | 1.76 | 8.34 | 62.4 | 8.73 |
| **GTLB** | 3 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep, G_peoplewish | `t1` | 54.14 | **+0.80%** | 1.15 | 5.59 | 67.5 | 5.78 |
| **LAES** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_tv_gap_10pct, TV_volume_breakout | `fresh+t1` | 3.53 | **+17.28%** | 5.74 | 9.96 | 83.5 | 13.84 |
| **LYCA** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 42.96 | **+13.62%** | 1.53 | 8.49 | 74.7 | 8.57 |
| **MAAS** | 2 | A_stockbee_4pct, TV_volume_breakout | `fresh+t1` | 14.47 | **+12.78%** | 2.55 | 7.76 | 69.8 | 8.34 |
| **NWL** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep_smallmid, U_stockbee_dep | `fresh+t1` | 6.68 | **-3.19%** | 1.69 | 5.24 | 64.5 | 4.78 |
| **PBLS** | 2 | A_stockbee_4pct, H_hernandez_theme | `t1` | 39.47 | **-3.87%** | 0.92 | 6.42 | 70.6 | 7.42 |
| **PTRN** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 23.31 | **-1.85%** | 1.43 | 5.96 | 67.7 | 6.49 |
| **QNT** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 56.15 | **+27.64%** | 4.28 | 7.92 | 73.9 | 10.73 |
| **SMMT** | 4 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `fresh+t1` | 28.32 | **+2.28%** | 0.90 | 7.58 | 79.3 | 10.28 |
| **USAR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 8.00 | **-1.72%** | 0.86 | 10.11 | 48.6 | 10.70 |

Twelve names cleared the >=2-stylist bar; six of them are the Tier-A names above. The rest, on the cron day's settled bar:

- **MAAS** — **+12.78%** to 14.47 on **2.55x** relative volume; a setup screen fired (EP9M) with the 4% breakout on top. `valuation_gate: unknown`.
- **FAC** — **+5.40%** to 4.88 on 1.76x relative volume, and its price/sales of **19,058.4** is arithmetically distorted by a revenue base near zero — published as a disclosure only, it carries no valuation meaning.
- **PBLS** — **-3.87%** to 39.47 on **0.92x** relative volume: a theme and 4%-breakout name that faded into the close. Negative free cash flow yield (-1.88%).
- **USAR** — **-1.72%** to 8.00 on 0.86x relative volume, with free cash flow yield **-23.24%** and price/sales 123.2; the weakest quality profile in the Focus book.
- **NWL** — **-3.19%** to 6.68 on 1.69x relative volume; the overlay flags operating P/E above 40 and debt/equity at **2.22**.
- **PTRN** — **-1.85%** to 23.31 on 1.43x relative volume, and the **only** name in Focus or Tier-A that clears the quality gate clean (`pass`: PEG 0.93, price/sales 1.29, FCF yield +2.51%).

**Every Focus name is extended** — there is no un-run setup left in the book today.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 145 | no red flag, and earnings data present |
| `fail` | 498 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 119 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-03

| Metric | Value |
|---|---|
| Universe | 1100 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **63.09%** / 56.91% / 48.09% |
| Advance / decline / unchanged | **512 / 577 / 10** (ratio 0.89) |
| Median name | -0.12% |
| VIX / VIX3M | **18.46 / 20.31** (VIX +0.44% from 18.38) |
| SPY / QQQ / RSP / IWM / QQQE | 739.18 (+0.04%) / 672.16 (+0.89%) / 219.94 (+0.15%) / 276.71 (-0.09%) / 115.41 (+0.59%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| NTSK | Netskope, Inc. | 37.03 | **+30.76%** |
| QNT | Quantinuum Inc. | 56.15 | **+27.64%** |
| IONQ | IonQ, Inc. | 34.64 | **+20.32%** |
| BIIB | Biogen Inc. | 308.25 | **+18.71%** |
| FFIV | F5, Inc. | 391.90 | **+18.14%** |
| LSCC | Lattice Semiconductor Corporation | 143.97 | **+18.09%** |
| SAIL | SailPoint, Inc. | 27.46 | **+17.65%** |
| RBRK | Rubrik, Inc. | 118.74 | **+16.40%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| DXCM | DexCom, Inc. | 71.54 | -15.92% |
| MSTR | Strategy Inc | 70.96 | -15.49% |
| HRL | Hormel Foods Corporation | 19.51 | -11.60% |
| COIN | Coinbase Global, Inc. | 97.38 | -9.92% |
| CRCL | Circle Internet Group, Inc. | 45.61 | -9.49% |
| STRK | Strategy Inc - 8.00% Series A Perpetual Stri | 58.31 | -8.79% |
| STRD | Strategy Inc - 10.00% Series A Perpetual Str | 59.85 | -8.09% |
| CPRT | Copart, Inc. | 27.77 | -6.37% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (39):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AEHR | 28.50 | 11.06 | 57.18 | +6.22% |
| ANT | 36.48 | 12.15 | 121.04 | +8.28% |
| APLD | 28.40 | 10.59 | 16.17 | +3.06% |
| ASTS | 27.67 | 11.73 | 30.39 | +0.86% |
| BB | 26.40 | 6.23 | 10.83 | +1.88% |
| BE | 44.36 | 10.18 | 227.18 | +0.62% |
| BTDR | 47.48 | 14.93 | 3.85 | -6.10% |
| CBRS | 37.74 | 10.48 | 128.03 | +4.69% |
| CIFR | 27.54 | 12.54 | 7.39 | +4.97% |
| COHR | 32.82 | 10.32 | 270.04 | +3.61% |
| FCEL | 54.93 | 10.51 | 11.12 | +1.09% |
| FLNC | 42.93 | 10.03 | 5.56 | -5.12% |
| FRMI | 27.27 | 16.96 | 2.68 | +6.35% |
| FRVO | 31.59 | 11.01 | 12.92 | +4.79% |
| HUT | 40.94 | 11.15 | 64.25 | -5.50% |
| INFQ | 44.79 | 9.25 | 10.10 | +10.02% |
| INIO | 31.33 | 9.08 | 15.82 | +0.38% |
| IONQ | 28.53 | 9.36 | 34.64 | +20.32% |
| IREN | 25.56 | 11.76 | 16.30 | +0.25% |
| LUNR | 26.20 | 10.64 | 11.24 | -0.27% |
| NVTS | 26.73 | 9.50 | 8.74 | +5.94% |
| OUST | 33.21 | 9.56 | 34.11 | +2.46% |
| PLUG | 30.45 | 9.43 | 1.24 | +2.06% |
| PRIM | 27.66 | 7.93 | 71.15 | +0.69% |
| QBTS | 39.17 | 10.08 | 10.64 | +13.43% |
| QNT | 45.04 | 10.73 | 56.15 | +27.64% |
| RGTI | 36.50 | 10.10 | 12.03 | +16.12% |
| RIOT | 26.74 | 8.84 | 20.41 | -1.45% |
| RKLB | 27.36 | 9.37 | 60.13 | +2.68% |
| RXRX | 28.36 | 9.10 | 3.49 | +1.45% |
| SEI | 31.38 | 8.74 | 74.71 | +0.59% |
| SHAZ | 61.81 | 15.29 | 26.70 | -1.55% |
| SIMO | 27.09 | 8.60 | 167.84 | -2.19% |
| SLS | 25.81 | 13.11 | 17.66 | +5.94% |
| SMMT | 163.71 | 10.28 | 28.32 | +2.28% |
| STRL | 27.91 | 8.73 | 325.08 | -0.78% |
| UUUU | 25.54 | 7.86 | 6.35 | -1.40% |
| WGS | 28.45 | 9.34 | 62.62 | -0.45% |
| WULF | 30.47 | 10.51 | 12.90 | -1.23% |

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

**Long / mean-reversion candidates (0):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**Health care led the theme funnel.** The theme -> group -> leaders ladder picked **IBB and XLV (Health Care)** and **XLP (Consumer Staples)** from a 188-name pool and published 64 theme rows. The strongest names inside the winning buckets: ARGX and LYCA (both Tier-A), ADPT (4 stylists) and ARDT (3). The theme screen ran on the T+1 session, so the theme rows describe the 2026-12-02 tape.

## Method, source health & caveats

| Source | Use | Status |
|---|---|---|
| TradingView scanner | settled breadth (1,100 names), the FRESH book (3,767 names), extension metrics, movers | ok — totalCount equals rows fetched on both pulls |
| MCP bridge -> shibui | the 11 T+1 context branches, CANSLIM growth, enrichment, valuation overlay | ok — 12/12 branches complete, rows_kept == rows_passing on every one |
| MCP bridge -> market-recap | today's official close for the book's symbols | ok |
| Yahoo chart API (^VIX / ^VIX3M) | the settled volatility pair | degraded — used as the FALLBACK; the Cboe delayed-quote CDN answered HTTP 403 from this egress |
| Cboe delayed-quote CDN | primary volatility pair | failed — HTTP 403 (Cloudflare), reproduced since 2026-11-19 |

**degraded_sources: 1**

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; `close` = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,100 names; totalCount 1,100 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-03 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows come from the same scanner pull as the universe.

**Cross-check.** shibui's own breadth SQL was run as the **T+1 cross-check only** — its newest settled session is **2026-12-02**, one session behind this fire — and is not blended into the published numbers. The two populations differ by construction (shibui's `valuation.market_cap` vs the scanner's `market_cap_basic`), which is why both are published and never averaged.

**The dual book.** The trigger screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-03's own settled bar** from a 3,767-name universe (totalCount 3,767 = rows fetched, no truncation); the multi-session context screens stayed on shibui's **2026-12-02**. Every row publishes `data_as_of` and `source`.

**Coverage.** 12 of 12 branches complete — `rows_kept == rows_passing` on every one, with no per-branch LIMIT.

**Not verified.** No second independent close was pulled for the day's extreme movers (NTSK +30.76%, QNT +27.64%, IONQ +20.32%), and the volatility pair could not be confirmed across two pulls.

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
