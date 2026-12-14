# Daily sweep summary

Generated 2026-12-14

> **shibui T+1**: the T+1 book is for **2026-12-11** (shibui's newest ingested session).
> **Fresh book**: the cron-day settled bar is **2026-12-14** — the primary book. Every row in `_results.json` carries `data_as_of` and `source`.

## Regime

- size_cut_pct: **50**
- uncertainty: **False**
- late_cycle: **False**
- breadth % S&P > 20-DMA: **28.438661710037177**

## Screen coverage (rows_passing = names that passed the branch filter)

| Branch | rows_passing | rows_kept |
|---|---|---|
| A_stockbee_4pct | 184 | 184 |
| B_stockbee_ep9m | 255 | 255 |
| C_qullamaggie_rs | 38 | 38 |
| D_qullamaggie_ep | 1 | 1 |
| D_qullamaggie_ep_smallmid | 2 | 2 |
| E_qullamaggie_5d_gainers | 4 | 4 |
| F_qullamaggie_5d_losers | 5 | 5 |
| G_peoplewish | 307 | 307 |
| H_hernandez_theme | 30 | 30 |
| K_stockbee_anticipation | 3 | 3 |
| U_stockbee_dep | 33 | 33 |
| V_peoplewish_shoryuken | 33 | 33 |

> **Cap signature:** H_hernandez_theme land(s) exactly on a known cap (30 / 50 / 60 / 200). When `rows_passing` agrees, that is the true count; when it does not, the branch was truncated and the run must fail.

## Tier-A (appears in ≥ 3 stylists): 2

- **LSCC** (stylists: 3, origins: 6, sources: A_stockbee_4pct, B_tv_ep9m, G_peoplewish, TV_volume_breakout, U_stockbee_dep, jeff_sun_canslim) [fresh+t1 2026-12-14] EXTENDED · quality: trailing_pe, operating_pe, trailing_revenue_peg
- **SHOP** (stylists: 3, origins: 5, sources: A_stockbee_4pct, B_stockbee_ep9m, B_tv_ep9m, G_peoplewish, jeff_sun_canslim) [fresh+t1 2026-12-14] EXTENDED · quality: trailing_pe, operating_pe, trailing_revenue_peg

## Tier-A — FRESH vs EXTENDED: 0 fresh / 2 extended

`extended` is a LABEL (ATR% > 5, RSI > 75, > 15% above its 20-DMA, or 3+ consecutive up sessions) with its reasons published. Nothing is dropped from the book.

**Fresh (not extended):** (none)

**Extended:** LSCC, SHOP

## Valuation / quality overlay: 418 candidates carry a flag

A NULL is a flag, never a pass: no reported earnings is itself a risk marker. See `daily-sweep.md` for the per-name reasons.

- **AAOI** — free_cash_flow_yield
- **AAON** — free_cash_flow_yield
- **AAPL** — trailing_revenue_peg
- **ABVX** — free_cash_flow_yield
- **ACCV** — debt_to_equity
- **ACHR** — free_cash_flow_yield
- **ACLS** — earnings_quality_flags
- **ACMR** — free_cash_flow_yield, earnings_quality_flags
- **ADT** — debt_to_equity
- **AEHR** — free_cash_flow_yield
- **AEIS** — earnings_quality_flags
- **AFRM** — operating_pe, debt_to_equity, earnings_quality_flags
- **AGLT** — free_cash_flow_yield
- **AGNC** — debt_to_equity, earnings_quality_flags
- **AI** — free_cash_flow_yield
- **AKAM** — trailing_revenue_peg, debt_to_equity
- **ALAB** — trailing_pe, operating_pe
- **ALDX** — free_cash_flow_yield
- **ALGM** — trailing_pe, operating_pe, trailing_revenue_peg
- **ALGT** — debt_to_equity
- **ALH** — trailing_revenue_peg, debt_to_equity
- **ALK** — free_cash_flow_yield, debt_to_equity
- **ALKS** — operating_pe
- **ALM** — operating_pe, free_cash_flow_yield, earnings_quality_flags
- **ALMS** — free_cash_flow_yield
- **AMBA** — free_cash_flow_yield
- **AMD** — trailing_pe, operating_pe
- **AMKR** — free_cash_flow_yield
- **AMZN** — free_cash_flow_yield, earnings_quality_flags
- **ANET** — trailing_pe, operating_pe
- **ANNX** — free_cash_flow_yield
- **ANT** — free_cash_flow_yield
- **AORT** — operating_pe, free_cash_flow_yield
- **API** — free_cash_flow_yield
- **APLD** — free_cash_flow_yield, debt_to_equity
- **APPS** — debt_to_equity
- **AQST** — free_cash_flow_yield
- **ARHS** — trailing_revenue_peg
- **ARKO** — debt_to_equity
- **ARM** — trailing_pe, operating_pe, trailing_revenue_peg
- … and 378 more (full list in `_results.json`)

## Parabolic short candidates: 4

- AVAV
- CHWY
- MBX
- MOD

## Parabolic long / mean-reversion: 5

- AI
- APLD
- BHF
- COGT
- RH
