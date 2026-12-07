# Daily sweep summary

Generated 2026-12-07

> **shibui T+1**: the T+1 book is for **2026-12-04** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-07** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **54.61187214611872**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 68 | 68 |
| B_stockbee_ep9m | 196 | 196 |
| C_qullamaggie_rs | 69 | 69 |
| D_qullamaggie_ep | 1 | 1 |
| D_qullamaggie_ep_smallmid | 2 | 2 |
| E_qullamaggie_5d_gainers | 17 | 17 |
| F_qullamaggie_5d_losers | 2 | 2 |
| G_peoplewish | 327 | 327 |
| H_hernandez_theme | 55 | 55 |
| K_stockbee_anticipation | 20 | 20 |
| U_stockbee_dep | 38 | 38 |
| V_peoplewish_shoryuken | 170 | 170 |

## Tier-A (appears in ≥ 3 stylists): 5

- **AKAM** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) [t1 2026-12-04] EXTENDED · quality: trailing_revenue_peg, debt_to_equity
- **ETON** (stylists: 3, origins: 3, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-04] EXTENDED · quality: operating_pe, earnings_quality_flags
- **PBLS** (stylists: 3, origins: 4, sources: A_stockbee_4pct, H_hernandez_theme, U_stockbee_dep, V_peoplewish_shoryuken) [t1 2026-12-04] EXTENDED · quality: free_cash_flow_yield
- **RBLX** (stylists: 4, origins: 8, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_tv_gap_10pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-07] EXTENDED
- **S** (stylists: 3, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [fresh+t1 2026-12-07] EXTENDED

## Tier-A — FRESH vs EXTENDED: 0 fresh / 5 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** AKAM, ETON, PBLS, RBLX, S

## Valuation / quality overlay: 472 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAMI** — earnings_quality_flags
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABAT** — free_cash_flow_yield
- **ABTC** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **AD** — free_cash_flow_yield, earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **AEC** — free_cash_flow_yield
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AFRM** — debt_to_equity, earnings_quality_flags
- **AGEN** — free_cash_flow_yield, earnings_quality_flags
- **AGL** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AIBZ** — free_cash_flow_yield, debt_to_equity
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALMR** — free_cash_flow_yield
- **ALNY** — earnings_quality_flags
- **ALOY** — free_cash_flow_yield
- **ALVO** — free_cash_flow_yield
- **AMBA** — free_cash_flow_yield
- **AMBO** — free_cash_flow_yield
- **AMBR** — operating_pe
- **AMD** — trailing_pe, operating_pe
- **AMIX** — free_cash_flow_yield
- **AMKR** — free_cash_flow_yield
- **AMTX** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- … and 432 more (full list in `_results.json`)

## Parabolic short candidates: 17

- ANT
- BE
- FCEL
- FTNT
- INFQ
- LAES
- LSCC
- NET
- NTSK
- PANW

## Parabolic long / mean-reversion: 2

- AI
- ASST
