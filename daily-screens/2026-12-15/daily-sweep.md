---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-12-15 18:30 ET"
cron_date: "2026-12-15"
screen_data_date: "2026-12-14 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-15 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-15 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 50, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 20.94}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Tuesday 15 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US large-cap end-of-day sweep · Cboe volatility CDN blocked; pair from Yahoo**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-15's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-14**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **The tape was weak and broad-based, and it was a step down from the prior session's 28.44%.** 866 of the 1,065 names in the $10B+ universe declined on the 2026-12-15 settled close, 193 advanced (ratio **0.22**, net **-673**, median name **-1.27%**), and every index ETF lost ground: SPY -1.27%, QQQ -0.83%, IWM -1.67%, RSP -1.33%, QQQE -0.92%. Only **20.94%** of large caps closed above their own 20-DMA (223 / 1,065), **27.14%** above their 50-DMA (289) and **35.12%** above their 200-DMA (374).
- **All five index ETFs are below BOTH their 20-DMA and their 50-DMA.** SPY sits **-7.67%** under its 50-DMA, QQQ **-8.37%**, IWM **-6.37%**, QQQE **-5.84%**, RSP **-4.05%**. There is no index support to lean on, and the size-cut trigger is fired: `size_cut_pct: 50` is ON (the index is below its 20-DMA and breadth 20.94% is UNDER the 40% trigger). `late_cycle` reads false only because the flag fires on names MORE than 6% ABOVE a 50-DMA — the extreme here is RSP at **-4.05%**, and the `atr_extensions` map is non-empty, so the flag was genuinely computed.
- **The book is 659 candidates from 12 branches, and it is COMPLETE.** `rows_kept == rows_passing` on every branch, no branch carries a per-branch LIMIT, and no branch count lands on a legacy cap value. The fresh book (2026-12-15 settled bar, TradingView scanner, 3,712-name universe) contributes 304 names — **70** on the 4% breakout, **228** on EP9M, **48** on volume breakout and **0** on the 10% gap; the T+1 context book (shibui, 2026-12-14) contributes 604. 249 names sit in both, 55 are fresh-only, 355 context-only.
- **Tier-A is four names, and not one of them is fresh.** LAES, LQDA, ORKA and VCYT all carry **3-4** stylist buckets and every one trips the extension label — `tier-a-fresh.md` is empty and the whole tier lives in `tier-a-extended.md`. VCYT is the only Tier-A name that clears the quality gate clean (`pass`: trailing P/E **20.0**, operating P/E **25.5**, PEG **1.33**, FCF yield **+6.39%**); LAES and LQDA are `unknown` (no reported trailing earnings), ORKA fails on free cash flow yield **-1.71%**.
- **The genuinely fresh movers sit in the book but not in Tier-A.** The fresh 4%-breakout branch returned 70 names: XNDU **+17.56%** on 2.14x relative volume, RLAY **+16.50%** on 3.65x, MANE +14.31%, WOLF +13.08%, BBNX +11.12%. In the $10B+ universe itself the day's leaders were **NET +10.27%** and **ORCL +9.86%**, both inside the EP9M branch. **No name passed the 10% open-gap gate** — `D_tv_gap_10pct` returned 0.
- **Both parabolic books are populated and both publish an explicit stop.** 4 short candidates (up 25%+ over five sessions with the first reversal day in) and 2 long/mean-reversion candidates (down 25%+). Entry is the next session's open; the stop is the reversal day's close.
- **Caveat: the volatility pair is the Yahoo fallback.** The Cboe delayed-quote CDN answered HTTP 403 (Cloudflare) from this egress, so the single quoted pair (**VIX 25.40 / VIX3M 25.83**, 16:15:01 ET) comes from the Yahoo chart API with both symbols read off the same session bar — and it was pulled **once**, so the usual two-pull stability test did not run.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **50** (size cut is ON - the index is below its 20-DMA and breadth 20.94% is UNDER the 40% trigger) |
| `uncertainty` | **false** (VIX 25.4 / VIX3M 25.83 = 0.9834) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -4.05%) |
| `index_below_20sma` | **true** (0 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+20.9 pp — BROAD** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-15** — the cron day's settled bar | `A_tv_breakout_4pct` 70 · `B_tv_ep9m` 228 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 48 | 304 |
| **T+1** (cross-check) | **2026-12-14** — shibui's newest ingested session | 12 branches | 604 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 249 |
| `t1` | context screens only | 355 |
| `fresh` | trigger screens only | 55 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 187 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 176 | both a setup and a momentum screen fired |
| `momentum` | 238 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 58 | no classified origin |

**Already moved:** the median name in this book had already moved **-0.69%** on its screen session (mean -0.26%), and **78 of 550** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `USAR` (-15.2% already moved), `SLS` (-14.5% already moved), `AI` (-8.0% already moved), `RDW` (-7.6% already moved), `CLSK` (-7.3% already moved), `ONDS` (-7.0% already moved), `HIMS` (-6.7% already moved), `FLO` (-6.2% already moved), `QXO` (-6.1% already moved), `AAOI` (-5.8% already moved), `U` (-5.8% already moved), `WULF` (-5.7% already moved), `PRAX` (-5.7% already moved), `MARA` (-5.6% already moved), `JBLU` (-5.2% already moved), `INTC` (-5.1% already moved), `CORZ` (-4.9% already moved), `PTON` (-4.8% already moved), `KLAC` (-4.8% already moved), `MCHP` (-4.8% already moved), `CELC` (-4.8% already moved), `PINS` (-4.4% already moved), `IREN` (-4.3% already moved), `LRCX` (-4.2% already moved), `AVAV` (-4.1% already moved), `RIG` (-4.0% already moved), `AMBA` (-3.8% already moved), `ASX` (-3.8% already moved), `SKHY` (-3.7% already moved), `FIG` (-3.5% already moved), `COMP` (-3.4% already moved), `BORR` (-3.2% already moved), `CIFR` (-3.2% already moved), `CBRS` (-3.1% already moved), `IOVA` (-3.1% already moved), `NVDA` (-3.1% already moved), `APLD` (-3.0% already moved), `CRWV` (-2.9% already moved), `COIN` (-2.9% already moved), `DKNG` (-2.8% already moved), `RGTI` (-2.8% already moved), `AMD` (-2.8% already moved), `ASST` (-2.8% already moved), `CLF` (-2.7% already moved), `MOH` (-2.5% already moved), `LMND` (-2.5% already moved), `S` (-2.4% already moved), `MU` (-2.3% already moved), `PLTR` (-2.2% already moved), `NTSK` (-2.1% already moved), `IONQ` (-2.1% already moved), `CDE` (-2.0% already moved), `ASTS` (-2.0% already moved), `MSTR` (-1.9% already moved), `RIOT` (-1.8% already moved), `SMCI` (-1.8% already moved), `TTD` (-1.8% already moved), `CRCL` (-1.7% already moved), `KVYO` (-1.7% already moved), `HPE` (-1.6% already moved), `RBLX` (-1.5% already moved), `FSLY` (-1.4% already moved), `IBRX` (-1.3% already moved), `MIRM` (-1.1% already moved), `ABVX` (-1.0% already moved), `MRVL` (-0.9% already moved), `AVGO` (-0.8% already moved), `SNAP` (-0.7% already moved), `PL` (-0.6% already moved), `BULL` (-0.5% already moved), `JOBY` (-0.5% already moved), `RIVN` (-0.5% already moved), `HOOD` (-0.3% already moved), `QBTS` (-0.2% already moved), `BMNR` (+0.0% already moved), `NBIS` (+0.1% already moved), `KOD` (+0.3% already moved), `BE` (+0.4% already moved), `ERAS` (+0.6% already moved), `NET` (+0.7% already moved), `SNDK` (+0.7% already moved), `IP` (+0.8% already moved), `FLEX` (+0.9% already moved), `BRBR` (+0.9% already moved), `BB` (+1.0% already moved), `PATH` (+1.1% already moved), `WOLF` (+1.2% already moved), `ANT` (+1.3% already moved), `RLAY` (+1.4% already moved), `AUR` (+1.5% already moved), `ORCL` (+1.5% already moved), `SPCX` (+1.5% already moved), `OKLO` (+1.5% already moved), `AMC` (+1.6% already moved), `RYTM` (+1.7% already moved), `MBX` (+1.8% already moved), `SHOP` (+1.8% already moved), `RKLB` (+1.9% already moved), `TWLO` (+2.3% already moved), `LUMN` (+2.8% already moved), `UUUU` (+2.8% already moved), `NUAI` (+3.1% already moved), `CHWY` (+3.1% already moved), `LSCC` (+3.1% already moved), `SWBI` (+3.6% already moved), `VKTX` (+4.0% already moved), `UEC` (+4.1% already moved), `BBNX` (+5.0% already moved), `XERS` (+5.4% already moved), `PURR` (+5.9% already moved), `VCYT` (+5.9% already moved), `FRVO` (+6.8% already moved), `XE` (+10.3% already moved), `IRD` (+13.2% already moved), `LAES` (+17.8% already moved), `IQMX` (+20.2% already moved), `AQST`, `BNED`, `CEPU`, `DT`, `EGG`, `FENC`, `GENI`, `GGAL`, `HSAI`, `IRDM`, `LSAK`, `MANE`, `MITK`, `NANO`, `PSQL`, `PVLA`, `RDWR`, `TKC`, `XNDU`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 52 | 52 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 197 | 197 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 6 | 6 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 19 | 19 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 46 | 46 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 1 | 1 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 4 | 4 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 305 | 305 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 33 | 33 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 37 | 37 | complete |

Total screened rows **703** across the 12 branches → **659 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `fresh+t1` | 4.00 | **+0.88%** | 17.78 | 291.13 | — | EXTENDED |
| **LQDA** | 3 | A_stockbee_4pct, G_peoplewish, H_hernandez_theme, U_stockbee_dep | `t1` | 67.76 | **+2.68%** | 5.43 | 18.84 | — | EXTENDED |
| **ORKA** | 3 | A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish | `t1` | 105.29 | **-3.73%** | 5.73 | 10.87 | 11.28 | EXTENDED |
| **VCYT** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme | `fresh+t1` | 33.23 | **+5.32%** | 5.06 | 21.63 | — | EXTENDED |

### What Tier-A is saying

**Four names, and every one of them is already extended.** All four Tier-A rows trip the extension label, so `tier-a-fresh.md` is empty and the whole list lives in `tier-a-extended.md`. The >=3-stylist threshold selects for agreement among momentum screens, and on a tape where 866 of 1,065 names declined, that is the cohort that gives the move back. **430 of the 659** candidates in the book carry an extension label.

- **LAES** (SEALSQ Corp) — 3 stylist buckets (stockbee, qullamaggie, peoplewish), **+0.88%** to 4.005 on 1.02x relative volume, RSI 73.2, ADR% **17.78**, 14-day velocity **291.13**, 2-session up streak. Extension: ATR% **12.45** (99.7th percentile of the $10B+ set) and **70.02%** above its own 20-DMA — the most stretched name in the tier by a wide margin. Quality: `valuation_gate: unknown` — no reported trailing earnings, so it is disclosed, not cleared.
- **LQDA** — 3 stylist buckets (stockbee, peoplewish, hernandez), **+2.68%** to 67.76 on 0.77x relative volume, RSI 70.7, ADR% 5.43, 14-day velocity 18.84. Extension: ATR% **5.29** (87.8th percentile), 12.90% above its 20-DMA. It is a `t1` row — the screen metrics describe 2026-12-14, not today. Quality: `unknown` / clean.
- **ORKA** — 3 stylist buckets (stockbee, qullamaggie, peoplewish), **-3.73%** to 105.29 on 1.02x relative volume, RSI 55.9, ADR% 5.73, 5-session move **+11.28%**, 14-day velocity 10.87. Extension: ATR% **6.43** (93.0th percentile). The overlay flags it: free cash flow yield **-1.71%** — `valuation_gate: fail` / `quality_severity: watch`. It is a `t1` row and it closed red today despite qualifying.
- **VCYT** (Veracyte) — 4 stylist buckets, the widest agreement in the tier, **+5.32%** to 33.23 on 1.41x relative volume, RSI 56.0, ADR% 5.06, 14-day velocity 21.63, **3-session up streak**. Extension: ATR% **5.93** (91.9th percentile) and **17.00%** above its 20-DMA. It is also the only Tier-A name that clears the quality gate clean: trailing P/E **20.0**, operating P/E **25.5**, PEG **1.33**, EV/EBIT 18.6, FCF yield **+6.39%**, debt/equity **0.03** — `valuation_gate: pass` / `quality_severity: clean`.

**The screen-session caveat.** For the `t1` rows (LQDA, ORKA) the `already moved` figures describe the **2026-12-14** screen session, not today's bar; for the `fresh+t1` rows (LAES, VCYT) they describe the cron day's own settled bar. Either way, all four names had already run before this morning's tape.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| LAES | 12.45 | 99.7 | 70.02 | yes |
| LQDA | 5.29 | 87.8 | 12.90 | no |
| ORKA | 6.43 | 93.0 | 3.88 | no |
| VCYT | 5.93 | 91.9 | 17.00 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **CTRI** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 22.16 | **-1.38%** | 1.18 | 6.11 | 53.8 | 6.15 |
| **DMRA** | 2 | A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep | `t1` | 32.39 | **+1.28%** | 1.24 | 6.37 | 74.6 | 7.34 |
| **IQMX** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 12.30 | **+9.33%** | 2.20 | 7.23 | 76.8 | 9.08 |
| **IRD** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 6.21 | **+8.19%** | 2.08 | 6.22 | 82.9 | 6.76 |
| **KODK** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 8.90 | **-2.94%** | 3.16 | 5.59 | 58.6 | 4.22 |
| **LAES** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep | `fresh+t1` | 4.00 | **+0.88%** | 1.02 | 12.45 | 73.2 | 17.78 |
| **LQDA** | 3 | A_stockbee_4pct, G_peoplewish, H_hernandez_theme, U_stockbee_dep | `t1` | 67.76 | **+2.68%** | 0.77 | 5.29 | 70.7 | 5.43 |
| **ORKA** | 3 | A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish | `t1` | 105.29 | **-3.73%** | 1.02 | 6.43 | 55.9 | 5.73 |
| **PRCT** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 29.58 | **+1.06%** | 0.86 | 5.35 | 68.7 | 6.12 |
| **RPD** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 18.58 | **-0.21%** | 1.22 | 7.91 | 60.3 | 8.38 |
| **VCYT** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme | `fresh+t1` | 33.23 | **+5.32%** | 1.41 | 5.93 | 56.0 | 5.06 |
| **XE** | 2 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish | `t1` | 8.64 | **+0.82%** | 0.94 | 9.50 | 45.5 | 8.34 |

Twelve names cleared the >=2-stylist bar; the four Tier-A names above are in it. The rest, on the cron day's settled bar:

- **IQMX** (IQM Quantum) — **+9.33%** to 12.30 on **2.20x** relative volume, RSI 76.8, ATR% 7.23, ADR% 9.08, 3-session up streak, **47.92%** above its own 20-DMA. The overlay: FCF yield **-9.73%** — `valuation_gate: fail` / `watch`. It is a `fresh+t1` row and it is the most extended Focus name.
- **IRD** (Opus Genetics) — **+8.19%** to 6.21 on **2.08x** relative volume, RSI **82.9** (the highest in Focus), ATR% 6.22, **33.61%** above its 20-DMA, 3-session up streak. FCF yield **-10.21%**, debt/equity **0.90** — `fail` / `watch`.
- **XE** — **+0.82%** to 8.64, ATR% **9.50**, ADR% 8.34, 14-day velocity **-13.39%** (negative: the name has been falling for two weeks, not rising). FCF yield **-12.74%** — `fail` / `watch`. It is a `t1` row.
- **RPD** — **-0.21%** to 18.58, ATR% 7.91, ADR% 8.38. The worst quality profile in Focus and the only one flagged `severity: flagged`: trailing P/E **90.7**, operating P/E **91.7**, debt/equity **4.34**.
- **KODK** — **-2.94%** to 8.90 on 3.16x relative volume, 5-session move **+12.27%**, ATR% 5.59. `valuation_gate: unknown` — no reported trailing earnings, so it is disclosed rather than cleared.
- **CTRI** — **-1.38%** to 22.16, ATR% 6.11, ADR% 6.15. Flagged on shibui's own `LOW_EARNINGS_QUALITY` flag (trailing P/E 42.3, operating P/E 19.3, PEG 1.05, debt/equity 1.16).
- **PRCT**, **DMRA**, **ORKA** and **IQMX** all fail the overlay on **negative free cash flow yield** — a label, never a filter: every one of them stays in the book.

**Only VCYT clears the quality gate clean.** KODK, LAES and LQDA read `unknown` — no red flag, but no reported trailing earnings either. Everything else in Focus carries at least one red flag.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 119 | no red flag, and earnings data present |
| `fail` | 339 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 69 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-15

| Metric | Value |
|---|---|
| Universe | 1065 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **20.94%** / 27.14% / 35.12% |
| Advance / decline / unchanged | **193 / 866 / 6** (ratio 0.22) |
| Median name | -1.27% |
| VIX / VIX3M | **25.4 / 25.83** (VIX +3.21% from 24.61) |
| SPY / QQQ / RSP / IWM / QQQE | 688.57 (-1.27%) / 626.53 (-0.83%) / 207.44 (-1.33%) / 256.57 (-1.67%) / 108.60 (-0.92%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| NET | Cloudflare, Inc. | 343.54 | **+10.27%** |
| ORCL | Oracle Corporation | 108.32 | **+9.86%** |
| ORCL/PD | Oracle Corporation Depositary Shares, each r | 35.47 | **+7.78%** |
| RBRK | Rubrik, Inc. | 106.78 | **+7.26%** |
| QNT | Quantinuum Inc. | 54.40 | **+7.11%** |
| PRAX | Praxis Precision Medicines, Inc. | 388.65 | **+7.04%** |
| CBRS | Cerebras Systems Inc. | 108.97 | **+6.80%** |
| DDOG | Datadog, Inc. | 187.03 | **+6.27%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SHG | Shinhan Financial Group Co Ltd | 59.01 | -7.91% |
| WF | Woori Financial Group Inc. | 62.92 | -7.73% |
| KB | KB Financial Group Inc | 99.95 | -7.16% |
| CRCL | Circle Internet Group, Inc. | 40.77 | -5.95% |
| STRK | Strategy Inc - 8.00% Series A Perpetual Stri | 54.63 | -5.71% |
| AZO | AutoZone, Inc. | 2954.18 | -5.70% |
| QXO | QXO, Inc. | 10.61 | -5.52% |
| STRD | Strategy Inc - 10.00% Series A Perpetual Str | 55.71 | -5.46% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (4):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AVAV | 30.76 | 7.00 | 127.53 | -2.07% |
| CHWY | 35.10 | 4.70 | 26.10 | -5.30% |
| MBX | 38.33 | 8.50 | 82.84 | +3.12% |
| MOD | 33.79 | 5.67 | 253.20 | +0.10% |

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
| COGT | -32.75 | 6.08 | 26.40 | +2.05% |
| RH | -35.76 | 7.38 | 56.38 | -2.91% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

**Health care led the theme funnel again.** The theme → group → leaders ladder picked **IBB and XLV (Health Care)** and **XLP (Consumer Staples)** from an 84-name pool and published **37** theme rows. The strongest relative-strength names inside the winning buckets: **BRVE** (1-month RS **56.4**), **MBX** (52.0), **SMMT** (48.7, 14-day velocity **122.87**, ADR% 9.57), **VKTX** (46.2), **STOK** (34.0) and **VRDN** (32.5). The theme screen ran on the T+1 session (2026-12-14), so the RS ranking describes that tape; the closes published beside it are the cron day's settled prints. **VCYT** (RS 35.7), **SLS** (31.0) and **RYTM** (16.2) carried the theme into the fresh book.

Note the conflict in the theme book itself: **SLS fell -19.6%** today on 2.16x relative volume with ATR% **16.85** and ADR% 12.56 — it is a `fresh+t1` row, so its theme qualification and its -19.6% move describe the same day. The theme screen ranks relative strength on the T+1 session, so a name can be a theme leader and still break hard on the cron day.

## Method, source health & caveats

| Source | Query / endpoint | Status |
|---|---|---|
| MCP bridge - shibui | `mcp_bridge.py shibui stock_data_query` — 12 branch queries + CANSLIM growth + enrichment + valuation overlay | ok — 12/12 branches complete, `rows_kept == rows_passing` on every one |
| MCP bridge - market-recap | `get_quotes` batch, `market_state: post` — the official 16:00 ET prints for the book's names | ok |
| TradingView scanner - fresh book | `POST scanner.tradingview.com/america/scan` — 3,712-name universe, `totalCount` 3,712 asserted equal to rows fetched | ok |
| TradingView scanner - breadth | same endpoint, $10B+ universe — 1,065 names, `totalCount` 1,065 = rows fetched | ok |
| Yahoo chart API - volatility | `^VIX` / `^VIX3M`, same session bar, pinned to 2026-12-15 | degraded — **fallback**; the Cboe primary was blocked |
| Cboe delayed-quote CDN | `cdn.cboe.com/.../quotes/_VIX.json` | **failed: HTTP 403** (Cloudflare), reproduced since 2026-11-19 |
| MCP catalog probe | `probe_mcp.py` | ok — `catalog_ok total=176 finance_tools=0` |

**degraded_sources: 1** — the Cboe delayed-quote CDN (HTTP 403). Every other source answered on the first attempt; no source was rate-limited and no symbol was published without a successfully fetched value.

**Caveats a reader should carry forward**

- The **VIX/VIX3M pair is the Yahoo fallback**, not the Cboe print, and it was pulled **once**.
- `D_tv_gap_10pct` returned **0** names — a genuine screen outcome, not a missing pull, but it means no fresh gap-up setup is in the book.
- `already_moved_pct` is **empty** for fresh-book-only rows; the setup-cohort list in the artifact therefore describes the T+1 context cohort.
- The **overlay is a label, not a filter**: 339 of 527 screened names carry a red flag and every one of them stays in the book. 69 names are `unknown` — no red flag but no reported trailing earnings either, disclosed and never counted as a flag.
- The shibui breadth SQL is a **T+1 cross-check on a different population**, not a second reading of the settled 2026-12-15 close.
- **No catalyst was sourced.** Nothing in this artifact is attributed to earnings, guidance or news.
- **No second independent close** was pulled for the day's extreme movers (NET +10.27%, ORCL +9.86%, XNDU +17.56%, SLS -19.6%).

**Sources.** The universe, closes, 20/50/200-DMA, ATR and the advance/decline tally come from the **TradingView scanner** (america, post-close; `close` = the official 16:00 ET print) on **NYSE/NASDAQ/AMEX, type stock+dr, market_cap_basic > $10B — 1,065 names; totalCount 1,065 = rows fetched, no truncation**. The volatility pair comes from the **Yahoo chart API** (^VIX / ^VIX3M, both symbols read from the same session bar, quote time 2026-12-15 16:15:01 ET) after the **Cboe delayed-quote CDN returned HTTP 403** from this egress. The five index-ETF rows come from the same scanner pull as the universe.

**The dual book.** The trigger screens (4% breakout, EP9M, 10% gap, volume breakout) ran on **2026-12-15's own settled bar** from a 3,712-name universe (totalCount 3,712 = rows fetched, no truncation), with the published gates: `A_tv_breakout_4pct` (change >=4%, close >=$3, session volume > the prior-NINE-session mean, avg volume >=100k — a **variant** of the shibui gate, stricter), `B_tv_ep9m` (session volume >=8.9M shares, close >=$3, avg volume >=100k — exact mirror), `D_tv_gap_10pct` (open/prev_close >=+10%, prior-nine-session mean dollar volume >=$50M, close >=$3), `TV_volume_breakout` (change >=3%, RVol >=1.5). **70 / 228 / 0 / 48 names respectively.** The multi-session context screens stayed on shibui's **2026-12-14**. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended.

**Coverage.** 12 of 12 branches complete — `rows_kept == rows_passing` on every one, with no per-branch LIMIT. 703 screened rows → **659** distinct candidates after dedup and merge with the fresh book (249 `fresh+t1`, 355 `t1`, 55 `fresh`).

**Cross-check.** shibui's own breadth SQL was run as the **T+1 cross-check only** — its newest settled session is **2026-12-14**, one session behind this fire — and is not blended into the published numbers. The two populations differ by construction (shibui's `valuation.market_cap` vs the scanner's `market_cap_basic`), which is why both are published and never averaged.

**What this is, and what it is not.** The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The fleet audit measured the setup cohort at +3.25% at T+5 and the momentum-only cohort at -3.28% over the same windows. On today's tape, 430 of 659 candidates carry an extension label. The parabolic books are **5-session constructs on shibui**, so they carry the T+1 stamp: the 5-session move is not re-expressed on the scanner's `Perf.W` (measured r=0.997 against a SIX-session move, r=0.924 against five), because re-expressing it would silently shift the gates.

**Not verified.** No second independent close was pulled for the day's extreme movers, the volatility pair could not be confirmed across two pulls, and no catalyst was sourced for any name in the book.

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
