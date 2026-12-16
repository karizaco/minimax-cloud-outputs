# Bonde Reversal Bullish — Wednesday, 16 December 2026

**DEGRADED 1 · Bonde reversal-bullish live read · feed 15 min stale, green body fails on the live tape**

## TL;DR

- **Mechanical passers: 1** of 858 names scanned · mode **LIVE** · signal session **2026-12-16** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — OMC was the screen’s only mechanical passer and it is **NOT promoted**: on the 15:43 ET live print its bar is RED (85.11 close vs 85.50 open), so the v5 green-body gate fails. Watch item, not a trade.
- ⚠ **Two caveats, and both change how this must be read.** (1) The screen’s feed is **15 MINUTES DELAYED** (`update_mode = delayed_streaming_900`), so every number here is the **~15:26 ET print**, not the 15:40 one — a real-time re-read at 15:43 ET put OMC at **85.11, BELOW the 85.50 open**, so the v5 green-body gate is NOT satisfied now. (2) If the close does reclaim **≥ 85.50**, the published stop (85.50) is a **0.21% body-low stop INSIDE the bar’s own range** (bar low 83.26) — tighter than the structural level, and it goes in the next morning.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **OMC** | Omnicom Group Inc. | **85.68** | 85.50 | 0.21% | `BODY_LOW` | body | 85.50 | 83.26 | 86.05 | +2.69% | 0.867 | 0.065 | GREEN | 2.24 | 12.44x | 2.46% | 5 | -2.25% | 101% | LOW_VOLUME | $23.38B |

_Row note: the row above is the screen’s **~15:26 ET print** (see the feed-delay bullet in Method). The live print at 15:43 ET was **85.11** — below the 85.50 open — so the bar is RED live and DCR is 0.665, not 0.867. The row is published as the screen’s output and marked NOT PROMOTED below; it is not a tradeable candidate._

## Promoted ideas

_No idea promoted. The screen returned ONE mechanical passer (OMC) and the discretionary review declined it: on the live tape the signal bar is RED, so the v5 green-body gate fails and there is no tradeable setup into the close. The conditional entry rule, the named catalyst and the invalidation test are in "Not promoted" below._

## Not promoted

- **OMC** (Omnicom Group, NYSE, $23.4B) — passed every mechanical gate on the screen’s ~15:26 ET print: 5-day low (87.52 → 83.26), DCR 0.867, green body, hammer (lower 2.24 ≥ 2× upper 0.37), body 0.065, ADR 2.46%, 5-session decline (3d −4.75%), volume 101% of the 30-session mean. **Why it was NOT promoted:** the screen’s feed is 15 minutes stale — at 15:43 ET the real-time print was **85.11, below the 85.50 open**, so the bar is RED and gate 3d (green body) fails on the live tape; a red bar is not this screen’s reversal. The stock also carries a live negative catalyst stack (BofA Underperform reiterated, $78 PT, 16 Dec; Publicis cut to Neutral, WPP/OMC kept Underperform; Unilever reviewing ad spend and agency partners; Co-President/Co-COO Krakowsky resigned, 8-K filed 16 Dec, effective 15 Dec) against a tape where SPY was **+1.29%** — sector de-rating, not a market move. **Conditional entry rule:** if the 16:00 close holds **≥ 85.50**, it qualifies — entry = the close, stop = the body low **85.50 (−0.21%, inside the bar’s range, placed the next morning)**, structural level 83.26; if it closes below 85.50 it stays out of the gate set, the body low degenerates onto the close and the legal stop becomes the structural bar low 83.26 (−2.20%). **Invalidated if** OMC closes below **83.26** (the signal bar’s low) / the close does not reclaim 85.50 by 16:00 ET / the ex-dividend date of 18 Dec passes without a reclaim.

## Bonde gate matrix

| Ticker | 1. 5-day low | 2. DCR ≥ .60 | 3. shadow > body | 3b. hammer | 3c. body ≤ .30 | 3d. green body | 5. decline + washout | 6. ADR ≥ 2% | 7. price ≥ $5 | 8. trend | vol | vol conv | minv3 | avolv30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OMC | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 858 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 80 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 80 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 1 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **THE FEED IS 15 MINUTES DELAYED — every number in this artifact is the ~15:26 ET print, not the 15:40 ET one.** TradingView’s scanner reports `update_mode = delayed_streaming_900` for every US venue checked (NYSE, NASDAQ, AMEX), and OMC’s published close of 85.68 matches the 15:26 ET minute print on the Nasdaq tape, not the live price. The 15:40 fire therefore reads a 15:26 snapshot: measured on OMC, the live price fell 85.68 → 85.11 between 15:26 and 15:43 ET.
- **Live cross-read (15:43 ET): OMC 85.11, BELOW the 85.50 open — the v5 green-body gate is NOT satisfied on the live tape.** Three independent live sources agree to 0.00%: Nasdaq `/info` (`isRealTime: true`, last trade 3:43 PM ET, bid 85.08 / ask 85.14), market-recap `get_quotes` (Yahoo keyless, cross-checked against CNBC, `difference_pct: 0`), and Yahoo’s daily bar (open 85.50, high 86.04, low 83.26, close 85.11, previous close 87.65). The Nasdaq minute tape also carries a stray **92.05 PRE-MARKET print at 9:17 ET** — it is not the session high and is not used here.
- **The candidate set below is the screen’s 15:26 SNAPSHOT.** OMC passes every gate on that print (DCR 0.867, green body, volume 100.8% of the 30-session mean). At the live print the same bar has DCR 0.665 and a RED body — still above the DCR floor, but it fails gate 3d, so it is published as a NOT-PROMOTED candidate and the discretionary review declined it. The 16:25 ET settled read (cron #04b) is what resolves membership.
- **degraded_sources: 1** — the TradingView live-bar feed (`update_mode = delayed_streaming_900`). The scan is still session-correct (mode LIVE, 12/12 day-alignment agreement) and the settled history is unaffected; what is degraded is the FRESHNESS of the live bar — which is why the candidate set is published as a snapshot, why the discretionary review declined to promote, and why the 16:25 ET settled read is the one that resolves membership.
- **The candle is read at ~15:40 ET, twenty minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
- **`v ≥ 290,000` uses a partial day's volume** (as of the ~15:26 ET print). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:40 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:40 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys into the close (3.58–4PM) **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (858 names) — but `update_mode = delayed_streaming_900`: the print is ~15:26 ET, 15 min behind |
| shibui-finance (bridge) | settled history, latest close | ok (latest session 2026-12-15) |
| Nasdaq `/info` + `/chart` | live cross-read of the signal bar (real-time + minute tape) | ok — OMC 85.11 at 3:43 PM ET, 0.00% from the Yahoo/CNBC print |
| market-recap (bridge) | live cross-read + market backdrop (not a screen input) | ok — OMC 85.11, CNBC agreement 0.00%; SPY +1.29% while the ad sector sold off |

_history note: 2 ticker(s) had no shibui history and were served by the documented nasdaq fallback (GOOGM, GOOGN); none of them was published, so no published row's history was degraded.

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-16 · contract `bonde-artifact-v5` · `_source=mcp`_
