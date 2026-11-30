# Bonde Reversal Bullish — Monday, 30 November 2026

## TL;DR

- **Mechanical passers: 0** of 833 names scanned · mode **LIVE** · signal session **2026-11-30** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — the mechanical screen returned **no** passer, so there was nothing for the discretionary review to promote. Bonde's discipline ("select 1 to 3 ideas", "no catalyst, no trade") is met by promoting nothing on a session with no setup.
- **The candle is read at ~15:55 ET** — the 16:00 print can still move the close, the DCR and the stop.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

_No idea promoted: the screen returned **0** mechanical passers, so the discretionary review had nothing to review. No name, no catalyst, no trade._

## Not promoted

_No candidate to review — the screen returned 0 mechanical passers, so there is no non-promoted list. Every one of the 106 names that cleared the candle gates failed the history-side gates, and the two killers were the washout tests, not the tape: on a re-read of the same pull, **105 of 107** failed the decline-and-washout gate (the bar must undercut the prior close by ≥ 1.5% intraday AND the stock must be down ≥ 3% over 3 or 5 sessions) and **102 of 107** were not making a 5-day low; 51 failed ADR ≥ 3% and 22 failed the 20-session trend floor. That is the signature of a **rebound session, not an exhaustion session**: today's tape had no washout to reverse, so a name closing in the top 40% of its range was almost never also making a 5-day low. Nothing to promote, nothing to invalidate._

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 833 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 106 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, volume ≥ 290k | 106 |
| 4 | + 5-day low, decline+washout, ADR ≥ 3%, trend, minv3, avg vol 30d | 0 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:55 ET, five minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:55 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:55 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by DCR then ADR.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys at 15:55-15:58 **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (833 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |

**A note on the JSON report's `history_source: "mixed"`.** That field is derived from the sources that served the **PUBLISHED** candidates, and the published set is empty this session, so the label collapses to `mixed` by construction — it does NOT mean the screen mixed two history providers. On the re-read of the same pull, all 107 names that reached the history gates resolved their settled history from **shibui**, with **zero** Nasdaq fallbacks (`history_fallback_tickers: []`) and zero names dropped for unusable history. The zero is a market outcome, not a data gap.

**A note on the read time.** The candle was read at **15:57:52 ET**, inside Bonde's 15:58–16:00 entry window, so the partial-day volume caveat below applies and the 16:00 print can still move the close, the DCR and the stop.

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-11-30 · contract `bonde-artifact-v4` · `_source=mcp`_
