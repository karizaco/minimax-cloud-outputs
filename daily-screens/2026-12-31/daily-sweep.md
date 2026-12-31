---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "18:30 ET (2026-12-31)"
cron_date: "2026-12-31"
screen_data_date: "2026-12-30 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-31 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-31 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 50, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 39.91}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
status: degraded
degraded_sources: 1
run_status: on_time
---

# Daily Screener Sweep — Thursday 31 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-31's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-30**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Day over day** (vs the 2026-12-30 sweep): Tier-A **4 → 7** — new **BB, JLHL, NET, NTSK, RBRK, WOLF**; dropped **IONQ, OKTA, USAR**; **S** still on. Focus **12 → 12**: 9 new (BB, FSLY, JLHL, NET, NTSK, PLAY, RBRK, RDWR, WOLF), 9 dropped (ALLT, FEIM, IONQ, NGL, OKTA, QMCO, RXRX, USAR, UTI), 3 still on (ARQQ, RPD, S).
- **The one number:** **39.91%** of 1,085 large caps closed above their 20-DMA — down **7.93 pp** from 47.84% — with **234 advancing against 844 declining** (ratio 0.28, net **−610**); the **size cut is now ON** (index below its 20-DMA, breadth under the 40% trigger).
- **The deviation that changes how to read it:** the divergence band **flipped NARROW → MATCHED** (−32.16 pp → **−0.09 pp**), so the index and the average large cap are now in the same posture — but this book is long the day's winners on a session where **78% of large caps fell**, and Tier-A is **0 fresh / 7 extended**.
- **Full table:** `master.csv` (506 candidates) · `tier-a.csv` · `focus.csv`.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **50** (size cut is ON - the index is below its 20-DMA and breadth 39.91% is UNDER the 40% trigger) |
| `uncertainty` | **false** (VIX 17.69 / VIX3M 19.8 = 0.8934) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -1.50%) |
| `index_below_20sma` | **true** (2 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-0.1 pp — MATCHED** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-31** — the cron day's settled bar | `A_tv_breakout_4pct` 18 · `B_tv_ep9m` 136 · `D_tv_gap_10pct` 2 · `TV_volume_breakout` 31 | 167 |
| **T+1** (cross-check) | **2026-12-30** — shibui's newest ingested session | 12 branches | 480 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 141 |
| `t1` | context screens only | 339 |
| `fresh` | trigger screens only | 26 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 183 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 89 | both a setup and a momentum screen fired |
| `momentum` | 144 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 90 | no classified origin |

**Already moved:** the median name in this book had already moved **-1.11%** on its screen session (mean -0.72%), and **49 of 415** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `NUAI` (-16.5% already moved), `CRML` (-13.2% already moved), `AGLT` (-9.6% already moved), `USAR` (-8.4% already moved), `WULF` (-7.7% already moved), `IREN` (-7.7% already moved), `CLSK` (-7.1% already moved), `APLD` (-6.4% already moved), `CIFR` (-6.4% already moved), `MARA` (-5.7% already moved), `UEC` (-5.0% already moved), `ASTS` (-4.8% already moved), `CORZ` (-4.8% already moved), `CRWV` (-4.7% already moved), `RIOT` (-4.5% already moved), `AUR` (-4.5% already moved), `LUMN` (-3.9% already moved), `TTD` (-3.8% already moved), `NBIS` (-3.2% already moved), `JOBY` (-2.9% already moved), `NVTS` (-2.3% already moved), `QBTS` (-2.0% already moved), `MU` (-2.0% already moved), `AMC` (-1.8% already moved), `ONDS` (-1.8% already moved), `MP` (-1.7% already moved), `BMNR` (-1.6% already moved), `RDW` (-1.1% already moved), `SNDK` (-1.1% already moved), `CLF` (-1.1% already moved), `MRVL` (-1.0% already moved), `SMCI` (-1.0% already moved), `ASST` (-0.9% already moved), `RGTI` (-0.8% already moved), `AMD` (-0.8% already moved), `UUUU` (-0.8% already moved), `XOM` (-0.6% already moved), `RIVN` (-0.6% already moved), `ZIM` (-0.5% already moved), `RKLB` (-0.4% already moved), `MSTR` (-0.3% already moved), `ARGX` (+0.0% already moved), `JBLU` (+0.6% already moved), `ONC` (+0.8% already moved), `SLS` (+1.2% already moved), `ANT` (+2.0% already moved), `UAA` (+2.3% already moved), `PURR` (+2.4% already moved), `IONQ` (+5.8% already moved), `S` (+7.7% already moved), `NTSK` (+8.2% already moved), `BB` (+11.7% already moved), `JLHL` (+77.0% already moved), `CVX`, `ERO`, `FCX`, `HBM`, `HUN`, `IE`, `KC`, `OLN`, `SCCO`, `SLSR`, `TGB`, `WEN`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 39 | 39 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 127 | 127 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 27 | 27 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 26 | 26 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 49 | 49 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 1 | 1 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 168 | 168 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 59 | 59 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 20 | 20 | complete |

Total screened rows **518** across the 12 branches → **506 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (7 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **BB** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `fresh+t1` | 14.34 | **-0.83%** | 5.94 | 34.89 | — | EXTENDED |
| **JLHL** | 3 | A_stockbee_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 19.79 | **+3.50%** | 22.25 | — | 53.61 | EXTENDED |
| **NET** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 410.41 | **-1.58%** | 5.62 | 19.28 | — | EXTENDED |
| **NTSK** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 43.72 | **-2.58%** | 6.73 | 30.73 | — | EXTENDED |
| **RBRK** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 167.97 | **+2.03%** | 6.69 | 50.24 | — | EXTENDED |
| **S** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 39.29 | **-0.30%** | 5.18 | 22.73 | — | EXTENDED |
| **WOLF** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 25.80 | **-6.35%** | 7.46 | 40.56 | — | EXTENDED |

### What Tier-A is saying

**JLHL** (+3.50% to 19.79 on 2.9M shares) is the loudest name in the book and the freshest trigger: 3 stylists across 4 origins, **+77.04% already moved** on its screen session, ATR **15.93%** (100.0th percentile vs the $10B+ sub-universe), **78.71% above its 20-DMA**, RSI 77.7 and relative volume 3.38. It is also the only Tier-A name whose screen move exceeded 50%, and its earnings are a disclosure, not a clearance — `valuation_gate: unknown`.

**BB** has the most stylist agreement in the book (3 stylists, 6 origins) and is its most liquid name (36.2M shares) — and it closed **down 0.83%** on the day it printed. It is also the most expensive: trailing P/E **99.0**, operating P/E **94.3**, PEG **6.41**, price/sales 13.3 (`valuation_gate: fail`), 19.53% above its 20-DMA, RSI 76.8, ATR 5.16 (93.7th percentile).

**RBRK** (+2.03% to 167.97 on 7.6M shares) is the booker's cleanest trend name: **12 consecutive up sessions**, the highest 14-day velocity in the list (50.24), RSI 75.8 and **31.69% above its 20-DMA** — with no reported trailing earnings, so `valuation_gate: unknown` (disclosed, not cleared) and a positive FCF yield of 0.90%.

**NET** (−1.58% to 410.41) and **NTSK** (−2.58% to 43.72) are the two names where the growth screen and the balance sheet disagree most: NET carries **debt/equity 3.21** on price/sales 54.3 with a negative profit margin, and NTSK is the worst reading in Tier-A — **FCF yield −0.32%, debt/equity 10.11, profit margin −51.2%** — on RSI 74.3 and 16.06% above its 20-DMA. Both are `valuation_gate: fail`.

**S** (−0.30% to 39.29) is the only name that survives day over day, and it is the most overbought in the book: **RSI 81.52**, 17.88% above its 20-DMA, 5 origins across 3 stylists, `valuation_gate: unknown`.

**WOLF** (−6.35% to 25.80) is the reversal print: it cleared 3 stylists and then fell more than 6% on the day the screens fired, with ATR 8.51 (99.2nd percentile), debt/equity 2.09 and a 3-month relative strength of −2.06. Momentum-origin names that fire and reverse are exactly the cohort the November audit found gives the move back.

**The honest summary:** Tier-A is **0 fresh / 7 extended**, and **5 of the 7 closed lower** on the day they printed. These are names that already ran, not names about to — and on a 0.28 advance/decline tape that matters.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 7 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| BB | 5.16 | 93.7 | 19.53 | yes |
| JLHL | 15.93 | 100.0 | 78.71 | yes |
| NET | 5.16 | 93.8 | 10.50 | no |
| NTSK | 5.62 | 95.3 | 16.06 | yes |
| RBRK | 5.08 | 93.4 | 31.69 | yes |
| S | 4.53 | 91.3 | 17.88 | yes |
| WOLF | 8.51 | 99.2 | 9.27 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ARQQ** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 23.39 | **+2.90%** | 1.15 | 11.90 | 61.7 | 16.16 |
| **BB** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `fresh+t1` | 14.34 | **-0.83%** | 1.49 | 5.16 | 76.8 | 5.94 |
| **FSLY** | 2 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep | `t1` | 20.94 | **-3.37%** | 1.09 | 6.58 | 56.4 | 6.19 |
| **JLHL** | 3 | A_stockbee_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 19.79 | **+3.50%** | 3.38 | 15.93 | 77.7 | 22.25 |
| **NET** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 410.41 | **-1.58%** | 0.68 | 5.16 | 64.9 | 5.62 |
| **NTSK** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 43.72 | **-2.58%** | 0.79 | 5.62 | 74.3 | 6.73 |
| **PLAY** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 11.16 | **+4.40%** | 0.90 | 6.50 | 78.8 | 10.50 |
| **RBRK** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 167.97 | **+2.03%** | 1.86 | 5.08 | 75.8 | 6.69 |
| **RDWR** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 52.15 | **-0.74%** | 0.54 | 4.55 | 78.4 | 5.50 |
| **RPD** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 23.23 | **-2.80%** | 0.84 | 6.55 | 68.2 | 7.86 |
| **S** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 39.29 | **-0.30%** | 1.31 | 4.53 | 81.5 | 5.18 |
| **WOLF** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish | `t1` | 25.80 | **-6.35%** | 0.58 | 8.51 | 54.0 | 7.46 |

The Focus cap binds again at 12, and **every one of the 12 is EXTENDED** — no fresh name clears the bar. Seven of the twelve are the Tier-A list itself.

The five names in Focus but not Tier-A: **PLAY** (+4.40% to 11.16, RSI 78.8, FCF yield and debt/equity both red) is the day's best Focus print; **ARQQ** (+2.90% to 23.39, ATR 11.90, already +17.89% moved) is the most extended; **RPD** (−2.80%) and **RDWR** (−0.74%, four quality flags) are the weakest quality readings in the book; **FSLY** (−3.37%) is the plainest momentum name on the list.

Only **4 of the 12 closed up** (PLAY, JLHL, RBRK, ARQQ) on a session where 844 of 1,085 large caps fell — the screens are a strength detector, so a weak tape publishes a book that is long the day's winners.

The setup cohort inside Focus is the least-run end of the list (NUAI −16.5% already moved, CRML −13.2%, AGLT −9.6%, USAR −8.4%), and those are the names the November audit found still had move left — the momentum cohort of the same books gave it back.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 62 | no red flag, and earnings data present |
| `fail` | 276 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 59 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-31

| Metric | Value |
|---|---|
| Universe | 1085 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **39.91%** / 35.67% / 41.11% |
| Advance / decline / unchanged | **234 / 844 / 7** (ratio 0.28) |
| Median name | -0.70% |
| VIX / VIX3M | **17.69 / 19.8** (VIX +5.17% from 16.82) |
| SPY / QQQ / RSP / IWM / QQQE | 723.41 (-0.85%) / 662.52 (-1.06%) / 213.32 (-0.96%) / 259.94 (-0.96%) / 112.92 (-1.05%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| FCX | Freeport-McMoRan, Inc. | 56.30 | **+12.53%** |
| SCCO | Southern Copper Corporation | 145.92 | **+4.53%** |
| TECK | Teck Resources Ltd | 50.43 | **+4.35%** |
| WRB/PH | W.R. Berkley Corporation 4.125% Subordinated | 15.82 | **+4.08%** |
| BG | Bunge Limited | 91.16 | **+3.73%** |
| FITB/PK | Fifth Third Bancorp Depositary Shares each r | 16.63 | **+3.42%** |
| CHRW | C.H. Robinson Worldwide, Inc. | 150.23 | **+3.31%** |
| CDE | Coeur Mining, Inc. | 11.57 | **+3.30%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| FTAI | FTAI Aviation Ltd. | 181.34 | -6.20% |
| ANT | Anthropic, PBC Class A | 144.70 | -5.65% |
| SYM | Symbotic Inc. | 30.72 | -4.39% |
| IONQ | IonQ, Inc. | 32.49 | -4.22% |
| UAL | United Airlines Holdings, Inc. | 105.31 | -4.21% |
| CRWV | CoreWeave, Inc. | 51.57 | -4.18% |
| SNAP | Snap Inc. | 5.66 | -4.07% |
| CARR | Carrier Global Corporation | 47.41 | -4.03% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (1):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| CRML | 26.04 | 13.62 | 3.73 | +2.89% |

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
| LAES | -26.34 | 16.78 | 2.00 | +3.63% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**Two themes cleared the composite 1M/3M/6M relative-strength filter: XLE (Energy) and XLV/IBB (Health Care)** — and the health-care theme supplied **17 of the 20 leaders**. The leaders by 1-month relative strength: **RLAY +30.1%** (Pharmaceuticals, Biotechnology & Life Sciences), **ALKS +26.8%**, **DMRA +25.4%**, **BRVE +23.9%**, **IRTC +22.5%** (Health Care Equipment & Services), **XENE +22.2%**. The energy names are **WBI +19.4%**, **CMBT +18.3%**, **HAFN +16.9%**.

The theme's own readings are measured on the **T+1 screen session (2026-12-30)**, and most of the leaders fell on the cron day itself (ALKS −0.99%, DMRA −1.39%, BRVE −2.20%, LYCA −7.99%) — the sector theme is a week-long construct, and it is not a call on today's tape.

## Method, source health & caveats

- **shibui** (MCP bridge pack) — **ok.** Newest ingested session **2026-12-30** (T+1). All 12 branches fetched uncapped and paged to completion: **`rows_kept == rows_passing` on every branch** (518 rows → **506 distinct candidates**), no branch carrying an inner LIMIT.
- **TradingView scanner** — **ok.** Fresh-book universe **3,724 names**, `totalCount` 3,724 = rows fetched. The TRIGGER screens ran on the 2026-12-31 settled bar: 4% breakout **18** · EP9M **136** · 10% gap **2** · volume breakout **31**.
- **market-recap** (bridge pack) — **ok.** The official 16:00 ET close batch for the 14 book names (`market_state: post`); the book's `today_close` and `today_change` columns come from it.
- **Yahoo chart API** — **ok.** VIX **17.69** / VIX3M **19.80** from one shared session bar, quote time 2026-12-31 16:15:01 ET.
- **Cboe delayed-quote CDN** — **DEGRADED (HTTP 403, Cloudflare).** The pair came from the Yahoo fallback; this is the run's **one** degraded source (`degraded_sources: 1`) and it is why the scan line reads DEGRADED 1.
- **MCP probe** — `catalog_ok total=178 finance_tools=0`: no finance MCP is registered on this runtime, and the MCP-over-HTTP bridge is the data path. The absent `mcp__*` tools are not an error.
- **Run status:** on time (`stall_min: 0`, window check `run-status: on_time`, fire 2026-12-31 18:30 ET); the screen session is the T+1 session by design.

- **Universe:** TradingView scanner — NYSE/NASDAQ/AMEX, type in {stock, dr}, `market_cap_basic > $10B` — **1,085 names**, and `totalCount` 1,085 equals the rows fetched, so the scan is not truncated.
- **Dates:** the breadth numbers are the **2026-12-31 settled close** (the 16:00 ET print, `market_state: post` from the bridge `market-recap` batch); the SCREEN metrics in `daily-sweep.md` are **shibui T+1 = 2026-12-30** and are never blended into this file.
- **Sources:** TradingView scanner (breadth, index ETFs, industry table) · bridge `market-recap get_quotes` (the official close for the book names) · shibui (the T+1 context screens) · **Yahoo chart API** for the VIX/VIX3M pair, both symbols read from the same session bar.
- **Degraded (1):** the **Cboe delayed-quote CDN returned HTTP 403** (Cloudflare) from this egress — the standing block first seen 2026-11-19 and listed `status: down` in `source-status.json` (2026-12-27) — so the volatility pair was served by the documented Yahoo fallback.
- **Not verified this run:** the Cboe print itself could not be cross-checked against the CDN, so the pair carries a fallback label in the front matter and in the volatility block.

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
