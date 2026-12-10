# Daily sweep summary

Generated 2026-12-10

> **shibui T+1**: the T+1 book is for **2026-12-09** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-10** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **50**
- uncertainty: **True**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **30.576208178438662**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 220 | 220 |
| B_stockbee_ep9m | 201 | 201 |
| C_qullamaggie_rs | 47 | 47 |
| D_qullamaggie_ep | 6 | 6 |
| D_qullamaggie_ep_smallmid | 0 | 0 |
| E_qullamaggie_5d_gainers | 5 | 5 |
| F_qullamaggie_5d_losers | 3 | 3 |
| G_peoplewish | 296 | 296 |
| H_hernandez_theme | 25 | 25 |
| K_stockbee_anticipation | 9 | 9 |
| U_stockbee_dep | 61 | 61 |
| V_peoplewish_shoryuken | 59 | 59 |

## Tier-A (appears in ≥ 3 stylists): 6

- **AVAV** (stylists: 3, origins: 5, sources: A_stockbee_4pct, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, U_stockbee_dep) [t1 2026-12-09] EXTENDED · quality: free_cash_flow_yield
- **DNTH** (stylists: 3, origins: 3, sources: A_stockbee_4pct, D_qullamaggie_ep, G_peoplewish) [t1 2026-12-09] EXTENDED · quality: free_cash_flow_yield
- **MBX** (stylists: 5, origins: 8, sources: A_stockbee_4pct, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-10] EXTENDED · quality: free_cash_flow_yield
- **MOD** (stylists: 3, origins: 7, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, E_qullamaggie_5d_gainers, G_peoplewish) [fresh+t1 2026-12-10] EXTENDED · quality: trailing_pe, free_cash_flow_yield
- **NAVN** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_stockbee_ep9m, C_qullamaggie_rs, D_qullamaggie_ep, G_peoplewish, U_stockbee_dep) [t1 2026-12-09] EXTENDED
- **VKTX** (stylists: 4, origins: 7, sources: A_stockbee_4pct, A_tv_breakout_4pct, B_tv_ep9m, G_peoplewish, H_hernandez_theme, TV_volume_breakout, U_stockbee_dep) [fresh+t1 2026-12-10] EXTENDED · quality: free_cash_flow_yield

## Tier-A — FRESH vs EXTENDED: 0 fresh / 6 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** AVAV, DNTH, MBX, MOD, NAVN, VKTX

## Valuation / quality overlay: 428 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AADX** — free_cash_flow_yield
- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABSI** — free_cash_flow_yield
- **ABTC** — free_cash_flow_yield
- **ABVX** — free_cash_flow_yield
- **ACCV** — debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **AD** — free_cash_flow_yield, earnings_quality_flags
- **ADBT** — free_cash_flow_yield
- **ADT** — debt_to_equity
- **ADTN** — operating_pe, free_cash_flow_yield, debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AEVA** — free_cash_flow_yield, debt_to_equity
- **AGIO** — free_cash_flow_yield
- **AGL** — free_cash_flow_yield
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — operating_pe, trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALK** — free_cash_flow_yield, debt_to_equity
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **AMBA** — free_cash_flow_yield
- **AMCX** — debt_to_equity
- **AMD** — trailing_pe, operating_pe
- **AMG** — earnings_quality_flags
- **AMKR** — free_cash_flow_yield
- **AMLX** — free_cash_flow_yield
- **AMPX** — free_cash_flow_yield
- **AMRC** — free_cash_flow_yield, debt_to_equity, earnings_quality_flags
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANT** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- … and 388 more (full list in `_results.json`)

## Parabolic short candidates: 5

- AVAV
- CHWY
- MBX
- MOD
- S

## Parabolic long / mean-reversion: 3

- AI
- ASST
- COGT
