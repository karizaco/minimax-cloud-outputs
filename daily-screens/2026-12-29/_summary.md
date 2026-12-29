# Daily sweep summary

Generated 2026-12-29

> **shibui T+1**: the T+1 book is for **2026-12-28** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-29** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **59.082568807339456**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 33 | 33 |
| B_stockbee_ep9m | 114 | 114 |
| C_qullamaggie_rs | 84 | 84 |
| D_qullamaggie_ep | 1 | 1 |
| D_qullamaggie_ep_smallmid | 0 | 0 |
| E_qullamaggie_5d_gainers | 3 | 3 |
| F_qullamaggie_5d_losers | 2 | 2 |
| G_peoplewish | 186 | 186 |
| H_hernandez_theme | 33 | 33 |
| K_stockbee_anticipation | 27 | 27 |
| U_stockbee_dep | 84 | 84 |
| V_peoplewish_shoryuken | 57 | 57 |

## Tier-A (appears in ≥ 3 stylists): 5

- **CIFR** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) [fresh+t1 2026-12-29] EXTENDED · quality: free_cash_flow_yield, debt_to_equity
- **CRML** (stylists: 4, origins: 9, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-29] EXTENDED
- **USAR** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish, TV_volume_breakout) [fresh+t1 2026-12-29] EXTENDED · quality: free_cash_flow_yield
- **UUUU** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) [fresh+t1 2026-12-29] EXTENDED · quality: free_cash_flow_yield
- **YOU** (stylists: 3, origins: 4, sources: A_stockbee_4pct, G_peoplewish, U_stockbee_dep, jeff_sun_canslim) [t1 2026-12-28] EXTENDED

## Tier-A — FRESH vs EXTENDED: 0 fresh / 5 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** CIFR, CRML, USAR, UUUU, YOU

## Valuation / quality overlay: 322 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ACDC** — free_cash_flow_yield, debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALIT** — debt_to_equity
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALOY** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMPX** — free_cash_flow_yield
- **AMRC** — free_cash_flow_yield, debt_to_equity, earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANT** — free_cash_flow_yield
- **API** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **ARAI** — free_cash_flow_yield, debt_to_equity
- **ARKO** — debt_to_equity
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ATEN** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATEX** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AUR** — free_cash_flow_yield
- **AVAV** — free_cash_flow_yield
- **AVXL** — free_cash_flow_yield
- **AXON** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AXTI** — trailing_pe, operating_pe
- **BAC** — debt_to_equity
- **BALY** — free_cash_flow_yield, debt_to_equity
- **BB** — trailing_pe, operating_pe, trailing_revenue_peg
- **BBGI** — free_cash_flow_yield, debt_to_equity
- **BBNX** — free_cash_flow_yield
- … and 282 more (full list in `_results.json`)

## Parabolic short candidates: 3

- ASST
- CRML
- USAR

## Parabolic long / mean-reversion: 2

- LAES
- VKTX
