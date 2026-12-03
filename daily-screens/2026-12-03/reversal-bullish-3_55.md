# Bonde Reversal Bullish — Thursday, 03 December 2026

## TL;DR

- **Mechanical passers: 0** of 854 names scanned · mode **LIVE** · signal session **2026-12-03** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — no name cleared every v5 gate on today's bar, so there is no idea to promote. "No catalyst, no trade" applies: the discretionary step narrows a screen to 1–3 ideas, it never pads one.
- **The candle is read at ~15:55 ET** — the 16:00 print can still move the close, the DCR and the stop.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

_No idea promoted. The mechanical screen returned **0 passers**, and Bonde's discretionary step narrows a screen to 1–3 ideas — it never pads one. A name that failed a membership gate (green body, DCR ≥ 0.60, ADR ≥ 2%, volume conviction) is not a trade, so nothing is promoted and no catalyst is claimed for any name. The closest names and their exact failing gate are listed under **Not promoted**._

## Not promoted

_No candidate reached this section: the mechanical screen published 0 passers. What follows are the **near-misses** — names that cleared the candle geometry and were rejected by a named v5 gate. They are NOT candidates and are NOT promoted; they are the watchlist. Metrics are from a 15:56 ET re-read (46 candle survivors), and every volume ratio below is a PARTIAL day's volume (the closing auction adds roughly 10%)._

- **NOW** — cleared every candle gate **and volume conviction (113.7% of the 30-session mean)**; failed only the long-term-trend gate (close 87.78 < the 20-session-ago close × 0.92). Not promoted: the trend gate separates exhaustion at support from a long-term downtrend, and the audit showed relaxing it admits names that are stopped out on day 1 more often than they pay. **Invalidated if** close 87.78 falls below **83.95** (the signal bar's low) / the 20-session trend floor is not reclaimed.
- **CAKE** — cleared every gate except volume conviction (52.7% of the 30-session mean): the reversal bar had no volume behind it. Not promoted: no conviction, no trade. **Invalidated if** close 107.00 falls below **102.58** (the signal bar's low).
- **INCY** — cleared every gate except volume conviction (53.6%). Not promoted: no volume behind the reversal. **Invalidated if** close 117.29 falls below **114.49** (the signal bar's low).
- **WYNN** — cleared every gate except volume conviction (42.0%). Not promoted: no volume behind the reversal. **Invalidated if** close 81.775 falls below **80.15** (the signal bar's low).
- **RMD** — cleared every gate except volume conviction (35.8%). Not promoted: the bar printed on a quarter of its normal volume. **Invalidated if** close 234.74 falls below **230.17** (the signal bar's low).
- **GTLB** — cleared every candle gate **and volume conviction (108.6%)** but failed the 5-day-low gate and the decline/washout gate: it was not making a 5-day low and had not washed out. Not promoted: without a washout there is no exhaustion to reverse. **Invalidated if** close 53.90 falls below **51.65** (the signal bar's low).
- **SGHC** — cleared volume conviction (103.0%) but failed the 5-day-low and washout gates: it closed +9.0% on the day, a gap-and-run rather than an exhaustion reversal. Not promoted: the setup is not Bonde's pattern. **Invalidated if** close 11.475 falls below **10.96** (the signal bar's low).
- **COLB** — the closest to the volume line at **95.8%** of the 30-session mean; failed volume conviction **and** the long-term-trend gate. Not promoted: even if the closing auction lifted it over 100%, the trend gate still fails, so it cannot pass today. **Invalidated if** close 27.65 falls below **27.20** (the signal bar's low).
- **PODD** — volume 88.0%; failed volume conviction and the long-term-trend gate. Not promoted: two independent gates. **Invalidated if** close 132.33 falls below **126.50** (the signal bar's low).
- **BSP** — volume 82.8%; failed volume conviction and the long-term-trend gate. Not promoted: two independent gates. **Invalidated if** close 42.41 falls below **40.49** (the signal bar's low).

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 854 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 49 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 49 |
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
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys at 15:55-15:58 **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.
- **Why the result is 0 — and it is not an artefact of the partial bar.** Per-gate failure counts over the 46 candle survivors re-read at 15:56 ET: volume conviction failed for **43**, the decline/washout gate for **34**, the 5-day-low gate for **23**, ADR ≥ 2% for **8** and the long-term-trend gate for **8**. The volume gate is the dominant one and it is judged on a partial day's volume, so it reads low — but the other four gates are decided by today's LOW and by settled history, both already final, and each of them independently blocks most of the field. Only **NOW**, **GTLB** and **SGHC** cleared volume conviction outright, and each of those fails a different gate. A settled 16:00 close could therefore promote a name only by clearing the trend, washout or 5-day-low gates, not by lifting volume alone.
- **No name was promoted, so no catalyst is claimed anywhere in this artifact.** A catalyst would have to be named per idea, and there is no idea.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (854 names) |
| shibui-finance (bridge) | settled history, latest close | ok — the day-alignment check resolved against shibui's latest settled close (2026-12-02); the 15:56 ET re-read resolved 46/46 names' history from shibui with **zero Nasdaq fallbacks** |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-03 · contract `bonde-artifact-v5` · `_source=mcp`_
