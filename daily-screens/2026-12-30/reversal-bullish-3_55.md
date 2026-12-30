---
status: ok
degraded_sources: 0
run_status: on_time
---

# Bonde Reversal Bullish — Wednesday, 30 December 2026

**OK · 0 candidates of 814 names scanned · year-end volume contraction blocks the volume-conviction gate**

## TL;DR

- **Mechanical passers: 0** of 814 names scanned · mode **LIVE** · signal session **2026-12-30** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — 6 names cleared every candle gate and all 6 failed the history gates; nothing to promote.
- **The candle is read at ~15:40 ET** — the session is ~87% complete, and the 16:00 print can still move the close, the DCR and the stop.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today. Six names cleared every candle gate and all six failed the history gates — see the gate matrix below for exactly where each one fell._

## Promoted ideas

_No idea promoted: no name cleared every gate, so there is no setup to promote and no catalyst to name. The six names that passed the candle gates, and the gate each one failed, are in the gate matrix below._

## Not promoted

_No candidates — the discretionary review has nothing to act on. The candle-gate survivors were never published as candidates because they did not clear the history gates._

## Bonde gate matrix

_Six names cleared every candle gate (DCR, published shadow, hammer, small body, green body, price floor, v >= 290k). Each one then failed the history gates, so none of them is a candidate and none may be promoted. Metrics below are the 15:40 ET read of today's live bar._

| Name | Close | DCR | Body ratio | ADR | Drop days | Vol vs 30d avg | Failed history gates |
|---|---|---|---|---|---|---|---|
| ANT | 153.21 | 0.768 | 0.053 | 8.0% | 2 | 38% | 5-day low, washout, volume conviction |
| BEP | 37.01 | 0.800 | 0.293 | 3.3% | 0 | 43% | 5-day low, washout, volume conviction |
| GMED | 79.00 | 0.756 | 0.030 | 2.3% | 1 | 31% | washout, volume conviction |
| HESM | 31.43 | 0.824 | 0.078 | 1.7% | 0 | 31% | 5-day low, washout, ADR, volume conviction |
| TOST | 33.65 | 0.691 | 0.064 | 3.7% | 2 | 35% | 5-day low, washout, volume conviction |
| TTEK | 34.92 | 0.862 | 0.172 | 2.7% | 1 | 31% | 5-day low, washout, volume conviction |

_Why the washout gate failed, at this read (the gate needs a >= 1.5% intraday undercut of the prior close AND a >= 3% decline over 3 or 5 sessions): ANT undercut 1.8% but was down only 2.4% over three sessions; BEP undercut 1.8% but was UP 6.9% over three sessions; GMED undercut 0.95% and was down 1.5% over three; HESM undercut 0.67% and was up 0.7% over three; TOST undercut 1.04% and was down 2.1% over three; TTEK undercut 0.77% and was down 0.3% over three. Four of the six are also above their prior four-session low, so they are not reversals from a five-day low either._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close >= $5, avg vol(10d) > 1M | 814 |
| 2 | DCR >= 0.60 (close in the top 40% of the day's range) | 6 |
| 3 | + published shadow > body, hammer (lower >= 2x upper), body <= 0.30, GREEN BODY (close >= open), volume >= 290k | 6 |
| 4 | + 5-day low, decline+washout, ADR >= 2%, trend, <=2 consecutive down closes, minv3, avg vol 30d, VOLUME >= 100% of the 30-session mean | 0 |

_The day ended at step 4. The binding gate was VOLUME CONVICTION: every one of the 6 survivors traded between 31% and 43% of its own 30-session average volume. That is not a statement about those six names — it is what the whole market printed (see the volume-contraction bullet in the method section). The washout gate failed all six independently._

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) -> mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The session is ~87% complete at this read; the 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
- **This is a LIVE, PROVISIONAL read.** It is the working list for the close, not a settled one — a name whose gates change between 15:40 and the bell must be re-checked at 15:58 before the order.
- **VOLUME CONTRACTION, NOT A SETUP SCORE — the dominant fact of this session.** Every large name in the universe traded at a fraction of its 30-session average volume in the final week of December: AAPL 32%, MSFT 33%, AMZN 34%, GOOGL 40%, NVDA 39%, META 50% of their 30-session means, measured live at 15:40 ET against shibui's settled series. With the volume-conviction floor at vol_vs_30d_avg_pct >= 100, no name in the universe can clear it on a day like this, whatever its candle looks like. The floor is doing its job on normal days; on this day it is not discriminating setups, it is measuring the calendar.
- **v >= 290,000 uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **vol_vs_30d_avg_pct compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. capitulation = CAPITULATION at >= 150% of that mean, LOW_VOLUME below it.
- **The market-cap gate uses TradingView's live market_cap_basic**, not shibui's valuation table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is c >= 5; names are ordered by VOLUME CONVICTION (vol_vs_30d_avg_pct, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **A 15:40 read UNDERSTATES volume.** The session is ~87% complete at this read and the closing auction adds the rest. (Measured on the earlier 15:55 fire across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%. A 15:40 read is EARLIER than that, so its understatement is larger.) The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **stop_class is published on every row, not buried in prose.** STRUCTURAL = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; BODY_LOW = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; CAPPED = the 2.5% max-loss cap bound the stop; NO_LEGAL_STOP = no stop Bonde's rule accepts, so the name is not a trade. stop_vs_bar_low_pct is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. low_4_prev (the window the gate uses) and low_5_prev (the five-session minimum) are both published, and f1_window_source says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** stop is THE stop - Bonde's rule with the 2.5% max-loss cap. stop_uncapped is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and stop_cap35 is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. body_low, body_stop_pct, shadow_stop_pct and body_stop_degenerate are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys at 15:58-16:00 **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 16:00 close fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (814 names) |
| shibui-finance (bridge) | settled history, latest close | ok — served the settled history for all 6 candle survivors, no Nasdaq fallback used |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |
| series seam (v7) | scanner close vs history series | ok — 12/12 alignment names agree, 0 series mismatches among the 6 survivors |

_Generated by cron #4 reversal-bullish-3:55 · tool tools/reversal_bullish.py · session 2026-12-30 · contract bonde-artifact-v7 · read clock 15:40 ET · _source=mcp_
