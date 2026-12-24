# Daily sweep summary

Generated 2026-12-24

> **shibui T+1**: the T+1 book is for **2026-12-23** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-24** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **60.366972477064216**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 59 | 59 |
| B_stockbee_ep9m | 121 | 121 |
| C_qullamaggie_rs | 89 | 89 |
| D_qullamaggie_ep | 1 | 1 |
| D_qullamaggie_ep_smallmid | 3 | 3 |
| E_qullamaggie_5d_gainers | 7 | 7 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 235 | 235 |
| H_hernandez_theme | 75 | 75 |
| K_stockbee_anticipation | 19 | 19 |
| U_stockbee_dep | 59 | 59 |
| V_peoplewish_shoryuken | 181 | 181 |

## Tier-A (appears in ≥ 3 stylists): 5

- **ALM** (stylists: 3, origins: 4, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-23] EXTENDED · quality: operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ERAS** (stylists: 4, origins: 5, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme, U_stockbee_dep) [t1 2026-12-23] EXTENDED · quality: free_cash_flow_yield
- **NUAI** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish) [t1 2026-12-23] EXTENDED · quality: free_cash_flow_yield
- **SHAZ** (stylists: 3, origins: 4, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, V_peoplewish_shoryuken) [t1 2026-12-23] EXTENDED · quality: free_cash_flow_yield
- **UUUU** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-24] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 5 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** ALM, ERAS, NUAI, SHAZ, UUUU

## Valuation / quality overlay: 383 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABLV** — debt_to_equity
- **ABSI** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACAD** — earnings_quality_flags
- **ACHR** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AFRM** — operating_pe, debt_to_equity, earnings_quality_flags
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AIFC** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALOY** — free_cash_flow_yield
- **ALPS** — free_cash_flow_yield
- **AMBA** — free_cash_flow_yield
- **AMBQ** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMOD** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMSF** — earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APMD** — free_cash_flow_yield
- **APPN** — operating_pe
- **ARKO** — debt_to_equity
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ATEN** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- … and 343 more (full list in `_results.json`)

## Parabolic short candidates: 7

- AGLT
- ASST
- CLF
- ONDS
- USAR
- UUUU
- WOLF

## Parabolic long / mean-reversion: 1

- VKTX
