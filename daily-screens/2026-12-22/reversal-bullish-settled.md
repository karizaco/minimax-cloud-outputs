# Bonde Reversal Bullish — Tuesday, 22 December 2026

**OK · Bonde reversal bullish settled read · no name cleared every gate on the settled close**

## TL;DR

- **Mechanical passers: 0** of 912 names scanned · mode **LIVE** · signal session **2026-12-22** · entry = the **NEXT session's open (2026-12-23)** — the 15:58-16:00 ET window has closed.
- **Ideas promoted: 0** — the mechanical screen returned **0** passers, so the discretionary step had nothing to narrow: there is no trade to enter, neither into today's close nor into the 2026-12-23 open.
- **This is the SETTLED read of the 2026-12-22 close** — the daily bar finalised and was cross-checked against the 16:00:00 ET quote (0.00% apart), and **no name cleared every gate**, so there is nothing to enter; any actionable entry would be the 2026-12-23 open, with the stop placed that morning after the open.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

_No idea promoted: no name passed every gate on the settled 2026-12-22 close. Bonde's discretionary step ("the reversal bar has to jump off the chart", "no catalyst, no trade") has no candidate to work on._

## Not promoted

_No candidate: the mechanical screen returned zero names, so there is nothing to promote and nothing to watch from this screen._

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 912 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 83 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 83 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

_The funnel is not empty upstream of step 4, but the gates do not intersect: of the 83 candle-gate survivors, 5 cleared the 5-day-low gate, 9 cleared the decline+washout gate and 16 cleared the volume-conviction gate, and **no name cleared the three together** (only AMAT cleared both the 5-day-low and the washout, and it failed the trend and volume-conviction gates)._

_Closest near-misses — each still fails at least one gate, so none is a candidate and none is in the CSV: FLEX (5-day low), EPAM / ARMK / LHX / OMF / CAH / ZWS (5-day low + washout), AAL / ON / QCOM / SMTC (5-day low + volume conviction), MDLN / SMMT / UAL (washout + volume conviction), AMAT (trend + volume conviction)._

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-22 numbers.** TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 ET and 16:04 ET reads still carried a PRE-AUCTION print; only the 16:23 ET read carried the official close), so a post-close read must be cross-checked against the `market-recap get_quotes` close (`as_of` 16:00:00 ET) before it is published. If the two disagree by more than ~0.3%, the bar is not settled yet — re-read.
- **`v ≥ 290,000` is judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares the FULL day's volume with the full-day 30-session mean** (both settled), so no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed in the morning AFTER the entry, not at the entry.** This slot reads AFTER the bell, so the 15:58-16:00 ET window that Bonde buys in **has closed**: the actionable entry is the NEXT session's open (2026-12-23) and the stop goes in that same morning, after that open, at the published level. Bonde buys **without a stop**, so the published stop is a LEVEL to take in the morning, not an order resting on the fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **The settled close was cross-checked against an independent quote source.** The scanner's post-bell bar was compared with `market-recap get_quotes` (Yahoo, `as_of` 16:00:00 ET, `market_state: post`): AAPL 341.54 vs 341.54 — **0.00% apart**, so the bar is the official close, not a pre-auction print (the tolerance for a settled read is ~0.3%). The day-alignment assertion also resolved 12/12 reference names against shibui's latest settled close (2026-12-21).
- **The engine shipped on `main` was broken and was repaired locally before this run.** `tools/reversal_bullish.py` at commit `f9b266a6a8` (contract v7, 2026-12-18) calls `fetch_history(..., include_today=True)` but neither `fetch_history()` nor `shibui_history()` accepts that argument, so every run raised `TypeError: fetch_history() got an unexpected keyword argument 'include_today'` and published nothing. The local copy was repaired by threading `include_today` through `fetch_history()` → `shibui_history()` (and on to the Nasdaq fallback's existing `include=` flag) and by making the settled-history query inclusive of the signal session; **no gate, threshold or ordering was changed**, so the published numbers are the contract's gates. The upstream defect is still live and needs a fix in `karizaco/maxhermes-migration`.
- **What the settlement changed vs the 15:40 live read (cron #04) — and what it did not.** The live read scanned 905 names and left 61 candle survivors; the settled read scanned 912 and left 83 — the closing auction brought in 7 more names and 22 more clean candles. The VOLUME gate is where the settlement moved: at 15:40 all 61 survivors failed volume conviction (best 59.5% of the 30-session mean on partial-day volume), and on the FULL day's volume 16 of 83 clear it. It did not move the outcome: the 5-day-low gate (5 of 83) and the decline+washout gate (9 of 83) still have no common name, so BOTH reads publish zero. **AMAT** is the only name carried in both near-miss sets (trend + volume conviction); the live read's other closest misses, STX and CAVA, are not among the settled read's closest misses.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (912 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | settled-close cross-check + market backdrop | ok — `get_quotes` at `as_of` 16:00:00 ET, `market_state: post`; AAPL 341.54 vs the scanner's 341.54 (0.00%) |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #04b `reversal-bullish-settled` · tool `tools/reversal_bullish.py` (locally repaired — see Method) · session 2026-12-22 · contract `bonde-artifact-v7` · `_source=mcp`_
