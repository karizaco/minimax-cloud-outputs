# Daily sweep summary

Generated 2026-12-02

> **shibui T+1**: the T+1 book is for **2026-12-01** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-02** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **65.78947368421053**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 197 | 197 |
| B_stockbee_ep9m | 224 | 224 |
| C_qullamaggie_rs | 71 | 71 |
| D_qullamaggie_ep | 3 | 3 |
| D_qullamaggie_ep_smallmid | 3 | 3 |
| E_qullamaggie_5d_gainers | 18 | 18 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 403 | 403 |
| H_hernandez_theme | 61 | 61 |
| K_stockbee_anticipation | 12 | 12 |
| U_stockbee_dep | 34 | 34 |
| V_peoplewish_shoryuken | 57 | 57 |

## Tier-A (appears in ≥ 3 stylists): 6

- **BE** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-02] EXTENDED · quality: trailing_pe, operating_pe
- **CBRS** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, G_peoplewish) [fresh+t1 2026-12-02] EXTENDED · quality: free_cash_flow_yield
- **DRUG** (stylists: 3, origins: 4, sources: A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout) [fresh+t1 2026-12-02] EXTENDED · quality: free_cash_flow_yield
- **HUT** (stylists: 3, origins: 3, sources: A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish) [t1 2026-12-01] EXTENDED · quality: free_cash_flow_yield, debt_to_equity
- **MTZ** (stylists: 3, origins: 4, sources: A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-02] EXTENDED
- **SLS** (stylists: 4, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme) [fresh+t1 2026-12-02] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 6 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** BE, CBRS, DRUG, HUT, MTZ, SLS

## Valuation / quality overlay: 488 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABCL** — free_cash_flow_yield
- **ABSI** — free_cash_flow_yield
- **ABTC** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACAD** — earnings_quality_flags
- **ACDC** — free_cash_flow_yield, debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ADMA** — trailing_revenue_peg, earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **ADUR** — free_cash_flow_yield
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AES** — free_cash_flow_yield, debt_to_equity
- **AESI** — free_cash_flow_yield
- **AFRM** — operating_pe, debt_to_equity, earnings_quality_flags
- **AGEN** — free_cash_flow_yield, earnings_quality_flags
- **AGMB** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALMR** — free_cash_flow_yield
- **ALOY** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMRC** — free_cash_flow_yield, debt_to_equity, earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANT** — free_cash_flow_yield
- **AON** — debt_to_equity
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **AQN** — free_cash_flow_yield
- … and 448 more (full list in `_results.json`)

## Parabolic short candidates: 18

- ANF
- ANT
- ARRY
- BE
- CELC
- COGT
- ERAS
- FLNC
- HUT
- KSS

## Parabolic long / mean-reversion: 1

- AMBA
