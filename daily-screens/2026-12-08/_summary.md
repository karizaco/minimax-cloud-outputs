# Daily sweep summary

Generated 2026-12-08

> **shibui T+1**: the T+1 book is for **2026-12-07** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-08** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **48.6586493987049**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 48 | 48 |
| B_stockbee_ep9m | 181 | 181 |
| C_qullamaggie_rs | 78 | 78 |
| D_qullamaggie_ep | 2 | 2 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 4 | 4 |
| F_qullamaggie_5d_losers | 2 | 2 |
| G_peoplewish | 318 | 318 |
| H_hernandez_theme | 51 | 51 |
| K_stockbee_anticipation | 19 | 19 |
| U_stockbee_dep | 43 | 43 |
| V_peoplewish_shoryuken | 234 | 234 |

## Tier-A (appears in ≥ 3 stylists): 6

- **CELH** (stylists: 3, origins: 3, sources: A_stockbee_4pct, G_peoplewish, H_hernandez_theme) [t1 2026-12-07] EXTENDED
- **CHTR** (stylists: 4, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-08] EXTENDED · quality: debt_to_equity
- **LAES** (stylists: 3, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken) [t1 2026-12-07] EXTENDED
- **MOD** (stylists: 4, origins: 8, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-08] EXTENDED · quality: trailing_pe, free_cash_flow_yield
- **NUAI** (stylists: 3, origins: 4, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-07] EXTENDED · quality: free_cash_flow_yield
- **RBLX** (stylists: 4, origins: 9, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-08] EXTENDED

## Tier-A — FRESH vs EXTENDED: 0 fresh / 6 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** CELH, CHTR, LAES, MOD, NUAI, RBLX

## Valuation / quality overlay: 476 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AACI** — trailing_pe, free_cash_flow_yield, earnings_quality_flags
- **AADX** — free_cash_flow_yield
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABTC** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACDC** — free_cash_flow_yield, debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **AD** — free_cash_flow_yield, earnings_quality_flags
- **ADCT** — free_cash_flow_yield
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AIRS** — free_cash_flow_yield
- **AISP** — free_cash_flow_yield, earnings_quality_flags
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALT** — free_cash_flow_yield
- **AMBA** — free_cash_flow_yield
- **AMBR** — operating_pe
- **AMD** — trailing_pe, operating_pe
- **AMIX** — free_cash_flow_yield
- **AMKR** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **AOUT** — trailing_pe, trailing_revenue_peg
- **AP** — debt_to_equity
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- … and 436 more (full list in `_results.json`)

## Parabolic short candidates: 4

- LAES
- MOD
- QNT
- SMMT

## Parabolic long / mean-reversion: 2

- AI
- ASST
