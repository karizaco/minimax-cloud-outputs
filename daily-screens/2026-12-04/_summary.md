# Daily sweep summary

Generated 2026-12-04

> **shibui T+1**: the T+1 book is for **2026-12-03** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-04** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **63.14831665150137**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 153 | 153 |
| B_stockbee_ep9m | 212 | 212 |
| C_qullamaggie_rs | 81 | 81 |
| D_qullamaggie_ep | 5 | 5 |
| D_qullamaggie_ep_smallmid | 3 | 3 |
| E_qullamaggie_5d_gainers | 55 | 55 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 369 | 369 |
| H_hernandez_theme | 54 | 54 |
| K_stockbee_anticipation | 16 | 16 |
| U_stockbee_dep | 81 | 81 |
| V_peoplewish_shoryuken | 121 | 121 |

## Tier-A (appears in ≥ 3 stylists): 8

- **IONQ** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-04] EXTENDED · quality: trailing_pe, free_cash_flow_yield, earnings_quality_flags
- **LAES** (stylists: 3, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-04] EXTENDED
- **LSCC** (stylists: 4, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim) [t1 2026-12-03] EXTENDED · quality: trailing_pe, operating_pe, trailing_revenue_peg
- **NTSK** (stylists: 3, origins: 8, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [fresh+t1 2026-12-04] EXTENDED · quality: free_cash_flow_yield, debt_to_equity
- **QNT** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-04] EXTENDED · quality: free_cash_flow_yield
- **RGTI** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-04] EXTENDED · quality: free_cash_flow_yield
- **SAIL** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) [t1 2026-12-03] EXTENDED
- **ZS** (stylists: 3, origins: 5, sources: A_stockbee_4pct, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [t1 2026-12-03] EXTENDED

## Tier-A — FRESH vs EXTENDED: 0 fresh / 8 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** IONQ, LAES, LSCC, NTSK, QNT, RGTI, SAIL, ZS

## Valuation / quality overlay: 488 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AADX** — free_cash_flow_yield
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **AAUC** — free_cash_flow_yield
- **ABEO** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACAD** — earnings_quality_flags
- **ACCV** — debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACLS** — earnings_quality_flags
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ACN** — trailing_revenue_peg
- **ACRS** — free_cash_flow_yield
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEC** — free_cash_flow_yield
- **AEHR** — free_cash_flow_yield
- **AEI** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AEVA** — free_cash_flow_yield, debt_to_equity
- **AFRM** — operating_pe, debt_to_equity, earnings_quality_flags
- **AGL** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AIRS** — free_cash_flow_yield
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALLT** — operating_pe, earnings_quality_flags
- **ALMU** — free_cash_flow_yield
- **ALNY** — earnings_quality_flags
- **AMBR** — operating_pe
- **AMCI** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMTX** — free_cash_flow_yield
- … and 448 more (full list in `_results.json`)

## Parabolic short candidates: 55

- AEHR
- ANT
- APLD
- AXTI
- BB
- BE
- BTDR
- CBRS
- CIFR
- COHR

## Parabolic long / mean-reversion: 1

- AI
