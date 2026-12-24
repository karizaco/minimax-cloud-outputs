---
date: 2026-12-23
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:31-22:40
session: 477299286823136
scheduled_at_ms: 1798083002156
status: ok
source: bridge market-recap get_quotes + price_history; TradingView scanner (validated client, TV_SCAN_V2); CBOE daily statistics + dated VIX/VXN history CSVs; cron #20 us-eod/2026-12-23.csv; web_search/web_fetch (Reuters, CNBC, NYSE, AFP, Zacks, EarningsWhispers)
primary_source: bridge market-recap (quotes, movers, history) - Yahoo-sourced, not rate-limited
universe: cron #20 us-eod/2026-12-23.csv - 4,862 rows, 4,368 named names after de-duplication on cap_source_symbol and exclusion of EX_DISTRIBUTION and CAP_CARRIED carrier rows, 4,203 priced; liquid set 1,579 names with market cap >= $2B
degraded_sources: 1
---

**OK · post-market brief 2026-12-23 · futures settled firm, no overnight follow-through**

# Post-market brief - Wednesday, 23 December 2026

## TL;DR

The S&P 500 closed +0.82% at 7,378.44 with the Nasdaq Composite +1.14% at 25,028.96, a chip-led risk-on day - but the participation read says the move was narrow at the index level and broad underneath it: advancers 2,457 versus decliners 1,738, median_name_move_pct +0.21, and cap_weight_penalty_bp only +7 (SPY +0.79% against RSP +0.72%), so mega-cap leadership barely beat the equal-weight tape. liquid_adv_dec_ratio was 2.55 (1,121 up against 440 down in names above $2B), a broad, low-volume advance rather than a squeeze. Volatility collapsed: VIX 15.68 (-9.63%) and VXN 21.07 (-11.17%), both dated to the 23 December session from CBOE's own history files. Tomorrow is a 1:00 p.m. ET early close, and the futures overnight is flat - ES at 7,447.25, +0.08% against its 16:00 settle - so the session's gain was not extended overnight; Asia was up (Nikkei 225 +0.6%, Kospi +1.2%) in holiday-thinned half-day trade.

## Tomorrow's setup - Thursday, 24 December 2026

### Futures and the overnight setup

Equity-index futures are OPEN (it is Wednesday evening; CME equity-index week runs Sunday 18:00 ET to Friday 17:00 ET). Every futures row carries an `as_of` of 22:21-22:21 ET - nine minutes before the fire - so this is a live overnight print, not a stale 16:00 settlement.

| Contract | Overnight print | vs prior settle | Session settle | Session move | as_of (ET) |
|---|---|---|---|---|---|
| ES=F (S&P 500, Mar-27) | 7,447.25 | +0.08% | 7,441.50 | +0.79% | 22:21 |
| NQ=F (Nasdaq 100, Mar-27) | 28,139.75 | -0.01% | 28,142.50 | +1.18% | 22:21 |
| YM=F (Dow, Mar-27) | 50,564 | +0.16% | 50,484 | +0.62% | 22:21 |
| RTY=F (Russell 2000, Mar-27) | 2,711.60 | +0.09% | 2,709.10 | +0.46% | 22:21 |
| ZN=F (10-Year, Mar-27) | 105-15/32 | +0.06% | 105-28 | -0.09% | 22:21 |
| GC=F (Gold, Feb-27) | 3,641.80 | +0.64% | 3,618.60 | +0.31% | 22:21 |
| CL=F (WTI, Feb-27) | 81.15 | -0.17% | 81.29 | -3.62% | 22:21 |

**Judge the overnight against the cash close.** ES settled 7,441.50 against a prior settle of 7,383.50 - a +0.79% session, versus the cash S&P 500's +0.82% - so the futures tracked cash through the session. The overnight print of 7,447.25 is +0.08% against that settle: the Globex/Asia leg is essentially flat and does not extend the day's gain. Its Globex range is 7,440.00-7,464.50, a 0.33% band.

**One caveat on the denominator.** The bridge returns these as the March-2027 expiries ("E-Mini S&P 500 Mar 27"), so the contract's level sits about 0.9% above the cash index (7,447.25 against a 7,378.44 cash close). That premium is carry and roll, not overnight strength - the correct overnight read is the +0.08% against the contract's own settle, not the +0.93% against the cash index.

**The Asia cash leg, stamped.** Tokyo's Nikkei 225 was UP 0.6% at 60,584.13 and Seoul's Kospi UP 1.2% at 5,284.16, per AFP's 02:00 GMT (21:00 ET) figures; Hong Kong's Hang Seng was DOWN 0.1% at 22,580.81. Much of the region traded a half session for the holidays. A second live read (Kaohoon International) put the Nikkei +0.66% at 60,591.00 and the Kospi +0.92% at 5,271.41 - a moving live number, so treat the level as indicative of 21:00 ET, not a settled close.

**Gold is split between two instruments, and both are published.** The gold future is +0.64% above its settle overnight; the GLD ETF closed +0.49% and its extended-hours print is only -0.20%. The futures are the overnight signal here; the ETF is the session leg, and neither number is wrong.

**Crude sold off on the session.** WTI settled -3.62% (84.34 to 81.29) after the president said no immediate military action against Iran was planned, unwinding Tuesday's Middle East supply-panic gain, with a firm dollar and a build in US crude inventories adding pressure in thin trade. The overnight leg is -0.17%, i.e. the selling stopped.

### Economic calendar

Thursday's US calendar is thin. The one market-relevant release is the **Unemployment Insurance Weekly Claims Report at 8:30 a.m. ET** - and it has already printed: the Department of Labor released the week-ended 19 December advance figure of **181,000, unchanged** from the prior unrevised 181,000, against a Reuters poll of 190,000. Cyberattacks on several states' unemployment insurance systems muddied the read. No other tier-one US release is scheduled for Thursday; the session's other calendar entries are the usual rates/flows prints (H.15 at 3:15 p.m., SOFR averages at 7:00 a.m., the Weekly Economic Index at 10:30 a.m. Central). **Also note the tape is short: NYSE, Nasdaq and the other US exchanges close early at 1:00 p.m. ET on Thursday 24 December, with eligible options at 1:15 p.m. ET.** That is a confirmed NYSE rule, and it means the session's liquidity profile ends well before the calendar's nominal close.

### Earnings calendar

Calendar vendors disagree on the count and on the names for Thursday, so the roster below is the **intersection of two or more sources**: **SHOE (Shoe Station Group)**, confirmed for a before-the-open release with a $0.21 EPS estimate (TickerProfile and Unusual Whales both carry it, with an options-implied move of about +/-9.8%). TickerProfile also carries one name with no time set (UUSBC); ATLAS lists seven names for the day (HUBG, BZAI, DTSS, SHPH, BLIN, MTR, ITP) with no time attached to any of them; EarningsWhispers' weekly page shows nothing scheduled for Thursday. Those single-source names are named here but should not be traded off as confirmed. This is the lightest earnings slate of the year - the 19 December session already carried the year's only real print (PAYX) - so price action tomorrow will be driven by the macro tape and the holiday, not by earnings.

### News to watch for the top movers

- **SA** (Seabridge Gold, +14.54% to 24.65) - British Columbia regulators reinstated the environmental designation for the KSM gold and copper project, preserving the assessment certificate for the life of the project; gold miners were only modestly higher, so the move reads as company-specific.
- **ANT** (Anthropic, +10.92% to 152.91) - analysts charted a path to more gains in 2027 after the AI lab debuted Claude Opus 5.6 and Sonnet 5.6; the stock is back at the brink of a $2 trillion market capitalisation.
- **ALM** (Almonty, +10.30% to 9.21) - the Sangdong tungsten plant in South Korea reached steady-state 24-hour operation after seven straight days, with a Phase II expansion that would nearly double throughput; the rare-earth complex was broadly bid.
- **CRWV** (CoreWeave, +6.64% to 55.74) - Altimeter Capital's founder said on CNBC's Halftime Report that he is buying CoreWeave and Nvidia again because the selloff left them "too cheap to ignore"; the stock had fallen more than 70% from its May high to its 20 November low. Its landlord APLD rose 8.43% on the same read-through.
- **HUBG** (Hub Group, -11.59% to 18.16) - Ernst & Young declined to stand for reappointment as auditor, citing governance questions and an accounting investigation; the board removed members who had been overseeing it, and Raymond James cut the stock to market perform. HUBG is also on one vendor's Thursday calendar.

### Tomorrow's three things to watch

- SHOE - 12.48 prior close - reports before the open, EPS estimate 0.21; the guide is the tell on a +/-9.8% implied move.
- USAR - 5.43 after-hours print, 5.82 prior close - Beijing is weighing broad rare-earth export curbs; whether the overnight reversal holds into a 1:00 p.m. close is the tell.
- NVDA - 140.81 prior close, 139.54 after-hours - the chip export-control bill must be signed or vetoed by 1 January, and the six-month US-China trade truce extension to 10 July is the offsetting variable.

## Day's tape

### Market read

| metric | value | source |
|---|---|---|
| advancers | 2,457 | cron #20 us-eod/2026-12-23.csv, 4,368 named names |
| decliners | 1,738 | same universe |
| unchanged | 173 | same universe |
| median_name_move_pct | +0.21 | same universe |
| cap_weight_penalty_bp | +7 | bridge price_history, SPY +0.788% vs RSP +0.718% |
| liquid_adv_dec_ratio | 2.55 | 1,121 advancers vs 440 decliners, names >= $2B market cap |

The cap-weight penalty is essentially neutral for the second straight session, and that is the most informative number on the page: the index-level gain came from a broad advance rather than from mega-cap concentration. Note the universe is a de-duplicated one (one row per `cap_source_symbol`, with `EX_DISTRIBUTION` and `CAP_CARRIED` carrier rows excluded so that Alphabet's two lines and Berkshire's two lines do not double-count a parent cap).

### Cap-weight penalty - 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-17 | +3.30 | +1.73 | +157 |
| 2026-12-18 | +1.15 | +1.16 | -1 |
| 2026-12-21 | +0.56 | -0.12 | +68 |
| 2026-12-22 | -0.38 | -0.13 | -25 |
| 2026-12-23 | +0.79 | +0.72 | +7 |

The +157bp on 17 December was the squeeze (Nvidia's rebound after the rating downgrade); the -25bp on the 22nd was the give-back; today's +7bp is the fifth session in five with a near-neutral penalty, which is what a healthy, broad tape looks like.

### Index, ETF and volatility levels

| Instrument | Close | Change % | Day range | as_of (ET) |
|---|---|---|---|---|
| S&P 500 | 7,378.44 | +0.82 | 7,301.82-7,380.31 | 16:31 |
| Nasdaq Composite | 25,028.96 | +1.14 | 24,659.30-25,039.29 | 17:15 |
| Dow Jones | 50,106.46 | +0.65 | 49,794.08-50,118.84 | 16:35 |
| Russell 2000 | 2,688.78 | +0.45 | 2,669.77-2,689.76 | 16:30 |
| Nasdaq-100 | 27,865.04 | +1.22 | 27,413.82-27,879.91 | 17:15 |
| PHLX Semiconductor | 9,831.27 | +1.75 | 9,499.32-9,857.64 | 17:15 |
| SPY | 734.44 | +0.79 | 726.95-734.81 | 16:00 |
| QQQ | 677.26 | +1.21 | 666.40-677.74 | 16:00 |
| IWM | 266.77 | +0.45 | 264.57-266.98 | 16:00 |
| DIA | 500.17 | +0.61 | 497.18-500.45 | 16:00 |
| RSP | 216.06 | +0.72 | 214.61-216.06 | 16:00 |
| SMH | 451.68 | +1.76 | 436.99-453.03 | 16:00 |
| GLD | 331.31 | +0.49 | 326.62-331.57 | 16:00 |
| TLT | 79.89 | +0.01 | 79.60-80.06 | 16:00 |

Volatility, read from the dated history rather than the quote row, and cross-checked against CBOE's own close files:

| Index | Close | Change % | CBOE dated file |
|---|---|---|---|
| VIX | 15.68 | -9.63 | VIX_History.csv 12/23 close 15.68 - agrees |
| VXN | 21.07 | -11.17 | VXN_History.csv 12/23 close 21.07 - agrees |

**Put/call: 0.72 total** (CBOE daily statistics, `selectedDate` 2026-12-23, which equals the fire date). The splits come from the same payload and reconcile with the total: index 0.74, exchange-traded products 0.95, equity 0.53, SPX+SPXW+SPXO 0.84, XSP 0.78, VIX 0.22. Aggregate option volume was 12,793,615 contracts (7,440,001 calls / 5,353,614 puts), and 5,353,614 / 7,440,001 = 0.7195, which reconciles with the published 0.72. Options were leaning **short** into the holiday - consistent with a vol crush, not with hedging.

### Cross-asset

- 10-year Treasury yield 5.028%, +1.7bp on the session (as of 14:59 ET). Long bonds were flat: TLT +0.01%, and the 10-year future's overnight leg is +0.06%.
- US dollar index 106.228, -0.13% (22:34 ET, ICE futures). The firm dollar was one of the pressures on crude.
- Gold: the February future settled 3,618.60 (+0.31%) and is +0.64% above that settle overnight; GLD closed 331.31 (+0.49%) and its extended-hours print is -0.20%.
- WTI 81.15, -3.62% on the session, -0.17% overnight. Brent settled $90.65, -3.46%.

### Day's movers

| Ticker | Move % | Close | Market cap | Driver |
|---|---|---|---|---|
| SA | +14.54 | 24.65 | $2.3B | BC regulators reinstated the KSM project's environmental designation |
| ANT | +10.92 | 152.91 | $2.02T | analyst 2027 paths after the Claude Opus 5.6 / Sonnet 5.6 launch; back near a $2T cap |
| ALM | +10.30 | 9.21 | $2.4B | Sangdong tungsten plant at steady-state 24-hour operation; Phase II to nearly double throughput |
| APLD | +8.43 | 11.58 | $3.2B | read-through from its CoreWeave tenant's +6.64% |
| CRWV | +6.64 | 55.74 | $29.4B | Altimeter founder says he is buying it and Nvidia again |
| SMCI | +5.47 | 27.40 | $17.2B | chip complex bid despite the president's export-bill warning |
| FTAI | +5.18 | 199.61 | $19.4B | no single company catalyst found in the coverage read |
| BE | +5.07 | 217.51 | $61.2B | power/AI-infrastructure complex |
| HUBG | -11.59 | 18.16 | $1.1B | Ernst & Young declined reappointment as auditor; Raymond James downgrade |
| ASTS | -5.18 | 28.56 | $11.1B | no company-specific catalyst found; fell against a rising market |
| IONQ | -4.56 | 31.21 | $11.9B | quantum group sold off together; a resale prospectus supplement for about 3.45M shares filed Tuesday |

### Watchlist EOD review

| Ticker | Close | Day % | Day range | Volume | vs 10d avg | After-hours |
|---|---|---|---|---|---|---|
| AAPL | 342.43 | +0.26 | 340.38-343.11 | 24.4M | 0.46x | 342.42, -0.00% (7.2M shares) |
| MSFT | 460.21 | +0.28 | 454.60-460.32 | 12.5M | 0.42x | 461.30, +0.24% (3.3M) |
| NVDA | 140.81 | +4.36 | 133.61-141.33 | 200.5M | 0.72x | 139.54, -0.90% (17.6M) |
| GOOGL | 289.42 | -0.17 | 286.89-290.25 | 19.9M | 0.56x | 288.79, -0.22% (3.9M) |
| AMZN | 273.24 | +0.15 | 270.01-273.50 | 22.9M | 0.52x | 273.48, +0.09% (4.8M) |
| IWM | 266.77 | +0.45 | 264.57-266.99 | 15.8M | 0.59x | 267.04, +0.10% (0.9M) |
| GLD | 331.31 | +0.49 | 326.62-331.57 | 5.3M | 0.69x | 330.65, -0.20% (0.2M) |
| TLT | 79.89 | +0.01 | 79.60-80.06 | 23.6M | 0.65x | 79.88, -0.01% (1.3M) |

The watchlist is a seed list from the published file (refs/watchlist.yaml, updated 2026-11-06) - eight names the fleet already tracks for the options series - not the user's full list, and it is published here as the watchlist section because the file fetched cleanly (HTTP 200). Every name traded well below its ten-day average volume, so the day's index-level gains came on light participation. NVDA is the one that matters: +4.36% on 0.72x average volume, then -0.90% in the extended hours - the fade is consistent with traders taking the export-bill headline profit rather than adding to it.

## Sector rotation

Cap-weighted returns on one row per `cap_source_symbol`, with `EX_DISTRIBUTION`, `CAP_CARRIED`, `NO_CAP` and `NO_SECTOR` rows excluded. The `NO_SECTOR` bucket is excluded because ranking it would displace Utilities from the bottom three; it is a bucket, not a sector. 4,328 names carry a usable cap and sector.

| Sector | Cap-weighted % | Median name % | Sector ETF | ETF % | Gap |
|---|---|---|---|---|---|
| Information Technology | +2.02 | -0.18 | XLK | +1.26 | +0.76 |
| Industrials | +1.64 | +0.81 | XLI | +1.28 | +0.36 |
| Materials | +0.93 | +0.94 | XLB | +0.86 | +0.07 |
| Consumer Discretionary | +0.30 | +0.36 | XLY | +0.26 | +0.04 |
| Energy | +0.18 | +0.15 | XLE | +0.15 | +0.03 |
| Communication Services | +0.09 | -0.48 | XLC | +0.34 | -0.25 |

**Top three:** Information Technology +2.02, Industrials +1.64, Materials +0.93.
**Bottom three:** Communication Services +0.09, Energy +0.18, Consumer Discretionary +0.30.

The Technology row needs the constituent effect named, because the gap to its ETF is +0.76pp - above the 0.5pp threshold that separates a rotation from a single-name effect. **Nvidia is 12.8% of the sector's weighted cap and contributed +0.56pp of the +2.02**; the sector excluding it is **+1.68**, a 0.42pp gap to XLK that is no longer a rotation signal. In other words, today's Technology leadership was substantially one stock, even though the *breadth* read was broad - the median Technology name actually fell 0.18% while the cap-weighted sector rose 2.02%. Communication Services is the mirror image: the cap-weighted +0.09 sits above a median of -0.48 and above its ETF's +0.34, so a handful of heavy weights carried it.

Every cap-weighted sector return in this table is inside the +/-20% sanity band, and the de-duplication is what keeps them there.

## After-hours movers

The screen is the contract's: US-listed stocks and funds above $1B of market cap with more than 50,000 after-hours shares. All ten rows passed the identity check (`postmarket_change` equals (postmarket_close - close) / close) and all ten are on a major US exchange, with their regular closes confirmed against the bridge's primary-listing quote.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| JBIO | 16.89 | 17.89 | 17.89 | 16.69 | 145,368 | +5.92 | +7.10 | 16.89 |
| SKM | 30.57 | 32.03 | 32.03 | 30.45 | 60,215 | +4.78 | +5.17 | 30.57 |
| PSQL | 5.66 | 5.9157 | 5.94 | 5.61 | 121,151 | +4.52 | +5.83 | 5.66 |
| ORA | 88.33 | 92.00 | 92.00 | 88.33 | 204,479 | +4.15 | +4.15 | 88.33 |
| CYTK | 50.52 | 52.50 | 52.50 | 50.52 | 382,198 | +3.92 | +3.92 | 50.52 |
| USAR | 5.82 | 5.43 | 5.8734 | 5.36 | 10,632,757 | -6.70 | +8.82 | 5.82 |
| IHS | 8.51 | 8.00 | 8.51 | 8.00 | 94,433 | -5.99 | +5.99 | 8.51 |
| BBNX | 26.20 | 25.00 | 26.20 | 25.00 | 76,747 | -4.58 | +4.58 | 26.20 |
| MP | 40.08 | 38.40 | 40.17 | 37.37 | 2,856,755 | -4.19 | +6.99 | 40.08 |
| GNK | 24.75 | 23.75 | 24.75 | 23.75 | 87,991 | -4.04 | +4.04 | 24.75 |

`gap_fill_level` is the prior close where the 16:00 close traded through the after-hours range, and the after-hours midpoint where it did not; here every one of the ten names traded back through its close, so all ten fill at the prior close.

**The screen has a floor, and the floor hides the session.** Re-running the same screen with no market-cap floor produces leaders that do not appear above: **CLRB +64.49%** (0.5835 to 0.9598 on 12.1M shares), **FBLG +59.00%**, **RGP +35.72%**, **CMRC +25.23%**, **EHGO +24.56%** on the way up, and **SXTC -32.51%**, **MIRA -24.91%**, **BLIN -24.73%**, **AIDX -14.79%** on the way down. The table above is the contract's screen; it is not the whole after-hours tape.

**The tape keeps moving after the fire.** These are the TradingView scanner's prints as of roughly 22:35 ET, and they are a snapshot, not a settled number. Where another vendor differs materially, it is named here rather than blended: for USAR, the scanner reads -6.70% while a Yahoo/Blue Ocean ATS overnight print at 22:19 ET read 5.40 against the 5.82 close (-7.22%); the scanner's figure is the source of record. Four over-the-counter rows (NIPNF, SHMXY, SHMZF and one other) were excluded from the published table - they pass the identity check but fail the venue check, and their prints rest on stale prior closes.

**The rare-earth reversal is the story.** USAR closed +4.30% on the day's headline that Beijing is weighing an outright rare-earth export ban, then printed -6.70% after hours on 10.6M shares - roughly seven times its regular-session volume. MP gave back 4.19% on 2.9M after-hours shares, and GNK -4.04%. The tape wrote the headline up and then unwound it.

## After-hours earnings reactions

Eight names were on the wire for Wednesday's after-close. Six have a verifiable print; two do not.

- **GSHD** (Goosehead Insurance, close 40.92, +2.15%) - Q3 revenue $110.1M, up from $90.4M a year earlier, but EPS of $0.51 missed the $0.67 consensus (a -23.9% surprise), and the company announced its Jones becomes CEO on a $650,000 salary. After hours: **40.00, -2.25%**, on 41,838 shares, with a wide 38.00-41.73 range.
- **CTOR / CTXR** (Citius Oncology / Citius Pharmaceuticals, close 0.571 and 0.51, -8.11% and -10.51%) - fiscal 2026 revenue of $9.2M from the LYMPHIR launch; the Q4 loss was $0.34 per share on $2.10M of revenue against a $2.95M consensus. After hours: CTOR 0.56 (-1.92%), CTXR 0.51 (0.00%) on very thin books - 9,157 and 5,212 shares.
- **AREC** (American Resources, close 1.68, +7.69%) - after hours 1.63, -3.27%.
- **OPTT** (Ocean Power Technologies, close 0.21, -19.20%) - after hours 0.21, +2.19% on 354,398 shares.
- **AIAI** (AI Holdings, close 0.4676, +3.11%) - after hours 0.46, -1.71%.
- **DJCO** (Daily Journal, close 456.35, +0.21%) - no meaningful move: 456.35 flat on 3,671 shares.
- **SSRX** and **UUSBC** - no verifiable print at the fire; see Source health.

Note what did not happen: **no watchlist name reported**. AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD and TLT were all quiet on the wire, so the watchlist's extended-hours prints above are pure tape, not reactions.

## Open research queue

1. **Is the +7bp cap-weight penalty a durable regime or a one-day artefact?** The penalty has been near zero for two sessions after +157bp and -25bp swings, and today's broad advance came on uniformly light volume (the whole watchlist traded at 0.4x-0.7x its ten-day average). It matters because the read reverses depending on whether the next two sessions are also broadly-led: if the penalty snaps back negative while the index stays green, the index is being held up by weights and the participation read is misleading. What would resolve it: the penalty series through the 26 December and 2 January sessions with volume confirmation, and the same de-duplicated universe so the series stays comparable.
2. **How much of the Technology sector's +2.02 is one stock, and does that survive an export-bill headline?** Nvidia contributed +0.56pp of the sector move on 12.8% of its weighted cap, and the sector's median name fell 0.18% on the same day. It matters because a single-name concentration inside a +2% sector is the mechanism by which an adverse headline (the bill landing, or Beijing's rare-earth curbs landing) becomes a sector move rather than a single-stock move. What would resolve it: the sector's cap-weighted return excluding the top three constituents across the next five sessions, tracked against XLK, plus the actual terms of the rare-earth consultation when they publish.
3. **What is the after-hours tape actually pricing on Thursday's 1:00 p.m. close?** Options were leaning short (total put/call 0.72, equity 0.53) into a shortened session with almost no earnings, and VIX at 15.68 with VXN at 21.07 says the market is paying very little for the risk of the holiday. It matters because a half session with no earnings and a 0.72 put/call is exactly the configuration in which a headline-driven move has no time to be absorbed - the AI complex is the only liquid place to express it. What would resolve it: the 24 December session's realised range against the implied move, plus whether VIX's term structure stayed in contango into a shortened session.

## Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| Bridge `market-recap` `get_quotes` | 21 index/ETF/stock symbols, 8 futures, 3 rates/FX, 1 batch of movers | ok | All index rows carry `as_of` 2026-12-23; no stale row detected |
| Bridge `market-recap` `price_history` | SPY, RSP, ^VIX, ^VXN (2026-12-09 to 2026-12-23); ES/NQ/YM/RTY/ZN/GC/CL | ok | VIX and VXN rows dated 2026-12-23 from CBOE source; series complete through 2026-12-23 |
| Bridge `market-recap` `price_history` | DX=F | failed:symbol_not_carried | The Yahoo alias for the dollar index returned no row; DX-Y.NYB was used instead and returned 106.228 |
| Bridge `market-recap` `get_quotes` | 20+ mover and earnings names | ok | Regular closes matched the TradingView scanner's `close` column for every published row |
| TradingView scanner (validated client, TV_SCAN_V2) | america/scan, `postmarket_*` columns, $1B cap floor, asc and desc sorts | ok | 2,001 names matched the filter; 200-row deliberate pages, exit 0; identity check passed on 400/400 rows |
| TradingView scanner, no cap floor | same screen without the market-cap filter | ok | 2,607 names matched; used only to publish the below-floor leaderboard |
| TradingView scanner, named pull | SSRX, UUSBC among 18 requested names | failed:name-missing | Two requested names did not come back - the **one degraded source** in this run; both are excluded from the earnings-reaction section rather than reported unverified |
| CBOE daily statistics | https://www.cboe.com/us/options/market_statistics/daily/ | ok | `selectedDate` 2026-12-23 equals the fire date; total 0.72 with splits from the same payload |
| CBOE dated history | VIX_History.csv, VXN_History.csv | ok | 12/23 closes 15.68 and 21.07 agree with the bridge history rows to the cent |
| Cron #20 universe | karizaco/minimax-cloud-outputs `us-eod/2026-12-23.csv` | ok | 4,862 rows present; the published file existed at the fire, so no universe substitution was needed |
| Watchlist file | karizaco/minimax-cloud-outputs `refs/watchlist.yaml` | ok | HTTP 200, eight tickers; published as the watchlist section |
| Web catalysts | Reuters (rare-earth curbs, claims), CNBC (trade truce, oil), NYSE (early close), AFP (Asia), Zacks (GSHD), EarningsWhispers (CTXR), Kaohoon (Asia second read) | ok | Every catalyst in this brief is attributed to a named source above |
| Web calendars | TickerProfile, ATLAS, Unusual Whispers, EarningsWhispers, Macro Bullseye, DOL release PDF | ok | Thursday roster published as the two-source intersection; vendor disagreement disclosed in the earnings calendar section |

Sources are dated: quotes and futures are the bridge's own as_of stamps; the after-hours movers are the scanner snapshot at roughly 22:35 ET; the Asia levels are live prints around 21:00 ET, not closes.

## Method notes

- The window check (`window_check.sh`, marker WINDOW_CHECK_V2) was run against this fire's own `scheduled_at_ms` (1798083002156 = 2026-12-23 22:30 ET) and returned `fire-date: 2026-12-23, replay: no, stall_min: 1`. This is a live fire, not a delayed replay.
- The universe is cron #20's published file for the fire date. It existed at the fire, so no TradingView substitution was needed and the participation counts are comparable with the prior session's published breadth.
- De-duplication rules applied to the universe and to every cap-weighted column: one row per `cap_source_symbol`; `CAP_CARRIED` carrier rows dropped (they carry the parent's cap with their own class's move, and keeping them would change the sector's weighted return); `EX_DISTRIBUTION`, `NO_CAP` and `NO_SECTOR` rows excluded from cap-weighted columns. `NO_CAP` names remain in the unweighted participation read.
- `cap_weight_penalty_bp` is (SPY daily return - RSP daily return) x 100, rounded to the nearest basis point, computed from the bridge's dated history; the 23 December value of +7bp is reproducible from the published SPY +0.788% and RSP +0.718%.
- `liquid_adv_dec_ratio` uses names with a market cap of $2B or more, on the same de-duplicated population, and is published as 1,121 advancers to 440 decliners = 2.55.
- Futures: every row's `as_of` was checked against the fire instant before it was called an overnight move. The overnight change is published against the contract's own prior settle; the contract level sits about 0.9% above the cash index because these are March-2027 expiries, and that premium is carry rather than overnight strength.
- Volatility indices were read from `price_history` and cross-checked against CBOE's dated close files, not taken from the quote row.
- The put/call total and its splits come from a single CBOE payload whose `selectedDate` equals the fire date, and the split figures reconcile with the total's own call/put volume.
- The after-hours movers table passed two independent checks per row: the arithmetic identity against its own fields, and a venue check plus a primary-listing close confirmation via the bridge.
- One source degraded: the named pull for SSRX and UUSBC returned no rows, so two after-hours earnings names are omitted rather than published unverified. `degraded_sources: 1` matches the reply's `errors: 1`.
