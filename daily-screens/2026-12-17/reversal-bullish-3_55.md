# Bonde Reversal Bullish — Thursday, 17 December 2026

**DEGRADED 1 · Bonde reversal bullish 17 Dec · no candidates; Nasdaq fallback timed out**

## TL;DR

- **Mechanical passers: 0** of 869 names scanned · mode **LIVE** · signal session **2026-12-17** · entry at the **16:00 ET close** (MOC), the last print before the bell.
- **Ideas promoted: 0** — no name cleared every gate, so **there is no trade today**; the closest calls are listed under Not promoted with the gate each one failed.
- **The candle is read at ~15:40 ET, twenty minutes before the close** — the 16:00 print can still move the close, the DCR and the stop, and the volume gate is judged on LIVE volume, so any name near the line must be re-checked at **15:58 ET** before the order.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today: **869 names scanned → 39 cleared the candle gates → 0 cleared the history gates.** An independent bell-time re-check at 15:58 ET, on the same live session, also returned **0 passers**._

## Promoted ideas

_No idea promoted. The mechanical screen returned **zero** candidates, so there is nothing to reduce to 1–3 — Bonde’s own rule applies one step earlier: **no setup, no trade**. The closest calls are under Not promoted; none of them is a candidate, and none of them may be bought on this read._

## Not promoted

_No name was promoted. These are the closest calls — each one FAILED the mechanical gate set, so none is a candidate and none is a trade. Reference prices measured at ~15:45 ET on the same live session (the bell-time re-check at 15:58 ET returned 0 passers as well)._

| Name | Gate it passed | Gate it failed | Why it is not promoted | Invalidation test |
|---|---|---|---|---|
| **SCCO** — Southern Copper | candle set (DCR 0.84, green body, hammer, vol 160% of 30d avg) | 5-day low; decline + washout | It is a **melt-up breakout, not a reversal**: +3.9% on the day on the copper rally, so the bar never undercut the prior close and the washout leg is unreachable before the bell. | Invalidated as a reversal unless a later session undercuts 131.89 (the 5-day low / washout level); today’s bar low is 137.41. |
| **SHOP** — Shopify | candle set (DCR 0.94, green body, hammer) | 5-day low; 3/5-session decline; volume conviction | Not washed out — up ~14% in a month, so today’s low (155.88) is above the 5-day low (146.55) and the close is above the 3- and 5-session closes; volume 93% of the 30-session mean. | Invalidated as a reversal unless a session prints a low under 146.55 with the close under 159.30. |
| **JNJ** — Johnson & Johnson | candle set (DCR 0.97, green body, hammer) | decline + washout; volume conviction | The closest structural miss: its low (249.91) came within 0.09% of the 249.70 washout level, but the close stayed above the 3/5-session levels, and volume was 56% of the 30-session mean — it cannot reach 100% at the close. | Invalidated as a reversal unless a session closes under 251.75 with a low under 249.70 on 30-session volume ≥ 100%. |
| **BEP** — Brookfield Renewable | hammer, small body, green body (at 15:45) | 5-day low; washout; volume conviction — and the bar turned **red** by the 16:00 print | A live-read casualty: green with a hammer at 15:45 ET, red and hammer-failed at 16:00 ET. It also never undercut the prior close (low 34.30 vs 33.95 needed). | Invalidated as a reversal unless a session undercuts 33.95 with the close under 33.95. |
| **AJG** — Arthur J. Gallagher | candle set (DCR 0.78, green body) | small body (0.277 at 15:45, 0.362 by the bell); washout; volume conviction | The body widened past the 0.30 limit as the close moved, and the volume was 57% of the 30-session mean; no washout to reverse. | Invalidated as a reversal unless a session closes under 270.29 with a low under 270.65. |
| **BA/PA** — Boeing 6.00% Series A mand-conv preferred | candle set (DCR 0.79, green body, hammer) | 5-day low; washout; volume conviction; 30-session average volume 964k (below the 1M universe floor) | Structurally ineligible, not merely unlucky: the preferred trades under 1M shares a day and never washed out. | Invalidated as a reversal unless a session undercuts 48.57 on 30-session volume ≥ 1M. |

_No name on this list is a candidate: the Candidates table above is empty because the gate set produced nothing, not because the review withheld anything._

## Bonde gate matrix

| Gate (contract v6) | Names failing it, of the 35 candle survivors with full history | Note |
|---|---|---|
| Volume conviction (≥ 100% of the 30-session mean) | 34 | The dominant filter. Judged on a **live** volume read, so it is stricter than the settled test. |
| Prior decline + washout (real washout, 2–3 days) | 31 | The second dominant filter — the tape carried no washouts to reverse. |
| 5-day low | 27 | Requires the bar to sit at the low of the last 5 sessions. |
| Long-term trend (close ≥ 0.92 × close 20d ago) | 8 | Unchanged since 2026-12-17; it still earns its place. |
| At most 2 consecutive down closes | 5 | Contract v6 (2026-12-17). |
| ADR ≥ 2% | 1 | Softened from 3% on 2026-12-02; it removed almost nobody today. |
| Green body, DCR ≥ 0.60, body ≤ 0.30, price ≥ $5, published shadow/hammer | 0 | These are candle-side gates; all 35 survivors had already cleared them before the history gates ran. |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 869 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 39 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 39 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |
| 4a | _of the 39 that cleared the candle gates, how many had usable settled history | 35 (BA/PA was resolved from shibui under `BA-P-A` and fails 4 gates) |
| 4b | _independent bell-time re-check at 15:58 ET on the same live session_ | **0 passers** |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **Why the book is empty: today was a melt-up, not a washout.** At the ~15:45 ET pull, **702 of 869 names in the universe were up** (median +1.54%), with SPY +2.93% and QQQ +3.96% (market-recap, `as_of` 15:51 ET). A reversal-bullish setup needs a name that has been flushed and is now reversing; on a broad rally day there is no flush to reverse, and the two dominant gates (prior-decline washout, 5-day low) removed 31 and 27 of the 35 survivors. The volume-conviction gate removed 34.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close. A name whose gates change between 15:40 and the bell must be **re-checked at 15:58 ET** before the order is placed.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads low at 15:40 ET — the session is only ~87% complete at this read, so the ratio is understated by more than the ~9% measured on the old 15:55 reads. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:40 read UNDERSTATES volume MORE than the old 15:55 read did.** The 90.9%-live-vs-100.3%-settled measurement (51 published rows; worst gaps MKSI 52% -> 101%, DLTR 47% -> 96%) was taken on 15:55 reads, when the session was ~99% done; at 15:40 it is only ~87% done, so the live volume ratio is stretched further below the settled one. The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test — a name sitting just under 100% live may well have cleared it at the close, and a name just over 100% live is a genuine conviction signal.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the close (15:58-16:00 ET, or MOC) **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the close fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (869 names) |
| shibui-finance (bridge) | settled history, latest close | ok for every PUBLISHED candidate (the day-alignment check resolved against shibui's latest settled close) |
| market-recap (bridge) | market state / index backdrop (SPY, QQQ, DIA) | ok — `market_state: open`, `as_of` 15:51 ET; SPY +2.93%, QQQ +3.96% |
| Nasdaq historical API | fallback settled history for tickers shibui lacks | **failed: TimeoutError** on the one fallback ticker (BA/PA), and the fallback was never needed — see the note below |

`degraded_sources: 1`

**Degraded source (1):** the Nasdaq historical fallback timed out on `BA/PA` (Boeing 6.00% Series A mand-conv preferred). It did **not** change the result — the name was resolved directly from shibui, which carries it under the symbol `BA-P-A` (the scanner's slash form is not a shibui symbol), and on that history BA/PA fails four gates: 5-day low, prior-decline washout, volume conviction (44% of its 30-session mean) and the 1M 30-session average-volume universe floor. No published candidate came from the fallback.

**Reading this artifact.** The entry is today's 16:00 close. Nothing in the Candidates table is a candidate — the screen returned zero, and the Not promoted list below is a watchlist of the closest calls, each with the gate it failed. A name whose gates change between the 15:40 ET read and the bell must be re-checked at 15:58 ET before an order is placed; the settled read belongs to cron #04b.

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-17 · contract `bonde-artifact-v6` · `_source=mcp`_
