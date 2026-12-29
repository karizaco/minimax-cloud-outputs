# Bonde Reversal Bullish — Tuesday, 29 December 2026

**OK · none · thin tape, no name cleared the volume floor**

## TL;DR

- **Mechanical passers: 0** of 834 names scanned · mode **LIVE** · signal session **2026-12-29** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — no name passed the mechanical gates, so there is nothing to promote; the watchlist below is a near-miss set, not a trade list.
- **The candle is read at ~15:40 ET** — the 16:00 print can still move the close, the DCR and the stop; re-check any name gates at 15:58 before the order goes in.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_Zero mechanical passers._ The volume-conviction floor cleared **0 of 63** names that survived the candle-side gates: today tape is running at a median **29%** of the 30-session mean volume (max 64%, BLDR), so no reversal bar can carry the volume the gate demands. The decline+washout gate failed 60 of 63, the 5-day-low gate 53 of 63, ADR 24 of 63, the long-term-trend gate 5 of 63 and minv3 2 of 63.

## Promoted ideas

_No idea promoted._ The screen produced **0 mechanical passers**, so the discretionary step has nothing to reduce. A reversal bar that cannot carry its own 30-session average volume is not the bar that jumps off the chart, and no catalyst, no trade ends it there — **nothing in this list is actionable into the close.**

## Not promoted

_The mechanical screen published no candidates, so there is no candidate to demote._ The eight near-misses below cleared the candle-side gates and most of the history-side gates; each is a watch item for cron #04b 16:25 ET settled read, **not** a trade.

- **ZETA** (Zeta Global Holdings) — cleared **every** gate except volume conviction (42% of the 30-session mean): green hammer, DCR 0.91, ADR 5.31%, 1 down close, 5-day low 35.90, entry ~36.88, body-low stop 36.60. Not promoted: the volume floor is the one gate the 65-session audit showed carries the edge (the fail-only-volume cohort averaged +0.07% at T+5 against +0.92% for the passers). Invalidated if it closes below **35.82** (the bar low).
- **CLX** (Clorox) — failed the washout and volume (52% of the 30-session mean): DCR 0.69, ADR 2.45%, 1 down close, entry ~103.66, structural stop 102.53 (the bar low). Not promoted: no washout — the low never undercut the prior close by 1.5%, so there is no exhaustion to reverse — and no volume. Invalidated if it closes below **102.53**.
- **VTRS** (Viatris) — failed the washout and volume (49%): DCR 0.83, ADR 2.69%, entry ~19.33, body-low stop 19.31, bar low 18.83. Not promoted: no washout, no volume. Invalidated if it closes below **18.83**.
- **TGTX** (TG Therapeutics) — failed the washout and volume (38%): DCR 0.91, ADR 3.75%, 2 down closes, entry ~64.97, body-low stop 64.70, bar low 63.75. Not promoted: no washout, no volume, and the stop sits inside the bar range. Invalidated if it closes below **63.75**.
- **PRMB** (Primo Brands) — failed the washout and volume (33%): DCR 0.79, ADR 3.14%, entry ~21.32, body-low stop 21.21, bar low 20.91. Not promoted: no washout, no volume. Invalidated if it closes below **20.91**.
- **DOCS** (Doximity) — failed the washout and volume (31%): DCR 0.93, ADR 3.25%, entry ~30.11, body-low stop 30.05, bar low 29.73. Not promoted: no washout, no volume. Invalidated if it closes below **29.73**.
- **BLDR** (Builders FirstSource) — the best volume ratio of the day (64% of the 30-session mean) but it failed the washout, the long-term-trend gate and volume: DCR 0.88, ADR 4.18%, entry ~46.55, body-low stop 46.39, bar low 45.47. Not promoted: no washout, and the close sits below 92% of the 20-session-ago close — a slide, not exhaustion at support. Invalidated if it closes below **45.47**.
- **EQT** (EQT Corp) — 62% of the 30-session mean, DCR 0.99, but it failed the washout, the long-term-trend gate and volume: ADR 2.66%, entry ~47.63, body-low stop 47.40, bar low 46.49. Not promoted: the same two gates as BLDR. Invalidated if it closes below **46.49**.

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 834 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 63 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 63 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

**Why step 4 emptied the book** (failures counted over the 63 names that reached the history gates):

| Gate | Failed |
|---|---|
| Volume conviction (≥ 100% of the 30-session mean) | **63 / 63** |
| Decline + washout | 60 / 63 |
| 5-day low | 53 / 63 |
| ADR ≥ 2% | 24 / 63 |
| Long-term trend | 5 / 63 |
| minv3 | 2 / 63 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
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
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the close **without a stop** — in this slot the entry is the 16:00 close — and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

- **This is the LIVE, PROVISIONAL read, and it stays provisional.** The bar was read at 15:40 ET with ~87% of the session formed; the 16:00 print can still move the close, the DCR, the stop and the gates. A name whose gates change between 15:40 and the close must be re-checked at 15:58 before the order goes in. The **settled** read belongs to cron #04b at 16:25 ET (`reversal-bullish-settled.md`) — this file is never overwritten with it.
- **The volume floor binds on the MARKET today, not on the names.** SPY is 736.32 (-0.32%) on 23.7M shares at 15:42 ET (market-recap → Yahoo, cross-checked against CNBC), against a 30-session mean of 58.9M that includes the **101.8M** printed on 12-18 (quarterly expiry); the last five settled sessions ran 28.0M-50.0M. The 63 candle-side survivors run at a median **29%** of the 30-session mean and **44%** of their own last-five-session mean, and the live volume is confirmed current (TradingView vs Yahoo: BLDR 1.26M vs 1.35M, CLX 1.13M vs 1.21M). So `vol_vs_30d_avg_pct >= 100` is unreachable today, and the near-miss list shows the same spread (ZETA 42%, EQT 62%, BLDR 64%).
- **One candidate could not be screened at all:** ET (Energy Transfer) — shibui returned no history for it and the documented Nasdaq fallback timed out. It was not published and no published row was degraded, but the screen is blind on that name.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (834 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (none published today; the day-alignment check resolved against shibui's latest settled close 2026-12-28). ET had no shibui history and its Nasdaq fallback timed out — not published, not degraded |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-29 · contract `bonde-artifact-v7` · `_source=mcp`_
