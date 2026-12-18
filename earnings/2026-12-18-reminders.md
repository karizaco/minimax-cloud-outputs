---
date: 2026-12-18
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:13
source: EarningsWhispers earnings calendar + Yahoo Finance chart/quoteSummary + SEC EDGAR + TradingView america scanner + CBOE delayed-quote options
primary_source: Yahoo Finance (market cap, EPS est, revenue est)
status: ok
pending_count: 2
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=16 s_and_p_500_hits=2 bigcap_hits=0 us_roster_rows=2 band_rows=12
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5456 below_band_us=4876 band_us=68 at_or_above_floor_us=409 no_cap_us=103 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 4
---

# Earnings - Fri 2026-12-18

**OK - Carnival and Darden are the only S&P 500 names reporting - a thin pre-holiday session**

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,456** US names,
  **4,876** are below the $40B band floor and therefore out of scope, **68** sit in the
  $40B-$50B band, **409** are at or above the $50B floor, and **103** carry no market cap at
  all.
- **Two names matter today, and both are S&P 500 constituents that happen to sit BELOW the
  $50B floor** - Carnival ($39.5B) and Darden ($26.2B). They are in the roster because index
  membership overrides the cap, not because they cleared the floor.
- **Both print before the open.** Carnival files its earnings 8-K at about 09:16 ET on each
  of its last four report dates and Darden at about 07:05 ET, and Darden's own release says
  the results come **before the market opens** on Friday 18 December. Neither had printed
  when this file was written at 06:13 ET, so both are `pending`.
- **Carnival carries the reaction risk, not Darden.** Carnival's last four earnings-day
  moves averaged **8.10%** and its December expiry prices a **5.52%** straddle; Darden's
  average move was **1.74%** against a **4.29%** implied move. Carnival's reaction score
  (**7.07**) is more than triple Darden's (**2.76**).
- **Thin session.** 16 names carry an 18 December report date across two independent
  calendars, and **no US-listed name at or above the $50B floor reports at all** - the
  $40B-$50B band below is published in full so the reader can see what the floor excluded.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CCL | Carnival Corporation Ltd. | BMO | 0.22 | $6.47B | $39.45B | +2.30 | -5.11 | 8.10 | 5.52 | beat | 7.07 | pending | - |
| DRI | Darden Restaurants, Inc. | BMO | 2.25 | $3.27B | $26.19B | +1.50 | +23.66 | 1.74 | 4.29 | miss | 2.76 | pending | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

No rows. All 47 standing non-US candidates were swept by report date across 15 TradingView
markets (taiwan, japan, korea, hongkong, australia, canada, brazil, singapore, india, uk,
germany, switzerland, france, spain, netherlands) and **none carries an 18 December report
date**, so there is no issuer-owned date to confirm and nothing to publish. The large
non-US lines that did appear on the date sweep - Carnival on LSE (0EV1) and XETRA (A42BYX),
Darden on LSE (0I77) and XETRA (DDN) - are secondary lines of US-primary issuers already in
the roster above, and the two tables do not overlap.

## Just below the line

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $48.4B | no |
| UI | Ubiquiti Inc. | $47.5B | no |
| NTRA | Natera, Inc. | $47.0B | no |
| CVE | Cenovus Energy Inc. | $46.5B | no |
| TEVA | Teva Pharmaceutical Industries Ltd. | $45.9B | no |
| ZS | Zscaler, Inc. | $44.1B | no |
| TRI | Thomson Reuters Corporation | $43.0B | no |
| FER | Ferrovial N.V. | $42.9B | no |
| VIK | Viking Holdings Ltd. | $42.7B | no |
| WCN | Waste Connections, Inc. | $42.4B | no |
| ALAB | Astera Labs, Inc. | $41.6B | no |
| HEI | HEICO Corporation | $40.3B | no |

## Notes

- **Reaction score = 0.6 x avg abs move + 0.4 x implied move.** Carnival 0.6 x 8.10 +
  0.4 x 5.52 = 7.07; Darden 0.6 x 1.74 + 0.4 x 4.29 = 2.76. The roster is sorted by
  reaction score descending, so Carnival leads on reaction potential, not on size - it is
  the smaller of the two by market cap and still ranks first.
- **Past report dates come from SEC EDGAR, not an aggregator.** Each issuer's Item 2.02
  earnings 8-K acceptance timestamp is the report date, which is what the reaction window
  needs. Acceptance times: CCL 09:16 ET (2026-09-29), 09:16 ET (2026-06-23), 09:18 ET
  (2026-03-27), 09:17 ET (2025-12-19); DRI 07:04 ET (2026-09-24), 07:05 ET (2026-06-25),
  07:07 ET (2026-03-19), 07:07 ET (2025-12-18). Every one is before the 09:30 ET open, so
  the BMO window (close D-1 -> close D) is the right one for both names and for all eight
  historical events.
- **The eight measured past reactions.** Carnival +13.41%, -4.87%, -4.31%, +9.81%;
  Darden -3.02%, -0.32%, +1.85%, +1.77%.
- **Implied-move source differs by row and is named here.** Carnival's 5.52% comes from the
  CBOE delayed-quote chain for the 2026-12-18 expiry (ATM 29.5, call 0.72 + put 0.90 = 1.62
  on a 29.34 spot). CBOE's DRI option file is **stale - it is timestamped 2026-11-23 and
  carries a 225.74 underlying**, so Darden's 4.29% is computed from the Yahoo Finance
  option chain for the same 2026-12-18 expiry (ATM 230, call 5.83 + put 4.10 = 9.93 on a
  231.51 spot, last trades 2026-12-17 15:59 ET). Yahoo's chain cross-checks Carnival at
  5.79% against CBOE's 5.52%, a 0.27pp spread, and the put-call parity check (C - P against
  S - K) holds for both names on the Yahoo chain, which is why the Darden number is
  published and the stale CBOE file is not.
- **Prior results** come from Yahoo `earningsHistory`, most recent quarter first: Carnival
  **beat** (quarter ended 2026-08-31, EPS 1.43 vs 1.35, +5.86%); Darden **miss** (quarter
  ended 2026-08-31, EPS 2.05 vs 2.05, -0.17%). Source for both rows:
  `yahoo_earningsHistory`.
- **Estimates and caps.** EPS and revenue consensus from Yahoo `earningsTrend` (period 0q):
  Carnival EPS 0.22 with 23 estimates and revenue $6.47B with 19 estimates; Darden EPS 2.25
  with 29 estimates and revenue $3.27B with 26 estimates. Market caps from the TradingView
  scanner's issuer-level `market_cap_basic` - Carnival $39.45B, Darden $26.19B - and
  Yahoo's `quoteSummary` price module agrees to within $1,000 on both.
- **Watchlist.** The published watchlist (AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD, TLT)
  was fetched successfully and **no watchlist name reports today**, so the section is
  omitted rather than shipped empty.
- **Rule B exclusions.** EarningsWhispers flagged OTLK, CUK and TKLF as *expected* rather
  than confirmed on this date, and CSPI appears on the calendar without a US-market-cap
  claim; all four are sub-$40B and none is an S&P 500 constituent, so the floor excluded
  them. They are named here so the next run can see them rather than re-derive them.
- **Both roster rows are below the $50B floor**, so neither is a `boundary_case`: the
  marginal band is a cap between $50B and $50.5B, and both sit far below it.
- **Band table.** 13 scanner rows in the $40B-$50B band reduce to **12 issuers** after
  collapsing HEICO's two share classes; HEICO is published once at the issuer-level cap
  $40.3B and the second class (HEI.A) carries the same issuer-level cap. None of the 12
  reports on 18 December - their next report dates run from January to March 2027.

## Source health

| Source | Query | Status | Notes |
|---|---|---|---|
| EarningsWhispers calendar | earningswhispers.com/calendar/20261218 | ok | 8 companies, 8 before the open and 0 after the close; CCL and DRI both confirmed. Used as the primary roster calendar |
| TradingView america scanner (date sweep) | scanner.tradingview.com/america/scan, `earnings_release_next_date` between 2026-12-18 00:00 and 2026-12-19 00:00 ET, exchange match NASDAQ or NYSE or AMEX | ok | 13 US names on the date, max cap $39.45B - no name at or above the $50B floor. Cross-checks the calendar and supplies the band |
| TradingView america scanner (universe) | same scanner, exchange match NASDAQ or NYSE or AMEX plus close > 1, type filtered to stock and dr | ok | 10,217 rows pulled, totalCount 10,217, union equals totalCount. 5,456 US names after the type filter |
| Coverage floor (scope limit) | scanner.tradingview.com/america/scan - market_cap_basic (issuer-level USD), constants MCAP_FLOOR = $50B and band_low_usd = $40B | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,876 of 5,456 (68 in the band, 409 at or above the floor, 103 with no cap) |
| Wikipedia S&P 500 constituents | en.wikipedia.org/w/api.php, List of S&P 500 companies wikitext | ok | 503 symbols from all three templates (NyseSymbol, NasdaqSymbol, BZX link); control check BRK.B, GOOGL, GOOG, FOX and CBOE all present; CCL and DRI both present. Only the constituents table was parsed |
| SEC EDGAR submissions | data.sec.gov/submissions/CIK0000815097.json (CCL) and CIK0000940944.json (DRI) | ok | Item 2.02 earnings 8-K acceptance timestamps supply all eight past report dates, and the issuer's own filing proves the before-the-open convention |
| Yahoo Finance chart API | query1.finance.yahoo.com/v8/finance/chart/CCL and /DRI, interval 1d range 2y | ok | 501 daily bars each; last bar 2026-12-17 at 29.34 (CCL) and 231.51 (DRI); TradingView close agrees exactly on both |
| Yahoo Finance quoteSummary | v10 quoteSummary with crumb handshake - earningsHistory, earningsTrend, calendarEvents, price | ok | Prior results, both consensus sets and a market-cap cross-check. Crumb seeded from fc.yahoo.com first |
| Yahoo Finance option chain | v7/finance/options/DRI | ok | 2026-12-18 expiry, ATM 230, last trades 2026-12-17 15:59 ET; bid/ask are zero across this endpoint so the last-price mid is used and the put-call parity check passes |
| CBOE delayed-quote options | cdn.cboe.com/api/global/delayed_quotes/options/CCL.json | ok | Fresh file (timestamp 2026-12-18 11:03 UTC, last trade 2026-12-17 15:59:59), 808 contracts, live bid/ask; needs a Referer of https://www.cboe.com/ or the CDN answers 403 |
| CBOE delayed-quote options | cdn.cboe.com/api/global/delayed_quotes/options/DRI.json | failed: stale file | The payload is timestamped 2026-11-23 and carries a 225.74 underlying, 2.4% away from the settled close - Darden's implied move is therefore taken from the Yahoo chain instead |
| Nasdaq earnings-surprise API | api.nasdaq.com/api/company/CCL and /DRI earnings-surprise | failed: blocked | HTTP 429 or connection reset from this egress on every attempt, so the helper could not read past report dates; SEC EDGAR 8-K timestamps replaced it |
| Nasdaq earnings calendar API | api.nasdaq.com/api/calendar/earnings?date=2026-12-18 | failed: wrong-date payload | Answers HTTP 200 with asOf Fri, Dec 11, 2026 and a 13-name December 11 roster - a cached response for the wrong date. Discarded rather than published; the roster rests on EarningsWhispers and the TradingView date sweep instead |
| Investing.com and MarketBeat earnings | investing.com, marketbeat.com | failed: blocked | Both answer 403 from this egress, so revenue consensus comes from Yahoo earningsTrend for both names rather than from a second consensus vendor |
| Watchlist | api.github.com/repos/karizaco/minimax-cloud-outputs/contents/refs/watchlist.yaml | ok | Fetched, 8 tickers, none with a report date today - section omitted |

## Rules applied

- **Rule A - S&P 500 membership verified against a live constituent list.** 503 symbols
  parsed from the Wikipedia wikitext with all three symbol templates, control symbols
  BRK.B / GOOGL / GOOG / FOX / CBOE all present. CCL and DRI confirmed as constituents;
  every band name confirmed absent. No name was carried in or out on memory.
- **Rule B - every published report date confirmed against a company source.** Darden's own
  press release (PRNewswire, 18 November 2026) states the fiscal 2027 second-quarter results
  come before the market opens on Friday 18 December; Carnival's own news release (9 December
  2026) schedules the fourth-quarter call for Friday 18 December at 10:00 a.m. ET. The
  historical report dates and the before-the-open convention come from each issuer's own
  SEC Item 2.02 8-K acceptance timestamps.
- **Rule C - one source per field.** Market cap and both consensus sets from Yahoo (the
  TradingView issuer-level cap agrees within $1,000); prior result from Yahoo
  earningsHistory for both rows; Carnival's implied move from CBOE and Darden's from the
  Yahoo option chain, with the swap named because CBOE's DRI file is stale; the one spread
  worth naming is Carnival's implied move, 5.52% on CBOE against 5.79% on Yahoo (0.27pp).
- **The floor is published in three places** - this front matter, the TL;DR above and the
  source-health row - and the three agree.
