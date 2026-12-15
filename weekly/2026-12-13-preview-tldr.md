# Weekly Recap & Preview — 2026-W50 TL;DR (week ended Fri 2026-12-11)

**DEGRADED 0 · weekly recap & preview · every source resolved, prices quadruple-verified**

**Fire:** Sun 2026-12-13 17:47 ET · **Recap:** Dec 7 – Dec 11 (5 sessions) · **Forward:** Dec 14 – Dec 18
**Basis:** Fri Dec 4 close → Fri Dec 11 close. Read-only; no positions, no advice.
**Corrected and republished 2026-12-15** — the original listed five degraded sources and wrongly
reported the watchlist as absent. No price, weekly % or index level was wrong; the watchlist section,
an FRED index leg, a constituent sector drill-down and the BLS API series were added. See
`docs/IMPROVEMENTS-cron22-weekly-market-recap-preview.md`.

## The week in five bullets

- **Down 3.16%, and Thursday did it.** S&P 500 **7,066.17 (−3.16%)** — **−2.91% Thursday**, **+0.28% Friday**. Nasdaq **−2.48%**, Dow **−3.48%**, Russell 2000 **−4.57%** (worst major index), VIX **+7.29%** to 23.25 after a **+26.53%** spike Thursday. **84% of S&P 500 components fell** (MarketWatch); only **17.4% of $2bn+ US-listed names advanced** (12,011-name pull). The S&P is **9.63% below its Oct 6 record close**.
- **The Fed hiked 25bp to 4.00–4.25%, 12–0, and promised two more.** The December SEP's **2027 median moved to 4.6%** — **9 of 18 dots** see two more hikes, **8** see three. **Core PCE 2027 revised UP to 2.7%** (from 2.5%); longer-run rate 3.4%, highest since 2015. **Warsh**: inflation "too high… The Committee will deliver price stability." **Cook Friday**: "at least two or three more hikes are in order." **January hike priced at ~69%** (CME, Reuters Dec 11); the full vendor range is 67–99%.
- **Thursday's real cause was AI financing, not the Fed.** **Nscale paused its West Virginia Anthropic data center** — "full financing for Monarch is not yet secured" — on a **$45bn** Anthropic deal with **$69bn** of planned capex. **Nvidia's delayed 10-Q** then disclosed **material weaknesses in internal control** and warned that **AI data-center partners are struggling to raise capital**. GOOGL **−3.74%**, NVDA **−5.46%**, TSM **−5.03%**, chip index **−4.7%** Thursday; the Dow's worst day in over a month.
- **Oil collapsed on Iran de-escalation; energy and utilities went with it.** The House passed a **war-powers resolution 213–208** and **Eisenkot replaced Netanyahu** as Israeli PM, both Thursday. **Brent −7.49% to 84.77**, **WTI −7.16% to 77.20**. **Energy −6.50% was the worst sector**, **utilities −5.85%**; airlines ripped (**UAL +10.81%** Friday). Meanwhile **communication services was the only sector up (+2.73%)** on **AppLovin +15.75%** (Stifel, Wedbush, JPMorgan) — and only communication services was up.
- **Bonds rallied while stocks fell.** The **10-year fell 13.9bp to 4.883%** (Treasury's own curve: **4.88%** vs 5.01%). The economy was soft: **existing home sales 3.49m, −14.7% y/y, a 16½-year low**; **NFIB 95.2, a two-year low**; November payrolls **−6,000**. Thursday's **CPI was exactly in line** (headline **−0.1% m/m, 3.7% y/y; core +0.2%, 2.9%**), with **gasoline −8.6%** doing the work.

## The published watchlist: duration over beta

- The watchlist is a **published file** (`refs/watchlist.yaml` in the outputs repo, 8 tickers, live since 2026-11-06) — the original brief wrongly called it missing. **All 8 names sit inside the deployed universe.**
- **Only TLT rose (+1.58%).** Its five `earnings_flag` mega-caps all fell — **NVDA −8.13%, GOOGL −5.80%, MSFT −2.24%, AAPL −2.09%, AMZN −0.84%** — and the small-cap leg **IWM −4.55%** took the worst of it. The list's own notes ("duration leg", "gold leg", "small-cap beta leg") read like a scoreboard: duration worked, beta did not.
- **None of the five mega-caps reports in Dec 14–18** (nearest: MSFT Jan 26–27, AAPL Jan 28, GOOGL Feb 3, AMZN Feb 4, NVDA Feb 24), so the watchlist's forward risk this week is **macro, not earnings**.

## Universe: only two scheduled events

- **Oracle (ORCL) Dec 14 AMC** (call 5:00 pm ET) and **Micron (MU) Dec 17 AMC** (call 4:30 pm ET) — the only two of the 24 universe names reporting in the window (TradingView scanner, 24/24 resolved). Consensus **ORCL EPS $1.56** (vs $1.88–1.89 on a different GAAP basis), revenue **$21.31–21.33bn**; **MU EPS ~$37.95**, revenue **~$61.6bn** against a guide of $61.5bn ±$1.5bn, implied move ±7.5%. ORCL's implied move is **±10.7%**, inflated by Dec 18 options expiry.
- **No ex-dividend dates in the window.** In-window payments: **GOOGL Dec 14, MCD Dec 15, QCOM Dec 17**. No splits.
- **Read:** the two worst universe names this week — **CRWD −13.43%** (and Michael Burry publicly short it) and **NVDA −8.13%** (unresolved 10-Q overhang) — have **no scheduled catalyst** next week, so their risk is the factor, not the calendar.

## One-line source note

**Degraded sources: 0.** All 45 universe/ETF weekly percentages reproduced **exactly** across the bridge, TradingView and Yahoo; universe closes confirmed against shibui with **0 mismatches**; the index levels now confirmed by a **third** source (**FRED**: SP500, DJIA, NASDAQCOM, VIXCLS all match to 0.000pp, no API key needed); the 10-year against the **US Treasury's own CSV**; CPI and unemployment from the **BLS public API v2**; and the sector move now carries a **constituent-level drill-down** (median delta 0.89pp against the ETF proxies — Energy Minerals −6.51% vs XLE −6.50%).

*Full detail in `weekly/2026-12-13-preview.md`. Generated by cron #22, fire date 2026-12-13.*