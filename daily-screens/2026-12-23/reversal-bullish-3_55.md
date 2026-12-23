# Bonde Reversal Bullish — Wednesday, 23 December 2026

## TL;DR

- **Mechanical passers: 0** of 891 names scanned · mode **LIVE** · signal session **2026-12-23** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — the screen returned **0** passers, so the discretionary step had nothing to narrow. There is no trade to enter into the 16:00 ET close today. The zero is a **WASHOUT and VOLUME verdict on an UP tape that is running thin**: of the 40 candle survivors that carried usable history, 38 failed the decline+washout gate (no prior flush to reverse from), 35 were not making 5-day lows, and **all 40 failed the volume-conviction gate** (live volume vs its own 30-session mean: best **69.4%**, MSTR).
- **The candle is read at ~15:40 ET, TWENTY minutes before the close, and the read is PROVISIONAL** — the 16:00 print can still move the close, the DCR and the stop. The entry is today's 16:00 close; any name whose gates change between 15:40 and the close must be re-checked at 15:58 before the order.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today. The four closest misses, each one gate away:_

- **CDNS (Cadence Design Systems) — failed ONLY the volume-conviction gate.** Live **276.08** (-0.59% on the day), DCR **0.71**, body ratio 0.04, lower shadow **4.07** vs upper 1.75 (a true hammer), 5-day low **made** (low 271.77 below the prior four-session low 276.845), prior flush **present** (-13.9% on 2026-12-22, and today's low undercut the prior close by 2.14%), ADR 4.2%, 2 consecutive down closes, long-term trend intact. Live volume 1.42M = **62.5%** of its 2.27M 30-session mean. **Catalyst:** the US Export Controls Modernization Act (2026-12-22) — the bill does not name design software, but the market read it as putting EDA tools next on the US-China containment list, which took CDNS -13.9% and SNPS -10.7% in a single session; today CDNS is holding that low with a tight hammer. **Invalidated if** it closes below **271.77** (today's bar low), and it stays a non-trade until its volume reaches 100% of the 30-session mean.
- **IREN (IREN Limited) — failed ONLY the volume-conviction gate.** Live **12.365** (+0.20%), DCR **0.76**, ADR **10.0%** (the most volatile name in the book), 5-day low made (low 11.84), prior flush present (closed 12.34 on 2026-12-22; -13.0% over the three preceding sessions; today's low undercut the prior close by 4.05%), 2 consecutive down closes. Live volume 45.7M = **55.5%** of its 82.3M 30-session mean. **Catalyst:** the bitcoin-miner → AI-cloud pivot — multiyear AI-compute contracts against a capital-intensive build-out, with the stock **-67% quarter-to-date** ($40.65 on Oct 1 → $13.27 on Dec 7) as the market reprices the financing and dilution of that pivot. **Invalidated if** it closes below **11.84** (today's bar low).
- **MSTR (Strategy) — failed four gates** (volume 69.4%, the best in the book; 5-day low; decline+washout; long-term trend). A textbook 0.94-DCR hammer (ADR 6.9%, 0 consecutive down closes) on a stock with **no prior flush** — it is a pullback inside an uptrend, not an exhaustion. Not a reversal setup.
- **ALKS (Alkermes) — failed two gates** (volume 43.8%; decline+washout). Its low 65.00 undercut the prior close by only 0.61%, short of the -1.5% the washout gate needs: the flush is behind it (51.28 on Dec 11 → 69.58 on Dec 18, easing since), so there is nothing to reverse from.

## Promoted ideas

_No idea promoted — the mechanical screen returned **0** passers, so no name reached the discretionary step ("no catalyst, no trade"; "the reversal bar has to jump off the chart"). With no promoted name there is no entry, no stop and no invalidation to publish today._

## Not promoted

- **CDNS** — every gate cleared except the volume-conviction gate (62.5% of the 30-session mean vs the 100% floor). The catalyst is dated and named (export-controls shock, 2026-12-22) and the geometry is the best in the book, but the volume is not there and the gate is not optional. **Invalidated if** it closes below 271.77; becomes a candidate only if volume confirms on a later session.
- **IREN** — same shape: every gate cleared except volume (55.5%). **Invalidated if** it closes below 11.84; a -67% quarter and a capital-intensive AI-cloud build-out are not a reason to take a falling knife on 55% volume.
- **MSTR** — the best volume ratio in the book (69.4%) and the cleanest hammer (DCR 0.94), but no prior flush, no 5-day low and a failed long-term trend: a pullback in an uptrend. **Invalidated if** it loses 58.44 (today's bar low).
- **ALKS** — a good hammer on a stock that has already turned (up 36% from Dec 11 to Dec 18); the decline+washout gate correctly refuses it. **Invalidated if** it closes below 65.00.
- **The remaining 36 candle survivors** each failed the volume gate and at least one history gate (washout 38, 5-day low 35, long-term trend 12, ADR 3, down-closes 3 of the 40 with history). None is a reversal bar off a washout; the full per-name gate tally is in the probe run logged with this fire.

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 891 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 41 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 41 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, TWENTY minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close; a name whose gates change between 15:40 and the bell must be re-checked at 15:58 before the order.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:40 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close. **On today's thin holiday tape that headroom does not exist for anyone** - the best name in the book is at 69.4%, so no close could lift it over the floor.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on. **Today every row was judged on the asserted seam** (`live_bar_seam_asserted`): shibui's latest settled session is 2026-12-22 and it carries no 2026-12-23 bar yet, and **0 names were withheld on a seam mismatch**.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the 15:58-16:00 ET close (or MOC) **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **WHY THE LIST IS EMPTY (measured, not inferred):** 891 names scanned, 41 survived the candle gates (DCR, hammer, small body, green body, price, 290k volume), 40 of them carried usable history, and **0** survived the history gates. Per-gate failures across those 40: **volume conviction 40 of 40**, decline+washout 38, 5-day low 35, long-term trend 12, ADR 3, at most 2 consecutive down closes 3. The tape explains it, and it is the mirror image of a washout tape: **the market is UP on the day** (SPY +0.61%, QQQ +0.95%, IWM +0.38%, DIA +0.51%, read 15:42 ET via `market-recap get_quotes`, cross-checked against a second feed and in agreement) on **thin** participation (SPY 23.5M shares against a 59.5M 30-session mean - **40%**; QQQ 23.4M against 52.4M - **45%**, both means measured over the 30 settled sessions before today). A reversal bar needs a WASHOUT first, and on a rising tape with no 5-day lows being made there is nothing to reverse from. This is the **fourth consecutive zero** (2026-12-18, 2026-12-21, 2026-12-22, 2026-12-23); the first three were volume/washout verdicts on a thin DOWN tape, today is a volume/washout verdict on a thin UP tape - in every case a geometry screen finding nothing to work with, not a broken screen.
- **Engine note (this fire):** the published `tools/reversal_bullish.py` on main still calls `fetch_history(..., include_today=True)` while the function does not accept that keyword, so the screen crashes on every run - all three mirrors (contents API, raw, jsDelivr) carry the same broken build, and main's blob is byte-identical to commit f9b266a (2026-12-18, the v7 commit). It was patched locally and minimally, exactly as the 2026-12-21 and 2026-12-22 runs did: `include_today` is now accepted and threaded through to the history query, which asks for the session's own bar when the provider carries it; the caller drops that bar again, so the four-session window is unchanged and **no gate value was touched**. shibui holds no bar for 2026-12-23 yet, so the 5-day-low window was judged through the asserted seam exactly as before.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1-3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (891 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-23 · contract `bonde-artifact-v7` · `_source=mcp`_
