# Bonde Reversal Bullish — Thursday, 24 December 2026

**DEGRADED 1 · Bonde reversal-bullish 15:40 ET · one quote leg rate-limited, screen data path ok**

## TL;DR

- **Mechanical passers: 0** of 887 names scanned · mode **LIVE** · signal session **2026-12-24** · the entry is today's 16:00 close (15:58–16:00 ET).
- **Ideas promoted: 0** — 30 names cleared the candle geometry, and every one of them failed the new-4-day-low, the decline+washout and the volume-conviction gates. No washout, no trade.
- **The candle is read at ~15:40 ET** — twenty minutes before the close, so the 16:00 print can still move the close, the DCR and the stop. Re-check any name at 15:58 ET before the order.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today. 30 names cleared the candle-side geometry (DCR ≥ 0.60, published shadow > body, hammer, green body, body ≤ 0.30) and all 30 were then rejected by the history-side gates — none made a new 4-day low, none undercut the prior close by 1.5% after a 3% prior decline, and none reached its own 30-session average volume at 15:40 ET._

## Promoted ideas

_No idea promoted. The mechanical screen returned no candidate, and a name that fails the washout gates is not a trade — Bonde's own rule is that the reversal bar has to jump off the chart, and "no catalyst, no trade" applies with even more force when there is no washout at all. The table of closest near-misses is in **Not promoted** for reference only; none of them is an entry._

## Not promoted

_These are NOT candidates and NOT entries. They are the five names that came closest to the washout geometry, published so the next session's screen can be read against them. Every one of them was rejected by the same three gates._

| Ticker | Company | Today's low | 4-day low | Gap to a new low | 1-day chg | DCR | Vol vs 30d avg | Gates failed |
|---|---|---|---|---|---|---|---|---|
| GWRE | Guidewire Software | 128.90 | 128.60 | +0.23% | +1.39% | 0.898 | 24% | new 4-day low, decline+washout, trend, volume conviction |
| TXNM | TXNM Energy | 59.12 | 58.96 | +0.27% | +0.20% | 1.000 | 43% | new 4-day low, decline+washout, ADR ≥ 2%, volume conviction |
| EW | Edwards Lifesciences | 105.54 | 104.82 | +0.69% | +0.33% | 0.841 | 25% | new 4-day low, decline+washout, ADR ≥ 2%, ≤2 down closes, volume conviction |
| RVTY | Revvity | 156.95 | 155.68 | +0.82% | +0.46% | 0.729 | 37% | new 4-day low, decline+washout, volume conviction |
| PHM | PulteGroup | 112.54 | 111.55 | +0.89% | +0.77% | 0.787 | 24% | new 4-day low, decline+washout, trend, volume conviction |

- **GWRE** — passed the candle geometry, failed the washout gates: it rose 1.39% on the day and never came within 0.23% of a new 4-day low, with volume at 24% of its 30-session mean. Invalidated if it closes below 128.60, and it is not a trade while the prior-session washout is absent.
- **TXNM** — a perfect DCR (1.000) on a 3-cent body, but a 0.44% ADR means the stock simply does not move; the day high is the day low area. Invalidated if it closes below 58.96; the setup fails the ADR floor regardless.
- **EW** — five consecutive down closes into the bar, so it is a slide, not an exhaustion. Invalidated if it closes below 104.82; the ≤2-down-closes rule excludes it independently of the washout.
- **RVTY** — a 2.83% ADR and a green body, but no new low and 37% of average volume. Invalidated if it closes below 155.68.
- **PHM** — trend failure as well (close 113.93 vs a 20-session-ago close of 134.84). Invalidated if it closes below 111.55.

## Bonde gate matrix

| Gate | Passed / 30 candle-shaped names |
|---|---|
| DCR ≥ 0.60 (close in the top 40% of the day's range) | 30 |
| Published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30 | 30 |
| GREEN BODY (close ≥ open) | 30 |
| Close ≥ $5, session volume ≥ 290k, 30-session avg volume > 1M, minv3 | 30 |
| ≤ 2 consecutive down closes into the signal bar | 29 |
| ADR ≥ 2% | 23 |
| Long-term trend (close ≥ trend floor × close_20d_ago) | 21 |
| **New 4-day low (low ≤ low_4_prev)** | **0** |
| **Decline + washout (intraday ≤ −1.5% vs prior close AND ≤ −3% over 3 or 5 sessions)** | **0** |
| **Volume conviction (session volume ≥ 100% of the 30-session mean)** | **0** |

_No candidate cleared the gate matrix, so there is no candidate row to publish._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 887 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 30 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 30 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

_Step 4 is where the session died, and it is a market-wide fact rather than a data fault: every one of the 30 names was GREEN on the day (+0.02% to +1.39%), none undercut its 4-session low, and the tape was running at roughly half its normal volume — SPY +0.79% on 27.9M shares against a 58.6M 10-session mean, a Christmas-Eve tape. A reversal bar needs a prior washout to reverse; there was none to reverse._

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close, and re-check any name at 15:58 ET before the order.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **A 15:40 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close. On this session that caveat does not change the verdict — the closest name (SF, 66.6% of its 30-session mean) is still 2.46% above its 4-day low, so the new-low and washout gates fail regardless of the closing auction.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on. On this run **0 of 30** names were rejected on the seam — every one was judged on `live_bar_seam_asserted`.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% max-loss cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the close (15:58–16:00 ET here) **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the close fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **This is the LIVE, PROVISIONAL slot.** The settled 16:00 read belongs to cron #04b and to `reversal-bullish-settled.md`; this file is final for the session and is not overwritten.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test. Today the screen returned nothing to promote.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe, and index/sector context | ok (887 names fetched; distinct names equal `totalCount`) |
| shibui-finance (bridge) | settled history, latest close, ADR, prior closes, 30-session average volume | ok for all 30 names judged (no nasdaq fallback was used) |
| market-recap (bridge) | index quote leg for the market backdrop | **failed: rate_limit_exceeded** (200/day BYO-key tier) — not required by this screen; the index context was taken from the TradingView scanner instead |
| series seam (v7) | scanner close vs history series | ok — 0 of 30 names rejected on the seam; every name was judged on `live_bar_seam_asserted` |

degraded_sources: 1 (market-recap quote leg, rate-limited — the screen's own data path, TradingView + shibui, was ok on every name it judged)

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-24 · read at 15:40 ET (live, provisional) · contract `bonde-artifact-v7` · `_source=mcp`_