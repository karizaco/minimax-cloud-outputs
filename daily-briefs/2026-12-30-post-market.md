---
date: 2026-12-30
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:48
session: 479778648588448
scheduled_at_ms: 1798687801202
status: degraded
run_status: on_time
session_close_et: "16:00"
source: bridge market-recap (Yahoo-sourced) + TradingView scanner + cron #20 us-eod/2026-12-30.csv + CBOE dated index files + web_search
primary_source: bridge market-recap get_quotes / price_history
universe: cron #20 us-eod/2026-12-30.csv - 4,863 names, 4,858 priced
degraded_sources: 1
---

# Post-market brief — Wednesday, 30 December 2026

**DEGRADED 1 · US post-market brief · CBOE put/call page blocked from this egress**

- **Since yesterday's brief:** the after-hours screen is a clean sheet again — all ten of yesterday's names are gone and all ten of tonight's are new. New on the gainer side: XXI, CAI, ASST, MSTR, BMNR. New on the loser side: PHG, ST, DYN, SVV, SYRE. Dropped off entirely: BHVN, SSMR, GRAL, HRMY, DFTX, MIAX, TH, ZBIO, UWMC, CALY.
- **The one number:** liquid_adv_dec_ratio 0.22 — 308 liquid names rose against 1,434 that fell, behind an index that lost only 0.84%.
- **The deviation:** Cboe's daily-statistics page answered HTTP 403 (a Cloudflare challenge) from this egress on both URL paths and under web_fetch, so tonight's put/call reading comes from a search snapshot of that page and its session date could not be asserted.
- **Where the detail is:** every table is in this file — the cap-weight penalty over five sessions, the after-hours level set for ten names, the sector ranking with its ETF cross-check.

## TL;DR

The S&P 500 lost 0.84% to 7,331.44 on the third straight down day of 2026, but the damage underneath was far wider than the headline: **1,080 advancers** against **3,509 decliners** and 269 unchanged, **median_name_move_pct -1.06**, **liquid_adv_dec_ratio 0.22** (308 liquid names up against 1,434 down, $2B+ floor) and **cap_weight_penalty_bp +2** (SPY -0.905% against RSP -0.920%) — a nearly flat cap-weight penalty over a deeply negative breadth tape, which is the signature of a broad, shallow de-risking rather than a mega-cap selloff. Mega-cap tech did the visible damage (NVDA -2.46%, AAPL -1.00%, GOOGL -1.23%, META -2.34%; the semiconductor index -1.49%) while MSFT closed +0.07% and TSLA +0.86%, and the sector ranking put Information Technology (-0.38% cap-weighted) and Consumer Discretionary (-0.62%) on top of a list where Materials (-1.69%), Communication Services (-1.39%) and Real Estate (-1.35%) were last. Volatility stepped up but stayed tame (VIX 16.82, +8.17% after a 17.51 high; VXN 23.05, +6.17%), the put/call page could not be read from this egress, and no S&P 500 company reported after the close — so tonight's after-hours tape is crypto flow (MSTR +6.30%, BMNR +5.43% after hours) rather than earnings flow, while the futures overnight extends the session's decline by nothing (ES 7,389.50 against its 7,391.50 session close, -0.03%).

## Tomorrow's setup — Thursday, 31 December 2026

The last trading day of the year: Friday 1 January 2027 is a full US market holiday, and on New Year's Eve the bond market closes early at 2:00 p.m. ET on the SIFMA recommendation while stocks trade to 4:00. The economic calendar is one number — initial jobless claims at 08:30 ET — and the earnings calendar is effectively empty, so tomorrow is a flow and positioning day, not a catalyst day.

### Futures and the overnight setup

The futures prints are fresh — stamped 22:04 ET, 26 minutes before the fire — so this is a live Globex overnight, not a settlement reprint. The read is that the overnight extended nothing: ES 7,389.50 is **-0.03%** against today's 7,391.50 session close and **-0.88%** against the prior settlement of 7,455.00. The Nasdaq is the only equity index with a small overnight bid.

| instrument | overnight last | vs today's session close | vs prior settlement | stamped |
|---|---|---|---|---|
| ES=F (S&P 500) | 7,389.50 | -0.03% | -0.88% | 22:04 ET |
| NQ=F (Nasdaq 100) | 27,863.50 | +0.16% | -0.56% | 22:04 ET |
| YM=F (Dow) | 50,227 | -0.18% | -1.15% | 22:04 ET |
| RTY=F (Russell 2000) | 2,659.70 | -0.14% | -1.67% | 22:04 ET |
| ZN=F (10-year) | 105.484 | -0.31% | -0.21% | 22:04 ET |

**The overnight extended the session's move by nothing.** The two denominators are published separately on purpose: against the prior settlement the futures still carry Wednesday's fall (ES -0.88%), and against the session close they are flat, and only the second number answers "did the overnight extend the move?". The small-cap future is the weakest leg of the week (-1.67% against its prior settle), which is the same small-cap weakness the breadth read shows — the Russell fell 1.53% on the day, the worst major index of the session.

The Asia cash leg is thin tonight and half the region is closed. Hong Kong is live: the Hang Seng is 22,654.54, **-0.30%**, stamped 22:21 ET in the 31 December session. Tokyo and Seoul carry no live print at the fire — the bridge's last quotes are their 30 December closes (Nikkei 61,060.46, +0.50%, stamped 06:45Z; Kospi 5,177.80, -1.16%, stamped 11:05Z), and both exchanges are shut for the year-end holiday before reopening on 4 January. So the live Asian leg is Hong Kong alone, and it is mildly negative rather than a bid.

### Economic calendar

| when (ET) | Thursday 31 December | note |
|---|---|---|
| 08:30 | Initial jobless claims | consensus 190K, prior 181K; continuing claims prior 1.65M |
| 08:30 | USDA export sales | ag only, no equity-market link |
| 10:30 | EIA natural gas storage | prior -101 Bcf |
| 11:30 | Treasury bill auctions: 4-week and 8-week | no coupon auctions on New Year's Eve |
| 14:00 | Bond market closes early | SIFMA recommendation; stocks still trade to 16:00 |

Times are from the EarningsWhispers, tradmap and waypointquant calendars; the claims consensus (190K) is the vendor number, published as a calendar entry and not as a forecast this brief endorses. Friday 1 January 2027 is a full US market holiday.

### Earnings calendar

**The roster is empty, and the vendors disagree about how empty.** stockanalysis's daily calendar shows 0 earnings for 31 December; Yahoo's one-day view shows 4 (UXIN and ENGN before the open, SIDU and AXG after the close); EarningsWhispers shows no confirmed release for the day; and waypointquant read the pages of the companies it tracks on 27 December — Apple, Microsoft, Nvidia, Amazon, Meta, Alphabet, Visa, JPMorgan Chase, Micron, Walmart, Berkshire Hathaway — and found none of them scheduled for Thursday. There is no S&P 500 name reporting tomorrow and no mega-cap print on the calendar; Apple's own next-results date is listed elsewhere as 4 February 2027. Nothing is carried into tomorrow's three things to watch from this section.

### News to watch for the top movers

- **Cyber-security bid (the day's one thematic bid).** Google said a hacker stole code from two of its Gemini models over Christmas, the company urged "collective defense", and the Financial Times reported the FBI is investigating. BlackBerry +11.66%, AvePoint +13.49% and Rubrik +10.17% all ran on it, and the FYI on the investigation was reported after Tuesday's close.
- **Etsy -7.97% to 68.84** — Rosenblatt cut its price target to $95 from $105 and kept the Buy; the move is a target cut, not a numbers event, and it dragged the online-marketplace group (eBay -3.2%, DoorDash -1.2%).
- **Crypto did the round trip.** Bitcoin was 48,508.78, +1.06%, in a 12:30 ET snapshot, after a quarter in which it fell 41.41% (its worst fourth quarter since 2018) and a year in which it fell 44.05% (its worst since 2022). The miners were sold during the session (WULF -7.73%, IREN -7.65%, HUT -7.19%) and bought after hours (MSTR +6.30%, BMNR +5.43%, COIN +3.53%).
- **Regencell Bioscience +16.34% to 5.34** — no company news, no filing, no press release; it is a thin-float swing. It is the day's largest percentage gainer and the least informative one.

### Tomorrow's three things to watch

- AVPT — 22.04 prior close — the Gemini-code cyber bid is the day's one thematic bid; whether the group holds into the year's last session is the tell.
- ETSY — 68.84 prior close — Rosenblatt cut its target to $95 from $105 and kept the Buy; a second leg down on no new news is the tell.
- MSTR — 62.42 gap-fill — bitcoin-linked names led the after-hours bid with bitcoin +1.06% near $48,509; the crypto open is the tell.

## Day's tape

### Market read

The participation read is the story of the session: the index lost 0.84% but two thirds of the universe fell, and the median name fell further than the index.

| metric | value | basis |
|---|---|---|
| advancers | 1,080 | cron #20 universe, 4,858 priced names |
| decliners | 3,509 | same |
| unchanged | 269 | same |
| median_name_move_pct | -1.06 | same (change_pct) |
| cap_weight_penalty_bp | +2 | SPY -0.905% minus RSP -0.920%, bridge price_history |
| liquid_adv_dec_ratio | 0.22 | 308 up / 1,434 down, market_cap above $2B |

**cap_weight_penalty_bp +2 is the number to hold.** It says the cap-weighted index gave up nothing measurable to the equal-weight one — RSP -0.920% against SPY -0.905% — on a session when the median name fell 1.06% and the liquid universe was 0.22 to 1 against. So this was not a narrow mega-cap-led selloff (where the penalty would be sharply negative); it was a broad, shallow de-risking in which the mega-caps did the visible damage and everything else drifted lower. The consequence for tomorrow: there is no capitulation print to fade, and no leadership to rotate into.

### Cap-weight penalty — 5-day history

One metric with no history is a wobble. The penalty has been near zero all week.

| session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-23 | +0.788 | +0.718 | +7 |
| 2026-12-24 | +0.788 | +0.828 | -4 |
| 2026-12-28 | -0.223 | -0.060 | -16 |
| 2026-12-29 | -0.313 | -0.156 | -16 |
| 2026-12-30 | -0.905 | -0.920 | +2 |

Both returns come from one bridge price_history call, so the column is self-verifying: it is the difference of two published daily returns, not a separate estimate.

### Index, ETF and volatility levels

| instrument | close | day % | prior close | high | low |
|---|---|---|---|---|---|
| S&P 500 | 7,331.44 | -0.84 | 7,393.40 | 7,401.70 | 7,300.64 |
| Nasdaq Composite | 24,729.82 | -0.83 | 24,936.33 | 24,999.65 | 24,565.92 |
| Dow Jones | 49,962.51 | -0.98 | 50,455.94 | 50,495.69 | 49,858.83 |
| Russell 2000 | 2,645.17 | -1.53 | 2,686.33 | 2,685.65 | 2,634.96 |
| Nasdaq 100 | 27,555.18 | -0.72 | 27,755.77 | 27,887.64 | 27,374.35 |
| PHLX Semiconductor | 9,491.35 | -1.49 | 9,634.80 | 9,714.92 | 9,418.35 |
| VIX | 16.82 | +8.17 | 15.55 | 17.51 | 15.34 |
| VXN | 23.05 | +6.17 | 21.71 | 23.81 | 21.15 |

Every index row carries an as_of of 30 December and a closed market state; the two volatility rows were re-read from the dated history rather than the quote row and agree to the cent with Cboe's own dated close files (VIX 12/30/2026 close 16.82, high 17.51, low 15.34; VXN close 23.05, high 23.81, low 21.15).

ETF proxies: SPY 729.61 (-0.91%), QQQ 669.63 (-0.75%), IWM 262.45 (-1.55%), DIA 498.80 (-0.99%), RSP 215.38 (-0.92%), SMH 437.14 (-1.55%), GLD 322.23 (-0.62%), TLT 79.17 (-0.35%).

### Cross-asset

- **10-year yield 5.056%**, down from 5.064% (about 0.8bp); TLT -0.35%. Rates eased on the day, so the equity weakness was not a yield shock.
- **WTI 78.88** in the overnight against a 78.93 settle (-0.06%); oil fell on the session.
- **Gold: two different instruments, two different prints.** GLD closed 322.23 (-0.62%) and its after-hours print was 322.10, only -0.04%, while the December gold future was 3,580.30 in the overnight, **+0.45%** against its 3,564.20 settle. The futures are the overnight signal; the ETF's after-hours book reprices lazily, and neither number is wrong.
- **Bitcoin 48,508.78, +1.06%** (12:30 ET snapshot), after a -41.41% quarter and a -44.05% year.

### Day's movers

| side | ticker | close | day % | the read |
|---|---|---|---|---|
| up | RGC | 5.34 | +16.34 | low-float swing, no company news |
| up | AVPT | 22.04 | +13.49 | Gemini-code cyber rally |
| up | BB | 14.46 | +11.66 | Gemini-code cyber rally |
| up | RBRK | 164.62 | +10.17 | Gemini-code cyber rally |
| up | NTSK | 44.88 | +8.17 | security software |
| up | S | 39.41 | +7.74 | security software |
| down | PLBL | 5.99 | -10.00 | small cap, no news located |
| down | MAAS | 10.91 | -9.61 | crypto-linked |
| down | AGLT | 13.30 | -9.59 | small cap, no news located |
| down | USAR | 6.63 | -8.38 | small cap, no news located |
| down | ETSY | 68.84 | -7.97 | Rosenblatt target cut to $95 from $105 |
| down | WULF | 9.79 | -7.73 | crypto-linked miner |
| down | IREN | 13.04 | -7.65 | crypto-linked miner |

### Watchlist EOD review

| ticker | close | day % | day range | volume vs 5-session avg | after-hours print |
|---|---|---|---|---|---|
| AAPL | 339.98 | -1.00 | 343.18 - 338.12 | 1.22x (27.8M) | 339.84, -0.04% |
| MSFT | 462.17 | +0.07 | 467.22 - 457.77 | 1.25x (15.2M) | 461.75, -0.09% |
| NVDA | 136.67 | -2.46 | 140.48 - 135.24 | 0.98x (157.1M) | 135.90, -0.56% |
| GOOGL | 282.05 | -1.23 | 285.19 - 279.84 | 1.11x (21.2M) | 281.73, -0.11% |
| AMZN | 271.84 | -0.78 | 275.43 - 269.94 | 1.08x (25.2M) | 271.78, -0.02% |
| IWM | 262.45 | -1.55 | 266.84 - 261.50 | 1.42x (19.0M) | 262.38, -0.03% |
| GLD | 322.23 | -0.62 | 325.73 - 321.58 | 1.12x (6.3M) | 322.10, -0.04% |
| TLT | 79.17 | -0.35 | 79.44 - 79.14 | 1.18x (25.1M) | 78.98, -0.24% |

The after-hours column is the TradingView scanner's post-market print at 22:31 ET; the volume column is today's volume against the five prior sessions' average, both from the bridge's dated history, so every row is one source. No watchlist name reported after the close, and every after-hours print is within a quarter of a percent — the flatness is the point, not a gap.

## Sector rotation

| sector | cap-weighted % | median % | sector ETF | ETF % | gap (pp) | names |
|---|---|---|---|---|---|---|
| Information Technology | -0.38 | -0.72 | XLK | -0.63 | 0.25 | 503 |
| Consumer Discretionary | -0.62 | -1.74 | XLY | -0.62 | 0.00 | 382 |
| Health Care | -0.66 | -1.35 | XLV | -0.56 | 0.10 | 839 |
| Real Estate | -1.35 | -1.51 | XLRE | -1.29 | 0.06 | 157 |
| Communication Services | -1.39 | -1.14 | XLC | -1.31 | 0.08 | 150 |
| Materials | -1.69 | -2.35 | XLB | -1.70 | 0.01 | 161 |

The five sectors not shown ran between Energy (-0.77% cap-weighted) and Industrials (-1.11%), so the ranking is a gradient, not a split: eleven sectors, all down, best -0.38%, worst -1.69%. Every cap-weighted figure is inside +/-20% (a doubled parent cap would show up as +28%), and every cap-weighted column is matched to its sector ETF with the gap published — the largest gap is Industrials at 0.38pp (cap-weighted -1.11% against XLI -0.73%), which is within tolerance, so no sector's move is a single constituent's doing.

Representative constituents, cross-checked against the bridge's quote feed: Information Technology AAPL -0.99%, MSFT +0.09%, NVDA -2.46%; Consumer Discretionary AMZN -0.80%, TSLA +0.86%, HD -1.78%; Health Care LLY -0.81%, JNJ -0.72%, ABBV -1.03%; Materials SCCO -0.92%, NEM -1.50%, ECL -0.82%; Communication Services GOOG -1.19%, META -2.34%, NFLX -1.19%; Real Estate WELL -0.52%, PLD -1.56%, EQIX -0.67%.

The dispersion inside Information Technology is the session's real story: MSFT +0.09% and TSLA +0.86% against NVDA -2.46% and META -2.34%. The cap-weighted tech column (-0.38%) is less bad than XLK (-0.63%) precisely because a few very large names held up.

## After-hours movers

Every row carries the level set, not just the percentage. The screen is the contract's screen: TradingView scanner, US equities above $1B of market cap with more than 50,000 after-hours shares traded, five gainers and five losers, ranked by absolute after-hours change. The scanner's print is the source of record and is a snapshot as of the 22:31 ET pull.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| XXI | 4.10 | 4.48 | 4.48 | 4.10 | 103,915 | +9.15 | 9.27 | 4.10 |
| CAI | 16.57 | 17.67 | 17.72 | 16.57 | 1,000,513 | +6.64 | 6.94 | 16.57 |
| ASST | 11.86 | 12.62 | 12.80 | 11.64 | 1,771,594 | +6.38 | 9.78 | 11.86 |
| MSTR | 62.42 | 66.35 | 66.75 | 62.30 | 3,372,535 | +6.30 | 7.13 | 62.42 |
| BMNR | 12.55 | 13.23 | 13.28 | 12.48 | 3,163,500 | +5.43 | 6.37 | 12.55 |
| PHG | 28.61 | 26.77 | 28.61 | 26.77 | 135,933 | -6.42 | 6.42 | 28.61 |
| ST | 36.95 | 35.50 | 36.95 | 35.50 | 207,023 | -3.92 | 3.92 | 36.95 |
| DYN | 17.19 | 16.61 | 17.20 | 16.61 | 436,526 | -3.36 | 3.42 | 17.19 |
| SVV | 9.97 | 9.64 | 9.97 | 9.64 | 435,393 | -3.31 | 3.31 | 9.97 |
| SYRE | 99.23 | 96.08 | 99.23 | 96.08 | 194,224 | -3.17 | 3.17 | 99.23 |

The gap-fill rule is deterministic: where the 16:00 close traded through in the after-hours session the gap fills at the prior close, otherwise at the after-hours midpoint. Every row here filled through its close, so every gap_fill_level equals prior_close.

Verification: every row satisfies the scanner's own identity (postmarket_close - close) / close = postmarket_change to within 0.05pp, and every prior close was confirmed against the bridge's quote feed (XXI 4.10, CAI 16.57, ASST 11.86, MSTR 62.42, BMNR 12.55, PHG 28.61, ST 36.95, DYN 17.19, SVV 9.97, SYRE 99.23) — so the percentages are measured off real closes, not off a stale base. All ten rows are on NYSE, Nasdaq or AMEX; no over-the-counter row is published.

The screen has a floor, and the floor hides the session. Without the $1B market-cap floor the leaders are far bigger: VEEA +48.02% (Nasdaq, ~$8.6M cap), POAS +35.92%, OXBR +31.38% and VIVK +29.00% on the way up, and UZX -31.37%, ABTS -26.22%, WXM -15.85% on the way down. The table above is therefore not the session's after-hours leaderboard — it is the contract's screen.

## After-hours earnings reactions

**No S&P 500 company reported after the close on 30 December.** WiseView's 18:31 ET snapshot of the after-hours tape puts the largest move in Gartner (IT), down 9.98% from a 177.74 close to 160.01, with no reason attributed to it, followed by DaVita (DVA) +3.97% (162.35 to 168.79), KKR +3.68% (91.36 to 94.72), Dover (DOV) +3.16%, Norfolk Southern (NSC) +2.72%, Deere (DE) +2.06%, Allegion (ALLE) -2.00%, CBRE -2.03% and Corpay (CPAY) -2.51%. The regular-session closes in that list were checked against the bridge's quote feed and all matched to the cent.

**That snapshot does not agree with the scanner's own post-market feed, and the disagreement is disclosed rather than blended.** At 22:31 ET the scanner carries Gartner flat — post-market close 177.74, change 0.00%, a single print at its regular close — and the same for DaVita, KKR and the rest of that list, even though each traded more than 50,000 after-hours shares. The scanner's extended-hours feed therefore did not carry tonight's prints for the names that moved most, and its 22:31 ET screen misses the session's largest after-hours move entirely. The table in the previous section is the scanner's screen because that is the contract's screen; the numbers here are WiseView's 18:31 ET snapshot; they are not combined into a single figure anywhere in this brief.

What the scanner does carry is crypto flow: MSTR +6.30%, BMNR +5.43% and COIN +3.53% in the after-hours, against a session in which the miners were sold (WULF -7.73%, IREN -7.65%, HUT -7.19%) and bitcoin was +1.06% near $48,509. The watchlist's eight names are all flat after hours, which is the other half of the no-earnings picture.

## Open research queue

1. **Is the scanner's post-market feed stale, or is WiseView's snapshot wrong?** The two sources disagree on every large after-hours move tonight, and the disagreement is not a rounding difference — one source shows Gartner at -9.98% and the other shows it flat with a single print at its regular close. It matters because tomorrow's open is set by those prints. **What would resolve it:** a third vendor's timestamped print for one of the names, or the scanner's feed refreshed at the same minute as the snapshot, which would show whether the flat prints are a stale cache or a genuinely quiet book.
2. **Why did the median name fall 1.06% while the cap-weighted penalty stayed at +2bp?** The breadth collapse (1,080 up against 3,509 down, liquid ratio 0.22) and the flat penalty point in two different directions: a broad de-risking would push the equal-weight index down as much as the cap-weighted one, while a mega-cap selloff would widen the penalty sharply. Neither happened, so something absorbed the difference. **What would resolve it:** the cap-weighted return of the mid-cap cohort (roughly $2B-$10B) and of the smallest names in the universe, which the published sectors do not separate.
3. **Does the flat overnight survive a New Year's Eve tape?** The futures are flat against Wednesday's close, but tomorrow is the year's last session, the bond market closes at 14:00 ET, and the only scheduled release is jobless claims at 08:30 ET — so the overnight's calm may be a liquidity artefact rather than a view. **What would resolve it:** whether the Globex volume and the cash open hold the flat overnight, or whether Thursday's thin close re-prices the year in one direction.

## Source health

| source | used for | status |
|---|---|---|
| bridge market-recap get_quotes (16 index/ETF symbols, 6 sector ETFs, 10 after-hours names, 16 earnings-calendar names, 6 cross-asset symbols) | index, ETF, futures, sector-ETF, cross-asset and level prints | ok - every row carried a 30 December as_of and a closed/open market state |
| bridge market-recap price_history (SPY, RSP, ^VIX, ^VXN, 5 futures, 8 watchlist names) | cap-weight penalty, volatility closes, futures session closes, volume vs average | ok - dated rows returned for 30 December |
| bridge market-recap top_movers (gainers, losers) | the day's movers | ok |
| TradingView scanner via tv_scan.py (TV_SCAN_V2) | after-hours screen (4 pulls), watchlist post-market prints | ok - HTTP 200, 200-row pages of 2,000 (with the $1B floor) and 2,618 (without); identity, venue and single-print checks applied |
| cron #20 us-eod/2026-12-30.csv (karizaco/minimax-cloud-outputs, main) | universe, participation read, cap-weighted sectors, taxonomy | ok - 4,863 rows fetched; not missing this fire |
| CBOE dated index files (VIX_History.csv, VXN_History.csv) | volatility close cross-check | ok - both agree with the bridge to the cent |
| CBOE daily statistics page (put/call ratios) | total and component put/call | failed: HTTP 403 (Cloudflare challenge) from this egress on both URL paths, with a plain Mozilla/5.0 UA and under web_fetch - the ratios below come from a search snapshot of that page and its session date could not be asserted |
| web_search (AP, Yahoo Finance, WiseView, GuruFocus, koalagains, asymmetry.news, EarningsWhispers, tradmap, waypointquant, stockanalysis, the Market Reporter) | session narrative, calendars, catalysts, Asia close, after-hours snapshot | ok |
| Yahoo earnings calendar vs stockanalysis vs EarningsWhispers vs waypointquant | tomorrow's earnings roster | ok, with a disclosed disagreement: 4 names, 0 names, none and none respectively |
| MCP catalog probe | whether a finance MCP has landed | ok - catalog_ok total=178 finance_tools=0, so the bridge is the primary source |

**The one degraded source.** Cboe's daily-statistics page is HTTP 403 from this egress, so tonight's put/call reading comes from a search-engine snapshot of that page: **total put/call 0.83**, index 0.94, ETP 0.85, equity 0.60, SPX+SPXW+SPXO 1.05, XSP 0.99 — all from that one payload, which is why the components are published together. The payload's session date could not be read, so the session these ratios belong to is unverified; they are directionally consistent with a 0.22 liquid breadth, but they are not asserted as Wednesday's.

**Two vendor disagreements, both disclosed.** (1) The after-hours tape: the scanner shows Gartner flat at 177.74 at 22:31 ET while WiseView shows it at 160.01 (-9.98%) at 18:31 ET, and the same pattern holds for the rest of the large movers. (2) Tomorrow's earnings roster: stockanalysis shows 0 names for 31 December, Yahoo's one-day view shows 4, EarningsWhispers shows none, and waypointquant found none among the mega-caps it tracks. The roster published above is the empty intersection, with the disagreement stated rather than one vendor silently preferred.

**Two small exclusions.** One over-the-counter row was dropped from the after-hours screen (a stale, round prior close on a non-US venue, the failure mode the venue rule exists for), and one penny-float name was excluded from the small-cap leaderboard for the same reason. No gap in the published table, and no gap is written as a zero.

## Method notes

- **Universe.** cron #20's `us-eod/2026-12-30.csv` — 4,863 names, 4,858 priced — is the single population behind advancers, decliners, unchanged and median_name_move_pct. The liquid set for liquid_adv_dec_ratio is the names with market_cap above $2B (308 up, 1,434 down).
- **Universe caveats.** 144 rows carry `settle_status=UNCONFIRMED` and 185 carry `RANGE_ADJUSTED`, which puts a high-low range in place of a close-to-close change. Those rows are in the counts above as published by cron #20; the median is therefore a touch sensitive to them, and no separate clean subset was re-weighted.
- **Sector weights.** One row per `cap_source_symbol`, keeping the row that does NOT carry `CAP_CARRIED` (4,575 rows kept of 4,863), excluding `EX_DISTRIBUTION`, `NO_CAP` and `NO_SECTOR` rows from the cap-weighted columns and the denominator. `NO_SECTOR` rows are excluded from the ranking, not ranked as a bucket. The median column is unweighted within each sector.
- **Cap-weight penalty.** `cap_weight_penalty_bp = (SPY daily_return_pct - RSP daily_return_pct) x 100`, rounded to the nearest basis point, from one bridge price_history call covering both ETFs.
- **Futures denominators.** Both are published: the change against the prior settlement and the change against the futures' own session close. The overnight judgement uses the session-close comparison. The futures' session close came from the dated history (ES 7,391.50), not from a quote row.
- **Volatility indices.** Read from price_history and cross-checked against Cboe's dated close files, never from a quote row. Both agree to the cent on 30 December.
- **After-hours rows.** Identity check `(ah_last - prior_close) / prior_close x 100 = gap_pct` to within 0.05pp; venue check (NYSE/Nasdaq/AMEX only); single-print rows (ah_high = ah_low) dropped; gap-fill by the deterministic rule. Every published prior close was confirmed against the bridge's quote feed.
- **Scans.** All four scanner pulls went through the validated client `tv_scan.py` (TV_SCAN_V2), which validates the body shape before sending and checks the pull for truncation; each was a deliberate 200-row page of a larger sorted set, which the client reported as a partial page rather than a truncation.
- **Price discipline.** One source per field: the bridge for closes, changes, volumes and futures; the scanner for extended hours and sector ETFs' cross-check is the bridge; web sources for catalysts, calendars and the Asia close. Where two sources disagree, both are published with their timestamps and neither is averaged.
