# Daily sweep summary

Generated 2026-12-31

> **shibui T+1**: the T+1 book is for **2026-12-30** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-31** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **50**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **39.90783410138249**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 39 | 39 |
| B_stockbee_ep9m | 127 | 127 |
| C_qullamaggie_rs | 49 | 49 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 1 | 1 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 168 | 168 |
| H_hernandez_theme | 20 | 20 |
| K_stockbee_anticipation | 27 | 27 |
| U_stockbee_dep | 26 | 26 |
| V_peoplewish_shoryuken | 59 | 59 |

## Tier-A (appears in ≥ 3 stylists): 7

- **BB** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish, U_stockbee_dep) [fresh+t1 2026-12-31] EXTENDED · quality: trailing_pe, operating_pe, trailing_revenue_peg
- **JLHL** (stylists: 3, origins: 4, sources: A_stockbee_4pct, D_qullamaggie_ep_smallmid, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-31] EXTENDED
- **NET** (stylists: 3, origins: 3, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-30] EXTENDED · quality: debt_to_equity
- **NTSK** (stylists: 3, origins: 4, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-30] EXTENDED · quality: free_cash_flow_yield, debt_to_equity
- **RBRK** (stylists: 3, origins: 3, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-30] EXTENDED
- **S** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, G_peoplewish) [fresh+t1 2026-12-31] EXTENDED
- **WOLF** (stylists: 3, origins: 3, sources: A_stockbee_4pct, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-30] EXTENDED · quality: debt_to_equity

## Tier-A — FRESH vs EXTENDED: 0 fresh / 7 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** BB, JLHL, NET, NTSK, RBRK, S, WOLF

## Valuation / quality overlay: 276 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ACHR** — free_cash_flow_yield
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEP** — free_cash_flow_yield, debt_to_equity
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKBA** — debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALLT** — operating_pe, trailing_revenue_peg, earnings_quality_flags
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **AMD** — trailing_pe, operating_pe
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANT** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ATEN** — trailing_pe, operating_pe, trailing_revenue_peg
- **ATRO** — earnings_quality_flags
- **ATYR** — free_cash_flow_yield
- **AUR** — free_cash_flow_yield
- **AUTL** — free_cash_flow_yield, debt_to_equity
- **AVAV** — free_cash_flow_yield
- **AVPT** — trailing_pe, operating_pe, trailing_revenue_peg
- **AVXL** — free_cash_flow_yield
- **AXTI** — trailing_pe, operating_pe
- **BABA** — free_cash_flow_yield, earnings_quality_flags
- **BAC** — debt_to_equity
- **BB** — trailing_pe, operating_pe, trailing_revenue_peg
- **BBNX** — free_cash_flow_yield
- **BE** — trailing_pe, operating_pe
- **BHF** — free_cash_flow_yield, earnings_quality_flags
- **BILL** — trailing_pe, trailing_revenue_peg
- **BLLN** — trailing_pe, operating_pe
- **BLNK** — free_cash_flow_yield
- **BLZE** — debt_to_equity
- … and 236 more (full list in `_results.json`)

## Parabolic short candidates: 1

- CRML

## Parabolic long / mean-reversion: 1

- LAES
