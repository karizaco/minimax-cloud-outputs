---
date: 2026-12-02
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:58
source: Nasdaq earnings calendar + TradingView america scanner + Yahoo Finance + issuer IR pages
primary_source: Yahoo Finance (market cap, EPS estimate, revenue estimate) | TradingView america scanner (issuer-level market cap: the coverage floor and the band) | issuer-owned IR pages (report date and release time)
status: ok
pending_count: 4
already_reported_count: 0
non_us_count: 2
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=73 s_and_p_500_hits=1 bigcap_hits=4 us_roster_rows=2 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5528 below_band_us=4938 band_us=66 at_or_above_floor_us=418 no_cap_us=106 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Wed 2026-12-02

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  america scanner, `market_cap_basic`, issuer-level USD). The band just under the floor -
  **$40B to $50B** - is published in the *Just below the line* table so the cliff is visible.
  **A US reporter below $40B market cap is out of scope for this reminder:
  it is not on this list, and its absence does not mean it did not report.**
  Of the scanner's **5,528** US names,
  **4,938** are below the $40B band floor and therefore out of scope, **66** sit in the
  $40B-$50B band, **418** are at or above the $50B floor, and **106** carry no market cap at
  all.

- **Only two names clear the floor on the US side.** Salesforce (CRM, $160.1B) and Snowflake
  (SNOW, $105.7B) both report **after the close**, and both are ranked by reaction potential
  rather than size - Snowflake first, on a 16.68% average absolute reaction over its last four
  prints against Salesforce's 7.76%.

- **Two Canadian banks print before the US open.** Bank of Montreal and Bank of Nova Scotia
  release in the Canadian morning (~06:00 ET and before a 07:15 ET call respectively); their
  primary listings are Toronto, so they sit in the non-US table, not the US roster.

- **No name printed before 06:00 ET**, so the *Already reported* table is omitted rather than
  shipped empty.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SNOW | Snowflake Inc. | AMC 4:05 PM | 0.60 | $1.65B | $105.74B | +2.92 | +38.30 | 16.68 | n/a | beat | 16.68 | pending | - |
| CRM | Salesforce, Inc. | AMC 4:00 PM | 3.45 | $11.46B | $160.07B | +0.48 | -23.31 | 7.76 | n/a | beat | 7.76 | pending | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|
| BMO.TO | Toronto Stock Exchange | Bank of Montreal | Dec 2, 2026, ~06:00 EST (news release; call 08:15 ET) | BMO (NYSE ADR) | ADR (US-listed) | pending |
| BNS.TO | Toronto Stock Exchange | The Bank of Nova Scotia | Dec 2, 2026, before the 07:15 ET call (release hour not published) | BNS (NYSE ADR) | ADR (US-listed) | pending |

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $49.28B | no |
| NTRA | Natera, Inc. | $46.40B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $45.87B | no |
| TRI | Thomson Reuters Corporation | $45.80B | no |
| WCN | Waste Connections, Inc. | $45.55B | no |
| VIK | Viking Holdings Ltd | $44.70B | no |
| FER | Ferrovial N.V. | $43.98B | no |
| UI | Ubiquiti Inc. | $43.61B | no |
| RKT | Rocket Companies, Inc. Class A | $42.77B | no |
| ZS | Zscaler, Inc. | $42.33B | no |

## Notes

- **Ranked by reaction potential, not by market cap.** Snowflake leads Salesforce because its
  last four prints moved 16.68% on average (highest single average in the roster) against
  Salesforce's 7.76%, even though Salesforce is the larger company.
- **Implied move is n/a for both rows, and that is a source failure, not a quiet zero.**
  Cboe's delayed-quote endpoint (`cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json`)
  returned HTTP 403 from this egress for CRM and for SNOW, so no option chain was derivable.
  Under the contract a missing implied move is substituted by the average absolute move, so
  each score equals its own `Avg abs move %` (0.6 x avg + 0.4 x avg). Both rows carry a real
  score; nothing was estimated from market cap or from a similar name.
- **Prior result** is the LATEST reported quarter for each name: CRM's quarter ended
  2026-07-31 (beat, +80.36% surprise), SNOW's quarter ended 2026-07-31 (beat, +38.71% surprise).
  Both read from `yahoo_earningsHistory` (`prior_report_source`).
- **EPS estimate spread (Rule C).** Primary source for EPS is Yahoo (non-GAAP basis): CRM 3.45,
  SNOW 0.60. Nasdaq's consensus forecast table carries the GAAP basis for the same quarters -
  CRM 2.41, SNOW (0.32) - so the two sources disagree by far more than 2%. The basis difference
  is the explanation, and it is published rather than reconciled: Salesforce's own Q3 FY27
  guidance is GAAP diluted EPS of $1.81-$1.83.
- **Revenue estimates** come from Yahoo `earningsTrend` (CRM $11.46B, SNOW $1.65B, USD).
  Investing.com and MarketBeat were not used: both return HTTP 403 from this egress.
- **Market cap** is Yahoo's issuer-level figure and agrees with the TradingView scanner within
  tolerance: CRM $160.07B (scanner $160.07B, Nasdaq calendar $159.30B, 0.5% spread), SNOW
  $105.74B (scanner $105.74B, Nasdaq calendar $102.74B, 2.9% spread). No spread exceeds 5%.
- **Canadian-bank currency.** BMO and BNS publish in CAD on their Toronto primary listings:
  Yahoo consensus EPS C$3.72 (BMO) and C$2.16 (BNS), revenue C$9.81B and C$10.25B. Nasdaq's
  calendar shows $2.66 and $1.54 - those are the same CAD estimates converted to USD, not a
  disagreement about the numbers. USD market caps: BMO $108.68B, BNS $102.64B.
- **Rule B - report dates confirmed on issuer-owned pages.** CRM: Salesforce's IR news release
  of 2026-11-10, "results to be released on December 2, 2026, after the close of the market".
  SNOW: Snowflake's press release of 2026-11-02, "following the close of the U.S. markets on
  Wednesday, December 2, 2026". BMO: BMO's own newsroom media advisory of 2026-11-05 -
  "December 2, 2026 ... issued in a news release at approximately 6:00 a.m. ET". BNS:
  Scotiabank's quarterly-results page - Q4 2026 results dated Wednesday, December 2, 2026,
  with a 7:15 a.m. ET call.
- **BMO's release lands ON the fire instant** (~06:00 ET versus a 06:00:00 ET fire), so it is
  published as `pending`, not as already reported. BNS's release hour is not published by the
  issuer; the date and the call time are, which fixes the ET day, so the row is published with
  the release hour left open rather than guessed.
- **Pass B standing list.** The 48-issuer standing non-US candidate list was checked; none
  carried an issuer-confirmed December 2, 2026 date. BMO and BNS are published because they are
  US-listed mega-caps whose primary listing is Toronto - they are not on the standing list.
- **No name was published in two tables.** BMO and BNS appear only in the non-US table; no
  calendar name is published in both the US roster and the non-US table.
- **Watchlist.** `refs/watchlist.yaml` was fetched successfully (8 tickers: AAPL, MSFT, NVDA,
  GOOGL, AMZN, IWM, GLD, TLT). None of them reports on December 2, 2026, so the
  `## Your watchlist` section is omitted rather than shipped empty.
- **The band is a lower bound on the excluded set.** 13 US-listed common shares sit in the
  $40B-$50B band; the 10 largest are published above. RBLX ($41.53B), HEICO ($40.21B - its two
  classes HEI and HEI.A carry the same issuer-level cap, so they are one name) and RPRX
  ($40.04B) are in the band and are not published. Names below $40B are excluded by the band,
  not by the floor.
- **Per-day reporter count below the band was NOT enumerated.** Counting the reporters the band
  excluded would need a market-cap pull for every calendar row, which does not fit the 06:45 ET
  discovery cutoff. It is not estimated here.
- **Calendar rows scanned: 73** - the union of the Nasdaq earnings calendar (44 rows), the
  TradingView earnings-date screen (43 rows), the Yahoo Finance earnings calendar (25 rows)
  and the EarningsWhispers server-rendered calendar (34 entries). 1 of them is an S&P 500
  constituent (CRM) and 4 are at or above the $50B floor (CRM, SNOW, BMO, BNS); BMO and BNS are
  non-US issuers and are published in the non-US table.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-02` | ok | 44 rows, `asOf: Wed, Dec 2, 2026`; carries market cap, EPS forecast, last-year EPS and BMO/AMC timing |
| TradingView america scanner | `scanner.tradingview.com/america/scan` - `market_cap_basic`, `earnings_release_next_date` | ok | the earnings-date screen (43 rows) and the population counts behind the floor and the band |
| Yahoo Finance | `query1.finance.yahoo.com/v10/finance/quoteSummary/<SYM>?modules=earningsTrend,price,earningsHistory` (cookie+crumb) and `v8/finance/chart/<SYM>` | ok | market cap, EPS and revenue estimates, prior result, daily bars for the reaction columns |
| EarningsWhispers | `earningswhispers.com/calendar/20261202` | ok | server-rendered (`cal-ssr`) before-open / after-close roster; used as a cross-check only |
| Wikipedia S&P 500 wikitext | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three templates; control check passed (BRK.B, GOOGL, GOOG, FOX, CBOE all present) |
| Issuer IR pages | Salesforce IR news release (2026-11-10); Snowflake press release (2026-11-02); BMO newsroom media advisory (2026-11-05); Scotiabank quarterly results | ok | every published report date confirmed on an issuer-owned page (Rule B) |
| Cboe delayed quotes | `cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json` | FAILED | HTTP 403 from this egress for CRM and SNOW - implied move not derivable, substituted by average absolute move per the contract |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,938 of 5,528 (66 in the band, 418 at or above the floor, 106 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory. All three
  symbol templates parsed (`NyseSymbol`, `NasdaqSymbol`, `BZX link`): **503** symbols, with
  the control check passing (BRK.B, GOOGL, GOOG, FOX, CBOE).
- Report dates confirmed against issuer sources for every published name; no aggregator-only
  date was published.
- One primary source per field, stated in the front matter and in the notes; spreads beyond
  tolerance (market cap >5%, EPS >2%) are published, not reconciled away.
- Reaction score = 0.6 x average absolute move + 0.4 x implied move, rounded to 2 decimals, the
  roster sorted by it DESCENDING; a missing implied move is substituted by the average absolute
  move.
- One row per issuer, one table per universe: the US roster, the non-US primary listings and
  the band do not overlap.
