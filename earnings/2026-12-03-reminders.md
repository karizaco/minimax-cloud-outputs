---
date: 2026-12-03
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:07
source: EarningsWhispers earnings calendar + Nasdaq earnings calendar + TradingView america scanner + Yahoo Finance chart API
primary_source: TradingView scanner (market cap, issuer-level USD) | Nasdaq calendar (EPS est, release session) | EarningsWhispers (revenue est, release hour)
status: ok
pending_count: 8
already_reported_count: 1
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=54 s_and_p_500_hits=7 bigcap_hits=3 us_roster_rows=9 band_rows=7
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5545 below_band_us=4955 band_us=63 at_or_above_floor_us=421 no_cap_us=106 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 2
---

# Earnings - Thu 2026-12-03

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope: it is not on this list, and its absence does
  not mean it did not report.** Of the scanner's **5,545** US names, **4,955** are below the
  $40B band floor and therefore out of scope, **63** sit in the $40B-$50B band, **421** are at
  or above the $50B floor, and **106** carry no market cap at all.
- **Nine names on the roster, and the Canadian banks dominate the top of the list by size but
  not by reaction.** ULTA (8.97), COO (8.37) and VEEV (7.27) lead on typical earnings-day move;
  the two megacaps TD ($198.19B) and RY ($261.24B) sit near the bottom because they rarely move
  more than 1.5% on results.
- **CIBC (CM) had already printed before this fire** — the issuer schedules its Q4 release for
  approximately 5:30 a.m. ET, so it is published under *Already reported*, not in the roster.
- **The implied-move column is not measured today**: the Cboe delayed-quote option chain answers
  HTTP 403 from this egress, so every row carries `n/a` there and the reaction score falls back
  to the measured average move.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ULTA | Ulta Beauty, Inc. | AMC 4:05 PM | 5.71 | $2.99B | $27.76B | +0.70 | +4.70 | 8.97 | n/a | beat | 8.97 | pending | - |
| COO | The Cooper Companies, Inc. | AMC 4:17 PM | 1.07 | $1.07B | $11.32B | +1.43 | -26.59 | 8.37 | n/a | beat | 8.37 | pending | - |
| VEEV | Veeva Systems Inc. | AMC 4:05 PM | 1.68 | $933.79M | $44.07B | +2.44 | +24.01 | 7.27 | n/a | beat | 7.27 | pending | - |
| HRL | Hormel Foods Corporation | BMO 6:30 AM | 0.38 | $3.15B | $12.15B | -0.59 | -5.64 | 7.14 | n/a | beat | 7.14 | pending | - |
| DG | Dollar General Corporation | BMO 6:50 AM | 1.40 | $11.13B | $29.41B | -0.83 | -2.56 | 6.50 | n/a | beat | 6.50 | pending | - |
| KR | The Kroger Co. | BMO 6:46 AM | 1.16 | $34.58B | $39.53B | +0.95 | +6.32 | 5.25 | n/a | beat | 5.25 | pending | - |
| BF.B | Brown-Forman Corporation | BMO 8:00 AM | 0.46 | $1.05B | $13.48B | +1.68 | +11.36 | 3.66 | n/a | beat | 3.66 | pending | - |
| TD | Toronto-Dominion Bank | BMO 6:30 AM | 1.76 | $10.94B | $198.19B | +1.81 | +24.09 | 1.52 | n/a | beat | 1.52 | pending | - |
| RY | Royal Bank of Canada | BMO ~6:00 AM | 2.94 | $13.19B | $261.24B | +1.64 | +10.32 | 1.27 | n/a | beat | 1.27 | reported | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| WCN | Waste Connections, Inc. | $45.51B | no |
| RKT | Rocket Companies, Inc. | $44.21B | no |
| ZS | Zscaler, Inc. | $43.48B | no |
| UI | Ubiquiti Inc. | $43.43B | no |
| HEI | HEICO Corporation | $41.66B | no |
| RBLX | Roblox Corporation | $41.49B | no |
| RPRX | Royalty Pharma plc | $41.33B | no |

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| CM.TO (CM) | Canadian Imperial Bank of Commerce | ~5:30 AM ET (issuer-stated) | adj EPS C$2.58; revenue C$8.18B | EPS beat (C$2.58 vs C$2.52); revenue miss (C$8.18B vs C$8.29B) | US-listed |

## Notes

- **Ranked by reaction potential, not by market cap.** ULTA, COO and VEEV lead on their measured
  average earnings-day move; TD and RY are the two megacaps and behave like bonds on results
  (1.52% and 1.27% average move), which is exactly why the order does not track size.
- **The implied-move column is `n/a` on every row and was not estimated.** The Cboe
  delayed-quote option chain (`cdn.cboe.com/api/global/delayed_quotes/options/{SYM}.json`)
  answers **HTTP 403** (a Cloudflare challenge page, not JSON) from this egress, for both the
  chain and the plain quote endpoint. The reaction score therefore uses the contract's
  documented substitution — `0.6 x avg_abs_move + 0.4 x avg_abs_move` = the average move —
  which is what the published scores are. `reaction_degraded` stays **0** because every row
  carries a measured score; the gap is a missing COLUMN, not a missing score.
- **CIBC is not in the roster because it had already printed.** CIBC's own quarterly-results
  page schedules the Q4 FY2026 release for **December 3, 2026 at approximately 5:30 a.m. ET** —
  before this 06:00 ET fire — and a wire stamp (05:25 ET) carries the release. It is a
  $95.60B floor hit, and it is published once, under *Already reported*, with its primary line
  `CM.TO` and its US line `CM` (NYSE) in parentheses. Its EPS beat and revenue miss are
  published in **Canadian dollars**; the revenue consensus itself differs across providers
  (C$8.29B thefly, C$8.30B Rallies, C$8.35B Investing.com) and the lowest figure is used.
- **RY is published as `reported`, not as already-reported.** RBC's own media advisory (Nov 2,
  2026) states the Q4 FY2026 results are released on December 3 at **approximately 6:00 a.m.
  ET** — at, not before, this fire's instant — so it is not in the before-06:00 table. RBC's
  headline figures were **not** verified on an issuer-owned page at the 06:07 snapshot and are
  therefore **not reproduced** here; only the release slot is published.
- **TD and RY are reported in USD but by Canadian issuers**; every consensus figure in the
  roster is in USD as published, and the two bank revenue estimates come from a consensus
  aggregator rather than EarningsWhispers (TD: $10.94B, arincen; MarketBeat carries $10.96B;
  RY: $13.19B, arincen, against EarningsWhispers' $13.2B).
- **Market-cap source conflict on TD:** TradingView `market_cap_basic` says **$198.19B**,
  the Nasdaq calendar says **$188.29B** — a 5.3% spread, above the 5% tolerance. The
  TradingView figure is published because the band table's caps and order come from the same
  scanner row. Every other roster name is within 2.5% across the two sources (RY 1.8%, CM 1.9%,
  VEEV 2.4%, COO 1.4%, DG 0.8%, KR 0.9%, ULTA 0.7%, HRL 0.6%, BF.B 0.0%).
- **EPS source conflict on VEEV:** Nasdaq/Zacks says **$1.68**, EarningsWhispers says **$2.33** —
  a 39% spread, far outside the 2% tolerance, and no basis was found to reconcile them. The
  Nasdaq figure is published as the primary estimate; the EarningsWhispers figure is named here.
  DG ($1.40 vs $1.41) and KR ($1.17 vs $1.16) differ by a cent and are inside tolerance.
- **One row per issuer:** Brown-Forman's Class A line (`BF.A`) carries the same issuer-level
  cap as the Class B line published above and is not repeated. HEICO's Class A line (`HEI.A`)
  carries the same $41.66B issuer cap in the band table and is likewise not repeated.
- **Band table scope:** US-listed common shares of US issuers in the $40B-$50B band that are
  **not** S&P 500 members. Foreign-domiciled issuers whose US line is an ADR, registry or
  ordinary line are excluded and belong to Pass B (ONC, TRI, TEVA, MT, FER, VIK, HMC, ABEV,
  WDS, SE, HLN, VALE). Mechanical non-common filter applied on the description: Preferred, Pref,
  Pfd, Notes, Bond, Subordinated, Subord, Depositary, Deposit Shs, Perp, Warrant, Right, Unit,
  ADR, Sponsored, Unsponsored, LP, Trust, Income. No band name reports today.
- **VEEV ($44.07B) sits inside the $40B-$50B band but is published in the roster**, not in the
  band table, because it is an S&P 500 constituent.
- **Every calendar hit that is not published, with its reason.** Out of scope (below the $40B
  band floor and not an S&P 500 constituent): IOT, DOCU, GWRE, S, VSXY, TTAN, PATH, SAIC, PVH,
  DOO, AGX, IDT, WLTH, PD, REX, SWBI, HOV, CAL, CSIQ, BBW, GCO, LE, CHPT, CURV, ZUMZ, HUBG,
  QUIT, HUCK, ICG, DSC, DOYU, LX, TPCS, DXLG, BZAI, MNY, SHPH, DDC, PRT, DTSS, MTR, SEGG, ITP.
  Same issuer as a published row: BF.A. Seen only on the other calendars and out of scope or
  duplicate: CRMT, RH, FIZZ, MEI, USAU, CMTL, HOVNP, and the home-market lines T.CM, T.TD and
  T.DOO (the same issuers as CM, TD and DOO).
- **The per-day count of reporters the band excluded was NOT enumerated** — it would need a
  market-cap pull for every calendar row. The published counts are the scanner's population
  decomposition, measured on this fire.
- **No watchlist section.** The published watchlist (8 tickers) was fetched successfully, but
  none of its names reports today: AAPL, MSFT, NVDA, GOOGL and AMZN have next prints in
  January-February 2027, and IWM, GLD and TLT are ETFs with no earnings date. The section is
  omitted rather than shipped empty.
- **Pass B (non-US primary listings) is empty and that is a measurement, not an omission.**
  The 47 standing candidates were checked with a per-market TradingView earnings-date sweep
  over 2026-12-02 to 2026-12-05 ET across 15 market slugs (taiwan, japan, korea, hongkong,
  australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain,
  netherlands). No standing-list candidate carries a date inside that window, so no non-US row
  is published. A sweep finds candidates; it is not an issuer confirmation, so a hit would still
  have needed its own IR calendar before publication.
- **Rule B (issuer-confirmed dates).** Every published name was confirmed on an issuer-owned
  page or release: DG (IR events calendar, Dec 3, 2026), KR (IR event, Q3 2026 earnings call,
  December 3, 2026 8:00 AM ET), HRL (press release: "earnings release before the markets open
  on Thursday, Dec. 3, 2026"), BF.B (press release: second-quarter release and call scheduled
  for December 3, 2026), ULTA (IR calendar: Dec 3, 2026 Q3 2026 earnings call), VEEV (issuer
  news: fiscal 2027 third-quarter results on December 3, 2026), COO (IR release date and event
  calendar: Dec 3, 2026 5:00 PM EST call), RY (RBC media advisory: December 3, approximately
  6:00 a.m. ET), TD (TD media advisory and Q4 call details PDF: December 3, approximately
  6:30 a.m. ET), CM (CIBC quarterly-results page: December 3, approximately 5:30 a.m. ET).
- **Two degraded sources.** (1) The Cboe option-chain CDN is HTTP 403 from this egress, so the
  implied-move column is unmeasured on every row. (2) Yahoo's `quoteSummary`/`v7 quote`
  endpoints answer 429 / Unauthorized from this egress, so Yahoo's consensus EPS and revenue
  could not be used as the cross-check; Nasdaq's calendar is the EPS source instead. Yahoo's
  chart API and `earningsHistory` did answer, and every reaction column except implied move is
  measured from them.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| EarningsWhispers calendar | `https://www.earningswhispers.com/calendar/20261203` | ok | server-rendered, 26 before the open + 19 after the close; per-name pages fetched with the `ewc` cookie for consensus EPS, revenue estimate and the release hour |
| EarningsWhispers company pages | `https://www.earningswhispers.com/stocks/{SYM}` | ok | 10 pages fetched for the roster names, each stating "is confirmed to report earnings on December 3, 2026" |
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-03` | ok | 54 rows; EPS consensus, pre-market/after-hours session, fiscal quarter, last-year comparison, market cap |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | issuer-level `market_cap_basic` (USD) for the roster caps, the band table and the earnings-date sweep; `totalCount` measured per filter |
| TradingView per-market sweep | `scanner.tradingview.com/{market}/scan` | ok | 15 market slugs over the fire window; no standing-list Pass B candidate hit |
| Yahoo Finance chart API + `earningsHistory` | `query1.finance.yahoo.com/v8/finance/chart/{SYM}` | ok | daily bars for prior-day %, YTD % and average move; `earningsHistory` for the prior result |
| Yahoo quote endpoints | `query1.finance.yahoo.com/v10/finance/quoteSummary`, `/v7/finance/quote` | failed: 429 / Unauthorized | no cross-check for Yahoo's consensus EPS or market cap; the TradingView scanner serves the caps instead |
| Cboe delayed-quote option chain | `cdn.cboe.com/api/global/delayed_quotes/options/{SYM}.json` | failed: 403 (Cloudflare challenge) | implied move unmeasured on all 9 roster rows; never estimated |
| Issuer IR pages and releases | DG, KR, HRL, BF.B, ULTA, VEEV, COO, RBC, TD, CIBC | ok | every published date confirmed on an issuer-owned page; three of these pages served a Cloudflare block to a direct fetch and were read through the search index instead |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,955 of 5,545 (63 in the band, 421 at or above the floor, 106 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list — 503 symbols parsed from the
  MediaWiki wikitext (`NyseSymbol`, `NasdaqSymbol` and `BZX link` templates, control check
  on BRK.B, GOOGL, GOOG, FOX and CBOE all present).
- Report dates confirmed against issuer sources for every published name; the confirmation and
  its source are named per name above.
- Reaction columns computed from measured bars, past report dates and option chains; a value
  that could not be measured is published as `n/a` and never estimated from market cap or a
  peer. The implied-move column is `n/a` on all nine rows and the score falls back to the
  measured average move.
- One row per issuer, one source per field, one currency label per foreign number.
- The market-cap floor is published in the front matter, the TL;DR and the source-health table;
  the band it bounds is published below the floor.
