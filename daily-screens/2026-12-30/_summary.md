# Daily sweep summary

Generated 2026-12-30

> **shibui T+1**: the T+1 book is for **2026-12-29** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-30** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **47.83808647654094**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 44 | 44 |
| B_stockbee_ep9m | 120 | 120 |
| C_qullamaggie_rs | 62 | 62 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 0 | 0 |
| E_qullamaggie_5d_gainers | 3 | 3 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 176 | 176 |
| H_hernandez_theme | 27 | 27 |
| K_stockbee_anticipation | 39 | 39 |
| U_stockbee_dep | 69 | 69 |
| V_peoplewish_shoryuken | 89 | 89 |

## Tier-A (appears in ≥ 3 stylists): 4

- **IONQ** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-30] EXTENDED · quality: free_cash_flow_yield, earnings_quality_flags
- **OKTA** (stylists: 3, origins: 5, sources: A_stockbee_4pct, A_tv_breakout_4pct, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-30] EXTENDED · quality: trailing_pe, operating_pe, trailing_revenue_peg
- **S** (stylists: 3, origins: 6, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, TV_volume_breakout) [fresh+t1 2026-12-30] EXTENDED
- **USAR** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-30] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 4 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** IONQ, OKTA, S, USAR

## Valuation / quality overlay: 331 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABR** — debt_to_equity
- **ABSI** — free_cash_flow_yield
- **ABUS** — earnings_quality_flags
- **ACHR** — free_cash_flow_yield
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALLT** — operating_pe, earnings_quality_flags
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALOY** — free_cash_flow_yield
- **ALVO** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMPX** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANT** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **APRE** — free_cash_flow_yield
- **ARMP** — free_cash_flow_yield
- **ASST** — free_cash_flow_yield
- **ASTC** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ATEN** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AUR** — free_cash_flow_yield
- **AVAV** — free_cash_flow_yield
- **AVPT** — trailing_pe, operating_pe
- **AVXL** — free_cash_flow_yield
- **AXTI** — trailing_pe, operating_pe
- **BABA** — free_cash_flow_yield, earnings_quality_flags
- **BAC** — debt_to_equity
- **BB** — trailing_pe, operating_pe, trailing_revenue_peg
- **BBGI** — free_cash_flow_yield, debt_to_equity
- … and 291 more (full list in `_results.json`)

## Parabolic short candidates: 3

- ASST
- CRML
- USAR

## Parabolic long / mean-reversion: 1

- LAES
