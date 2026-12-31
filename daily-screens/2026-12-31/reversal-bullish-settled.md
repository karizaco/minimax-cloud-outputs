---
status: ok
degraded_sources: 0
run_status: on_time
---

# Bonde Reversal Bullish — Thursday, 31 December 2026

**OK · Bonde reversal bullish, settled read · one candidate, none promoted**

## TL;DR

- **Mechanical passers: 1** of 798 names scanned · mode **LIVE** · signal session **2026-12-31** · the bar is **settled** (read at 16:25 ET and cross-checked against the 16:00:00 ET print: COMP 10.13 vs Yahoo 10.13, 0.00% apart) · **entry = the NEXT session's open (Monday 2027-01-04 — Friday 2027-01-01 is the New Year's Day holiday)**, because the 15:58–16:00 ET window closed 25 minutes before this read · **what the settlement added: COMP** — it was not a candidate at 15:40, when its bar was still red (10.03 at 15:14 ET vs its 10.05 open, so the green-body gate failed); nothing was dropped, because the 15:40 read published no candidates.
- **Ideas promoted: 0** — COMP is the day's only mechanical passer and it does not carry a dated catalyst inside a 1–3 day swing, so "no catalyst, no trade" ends the review at the discretionary step. Full table: `reversal-bullish-settled.csv`.
- ⚠ **Body-low stop, and the entry is tomorrow's open:** COMP's published stop (10.05) sits INSIDE the signal bar's own range (low 9.75, +3.08% above it) and only 0.79% below the close — the structural level is 3.75% away. The stop goes in the morning AFTER the next session's open, and the after-hours print was already 9.93 (-1.97% below the close), i.e. BELOW the published stop: if COMP opens under 10.05 the published stop is not placeable and the level has to be re-derived from the actual open.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop uncapped | Stop @3.5% | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **COMP** | Compass, Inc. | **10.13** | 10.05 | 0.79% | 10.05 | 10.05 | `BODY_LOW` | body | 10.05 | 9.75 | 10.17 | +3.08% | 0.905 | 0.190 | GREEN | 0.30 | 3.75x ✓ | 4.01% | 2 | -0.39% | 119% | LOW_VOLUME | $7.81B |

## Promoted ideas

**None — 0 promoted.** COMP is the day's only mechanical passer, and it does not survive the discretionary step: the review requires a named catalyst inside the trade's 1–3 day horizon and a bar that "jumps off the chart". COMP has neither (the reasoning and the invalidation test are in the **Not promoted** section below), so it is published as a candidate and a watch item, not as a trade.

## Not promoted

- **COMP** (Compass, Inc., NYSE) — passed **every** mechanical gate on the settled bar: 5-day low (low 9.75 vs a 10.155 prior-four window), DCR 0.905 (close 10.13 in the top 10% of the 9.75–10.17 range), the published shadow test (open−low 0.30 > close−open 0.08), the hammer (lower shadow 0.30 ≥ 2× upper 0.04), body ratio 0.190 ≤ 0.30, **green body** (close 10.13 ≥ open 10.05), the washout (low 9.75 undercut the 10.17 prior close by 4.13%, and −3.43% over three sessions), ADR 4.01%, 2 consecutive down closes (≤ 2), price $10.13 ≥ $5, the 20-day trend floor, and volume conviction at 118.6% of its own 30-session mean. **Not promoted on the discretionary gates, not on a mechanical one.** (a) *No catalyst, no trade*: the only dated catalysts are the Q4 2026 earnings on **2027-02-24** and the CEO's housing-recovery commentary on 2026-12-31 — both outside a 1–3 day swing — while the live overhangs are negative (the securities class actions filed after the 28% drop, and the California regulator's 2026-12-16 scrutiny of private listings). (b) *The reversal bar has to jump off the chart*: the bar closed **flat** (−0.39% vs the prior close) on a 0.19 body — a 118.6%-volume reversal is not a jump, and the printed level is only 118.6% (LOW_VOLUME, no capitulation behind it). (c) *The risk line is not placeable yet*: the published body-low stop (10.05) is only 0.79% under the close, inside the bar's own range, and the after-hours print was already 9.93 — below it. **Invalidated if** COMP closes below **9.75** (the signal bar low — the structural level, 3.75% below the close) / it opens below **10.05** on 2027-01-04, which puts the published stop above the entry and ends the setup before it starts / the Q4 print on 2027-02-24 does not re-underwrite the housing recovery.

## Bonde gate matrix

| Ticker | 1. 5-day low | 2. DCR ≥ .60 | 3. shadow > body | 3b. hammer | 3c. body ≤ .30 | 3d. green body | 5. decline + washout | 6. ADR ≥ 2% | 7. price ≥ $5 | 8. trend | 9. ≤2 down closes | vol | vol conv | minv3 | avolv30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| COMP | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 798 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 55 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 55 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, ≤2 consecutive down closes, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 1 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-31 numbers.** TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 ET and 16:04 ET reads still carried a PRE-AUCTION print; only the 16:23 ET read carried the official close), so a post-close read must be cross-checked against the `market-recap get_quotes` close (`as_of` 16:00:00 ET) before it is published. **Cross-checked at 16:25 ET: COMP 10.13 on both sides — the scanner close and Yahoo's 16:00:00 ET print agree exactly (0.00%), and the quote carries `market_state: post`. The bar is settled and the close is tradeable.**
- **`v ≥ 290,000` is judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares the FULL day's volume with the full-day 30-session mean** (both settled), so no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:55 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The 5-day-low window is ONE series (v7, 2026-12-18).** The window (the prior four settled sessions' lows) and the signal bar are read off the same provider's series when the provider carries the session's own bar; when it does not (the live slot, before the close) the seam is ASSERTED instead - the scanner's implied prior close must agree with the history series' prior close within max(0.02, 0.4%), and a name that disagrees is NOT published. Measured 2026-12-17 across 786 names: the scanner and an independent settled series agree on 99.6% of them; the exceptions are corporate actions and stale prints, exactly the cases where a mixed-series 5-day low is meaningless. `low_4_prev` (the window the gate uses) and `low_5_prev` (the five-session minimum) are both published, and `f1_window_source` says which series each row was judged on.
- **The stop travels with its two VARIANTS (v7, 2026-12-18).** `stop` is THE stop - Bonde's rule with the 2.5% max-loss cap. `stop_uncapped` is his default level with no cap (the body low, or the bar low when the body low sits on the entry), and `stop_cap35` is the same level under a 3.5% cap. Both are reference-only: they exist so the cap can be MEASURED on the same book instead of argued about.
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry — and in THIS slot the entry is the next session's open.** Bonde's own 15:55–15:58 entry window **closed 25 minutes before this read**, so there is no same-day entry left: the actionable entry is the **open of the next session (Monday 2027-01-04)** and the stop goes in **the morning after that open**, at the published level. The published stop is therefore a LEVEL to take tomorrow morning, not an order resting on a 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it. If the open comes in below the published stop (COMP: after-hours 9.93 vs a 10.05 stop), the level must be re-derived from the actual open — the printed stop is not placeable as-is.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

- **What the settlement changed against cron #04's 15:40 read:** it **added COMP** (which the live read published nothing for — at 15:40 its bar was still red, 10.03 at 15:14 ET versus its 10.05 open, so the green-body gate failed, and its volume conviction only cleared the 100% floor with the closing auction), and **dropped nothing**, because the 15:40 read published no candidates at all. The 15:40 read's watch item **CSGP still fails the volume floor on the settled bar**: 2.45M shares against a 4.47M 30-session mean = **54.7%** of its own average. The universe grew 772 → 798 names and the candle-gate survivors 32 → 55 on the final print.
- **The after-hours print is a SECONDARY source.** The 16:17 ET quote of 9.93 (-1.97% below the close) that makes COMP’s published stop unplaceable at the next open comes from a single aggregator; the regular-session close (10.13) is confirmed by two independent sources (the TradingView scanner and Yahoo’s 16:00:00 ET print via `market-recap get_quotes`). Nothing else in this artifact rests on the after-hours number.
- **This is the year’s final session, and the tape was thin for most of the market** — which is why the volume floor, not the candle geometry, decided the day. COMP cleared it on the closing auction at 118.6% of its own 30-session mean; every name the 15:40 read saw was at 10.5%–59.4% of its own average before the auction.
| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (798 names) |
| shibui-finance (bridge) | settled history, latest close | ok (latest session 2026-12-30) |
| market-recap (bridge) | the 16:00 ET close cross-check (Yahoo, `as_of` 16:00:00 ET, `market_state: post`) | ok — COMP 10.13 vs the scanner close 10.13 (0.00%); SPY −0.85%, QQQ −1.06% on the final print |
| series seam (v7) | scanner close vs history series | ok - every published name's prior close agrees across the two series |

_Generated by cron #04b `reversal-bullish-settled` · tool `tools/reversal_bullish.py` · session 2026-12-31 · contract `bonde-artifact-v7` · `_source=mcp`_
