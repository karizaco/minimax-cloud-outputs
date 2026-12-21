# Bonde Reversal Bullish — Monday, 21 December 2026

## TL;DR

- **Mechanical passers: 0** of 901 names scanned · mode **LIVE** · signal session **2026-12-21** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — the mechanical screen returned **0** passers, so the discretionary step had nothing to narrow. There is no trade to enter into the 16:00 ET close today.
- **The zero is a VOLUME and WASHOUT verdict, not a geometry verdict — and the read is provisional.** The candle gate left 47 survivors of 901 names; of those, 49 of 49 failed the volume-conviction gate (live volume vs its own 30-session mean: median 45%, best 107%) and 47 failed the decline+washout gate. The tape was a melt-up, so the names with the best candle geometry were the ones going UP. This read is live: the candle was read at ~15:40 ET, TWENTY minutes before the close, and the 16:00 print can still move the close, the DCR and the stop.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today. The closest miss was **BXSL** (live volume **107%** of its 30-session mean, the only candle-gate survivor to clear the volume gate): it failed the 5-day-low gate (low 21.86 vs the prior four-session low 21.50 — it is NOT making a 5-day low), the decline+washout gate (+1.8% over 3 sessions — no washout) and the ADR floor (1.84% < 2.0%). It is a slow drift, not a reversal._

## Promoted ideas
_No idea promoted — the screen returned **0** mechanical passers, so no name reached the discretionary step (no catalyst to name, no stop to publish, no invalidation test to set)._
## Not promoted
_No candidates today — the mechanical screen returned zero passers, so there is nothing to review. The near-miss names are described under the Candidates section above._
## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 901 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 47 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 47 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, TWENTY minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close. A name whose gates change between 15:40 and the bell must be re-checked at 15:58 before the order.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:40 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured on earlier runs of this slot: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%) — a 15:40 read carries even less of the day. Measured today: the market ran at roughly half of its own 30-session average volume (SPY 31.6M vs a 60.1M mean; QQQ 35.0M vs 53.9M), and the live volume was confirmed against a second feed (Yahoo/CNBC via the bridge) to within a few percent, so the thin tape is real and not a stale read. The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the 15:58-16:00 ET close (or MOC) **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **WHY THE LIST IS EMPTY (measured, not inferred):** 901 names scanned, 47 survived the candle gates (DCR, hammer, small body, green body, price, 290k volume), and 0 survived the history gates. Per-gate failures across those 47: 5-day low 46, decline+washout 47, volume conviction 49, ADR 7, long-term trend 2, 30-day average volume 1. The reason is visible in the tape: this was a melt-up session (SPY +0.51% at the read; the settled 2026-12-18 advance/decline tally was 692 advancing / 196 declining), so the names with the best hammer geometry were the names going UP — QNT +26.2% over 3 sessions, RAL +9.5%, NTSK +8.8%. A reversal bar needs a WASHOUT first, and a melt-up tape does not produce one; the volume gate then confirmed it, because holiday-week volume was running at about half the 30-session mean.
- **Engine note (this fire):** the published tools/reversal_bullish.py on main calls fetch_history(..., include_today=True) while the function does not accept that keyword — all three mirrors (contents API, raw, jsDelivr) carry the same broken build, so the screen crashed on every run. It was patched locally and minimally: include_today is now accepted and passed through, and when the provider carries the signal session's own bar the history takes one extra row so the four-session window is unchanged. The live slot's provider (shibui) holds no bar for 2026-12-21 yet, so the 5-day-low window was judged through the asserted seam exactly as before; the patch changed no gate value.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (901 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-21 · contract `bonde-artifact-v7` · `_source=mcp`_
