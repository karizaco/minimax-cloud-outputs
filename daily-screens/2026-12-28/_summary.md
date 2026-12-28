# Daily sweep summary

Generated 2026-12-28

> **shibui T+1**: the T+1 book is for **2026-12-24** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-28** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **61.26373626373627**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 21 | 21 |
| B_stockbee_ep9m | 65 | 65 |
| C_qullamaggie_rs | 97 | 97 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 3 | 3 |
| E_qullamaggie_5d_gainers | 3 | 3 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 193 | 193 |
| H_hernandez_theme | 52 | 52 |
| K_stockbee_anticipation | 27 | 27 |
| U_stockbee_dep | 15 | 15 |
| V_peoplewish_shoryuken | 69 | 69 |

## Tier-A (appears in ≥ 3 stylists): 4

- **AGLT** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [t1 2026-12-24] EXTENDED · quality: free_cash_flow_yield
- **ONDS** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) [fresh+t1 2026-12-28] EXTENDED · quality: free_cash_flow_yield, earnings_quality_flags
- **SNDK** (stylists: 3, origins: 4, sources: B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim) [fresh+t1 2026-12-28] EXTENDED
- **USAR** (stylists: 3, origins: 5, sources: A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-28] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 4 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** AGLT, ONDS, SNDK, USAR

## Valuation / quality overlay: 280 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AIFC** — free_cash_flow_yield
- **AIRI** — free_cash_flow_yield, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **AMBA** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMPX** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANT** — free_cash_flow_yield
- **API** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **ARCB** — trailing_pe, operating_pe, trailing_revenue_peg
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ASST** — free_cash_flow_yield
- **ASTC** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ATEN** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATER** — free_cash_flow_yield
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AUR** — free_cash_flow_yield
- **AVAV** — free_cash_flow_yield
- **AVEX** — debt_to_equity
- **AXON** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AXTI** — trailing_pe, operating_pe
- **BAC** — debt_to_equity
- **BAND** — trailing_pe, trailing_revenue_peg
- **BB** — trailing_pe, operating_pe, trailing_revenue_peg
- **BBNX** — free_cash_flow_yield
- … and 240 more (full list in `_results.json`)

## Parabolic short candidates: 3

- AGLT
- ASST
- MP

## Parabolic long / mean-reversion: 1

- VKTX
