---
date: 2026-12-02
cron: 23-agentic-post-market-brief
contract: postmkt-artifact-v2
fire_time_et: 22:30
snapshot_et: 20:00-20:30 (after-hours tape) / 15:05-15:35 (reconstruction stamp, 3 Dec)
session: 469875919609984
scheduled_at_ms: 1796268600692
status: ok
reconstruction: true — the fire was scheduled for 22:30 ET on 2026-12-02 and executed ~16.6h late, at ~15:05 ET on 2026-12-03, with the next cash session already in progress
source: cron #20 us-eod/2026-12-02.csv; MCP bridge market-recap (price_history, get_quotes); TradingView scanner (caps, venues); Yahoo Finance 1m intraday (after-hours prints); CBOE daily statistics + CBOE dated index history; stocksetups.com after-hours roster; Nasdaq/Digrin/RTTNews earnings calendars; CNBC, Reuters, Investing.com, AP
primary_source: MCP bridge market-recap price_history (dated session closes, 2026-12-02 rows)
universe: cron #20 us-eod/2026-12-02.csv — 4,895 rows, 4,854 priced; cap-weighted sector base 4,333 names
degraded_sources: 3
---

# Post-market brief — Wednesday, 2 December 2026

## TL;DR

The headline was flat and the tape underneath was broad: the S&P 500 gave up 0.04% and the Nasdaq 0.45%, yet median_name_move_pct was +0.19% with 2,654 advancers against 2,030 decliners, and cap_weight_penalty_bp was -50 (SPY -0.03% against RSP +0.47%) — the equal-weighted index beat the cap-weighted one for the first time in five sessions. liquid_adv_dec_ratio was 1.56 in the $2B+ set (1,075 advancers versus 688 decliners). The damage was concentrated in the artificial-intelligence complex, which shed roughly $320bn: the Philadelphia Semiconductor Index fell 2.59% and NVDA lost 3.19% on a Department of Justice subpoena. Health Care (+1.82% cap-weighted) and Utilities (+1.38%) carried the index, with defensive bid visible in the volatility indices (VIX 18.38, VXN 26.46). After hours, C3.ai fell 18.3% after withdrawing full-year guidance, Salesforce fell 10.7% on a soft fourth-quarter guide, Netskope rose 11.9% on a revenue beat, and gold futures sit 2.95% above the 2 December settle — that last leg is the setup for Thursday, not the tape.

## Tomorrow's setup — Thursday, 3 December 2026

### Futures and the overnight setup

The overnight this brief was written to publish — the 22:30 ET print of 2 December — is no longer retrievable from a live quote feed, because this run executed mid-session on 3 December. What follows is the overnight reconstructed from the Globex session that opened at 18:00 ET on 2 December, plus the live mark at the reconstruction stamp (~15:05 ET on 3 December). Both denominators are published, because they answer different questions: the prior settle says what the futures did overnight, the cash close says whether the overnight extended the cash session's move.

| instrument | 2 Dec settle | 2 Dec cash close | 18:00 ET open (3 Dec session) | live 3 Dec ~15:05 ET | vs settle | vs cash close |
|---|---|---|---|---|---|---|
| ES=F (E-mini S&P) | 7,414.75 | 7,401.26 (^GSPC) | 7,405.75 | 7,404.75 | -0.13% | +0.05% |
| NQ=F (Nasdaq 100) | 27,415.00 | 27,367.56 (^NDX) | 27,373.50 | 27,603.50 | +0.69% | +0.86% |
| YM=F (Dow) | 51,331.00 | 51,257.32 (^DJI) | 51,190.00 | 51,205.00 | -0.25% | -0.10% |
| RTY=F (Russell 2000) | 2,785.50 | 2,781.24 (^RUT) | 2,783.00 | 2,777.50 | -0.29% | -0.13% |
| ZN=F (10-year) | 105.6563 | — | 105.5781 | 105.5625 | -0.09% | — |
| GC=F (gold, Feb) | 3,679.50 | 335.41 (GLD) | 3,687.10 | 3,787.90 | +2.95% | — |
| CL=F (WTI, Jan) | 86.99 | — | 87.44 | 84.25 | -3.15% | — |
| DX-Y.NYB (dollar) | 104.84 | — | 104.842 | 104.999 | +0.16% | — |

Read the first row twice. Against its own prior settle, the E-mini was -0.13% overnight; against the 2 December cash close of 7,401.26 it was +0.05%, i.e. flat. The difference is a basis that narrowed by roughly nine points between the 17:00 ET settle and the 18:00 ET reopen — the futures did not extend the cash session's move, they gave back the settle premium. The live 3 December session then swung the Globex range from 7,315.50 to 7,432.00, so the overnight leg was the calmer half of it.

Gold is the live story and it is a two-instrument story. The February future is +2.95% above the 2 December settle at 3,787.90, while GLD, the ETF, closed 335.41 (+1.45% on 2 December) and its own thin after-hours book printed only 333.32, -0.62% against its close. The ETF's extended-hours book simply did not follow the future, which trades continuously; treat the future as the signal and the ETF print as the session leg, and do not call either one wrong.

The Asia cash leg for the 3 December session, each stamped as read: the Nikkei 225 closed 61,609.90, +1.61% (bridge as_of 2026-12-03T06:45:03Z, after the 15:00 JST close), and the KOSPI 5,518.27, +3.17% (bridge as_of 2026-12-03T11:05:40Z, after the 15:30 KST close). Both legs were firm, and neither matched the flat US cash close — the divergence between a bid Asia and a quiet New York afternoon is the setup.

### Economic calendar

Seven US releases are scheduled for Thursday, 3 December, from the agencies' own calendars; the two vendors consulted agree on the list and the times.

| time (ET) | release | period | prior |
|---|---|---|---|
| 07:30 | Challenger job cuts | Nov 2026 | — |
| 08:30 | Initial jobless claims | week ending 28 Nov | 189,000 |
| 08:30 | Continuing claims | week ending 21 Nov | 2.00m |
| 09:45 | S&P Global US services PMI (final) | Nov 2026 | 56.1 |
| 10:00 | ISM services PMI (high impact) | Nov 2026 | 54.5 |
| 10:00 | Factory orders | Oct 2026 | +1.8% |
| 10:30 | EIA natural gas inventories | week ending 27 Nov | — |
| 16:30 | Fed balance sheet (H.4.1) | — | — |

The 08:30 claims print and the 10:00 ISM services number are the two that matter for Thursday: the 2 December session's firmer Treasury bids and the 76,000 ADP private-payroll print for November are the reason the rates complex is the swing factor in the front of the curve. Because this artifact was produced after those releases, the schedule and priors are published as they stood at the 2 December close and the actuals are not backfilled.

### Earnings calendar

Published as the intersection of two or more vendors, because the vendors disagree on the count. Nasdaq's calendar carries 48 names for 3 December, Digrin 50, and askthedate 44 — the disagreements are mostly in the pre-market bucket, where askthedate lists names such as BIGGQ, PLCEQ and RQHTF that neither Nasdaq nor Digrin carries. The roster below is the intersection of Nasdaq and Digrin, with RTTNews as a third confirmation where it appears.

Before the open (Nasdaq ∩ Digrin, RTTNews where present):

| ticker | company | cap | consensus EPS (Nasdaq / Digrin) |
|---|---|---|---|
| KR | Kroger | $39.5bn | 1.16 / 1.20 |
| DG | Dollar General | $29.4bn | 1.41 / 1.46 |
| HRL | Hormel Foods | $12.1bn | 0.38 / 0.38 |
| VSXY | Victoria's Secret | $7.7bn | 0.05 / 0.01 |
| SAIC | Science Applications International | $6.3bn | 2.33 / 2.40 |
| CSIQ | Canadian Solar | $0.4bn | (1.05) / (0.85) |
| GCO | Genesco | $0.3bn | 0.88 / 0.97 |
| LE | Lands' End | $0.3bn | 0.09 / 0.09 |
| MNY | MoneyHero | $0.02bn | 0.00 / (0.02) |

After the close (Nasdaq ∩ Digrin):

| ticker | company | cap | consensus EPS (Nasdaq / Digrin) |
|---|---|---|---|
| VEEV | Veeva Systems | $44.1bn | 1.68 / 2.39 |
| IOT | Samsara | $24.2bn | 0.03 / 0.19 |
| ULTA | Ulta Beauty | $27.8bn | 5.71 / 5.79 |
| GWRE | Guidewire Software | $12.6bn | 0.36 / 0.76 |
| DOCU | DocuSign | $15.2bn | 0.53 / 1.20 |
| S | SentinelOne | $8.8bn | (0.11) / 0.09 |
| TTAN | ServiceTitan | $7.6bn | (0.20) / 0.27 |
| PATH | UiPath | $6.2bn | 0.10 / 0.20 |
| AGX | Argan | $4.5bn | 3.39 / 3.19 |
| IDT | IDT Corp | $1.8bn | 0.94 / 1.04 |
| PD | PagerDuty | $1.2bn | 0.19 / 0.37 |
| SWBI | Smith & Wesson Brands | $0.9bn | — / 0.00 |

Only ULTA, HRL, LE, MNY and the pair of roughly-equal estimates are consensus-stable. Where the two vendors disagree by more than a quarter (VEEV, IOT, GWRE, DOCU), the street number itself is the uncertainty, and the print against it is the information.

### News to watch for the top movers

The three largest moves of the session among names above $2bn:

- MDB -19.38% (close 270.90) — MongoDB beat on every headline line and raised the full-year outlook, and the stock still fell about 17%: Atlas added its fewest customers in two years and growth is set to slow. The guide was the problem, not the quarter.
- M -15.44% (close 20.97) — Macy's raised comparable sales growth to 1.2-1.6%, raised net sales to $21.725-21.825bn and raised adjusted EPS to $2.20-2.35, and the stock fell 15% because the raised guide underwhelmed.
- DNTH -9.49% (close 89.00) — Dianthus sold off on Argenx's Phase 3 data in multifocal motor neuropathy raising the competitive bar for claseprubart; Roth Capital called the selloff a buying opportunity.

And the tape's larger story: NVDA -3.19% on a Department of Justice subpoena and post-testimony pressure, roughly $120bn of its own market cap, with the chip complex down about $320bn and SNDK -4.05% with no company-specific news at all — a three-day rebound in the AI names simply ran out of steam after a 208% year-to-date gain.

### Tomorrow's three things to watch

- VEEV — 272.20 prior close — reports after the close; consensus EPS is split 1.68 (Nasdaq) against 2.39 (Digrin), so the print against the street is the tell.
- ULTA — 649.20 prior close — reports after the close; consensus 5.71-5.79 on about 3.1bn revenue, and the holiday-quarter comp is the tell.
- SAIC — 150.00 prior close — reports before the open; consensus 2.33-2.40 on about 1.9bn revenue, and backlog conversion is the tell.

## Day's tape

### Market read

One population throughout: the cron #20 universe of 4,895 rows, of which 4,854 are priced. The liquid set is the 1,790 names with a market cap of $2bn or more.

| metric | value | how it was computed |
|---|---|---|
| advancers | 2,654 | names closing higher in the 4,854-name priced universe |
| decliners | 2,030 | names closing lower in the same universe |
| unchanged | 170 | names closing flat in the same universe |
| median_name_move_pct | +0.19% | median of change_pct across all 4,854 priced names |
| cap_weight_penalty_bp | -50 | SPY -0.026% less RSP +0.471%, in basis points |
| liquid_adv_dec_ratio | 1.56 | 1,075 advancers against 688 decliners, market cap at or above $2bn |

The sign is the story: a negative cap_weight_penalty_bp means the equal-weighted index outperformed, and with 2,654 advancers against 2,030 decliners and a positive median, 2 December was a broadening session — the index level hides the participation. It also means the move was funded from somewhere specific, because the biggest weight in the market was falling.

### Cap-weight penalty — 5-day history

| session | SPY % | RSP % | cap_weight_penalty_bp |
|---|---|---|---|
| 2026-11-25 | -0.289 | +0.832 | -112 |
| 2026-11-27 | +1.621 | +1.224 | +40 |
| 2026-11-30 | +0.632 | -0.311 | +94 |
| 2026-12-01 | +0.836 | +0.409 | +43 |
| 2026-12-02 | -0.026 | +0.471 | -50 |

Four narrow, cap-led sessions and then a flip. The -112bp reading on 25 November shows the metric has already flipped once inside this window, so the -50bp is a return to a regime rather than a new one — which is exactly why the open research queue asks whether it survives.

### Index, ETF and volatility levels

| index / ETF | 2 Dec close | day % | day range |
|---|---|---|---|
| S&P 500 (^GSPC) | 7,401.26 | -0.04% | 7,345.47-7,421.78 |
| Nasdaq Composite (^IXIC) | 24,689.01 | -0.45% | 24,506.62-24,865.43 |
| Nasdaq 100 (^NDX) | 27,367.56 | -0.57% | — |
| Dow Jones (^DJI) | 51,257.32 | +0.63% | 50,736.04-51,166.55 |
| Russell 2000 (^RUT) | 2,781.24 | +0.55% | 2,750.11-2,781.13 |
| PHLX Semiconductor (^SOX) | 9,626.80 | -2.59% | — |
| SPY | 738.86 | -0.03% | 736.75-741.32 |
| QQQ | 666.26 | -0.56% | 662.01-669.61 |
| IWM | 276.97 | +0.53% | 274.75-277.78 |
| DIA | 512.61 | +0.68% | — |
| RSP | 219.62 | +0.47% | — |
| SMH | 455.42 | -2.51% | — |
| GLD | 335.41 | +1.45% | 333.13-336.17 |
| TLT | 79.80 | -0.10% | 79.65-79.99 |
| VIX | 18.38 | -4.57% | 18.19-19.93 |
| VXN | 26.46 | -2.94% | 26.14-28.54 |

The volatility indices are read from the dated history rows and cross-checked against Cboe's own dated close file: both carry a 2 December close of 18.38 and 26.46 respectively, agreeing to the cent. The live quote rows for these two symbols were not used — they are the kind of row that can carry the prior session's close while every other row in the same call is current.

### Cross-asset

- Gold (GC=F, February): settled 3,679.50, +1.43% on the session; the ETF's +1.45% confirmed the leg.
- Crude (CL=F, January): settled 86.99, +0.67%, after +4.87% the previous day.
- 10-year Treasury (ZN=F, March): settled 105.6563, -0.16%, with TLT -0.10% — rates were not the story of the equity session.
- Dollar (DX-Y.NYB): 104.84, +0.12%.
- ADP private payrolls for November came in at 76,000, and Treasury yields climbed into the close; that is the rates-side catalyst in the day's tape.

### Day's movers

Among names above $2bn, the session's extremes:

| ticker | close | day % | sector |
|---|---|---|---|
| MDB | 270.90 | -19.38% | Information Technology |
| M | 20.97 | -15.44% | Consumer Discretionary |
| DNTH | 89.00 | -9.49% | Health Care |
| ARE | 40.16 | -8.64% | Real Estate |
| SWKS | 77.30 | -8.36% | Information Technology |
| ALAB | 207.50 | -8.31% | Information Technology |
| SMMT | 27.69 | +17.93% | Health Care |
| NWL | 6.90 | +17.75% | Consumer Discretionary |
| INFQ | 9.18 | +13.83% | Information Technology |
| GTLB | 53.71 | +12.91% | Information Technology |
| QNT | 43.99 | +12.19% | Information Technology |

Below $2bn the extremes were far larger: VGAS +209.40% to 3.09 and BFRG +59.07% to 3.42 on the upside, AMOD -73.42% to 0.1127 and INV -61.23% to 0.0509 on the downside. They are in the artifact file's universe, not in this table.

### Watchlist EOD review

Published watchlist, fetched at run time from the outputs repository (refs/watchlist.yaml, eight names, updated 2026-11-06). Prices are the settled 16:00 ET close from the dated history rows; the after-hours print is the last 20:00 ET print.

| ticker | close | day % | day range | volume vs average | after-hours print |
|---|---|---|---|---|---|
| AAPL | 350.95 | -0.07% | 349.50-352.30 | 0.65x | 351.06 (-0.06%) |
| MSFT | 476.54 | +0.23% | 468.10-478.20 | 0.81x | 473.40 (-0.66%) |
| NVDA | 151.70 | -3.19% | 149.20-153.40 | 0.72x | 150.42 (-0.84%) |
| GOOGL | 291.63 | -2.78% | 290.80-299.90 | 0.85x | 290.49 (-0.39%) |
| AMZN | 262.47 | -0.00% | 260.90-267.00 | 1.14x | 261.50 (-0.37%) |
| IWM | 276.97 | +0.53% | 274.75-277.78 | n/a | 276.24 (-0.26%) |
| GLD | 335.41 | +1.45% | 333.13-336.17 | n/a | 333.32 (-0.62%) |
| TLT | 79.80 | -0.10% | 79.65-79.99 | n/a | 80.10 (+0.38%) |

Nothing on the watchlist printed a durable after-hours move. The one line that matters for the tape is NVDA: -3.19% on the day, -0.84% more after hours, and the whole semiconductor complex was the source of funds for the day's broadening.

## Sector rotation

Cap-weighted returns are computed on one row per share-class group (the class carrying its own move is kept, the parent-cap carrier row is dropped), with distribution-excluded and no-cap rows removed from the cap-weighted base; the median is the median name move inside the sector.

| sector | cap-weighted % | median % | names | sector ETF (2 Dec) | gap |
|---|---|---|---|---|---|
| Health Care | +1.815 | +1.894 | 835 | XLV +1.69% | +0.13pp |
| Utilities | +1.378 | +0.927 | 79 | XLU +1.39% | -0.01pp |
| Consumer Staples | +0.902 | +0.829 | 147 | XLP +1.27% | -0.37pp |
| Communication Services | -1.356 | +0.408 | 159 | XLC -0.29% | -1.07pp |
| Information Technology | -0.730 | +0.065 | 504 | XLK -0.89% | +0.16pp |
| Consumer Discretionary | -0.049 | -0.445 | 387 | XLY -0.04% | -0.01pp |

### Where the gap comes from

Communication Services is the one row that needs the constituent named, because a -1.07pp gap against the ETF is a concentration effect rather than a rotation. Alphabet (GOOGL, $3.57tn cap) fell 2.80% and contributed -1.43pp of the sector's -1.356% cap-weighted return; the sector excluding GOOGL printed +0.16%, which is 0.45pp above the XLC ETF's -0.29%. The cap-weighted column for that sector inherits the concentration, and it should be read as a GOOGL line, not as a communication-services tape. The medians tell the same story from the other side: Communication Services' median name was +0.41% while its cap-weighted return was -1.36%.

Information Technology has no such gap (+0.16pp against XLK's -0.89%), so the -0.730% there is a genuine sector move — and it is an artificial-intelligence move: NVDA (-3.19%, $3.67tn cap), MU (-1.65%) and SNDK (-4.05%) against a flat AAPL (-0.07%) and a green MSFT (+0.21%).

## After-hours movers

Levels are the final after-hours prints of the 2 December session (16:00-20:00 ET). The prior close is the settled 16:00 ET close; the gap fill level follows the published rule — the prior close when the after-hours session traded through it, otherwise the midpoint of the after-hours range.

| ticker | prior_close | ah_last | ah_high | ah_low | ah_volume | gap_pct | ah_range_pct | gap_fill_level |
|---|---|---|---|---|---|---|---|---|
| AI | 10.97 | 8.96 | 11.07 | 8.72 | 6,860,000 | -18.32% | 21.42% | 10.97 |
| NTSK | 28.32 | 31.68 | 32.08 | 28.10 | 14,060,000 | +11.87% | 14.05% | 28.32 |
| CRM | 192.37 | 171.79 | 192.96 | 165.94 | 15,040,000 | -10.70% | 14.05% | 192.37 |
| AEO | 21.01 | 18.81 | 21.56 | 18.12 | 11,710,000 | -10.47% | 16.37% | 21.01 |
| SNOW | 298.75 | 320.60 | 332.73 | 295.97 | 10,890,000 | +7.32% | 12.31% | 298.75 |
| FIVE | 207.26 | 220.30 | 229.00 | 203.00 | 2,960,000 | +6.29% | 12.55% | 207.26 |
| NOW | 90.04 | 88.07 | 90.04 | 87.33 | 16,060,000 | -2.19% | 3.01% | 90.04 |

Seven names, not ten: the screen's $1bn market-cap floor is the reason, and it is stated in the source health section below. Every row's after-hours session traded back through its prior close, so every gap_fill_level is the prior close itself — including NOW, which reached 90.04 exactly at the high.

### What the floor hides

The roster vendor's full 2 December after-hours board carried larger moves below the $1bn floor, and they are published here so the table above is not mistaken for the whole tape: LBGJ +51.38%, ISPC +42.86% and SXTP +20.82% on the upside, EZGO -22.26% and CRMG -21.66% on the downside, with MKDW -12.12% and JEM -16.60% behind them. Those percentages are the vendor's 17:56 ET stamp; the table above is the final 20:00 ET print, and the two differ where the tape kept moving. The same roster carried several leveraged exchange-traded products — a 2x long Snowflake product, a 2x long Salesforce product and a range of single-stock and index products — which are excluded here because a leveraged product's print is not a stock mover. One name is excluded for a different reason: NXPI showed -5.08% at the 17:56 ET stamp but was +0.02% at the final print on a book of eleven one-minute prints with a 254.99 low, so its row would have described a print that had already been repaired.

## After-hours earnings reactions

- AI (C3.ai) -18.32% — withdrew its fiscal 2027 guidance as it shifts to the new C3 Code business model; Q2 revenue was $53.2m against a $53.1m estimate but 29% below a year earlier, subscription revenue fell 27.8% to $50.7m, and the adjusted loss of $0.17 was narrower than the $0.21 expected. It will guide only from Q3, with Q3 revenue of $47m-57m.
- NTSK (Netskope) +11.87% — Q3 fiscal 2027 revenue of $233.3m against a $228.2m estimate and an adjusted loss of $0.01 against $0.03 expected, with a strong guide.
- CRM (Salesforce) -10.70% — Q3 non-GAAP EPS of $4.14 beat the $3.45 consensus and revenue of $11.6bn beat $11.46bn, but the Q4 guide of $3.39-3.41 missed the $3.55 estimate on revenue of $12.14-12.29bn. The quarter was not the problem; the guide was, and the stock was already down 1.09% in the regular session before the print.
- SNOW (Snowflake) +7.32% — Q3 revenue of $1.74bn against $1.65bn expected, up 43% year on year, adjusted EPS of $0.57 against $0.60 expected, and the fiscal 2027 adjusted operating margin guide raised to 15% from 14.5%. It was +10% at the 16:30 ET print (CNBC) and had faded to +7.32% by 20:00 ET from a 332.73 high.
- AEO (American Eagle) -10.47% — missed third-quarter sales estimates, with soft denim demand at the namesake brand overshadowing an upbeat holiday-quarter forecast.
- FIVE (Five Below) +6.29% — Q3 EPS of $1.55 beat the $1.16 estimate by $0.39 and revenue of $1.3bn topped the $1.23bn estimate.

## Open research queue

1. Is the broadening durable, or was it just the chip complex paying for everything else? The -50bp cap_weight_penalty_bp reading was the first negative one in five sessions, and it landed on the day the AI names sold off hardest. What would resolve it: whether the equal-weighted bid survives a session in which the semiconductor complex is flat — if the penalty flips back positive on a quiet tape, then 2 December was rotation, not breadth.
2. Was GOOGL's 2.80% decline idiosyncratic or the first move of a mega-cap de-rating? Communication Services' cap-weighted return was -1.356% only because of that one $3.57tn name, and the DOJ subpoena that hit the chip complex could migrate. What would resolve it: GOOGL's follow-through into the 3 December session, where it was holding -0.19% in the first two hours while the rest of the tape was down — a relative hold would argue idiosyncratic, a continued bleed would not.
3. Which gold number is the signal: the future or the ETF? The February future is +2.95% above the 2 December settle while GLD's after-hours book printed -0.62% against its own close. What would resolve it: the GLD official close for 3 December against the future's settlement and the fund's net asset value — if the ETF closes far from the future, then the ETF's published close and its overnight signal are different objects and a gold-ETF trade is not a gold trade.

## Source health

| source | query | status |
|---|---|---|
| MCP bridge market-recap price_history | SPY, RSP, indices, ETFs, futures, sector ETFs, AH names; 2026-11-20 to 2026-12-03 | ok — dated session rows; source of record for every 2 December close and return |
| MCP bridge market-recap get_quotes | indices, futures, sector ETFs and representatives | ok, but the rows carry the LIVE 3 December tape (as_of 2026-12-03T20:07Z to T20:13Z); used only for the reconstruction stamp and never as a 2 December close |
| Cboe daily statistics page | https://www.cboe.com/us/options/market_statistics/daily/ | ok — selectedDate 2026-12-02, prevTradingDay 2026-12-02; total put/call 0.81, index 1.00, ETP 0.88, equity 0.55, VIX 0.81, SPX+SPXW+SPXO 1.04, XSP 0.98, all from the one payload |
| Cboe dated index history | https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv and VXN_History.csv | ok — 2 December closes 18.38 and 26.46, matching the bridge to the cent |
| cron #20 universe | us-eod/2026-12-02.csv, 1,132,887 bytes, 4,895 rows | ok — published before the fire; no substitute universe was needed |
| TradingView scanner — extended-hours screen | POST scanner.tradingview.com/america/scan, postmarket_* columns, both directions | FAILED:totalCount 0 — the scanner clears the after-hours session once the next regular session opens, and this run landed mid-session on 3 December. The after-hours tape was rebuilt from Yahoo 1-minute bars plus a roster vendor |
| TradingView scanner — caps, venues, universe check | named pull for 40 symbols | ok — caps and venues used for the screen floor and the venue check; every published row is NASDAQ or NYSE, no over-the-counter line included |
| Yahoo Finance chart API, 1-minute bars | 2026-12-02 16:00-20:00 ET, includePrePost=true | ok — the final after-hours prints; the pre/post volume fields are empty for most names, so after-hours volume comes from the roster vendor instead |
| stocksetups.com after-hours movers roster | Dec 2 board, 5:56 PM ET snapshot | ok — the roster; its percentages are an earlier stamp than the final print (SNOW +7.59% against +7.32%; NXPI -5.08% against +0.02%) and it mixes in leveraged exchange-traded products, which were excluded |
| Nasdaq earnings calendar | api.nasdaq.com/api/calendar/earnings?date=2026-12-03 | ok — 48 names |
| Digrin earnings calendar | digrin.com/stocks/earnings_calendar | ok — 50 reports, 12 before open and 14 after close |
| RTTNews earnings calendar | rttnews.com earnings calendar | ok — confirms KR, DG, GCO, CM and DOO |
| askthedate earnings calendar | askthedate.com Dec 3 calendar | ok — 44 names, disagreeing on the pre-market bucket |
| Web search — catalysts | CRM, SNOW, NTSK, C3.ai, MDB, M, AEO, FIVE, DNTH, NVDA, SNDK, KR | ok — CNBC, Reuters, Investing.com, AP, Business Insider, Motley Fool |
| MCP availability probe | probe_mcp.py | ok — catalog_ok total=138 finance_tools=0; the bridge is the only finance path in this runtime |
| Published watchlist | refs/watchlist.yaml on the outputs repository | ok — eight names, updated 2026-11-06 |

## Method notes

- This artifact is a reconstruction. The routine was scheduled for 22:30 ET on 2 December 2026 (scheduled_at_ms 1796268600692) and this run executed at approximately 15:05-15:35 ET on 3 December, about 16.6 hours late, with the 3 December cash session already in progress. Everything dated 2 December is the settled session; everything stamped 3 December is live.
- Two consequences follow, and both are counted in degraded_sources. First, the 22:30 ET after-hours print this brief was written to publish is not retrievable from a live feed, so the after-hours table carries the final 20:00 ET prints and the overnight section carries the Globex session that opened at 18:00 ET on 2 December plus the live mark at the reconstruction stamp. Second, the TradingView extended-hours screen had already been cleared by the time the run executed, so the after-hours roster came from a named vendor's archived board.
- The 3 December session's own tape is deliberately absent from this brief. It exists in the live quote rows and is not a 2 December fact.
- Sector cap-weighted returns: one row per cap-source group, the class carrying its own move kept; 52 no-cap and 37 no-cap-no-sector rows excluded from the cap-weighted base; 377 unclassified names excluded from the sector ranking; distribution-excluded rows dropped. Every cap-weighted sector return was asserted inside plus or minus 20% before publication.
- cap_weight_penalty_bp is signed: positive means the cap-weighted index outperformed the equal-weighted one.
- The liquid set is the 1,790 names with a market cap of $2bn or more.
- Read-only by design: no positions, no sizing, no trade suggestions.
