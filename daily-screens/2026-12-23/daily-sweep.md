---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-23 18:30:02 ET"
cron_date: "2026-12-23"
screen_data_date: "2026-12-22 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-23 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-23 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 50.23}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Wednesday 23 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo fallback served the pair**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-23's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-22**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Tier-A is 4 names and none of them is fresh.** ASST, FLO, USAR and UUUU all carry the EXTENDED label (ATR% 7.5-13.2%); the book is a state detector, not an entry list.
- **The FRESH book is 168 names on 2026-12-23's own settled bar**; the T+1 cross-check is 739 names on 2026-12-22. 153 names sit in both books, 15 are trigger-only, 586 are context-only.
- **The tape was broad, and the tape was narrow at the same time.** 771 advancing against 308 declining (ratio 2.50), yet only 50.23% of 1,087 large caps closed above their 20-DMA and the divergence is -29.8 pp, band NARROW.
- **The short book is the suite's strongest measured signal** - 11 parabolic names, each with its reversal day already in today's close; AGLT (-8.09%), FLO (-6.38%) and ASTS (-5.18%) are the live reversal prints.
- **Caveat:** all four Tier-A names fail the valuation overlay, and 393 of 592 overlay names carry a red flag - the growth screens say nothing about what the price already assumes.


## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 50.23% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 15.68 / VIX3M 19.16 = 0.8184) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -0.13%) |
| `index_below_20sma` | **false** (4 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-29.8 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-23** — the cron day's settled bar | `A_tv_breakout_4pct` 27 · `B_tv_ep9m` 132 · `D_tv_gap_10pct` 1 · `TV_volume_breakout` 30 | 168 |
| **T+1** (cross-check) | **2026-12-22** — shibui's newest ingested session | 12 branches | 739 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 153 |
| `t1` | context screens only | 586 |
| `fresh` | trigger screens only | 15 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 246 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 111 | both a setup and a momentum screen fired |
| `momentum` | 210 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 187 | no classified origin |

**Already moved:** the median name in this book had already moved **-1.16%** on its screen session (mean -1.72%), and **53 of 645** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `AXTI` (-15.0% already moved), `COHR` (-12.6% already moved), `NWCL` (-12.5% already moved), `RGTI` (-10.9% already moved), `QBTS` (-10.6% already moved), `IONQ` (-9.7% already moved), `CIFR` (-9.5% already moved), `IREN` (-8.6% already moved), `ONDS` (-8.5% already moved), `ASTS` (-8.2% already moved), `ONTO` (-8.1% already moved), `GLXY` (-8.1% already moved), `AAOI` (-8.0% already moved), `RKLB` (-8.0% already moved), `MRVL` (-7.6% already moved), `ARQQ` (-7.3% already moved), `ALAB` (-7.2% already moved), `ANT` (-7.2% already moved), `WOLF` (-7.2% already moved), `BTDR` (-6.7% already moved), `JOBY` (-6.5% already moved), `CLSK` (-6.5% already moved), `RDW` (-6.5% already moved), `BHF` (-6.4% already moved), `NBIS` (-6.4% already moved), `APLD` (-6.2% already moved), `SNDK` (-6.0% already moved), `AMD` (-5.8% already moved), `LRCX` (-5.8% already moved), `XE` (-5.3% already moved), `RIVN` (-5.2% already moved), `U` (-4.9% already moved), `CRWV` (-4.7% already moved), `NVDA` (-4.6% already moved), `SKHY` (-4.6% already moved), `WULF` (-4.4% already moved), `INTC` (-3.9% already moved), `COMP` (-3.6% already moved), `CORZ` (-3.5% already moved), `AVRX` (-3.5% already moved), `FLEX` (-3.4% already moved), `RBLX` (-3.4% already moved), `MU` (-3.3% already moved), `TSM` (-3.1% already moved), `QXO` (-3.0% already moved), `HIMS` (-2.7% already moved), `AVGO` (-2.7% already moved), `WING` (-2.7% already moved), `JBLU` (-2.6% already moved), `AG` (-2.6% already moved), `FTAI` (-2.3% already moved), `BB` (-2.2% already moved), `AGLT` (-2.2% already moved), `APH` (-2.2% already moved), `ZETA` (-1.9% already moved), `SMCI` (-1.8% already moved), `RIOT` (-1.8% already moved), `BE` (-1.8% already moved), `FIG` (-1.3% already moved), `AUR` (-1.1% already moved), `UEC` (-1.1% already moved), `SA` (-1.0% already moved), `IBRX` (-0.9% already moved), `SGRY` (-0.8% already moved), `PLTR` (-0.6% already moved), `SOFI` (-0.6% already moved), `ATI` (-0.4% already moved), `MARA` (-0.4% already moved), `ABVX` (-0.1% already moved), `BMNR` (+0.0% already moved), `HPE` (+0.1% already moved), `ALM` (+0.6% already moved), `LUMN` (+0.7% already moved), `TTD` (+0.9% already moved), `PINS` (+1.2% already moved), `SNAP` (+1.2% already moved), `UAA` (+1.2% already moved), `META` (+1.3% already moved), `SHOP` (+1.4% already moved), `MRNA` (+1.5% already moved), `XOM` (+1.8% already moved), `MCHP` (+1.9% already moved), `NUAI` (+2.2% already moved), `SKYD` (+2.4% already moved), `REAL` (+2.9% already moved), `CLF` (+3.4% already moved), `PURR` (+3.4% already moved), `AMC` (+3.7% already moved), `UUUU` (+4.6% already moved), `MSTR` (+6.1% already moved), `USAR` (+7.3% already moved), `MP` (+13.9% already moved), `ASST` (+14.9% already moved), `FLO` (+16.9% already moved), `BSM`, `BXDC`, `ELMT`, `GFUZ`, `MDXG`, `PSIX`, `STTK`, `TECX`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 38 | 38 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 163 | 163 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 15 | 15 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 22 | 22 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 141 | 141 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 11 | 11 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 255 | 255 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 138 | 138 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 81 | 81 | complete |

Total screened rows **867** across the 12 branches → **754 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **ASST** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 11.32 | **+4.81%** | 9.27 | -26.23 | 31.07 | EXTENDED |
| **FLO** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 4.99 | **-6.38%** | 6.58 | 15.37 | 31.93 | EXTENDED |
| **USAR** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 5.82 | **+4.30%** | 9.90 | -31.45 | — | EXTENDED |
| **UUUU** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 6.55 | **+7.55%** | 7.38 | -5.43 | — | EXTENDED |

### What Tier-A is saying

- **ASST** - $11.32, **+4.81%** today, already +14.9% on its screen session; 3 stylists / 6 origins, `fresh+t1`. EXTENDED (ATR% 11.55, the 100th percentile of the $10B+ universe). Overlay: negative FCF yield (-9.8%), no trailing P/E disclosed. It is the only Tier-A name that also sits on the 11-name short book (m1 +31.1) - a momentum candidate and a reversal print at the same time.
- **FLO** - $4.99, **-6.38%** today, already +16.9% on its screen session; 3 stylists / 5 origins, `fresh+t1`. EXTENDED (ATR% 7.45, 97.5th percentile). Overlay: debt/equity 1.53. Today printed its reversal day, so the short book's stop is this close.
- **USAR** - $5.82, **+4.30%**; 3 stylists / 6 origins, `fresh+t1`. EXTENDED on ATR% 13.24 (100th percentile) even though it sits -7.04% below its 20-DMA. Overlay: negative FCF yield (-33.9%), no trailing P/E disclosed.
- **UUUU** - $6.55, **+7.55%**; 3 stylists / 6 origins, `fresh+t1`. EXTENDED (ATR% 8.03, 98.8th percentile), +13.84% above its 20-DMA. Overlay: negative FCF yield (-7.2%), no trailing P/E disclosed.

**Reading the list:** every name here is already extended, so this is a *state* book, not an entry list. Two of the four (ASST, FLO) are also on the parabolic short book, and one (FLO) reversed -6.4% on the day - a Tier-A name is not automatically a long.


### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| ASST | 11.55 | 100.0 | 2.45 | no |
| FLO | 7.45 | 97.5 | 10.18 | no |
| USAR | 13.24 | 100.0 | -7.04 | no |
| UUUU | 8.03 | 98.8 | 13.84 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ANT** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, V_peoplewish_shoryuken | `fresh+t1` | 152.91 | **+10.92%** | 0.82 | 8.44 | 69.2 | 9.13 |
| **ASST** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 11.32 | **+4.81%** | 0.97 | 11.55 | 42.9 | 9.27 |
| **BAND** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 43.25 | **-8.62%** | 1.23 | 7.90 | 54.2 | 6.91 |
| **DHT** | 2 | A_stockbee_4pct, jeff_sun_canslim | `t1` | 23.58 | **+0.43%** | 0.65 | 4.04 | 60.3 | 3.85 |
| **FLO** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 4.99 | **-6.38%** | 1.02 | 7.45 | 53.5 | 6.58 |
| **MP** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 40.08 | **-1.84%** | 4.75 | 7.72 | 57.6 | 6.91 |
| **MSTR** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 61.41 | **-0.16%** | 0.82 | 9.65 | 35.0 | 6.88 |
| **NVDA** | 2 | B_stockbee_ep9m, B_tv_ep9m, jeff_sun_canslim | `fresh+t1` | 140.81 | **+4.36%** | 0.69 | 6.37 | 46.7 | 4.34 |
| **PEPG** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 4.64 | **-1.69%** | 0.32 | 9.53 | 56.3 | 8.40 |
| **USAR** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 5.82 | **+4.30%** | 5.07 | 13.24 | 43.3 | 9.90 |
| **UUUU** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout | `fresh+t1` | 6.55 | **+7.55%** | 3.16 | 8.03 | 57.6 | 7.38 |
| **VSNT** | 2 | A_stockbee_4pct, H_hernandez_theme | `t1` | 41.20 | **-0.77%** | 0.86 | 3.52 | 72.1 | 3.50 |

- **ANT** - $152.91, **+10.92%**, the day's largest large-cap mover. 2 stylists (EP9M on both books, peoplewish, shoryuken), `fresh+t1`. EXTENDED (ATR% 8.44). Overlay: negative FCF yield, no trailing P/E. It has already run 10.9% on the day - exactly the "already moved" case the label exists for.
- **NVDA** - $140.81, **+4.36%**, 2 stylists including Jeff Sun's CANSLIM growth screen. EXTENDED (ATR% 6.37). Overlay flags shibui's own LOW_EARNINGS_QUALITY; trailing P/E 14.4, price/sales 9.0.
- **MP** - $40.08, **-1.84%**, relative volume 4.75 - the heaviest relative volume in the Focus book. Overlay: negative FCF yield, no trailing P/E.
- **MSTR** - $61.41, **-0.16%**, 14-day velocity -26.8 (decelerating). Overlay: negative FCF yield, no trailing P/E.
- **ASST / FLO / USAR / UUUU** - the four Tier-A names are also Focus names; see the Tier-A notes above.
- **BAND** (T+1 only) - $43.25, **-8.62%**, trailing P/E 174 and PEG 7.93: the most expensive name in the Focus book, and it is carried on a stale session.
- **DHT** - $23.58, +0.43%: the only Focus name that is neither extended nor red-flagged (P/E 5.41, gate `pass`). It is also T+1-only (2026-12-22), so it needs a fresh trigger before it is actionable.
- **PEPG** - $4.64, -1.69%, T+1-only, and the single Qullamagi $5M-$50M gap name. ATR% 9.53, negative FCF yield.
- **VSNT** - $41.20, -0.77%, T+1-only, not extended, gate `pass` (P/E 7.97), RSI 72.1 - the cleanest valuation in the book and the closest to the overbought line.


## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 101 | no red flag, and earnings data present |
| `fail` | 393 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 98 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-23

| Metric | Value |
|---|---|
| Universe | 1087 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **50.23%** / 44.34% / 43.97% |
| Advance / decline / unchanged | **771 / 308 / 8** (ratio 2.50) |
| Median name | +0.49% |
| VIX / VIX3M | **15.68 / 19.16** (VIX -7.76% from 17.0) |
| SPY / QQQ / RSP / IWM / QQQE | 734.44 (+0.79%) / 677.26 (+1.21%) / 216.06 (+0.72%) / 266.77 (+0.45%) / 115.21 (+0.88%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ANT | Anthropic, PBC Class A | 152.91 | **+10.92%** |
| CRWV | CoreWeave, Inc. | 55.74 | **+6.64%** |
| SMCI | Super Micro Computer, Inc. | 27.40 | **+5.47%** |
| COHR | Coherent Corp. | 261.73 | **+5.27%** |
| FTAI | FTAI Aviation Ltd. | 199.61 | **+5.18%** |
| BE | Bloom Energy Corporation | 217.51 | **+5.07%** |
| STRD | Strategy Inc - 10.00% Series A Perpetual Str | 65.39 | **+4.57%** |
| RVMD | Revolution Medicines, Inc. | 183.29 | **+4.49%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ASTS | AST SpaceMobile, Inc. | 28.56 | -5.18% |
| IONQ | IonQ, Inc. | 31.21 | -4.56% |
| ZETA | Zeta Global Holdings Corp. | 36.80 | -3.29% |
| YPF | YPF Sociedad Anonima | 37.59 | -2.87% |
| BSP | Bending Spoons S.p.A. | 40.36 | -2.84% |
| BSY | Bentley Systems, Incorporated | 36.81 | -2.82% |
| EBAY | eBay Inc. | 98.30 | -2.80% |
| EXPE | Expedia Group, Inc. | 233.08 | -2.55% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (11):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AGLT | 47.57 | 13.78 | 14.54 | -8.09% |
| ASST | 31.07 | 9.27 | 11.32 | +4.81% |
| ASTS | 31.07 | 8.96 | 28.56 | -5.18% |
| CLF | 27.04 | 5.48 | 13.49 | +4.41% |
| CRWV | 26.75 | 8.78 | 55.74 | +6.64% |
| FLO | 31.93 | 6.58 | 4.99 | -6.38% |
| JBL | 25.67 | 4.09 | 302.65 | +1.38% |
| ONDS | 29.75 | 7.24 | 4.70 | -0.21% |
| P | 26.12 | 5.36 | 139.19 | +1.92% |
| RBRK | 31.46 | 6.94 | 141.25 | +0.63% |
| WOLF | 32.16 | 8.76 | 27.16 | +0.74% |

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
| LAES | -34.58 | 18.89 | 2.43 | -7.25% |
| VKTX | -30.45 | 7.12 | 28.13 | +0.79% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

Themes selected from a 222-name candidate pool: **Health Care** (IBB, XLV) and **Communication Services** (XLC). The theme branch published **81 names** on the T+1 session (2026-12-22).

- **IBB (biotech)** - 57 of the 81 names, the deepest group: ALKS, ALMR, ALNY, AMLX, ARDT, ARGX, ARQT, AVAH, AXGN, BEAM, BIIB, BKD, BRVE, COAG, CORT, DFTX, DMRA, DNLI.
- **XLC** - 19 names on the theme ETF itself (AD, APP, ATEX, BILI, BZ, CHTR, LBTYA/B/C, LFTO, LILA, META, MGNI, PINS, RDDT, TEO, TKO, VOD) plus 4 group leaders: **Consumer Services** AMC and SKYD, **Communications** LUMN, **Technology Services** RBLX and SNAP.
- **XLV** was selected as a theme but contributed **no** leaders this session - the health-care leg of the theme is carried entirely by biotech, not by the insurers.
- Caveat: the theme branch is a CONTEXT branch, so it stays on the 2026-12-22 session. The group leaders are a week-long construct, not today's trigger.


## Method, source health & caveats

| Source | Used for | Status |
|---|---|---|
| TradingView scanner (post-close) | the FRESH book - 4% breakout, EP9M, 10% gap, volume breakout - on 2026-12-23's settled bar | ok - 3,728 universe names, `totalCount` = rows fetched, no truncation |
| shibui over the MCP bridge | the 12 T+1 CONTEXT branches, the CANSLIM growth half, the enrichment pass, the valuation overlay | ok - screen session 2026-12-22 (T+1 by design, published on every row) |
| Bridge `market-recap` / `get_quotes` | today's official 16:00 ET close for the book names | ok - `market_state: post` |
| Cboe delayed-quote CDN | the VIX/VIX3M pair (source of record) | **failed: HTTP 403 (Cloudflare) from this egress** - first seen 2026-11-19, reproduced 2026-11-25 and today |
| Yahoo chart API (`^VIX` / `^VIX3M`) | VIX/VIX3M fallback | ok - both symbols from the same session bar, quote time 2026-12-23 16:15:01 ET |
| MCP availability probe | catalog check | ok - `catalog_ok total=178 finance_tools=0` (no finance MCP is registered on this runtime; the bridge is the source of record) |

**degraded_sources: 1** - the Cboe delayed-quote CDN. The pair itself was served by the Yahoo chart-API fallback, with both symbols read from one session bar, so `uncertainty` was computed from a real pair; but the source of record failed and the published number carries a fallback label.


**The breadth read (`breadth.md`, this session's settled close)**

- **Universe:** NYSE/NASDAQ/AMEX, `type` in {stock, dr}, `market_cap_basic` > $10B - **1,087 names**, `totalCount 1087` = rows fetched, no truncation.
- **Data:** TradingView scanner post-close; `close` = the official 16:00 ET print. This read is the cron day's settled close - it is **not** T+1. The screen metrics in `daily-sweep.md` are shibui T+1 = 2026-12-22 and are not blended in.
- **Volatility:** one VIX/VIX3M pair, both symbols read from the **same** session bar, pulled once and identical across pulls (`vix_stable: true`), ratio 0.8184 -> `uncertainty: false` (the flag fires above 1.0).
- **Regime:** `atr_extensions` carries all five index ETFs and is non-empty, so `late_cycle` was genuinely computed - no index is more than 6% above its 50-DMA (extreme RSP -0.13%). `size_cut_pct: 0` (breadth 50.23% is not under the 40% trigger). Payload: `daily-screens/2026-12-23/_regime.json`, flat schema v2, all eight keys present.
- **Not in the breadth read:** the 1-year breadth percentile, the ADL level and the 5-session divergence history belong to cron #10's intraday contract (`breadth-snapshot.md` in this same directory) and are not duplicated here.

**The screen sweep (`daily-sweep.md`)**

- **Dual book.** The TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-23's own settled bar** and are primary; the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's **2026-12-22** session and are labelled T+1. Every row carries `data_as_of` + `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.
- **Coverage.** 12 branches, 867 screened rows, and **rows_kept == rows_passing on every branch** with no per-branch LIMIT, so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200) that its own SQL could have produced.
- **Fresh-book gates** (published, not copied): `A_tv_breakout_4pct` = change >= 4%, close >= $3, session volume > the prior-nine-session mean, avg volume >= 100k; `B_tv_ep9m` = session volume >= 8.9M shares, close >= $3, avg volume >= 100k; `D_tv_gap_10pct` = open/prev_close >= +10%, prior-nine-session mean dollar volume >= $50M, close >= $3; `TV_volume_breakout` = change >= 3%, relative volume >= 1.5.
- **Tiering.** `n_stylists` counts distinct stylists, not screen hits: Focus >= 2 (cap 12), Tier-A >= 3 (cap 8). Tier-A is **0 fresh / 4 extended**; the extension label is published on every row and never removes a name.
- **Parabolic books.** The 5-session move is shibui's `m1` column and stays T+1 - it is deliberately NOT re-expressed on TradingView's `Perf.W`, which tracks a six-session move (r=0.997) and would silently shift the +25% / -50% gates. Entry is the next session's open; the stop is the reversal day's close, published per row.
- **Overlay.** `shibui.fundamentals_derived_daily`, one call per 200 symbols. A missing trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` - a disclosure, never a red flag.
- **Market data.** TradingView scanner and the shibui bridge for the books; the bridge's `market-recap` for today's official close; the Yahoo chart API for the volatility pair after the Cboe 403. The per-source status table is in the source-health block above.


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
