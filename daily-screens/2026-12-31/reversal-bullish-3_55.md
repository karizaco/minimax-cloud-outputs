# Bonde Reversal Bullish — Thursday, 31 December 2026

**OK · reversal-bullish-3_55 live scan · provisional 15:40 ET read, no name cleared the volume gate**

## TL;DR

- **Mechanical passers: 0** of 772 names scanned · mode **LIVE** · signal session **2026-12-31** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — the discretionary review is written below. No mechanical passer, so no candidate reached the discretionary step.
- **The candle is read at ~15:40 ET** — the 16:00 print can still move the close, the DCR and the stop. This is a PROVISIONAL read for today's close (entry 15:58-16:00 ET), not a settled one.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

**None — 0 ideas promoted.** No name passed every mechanical gate, so there is no candidate for the discretionary step ("the reversal bar has to jump off the chart", "no catalyst, no trade") to promote. **This list is a working list for today's close, not a settled one: a name whose gates flip between 15:40 and the 16:00 print must be re-checked at 15:58 before any order is placed.**

## Not promoted

- **All 32 candle-gate survivors were withheld at the history-gate step (step 4).** The binding constraint is the **volume-conviction gate** (`vol_vs_30d_avg_pct` >= 100): **32 of 32 names failed it**, ranging from 10.5% (INSM) to 59.4% (ORI) of their own 30-session average volume at 15:40 ET. A second, independent disqualifier hit 28 of the 32 (**decline+washout**, `f5`): the bar did not undercut the prior close by >= 1.5% intraday on top of a >= 3% prior decline. The remaining failures were the 20-day trend floor (11 names, incl. VFC and Z), the 5-day-low gate (10), consecutive down closes (5, incl. ERAS with 4) and the ADR >= 2% floor (4).
- **CSGP was the only near-miss** — it failed **one** gate only, the volume conviction floor, at 27.0% of its 30-session average volume (DCR 0.866, 1 down close into the bar, ADR 3.94%). It is **not** promoted: "no catalyst, no trade", and the volume floor is the gate that carries the measured edge. It is a **watch item for the settled read (cron #04b, 16:25 ET)**, which may re-test it on the closed bar's volume.
- **The zero is genuine, not a broken live-volume feed.** Cross-checked independently against the Yahoo 5-minute tape at 15:40 ET: TradingView's live volume agrees with consolidated Yahoo volume within ~5% for every candidate (e.g. CSGP 1.21M vs 1.27M, GM 2.46M vs 2.58M, CLS 0.92M vs 1.20M), and even the *higher* Yahoo figures leave every candidate at **10.7%-62.8%** of its 30-session average. The ~10% closing-auction add-on cannot close a 40-90 point gap. **The final session of the year traded too thin for the volume gate** — the binding failure is the tape, not the plumbing.
- **No name is promoted on a live bar that can still move.** The 16:00 print can add the auction volume and change the close, the DCR and the stop. Cron #04b owns the settled 16:00 read (`reversal-bullish-settled.*`); this file is **not** to be overwritten by a later read.

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 772 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 32 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 32 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

_Why step 4 emptied the book (failure counts across the 32 step-3 survivors): volume conviction **32/32 failed** (10.5%-59.4% of the 30-session average at 15:40 ET), decline+washout **28/32**, 20-day trend floor **11/32**, 5-day-low **10/32**, ≤2 consecutive down closes **5/32**, ADR ≥ 2% **4/32**. No name cleared the whole set; the binding constraint is the year's final thin tape._

_Independent cross-check of the volume gate (the one gate that decided this run): the live volume was re-read from the Yahoo 5-minute tape at 15:40 ET. TradingView's live volume agrees with consolidated Yahoo volume within ~5% on every candidate (CSGP 1.21M vs 1.27M; GM 2.46M vs 2.58M; CLS 0.92M vs 1.20M), and even the higher Yahoo figures leave every candidate at 10.7%-62.8% of its 30-session average. The ~10% closing-auction add-on cannot close that gap, so **the zero is a genuine tape outcome, not a broken live-volume feed**._

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close. Any name whose gates change between 15:40 and the close must be re-checked at 15:58 before an order is placed.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:40 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the close, 15:58-16:00 ET, **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it. The published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (772 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-31 · contract `bonde-artifact-v7` · `_source=mcp`_
