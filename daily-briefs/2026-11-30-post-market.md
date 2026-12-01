---
date: 2026-11-30
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:21-22:35
session: 469159706562749
scheduled_at_ms: 1796095800683
status: ok
source: MCP bridge market-recap (get_quotes, price_history) - TradingView scanner - cron #20 us-eod/2026-11-30.csv - CBOE daily statistics + dated volatility files - refs/watchlist.yaml - web_search
primary_source: MCP bridge market-recap (quote source of record)
universe: cron #20 us-eod/2026-11-30.csv - 4,898 names, 4,842 priced
degraded_sources: 1
---

# Post-market brief — Monday, 30 November 2026

## TL;DR

The index was green but the median stock was not, and that is the whole story of the session. The S&P 500 closed +0.65% at 7,344.73 and the Nasdaq Composite +1.45%, yet across cron #20's 4,842-name EOD universe the **median_name_move_pct was 0.00%** — the middle name did not move at all — with **advancers** 2,342 against **decliners** 2,368. The equal-weight index (RSP) fell **-0.31%** while the cap-weighted S&P proxy rose +0.63%, a **cap_weight_penalty_bp** of **+94**, and in the liquid set (market cap above $2B, 1,785 names) **liquid_adv_dec_ratio** was **0.73** — fewer advancers than decliners. Alphabet alone (+7.35%) contributed 3.81pp of Communication Services' +4.03% cap-weighted return, so the "rotation" is largely one name. The overnight extends the session: ES +0.40% against the cash close, NQ +0.60%, with the Kospi up a second straight leg (+2.92% live). Caveat: one bridge quote row came back stale (^VXN carried 2026-11-27); the published VXN is the dated close from `price_history`, cross-checked against CBOE's own file.

## Tomorrow's setup — Tuesday, 1 December 2026

### Futures and the overnight setup

Every futures row was date-checked. The freshest quote is stamped 22:21:31 ET — nine minutes before the 22:30 fire — so the post-18:00 ET Globex session **is** in the data and this is a real overnight, not a stale settlement. Each future is published against **both** its prior settlement and the cash index close, because only the cash-close comparison answers "did the overnight extend the session's move?".

| contract | last | vs prior settle | vs cash index close | as_of (ET) |
|---|---|---|---|---|
| ES=F | 7,374.25 | +0.32% (settle 7,351.00) | **+0.40%** (S&P 500 7,344.73) | 22:21:31 |
| NQ=F | 27,228.75 | +0.47% (settle 27,100.50) | **+0.60%** (Nasdaq 100 27,065.43) | 22:21:33 |
| YM=F | 50,929 | +0.15% (settle 50,851) | +0.21% (Dow 50,823.73) | 22:21:11 |
| RTY=F | 2,762 | +0.31% (settle 2,753.40) | +0.39% (Russell 2000 2,751.26) | 22:21:31 |
| ZN=F | 106.266 | -0.22% (settle 106.500) | n/a | 22:21:32 |
| GC=F | 3,640.20 | -0.70% (settle 3,665.80) | n/a | 22:21:33 |
| CL=F | 83.17 | +0.93% (settle 82.40) | n/a | 22:21:30 |

**The overnight extends the session rather than fading it.** All four equity futures sit above both their settlement and the cash close; judged on the cash close, ES is +0.40% and NQ +0.60%. That is a continuation signal for an AI-led tape that has already delivered a +94bp cap-weight penalty.

**The overnight has two legs — the Asia cash leg is the louder one, and it is live:**

| Asian index | last | change | as_of (ET) | prior session |
|---|---|---|---|---|
| Nikkei 225 | 60,454.41 | +0.64% | 21:35 | 60,070.75 (+2.3% on Monday) |
| Kospi | 5,373.86 | +2.92% | 22:11 | 5,221.17 (+6.2% on Monday) |

Both numbers are stamped because a live Asian index is a moving print: the same Kospi session read +3.6% and +6.2% intraday on Monday. The Kospi is now in its second strong leg, with SK Hynix and Samsung Electronics accounting for roughly half its capitalisation.

**Do not blend the ETF's after-hours print with the futures.** GLD closed -0.67% at 332.15 and its extended-hours print at the fire was 330.92 (-0.37%), while the December gold future is 3,640.20 (-0.70% against the 3,665.80 settlement). The ETF's after-hours book is thin and repricing lazily while the futures trade continuously — treat the **futures** as the overnight signal and the ETF as the session leg.

**Rates are the constraint on the whole AI trade.** The 10-year Treasury yield closed Monday around 4.98% (Trading Economics, dated 2026-11-30) with a 25bp December Fed hike fully priced and roughly 68% probability assigned to a 50bp increase in January. The 10-year future is the only rates leg showing red (-0.22%). Friday's November jobs report is the week's real event; the ISM print tomorrow is the near-term one.

### Economic calendar

| time (ET) | release | forecast | previous |
|---|---|---|---|
| 09:45 | S&P Global US Manufacturing PMI (final) | n/a | 54.9 |
| 10:00 | ISM Manufacturing PMI | 54.8 | 55.5 |
| 10:00 | ISM Manufacturing New Orders | 55 | 55.5 |
| 10:00 | ISM Manufacturing Prices | 72 | 75.2 |
| 10:00 | ISM Manufacturing Employment | 52.5 | 52.4 |
| 10:00 | Construction Spending (total) | +0.5% | -1.9% |
| 10:00 | JOLTs Job Openings (October) | 7.45M | 7.52M |
| 10:30 | Dallas Fed Services Index | n/a | 4.0 |

Two notes on the calendar itself. First, the vendors disagree on the ISM headline — Trading Economics and RTTNews carry 54.8, HyperStocks carries 55 — and on the Prices forecast (dash vs 72). The table above uses the Trading Economics/RTTNews consensus for the headline and the only sourced Prices forecast (72). Second, the ADP employment print and initial jobless claims are **Wednesday**, not tomorrow; the October JOLTs release is tomorrow, with November JOLTs on December 8.

### Earnings calendar

Published as the intersection of five vendors — EarningsWhispers, TipRanks, Seeking Alpha, EarningsToday and EarningShark — i.e. only names all five carry. Consensus EPS is Seeking Alpha's normalised (non-GAAP) column; the vendors' estimates are on different bases (EarningShark's MRVL "Est" is 0.79 against Seeking Alpha's normalised 1.10).

| ticker | when | consensus EPS | revenue forecast |
|---|---|---|---|
| MRVL | after the close | 1.10 | 3.15B |
| OKTA | after the close | 0.93 | 815.98M |
| NTAP | after the close | 2.61 | 2.11B |
| MDB | after the close | 1.61 | 762.55M |
| CRDO | after the close | 1.28 | 531.84M |
| GTLB | after the close | 0.20 | 282.32M |
| BOX | after the close | 0.39 | 329.15M |
| TCOM | after the close | 1.23 | 2.84B |
| HQY | after the close | 1.15 | 347.22M |
| NCNO | after the close | 0.33 | 162.60M |
| ASAN | after the close | 0.08 | 218.12M |
| OOMA | after the close | 0.34 | 84.02M |
| CRNC | after the close | 0.22 | 63.83M |
| NIO | before the open | 0.00 | 4.98B |
| CPRT | before the open | 0.39 | 1.19B |
| VSTS | before the open | 0.17 | 665.90M |
| CTRN | before the open | -0.34 | 215.75M |

The counts disagree and the tail disagrees with the core: EarningsWhispers 18, TipRanks 23, Seeking Alpha 29, EarningsToday 31, EarningShark 38. Names outside the core (BHP, DAVA, DRVN, HERE, EVTL and other micro-caps) appear in only one or two vendors and are not published here. Marvell is the anchor of the session: it closed +3.13% at 144.93 today and reports into a semiconductor tape that closed +2.74%.

### News to watch for the top movers

- **SMMT +92.00%, close 20.41** — ivonescimab beat the standard of care in a late-stage lung-cancer trial. It opened 60% higher and never gave it back, on 62.99M shares (10.1x relative volume). What to watch: the after-hours fade (20.09, -1.56% on the scanner) says the move is already being paid for.
- **BE +18.03% in the session, +7.99% after hours to 207.80** — reports that SpaceX plans to deploy Bloom's solid-oxide fuel cells to power a large AI data centre in Texas. What to watch: whether a named contract follows; the after-hours high was 211.84 before fading to 207.80.
- **ANT +15.86%, close 106.45** — Anthropic closed above $100 for the first time since its debut, on the AI rebound plus a Dario Amodei essay proposing five principles for AI legislation and pushing back pretraining on the next frontier model by at least six weeks. What to watch: the third straight gain is now 38% off last week's 73.85 low, and the encryption-claim rumour that lifted it is unconfirmed.
- **The rumour leg — NET +11.49%, PANW +10.14%, CRWD +8.31%** — an online claim that an AI lab had broken RSA-2048 encryption spread through the session; no lab has claimed it and neither company filed anything. Treat this as a sentiment flow, not a catalyst.
- **LIND +24.84%, close 40.56** — a $3.2B take-private agreement with Advance, on 16.1x relative volume.
- **TSLA +3.43% and SPCX +3.22%** — media reports of a potential combination between the two.

### Tomorrow's three things to watch

- PCVX — 77.69 after-hours last, 65.04 gap-fill level — hosts a webcast at 08:00 ET on Tuesday with early safety, tolerability and dose-3 IgG data from the infant Phase 2 of its 31-valent pneumococcal vaccine candidate. The data is not out yet, so the whole 19.45% move is anticipation; 65.04 is the line that gives it all back.
- MRVL — 144.93 close, +3.13% on the day — reports after the close with 1.10 consensus EPS on 3.15B of revenue. After a 3.13% run into the print in a tape where semis led, the guide is the tell.
- NVDA — 152.55 close, +1.37% on the day — Jensen Huang sits for a closed-door, transcribed interview with the House Foreign Affairs, Intelligence and Select Committees on China at 09:00 ET in Rayburn 2172; the general counsel follows Wednesday and the first public Senate Banking hearing is Thursday.

## Day's tape

### Market read

| metric | value | where it comes from |
|---|---|---|
| `advancers` | 2,342 | cron #20 `us-eod/2026-11-30.csv`, 4,842 priced names |
| `decliners` | 2,368 | same |
| `unchanged` | 132 | same |
| `median_name_move_pct` | 0.00% | same — 526 names sit inside ±0.2%, which is why the median is exactly flat |
| `cap_weight_penalty_bp` | +94 | bridge `price_history`: SPY +0.632% − RSP −0.311% |
| `liquid_adv_dec_ratio` | 0.73 | 744 advancers / 1,024 decliners in the 1,785 names with market cap above $2B |

The read: a +0.65% index day with a **0.00%** median name, and 1,024 decliners against 744 advancers in the liquid set. Advancers beat decliners only in the small-cap tail. That is a narrow, mega-cap-led tape — and it is the reason the index can sit 45 points higher while nothing in the median name moves.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-11-23 | +4.71 | +2.59 | +211 |
| 2026-11-24 | -0.49 | +0.54 | -102 |
| 2026-11-25 | -0.29 | +0.83 | -112 |
| 2026-11-27 | +1.62 | +1.22 | +40 |
| 2026-11-30 | +0.63 | -0.31 | +94 |

Monday is the second session of the current streak in which the cap-weighted index outran the equal-weight index by more than 90bp. 26 November is a market holiday, so the five sessions above are the five most recent.

### Index, ETF and volatility levels

| instrument | close | change | as_of (ET) | note |
|---|---|---|---|---|
| S&P 500 (^GSPC) | 7,344.73 | +0.65% | 16:41 | third straight monthly decline for the index in November |
| Nasdaq Composite (^IXIC) | 24,479.21 | +1.45% | 17:15 | |
| Dow Jones (^DJI) | 50,823.73 | +0.10% | 16:43 | |
| Russell 2000 (^RUT) | 2,751.26 | +0.03% | 16:30 | small caps went nowhere |
| Nasdaq 100 (^NDX) | 27,065.43 | +1.27% | 17:15 | |
| Philadelphia Semiconductor (^SOX) | 9,438.71 | +2.74% | 17:15 | the day's leadership |
| SPY | 732.92 | +0.63% | 16:00 | |
| QQQ | 658.15 | +1.10% | 16:00 | |
| RSP | 217.70 | -0.31% | 16:00 | equal-weight proxy — red on an up day |
| IWM | 273.60 | -0.07% | 16:00 | |
| DIA | 507.43 | -0.03% | 16:00 | |
| SMH | 449.22 | +2.08% | 16:00 | |
| VIX | 21.96 | -7.77% | 16:15 | dated close, `price_history`; CBOE file agrees (11/30 close 21.960) |
| VXN | 30.46 | -8.64% | 2026-11-30 close | **the bridge's quote row was stale** — it carried 2026-11-27 (33.34, -13.47%); the published row is the dated close from `price_history`, cross-checked against CBOE's `VXN_History.csv` (11/30/2026 close 30.460). Counted in `degraded_sources`. |

**Put/call (Cboe, session 2026-11-30, the payload's own `selectedDate` and `prevTradingDay` both read 2026-11-30):** total **0.89**, index 1.06, equity 0.57, exchange-traded products 1.02, SPX + SPXW + SPXO 1.11, XSP 0.90, OEX 1.00. Every split here comes from the same payload and reconciles with the total (total volume 7,674,394 calls against 6,834,737 puts). The equity ratio at 0.57 is the day's tell: index options were bid while single-stock options were not, which is the options-market version of the same narrow tape the breadth describes.

The volatility complex came off hard: VIX -7.77% and VXN -8.64% on a session with no fear event — the vol crush came from the AI rebound, not from the tape calming. November was still down for the index (S&P about -3.1%, Nasdaq Composite about -3.8%), a third consecutive monthly decline and the longest streak in 18 months.

### Cross-asset

| instrument | level | change | as_of (ET) | note |
|---|---|---|---|---|
| Gold future (GC=F) | 3,640.20 | -0.70% vs 3,665.80 settle | 22:21:33 | the overnight signal |
| GLD (ETF) | 332.15 | -0.67% close; 330.92 (-0.37%) after hours | 22:35 | the session leg — thin book, repricing lazily |
| WTI future (CL=F) | 83.17 | +0.93% vs 82.40 settle | 22:21:30 | oil bounced into the close after a down month |
| Dollar index (DX-Y.NYB) | 104.34 | -0.05% | 22:21:32 | on track for its strongest month since July 2025 |
| 10-year Treasury future (ZN=F) | 106.266 | -0.22% vs 106.500 settle | 22:21:32 | cash yield ~4.98% on Monday; a 25bp December hike is fully priced |

### Day's movers

| name | close | change | market cap | catalyst |
|---|---|---|---|---|
| SMMT | 20.41 | +92.00% | 16.3B | ivonescimab beat the standard of care in a late-stage lung-cancer trial |
| LIND | 40.56 | +24.84% | 2.7B | $3.2B take-private agreement with Advance |
| BE | 192.42 | +18.03% | 57.0B | SpaceX plans to deploy its solid-oxide fuel cells for a Texas AI data centre |
| ANT | 106.45 | +15.86% | 1,407B | AI rebound; Amodei's essay calling for AI regulation; unconfirmed encryption claim |
| NET | 330.90 | +11.49% | 117.8B | unproven RSA-2048 rumour |
| STX | 563.60 | +10.57% | 127.7B | storage/AI complex bid |
| PANW | 403.96 | +10.14% | 330.4B | unproven RSA-2048 rumour |
| WDC | 321.60 | +10.10% | 116.0B | storage/AI complex bid |
| GOOGL | 295.16 | +7.35% | 3,609B | AI rebound magnet; no company filing behind it |
| CRWD | 235.24 | +8.31% | 240.9B | unproven RSA-2048 rumour |
| DKS | 150.30 | -8.69% | 13.4B | no sourced catalyst |
| UTHR | 554.40 | -7.24% | 23.8B | no sourced catalyst |
| LOGI | 97.49 | -5.81% | 14.0B | no sourced catalyst |
| LVS | 38.75 | -5.81% | 25.1B | no sourced catalyst |
| BOX | 44.17 | -5.68% | 6.1B | pre-print de-risking ahead of tomorrow's earnings |
| CDW | 170.10 | -5.03% | 21.3B | no sourced catalyst |
| HPQ | 30.65 | -4.87% | 28.0B | no sourced catalyst |
| QCOM | 170.70 | -4.80% | 179.2B | no sourced catalyst |
| BURL | 240.70 | -4.79% | 15.1B | no sourced catalyst |

All closes and changes above are the bridge's prints (the quote source of record). Cron #20's CSV carries the same values to the cent for every name except BE, where it prints 193.60 against the bridge's and the scanner's 192.42.

### Watchlist EOD review

| ticker | close | change | day low | day high | volume | rel. volume | after-hours print |
|---|---|---|---|---|---|---|---|
| AAPL | 354.00 | -1.26% | 352.13 | 359.44 | 61,179,184 | 1.29 | 354.08 (+0.02%) |
| MSFT | 487.20 | -1.16% | 485.79 | 495.87 | 39,885,762 | 1.50 | 486.28 (-0.19%) |
| NVDA | 152.55 | +1.37% | 146.88 | 153.47 | 279,804,220 | 1.04 | 152.00 (-0.36%) |
| GOOGL | 295.16 | +7.35% | 278.40 | 295.75 | 69,049,943 | 1.74 | 294.70 (-0.16%) |
| AMZN | 258.74 | +1.82% | 255.63 | 261.18 | 45,178,723 | 0.92 | 259.64 (+0.35%) |
| IWM | 273.60 | -0.07% | 272.28 | 275.33 | 21,180,441 | n/a | 274.11 (+0.18%) |
| GLD | 332.15 | -0.67% | 331.04 | 335.38 | 9,015,901 | n/a | 330.92 (-0.37%) |
| TLT | 81.51 | +0.30% | 80.93 | 81.65 | 34,776,241 | n/a | 81.16 (-0.43%) |

Relative volume is `n/a` for the three ETFs: cron #20's EOD universe holds single stocks, so no relative-volume field exists for IWM, GLD or TLT. The after-hours prints are the TradingView scanner's, one targeted pull for the eight watchlist names, stamped at the fire.

## Sector rotation

| sector | cap-weighted % | median % | sector ETF | ETF % | gap | names |
|---|---|---|---|---|---|---|
| Communication Services | +4.03% | +0.29% | XLC | +1.66% | +2.37pp | 158 |
| Information Technology | +1.94% | +1.65% | XLK | +1.06% | +0.88pp | 501 |
| Industrials | +1.28% | +0.43% | XLI | +0.84% | +0.44pp | 547 |
| Consumer Staples | -1.64% | -0.90% | XLP | -1.59% | -0.05pp | 146 |
| Real Estate | -1.12% | -1.31% | XLRE | -1.02% | -0.10pp | 185 |
| Financials | -0.60% | -0.23% | XLF | -0.51% | -0.09pp | 1,129 |

**Two of the three "leading" sectors are one name each, not rotation.** Where the gap to the sector ETF exceeds 0.5pp, the constituent effect is published with and without the name:

- **Communication Services: GOOGL contributed +3.81pp of the +4.03% cap-weighted return.** The sector ex-GOOGL is **+0.46%** — below the ETF's +1.66%. This is a single-name effect, not a rotation.
- **Information Technology: ANT contributed +0.88pp of the +1.94%.** The sector ex-ANT is **+1.13%** against XLK's +1.06% — the gap closes. Here the sector is genuinely broad: the median name was +1.65%.
- **Industrials: SPCX contributed +0.67pp**; the sector ex-SPCX is +0.78% against XLI's +0.84%, a 0.44pp gap that stays inside the tolerance. BE added a further +0.12pp on the SpaceX data-centre story.

The bottom three need no attribution: Consumer Staples, Real Estate and Financials all sit within 0.10pp of their ETFs, so those are broad, real moves. Consumer Staples is the clearest — cap-weighted -1.64% on a median of -0.90%, with WMT -2.33% on 1.94x relative volume as the weight dragging it.

**Coverage note.** The cap-weighted columns cover 4,292 of the 4,842 priced names (88.6%). Excluded: symbols with no market cap, symbols with no sector label, rows flagged `EX_DISTRIBUTION`, and the share-class carriers dropped by the de-duplication rule. The excluded sectorless bucket is not ranked — including it would displace Utilities from the bottom three. Every published cap-weighted sector return was asserted inside ±20% before it was written.

## After-hours movers

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| PCVX | 65.04 | 77.69 | 80.88 | 65.04 | 887,213 | +19.45% | 24.35% | 65.04 |
| LZB | 29.32 | 32.20 | 32.20 | 29.32 | 243,376 | +9.82% | 9.82% | 29.32 |
| VICR | 138.35 | 151.82 | 154.42 | 138.35 | 178,856 | +9.73% | 11.62% | 138.35 |
| BE | 192.42 | 207.80 | 211.84 | 192.40 | 6,983,444 | +7.99% | 10.10% | 192.42 |
| MSTR | 79.55 | 83.01 | 84.01 | 79.50 | 18,879,514 | +4.34% | 5.67% | 79.55 |
| RBRK | 116.73 | 98.97 | 119.90 | 96.64 | 2,444,403 | -15.21% | 19.93% | 116.73 |
| REF | 20.42 | 18.88 | 20.42 | 18.66 | 110,717 | -7.54% | 8.62% | 20.42 |
| ELPC | 11.80 | 11.00 | 11.80 | 11.00 | 100,245 | -6.78% | 6.78% | 11.80 |
| KARD | 12.74 | 12.14 | 12.74 | 12.14 | 394,092 | -4.73% | 4.73% | 12.74 |
| UNIT | 4.23 | 4.06 | 4.23 | 4.06 | 2,285,990 | -3.91% | 3.91% | 4.23 |

Every one of the ten rows traded **back through** its 16:00 ET close during the extended session, so the gap-fill level is the prior close in all ten cases — no row is a gap that has not been filled.

The screen is the contract's screen: US stocks and depositary receipts, market cap above $1B, more than 50,000 after-hours shares. It is not the whole after-hours tape — see the leaderboard in `## Source health`. The scanner's print is the source of record and is a snapshot as of the fire.

## After-hours earnings reactions

- **RBRK -15.21% to 98.97 — the session's defining after-hours print.** Rubrik reported fiscal Q3 revenue of $461.5M against a $430.4M estimate and adjusted EPS of $0.27 against $0.08, raised its full-year outlook — and the stock fell because the Q4 guide of $456-458M implies a sequential revenue decline from $461.5M. A double beat sold off on the forward number.
- **PCVX +19.45% to 77.69 — anticipation, not a result.** Vaxcyte announced it will webcast at 08:00 ET on Tuesday with early safety, tolerability and dose-3 IgG data from the infant Phase 2 of its 31-valent pneumococcal vaccine candidate. The data had not been released at the fire; the move is positioning ahead of a binary read.
- **BE +7.99% to 207.80** — extended its +18.03% regular session on the SpaceX Texas AI data-centre fuel-cell report. This is news, not earnings.
- **SMMT -1.56% to 20.09** — the day's biggest mover is giving a little back after hours, which is the tell for a trial-pop gap rather than a new trend.
- **No large-cap quarterly results crossed the wire on Monday.** The biggest earnings item of the session was a scheduling notice. Rubrik was the only S&P-scale report of the evening.
- **No sourced catalyst** was found for LZB (+9.82%), VICR (+9.73%), REF (-7.54%), ELPC (-6.78%), KARD (-4.73%) or UNIT (-3.91%) in the wire sweep. Their prints are real and internally consistent, but the reason is not established here.

## Open research queue

1. **Was Alphabet's +7.35% a positioning reset or a fundamental re-rating?** Why it matters: GOOGL alone contributed 3.81pp of Communication Services' 4.03% cap-weighted return, so the index level, the "tech rotation" and the sector table are all one name. What would resolve it: the Q4 print against the $195B-$205B 2026 capex guide, and the five-year CDS spread, which is still at a record high — if the rebound holds when GOOGL stops moving, it was positioning; if it fades with it, the tape has one fewer engine.
2. **Can the equal-weight side catch the cap-weighted side?** Why it matters: the median name moved 0.00% and the liquid set printed 744 advancers against 1,024 decliners on a +0.65% index day. A +94bp cap-weight penalty on a flat median is the most fragile index structure there is, and a hawkish Fed repricing (a 25bp December hike is fully priced) hits the equal-weight side first because there is no mega-cap cushion. What would resolve it: tomorrow's breadth against tomorrow's ISM print — a 55 reading with the index up extends the narrowness; a sub-54 reading with a falling index flushes it.
3. **Is the Kospi's second leg a fresh Korea AI cycle or a crowded momentum unwind?** Why it matters: SK Hynix and Samsung are roughly half the Kospi's capitalisation, and the overnight leg is what the US open prices. What would resolve it: the export-control headlines ahead of the Senate Banking hearing on December 3 — a new restriction hits the Kospi twice, once through the memory names and once through the US AI complex that lifted today's tape.

## Source health

| source | request | status | note |
|---|---|---|---|
| MCP bridge `market-recap` `get_quotes` | 4 batches, 73 symbol-rows | ok | quote source of record; Yahoo-sourced, not rate-limited |
| MCP bridge `market-recap` `price_history` | SPY, RSP, ^VIX, ^VXN, 2026-11-16 to 2026-11-30 | ok | dated closes for the cap-weight history and the volatility indices |
| TradingView scanner (`america/scan`) | 4 pulls via the validated client `tv_scan.py` | ok | HTTP 200 each; gainers, losers, and a no-market-cap-floor leaderboard on both sides |
| TradingView scanner | watchlist after-hours pull, 8 names | ok | one targeted call, `totalCount` 8, rows 8 |
| cron #20 `us-eod/2026-11-30.csv` | `karizaco/minimax-cloud-outputs` @ `main` | ok | 4,898 rows, 4,842 priced — the participation and sector population |
| CBOE daily statistics page | `https://www.cboe.com/us/options/market_statistics/daily/` | ok | payload carries `selectedDate: 2026-11-30`, `prevTradingDay: 2026-11-30` |
| CBOE dated volatility files | `VXN_History.csv`, `VIX_History.csv` | ok | 11/30/2026 closes 30.460 and 21.960 — both agree with `price_history` |
| `refs/watchlist.yaml` | contents API | ok | 8 names |
| MCP catalog probe | `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0` — no finance MCP registered; the bridge is the data path |
| web_search / web_fetch | catalyst, calendar and Asia checks | ok | see the per-claim sources below |

**Degraded (1):** the bridge's `get_quotes` row for **^VXN carried `as_of` 2026-11-27T21:00Z** (33.34, -13.47%) — the prior session — while every other symbol in the same call carried 2026-11-30. The published VXN is the dated close from `price_history`, cross-checked to CBOE's own file, and the stale row is disclosed in the levels table. `degraded_sources: 1` and the reply's `errors: 1` are this one item.

**Not degraded, but disclosed:**

- **After-hours vendor spread.** Rubrik was 100.12 (-14.23%) on MarketScreener's 22:01 ET stamp, 98.70 (-15.45%) in Investing.com's live note, and 98.97 (-15.21%) on the scanner at the fire. The scanner is the source of record; the others are named, not blended.
- **Bloom Energy's close.** The scanner and the bridge both print 192.42; cron #20's CSV prints 193.60 for the same session. The after-hours table uses 192.42 because the scanner's own gap arithmetic is built on it — on the CSV's base, BE's after-hours change would be +7.33% rather than +7.99%.
- **Two non-common lines excluded from the published table.** `COF/PL` (a Capital One preferred, +9.38% on a 14.56 level) and `QXO/PB` (a QXO depositary share, -6.27% on a 36.22 level) both cleared the screen but could not be confirmed against their primary listings — the bridge prints COF common at 183.87 and QXO common at 12.01 — so their levels are not comparable with the common and they are not published. Three OTC-venue rows were dropped by the venue filter.
- **The screen has a floor and it hides the session.** Without the $1B market-cap floor, the after-hours leaders were LOOP +47.04% (0.125 → 0.1838), MEDS +31.60% (1.17 → 1.5397) and TPST +21.27% (0.3032 → 0.3677); on the downside LRE -62.43% (1.065 → 0.4001), FCUV -29.26% (5.40 → 3.82) and OSTX -19.81% (0.9976 → 0.80). The published table's leader is +19.45%; the session's real leader is -62.43%.
- **Earnings-calendar vendors disagree on the count**: 18 / 23 / 29 / 31 / 38 across EarningsWhispers, TipRanks, Seeking Alpha, EarningsToday and EarningShark. The roster published above is the five-vendor intersection.
- **Economic-calendar vendors disagree** on the ISM headline (54.8 vs 55) and the Prices forecast (dash vs 72); both readings are disclosed above.
- **The after-hours tape keeps moving after the fire.** Every after-hours number here is a snapshot as of 22:21-22:35 ET on 30 November.

## Method notes

- **Participation population:** cron #20's `us-eod/2026-11-30.csv` — 4,898 rows, 4,842 priced. `advancers`, `decliners`, `unchanged` and `median_name_move_pct` are computed over that whole priced universe. The liquid set is the 1,785 names with market cap above $2B, and `liquid_adv_dec_ratio` is computed inside it.
- **`cap_weight_penalty_bp` = (SPY `daily_return_pct` − RSP `daily_return_pct`) × 100**, from the bridge's `price_history`, rounded to the nearest basis point. Positive = the cap-weighted index outperformed the equal-weight index.
- **Sector rotation:** one row per `cap_source_symbol`; within each group the row whose `data_quality` does not contain `CAP_CARRIED` is kept; `EX_DISTRIBUTION` rows are dropped; rows with no market cap are excluded from the cap-weighted columns and from the denominator; rows with no sector label are excluded from the ranking. Every published cap-weighted sector return was asserted inside ±20% before it was written — a doubled parent cap (Berkshire, Alphabet) would blow straight through that bound.
- **Gap-fill rule:** if `ah_low ≤ prior_close ≤ ah_high`, the gap fills at the prior close; otherwise the reference is the after-hours midpoint. All ten published rows filled at the prior close.
- **After-hours row verification:** every published row was checked against `postmarket_change == (postmarket_close − close) / close × 100` — zero failures. Venue filter: NASDAQ, NYSE and AMEX only.
- **Volatility indices** were read from `price_history`, not from the quote row, and cross-checked against CBOE's dated files.
- **Futures freshness:** each futures row's `as_of` was read; the freshest was 22:21:31 ET against a 22:30 fire, so the Globex overnight is in the data. Each future is published against both its prior settlement and the cash index close.
- **No trades, no positions, no sizing.** This brief is read-only. Every factual claim carries a source; where no catalyst could be sourced, that is stated rather than filled in.
