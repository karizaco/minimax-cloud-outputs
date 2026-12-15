---
date: 2026-12-14
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:20-22:40
session: 474119114764627
scheduled_at_ms: 1797305400852
status: ok
source: bridge market-recap (get_quotes, price_history, top_movers); TradingView scanner (america/scan); cron #20 us-eod/2026-12-14.csv; CBOE daily market statistics; web_search (Reuters, AFP, WSJ, Investing.com, MarketChameleon)
primary_source: bridge market-recap get_quotes (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-14.csv - 4,852 rows, 4,763 priced, 4,296 cap_source groups after de-duplication, 4,002 names in the cap-weighted sector columns
degraded_sources: 0
---

# Post-market brief — Monday, 14 December 2026

**OK · US post-market · overnight futures bounce ~1.5%, Asia AI jitters unresolved**

## TL;DR

The index fell but the median stock fell harder: **advancers 1,669 vs decliners 2,938**, **median_name_move_pct -0.63**, and **liquid_adv_dec_ratio 0.50** (577 advancers / 1,154 decliners above $2B cap) — a broad, risk-off tape, not a narrow one. **cap_weight_penalty_bp -32** (SPY -1.11% vs RSP -0.79%) is *negative*, i.e. the equal-weight index outperformed the cap-weighted one: this was selling in the average stock, not a mega-cap unwind. The damage was concentrated in semiconductors (SOX -3.07%, SMH -2.85%, NVDA -3.07% to 123.62) and banks (XLF -1.20%), with defensive sectors the only green lights (XLU +0.81%). The caveat that changes how this reads: the **overnight is not in the cash tape** — ES futures are up about **1.5%** off the 6,991.75 cash-session close while the Nikkei is down ~0.8% and the Kospi ~3.1%, so the futures and Asia are telling opposite stories into Tuesday's open. Oracle's after-hours pop faded from +7.2% to +1.37% on 15.4M shares, which is the single most important overnight read for the AI complex.

## Tomorrow's setup — Tuesday, 15 December 2026

### Futures and the overnight setup

The futures quotes are fresh (as_of 22:20 ET, 20 minutes before the fire), so this is a real overnight print, not a stale settlement.

| Instrument | Overnight level | Cash-session close (2026-12-14) | Overnight move | Globex range | as_of |
|---|---|---|---|---|---|
| ES=F | 7,096.00 | 6,991.75 | **+1.49%** | 7,058.75 - 7,105.00 | 22:20 ET |
| NQ=F | 26,389.25 | 25,987.25 | **+1.55%** | 26,247.00 - 26,441.75 | 22:20 ET |
| YM=F | 49,225.00 | n/a | n/a | 48,966.00 - 49,270.00 | 22:19 ET |
| RTY=F | 2,654.90 | n/a | n/a | 2,643.20 - 2,658.30 | 22:20 ET |
| ZN=F (10Y) | 107.000 | n/a | n/a | 106.906 - 107.078 | 22:16 ET |
| CL=F (WTI) | 77.39 | n/a | n/a | 76.91 - 77.69 | 22:20 ET |
| GC=F (gold) | 3,717.00 | n/a | n/a | 3,673.30 - 3,721.70 | 22:20 ET |

Two things to know about these numbers. First, the overnight is anchored on the **dated cash-session close from `price_history` (6,991.75)**, not on the quote row's own `previous_close` of 7,054.25 — that field reconciles with neither the 12-11 close (7,068.75) nor the 12-14 close, so it is not a usable denominator. Second, **the overnight bounce does not extend the cash session's selloff; it partially reverses it** — a +1.5% move against a -1.09% futures session, i.e. the futures have recovered roughly half of Monday's drop before the cash open.

**The Asia cash leg is the other half of the overnight, and it is pointing the other way.** The bridge carries no Asian index quotes, so the levels and percentages below are vendor-printed and carry their own stamps.

| Asian index | Level | Change | Source / stamp |
|---|---|---|---|
| Nikkei 225 | 58,300.68 | -0.7% | AFP key figures ~21:30 ET; Reuters later -0.8%; Kaohoon 22:04 ET 58,090.50 (-1.01%) |
| Kospi | 4,972.46 | -3.1% | Kaohoon 22:04 ET; AFP 02:30 GMT 4,966.26 (-3.3%); Reuters -2.4%; Investing.com -3.42% |
| Taiwan | n/a | -1.3% to -2.3% | Reuters -1.3%; Investing.com TWII -2.23% |

The Kospi is the AI barometer and it is down about 3% while SK Hynix falls ~4.5% and Samsung ~3%. So: **US futures +1.5%, Asian cash -0.8% to -3.1%** — a divergence that argues for opening the cash session without a directional prior and watching the first 30 minutes for which leg wins.

### Economic calendar

| Time (ET) | Event | Prior / forecast |
|---|---|---|
| 07:00 | Fed Vice Chair for Supervision Bowman - pre-recorded remarks | FOMC voter |
| 08:30 | **Producer Price Index, November 2026** | headline m/m +0.4%; core m/m +0.3%; PPI y/y +5.5%; core y/y +5.3% |
| 08:30 | Empire State manufacturing survey (Dec) | prior 7.8, forecast 3.4 |
| 10:00 | Bowman testifies on oversight of prudential regulators | - |
| 11:30 | 4-week and 8-week bill auctions | - |
| 13:15 | Fed Governor Williams speaks (single-vendor listing) | - |
| 16:00 | Treasury International Capital (foreign purchases of Treasuries) | prior $80.8B |

PPI is the day's real event: the market is priced for a Fed that raised to 4.00-4.25% on 9 December and has since talked about two or three more hikes in 2027. A hot core PPI would hit the long end first (10Y futures are +0.09% at 107.000, a defensive bid), a soft one would give the chip complex room to breathe. Next FOMC decision: Wednesday 30 December.

### Earnings calendar

Roster published as the **intersection of two or more vendors**; the disagreement is disclosed in `## Source health`.

| Company | When | EPS est | Revenue est | Vendors agreeing |
|---|---|---|---|---|
| HEICO (HEI) | after the close | 1.65 | ~$1.4B | EarningsWhispers, TipRanks, EarningShark, SlowBull, OpenCapital |
| Nordson (NDSN) | after the close | 3.46 | ~$828.6M | EarningsWhispers, TipRanks, EarningShark, SlowBull, OpenCapital |
| Worthington Enterprises (WOR) | after the close | 0.70 | ~$356M | EarningsWhispers, TipRanks, EarningShark, SlowBull, OpenCapital |
| Genasys (GNSS) | after the close | 0.05 | ~$18.3M | EarningsWhispers, TipRanks, EarningShark, SlowBull, OpenCapital |
| EHang (EH) | before the open | - | - | EarningsWhispers, EarningShark, SlowBull, Finquota |
| Vince Holding (VNCE) | before the open | 0.35 | ~$90.7M | EarningsWhispers, TipRanks, EarningShark, SlowBull, OpenCapital |
| Organigram (OGI) | before the open | - | ~$84M | EarningsWhispers, EarningShark, SlowBull, Finquota |
| Ark Restaurants (ARKR) | before the open | - | - | EarningsWhispers, EarningShark, SlowBull |

Single-vendor names not carried into the roster: **General Mills (GIS)** intraday (Yahoo, Eulerpool), and **Micron (MU)** after the close (Yahoo only - Micron's own print is Thursday 17 December per the day's market coverage, so Yahoo's roster is treated as wrong here). Not on any vendor's 15 December roster but live tomorrow morning: **Kodiak Sciences (KOD)** holds the PEAK Phase 3 topline webcast for KSI-101 at 08:30 ET.

### News to watch for the top movers

- **ORCL** — beat Q2 EPS by 15c and offered guidance (StreetInsider); the after-hours print faded from 105.74 (+7.2%) to 99.95 (+1.37%) on 15.4M shares. The fade, not the beat, is the signal: the AI-capex complex sold the good print.
- **BMY** -8.40% (54.87) — the Phase 3 LIBREXIA stroke study of milvexian failed its primary endpoint; most of the stock's 2026 gains are gone (Reuters, Bloomberg Law, Finviz).
- **USAR** -15.36% (5.41) — a $300M registered direct offering priced at $5.42, ~15% below Friday's $6.38 close, ~55.4M new shares, alongside a ~$650M 2027 capital plan (Benzinga, GuruFocus, Investing.com).
- **TTWO** -9.40% (210.15) — a report on the timing of its online release (Unusual Whales live blog).
- **SKYD** +9.49% (7.73) — a director bought 1,702,189 shares at $6.46 (~$11M) in open-market trades disclosed on 10 December (CNBC, BBAE InsiderEdge).
- **NET** +4.36% after hours (325.11, high 349.69) — a seven-year AI agreement worth more than $8.6B with an unnamed US-based AI company; Q4 revenue target raised to $875-876M and the FY outlook to $2.993-2.994B (Reuters).

### Tomorrow's three things to watch

- HEI — 364.80 prior close — reports after the close with EPS estimated at 1.65; the aerospace aftermarket guide is the tell for whether industrials can hold Monday's relative strength.
- NDSN — 324.50 prior close — reports after the close with EPS estimated at 3.46; the industrial-demand read matters more than the print itself.
- RLAY — 19.58 gap-fill level, 21.01 after-hours last — whether the updated zovegalisib data pop survives the open; a fade back through the 19.58 close is the tell.

## Day's tape

### Market read

| metric | value |
|---|---|
| advancers | 1,669 |
| decliners | 2,938 |
| unchanged | 156 |
| median_name_move_pct | -0.63 |
| cap_weight_penalty_bp | -32 |
| liquid_adv_dec_ratio | 0.50 (577 advancers / 1,154 decliners, market cap above $2B, n = 1,755) |

Population: cron #20's `us-eod/2026-12-14.csv` - 4,852 rows, 4,763 priced. The liquid set is names above a $2B market-cap floor. `cap_weight_penalty_bp` is signed and negative: the equal-weight index beat the cap-weighted index by 32bp on the day.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-08 | +0.45 | 0.00 | +45 |
| 2026-12-09 | +0.05 | +0.22 | -17 |
| 2026-12-10 | -2.93 | -2.75 | -18 |
| 2026-12-11 | +0.25 | -0.16 | +41 |
| 2026-12-14 | -1.11 | -0.79 | -32 |

The sign has flipped on three of the last five sessions (+45, -17, -18, +41, -32), so this is not a stable regime - it is a tape where leadership changes weekly.

### Index, ETF and volatility levels

| Instrument | Close | Change | as_of |
|---|---|---|---|
| S&P 500 (^GSPC) | 6,984.58 | -1.15% | 2026-12-14 16:53 ET |
| Nasdaq Composite (^IXIC) | 23,308.75 | -1.18% | 2026-12-14 17:15 ET |
| Dow (^DJI) | 48,499.55 | -1.01% | 2026-12-14 16:53 ET |
| Russell 2000 (^RUT) | 2,620.58 | -0.97% | 2026-12-14 16:32 ET |
| Nasdaq 100 (^NDX) | 25,951.63 | -1.37% | 2026-12-14 17:15 ET |
| PHLX Semiconductor (^SOX) | 8,886.08 | -3.07% | 2026-12-14 17:15 ET |
| VIX | 24.61 | +5.85% | 2026-12-14 16:15 ET |
| VXN | 31.72 | +2.26% | 2026-12-14 16:15 ET |
| SPY | 697.43 | -1.11% | 2026-12-14 16:00 ET |
| QQQ | 631.80 | -1.37% | 2026-12-14 16:00 ET |
| IWM | 260.92 | -0.89% | 2026-12-14 16:00 ET |
| DIA | 485.31 | -1.00% | 2026-12-14 16:00 ET |
| RSP | 210.23 | -0.79% | 2026-12-14 16:00 ET |
| SMH | 414.88 | -2.85% | 2026-12-14 16:00 ET |
| GLD | 335.36 | -1.59% | 2026-12-14 16:00 ET |
| TLT | 82.34 | +0.68% | 2026-12-14 16:00 ET |

Every index row carries a 2026-12-14 `as_of` - nothing on this table is a prior session's reading. Volatility indices were read from the **dated** history and cross-checked against Cboe's own dated close files: VIX 24.61 and VXN 31.72, both matching `VIX_History.csv` and `VXN_History.csv` for 12/14/2026 to the cent.

### Cross-asset

- **Rates:** 10Y futures 107.000 (+0.09%), TLT +0.68% - a modest defensive bid, consistent with a market pricing further Fed hikes rather than a growth scare.
- **Gold:** GLD closed -1.59% while the December gold future trades +0.74% at 3,717.00 (22:20 ET). The ETF's regular session is the session leg; the future is the live one - do not read the ETF's session print as the overnight.
- **Oil:** WTI 77.39, -0.17%, range 76.91-77.69 - flat, so today's tape was not an energy story.
- **Dollar and Treasuries:** the dollar and Treasuries gained as investors sought safety overnight (Reuters, 15 December Asia session).

### Day's movers

| Gainers | Change | Losers | Change |
|---|---|---|---|
| BRVE | +24.45% | USAR | -15.20% |
| IQMX | +20.19% | SLS | -14.52% |
| ORKA | +16.26% | TTWO | -9.40% |
| MAAS | +12.92% | LKFT | -9.30% |
| PRM | +11.50% | BMY | -8.40% |

Large-cap moves worth naming: SKYD +9.49% (director purchase), AMZN +0.35% (the only megacap green on the tape), INTC -5.18%, TXN -5.11%, QCOM -4.75%, NVDA -3.07% to 123.62, MU -2.35%.

### Watchlist EOD review

| Ticker | Close | Day change | Day range | Volume | Volume vs average | After-hours |
|---|---|---|---|---|---|---|
| AAPL | 332.67 | -1.77% | 331.28 - 340.46 | 46.4M | rel. volume 1.00 | 333.03 (+0.11%) |
| MSFT | 428.19 | -2.66% | 427.95 - 443.05 | 25.7M | rel. volume 0.90 | 429.55 (+0.32%) |
| NVDA | 123.62 | -3.07% | 123.54 - 129.67 | 210.1M | rel. volume 0.64 | 123.79 (+0.14%) |
| GOOGL | 266.59 | -0.84% | 266.57 - 275.25 | 32.0M | rel. volume 0.82 | 267.75 (+0.44%) |
| AMZN | 253.28 | +0.35% | 250.69 - 256.49 | 37.7M | rel. volume 0.78 | 253.80 (+0.21%) |
| IWM | 260.92 | -0.89% | 260.87 - 266.02 | 30.2M | n/a (ETF) | 261.65 (+0.28%) |
| GLD | 335.36 | -1.59% | 334.66 - 338.86 | 6.5M | n/a (ETF) | 337.12 (+0.52%) |
| TLT | 82.34 | +0.68% | 81.76 - 82.42 | 34.1M | n/a (ETF) | 82.37 (+0.04%) |

Watchlist notes: **NVDA closed 2 cents above its 52-week low** and traded on only 0.64 of average volume - the tape did not sell the megacap, it sold the semis. **AMZN was the only watchlist name in the green**, and it is a consumer discretionary - which is why that sector's cap-weighted return is positive while its median is -1.43%. No watchlist name reported after the close; the watchlist's earnings flags (AAPL, MSFT, NVDA, GOOGL, AMZN) all sit in the January window, not tomorrow.

## Sector rotation

| Rank | Sector | Cap-weighted % | Median % | Sector ETF | ETF % | Gap |
|---|---|---|---|---|---|---|
| 1 | Utilities | +0.81 | +0.24 | XLU | +0.81 | 0.00pp |
| 2 | Consumer Discretionary | +0.34 | -1.43 | XLY | +0.14 | 0.20pp |
| 3 | Real Estate | +0.20 | +0.07 | XLRE | -0.07 | 0.27pp |
| ... | Industrials | -0.36 | -1.30 | XLI | -0.84 | 0.48pp |
| ... | Consumer Staples | -0.38 | -0.36 | XLP | -0.26 | 0.12pp |
| ... | Health Care | -0.41 | -0.30 | XLV | -0.59 | 0.18pp |
| ... | Financials | -0.69 | -0.31 | XLF | -1.20 | 0.51pp |
| ... | Energy | -0.79 | -0.98 | XLE | -0.92 | 0.13pp |
| ... | Information Technology | -1.68 | -1.49 | XLK | -1.85 | 0.17pp |
| 9 | Communication Services | -1.72 | -1.53 | XLC | -1.92 | 0.20pp |
| 10 | Materials | -1.93 | -1.94 | XLB | -1.52 | 0.41pp |

Coverage note: the cap-weighted columns cover **4,002 priced names across 11 sectors** of the 4,763 priced universe. Rows flagged `CAP_CARRIED` (the parent cap carried onto a non-primary share class) and `EX_DISTRIBUTION` are dropped, the remainder is de-duplicated on `cap_source_symbol` into 4,296 groups, and the 140-name `NO_SECTOR` bucket is excluded from the ranking (it would have printed +0.18% cap-weighted and -0.09% median, which would not have displaced a bottom-three name, but it is a bucket, not a sector).

Two gaps worth naming rather than hiding. **Consumer Discretionary's +0.34% cap-weighted return against a -1.43% median is a single-constituent effect**: AMZN (+0.35%, $2.73T) carried the sector while the median name fell 1.43% - the sector is not participating in the bounce. **Financials' cap-weighted -0.69% against XLF's -1.20% is a 0.51pp constituent gap**, i.e. the sector's cap-weighted column inherits the large banks' relative resilience and understates the index's weakness. Both cap-weighted returns sit inside the ±20% sanity band.

## After-hours movers

Extended-hours screen from the TradingView scanner, `market_cap_basic` above $1B and `postmarket_volume` above 50,000. Every row's `postmarket_change` was verified against its own `(postmarket_close - close) / close` identity; all ten rows pass. Snapshot as of ~22:35 ET.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level | note |
|---|---|---|---|---|---|---|---|---|---|
| RLAY | 19.58 | 21.01 | 23.55 | 19.57 | 934,083 | +7.30 | 20.34 | 19.58 | Updated Phase 2 zovegalisib data at the ASH meeting |
| RES | 4.94 | 5.19 | 5.19 | 4.94 | 213,854 | +4.97 | 4.97 | 4.94 | No company news found in the search window |
| KGS | 41.93 | 43.99 | 43.99 | 41.93 | 221,340 | +4.92 | 4.92 | 41.93 | No company news found; not the AI-linked Kodiak Sciences |
| CVLT | 163.81 | 171.09 | 171.09 | 163.81 | 147,726 | +4.44 | 4.44 | 163.81 | Product release (agent-driven recovery) |
| NET | 311.54 | 325.11 | 349.69 | 311.54 | 1,248,508 | +4.36 | 12.25 | 311.54 | $8.6B seven-year AI agreement; print faded from the high |
| KMTS | 28.61 | 24.48 | 28.61 | 23.03 | 210,785 | -14.44 | 19.51 | 28.61 | Revenue +50% to $33.8M, FY guide raised to $143M, still loss-making |
| BBNX | 21.76 | 20.00 | 21.94 | 20.00 | 279,072 | -8.09 | 8.91 | 21.76 | No company news found in the search window |
| AGIO | 31.16 | 29.06 | 31.16 | 29.06 | 135,577 | -6.74 | 6.74 | 31.16 | No company news found in the search window |
| XXI | 3.91 | 3.68 | 3.91 | 3.68 | 90,681 | -5.88 | 5.88 | 3.91 | No company news found in the search window |
| GENI | 5.47 | 5.15 | 5.48 | 5.15 | 864,693 | -5.85 | 6.03 | 5.47 | Restructuring plan announced |

Every one of the ten rows printed through its 16:00 close, so the gap fills at the prior close in each case.

**This table is not the whole after-hours tape.** The screen's $1B market-cap floor hides the night's actual leaders: below the floor the scanner's own no-floor pull shows **SPWH +97.96%** (Sportsman's Warehouse, on a Bass Pro deal), **PPCB +50.32%**, **COOT +42.45%**, **WTF +28.76%** and **YSXT +26.03%**. A reader treating the ten rows above as the leaderboard would be wrong by 100 points.

## After-hours earnings reactions

- **RLAY +7.30% (21.01)** — updated interim Phase 2 ReInspire data for zovegalisib at the ASH meeting: volumetric response rate 75% in the dose-randomisation group and 61% at 12 weeks on the 400mg once-daily dose, with an FDA meeting said to support an accelerated-approval route in a pooled PROS and lymphatic-malformation population and registrational data targeted by end-2027 (Investing.com, Seeking Alpha). The print faded from an 8.5% early spike to +7.3% at the fire.
- **NET +4.36% (325.11)** — seven-year AI agreement worth more than $8.6B; Q4 revenue target raised to $875-876M and the full-year outlook to $2.993-2.994B (Reuters). The after-hours high of 349.69 (+12.2%) did not hold.
- **KMTS -14.44% (24.48)** — fiscal Q2 revenue up about 50% to $33.8M with full-year revenue guidance raised to $143M, and the stock still fell: the company is loss-making and burning cash (First Feed News, GuruFocus, Public.com at 19:30 ET showed 24.22, -15.34%).
- **PLAY +13.33% (5.78)** — a mixed print: fiscal Q3 adjusted loss of $1.46 versus a -$1.50 consensus but short of the -$1.42 whisper, revenue +0.3% year on year to $449.4M, comparable sales -2.9% against -1.7% expected, and the fiscal 2026 adjusted free-cash-flow target effectively down from more than $100M to about $28M (WSJ, Earnings Whispers). The scanner's $5.78 at ~22:35 ET is materially above the $5.46 Earnings Whispers printed at 18:58 ET - the same name, two hours apart, two prices.
- **ORCL +1.37% (99.95)** — Q2 beat on both lines with guidance offered (StreetInsider), and the after-hours high was 105.74 (+7.24%) before the print faded. The fade is the AI-complex datapoint, not the beat.
- **Not earnings, but bigger:** SPWH +97.96% on the Bass Pro deal; KOD (Kodiak Sciences) reported to be up 6.9% after hours and holds its PEAK Phase 3 webcast at 08:30 ET tomorrow.

## Open research queue

1. **Does the AI-capex trade break, or was Oracle's faded pop just a thin-book wobble?** It matters because the semis are the market's leadership (SOX -3.07%, SMH -2.85%, NVDA at 123.62, a couple of cents above its 52-week low) and Oracle is the first AI-capex datapoint since the selloff started - a company that beat and still faded is a bad signal for spending assumptions. It would be resolved by a stabilisation in the semiconductor complex through Tuesday's Asia close and by Micron's Thursday print, which is the hard datapoint.
2. **Is the +1.5% futures bounce real or an artefact of a thin overnight book?** It matters because the futures' Globex low (7,058.75) never revisited the 6,991.75 cash close, and the vendor's own `previous_close` field reconciles with neither dated row - so the anchor for "overnight" is doing real work here. It would be resolved by the 09:30 ET cash open and by the 16:00 ET settlement.
3. **Is negative `cap_weight_penalty_bp` now a regime or a one-day artefact?** It matters because the five-session history (+45, -17, -18, +41, -32) flips sign almost every other session; if the equal-weight index keeps beating the cap-weighted one, the index level stops describing the typical shareholder's year. It would be resolved by two more sessions of RSP versus SPY and by the breadth count in the next two EOD universes.

## Source health

| Source | Query / URL | Status |
|---|---|---|
| MCP bridge `market-recap get_quotes` | 21 symbols (indices, ETFs, watchlist), 13 sector ETFs, 7 futures | ok - every row carries a 2026-12-14 as_of |
| MCP bridge `market-recap price_history` | SPY+RSP (2026-12-01 to 12-14), ^VIX/^VXN (12-08 to 12-14), ES=F+NQ=F (12-01 to 12-14) | ok - dated rows only; ES/NQ return two 2026-12-14 rows (cash close and overnight) |
| MCP bridge `market-recap top_movers` | gainers / losers | ok - Yahoo screener, keyless |
| TradingView scanner `america/scan` | after-hours up / down with $1B floor; no-floor pull; 12-name targeted pull | ok - all pulls HTTP 200, set test passed (2056 and 2766 totalCount) |
| cron #20 `us-eod/2026-12-14.csv` | raw.githubusercontent.com/karizaco/minimax-cloud-outputs | ok - 4,852 rows, 4,763 priced, 4,296 cap_source groups |
| CBOE daily market statistics | cboe.com/us/options/market_statistics/daily/ | ok - payload carries selectedDate 2026-12-14 and prevTradingDay 2026-12-14 |
| CBOE dated volatility files | cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv, VXN_History.csv | ok - VIX 24.61, VXN 31.72, both matching the bridge |
| `probe_mcp.py` | connector catalog | catalog_ok total=138 finance_tools=0 |
| web_search | Reuters, AFP, WSJ, Investing.com, CNBC, MarketChameleon, StockTitan, Earnings Whispers | ok |

**Disagreements and caveats, stated rather than blended:**

- **Put/call:** the CBOE payload for session 2026-12-14 gives a total put/call of **1.01** (7,584,142 puts / 7,472,327 calls), index 1.15, ETP 1.31, equity 0.67, VIX 0.57, SPX+SPXW+SPXO 1.27 - one payload, internally consistent (7,584,142 / 7,472,327 = 1.0149). Cached CBOE pages seen in search carried **0.91** and **0.94** totals, which belong to earlier sessions; the dated payload is the one published here.
- **After-hours prints are not one number.** RES: scanner +4.97% at ~22:35 ET, Yahoo +4.97% at 17:05 ET, CNN +0.20% at 19:32 ET. RLAY: scanner +7.30%, MarketChameleon +8.5% at 16:21 ET, WSJ +7.51% at 17:14 ET. The scanner's print is the source of record here; the others are older snapshots of the same thin book.
- **One after-hours print excluded: ROK.** The scanner shows Rockwell Automation at 400.00 (+4.49%) on 147,567 shares, and the row passes the identity check (400.00 vs 382.80 = +4.49%). But WSJ's 19:43 ET print was 385.62 (+0.74%) on 17,748 shares, no company news was found, and Rockwell's next earnings is 28 January 2027. A print above +3% that cannot be corroborated is excluded from the published table and named here, so the reader knows the leaderboard is not complete.
- **Earnings roster disagreement:** Yahoo lists 16 names for 15 December including Micron after the close; EarningsWhispers 8; TipRanks 6; EarningShark 25; Finquota 43 across the week. Only the intersection is published above; Micron and General Mills are named as single-vendor entries and excluded from the roster.
- **Asia levels are vendor-printed and stamped,** because the bridge carries no Asian index quotes, and vendors disagree on the Kospi (-2.4% to -3.42%). The levels published here are AFP (02:30 GMT) and Kaohoon (22:04 ET) with their timestamps attached.
- **The futures denominator is not the quote row's `previous_close`** (7,054.25, which matches neither dated row). The overnight is computed against the dated cash-session close of 6,991.75 from `price_history`.
- **Coverage is not the whole market:** the EOD universe is 4,852 US-listed names, not every listed security; the after-hours screen excludes sub-$1B caps by construction.

## Method notes

- **Universe:** cron #20's published EOD file for the fire date, fetched at run time. It was present on the outputs repo, so the scanner fallback was not needed and the participation counts are comparable with the prior session's published breadth.
- **De-duplication:** one row per `cap_source_symbol`, keeping the row whose `data_quality` does not carry `CAP_CARRIED`; rows flagged `EX_DISTRIBUTION` dropped; `NO_CAP` rows excluded from cap-weighted columns and denominators; the `NO_SECTOR` bucket excluded from the sector ranking and disclosed.
- **Volatility indices** were read from the dated `price_history` rows, not from quote rows, and cross-checked to the cent against Cboe's own dated close files.
- **After-hours rows** were verified with the scanner's own identity before publication; `gap_fill_level` uses the contract's deterministic rule (prior close when the after-hours session traded through it, otherwise the after-hours midpoint).
- **Unchanged:** the 16:00 ET close is settled; every after-hours number is a snapshot as of the fire, and the tape keeps moving.
- Read-only by design. Nothing here is a trade instruction, and no position or portfolio view is implied.
