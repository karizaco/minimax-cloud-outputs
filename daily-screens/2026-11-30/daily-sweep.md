---
artifact: daily-sweep
contract: SWEEP_PIPELINE_V1
cron: "#09 stock-screener-daily-sweep-18:30"
fire_time_et: "2026-11-30 18:30:00 ET"
cron_date: "2026-11-30"
screen_data_date: "2026-11-27 (shibui is T+1 — the multi-session CONTEXT screens describe the previous session)"
fresh_data_date: "2026-11-30 (the cron-day settled bar — the TRIGGER screens: 4% breakout, EP9M, 10% gap, volume breakout)"
print_data_date: "2026-11-30 (official 16:00 ET close, bridge market-recap)"
regime: {size_cut_pct: 0, uncertainty: false, late_cycle: false, index_below_20sma: true, breadth_pct_spx: 52.93}
coverage: "11/11 branches complete (rows_kept == rows_passing on every branch)"
---

# Daily Screener Sweep — Monday 30 November 2026 (end-of-day, cron #09)

This run uses the **dual book**: the TRIGGER screens (4% breakout, EP9M, 10% gap, volume breakout) run on **2026-11-30's own settled bar**, while the multi-session CONTEXT screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window) stay on shibui's newest ingested session, **2026-11-27**. Every row publishes which session it describes (`data_as_of` + `source`), and the two are never blended.

## TL;DR

- **A narrow, cap-weighted advance.** SPY +0.63% and QQQ +1.10% while the equal-weight RSP closed **-0.31%**, and the large-cap advance/decline tally ran **against** the headline all session: 519 advancing vs 568 declining (net **-49**, ratio 0.91). Breadth level 52.93% above the 20-DMA, divergence +12.93 pp — MATCHED, one step from the ±15 pp edge.
- **The fresh trigger book fired on biotech and AI hardware.** 191 names cleared the 4% breakout, 299 the 8.9M-share EP9M, 112 the 1.5x volume breakout, and only 2 the +10% gap: **SMMT +92.0%** (gap +61.1%, volume 6.6x the prior-nine mean), **CBIO +45.3%** (gap +32.4%), LIND +24.8% (16.5x volume), AGLT +22.1%, BE +18.0%.
- **Caveat that changes how you read the book: Tier-A is one name, and it is extended.** VERA is the only name reaching three stylists, and it is EXTENDED (19.02% above its own 20-DMA, ATR 5.89% at the 89.8th percentile of the $10B+ cohort) with a failed quality gate (FCF yield -15.3%, no trailing P/E) — **0 fresh / 1 extended**. And only the TRIGGER screens are today's bar; every context metric still describes 2026-11-27 (shibui is T+1).

## Regime at the close

| Flag | Value |
|---|---|
| `size_cut_pct` | **0** (size cut is off - breadth 52.93% is not under the 40% trigger) |
| `uncertainty` | **false** (VIX 21.96 / VIX3M 22.63 = 0.9704) |
| `late_cycle` | **false** (no index ETF > 6% above its 50-DMA; extreme is RSP at +1.24%) |
| `index_below_20sma` | **true** (2 of 5 index ETFs above their 20-DMA) |
| Breadth divergence | **+12.9 pp — MATCHED** |

Full breadth read: `breadth.md`. Machine payload: `_regime.json` (flat schema v2, all eight keys, non-empty `atr_extensions`).

## The two books — what each one is, and what it says

| Book | Session | Branches | Names |
|---|---|---|---|
| **FRESH** (primary) | **2026-11-30** — the cron day's settled bar | `A_tv_breakout_4pct` 191 · `B_tv_ep9m` 299 · `D_tv_gap_10pct` 2 · `TV_volume_breakout` 112 | 491 |
| **T+1** (cross-check) | **2026-11-27** — shibui's newest ingested session | 11 branches | 692 |

| `source` | Meaning | Count |
|---|---|---|
| `fresh+t1` | in both books | 310 |
| `t1` | context screens only | 382 |
| `fresh` | trigger screens only | 181 |

## Screen coverage — the assertion that makes the book publishable

Every branch was fetched as its own query, uncapped, and paged until the rows collected equalled `rows_passing`. **rows_kept == rows_passing on every branch**, and no branch carries a per-branch LIMIT — so no book is capped. No branch count lands on a cap value (30 / 50 / 60 / 200).

| Branch | Screen | rows_passing | rows_kept | Status |
|---|---|---|---|---|
| `A_stockbee_4pct` | Stockbee — Bonde 4% breakout (T+1) | 26 | 26 | complete |
| `B_stockbee_ep9m` | Stockbee — EP9M (T+1) | 96 | 96 | complete |
| `K_stockbee_anticipation` | Stockbee — anticipation / coil (T+1) | 25 | 25 | complete |
| `U_stockbee_dep` | Stockbee — delayed entry point (T+1) | 6 | 6 | complete |
| `C_qullamaggie_rs` | Qullamägi — RS leaders, 252-session window (T+1) | 56 | 56 | complete |
| `D_qullamaggie_ep` | Qullamägi — EP 10% gap, $50M+ ADV20 (T+1) | 1 | 1 | complete |
| `D_qullamaggie_ep_smallmid` | Qullamägi — EP 10% gap, $5M–$50M ADV20 (T+1) | 1 | 1 | complete |
| `E_qullamaggie_5d_gainers` | Qullamägi — 5-day gainers, parabolic short (T+1) | 6 | 6 | complete |
| `F_qullamaggie_5d_losers` | Qullamägi — 5-day losers, parabolic long (T+1) | 1 | 1 | complete |
| `G_peoplewish` | peoplewish — ADR% + $vol + 14-day velocity (T+1) | 427 | 427 | complete |
| `H_hernandez_theme` | Hernandez — theme → group → leaders (T+1) | 54 | 54 | complete |

Total screened rows **699** across the 11 branches → **873 distinct candidates** after dedup and merge with the fresh book.

## Tier-A — ≥ 3 distinct stylists (1 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | ADR% | Velocity 14d | m1 (5d) | Ext |
|---|---|---|---|---|---|---|---|---|---|
| **VERA** | 3 | A_stockbee_4pct, D_qullamaggie_ep_smallmid, H_hernandez_theme | `t1` | 34.92 | **+1.93%** | 6.18 | — | 15.66 | EXTENDED |

### What Tier-A is saying

**VERA (Vera Therapeutics) is the entire Tier-A list** — the only name that reached three distinct stylists: Stockbee's 4% breakout, Qullamägi's small-mid EP gap screen, and Hernandez's theme → group funnel (theme IBB, Biotechnology, $2.5B cap).

It is a **T+1 name**: the screen metrics on its row (m1 **+15.66** over five sessions, ADR 6.18%) describe **2026-11-27**, not the cron day. Today's settled print is **34.92, +1.93%**.

The extension label fires on **two** rules — ATR% **5.89** (the 89.8th percentile of the $10B+ cohort; a normal large cap runs 1.5–3%) and **19.02% above its own 20-DMA** (the 99.6th percentile of that cohort) — and it has run **five consecutive up sessions**. The valuation overlay fails it: FCF yield **-15.3%** and no trailing P/E (earnings data missing — a disclosure, never counted as a red flag), on `price_to_sales` 240 and a -40.4% profit margin.

So the honest answer to "is anything here a clean breakout entry?" is **no**: 0 fresh, 1 extended, and that one carries a negative free-cash-flow profile. It stays published — nothing is dropped for tripping a rule — but it is a watch, not an entry.

### The extension label — the honest answer to "have these already run?"

**Tier-A is 0 fresh / 1 extended.** Every row carries the label with its reasons; nothing is dropped for tripping it.

| Symbol | ATR% | ATR% pctile ($10B+) | % above 20-DMA | >15% rule |
|---|---|---|---|---|
| VERA | 5.89 | 89.8 | 19.02 | yes |

## Focus — ≥ 2 stylists OR top-5 velocity (12 names)

| Symbol | Stylists | Origins | Source | Close | **Chg** | RVOL 10d | ATR% | RSI | ADR% |
|---|---|---|---|---|---|---|---|---|---|
| **ANT** | 2 | B_stockbee_ep9m, G_peoplewish | `t1` | 106.45 | **+15.86%** | — | — | — | 13.10 |
| **CRWV** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 47.96 | **+8.63%** | 0.95 | 13.32 | 45.2 | 10.98 |
| **FUTU** | 2 | A_stockbee_4pct, G_peoplewish | `t1` | 91.32 | **-0.75%** | 0.92 | 5.58 | 45.3 | 5.18 |
| **HLF** | 2 | A_stockbee_4pct, C_qullamaggie_rs | `t1` | 17.68 | **-0.51%** | 1.52 | 4.01 | 72.8 | 4.79 |
| **INTC** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 59.20 | **+3.14%** | 1.01 | 8.77 | 42.2 | 6.91 |
| **IREN** | 2 | A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 14.89 | **+9.40%** | 1.24 | 16.27 | 37.5 | 11.55 |
| **NVDA** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 152.55 | **+1.37%** | 0.68 | 8.16 | 39.3 | 6.25 |
| **RIG** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 5.08 | **-1.93%** | 5.59 | 5.39 | 44.6 | 5.41 |
| **SNDK** | 2 | A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 89.83 | **+5.24%** | 1.29 | 14.09 | 37.4 | 10.35 |
| **SPCX** | 2 | B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 137.92 | **+3.24%** | 0.94 | 6.46 | 49.5 | 5.67 |
| **UUUU** | 2 | A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish | `fresh+t1` | 5.91 | **+3.50%** | 0.99 | 9.06 | 39.0 | 7.90 |
| **VERA** | 3 | A_stockbee_4pct, D_qullamaggie_ep_smallmid, H_hernandez_theme | `t1` | 34.92 | **+1.93%** | 1.34 | 5.89 | 66.4 | 6.18 |

**Twelve names, and the list tells one story.** Seven are `fresh+t1` — the trigger screens and the 2026-11-27 context screens agree on them — and five are context-only.

The cluster is the **AI-hardware / semis complex**: SNDK +5.24% (P/E 5.1, PEG 0.01 — the cheapest name in the list), IREN +9.40%, INTC +3.14%, NVDA +1.37%, CRWV +8.63%, plus SPCX, RIG and UUUU. Three outliers came from the T+1 book alone: **ANT +15.86%** (Anthropic, $1.42T cap — the day's second-largest large-cap move), FUTU -0.75% and HLF -0.51%.

**The valuation gate is the separator.** Four of twelve clear it clean — **FUTU** (P/E 9.0), **HLF** (P/E 10.4, PEG 1.72, FCF yield +18.1%), **RIG** (P/E 19.8), **SNDK** (P/E 5.1) — and eight do not. The worst two are **IREN** (FCF yield -118%, debt/equity 2.00) and **CRWV** (FCF yield -84%, debt/equity **16.45**); CRWV, SNDK, INTC, IREN, NVDA, SPCX and UUUU all trip the extension label, so this is a list of names that have already run, not a list of fresh breaks.

**ANT deserves the caveat:** its +15.86% is today's settled close from the bridge, but its screen metrics are still 2026-11-27's — it enters tomorrow's book on stale metrics and should be re-read on a fresh bar before it is treated as a signal.

## The valuation / quality overlay

The CANSLIM screen asks for growth and strength and nothing else. The overlay adds what the price already assumes, per name, with the values next to the flags.

| Gate | Names | Meaning |
|---|---|---|
| `pass` | 124 | no red flag, and earnings data present |
| `fail` | 359 | at least one red flag (trailing P/E > 50, operating P/E > 40, PEG > 3, negative FCF yield, debt/equity > 1.5, shibui's own earnings-quality flags) |
| `unknown` | 63 | no red flag, **but no reported trailing earnings either** — disclosed, not cleared |

A missing value is a **disclosure, not a flag** and is never counted as a red flag.

## Today's tape — the settled close of 2026-11-30

| Metric | Value |
|---|---|
| Universe | 1092 names (NYSE/NASDAQ/AMEX, stock+dr, mcap > $10B) |
| % above 20 / 50 / 200-DMA | **52.93%** / 52.47% / 45.15% |
| Advance / decline / unchanged | **519 / 568 / 5** (ratio 0.91) |
| Median name | -0.08% |
| VIX / VIX3M | **21.96 / 22.63** (VIX -7.77% from 23.81) |
| SPY / QQQ / RSP / IWM / QQQE | 732.92 (+0.63%) / 658.15 (+1.10%) / 217.70 (-0.31%) / 273.60 (-0.07%) / 112.97 (+0.42%) |

**Biggest movers in the large-cap universe (today's close):**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| BE | Bloom Energy Corporation | 192.42 | **+18.03%** |
| ANT | Anthropic, PBC Class A | 106.45 | **+15.86%** |
| VSAT | ViaSat, Inc. | 73.82 | **+14.27%** |
| NET | Cloudflare, Inc. | 331.75 | **+11.78%** |
| STX | Seagate Technology Holdings PLC | 563.59 | **+10.58%** |
| LSCC | Lattice Semiconductor Corporation | 114.41 | **+10.41%** |
| PANW | Palo Alto Networks, Inc. | 403.96 | **+10.14%** |
| WDC | Western Digital Corporation | 321.63 | **+10.11%** |

**Largest decliners:**

| Ticker | Name | Close | Chg |
|---|---|---|---|
| DKS | Dick's Sporting Goods Inc | 150.55 | -8.43% |
| UTHR | United Therapeutics Corporation | 554.35 | -7.26% |
| LULU | lululemon athletica inc. | 101.06 | -6.43% |
| LVS | Las Vegas Sands Corp. | 38.77 | -5.78% |
| LOGI | Logitech International S.A. - Registered Sha | 97.49 | -5.77% |
| WSO.B | Watsco, Inc. | 296.40 | -5.38% |
| CDW | CDW Corporation | 170.07 | -5.04% |
| BURL | Burlington Stores, Inc. | 240.51 | -4.97% |

## Parabolic books — the 5-session move (T+1 context)

**Short candidates (6):** the names up 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| ANF | 33.99 | 5.60 | 186.12 | +0.92% |
| CELC | 25.96 | 7.23 | 72.43 | +2.11% |
| COGT | 28.48 | 6.50 | 38.10 | +6.90% |
| GAP | 26.02 | 4.67 | 23.22 | -1.94% |
| GLOB | 28.56 | 5.37 | 50.81 | -1.15% |
| KYMR | 47.02 | 6.44 | 173.00 | -1.44% |

**Long / mean-reversion candidates (1):** the names down 25%+ over five sessions.

| Symbol | m1 (5d) | ADR% | Close | Chg |
|---|---|---|---|---|
| AMBA | -40.20 | 7.75 | 36.46 | +3.46% |

## Per-stylist books

| Stylist | File |
|---|---|
| Stockbee — Pradeep Bonde | `stockbee.md` |
| Qullamägi — Kristjan Kullamägi | `qullamaggie.md` |
| Jeff Sun, CFTe | `jeff-sun.md` |
| Ariel Hernandez | `ariel-hernandez.md` |
| peoplewish — Alec Riffle | `peoplewish.md` |

Hernandez's funnel starts from the **top-3 sector themes by relative strength — IBB and XLV (Health Care) and XLP (Consumer Staples)** — and then takes the **leaders inside** the sectors those themes map to, never whole sectors: **142 names in the pool, 54 cleared the leader screen**, and exactly one of them (VERA) reached Tier-A.

There is a tension worth naming: the theme ranking says Health Care is the strongest sector complex, while the broad large-cap A/D tally was **negative** (net -49). The theme strength is *relative* strength inside a weak tape — it does not mean the sector's names were broadly bid on the day, and it is not evidence of broad participation. Two industries make the same point from the other side: **Biotechnology** sits at 78.6% above its 20-DMA while **Managed Health Care** sits at 0.0%, and **Pharmaceuticals: Major** (73.0%) is not the same trade as the biotech names the theme screen picked.

## Method, source health & caveats

| Source | Used for | Status |
|---|---|---|
| TradingView scanner (`scanner.tradingview.com/america/scan`) | the **FRESH** book — 3,760-name universe (`totalCount` 3,760 = rows fetched, no truncation) — and the settled breadth universe (1,092 names) | ok |
| shibui via the MCP-over-HTTP bridge (`mcp_bridge.py`) | the 11 T+1 sweep branches, the CANSLIM growth rebuild, the enrichment pass, the theme → group GICS map | ok — shibui's newest ingested session is **2026-11-27** (T+1 by design, not a failure) |
| shibui `fundamentals_derived_daily` (valuation/quality overlay, 546 symbols) | trailing/operating P/E, PEG, FCF yield, debt/equity, earnings-quality flags | ok — 124 `pass` / 359 `fail` / 63 `unknown` |
| bridge `market-recap` `get_quotes` | today's official 16:00 ET close for the book names | ok (`market_state: post`) |
| Yahoo chart API (`^VIX` / `^VIX3M`) | the single volatility pair | **fallback** — the Cboe delayed-quote CDN returned **HTTP 403** (Cloudflare) from this egress; both symbols read from the SAME session bar, 1 pull, identical |
| MCP catalog probe | — | `catalog_ok total=138 finance_tools=0` — no finance MCP is registered in this runtime, so the bridge + scanner ladder was used. **Not an error.** |

**One run-level note:** the pipeline's dependency loader skips a file that is already on disk and still carries its capability marker, so a **stale local copy of the skill's `screen.py`** was used on the first attempt and the run died on `KeyError: unknown sweep branch: 'U_stockbee_dep'`. Refetching `screen.py` from the repo's contents API (2,662 → 2,774 lines) fixed it. The published numbers come from the refreshed copy; the failed first attempt wrote nothing.

**Dual book.** The **TRIGGER** screens (4% breakout, EP9M, 10% gap, volume breakout) run on the cron day's own settled bar — **2026-11-30**, TradingView scanner, 3,760-name universe, `totalCount` 3,760 = rows fetched. The multi-session **CONTEXT** screens (5-day gainers/losers, 14-day velocity, the coil, the 252-session RS window, the theme → group funnel) run on shibui's newest ingested session — **2026-11-27**, because shibui is T+1 — and stay labelled T+1. Every row publishes `data_as_of` and `source` (`fresh` / `t1` / `fresh+t1`); the two books are never blended, and the `source` split is 310 `fresh+t1` / 382 `t1` / 181 `fresh`.

**Coverage assertion.** All **11** shibui branches were fetched as one uncapped query each and paged until `rows_kept == rows_passing` — **699 screened rows → 873 distinct candidates**. No branch carries a per-branch LIMIT and no count lands on a cap value (30 / 50 / 60 / 200). A count that lands on a cap is only a cap if the SQL could have produced one.

**Breadth universe.** NYSE/NASDAQ/AMEX, type stock+dr, `market_cap_basic` > $10B — **1,092 names** (`totalCount` 1,092 = rows fetched, no truncation). The screen book's universe is a *different* population (TradingView, mcap > $300M, 3,760 names); the two counts are not comparable and are never mixed in one denominator.

**Volatility — one pair, used everywhere.** **VIX 21.96 / VIX3M 22.63**, quote time **2026-11-30 16:15:01 ET**. The Cboe delayed-quote CDN returned HTTP 403 (Cloudflare) from this egress, so the pair came from the Yahoo chart-API fallback with **both symbols read from the same session bar** (1 pull, identical). `uncertainty` fires only above a ratio of **1.0**; the ratio here is **0.9704**. No second pair is quoted anywhere in these files.

**Regime.** Flat schema v2 in `_regime.json` — all eight keys present, `atr_extensions` **non-empty** for all five index ETFs, so `late_cycle` was genuinely computed: `size_cut_pct` **0**, `uncertainty` **false**, `late_cycle` **false**, `index_below_20sma` **true** (2 of 5 index ETFs above their 20-DMA).

**Caveats.** The **screen** metrics describe **2026-11-27**; the **breadth** numbers and the volatility pair describe the settled close of **2026-11-30**. Cron #10's `breadth-snapshot.md` is the 14:00 ET intraday read of a **different session** (data_date 2026-11-27) on a **different population** (884 names) — the two files are meant to sit side by side, and are **not** a same-session comparison.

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
