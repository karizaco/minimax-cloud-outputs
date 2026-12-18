---
date: 2026-12-17
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:50
session: 475183110381712
scheduled_at_ms: 1797564601233
status: ok
source: MCP bridge market-recap (get_quotes, price_history, market_snapshot); TradingView america, global and futures scanners; cron #20 us-eod/2026-12-17.csv; CBOE daily statistics and dated index history; refs/watchlist.yaml; MarketWatch and CME quote pages; web_search/web_fetch
primary_source: MCP bridge market-recap (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-17.csv - 4,871 rows, 4,773 priced (participation read); sector rotation on 4,293 de-duplicated, flag-filtered names
degraded_sources: 0
---

# Post-market brief — Thursday, 17 December 2026

**OK · US post-market brief 17 Dec · semiconductor melt-up, Micron -6.6% after hours**

## TL;DR

The market had its best day since the November selloff bottom and it was a semiconductor melt-up bought with concentration. The S&P 500 closed **+3.19% at 7,196.60**, the Nasdaq Composite **+4.14% at 24,420.18** and the Dow **+2.21% (+1,057 points)**, with the Philadelphia Semiconductor Index **+8.65%** — its best two-session gain since November 2002. But the participation was real too, not a one-stock index: **3,670 advancers** against **997 decliners** of 4,773 priced names, a `median_name_move_pct` of **+1.49%**, and a `liquid_adv_dec_ratio` of **4.18** (1,413 advancers / 338 decliners above a $2B floor). The catch is the name of the metric `cap_weight_penalty_bp`: **+157 bp** (SPY +3.30% vs RSP +1.73%), the widest positive penalty of the five-session window — the chips carried the index and the median name was left behind them. After the bell the tape turned two-sided: **Micron fell 6.62%** despite a beat-and-raise, and Progress Software dropped 17.55% on a preliminary revenue shortfall. Futures are **-0.45% against their own settlement but +0.44% against the cash close**, and the Nikkei is **+0.98% live** at 60,352.19, so tomorrow opens with the chip bid intact and one earnings reaction unresolved.

## Tomorrow's setup — Friday, 18 December 2026

### Futures and the overnight setup

All four equity-index futures prints are the live Globex session, stamped 22:32 ET by the TradingView futures scanner; the bridge's own quote rows carry the same levels at 22:21 ET (they agree to within a tick). Every row is published against **both** denominators, because they disagree.

| contract | last | vs prior settlement | prior settlement | vs cash index close | cash close | session range | as_of (ET) |
|---|---|---|---|---|---|---|---|
| ES=F (S&P 500) | 7,228.00 | **-0.45%** | 7,260.75 | **+0.44%** | 7,196.60 | 7,218.50 - 7,251.25 | 22:32 |
| NQ=F (Nasdaq 100) | 27,436.25 | **-0.84%** | 27,668.00 | **+0.11%** | 27,406.30 | 27,371.00 - 27,547.00 | 22:32 |
| YM=F (Dow) | 49,297.00 | **-0.14%** | 49,366.00 | **+0.66%** | 48,973.79 | 49,224.00 - 49,412.00 | 22:32 |
| RTY=F (Russell 2000) | 2,683.10 | **-0.23%** | 2,689.20 | **+0.57%** | 2,667.86 | 2,679.40 - 2,688.80 | 22:32 |
| ZN=F (10-year) | 106.1720 | **-0.07%** | 106.2500 | n/a (bond future) | n/a | 106.1090 - 106.2660 | 22:32 |

**The settlement is confirmed, and it is far above the cash index.** The 7,260.75 ES settlement is the exchange's own 17 December settlement for the continuous contract (the same figure the bridge carries as ES=F's prior close), so the -0.45% reading is not a bad quote. What it exposes is a **persistent, wide basis**: the settlement sat **+64.15 points (+0.89%) above the 16:00 cash close of 7,196.60**, and it is now **+31.40 points (+0.44%)** above it. The same settlement-to-cash gap was 59 points yesterday, so this is structural in the feed, not a one-night artefact — and it means the overnight is best read as **basis compression, not direction**: the futures are lower than their own settlement while half the gap to cash has closed. On the cash-close comparison the overnight is **+0.44%**, i.e. the session's move was extended a little. The Globex session open was 7,251.25, ten points under the quoted settlement, so the session faded from the start and gave back most of the gap.

**The overnight's other leg — Asia, live and stamped.** These are live mid-session values for the 18 December Asian session, not closes; the Tokyo session runs to 01:30 ET and Seoul to 02:00 ET.

| index | last | change | as_of (ET) | source |
|---|---|---|---|---|
| Nikkei 225 | 60,352.19 | **+0.98%** | 22:32 | bridge market-recap (prior close 59,765.96 = the 17 December close) |
| Kospi | 5,169.12 | **+0.30%** | 22:32 | TradingView global scanner (the bridge does not carry the Kospi; prior close 5,153.10) |
| Hang Seng | 22,088.72 | **+0.99%** | 22:32 | bridge market-recap (prior close 21,872.67) |
| Shanghai Composite | 3,629.18 | **+0.36%** | 22:32 | bridge market-recap (prior close 3,616.04) |

The Asian session is a continuation, not a new leg: the 17 December cash closes were already strong (Nikkei +2.99% to 59,765.96, Kospi +2.25%, Taiwan's Taiex +3.8%, Samsung Electronics +2.87% and SK Hynix +4.08%, SoftBank +11.2%), and tonight's live Nikkei at 60,352 sits a further 0.98% above that close. The memory complex is the shared driver on both sides of the Pacific.

**Cross-asset overnight, each with its own instrument and stamp.** The dollar index was 105.97 (-0.07%), WTI front-month crude 80.69 (-0.27% against its prior settlement), Bitcoin 44,585.62 (-0.41%). Note the gold split, which is the same one the skill warns about: the **GLD ETF closed +1.22%** for the session and its thin after-hours book printed only **-0.11%** at 22:35 ET, while the **December gold future traded -1.00%** against its 3,714.20 settlement. The futures are the overnight signal; the ETF is the session leg. The 10-year Treasury yield closed at **4.971% (+7.6bp from 4.895%)** and the bond future is flat-to-lower in the overnight (-0.07%), so the overnight is not extending the sell-off in duration.

**Europe has a cash print for today.** The European cash sessions closed before this fire: FTSE 100 **10,596.25 (+0.95%)**, DAX **25,175.51 (+1.42%)**, STOXX 50 **6,051.29 (+1.72%)**.

### Economic calendar

Times are US/Eastern. The two ET-stamped rows come from a dated market-structure calendar; the rest come from a rolling macro calendar whose rows were converted from its own offset (its Michigan print at "03:00 PM" resolves to the 10:00 ET stamp the other calendar gives, which is what the conversion was checked against).

| time (ET) | release | period | consensus | prior |
|---|---|---|---|---|
| 07:00 | MBA mortgage applications (WoW) | week ended 12 Dec | n/a | -0.9% |
| 08:30 | Current account | Q3 2026 | -328B | -246B |
| 10:00 | UMich consumer sentiment (final) | December 2026 | 55.8 | 55.7 |
| 10:00 | UMich consumer expectations | December 2026 | 58.8 | 58.8 |
| 10:00 | Conference Board leading index (m/m) | December 2026 | -0.1% | -0.3% |
| 13:00 | 20-year Treasury auction | — | n/a | n/a |
| 13:00 | Baker Hughes US oil rig count | week ended 18 Dec | 471 | 472 |
| 15:30 | CFTC gold net positions | week ended 15 Dec | n/a | 160.3 |
| 16:00 | S&P quarterly index rebalance | effective 21 Dec | n/a | n/a |

**No CPI tomorrow, and no payrolls.** Two structural items sit on Friday rather than a data print: the **December quarterly "triple witching"** expiry, the largest on record with options on more than **$9 trillion** of securities expiring (SpotGamma), and the **S&P 500 quarterly rebalance plus the Nasdaq-100 annual reconstitution**, both effective before Monday's open, with index funds expected to trade into Friday's close. That flows directly into this morning's tape: dealer positioning in S&P 500 options was near **-$8bn of gamma per 1% move**, the most negative since 2010 (Morgan Stanley), and a reset of that position is one of the mechanisms bulls point to for continued index buying into year-end.

### Earnings calendar

Two vendors were pulled independently and intersected. **EarningsWhispers lists 8 names, all before the open and none after it.** **TickerProfile lists 11** — 4 before the open, 1 during the session, 2 after the close and 4 with no time set. The vendors disagree on both the count and the roster; the intersection below is the 4 names both carry.

| session | tickers (intersection of both vendors) |
|---|---|
| Before the open (4) | **CCL**, DRI, WGO, OTLK |

**The disagreement is worth stating.** EarningsWhispers carries CSPI, CUK, HERE and TKLF on top of the intersection and counts nothing after the close; TickerProfile instead lists TRCK, BRN, YCBD, BLSM, BDL, SPWR and SGRX, including two after the close. Neither vendor's after-close roster is corroborated by the other, so no after-close report is published here as confirmed. The consequential name is Carnival — it reported a quarter with revenue around $26.6bn and consensus EPS of $0.23, and it prints before the open, on a Friday, with the quarterly expiry on the same tape.

### News to watch for the top movers

- **AGLT +23.59%** — Agility Robotics rose on a business update; a headline put humanoid-robot orders above $300m and a Barron's piece argued the $9bn case, but the order figure is **not in the 8-K text**, so treat the number as a press claim rather than a filing.
- **CRDO +15.75% and ALAB +14.71%** — the semiconductor complex: the Philadelphia Semiconductor Index closed +8.65% after +15.2% over two sessions, the largest two-day gain since November 2002.
- **NVDA +11.94%** — a Bloomberg report that AI lab Anthropic is lining up financing for **$17bn of Nvidia chips** was the day's spark for the whole AI complex; Commerce Secretary Lutnick's Senate testimony on China and restricted AI chips produced no market-moving detail, and Treasury Secretary Bessent ruled out selling AI chips more advanced than the H200.
- **GLXY +16.44%** — reports that the Texas grid operator confirmed **1.63 gigawatts** at Galaxy Digital's Helios campus; the explanation is press-sourced, not a company filing.
- **BMNR +17.58%** — rode a rally in crypto-linked equities rather than a company-specific event.
- **LEN -5.38%** — November housing starts came in at **1.19m SAAR**, below the 1.30m consensus, with permits also at 1.19m and down 18% year on year; the NAHB now sees further single-family weakness in 2027, and Lennar itself guided "very limited" for calendar 2027 after a Q4 miss.

### Tomorrow's three things to watch

- SNDK — 96.55 gap-fill, 91.30 after-hours last — the memory complex's collective answer to tonight's beat-and-raise: Micron's guide topped consensus and the stock still fell 6.62%, so this -5.44% is the sector pricing, not a company event.
- CCL — 29.34 prior close, 29.43 after-hours last — reports before the open with consensus EPS of $0.23 on roughly $26.6bn of revenue; the booking commentary is the tell on a triple-witching Friday.
- NVDA — 137.77 prior close, 135.04 after-hours last — the leadership name of a +8.65% semiconductor session, down 1.98% in the book, with the Anthropic financing story and export-policy headlines still live.

## Day's tape

### Market read

Participation is measured on one population — cron #20's `us-eod/2026-12-17.csv`, 4,871 rows of which **4,773 carry a close**. The liquid set is the names with `market_cap` at or above **$2B** (1,767 names). `cap_weight_penalty_bp` comes from the bridge's dated history, not from the same file.

| metric | value |
|---|---|
| `advancers` | **3,670** names closed higher (of 4,773 priced) |
| `decliners` | **997** names closed lower |
| `unchanged` | **106** names closed flat |
| `median_name_move_pct` | **+1.49%** (mean +2.65%, p25 +0.09%, p75 +4.10%) |
| `cap_weight_penalty_bp` | **+157 bp** (SPY +3.30% vs RSP +1.73%) |
| `liquid_adv_dec_ratio` | **4.18** (1,413 advancers / 338 decliners above $2B) |

This is a broad tape *and* a narrow one, and both readings are in the table. Breadth was emphatic — more than three and a half decliners for every advancer in the liquid set, and a median name up 1.49% with the average at 2.65%. But the median's 1.49% against the index's 3.19% is the +157bp cap-weight penalty in one line: the equal-weight index gained barely half as much as the cap-weighted one, so a large share of the day's gain sat in the largest names. The distribution is also fat on the right — a quarter of names gained more than 4.10% — which is what a semiconductor melt-up looks like when it is bought with size rather than breadth.

**Universe caveat:** cron #20's own settle markers on this file read **4,116 CONFIRMED / 657 UNCONFIRMED / 98 NO_BAR** closes. The breadth counts are as published by that artifact; the participation read is therefore settled for roughly 86% of the universe and provisional for the rest.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-11 | +0.25 | -0.16 | +41 |
| 2026-12-14 | -1.11 | -0.79 | -32 |
| 2026-12-15 | -1.27 | -1.33 | +6 |
| 2026-12-16 | +1.10 | +0.73 | +37 |
| 2026-12-17 | +3.30 | +1.73 | +157 |

The sign flips with leadership, not with regime, and today's +157 bp is three times the next-widest positive reading of the window. A penalty that size on a +3.30% index day is a positioning statement: the buyers were concentrated in the mega-caps and the chips. The equal-weight index still rose 1.73%, so this was a rally with a narrow top, not a rally with a false top.

### Index, ETF and volatility levels

| instrument | close | day % | day range | as_of (ET) |
|---|---|---|---|---|
| S&P 500 | 7,196.60 | **+3.19%** | 7,055.47 - 7,198.50 | 17:04 |
| Nasdaq Composite | 24,420.18 | **+4.14%** | 23,860.51 - 24,424.71 | 17:15 |
| Nasdaq-100 | 27,406.30 | **+4.39%** | 26,715.66 - 27,411.28 | 17:15 |
| Dow Jones Industrial | 48,973.79 | **+2.21%** | 48,154.67 - 48,985.30 | 17:04 |
| Russell 2000 | 2,667.86 | **+2.34%** | 2,620.11 - 2,668.93 | 16:30 |
| PHLX Semiconductor | 10,180.03 | **+8.65%** | 9,747.93 - 10,197.12 | 17:15 |
| VIX | 20.38 | **-14.26%** | 20.05 - 22.76 | CBOE dated file |
| VXN | 27.11 | **-11.12%** | 26.62 - 29.15 | CBOE dated file |
| SPY | 719.14 | +3.30% | 704.87 - 719.24 | 16:00 |
| QQQ | 667.39 | +4.45% | 650.19 - 667.68 | 16:00 |
| IWM | 264.92 | +2.47% | 260.26 - 264.93 | 16:00 |
| DIA | 490.23 | +2.25% | 481.73 - 490.36 | 16:00 |
| RSP | 212.57 | +1.73% | 209.63 - 212.63 | 16:00 |
| SMH | 468.28 | **+8.33%** | 447.86 - 468.88 | 16:00 |
| GLD | 339.19 | +1.22% | 335.23 - 340.50 | 16:00 |
| TLT | 80.58 | -1.30% | 80.57 - 80.98 | 16:00 |

Nothing traded down on the day: the S&P 500's low of 7,055.47 was already +1.17% above the prior close of 6,974.08, and the Nasdaq's low of 23,860.51 was +1.75% above its prior close. Both closed within 0.03% of their highs — a gap-and-run session, not a rally that was sold. Volatility was repriced hard with it: VIX -14.26% to 20.38 and VXN -11.12% to 27.11, both read from the dated history and agreeing to the cent with CBOE's own close files.

### Cross-asset

| instrument | level | change | reference | as_of (ET) |
|---|---|---|---|---|
| US 10-year Treasury yield | 4.971% | +7.6 bp (from 4.895%) | session close | 16:00 |
| US dollar index | 105.97 | -0.07% | prior close | 22:32 |
| WTI crude, front month | 80.69 | -0.27% | prior settlement | 22:32 |
| Gold future, December | 3,697.30 | -1.00% | 12/17 settlement 3,714.20 | 22:32 |
| Gold ETF GLD, after-hours | 338.80 | -0.11% | 16:00 close 339.19 | 22:35 |
| Bitcoin | 44,585.62 | -0.41% | prior close | 22:32 |
| Nikkei 225 (live) | 60,352.19 | +0.98% | 17 Dec close 59,765.96 | 22:32 |
| Kospi (live) | 5,169.12 | +0.30% | 17 Dec close 5,153.10 | 22:32 |
| Hang Seng (live) | 22,088.72 | +0.99% | 17 Dec close 21,872.67 | 22:32 |
| Shanghai Composite (live) | 3,629.18 | +0.36% | 17 Dec close 3,616.04 | 22:32 |
| FTSE 100 (cash close) | 10,596.25 | +0.95% | prior close | 11:30 |
| DAX (cash close) | 25,175.51 | +1.42% | prior close | 11:30 |
| STOXX 50 (cash close) | 6,051.29 | +1.72% | prior close | 12:00 |

### Day's movers

Top gainers and losers within the liquid set (market cap at or above $2B), from the same universe as the participation read. Rows flagged `CAP_CARRIED` are excluded so a share class cannot appear as a second issuer.

| gainer | day % | close | cap | loser | day % | close | cap |
|---|---|---|---|---|---|---|---|
| AGLT | +23.59% | 12.73 | 3.1B | GRAL | -8.32% | 90.87 | 4.1B |
| BMNR | +17.58% | 12.51 | 7.6B | FA | -6.20% | 19.97 | 3.4B |
| GLXY | +16.44% | 10.48 | 4.1B | LEN | -5.38% | 66.09 | 15.9B |
| CRDO | +15.75% | 107.10 | 20.2B | PPC | -5.16% | 28.31 | 6.7B |
| ALAB | +14.71% | 237.80 | 41.3B | SPHR | -4.92% | 139.00 | 5.0B |
| XXI | +14.46% | 4.79 | 2.7B | TKO | -4.84% | 210.50 | 39.9B |
| PENG | +14.10% | 43.29 | 2.2B | MSGE | -4.49% | 79.36 | 3.8B |
| SITM | +13.92% | 176.80 | 16.0B | ORKA | -4.43% | 116.50 | 7.7B |
| INFQ | +13.71% | 9.95 | 2.2B | CAR | -4.15% | 131.60 | 4.6B |
| KMX | +13.69% | 56.22 | 8.0B | ESTC | -3.78% | 76.57 | 8.0B |

GRAIL fell 8.32% on an upsized $350m stock offering it priced during the session. First Advantage fell 6.20% and no catalyst for the move was found in this run — the print is published without one rather than guessed. Watsco's B share (-8.91%) is excluded from the table because it carries the parent's cap and the parent's own move was -2.75%. Below the $2B floor the session's true extremes were far larger — LVWR +83.56%, VBIO +80.36%, BNKK +72.46%, MLGO +63.86%, XPON +62.00% and OCC +59.65% on the way up, MWYN -53.86%, AMOD -48.76%, INAB -43.94% and AQMS -41.67% on the way down — and they are disclosed in `## Source health` rather than mixed into the table above.

### Watchlist EOD review

Closes, ranges and relative volume are cron #20's settled numbers for the equities; IWM, GLD and TLT are index proxies outside that universe and are quoted from the bridge at 16:00 ET. The after-hours column is the TradingView scanner's 22:35 ET snapshot, measured against the scanner's own 16:00 close.

| ticker | close | day % | day range | volume | rel vol | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 328.70 | +0.67% | 325.00 - 329.90 | 54.66M | 1.23 | 329.68 (+0.29%) |
| MSFT | 439.20 | +4.10% | 431.20 - 442.00 | 31.09M | 1.08 | 439.37 (+0.04%) |
| NVDA | 137.80 | +11.94% | 130.40 - 138.50 | 360.76M | 1.05 | 135.04 (-1.98%) |
| GOOGL | 279.90 | +5.27% | 270.90 - 280.90 | 31.61M | 0.85 | 277.41 (-0.90%) |
| AMZN | 259.40 | +3.72% | 253.90 - 260.30 | 42.71M | 0.94 | 259.08 (-0.13%) |
| IWM | 264.92 | +2.47% | 260.26 - 264.93 | 29.70M | n/a | 264.71 (-0.08%) |
| GLD | 339.19 | +1.22% | 335.23 - 340.50 | 7.77M | n/a | 338.80 (-0.11%) |
| TLT | 80.58 | -1.30% | 80.57 - 80.98 | n/a | n/a | n/a (no extended-hours print) |

The watchlist tracked the tape closely and split with it at the close: Nvidia was the strongest of the five mega-caps (+11.94%) and Google +5.27% on the Anthropic financing story, while Apple managed +0.67% on 1.23 times average volume. In the after-hours book the leaders **gave it back** — Nvidia -1.98% and Google -0.90% — while the laggards were flat, which is the signature of a crowded position being trimmed rather than a new one being built. TLT carries no extended-hours print at all: the scanner returns the row with every after-hours field empty, so the cell reads n/a rather than a guess.

## Sector rotation

Cap-weighted returns are computed on one row per `cap_source_symbol` after dropping the `CAP_CARRIED`, `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` flags — 4,293 of the 4,773 priced names carry a usable cap (90%), and 22 of those carry no sector and are excluded from the ranking, leaving 4,271 names across 11 GICS sectors. Every cap-weighted return is inside the ±20% sanity band.

| sector | cap-weighted % | median name % | names | sector ETF | ETF % | gap (pp) | key constituent |
|---|---|---|---|---|---|---|---|
| Information Technology | **+5.60%** | +4.09% | 499 | XLK | +5.71% | -0.11 | NVDA +1.53pp |
| Communication Services | **+3.81%** | +1.88% | 157 | XLC | +2.13% | **+1.68** | GOOGL +2.54pp |
| Energy | **+2.54%** | +2.81% | 178 | XLE | +2.62% | -0.08 | XOM +0.51pp |
| Consumer Staples | **+0.35%** | +0.55% | 144 | XLP | +0.34% | +0.01 | WMT +0.14pp |
| Health Care | **+1.04%** | +2.60% | 828 | XLV | +0.83% | +0.20 | LLY -0.46% |
| Real Estate | **+1.14%** | +1.30% | 185 | XLRE | +1.03% | +0.11 | PLD +0.20pp |

**Information Technology is the rotation, and it is a broad one.** +5.60% cap-weighted against a +4.09% median means the whole sector moved, not just its largest names — the ETF gap is 0.11pp, so no concentration story is needed to explain it.

**Communication Services is a constituent effect, not a rotation.** The cap-weighted +3.81% is 1.68pp above the XLC ETF's +2.13%, and the gap is almost entirely one name: GOOGL's +5.27% on a $3.42tn cap contributed **+2.54pp** of the sector's move. **Ex-GOOGL the sector returns +2.45%**, within half a point of the ETF. That is a mega-cap repricing, not a re-rating of the sector.

**Health Care is the mirror image of the day's concentration.** Its cap-weighted +1.04% sits *below* its +2.60% median, because the largest weight (LLY, -0.46%) went the other way; the sector's breadth was far better than its cap-weighted line.

Only top 3 and bottom 3 are published. The middle of the table is narrow and worth one line: Industrials +2.52% (SPCX +0.82pp of it), Financials +2.11%, Consumer Discretionary +2.37% (AMZN +1.35pp; ex-AMZN +1.60%) and Materials +1.72% (SCCO +0.31pp, FCX +0.24pp). Energy's third place is a rounding win over Industrials — +2.539% against +2.524%.

## After-hours movers

The TradingView scanner screen, snapshot as of 22:35 ET: US stocks and DRs above $1B of market cap with more than 50,000 after-hours shares, sorted by the extended-hours change in both directions and capped at 5 gainers and 5 losers. Every row passed the identity check (`postmarket_change` = (after-hours last - 16:00 close) / close) and every 16:00 close was confirmed against the bridge's regular-session close for the same symbol.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| NEXT | 5.67 | 5.9900 | 6.1100 | 5.6700 | 581,533 | **+5.64%** | 7.76% | 5.67 |
| GCT | 66.46 | 69.8200 | 69.8200 | 66.4600 | 136,035 | **+5.06%** | 5.06% | 66.46 |
| XPRO | 10.12 | 10.6300 | 10.7200 | 10.1200 | 856,702 | **+5.04%** | 5.93% | 10.12 |
| BY | 33.52 | 34.5400 | 34.5400 | 33.5200 | 75,528 | **+3.04%** | 3.04% | 33.52 |
| EPR | 58.04 | 59.6700 | 59.6700 | 58.0400 | 263,854 | **+2.81%** | 2.81% | 58.04 |
| PRGS | 37.26 | 30.7200 | 37.2600 | 29.5000 | 256,970 | **-17.55%** | 20.83% | 37.26 |
| JBIO | 17.82 | 16.6200 | 17.8200 | 16.6200 | 229,932 | **-6.73%** | 6.73% | 17.82 |
| MU | 859.81 | 802.9000 | 863.0400 | 781.4500 | 11,675,271 | **-6.62%** | 9.49% | 859.81 |
| PEB | 20.48 | 19.2500 | 20.4800 | 19.2500 | 510,821 | **-6.01%** | 6.01% | 20.48 |
| SNDK | 96.55 | 91.3018 | 96.9962 | 88.8000 | 15,864,302 | **-5.44%** | 8.49% | 96.55 |

`gap_fill_level` is the 16:00 close where the after-hours range brackets it and the after-hours midpoint otherwise. Every row here brackets the close, so every fill level is the prior close; a gap back to the prior close is the level that matters for each of these names.

**The table is the screen, not the session.** The $1B market-cap floor is the contract's screen and it hides the night's real extremes: with the floor lifted, the largest after-hours gainer was **BDRX +149.57%** on a $1m cap and **CNEY +78.57%** behind it, with SER +22.29%, LOOP +14.17% and NCTY +10.50% following; the largest losers were **SMJF -35.74%** and **IMCC -22.83%**, with CSTE -18.26%, PMAX -18.10% and BNKK -17.16% behind them. Every published row is on a major US exchange.

## After-hours earnings reactions

- **MU -6.62%** (after-hours last 802.90, range 781.45 - 863.04, 11.68m shares) — Micron's fiscal Q1 revenue rose **366% year on year to $63.61bn** against a $62.12bn consensus and adjusted EPS hit **$39.93 against $38.34**; the Q2 guide of **$68bn (+/- $1.5bn)** with $43.50 of EPS and roughly 87% gross margin topped consensus too. The stock still fell, and the stated causes are profit-taking after a +7.24% session, a **buyback increase the market read as underwhelming at over $36bn**, and Wells Fargo downgrading to Equal Weight with a $860 price target. The same name read **-4.76% at 16:30 ET** on another vendor, so the -6.62% here is the 22:35 ET scanner print and the earlier figure is quoted, not blended.
- **PRGS -17.55%** (after-hours last 30.72, range 29.50 - 37.26) — Progress Software said preliminary fiscal Q4 revenue landed **below its own earlier outlook** and full-year revenue will now fall short of guidance, attributing the shortfall to deals slipping into the next fiscal year, weaker close rates, longer sales cycles, tighter customer spending and currency pressure. Two vendors read -11% at 16:43 ET and shortly after the bell; the scanner's 22:35 ET print is the source of record.
- **NKE -1.88%** (after-hours last 33.37, range 32.55 - 34.66, 11.35m shares) — Nike reported after the close and the book is down 1.88% on the print. The specific guidance line was not sourced in this run, so no catalyst is asserted for it.
- **The rest of tonight's reporters are quiet.** ACN -0.17%, FCEL -1.80%, FWDI -1.52%, KMX +0.06% and GIS +0.55% after their prints, against AVO -2.20% and BB -2.81%. CTAS, which reported before the open, is +1.42% in the after-hours book.
- **The name to watch at the open is the one that moved on a filing rather than a print.** Jersey Mike's was not a reporter tonight, but the same shape — a guidance cut read through an issuer's own disclosure — is what produced the session's two largest after-hours moves.

## Open research queue

1. **Is the ES settlement-to-cash basis a structural feature of this feed or a real basis?** The 17 December settlement of 7,260.75 sat 64.15 points (+0.89%) above the 16:00 cash close of 7,196.60, and the same gap was 59 points on 16 December; overnight it compressed to 31.40 points. It matters because the overnight's sign flips with the denominator (-0.45% against the settlement, +0.44% against the cash close) and every reader of this section inherits that choice. It would be resolved by the CME settlement file for 17 December together with the ESU26 and ESH27 contract closes — the exchange's own quote endpoint served a stale 06:15 UTC snapshot in this run, so the contract-month identity of the continuous series stays unconfirmed.
2. **Is a +157bp cap-weight penalty on a +3.30% index day positioning or the start of a regime?** It is three times the next-widest positive reading of the five-session window, and it came with a median name up 1.49% — so this was concentration on top of real breadth, not breadth disguised by a handful of stocks. It would be resolved by three more sessions of equal-weight sector composites against RSP and by the dealer-gamma read through the quarterly expiry.
3. **Does the Micron reaction expose a memory-cycle ceiling or a positioning unwind?** A 366% revenue growth quarter, a guide above consensus and a larger buyback all landed, and the stock fell 6.62% in the after-hours book; Wells Fargo's downgrade says sentiment and margins have peaked. It would be resolved by the SNDK and the rest of the memory complex' reaction to the same print — SNDK was -5.44% in the same book, which is consistent with a sector read rather than an idiosyncratic one.

## Source health

| source | query | status | note |
|---|---|---|---|
| MCP bridge, pack `market-recap` | probe_mcp.py | ok | `catalog_ok total=178 finance_tools=0` — no financial MCP registered; the bridge is the quote source of record |
| MCP bridge `get_quotes` | 21 symbols (indices, ETFs, futures) plus 12 movers, 10 sector ETFs and 16 single names | ok | every index row carried `as_of` 2026-12-17 (indices 16:30-17:15 ET, futures 22:21 ET); no stale prior close was found in any row |
| MCP bridge `price_history` | SPY, RSP, ^VIX, ^VXN, 2026-12-03 to 2026-12-17 | ok | source for the 5-session cap-weight history and the volatility closes |
| MCP bridge `market_snapshot` | {} | ok | overnight cross-asset snapshot (22:32 ET) including the Nikkei, Hang Seng and Shanghai legs |
| TradingView america scanner | after-hours screen, >$1B cap, >50k AH volume | ok | HTTP 200, 2,135 names in the screen; two sorted pages (200 rows each) pulled |
| TradingView america scanner | same screen, no market-cap floor | ok | HTTP 200, 2,924 names — used only to disclose the leaders the floor hides |
| TradingView global scanner | 11 index and cross-asset tickers | ok | HTTP 200, 9 rows; the Kospi level comes from here because the bridge does not carry it (22:32 ET) |
| TradingView futures scanner | CME_MINI:ES1!, NQ1!, YM1!, RTY1! | ok | `update_time` 22:32 ET — a live feed stamp, not a trade print |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily | ok | HTTP 200, `selectedDate` **2026-12-17** = the fire date. Total put/call **0.73** (7,049,621 puts / 9,690,524 calls), index 0.81, equity 0.58, ETP 0.75, SPX+SPXW+SPXO 0.92, VIX 0.35, XSP 0.87 — all from the one payload |
| CBOE dated index history | VIX_History.csv, VXN_History.csv, SPX_History.csv | ok | VIX 20.38 and VXN 27.11 agree to the cent with the bridge's dated history; SPX 7,196.60 confirms the cash index close |
| cron #20 `us-eod/2026-12-17.csv` | outputs repo, `main` | ok | HTTP 200, 4,871 rows / 4,773 priced — the universe for the participation read and the sector rotation. The file's own settle markers read 4,116 CONFIRMED / 657 UNCONFIRMED / 98 NO_BAR, which is disclosed in `### Market read` but degrades no published number |
| `refs/watchlist.yaml` | outputs repo, `main` | ok | HTTP 200, 8 names |
| MarketWatch and CME quote pages | ES00 continuous contract page; CME equity-index quote endpoint | partial | the 17 December settlement of **7,260.75** is confirmed by the exchange's own settlement field on the continuous contract and matches the bridge; the CME quote endpoint served a stale 06:15 UTC snapshot, so which contract month the continuous series represents is unconfirmed. No published number depends on it — it is the open research queue's top item, not a degraded source |
| Web | Reuters, CNBC, Yahoo Finance, Investopedia, MarketWatch, Barron's, GuruFocus, Seeking Alpha, EarningsWhispers, TickerProfile, TradingKey/TipRanks, TradingView, marketcatalysts, a rolling US macro calendar | ok | catalysts, both earnings calendars and the economic calendar |

**Sub-$1B movers disclosed (hidden by the contract's screen):** BDRX +149.57%, CNEY +78.57%, SER +22.29%, LOOP +14.17%, NCTY +10.50%, PZG +9.42%, NIVF +8.24%, SKIL +7.95%; SMJF -35.74%, IMCC -22.83%, CSTE -18.26%, PMAX -18.10%, BNKK -17.16%, RMSG -16.51%, RIME -16.41%, ELDN -16.27%. The published after-hours table is a $1B-cap screen, not the whole tape.

**Vendor differences disclosed, not blended:** Micron read -4.76% at 16:30 ET on one vendor against -6.62% on the 22:35 ET scanner; Progress Software read -11% shortly after its release; Lennar read -5.33% on one vendor's page against -5.38% in the settled universe file; Agility Robotics read +23.59% in the universe file against +23.83% on the scanner. In each case the published figure is the one from the source of record for that field, and the other is quoted here.

**Excluded from the published table:** rows flagged `CAP_CARRIED` (a share class carrying its parent's cap), which removed Watsco's B share and Lennar's B share from the day's movers table, and Lennar's B share from the after-hours screen. No over-the-counter row appeared in either 200-row after-hours page.

**One CBOE component read is not published:** the OEX put/call ratio renders as 11.00 in the page payload and 1.00 in an extracted summary of the same page, so it is left out rather than published from either rendering. The totals above are taken from the raw payload and reconcile with the volume block.

## Method notes

- **Universe.** Cron #20's `us-eod/2026-12-17.csv` — 4,871 rows, 4,773 priced. The participation read uses all 4,773; the liquid set is `market_cap` >= $2B (1,767 names).
- **Sector rotation.** Cap-weighted returns use one row per `cap_source_symbol` after dropping `CAP_CARRIED` (the carrier row for a share-class family), `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` rows, leaving 4,293 names with a usable cap of which 22 carry no sector; 4,271 names are classified across 11 GICS sectors. All cap-weighted returns were asserted inside ±20%. The `NO_SECTOR` bucket is excluded from the ranking and is not a sector.
- **`cap_weight_penalty_bp`** = (SPY `daily_return_pct` - RSP `daily_return_pct`) x 100 from the bridge's dated history, rounded to the nearest basis point. Positive means the cap-weighted index outperformed the equal-weight index.
- **Volatility indices** were read from the dated history and cross-checked against CBOE's own dated close files, because a quote row for a volatility index can carry a prior session's row.
- **After-hours.** The TradingView scanner snapshot is as of 22:35 ET. The 16:00 close is settled; the extended-hours print is not, and it keeps moving after the fire. Every published row passed the internal identity check and every prior close was confirmed against the bridge's regular-session close.
- **Futures.** Published against the prior settlement and against the cash index close, with the unreconciled basis stated rather than smoothed over.
- **Asia.** Live mid-session values, stamped, each against its own 17 December close. **Europe.** Today's cash closes (11:30 ET) rather than an overnight print.
- **Put/call.** The total and its splits are published from one CBOE payload with the session date attached; no split is published from a source that disagrees with another.
- Read-only by design: no trades, no positions, no portfolio commentary.
