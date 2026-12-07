# Bonde Reversal Bullish — Monday, 07 December 2026

## TL;DR

- **Mechanical passers: 1** of 839 names scanned · mode **LIVE** · signal session **2026-12-07** · entry 15:58–16:00 ET.
- **Ideas promoted: 1** — **IP** (the only mechanical passer): the DS Smith EMEA spin-off completed today and the bar reversed off 29.73 to close 32.05 on **158% of its 30-session average volume**. The published stop is a **0.22% body low that sits INSIDE the signal bar's range** (bar low 29.73) — tighter than the structural level, and it goes in the next morning.
- ⚠ **Body-low stop:** the published stop sits INSIDE the signal bar's own range for IP (stop 31.98 vs bar low 29.73) — it is TIGHTER than the structural level, so a retest of the bar low takes you out before the thesis resolves; the structural level is the bar low, and the stop is placed the next morning.

## Candidates

| Ticker | Company | Entry | Stop | Stop % | Stop class | Stop basis | Body low | Bar low | Bar high | Stop vs bar low | DCR | Body | Body dir | Lower shdw | Tail | ADR | Drop days | 1-day chg | Vol vs 30d avg | Capitulation | Mkt cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **IP** | International Paper Company | **32.05** | 31.98 | 0.22% | `BODY_LOW` | body | 31.98 | 29.73 | 32.73 | +7.57% | 0.773 | 0.023 | GREEN | 2.25 | 32.14x | 4.41% | 0 | -2.08% | 158% | CAPITULATION | $16.97B |

## Promoted ideas

### ✅ IDEA 1 — IP (International Paper Company) · entry 32.05 · stop 31.98 (-0.22%) · stop_class BODY_LOW · vol 158% of 30d avg (CAPITULATION) · Day 1

**Catalyst:** the **DS Smith plc EMEA spin-off completed and distributed today, 07 Dec 2026** (issuer release, PR Newswire): IP shareholders of record 03 Dec received 0.359357 DS Smith ADSs per IP share, IP retains ~19.9% of DS Smith, and IP delists from the London Stock Exchange on 22 Dec 2026. The stock was sold to 29.73 (-9.1% from Friday's 32.73 close) on the distribution date and reversed to close 32.05 (-2.08%) — the reversal bar "jumped off the chart" (DCR 0.773, green body 31.98 → 32.05, body ratio 0.023, lower shadow 2.25 vs upper 0.68, ADR 4.41%, 20-session washout -7.18%) on 10.6M shares, **158% of its own 30-session mean (CAPITULATION)**.

**Read the washout correctly — it is partly a corporate-action artifact, not a sentiment flush.** The ex-distribution reference price is ≈29.64 (Friday's 32.73 − 0.359357 × SMDS 8.605), so today's low sits *at* that adjusted level and the close is ~8% above it: the reversal is the spin-off overhang being bought back, and the volume is inflated by distribution-date entitlement flow (DS Smith itself closed **-10.55%** at 8.605 today, which is why the retained ~19.9% stake is worth ~$3.86 per IP share today). No analyst action or other company news explained the drop.

**The stop — stop_class BODY_LOW:** 31.98 is **0.22% below the entry and sits INSIDE the signal bar's own range** (bar low 29.73), so it triggers *before* the bar low is retested; the structural level 29.73 (-7.24%) is over Bonde's 2.5% cap and is therefore not a legal stop, so **the published stop is the body low** and the real risk is 7.24%, not 0.22%. It is placed **the next morning, after the open** — Bonde buys at 15:58-16:00 ET without a stop, and the signal bar's own low (printed before the stop existed) is not a breach of it. Size against the structural risk, not the printed stop.

**Entry caveat:** the candle is read at ~15:55 ET and is **not settled** — treat 32.05 as the 16:00 close estimate; the 16:00 print can move the close, the DCR and the stop.

**Invalidated if** IP closes below **29.73** (the signal bar's low — the exhaustion thesis is structurally dead) / the retained 19.9% DS Smith stake is marked down further (SMDS fell 10.55% today) or Q4 results (expected 04 Feb 2027) fail to show the North American linerboard recovery the separation was meant to expose.

## Not promoted

_No other name passed the mechanical gates — IP was the only candidate out of 839 scanned, and it is promoted above._

## Bonde gate matrix

| Ticker | 1. 5-day low | 2. DCR ≥ .60 | 3. shadow > body | 3b. hammer | 3c. body ≤ .30 | 3d. green body | 5. decline + washout | 6. ADR ≥ 2% | 7. price ≥ $5 | 8. trend | vol | vol conv | minv3 | avolv30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IP | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Filter funnel

| Step | Filter | Left |
|---|---|---|
| 1 | NYSE/NASDAQ/AMEX, type=stock, mcap > $5B, close ≥ $5, avg vol(10d) > 1M | 839 |
| 2 | DCR ≥ 0.60 (close in the top 40% of the day's range) | 24 |
| 3 | + published shadow > body, hammer (lower ≥ 2× upper), body ≤ 0.30, GREEN BODY (close ≥ open), volume ≥ 290k | 24 |
| 4 | + 5-day low, decline+washout, ADR ≥ 2%, trend, minv3, avg vol 30d, VOLUME ≥ 100% of the 30-session mean | 1 |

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

- **Backdrop at 15:57 ET (market-recap):** SPY -1.05%, QQQ -1.65%, XLB -1.72%, PKG -0.80% — a broad risk-off tape into the entry; IP is the idiosyncratic leg, not the sector's move.
- **The 15:55 read is a snapshot, not a settled bar.** IP's own volume was 10.56M shares at 15:55 (11.90M by 15:57, i.e. the closing auction is still adding shares), so the 158% volume-conviction reading is measured on a partial day and the true ratio can only be higher.

| Source | Used for | Status |
|---|---|---|
| TradingView public scanner | live session OHLC for the universe | ok (839 names) |
| shibui-finance (bridge) | settled history, latest close | ok (latest session 2026-12-04) |
| market-recap (bridge) | index/peer backdrop, and IP + SMDS quotes for the catalyst arithmetic | ok (SPY, QQQ, XLB, PKG, SMDS, IP at 15:57 ET; WRK not listed) |
| web_search / issuer release (PR Newswire, 07 Dec 2026) | the catalyst: DS Smith plc spin-off completion, distribution terms, LSE delisting date | ok (confirmed by the issuer's own release; corroborated by RTTNews, Seeking Alpha, Packaging Dive) |

_Generated by cron #4 `reversal-bullish-3:55` · tool `tools/reversal_bullish.py` · session 2026-12-07 · contract `bonde-artifact-v5` · `_source=mcp`_
