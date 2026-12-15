# Bonde Reversal Bullish — SETTLED · Tuesday, 15 December 2026

**OK · reversal-bullish-settled, no qualifying name · zero names cleared every gate on the settled close**

## TL;DR

- **Mechanical passers: 0** of 857 names scanned · mode **LIVE** · signal session **2026-12-15** · the SETTLED 16:00 ET close, read at 16:25 ET (`candle_settled: true`).
- **Ideas promoted: 0** — no name cleared every gate on the settled close, so there is no entry, no stop and no idea to publish.
- **The entry would be the NEXT session's open (Wed 16 Dec)** — the 15:58-16:00 ET window closed at the bell, so any stop goes in the morning AFTER that open, at the published level.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate on the settled 2026-12-15 close._

## Promoted ideas

**No idea was promoted.** The screen returned zero names that cleared every gate on the settled close, so the discretionary step had nothing to reduce: no entry is published and no stop is published.

## Not promoted

These 9 names cleared the CANDLE gates on the settled close (DCR >= 0.60, shadow > body, hammer, small body, GREEN body, close >= $5, volume >= 290k) and were then killed by the history gates. They are listed so the near-miss structure is visible, not as trades. **Each one fails its invalidation test, so none of them is an entry.**

| Ticker | Company | Settled close | DCR | ADR(20) | Vol vs 30d avg | Gate it failed | Invalidated if |
|---|---|---|---|---|---|---|---|
| BRKR | Bruker Corporation | 54.83 | 0.78 | 4.78% | 69% | washout + trend + volume conviction | the volume-conviction floor (69% of the 30-session mean) is not met, and the bar is not a 5-day low |
| DKNG | DraftKings Inc. | 16.10 | 0.69 | 5.27% | 106% | trend | the long-term trend gate is not met, so the reversal has no trend to rejoin |
| FROG | JFrog Ltd. | 106.72 | 0.72 | 7.17% | 78% | 5-day low + volume conviction | the bar is not the 5-day low and volume is 78% of the 30-session mean |
| FTNT | Fortinet, Inc. | 171.60 | 0.69 | 5.51% | 73% | volume conviction | the session traded 73% of its own 30-session mean volume |
| GLBE | Global-E Online Ltd. | 36.53 | 0.83 | 4.69% | 75% | washout + trend + volume conviction | the bar is not a qualifying washout and volume is 75% of the 30-session mean |
| GTLB | GitLab Inc. | 48.15 | 0.87 | 6.12% | 89% | volume conviction | the session traded 89% of its own 30-session mean volume |
| MDLN | Medline Inc. | 41.17 | 0.84 | 3.95% | 85% | 5-day low + washout + volume conviction | the bar is neither the 5-day low nor a qualifying washout, and volume is 85% of the mean |
| MDT | Medtronic plc. | 94.28 | 0.71 | 2.56% | 101% | 5-day low + washout + trend | the bar is not the 5-day low and the decline is not a qualifying washout |
| TTAN | ServiceTitan, Inc. | 71.33 | 0.73 | 5.96% | 108% | trend | the long-term trend gate is not met |

_Failure counts across the 9: volume conviction 6, trend 5, decline+washout 4, 5-day low 3. Two names (DKNG, TTAN) missed on the trend gate alone — the closest calls of the day, and neither is a trade, because the gate is not discretionary._

## Bonde gate matrix

_No name cleared every gate, so there is no published candidate and no published stop. The matrix below is the near-miss view of the 9 candle-gate survivors._

| Gate | Published value | Survivors failing it |
|---|---|---|
| DCR | >= 0.60 | 0 |
| Shadow > body, hammer (lower >= 2x upper), body <= 0.30, GREEN body | all | 0 |
| 5-day low | required | BRKR, FROG, MDLN, MDT |
| Decline + washout (>= 1.5% intraday undercut, >= 3% over 3 or 5 sessions) | required | BRKR, GLBE, MDLN, MDT |
| ADR(20) | >= 2% | 0 |
| Long-term trend | required | BRKR, DKNG, GLBE, MDT, TTAN |
| Volume conviction | >= 100% of the 30-session mean | BRKR, FROG, FTNT, GLBE, GTLB, MDLN |
| Price floor | close >= $5 | 0 |
| Market cap | > $5B | 0 |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 857 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 9 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 9 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

**What settlement changed.** Cron #04's 15:40 ET live read (the provisional, pre-auction print) scanned 849 names and had 23 past the candle stage; this settled 16:25 ET read scanned 857 and has 9. The closing auction took 14 names out of the candle stage — their provisional print had the close in the top of the range and the settled close no longer did. Volume moved the other way: the auction adds roughly 10% of the day's shares, so the settled read judges volume on the FULL day and is the lenient side of the volume gate. **Both reads end at zero passers**, so the settled read added no tradeable name and removed none: the live read promoted 0 and carried 0 candidates, and the settled read promotes 0 and carries 0. The 9 names listed under 'Not promoted' are the ones whose candle shape SURVIVED the settlement — the other 14 lost their qualifying print at the close. The two files sit side by side and describe the same session from two clocks: cron #04's live read (provisional, entry = today's close) and this settled read (final, entry = the next session's open).

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-15 numbers** (engine: `candle_settled: true`, read at 16:25 ET). TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 ET and 16:04 ET reads still carried a PRE-AUCTION print; only the 16:23 ET read carried the official close), so a post-close read must be cross-checked against the `market-recap get_quotes` close (`as_of` 16:00:00 ET) before it is published. **The cross-check was run: SPY 688.57 (-1.27%), QQQ 626.53 (-0.83%), IWM 256.57 (-1.27%), all `market_state: post`, `as_of` 16:00:00 ET** — the session is closed and the bar is settled. There is no published candidate price to compare inside the 0.3% tolerance, because the candidate set is empty.
- **`v ≥ 290,000` is judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares the FULL day's volume with the full-day 30-session mean** (both settled), so no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A live 15:40-15:58 read UNDERSTATES volume** (that is cron #04's read; this slot judged volume on the FULL settled day, so it is the lenient side of the volume gate). The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **THIS SLOT'S ENTRY IS THE NEXT SESSION'S OPEN, and the stop goes in the morning AFTER that open.** The 15:58-16:00 ET window has closed — cron #04's entry was today's close; this slot's actionable entry is the **next session's open (Wed 16 Dec)**, and the stop level is placed the morning after that open. The published stop is a LEVEL to take in the morning, not an order resting on an entry that no longer exists, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (857 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | settle cross-check (market state / close) | ok — SPY / QQQ / IWM, `market_state: post`, `as_of` 16:00:00 ET |

_Generated by cron #04b `reversal-bullish-settled` · tool `tools/reversal_bullish.py` · session 2026-12-15 · contract `bonde-artifact-v5` · `_source=mcp`_
