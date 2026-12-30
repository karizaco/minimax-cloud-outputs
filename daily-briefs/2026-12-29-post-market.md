---
date: 2026-12-29
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:45
session: 479423376699675
scheduled_at_ms: 1798601400658
status: degraded
run_status: on_time
session_close_et: "16:00"
source: bridge market-recap (Yahoo-sourced) + TradingView scanner + cron #20 us-eod/2026-12-29.csv + CBOE dated index files + web_search
primary_source: bridge market-recap get_quotes / price_history
universe: cron #20 us-eod/2026-12-29.csv - 4,864 names, 4,860 priced
degraded_sources: 1
---

# Post-market brief — Tuesday, 29 December 2026

**DEGRADED 1 · US post-market brief · CBOE put/call page blocked from this egress**

- **Since yesterday's brief:** the after-hours screen is a clean sheet — every one of yesterday's ten names is gone and all ten of tonight's are new. New on the gainer side: BHVN, SSMR, GRAL, HRMY, DFTX. New on the loser side: MIAX, TH, ZBIO, UWMC, CALY. Dropped off entirely: HROW, AVAH, IONQ, GENB, IQMX, FOUR, VERX, YMM, TARS, ACCV.
- **The one number:** liquid_adv_dec_ratio 0.61 — 653 liquid names rose against 1,072 that fell, behind an index that lost only 0.34%.
- **The deviation:** Cboe's daily-statistics page returned HTTP 403 from this egress, so tonight's put/call ratio is read from a search snapshot of that page and its session date could not be asserted from the payload.
- **Where the detail is:** every table is in this file — the cap-weight penalty over five sessions, the after-hours level set for ten names, the sector ranking with its ETF cross-check.

## TL;DR

The S&P 500 lost 0.34% to 7,393.40 on a thin holiday session, but the damage underneath was wider than the headline: **1,861 advancers** against **2,718 decliners** and 281 unchanged, **median_name_move_pct -0.20**, **liquid_adv_dec_ratio 0.61** and **cap_weight_penalty_bp -16** (SPY -0.313% against RSP -0.156%), so the cap-weighted index gave up more ground than the equal-weight one and more liquid names fell than rose. Mega-cap tech did the damage (GOOGL -1.59%, NVDA -1.23%, MSFT -0.41%; the semiconductor index -1.94%) while energy bucked the tape (cap-weighted +1.18% against XLE +1.30%, with XOM +0.89% and CVX +0.90%), and the real-estate and communication-services blocks were hit hardest (-0.65% and -1.15% cap-weighted). Volatility rose but stayed calm (VIX 15.55, +0.78% after a 16.06 high; VXN 21.71, +3.28%), the put/call page could not be read from this egress, and no S&P 500 company reported after the close — so tonight's after-hours tape is index and metals flow (BHVN +5.74%, SSMR +4.53%) rather than earnings flow, while the futures overnight extends the session's decline by nothing.

## Tomorrow's setup — Wednesday, 30 December 2026

A thin pre-holiday session: the day's events are the Chicago PMI at 09:45 ET, the EIA petroleum report at 10:30, the Baker Hughes rig count at 13:00 and the FOMC minutes at 14:00 (from the 8-9 December meeting). The only earnings of note are Taylor Devices before the open. Friday 1 January is a full US market holiday, and Thursday's calendar is jobless claims plus natural-gas inventories.

### Futures and the overnight setup

The futures prints are fresh — stamped 22:21 ET, nine minutes before the fire — so this is a live overnight, not a settlement reprint. The read is that the overnight extended nothing: ES 7,460.50 is +0.07% against today's 7,455.00 settlement and +0.05% against the cash-close-implied fair value of 7,456.72. The Dow and the Russell are the same story; the Nasdaq is the only equity index with a small overnight bid. Crude is the one leg that moved against the tape, and gold was flat after a hard session.

| instrument | overnight last | vs today's settle | vs today's cash close (basis-adjusted) | stamped |
|---|---|---|---|---|
| ES=F (S&P 500) | 7,460.50 | +0.07% | +0.05% (implied fair value 7,456.72) | 22:21 ET |
| NQ=F (Nasdaq 100) | 28,078.25 | +0.21% | +0.19% (implied 28,024.76) | 22:21 ET |
| YM=F (Dow) | 50,830.00 | +0.04% | +0.07% (implied 50,796.79) | 22:21 ET |
| RTY=F (Russell 2000) | 2,705.90 | +0.04% | +0.05% (implied 2,704.43) | 22:21 ET |
| ZN=F (10-year) | 105.656 | -0.04% | n/a (no yield read carried) | 22:21 ET |
| CL=F (WTI) | 78.38 | -0.70% | n/a | 22:21 ET |
| GC=F (gold) | 3,562.70 | -0.04% | n/a | 22:21 ET |

The cash-close comparison is derived, not quoted: the prior session's basis (settlement minus cash close — 63.32 points on the S&P, 268.99 on the Nasdaq, 340.85 on the Dow, 18.10 on the Russell) is applied to today's cash close, and the overnight prints sit within 0.2% of those fair values. **The overnight extended the session's move by nothing.** The Globex range tells the same story: ES traded 7,446.50 to 7,465.00, a 0.25% band around the settlement, so the session faded and recovered without a fresh bid.

The Asia cash leg is the reason the futures are not lower. Tokyo is +0.38% at 60,985.36 (stamped 21:35 ET), Hong Kong +1.28% at 22,784.59 (22:16 ET) and Shanghai +0.12% at 3,566.63 (22:16 ET) — but Seoul is the outlier, down 1.36% at 5,167.28 (22:11 ET), so this is an Asia up move with a Korea exception, not a clean regional bid. Crude is the overnight's only firm leg: WTI settled 78.93 (down 1.20% from Monday's 79.89) and is 78.38 in the overnight.

### Economic calendar

| when (ET) | Wednesday 30 December | rest of the week |
|---|---|---|
| 09:45 | MNI Chicago PMI, December (prior 57.4) | Thu 31 Dec: initial jobless claims 08:30, EIA natural-gas inventories 10:30 |
| 10:30 | EIA weekly petroleum status (crude, distillates, refinery runs) | Fri 1 Jan: US equity markets closed for New Year's Day |
| 13:00 | Baker Hughes rig count (prior 614 total, 477 oil) | |
| 14:00 | FOMC minutes, 8-9 December meeting | |
| 20:30 | China manufacturing and non-manufacturing PMI, December | |
| 18:00 | Korea CPI, December | |

Times are from the MNI/Benzinga/FinanceCalendar calendars. The Chicago PMI forecast (59.4) and the EIA crude-stock change (-2.10M) are the vendor numbers; they are published here as calendar entries, not as forecasts this brief endorses.

### Earnings calendar

The vendors disagree on the count and on the names, so the roster below is the intersection of two or more sources: askthedate lists 7 companies, EarningsWhispers 3 (2 before the open, 1 after the close) and TradingView's next-earnings stamps confirm 9 more dates on 30 December. Eight names are carried by at least two sources.

| ticker | company | session | EPS est | sources |
|---|---|---|---|---|
| TAYD | Taylor Devices | before the open | 0.92 | askthedate, EarningsWhispers, TradingView |
| YRD | Yirendai | before the open | n/a | EarningsWhispers, TradingView |
| CNXU | Conexeu Sciences | before the open | -0.11 | askthedate, TradingView |
| MSS | Maison Solutions | before the open | 0.20 | askthedate, TradingView |
| FLWBF | Flow Beverage | before the open | 0.007 | askthedate, TradingView |
| FOMI | Formation Minerals | before the open | n/a | askthedate, TradingView |
| KAVL | Kaival Brands Innovations | before the open | n/a | askthedate, TradingView |
| PROCF | Procaps Group | before the open | n/a | askthedate, TradingView |

North European Oil Royalties (NRT) is carried by EarningsWhispers alone as an after-the-close reporter and is not corroborated by the other two calendars, so it is named here but not treated as part of the roster. TradingView places FLWBF, FOMI, KAVL and PROCF on over-the-counter venues, so four of the eight are not primary US listings.

### News to watch for the top movers

- **SEED** (+161.21%, 1.06) — Origin Agritech announced on 29 December a private placement of 2,100,000 ordinary shares at $1.40, for gross proceeds of $2.94 million; that is a 245% premium to the $0.4058 close of 28 December, and the release was published at 08:30 ET, before the session's move.
- **WTF** (+118.71%, 1.59) — Waton Financial ran from $0.7270 to $1.5900 on 623 million shares of turnover with no company release located in this run; treat it as flow, not a re-rating, and watch whether it holds the 1.50 handle.
- **RMSG** (+95.78%, 0.1762) — Real Messenger's jump is attributed to speculation around the 1-for-15 share consolidation shareholders approved on 16 December to address Nasdaq's minimum bid-price rule; no new operating update or contract announcement was identified.

### Tomorrow's three things to watch

- IONQ — 32.05 close, 32.05 gap-fill — joins the S&P MidCap 400 before the 4 January open, replacing Equitable Holdings; index funds must own it by then, so the +8.39% is dated flow.
- SSMR — 12.68 after-hours print, 12.13 gap-fill — rides spot silver's 1.5% rebound to $42.48 and March silver futures' 2.29% gain in the European morning; the read is the metals bid, not a company event.
- TAYD — 60.44 close, 60.44 gap-fill — reports before the open on 30 December with a consensus EPS estimate of $0.92; guidance is the tell, not the print.

## Day's tape

### Market read

| metric | value | how it was measured |
|---|---|---|
| advancers | 1,861 | cron #20 universe, 4,860 priced names, change_pct above zero |
| decliners | 2,718 | same universe, change_pct below zero |
| unchanged | 281 | same universe, change_pct exactly zero |
| median_name_move_pct | -0.20 | median of change_pct across the 4,860 priced names |
| cap_weight_penalty_bp | -16 | SPY -0.313% minus RSP -0.156%, bridge price_history, 29 December session |
| liquid_adv_dec_ratio | 0.61 | 653 advancers to 1,072 decliners among names with market cap above $2B (1,770 names) |

The participation read and the tape disagree in the usual way: the index lost 0.34% while the median name lost 0.20% and liquid names fell 1.6-to-1. The cap-weight penalty of -16 basis points says the mega-caps were the heavier drag — the equal-weight index lost less than the cap-weighted one — and that has been the case on four of the last five sessions.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-22 | -0.380 | -0.126 | -25 |
| 2026-12-23 | +0.788 | +0.718 | +7 |
| 2026-12-24 | +0.788 | +0.828 | -4 |
| 2026-12-28 | -0.223 | -0.060 | -16 |
| 2026-12-29 | -0.313 | -0.156 | -16 |

Both ETFs' daily returns come from one bridge price_history call over 15-29 December; the penalty is (SPY minus RSP) times 100, rounded to the nearest basis point.

### Index, ETF and volatility levels

| instrument | close | day % | day range | as_of |
|---|---|---|---|---|
| S&P 500 | 7,393.40 | -0.34% | 7,376.74-7,418.03 | 16:36 ET |
| Nasdaq Composite | 24,936.33 | -0.61% | 24,882.17-25,114.65 | 17:15 ET |
| Nasdaq 100 | 27,755.77 | -0.60% | 27,697.76-27,943.50 | 17:15 ET |
| Dow Jones | 50,455.94 | -0.05% | 50,344.04-50,584.99 | 16:37 ET |
| Russell 2000 | 2,686.33 | -0.22% | 2,678.43-2,697.44 | 16:30 ET |
| Philadelphia Semiconductor | 9,634.80 | -1.94% | 9,600.18-9,789.49 | 17:15 ET |
| VIX | 15.55 | +0.78% | 15.41-16.06 | 16:15 ET |
| VXN | 21.71 | +3.28% | 20.82-21.80 | 16:15 ET |
| SPY | 736.27 | -0.31% | 734.55-738.67 | 16:00 ET |
| RSP | 217.38 | -0.16% | 216.72-217.64 | 16:00 ET |
| QQQ | 674.72 | -0.58% | 673.30-679.33 | 16:00 ET |
| IWM | 266.58 | -0.24% | 265.70-267.69 | 16:00 ET |
| DIA | 503.80 | -0.06% | 502.71-505.10 | 16:00 ET |
| SMH | 444.03 | -1.70% | 442.55-451.08 | 16:00 ET |
| GLD | 324.24 | -1.45% | 323.92-328.89 | 16:00 ET |
| TLT | 79.45 | -0.28% | 79.27-79.51 | 16:00 ET |

Every index row was date-checked: all of them carry a 29 December as_of, so no row is a prior session's print — the trap that spoiled the 10 November run. The volatility indices were read from the bridge's dated price_history and then cross-checked against Cboe's own dated files (VIX_History.csv and VXN_History.csv), which agree to the cent: VIX closed 15.55 (high 16.06) and VXN 21.71 (high 21.80) on 29 December.

### Cross-asset

Gold was the session's loser and silver its mirror image: spot silver gained 1.5% to $42.48 an ounce in the European morning (Reuters) and March silver futures rose 2.29% to $42.855 against Monday's settlement, while the gold future settled 1.54% lower at 3,564.20 and the GLD ETF closed -1.45%. The after-hours prints do not contradict that split: GLD is +0.15% at 324.74 while the February gold future is -0.04% at 3,562.70 — a thin ETF book repricing lazily while the futures trade continuously. WTI settled 78.93 (-1.20% on the day) and is 78.38 overnight. The 10-year future is 105.656, -0.04%.

### Day's movers

| ticker | name | day % | close | sector | rel. volume |
|---|---|---|---|---|---|
| IONQ | IonQ | +8.39% | 32.05 | Information Technology | 2.18x |
| BEP | Brookfield Renewable | +6.92% | 37.07 | Utilities | 1.66x |
| MRNA | Moderna | +6.90% | 251.00 | Health Care | 0.85x |
| S | SentinelOne | +5.02% | 36.58 | Information Technology | 0.79x |
| OKTA | Okta | +4.98% | 242.50 | Information Technology | 0.73x |
| AKAM | Akamai Technologies | +4.01% | 122.00 | Information Technology | 0.67x |
| ALAB | Astera Labs | -5.31% | 197.80 | Information Technology | 0.59x |
| SITM | SiTime | -5.25% | 149.90 | Information Technology | 0.63x |
| MU | Micron Technology | -4.54% | 712.40 | Information Technology | 0.74x |
| CDE | Coeur Mining | -4.52% | 11.63 | Materials | 0.68x |
| CBRS | Cerebras Systems | -4.49% | 119.00 | Information Technology | 0.34x |
| FRHC | Freedom Holding | -4.35% | 178.30 | Financials | 0.67x |

The liquid large-cap tape (831 names above $10B of market cap) is a semiconductor story: IonQ on its index inclusion, and the chip complex sold on the day (ALAB, SITM, MU, CBRS) with the semiconductor index down 1.94%. Below that size the session's extremes are far larger and are not in cron #20's universe file — Origin Agritech +161.21%, Waton Financial +118.71%, Real Messenger +95.78%, Einride +90.45%, ATIF Holdings +66.67% on the upside, and Nexera Technologies -54.99%, Maase -40.63%, Cogent Communications -30.50%, Estrella Immunopharma -26.29% and HCW Biologics -24.89% on the downside.

### Watchlist EOD review

| ticker | close | day % | day range | volume | rel. volume | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 343.40 | -0.10% | 341.63-345.17 | 19,457,480 | 0.44x | 343.39 (-0.00%) |
| MSFT | 461.84 | -0.41% | 459.31-465.27 | 10,781,856 | 0.40x | 462.20 (+0.08%) |
| NVDA | 140.11 | -1.23% | 139.33-143.15 | 130,758,351 | 0.42x | 139.84 (-0.19%) |
| GOOGL | 285.55 | -1.59% | 284.55-290.39 | 20,938,954 | 0.60x | 284.655 (-0.31%) |
| AMZN | 273.99 | -0.02% | 272.37-274.63 | 17,547,350 | 0.42x | 274.25 (+0.09%) |
| IWM | 266.58 | -0.24% | 265.70-267.69 | 13,659,897 | n/a | 266.69 (+0.04%) |
| GLD | 324.24 | -1.45% | 323.92-328.89 | 7,127,247 | n/a | 324.74 (+0.15%) |
| TLT | 79.45 | -0.28% | 79.27-79.51 | 23,782,472 | n/a | 79.4166 (-0.04%) |

The watchlist is flat to the downside in the after-hours session: nothing in the eight names moved more than a third of a percent after the bell, which is the strongest signal in tonight's tape — the after-hours bid came from Biohaven, silver and the small-cap screen, not from the mega-caps.

## Sector rotation

| sector | cap-weighted % | median % | sector ETF | ETF % | gap |
|---|---|---|---|---|---|
| Energy | +1.184% | +0.924% | XLE | +1.30% | 0.12pp |
| Health Care | +0.068% | -0.593% | XLV | +0.20% | 0.13pp |
| Consumer Staples | +0.063% | 0.000% | XLP | -0.06% | 0.12pp |
| Communication Services | -1.149% | -0.192% | XLC | -0.84% | 0.31pp |
| Information Technology | -0.767% | -0.386% | XLK | -0.62% | 0.15pp |
| Real Estate | -0.646% | -0.474% | XLRE | -0.69% | 0.04pp |

Top three and bottom three, cap-weighted on one row per share class, with every published return range-checked inside plus or minus 20%. No sector shows a gap above 0.5pp against its ETF, so no single constituent is carrying a sector's move — the differences are shape, not rotation. Energy is the one place where the cap-weighted column and the median diverge in the other direction: the majors did the work (ExxonMobil +0.89%, Chevron +0.90%) while the median name still gained 0.92%, so the whole sector rose. Health Care is the mirror image, with a flat cap-weighted return and a -0.59% median — Eli Lilly +0.31% against UnitedHealth -0.38%, with Moderna +6.90% inside the cap-weighted column. Information Technology's -0.77% is a concentration story rather than a rotation: Alphabet -1.59%, Nvidia -1.23% and Microsoft -0.41% against Akamai +4.01% and Okta +4.98% inside the same sector.

The cap-weighted columns cover 4,407 de-duplicated names of the 4,860 priced names in the universe file; rows flagged for no sector or no cap are excluded from every cap-weighted column, and share classes are collapsed onto their parent's cap so no parent is counted twice.

## After-hours movers

The contract screen: US stocks and funds above $1B of market cap with more than 50,000 after-hours shares, 1,930 names in the screen. Five gainers and five losers by absolute move; every row carries the full level set. The gap-fill rule is deterministic: where the after-hours low and high bracket the 16:00 close the gap fills at the prior close, otherwise the reference is the after-hours midpoint.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| BHVN | 12.23 | 12.9317 | 12.9317 | 12.0300 | 127,137 | +5.74% | 7.37% | 12.2300 |
| SSMR | 12.13 | 12.6800 | 12.6800 | 12.1000 | 74,097 | +4.53% | 4.78% | 12.1300 |
| GRAL | 85.81 | 87.8200 | 87.8200 | 85.8100 | 88,679 | +2.34% | 2.34% | 85.8100 |
| HRMY | 40.22 | 41.0200 | 41.0200 | 40.2200 | 83,855 | +1.99% | 1.99% | 40.2200 |
| DFTX | 32.68 | 33.3300 | 33.3300 | 32.6800 | 280,992 | +1.99% | 1.99% | 32.6800 |
| MIAX | 39.84 | 38.6200 | 39.8400 | 38.6200 | 184,943 | -3.06% | 3.06% | 39.8400 |
| TH | 13.56 | 13.1500 | 13.5600 | 13.1500 | 312,066 | -3.02% | 3.02% | 13.5600 |
| ZBIO | 22.95 | 22.3000 | 22.9500 | 20.7113 | 81,044 | -2.83% | 9.75% | 22.9500 |
| UWMC | 1.03 | 1.0016 | 1.0300 | 1.0000 | 1,215,869 | -2.76% | 2.91% | 1.0300 |
| CALY | 17.17 | 16.7145 | 17.1700 | 16.7145 | 372,993 | -2.65% | 2.65% | 17.1700 |

Every row passed the self-check (the scanner's change equals the last print against the close, to 0.06pp) and every prior close was confirmed against the bridge's primary listing: Biohaven 12.23, Sunshine Silver 12.13, GRAIL 85.81, Harmony 40.22, Definium 32.68, Miami International 39.84, Target Hospitality 13.56, Zenas 22.95, UWM Holdings 1.03, Callaway 17.17. No row in the table is on an over-the-counter venue, no row is a single print, and no prior close is a suspiciously round number.

The screen's floor hides the session: without the $1B market-cap requirement the biggest after-hours moves of the night are below the table — Asia Pacific Wire & Cable +29.45% (1.23), Jowell Global +23.68% (1.88), Compower +20.29% (7.47), Wheeler Real Estate Investment Trust +14.77% (0.293), Yiren Digital +12.80% (0.4636), Teads Holding +12.14% (0.2291) and Chegg +9.41% (0.478). The published table is the contract's screen, not the whole tape.

## After-hours earnings reactions

No S&P 500 company reported after the close on 29 December, so tonight's after-hours tape is not an earnings tape. What it is, is index and commodity flow: Biohaven's +5.74% and Sunshine Silver's +4.53% on no issuer release (Biohaven's investor-relations page carries nothing since 3 December), GRAIL's +2.34% against a 3.01% session loss, and a Nasdaq-volatility bid that showed up in the VXN's +3.28% rather than in the after-hours prints.

One vendor's after-hours table cannot be reproduced and is not published. WiseView's S&P 500 board shows Norfolk Southern +4.41% to $349.56, Huntington Ingalls -2.85%, Marsh & McLennan +2.94%, Mid-America Apartment +2.00%, Ingersoll Rand -2.73%, Diamondback Energy -2.00% and NetApp -2.00%. The TradingView scanner shows no after-hours move in any of the seven — the last print equals the 16:00 close in every case, on real volume (Norfolk Southern 101,420 shares, NetApp 192,268) — and Public.com carries Norfolk Southern flat at $334.79 at 16:30 ET. This brief publishes the scanner's prints and names the disagreement rather than blending the two.

## Open research queue

1. Why does WiseView's S&P 500 after-hours board show seven names moving 2-4% when the scanner, the exchange tape and Public.com all show them at the close? It matters because tonight's read of the after-hours session as index flow depends on knowing which board is right, and it decides whether Norfolk Southern's +4.41% is a real bid. It would be resolved by the consolidated tape for those seven names at 20:00 ET, or by a second vendor's print at the same minute.
2. Who is buying Biohaven in the after-hours session at +5.74% when the issuer has published nothing since 3 December? It matters because the 2027 biotech bid shows up in exactly this tape, and an unexplained print is either a catalyst this brief missed or a liquidity artefact. It would be resolved by an 8-K or 6-K filing, or by a sector-wide read of the same window.
3. Why did silver's rebound to $42.48 not carry into the gold complex, and will it persist into Wednesday? It matters because Sunshine Silver's +4.53% after-hours print is a metals position, not a company event, and the gold leg of the trade has been closed all week. It would be resolved by the COMEX silver contract's evening session against the gold contract's, after 18:00 ET.

## Source health

| source | URL / query | status |
|---|---|---|
| bridge market-recap get_quotes | 16 index/ETF symbols, 11 futures and Asia symbols, 19 sector constituents, 10 after-hours cross-checks | ok — Yahoo-sourced, all rows dated 29 December |
| bridge market-recap price_history | SPY, RSP, ^VIX, ^VXN, ^GSPC, 15-29 December | ok — 10 sessions each |
| TradingView scanner (america/scan) | after-hours screen, 1,930 names; small-cap leaderboard, 2,470 names; watchlist, earnings dates | ok — validated client, marker TV_SCAN_V2 |
| cron #20 universe file | us-eod/2026-12-29.csv, karizaco/minimax-cloud-outputs | ok — 4,864 rows, 4,860 priced |
| CBOE dated index files | cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv and VXN_History.csv | ok — 29 December rows agree to the cent with price_history |
| CBOE daily statistics page (put/call) | www.cboe.com/us/options/market_statistics/daily/ | failed: HTTP 403 from this egress — the one degraded source; the ratios below were read from a search snapshot of that live page, so the session date could not be asserted from the payload |
| web_search / web_fetch | earnings and economic calendars, issuer releases, silver and index news | ok — calendars disagree; disclosed in the earnings section |
| MCP availability probe | probe_mcp.py | catalog_ok total=178 finance_tools=0, bridge bridge_ok packs=tradier,marketdata-app,market-recap |
| source-status.json | as of 2026-12-27 | cboe-delayed-quotes recorded as down from this egress; nasdaq-api ok (not needed today); yahoo-finance-json degraded (not used — the bridge is the quote source of record) |

Two cross-source disagreements are recorded rather than blended: the WiseView after-hours board described in the previous section, and the put/call itself, where the Cboe page snapshot carries a total of 0.94 (index 1.02, ETP 1.11, equity 0.69, VIX 0.41, SPX+SPXW 1.23, all from one payload) while stocksbrew publishes a total of 0.83 for the 29 December close. This brief publishes the Cboe page's numbers as the source of record and names the 0.83 here; the session date cannot be asserted from the payload because the page is blocked from this egress, so the ratio is published as the latest published session with that gap stated.

## Method notes

- Participation population: cron #20's us-eod/2026-12-29.csv (4,864 rows, 4,860 priced). The same population gives advancers, decliners, unchanged, median_name_move_pct and the liquid set; the liquid floor is a $2B market cap and the liquid set holds 1,770 names.
- Universe coverage gap, stated because it changes what the participation counts mean: the file excludes foreign private issuers, so the session's largest gainer (Origin Agritech +161.21%) and largest loser (Nexera Technologies -54.99%) are absent, and the universe's own top gainer is Real Messenger at +95.78%. Those names are published from the press release and the movers board instead, and they are not in any count above.
- Sector columns: one row per cap_source_symbol (share classes collapsed onto the parent), carrier rows flagged CAP_CARRIED dropped in favour of the primary listing, rows flagged NO_CAP excluded from every cap-weighted column and from the denominator, rows flagged NO_SECTOR excluded as a bucket rather than ranked as a sector, and rows flagged EX_DISTRIBUTION dropped. Every published cap-weighted return was range-checked inside plus or minus 20%.
- Cap-weight penalty: (SPY daily_return_pct minus RSP daily_return_pct) times 100, from one bridge price_history call covering 15-29 December, rounded to the nearest basis point.
- Futures comparison: the overnight is published twice — against today's settlement (the bridge's previous_close) and against today's cash close using the prior session's settlement-minus-close basis, because a fresh quote measures the overnight against the settlement and only the cash-close comparison answers whether the overnight extended the session's move. The four equity-index basis figures are carried from the 28 December brief's own derivation and the cash closes are from today's bridge call.
- After-hours tape: the TradingView scanner is the source of record, and the print is a snapshot as of the fire (the scanner's own stamps run to roughly 22:35 ET). Every row's change was recomputed from its close and last print, and every prior close above a 3% move was confirmed against the bridge's primary listing.
- Volatility indices: read from the dated price_history rather than from a quote row, then cross-checked against Cboe's dated files, because a quote row can carry the prior session's volatility index while every other symbol in the same call is correct.
