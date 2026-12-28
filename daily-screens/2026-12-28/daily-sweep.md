---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-28 18:30:00 ET"
cron_date: "2026-12-28"
screen_data_date: "2026-12-24 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-28 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-28 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 61.26}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
status: degraded
degraded_sources: 2
run_status: on_time
---

# Daily Screener Sweep — Monday 28 December 2026 (end-of-day, cron #09)

**DEGRADED 2 · US end-of-day screener sweep · Cboe 403; shibui holiday bar forced the session back to 2026-12-24**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-28's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-24**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Tier-A turned over completely.** Every one of 2026-12-24's five Tier-A names (ALM, ERAS, NUAI, SHAZ, UUUU) dropped off and all four of today's (AGLT, ONDS, SNDK, USAR) are new. Focus turned over too — 12 of 12 names are new — because the book re-anchored from the 2026-12-23 screen session to 2026-12-24.
- **The number that carries the story: 481 advancing against 597 declining** (net -116, ratio 0.81) on 1,092 large caps, while **61.26%** still closed above their 20-DMA and the divergence is **-18.7 pp (NARROW)**. The index was flat (SPY -0.22%, QQQ -0.32%) and the tape underneath it was negative.
- **USAR +13.13% to 6.89** — Reuters' 23 Dec report that China is weighing broad rare-earth export restrictions has it up roughly 30% in five sessions. It is the only Tier-A name that ran today and the most extended name in the book (ATR 11.64%, 100th percentile of the $10B+ universe).
- **AGLT -11.20% to 15.86 is the short book's own signal, not its invalidation.** Its parabolic row is anchored on the 2026-12-24 screen session (m1 +40.30% over five sessions, +22.83% on 12-24 itself) and today's close is the first reversal day the rule requires: entry is the next session's open, published stop 15.86.
- **Caveat:** the screen session had to be forced by hand — shibui's newest ingested date is 2026-12-25, a market holiday carrying only 657 symbols against 10,387 on the last real session, so this run is anchored on 2026-12-24. Three of the four Tier-A names also fail the valuation overlay. Full tables: `tier-a.csv`, `focus.csv`, `master.csv`.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 61.26% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 15.43 / VIX3M 18.25 = 0.8455) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +0.55%) |
| `index_below_20sma` | **false** (4 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-18.7 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-28** — the cron day's settled bar | `A_tv_breakout_4pct` 26 · `B_tv_ep9m` 117 · `D_tv_gap_10pct` 1 · `TV_volume_breakout` 20 | 149 |
| **T+1** (cross-check) | **2026-12-24** — shibui's newest ingested session | 12 branches | 520 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 100 |
| `t1` | context screens only | 420 |
| `fresh` | trigger screens only | 49 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 167 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 78 | both a setup and a momentum screen fired |
| `momentum` | 165 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 159 | no classified origin |

**Already moved:** the median name in this book had already moved **+0.64%** on its screen session (mean +1.15%), and **49 of 428** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `API` (-3.5% already moved), `ASTS` (-2.6% already moved), `MRVL` (-2.4% already moved), `RKLB` (-1.7% already moved), `NUAI` (-1.6% already moved), `MU` (-1.4% already moved), `AMD` (-1.3% already moved), `RIOT` (-1.0% already moved), `BB` (-0.7% already moved), `IONQ` (-0.6% already moved), `JOBY` (-0.6% already moved), `AVGO` (-0.3% already moved), `NBIS` (-0.1% already moved), `CIFR` (-0.1% already moved), `CHWY` (-0.1% already moved), `SNDK` (+0.2% already moved), `RIVN` (+0.5% already moved), `RDW` (+0.6% already moved), `NVDA` (+0.7% already moved), `SMCI` (+1.0% already moved), `RGTI` (+1.1% already moved), `AUR` (+1.2% already moved), `CLF` (+1.2% already moved), `CORZ` (+1.2% already moved), `UAMY` (+1.5% already moved), `APLD` (+1.6% already moved), `JBLU` (+1.9% already moved), `WULF` (+1.9% already moved), `CRWV` (+2.4% already moved), `QBTS` (+2.4% already moved), `ANT` (+2.7% already moved), `MARA` (+2.7% already moved), `UEC` (+2.9% already moved), `AMPX` (+3.0% already moved), `YOU` (+3.0% already moved), `UUUU` (+3.0% already moved), `BMNR` (+3.4% already moved), `SKYD` (+3.4% already moved), `MP` (+3.7% already moved), `AMC` (+3.7% already moved), `U` (+4.1% already moved), `USAR` (+4.7% already moved), `SMR` (+5.9% already moved), `CLSK` (+6.4% already moved), `MSTR` (+7.3% already moved), `ASST` (+7.3% already moved), `IREN` (+8.6% already moved), `ARQQ` (+9.2% already moved), `ONDS` (+10.0% already moved), `AGLT` (+22.8% already moved), `CMRC` (+28.0% already moved), `XIFR` (+95.6% already moved), `ALOY`, `AOMC`, `ASML`, `BOOT`, `CRML`, `DRTS`, `FIP`, `GFUZ`, `LRCX`, `NLST`, `XOM`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 21 | 21 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 65 | 65 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 27 | 27 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 15 | 15 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 97 | 97 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 3 | 3 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 3 | 3 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 193 | 193 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 69 | 69 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 52 | 52 | complete |

Total screened rows **546** across the 12 branches → **569 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 15.86 | **-11.20%** | 13.97 | 109.13 | 40.30 | EXTENDED |
| **ONDS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `fresh+t1` | 4.94 | **-4.45%** | 7.11 | 19.12 | — | EXTENDED |
| **SNDK** | 3 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim | `fresh+t1` | 87.70 | **+0.27%** | 7.55 | -14.64 | — | EXTENDED |
| **USAR** | 3 | A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 6.89 | **+13.13%** | 10.86 | -18.84 | — | EXTENDED |

### What Tier-A is saying

Four names cleared three stylists, and **every one of them is EXTENDED** — Tier-A is 0 fresh / 4 extended, so the book is again a state detector rather than an entry list. ATR% runs 8.35-11.64 against the $10B+ universe's 1.5-3% norm (percentiles 98.9-100.0); AGLT trips two extension rules (ATR 10.95% and +39.21% above its own 20-DMA), the other three trip the ATR rule alone.

- **AGLT** is the book's paradox: three stylist votes and the top parabolic-short candidate in the same row. It closed -11.20% at 15.86 after +22.83% on 12-24, and that down day IS the short book's reversal trigger — entry is the next session's open, the published stop is 15.86.
- **USAR** is the only Tier-A name that ran today: +13.13% to 6.89 on seven consecutive up sessions, on China's reported rare-earth export restrictions. The overlay still fails it (free cash flow yield -31.0%, no trailing P/E, profit margin -7.17%).
- **ONDS** is the weakest on quality — negative free cash flow (-10.6%) plus shibui's own LOW_EARNINGS_QUALITY flag — and it fell -4.45% today.
- **SNDK** is the only clean name in the tier (trailing P/E 5.27, operating P/E 4.87, EV/EBIT 4.37, FCF yield +17.0%, ROIC 1.09) and it closed flat (+0.27%) on 72.6M shares after a three-session up streak.

**A cap the reader should know about:** `_results.json` shows **25 names carrying three or more stylist votes**, and only four of them are in Tier-A. Focus is capped at 12 and the cap is applied in the tierer's own insertion order, not by stylist count, and Tier-A is derived from Focus — so AMC and SEI (4 votes each) and 19 other multi-stylist names are cut before the Tier-A filter ever runs. The published "4" is a cut of a 25-name pool, not the pool itself. `tier_a_pool: 4` and `tier_a_truncated: false` describe the cut list, not the population.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| AGLT | 10.95 | 99.9 | 39.21 | yes |
| ONDS | 8.35 | 98.9 | 14.30 | no |
| SNDK | 10.02 | 99.6 | -3.21 | no |
| USAR | 11.64 | 100.0 | 10.40 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 3 | A_stockbee_4pct, B_stockbee_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep | `t1` | 15.86 | **-11.20%** | 0.83 | 10.95 | 65.5 | 13.97 |
| **ANT** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 154.16 | **-1.84%** | 0.49 | 7.85 | 68.3 | 8.57 |
| **CMRC** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid | `t1` | 4.12 | **-0.96%** | 1.38 | 5.56 | 65.9 | 5.28 |
| **GLXY** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 10.65 | **-0.47%** | 0.73 | 10.35 | 46.6 | 8.84 |
| **IREN** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 13.97 | **+1.67%** | 0.90 | 11.56 | 45.9 | 9.46 |
| **MSTR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 63.60 | **-3.49%** | 0.77 | 8.96 | 38.9 | 6.41 |
| **NVDA** | 2 | B_stockbee_ep9m, B_tv_ep9m, jeff_sun_canslim | `fresh+t1` | 141.85 | **+0.01%** | 0.53 | 5.86 | 47.4 | 4.13 |
| **ONDS** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `fresh+t1` | 4.94 | **-4.45%** | 1.32 | 8.35 | 55.3 | 7.11 |
| **QMCO** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 20.24 | **-2.97%** | 0.38 | 8.36 | 63.8 | 9.06 |
| **SNDK** | 3 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim | `fresh+t1` | 87.70 | **+0.27%** | 0.77 | 10.02 | 42.8 | 7.55 |
| **USAR** | 3 | A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 6.89 | **+13.13%** | 2.91 | 11.64 | 53.1 | 10.86 |
| **XIFR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid | `t1` | 10.74 | **-0.37%** | 1.54 | 5.39 | 82.3 | 4.07 |

The Focus list turned over completely against 2026-12-24 — **12 of 12 names are new** — because the book re-anchored from the 2026-12-23 screen session to 2026-12-24. Four of today's twelve carry three stylist votes (AGLT, ONDS, SNDK, USAR); the other eight carry two.

- **XIFR** (XPLR Infrastructure) trips three extension rules at once — RSI 82.3, +70.25% above its own 20-DMA, and a +96.91% five-session move. It is an **LP, not common stock**: treat its quote as a partnership-market print, not an equity signal.
- **NVDA** is the only mega-cap in the book (EP9M plus CANSLIM) and it closed flat (+0.01%) on 139.8M shares; **MSTR** fell -3.49% and **IREN** rose +1.67% on the fresh bar.
- Names that are NOT in Focus but still carry votes: **AMC** (4 votes, -3.32% today) and **SEI** (4 votes) sit outside Tier-A purely because of the cap described above; AMC also carries the theme branch.

`focus.csv` and `master.csv` hold the full 12 and 569 rows with every metric published per name.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 57 | no red flag, and earnings data present |
| `fail` | 280 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 51 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-28

| Metric | Value |
|---|---|
| Universe | 1092 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **61.26%** / 48.44% / 47.07% |
| Advance / decline / unchanged | **481 / 597 / 13** (ratio 0.81) |
| Median name | -0.10% |
| VIX / VIX3M | **15.43 / 18.25** (VIX +4.12% from 14.82) |
| SPY / QQQ / RSP / IWM / QQQE | 738.58 (-0.22%) / 678.67 (-0.32%) / 217.72 (-0.06%) / 267.21 (-0.32%) / 115.64 (-0.20%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ASML | ASML Holding N.V. - New York Registry Shares | 1402.11 | **+4.28%** |
| DLTR | Dollar Tree, Inc. | 153.58 | **+4.26%** |
| BSP | Bending Spoons S.p.A. | 43.02 | **+4.15%** |
| LRCX | Lam Research Corporation | 185.93 | **+3.84%** |
| GFS | GlobalFoundries Inc. | 39.03 | **+3.64%** |
| DG | Dollar General Corporation | 144.42 | **+3.52%** |
| TER | Teradyne, Inc. | 228.06 | **+3.50%** |
| TXRH | Texas Roadhouse, Inc. | 184.15 | **+3.46%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| MAAS | Maase Inc. | 20.33 | -16.34% |
| QNT | Quantinuum Inc. | 59.36 | -7.28% |
| MRNA | Moderna, Inc. | 234.82 | -6.39% |
| CBRS | Cerebras Systems Inc. | 124.55 | -5.15% |
| ASTS | AST SpaceMobile, Inc. | 26.50 | -4.78% |
| IONQ | IonQ, Inc. | 29.57 | -4.67% |
| EXE | Expand Energy Corporation | 82.36 | -4.39% |
| RKLB | Rocket Lab Corporation | 54.20 | -3.96% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (3):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AGLT | 40.30 | 13.97 | 15.86 | -11.20% |
| ASST | 32.35 | 8.73 | 11.99 | -1.28% |
| MP | 25.18 | 7.66 | 42.09 | +1.28% |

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
| VKTX | -27.79 | 6.69 | 28.36 | -1.43% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The theme branch resolved 171 candidates into three sector-ETF themes — **IBB** (Health Care), **XLC** (Communication Services) and **XLE** (Energy) — and published 52 names, led by **AMC** (4 stylist votes) and **APP** (3). The theme book is a discovery screen, not a tier: most of its members are small or mid-cap names whose own three-month relative strength, not the day's screens, put them in the pool.

## Method, source health & caveats

| Source | Used for | Status |
|---|---|---|
| TradingView scanner (post-close) | the FRESH book (4% breakout, EP9M, 10% gap, volume breakout) on 2026-12-28's settled bar, and the whole settled breadth read | ok — 3,734 universe names with `totalCount` = rows fetched, no truncation; breadth universe 1,092 names, same assertion |
| shibui over the MCP bridge | the 12 T+1 CONTEXT branches, the CANSLIM growth half, the enrichment pass, the valuation overlay | ok — screen session 2026-12-24 (the anchor is explained in the method block below) |
| shibui session-date resolution | the T+1 screen-session anchor | **failed: returned 2026-12-25, a market holiday carrying a partial 657-symbol bar** — forced back to 2026-12-24 (10,387 symbols) |
| bridge `market-recap` / `get_quotes` | today's official 16:00 ET close for the 15 book names (source of record) | ok — batch pull, `market_state: post`, no per-symbol fallback needed |
| Cboe delayed-quote CDN | the VIX/VIX3M pair (source of record) | **failed: HTTP 403 (Cloudflare) from this egress** — first seen 2026-11-19, reproduced 2026-12-23, 2026-12-24 and today |
| Yahoo chart API (`^VIX` / `^VIX3M`) | VIX/VIX3M fallback | ok — both symbols read from the same 2026-12-28 session bar, quote time 2026-12-28 16:15:01 ET |
| MCP availability probe | catalog check | ok — `catalog_ok total=178 finance_tools=0` (no finance MCP is registered on this runtime; the bridge is the source of record) |

**degraded_sources: 2** — the Cboe delayed-quote CDN (the volatility pair came from the Yahoo fallback, so `uncertainty` was still computed from a real pair) and shibui's session-date resolution (the anchor was forced to 2026-12-24 by hand; the book itself is complete and every branch is verified).

**The screen sweep (`daily-sweep.md`)**

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-28's own settled bar** and are primary; the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's **2026-12-24** session and are labelled T+1. Every row carries `data_as_of` + `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended. 149 fresh names, 520 T+1 names, 569 distinct candidates (100 `fresh+t1`, 420 `t1`, 49 `fresh`).
- **The session anchor had to be corrected by hand.** shibui's `MAX(date)` for `stock_quotes` on or before the cron day returns **2026-12-25** — a Friday the NYSE was shut for Christmas — and that date carries only **657 symbols** against 10,387 on 2026-12-24. Fetched on that anchor, seven of the twelve branches returned **zero rows** (the ones that read a single session bar) while only the long-window branches survived, which looks exactly like a quiet tape. The run was re-fetched with the screen session forced to **2026-12-24**, and every branch then returned a plausible population (21 / 65 / 97 / 0 / 3 / 3 / 1 / 193 / 52 / 27 / 15 / 69). A zero-row branch is a failure signature, not a result — one branch is genuinely zero today (`D_qullamaggie_ep`, the $50M+ 10% gap tier, while its $5M-$50M sibling published 3 names).
- **Coverage.** 12 branches, 546 screened rows, and **rows_kept == rows_passing on every branch** with no per-branch LIMIT, so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200) that its own SQL could have produced.
- **Fresh-book gates** (published, not copied): `A_tv_breakout_4pct` = change >= 4%, close >= $3, session volume > the prior-nine-session mean, avg volume >= 100k; `B_tv_ep9m` = session volume >= 8.9M shares, close >= $3, avg volume >= 100k; `D_tv_gap_10pct` = open/prev_close >= +10%, prior-nine-session mean dollar volume >= $50M, close >= $3; `TV_volume_breakout` = change >= 3%, relative volume >= 1.5.
- **Tiering.** `n_stylists` counts distinct stylists, not screen hits: Focus >= 2 (cap 12), Tier-A >= 3 (cap 8). Tier-A is **0 fresh / 4 extended**; the extension label is published on every row and never removes a name. 295 of 569 candidates carry an extension label.
- **Parabolic books.** The 5-session move is shibui's `m1` column and stays T+1 — it is deliberately NOT re-expressed on TradingView's `Perf.W`, which tracks a six-session move (r=0.997) and would silently shift the +25% / -50% gates. Entry is the next session's open; `stop_level` and `signal_date` are published per row and **the rows carry mixed vintages** — AGLT's five-session move is measured on the 2026-12-24 session, so its trigger was published a session later than the fresh rows (ASST, MP).
- **Overlay.** `shibui.fundamentals_derived_daily`, one call per 200 symbols, 388 symbols covered: 57 `pass`, 280 `fail`, 51 `unknown`. A missing trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` — a disclosure, never a red flag.
- **Market data.** TradingView scanner for the fresh book and the settled breadth; the shibui bridge for the context branches, the CANSLIM growth half, the enrichment and the overlay; the bridge's **market-recap** pack for today's official close on all 15 book names; the Yahoo chart API for the volatility pair after the Cboe 403. The per-source status table is above.
- **Catalysts, and only where they were sourced.** USAR (Reuters, 23 Dec, via Yahoo Finance, 28 Dec): China weighing broad rare-earth export restrictions. MRNA -6.39% (GuruFocus, 28 Dec): propionic acidemia data. ASML +4.28%, the day's best large cap (Investing.com, 28 Dec): relief bounce after the president allowed the MATCH Act semiconductor export-control package to proceed without his signature. DLTR +4.26%, DG +3.52%, TGT +2.24% (Stoxlet, 28 Dec): consumer staples outperformed. **Not sourced for any other name** — the tier notes describe what the screens measured, and a catalyst claim needs its own source.

**The breadth read (`breadth.md`, this session's settled close)**

- **Universe:** NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B — **1,092 names**, `totalCount 1092` = rows fetched, no truncation.
- **Data:** TradingView scanner post-close; `close` = the official 16:00 ET print. This read is the cron day's settled close — it is **not** T+1. The screen metrics above are shibui T+1 = 2026-12-24 and are not blended in.
- **Volatility:** one VIX/VIX3M pair, both symbols read from the **same** session bar. The Cboe double-pull did not run (403), so the Yahoo fallback served the pair from a single bar rather than two independent pulls — the pair is internally consistent but carries no second-pull confirmation. Ratio 0.8455 -> `uncertainty: false` (the flag fires above 1.0).
- **Regime:** `atr_extensions` carries all five index ETFs and is non-empty, so `late_cycle` was genuinely computed — no index is more than 6% above its 50-DMA (extreme RSP +0.55%). `size_cut_pct: 0` (breadth 61.26% is not under the 40% trigger). Payload: `daily-screens/2026-12-28/_regime.json`, flat schema v2, all eight keys present.
- **Not in the breadth read:** the 1-year breadth percentile, the ADL level and the 5-session divergence history belong to cron #10's intraday contract (`breadth-snapshot.md` in this same directory) and are not duplicated here.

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
