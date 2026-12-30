---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V2
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "18:30 ET (2026-12-30)"
cron_date: "2026-12-30"
screen_data_date: "2026-12-29 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-30 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-30 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 47.84}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
status: degraded
degraded_sources: 1
run_status: on_time
---

# Daily Screener Sweep — Wednesday 30 December 2026 (end-of-day, cron #09)

**DEGRADED 1 · US end-of-day screener sweep · Cboe VIX CDN 403, Yahoo chart fallback**

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-30's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-12-29**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **Day over day** (vs the 2026-12-29 sweep): Tier-A **5 → 4** — new **IONQ, OKTA, S**; dropped **CIFR, CRML, UUUU, YOU**; **USAR** still on.
- **Focus** 12 → 12: 11 new (ALLT, ARQQ, FEIM, IONQ, NGL, OKTA, QMCO, RPD, RXRX, S, UTI), 11 dropped (ALOY, ANT, API, BSP, CIFR, CRML, SNDK, UAMY, UUUU, WHR, YOU), 1 still on (USAR).
- **The one number:** **47.84%** of 1,087 large caps above their 20-DMA — down **11.24 pp** from 59.08% — with **227 advancing against 855 declining** (ratio 0.27, net −628) and the divergence widening to **−32.16 pp (NARROW)**.
- **The deviation that changes how to read it:** this is a **broad down tape**, and the book is long the day's winners — 3 of the 4 Tier-A names closed up 4.8–7.7% on a session where 79% of large caps fell, and the fourth (**USAR −8.43%**) is a row in the short book. The screens are a strength detector; on a 0.27 advance/decline tape that is a very different book than on a risk-on day.
- **Full table:** `master.csv` (578 candidates) · `tier-a.csv` · `focus.csv`.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 47.84% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 16.82 / VIX3M 19.12 = 0.8797) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at -0.58%) |
| `index_below_20sma` | **false** (4 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-32.2 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-30** — the cron day's settled bar | `A_tv_breakout_4pct` 33 · `B_tv_ep9m` 131 · `D_tv_gap_10pct` 0 · `TV_volume_breakout` 26 | 167 |
| **T+1** (cross-check) | **2026-12-29** — shibui's newest ingested session | 12 branches | 547 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 136 |
| `t1` | context screens only | 411 |
| `fresh` | trigger screens only | 31 |

## How to read this book — what each name had ALREADY done

The book is a **state detector**: a name is here because a screen fired on it, not because the move is still available. The two origin classes do NOT behave alike. Measured over 53 sessions (2026-09-16 → 2026-11-30), entered at the next session's open and scored against SPY over the identical window, in the master book the **setup** cohort returned +3.25% at T+5 (65.2% beat, t=+7.33, n=2,444) and the **momentum-only** cohort returned −3.28% (36.1% beat, t=−18.77, n=1,687). The predictor is how far the name had already moved on the screen session.

| origin class | names | what it means |
|---|---|---|
| `setup` | 220 | a SETUP screen fired (anticipation coil, EP9M, VCP, shoryuken) |
| `setup+momentum` | 90 | both a setup and a momentum screen fired |
| `momentum` | 156 | a MOMENTUM screen fired (4% break, 10% gap, 5-day gainer, volume breakout) |
| `other` | 112 | no classified origin |

**Already moved:** the median name in this book had already moved **-0.20%** on its screen session (mean -0.45%), and **53 of 518** were already up more than 4%. A name that has already run is the cohort that gave the move back. `origin_class` and `already_moved_pct` are published on every row of `tier-a.csv`, `focus.csv` and `master.csv`, so the split can be read without re-deriving it.

**The setup cohort in the FOCUS book** (a setup screen fired; least-run first): `XRPN` (-9.8% already moved), `PURR` (-8.5% already moved), `AGLT` (-7.2% already moved), `UUUU` (-6.3% already moved), `CIFR` (-5.9% already moved), `MU` (-4.5% already moved), `CLSK` (-4.5% already moved), `MARA` (-4.2% already moved), `BMNR` (-4.1% already moved), `JOBY` (-3.4% already moved), `UEC` (-3.4% already moved), `TTD` (-3.0% already moved), `NBIS` (-2.9% already moved), `SKYD` (-2.7% already moved), `NUAI` (-2.6% already moved), `ANT` (-2.5% already moved), `CRWV` (-2.3% already moved), `AUR` (-2.3% already moved), `NVTS` (-2.0% already moved), `WULF` (-1.9% already moved), `UAMY` (-1.9% already moved), `RIOT` (-1.9% already moved), `APLD` (-1.9% already moved), `SMR` (-1.6% already moved), `MSTR` (-1.6% already moved), `AMD` (-1.5% already moved), `SMCI` (-1.5% already moved), `MRVL` (-1.4% already moved), `SNDK` (-1.4% already moved), `AXGN` (-1.2% already moved), `RKLB` (-1.0% already moved), `BB` (-0.7% already moved), `ASST` (-0.2% already moved), `RDW` (-0.2% already moved), `ASTS` (-0.1% already moved), `FSLY` (-0.1% already moved), `ARGX` (+0.1% already moved), `JBS` (+0.5% already moved), `AMC` (+0.5% already moved), `CVLT` (+0.6% already moved), `JBLU` (+0.6% already moved), `SAIL` (+0.6% already moved), `RIVN` (+0.7% already moved), `CLF` (+0.8% already moved), `ONDS` (+0.8% already moved), `PLTR` (+0.8% already moved), `NET` (+0.9% already moved), `IREN` (+1.1% already moved), `ONC` (+1.2% already moved), `LUMN` (+1.6% already moved), `MP` (+1.6% already moved), `QLYS` (+1.8% already moved), `UAA` (+2.4% already moved), `AVPT` (+2.4% already moved), `XE` (+2.5% already moved), `TENB` (+2.7% already moved), `NTSK` (+2.8% already moved), `QBTS` (+3.1% already moved), `RGTI` (+3.2% already moved), `RBRK` (+4.0% already moved), `MITK` (+4.6% already moved), `OKTA` (+5.0% already moved), `USAR` (+5.0% already moved), `S` (+5.0% already moved), `ALLT` (+5.6% already moved), `RPD` (+5.7% already moved), `RXRX` (+5.9% already moved), `ARQQ` (+6.1% already moved), `IONQ` (+8.4% already moved), `CRML` (+19.1% already moved), `CGNT`, `NABL`, `OSPN`, `PBT`, `UA`. These are the names the November audit found that still had move left; the momentum cohort of the same books gave the move back.

**Signal dates.** The FRESH book is the cron day's settled bar; the T+1 cross-check is shibui's newest ingested session (`data_date` on every row). A row whose `data_date` is older than that is CARRIED, and carried names measured −6.79% at T+5 against −2.06% for fresh ones — treat a carried row as stale, not as a signal.

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 44 | 44 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 120 | 120 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 39 | 39 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 69 | 69 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 62 | 62 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 0 | 0 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 0 | 0 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 3 | 3 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 176 | 176 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 89 | 89 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 27 | 27 | complete |

Total screened rows **630** across the 12 branches → **578 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (4 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **IONQ** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout | `fresh+t1` | 33.92 | **+5.83%** | 8.71 | 3.22 | — | EXTENDED |
| **OKTA** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 254.05 | **+4.76%** | 6.13 | 8.52 | — | EXTENDED |
| **S** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, TV_volume_breakout | `fresh+t1` | 39.41 | **+7.74%** | 4.87 | — | — | EXTENDED |
| **USAR** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 6.63 | **-8.43%** | 11.53 | 13.57 | 39.23 | EXTENDED |

### What Tier-A is saying

**S** (+7.74% to 39.41 on 33.1M shares) is the book's loudest name and the cleanest: 3 stylists, **RSI 82.31**, 20.71% above its 20-DMA and a 5-session up streak. Its overlay is `valuation_gate: unknown` — no trailing P/E (disclosed, not a red flag), price/sales 11.03, debt/equity 1.19 — so it is the one Tier-A name with no red flag at all, and also the most overbought.
**IONQ** (+5.83% to 33.92 on 64.6M shares) has the most stylist agreement (4) and the worst quality reading in the book: trailing P/E 47.8 but **FCF yield −5.6%** and shibui's own `LOW_EARNINGS_QUALITY` flag, `valuation_gate: fail`. ATR 8.55 (99.2nd percentile vs the $10B+ sub-universe) is the only extension it trips.
**OKTA** (+4.76% to 254.05 on 5.8M shares) is the most expensive name on the list — trailing P/E **113.4**, operating P/E **135.9**, PEG **9.14** — three red flags, `valuation_gate: fail`, and it is 15.69% above its 20-DMA on a 3-session up streak.
**USAR** (−8.43% to 6.63 on 70.2M shares) is the book's reversal print: it cleared 3 stylists and closed **down 8.43%** on the trigger day after a **+39.23%** five-session move, with ATR 12.19 (100.0th percentile), ADR 11.53% and **FCF yield −26.1%**. It is also a row in today's short book and it dropped out of Tier-A's extended/fresh split for the same reason.
**The honest summary:** Tier-A is **0 fresh / 4 extended**, and one of the four (USAR) closed down more than 8% on the day the screens fired — the same shape the book has carried for weeks: these are names that already ran, not names about to.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 4 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| IONQ | 8.55 | 99.2 | 7.26 | no |
| OKTA | 5.30 | 94.4 | 15.69 | yes |
| S | 4.58 | 91.3 | 20.71 | yes |
| USAR | 12.19 | 100.0 | 6.30 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ALLT** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 10.90 | **+9.66%** | 3.24 | 3.89 | 77.1 | 3.76 |
| **ARQQ** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs | `fresh+t1` | 22.73 | **+17.89%** | 1.37 | 12.42 | 60.6 | 15.92 |
| **FEIM** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 96.29 | **-2.23%** | 0.63 | 5.79 | 64.6 | 5.94 |
| **IONQ** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout | `fresh+t1` | 33.92 | **+5.83%** | 2.22 | 8.55 | 56.4 | 8.71 |
| **NGL** | 2 | A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep | `t1` | 16.89 | **-2.31%** | 1.67 | 4.75 | 64.2 | 4.83 |
| **OKTA** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep | `fresh+t1` | 254.05 | **+4.76%** | 2.32 | 5.30 | 69.9 | 6.13 |
| **QMCO** | 2 | A_stockbee_4pct, C_qullamaggie_rs, U_stockbee_dep | `t1` | 22.96 | **+3.89%** | 1.35 | 7.68 | 71.0 | 9.29 |
| **RPD** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, U_stockbee_dep | `fresh+t1` | 23.90 | **+5.01%** | 1.03 | 6.31 | 72.4 | 7.65 |
| **RXRX** | 2 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish | `t1` | 2.93 | **-3.30%** | 0.77 | 7.87 | 46.9 | 6.81 |
| **S** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, TV_volume_breakout | `fresh+t1` | 39.41 | **+7.74%** | 3.53 | 4.58 | 82.3 | 4.87 |
| **USAR** | 3 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 6.63 | **-8.43%** | 0.97 | 12.19 | 50.3 | 11.53 |
| **UTI** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 27.76 | **-3.58%** | 0.84 | 5.43 | 66.5 | 5.58 |

Twelve names published, and the **Focus cap binds before the Tier-A filter**: 111 candidates cleared ≥2 stylists and 17 cleared ≥3, but Focus is capped at 12 and Tier-A is derived from Focus — so **13 three-stylist names never reach the Tier-A test** (APP, ASST, BB, CMBT, CRML, FFIV, LUMN, NET, NTSK, RBRK, SMMT, TENB, TXG). They are all still in `master.csv`. **ASST** is the one to note — it is today's short-book row (+27.34% over five sessions) *and* a ≥3-stylist name, and the Focus cap is the only reason it is not in Tier-A.
The book splits on the session it came from: 7 of 12 carry today's settled bar (`fresh+t1` — ALLT, ARQQ, IONQ, OKTA, RPD, S, USAR) and 5 are T+1-only (FEIM, NGL, QMCO, RXRX, UTI) — of which **QMCO closed +3.89%** and **RXRX −3.30%** on the cron day, so their screen readings are already stale.
Only **NGL** is unextended; the other 11 trip at least one extension rule. The two hottest are **ARQQ** (+17.89%, ATR 12.42, `valuation_gate: unknown` — no reported earnings) and **RPD** (+5.01%, 23.43% above its 20-DMA, flagged on trailing P/E, operating P/E and debt/equity).
**RXRX** is the book's one pullback rather than a breakout: −3.30% on the day, 2.88% *below* its 20-DMA, RSI 46.9, negative FCF yield — and it is T+1-only, so its screen reading predates today's drop.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 79 | no red flag, and earnings data present |
| `fail` | 331 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 83 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-30

| Metric | Value |
|---|---|
| Universe | 1087 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **47.84%** / 40.94% / 43.33% |
| Advance / decline / unchanged | **227 / 855 / 5** (ratio 0.27) |
| Median name | -0.77% |
| VIX / VIX3M | **16.82 / 19.12** (VIX +8.17% from 15.55) |
| SPY / QQQ / RSP / IWM / QQQE | 729.61 (-0.90%) / 669.63 (-0.75%) / 215.38 (-0.92%) / 262.45 (-1.55%) / 114.11 (-0.72%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| RBRK | Rubrik, Inc. | 164.62 | **+10.17%** |
| NTSK | Netskope, Inc. | 44.88 | **+8.17%** |
| S | SentinelOne, Inc. | 39.41 | **+7.74%** |
| IONQ | IonQ, Inc. | 33.92 | **+5.83%** |
| NET | Cloudflare, Inc. | 417.01 | **+4.90%** |
| OKTA | Okta, Inc. | 254.05 | **+4.76%** |
| GEN | Gen Digital Inc. | 34.86 | **+4.59%** |
| JBS | JBS N.V. | 14.27 | **+4.54%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| SKYD | Skydance Corporation | 8.13 | -6.34% |
| QXO | QXO, Inc. | 10.21 | -5.02% |
| ASTS | AST SpaceMobile, Inc. | 25.19 | -4.84% |
| CRWV | CoreWeave, Inc. | 53.82 | -4.68% |
| FLUT | Flutter Entertainment plc | 71.16 | -4.26% |
| LEN | Lennar Corporation | 60.63 | -4.20% |
| CBRS | Cerebras Systems Inc. | 114.18 | -4.02% |
| RKT | Rocket Companies, Inc. | 14.61 | -4.01% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (3):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ASST | 27.34 | 8.67 | 11.86 | -0.92% |
| CRML | 65.87 | 13.39 | 3.63 | -13.16% |
| USAR | 39.23 | 11.53 | 6.63 | -8.43% |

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
| LAES | -29.83 | 17.64 | 1.93 | -6.76% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

Hernandez's theme → group → leaders funnel picked two groups, **Energy** (XLE) and **Health Care** (IBB, XLV), from a 150-name theme pool down to 27 published theme rows. The Energy leg has industry support behind it (Oil & Gas Pipelines 93.8% above their 20-DMA, Integrated Oil 72.7%, Oil & Gas Production 60.0%), while the Health Care leg is split — Biotechnology 31.2% against Managed Health Care 83.3% and Medical Specialties 58.1% — so it is the strong half of a weak sector, not a broad one.
The multi-stylist names inside the theme book are **CMBT, SMMT and TXG** (3 stylists each) plus ARGX, DHT, DMRA, RLAY, SNDA, VCYT and XERS on 2. **CMBT, SMMT and TXG** sit behind the Focus cap described above, so none of them reaches Focus or Tier-A; **NGL** is the one theme name that made the Focus book.

## Method, source health & caveats

| Source | Endpoint / query | Status |
|---|---|---|
| TradingView scanner | `POST /america/scan` — fresh book + settled-close breadth | ok — 3,733 names, `totalCount` matched, no truncation |
| shibui (MCP bridge) | 12 branch queries + enrichment + CANSLIM + overlay | ok — 12/12 branches complete |
| MCP bridge `market-recap` | `get_quotes` — book quotes, official 16:00 ET close | ok — `market_state: post` |
| Yahoo chart API | `^VIX` / `^VIX3M`, one session bar | ok — used as the **fallback** |
| Cboe delayed-quote CDN | VIX / VIX3M primary | **failed: HTTP 403** (Cloudflare) — fell through to Yahoo; both symbols read from the same bar |
| MCP catalog probe | `probe_mcp.py` | ok — `catalog_ok total=178 finance_tools=0` (no finance MCP registered; the bridge is the path) |

**One degraded source:** the Cboe delayed-quote CDN. The VIX/VIX3M pair (16.82 / 19.12) comes from the Yahoo chart API instead — the pipeline's documented fallback — with both symbols read from the same session bar and quoted as one pair everywhere in this artifact. No other source failed and no data was missing from the book.

**Session and universe.** Every number in this artifact describes the **2026-12-30 settled close** (the 16:00 ET print). The breadth universe is NYSE/NASDAQ/AMEX, type stock+dr, market cap > $10B — **1,087 names**, `totalCount` equal to rows fetched, no truncation. The screen universe is a different population (3,733 names, market cap > $300M) and the shibui context screens sit one session back (2026-12-29 — shibui is T+1); the two are never blended.
**Coverage.** 12 shibui branches, each its own uncapped query, paged until the rows collected equalled `rows_passing` — **rows_kept == rows_passing on all 12** (630 rows → 578 distinct candidates). The four fresh-book branches are complete too (33 / 131 / 0 / 26) against a 3,733-name universe.
**The Focus cap binds before the Tier-A filter.** 111 candidates cleared ≥2 stylists and 17 cleared ≥3; the Focus book is capped at 12 and Tier-A is derived from Focus, so **13 three-stylist names never reach Tier-A** (APP, ASST, BB, CMBT, CRML, FFIV, LUMN, NET, NTSK, RBRK, SMMT, TENB, TXG) — all published in `master.csv`. Tier-A itself was not truncated (`tier_a_pool: 4`).
**Quality overlay.** 493 symbols were overlaid: 331 carry at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags), 79 pass, and 83 are `unknown` — no red flag but no reported trailing earnings either. A missing value is disclosed, never counted as a flag.
**What is not verified.** No catalyst was sourced for any name: the screens are state detectors and publish what fired, not why. The volatility pair came from a fallback source (see source health). The tier lists follow the suite's published thresholds (Focus ≥2 stylists, cap 12; Tier-A ≥3 stylists, cap 8). The long-reversal book has one row (**LAES**) and it is T+1-only, so its reading predates today's −6.76% close.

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
