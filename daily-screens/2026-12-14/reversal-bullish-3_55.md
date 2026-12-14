# Bonde Reversal Bullish — Monday, 14 December 2026

**OK · Bonde reversal bullish 2026-12-14 · provisional 15:40 read, no name cleared every gate**

## TL;DR

- **Mechanical passers: 0** of 851 names scanned · mode **LIVE** · signal session **2026-12-14** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — no name passed every gate at the 15:40 ET read, so there is nothing to promote. The closest near-misses are listed in **Not promoted** as watchlist names, not signals.
- **The candle is read at ~15:40 ET, twenty minutes before the close** — the 16:00 print can still move the close, the DCR and the stop; re-check any name whose gates change before the 15:58-16:00 ET entry.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate at the 15:40 ET read. The candle gates left 16 names; every one of them failed the history-side gates (mostly VOLUME CONVICTION, on a quiet tape). The closest near-misses are in **Not promoted**._

## Promoted ideas

_No idea promoted — zero names cleared every gate at the 15:40 ET read, so the discretionary review has nothing to promote. Nothing in this artifact is a signal for today._

## Not promoted

_No mechanical candidate existed, so no candidate was promoted. The names below are the **candle-gate survivors that the history gates removed** — a watchlist, NOT a signal. All of them are excluded from the trade list; they are listed so the reader can see what the 15:40 read produced and what would have to change for each one to become actionable. Read at the 15:41 ET re-read (one candle survivor more than the 15:40 run — live-bar noise between the two reads)._

| Ticker | Company | Why it failed | Vol vs 30d avg | Bar low (invalidation) |
|---|---|---|---|---|
| TU | Telus Corporation | **VOLUME CONVICTION only** — every other gate passed (DCR 0.865, washout -1.63% intraday / -3.38% over 5, ADR 3.17%) | 37.0% LOW_VOLUME | 9.65 |
| MRK | Merck & Co. | no washout (3d -2.04%, 5d -2.82%, both short of -3%) + VOLUME CONVICTION | 47.5% LOW_VOLUME | 136.83 |
| HALO | Halozyme Therapeutics | no washout (3d -0.55%, 5d +0.25%) + VOLUME CONVICTION | 33.0% LOW_VOLUME | 98.81 |
| CME | CME Group | no washout (intraday low -0.71%, needs <= -1.5%) + ADR 1.65% + VOLUME CONVICTION | 72.0% LOW_VOLUME | 312.41 |
| MOS | The Mosaic Company | no washout + no 5-day low + VOLUME CONVICTION | 42.4% LOW_VOLUME | 20.24 |
| NI | NiSource | no washout + ADR 1.77% + VOLUME CONVICTION | 57.4% LOW_VOLUME | 41.87 |
| OGE | OGE Energy | no washout + ADR 1.46% + VOLUME CONVICTION | 41.7% LOW_VOLUME | 49.40 |
| EPD | Enterprise Products Partners | no washout + ADR 1.73% + VOLUME CONVICTION | 61.8% LOW_VOLUME | 35.82 |
| CPNG | Coupang | no washout + no 5-day low + VOLUME CONVICTION | 67.3% LOW_VOLUME | 17.19 |
| PLD | Prologis | no washout + no 5-day low + ADR 1.71% + VOLUME CONVICTION | 63.7% LOW_VOLUME | 125.33 |
| MCD | McDonald's | no washout + no 5-day low + ADR 1.70% + VOLUME CONVICTION | 59.2% LOW_VOLUME | 283.67 |
| IQV | IQVIA | no washout + no 5-day low + VOLUME CONVICTION | 39.7% LOW_VOLUME | 254.70 |
| STAG | Stag Industrial | no washout + no 5-day low + ADR 1.77% + VOLUME CONVICTION | 36.4% LOW_VOLUME | 36.00 |
| CDP | COPT Defense Properties | no washout + no 5-day low + VOLUME CONVICTION | 31.8% LOW_VOLUME | 30.75 |
| WPC | W. P. Carey | no washout + no 5-day low + ADR 1.57% + VOLUME CONVICTION | 27.2% LOW_VOLUME | 65.25 |
| CNM | Core & Main | no washout + no 5-day low + long-term trend + VOLUME CONVICTION | 53.0% LOW_VOLUME | 38.44 |
| BCE | BCE Inc. | no washout + no 5-day low + ADR 1.98% + VOLUME CONVICTION | 45.8% LOW_VOLUME | 21.17 |

_**Invalidation test for the watchlist:** each name is structurally dead if it closes below the bar low in the table (e.g. TU below 9.65). No stop is published for these names, because none of them is a trade._

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 851 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 16 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 16 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:40 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:40 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the close (his published 3.55-4 PM ET window, MOC) **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

- **Every candle survivor failed on VOLUME CONVICTION.** At the 15:40 ET read the live volume was 27%-72% of each name's 30-session mean on ALL 16 candle-gate survivors, so the >=100% conviction gate excluded every one of them. This is a quiet tape, not a broken read: the independent quote source (Yahoo via market-recap) shows the same session running light (MRK 7.16M shares live against a 10.3M 30-session mean; CME 1.45M against 1.91M).
- **No survivor was within reach of the line at the close.** The closing auction adds roughly 10% of the day's shares after a 15:40 ET read (measured on the 2026-12-02 audit: 90.9% of the 30-session mean live vs 100.3% settled at 15:55 ET; a 15:40 ET read is lighter still), and the closest name sat at 37% of its mean - so none is expected to clear the gate by 16:00 ET. Cron #04b's settled read owns that question.
- **This artifact is a PROVISIONAL read of today's live candle.** The 16:00 print can still move the close, the DCR and the stop; a name whose gates change between 15:40 and the close must be re-checked at 15:58 ET before any order.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (851 names) |
| shibui-finance (bridge) | settled history (5-day low, ADR, prior closes, 30-session mean volume), latest close | ok - served the settled history for all 16 candle survivors and the day-alignment reference (latest settled session 2026-12-11) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-14 · contract `bonde-artifact-v5` · `_source=mcp`_
