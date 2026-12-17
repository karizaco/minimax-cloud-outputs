---
date: 2026-12-16
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:38
session: 474817908170872
scheduled_at_ms: 1797478201107
status: ok
source: MCP bridge market-recap (get_quotes, price_history, top_movers, market_snapshot); TradingView america + global/futures scanner; cron #20 us-eod/2026-12-16.csv; CBOE daily statistics and dated index history; refs/watchlist.yaml; web_search/web_fetch
primary_source: MCP bridge market-recap (Yahoo-sourced, not rate-limited)
universe: cron #20 us-eod/2026-12-16.csv - 4,847 rows, 4,752 priced (participation read); sector rotation on 4,262 de-duplicated, flag-filtered names
degraded_sources: 2
---

# Post-market brief — Wednesday, 16 December 2026

**DEGRADED 2 · US post-market brief 16 Dec · index prior closes stale in the quote feed**

## TL;DR

The index was green and the median stock was not. The S&P 500 closed **+1.17% at 6,974.08** and the Nasdaq Composite **+1.48%**, but `median_name_move_pct` was **0.00%** against **2,359 advancers** and **2,258 decliners** in cron #20's 4,752-name universe — a flat middle of the distribution with a +0.24% mean. `cap_weight_penalty_bp` was **+37** (SPY +1.10% vs RSP +0.73%) and `liquid_adv_dec_ratio` was **1.38** (1,004 advancers / 728 decliners above a $2B market-cap floor): the green came from a narrow semiconductor spine, not from breadth. The PHLX Semiconductor index was **+5.99%** (9,369.93) with the SMH ETF **+5.54%**, AMD **+9.26%**, Micron **+7.66%** and Nvidia **+3.36%**, while the Dow managed only **+0.43%**. The after-hours tape was violently two-sided: MillerKnoll **-17.83%** on a guidance cut and Lennar **-7.33%** on a Q4 miss, against a thin and narrow gainers' column topped by Ambiq Micro at **+4.64%**. Futures point **+0.54%** on the prior settlement and the Nikkei is **+2.57%** live, so tomorrow opens with the chip bid intact and the homebuilder read-through unresolved.

## Tomorrow's setup — Thursday, 17 December 2026

### Futures and the overnight setup

All futures prints are the Globex overnight session, stamped 22:33 ET by the TradingView futures scanner and corroborated by the bridge's quote rows.

| contract | last | vs prior settlement | prior settlement | session range | as_of (ET) |
|---|---|---|---|---|---|
| ES=F (S&P 500) | 7,070.50 | **+0.54%** | 7,032.75 | 7,029.25 - 7,078.25 | 22:33 |
| NQ=F (Nasdaq 100) | 26,757.75 | **+0.90%** | 26,520.25 | 26,500.50 - 26,826.75 | 22:33 |
| YM=F (Dow) | 48,441.00 | **+0.25%** | 48,307.00 | 48,283.00 - 48,543.00 | 22:33 |
| RTY=F (Russell 2000) | 2,632.30 | **+0.26%** | 2,625.50 | 2,624.40 - 2,637.00 | 22:33 |
| ZN=F (10-year) | 106.5625 | **-0.16%** | 106.7344 | 106.5313 - 106.7188 | 22:32 |

**Both denominators, because they disagree.** The ES print is **+0.54% against its own quoted prior settlement** of 7,032.75 (the bridge and TradingView agree to the tick). Measured instead against the **cash index close of 6,974.08** — confirmed by CBOE's own dated SPX history file, not just by a quote feed — the same 7,070.50 is **+1.38%**, and the quoted settlement itself sits ~59 points above the cash close. That is a wider-than-normal basis and it could not be resolved tonight: the Yahoo chart API (the only route to the ES contract-month metadata) was **429 rate-limited** on the crumb handshake, so it is not possible to say from the data whether the prior-settlement reference is a rolled contract or a genuine basis. A Bloomberg markets wrap, stamped 10:02 a.m. Tokyo time (21:02 ET), independently read "S&P 500 futures rose 0.2%", which is consistent with the prior-settlement reading rather than the cash-close reading. **Treat the overnight as roughly +0.5% on the futures' own reference, and treat +1.38% as an unreconciled artifact until the contract identity is confirmed.**

**The overnight's other leg — Asia, live and stamped.**

| index | last | change | as_of (ET) | note |
|---|---|---|---|---|
| Nikkei 225 | 59,525.08 | **+2.57%** | 21:35 | live Tokyo cash session (closes 01:30 ET) |
| Kospi | 5,127.90 | **+1.75%** | 21:13 | live Seoul cash session |
| Hang Seng | 21,892.39 | -0.29% | 22:33 | |
| Shanghai Composite | 3,620.91 | -0.03% | 22:33 | |

Both Asian prints are **live mid-session values, not closes**, and they are stamped. The Bloomberg Asia wrap corroborates the direction: MSCI Asia Pacific +1.3%, Topix +1.3%, the Kospi +2% led by SK Hynix, and Samsung Electronics +2.4% after saying it plans to spend as much as $133bn on new US chipmaking operations. The chip story is the overnight's centre of gravity and it is corroborated on both sides of the Pacific.

**Cross-asset overnight, each with its own instrument and stamp.** The dollar index was 106.476 (-0.10%), WTI front-month crude 79.46 (+1.43%, "oil up" per the same wrap), spot gold 3,676.60 (+0.52%). Note the gold split: the **GLD ETF closed -1.19%** for the session and its thin after-hours print was only **-0.08%** at 22:35 ET, while the **gold future traded +0.52%** — a thin ETF book repricing lazily against a continuously traded future. The futures are the overnight signal; the ETF is the session leg. The 10-year Treasury yield closed at **4.895% (+5.6bp)**; the bond price was down a further 0.19% in the overnight.

**Europe has no 12-16 cash print yet** — the cash session opens 03:00 ET, after this fire. The last available European closes are 15 December's (FTSE 100 -2.43%, DAX -2.11% on that day) and are not part of tonight's setup.

### Economic calendar

All releases are 08:30 ET, sourced from a rolling US economic calendar and the publisher's own schedule.

| time (ET) | release | period | consensus |
|---|---|---|---|
| 08:30 | Housing starts | Nov 2026 | 1,250k (MoM -3.7%) |
| 08:30 | Building permits | Nov 2026 | 1,310k (MoM +1.8%) |
| 08:30 | Initial jobless claims | week ended 12 Dec | 195k |
| 08:30 | Continuing claims | week ended 5 Dec | 1,695k |
| 08:30 | Philadelphia Fed Business Outlook | Dec 2026 | 12.0 |

**No PPI tomorrow.** The December PPI is scheduled for 14 January, not 17 December — a date that circulates on rolling calendars ahead of its release. Housing data lands straight into the homebuilder complex that Lennar repriced after the bell, so the 08:30 starts/permits print is the first live test of the LEN/DHI/PTEN sell-off rather than a separate macro event.

### Earnings calendar

Two calendar vendors were pulled independently and intersected. **EarningsWhispers lists 25 names** (15 before the open, 10 after the close); **SlowBull lists 32** (11 before the open, 7 after the close, 14 with no time announced). The vendors disagree on both the count and the roster; the intersection below is the 18 names both carry.

| session | tickers (intersection of both vendors) |
|---|---|
| Before the open (11) | ACN, CTAS, GIS, FDS, KMX, FCEL, YB, ISSC, ARQQ, OCC, NMTC |
| After the close (7) | **MU**, NKE, BB, AVO, SCHL, FWDI, GTIM |

**The print that matters is Micron, after tomorrow's close**, and the market has already positioned for it: Micron closed +7.66% and was +0.99% more at 22:35 ET, with consensus at $38.22 of EPS on $61.74bn of revenue for fiscal Q1 2027 (+729% year on year) and the debate framed as DRAM guidance durability. NKE (after the close) is the second consequential name; the other six after-close reports are small or illiquid. One roster caveat: both vendors publish "IA" for two different issuers — EarningsWhispers reads it as Innovative Aerosystems and SlowBull as Innovative Solutions and Support, while EarningsWhispers separately lists ISSC — so the ISSC/IA line is the safe one to trade against.

### News to watch for the top movers

- **ALKS +27.10%** — alixorexton met its endpoint in a mid-stage idiopathic hypersomnia study; the stock was a further +1.16% after hours at 19:57 ET. The move is a single-asset clinical read, not a sector event.
- **XENE +24.88%** — the Phase 3 depression trial for azetukalner hit its primary endpoint; Hamilton Depression Rating Scale improvement of 12.28 points versus 8.33 for placebo, with separation already significant at one week.
- **FRVO +22.56%** — a conditional US Department of Energy commitment for a loan of up to $4.8bn to fund the Cape Station project in Beaver County, Utah, adding up to 1 GW of enhanced geothermal capacity for customers including Google.
- **JBL +20.77%** — fiscal Q1 revenue of $12.5bn and core EPS of $4.96, with the fiscal 2027 outlook raised to $50.4bn of revenue and $22.25 of core EPS and AI-related revenue guided to about $27.6bn (+92%). Best day in 17 years.
- **MU +7.66%, AMD +9.26%, AVGO +2.80%, NVDA +3.36%** — the semiconductor bid, helped by reports that President Trump and President Xi agreed to cooperate on chip exports, and by bargain-hunting ahead of Micron's print.

### Tomorrow's three things to watch

- ACN — 220.90 gap-fill, 220.70 after-hours last — reports before the open; the first-quarter revenue and AI-bookings commentary is the tell, and the stock was already -3.03% into the close.
- NKE — 33.59 gap-fill, 33.62 after-hours last — reports after the close; holiday-quarter demand and the fiscal 2027 guidance are what move the name.
- AMD — 454.45 gap-fill, 458.35 after-hours last — the semiconductor group's read-through to Micron's print after tomorrow's close, on top of the US-China chip-export headlines.

## Day's tape

### Market read

Participation is measured on one population — cron #20's `us-eod/2026-12-16.csv`, 4,847 rows of which **4,752 carry a close**. The liquid set is the names with `market_cap` at or above **$2B** (1,750 names). `cap_weight_penalty_bp` comes from the bridge's dated history, not from the same file.

| metric | value |
|---|---|
| `advancers` | **2,359** names closed higher (of 4,752 priced) |
| `decliners` | **2,258** names closed lower |
| `unchanged` | **135** names closed flat |
| `median_name_move_pct` | **0.00%** (mean +0.24%, p25 -1.24%, p75 +1.45%) |
| `cap_weight_penalty_bp` | **+37 bp** (SPY +1.10% vs RSP +0.73%) |
| `liquid_adv_dec_ratio` | **1.38** (1,004 advancers / 728 decliners above $2B) |

The tape's shape is a flat middle and a fat right tail: the median name did nothing, the average did +0.24%, and the index did +1.17%. That is the signature of a narrow, cap-weighted advance — the index was carried by the semiconductor spine while the median constituent sat still.

**Universe caveat:** cron #20's own settle markers on this file read **2,307 CONFIRMED / 2,445 UNCONFIRMED / 95 NO_BAR** closes. The breadth counts are as published by that artifact; the participation read is therefore settled for roughly half the universe and provisional for the rest.

### Cap-weight penalty — 5-day history

| Session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-10 | -2.93 | -2.75 | -18 |
| 2026-12-11 | +0.25 | -0.16 | +41 |
| 2026-12-14 | -1.11 | -0.79 | -32 |
| 2026-12-15 | -1.27 | -1.33 | +6 |
| 2026-12-16 | +1.10 | +0.73 | +37 |

Three of the last five sessions printed a negative penalty and two printed a positive one; the sign flips with leadership, not with regime. Today's +37 bp is the smallest of the two positive readings and sits alongside a flat median, so it is a mild concentration signal rather than a stretched one.

### Index, ETF and volatility levels

| instrument | close | day % | day range | as_of (ET) |
|---|---|---|---|---|
| S&P 500 | 6,974.08 | **+1.17%** | 6,885.91 - 6,993.77 | 16:36 |
| Nasdaq Composite | 23,448.50 | **+1.48%** | 23,045.12 - 23,543.52 | 17:15 |
| Nasdaq-100 | 26,252.68 | **+2.04%** | 25,786.48 - 26,359.29 | 17:15 |
| Dow Jones Industrial | 47,916.42 | **+0.43%** | 47,513.97 - 48,094.78 | 16:36 |
| Russell 2000 | 2,606.77 | **+0.82%** | 2,576.30 - 2,614.05 | 16:32 |
| PHLX Semiconductor | 9,369.93 | **+5.99%** | 9,061.21 - 9,461.03 | 17:15 |
| VIX | 23.77 | **-6.42%** | 23.23 - 25.36 | CBOE dated file |
| VXN | 30.50 | **-4.81%** | 29.84 - 32.59 | CBOE dated file |
| SPY | 696.15 | +1.10% | 687.77 - 698.62 | 16:00 |
| QQQ | 638.94 | +1.98% | 627.83 - 641.92 | 16:00 |
| IWM | 258.54 | +0.77% | 255.46 - 259.41 | 16:00 |
| DIA | 479.43 | +0.39% | 475.61 - 481.40 | 16:00 |
| RSP | 208.96 | +0.73% | 206.51 - 209.68 | 16:00 |
| SMH | 432.29 | **+5.54%** | 419.04 - 436.10 | 16:00 |
| GLD | 335.09 | -1.19% | 330.94 - 335.23 | 16:00 |
| TLT | 81.64 | -0.84% | 81.26 - 81.96 | 16:00 |

The S&P 500 traded as low as 6,885.91 (-0.11% against the prior close of 6,893.46) before reversing to close +1.17% near the top of the day's range; the Nasdaq's low was 23,045.12 (-0.27% against its prior close) and it closed +1.48%. Volatility fell with the rally — VIX -6.42% to 23.77 and VXN -4.81% to 30.50, both read from the dated history and agreeing to the cent with CBOE's own close files.

### Cross-asset

| instrument | level | change | as_of (ET) |
|---|---|---|---|
| US 10-year yield | 4.895% | +5.6 bp (from 4.839%) | session close |
| US dollar index | 106.476 | -0.10% | 22:33 |
| Spot gold | 3,676.60 | +0.52% | 22:33 |
| WTI crude, front month | 79.46 | +1.43% | 22:33 |
| Gold ETF GLD, after-hours print | 334.81 | -0.08% | 22:35 |
| Nikkei 225 (live) | 59,525.08 | +2.57% | 21:35 |
| Kospi (live) | 5,127.90 | +1.75% | 21:13 |
| Europe | n/a | no 12-16 cash print yet (opens 03:00 ET) | n/a |

### Day's movers

Top gainers and losers within the liquid set (market cap at or above $2B), from the same universe as the participation read. The bridge's independent `top_movers` list agrees on the leading names.

| gainer | day % | close | cap | loser | day % | close | cap |
|---|---|---|---|---|---|---|---|
| ALKS | +27.10% | 67.86 | 11.4B | AXSM | -9.91% | 135.50 | 7.1B |
| FRVO | +22.56% | 16.57 | 4.9B | AMC | -9.70% | 3.49 | 3.1B |
| JBL | +20.77% | 287.20 | 30.1B | PRAX | -8.54% | 355.50 | 9.9B |
| WOR | +19.38% | 64.73 | 3.2B | GHC | -6.62% | 1,072.00 | 4.5B |
| TXG | +17.43% | 71.67 | 9.3B | BETA | -6.46% | 14.20 | 3.3B |
| CBRS | +16.97% | 127.50 | 30.3B | KRYS | -6.29% | 339.60 | 10.1B |
| ORKA | +15.87% | 121.90 | 8.1B | LVS | -6.12% | 34.23 | 22.2B |
| TWST | +14.30% | 115.90 | 7.3B | HEI | -5.91% | 336.20 | 47.0B |

XENE (+24.88%) and MU (+7.66%) sit in the same leaders' column but carry market caps that put them outside or at the edge of the liquid cut. Below the $2B floor the session's true extremes were far larger — AMOD +131.80%, CSAI +115.90% and SKIL +103.90% on the way up, ESYN -47.64% and ANNX -44.48% on the way down — and they are disclosed in `## Source health` rather than mixed into the table above.

### Watchlist EOD review

Closes, ranges and relative volume are cron #20's settled numbers for the equities; IWM, GLD and TLT are index proxies outside that universe and are quoted from the bridge at 16:00 ET. The after-hours column is the TradingView scanner's 22:35 ET snapshot, measured against the scanner's own 16:00 close, which differs from cron #20's settle by a cent or two on the equity names.

| ticker | close | day % | day range | volume | rel vol | after-hours print |
|---|---|---|---|---|---|---|
| AAPL | 326.50 | -0.34% | 323.20 - 328.50 | 49.98M | 1.11 | 326.91 (+0.10%) |
| MSFT | 421.90 | -0.09% | 418.70 - 426.30 | 27.55M | 0.97 | 424.50 (+0.52%) |
| NVDA | 123.10 | +3.36% | 118.30 - 124.40 | 301.96M | 0.90 | 124.78 (+1.22%) |
| GOOGL | 265.90 | +1.33% | 259.00 - 266.80 | 30.73M | 0.83 | 267.16 (+0.43%) |
| AMZN | 250.10 | -0.32% | 245.60 - 251.00 | 45.42M | 1.01 | 250.36 (+0.03%) |
| IWM | 258.54 | +0.77% | 255.46 - 259.41 | 28.89M | n/a | 258.78 (+0.09%) |
| GLD | 335.09 | -1.19% | 330.94 - 335.23 | 8.04M | n/a | 334.81 (-0.08%) |
| TLT | 81.64 | -0.84% | 81.26 - 81.96 | 46.20M | n/a | 81.22 (-0.51%) |

The watchlist tracked the tape closely: Nvidia was the strongest of the five mega-caps and traded up another 1.22% after hours, while Apple and Amazon were both slightly red. Gold and duration were the only legs that fell with the rally, and both were flat to slightly lower in the after-hours book.

## Sector rotation

Cap-weighted returns are computed on one row per `cap_source_symbol` after dropping the `CAP_CARRIED`, `NO_CAP`, `NO_SECTOR` and `EX_DISTRIBUTION` flags — 4,262 of 4,752 priced names, 90% coverage. Every cap-weighted return is inside the ±20% sanity band.

| sector | cap-weighted % | median name % | names | sector ETF | ETF % | gap |
|---|---|---|---|---|---|---|
| Information Technology | **+2.56%** | +1.40% | 499 | XLK | +2.99% | -0.43 pp |
| Communication Services | **+1.54%** | 0.00% | 155 | XLC | +0.73% | **+0.81 pp** |
| Financials | **+0.61%** | 0.00% | 1,100 | XLF | +0.68% | -0.07 pp |
| Consumer Staples | **-0.38%** | -0.70% | 145 | XLP | -0.20% | -0.18 pp |
| Consumer Discretionary | **-0.28%** | +0.03% | 391 | XLY | -0.29% | +0.01 pp |
| Materials | **+0.05%** | -0.57% | 153 | XLB | -0.13% | +0.18 pp |

**The Communication Services gap is a constituent effect, not a rotation.** The cap-weighted sector reads +1.54% against XLC's +0.73%, a 0.81pp gap above the threshold where the difference stops being sector-wide. Strip the two large movers and the sector collapses to the ETF: **ex-META it is +0.99%**, and **ex-META and ex-Alphabet it is +0.30%**, i.e. *below* the ETF. The gap is Meta at +3.10% on a $1.73tn cap and Alphabet at +1.33% on $3.25tn — two names, not a sector. Published with and without them, both figures above.

Technology's gap is the opposite case and sits inside tolerance: XLK +2.99% versus a cap-weighted +2.56%, with Nvidia contributing +$99.7bn of the move and AMD +$68.7bn. Note that the sector's median name was +1.40% against a cap-weighted +2.56% — the leadership was concentrated in the largest names, and the cap-weight penalty of +37 bp in the participation read is the same fact seen from the index side.

## After-hours movers

The TradingView scanner screen, snapshot as of 22:35 ET: US stocks and DRs above $1B of market cap with more than 50,000 after-hours shares, sorted by the extended-hours change in both directions and capped at 5 gainers and 5 losers. Every row passed the identity check (`postmarket_change` = (after-hours last − 16:00 close) ÷ close) and every 16:00 close was confirmed against the bridge's regular-session close for the same symbol.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| MLKN | 16.55 | 13.60 | 16.55 | 13.21 | 1,309,653 | **-17.83%** | 20.18% | 16.55 |
| LEN | 69.93 | 64.8031 | 70.44 | 62.62 | 2,829,466 | **-7.33%** | 11.18% | 69.93 |
| OSK | 130.16 | 121.5079 | 130.16 | 121.5079 | 171,910 | **-6.65%** | 6.65% | 130.16 |
| MCHB | 12.69 | 11.962 | 12.69 | 11.962 | 518,788 | **-5.74%** | 5.74% | 12.69 |
| STLD | 209.19 | 199.94 | 209.19 | 199.94 | 401,655 | **-4.42%** | 4.42% | 209.19 |
| AMBQ | 45.21 | 47.3056 | 47.3056 | 45.21 | 62,039 | **+4.64%** | 4.64% | 45.21 |
| MIAX | 36.31 | 37.91 | 38.1908 | 36.29 | 142,314 | **+4.41%** | 5.24% | 36.31 |
| SSMR | 11.99 | 12.50 | 14.9599 | 11.99 | 84,005 | **+4.25%** | 24.77% | 11.99 |
| TRUP | 37.01 | 38.50 | 38.50 | 37.01 | 99,170 | **+4.03%** | 4.03% | 37.01 |
| IMAX | 49.37 | 51.25 | 51.25 | 49.37 | 149,998 | **+3.81%** | 3.81% | 49.37 |

`gap_fill_level` is the 16:00 close where the after-hours range brackets it and the after-hours midpoint otherwise; all ten rows here bracket the close, so every fill level is the prior close.

**The table is the screen, not the session.** The $1B market-cap floor is the contract's screen and it hides the night's real extremes: with the floor lifted, the largest after-hours gainer was **AMIX +41.63%** on a $2.1m cap and the largest loser **AMOD -44.11%** on a $2.9m cap, with NUR +13.99%, BDRX -23.37%, NXGL -22.81% and TARA -18.28% behind them. Every printed row is on a major US exchange; one over-the-counter line (SFTBF, +1.56%) appeared on the gainers page and was excluded, and Lennar's second share class (LEN.B, -5.26%) was excluded from the table as a duplicate of the same issuer.

## After-hours earnings reactions

- **LEN -7.33%** (after-hours last 64.8031, range 62.62 - 70.44) — Lennar reported Q4 fiscal 2026 adjusted EPS of **$0.79 against a $1.43 consensus** and revenue of **$7.65bn against $8.73bn**, down 14% year on year; the chief executive said the housing market "continued to materially deteriorate." The builder complex repriced with it: DHI was -2.80% and Patterson-UTI Energy -2.92% in the same book.
- **MLKN -17.83%** (after-hours last 13.60, range 13.21 - 16.55) — MillerKnoll's fiscal Q2 2027 adjusted EPS was **$0.43 against $0.46** and revenue **$940.1m against $986.57m**; guidance was cut below consensus at every line — Q3 revenue guided to a $948m midpoint against $963m, Q3 adjusted EPS to $0.31 against $0.42, and fiscal 2027 revenue to $3.81bn against $3.925bn.
- **Two reported early gainers do not print.** A vendor snapshot stamped 18:30 ET had Digital Realty up 4.94% and MSCI up 4.08% after the bell; at 22:35 ET the scanner carries both with an extended-hours last equal to the regular close and a single price tick, i.e. no after-hours print at all. Neither is published as a mover — but a reader comparing vendors tonight will see that difference, and the session's early after-hours leaderboard is not what the table above shows.
- **Vendor prints for the same name differ by the minute.** Lennar read -7.55% at 18:30 ET, -9.2% at 17:23 ET and -7.33% on the 22:35 ET scanner; MillerKnoll read -16%, -17.08% and -18% across three stamps before -17.83% on the scanner. The scanner's 22:35 ET print is the source of record for this brief; the earlier figures are quoted, not blended.

## Open research queue

1. **Is the ES prior-settlement reference a rolled contract or a genuine basis?** The quoted settlement of 7,032.75 sits ~59 points above the cash index close of 6,974.08, so the same 7,070.50 print reads +0.54% or +1.38% depending on the denominator. It matters because the fleet's setup section publishes both and the reader's overnight conclusion flips with them. It would be resolved by the CME settlement file for 16 December plus the ESU26 and ESH27 contract closes — the Yahoo route to the contract identity was 429 rate-limited tonight.
2. **Is a flat median name move with a +37bp cap-weight penalty the start of a narrow regime or a one-day artefact?** Three of the last five sessions printed a negative penalty, the semis carried the index, and the median constituent did nothing while the average did +0.24%. It would be resolved by three more sessions of equal-weight sector composites against RSP, plus sector-level dispersion inside Information Technology.
3. **Were the biotech read-throughs (ALKS, XENE) a sector bid or two idiosyncratic clinical events?** Health Care's cap-weighted +0.54% hides a median of 0.00% while ORKA +15.87%, TWST +14.30% and TXG +17.43% all moved on the same session. It would be resolved by the XBI relative line over five sessions and the remaining read-through dates from the same development programmes.

## Source health

| source | query | status | note |
|---|---|---|---|
| MCP bridge, pack `market-recap` | probe_mcp.py | ok | `catalog_ok total=176 finance_tools=0` — no financial MCP registered; the bridge is the quote source of record |
| MCP bridge `get_quotes` | 21 symbols (indices, ETFs, futures) | **degraded** | index rows carried a **stale prior close** (^GSPC, ^RUT, ^DJI, ^VIX, ^VXN all showed 14 December's close as the reference). Index levels and changes were taken from `price_history` instead and cross-checked against CBOE's dated files; ETF rows were correct. |
| MCP bridge `price_history` | SPY, RSP, ^VIX, ^VXN, ^GSPC, ^RUT, ^IXIC, ^DJI, ^NDX, ^SOX, 2026-12-04 to 2026-12-16 | ok | source for the 5-session cap-weight history and every index change |
| MCP bridge `top_movers` / `market_snapshot` | {} | ok | gainers list and the overnight cross-asset snapshot (22:33 ET) |
| TradingView america scanner | after-hours screen, >$1B cap, >50k AH volume | ok | HTTP 200, 2,160 names in the screen; two sorted pages (200 rows each) pulled |
| TradingView america scanner | same screen, no market-cap floor | ok | HTTP 200, 2,978 names — used only to disclose the leaders the floor hides |
| TradingView global / futures scanner | CME_MINI:ES1!, NQ1!, YM1!, RTY1! | ok | `update_time` 22:33 ET — a live feed stamp, not a trade print |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily | ok | HTTP 200, `selectedDate` **2026-12-16** = the fire date. Total put/call **1.04** (7,536,679 puts / 7,242,425 calls), index 1.17, equity 0.69, ETP 1.30, VIX 0.75, SPX+SPXW+SPXO 1.22 — all from the one payload |
| CBOE dated index history | VIX_History.csv, VXN_History.csv, SPX_History.csv | ok | VIX 23.77 and VXN 30.50 agree to the cent with the bridge's dated history; SPX 6,974.08 confirms the cash index close |
| cron #20 `us-eod/2026-12-16.csv` | outputs repo, `main` | ok | HTTP 200, 4,847 rows / 4,752 priced — the universe for the participation read and the sector rotation |
| `refs/watchlist.yaml` | outputs repo, `main` | ok | HTTP 200, 8 names |
| Yahoo chart API | ES=F contract metadata (crumb handshake) | **degraded** | **429 rate-limited** — the ES contract month could not be confirmed, so the futures settlement-vs-cash basis could not be reconciled |
| Web | Reuters, Yahoo Finance, Investing, Benzinga, Kiplinger, Barchart, Bloomberg (via SWI), EarningsWhispers, SlowBull, rolling US economic calendar | ok | catalysts, both earnings calendars and the economic calendar |

**Sub-$1B movers disclosed (hidden by the contract's screen):** AMOD +131.80% and -44.11% after hours, CSAI +115.90%, SKIL +103.90%, AMIX +41.63%, LIDR +85.15%, OLB +80.48%, SEGG +56.19%, BDRX -23.37%, NXGL -22.81%, TARA -18.28%. The published after-hours table is a $1B-cap screen, not the whole tape.

**Excluded from the published table:** one over-the-counter row (SFTBF +1.56%, single print) and Lennar's second share class (LEN.B -5.26%, duplicate issuer). No other over-the-counter row appeared in either 200-row page.

## Method notes

- **Universe.** Cron #20's `us-eod/2026-12-16.csv` — 4,847 rows, 4,752 priced. The participation read uses all 4,752; the liquid set is `market_cap` >= $2B (1,750 names). The file's own settle markers read 2,307 CONFIRMED / 2,445 UNCONFIRMED / 95 NO_BAR.
- **Sector rotation.** Cap-weighted returns use one row per `cap_source_symbol` after dropping `CAP_CARRIED` (the carrier row for a share-class family), `NO_CAP` (140 rows), `NO_SECTOR` (363 rows) and `EX_DISTRIBUTION` (54 rows), leaving 4,262 names across 11 GICS sectors. All cap-weighted returns were asserted inside ±20%. The `NO_SECTOR` bucket is excluded from the ranking and is not a sector.
- **`cap_weight_penalty_bp`** = (SPY `daily_return_pct` − RSP `daily_return_pct`) × 100 from the bridge's dated history, rounded to the nearest basis point. Positive means the cap-weighted index outperformed the equal-weight index.
- **Volatility indices** were read from the dated history and cross-checked against CBOE's own dated close files, because the bridge's quote rows carried a stale prior close for both.
- **After-hours.** The TradingView scanner snapshot is as of 22:35 ET. The 16:00 close is settled; the extended-hours print is not, and it keeps moving after the fire. Every published row passed the internal identity check and every prior close was confirmed against the bridge's regular-session close.
- **Futures.** Published against the prior settlement and against the cash index close, with the unreconciled basis stated rather than smoothed over.
- **Asia.** Live mid-session values, stamped. Europe had no 16 December cash print at the fire (03:00 ET open).
- Read-only by design: no trades, no positions, no portfolio commentary.
