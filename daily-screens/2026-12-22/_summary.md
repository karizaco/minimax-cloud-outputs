# Daily sweep summary

Generated 2026-12-22

> **shibui T+1**: the T+1 book is for **2026-12-21** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-22** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **44.76102941176471**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 44 | 44 |
| B_stockbee_ep9m | 191 | 191 |
| C_qullamaggie_rs | 104 | 104 |
| D_qullamaggie_ep | 3 | 3 |
| D_qullamaggie_ep_smallmid | 4 | 4 |
| E_qullamaggie_5d_gainers | 25 | 25 |
| F_qullamaggie_5d_losers | 2 | 2 |
| G_peoplewish | 263 | 263 |
| H_hernandez_theme | 90 | 90 |
| K_stockbee_anticipation | 12 | 12 |
| U_stockbee_dep | 7 | 7 |
| V_peoplewish_shoryuken | 78 | 78 |

## Tier-A (appears in ≥ 3 stylists): 4

- **ASTS** (stylists: 4, origins: 8, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) [fresh+t1 2026-12-22] EXTENDED · quality: free_cash_flow_yield, debt_to_equity
- **ONDS** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-22] EXTENDED · quality: free_cash_flow_yield, earnings_quality_flags
- **RBLX** (stylists: 4, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme) [t1 2026-12-21] EXTENDED
- **XE** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish) [fresh+t1 2026-12-22] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 4 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** ASTS, ONDS, RBLX, XE

## Valuation / quality overlay: 365 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABLV** — debt_to_equity
- **ABSI** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ACI** — debt_to_equity
- **ADRX** — free_cash_flow_yield
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **AMBA** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMLX** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMSF** — earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **API** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APMD** — free_cash_flow_yield
- **APPN** — operating_pe
- **ARLO** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ARWR** — free_cash_flow_yield, debt_to_equity
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ASYS** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATEN** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **ATI** — trailing_pe
- … and 325 more (full list in `_results.json`)

## Parabolic short candidates: 25

- AEHR
- AGLT
- ARM
- ASTS
- AXTI
- BB
- CBRS
- CRWV
- EXK
- FLNC

## Parabolic long / mean-reversion: 2

- LAES
- VKTX
