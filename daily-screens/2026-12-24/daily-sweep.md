---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-24 18:30:02 ET"
cron_date: "2026-12-24"
screen_data_date: "2026-12-23 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-24 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-24 (official 16:00 ET close, Nasdaq public quote API /info - the bridge market-recap pack hit its daily limit)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 60.37}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Thursday 24 December 2026 (end-of-day, cron #09)

**DEGRADED 2 · US end-of-day screener sweep · Cboe 403 and bridge quota, Nasdaq/Yahoo fallbacks served**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-24's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-23**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Tier-A is 5 names and not one of them is fresh.** ALM, ERAS, NUAI, SHAZ and UUUU all carry the EXTENDED label (ATR% 5.9-11.9; three of them more than 15% above their own 20-DMA); the book is a state detector, not an entry list.
- **The tape was broad AND the tape was narrow at the same time.** 896 advancing against 178 declining (ratio 5.03, net +718) on 1,090 large caps, yet only 60.37% closed above their 20-DMA and the divergence is -19.6 pp, band NARROW.
- **The FRESH book is 72 names on 2026-12-24's own settled bar**; the T+1 cross-check is 704 names on 2026-12-23. 69 names sit in both books, 3 are trigger-only (BEP, GNRC, HSAI), 635 are context-only.
- **The short book's setup is already in the tape, and today's close broke most of it.** 7 parabolic names on a 25-41% five-session move; six of them closed HIGHER today than their 2026-12-23 screen-session close (AGLT +22.83%, ONDS +10.00%, ASST +7.33%, USAR +4.73%, UUUU +3.05%, CLF +1.19%) and only WOLF closed lower (-0.99%). A parabolic name that re-accelerates is the short book's invalidation, not its trigger.
- **Caveat:** all five Tier-A names fail the valuation overlay, and 383 of 569 overlay names carry a red flag - the growth screens say nothing about what the price already assumes.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 60.37% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 14.82 / VIX3M 18.71 = 0.7921) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +0.64%) |
| `index_below_20sma` | **false** (4 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-19.6 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-24** — the cron day's settled bar | `A_tv_breakout_4pct` 8 · `B_tv_ep9m` 64 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 9 | 72 |
| **T+1** (cross-check) | **2026-12-23** — shibui's newest ingested session | 12 branches | 704 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 69 |
| `t1` | context screens only | 635 |
| `fresh` | trigger screens only | 3 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 232 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 88 | both a setup and a momentum screen fired |
| `momentum` | 201 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 186 | no classified origin |

**Already moved:** the median name in this book had already moved **+0.96%** on its screen session (mean +1.17%), and **118 of 706** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `AGLT` (-8.1% already moved), `BRVE` (-7.0% already moved), `RGTI` (-6.4% already moved), `FLO` (-6.4% already moved), `ASTS` (-5.2% already moved), `IONQ` (-4.6% already moved), `QBTS` (-4.4% already moved), `AMPX` (-4.2% already moved), `AUR` (-3.6% already moved), `ZETA` (-3.3% already moved), `TTD` (-2.7% already moved), `SKYD` (-1.9% already moved), `MP` (-1.8% already moved), `RDW` (-1.6% already moved), `SNAP` (-1.0% already moved), `RIVN` (-0.5% already moved), `MU` (-0.4% already moved), `ONDS` (-0.2% already moved), `MSTR` (-0.2% already moved), `XIFR` (+0.2% already moved), `ONC` (+0.2% already moved), `FEIM` (+0.3% already moved), `BB` (+0.5% already moved), `WOLF` (+0.7% already moved), `LUMN` (+0.8% already moved), `PLTR` (+1.0% already moved), `MCHP` (+1.1% already moved), `SNDK` (+1.1% already moved), `JOBY` (+1.4% already moved), `AG` (+1.6% already moved), `XRPN` (+1.7% already moved), `RBLX` (+1.8% already moved), `HIMS` (+1.8% already moved), `MRVL` (+1.9% already moved), `QXO` (+1.9% already moved), `INTC` (+2.0% already moved), `RKLB` (+2.0% already moved), `NBIS` (+2.5% already moved), `SOFI` (+2.5% already moved), `IREN` (+2.5% already moved), `AMD` (+2.5% already moved), `HPE` (+2.9% already moved), `AMC` (+3.0% already moved), `RIOT` (+3.3% already moved), `JBLU` (+3.5% already moved), `CIFR` (+3.8% already moved), `UEC` (+3.8% already moved), `CLSK` (+4.0% already moved), `BMNR` (+4.1% already moved), `CORZ` (+4.1% already moved), `USAR` (+4.3% already moved), `NVDA` (+4.4% already moved), `CLF` (+4.4% already moved), `LBTYB` (+4.5% already moved), `GENB` (+4.6% already moved), `SMR` (+4.8% already moved), `ASST` (+4.8% already moved), `MARA` (+4.8% already moved), `BE` (+5.1% already moved), `MAAS` (+5.3% already moved), `SMCI` (+5.5% already moved), `WULF` (+5.7% already moved), `UAA` (+5.9% already moved), `BTDR` (+6.2% already moved), `BW` (+6.4% already moved), `CRWV` (+6.6% already moved), `SHAZ` (+6.7% already moved), `UUUU` (+7.5% already moved), `APLD` (+8.4% already moved), `ALM` (+10.3% already moved), `ANT` (+10.9% already moved), `NUAI` (+11.9% already moved), `BRUN` (+12.2% already moved). These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 59 | 59 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 121 | 121 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 19 | 19 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 59 | 59 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 89 | 89 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 1 | 1 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 3 | 3 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 7 | 7 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 235 | 235 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 181 | 181 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 75 | 75 | complete |

Total screened rows **850** across the 12 branches → **707 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (5 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **ALM** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 9.35 | **+1.52%** | 6.90 | 13.01 | — | EXTENDED |
| **ERAS** | 4 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme, U_stockbee_dep | `t1` | 19.61 | **-0.15%** | 6.14 | 4.97 | — | EXTENDED |
| **NUAI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish | `t1` | 5.63 | **-1.57%** | 13.35 | 6.32 | 18.20 | EXTENDED |
| **SHAZ** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, V_peoplewish_shoryuken | `t1` | 31.73 | **+2.06%** | 12.23 | — | — | EXTENDED |
| **UUUU** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 6.75 | **+3.05%** | 7.51 | 3.15 | 27.43 | EXTENDED |

### What Tier-A is saying

All five Tier-A names are EXTENDED, and the extension is the story: **Tier-A is 0 fresh / 5 extended**. Three of them (ALM +19.2%, SHAZ +21.8%, UUUU +15.8%) sit more than 15% above their own 20-DMA, and every one of the five has ATR% above 5% - ALM 7.47, ERAS 5.87, NUAI 11.86, SHAZ 10.83, UUUU 7.92 - against a $10B+ percentile of 94.8 to 100.0. Read the book as a statement about what has already happened, not about what is about to.

- **UUUU** - the only Tier-A name in both books (it is in the FRESH EP9M screen as well as five T+1 branches) and the only Tier-A name with a parabolic 5-session move (+27.4%) already on the tape. It is also in the short book, so the same name is both a momentum candidate and a reversal candidate: that is the collision to watch, not a signal.
- **ERAS** - the broadest agreement in the book (4 distinct stylists, 5 origins), but the only Tier-A name with no confirmed earnings data (`earnings_data_missing: true`, disclosed, not a red flag) and a negative FCF yield.
- **ALM** - 4 up-day streak, trailing P/E 23.6 but operating P/E 239.7 and a `LARGE_NON_OPERATING` earnings-quality flag: the headline multiple hides the operating one.
- **NUAI** - the highest ATR% in Tier-A (11.86, a 100.0 percentile in the $10B+ set) and a 5-session move of +18.2%; price/sales 685 and profit margin -72.8% say what the screen does not.
- **SHAZ** - 21.8% above its 20-DMA with a -63.3% FCF yield: the most stretched name in the list on both counts.

Every row in `tier-a.csv`, `focus.csv` and `master.csv` carries the extension label, the quality verdict and `data_as_of` + `source`, so no claim in this section needs to be re-derived.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 5 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| ALM | 7.47 | 98.3 | 19.22 | yes |
| ERAS | 5.87 | 94.8 | 6.25 | no |
| NUAI | 11.86 | 100.0 | 10.88 | no |
| SHAZ | 10.83 | 100.0 | 21.79 | yes |
| UUUU | 7.92 | 98.7 | 15.77 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ABVX** | 2 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep | `t1` | 79.41 | **-2.98%** | 0.26 | 5.59 | 50.3 | 5.05 |
| **ALM** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish | `t1` | 9.35 | **+1.52%** | 0.55 | 7.47 | 64.5 | 6.90 |
| **ALOY** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 4.62 | **-1.28%** | 1.09 | 10.82 | 53.9 | 9.77 |
| **BHF** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 28.43 | **+1.21%** | 0.51 | 7.45 | 34.0 | 6.57 |
| **BRUN** | 2 | A_stockbee_4pct, U_stockbee_dep, V_peoplewish_shoryuken | `t1` | 4.96 | **+5.53%** | 0.40 | 14.69 | 53.4 | 14.63 |
| **CRWV** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, U_stockbee_dep | `fresh+t1` | 57.05 | **+2.35%** | 0.49 | 8.73 | 58.3 | 8.58 |
| **ERAS** | 4 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme, U_stockbee_dep | `t1` | 19.61 | **-0.15%** | 0.22 | 5.87 | 61.8 | 6.14 |
| **HYMC** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 17.11 | **-0.75%** | 0.39 | 7.35 | 51.1 | 6.88 |
| **MDXG** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid, U_stockbee_dep | `t1` | 3.37 | **-3.71%** | 0.81 | 6.60 | 57.3 | 5.62 |
| **NUAI** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish | `t1` | 5.63 | **-1.57%** | 0.55 | 11.86 | 60.4 | 13.35 |
| **SHAZ** | 3 | A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, V_peoplewish_shoryuken | `t1` | 31.73 | **+2.06%** | 0.28 | 10.83 | 60.5 | 12.23 |
| **UUUU** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 6.75 | **+3.05%** | 0.90 | 7.92 | 60.0 | 7.51 |

The Focus list is 12 names - Tier-A's five plus seven two-stylist names. The seven additions are where the book's character is: **BRUN** (+5.53% today, +26.1% above its 20-DMA, ATR% 14.69, debt/equity 3.48) is the most extended name in the list and is carrying the most balance-sheet risk; **MDXG** (-3.71% today) is the only Focus name whose quality gate is `unknown` rather than `fail`, with positive FCF and zero debt - a disclosure, not a clearance; **CRWV** and **ALOY** also sit in the small-cap EP tier (`D_qullamaggie_ep_smallmid`).

Two of the twelve are in both books: **CRWV** (via the FRESH EP9M screen) and **UUUU** (via the FRESH EP9M screen plus the parabolic branch). The other ten are T+1-only, so their screen metrics describe 2026-12-23 and their `data_as_of` says so. RVOL is low across the whole list - the highest Focus name is ALOY at 1.09x, and nine of the twelve sit at or below 0.55x - so this is a low-participation book on a strong session, not a chase. The clearest tell that the money has already left is **BHF's 14-day velocity at -37.4**, the only negative reading among the Focus names that publish one (USAR -27.3 and VKTX -18.4 in the parabolic books are the other two).

The parabolic books overlap the Focus list at **UUUU** alone - CRWV was in yesterday's short book and is not in today's. Read UUUU once, in the short book, with the entry and the stop published per row.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 83 | no red flag, and earnings data present |
| `fail` | 383 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 103 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-24

| Metric | Value |
|---|---|
| Universe | 1090 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **60.37%** / 49.08% / 46.51% |
| Advance / decline / unchanged | **896 / 178 / 16** (ratio 5.03) |
| Median name | +0.69% |
| VIX / VIX3M | **14.82 / 18.71** (VIX -5.48% from 15.68) |
| SPY / QQQ / RSP / IWM / QQQE | 740.23 (+0.79%) / 680.84 (+0.53%) / 217.85 (+0.83%) / 268.07 (+0.49%) / 115.87 (+0.57%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| MSTR | Strategy Inc | 65.90 | **+7.31%** |
| GNRC | Generac Holdings Inc. | 239.55 | **+6.41%** |
| TPR | Tapestry, Inc. | 129.87 | **+5.79%** |
| U | Unity Software Inc. | 53.49 | **+4.11%** |
| LVS | Las Vegas Sands Corp. | 36.61 | **+3.98%** |
| AXON | Axon Enterprise, Inc. | 440.53 | **+3.92%** |
| GME | GameStop Corporation | 22.22 | **+3.83%** |
| COIN | Coinbase Global, Inc. | 101.72 | **+3.55%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SMTC | Semtech Corporation | 112.11 | -3.75% |
| TSEM | Tower Semiconductor Ltd. | 133.07 | -3.71% |
| BEP | Brookfield Renewable Partners Inc. | 34.61 | -3.59% |
| CRDO | Credo Technology Group Holding Ltd | 94.15 | -2.93% |
| TER | Teradyne, Inc. | 220.35 | -2.67% |
| CIEN | Ciena Corporation | 267.35 | -2.56% |
| BURL | Burlington Stores, Inc. | 215.74 | -2.56% |
| ASTS | AST SpaceMobile, Inc. | 27.83 | -2.56% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (7):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AGLT | 41.44 | 14.27 | 17.86 | +22.83% |
| ASST | 38.90 | 9.27 | 12.15 | +7.33% |
| CLF | 25.84 | 5.39 | 13.65 | +1.19% |
| ONDS | 26.01 | 7.29 | 5.17 | +10.00% |
| USAR | 30.49 | 10.57 | 6.09 | +4.73% |
| UUUU | 27.43 | 7.51 | 6.75 | +3.05% |
| WOLF | 25.51 | 8.38 | 26.89 | -0.99% |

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
| VKTX | -28.15 | 6.96 | 28.77 | +2.28% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The Hernandez theme branch published **75 names**, and the three leading sector ETFs on the tape were **IBB, XLC and XLV** - the theme pool of 263 names resolved to Health Care (IBB, XLV) and Communication Services (XLC). The strongest names in the theme book on a 3-month basis are XERS (+131.3%), LFTO (+111.3%), VRDN (+96.1%), ARDT (+72.6%), DMRA (+68.2%) and LYCA (+64.0%), with APP (+61.8%) and RBLX (+61.1%) in Communication Services. Note these are theme-book members on their own 3-month relative strength, and most are small or mid-cap: the theme branch is a discovery screen, and its members are not automatically Focus or Tier-A names.

## Method, source health & caveats

| Source | Used for | Status |
|---|---|---|
| TradingView scanner (post-close) | the FRESH book - 4% breakout, EP9M, 10% gap, volume breakout - on 2026-12-24's settled bar | ok - 3,733 universe names, `totalCount` = rows fetched, no truncation |
| shibui over the MCP bridge | the 12 T+1 CONTEXT branches, the CANSLIM growth half, the enrichment pass, the valuation overlay | ok - screen session 2026-12-23 (T+1 by design, published on every row) |
| Nasdaq public quote API `/info` | today's official 16:00 ET close for the 19 book names | ok - **fallback**, 19/19 names, `marketStatus: Closed` |
| Bridge `market-recap` / `get_quotes` | today's official close for the book names (source of record) | **failed: daily limit reached** - 200 tool calls/day on the BYO key tier, fleet-shared and exhausted at this fire |
| Cboe delayed-quote CDN | the VIX/VIX3M pair (source of record) | **failed: HTTP 403 (Cloudflare) from this egress** - first seen 2026-11-19, reproduced 2026-11-25, 2026-12-23 and today |
| Yahoo chart API (`^VIX` / `^VIX3M`) | VIX/VIX3M fallback | ok - both symbols from the same session bar, quote time 2026-12-24 13:15:00 ET, corroborated against CBOE's own history CSV (VIX3M 12/24 settle 18.71, VIX 12/23 close 15.68) |
| MCP availability probe | catalog check | ok - `catalog_ok total=178 finance_tools=0` (no finance MCP is registered on this runtime; the bridge is the source of record) |

**degraded_sources: 2** - the Cboe delayed-quote CDN (the volatility pair came from the Yahoo fallback, so `uncertainty` was computed from a real pair) and the bridge's `market-recap` pack (the book quotes came from the Nasdaq public quote API, whose 19/19 prints were cross-checked against the TradingView settled close and agreed on every name to within 0.31%, the residual being penny rounding).

**The bridge's metered allowance for the day was spent before this fire.** The `market-recap` pack is on a fleet-shared 200-tool-calls/day BYO tier and it was exhausted when the run reached the quotes stage, so the pipeline's own fetch of the book quotes could not complete. The run was completed by re-sourcing that one stage from the ladder rung below it - every other stage was fetched normally and the coverage assertion is unaffected.

**One completeness fix was applied to the enrichment.** The pipeline's merged enrichment pass returned 701 of the 781 book symbols; 80 names - the CANSLIM branch (75) and five volume-breakout names - came back with no screen-session close, leaving their `already_moved_pct`, `adr_pct_20d` and `close_2026-12-23` cells empty. A supplementary shibui call for those 80 symbols returned 79 of them, and the book was re-rendered: the blank count in the screen-session close column fell from 80 to 1, and the median "already moved" figure settled at +0.96% with 118 of 706 names already up more than 4%. The shibui pack itself was unaffected by the gateway quota - only `market-recap` was exhausted.

**The breadth read (`breadth.md`, this session's settled close)**

- **Universe:** NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B - **1,090 names**, `totalCount 1090` = rows fetched, no truncation.
- **Data:** TradingView scanner post-close; `close` = the official 16:00 ET print. This read is the cron day's settled close - it is **not** T+1. The screen metrics in `daily-sweep.md` are shibui T+1 = 2026-12-23 and are not blended in.
- **Volatility:** one VIX/VIX3M pair, both symbols read from the **same** session bar. The Cboe double-pull did not run (403), so the Yahoo fallback served the pair from a single bar rather than two independent pulls - the pair is internally consistent but carries no second-pull confirmation. Ratio 0.7921 -> `uncertainty: false` (the flag fires above 1.0).
- **Regime:** `atr_extensions` carries all five index ETFs and is non-empty, so `late_cycle` was genuinely computed - no index is more than 6% above its 50-DMA (extreme RSP +0.64%). `size_cut_pct: 0` (breadth 60.37% is not under the 40% trigger). Payload: `daily-screens/2026-12-24/_regime.json`, flat schema v2, all eight keys present.
- **Not in the breadth read:** the 1-year breadth percentile, the ADL level and the 5-session divergence history belong to cron #10's intraday contract (`breadth-snapshot.md` in this same directory) and are not duplicated here.

**The screen sweep (`daily-sweep.md`)**

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-24's own settled bar** and are primary; the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's **2026-12-23** session and are labelled T+1. Every row carries `data_as_of` + `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **Coverage.** 12 branches, 850 screened rows, and **rows_kept == rows_passing on every branch** with no per-branch LIMIT, so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200) that its own SQL could have produced.
- **Fresh-book gates** (published, not copied): `A_tv_breakout_4pct` = change >= 4%, close >= $3, session volume > the prior-nine-session mean, avg volume >= 100k; `B_tv_ep9m` = session volume >= 8.9M shares, close >= $3, avg volume >= 100k; `D_tv_gap_10pct` = open/prev_close >= +10%, prior-nine-session mean dollar volume >= $50M, close >= $3; `TV_volume_breakout` = change >= 3%, relative volume >= 1.5.
- **Tiering.** `n_stylists` counts distinct stylists, not screen hits: Focus >= 2 (cap 12), Tier-A >= 3 (cap 8). Tier-A is **0 fresh / 5 extended**; the extension label is published on every row and never removes a name.
- **Parabolic books.** The 5-session move is shibui's `m1` column and stays T+1 - it is deliberately NOT re-expressed on TradingView's `Perf.W`, which tracks a six-session move (r=0.997) and would silently shift the +25% / -50% gates. Entry is the next session's open; `stop_level` and `signal_date` are published per row and the rows carry mixed vintages.
- **Overlay.** `shibui.fundamentals_derived_daily`, one call per 200 symbols. A missing trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` - a disclosure, never a red flag.
- **Market data.** TradingView scanner and the shibui bridge for the books; the **Nasdaq public quote API** for today's official close after the bridge's `market-recap` pack hit its daily limit; the Yahoo chart API for the volatility pair after the Cboe 403. The per-source status table is in the source-health block above.
- **Not verified here:** no news or catalyst was sourced for any name in this document - the tier notes describe what the screens measured, not why a name moved. A catalyst claim needs its own source.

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
