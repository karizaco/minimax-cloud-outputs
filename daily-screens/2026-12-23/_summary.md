# Daily sweep summary

Generated 2026-12-23

> **shibui T+1**: the T+1 book is for **2026-12-22** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-23** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **50.229990800367986**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 38 | 38 |
| B_stockbee_ep9m | 163 | 163 |
| C_qullamaggie_rs | 141 | 141 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 11 | 11 |
| F_qullamaggie_5d_losers | 2 | 2 |
| G_peoplewish | 255 | 255 |
| H_hernandez_theme | 81 | 81 |
| K_stockbee_anticipation | 15 | 15 |
| U_stockbee_dep | 22 | 22 |
| V_peoplewish_shoryuken | 138 | 138 |

## Tier-A (appears in ≥ 3 stylists): 4

- **ASST** (stylists: 3, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-23] EXTENDED · quality: free_cash_flow_yield
- **FLO** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-23] EXTENDED · quality: debt_to_equity
- **USAR** (stylists: 3, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-23] EXTENDED · quality: free_cash_flow_yield
- **UUUU** (stylists: 3, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-23] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 4 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** ASST, FLO, USAR, UUUU

## Valuation / quality overlay: 393 candidates carry a flag

A missing value is a **disclosure, not a flag**: a name with no trailing P/E is published as `earnings_data_missing` with `valuation_gate: unknown` — disclosed, never counted as a red flag. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABLV** — debt_to_equity
- **ABSI** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ADRX** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AHR** — trailing_pe, operating_pe, trailing_revenue_peg, free_cash_flow_yield
- **AI** — free_cash_flow_yield
- **AIRS** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **AMBA** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMLX** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMR** — free_cash_flow_yield
- **AMRX** — trailing_pe, trailing_revenue_peg, debt_to_equity
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **AOSL** — free_cash_flow_yield
- **API** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **ARAI** — free_cash_flow_yield, debt_to_equity
- **ARLO** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ARWR** — free_cash_flow_yield, debt_to_equity
- **ASST** — free_cash_flow_yield
- … and 353 more (full list in `_results.json`)

## Parabolic short candidates: 11

- AGLT
- ASST
- ASTS
- CLF
- CRWV
- FLO
- JBL
- ONDS
- P
- RBRK

## Parabolic long / mean-reversion: 2

- LAES
- VKTX
