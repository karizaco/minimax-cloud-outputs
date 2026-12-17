# Bonde Reversal Bullish — Thursday, 17 December 2026

**OK · Bonde reversal bullish settled 17 Dec · zero passers; entry is the next session's open**

## TL;DR

- **Mechanical passers: 0** of 888 names scanned · mode **LIVE** · signal session **2026-12-17** · the bar is the **settled 16:00 ET close** (read at 16:25 ET, `candle_settled: true`). **The entry is the NEXT session's open — Friday 18 Dec** — the 15:58–16:00 ET entry window has closed.
- **Ideas promoted: 0** — no name cleared every gate, so **there is no trade**: the settled book is empty. The closest calls are under *Not promoted*, each with the gate it failed.
- **The caveat that changes how this must be read:** this is a **planning artifact, not an executable signal** — there is no entry to take on this print, and the stop (Bonde's body-low level) would go in **the morning AFTER the next session's open**, not on this bar.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate on the settled 2026-12-17 bar: **888 names scanned → 36 cleared the candle gates → 35 had usable settled history → 0 cleared the history gates.**_

## Promoted ideas

_No idea promoted. The mechanical screen returned **zero** candidates, so there is nothing to reduce to 1–3 ideas — Bonde's rule applies one step earlier: **no setup, no trade**. Nothing on the watchlist below may be bought on this read._

## Not promoted

_No name was promoted. These are the closest calls on the SETTLED bar — each one FAILED the mechanical gate set, so none is a candidate and none is a trade. Reference prices are the settled 2026-12-17 close (cross-checked against `market-recap get_quotes`, 0.00% difference on every name below)._

| Name | Gate it passed | Gate it failed | Why it is not promoted | Invalidation test |
|---|---|---|---|---|
| **SHOP** — Shopify | candle set: DCR 0.92, green body (0.23), hammer, volume 234% of the 30-session mean | 5-day low; decline + washout | Not a reversal: the bar closed 166.63 off a 155.88 low, well above the 5-day low 146.55, and the close is +1.46% vs the 3-session close and +13.97% vs the 5-session close — nothing was flushed to reverse. | Invalidated as a reversal unless a session undercuts 146.55 with the close under its 3-session close; today's bar low is 155.88. |
| **JNJ** — Johnson & Johnson | candle set: DCR 0.89, green body (0.12), hammer | prior-decline washout; volume conviction | Closest structural miss: the low 249.91 came within 0.08% of the 249.70 washout level (-1.5% off the 253.50 prior close) but never undercut it, the close held above the 3- and 5-session closes, and volume was 97% of the 30-session mean — the flush was not there. | Invalidated unless a session closes under 249.70 on 30-session volume ≥ 100%; today's bar low is 249.91. |
| **ALKS** — Alkermes | candle set: DCR 0.77, green body (0.27), hammer, volume 171% | 5-day low; decline + washout | A melt-up, not an exhaustion: +29.4% over three sessions and +36.4% over five, and today's low 67.39 sits far above the 5-day low 50.85. | Invalidated as a reversal unless a session undercuts 50.85 with the close under its 3-session close; today's bar low is 67.39. |
| **NUE** — Nucor | candle set: DCR 0.99, small body (0.09), green, hammer, volume 140% | 5-day low; decline + washout | A breakout, not a reversal: +4.13% on the day, the close 253.73 is +3.62% above its 3-session close, and the 5-day low 238.51 sits below today's low 242.80. | Invalidated as a reversal unless a session undercuts 238.51 with the close under its 3-session close; today's bar low is 242.80. |
| **RCL** — Royal Caribbean | candle set: DCR 0.99, small body (0.08), green, hammer, volume 135% | prior-decline washout; ≤2 consecutive down closes | The undercut was 1.36% short of the -1.5% requirement (low 302.01 vs the 301.58 level), and three down closes in a row (contract v6) is a slide, not an exhaustion. | Invalidated unless a session prints a low under 301.58 with at most 2 down closes into the bar; today's bar low is 302.01. |
| **OC** — Owens Corning | candle set: DCR 0.82, green body (0.21), hammer, volume 120% | 5-day low; decline + washout | The intraday undercut was real (low 125.96, -2.41% vs the prior close) but the close never fell 3% below its 3- or 5-session close (+2.68% / -0.71%), and today's low still sits above the 5-day low 124.90. | Invalidated as a reversal unless a session undercuts 124.90 and closes ≥3% below its 3- or 5-session close; today's bar low is 125.96. |
| **BAH** — Booz Allen Hamilton | candle set: DCR 0.85, doji body (0.03), green, hammer | volume conviction; ≤2 consecutive down closes | It is a slide, not an exhaustion: four consecutive down closes (-7.0% over five sessions) and 91% of the 30-session mean volume — exactly the cohort contract v6 removes. | Invalidated unless a session reverses the slide on volume ≥ 100% of the 30-session mean; today's bar low is 99.82. |
| **MRSH** — Marsh & McLennan | candle set: DCR 0.74, green body (0.10), hammer | prior-decline washout; volume conviction | The undercut was there (low 203.15 vs the 203.64 washout level) but the close never fell 3% below its 3- or 5-session close (-1.17% / -1.49%), and volume was 94% of the 30-session mean. | Invalidated unless a session undercuts 203.64 and closes ≥3% below its 3- or 5-session close; today's bar low is 203.15. |

**What the settlement changed against cron #04's 15:40 ET live read.** Carried into the settled candle set: **SHOP** and **JNJ** — and both still fail the same history gates, so the final print added nothing for them. Knocked out by the final print: **SCCO** (settled body 0.41, over the 0.30 limit), **AJG** (settled body 0.42), **BEP** (the settled bar turned red, 34.73 close vs a 34.75 open) and **BA/PA** (DCR 0.58 and a red body). The settled universe was 888 names against 869 at 15:40, and 36 cleared the candle gates against 39; cron #04's independent 15:58 ET bell-time re-check also returned **0 passers**. **The verdict is unchanged: zero candidates in both reads, so the settlement added no trade.**

**One name could not be evaluated.** **BIP** cleared the candle gates, but shibui carries only 17 settled sessions for it (the screen needs 21 for the 20-session trend gate), so it was dropped before the history gates ran. On the 14 gates that *are* computable from those 17 bars, BIP fails the 5-day low, the prior-decline washout, the ≤2-down-closes rule and volume conviction (60% of its 30-session mean) — so the gap does not change the result.

## Bonde gate matrix

| Gate (contract v6) | Names failing it, of the 35 candle survivors with usable history | Note |
|---|---|---|
| Prior decline + washout (a real flush to reverse) | 31 | The dominant filter. The tape carried no washouts to reverse. |
| 5-day low | 29 | Requires the bar to sit at the low of the last 5 sessions. |
| Volume conviction (≥ 100% of the 30-session mean) | 20 | Judged on the **settled** full-day volume here, so it is the settled test, not the stricter live one. |
| Long-term trend (close ≥ 0.92 × close 20d ago) | 6 | Unchanged since 2026-12-17; it still earns its place. |
| At most 2 consecutive down closes | 5 | Contract v6 (2026-12-17): a third down close is a slide, not an exhaustion. |
| ADR ≥ 2% | 1 | Softened from 3% on 2026-12-02; it removed almost nobody today. |
| 30-session average volume > 1M (universe floor) | 1 | One name traded too little to sit in Bonde's universe. |
| Green body, DCR ≥ 0.60, body ≤ 0.30, price ≥ $5, published shadow/hammer, volume ≥ 290k | 0 | Candle-side gates; all 35 survivors had already cleared them. |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 888 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 36 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 36 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |
| 4a | _of the 36 candle survivors, how many had usable settled history_ | 35 (BIP had only 17 sessions in shibui — see the caveat) |
| 4b | _cron #04's 15:40 ET live read, and its independent 15:58 ET bell-time re-check_ | **0 passers / 0 passers** |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied. shibui's newest settled session was 2026-12-16, i.e. yesterday — this read is today's live session, not yesterday's candle.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-17 numbers.** The engine reports `candle_settled: true`. TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 and 16:04 reads still carried a PRE-AUCTION print; only the 16:23 read carried the official close), so a post-close read is cross-checked against `market-recap get_quotes` (`as_of` 16:00:00 ET, `market_state: post`).
- **Cross-check passed:** every published close below was matched against `market-recap get_quotes` at the maximum tolerance — **0.00% difference on all 13 names checked** (SHOP 166.63, JNJ 252.92, ALKS 69.01, NUE 253.73, RCL 307.08, OC 129.26, DOCS 28.70, MRSH 205.65, BAH 102.08, PCOR 73.79, ISRG 410.22, SEI 68.66, and SCCO 139.35). The bar is settled; there is no provisional print in this artifact.
- **THE ENTRY IS THE NEXT SESSION'S OPEN (Friday 18 Dec 2026), and the stop goes in the MORNING AFTER THAT OPEN.** This slot fires at 16:25 ET, so the 15:58–16:00 ET entry window has closed — Bonde's own live 3.58–4PM/MOC entry is no longer available for this bar, and this artifact must not be read as an order to buy at the 16:00 close. (This is the settled slot's amendment of the engine's live-slot bullet, which says "Bonde buys at 15:55-15:58 without a stop".)
- **The stop, when a name does qualify, is Bonde's own rule:** the low of the candle body by default, the signal bar's low as his sanctioned alternative (legal only within 2.5% of the entry), `stop_class` published on every row, and **placed the next morning after the entry** — not on the fill.
- **Why the book is empty: today was a melt-up, not a washout.** SPY closed **719.05 (+3.29%)**, QQQ **667.39 (+4.45%)**, DIA **490.23 (+2.25%)** (`as_of` 16:00:00 ET, `market_state: post`). A reversal-bullish setup needs a name that has been flushed and is now reversing; on a broad rally day there is no flush to reverse, so the two dominant gates (prior-decline washout, 5-day low) removed 31 and 29 of the 35 survivors.
- **`v ≥ 290,000` and `vol_vs_30d_avg_pct` are judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes and no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of the 30-session mean, `LOW_VOLUME` below it.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the signal bar.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them.
- **The volume-conviction gate (2026-12-02) is unchanged by the 2026-12-17 re-test:** over 65 rebuilt sessions (2026-09-16 → 2026-12-16) the names that failed ONLY that floor averaged +0.07% at T+5 against +0.92% for the passers, so the floor stays at 100%. The new gate in contract v6 is **at most 2 consecutive down closes into the signal bar** (the removed cohort averages +0.27% at T+5 against +1.22% for the kept book).
- **Bonde's discretionary step is mandatory** — the mechanical screen returns candidates, then the review reduces them to 1–3 ideas ("no catalyst, no trade", "the reversal bar has to jump off the chart"). With zero candidates the discretionary step resolves on its own: **no setup, no trade.**

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (888 names, 36 candle survivors) |
| shibui-finance (bridge) | settled history, latest close | ok for 35 of the 36 candle survivors — **partial for BIP** (17 sessions, needs 21); the Nasdaq fallback was not needed for any name (`history_fallback_tickers` empty) |
| market-recap (bridge) | settled-close cross-check + market backdrop | ok — `as_of` 16:00:00 ET, `market_state: post`; SPY 719.05 (+3.29%), QQQ 667.39 (+4.45%), DIA 490.23 (+2.25%) |
| Nasdaq historical API | fallback settled history | not called — shibui covered every evaluated name |

`degraded_sources: 1`

**Degraded source (1):** shibui's settled history for **BIP** covers only 17 sessions (it needs 21 for the 20-session trend gate), so one candle survivor could not be evaluated. It does not change the result: on the 14 gates computable from those 17 bars, BIP fails the 5-day low, the prior-decline washout, the ≤2-consecutive-down-closes rule and volume conviction (60% of its mean).

_Generated by cron #4b `reversal-bullish-settled` · tool `tools/reversal_bullish.py` · session 2026-12-17 · contract `bonde-artifact-v6` · `_source=mcp`_
