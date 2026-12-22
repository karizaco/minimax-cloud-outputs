---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-22 18:30 ET"
cron_date: "2026-12-22"
screen_data_date: "2026-12-21 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-22 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-22 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 44.76}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Tuesday 22 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · VIX pair from the Yahoo fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-22's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-21**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape: the four-day winning streak is over, and chips broke it.** The S&P 500 fell **-0.42% to 7,318.07** — its first loss in five days, ending the longest winning streak since October — the Dow slipped **-0.04% to 49,781.23**, the Nasdaq Composite lost **-1.08% to 24,745.98** and the Russell 2000 **-0.70% to 2,676.88** (AP / portfolio-terminal, 2026-12-22). The cause is legislative: the House passed the **Export Controls Modernization Act of 2026** 331-0 Monday evening, tightening advanced-chip and equipment exports to China, and the Philadelphia Semiconductor Index fell **-4.57%**.
- **The damage is concentrated in the EDA pair, not across the tape.** Cadence **-13.86%** to $277.71 — its worst day since December 2008 — and Synopsys **-10.68%** to $422.10, with Coherent **-12.62%**, IonQ **-9.74%**, Cerebras **-9.54%**, Tower Semiconductor **-8.57%** and Teradyne **-8.35%**. Nvidia extended losses (S&P Global Ratings cut it to AA- a day after flagging governance risk). Against that, **bitcoin cleared $48,000** (peak $48,336.82 at 17:05 ET) on Anthropic's Claude quantum-proofing notes and short liquidations, and Strategy closed **+6.09%** with its preferreds STRD +8.18% / STRK +6.43%.
- **Participation was positive but the trend is still unrepaired.** 602 advances / 470 declines / 16 unchanged on the same 1,088-name $10B+ universe (ratio 1.28, net **+132**, median +0.14%, mean -0.11%) — yet only **44.76%** (487) sit above their own 20-DMA and the divergence is **-15.24 pp, NARROW**, barely better than Monday's -16.26 pp. Every one of the five index ETFs is **below** its 50-DMA (IWM -2.58%, SPY -1.54%).
- **The book: 710 distinct candidates — 201 on the fresh 2026-12-22 bar, 682 in the T+1 cross-check.** 12 Focus names and only **4 Tier-A**, and Tier-A is **0 fresh / 4 extended**: ASTS, ONDS, RBLX and XE all carry the extension label, and **three of the four closed red** today (ONDS -8.54%, ASTS -8.25%, XE -5.29%).
- **The caveat that changes how you read it:** the CONTEXT screens are shibui T+1 (2026-12-21) while the TRIGGER screens and the breadth read are today's settled bar; the Cboe volatility CDN answered HTTP 403, so VIX/VIX3M came from the Yahoo fallback; and the only book with a measured edge is the parabolic SHORT list (25 names — entry at the next session's open, stop = the reversal day's close).

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 44.76% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 17.35 / VIX3M 20.13 = 0.8619) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -0.82%) |
| `index_below_20sma` | **false** (3 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-15.2 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-22** — the cron day's settled bar | `A_tv_breakout_4pct` 27 · `B_tv_ep9m` 165 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 29 | 201 |
| **T+1** (cross-check) | **2026-12-21** — shibui's newest ingested session | 12 branches | 682 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 173 |
| `t1` | context screens only | 509 |
| `fresh` | trigger screens only | 28 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 210 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 129 | both a setup and a momentum screen fired |
| `momentum` | 210 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 161 | no classified origin |

**Already moved:** the median name in this book had already moved **+0.39%** on its screen session (mean +0.57%), and **97 of 603** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `VKTX` (-27.7% already moved), `MARA` (-9.3% already moved), `BTDR` (-9.0% already moved), `WULF` (-7.7% already moved), `APLD` (-7.2% already moved), `CLSK` (-7.1% already moved), `NAVN` (-6.6% already moved), `NBIS` (-6.4% already moved), `CIFR` (-6.2% already moved), `CORZ` (-5.3% already moved), `IREN` (-4.8% already moved), `RIOT` (-4.6% already moved), `GLXY` (-4.3% already moved), `ANT` (-4.2% already moved), `AMC` (-3.8% already moved), `KLAC` (-3.8% already moved), `RGTI` (-3.3% already moved), `LRCX` (-3.1% already moved), `COHR` (-3.0% already moved), `SMR` (-2.9% already moved), `AAOI` (-2.8% already moved), `RXRX` (-2.5% already moved), `MSTR` (-2.0% already moved), `PURR` (-1.8% already moved), `TME` (-1.8% already moved), `QUBT` (-1.8% already moved), `FIG` (-1.7% already moved), `AMD` (-1.5% already moved), `QXO` (-1.5% already moved), `UUUU` (-1.5% already moved), `FLEX` (-1.5% already moved), `SPCX` (-1.4% already moved), `NTSK` (-1.4% already moved), `TTD` (-1.4% already moved), `IONQ` (-1.3% already moved), `AXTI` (-1.3% already moved), `UEC` (-1.2% already moved), `CRWV` (-1.2% already moved), `MU` (-0.8% already moved), `SKHY` (-0.7% already moved), `SNDK` (-0.5% already moved), `VG` (-0.5% already moved), `LUMN` (-0.4% already moved), `MRVL` (-0.2% already moved), `OKLO` (-0.1% already moved), `ASST` (+0.0% already moved), `JBLU` (+0.0% already moved), `S` (+0.1% already moved), `HPE` (+0.3% already moved), `CRWD` (+0.4% already moved), `BMNR` (+0.5% already moved), `MCHP` (+0.7% already moved), `QBTS` (+0.7% already moved), `INTC` (+0.7% already moved), `XOM` (+1.0% already moved), `JOBY` (+1.1% already moved), `SKYD` (+1.1% already moved), `FRVO` (+1.3% already moved), `CRCL` (+1.3% already moved), `META` (+1.4% already moved), `HIMS` (+1.4% already moved), `SMCI` (+1.5% already moved), `PR` (+1.6% already moved), `RKLB` (+2.0% already moved), `MRNA` (+2.0% already moved), `MP` (+2.0% already moved), `EXK` (+2.1% already moved), `DKNG` (+2.1% already moved), `USAR` (+2.2% already moved), `RDW` (+2.4% already moved), `HOOD` (+2.6% already moved), `AUR` (+3.1% already moved), `COIN` (+3.4% already moved), `PINS` (+3.5% already moved), `LUNR` (+3.5% already moved), `API` (+4.4% already moved), `SNAP` (+4.5% already moved), `SHOP` (+4.8% already moved), `CLF` (+5.0% already moved), `COMP` (+5.0% already moved), `IBRX` (+5.0% already moved), `FLO` (+5.1% already moved), `BB` (+5.3% already moved), `VSNT` (+5.8% already moved), `CHWY` (+6.8% already moved), `PL` (+6.9% already moved), `MLYS` (+8.2% already moved), `U` (+8.4% already moved), `RBLX` (+8.7% already moved), `XE` (+9.2% already moved), `BLSM` (+9.5% already moved), `ONDS` (+10.0% already moved), `RIVN` (+10.3% already moved), `ASTS` (+16.8% already moved), `AGLT` (+19.9% already moved), `CARS` (+32.0% already moved), `AMRZ`, `BAND`, `CEPU`, `EGG`, `GFUZ`, `KODK`, `METC`, `NBTX`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 44 | 44 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 191 | 191 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 12 | 12 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 7 | 7 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 104 | 104 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 3 | 3 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 4 | 4 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 25 | 25 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 263 | 263 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 78 | 78 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 90 | 90 | complete |

Total screened rows **823** across the 12 branches → **710 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **ASTS** | 4 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `fresh+t1` | 30.12 | **-8.25%** | 8.89 | 11.10 | 40.12 | EXTENDED |
| **ONDS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 4.71 | **-8.54%** | 7.30 | 19.49 | 38.44 | EXTENDED |
| **RBLX** | 4 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme | `t1` | 75.43 | **-3.39%** | 5.46 | 34.55 | — | EXTENDED |
| **XE** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish | `fresh+t1` | 9.84 | **-5.29%** | 8.34 | 10.41 | 11.15 | EXTENDED |

### What Tier-A is saying

Four names cleared the >=3-stylist bar, and **every one of them is EXTENDED** — Tier-A is **0 fresh / 4 extended**:
- **ASTS** (AST SpaceMobile) — 4 stylists across 8 branch hits (Stockbee 4% breakout, Stockbee EP9M, TV EP9M, Qullamägi RS, Qullamägi EP, Qullamägi 5-day gainers, peoplewish, Hernandez theme). Close **30.12, -8.25%** today: profit-taking after Monday's **+16.75%** rally on the AT&T / Verizon / T-Mobile direct-to-device carrier win, in a tape where the whole space complex was hit (Rocket Lab -7.98%, LUNR -8~9%). It had already moved **+16.75%** on its screen session. ADR% 8.89, 14-day velocity 11.10, **m1 (5 sessions) +40.12%**. Extension: ATR% **10.22** (99.6th percentile of the $10B+ universe), 11.69% above its 20-DMA. Quality gate `fail` — negative free cash flow yield and debt/equity 2.28.
- **ONDS** — 3 stylists, 6 branch hits (4% breakout, Stockbee EP9M, TV EP9M, Qullamägi EP, Qullamägi 5-day gainers, peoplewish), `fresh+t1`. Close **4.71, -8.54%** — the worst name in the book. ADR% 7.30, 14-day velocity 19.49, **m1 +38.44%**. Extension: ATR% **8.49** (98.8th percentile), **12.79% above its 20-DMA** on a $4.71 price. Quality gate `fail` — negative free cash flow yield plus shibui's earnings-quality flags.
- **RBLX** (Roblox) — 4 stylists, 5 branch hits, **carried** (`t1`, fired on the 2026-12-21 session). Close **75.43, -3.39%**, ADR% 5.46, 14-day velocity 34.55, RSI 71.0, **15.28% above its 20-DMA** — the only Tier-A name that trips the >15% rule. Quality gate `unknown` (no reported trailing earnings; disclosed, not cleared).
- **XE** (X-energy) — 3 stylists, 6 branch hits, `fresh+t1`. Close **9.84, -5.29%**, ADR% 8.34, **m1 +11.15%**, ATR% **9.06** (99.0th percentile), 13.95% above its 20-DMA. Quality gate `fail` — negative free cash flow yield.
**The honest reading:** the tiering is a state detector, so it keeps naming names that already ran — and today it named three of them on the way down. RBLX is carried (`t1`), and carried rows measured **-6.79% at T+5 against -2.06% for fresh ones**: treat a carried Tier-A row as stale, not as a signal. The trigger-side names with move left are in Focus.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| ASTS | 10.22 | 99.6 | 11.69 | no |
| ONDS | 8.49 | 98.8 | 12.79 | no |
| RBLX | 5.10 | 90.6 | 15.28 | yes |
| XE | 9.06 | 99.0 | 13.95 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ASTS** | 4 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme | `fresh+t1` | 30.12 | **-8.25%** | 1.13 | 10.22 | 52.5 | 8.89 |
| **BLSM** | 2 | A_stockbee_4pct, V_peoplewish_shoryuken | `t1` | 12.78 | **-0.16%** | 0.40 | 12.47 | 49.2 | 12.09 |
| **CARS** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid | `t1` | 16.93 | **+0.00%** | 1.30 | 4.53 | 78.3 | 3.97 |
| **CHWY** | 2 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs | `t1` | 27.18 | **-3.27%** | 0.51 | 5.02 | 65.3 | 4.94 |
| **COMP** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 10.39 | **-3.62%** | 0.78 | 5.24 | 49.5 | 5.04 |
| **MLYS** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid | `t1` | 13.10 | **-4.24%** | 1.55 | 7.84 | 39.7 | 6.30 |
| **ONDS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 4.71 | **-8.54%** | 1.00 | 8.49 | 53.1 | 7.30 |
| **QMCO** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 18.90 | **-7.22%** | 0.56 | 9.05 | 61.2 | 9.19 |
| **RBLX** | 4 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme | `t1` | 75.43 | **-3.39%** | 0.61 | 5.10 | 71.0 | 5.46 |
| **RIVN** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 13.14 | **-5.19%** | 0.79 | 5.50 | 57.7 | 5.51 |
| **U** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 51.50 | **-4.86%** | 1.11 | 6.02 | 54.0 | 5.86 |
| **XE** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish | `fresh+t1` | 9.84 | **-5.29%** | 0.91 | 9.06 | 54.4 | 8.34 |

Twelve names, and **all twelve are EXTENDED** — this is a book that has already run.
- **Fresh and carried (`fresh+t1` — the trigger screen re-fired on today's settled bar):** **ASTS -8.25%**, **ONDS -8.54%**, **XE -5.29%**, **RIVN -5.19%**, **U -4.86%**, **COMP -3.62%**.
- **Carried only (`t1`, fired on the 2026-12-21 session):** **QMCO -7.22%**, **MLYS -4.24%**, **RBLX -3.39%**, **CHWY -3.27%**, **CARS 0.00%**, **BLSM -0.16%**.
- **The red half of the book is the carried half.** QMCO (-7.22%) is carried; BLSM and CARS are the two names that did not fall. Nothing in Focus gained on the day — the book is a momentum book and the tape was a semiconductor-led drawdown.
- **The heaviest relative volume in the list** is **MLYS 1.55** (carried), then **CARS 1.30** and **ASTS 1.13**; the rest sit at or below 1.11 — this is a book that has already had its volume.
- **The valuation overlay on this cohort:** 545 symbols → **109 `pass` / 365 `fail` / 71 `unknown`**. A missing earnings line is disclosed as `unknown`, never counted as a flag; ASTS, ONDS and XE all fail on negative free cash flow yield, RBLX is `unknown`.
- **How to read the cohort:** the SETUP cohort is the half with move left (+3.25% at T+5 over 53 sessions, 65.2% beat) against -3.28% for the momentum-only cohort — and `origin_class` and `already_moved_pct` are published per row in `focus.csv`.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 109 | no red flag, and earnings data present |
| `fail` | 365 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 71 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-22

| Metric | Value |
|---|---|
| Universe | 1088 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **44.76%** / 39.98% / 42.37% |
| Advance / decline / unchanged | **602 / 470 / 16** (ratio 1.28) |
| Median name | +0.14% |
| VIX / VIX3M | **17.35 / 20.13** (VIX +2.06% from 17.0) |
| SPY / QQQ / RSP / IWM / QQQE | 728.70 (-0.38%) / 669.19 (-1.30%) / 214.52 (-0.13%) / 265.58 (-0.75%) / 114.20 (-1.35%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| STRD | Strategy Inc - 10.00% Series A Perpetual Str | 62.53 | **+8.18%** |
| STRK | Strategy Inc - 8.00% Series A Perpetual Stri | 61.54 | **+6.43%** |
| MSTR | Strategy Inc | 61.51 | **+6.09%** |
| BEKE | KE Holdings Inc | 19.00 | **+5.44%** |
| EXE | Expand Energy Corporation | 85.89 | **+4.96%** |
| RRC | Range Resources Corporation | 47.59 | **+4.59%** |
| EQT | EQT Corporation | 48.40 | **+4.42%** |
| AMRZ | Amrize Ltd | 45.22 | **+4.34%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| CDNS | Cadence Design Systems, Inc. | 277.71 | -13.86% |
| COHR | Coherent Corp. | 248.63 | -12.62% |
| SNPS | Synopsys, Inc. | 422.10 | -10.68% |
| IONQ | IonQ, Inc. | 32.70 | -9.74% |
| CBRS | Cerebras Systems Inc. | 127.89 | -9.54% |
| TSEM | Tower Semiconductor Ltd. | 133.86 | -8.57% |
| TER | Teradyne, Inc. | 223.92 | -8.35% |
| ASTS | AST SpaceMobile, Inc. | 30.12 | -8.25% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (25):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AEHR | 33.63 | 8.52 | 52.06 | -9.96% |
| AGLT | 50.14 | 14.15 | 15.82 | -2.16% |
| ARM | 29.82 | 6.09 | 187.13 | -5.11% |
| ASTS | 40.12 | 8.89 | 30.12 | -8.25% |
| AXTI | 25.58 | 9.20 | 34.58 | -15.04% |
| BB | 25.61 | 6.23 | 13.09 | -2.24% |
| CBRS | 38.57 | 8.55 | 127.89 | -9.54% |
| CRWV | 38.71 | 9.08 | 52.27 | -4.72% |
| EXK | 32.28 | 5.54 | 8.37 | -4.56% |
| FLNC | 31.15 | 9.52 | 6.07 | -8.17% |
| FRVO | 38.17 | 9.11 | 16.74 | -6.01% |
| IONQ | 27.57 | 9.05 | 32.70 | -9.74% |
| JBL | 33.40 | 4.06 | 298.54 | -4.15% |
| LMND | 28.59 | 5.54 | 44.24 | -1.25% |
| NET | 27.75 | 6.41 | 388.59 | -2.36% |
| ONDS | 38.44 | 7.30 | 4.71 | -8.54% |
| P | 27.93 | 5.66 | 136.57 | -0.44% |
| QNT | 31.92 | 11.37 | 62.96 | -6.03% |
| RBRK | 40.03 | 7.08 | 140.37 | +0.70% |
| RGTI | 28.06 | 9.39 | 11.39 | -10.88% |
| RLAY | 29.57 | 5.42 | 25.51 | +0.55% |
| SHAZ | 40.19 | 13.02 | 29.15 | -8.02% |
| TEM | 29.92 | 6.64 | 68.27 | -4.14% |
| TWST | 41.38 | 7.64 | 126.08 | -9.31% |
| WOLF | 60.98 | 9.05 | 26.96 | -7.16% |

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
| LAES | -25.69 | 18.86 | 2.62 | -11.19% |
| VKTX | -29.38 | 7.38 | 27.91 | -0.43% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The Hernandez theme → group → leaders branch selected the top-3 theme ETFs **IBB, XLC and XLV** (biotech, communication services, health care) and pulled its leaders from the **Health Care** and **Communication Services** buckets — 90 names published as a screen in its own right (sector ETFs only; a single stock cannot displace a real sector theme), off a 263-name candidate pool.
- **The theme book is not today's tape.** Today was semiconductors down and bitcoin up. **Semiconductors averaged -4.05%** across 36 names (still 69.4% above their 20-DMA — the strongest trend in the table, and the worst session in it), Electronic Production Equipment -4.51%, Electronic Components -3.73%, Electrical Products -2.71%. The day's leaders were elsewhere: Financial Conglomerates **+3.97%** average, Oil & Gas Production **+2.59%**, Integrated Oil **+2.19%**, Oil & Gas Pipelines +0.54% (86.7% above their 20-DMA).
- **The weak groups were financials and housing:** Major Banks only **11.8%** above their 20-DMA (-0.15% average), Multi-Line Insurance 12.5%, Property/Casualty Insurance 13.3%, Regional Banks 17.9%, Homebuilding **0.0%** above its 20-DMA, Railroads 0.0%.
- **Why the theme branch still made the cut:** the funnel ranks on relative strength across periods, not on today's move, so it is deliberately slower than the trigger screens. Read it as the slow half of the book — the screens say what moved today, the theme book says which sector leaders are still in trend.

## Method, source health & caveats

| Source | What it served | Status |
|---|---|---|
| TradingView scanner (`scanner.tradingview.com/america/scan`) | the FRESH book, the 4 trigger branches, the 1,088-name breadth universe, the movers | ok — `totalCount` = rows fetched on every pull, no truncation |
| shibui MCP over the bridge (`/workspace/mcp_bridge.py`) | the 12 T+1 context branches, the CANSLIM growth half, the ADR% + GICS enrichment, the valuation overlay | ok — 12/12 branches, coverage asserted |
| Bridge `market-recap get_quotes` | the same-day official close for every book name | ok |
| Yahoo chart API (`^VIX`, `^VIX3M`) | the volatility pair | ok, but **FALLBACK** — the Cboe delayed-quote CDN returned **HTTP 403 (Cloudflare)** from this egress (first seen 2026-11-19, reproduced 2026-12-22). Both symbols read from the same 16:15:01 ET session bar, 1 pull, identical. |
| MCP availability probe (`probe_mcp.py`) | catalog state | `catalog_ok total=178 finance_tools=0` — no financial MCP is registered in this runtime; the bridge is the data path |
| Press — AP / Reuters / portfolio-terminal / Benzinga / GuruFocus / BellRecap / Bitcoin Magazine / Yahoo Finance, 2026-12-22 | the index closes, the Export Controls Modernization Act of 2026, the CDNS/SNPS EDA selloff, the bitcoin rally | ok |

**degraded_sources: 1** — the Cboe volatility CDN (HTTP 403). The Yahoo fallback served the pair, so no field is missing from the artifact; the source that actually served the numbers is named in `breadth.md`.

**Not verified here:** no per-name news catalyst is claimed for the screen names beyond the drivers press covers (the export-control bill for the chip complex, the carrier win for ASTS, bitcoin for the Strategy lines). Everything else in the book is a screen outcome, not a story.

**Cross-reference:** the intraday counterpart `breadth-snapshot.md` (cron #10, 14:00 ET) was NOT modified by this run — its content hash is asserted against the run baseline.

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on the **2026-12-22 settled bar** from the TradingView scanner, where `close` is the official 16:00 ET print. The CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-21**. Every row publishes `data_as_of` + `source`; the two are never blended.
- **Coverage asserted.** 12/12 T+1 branches were fetched as their own uncapped query and paged to completion — `rows_kept == rows_passing` on every branch (823 rows) → **710 distinct candidates** (201 fresh / 682 in the T+1 book / 173 in both). The four fresh branches returned 27 / 165 / 0 / 29 names. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200).
- **Same-day prints.** The bridge `market-recap get_quotes` batch supplies today's official close for every book name, and that print is the close the tables use. A stale print would carry its own date, so it is visible rather than silently presented as today's move.
- **The valuation overlay is a label, not a filter.** 545 symbols → 109 `pass` / 365 `fail` / 71 `unknown`; nothing is dropped from the book for tripping a flag, and a missing earnings line is disclosed as `unknown`, never as a silent pass.
- **Per-stylist files** are split on the BUCKET name and written under the SLUG (`stockbee`, `qullamaggie`, `jeff_sun` → `jeff-sun.md`, `hernandez` → `ariel-hernandez.md`, `peoplewish`); all five files carry rows.
- **Regime payload:** `_regime.json` — flat schema v2, all eight keys present, `atr_extensions` non-empty (5 index ETFs), so `late_cycle` was genuinely computed rather than defaulting to false.
- **The breadth numbers are the cron day's settled close** (TradingView scanner post-close), while the screen metrics in the same document describe the previous session. The shibui T+1 breadth read is kept as a cross-check, not as the published number — the populations differ (1,088 TV names vs shibui's large-cap proxy).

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
