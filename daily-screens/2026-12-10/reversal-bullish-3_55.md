# Bonde Reversal Bullish — Thursday, 10 December 2026

## TL;DR

- **Mechanical passers: 0** of 840 names scanned · mode **LIVE** · signal session **2026-12-10** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — no name cleared every published gate today, so there is nothing to promote and no entry to take.
- **The candle is read at ~15:55 ET** — the 16:00 print can still move the close, the DCR and the stop.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

_No idea promoted._ Zero names passed all fourteen published gates, so Bonde's discretionary step had nothing to review — there is no candle that passed, hence no catalyst to weigh, hence no trade. The near-miss set below is published for the watchlist only: **none of them is a candidate and none may be traded.**

## Not promoted

_No mechanical passer existed today, so there is no candidate to promote or reject._

**Near-miss watchlist — NOT candidates.** These names cleared the candle geometry but failed a published gate, so they are outside the candidate set and are not tradable on this screen.

- **CAG** (ConAgra Brands) — passed every gate including the 5-day low, the washout (DCR 0.854, body 0.056, ADR 3.50%, green body, lower shadow 0.355 vs upper 0.065) and failed **only volume conviction: 81.1% of its 30-session mean at the 15:56 ET read**. Not promoted. **Invalidated if** it closes below 13.335 (the signal bar's low).
- **APTV** (Aptiv PLC) — passed every gate (DCR 0.938, body 0.095, green body, lower shadow 0.87 vs upper 0.085) and failed **only volume conviction: 70.3% of its 30-session mean**. Not promoted. **Invalidated if** it closes below 35.40 (the signal bar's low).
- **LTH** (Life Time Group) — passed every gate (DCR 0.699, body 0.089, green body) and failed **only volume conviction: 70.1% of its 30-session mean**. Not promoted. **Invalidated if** it closes below 44.28 (the signal bar's low).
- **MKC** (McCormick) — passed every gate (DCR 0.895, body 0.037, green body) and failed **only volume conviction: 50.8% of its 30-session mean**. Not promoted. **Invalidated if** it closes below 47.20 (the signal bar's low).
- **BF.B** (Brown-Forman Class B) — passed every gate (DCR 0.895, body 0.228, green body) and failed **only volume conviction: 48.4% of its 30-session mean**. Not promoted. **Invalidated if** it closes below 28.24 (the signal bar's low).
- **HAFN** (Hafnia) — cleared **volume conviction** at 118.9% of its 30-session mean but failed the **5-day low** and the **washout**: it is not a reversal at a fresh low after a decline. Not promoted. **Invalidated if** it closes below 9.65.
- **AFRM** (Affirm Holdings) — 94.6% of its 30-session mean and a clean hammer (DCR 0.749), but failed the **long-term-trend gate** (close below 0.92x the 20-session-ago close) and **volume conviction**. Not promoted. **Invalidated if** it closes below 60.13.
- The remaining 13 candle survivors failed **two or more** gates, most often the 5-day low and the decline-with-washout gate (the exhaustion bar did not follow a decline) and volume conviction; none is listed as a name because none is a setup.

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 840 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 21 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 21 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:55 ET, five minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:55 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:55 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:55 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **Why the funnel emptied at step 4 — and why that is a real result, not an early-read artefact.** Every candle survivor was re-examined name-by-name against the history gates in a second pull of the same universe (20 names; the live universe shifted by one name between pulls). **19 of the 20 failed the volume-conviction gate**, and **5 failed that gate and nothing else** (CAG, APTV, LTH, MKC, BF.B). The nearest miss, CAG, sat at **81.1%** of its 30-session mean at the 15:56 ET read; with the typical ~10pp closing-auction uplift that lands near 90%, still short of the 100% gate. The other two near-misses (HAFN, AFRM) failed the 5-day-low / washout and long-term-trend gates, which the close cannot repair. **The empty candidate set is what the published gates produce, not a side effect of reading five minutes early.**
- **Near-miss figures (bar lows, DCR, shadows, volume ratios) come from the 15:57 ET diagnostic pull** of the same TradingView live session, one to two minutes after the screen's own 15:55:30 ET read. The published candidate set is empty, so no candidate row depends on them.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys at 15:55-15:58 **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (840 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-10 · contract `bonde-artifact-v5` · `_source=mcp`_
