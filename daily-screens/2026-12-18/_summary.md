# Daily sweep summary

Generated 2026-12-18

> **shibui T+1**: the T+1 book is for **2026-12-17** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-18** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **41.31238447319778**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 406 | 406 |
| B_stockbee_ep9m | 216 | 216 |
| C_qullamaggie_rs | 79 | 79 |
| D_qullamaggie_ep | 2 | 2 |
| D_qullamaggie_ep_smallmid | 0 | 0 |
| E_qullamaggie_5d_gainers | 18 | 18 |
| F_qullamaggie_5d_losers | 2 | 2 |
| G_peoplewish | 300 | 300 |
| H_hernandez_theme | 73 | 73 |
| K_stockbee_anticipation | 7 | 7 |
| U_stockbee_dep | 65 | 65 |
| V_peoplewish_shoryuken | 35 | 35 |

## Tier-A (appears in ≥ 3 stylists): 2

- **ALAB** (stylists: 4, origins: 4, sources: A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, jeff_sun_canslim) [t1 2026-12-17] EXTENDED · quality: trailing_pe, operating_pe
- **WOLF** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) [t1 2026-12-17] EXTENDED · quality: debt_to_equity

## Tier-A — FRESH vs EXTENDED: 0 fresh / 2 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** ALAB, WOLF

## Valuation / quality overlay: 519 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABCL** — free_cash_flow_yield
- **ABSI** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACCV** — debt_to_equity
- **ACDC** — free_cash_flow_yield, debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACI** — debt_to_equity
- **ACLS** — earnings_quality_flags
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ACRS** — free_cash_flow_yield
- **AD** — free_cash_flow_yield, earnings_quality_flags
- **ADAM** — debt_to_equity
- **ADIG** — free_cash_flow_yield
- **ADPT** — free_cash_flow_yield, debt_to_equity
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AGEN** — free_cash_flow_yield, earnings_quality_flags
- **AGLT** — free_cash_flow_yield
- **AGMB** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALEC** — free_cash_flow_yield, earnings_quality_flags
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALHC** — trailing_pe
- **ALKS** — operating_pe
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALMR** — free_cash_flow_yield
- **AMBA** — free_cash_flow_yield
- **AMBQ** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMSC** — operating_pe, earnings_quality_flags
- … and 479 more (full list in `_results.json`)

## Parabolic short candidates: 18

- ALAB
- ALKS
- ARM
- CBRS
- CIEN
- FLEX
- FRVO
- JBL
- LITE
- LSCC

## Parabolic long / mean-reversion: 2

- RH
- SLS
