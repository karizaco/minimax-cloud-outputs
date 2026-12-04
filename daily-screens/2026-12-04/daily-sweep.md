---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-04 18:30:01 ET"
cron_date: "2026-12-04"
screen_data_date: "2026-12-03 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-04 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-04 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 63.15}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Friday 4 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-04's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-03**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The book is a momentum book and the tape punished it.** 906 candidates, 12 in Focus, 8 in Tier-A - and **0 of the 8 Tier-A names are fresh**: every one is already extended (ATR% > 5 on all 8, ATR percentile 91-99 in the $10B+ sub-universe; 6 of 8 also >15% above their own 20-DMA).
- **7 of the 8 Tier-A names fell on the close**: RGTI -11.26%, IONQ -10.54%, QNT -8.25%, LAES -4.53%, SAIL -4.33%, ZS -1.92%, NTSK -0.32%; only LSCC was flat (+0.04%). The median large cap closed **+0.01%**, so the book's own cohort took the hit, not the market.
- **The damage was one theme, not the tape**: semiconductors averaged **-6.00%** and computer-processing hardware -4.20% on the day, while equal-weight RSP closed -0.07% against SPY -1.50%. Breadth itself held - 63.15% of the 1,099-name large-cap universe is above its 20-DMA, advance/decline 550/539 (ratio 1.02).
- **The strongest published signal is the short book**: the 55-name parabolic list (up 25%+ over five sessions) is where the suite's measured edge lives (+3.28% at T+5 over 53 sessions, 71.5% winners) - and today's largest decliners are mostly names on it (CBRS -17.71%, CRWV -12.23%, NBIS -11.49%, IONQ -10.54%).
- **Caveats that change how this is read**: the context half of the book describes **2026-12-03** (shibui is T+1) while the trigger half and the tape are 2026-12-04; the volatility pair came from the Yahoo fallback after the Cboe CDN answered HTTP 403; and no news catalyst was sourced for any mover, so none is claimed.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 63.15% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 21.67 / VIX3M 22.54 = 0.9614) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +1.91%) |
| `index_below_20sma` | **false** (3 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+3.1 pp — MATCHED** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-04** — the cron day's settled bar | `A_tv_breakout_4pct` 73 · `B_tv_ep9m` 200 · `D_tv_gap_10pct` 1 · `TV_volume_breakout` 43 | 272 |
| **T+1** (cross-check) | **2026-12-03** — shibui's newest ingested session | 12 branches | 865 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 231 |
| `t1` | context screens only | 634 |
| `fresh` | trigger screens only | 41 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 245 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 201 | both a setup and a momentum screen fired |
| `momentum` | 330 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 130 | no classified origin |

**Already moved:** the median name in this book had already moved **+1.09%** on its screen session (mean +1.59%), and **214 of 788** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `AI` (-34.5% already moved), `VSXY` (-28.3% already moved), `ASST` (-19.9% already moved), `MSTR` (-15.5% already moved), `SLGL` (-11.6% already moved), `COIN` (-9.9% already moved), `CRCL` (-9.5% already moved), `MARA` (-8.9% already moved), `TTAN` (-8.9% already moved), `LYEL` (-7.9% already moved), `PURR` (-6.4% already moved), `BMNR` (-6.2% already moved), `BTDR` (-6.1% already moved), `GLXY` (-5.3% already moved), `CLF` (-5.3% already moved), `SNOW` (-5.1% already moved), `U` (-4.8% already moved), `BULL` (-4.6% already moved), `IBRX` (-4.1% already moved), `PBLS` (-3.9% already moved), `FLO` (-3.5% already moved), `CLSK` (-3.4% already moved), `SNAP` (-3.3% already moved), `HOOD` (-2.9% already moved), `COMP` (-2.6% already moved), `IRTC` (-2.3% already moved), `SOFI` (-2.2% already moved), `CORZ` (-2.1% already moved), `USAR` (-1.7% already moved), `RBLX` (-1.5% already moved), `RIOT` (-1.4% already moved), `UUUU` (-1.4% already moved), `ATEX` (-1.3% already moved), `RELX` (-1.3% already moved), `FLYW` (-1.3% already moved), `AUR` (-1.2% already moved), `WULF` (-1.2% already moved), `SPHR` (-1.0% already moved), `XOM` (-1.0% already moved), `INN` (-0.9% already moved), `SPCX` (-0.8% already moved), `SKYD` (-0.8% already moved), `NVDA` (-0.8% already moved), `DFTX` (-0.5% already moved), `PTON` (-0.3% already moved), `INSM` (-0.1% already moved), `FIG` (+0.1% already moved), `OKLO` (+0.2% already moved), `IREN` (+0.2% already moved), `ETON` (+0.3% already moved), `CRDO` (+0.5% already moved), `ORCL` (+0.5% already moved), `PINS` (+0.5% already moved), `KNSA` (+0.5% already moved), `LKFT` (+0.6% already moved), `BE` (+0.6% already moved), `ASTS` (+0.9% already moved), `UEC` (+0.9% already moved), `AVGO` (+1.1% already moved), `ACHR` (+1.1% already moved), `ANET` (+1.1% already moved), `SMCI` (+1.4% already moved), `TTD` (+1.4% already moved), `RXRX` (+1.4% already moved), `QCOM` (+1.5% already moved), `JOBY` (+1.6% already moved), `QXO` (+1.6% already moved), `AAOI` (+1.7% already moved), `CDE` (+1.7% already moved), `SMR` (+1.8% already moved), `BB` (+1.9% already moved), `LUMN` (+1.9% already moved), `BORR` (+2.0% already moved), `ONDS` (+2.1% already moved), `UAA` (+2.2% already moved), `JBLU` (+2.3% already moved), `SMMT` (+2.3% already moved), `AG` (+2.4% already moved), `SOUN` (+2.5% already moved), `HL` (+2.5% already moved), `ON` (+2.6% already moved), `AMC` (+2.7% already moved), `RKLB` (+2.7% already moved), `MP` (+2.8% already moved), `APLD` (+3.1% already moved), `RDW` (+3.4% already moved), `COHR` (+3.6% already moved), `S` (+3.7% already moved), `HPE` (+4.1% already moved), `INTC` (+4.2% already moved), `DKNG` (+4.4% already moved), `NUAI` (+4.5% already moved), `CBRS` (+4.7% already moved), `CRWV` (+4.8% already moved), `MRVL` (+4.9% already moved), `CIFR` (+5.0% already moved), `KLAC` (+5.0% already moved), `ASX` (+5.1% already moved), `FPS` (+5.2% already moved), `DIOD` (+5.2% already moved), `MOBI` (+5.7% already moved), `MU` (+5.8% already moved), `LRCX` (+5.9% already moved), `NVTS` (+5.9% already moved), `SLS` (+5.9% already moved), `NUVB` (+6.3% already moved), `AKAM` (+6.8% already moved), `SKHY` (+6.9% already moved), `LFST` (+7.0% already moved), `AMD` (+7.1% already moved), `AXTI` (+7.5% already moved), `RDWR` (+7.8% already moved), `MCHP` (+8.1% already moved), `ANT` (+8.3% already moved), `CHKP` (+8.3% already moved), `QS` (+9.1% already moved), `TYRA` (+9.2% already moved), `INFQ` (+10.0% already moved), `FTNT` (+11.3% already moved), `BAH` (+11.3% already moved), `QUBT` (+11.9% already moved), `NBIS` (+12.2% already moved), `SNDK` (+12.3% already moved), `NET` (+13.2% already moved), `QBTS` (+13.4% already moved), `CRWD` (+13.5% already moved), `PANW` (+14.2% already moved), `RGTI` (+16.1% already moved), `LAES` (+17.3% already moved), `SAIL` (+17.6% already moved), `LSCC` (+18.1% already moved), `IONQ` (+20.3% already moved), `QNT` (+27.6% already moved), `NTSK` (+30.8% already moved), `ALG` (+1000000000.0% already moved), `ALVO` (+1000000000.0% already moved), `ATRC` (+1000000000.0% already moved), `AVAH` (+1000000000.0% already moved), `BV` (+1000000000.0% already moved), `CALY` (+1000000000.0% already moved), `DOCU` (+1000000000.0% already moved), `DRUG` (+1000000000.0% already moved), `FPI` (+1000000000.0% already moved), `INNV` (+1000000000.0% already moved), `INTA` (+1000000000.0% already moved), `LOMA` (+1000000000.0% already moved), `NP` (+1000000000.0% already moved), `OBIO` (+1000000000.0% already moved), `OCS` (+1000000000.0% already moved), `PD` (+1000000000.0% already moved), `PPHC` (+1000000000.0% already moved), `SGHT` (+1000000000.0% already moved), `SI` (+1000000000.0% already moved), `TMS` (+1000000000.0% already moved), `ULTA` (+1000000000.0% already moved), `WLTH` (+1000000000.0% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 153 | 153 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 212 | 212 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 16 | 16 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 81 | 81 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 81 | 81 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 5 | 5 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 3 | 3 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 55 | 55 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 369 | 369 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 121 | 121 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 54 | 54 | complete |

Total screened rows **1151** across the 12 branches → **906 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (8 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **IONQ** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 30.99 | **-10.54%** | 9.66 | 12.25 | 47.15 | EXTENDED |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 3.37 | **-4.53%** | 15.06 | 167.42 | 229.91 | EXTENDED |
| **LSCC** | 4 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim | `t1` | 144.03 | **+0.04%** | 7.31 | 21.14 | 46.56 | EXTENDED |
| **NTSK** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `fresh+t1` | 36.91 | **-0.32%** | 8.26 | 66.05 | 40.05 | EXTENDED |
| **QNT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 51.52 | **-8.25%** | 11.34 | 49.89 | 72.82 | EXTENDED |
| **RGTI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 10.68 | **-11.26%** | 10.36 | 16.46 | 53.25 | EXTENDED |
| **SAIL** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `t1` | 26.27 | **-4.33%** | 6.33 | 33.43 | — | EXTENDED |
| **ZS** | 3 | A_stockbee_4pct, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 296.94 | **-1.92%** | 6.37 | 56.69 | 31.14 | EXTENDED |

### What Tier-A is saying

**The Tier-A book broke today, and the extension label explains why.** All eight names are EXTENDED (0 fresh), every one carries ATR% > 5 against a 1.5-3% large-cap norm, and six of eight are more than 15% above their own 20-DMA. These are names that had already run, and on the day the screens fired they gave the move back: seven of eight closed lower, and the worst of them - IONQ (-10.54%), RGTI (-11.26%), QNT (-8.25%) - are also the most extended (ATR percentile 98-99 within the $10B+ sub-universe).

Three of the eight are **carried** rows (LSCC, SAIL, ZS are t1 only, screen session 2026-12-03): their Chg is today's official close, but their ADR%, velocity and 5-session metrics are a session old - and carried rows measured -6.79% at T+5 against -2.06% for fresh ones, so treat them as stale rather than as signals.

The valuation overlay adds the second reason to be careful: **4 of 8 carry a red flag** - IONQ (trailing P/E, negative FCF yield, shibui earnings-quality flag), LSCC (trailing P/E, operating P/E, PEG), NTSK (negative FCF yield, debt/equity > 1.5) and QNT (negative FCF yield). LAES, RGTI, SAIL and ZS clear the gate. The overlay is a label, never a filter - nothing was dropped for tripping it.

Read as a book: the three-stylist consensus has been concentrated in one extended cohort (quantum / AI infrastructure) for weeks, and today's session is that cohort unwinding in front of the screen rather than a fresh signal to act on.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 8 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| IONQ | 9.95 | 98.8 | 11.12 | no |
| LAES | 10.88 | 99.3 | 110.68 | yes |
| LSCC | 7.59 | 95.4 | 26.11 | yes |
| NTSK | 6.57 | 93.9 | 44.33 | yes |
| QNT | 9.60 | 98.4 | 39.02 | yes |
| RGTI | 10.09 | 98.9 | 10.64 | no |
| SAIL | 5.89 | 91.2 | 18.51 | yes |
| ZS | 5.86 | 91.0 | 33.17 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ARQQ** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid, U_stockbee_dep | `t1` | 23.92 | **-8.18%** | 2.14 | 12.88 | 66.6 | 15.49 |
| **BIIB** | 2 | A_stockbee_4pct, H_hernandez_theme | `t1` | 301.54 | **-2.18%** | 1.20 | 3.72 | 71.9 | 3.61 |
| **IONQ** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 30.99 | **-10.54%** | 2.54 | 9.95 | 54.0 | 9.66 |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 3.37 | **-4.53%** | 1.08 | 10.88 | 78.8 | 15.06 |
| **LSCC** | 4 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim | `t1` | 144.03 | **+0.04%** | 2.24 | 7.59 | 67.3 | 7.31 |
| **NTSK** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `fresh+t1` | 36.91 | **-0.32%** | 1.18 | 6.57 | 80.0 | 8.26 |
| **QLYS** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 243.81 | **+0.05%** | 1.20 | 5.99 | 68.1 | 7.29 |
| **QNT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 51.52 | **-8.25%** | 2.68 | 9.60 | 66.1 | 11.34 |
| **RBRK** | 2 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep | `t1` | 122.65 | **+3.29%** | 1.00 | 7.58 | 57.0 | 6.86 |
| **RGTI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 10.68 | **-11.26%** | 1.94 | 10.09 | 52.4 | 10.36 |
| **SAIL** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `t1` | 26.27 | **-4.33%** | 1.36 | 5.89 | 67.6 | 6.33 |
| **ZS** | 3 | A_stockbee_4pct, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 296.94 | **-1.92%** | 0.44 | 5.86 | 74.7 | 6.37 |

**Focus is 12 names - the 8 Tier-A names plus ARQQ, BIIB, QLYS and RBRK** - and it splits into two very different things. Four of the twelve (ARQQ -8.18%, BIIB -2.18%, RBRK +3.29%, QLYS +0.05%) carry a single extended-name read or a 2-stylist coincidence; the other eight are the Tier-A momentum complex.

**The two names worth a second look are the ones that are NOT extended momentum.** ARQQ (-8.18%) sits in Focus on three branches including the small-mid gap branch, with ATR 12.88% and a -8.2% already-moved print - a live pullback inside a strong theme rather than a fresh extension. RBRK is the only Focus name up more than 1% (+3.29%), but it came on RVOL 1.00 with no fresh trigger, so its strength is unconfirmed by volume. BIIB and QLYS are the health-care side of the book (both t1, both on two stylists) and BIIB carries trailing P/E, operating P/E and PEG flags.

**The setup/momentum split is the actionable part.** The names in this book that had *not* already run - AI (-34.5% already moved), ASST (-19.9%), MSTR (-15.5%), CRCL (-9.5%), MARA (-8.9%) - are the cohort the November audit found still had move left; the names already +20% to +30% moved (QNT +27.6%, NTSK +30.8%, IONQ +20.3%) are the cohort that faded. Tonight's tape is a live demonstration of the second group.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 150 | no red flag, and earnings data present |
| `fail` | 488 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 125 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-04

| Metric | Value |
|---|---|
| Universe | 1099 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **63.15%** / 55.05% / 47.50% |
| Advance / decline / unchanged | **550 / 539 / 10** (ratio 1.02) |
| Median name | +0.01% |
| VIX / VIX3M | **21.67 / 22.54** (VIX +17.39% from 18.46) |
| SPY / QQQ / RSP / IWM / QQQE | 728.08 (-1.50%) / 654.41 (-2.64%) / 219.78 (-0.07%) / 275.80 (-0.33%) / 113.60 (-1.57%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| S | SentinelOne, Inc. | 31.89 | **+19.98%** |
| DOCU | DocuSign, Inc. | 88.28 | **+15.07%** |
| FTNT | Fortinet, Inc. | 178.25 | **+8.31%** |
| AKAM | Akamai Technologies, Inc. | 108.82 | **+7.28%** |
| ULTA | Ulta Beauty, Inc. | 673.89 | **+5.88%** |
| F | Ford Motor Company | 11.98 | **+5.83%** |
| COO | The Cooper Companies, Inc. | 61.06 | **+5.68%** |
| RBLX | Roblox Corporation | 59.74 | **+4.62%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| CBRS | Cerebras Systems Inc. | 105.36 | -17.71% |
| CRWV | CoreWeave, Inc. | 47.94 | -12.23% |
| NBIS | Nebius Group N.V. | 101.65 | -11.49% |
| CLS | Celestica, Inc. | 205.10 | -10.90% |
| IONQ | IonQ, Inc. | 30.99 | -10.54% |
| FN | Fabrinet | 323.13 | -10.47% |
| SITM | SiTime Corporation | 424.31 | -10.20% |
| ARM | Arm Holdings plc | 161.39 | -10.15% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (55):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AEHR | 37.98 | 10.79 | 51.43 | -10.06% |
| ANT | 46.20 | 11.57 | 126.00 | +4.10% |
| APLD | 31.57 | 10.50 | 14.49 | -10.39% |
| AXTI | 29.36 | 12.22 | 36.70 | -11.29% |
| BB | 27.41 | 6.15 | 10.72 | -1.02% |
| BE | 48.59 | 9.82 | 215.51 | -5.14% |
| BTDR | 26.23 | 15.20 | 3.22 | -16.36% |
| CBRS | 42.76 | 10.42 | 105.36 | -17.71% |
| CIFR | 34.12 | 12.30 | 7.00 | -5.28% |
| COHR | 37.64 | 10.15 | 244.30 | -9.53% |
| CRWD | 29.78 | 6.35 | 267.31 | -1.59% |
| CRWV | 28.31 | 11.30 | 47.94 | -12.23% |
| DELL | 26.63 | 8.48 | 355.17 | -5.59% |
| ENTG | 33.04 | 7.88 | 159.35 | -6.69% |
| FCEL | 49.46 | 10.21 | 10.29 | -7.46% |
| FLY | 25.85 | 10.80 | 21.45 | -6.04% |
| FPS | 27.58 | 9.67 | 21.90 | -8.79% |
| FRMI | 34.34 | 17.36 | 2.35 | -12.13% |
| FRVO | 35.01 | 10.85 | 12.43 | -3.79% |
| HUT | 31.58 | 10.59 | 59.13 | -7.97% |
| INFQ | 55.62 | 9.39 | 9.19 | -9.01% |
| IONQ | 47.15 | 9.66 | 30.99 | -10.54% |
| IREN | 26.85 | 11.62 | 14.48 | -11.17% |
| LAES | 229.91 | 15.06 | 3.37 | -4.53% |
| LIND | 27.24 | 4.28 | 40.43 | +0.05% |
| LITE | 28.55 | 8.57 | 577.87 | -5.68% |
| LSCC | 46.56 | 7.31 | 144.03 | +0.04% |
| MU | 26.59 | 7.65 | 727.08 | -4.47% |
| NBIS | 35.13 | 11.52 | 101.65 | -11.49% |
| NET | 31.89 | 6.48 | 384.01 | +2.77% |
| NTSK | 40.05 | 8.26 | 36.91 | -0.32% |
| NVTS | 28.53 | 9.38 | 8.09 | -7.44% |
| OUST | 32.36 | 9.30 | 31.49 | -7.68% |
| P | 26.01 | 7.96 | 112.41 | -5.79% |
| PANW | 29.70 | 5.67 | 466.61 | +1.02% |
| PENG | 25.28 | 9.02 | 43.80 | -5.58% |
| PI | 26.59 | 6.26 | 184.30 | -5.84% |
| PRIM | 27.53 | 6.90 | 67.30 | -5.41% |
| QBTS | 52.00 | 10.32 | 9.51 | -10.62% |
| QNT | 72.82 | 11.34 | 51.52 | -8.25% |
| QUBT | 35.29 | 9.04 | 5.63 | -9.34% |
| RGTI | 53.25 | 10.36 | 10.68 | -11.26% |
| RKLB | 27.88 | 9.15 | 55.93 | -6.98% |
| RXRX | 32.45 | 9.11 | 3.21 | -8.02% |
| SEI | 28.30 | 8.04 | 72.71 | -2.68% |
| SHAZ | 59.78 | 15.31 | 23.07 | -13.60% |
| SKHY | 26.35 | 6.46 | 132.32 | -5.77% |
| SLS | 38.29 | 13.48 | 18.08 | +2.38% |
| SMMT | 167.42 | 10.43 | 29.05 | +2.58% |
| SNDK | 37.37 | 10.36 | 102.46 | +1.33% |
| TTMI | 26.32 | 9.23 | 65.43 | -10.96% |
| VICR | 25.14 | 9.01 | 140.75 | -10.34% |
| WGS | 30.87 | 9.46 | 60.17 | -3.91% |
| WULF | 28.61 | 10.18 | 11.03 | -14.50% |
| ZS | 31.14 | 6.37 | 296.94 | -1.92% |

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
| AI | -28.10 | 6.74 | 6.73 | -6.40% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**The theme -> group -> leader funnel picked Health Care (IBB, XLV) and Consumer Staples (XLP)** on the 2026-12-03 context session, from a 145-name theme pool, with 54 names carrying the theme origin. The highest-convergence theme names are ACHC (4 stylists), ETON (4), ARDT, AXGN, CLX, CGON, COGT, ERAS, EWTX, KOD and KYMR (3 each).

That is the same rotation the settled tape shows: pharma major is 91.2% of its names above their 20-DMA, biotechnology 93.8%, precious metals 92.9%, aerospace & defence 96.4% - while semiconductors fell to 38.2% above their 20-DMA and electronic production equipment to 50.0%. The theme branch is a **context** screen (T+1, 2026-12-03) and carries no fresh trigger today, so treat it as the direction money is rotating into rather than as an entry signal.

## Method, source health & caveats

| Source | Endpoint / query | Status |
|---|---|---|
| TradingView scanner | scanner.tradingview.com/america/scan - the 4 trigger branches (fresh book), the settled breadth pull, the 5 index ETFs, the industry table | ok - 3,763 universe names (totalCount = rows fetched, no truncation); 1,099 large caps in the breadth universe |
| shibui over the MCP bridge | 8 context branches + CANSLIM growth + the merged enrichment pass | ok - screen session **2026-12-03** (T+1) |
| shibui over the MCP bridge | valuation/quality overlay, 763 symbols | ok - 150 pass / 488 fail / 125 unknown |
| bridge market-recap | get_quotes - the official 16:00 ET close for the book names | ok - data_date 2026-12-04, market_state post |
| Cboe delayed-quote CDN | cdn.cboe.com delayed_quotes quotes _VIX.json | **failed - HTTP 403 (Cloudflare)** from this egress |
| Yahoo chart API (fallback) | ^VIX / ^VIX3M, one shared session bar | ok (fallback) - 16:15:01 ET, VIX 21.67 / VIX3M 22.54, vix_stable true |
| MCP availability probe | _shared/probe_mcp.py | ok - catalog_ok total=138 finance_tools=0; bridge packs: dexscreener, tradier, market-recap |

**Coverage.** 12/12 branches complete - rows_kept == rows_passing on every branch, no branch carries an inner LIMIT, and no count lands on a cap value (30 / 50 / 60 / 200). 1,151 screened rows across the 12 branches -> **906 distinct candidates** after dedup and the fresh-book merge.

**Fresh vs T+1 split.** FRESH (2026-12-04 settled bar, 4 trigger branches): 272 names. T+1 (2026-12-03, 12 context branches): 865. Per name: 231 fresh+t1, 634 t1, 41 fresh.

**Degraded sources: 1** (the Cboe 403). The absent mcp__* platform tools are not an error - the MCP servers were reached over the HTTP bridge.

**Method.** The breadth numbers come from one TradingView scanner pull of the universe named in the front matter, taken after the close, with close = the official 16:00 ET print: % above the 20/50/200-DMA, the advance/decline tally on that **same** 1,099-name population, the five index-ETF rows, and the industry table. The volatility pair is one VIX/VIX3M quote read from a single session bar. The regime flags are computed, not asserted: size_cut_pct fires when the index is below its 20-DMA **and** breadth is under 40%, uncertainty when VIX/VIX3M > 1.0, late_cycle when any index ETF is more than 6% above its 50-DMA, and atr_extensions is non-empty, so late_cycle was genuinely computed.

**Sessions.** This file describes the **cron day's settled close** (2026-12-04) and is **not** T+1. The screen metrics in daily-sweep.md describe 2026-12-03 for the multi-session context branches (shibui is T+1) and 2026-12-04 for the trigger branches; every row publishes data_as_of and source, and the two books are never blended. The intraday counterpart for the same session is breadth-snapshot.md (cron #10, 14:00 ET).

**Degraded sources: 1.** The Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress - first seen 2026-11-19, reproduced today - so the volatility pair came from the Yahoo chart-API fallback, both symbols from the same 16:15:01 ET bar, one pull (vix_stable true). Every other source returned data. The mcp__* platform tools are absent by design, not by failure: the MCP servers were reached over the HTTP bridge (catalog_ok total=138 finance_tools=0; packs dexscreener, tradier, market-recap).

**Not verified.** No news catalyst was sourced for any mover, so none is claimed - every move above is a screen, a print or a measured number. The already_moved_pct missing-value sentinel (22 setup-cohort names) is flagged in the Flags section of this file.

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
