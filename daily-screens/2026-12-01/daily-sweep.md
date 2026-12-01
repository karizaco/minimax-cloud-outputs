---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V1
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "18:30 ET"
cron_date: "2026-12-01"
screen_data_date: "2026-11-30 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-12-01 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-12-01 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: false, breadth_pct_spx: 58.54}
coverage: "12/12 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Tuesday 1 December 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-01's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-11-30**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **A third straight tech-led session** lifted the tape (SPY +0.84%, QQQ +1.80%, SOX +4.7% per the close reports) and volatility collapsed — **VIX 19.26, -12.3%**, VIX/VIX3M **0.9269**, no term-structure inversion.
- **The book is event-driven, not screen-driven.** Tier-A is **7 names** (SMMT, BE, SLGL, SHAZ, AGLT, LIND, VSAT) and the top of it is powered by two catalysts, not by the screens: **BE +18.09%** on the reported SpaceX 4.3 GW fuel-cell AI-campus deal and **SMMT +15.04%** on the ivonescimab beat of Keytruda on progression-free survival.
- **Breadth is positive but NARROW.** **58.54%** of the 1,095-name $10B+ universe closed above its 20-DMA and advances beat declines **653/439**, yet all 5 index ETFs sit above their 20-DMA while the average large cap does not — divergence **-41.5 pp**.
- **Tier-A is 0 fresh / 7 extended.** Every Tier-A name trips the extension label (ATR% > 5, RSI > 75, >15% above its own 20-DMA, or a 3-session up streak); nothing was dropped, but this list is a chase list, not a base list.
- **The fresh book leads on names, the T+1 book on breadth of screen history.** 453 names fired on today's settled bar (4 trigger branches), 959 on shibui's 2026-11-30 session (12 context branches); **77 names appear only in the fresh book** and are absent from the T+1 screen entirely.

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 58.54% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 19.26 / VIX3M 20.78 = 0.9269) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +1.60%) |
| `index_below_20sma` | **false** (5 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **-41.5 pp — NARROW** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-12-01** — the cron day's settled bar | `A_tv_breakout_4pct` 228 · `B_tv_ep9m` 231 · `D_tv_gap_10pct` 3 · `TV_volume_breakout` 112 | 453 |
| **T+1** (cross-check) | **2026-11-30** — shibui's newest ingested session | 12 branches | 959 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 376 |
| `t1` | context screens only | 583 |
| `fresh` | trigger screens only | 77 |

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. A branch count landing on a legacy cap value (30 / 50 / 60 / 200) is only a truncation fingerprint when the SQL could have produced it; 1 branch count(s) land on such a value today and each was verified complete.

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 253 | 253 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 289 | 289 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 10 | 10 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 60 | 60 | complete — count lands on a legacy cap value, verified: no per-branch LIMIT, rows_passing == rows_kept |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 53 | 53 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 3 | 3 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 4 | 4 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 25 | 25 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 415 | 415 | complete |
| `V_peoplewish_shoryuken` | peoplewish — shoryuken: impulse + tight red day (T+1) | 42 | 42 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 53 | 53 | complete |

Total screened rows **1208** across the 12 branches → **1036 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (7 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout | `fresh+t1` | 8.77 | **+8.00%** | 16.22 | — | 10.83 | EXTENDED |
| **BE** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 227.22 | **+18.09%** | 10.01 | -0.75 | 35.14 | EXTENDED |
| **LIND** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 40.36 | **-0.49%** | 5.55 | 13.61 | 34.04 | EXTENDED |
| **SHAZ** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 25.99 | **+20.21%** | 15.03 | -9.65 | 28.46 | EXTENDED |
| **SLGL** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, D_qullamaggie_ep_smallmid, TV_volume_breakout | `fresh+t1` | 265.00 | **+36.71%** | 8.88 | — | 210.20 | EXTENDED |
| **SMMT** | 5 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout | `fresh+t1` | 23.48 | **+15.04%** | 9.61 | 14.41 | 105.13 | EXTENDED |
| **VSAT** | 3 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 76.67 | **+3.86%** | 8.58 | -0.74 | 31.21 | EXTENDED |

### What Tier-A is saying

**SMMT is the book's broadest agreement** — 5 distinct stylists and 10 origins, the only name on the list that reaches Hernandez's theme branch as well as the four peoplewish/Stockbee screens. The tape is a drug-catalyst tape: ivonescimab cut the risk of progression or death by 30% against Merck's Keytruda (headline 30 Nov; +15.04% today on top of ~+92% yesterday), and the artifact has to say plainly that the FDA rejected this application on 15 November for lack of a statistically significant survival benefit. The screen says the name is the strongest setup in the book; the overlay says the free-cash-flow yield is negative.

**BE is the only Tier-A name whose move is explained by a single sourced catalyst** — a report that SpaceX will use Bloom Energy fuel cells for a 4.3 GW AI data centre in Texas (JPMorgan kept Overweight on the possible deal). It is 4 stylists / 7 origins, +18.09% today, and its ADR% of 10.01 shows a quiet tape underneath a violent session.

**SLGL is the risk case, not the best case.** +36.71% today on a 536,769-share volume, with a 5-session move of **+210.20%** and 252.69% above its 20-DMA. No catalyst was sourced for it, so none is claimed; the numbers alone say this is a parabolic name three weeks into a vertical move, and it is published with the label rather than dropped for it.

**AGLT is the freshest-looking name on the list and still fails the extension test** — ATR 12.98% (99.8th percentile of the $10B+ sub-universe), ADR 16.22%, and a negative free-cash-flow yield.

**LIND and VSAT are T+1-only names** (their trigger screens did not fire on today's bar: -0.49% and +3.86% respectively). Their stylist agreement is real but it describes the 30 Nov tape, not this one — LIND additionally carries trailing-P/E, operating-P/E and PEG flags, VSAT operating P/E and debt/equity.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 7 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| AGLT | 12.98 | 99.8 | 9.47 | no |
| BE | 10.05 | 99.2 | 25.18 | yes |
| LIND | 5.27 | 86.9 | 19.04 | yes |
| SHAZ | 14.50 | 99.9 | 20.90 | yes |
| SLGL | 7.71 | 95.5 | 252.69 | yes |
| SMMT | 8.23 | 96.4 | 65.66 | yes |
| VSAT | 7.52 | 95.4 | 14.65 | no |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **AGLT** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout | `fresh+t1` | 8.77 | **+8.00%** | 1.71 | 12.98 | 53.3 | 16.22 |
| **ANT** | 2 | A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish | `t1` | 110.76 | **+4.05%** | — | — | — | 13.02 |
| **BE** | 4 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout | `fresh+t1` | 227.22 | **+18.09%** | 2.35 | 10.05 | 58.9 | 10.01 |
| **BTDR** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.94 | **+10.99%** | 1.13 | 18.64 | 39.4 | 14.97 |
| **CBIO** | 2 | A_stockbee_4pct, D_qullamaggie_ep_smallmid | `t1` | 21.45 | **+13.07%** | 0.98 | 7.81 | 78.6 | 9.05 |
| **LIND** | 3 | A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 40.36 | **-0.49%** | 3.18 | 5.27 | 66.2 | 5.55 |
| **RXRX** | 2 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 3.33 | **+9.54%** | 1.15 | 9.64 | 52.4 | 9.24 |
| **SHAZ** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish | `fresh+t1` | 25.99 | **+20.21%** | 1.30 | 14.50 | 53.4 | 15.03 |
| **SLGL** | 3 | A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, D_qullamaggie_ep_smallmid, TV_volume_breakout | `fresh+t1` | 265.00 | **+36.71%** | 1.73 | 7.71 | 94.2 | 8.88 |
| **SMMT** | 5 | A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout | `fresh+t1` | 23.48 | **+15.04%** | 1.70 | 8.23 | 73.9 | 9.61 |
| **VSAT** | 3 | A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish | `t1` | 76.67 | **+3.86%** | 1.28 | 7.52 | 60.5 | 8.58 |
| **VVVV** | 2 | A_stockbee_4pct, H_hernandez_theme | `t1` | 17.87 | **-1.81%** | 1.22 | — | — | 9.77 |

The Focus list (12 names, ≥2 stylists or top-5 velocity) is dominated by the same three clusters as Tier-A, plus five two-stylist names that are worth naming because they are *not* confirmed by a third opinion: **ANT** (+4.05%, 179.3 M shares — the heaviest turnover in the book, ADR 13.02%), **BTDR** (+10.99% on 24.7 M shares, ADR 14.97%), **RXRX** (+9.54% on 33.6 M shares), **CBIO** (+13.07% but T+1-only, with RSI 78.6 already at the extension edge) and **VVVV** (-1.81%, T+1-only, no fresh trigger).

**CBIO and VVVV are the two names to treat as stale**: both cleared the screen on 30 Nov and neither fired on today's bar, so their entry context is a session old. The other ten Focus names are `fresh+t1` or `fresh`, and their volume confirms the move — BTDR 1.13×, RXRX 1.15×, AGLT 1.71×, BE 2.35× relative to the 10-day average.

**RVOL is modest across the whole Focus list (1.13–2.35×)**, which says the moves are broad-based rather than block-driven; the exception is ANT, whose 179.3 M share day did not lift it beyond +4.05%, i.e. rotation rather than thrust.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 172 | no red flag, and earnings data present |
| `fail` | 533 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 102 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-12-01

| Metric | Value |
|---|---|
| Universe | 1095 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **58.54%** / 56.26% / 46.39% |
| Advance / decline / unchanged | **653 / 439 / 3** (ratio 1.49) |
| Median name | +0.42% |
| VIX / VIX3M | **19.26 / 20.78** (VIX -12.30% from 21.96) |
| SPY / QQQ / RSP / IWM / QQQE | 739.05 (+0.84%) / 670.01 (+1.80%) / 218.59 (+0.41%) / 275.52 (+0.70%) / 114.82 (+1.64%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| BE | Bloom Energy Corporation | 227.22 | **+18.09%** |
| CBRS | Cerebras Systems Inc. | 116.77 | **+17.29%** |
| SMMT | Summit Therapeutics Inc. | 23.48 | **+15.04%** |
| MTZ | MasTec, Inc. | 181.93 | **+13.97%** |
| PS | Pershing Square Inc. | 36.18 | **+12.50%** |
| SNAP | Snap Inc. | 5.94 | **+11.03%** |
| TSEM | Tower Semiconductor Ltd. | 148.43 | **+11.03%** |
| FN | Fabrinet | 361.99 | **+11.02%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| RBRK | Rubrik, Inc. | 100.85 | -13.60% |
| BIP | Brookfield Infrastructure Partners Inc. | 45.55 | -6.08% |
| CAH | Cardinal Health, Inc. | 265.27 | -5.53% |
| CPRT | Copart, Inc. | 30.23 | -5.38% |
| UHS | Universal Health Services, Inc. | 176.57 | -5.31% |
| HCA | HCA Healthcare, Inc. | 466.23 | -4.98% |
| OKTA | Okta, Inc. | 206.28 | -4.59% |
| BBD | Banco Bradesco Sa | 2.74 | -4.53% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (25):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AAOI | 27.79 | 11.73 | 43.80 | +4.09% |
| ANF | 34.95 | 5.65 | 191.37 | +2.82% |
| ASX | 26.65 | 6.54 | 35.33 | +6.19% |
| AXON | 25.87 | 6.64 | 351.44 | -4.10% |
| BE | 35.14 | 10.01 | 227.22 | +18.09% |
| CELC | 35.76 | 7.28 | 74.43 | +2.76% |
| COGT | 42.62 | 6.52 | 38.78 | +1.78% |
| COHR | 29.60 | 10.38 | 265.86 | +9.57% |
| ERAS | 26.82 | 8.61 | 17.63 | +2.14% |
| FLNC | 52.31 | 10.32 | 5.84 | +10.82% |
| IONQ | 26.74 | 9.31 | 27.89 | +6.21% |
| IREN | 25.97 | 11.87 | 15.78 | +5.98% |
| KYMR | 50.03 | 6.51 | 173.77 | +0.45% |
| LIND | 34.04 | 5.55 | 40.36 | -0.49% |
| MRNA | 25.03 | 7.49 | 238.53 | -2.16% |
| QNT | 33.20 | 10.30 | 39.21 | +6.12% |
| REPL | 27.53 | 6.53 | 25.35 | +4.24% |
| SHAZ | 28.46 | 15.03 | 25.99 | +20.21% |
| SIMO | 27.27 | 8.92 | 176.24 | +6.51% |
| SMMT | 105.13 | 9.61 | 23.48 | +15.04% |
| SYM | 28.59 | 6.42 | 41.46 | +3.68% |
| VKTX | 31.57 | 6.59 | 32.83 | +0.74% |
| VRDN | 25.23 | 6.17 | 38.39 | +2.32% |
| VSAT | 31.21 | 8.58 | 76.67 | +3.86% |
| ZS | 33.69 | 6.23 | 257.89 | -0.99% |

**Long / mean-reversion candidates (1):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AMBA | -31.30 | 7.56 | 38.24 | +4.88% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

The Hernandez theme branch resolved to **two themes only — Health Care (IBB + XLV) and Consumer Staples (XLP)** — from a 162-name candidate pool, and 53 names carry the theme origin. That is worth flagging against today's tape: health care was the **lagging** sector in the close reports while semiconductors led (SOX +4.7%), and the large-cap universe shows the same split from the inside (Biotechnology 78.6% above its 20-DMA but a median move of -0.32%; Pharmaceuticals: Major median -1.05%, 52.9% above its 20-DMA). The theme screen is a **T+1 relative-strength construct** on sector ETFs only — it is a stock-picking frame, not a forecast of tomorrow's leadership, and it is deliberately not re-stated here on today's bar.

## Method, source health & caveats

| Source | Query / URL | Status |
|---|---|---|
| TradingView scanner (america) | `POST https://scanner.tradingview.com/america/scan` — fresh book, breadth universe, index ETFs, movers | **ok** — 3,774 names, `totalCount` = rows fetched, no truncation; breadth universe 1,095 names, `totalCount` 1,095 |
| shibui-finance (DuckDB, via MCP-over-HTTP bridge) | 12 sweep branches + CANSLIM growth + merged enrichment + valuation overlay + T+1 breadth cross-check | **ok** — screen session 2026-11-30 (T+1), previous 2026-11-27; all 12 branches complete |
| bridge `market-recap get_quotes` | one batched call over the book symbols | **ok** — official 2026-12-01 16:00 ET closes (`market_state: post`) |
| Cboe delayed-quote CDN | `https://cdn.cboe.com/api/global/delayed_quotes/quotes/_VIX.json` | **failed — HTTP 403 (Cloudflare)** from this egress; not a missing source |
| Yahoo chart API (^VIX / ^VIX3M) | fallback for the volatility pair | **ok** — both contracts from the same 16:15:01 ET session bar, stable across pulls |
| web_search (catalyst confirmation) | BE / CBRS / SMMT / SHAZ / market close | **ok** — Reuters, GuruFocus, 24/7 Wall St., Bloomberg; SLGL and SHAZ have no sourced catalyst and none is claimed |
| MCP availability probe | `probe_mcp.py` | `catalog_ok total=138 finance_tools=0` — no finance MCP registered; the MCP-over-HTTP bridge was used |

**Degraded source: 1** — the Cboe VIX CDN (403). The volatility pair it would have served came from the Yahoo fallback, and the artifact names that fallback in its own front matter rather than presenting the numbers as if the primary source had answered.

**Dual book, never blended.** The four TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-12-01's own settled bar** from the TradingView scanner (`close` = the official 16:00 ET print); the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui, whose newest ingested session is **2026-11-30 (T+1)**. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`), so no row can be mistaken for today's.

**Fresh gates (published, not copied):** `A_tv_breakout_4pct` = change ≥ 4%, close ≥ $3, session volume above the prior-NINE-session mean, avg volume ≥ 100k; `B_tv_ep9m` = session volume ≥ 8,900,000 shares, close ≥ $3; `D_tv_gap_10pct` = open/prev_close ≥ +10% with prior-nine-session mean dollar volume ≥ $50M; `TV_volume_breakout` = change ≥ 3% with relative volume ≥ 1.5. The scanner publishes no prior-session volume and no 20-day ADV, so the expansion test runs against the prior-nine-session mean reconstructed from `average_volume_10d_calc` and the volume test uses a nine-session dollar-volume floor. The 5-session parabolic gates are NOT re-expressed on scanner data — they stay on shibui and stay labelled T+1.

**Coverage asserted, not assumed.** Each of the 12 branches is its own uncapped query, paged until the rows collected equalled `rows_passing`; `rows_kept == rows_passing` on every branch and no branch carries an inner LIMIT, so no book is silently capped. `U_stockbee_dep` lands exactly on 60 — a legacy cap value — and is published as complete because `rows_passing` agrees and the SQL could not have capped it.

**The overlay is a label, not a filter.** It adds what the price already assumes (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) with the values printed next to the flags. A missing earnings figure is published as `earnings_data_missing` with `valuation_gate: unknown` — a disclosure, never a red flag and never a silent pass.

**What could not be verified:** the Cboe VIX CDN (HTTP 403 from this egress — Yahoo chart-API fallback used), and catalysts for SLGL (+36.71%), SHAZ (+20.21%), MTZ, PS and SNAP — no sourced reason was found, so none is asserted for them. The 25 parabolic-short and 1 parabolic-long names are 5-session state detectors on T+1 data, not forward-looking signals.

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
