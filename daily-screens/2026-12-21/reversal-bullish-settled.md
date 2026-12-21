# Bonde Reversal Bullish — Monday, 21 December 2026 · SETTLED read (16:25 ET)

**OK · Bonde reversal bullish (settled) · no name passed the full gate set**

## TL;DR

- **Mechanical passers: 0** of 911 names scanned · mode **LIVE** · signal session **2026-12-21** · the 15:58–16:00 ET entry window has closed, so the entry is the **NEXT session's open (Tue 2026-12-22)**.
- **Ideas promoted: 0** — the mechanical screen returned **0** passers, so the discretionary step had nothing to narrow: there is no Bonde reversal to enter at tomorrow's open, and no stop to publish.
- **The zero is a WASHOUT verdict, not a geometry verdict — and this read is FINAL.** The candle gate left **54** survivors of 911 names; **53 failed the decline+washout gate** and **52 failed the 5-day-low gate** (51 failed both). Volume conviction was never the problem: **12 of the 54 cleared the 100%-of-30-session-mean gate**, and 11 of those 12 failed only the two washout gates. The tape was a broad melt-up (SPY +0.56% to 731.48, QQQ +0.19%), so nothing made a fresh 5-day low after a flush. The bar is the **settled 16:00 close**, cross-checked against `market-recap get_quotes` (14/14 names agree to 0.00%), so the entry is tomorrow's open, not today's close.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today. The settled read's closest misses: **TTAN** (ServiceTitan, volume **145%** of its 30-session mean, ADR 6.07%) and **SKYD** (Skydance, **161%** — the only survivor in capitulation-grade volume) fail the same two gates: no 5-day low (**TTAN** low 68.40 vs the prior four-session low 64.86; **SKYD** 8.01 vs 7.62) and no prior decline to wash out (**TTAN** closed 4.6% ABOVE its 3-session close of 67.33; **SKYD** 10.5% above 7.64). **POR** (Portland General) is the only survivor to clear both the volume gate (149%) and the 5-day-low gate (low 43.72 vs the prior low 43.77); it fails the washout (closed 0.3% below its 3-session close) and the ADR floor (1.82% < 2.0%)._

## Promoted ideas

_No idea promoted — the mechanical screen returned **0** mechanical passers, so no name reached the discretionary step (no catalyst to name, no stop to publish, no invalidation test to set)._

## Not promoted

_No candidates today — the mechanical screen returned zero passers, so there is nothing to review. The closest misses are named under the Candidates section above; for each of them the invalidation level is the signal bar's low, and each is only worth re-reading if it makes a fresh 5-day low after a 3%+ flush on volume at or above its own 30-session mean._

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 911 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 54 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 54 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

_Step 4 is where the day died: of the 54 candle survivors, 53 failed the decline+washout gate, 52 failed the 5-day-low gate, 42 failed the volume-conviction gate (12 cleared it), 8 failed the ADR floor, 4 the long-term-trend gate and 1 the ≤2-down-closes rule. Nothing was excluded for a stale or partial print._

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The bar is SETTLED and it was cross-checked, not assumed.** `market-recap get_quotes` (Yahoo, `as_of` 16:00:00 ET, `market_state: post`) agrees with the scanner's close on **14/14** names checked — SPY, QQQ, DIA, IWM and the ten closest misses — at **0.00% difference on every one**, far inside the 0.3% tolerance that would have forced a re-read. The scanner's 16:00 close IS the official close.
- **What changed vs the 15:40 ET live read (cron #04):** the universe went 901 -> 911 names and the candle gate left 47 -> 54 survivors, but **the verdict did not change — 0 passers in both reads**. The live read's closest miss, **BXSL**, dropped out at the candle stage on the settled print: DCR **0.44** (below the 0.60 gate), a **RED** body (close 21.97 vs open 22.00) and a failed hammer test, so it never reached the history gates. No name was promoted at 15:40 and none is promoted now.
- **The published engine needed a local repair to run at all.** `tools/reversal_bullish.py` on `main` carried a v7 defect: the call site passed `include_today=True` while `fetch_history()` did not accept it, so the script raised `TypeError` on every run. The repair adds that intended pass-through to the history helpers — **no gate, threshold, ranking, stop rule or artifact field was changed**. shibui carried no bar for the signal session (its newest bar is 2026-12-18), so every row is judged on the **asserted seam** (`f1_window_source: live_bar_seam_asserted`), exactly as v7 prescribes when the provider cannot serve the session. The defect is reported here and still needs a fix in the repo.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-21 numbers.** TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 ET and 16:04 ET reads still carried a PRE-AUCTION print; only the 16:23 ET read carried the official close), so a post-close read must be cross-checked against the `market-recap get_quotes` close (`as_of` 16:00:00 ET) before it is published. If the two disagree by more than ~0.3%, the bar is not settled yet — re-read.
- **`v ≥ 290,000` is judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares the FULL day's volume with the full-day 30-session mean** (both settled), so no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **This is the SETTLED read, so no partial-day discount applies to the volume gate.** `v >= 290,000` and `vol_vs_30d_avg_pct` are both judged on the FULL day's volume against the full-day 30-session mean. The live slot's caveat — the closing auction adds roughly 10% of the day's shares after a 15:40 read — does NOT apply here, and no name is disadvantaged by a stale volume.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The entry is the NEXT session's open; the stop goes in the morning AFTER that open.** This slot fires at 16:25 ET, so Bonde's 15:58–16:00 ET entry window (and the MOC alternative) has CLOSED — the actionable entry is the next session's open, 2026-12-22. Bonde buys without a stop, so the published stop is a LEVEL to take the morning after that open, not an order resting on a fill. The signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (911 names) |
| shibui-finance (bridge) | settled history, latest close | ok (settled history through 2026-12-18; the day-alignment check resolved against shibui's latest settled close; no PUBLISHED candidate this run) |
| market-recap (bridge) | settled-close cross-check + index backdrop | ok (14/14 closes agree with the scanner at 0.00%; SPY 731.48, QQQ 677.99, DIA 497.30, IWM 267.60) |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #04b `reversal-bullish-settled` — the SETTLED slot, 16:25 ET · tool `tools/reversal_bullish.py` · session 2026-12-21 · contract `bonde-artifact-v7` · `_source=mcp`_
