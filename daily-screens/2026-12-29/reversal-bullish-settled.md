# Bonde Reversal Bullish — Tuesday, 29 December 2026

**OK · none · settled read: the volume floor still empties the book**

- **What the settlement changed vs the 15:40 read:** the candle-side book grew **63 -> 92** (29 bars that only turned valid into the bell); of cron #04's eight named near-misses **ZETA, BLDR and EQT** carried over, while **CLX, VTRS, TGTX, PRMB and DOCS** dropped out on the settled print.
- **The one number:** **0 of 92** settled candle-side survivors cleared the history gates - the volume-conviction floor and the decline+washout gate emptied the book again.
- **The one deviation:** the first pull at 16:26 ET carried stale TradingView bars for three names (ARXS, MTCH, EQX still showed the 12-28 close); the screen was re-run at 16:33 ET and every published name then matched `market-recap get_quotes` to **0.000%**. Full rows: `reversal-bullish-settled.csv`.

## TL;DR

- **Mechanical passers: 0** of 848 names scanned · mode **LIVE** · signal session **2026-12-29** · entry = the **NEXT session's open (30 Dec)** — the 15:58-16:00 ET entry window closed at the 16:00 bell.
- **Ideas promoted: 0** — the settled print produced no mechanical passer, so the discretionary step has nothing to reduce; the near-miss list below is a watchlist, not a trade list.
- **The bar is settled** — read at 16:33 ET and cross-checked against `market-recap get_quotes` (`market_state: post`, `as_of` 16:00 ET): 13/13 published names agree to **0.000%**. The entry is 30 Dec's open, and the stop goes in the morning after that open.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._ The settled print left **92** candle-side survivors (63 at the 15:40 read) and **0** cleared the history gates: the volume-conviction floor and the decline+washout gate emptied the book again.

## Promoted ideas

_No idea promoted._ The settled screen produced **0 mechanical passers**, so the discretionary step has nothing to reduce. A reversal bar that cannot carry its own 30-session average volume, and that has no prior decline with a real washout, is not the bar that jumps off the chart - and no catalyst, no trade ends it here. **Nothing in this file is actionable on 30 Dec.**

## Not promoted

_The mechanical screen published no candidates, so there is no candidate to demote._ The seven near-misses below cleared the candle gates on the settled print and most of the history gates; each is a watch item for the next session, **not** a trade.

- **AHR** (American Healthcare REIT) - the closest name on the settled print: green doji hammer (body ratio 0.000, DCR 0.765), volume **123.1%** of its 30-session mean (the volume floor PASSES), 1 down close, ADR 2.0%, entry 65.61. Failed the 5-day-low gate and the decline+washout gate: the low undercut the prior close by only **0.85%** (the gate needs 1.5%) and the 3-session change is **+0.88%** (the gate needs a 3% decline) - there is no exhaustion to reverse. Invalidated if it closes below **65.17** (the bar low).
- **ZETA** (Zeta Global Holdings) - failed ONLY the volume-conviction gate (57.8% of its 30-session mean, up from 42% at the 15:40 read): green hammer, DCR 0.803, washout -2.00%, 5-day low 35.82, entry 36.76. Not promoted: that one gate is the one the 65-session audit showed carries the edge - names failing only the volume floor averaged +0.07% at T+5 against +0.92% for the passers. Invalidated if it closes below **35.82** (the bar low).
- **BLDR** (Builders FirstSource) - the closing auction pushed it over the volume floor (64% at 15:40 -> **111.9%** settled): DCR 0.943, washout -2.74%, entry 46.79. Failed the decline+washout gate (3-session change -0.23%, 5-session -0.78% - a 3% decline is required) and the long-term-trend gate (the close is 22.8% below the 20-session-ago close - a slide, not exhaustion at support). Invalidated if it closes below **45.47** (the bar low).
- **LINE** (Lineage) - failed the 5-day-low gate and the decline+washout gate: volume 101.1% (passes), DCR 0.914, entry 31.45, 3-session change +1.55% - no decline to reverse. Invalidated if it closes below **31.13** (the bar low).
- **QXO** (QXO, Inc.) - failed the decline+washout gate and the long-term-trend gate: volume 101.9% (passes), DCR 0.975, washout -3.63%, entry 10.75, but the 3-session change is +0.19% (the gate needs a 3% decline) and the close is 10.5% below the 20-session-ago close. Invalidated if it closes below **10.36** (the bar low).
- **EQT** (EQT Corporation) - failed the decline+washout gate, the long-term-trend gate and volume conviction (91.3% of the 30-session mean): DCR 0.944, entry 47.68, 3-session change -1.16%. Invalidated if it closes below **46.49** (the bar low).
- **CAG** (ConAgra Brands) - failed the 5-day-low gate, the decline+washout gate and volume (88.0%): DCR 0.905, entry 13.77, 3-session change +4.16% - the stock has been going up, not washing out. Invalidated if it closes below **13.58** (the bar low).

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 848 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 92 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 92 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

## Method, source health & caveats

- **What the settlement changed vs the 15:40 read.** The candle-side book grew **63 -> 92** (+29): 29 bars only became valid reversal bars into the bell, which is exactly what this slot exists to catch. Of cron #04's eight named near-misses, **ZETA, BLDR and EQT** are still candle-side survivors on the settled print, and **CLX** (body ratio 0.329 > the 0.30 gate), **VTRS** and **TGTX** (both closed BELOW their open - a red bar, not a reversal), **PRMB** (lower shadow 0.30 < 2x its 0.40 upper shadow - the hammer test fails) and **DOCS** (body ratio 0.411 > the 0.30 gate) no longer qualify at all. The settled read was re-derived from this read: no candidate was carried forward from 15:40.
- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-29 numbers.** TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 ET and 16:04 ET reads still carried a PRE-AUCTION print; only the 16:23 ET read carried the official close), so a post-close read must be cross-checked against the `market-recap get_quotes` close (`as_of` 16:00:00 ET) before it is published. If the two disagree by more than ~0.3%, the bar is not settled yet - re-read.
- **The 16:26 ET pull was NOT settled, so it was not published.** TradingView still carried the 12-28 close for three names at 16:26 ET (ARXS 56.58 vs 55.87, MTCH 43.28 vs 42.38, EQX 9.11 vs 8.99 - a 1.25% gap, well over the 0.3% gate). The screen was re-run at 16:33 ET; every published name then matched `market-recap get_quotes` to **0.000%** (13/13, `market_state: post`, `as_of` 16:00 ET). Every number in this file comes from the 16:33 ET re-run.
- **`v ≥ 290,000` is judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares the FULL day's volume with the full-day 30-session mean** (both settled), so no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **The volume numbers in this file are FULL-day numbers, and the closing auction moved them.** `vol_vs_30d_avg_pct` compares the settled session volume with the full-day 30-session mean, so no partial-day discount applies here. Measured today against cron #04's 15:40 read: **BLDR 64% -> 111.9%** (it crossed the floor in the auction), **ZETA 42% -> 57.8%**, **EQT 62% -> 91.3%**. The tape itself stayed light - SPY printed 32.1M shares against a 58.9M 30-session mean that includes the 101.8M printed on 12-18 (quarterly expiry) - so the volume floor still binds market-wide, not on the names.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The entry is the NEXT session's open, and the stop goes in the MORNING AFTER that open.** The 15:58-16:00 ET window closed at the 16:00 bell - it is 30 Dec's open that is actionable, not today's close. Bonde buys at the entry **without a stop**; in this slot the published stop is a LEVEL to take the morning after the 30 Dec open, at the level above. The signal bar's own low (printed before any stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | settled session OHLC for the universe | ok (848 names) - re-pulled at 16:33 ET after the 16:26 ET pull carried stale bars for ARXS, MTCH and EQX |
| shibui-finance (bridge) | settled history, latest close | ok - the day-alignment check resolved against shibui's latest settled close 2026-12-28 (12/12 agree); ok for every published row |
| market-recap (bridge) | the settled-close cross-check (this slot's rule) | ok - 13/13 published names agree with the scanner to **0.000%**, `market_state: post`, `as_of` 16:00 ET |
| Nasdaq (history fallback) | history for names shibui does not carry | failed for **ET** - shibui has no ET series and the Nasdaq call timed out. ET IS a candle-side survivor (DCR 1.000, volume 2.11x its 10-day average) and is **not published**: the screen is blind on that name, exactly as in the 15:40 read |
| series seam (v7) | scanner close vs history series | ok - zero series mismatches across the 92 candle-side survivors |

_Generated by cron #04b `reversal-bullish-settled` · tool `tools/reversal_bullish.py` · session 2026-12-29 · contract `bonde-artifact-v7` · `_source=mcp`_
