# Daily sweep summary

Generated 2026-12-16

> **shibui T+1**: the T+1 book is for **2026-12-15** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-16** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **50**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **24.55315145813735**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 73 | 73 |
| B_stockbee_ep9m | 217 | 217 |
| C_qullamaggie_rs | 48 | 48 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 5 | 5 |
| F_qullamaggie_5d_losers | 5 | 5 |
| G_peoplewish | 311 | 311 |
| H_hernandez_theme | 35 | 35 |
| K_stockbee_anticipation | 7 | 7 |
| U_stockbee_dep | 17 | 17 |
| V_peoplewish_shoryuken | 45 | 45 |

## Tier-A (appears in ≥ 3 stylists): 4

- **LMND** (stylists: 3, origins: 4, sources: A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-16] EXTENDED
- **NUAI** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) [fresh+t1 2026-12-16] EXTENDED · quality: free_cash_flow_yield
- **ORCL** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim) [fresh+t1 2026-12-16] EXTENDED · quality: free_cash_flow_yield, debt_to_equity
- **RLAY** (stylists: 4, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) [t1 2026-12-15] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 4 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** LMND, NUAI, ORCL, RLAY

## Valuation / quality overlay: 364 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ACI** — debt_to_equity
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ADIG** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AFRM** — operating_pe, debt_to_equity, earnings_quality_flags
- **AGIG** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **AMBA** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMLX** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANGO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **AQST** — free_cash_flow_yield
- **ARL** — trailing_revenue_peg, free_cash_flow_yield, earnings_quality_flags
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ARWR** — free_cash_flow_yield, debt_to_equity
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ASX** — free_cash_flow_yield
- **ATEN** — trailing_pe, operating_pe
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AUR** — free_cash_flow_yield
- **AVAV** — free_cash_flow_yield
- … and 324 more (full list in `_results.json`)

## Parabolic short candidates: 5

- CHWY
- LAES
- MBX
- RLAY
- VKTX

## Parabolic long / mean-reversion: 5

- ABSI
- BIRK
- RH
- SLS
- USAR
