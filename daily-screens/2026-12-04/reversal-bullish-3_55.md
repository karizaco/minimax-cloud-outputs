# Bonde Reversal Bullish — Friday, 04 December 2026

## TL;DR

- **Mechanical passers: 1** of 864 names scanned · mode **LIVE** · signal session **2026-12-04** · entry = the settled 16:00 ET close (the screen was read after the bell).
- **Ideas promoted: 1 — APA** (APA Corporation), the only name in the market to clear all 15 Bonde gates: a green hammer that closed at the top of its range after a new 5-day low, entry 45.36, stop 45.18, volume 105% of its 30-session mean.
- ⚠ **Body-low stop:** the published stop sits INSIDE the signal bar's own range for APA (stop 45.18 vs bar low 43.80) — it is TIGHTER than the structural level, so a retest of the bar low takes you out before the thesis resolves; the structural level is the bar low, and the stop is placed the next morning.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **APA** | APA Corporation | **45.36** | 45.18 | 0.40% | `BODY_LOW` | body | 45.18 | 43.80 | 45.53 | +3.15% | 0.902 | 0.104 | GREEN | 1.38 | 7.67x | 3.52% | 1 | +0.35% | 105% | LOW_VOLUME | $15.23B |

## Promoted ideas

### ✅ IDEA 1 — APA (APA Corporation) · entry 45.36 · stop 45.18 (-0.40%) · stop_class BODY_LOW · vol 105% of 30d avg (LOW_VOLUME) · Day 1
**Catalyst:** the 2026-12-04 macro flush turned into an exhaustion reversal — the US employment report plus the EIA's fourth straight weekly crude build (+3.3M bbl to 422.2M, record US output 14.09M bbl/d) pushed WTI -1.4% to $83.15 and SPY -1.50%; APA washed out to a new 5-day low at 43.80 (-3.1% intraday) and reversed to close GREEN at 45.36, DCR 0.902, body 0.104, lower shadow 1.38 vs upper 0.17, while XLE was flat (+0.11%) — relative strength into the close. No company-specific release, 8-K or analyst action today (the most recent action is Raymond James, PT $58 → $55, Outperform maintained, ~2026-11-30), so the driver is the SECTOR, not the name.
**Invalidated if** APA closes below **43.80** (the signal bar's low — the structural level where the exhaustion thesis is dead), or if it has not reclaimed **45.53** (today's high) by the **2026-12-09** close (Bonde's 3rd-day exit rule).
**Risk line (read before sizing):** the published stop **45.18 is INSIDE the signal bar's own range** (bar low 43.80) — it is Bonde's default body low, so it is **tighter** than the structural level: a retest of 43.80 takes you out at 45.18 before the thesis resolves. The stop goes in the **next morning, after the open** — Bonde buys without a stop. Entry timing: the 15:58–16:00 ET MOC window closed before this artifact was published, so 45.36 is the settled close, not a live quote; a trader entering at the 2026-12-07 open must re-derive the stop from the new fill — if the stock gaps up, the 0.40% body-low stop is unreachable and the trade should be skipped rather than chased.

## Not promoted

_None — APA was the only mechanical passer and it was promoted. The 19 names that cleared the candle gates (DCR, hammer, body, green body, $5, 290k volume) but failed a history gate (5-day low, washout, ADR, trend, or volume conviction) are not candidates and are not listed here; the funnel counts them._

## Bonde gate matrix

| Ticker | 1. 5-day low | 2. DCR ≥ .60 | 3. shadow > body | 3b. hammer | 3c. body ≤ .30 | 3d. green body | 5. decline + washout | 6. ADR ≥ 2% | 7. price ≥ $5 | 8. trend | vol | vol conv | minv3 | avolv30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 864 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 19 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 19 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 1 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle was read AFTER the 16:00 ET bell — these are the settled 2026-12-04 numbers.** TradingView's daily bar finalizes late (measured 2026-11-10: the 16:02 ET and 16:04 ET reads still carried a PRE-AUCTION print; only the 16:23 ET read carried the official close), so a post-close read must be cross-checked against the `market-recap get_quotes` close (`as_of` 16:00:00 ET) before it is published. If the two disagree by more than ~0.3%, the bar is not settled yet — re-read.
- **`v ≥ 290,000` is judged on the FULL day's volume** — the read is post-close, so no name was excluded for clearing 290k only in the last minutes.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares the FULL day's volume with the full-day 30-session mean** (both settled), so no partial-day discount applies. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **Every volume number in this artifact is a FULL-DAY settled number** (the bar was read at 16:21 ET, after the closing auction). `vol_vs_30d_avg_pct` = **105.2%** compares APA's settled 5,797,643 shares with its settled 30-session mean of 5,511,096 — no partial-day discount applies to any gate in this file. (The script's older "a 15:55 read understates volume" paragraph is a LIVE-read caveat and does not belong in a post-close artifact; it was removed from this copy. The script still emits it on a settled read — a defect to fix in `tools/reversal_bullish.py`.)
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys at 15:55-15:58 **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **The settled close was cross-checked against an outside quote.** `market-recap get_quotes` (Yahoo, `as_of` 16:00:01 ET, `market_state: post`) returns APA close **45.36**, previous close 45.20, day high 45.53, day low 43.80, volume 5,862,033 — a **0.00%** difference on the close against the scanner's 45.36, and CNBC independently agreed with Yahoo. The bar is settled; no re-read is needed.
- **The MOC entry window closed before this artifact was published.** The scan was read at 16:21 ET, so the published entry (45.36) is the settled close and the 15:58–16:00 ET entry is no longer live. The stop goes in the 2026-12-07 session, after the open, per Bonde's rule.
- **The catalyst is the tape, not the company.** APA filed no release, no 8-K and drew no analyst action on 2026-12-04. The driver is macro/sector: the 2026-12-04 US employment report plus the EIA's fourth consecutive weekly crude build (+3.3M bbl to 422.2M; record US output 14.09M bbl/d) took WTI -1.4% to $83.15 and SPY -1.50%; APA closed green at 45.36 while XLE was flat (+0.11%).
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (864 names) |
| shibui-finance (bridge) | settled history, latest close | ok (latest session 2026-12-03) |
| market-recap (bridge) | **settled-close cross-check** (Yahoo, `as_of` 16:00:01 ET, `market_state: post`) + sector/index backdrop | ok — APA close 45.36 matches the scanner exactly (0.00%); XLE +0.11%, SPY -1.50% |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-04 · contract `bonde-artifact-v5` · `_source=mcp`_
