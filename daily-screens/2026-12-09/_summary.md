# Daily sweep summary

Generated 2026-12-09

> **shibui T+1**: the T+1 book is for **2026-12-08** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-09** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **55.1660516605166**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 83 | 83 |
| B_stockbee_ep9m | 177 | 177 |
| C_qullamaggie_rs | 55 | 55 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 7 | 7 |
| F_qullamaggie_5d_losers | 3 | 3 |
| G_peoplewish | 303 | 303 |
| H_hernandez_theme | 35 | 35 |
| K_stockbee_anticipation | 19 | 19 |
| U_stockbee_dep | 48 | 48 |
| V_peoplewish_shoryuken | 146 | 146 |

## Tier-A (appears in ≥ 3 stylists): 6

- **APP** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, G_peoplewish, U_stockbee_dep, jeff_sun_canslim) [t1 2026-12-08] EXTENDED
- **CHTR** (stylists: 3, origins: 4, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) [t1 2026-12-08] EXTENDED · quality: debt_to_equity
- **FSLY** (stylists: 3, origins: 5, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep, V_peoplewish_shoryuken) [t1 2026-12-08] EXTENDED
- **FTNT** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [t1 2026-12-08] EXTENDED · quality: trailing_pe, operating_pe
- **LUMN** (stylists: 3, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-09] EXTENDED · quality: free_cash_flow_yield
- **SAIL** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) [fresh+t1 2026-12-09] EXTENDED

## Tier-A — FRESH vs EXTENDED: 0 fresh / 6 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** APP, CHTR, FSLY, FTNT, LUMN, SAIL

## Valuation / quality overlay: 419 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABVX** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AESI** — free_cash_flow_yield
- **AGL** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AIRS** — free_cash_flow_yield
- **AISP** — free_cash_flow_yield, earnings_quality_flags
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **AMBA** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANT** — free_cash_flow_yield
- **ANTX** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APMD** — free_cash_flow_yield
- **APPN** — operating_pe
- **AQMS** — free_cash_flow_yield
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ARWR** — free_cash_flow_yield, debt_to_equity
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ASX** — free_cash_flow_yield
- **ATEN** — trailing_pe, operating_pe
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **ATRC** — trailing_pe, operating_pe, trailing_revenue_peg
- **AUR** — free_cash_flow_yield
- **AVAV** — free_cash_flow_yield
- … and 379 more (full list in `_results.json`)

## Parabolic short candidates: 7

- BAH
- FTNT
- LAES
- MOD
- NTSK
- QNT
- S

## Parabolic long / mean-reversion: 3

- AI
- ASST
- COGT
