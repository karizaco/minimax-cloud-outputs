# Bonde Reversal Bullish — Wednesday, 02 December 2026

## TL;DR

- **Mechanical passers: 0** of 854 names scanned · mode **LIVE** · signal session **2026-12-02** · entry 15:58–16:00 ET.
- **Ideas promoted: 0** — no name cleared every Bonde gate, so there is no trade today. The two closest names (PCVX, RBRK) failed the long-term-trend gate alone and are watchlist entries below, not ideas.
- **The candle is read at ~15:55 ET** — the 16:00 print can still move the close, the DCR and the stop.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

_No name passed every gate today._

## Promoted ideas

_No idea promoted. Zero names passed every gate, so there is no entry to take and no stop to publish. The two single-gate near-misses are listed under **Not promoted** as watchlist entries only — they are not trades and carry no published stop._

## Not promoted

**Zero mechanical candidates.** No name passed every gate, so the discretionary step has nothing to reduce. Every name that reached the history gates was rejected (the run's own funnel: 37 candle-gate survivors, 0 history-gate survivors; an independent re-check of the same gates minutes later reproduced the same outcome on 35 survivors — the 2-name difference is live volume still filling at 15:56 ET, not a data change); the rejection tally (a name can fail more than one gate) is: prior-decline washout **31**, volume conviction **31**, 5-day-low undercut **30**, long-term trend **11**, ADR floor **5**. **No name failed only the volume-conviction gate**, so the closing auction's extra shares cannot flip a name into the set at 16:00 ET.

**PCVX — Vaxcyte** · close 50.62 · bar low 47.09 · DCR 0.987 · vol 164% of the 30-session mean · ADR 5.70% · passed every gate **except the long-term-trend gate** (needs close ≥ 55.95 = 0.92 × the 20-day-ago close of 60.81; it sits 10.5% below that) · **not promoted**: the trend gate is unchanged, and a name 10.5% under its own 20-day close is a falling knife, not a reversal off support. **Invalidated if** it closes below 47.09 (the bar low) / the VAX-31 programme stalls before the full-data readout guided to Q2 2027.

**RBRK — Rubrik** · close 100.62 · bar low 96.94 · DCR 0.776 · vol 116% of the 30-session mean · ADR 6.48% · passed every gate **except the long-term-trend gate** (needs close ≥ 107.19 = 0.92 × the 20-day-ago close of 116.51; it sits 6.5% below that) · **not promoted**: same reason — the post-earnings de-rate is still in force, so the trend filter says no. **Invalidated if** it closes below 96.94 (the bar low) / the Q4 guide (revenue $456–$458M) is cut again or the securities-firm investigation escalates.

_Catalysts behind both watchlist entries: **PCVX** — 2026-12-01 VAX-31 infant Phase 2 post-dose-3 IgG topline (positive, but the stock fell ~22% on the print) and a 2026-12-02 Leerink price-target cut to $82 from $102, Outperform kept. **RBRK** — 2026-11-30 Q3 FY27 beat ($0.27 adj EPS vs $0.08 consensus, revenue $461.5M +32%) against a Q4 guide of $456–$458M that implies a sequential revenue decline, a 2026-12-01 Levi & Korsinsky investigation notice, and 2026-12-01/02 target cuts (Morgan Stanley $140, Wedbush $130)._

## Bonde gate matrix

_No candidates._

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 854 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 37 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 37 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 0 |

## Method, source health & caveats

- **Session alignment — proof this scan is for today:** TV implied previous close vs shibui's latest settled close: **12/12 agree** (100.0%) → mode **LIVE**. The scanner's session is pinned before any gate is applied.
- **The signal is TODAY's live candle, not yesterday's.** The routine proves this at runtime (alignment above); it no longer resolves the screen date as "shibui's latest settled date", which was a one-session lag.
- **The candle is read at ~15:55 ET, five minutes before the close.** The 16:00 print can change the close, the DCR and the stop. Treat the entry as the 16:00 close.
- **`v ≥ 290,000` uses a partial day's volume** (as of ~15:55 ET). A name that clears 290k only after the close was wrongly excluded.
- **ADR(20) is computed over the 20 SETTLED sessions before today**, not over a window that includes the incomplete live bar.
- **`vol_vs_30d_avg_pct` compares a partial day's volume with a full-day 30-session mean**, so it reads slightly low at 15:55 ET. `capitulation = CAPITULATION` at ≥ 150% of that mean, `LOW_VOLUME` below it.
- **The market-cap gate uses TradingView's live `market_cap_basic`**, not shibui's `valuation` table, which stores stale rows per symbol and can admit a phantom name if the cap filter is applied before the latest-row pick.
- **"Prefer higher priced stocks" is a ranking preference, not a filter** — the published gate is `c >= 5`; names are ordered by VOLUME CONVICTION (`vol_vs_30d_avg_pct`, descending) then DCR, because the measured edge is carried by the reversals that had volume behind them, not by candle geometry alone.
- **The volume-conviction gate (2026-12-02): the session must trade at least its own 30-session average volume** (`vol_vs_30d_avg_pct` >= 100), and the candidates are RANKED by that ratio. Over 53 sessions (2026-09-16 -> 2026-11-30), traded on Bonde's own stop rule, this lifted the 5-day mean from +0.18% (95% CI [-0.24, +0.67] - indistinguishable from zero) to +0.70% ([+0.02, +1.51]).
- **A 15:55 read UNDERSTATES volume.** The closing auction adds roughly 10% of the day's shares after the read (measured across 51 published rows: 90.9% of the 30-session mean live vs 100.3% settled; the worst gaps on heavy auction names - MKSI 52% -> 101%, DLTR 47% -> 96%). The volume gate is judged on the LIVE volume, so it is STRICTER than the settled test; a name sitting just under 100% live may well have cleared it at the close.
- **`stop_class` is published on every row, not buried in prose.** `STRUCTURAL` = the published stop IS the signal bar's low, the level where the exhaustion thesis is structurally dead; `BODY_LOW` = the published stop is Bonde's default body low, which sits INSIDE the bar's own range and is therefore tighter than the structural level; `CAPPED` = the 2.5% max-loss cap bound the stop; `NO_LEGAL_STOP` = no stop Bonde's rule accepts, so the name is not a trade. `stop_vs_bar_low_pct` is signed: positive = the stop is ABOVE the bar low (inside the bar).
- **The stop rule is Bonde's, not the house's.** His default is the **low of the candle body** of the signal day; the shadow (bar) low is his explicitly sanctioned ALTERNATIVE and is legal only when it is within 2.5% of the purchase price. So the body low is used whenever it is a real level, and the shadow low is used only when the body low is degenerate (it sits on the entry). A shadow low more than 2.5% away is not a legal stop, so the body low stands. `body_low`, `body_stop_pct`, `shadow_stop_pct` and `body_stop_degenerate` are published on every row so both levels are visible.
- **The stop is placed the NEXT MORNING, not at the entry.** Bonde buys at 15:55-15:58 **without a stop** and puts the stop in the next morning, after the open, at the level above. So the published stop is a LEVEL to take the next session, not an order resting on the 15:58 fill, and the signal bar's own low (printed before the stop existed) does not count as a breach of it.
- **Bonde's discretionary step is mandatory**: the mechanical screen returns candidates, then the review reduces them to **1–3 ideas** ("no catalyst, no trade", "the reversal bar has to jump off the chart"). Every promoted idea carries a named catalyst and an invalidation test.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (854 names) |
| shibui-finance (bridge) | settled history, latest close | ok — history served from shibui for every name that reached the history gates, with **no** Nasdaq fallback (the script's `history_source=mixed` label is vacuous here: the published candidate set is empty, so that field has no published rows to classify) |
| market-recap (bridge) | market state / index backdrop | not used by this screen — the day-alignment proof is the TradingView + shibui pair |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-02 · contract `bonde-artifact-v5` · `_source=mcp`_
