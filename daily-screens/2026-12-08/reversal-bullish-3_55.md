# Bonde Reversal Bullish — Tuesday, 08 December 2026

## TL;DR

- **Mechanical passers: 0** of 841 names scanned · mode **LIVE** · signal session **2026-12-08** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — no name cleared every Bonde gate, so there is no entry to take today.
- **The candle is read at ~15:55 ET** — the 16:00 print can still move the close, the DCR and the stop. **One gate cleared the whole book: VOLUME CONVICTION** — every near-miss traded at 24–67% of its own 30-session mean against the 100% floor, and the closing auction is worth ~10%, so it cannot rescue them.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

_No idea promoted — zero mechanical passers, so the discretionary review had nothing to narrow and no name reached the entry window._

## Not promoted

_No candidate reached the review stage — no name passed every gate, so there is no non-promoted candidate to account for._

_Closest approach (diagnostic read of the 71 candle-gate survivors, ~15:56 ET). **These are NOT candidates, NOT trades and NOT a watchlist** — each cleared every candle-side gate and failed on exactly ONE history-side gate. They are published so the zero is auditable, not so they can be bought:_

| Ticker | DCR | ADR(20) | Vol vs 30d avg | Gate failed | Why it is not a trade |
|---|---|---|---|---|---|
| AFRM | 0.73 | 4.8% | 50% | volume conviction | no capitulation behind the flush — the session traded half its own 30-session mean |
| CMI | 0.98 | 2.9% | 47% | volume conviction | same: a clean hammer on half-average volume |
| ESI | 0.90 | 3.6% | 24% | volume conviction | a quarter of its own 30-session mean |
| FBIN | 0.70 | 3.6% | 38% | volume conviction | no volume behind the reversal |
| JCI | 0.96 | 3.2% | 37% | volume conviction | no volume behind the reversal |
| NU | 0.70 | 4.0% | 67% | volume conviction | the closest of the nine and still 33 points short of the floor |
| TEX | 0.90 | 4.3% | 38% | volume conviction | no volume behind the reversal |
| TPG | 0.86 | 3.9% | 50% | volume conviction | no volume behind the reversal |
| WDC | 0.71 | 6.6% | 33% | volume conviction | a third of its own 30-session mean |

_A further 62 survivors failed two or more history-side gates; 28 failed the 5-day-low test, 52 the decline/washout test, 20 the long-term-trend test and 19 the ADR ≥ 2% test. The full funnel is in the table above._

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 841 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 71 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 71 |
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

- **Why the book is empty — one gate, not a broken screen.** 71 names cleared every candle-side gate (DCR ≥ 0.60, published shadow > body, hammer, small body, green body, close ≥ $5, volume ≥ 290k) and 70 of them then failed the **volume-conviction** gate (the session must trade at least its own 30-session average). The tape was genuinely thin: SPY traded **70.7%** and QQQ **69.6%** of their own 30-session mean in the prior settled session (2026-12-07, shibui), and the nine near-misses traded 24–67% of their own means. Nothing here is a data defect — the alignment proof resolved 12/12 against shibui's latest settled close, history came from shibui for **every** name (no Nasdaq fallback, no missing history), and the same gate set produced 1 passer on 2026-12-04 and 2026-12-07 and 0 on 2026-12-02 and 2026-12-03.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (841 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-08 · contract `bonde-artifact-v5` · `_source=mcp`_
