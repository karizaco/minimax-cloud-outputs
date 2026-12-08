---
date: 2026-12-07
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:42 ET
session: 471641459646557
scheduled_at_ms: 1796700601076
status: ok
source: bridge market-recap (get_quotes, price_history, top_movers), TradingView scanner (america after-hours, $1B screen + no-floor screen), cron #20 us-eod/2026-12-07.csv, CBOE daily statistics + VIX/VXN dated close files, refs/watchlist.yaml, Earnings Whispers, Yahoo Finance, TipRanks, EarningShark, Gitdim economic calendar, issuer 8-Ks, web_search
primary_source: bridge market-recap (Yahoo-sourced, quote source of record)
universe: cron #20 us-eod/2026-12-07.csv - 4,859 names, 4,767 priced (liquid set: market cap above $2B, 1,783 names)
degraded_sources: 2
---

# Post-market brief — Monday, 7 December 2026

## TL;DR

This was a broad risk-off session, not a narrow mega-cap break, and the participation read is the proof. The S&P 500 fell 1.02% to 7,222.54, the Nasdaq Composite 1.49% to 23,826.04 and the Russell 2000 1.72%, but the damage ran wider than the headline: across 4,767 priced names the median_name_move_pct was **-1.31%**, with only **1,131 advancers** against **3,537 decliners** and 99 unchanged. The liquid_adv_dec_ratio was **0.32** (425 advancers against 1,337 decliners above $2B cap) — the widest breadth miss of the month. The cap_weight_penalty_bp was just **-4** (SPY -0.95% versus RSP -0.91%), which is the day's real surprise: the equal-weight index fell as hard as the cap-weighted one, so this was not a "sell the megacaps" tape. It was the opposite of Friday's concentrated AI unwind — the selling broadened into the equal-weight and mid-cap names while Nvidia (-5.72% on a delayed quarterly filing) dragged the index. Two catalysts did the damage: Nvidia confirmed it would miss the 10-Q deadline after its chief executive's conduct review, and Anthropic's leadership called for slower AI development. The caveat that changes how this should be read: the overnight futures print is fresh (22:21 ET) and essentially flat, and the Asian cash leg was choppy rather than directional — so tomorrow's setup is a Fed-driven one (the FOMC meets Tuesday, the decision lands Wednesday at 14:00 ET) rather than a continuation of Monday's AI unwind.

## Tomorrow's setup — Tuesday, 8 December 2026

A Fed day, not an AI-continuation day. The FOMC's two-day meeting starts Tuesday with the decision on Wednesday 14:00 ET and the press conference at 14:30 ET; the market is priced for a 25bp hike to a 4.00-4.25% target range. The US futures at 22:21 ET are close to flat against Monday's settlements, so the overnight is not voting on Monday's selloff — and the Asian leg printed mixed rather than directional moves.

### Futures and the overnight setup

The bridge's futures rows carry `as_of` 2026-12-08 03:21Z = **22:21 ET**, nine minutes before the fire. These are live Globex quotes, not the 16:59:59 ET settlement, so an overnight print exists tonight and each row is published against two denominators: the prior settlement (what the futures quote is measured against) and the cash index close (what answers "did the overnight extend the session?").

| instrument | prior settle | live print (22:21 ET) | vs prior settle | cash index close | vs cash close |
|---|---|---|---|---|---|
| ES=F | 7,231.25 | 7,240.50 | **+0.13%** | SPX 7,222.54 | +0.25% |
| NQ=F | 26,490.75 | 26,611.00 | **+0.45%** | NDX 26,454.18 | +0.59% |
| YM=F | 50,481 | 50,454 | -0.05% | DJI 50,420.61 | +0.07% |
| RTY=F | 2,729.10 | 2,728.50 | -0.02% | RUT 2,725.26 | +0.12% |
| ZN=F | 106.1563 | 106.0938 | **-0.06%** | 10y yield 5.004% (-1.8bp) | yields 1.8bp lower |
| GC=F (Dec) | 3,784.80 | 3,810.70 | **+0.68%** | GLD ETF 346.38 (-0.15%) | see note |
| CL=F | 81.59 | 81.24 | -0.43% | — | — |

Read: **the overnight does not extend Monday's session.** ES settled 7,231.25 (-1.01% on the day) and is now 7,240.50, +0.13% against that settlement; NQ is +0.45% against its 26,490.75 settlement. Futures embed fair value, so the +0.25% and +0.59% "vs cash close" figures sit slightly above the cash index by construction — the settlement-to-live comparison is the meaningful one, and it says the overnight is flat.

**Two instrument-specific traps, published separately and never blended.** (1) The **GLD ETF** closed -0.15% at 346.38 and its extended-hours print is 344.65, **-0.50%**, while the December **gold future** is +0.68% at 3,810.70 against its 3,784.80 settlement. The ETF's after-hours book is repricing lazily against a futures market that trades continuously — the futures are the overnight signal, the ETF is the session leg, and neither is "wrong". (2) The bridge's `get_quotes` ZN=F row reports **+0.07%**, measured against the 6 December close rather than Monday's 106.1563 settlement; the settle-to-live move is **-0.06%**. The published number uses the dated `price_history` settlement.

**Asia's cash leg — live, stamped, and not pointing one way.** The Nikkei 225 was 59,357.21, **-0.45%** against its 59,623.36 close, stamped 2026-12-08 02:35Z = 21:35 ET. The Kospi was 5,268.43, **+0.85%**, stamped 03:11Z = 22:11 ET. Press snapshots taken earlier in the Asian session were both negative (Reuters read the Nikkei down 1.37% in early trading; TradingKey logged the Kospi opening down 2.11% before trimming to -0.64%), so both markets recovered into the fire — a live print at a specific minute, not a settled session. Japan's Q3 GDP final and household spending landed before the fire and the two calendars **disagree** on the GDP print (-0.2% on one, -0.8% on the other; household spending -1.4% against -6.8% prior).

### Economic calendar

| time (ET) | event | consensus | prior |
|---|---|---|---|
| 22:03 Mon | China trade balance | 810B | 713B |
| 22:30 Mon | RBA rate decision | 4.85% (hold) | 4.85% |
| 06:00 Tue | NFIB small business index | 98.0 | 97.8 |
| 08:15 Tue | ADP weekly employment change | — | +21.0K |
| 08:30 Tue | US trade balance | -119.3B | -105.0B |
| 08:30 Tue | Nonfarm productivity (revised) | 4.5% | 3.6% |
| 08:30 Tue | Unit labor costs (revised) | -1.4% | -0.7% |
| 11:30 Tue | US 6-week bill auction | — | — |
| 13:00 Tue | US 9-year 11-month note auction | — | — |
| all day Tue | FOMC meeting, day 1 (decision Wed 14:00 ET) | 25bp hike to 4.00-4.25% | 4.00% |

The Fed is the event. The path into it is the note auction at 13:00 ET and a market that has just had a 1% equity drawdown with volatility (VIX 23.26, +7.34%) already bid up.

### Earnings calendar

The calendar vendors disagree on both the count and the names: Yahoo Finance lists 37 earnings for Tuesday, Earnings Whispers 29 (15 before the open, 14 after), EarningShark 53, TipRanks 32 and AskTheDate 26. The roster below is the **intersection of Yahoo Finance and Earnings Whispers**, with the timing disagreement noted where it exists.

| ticker | company | timing | consensus EPS |
|---|---|---|---|
| AZO | AutoZone | before the open | 35.30 (Yahoo) / 36.06 (EarningShark) |
| SUNB | Sunbelt Rentals | before the open | 1.27 / 1.16 |
| SAIL | SailPoint | before the open | 0.08 |
| OLLI | Ollie's Bargain Outlet | before the open | 0.73 / 0.77 |
| ASO | Academy Sports | before the open | 1.06 / 1.22 |
| UNFI | United Natural Foods | before the open | 0.68 / 0.67 |
| CNM | Core & Main | before the open | 0.71 / 0.86 |
| THO | THOR Industries | before the open | 0.11 |
| BRC | Brady | before the open | 1.41 |
| KFY | Korn Ferry | before the open | 1.36 |
| GIII | G-III Apparel | before the open | 1.43 / 1.42 |
| YEXT | Yext | before the open | 0.19 / 0.12 |
| WLY | John Wiley & Sons | before the open | 1.24 |
| SNPS | Synopsys | after the close | 4.12 / 3.09 |
| LULU | lululemon | after the close | 2.21 / 0.98 |
| AVAV | AeroVironment | after the close | 0.42 / 0.46 |
| BRZE | Braze | after the close | 0.14 / -0.22 |
| NAVN | Navan | after the close | 0.12 / -0.01 |
| WOOF | Petco | after the close | 0.02 |
| MAMA | Mama's Creations | after the close | 0.07 / 0.06 |
| BNED | Barnes & Noble Education | after the close | 0.82 / 0.84 |
| CASY | Casey's General Stores | after the close | 5.73 / 5.78 |
| GME | GameStop | timing not confirmed (Yahoo TNS, Earnings Whispers after the close) | 0.29 / 0.20 |

Where the two consensus columns disagree (SNPS, LULU, BRZE, AZO), the gap is a fiscal-calendar or GAAP-versus-adjusted difference between vendors, not a change in the reporting roster — the names agree. Names appearing in only one vendor (ANTA, DBI, GLOO, VERU, YQ, MIND, MEI, SUNB timing) are not published as roster.

### News to watch for the top movers

- **MOD +32.59% to 189.06** — reports of a roughly $15bn Samsung acquisition drove the print; the stock has no company-confirmed deal, so the tape is trading a report, not a signature.
- **BHF -18.32% to 35.76** — Brighthouse terminated its $4.1bn Aquarian Capital merger after the buyer could not deliver binding financing commitments past the 6 December outside date, removing the $70/share cash floor; the company says it will pursue a sale.
- **TSLA -10.36% to 368.12** — Tesla and SpaceX ended merger talks.
- **SNDK -11.35% to 90.83** — Bernstein's Mark Li cut Micron and warned NAND/DRAM prices peak within 6-12 months; Sandisk is flash-only, so the call lands undiluted.
- **AGXI +480.88% to 130.00** — post-SPAC-merger listing with 104,404 shares traded; Benzinga reports it fell more than 16% overnight. Treat the move as a listing artefact, not a market event.
- **RBLX +7.97% to 64.50** — BofA upgraded to Buy and roughly doubled its target to $80 from $48 on AI compressing game-creation costs; the stock closed at its highest level since March.

### Tomorrow's three things to watch

- NVDA — 130.87 prior close, 130.32 after-hours last — the delayed quarterly filing is due Wednesday and the chief executive appears before the House Intelligence Committee on Thursday; the amended filing and the hearing are the two dates that decide the AI complex's next move.
- LULU — 96.89 close, 96.90 after-hours last — reports after the close; holiday comparables and the gross-margin guide are the tell, not the headline print.
- SAIL — 23.57 close, no material after-hours move — reports before the open after a 10.3% Monday slide; the guide is what separates a software de-rate from a company problem.

## Day's tape

### Market read

The participation metrics come from cron #20's published universe for the session (`us-eod/2026-12-07.csv`, 4,859 names, 4,767 priced). The liquid set is every name with a market cap above $2B (1,783 names). The cap-weight penalty and its history come from the bridge's dated `price_history`.

| metric | value | source |
|---|---|---|
| advancers | 1,131 | cron #20 us-eod/2026-12-07.csv |
| decliners | 3,537 | cron #20 us-eod/2026-12-07.csv |
| unchanged | 99 | cron #20 us-eod/2026-12-07.csv |
| median_name_move_pct | -1.31% | cron #20 us-eod/2026-12-07.csv |
| cap_weight_penalty_bp | -4 | bridge price_history (SPY -0.95% vs RSP -0.91%) |
| liquid_adv_dec_ratio | 0.32 | 425 advancers / 1,337 decliners above $2B cap |

Read it against Friday. On 4 December the cap_weight_penalty_bp was -143 and the median name fell only 0.25% — a concentrated, mega-cap-led break. Today it is -4 and the median name fell 1.31%. The selling rotated from the megacaps into the equal-weight and mid-cap names, which is why RSP (-0.91%) did no better than SPY (-0.95%) even with Nvidia -5.72% inside the index and Apple, Microsoft, Alphabet and Amazon all green.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-01 | +0.84 | +0.41 | +43 |
| 2026-12-02 | -0.03 | +0.47 | -50 |
| 2026-12-03 | +0.04 | +0.15 | -10 |
| 2026-12-04 | -1.50 | -0.07 | -143 |
| 2026-12-07 | -0.95 | -0.91 | -4 |

The five-session swing runs from a -143bp concentrated break to a -4bp broad one. The last two sessions are the pair to remember: both were down days, but on Friday only the megacaps sold and on Monday everything did.

### Index, ETF and volatility levels

| instrument | close | change | as_of |
|---|---|---|---|
| S&P 500 | 7,222.54 | -1.02% | 2026-12-07 16:37 ET |
| Nasdaq Composite | 23,826.04 | -1.49% | 2026-12-07 17:15 ET |
| Dow Jones | 50,420.61 | -0.67% | 2026-12-07 16:48 ET |
| Russell 2000 | 2,725.26 | -1.72% | 2026-12-07 16:30 ET |
| Nasdaq 100 | 26,454.18 | -1.64% | 2026-12-07 17:15 ET |
| PHLX Semis | 8,991.85 | -3.96% | 2026-12-07 17:15 ET |
| SPY | 721.14 | -0.95% | 2026-12-07 16:00 ET |
| QQQ | 644.16 | -1.57% | 2026-12-07 16:00 ET |
| IWM | 271.44 | -1.58% | 2026-12-07 16:00 ET |
| DIA | 504.42 | -0.62% | 2026-12-07 16:00 ET |
| RSP | 217.78 | -0.91% | 2026-12-07 16:00 ET |
| SMH | 423.32 | -3.96% | 2026-12-07 16:00 ET |
| GLD | 346.38 | -0.15% | 2026-12-07 16:00 ET |
| TLT | 80.63 | +0.15% | 2026-12-07 16:00 ET |

The Dow at -0.67% against the Nasdaq at -1.49% is the day's shape: the weakest tape was the AI-and-semiconductor complex, not the broad market.

### Cross-asset

| instrument | level | change | note |
|---|---|---|---|
| VIX | 23.26 | +7.34% | CBOE dated close file agrees to the cent; intraday high 24.71 |
| VXN | 32.44 | +6.96% | CBOE dated close file agrees; read from dated history, not the quote row |
| MOVE | 94.25 | +4.22% | bond vol bid with the 10y at 5.004% |
| 10y Treasury | 5.004% | -1.8bp | 5.022% prior |
| Gold (Dec future) | 3,810.70 | +0.68% overnight | settle 3,784.80, +0.04% on the session |
| GLD ETF | 346.38 close / 344.65 AH | -0.15% / -0.50% | ETF after-hours book vs the futures — see the setup section |
| Silver | 45.945 | +1.96% | live, 22:24 ET |
| WTI (front) | 81.24 | -0.43% overnight | settle 81.59, -1.88% on the session |
| Dollar index | 104.713 | +0.07% overnight | settle 104.64 |
| Bitcoin | 46,956 | -0.94% | live, 22:34 ET |
| HYG / LQD | 76.16 / 103.21 | -0.25% / -0.03% | credit did not confirm the equity stress |

### Day's movers

| ticker | close | change | note |
|---|---|---|---|
| AGXI | 130.00 | +480.88% | SPAC merger listing, 104,404 shares; down more than 16% overnight |
| MOD | 189.06 | +32.59% | reports of a ~$15bn Samsung acquisition |
| BLSH | 19.98 | +14.17% | crypto-equity rebound |
| MMSI | 91.09 | +10.04% | 1.87m shares |
| RBLX | 64.50 | +7.97% | BofA upgrade, target doubled to $80 |
| COIN | 98.55 | +7.92% | crypto rebound off a multiyear low |
| MAT | 14.78 | +7.41% | 14.9m shares |
| SM | 31.74 | +7.23% | energy bid |
| BHF | 35.76 | -18.32% | Aquarian merger terminated, $70 floor gone |
| XE | 7.41 | -13.13% | 7.93m shares |
| PBLS | 36.56 | -12.70% | 4.53m shares |
| MWH | 27.89 | -11.60% | 2.12m shares |
| SNDK | 90.83 | -11.35% | Bernstein memory-peak call |
| USAR | 6.70 | -10.79% | 14.6m shares |
| TSLA | 368.12 | -10.36% | SpaceX merger talks ended |
| SAIL | 23.57 | -10.28% | reports before the open Tuesday |
| SEI | 65.47 | -9.96% | 284,630 shares |

### Watchlist EOD review

Volume is the session volume against the mean of the prior ten sessions from the bridge's dated history. The after-hours print is the TradingView scanner's extended-hours session.

| ticker | close | day change | day range | volume vs 10d avg | after-hours |
|---|---|---|---|---|---|
| AAPL | 349.46 | +1.04% | 345.33 - 352.16 | 29.9m / 45.7m (0.66x) | 348.72 (-0.21%) |
| MSFT | 458.57 | +1.90% | 450.52 - 460.17 | 22.0m / 28.6m (0.77x) | 458.60 (+0.01%) |
| NVDA | 130.87 | -5.72% | 126.54 - 132.46 | 328.9m / 368.8m (0.89x) | 130.32 (-0.42%) |
| GOOGL | 287.75 | +0.90% | 286.86 - 291.76 | 25.6m / 40.5m (0.63x) | 287.74 (flat) |
| AMZN | 255.26 | +0.29% | 254.15 - 257.84 | 30.1m / 48.3m (0.62x) | 255.20 (-0.02%) |
| IWM | 271.44 | -1.58% | 270.89 - 275.58 | 19.4m / 26.8m (0.72x) | 270.92 (-0.19%) |
| GLD | 346.38 | -0.15% | 343.27 - 347.11 | 8.5m / 12.4m (0.69x) | 344.65 (-0.50%) |
| TLT | 80.63 | +0.15% | 80.29 - 80.695 | 20.8m / 41.8m (0.50x) | 80.57 (-0.08%) |

The watchlist is the day's cleanest read: the four megacaps that did not break (Apple, Microsoft, Alphabet, Amazon) all closed green and all traded **below** their ten-session average volume — the buyers were not fighting for the winners, they were just not selling them. Nvidia's 328.9m shares were 0.89x its average, so even the most-watched name saw no capitulation volume. And note the breadth consequence: if the megacaps were quiet while the median name fell 1.31%, the selling was in the names nobody was watching.

## Sector rotation

Cap-weighted sector returns are computed on cron #20's universe with one row per `cap_source_symbol`: carrier rows flagged `CAP_CARRIED` (290 names, which would double-count a parent cap), rows flagged `NO_CAP` (143), `NO_SECTOR` (363) and `EX_DISTRIBUTION` (9) are excluded from the cap-weighted columns and from the denominator. 4,312 names carry a cap-weighted return. The sector median is unweighted, so the two columns answer different questions.

| sector | cap-weighted % | median % | ETF | ETF % | gap |
|---|---|---|---|---|---|
| Communication Services | **+1.75** | +0.26 | XLC | +1.74 | 0.01pp |
| Health Care | -0.23 | -2.22 | XLV | -0.02 | 0.21pp |
| Consumer Staples | -0.27 | -0.73 | XLP | -0.18 | 0.09pp |
| Real Estate | -0.45 | -1.14 | XLRE | -0.38 | 0.07pp |
| Financials | -0.55 | -0.95 | XLF | -0.35 | 0.20pp |
| Utilities | -0.58 | -0.51 | XLU | -0.56 | 0.02pp |
| Energy | -0.72 | -1.05 | XLE | -0.67 | 0.05pp |
| Materials | -1.92 | -2.16 | XLB | -1.65 | 0.27pp |
| Consumer Discretionary | -2.04 | -1.81 | XLY | -2.18 | 0.14pp |
| Industrials | -2.11 | -2.45 | XLI | -2.19 | 0.08pp |
| Information Technology | **-2.21** | -2.72 | XLK | -2.23 | 0.02pp |

Every cap-weighted return sits inside ±20% (the range check), and every sector's gap to its ETF is under 0.5pp — so no sector's move is a single-constituent artefact. Communication Services is the only sector up: Meta +3.98% (cap $1,658bn) and Alphabet +0.90% (cap $3,520bn) carried it, and XLC confirms at +1.74%. Information Technology is the worst on both measures, and its gap to XLK is 2bp despite Nvidia at -5.72% — the sector's weakness was carried by the chip complex (Micron -6.73%, Marvell -3.42%, SanDisk -11.35%, AMD -4.84%), not by software. Health Care is the interesting one: cap-weighted -0.23% against a median of -2.22%, i.e. the large-cap healthcare names held while the median healthcare name did not — the same rotation signature as the index.

## After-hours movers

The screen is the TradingView after-hours pull filtered to `market_cap_basic` above $1bn and after-hours volume above 50,000, run once sorted descending and once ascending, then ranked by absolute move. Ten names, five per side. Each row carries its levels: a percentage without a level is not actionable.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| AVPT | 18.08 | 19.17 | 19.17 | 18.08 | 207,730 | +6.03 | 6.03 | 18.08 |
| BKV | 11.44 | 12.00 | 12.15 | 11.0763 | 722,116 | +4.90 | 9.39 | 11.44 |
| PWP | 11.51 | 12.00 | 12.00 | 11.51 | 127,836 | +4.26 | 4.26 | 11.51 |
| GBDC | 12.08 | 12.5439 | 12.5439 | 12.08 | 83,564 | +3.84 | 3.84 | 12.08 |
| ALVO | 3.565 | 3.70 | 3.70 | 3.50 | 99,440 | +3.79 | 5.61 | 3.565 |
| COGT | 38.47 | 26.47 | 38.47 | 26.26 | 1,611,599 | -31.19 | 31.74 | 38.47 |
| TOL | 144.64 | 130.48 | 145.09 | 130.19 | 505,011 | -9.79 | 10.30 | 144.64 |
| MGA | 63.28 | 58.00 | 63.28 | 58.00 | 123,197 | -8.34 | 8.34 | 63.28 |
| AGCO | 102.12 | 96.02 | 102.15 | 96.02 | 162,053 | -5.97 | 6.00 | 102.12 |
| SLG | 49.60 | 47.68 | 49.60 | 47.68 | 159,724 | -3.87 | 3.87 | 49.60 |

All ten rows pass the identity check `postmarket_change == (postmarket_close - close) / close × 100`, and every venue is a major US exchange (NASDAQ or NYSE) — no OTC rows are published.

**The shape of this tape is a bounce, not news.** Every gainer in the table closed **down** in the regular session: AVPT -3.47%, BKV -35.77%, PWP -4.32%, GBDC -2.50%, ALVO -15.32%. These are washed-out names being bought back, not companies reporting good news — BKV had collapsed 36% on the session and is up 4.9% after hours, and ALVO fell 15.3% and is up 3.8%. The one genuine new-information move is COGT, and it is the opposite of a bounce.

The screen's floor hides the session, so it is stated here rather than left implied. With no market-cap floor, the largest after-hours moves were **USNA +24.75%** (18.90, cap $280m — a $180m pre-tax proceeds sale of its Built Brands stake to Hershey; StockTitan's 18:01 ET print read +18.88%, so the move was still extending), **ZCMD +37.28%**, **YMAT +34.86%**, **TWG +33.18%**, **CHGA +31.04%** and **FFAI +27.48%** on the way up, and **WFF -24.94%**, **ELRY -22.30%** and **ABTS -21.95%** on the way down. A separate vendor's liquid-universe screen (2,893 names) has **TROX +13.82%** (2.47, cap $347m) as its session leader — a different "liquid" definition puts a sub-$400m name on top. Two OTC rows were excluded from every published table: MMMM at -99% on a single 0.0001 print and VSEE on an OTC line.

## After-hours earnings reactions

- **COGT -31.19% to 26.47** (1.61m shares, low 26.26, high 38.47) — the company said after Monday's close that the FDA will require a Risk Evaluation and Mitigation Strategy with Elements to Assure Safe Use for any approval of bezuclastinib in nonadvanced systemic mastocytosis, citing liver-injury risk, and that it expects the 30 December PDUFA date to be **extended**. The GIST approval stands and the advanced-systemic-mastocytosis filing still carries a 29 June 2027 date. Vendor prints of the same move differ — Public +(-26.18%) at 17:30 ET, MarketWatch -25.53% at 17:06 ET, scanner -31.19% at 22:35 ET — so the scanner's late print is the source of record here and the others are earlier snapshots of a moving book.
- **TOL -9.79% to 130.48** (505,011 shares) — fiscal Q4 results: diluted EPS $4.11 against $4.58 a year earlier, net signed contract value $2.11bn against $2.53bn on 2,217 homes against 2,598, and quarter-end backlog $4.81bn against $5.49bn. Home sales revenue rose to $3.55bn from $3.41bn and the company repurchased 2.0m shares at an average $138.95. Full-year net signed contracts were $9.81bn against $9.85bn. The order book, not the P&L, is the story.
- **USNA +24.75% to 18.90** — expects about $180m of pre-tax proceeds from its Built Brands stake when Hershey's acquisition of Built Brands closes.

## Open research queue

1. **Is Monday's AI damage governance or demand?** The catalysts were Nvidia's own filing delay (a Form 12b-25 with a Wednesday deadline, after the chief executive's conduct review identified material weaknesses in internal control) and Anthropic's leadership calling for slower AI development, plus a memory-cycle call. Why it matters: if it is governance and a single filing, it washes out and the AI complex mean-reverts into the FOMC; if it is a demand repricing from Anthropic and the NAND cycle, the capex story is being re-underwritten and the AI trade's valuation base changes, not just its sentiment. What would resolve it: Wednesday's amended Nvidia filing — whether internal-control remediation is scoped and time-bound — and whether hyperscaler capex commentary stays intact; a second governance-only event would look identical to Monday's own headlines but would be a confirmation, not a resolution.
2. **Why did Communication Services hold up while Information Technology broke?** XLC +1.74% against XLK -2.23% on a day the whole market fell. Meta +3.98% on a $1,658bn cap and Alphabet +0.90% on $3,520bn carried the winner. Why it matters: if this is a rotation *within* the AI trade — money moving from compute to the platforms that consume it — it is a change of leadership and would persist through the Fed; if it is simply a defensive bid in the two names with the least AI-capex exposure, it is a one-day artifact of a 1% index drawdown and reverses the moment the tape stabilises. What would resolve it: whether Meta's move is an AI-monetisation re-rating with volume behind it, and whether the advertising complex confirms on Tuesday; also whether the XLK/XLC relative holds through Wednesday's decision.
3. **Is the equal-width damage reaching housing and the domestic cycle?** The cap-weight penalty went from -143bp on Friday to -4bp on Monday, and the names that broke hardest were not the megacaps: Toll Brothers' signed contracts fell to $2.11bn from $2.53bn with backlog down $680m year on year, Brighthouse lost its $70/share merger floor, SailPoint -10.28%, and the median name in the universe fell 1.31% while 3,537 names fell. Why it matters: a Fed that hikes 25bp on Wednesday into a decelerating domestic cycle is the scenario in which broadening weakness becomes a recession signal rather than a de-rating. What would resolve it: new-home sales and housing-inventory data for the reaction to the rate path, and whether Tuesday's equal-weight and small-cap relative holds when the note auction clears at 13:00 ET.

## Source health

| source | query / file | status | note |
|---|---|---|---|
| bridge market-recap | get_quotes, index and ETF rows | ok | every index row stamped 2026-12-07 and cross-checked against CNBC; the futures rows are live 22:21 ET prints, not settlements |
| bridge market-recap | get_quotes, ^VXN row | **degraded** | row carried `as_of` 2026-12-04T21:00Z with a -14.84% change while every other index row carried 2026-12-07. Not published. The dated `price_history` row (32.44, +6.96%) was used instead and agrees to the cent with CBOE's own `VXN_History.csv` for 12/07. Degraded source 1. |
| bridge market-recap | get_quotes, ZN=F row | **degraded** | `change_pct` +0.07% is measured against the 6 December close, not Monday's 106.1563 settlement; the published -0.06% comes from the dated `price_history` settlement. Degraded source 2. |
| bridge market-recap | price_history SPY/RSP, ^VIX, ^VXN, ^TNX, futures | ok | dated rows; SPY/RSP rows reproduce the published 5-session penalty history |
| bridge market-recap | top_movers, gainers and losers | ok | two calls, `category` gainers and losers |
| TradingView scanner | america/scan, after-hours, $1bn cap floor | ok | 2006 rows matched in the filtered set, 200 returned per side, sorted locally; validated client `tv_scan.py` (TV_SCAN_V2) |
| TradingView scanner | america/scan, no-floor screen | ok | 3995 rows matched, 200 returned per side; used only to disclose the sub-$1bn leaders |
| TradingView scanner | america/scan, targeted name pull | ok | 19 names pulled in one call with a coverage assertion; used for the watchlist after-hours prints |
| cron #20 | `us-eod/2026-12-07.csv` | ok | 4,859 rows, 4,767 priced, settled-close provenance carried in the file's own meta note; this file exists, so no universe substitution was needed |
| CBOE | daily statistics page payload | ok | `selectedDate` 2026-12-07 equals the fire date; `prevTradingDay` 2026-12-07 |
| CBOE | VIX_History.csv, VXN_History.csv | ok | dated closes agree with the bridge's `price_history` to the cent |
| refs/watchlist.yaml | published file, main branch | ok | 8 names; fetched at run time |
| press and vendor calendars | Earnings Whispers, Yahoo Finance, TipRanks, EarningShark, AskTheDate, Gitdim | ok, with disclosed disagreement | vendor counts 37 / 29 / 53 / 32 / 26; the roster is the Yahoo-Earnings Whispers intersection and the disagreements are published, not averaged |
| press | issuer 8-Ks (TOL, COGT), Bernstein and BofA notes, Google News RSS | ok | catalysts read from filings and dated headlines |

Put/call, from the CBOE daily statistics payload for `selectedDate` 2026-12-07: total **0.92**, index 1.03, equity 0.60, exchange-traded products 1.13, SPX+SPXW+SPXO 1.12, XSP 1.02, VIX 0.67. All components come from that one payload, so they reconcile with the total; no component is sourced from elsewhere.

## Method notes

- Participation read and sector medians use one population — cron #20's published universe for the session — so the breadth counts and the participation counts are comparable within the day. The cap-weight penalty is the only metric drawn from a second source (the bridge's dated history), because SPY and RSP daily returns are not in the universe file.
- Sector cap-weighted returns de-duplicate on `cap_source_symbol` and drop the `CAP_CARRIED`, `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` rows, so a parent cap is counted once and the no-sector bucket does not enter the ranking. All published cap-weighted returns are inside ±20%.
- Futures changes are computed by this brief against the dated prior settlement, and published against both the settlement and the cash index close. Where the bridge's own `change_pct` uses a different base (ZN=F), the dated settlement wins and the difference is disclosed above.
- The after-hours screen caps at ten names, five per side, on the $1bn-cap floor; the names the floor excludes are published in prose in the same section, with their percentages, so the table is not mistaken for the whole tape.
- All after-hours figures are a snapshot as of the fire (~22:35 ET) and the book was still moving afterwards — the COGT row alone moved from -25.5% at 17:06 ET to -31.19% at the fire.
- No position, sizing or trade recommendation is expressed anywhere in this brief. Read-only by design.
