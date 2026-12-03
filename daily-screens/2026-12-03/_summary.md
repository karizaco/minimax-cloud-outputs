# Daily sweep summary

Generated 2026-12-03

> **shibui T+1**: the T+1 book is for **2026-12-02** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-03** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **63.090909090909086**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 129 | 129 |
| B_stockbee_ep9m | 190 | 190 |
| C_qullamaggie_rs | 80 | 80 |
| D_qullamaggie_ep | 2 | 2 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 39 | 39 |
| F_qullamaggie_5d_losers | 0 | 0 |
| G_peoplewish | 397 | 397 |
| H_hernandez_theme | 64 | 64 |
| K_stockbee_anticipation | 15 | 15 |
| U_stockbee_dep | 77 | 77 |
| V_peoplewish_shoryuken | 85 | 85 |

## Tier-A (appears in ≥ 3 stylists): 6

- **ARGX** (stylists: 3, origins: 4, sources: A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, H_hernandez_theme) [fresh+t1 2026-12-03] EXTENDED
- **GTLB** (stylists: 3, origins: 4, sources: A_stockbee_4pct, B_stockbee_ep9m, D_qullamaggie_ep, G_peoplewish) [t1 2026-12-02] EXTENDED
- **LAES** (stylists: 3, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_tv_gap_10pct, TV_volume_breakout) [fresh+t1 2026-12-03] EXTENDED
- **LYCA** (stylists: 3, origins: 5, sources: A_stockbee_4pct, A_tv_breakout_4pct, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-03] EXTENDED
- **QNT** (stylists: 4, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-03] EXTENDED · quality: free_cash_flow_yield
- **SMMT** (stylists: 4, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) [fresh+t1 2026-12-03] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 6 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** ARGX, GTLB, LAES, LYCA, QNT, SMMT

## Valuation / quality overlay: 498 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABVX** — free_cash_flow_yield
- **ACAD** — earnings_quality_flags
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **AD** — free_cash_flow_yield, earnings_quality_flags
- **ADMA** — trailing_revenue_peg, earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEI** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AESI** — free_cash_flow_yield
- **AFRM** — operating_pe, debt_to_equity, earnings_quality_flags
- **AGMB** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **AKTS** — free_cash_flow_yield
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALKS** — operating_pe
- **ALMS** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMLX** — free_cash_flow_yield
- **AMRX** — trailing_pe, trailing_revenue_peg, debt_to_equity
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **APC** — debt_to_equity
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APMD** — free_cash_flow_yield
- **APPN** — operating_pe
- **APPS** — debt_to_equity
- **ARAI** — free_cash_flow_yield, debt_to_equity
- … and 458 more (full list in `_results.json`)

## Parabolic short candidates: 39

- AEHR
- ANT
- APLD
- ASTS
- BB
- BE
- BTDR
- CBRS
- CIFR
- COHR

## Parabolic long / mean-reversion: 0

