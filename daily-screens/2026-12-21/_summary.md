# Daily sweep summary

Generated 2026-12-21

> **shibui T+1**: the T+1 book is for **2026-12-18** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-21** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **0**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **43.73848987108656**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 276 | 276 |
| B_stockbee_ep9m | 390 | 390 |
| C_qullamaggie_rs | 85 | 85 |
| D_qullamaggie_ep | 0 | 0 |
| D_qullamaggie_ep_smallmid | 0 | 0 |
| E_qullamaggie_5d_gainers | 24 | 24 |
| F_qullamaggie_5d_losers | 1 | 1 |
| G_peoplewish | 283 | 283 |
| H_hernandez_theme | 93 | 93 |
| K_stockbee_anticipation | 2 | 2 |
| U_stockbee_dep | 63 | 63 |
| V_peoplewish_shoryuken | 32 | 32 |

## Tier-A (appears in ≥ 3 stylists): 4

- **ANT** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-21] EXTENDED · quality: free_cash_flow_yield
- **LAES** (stylists: 3, origins: 4, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, G_peoplewish) [t1 2026-12-18] EXTENDED
- **QNT** (stylists: 3, origins: 4, sources: A_stockbee_4pct, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [t1 2026-12-18] EXTENDED · quality: free_cash_flow_yield
- **RGTI** (stylists: 3, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [fresh+t1 2026-12-21] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 4 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** ANT, LAES, QNT, RGTI

## Valuation / quality overlay: 502 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AADX** — free_cash_flow_yield
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABBV** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACDC** — free_cash_flow_yield, debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACI** — debt_to_equity
- **ADAM** — debt_to_equity
- **ADIG** — free_cash_flow_yield
- **ADM** — earnings_quality_flags
- **ADT** — debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AESI** — free_cash_flow_yield
- **AEVA** — free_cash_flow_yield, debt_to_equity
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AHR** — trailing_pe, operating_pe, trailing_revenue_peg, free_cash_flow_yield
- **AI** — free_cash_flow_yield
- **AIRS** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALKS** — operating_pe
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALNY** — earnings_quality_flags
- **AM** — earnings_quality_flags
- **AMBA** — free_cash_flow_yield
- **AMCX** — debt_to_equity
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMLX** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMR** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANRO** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- … and 462 more (full list in `_results.json`)

## Parabolic short candidates: 24

- AEHR
- ALAB
- ALKS
- ANT
- CBRS
- CRWV
- EXK
- FLEX
- FLNC
- FRVO

## Parabolic long / mean-reversion: 1

- SLS
