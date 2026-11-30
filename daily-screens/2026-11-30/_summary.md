# Daily sweep summary

Generated 2026-11-30

> **shibui T+1**: the T+1 book is for **2026-11-27** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-11-30** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **52.930402930402934**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 26 | 26 |
| B_stockbee_ep9m | 96 | 96 |
| C_qullamaggie_rs | 56 | 56 |
| D_qullamaggie_ep | 1 | 1 |
| D_qullamaggie_ep_smallmid | 1 | 1 |
| E_qullamaggie_5d_gainers | 6 | 6 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 427 | 427 |
| H_hernandez_theme | 54 | 54 |
| K_stockbee_anticipation | 25 | 25 |
| U_stockbee_dep | 6 | 6 |

## Tier-A (appears in ≥ 3 stylists): 1

- **VERA** (stylists: 3, origins: 3, sources: A_stockbee_4pct, D_qullamaggie_ep_smallmid, H_hernandez_theme) [t1 2026-11-27] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 1 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** VERA

## Valuation / quality overlay: 359 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABVX** — free_cash_flow_yield
- **ACAD** — earnings_quality_flags
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ADMA** — trailing_revenue_peg, earnings_quality_flags
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AFRM** — debt_to_equity, earnings_quality_flags
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALNY** — earnings_quality_flags
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — operating_pe
- **ANT** — free_cash_flow_yield
- **AON** — debt_to_equity
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPN** — operating_pe
- **ARDT** — debt_to_equity
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ARQT** — trailing_pe, operating_pe
- **ARW** — earnings_quality_flags
- **ARWR** — free_cash_flow_yield, debt_to_equity
- **ASST** — free_cash_flow_yield
- **ASTS** — free_cash_flow_yield, debt_to_equity
- **ASX** — free_cash_flow_yield
- **AUR** — free_cash_flow_yield
- **AVAV** — free_cash_flow_yield
- **AVT** — free_cash_flow_yield, earnings_quality_flags
- **AXON** — trailing_pe, operating_pe, trailing_revenue_peg, earnings_quality_flags
- **AXSM** — free_cash_flow_yield, debt_to_equity
- … and 319 more (full list in `_results.json`)

## Parabolic short candidates: 6

- ANF
- CELC
- COGT
- GAP
- GLOB
- KYMR

## Parabolic long / mean-reversion: 1

- AMBA
