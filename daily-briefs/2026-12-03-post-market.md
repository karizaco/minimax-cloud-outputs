---
date: 2026-12-03
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:21-22:33
session: 470229583499331
scheduled_at_ms: 1796355001704
status: ok
source: MCP bridge market-recap (get_quotes, price_history, top_movers, market_snapshot); TradingView public scanner (extended-hours screen, futures screen); cron #20 us-eod/2026-12-03.csv; CBOE daily statistics; CBOE VXN dated history; web_search / web_fetch for catalysts, calendars and news
primary_source: MCP bridge market-recap (keyless, Yahoo-sourced) for all regular-session closes
universe: cron #20 us-eod/2026-12-03.csv - 4,869 rows, 4,765 priced, 4,265 rows used for cap-weighted columns
degraded_sources: 2
---

# Post-market brief — Thursday, 03 December 2026

## TL;DR

The index was green and the median stock was not. The S&P 500 closed **+0.06% at 7,405.98**, but the equal-weight ETF beat it — SPY +0.04% versus RSP +0.15% is a **cap_weight_penalty_bp of -10** (negative = the equal-weight tape won). Across the 4,869-name universe there were **2,143 advancers and 2,494 decliners**, **median_name_move_pct -0.13%**, and in the $2B+ liquid set the **liquid_adv_dec_ratio was 1.02** (893 up against 876 down) — a headline-index day carried by a handful of mega-caps over a red median.

The session's real story was a split tape, not a direction: the NSA's post-quantum encryption advisory lit up cybersecurity and quantum names (SOX **+3.90%**, SMH +3.02%, PANW +14.19%, CRWD +13.50%, QNT +27.57%, NTSK +30.76%) while the Dow fell 0.20%, bitcoin broke to a two-year low and the crypto complex de-rated (MSTR -15.49%). Then, after the close, the tape turned: **ES=F slid to 7,340.00, -1.01% against its 7,415.50 prior settle and -0.89% against the cash close**, in a continuous decline that ran from roughly 20:05 ET through the Asia open. The overnight is the opposite of the session, and it lands in front of the November payrolls print at 08:30 ET Friday (consensus +90K against +165K prior) with the FOMC decision on December 9 behind it.

## Tomorrow's setup — Friday, 04 December 2026

### Futures and the overnight setup

Every futures row below is stamped 22:21 ET, nine minutes before the fire, so this is live overnight pricing and not a stale settlement. Two denominators are published because they answer different questions: the prior settle is what the futures market says since yesterday's close, the cash close is what the overnight did to the session the reader just watched.

| Contract | Last | vs prior settle | vs cash close | Prior settle | Cash close (index) | as_of (ET) |
|---|---|---|---|---|---|---|
| ES=F | 7,340.00 | **-1.01%** | **-0.89%** | 7,415.50 | ^GSPC 7,405.98 | 22:21:11 |
| NQ=F | 27,100.50 | **-2.01%** | **-1.85%** | 27,656.50 | ^NDX 27,610.99 | 22:21:11 |
| YM=F | 51,006 | -0.45% | -0.29% | 51,238 | ^DJI 51,156.87 | 22:21:07 |
| RTY=F | 2,770.20 | -0.45% | -0.31% | 2,782.60 | ^RUT 2,778.70 | 22:21:07 |
| ZN=F | 105.516 | +0.02% | n/a | 105.50 | ^TNX 5.076% | 22:20:53 |
| CL=F | 83.73 | -0.75% | n/a | 84.36 | n/a | 22:21:09 |
| GC=F | 3,715.70 | -1.46% | n/a | 3,770.90 | n/a | 22:21:11 |

The move is continuous, not a print. Yahoo's five-minute series shows ES trading 7,412 at 20:05 ET and decaying steadily to 7,344 by 22:25 ET, with volume rising from ~1,000 contracts a bar to ~4,900 on the 21:50 ET bar. The decline begins around the 20:00 ET Asia open, which is the tell.

**Gold does not confirm the risk-off story.** GLD closed the regular session **+2.21% at 342.82** on the encryption scare, but its extended-hours print at 22:30 ET was **342.77 (-0.01%)** while the December gold future was **-1.46% against its 3,770.90 settle**. Both numbers are published with their own instrument and timestamp: the ETF is the session leg, the future is the overnight leg, and the ETF's thin after-hours book does not mark the underlying.

**Asia cash leg, stamped 22:31 ET** (bridge snapshot): Nikkei 225 61,257.45 **-0.57%**, Hang Seng 22,412.47 **-0.55%**, Shanghai Composite 3,635.82 **-0.77%** — these are the Friday session's early levels, taken at the Tokyo lunch break, not Thursday's closes. Later press stamps disagree and are stronger: Reuters (4 Dec Asia open) has the Nikkei **+0.7%** at a one-month high and the Kospi **+2.7%** on the chip rally. Same session, different hour, different print — read the level with its stamp.

### Economic calendar

| Time (ET) | Release | Consensus | Prior |
|---|---|---|---|
| 08:30 | Nonfarm payrolls, November | +90K (FactSet/Kiplinger); Yahoo week-ahead +92K; whisper near +115K | +165K |
| 08:30 | Unemployment rate | 4.1% | 4.1% |
| 08:30 | Average hourly earnings | +0.2% to +0.3% m/m; 2.9-3.0% y/y | +0.4% m/m; 3.1% y/y |
| 08:30 | Average workweek | 34.4 | 34.4 |
| 08:30 | Participation rate | 61.9% | 61.9% |
| 10:00 | Michigan consumer sentiment, December preliminary | 53 (55 on one vendor) | 51.5 |
| 13:00 | Baker Hughes rig count | n/a | 607 |

The rate path is the whole setup. Thursday already delivered the hawkish half of the argument: initial claims printed **181K against 189K prior** and ISM services held at 54.5, and Reuters framed the week as "expectations of higher US interest rates" into the payrolls. A strong number feeds more aggressive rate-hike bets and pressures bonds and the dollar; the FOMC decision on Wednesday 9 December is the event the payroll print prices into. Ahead of it: the 10-year note auction on Tuesday 8 December (prior yield 5.02%) and CPI on Thursday 10 December.

### Earnings calendar

The vendors disagree on both the count and the names, so the roster below is the **intersection of two or more independent calendars**: KNOP, CMCM, JFIN (EarningsWhispers, EarningsToday, EarningsShark, plus TipRanks for the first two), TORO, SIDU, AREC, AAME, CELU, SCLX, ENLV, KT (EarningsToday, Atlas, EarningsShark), TOUR and PVL (EarningsToday, EarningsShark). Disagreement to hold in mind: EarningsWhispers lists 4 names (all before the open), its second calendar lists 7, EarningsToday 13, EarningsShark 14, Atlas 8, TipRanks 2, Seeking Alpha 39 (mostly microcaps). It is a thin Friday — a payrolls Friday, not an earnings Friday.

| Ticker | Company | Session | Level (3 Dec close) | Note |
|---|---|---|---|---|
| AREC | American Resources | Friday, time not confirmed | 1.565 | EPS estimate -$0.12 (EarningsShark, actual -$0.05) |
| SIDU | Sidus Space | Friday, time not confirmed | 1.24 | in three vendor calendars |
| AAME | Atlantic American | Friday, time not confirmed | 1.24 | in three vendor calendars |
| CELU | Celularity | Friday, time not confirmed | 0.698 | in three vendor calendars |
| SCLX | Scilex Holding | Friday, time not confirmed | 1.51 | in three vendor calendars |
| PVL | Permianville Royalty Trust | Friday, time not confirmed | 1.92 | energy; sector fell 1.31% |
| CPB | Campbell's | before the open (EarningsWhispers only) | 23.63 | single-vendor calendar — treat as unconfirmed |
| KT | KT Corporation | Friday, time not confirmed | n/a | not in the EOD universe; actual 0.59 (EarningsShark) |

### News to watch for the top movers

- **NTSK +30.76%** — Netskope closed at 37.03, a three-year high, after Wednesday's post-close Q3: revenue +27% to $233.3M, every guided metric beaten, FY27 revenue raised to $899-901M and Q4 guided to $244-246M. The NSA post-quantum advisory was the second leg.
- **QNT +27.57%** — Quantinuum at 56.12 after a fault-tolerant milestone on its Helios system; the quantum complex bid with the cybersecurity trade.
- **IONQ +20.36%** — IonQ at 34.64 on the post-quantum advisory; a separate memorandum with India's C-DAC is on the tape but no source ties the move to it.
- **BIIB +18.71%** — Biogen at 308.25, its highest since June 2023: litifilimab met its primary and all key secondary endpoints in Phase 3 cutaneous lupus and missed in two systemic lupus studies. Mixed data, single-name move.
- **VSXY -28.22%** — Victoria's Secret at 69.30: Q3 net sales +11% to $1.637B and a raised FY guide, but an Adore Me wind-down.
- **AI -34.53%** — C3.ai at 7.182 after withdrawing its FY2027 guidance.

### Tomorrow's three things to watch

- **NVDA** — 149.50 after-hours print, 150.57 close — the Senate hearing closed with the chip-diversion admission unresolved; export-control headlines are the catalyst into the payroll print.
- **PATH** — 9.98 after-hours print, 11.41 gap-fill level — the fourth-quarter revenue guide missed consensus; whether software de-rates again at the open is the test.
- **AREC** — 1.565 close — American Resources sits on the Friday earnings roster with a -$0.12 estimate; energy was the day's weakest sector.

## Day's tape

### Market read

The participation metrics and the cap-weight penalty are one story: the index was carried by large caps and the median name fell. One population (cron #20's EOD universe, 4,865 priced names of 4,869) is used for the first, second, third and sixth rows; the cap-weight penalty comes from the bridge's dated ETF history.

| metric | value |
|---|---|
| advancers | 2,143 |
| decliners | 2,494 |
| unchanged | 128 |
| median_name_move_pct | -0.13% |
| cap_weight_penalty_bp | -10 bp (SPY +0.04% vs RSP +0.15%) |
| liquid_adv_dec_ratio | 1.02 (893 advancers / 876 decliners, market cap $2B+) |

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-11-27 | +1.62 | +1.22 | +40 |
| 2026-11-30 | +0.63 | -0.31 | +94 |
| 2026-12-01 | +0.84 | +0.41 | +43 |
| 2026-12-02 | -0.03 | +0.47 | -50 |
| 2026-12-03 | +0.04 | +0.15 | -10 |

Two consecutive negative readings — the equal-weight tape has now beaten the cap-weighted tape twice in a row after three sessions of the opposite. The -10bp is small; the direction flip is the note.

### Index, ETF and volatility levels

| Instrument | Close | Day % | as_of (ET) | Read |
|---|---|---|---|---|
| ^GSPC | 7,405.98 | +0.06% | 16:39:21 | seven-session Dow streak broken, index flat |
| ^IXIC | 24,773.02 | +0.34% | 17:15:59 | semis did the work |
| ^NDX | 27,610.99 | +0.89% | 17:15:59 | mega-cap led |
| ^DJI | 51,156.87 | -0.20% | 16:39:20 | banks dragged |
| ^RUT | 2,778.70 | -0.09% | 16:30:12 | small caps lagged the mega-caps |
| ^SOX | 10,002.29 | **+3.90%** | 17:15:59 | the session's engine |
| ^VIX | 18.46 | +0.44% | 16:15:01 | dated close; `price_history` 2026-12-03 row agrees |
| ^VXN | 26.46 | 0.00% | 2026-12-02 (stale quote row) | dated close from CBOE and `price_history`; see Source health |
| SPY | 739.18 | +0.04% | 16:00:00 | |
| QQQ | 672.16 | +0.89% | 16:00:00 | |
| IWM | 276.71 | -0.09% | 16:00:00 | |
| DIA | 511.73 | -0.17% | 16:00:00 | |
| RSP | 219.94 | +0.15% | 16:00:00 | equal weight beat the cap weight |
| SMH | 469.17 | +3.02% | 16:00:00 | |
| GLD | 342.82 | +2.21% | 16:00:00 | safe-haven bid on the encryption scare |
| TLT | 79.87 | +0.09% | 16:00:00 | duration flat into payrolls |

**Volatility.** VIX closed 18.46 (+0.44%) and VXN closed 26.46 (unchanged) — both read from the dated history, not from the quote row, and VXN cross-checked against CBOE's own dated file (12/03 row: open 26.63, high 29.42, low 24.80, close 26.46). **Put/call, session 2026-12-03** (the page's `selectedDate` reads 2026-12-03, asserted equal to the fire date): total **0.80** on 6,245,094 puts against 7,764,774 calls, 14,009,868 contracts; index 0.93, equity 0.47, ETP 1.03, SPX+SPXW+SPXO 1.09, XSP 0.93, VIX 0.38. All six splits come from the same payload and reconcile with the total.

### Cross-asset

| Instrument | Level | Change | as_of (ET) |
|---|---|---|---|
| ^TNX (US 10-year) | 5.076% | 0.00% | snapshot 22:31 |
| ZN=F (10-year future) | 105.516 | +0.02% | 22:20:53 |
| DXY | 105.064 | +0.02% | snapshot 22:31 |
| CL=F (WTI) | 83.73 | -0.75% | 22:21:09 |
| GC=F (gold) | 3,715.70 | -1.46% | 22:21:11 |
| BTC-USD | n/a | -9.94% | press, 19:43 ET — two-year low |

Bitcoin's -9.94% to a two-year low on fears that AI weakens encryption is the session's second theme after the NSA advisory, and it took the crypto-linked complex with it: MSTR -15.49%, IBIT -12.01%, COIN -9.92%, CRCL -9.49% in the regular session. The 10-year yield did not move on the day (5.076%, unchanged) — the hawkish repricing is still ahead of the payrolls print, not behind it.

### Day's movers

Large-cap names, market cap $2B and above, from cron #20's EOD universe (4,869 names); the bridge's `top_movers` list agrees on the leaders (NTSK, QNT, IONQ, BIIB, FFIV, LSCC, SAIL, RBRK, RGTI, QLYS).

| Ticker | Close | Day % | Market cap | Rel. volume | Driver |
|---|---|---|---|---|---|
| NTSK | 37.03 | +30.76% | $15B | 4.11x | Q3 revenue +27%, FY27 guide raised |
| QNT | 56.12 | +27.57% | $15B | 4.72x | Helios fault-tolerance milestone |
| IONQ | 34.64 | +20.36% | $13B | 3.47x | post-quantum advisory |
| BIIB | 308.10 | +18.64% | $46B | 4.87x | Phase 3 cutaneous lupus win, systemic lupus miss |
| FFIV | 392.00 | +18.18% | $22B | 2.73x | cybersecurity bid |
| LSCC | 144.00 | +18.13% | $20B | 3.95x | post-quantum advisory |
| SAIL | 27.46 | +17.65% | $16B | 2.24x | cybersecurity bid |
| RBRK | 118.74 | +16.40% | n/a | n/a | cybersecurity bid |
| VSXY | 69.30 | -28.22% | $6B | 8.56x | Adore Me wind-down |
| AI | 7.182 | -34.53% | $1.1B | 7.34x | FY2027 guidance withdrawn |
| HRL | 19.51 | -11.60% | $11B | 3.95x | weak Q4, FY27 guide 1.32-1.42 |
| DXCM | 71.54 | -15.92% | $27B | 3.71x | n/a in the sources read |
| MSTR | 70.93 | -15.53% | $27B | 4.41x | bitcoin -9.94% |
| COIN | 97.43 | -9.87% | $26B | 2.80x | bitcoin -9.94% |

Below the $2B floor the universe's own tail is violent: INV +417.9%, AUID +159.1%, QCLS +57.0%, SGLY +44.3% on the gainers' side and UK -38.1%, CABO -37.5%, BNAI -36.0%, BOXL -33.0% on the losers'. Those are microcap prints and are listed here only so the table is not mistaken for the whole day.

### Watchlist EOD review

| Ticker | Close | Day % | Day range | Volume | Volume vs 30-day avg | After-hours print |
|---|---|---|---|---|---|---|
| AAPL | 346.85 | -1.17% | 343.72 - 349.45 | 33.0M | 0.70x (47.4M avg) | 346.40 (-0.13%), range 345.60 - 346.91 |
| MSFT | 467.11 | -1.98% | 465.51 - 470.21 | 20.4M | 0.72x (28.2M avg) | 466.58 (-0.11%), range 466.30 - 467.95 |
| NVDA | 150.57 | -0.76% | 146.10 - 152.33 | 265.5M | 0.92x (288.9M avg) | 149.50 (-0.71%), range 149.30 - 151.09 |
| GOOGL | 291.71 | +0.03% | 288.77 - 292.15 | 27.7M | 0.66x (42.3M avg) | 291.75 (+0.01%), range 290.25 - 292.30 |
| AMZN | 258.78 | -1.41% | 255.18 - 260.96 | 34.7M | 0.69x (50.2M avg) | 258.48 (-0.12%), range 258.20 - 259.30 |
| IWM | 276.71 | -0.09% | 273.64 - 276.93 | 18.6M | 0.73x (25.4M avg) | 276.60 (-0.04%), range 276.27 - 276.91 |
| GLD | 342.82 | +2.21% | 342.30 - 345.49 | 14.3M | 1.34x (10.7M avg) | 342.77 (-0.01%), range 341.26 - 342.93 |
| TLT | 79.87 | +0.09% | 79.62 - 80.09 | 24.2M | 0.63x (38.3M avg) | 79.76 (-0.14%), range 79.70 - 79.87 |

The watchlist was quiet on volume — nothing printed more than 0.92x its 30-day average except GLD, which was the only leg that mattered (gold +2.21% on 1.34x volume). The five megacaps all closed red or flat despite the index being green, which is the same cap-weight story the participation read shows. Watchlist note: AAPL, MSFT, NVDA, GOOGL and AMZN carry earnings flags, and none of them reports before the Friday session.

## Sector rotation

Cap-weighted sector returns are computed on one row per `cap_source_symbol` (share classes de-duplicated, the `CAP_CARRIED` carrier row dropped), excluding `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` rows — 4,265 of 4,865 priced names. Every cap-weighted return was asserted inside ±20%. The sector ETF is the cross-check; a gap over 0.5pp is a constituent effect, not a rotation, and is called out.

| Sector | Cap-weighted % | Median % | Sector ETF | ETF % | Gap |
|---|---|---|---|---|---|
| Information Technology (top 1) | **+1.73%** | +1.11% | XLK | +1.84% | -0.11pp |
| Materials (top 2) | **+1.26%** | +1.36% | XLB | +1.24% | +0.02pp |
| Industrials (top 3) | **+0.58%** | +0.64% | XLI | +0.83% | -0.25pp |
| Communication Services (bottom 3) | **-0.97%** | -0.84% | XLC | -1.75% | **+0.78pp** |
| Financials (bottom 2) | **-0.99%** | -0.58% | XLF | -1.07% | +0.08pp |
| Energy (bottom 1) | **-1.31%** | -1.11% | XLE | -1.27% | -0.04pp |

**Two constituents did most of the work.** In Information Technology, ANT (Anthropic, $1.598T) rose 8.14% and contributed **+0.499pp** of the sector's +1.73%; ex-ANT the sector prints **+1.31%**, still first, but the gap to the median (+1.11%) narrows to 0.20pp. In Communication Services, META (-2.91%, $1.599T) contributed **-0.674pp** of the sector's -0.965%; ex-META the sector prints **-0.38%** against XLC's -1.75%. The XLC gap of +0.78pp is therefore mostly META's weight, not a sector-wide sell-off — read the sector as -0.38% ex-META. The cap-weighted column in both rows inherits that concentration.

Energy was the weakest sector on both measures (cap-weighted -1.31%, median -1.11%) and oil futures were -0.75% overnight — the only sector where the cash session and the overnight agree.

## After-hours movers

All ten rows carry levels, not just percentages, from the TradingView extended-hours screen (market cap above $1B, after-hours volume above 50,000 shares). Every row passed the identity check `postmarket_change == (postmarket_close - close) / close x 100`; every row's regular-session close was cross-checked against the bridge and matched to the cent; no row is on an over-the-counter venue and none is a single print. `gap_fill_level` is the prior close when the after-hours range contains it, otherwise the after-hours midpoint — in all ten rows below the after-hours range contains the 16:00 close, so the gap fills at the prior close.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| S | 26.58 | 30.25 | 30.78 | 26.50 | 4,589,290 | +13.81% | 16.10% | 26.58 |
| PD | 14.69 | 16.45 | 17.00 | 14.00 | 437,902 | +11.98% | 20.42% | 14.69 |
| WLTH | 9.56 | 10.55 | 10.60 | 9.56 | 224,846 | +10.36% | 10.88% | 9.56 |
| AGLT | 8.77 | 9.60 | 9.94 | 8.77 | 384,403 | +9.46% | 13.34% | 8.77 |
| AGX | 316.16 | 336.71 | 346.68 | 316.16 | 76,753 | +6.50% | 9.65% | 316.16 |
| LNT | 73.86 | 70.23 | 73.90 | 70.23 | 338,235 | -4.91% | 4.97% | 73.86 |
| NRG | 102.90 | 97.60 | 102.90 | 95.50 | 992,579 | -5.15% | 7.19% | 102.90 |
| VEEV | 267.48 | 244.60 | 268.99 | 242.10 | 467,309 | -8.55% | 10.05% | 267.48 |
| GWRE | 151.10 | 133.49 | 151.63 | 127.51 | 517,122 | -11.65% | 15.96% | 151.10 |
| PATH | 11.41 | 9.98 | 12.07 | 9.84 | 15,247,411 | -12.53% | 19.54% | 11.41 |

**The screen has a floor and the floor hides the session.** The published table is capped at $1B of market cap; the same screen without that floor has POLA +79.90% (0.1965), SXTC +67.74%, EVRL +61.15%, FCHL +46.62%, BDRX +28.00%, JEM +23.76%, SXTP +23.36%, YMAT +20.54%, QUCY +20.20%, GPRO +17.76% and CHPT +14.93% — all Nasdaq-listed, all microcaps, all outside the table above. The table is not the whole after-hours tape.

**The tape keeps moving.** These are the scanner's prints as of the 22:30 ET fire; vendors differ on the minute. Guidewire read 132.25 (-12.48%) at 18:13 ET on CNBC's live page against the scanner's 133.49 (-11.65%) here, and UiPath read 10.01 (-12.29%) at 18:20 ET against 9.98 (-12.53%) here. The scanner's print is the source of record for this brief; the other readings are named rather than blended.

## After-hours earnings reactions

- **S (SentinelOne) +13.81% to 30.25** — Q3 beat with raised FY2027 guidance; the cybersecurity bid extended past the close.
- **DOCU (DocuSign) +4.12% to 79.88** — Q3 earnings beat.
- **PATH (UiPath) -12.53% to 9.98** — Q4 revenue guided to $502-507M against a $520.6M consensus; operating income guided to about $155M against $163.2M expected. The after-hours low was 9.84.
- **GWRE (Guidewire) -11.65% to 133.49** — FY2027 revenue trimmed to $1.698-1.718B against $1.72B expected, and Q2 revenue guided to $403-409M against $418.6M. The after-hours low was 127.51, or -15.6% — that is the level that matters if the open breaks.
- **VEEV (Veeva) -8.55% to 244.60** — Q3 revenue $953.4M (+18%) and EPS beat, but billings of $594M missed the $611.4M StreetAccount estimate and current-quarter adjusted EPS was guided to about $2.29 against $2.31.
- **CRM (Salesforce) 182.06, -0.45% after hours** — a continuation, not a new event. Salesforce reported on Wednesday 2 December; Thursday's regular session took it from 192.10 to 182.80 (-4.84%) and the evening session was quiet. Do not read tonight's print as a fresh guidance reaction.

The pattern is narrow: three software names guided down and one security name guided up, in the same session that the security complex ripped. The two trades are fighting over the same dollar, and the Friday open is the resolution.

## Open research queue

1. **Why did ES fall 0.9% between 20:05 and 22:25 ET when the cash session was flat and the press had futures "flat to -0.2%"?** It matters because it is the entire tomorrow setup, and it is the one number this brief cannot attribute to a single cause — the slide starts at the Asia open, but Reuters' 4 December Asia wrap quotes S&P futures slipping 0.1%, which no reading of the series supports. Resolution: a minute-stamped news wire for 20:00-22:30 ET and the 10-year futures' tick history for the same window; if nothing resolves it, the slide is a positioning unwind ahead of payrolls rather than a headline.
2. **Is Information Technology's +1.73% cap-weighted lead a sector move or one $1.6T name?** ANT contributed +0.499pp of it and ex-ANT the sector prints +1.31% against a +1.11% median. It matters because the top-three sector table and the cap-weight penalty are both computed from that column, and a single-name concentration means tomorrow's IT read can flip on one print. Resolution: an attribution of the top ten IT weights by contribution, plus Anthropic's own float and lock-up calendar.
3. **Did the gold bid actually reverse, or is the ETF mispricing the future?** GLD closed +2.21% while GC=F was -1.46% overnight, and the two instruments are quoted against different bases. It matters because the encryption scare drove a safe-haven bid into both bitcoin's collapse and gold's jump, and if the futures are right the safe-haven trade unwound before the weekend. Resolution: the December and February gold contracts side by side with their own settles, plus the ETF's indicative NAV.

## Source health

| Source | Query / URL | Status | Result |
|---|---|---|---|
| MCP bridge, `market-recap get_quotes` | 23 symbols (indices, ETFs, futures, cross-asset), then 43 symbols (watchlist, movers, sector ETFs) | ok | 23/23 and 43/43 found; the bridge's own agreement check vs CNBC: 14 agree, 0 disagree, 9 unavailable |
| MCP bridge, `market-recap get_quotes` (^VXN row) | same call | **failed: stale row** | the ^VXN row carried `as_of` 2026-12-02T21:00:00Z while every other index row carried 2026-12-03. Replaced with the dated close from `price_history` and CBOE's dated file, which agree to the cent (26.46). Counted as degraded source 1. |
| MCP bridge, `price_history` | SPY, RSP, ^VIX, ^VXN, ^GSPC, 2026-11-20 to 2026-12-03 | ok | 9 dated sessions each; source of the 5-session cap-weight history and the dated volatility closes |
| MCP bridge, `top_movers` | gainers | ok | 10 names; agrees with the EOD universe's large-cap leaders |
| MCP bridge, `market_snapshot` | headline | ok | indices, yields, FX, futures, Asia levels (stamped 22:31 ET) |
| TradingView scanner, `america/scan` | extended-hours screen, cap > $1B, after-hours volume > 50,000, sorted by `postmarket_change` both directions | ok | 200 rows of 2,129 each way; 0 identity failures, 0 OTC venues, 0 single prints |
| TradingView scanner, `america/scan` | same screen with no market-cap floor | ok | 60 rows of 3,407; the small-cap leaderboard published in `## After-hours movers` |
| TradingView scanner, named pull | 54 names, then 13 | ok | 54/54 and 13/13 rows returned; used for the watchlist review and the PD identity |
| TradingView futures scanner | `futures/scan`, CME_MINI ES1!/NQ1!/RTY1!/YM1! | ok | ES1! 7,341.75 (-0.99%) stamped 22:26:45 ET — independent confirmation of the bridge's 7,340.00 |
| Yahoo chart API, ES=F / NQ=F 5-minute bars | `v8/finance/chart`, interval 5m, range 1d | ok | 258 bars; the 20:05-22:25 ET slide confirmed as continuous, not a bad print |
| CBOE daily statistics | `cboe.com/us/options/market_statistics/daily/` | ok | `selectedDate` 2026-12-03 (asserted equal to the fire date), `prevTradingDay` 2026-12-03; total put/call 0.80 |
| CBOE VXN dated history | `cdn.cboe.com/api/global/us_indices/daily_prices/VXN_History.csv` | ok | 12/03 row close 26.46, matching `price_history` |
| Cron #20 EOD universe | `karizaco/minimax-cloud-outputs`, `us-eod/2026-12-03.csv` | ok | 4,869 rows, 4,765 priced — the file was present at the fire, no substitution needed |
| Watchlist | `refs/watchlist.yaml` | ok | 8 names: AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD, TLT |
| MCP availability probe | `probe_mcp.py` | ok | `catalog_ok total=138 finance_tools=0`, bridge packs: tradier, marketdata-app, market-recap |
| Press, after-hours futures quotes | Reuters and CNBC Asia wraps, Bloomberg via moneyandbanking | **failed: conflict** | the press had S&P futures "slipped 0.1%" / "flat" / "down 0.2%"; the three quote sources and the five-minute series all show a continuous slide to -1.0% by 22:21 ET. The quote-based reading is published and the conflict is flagged rather than averaged away. Counted as degraded source 2. |
| Press, overnight cause | web_search | **failed: no attributable headline** | no source ties the 20:00-22:25 ET slide to a specific event; open research queue item 1 |

## Method notes

- **One number per field, one source per field.** Regular-session closes are the bridge's `market-recap`. After-hours prints are the TradingView scanner, dated at the fire. Sector and participation figures are cron #20's CSV, de-duplicated and flag-filtered. Put/call splits are one CBOE payload. The two places where two sources disagreed (the press's futures quotes, and the gold ETF against the gold future) are published side by side with their own instruments and timestamps.
- **Coverage.** 4,869 universe rows; 4,765 priced; 4,265 rows carried into the cap-weighted sector columns after de-duplication on `cap_source_symbol` and the `NO_CAP` / `NO_SECTOR` / `EX_DISTRIBUTION` exclusions (371 rows carry no sector label and were kept out of the sector ranking and said so). The 128 unchanged names are in the universe counts.
- **Liquid set** for `liquid_adv_dec_ratio` is market cap $2B and above (1,792 names); the $1B floor gives 1.01 and the $5B floor 1.06, so the reading is not floor-sensitive.
- **Cap-weight penalty** is `(SPY daily_return_pct - RSP daily_return_pct) x 100` from the bridge's dated history, recomputed from closes rather than taken from a vendor.
- **After-hours identity** verified on all 400 scanner rows (200 per side): no row failed, so no row was dropped. Every published row's regular close was cross-checked against the bridge and matched exactly.
- **Degraded sources: 2** — the bridge's stale ^VXN quote row, and the unresolved conflict between the press's futures quotes and three quote sources. Neither changes a published level; the second one leaves the overnight's *cause* unattributed, which is why it is the top item of the open research queue.
- **Not verified:** the reason for the 20:00-22:25 ET futures slide; the Kospi level (the bridge does not carry it — Reuters has the Kospi +2.7% at the Asia open); any post-22:30 ET after-hours print.
- Read-only. No positions, no trade instructions.
