---
date: 2026-12-21
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 22:30-22:45
session: 476598695575648
scheduled_at_ms: 1797910200567
status: ok
source: MCP bridge market-recap (get_quotes, price_history, market_snapshot); TradingView scanner america/scan (extended-hours columns); cron #20 us-eod/2026-12-21.csv (karizaco/minimax-cloud-outputs); CBOE daily statistics and VIX/VXN dated close files; web (AP, NDTV Profit, RTTNews, Investing.com via Yahoo, Zacks, MarketChameleon, WiseView, CNN, Perplexity Finance, Quiver)
primary_source: MCP bridge market-recap get_quotes and price_history for closes; TradingView scanner for extended-hours prints; cron #20 EOD CSV for the participation universe
universe: cron #20 us-eod/2026-12-21.csv - 4,865 rows, 4,833 priced, 4,336 names in the cap-weighted sector column
degraded_sources: 3
---

# Post-market brief — Monday, 21 December 2026

**DEGRADED 3 · Post-market brief 2026-12-21 · Asia leg, futures roll, after-hours vendor gap**

## TL;DR

The index was green but the median stock was barely up and the equal-weight proxy actually fell: **cap_weight_penalty_bp +68** (SPY +0.56% vs RSP -0.12%), **median_name_move_pct +0.10**, with **2,557 advancers against 2,089 decliners** and a **liquid_adv_dec_ratio of 1.40** across the 1,769 names above the $2B cap floor. This was a fourth straight gain for the S&P 500, its longest winning streak since early October, but a narrow one — mega-cap software and semiconductors carried it while the equal-weight ETF went red.

The day's real action was in the tails: a $880M licensing deal (CSBR +94.07%), a $993M take-private (CARS +31.96%), an obesity-drug pipeline shock (VKTX -27.72%) and a Senate chip-export-control vote that split the tape (AMAT -3.20%, AMD -1.54%, SMH -0.73% while AAPL +1.24% and MSFT +1.48%).

Overnight: ES Mar-27 at 7,421.75 is +0.09% against its prior settle and +0.99% against the cash close, but that gap is a contract-roll basis artifact, not an overnight move. Asia is mixed — Nikkei 225 -0.35% live, Kospi -1.42%.

## Tomorrow's setup — Tuesday, 22 December 2026

### Futures and the overnight setup

| instrument | last | prior settle | vs settle | cash close | vs cash close | as_of |
|---|---|---|---|---|---|---|
| ES=F (Mar-27) | 7,421.75 | 7,414.75 | +0.09% | 7,349.16 (S&P 500) | +0.99% | 22:20 ET |
| NQ=F (Mar-27) | 28,138.00 | 28,177.50 | -0.14% | 27,897.92 (Nasdaq 100) | +0.86% | 22:20 ET |
| YM=F (Mar-27) | 50,330 | 50,207 | +0.24% | 49,799.83 (Dow) | +1.06% | 22:20 ET |
| RTY=F (Mar-27) | 2,720.60 | 2,717.10 | +0.13% | 2,695.66 (Russell 2000) | +0.93% | 22:20 ET |
| ZN=F (Mar-27) | 105.953 | 105.984 | -0.03% | 5.01% (10Y yield) | +3.1bp | 22:20 ET |

**Read the settle comparison, not the cash comparison.** The front month rolled from the December contract to the March contract, and the March contract carries a fair-value basis over the cash index. On 18 December the front-month basis to the cash close was 1.55%; tonight it is 0.99%. Most of that 0.56pp is roll, not selling. The overnight move that the tape actually printed is **+0.09% on the S&P future and -0.14% on the Nasdaq future** — a flat-to-soft overnight after a +0.66% cash session.

Asia cash leg (live, stamp 22:31 ET snapshot / earlier live blog):

| market | level | change | stamp |
|---|---|---|---|
| Nikkei 225 | 61,489.32 | +0.08% | bridge snapshot 22:31 ET |
| Nikkei 225 (earlier live print) | 61,223.41 | -0.35% | NDTV Profit, 20:17 ET |
| Kospi | n/a | -1.42% | NDTV Profit, 20:17 ET; bridge carries no Kospi |
| Shanghai Composite | 3,610.06 | -0.39% | bridge snapshot 22:31 ET |
| FTSE 100 (21 Dec close) | 10,753.45 | +0.64% | bridge snapshot |
| DAX (21 Dec close) | 25,786.97 | +1.26% | bridge snapshot |

The Nikkei moved from -0.35% to +0.08% between the two stamps — this is exactly why a live Asian index has to carry its timestamp. The Kospi is the soft spot: -1.42% while the bridge's source of record cannot price it at all.

Cross-asset: 10-year yield 5.01% (+3.1bp), DXY 106.257 (+0.10%), WTI 81.44 (-0.28%), gold future 3,638.80 (+0.08%), bitcoin 45,656.09 (+1.49%).

### Economic calendar

| time (ET) | release |
|---|---|
| 10:00 | Conference Board Consumer Confidence |
| 10:00 | Richmond Fed Manufacturing Index |
| 11:00 | 4-Week and 8-Week Bill Announcements |
| 11:30 | 52-Week Bill Auction |
| 13:00 | Money Supply |

Housekeeping for the rest of the week: Thursday 24 December is an early close at 13:00 ET, and Friday 25 December is Christmas with US markets closed — so the last regular session of 2026 is Thursday.

### Earnings calendar

Tomorrow's roster is small and the vendors disagree on the count — Yahoo lists 9 reporters, quarterlyearnings.info lists 8, EarningsWhispers lists 3, and MarketScreener's Tuesday page carries 8 entries that are mostly micro-caps. The names below are the intersection of two or more vendors:

| ticker | company | when | EPS estimate | vendor agreement |
|---|---|---|---|---|
| PAYX | Paychex | before the open | 1.28 | Yahoo, EarningsWhispers, quarterlyearnings.info, MarketScreener |
| KBH | KB Home | after the close | 1.20 | Yahoo, EarningsWhispers, MarketScreener |
| RJF | Raymond James Financial | before the open | n/a | quarterlyearnings.info only — single source, treat as unconfirmed |

PAYX consensus revenue is $1.60B, +5.2% year on year, with management solutions at $1.2B; it has beaten the consensus in each of the last four quarters (average surprise 1.2%).

### News to watch for the top movers

- CSBR — follow-through after the Ipsen licence. The $880M headline is total potential value, and the market is pricing the upfront, not the milestones.
- VKTX — the obesity-drug competitive set just got a new Chinese-developed entrant under an AbbVie licence. Any Viking pipeline print now competes with it.
- ASTS — the carrier joint venture signed "in principle" and still needs final contracts.
- TGT — a Goldman Sachs downgrade (Neutral to Sell, target $168 to $138) on 10 December plus a year of profit-taking.

### Tomorrow's three things to watch

- PAYX — 107.46 close, 107.96 after-hours — reports before the open on Dec 22; the payroll-processing revenue guide is the tell.
- KBH — 37.70 close, 37.61 after-hours — reports after the close on Dec 22; the homebuilding margin guide is the tell.
- VOYG — 25.19 after-hours last, gap fills at 23.71 — the $160M space-agency lunar-lander award landed after the bell; whether it holds the open is the tell.

## Day's tape

### Market read

Participation read on cron #20's published universe for 2026-12-21 (4,865 rows, 4,833 priced):

| metric | value | basis |
|---|---|---|
| advancers | 2,557 | names closing higher |
| decliners | 2,089 | names closing lower |
| unchanged | 187 | names closing flat |
| median_name_move_pct | +0.10 | median % move of the universe |
| cap_weight_penalty_bp | +68 | SPY +0.56% minus RSP -0.12% |
| liquid_adv_dec_ratio | 1.40 | 1,015 : 727 above the $2B market-cap floor (1,769 names) |

The cap-weighted index gained 68bp more than the equal-weight proxy. That is the day's shape in one number: a mega-cap-led rally in which the median name moved a tenth of a percent and the equal-weight ETF closed red.

### Cap-weight penalty — 5-day history

| session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-12-15 | -1.27 | -1.33 | +6 |
| 2026-12-16 | +1.10 | +0.73 | +37 |
| 2026-12-17 | +3.30 | +1.73 | +157 |
| 2026-12-18 | +1.15 | +1.16 | -2 |
| 2026-12-21 | +0.56 | -0.12 | +68 |

The penalty has been one-sided all month: the only negative print in five sessions is 18 December, and today's +68bp is the second-largest. The market is paying for the largest names.

### Index, ETF and volatility levels

| instrument | close | change | as_of |
|---|---|---|---|
| S&P 500 | 7,349.16 | +0.66% | 2026-12-21 16:43 ET |
| Nasdaq Composite | 25,017.28 | +0.52% | 2026-12-21 17:15 ET |
| Dow Jones Industrial Average | 49,799.83 | +0.45% | 2026-12-21 16:43 ET |
| Nasdaq 100 | 27,897.92 | +0.26% | 2026-12-21 17:15 ET |
| Russell 2000 | 2,695.66 | +0.32% | 2026-12-21 16:32 ET |
| Philadelphia Semiconductor | 10,125.62 | -0.67% | 2026-12-21 17:15 ET |
| SPY | 731.48 | +0.56% | 2026-12-21 |
| QQQ | 677.99 | +0.19% | 2026-12-21 |
| IWM | 267.59 | +0.29% | 2026-12-21 |
| DIA | 497.38 | +0.41% | 2026-12-21 |
| RSP | 214.79 | -0.12% | 2026-12-21 |
| SMH | 465.93 | -0.73% | 2026-12-21 |
| GLD | 331.29 | -0.81% | 2026-12-21 |
| TLT | 79.98 | -0.45% | 2026-12-21 |
| VIX | 17.00 | -2.24% | 2026-12-21 (CBOE close file agrees to the cent) |
| VXN | 22.70 | -3.53% | 2026-12-21 (CBOE close file agrees to the cent) |

Volatility keeps deflating: VIX 17.00 and VXN 22.70, both down for a fourth session, with VXN five points below where it stood on 8 December. Options positioning is not defensive — CBOE's put/call for the 2026-12-21 session was **0.76** total (index 0.87, equity 0.57, ETP 0.87, SPX/SPXW/SPXO 0.97, XSP 1.03), all read from one payload.

### Cross-asset

| instrument | level | change |
|---|---|---|
| US 10-year yield | 5.01% | +3.1bp |
| US dollar index | 106.257 | +0.10% |
| WTI crude | 81.44 | -0.28% |
| Gold future | 3,638.80 | +0.08% |
| Bitcoin | 45,656.09 | +1.49% |

Rates rose with the equity rally, and gold's ETF leg fell 0.81% while the December future was flat to slightly up — the same ETF-versus-futures divergence the contract warns about, so both are published with their own instrument and stamp rather than blended.

### Day's movers

| ticker | close | change | catalyst |
|---|---|---|---|
| CSBR | 13.10 | +94.07% | Ipsen licence via Corellia AI for a novel ADC; $880M total potential value |
| CARS | 16.93 | +31.96% | Capital One to buy it for about $993M cash, $17 a share |
| ASTS | 32.83 | +16.75% | the three-carrier joint venture names it its first satellite partner |
| RBLX | 78.08 | +8.67% | Oppenheimer raises its price target to $84 from $55 on accelerating engagement |
| NET | 398.00 | +6.18% | Microsoft's chief executive calls AI cyber defence a "permanent tax"; 39% revenue growth |
| ANT | — | -4.26% | Senate advanced-chip export-control legislation weighs on the AI complex |
| AMAT | — | -3.20% | same export-control theme; the equipment names sold off |
| AMD | — | -1.54% | same export-control theme |
| TGT | 159.19 | -4.58% | Goldman Sachs downgrade on 10 December plus profit-taking after a 66% 12-month run |
| ELF | 101.29 | -9.39% | consumer-staples and beauty sector weakness, no company-specific setback sourced |
| MARA | 4.57 | -9.33% | broad pullback in bitcoin-linked equities |
| VKTX | 28.03 | -27.72% | AbbVie licenses a Chinese obesity drug instead ($150M upfront, up to $2.05B) |

The Senate passed sweeping advanced-chip export-control legislation on Sunday. The market shrugged it off at the index level, but the semiconductor complex did not: SMH -0.73%, AMAT -3.20%, AMD -1.54%, while the large software names rallied hard. That is the cap-weight penalty showing up inside the sector tables.

### Watchlist EOD review

| ticker | close | change | day range | volume vs average | after-hours print |
|---|---|---|---|---|---|
| AAPL | 342.01 | +1.24% | 336.11 - 342.59 | 0.82x | 342.50, +0.14% |
| MSFT | 458.76 | +1.48% | 458.32 - 465.74 | 0.95x | 460.40, +0.36% |
| NVDA | 141.44 | +0.16% | 140.19 - 145.93 | 0.66x | 141.09, -0.25% |
| GOOGL | 290.16 | +2.72% | 288.48 - 296.69 | 1.02x | 290.71, +0.19% |
| AMZN | 269.62 | +1.97% | 267.03 - 270.20 | 0.94x | 269.11, -0.19% |
| IWM | 267.59 | +0.29% | 265.83 - 268.35 | 0.85x | 267.61, +0.01% |
| GLD | 331.29 | -0.81% | 330.81 - 332.97 | 0.84x | 331.08, -0.06% |
| TLT | 79.98 | -0.45% | 79.81 - 80.09 | 0.81x | 79.96, -0.02% |

Volume was light across the whole watchlist — nothing printed more than its average, and NVIDIA traded at 0.66x its 10-session norm. A fourth-day rally on shrinking volume is a thinner rally than the index-level print suggests. Alphabet was the only watchlist name with a normal volume day, and it was also the best.

## Sector rotation

Cap-weighted sector returns, one row per share class, on cron #20's GICS sector labels. 4,336 names carry a market cap; the 368 names without a sector label are excluded as a bucket, and the 161 names without a cap are excluded from every cap-weighted column.

Top three:

| sector | cap-weighted % | median % | sector ETF | ETF % | gap |
|---|---|---|---|---|---|
| Communication Services | +2.06% | +0.92% | XLC | +1.42% | +0.64pp |
| Energy | +1.30% | +0.87% | XLE | +1.51% | -0.21pp |
| Materials | +0.66% | +0.68% | XLB | +0.60% | +0.06pp |

Bottom three:

| sector | cap-weighted % | median % | sector ETF | ETF % | gap |
|---|---|---|---|---|---|
| Real Estate | +0.32% | +0.32% | XLRE | +0.15% | +0.17pp |
| Information Technology | +0.24% | -0.30% | XLK | +0.34% | -0.10pp |
| Consumer Staples | -0.81% | -0.53% | XLP | -1.12% | +0.31pp |

**The Communication Services gap is one name.** Alphabet contributed +1.31pp of the sector's +2.06% on a $3.55T cap; ex-Alphabet the sector printed **+1.45%** against XLC's +1.42%, a gap of 0.03pp. The published +2.06% is an Alphabet number wearing a sector label.

**The Information Technology line is an Anthropic number wearing a sector label.** Anthropic's -4.26% on a $1.96T cap subtracts 0.31pp; ex-Anthropic the sector is +0.59% against XLK's +0.34%. The median Information Technology name fell 0.30% while the cap-weighted sector rose 0.24% — the widest internal split on the board.

Middle of the table: Financials +0.50%, Health Care +0.44%, Industrials +0.36%. Every cap-weighted sector return sits inside the +/-20% sanity band.

## After-hours movers

Extended-hours screen from the TradingView scanner (US stocks and funds, market cap above $1B, after-hours volume above 50,000 shares), snapshot as of the fire at about 22:35 ET. Every row carries its levels; gap_fill_level is the prior close when the after-hours session traded through it, otherwise the after-hours midpoint.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| VOYG | 23.71 | 25.19 | 25.86 | 23.68 | 300379 | +6.24% | 9.19% | 23.71 |
| APAM | 31.07 | 32.71 | 32.71 | 31.07 | 206783 | +5.28% | 5.28% | 31.07 |
| IAM | 23.56 | 24.80 | 24.89 | 23.1993 | 102458 | +5.26% | 7.18% | 23.56 |
| ERAS | 18.95 | 19.84 | 19.84 | 18.95 | 704294 | +4.70% | 4.70% | 18.95 |
| NP | 29.99 | 31.00 | 31.00 | 29.99 | 257553 | +3.37% | 3.37% | 29.99 |
| WBTN | 9.60 | 9.01 | 9.60 | 8.99 | 78262 | -6.15% | 6.35% | 9.60 |
| CSTM | 21.48 | 20.5415 | 21.48 | 20.5415 | 267592 | -4.37% | 4.37% | 21.48 |
| PATK | 78.31 | 75.75 | 78.31 | 75.75 | 58325 | -3.27% | 3.27% | 78.31 |
| PRU | 108.96 | 106.3483 | 108.96 | 106.3483 | 489676 | -2.40% | 2.40% | 108.96 |
| SQM | 49.28 | 48.10 | 50.00 | 48.10 | 75996 | -2.39% | 3.86% | 49.28 |

Every row passes the identity check: postmarket_change equals (postmarket_close minus close) divided by close, to the cent. PRU and SQM last printed at their after-hours low.

**The table is not the whole after-hours tape.** Below the screen's floors, Fold Holdings printed +35.72%, Valion Bio +31.03% and PepGen +23.29% on penny-scale caps. And the vendors disagree at the top: at 18:30 ET WiseView had Regions Financial +7.47%, Travelers +7.30% and International Paper -4.26%, while the scanner's 22:35 ET snapshot has those names flat (Regions +0.12%, International Paper +0.33%, Travelers -0.81%). The scanner's print is the one published above; the earlier prints are named here so the reader knows the session's leaderboard is not what the table shows.

## After-hours earnings reactions

**No S&P 500 company reported after the close on Monday.** The after-hours tape was news and thin liquidity, not earnings. A Worldline sweep puts the biggest after-hours gainers at PepGen +23.3%, Cullinan Therapeutics +15.1% and Voyager Technologies +6.2% at 20:00 ET, which is consistent with the scanner's VOYG +6.24%.

Two names worth carrying into tomorrow:

- **VOYG** — won a $160M NASA award tied to the Moon Base programme, funding a second infrastructure-class lunar lander mission of about 650kg. It closed +3.45% and traded +6.24% after hours.
- **CSBR** — gave back 4.36% of its +94.07% session in the after-hours book (12.53 against a 13.10 close), so the licence is being trimmed rather than extended.

## Open research queue

1. **Is the +68bp cap-weight penalty a two-name story, and what would it take to broaden?** Why the equal-weight proxy fell while the index rose for a fourth session — and whether Alphabet and Anthropic alone explain it. Resolved by: the ex-mega-cap contribution table for Communication Services and Information Technology, and the RSP/SPY ratio path over the next five sessions.
2. **What caused the 18:30 ET spike in the regional insurers, and why had it faded by 22:35?** Regions Financial +7.47% and Travelers +7.30% at 18:30 ET against a flat 22:35 ET snapshot is either a news print that stopped mattering or a thin-book artefact. Resolved by: an after-hours tape and NBBO history for those names across the 18:00-23:00 ET window.
3. **Is the March-2027 futures basis compressing on a roll or on real selling?** The basis to the cash close moved from 1.55% to 0.99% between the December and March contracts. Resolved by: a roll-adjusted basis series for the front contract over five sessions, so the roll and the genuine move can be separated.

## Source health

| source | query | status |
|---|---|---|
| MCP bridge market-recap get_quotes | indices, ETFs, futures, watchlist, sector ETFs, movers | ok - 16/16, 19/19, 5/5, 33/33 symbols found, all as_of 2026-12-21 |
| MCP bridge market-recap price_history | SPY, RSP, VIX, VXN, GSPC, NDX, SOX, RUT, IWM, GLD, TLT | ok - 10 sessions through 2026-12-21 |
| MCP bridge market-recap market_snapshot | cross-asset and Asia | degraded - no Kospi, and no per-instrument as_of for the Asia leg (snapshot-level stamp only) |
| MCP bridge futures leg | ES=F, NQ=F, YM=F, RTY=F, ZN=F | degraded - front month rolled Dec-2026 to Mar-2027, so the prior settle is a different contract from tonight's quote |
| TradingView scanner (extended hours) | america/scan, postmarket columns | degraded - 22:35 ET snapshot omits the largest S&P after-hours prints other vendors showed at 18:30 ET, and its floors hide the sub-$1B leaderboard |
| TradingView scanner (watchlist, named pulls) | in_range name lists | ok - 8/8 and 17/17 names returned |
| cron #20 us-eod CSV | karizaco/minimax-cloud-outputs, us-eod/2026-12-21.csv | ok - 4,865 rows, 4,833 priced |
| CBOE daily statistics | cboe.com/us/options/market_statistics/daily | ok - selectedDate 2026-12-21, total put/call 0.76 with components from the same payload |
| CBOE dated close files | VIX_History.csv, VXN_History.csv | ok - 2026-12-21 closes 17.000000 and 22.700000, matching the bridge to the cent |
| CBOE page anomaly | same page, prevTradingDay field | noted - prevTradingDay reads 2026-12-21, the same date as selectedDate, so no prior-session comparison is available |
| refs/watchlist.yaml | minimax-cloud-outputs | ok - 8 names |
| MCP availability probe | probe_mcp.py | ok - catalog_ok total=178 finance_tools=0; no financial MCP registered on this runtime |

## Method notes

- Universe: cron #20's published 2026-12-21 EOD file, 4,865 rows of which 4,833 carry a price. All participation metrics use this one population. The liquid set is names above a $2B market cap (1,769 names).
- Cap-weighted sectors: one row per cap_source_symbol, EX_DISTRIBUTION rows dropped (41), CAP_CARRIED carrier rows dropped in favour of the primary listing that carries that class's own move (286 flagged), NO_CAP rows excluded from every cap-weighted column and from the denominator (161), and the NO_SECTOR bucket excluded (368). 4,336 names remain. Every published cap-weighted sector return is inside +/-20%.
- RSP's change is taken from price_history, not from the quote row: the quote row carried a stale previous close of 214.233 and printed +0.26%, while the dated history gives a 215.04 prior close and -0.12%. Same source, two readings; the dated one is published.
- VIX and VXN are read from price_history and cross-checked against CBOE's dated close files; both agree to the cent. The quote rows for both carried the correct session date this time.
- Put/call ratios are from a single CBOE payload (total 0.76, index 0.87, ETP 0.87, equity 0.57, VIX 0.34, SPX group 0.97, XSP 1.03), so the split is internally consistent and published with its session date.
- The after-hours table is the scanner's 22:35 ET snapshot; prices keep moving after the fire and every print is a snapshot against the settled 16:00 ET close.
- Futures change is published against both the prior settle and the cash close. Because the front contract rolled, the cash-close comparison carries a fair-value basis and the settle comparison is the one that describes tonight's move.
- The Asia leg is live and stamped; the Kospi level is published as n/a from the source of record because the bridge does not carry it, with the change attributed to the live blog that does.
- This brief is read-only research. No trades are placed or recommended.
