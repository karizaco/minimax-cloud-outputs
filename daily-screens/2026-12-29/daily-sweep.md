---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "18:30 ET (2026-12-29)"
cron_date: "2026-12-29"
screen_data_date: "2026-12-28 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-29 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-29 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 59.08}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
status: degraded
degraded_sources: 1
run_status: on_time
---

# Daily Screener Sweep — Tuesday 29 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-29's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-28**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Day over day** (vs the 2026-12-28 sweep): Tier-A **4 → 5** — new **CIFR, CRML, UUUU, YOU**; dropped **AGLT, ONDS, SNDK**; **USAR** still on.
- **Focus** 12 → 12: 9 new (ALOY, API, BSP, CIFR, CRML, UAMY, UUUU, WHR, YOU), 8 dropped (AGLT, CMRC, GLXY, IREN, MSTR, NVDA, QMCO, XIFR), 3 still on (ANT, SNDK, USAR).
- **The one number:** **59.08%** of 1,090 large caps above their 20-DMA (down 2.18 pp from 61.26%) — but **419 advancing vs 646 declining**, so the index is carried by a narrow group (−20.92 pp divergence, NARROW).
- **The deviation that changes how to read it:** Tier-A is **0 fresh / 5 extended**, and 2 of the 5 (CIFR −5.91%, UUUU −6.30%) closed LOWER on the trigger day — the screens fired on reversal days, not on breakouts.
- **Full table:** `master.csv` (601 candidates) · `tier-a.csv` · `focus.csv`.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 59.08% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 15.55 / VIX3M 18.45 = 0.8428) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +0.37%) |
| `index_below_20sma` | **false** (4 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-20.9 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-29** — the cron day's settled bar | `A_tv_breakout_4pct` 30 · `B_tv_ep9m` 126 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 23 | 161 |
| **T+1** (cross-check) | **2026-12-28** — shibui's newest ingested session | 12 branches | 573 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 133 |
| `t1` | context screens only | 440 |
| `fresh` | trigger screens only | 28 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 167 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 91 | both a setup and a momentum screen fired |
| `momentum` | 155 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 188 | no classified origin |

**Already moved:** the median name in this book had already moved **+0.28%** on its screen session (mean +0.41%), and **1 of 36** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `CRWV` (+1.3% already moved), `SKYD` (+1.7% already moved), `CORZ` (+1.8% already moved), `CRML` (+19.4% already moved), `ALOY`, `AMC`, `AMD`, `ANT`, `API`, `APLD`, `ARGX`, `ASST`, `ASTS`, `AUR`, `BB`, `BEP`, `BMNR`, `BWLP`, `CHWY`, `CIFR`, `CLF`, `CLSK`, `CMBT`, `DHT`, `ECO`, `FEIM`, `GNK`, `INSW`, `IONQ`, `IREN`, `JBLU`, `JOBY`, `LUMN`, `MARA`, `MP`, `MRVL`, `MSTR`, `MU`, `NBIS`, `NGL`, `NLST`, `NMM`, `NTSK`, `NUAI`, `NVTS`, `OKTA`, `ONC`, `ONDS`, `PANL`, `PLTR`, `PURR`, `QBTS`, `QMCO`, `RBLX`, `RDW`, `RGTI`, `RIOT`, `RIVN`, `RKLB`, `RXRX`, `S`, `SMCI`, `SMR`, `SNDK`, `TTD`, `U`, `UAA`, `UAMY`, `UEC`, `USAR`, `UTI`, `UUUU`, `WULF`, `XE`, `XOM`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 33 | 33 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 114 | 114 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 27 | 27 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 84 | 84 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 84 | 84 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 1 | 1 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 0 | 0 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 3 | 3 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 2 | 2 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 186 | 186 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 57 | 57 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 33 | 33 | complete |

Total screened rows **624** across the 12 branches → **601 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (5 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **CIFR** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 6.85 | **-5.91%** | 11.02 | 7.06 | — | EXTENDED |
| **CRML** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 4.18 | **+19.09%** | 12.87 | 47.48 | 48.73 | EXTENDED |
| **USAR** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 7.24 | **+5.00%** | 11.17 | 2.91 | 35.46 | EXTENDED |
| **UUUU** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 6.69 | **-6.30%** | 7.42 | 27.05 | — | EXTENDED |
| **YOU** | 3 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep, jeff_sun_canslim | `t1` | 59.76 | **+2.82%** | 6.04 | 2.54 | — | EXTENDED |

### What Tier-A is saying

**CRML** (4 stylists, +19.09% to 4.18 on 90.1M shares) is the book's loudest name — and it is also a row in today's **short book** (+48.73% over five sessions), sitting **+52.04% above its 20-DMA** with ATR 12.16%. The trigger fired; the state is post-parabolic.
**USAR** (+5.00% to 7.24 on 150.3M shares) is the same shape: +35.46% over five sessions, **8 consecutive up sessions**, and the second row in the short book. Its 14-day velocity is only 2.91, so the crowding is recent rather than chronic.
**CIFR** (−5.91% to 6.85) and **UUUU** (−6.30% to 6.69) are the other end: both cleared ≥3 stylists, and both closed down more than 5% on the trigger day — the first reversal print is already in the price. CIFR carries the book's worst quality reading (FCF yield −1.00%, debt/equity 9.36, `valuation_gate: fail`).
**YOU** is the one name with a clean overlay — trailing P/E 45.5, PEG 1.64, FCF yield +5.83%, `valuation_gate: pass` — but it is a **T+1-only** name (screen session 2026-12-28, +2.82% on the cron day), so no trigger screen fired on today's bar.
**The honest summary:** 0 of 5 names in Tier-A is unextended, and 2 of the 5 are the same names the short book is shorting. Tier-A today is a list of what has already run, not a list of what is about to.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 5 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| CIFR | 12.00 | 100.0 | -1.94 | no |
| CRML | 12.16 | 100.0 | 52.04 | yes |
| USAR | 11.25 | 100.0 | 15.47 | yes |
| UUUU | 8.29 | 99.0 | 12.61 | no |
| YOU | 5.57 | 94.9 | 8.35 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ALOY** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 5.34 | **+5.74%** | 1.67 | 10.74 | 61.8 | 10.56 |
| **ANT** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 150.34 | **-2.48%** | 0.58 | 7.97 | 65.3 | 8.26 |
| **API** | 2 | A_stockbee_4pct, V_peoplewish_shoryuken | `t1` | 3.88 | **-4.32%** | 0.92 | 6.96 | 53.7 | 6.29 |
| **BSP** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 42.64 | **-0.87%** | 0.87 | 6.04 | 51.9 | 5.38 |
| **CIFR** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 6.85 | **-5.91%** | 0.91 | 12.00 | 47.9 | 11.02 |
| **CRML** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 4.18 | **+19.09%** | 3.06 | 12.16 | 63.6 | 12.87 |
| **SNDK** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 86.52 | **-1.35%** | 0.75 | 9.69 | 41.9 | 7.38 |
| **UAMY** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, U_stockbee_dep | `fresh+t1` | 3.06 | **-1.92%** | 1.14 | 10.50 | 61.5 | 10.37 |
| **USAR** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 7.24 | **+5.00%** | 2.40 | 11.25 | 55.8 | 11.17 |
| **UUUU** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish | `fresh+t1` | 6.69 | **-6.30%** | 1.23 | 8.29 | 56.8 | 7.42 |
| **WHR** | 2 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep | `t1` | 20.47 | **-9.46%** | 0.80 | 7.23 | 37.0 | 6.14 |
| **YOU** | 3 | A_stockbee_4pct, G_peoplewish, U_stockbee_dep, jeff_sun_canslim | `t1` | 59.76 | **+2.82%** | 1.84 | 5.57 | 61.2 | 6.04 |

Twelve names published, and the **Focus cap binds before the Tier-A filter**: 123 candidates cleared ≥2 stylists and 23 cleared ≥3, but the Focus book is capped at 12 and Tier-A is derived from Focus — so 18 three-stylist names (ASST, BB, CDNA, CMBT, CRWV, DHT, FEIM, IONQ, LSCC, LUMN, NTSK, ONDS, RGTI, RXRX, SEI, SMMT, TRMD, TXG) never reach the Tier-A test. They are all still in `master.csv`; they are simply not in the tier lists. **ASST** is the one to note — it is today's short-book row *and* a ≥3-stylist name, and the Focus cap is the only reason it is not in Tier-A.
The book splits cleanly on the session it came from: 9 of 12 carry today's settled bar (`fresh+t1`), and 3 are T+1-only (API, BSP, WHR) — of which **WHR closed −9.46%** on the cron day, so its screen reading is already stale.
Two names on the book are extended *and* quality-flagged with a negative FCF yield: **ALOY** (+5.74%, price/sales 136.5) and **UAMY** (−1.92%, +28.71% above its 20-DMA). **SNDK** is the book's one clean quality read (P/E 5.29, FCF yield +16.9%, `valuation_gate: pass`) and it is also the only name sitting below its 20-DMA (−4.34%, RSI 41.9) — a pullback, not a breakout.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 87 | no red flag, and earnings data present |
| `fail` | 322 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 66 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-29

| Metric | Value |
|---|---|
| Universe | 1090 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **59.08%** / 46.70% / 45.32% |
| Advance / decline / unchanged | **419 / 646 / 24** (ratio 0.65) |
| Median name | -0.17% |
| VIX / VIX3M | **15.55 / 18.45** (VIX +0.78% from 15.43) |
| SPY / QQQ / RSP / IWM / QQQE | 736.27 (-0.31%) / 674.72 (-0.58%) / 217.38 (-0.16%) / 266.58 (-0.24%) / 114.94 (-0.61%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| IONQ | IonQ, Inc. | 32.05 | **+8.39%** |
| BEP | Brookfield Renewable Partners Inc. | 37.07 | **+6.92%** |
| MRNA | Moderna, Inc. | 251.00 | **+6.89%** |
| S | SentinelOne, Inc. | 36.58 | **+5.02%** |
| OKTA | Okta, Inc. | 242.50 | **+4.99%** |
| FRO | Frontline Plc | 54.23 | **+4.11%** |
| AKAM | Akamai Technologies, Inc. | 122.00 | **+4.02%** |
| RBRK | Rubrik, Inc. | 149.42 | **+3.96%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| ALAB | Astera Labs, Inc. | 197.75 | -5.31% |
| SITM | SiTime Corporation | 149.89 | -5.22% |
| MU | Micron Technology, Inc. | 712.35 | -4.54% |
| CDE | Coeur Mining, Inc. | 11.63 | -4.52% |
| CBRS | Cerebras Systems Inc. | 118.96 | -4.49% |
| FRHC | Freedom Holding Corp. | 178.32 | -4.32% |
| CHYM | Chime Financial, Inc. | 32.25 | -4.19% |
| CRDO | Credo Technology Group Holding Ltd | 89.53 | -4.08% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (3):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ASST | 27.61 | 8.69 | 11.97 | -0.21% |
| CRML | 48.73 | 12.87 | 4.18 | +19.09% |
| USAR | 35.46 | 11.17 | 7.24 | +5.00% |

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
| LAES | -32.82 | 17.94 | 2.07 | -5.48% |
| VKTX | -26.87 | 6.70 | 28.20 | -0.56% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

Hernandez's theme → group → leaders funnel picked two groups, **Energy** (XLE) and **Health Care** (IBB, XLV), from a 171-name theme pool down to 33 published theme rows. Energy's leadership is visible in the industry table — Oil & Gas Pipelines 93.8% above their 20-DMA, Integrated Oil 86.4%, Oil Refining 100% — while the Health Care leg is split (Biotechnology 37.5% above its 20-DMA against Managed Health Care 100%), so the group read is the strong half of a weak sector rather than a broad one.
The multi-stylist names inside the theme book are **CMBT, DHT, SEI, TRMD and TXG** (3 stylists each) — and all five sit behind the Focus cap described above, so none of them reaches Focus or Tier-A.

## Method, source health & caveats

| Source | Endpoint / query | Status |
|---|---|---|
| TradingView scanner | `POST /america/scan` — fresh book + settled-close breadth | ok — 3,731 names, `totalCount` matched, no truncation |
| shibui (MCP bridge) | 12 branch queries + enrichment + CANSLIM + overlay | ok — 12/12 branches complete |
| MCP bridge `market-recap` | `get_quotes` — book quotes, official 16:00 ET close | ok — `market_state: post` |
| Yahoo chart API | `^VIX` / `^VIX3M`, one session bar | ok — used as the **fallback** |
| Cboe delayed-quote CDN | VIX / VIX3M primary | **failed: HTTP 403** (Cloudflare) — fell through to Yahoo; both symbols read from the same bar |
| MCP catalog probe | `probe_mcp.py` | ok — `catalog_ok total=178 finance_tools=0` (no finance MCP registered; the bridge is the path) |

**One degraded source:** the Cboe delayed-quote CDN. The VIX/VIX3M pair (15.55 / 18.45) comes from the Yahoo chart API instead — the pipeline's documented fallback — with both symbols read from the same session bar and quoted as one pair everywhere in this artifact. No other source failed and no data was missing from the book.

**Session and universe.** Every number in this artifact describes the **2026-12-29 settled close** (the 16:00 ET print). The breadth universe is NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B — **1,090 names**, `totalCount` equal to rows fetched, no truncation. The screen universe is a different population (3,731 names, market cap > $300M) and the shibui context screens sit one session back (2026-12-28 — shibui is T+1); the two are never blended.
**Coverage.** 12 shibui branches, each its own uncapped query, paged until the rows collected equalled `rows_passing` — **rows_kept == rows_passing on all 12** (624 rows → 601 distinct candidates). The four fresh-book branches are complete too (30 / 126 / 0 / 23). `A_tv_breakout_4pct` returned exactly 30, a number that equals a historical cap value; with no inner LIMIT and rows_kept == rows_passing that is a true passing count, not a truncation.
**The Focus cap binds before the Tier-A filter.** 123 candidates cleared ≥2 stylists and 23 cleared ≥3; the Focus book is capped at 12 and Tier-A is derived from Focus, so **18 three-stylist names never reach Tier-A** (ASST, BB, CDNA, CMBT, CRWV, DHT, FEIM, IONQ, LSCC, LUMN, NTSK, ONDS, RGTI, RXRX, SEI, SMMT, TRMD, TXG) — all published in `master.csv`. Tier-A itself was not truncated (`tier_a_pool: 5`).
**Quality overlay.** 475 symbols were overlaid: 322 carry at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags), 87 pass, and 66 are `unknown` — no red flag but no reported trailing earnings either. A missing value is disclosed, never counted as a flag.
**What is not verified.** No catalyst was sourced for any name: the screens are state detectors and publish what fired, not why. The volatility pair came from a fallback source (see source health). The tier lists follow the suite's published thresholds (Focus ≥2 stylists, cap 12; Tier-A ≥3 stylists, cap 8).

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
