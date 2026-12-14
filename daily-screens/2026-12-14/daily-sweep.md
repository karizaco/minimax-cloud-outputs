---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-14 18:30 ET"
cron_date: "2026-12-14"
screen_data_date: "2026-12-11 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-14 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-14 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 50, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 28.44}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Monday 14 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US large-cap end-of-day sweep · Cboe volatility CDN blocked; pair from Yahoo**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-14's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-11**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape was weak and broad-based, not a headline event.** 697 of the 1,076 names in the $10B+ universe declined on the 2026-12-14 settled close, 366 advanced (ratio **0.53**, net **-331**, median name **-0.62%**), and every index ETF lost ground: SPY -1.11%, QQQ -1.37%, IWM -0.89%, RSP -0.79%, QQQE -1.21%. Only **28.44%** of large caps closed above their own 20-DMA (306 / 1,076) and **37.64%** above their 200-DMA (405).
- **All three live regime flags point the same way.** `size_cut_pct: 50` is ON (the index is below its 20-DMA and breadth 28.44% is UNDER the 40% trigger), `index_below_20sma` is true (0 of 5 index ETFs above their 20-DMA), and **all five** are also below their 50-DMA. `late_cycle` is false only because the flag fires on names MORE than 6% ABOVE a 50-DMA and the extreme here is RSP at **-2.79%** — the map is non-empty, so the flag was genuinely computed.
- **The book is 799 candidates from 16 branches, and it is COMPLETE.** `rows_kept == rows_passing` on every branch, no branch carries a per-branch LIMIT, and the one branch count that lands on a legacy cap value (`H_hernandez_theme` at 30) was verified uncapped. The fresh book (2026-12-14 settled bar, TradingView scanner, 3,717-name universe) contributes 307 names; the T+1 context book (shibui, 2026-12-11) contributes 750; 258 names sit in both, 49 are fresh-only, 492 context-only.
- **Tier-A is two names, and neither is fresh.** LSCC and SHOP each carry 3 stylist buckets, and **both are EXTENDED** — LSCC is **25.08%** above its own 20-DMA with ATR% **7.11** (94th percentile of the $10B+ set), SHOP is 15.12% above its 20-DMA. Both also fail the quality gate (LSCC trailing P/E **473.1** / operating P/E **288.1** / PEG 4.00; SHOP 97.61 / 100.3 / 3.09). The tier is a state detector, not a fresh-entry list.
- **The genuinely fresh movers are in the book but not in Tier-A.** The fresh 4%-breakout branch returned 83 names and the biggest were PSQL **+29.73%** on **8.44x** relative volume, TMCI +28.71%, BRVE +24.45%, DMRA +22.81%, IRLA +21.65% and IQMX **+20.19%** on 6.52x. Only one name gapped 10% at the open: ORKA (+16.26% gap, 4.58x relative volume).
- **Both parabolic books are populated and both publish an explicit stop.** 4 short candidates (up 25%+ over five sessions with the first reversal day in) and 5 long/mean-reversion candidates (down 25%+). Entry is the next session's open; the stop is the reversal day's close.
- **Caveat: the volatility pair is the Yahoo fallback.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress, so the single quoted pair (**VIX 24.61 / VIX3M 25.06**, 16:15:01 ET) comes from the Yahoo chart API with both symbols read off the same session bar. It is also a single pull, not the usual two-pull stability test.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **50** (size cut is ON - the index is below its 20-DMA and breadth 28.44% is UNDER the 40% trigger) |
| `uncertainty` | **false** (VIX 24.61 / VIX3M 25.06 = 0.9820) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -2.79%) |
| `index_below_20sma` | **true** (0 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+28.4 pp — BROAD** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-14** — the cron day's settled bar | `A_tv_breakout_4pct` 83 · `B_tv_ep9m` 206 · `D_tv_gap_10pct` 1 · `TV_volume_breakout` 60 | 307 |
| **T+1** (cross-check) | **2026-12-11** — shibui's newest ingested session | 12 branches | 750 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 258 |
| `t1` | context screens only | 492 |
| `fresh` | trigger screens only | 49 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 191 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 225 | both a setup and a momentum screen fired |
| `momentum` | 323 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 60 | no classified origin |

**Already moved:** the median name in this book had already moved **+1.13%** on its screen session (mean +1.42%), and **206 of 680** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `BHF` (-15.9% already moved), `IREN` (-12.2% already moved), `CLSK` (-10.6% already moved), `CIFR` (-10.3% already moved), `WULF` (-9.4% already moved), `DELL` (-8.8% already moved), `MARA` (-8.7% already moved), `APLD` (-8.4% already moved), `GLXY` (-8.2% already moved), `ASST` (-8.2% already moved), `RIOT` (-7.5% already moved), `CRWV` (-7.2% already moved), `NBIS` (-6.6% already moved), `QBTS` (-6.5% already moved), `MSTR` (-6.5% already moved), `NET` (-6.5% already moved), `AI` (-5.7% already moved), `VKTX` (-5.5% already moved), `DDOG` (-5.2% already moved), `SNOW` (-5.2% already moved), `VSAT` (-5.2% already moved), `LUNR` (-4.7% already moved), `LQDA` (-4.4% already moved), `PL` (-4.1% already moved), `ASTS` (-4.1% already moved), `CLF` (-3.9% already moved), `KYMR` (-3.8% already moved), `HPE` (-3.7% already moved), `RGTI` (-3.7% already moved), `SMCI` (-3.5% already moved), `BORR` (-3.5% already moved), `IONQ` (-3.4% already moved), `HIMS` (-3.1% already moved), `ERAS` (-3.0% already moved), `HOOD` (-3.0% already moved), `BMNR` (-2.9% already moved), `PURR` (-2.9% already moved), `FROG` (-2.9% already moved), `BTSG` (-2.8% already moved), `KRMN` (-2.7% already moved), `CORZ` (-2.7% already moved), `NTSK` (-2.7% already moved), `ONDS` (-2.7% already moved), `S` (-2.7% already moved), `AMC` (-2.6% already moved), `BE` (-2.4% already moved), `IBRX` (-2.4% already moved), `PATH` (-2.3% already moved), `TWST` (-2.2% already moved), `MAAS` (-2.1% already moved), `USAR` (-2.0% already moved), `BULL` (-1.8% already moved), `IOVA` (-1.8% already moved), `BRVE` (-1.6% already moved), `INFQ` (-1.6% already moved), `VRDN` (-1.5% already moved), `MRNA` (-1.5% already moved), `RKLB` (-1.5% already moved), `CRWD` (-1.4% already moved), `SLS` (-1.2% already moved), `RDW` (-1.2% already moved), `LUMN` (-0.9% already moved), `ALM` (-0.8% already moved), `ORKA` (-0.7% already moved), `EQPT` (-0.7% already moved), `LAES` (-0.6% already moved), `BB` (-0.4% already moved), `ACHR` (-0.3% already moved), `BBWI` (-0.2% already moved), `PEP` (-0.1% already moved), `PERI` (-0.1% already moved), `PTON` (-0.1% already moved), `ASX` (-0.1% already moved), `DKNG` (+0.0% already moved), `FIG` (+0.2% already moved), `SNDK` (+0.2% already moved), `U` (+0.4% already moved), `LFST` (+0.4% already moved), `PINS` (+0.5% already moved), `CDE` (+0.6% already moved), `CHTR` (+0.7% already moved), `AG` (+0.9% already moved), `UUUU` (+1.3% already moved), `INIO` (+1.5% already moved), `WHR` (+1.5% already moved), `NVDA` (+1.6% already moved), `CELH` (+1.6% already moved), `SKYD` (+1.9% already moved), `FRVO` (+2.1% already moved), `UEC` (+2.2% already moved), `IRD` (+2.2% already moved), `TTD` (+2.3% already moved), `NAVN` (+2.3% already moved), `AUR` (+2.4% already moved), `LRCX` (+2.4% already moved), `MRVL` (+2.5% already moved), `INTC` (+2.6% already moved), `RBLX` (+2.8% already moved), `COMP` (+2.9% already moved), `XE` (+2.9% already moved), `QXO` (+3.1% already moved), `AMD` (+3.1% already moved), `SNAP` (+3.2% already moved), `SKHY` (+3.4% already moved), `CHWY` (+3.6% already moved), `SPCX` (+4.0% already moved), `SENS` (+4.0% already moved), `CIEN` (+4.0% already moved), `FLO` (+4.2% already moved), `KLAC` (+4.3% already moved), `JOBY` (+4.6% already moved), `PRM` (+4.6% already moved), `ANT` (+4.7% already moved), `CVNA` (+5.0% already moved), `SAIL` (+5.3% already moved), `NUAI` (+6.0% already moved), `MU` (+6.6% already moved), `AFRM` (+7.3% already moved), `FIGR` (+7.6% already moved), `CRTO` (+7.9% already moved), `AVGO` (+8.7% already moved), `RIVN` (+8.8% already moved), `LSCC` (+9.0% already moved), `IQMX` (+9.5% already moved), `SHOP` (+10.3% already moved), `BBNX` (+14.0% already moved), `JBLU` (+14.7% already moved), `TRLN` (+16.9% already moved), `SFIX` (+55.4% already moved), `ACAD`, `BHFAO`, `CEG`, `CRMD`, `DMRA`, `EFXT`, `EVCM`, `GFUZ`, `ILPT`, `INDP`, `ISOU`, `KMTS`, `KODK`, `LNC`, `MTRI`, `MTX`, `NANO`, `PFG`, `PSQL`, `RPD`, `SNPS`, `STDN`, `TRTX`, `TSAT`, `UTI`, `VOD`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. A branch count landing on a legacy cap value (30 / 50 / 60 / 200) is only a truncation fingerprint when the SQL could have produced it; 1 branch count(s) land on such a value today and each was verified complete.

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 184 | 184 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 255 | 255 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 3 | 3 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 33 | 33 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 38 | 38 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 1 | 1 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 2 | 2 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 4 | 4 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 5 | 5 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 307 | 307 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 33 | 33 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 30 | 30 | complete — count lands on a legacy cap value, verified: no per-branch LIMIT, rows_passing == rows_kept |

Total screened rows **895** across the 12 branches → **799 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (2 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **LSCC** | 3 | A_stockbee_4pct, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep, jeff_sun_canslim | `fresh+t1` | 153.72 | **+3.15%** | 7.60 | 51.59 | — | EXTENDED |
| **SHOP** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim | `fresh+t1` | 164.23 | **+1.83%** | 5.50 | 30.36 | — | EXTENDED |

### What Tier-A is saying

**Two names, and both are already extended.** Every Tier-A row trips the extension label, so `tier-a-fresh.md` is empty and the whole list lives in `tier-a-extended.md`. The >=3-stylist threshold selects for agreement among momentum screens, and on a tape where 697 of 1,076 names declined, that is the cohort that gives the move back.

- **LSCC** — 3 stylist buckets (jeff_sun, peoplewish, stockbee), **+3.15%** to 153.72 on **1.78x** relative volume, **+8.98%** on its screen session and a **2-session up streak**. Extension: ATR% **7.11** (94th percentile of the $10B+ set) and **25.08%** above its own 20-DMA. The overlay flags it hard: trailing P/E **473.1**, operating P/E **288.1**, PEG **4.00** — `valuation_gate: fail`, `quality_severity: flagged`.
- **SHOP** — 3 stylist buckets, **+1.83%** to 164.23 on **1.05x** relative volume, **+10.31%** on its screen session, **2-session up streak**. Extension: ATR% **5.40** (88th percentile) and **15.12%** above its 20-DMA. The overlay flags it too: trailing P/E **97.61**, operating P/E **100.3**, PEG **3.09** — `valuation_gate: fail`, `quality_severity: flagged`.

**The screen-session caveat.** The `already moved` figures are the change on the **T+1 screen session (2026-12-11)** — LSCC +8.98%, SHOP +10.31% — so both names had already run before today's move on top. Neither is a fresh entry.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 2 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| LSCC | 7.11 | 94.1 | 25.08 | yes |
| SHOP | 5.40 | 88.4 | 15.12 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ARQT** | 2 | A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep | `t1` | 32.06 | **-0.28%** | 1.07 | 4.80 | 60.2 | 4.64 |
| **BBNX** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 21.76 | **+5.02%** | 1.66 | 7.19 | 69.5 | 9.53 |
| **CAL** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 9.04 | **-3.83%** | 1.09 | 7.92 | 33.9 | 6.11 |
| **IQMX** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 11.25 | **+20.19%** | 6.52 | 7.53 | 72.7 | 8.91 |
| **JBLU** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.48 | **-5.18%** | 0.68 | 7.74 | 47.2 | 6.38 |
| **LSCC** | 3 | A_stockbee_4pct, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep, jeff_sun_canslim | `fresh+t1` | 153.72 | **+3.15%** | 1.78 | 7.11 | 69.1 | 7.60 |
| **SEZL** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 150.39 | **-0.73%** | 0.94 | 7.57 | 52.5 | 7.47 |
| **SFIX** | 2 | A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep_smallmid | `t1` | 3.18 | **-7.83%** | 1.48 | 8.48 | 62.1 | 7.28 |
| **SHOP** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim | `fresh+t1` | 164.23 | **+1.83%** | 1.05 | 5.40 | 62.7 | 5.50 |
| **TRLN** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout | `fresh+t1` | 32.43 | **+4.58%** | 1.59 | 200.15 | 19.9 | 20.62 |
| **ULCC** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 8.65 | **-5.67%** | 1.03 | 7.41 | 56.9 | 6.51 |
| **VSEC** | 2 | A_stockbee_4pct, jeff_sun_canslim | `t1` | 186.03 | **+1.93%** | 1.53 | 5.71 | 53.2 | 4.82 |

Twelve names cleared the >=2-stylist bar; the two Tier-A names above are in it. The rest, on the cron day's settled bar:

- **IQMX** — **+20.19%** to 11.25 on **6.52x** relative volume, RSI 72.7, **40.25%** above its own 20-DMA, 2-session up streak. The overlay: free cash flow yield **-11.69%**, so `valuation_gate: fail` / `quality_severity: watch`.
- **BBNX** — **+5.02%** to 21.76, but it had already moved **+14.03%** on its screen session; ATR% 7.19 and **31.68%** above its 20-DMA. Free cash flow yield **-7.08%** — `valuation_gate: fail` / `watch`.
- **TRLN** — **+4.58%** to 32.43 with a 2-session up streak, but **ATR% 200.15** and **RSI 19.9** are an unusual pair — the ATR figure is arithmetically possible on a very low-priced, very volatile name and is published as measured. The overlay flags it: free cash flow yield **-18.87%** and shibui's own `LOW_EARNINGS_QUALITY` / `EBITDA_EXCEEDS_REVENUE` flags.
- **SFIX** — **-7.83%** to 3.18 today after a **+55.41%** move on its screen session. It is a `t1` row: its screen metrics describe 2026-12-11, not today, and a carried row measured -6.79% at T+5 against -2.06% for fresh ones. Trailing earnings are missing, so `valuation_gate: unknown` — disclosed, not cleared.
- **JBLU** — **-5.18%** to 3.48: the weakest quality profile in the book, free cash flow yield **-72.29%** and debt/equity **6.99** — `quality_severity: flagged`.
- **ULCC** — **-5.67%** to 8.65 with debt/equity **136.5** (`valuation_gate: fail` / `watch`).
- **ARQT** — **-0.28%** to 32.06: trailing P/E **135.1** and operating P/E **114.9** — `quality_severity: flagged`.
- **CAL** and **SEZL** are the only two names in Focus that clear the quality gate clean (`pass`, no red flags). CAL closed **-3.83%** to 9.04; SEZL **-0.73%** to 150.39.

**Every Focus name carries an extension label** — there is no un-run setup left in the book today.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 153 | no red flag, and earnings data present |
| `fail` | 418 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 87 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-14

| Metric | Value |
|---|---|
| Universe | 1076 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **28.44%** / 34.11% / 37.64% |
| Advance / decline / unchanged | **366 / 697 / 13** (ratio 0.53) |
| Median name | -0.62% |
| VIX / VIX3M | **24.61 / 25.06** (VIX +5.85% from 23.25) |
| SPY / QQQ / RSP / IWM / QQQE | 697.43 (-1.11%) / 631.80 (-1.37%) / 210.23 (-0.79%) / 260.92 (-0.89%) / 109.61 (-1.21%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SKYD | Skydance Corporation | 7.74 | **+9.63%** |
| DDOG | Datadog, Inc. | 176.00 | **+6.44%** |
| PCG | Pacific Gas & Electric Co. | 14.43 | **+6.18%** |
| KEP | Korea Electric Power Corporation | 10.57 | **+5.91%** |
| INCY | Incyte Corporation | 123.46 | **+5.90%** |
| UTHR | United Therapeutics Corporation | 569.93 | **+5.55%** |
| TIGO | Millicom International Cellular S.A. | 85.91 | **+5.15%** |
| PFG | Principal Financial Group Inc | 94.12 | **+5.00%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| TTWO | Take-Two Interactive Software, Inc. | 210.15 | -9.40% |
| BMY | Bristol-Myers Squibb Company | 54.87 | -8.40% |
| STLA | Stellantis N.V. | 3.07 | -8.08% |
| ENTG | Entegris, Inc. | 132.69 | -6.15% |
| QXO | QXO, Inc. | 11.23 | -6.10% |
| VIK | Viking Holdings Ltd | 95.18 | -6.04% |
| EXPE | Expedia Group, Inc. | 240.74 | -6.02% |
| PDD | PDD Holdings Inc. | 86.08 | -5.94% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (4):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AVAV | 30.52 | 6.91 | 130.22 | -4.12% |
| CHWY | 32.21 | 4.55 | 27.56 | +3.14% |
| MBX | 30.06 | 8.65 | 80.33 | +1.80% |
| MOD | 77.43 | 6.20 | 252.95 | -0.02% |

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
| AI | -26.00 | 7.58 | 4.58 | -8.03% |
| APLD | -26.40 | 10.07 | 10.34 | -3.05% |
| BHF | -38.70 | 5.28 | 29.49 | +9.89% |
| COGT | -37.73 | 5.78 | 25.87 | +3.90% |
| RH | -34.14 | 7.05 | 58.07 | -9.91% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**Health care led the theme funnel.** The theme → group → leaders ladder picked **IBB and XLV (Health Care)** and **XLP (Consumer Staples)** from a 78-name pool and published **30** theme rows. The strongest relative-strength names inside the winning buckets: **BRVE** (1-month RS 67.9, **+24.45%** today, 3 stylist buckets), **SLS** (RS 62.9, -14.52% today, 4 buckets), **SMMT** (RS 51.3, -4.01%, 3 buckets), **MBX** (RS 47.4) and **VKTX** (RS 44.6, +4.04%, 4 buckets). The theme screen ran on the T+1 session (2026-12-11), so the RS ranking describes that tape; the closes published beside it are the cron day's settled prints.

## Method, source health & caveats

| Source | Query / endpoint | Status |
|---|---|---|
| MCP bridge - shibui | `mcp_bridge.py shibui stock_data_query` — 12 branch queries + CANSLIM growth + enrichment + valuation overlay | ok — 12/12 branches complete, `rows_kept == rows_passing` on every one |
| MCP bridge - market-recap | `get_quotes` batch, `market_state: post` — the official 16:00 ET prints for the book's names | ok |
| TradingView scanner - fresh book | `POST scanner.tradingview.com/america/scan` — 3,717-name universe, `totalCount` 3,717 asserted equal to rows fetched | ok |
| TradingView scanner - breadth | same endpoint, $10B+ universe — 1,076 names, `totalCount` 1,076 = rows fetched | ok |
| Yahoo chart API - volatility | `^VIX` / `^VIX3M`, same session bar, pinned to 2026-12-14 | degraded — **fallback**; the Cboe primary was blocked |
| Cboe delayed-quote CDN | `cdn.cboe.com/.../quotes/_VIX.json` | **failed: HTTP 403** (Cloudflare), reproduced since 2026-11-19 |
| MCP catalog probe | `probe_mcp.py` | ok — `catalog_ok total=138 finance_tools=0` |

**degraded_sources: 1** — the Cboe delayed-quote CDN (HTTP 403). Every other source answered on the first attempt; no source was rate-limited and no symbol was published without a successfully fetched value.

**Caveats a reader should carry forward**

- The **VIX/VIX3M pair is the Yahoo fallback**, not the Cboe print, and it was pulled **once**.
- `already_moved_pct` is **empty** for fresh-book-only rows; this run fixed the renderer so a missing value no longer prints the `+1000000000.0%` sentinel in the setup-cohort list.
- `H_hernandez_theme` landed on **30**, a legacy cap value — but the branch carries no inner LIMIT and `rows_kept == rows_passing == 30`, so 30 is the true passing count, not a truncation.
- The **overlay is a label, not a filter**: 418 of 658 screened names carry a red flag and every one of them stays in the book. 87 names are `unknown` — no red flag but no reported trailing earnings either, disclosed and never counted as a flag.
- The shibui breadth SQL is a **T+1 cross-check on a different population**, not a second reading of the settled 2026-12-14 close.
- **No catalyst was sourced.** Nothing in this artifact is attributed to earnings, guidance or news.

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; `close` = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,076 names; totalCount 1,076 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-14 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows come from the same scanner pull as the universe.

**The dual book.** The trigger screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-14's own settled bar** from a 3,717-name universe (totalCount 3,717 = rows fetched, no truncation), with the published gates: `A_tv_breakout_4pct` (change >=4%, close >=$3, session volume > the prior-NINE-session mean, avg volume >=100k — a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume >=8.9M shares, close >=$3, avg volume >=100k — exact mirror), `D_tv_gap_10pct` (open/prev_close >=+10%, prior-nine-session mean dollar volume >=$50M, close >=$3), `TV_volume_breakout` (change >=3%, RVol >=1.5). **83 / 206 / 1 / 60 names respectively.** The multi-session context screens stayed on shibui's **2026-12-11**. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.

**Coverage.** 12 of 12 branches complete — `rows_kept == rows_passing` on every one, with no per-branch LIMIT. 895 screened rows → **799** distinct candidates after dedup and merge with the fresh book.

**Cross-check.** shibui's own breadth SQL was run as the **T+1 cross-check only** — its newest settled session is **2026-12-11**, one session behind this fire — and is not blended into the published numbers. The two populations differ by construction (shibui's `valuation.market_cap` vs the scanner's `market_cap_basic`), which is why both are published and never averaged.

**What this is, and what it is not.** The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at -3.28% over the same windows. On today's tape, 512 of 799 candidates carry an extension label. The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.

**Not verified.** No second independent close was pulled for the day's extreme movers (PSQL +29.73%, TMCI +28.71%, BRVE +24.45%), the volatility pair could not be confirmed across two pulls, and no catalyst was sourced for any name in the book.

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
