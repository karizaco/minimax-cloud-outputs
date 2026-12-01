# Daily sweep summary

Generated 2026-12-01

> **shibui T+1**: the T+1 book is for **2026-11-30** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-01** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **58.53881278538813**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 253 | 253 |
| B_stockbee_ep9m | 289 | 289 |
| C_qullamaggie_rs | 53 | 53 |
| D_qullamaggie_ep | 3 | 3 |
| D_qullamaggie_ep_smallmid | 4 | 4 |
| E_qullamaggie_5d_gainers | 25 | 25 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 415 | 415 |
| H_hernandez_theme | 53 | 53 |
| K_stockbee_anticipation | 10 | 10 |
| U_stockbee_dep | 60 | 60 |
| V_peoplewish_shoryuken | 42 | 42 |

> **Cap signature:** U_stockbee_dep land(s) exactly on a known cap (30 / 50 / 60 / 200). When `rows_passing` agrees, that is the true count; when it does not, the branch was truncated and the run must fail.

## Tier-A (appears in ≥ 3 stylists): 7

- **AGLT** (stylists: 3, origins: 4, sources: A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout) [fresh+t1 2026-12-01] EXTENDED · quality: free_cash_flow_yield
- **BE** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-01] EXTENDED · quality: trailing_pe, operating_pe
- **LIND** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) [t1 2026-11-30] EXTENDED · quality: trailing_pe, operating_pe, trailing_revenue_peg
- **SHAZ** (stylists: 3, origins: 5, sources: A_stockbee_4pct, A_tv_breakout_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-01] EXTENDED · quality: free_cash_flow_yield
- **SLGL** (stylists: 3, origins: 5, sources: A_stockbee_4pct, A_tv_breakout_4pct, C_qullamaggie_rs, D_qullamaggie_ep_smallmid, TV_volume_breakout) [fresh+t1 2026-12-01] EXTENDED
- **SMMT** (stylists: 5, origins: 10, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout) [fresh+t1 2026-12-01] EXTENDED · quality: free_cash_flow_yield
- **VSAT** (stylists: 3, origins: 3, sources: A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish) [t1 2026-11-30] EXTENDED · quality: operating_pe, debt_to_equity

## Tier-A — FRESH vs EXTENDED: 0 fresh / 7 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** AGLT, BE, LIND, SHAZ, SLGL, SMMT, VSAT

## Valuation / quality overlay: 533 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AADX** — free_cash_flow_yield
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABBV** — trailing_revenue_peg
- **ABR** — debt_to_equity
- **ABVX** — free_cash_flow_yield
- **ACAD** — earnings_quality_flags
- **ACCV** — debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ADBT** — free_cash_flow_yield
- **ADMA** — trailing_revenue_peg, earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADRX** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AESI** — free_cash_flow_yield
- **AEVA** — free_cash_flow_yield, debt_to_equity
- **AFRM** — debt_to_equity, earnings_quality_flags
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **AKTS** — free_cash_flow_yield
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALKS** — operating_pe
- **ALNY** — earnings_quality_flags
- **ALXO** — free_cash_flow_yield
- **AMBQ** — free_cash_flow_yield
- **AMCX** — debt_to_equity
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMSC** — operating_pe, earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — operating_pe
- … and 493 more (full list in `_results.json`)

## Parabolic short candidates: 25

- AAOI
- ANF
- ASX
- AXON
- BE
- CELC
- COGT
- COHR
- ERAS
- FLNC

## Parabolic long / mean-reversion: 1

- AMBA
