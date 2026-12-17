# Daily sweep summary

Generated 2026-12-17

> **shibui T+1**: the T+1 book is for **2026-12-16** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-17** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **34.171322160148975**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 244 | 244 |
| B_stockbee_ep9m | 235 | 235 |
| C_qullamaggie_rs | 56 | 56 |
| D_qullamaggie_ep | 4 | 4 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 4 | 4 |
| F_qullamaggie_5d_losers | 4 | 4 |
| G_peoplewish | 308 | 308 |
| H_hernandez_theme | 51 | 51 |
| K_stockbee_anticipation | 2 | 2 |
| U_stockbee_dep | 22 | 22 |
| V_peoplewish_shoryuken | 52 | 52 |

## Tier-A (appears in ≥ 3 stylists): 8

- **CBRS** (stylists: 3, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-17] EXTENDED · quality: free_cash_flow_yield
- **EXK** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-17] EXTENDED
- **FLNC** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) [fresh+t1 2026-12-17] EXTENDED · quality: free_cash_flow_yield
- **FRVO** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-17] EXTENDED · quality: free_cash_flow_yield
- **ORKA** (stylists: 4, origins: 5, sources: A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, U_stockbee_dep) [t1 2026-12-16] EXTENDED · quality: free_cash_flow_yield
- **SHAZ** (stylists: 4, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-17] EXTENDED · quality: free_cash_flow_yield
- **TXG** (stylists: 4, origins: 4, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish, H_hernandez_theme) [t1 2026-12-16] EXTENDED
- **XENE** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, H_hernandez_theme, TV_volume_breakout) [fresh+t1 2026-12-17] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 8 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** CBRS, EXK, FLNC, FRVO, ORKA, SHAZ, TXG, XENE

## Valuation / quality overlay: 439 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **A** — trailing_revenue_peg
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ABTC** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ACI** — debt_to_equity
- **ACLS** — earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADRX** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **ADV** — debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AESI** — free_cash_flow_yield
- **AGL** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **AKTS** — free_cash_flow_yield
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALKS** — operating_pe
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALMR** — free_cash_flow_yield
- **AMBA** — free_cash_flow_yield
- **AMBQ** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMSC** — operating_pe, earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANT** — free_cash_flow_yield
- **AOSL** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- … and 399 more (full list in `_results.json`)

## Parabolic short candidates: 4

- ALKS
- FRVO
- ORKA
- XENE

## Parabolic long / mean-reversion: 4

- ABSI
- RH
- SLS
- USAR
