---
date: 2026-12-28
cron: 19-earnings-reminder-daily
fire_time_et: 03:30
snapshot_et: 03:42
source: Yahoo Finance earnings calendar (day page) + EarningsWhispers calendar + TradingView scanner release-stamp sweeps
primary_source: Yahoo Finance (calendar roster) | TradingView scanner (market cap, release-date stamps)
status: ok
pending_count: 0
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=46 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5462 below_band_us=4871 band_us=70 at_or_above_floor_us=418 no_cap_us=103 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Mon 2026-12-28

**OK · 19-earnings-reminder-daily · empty roster, first session after Christmas**

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list, and
  its absence does not mean it did not report.** Of the scanner's **5,462** US names, **4,871**
  are below the $40B band floor and therefore out of scope, **70** sit in the $40B-$50B band,
  **418** are at or above the $50B floor, and **103** carry no market cap at all.
- **Nothing at the top of the market reports today.** 2026-12-28 is the first US session after
  Christmas and the calendar is thin: no S&P 500 constituent and no US-listed name at or above
  the $50B floor has an earnings release on the calendar. Two independent calendars agree - the
  Yahoo Finance day page (26 events, largest cap $2.01B, Driven Brands) and an
  EarningsWhispers day page whose own headline reads "No confirmed or expected earnings
  releases are scheduled" - and a TradingView sweep of the whole US universe stamped 21 names
  for the day, all under $350M, with **zero** names at or above $40B. The US roster is therefore
  empty, and that is the finding, not a gap in the search.
- **No non-US issuer on the standing list reports today either.** Fifteen market sweeps found 32
  issuers carrying a release stamp on the fire date; none of them is one of the 48 standing
  candidates. The eight Japanese names stamped for the day (AOKI HOLDINGS, Token, Zuiko, Japan
  Process Development, KitaKei, Pharmarise, ktk, REVOLUTION) carry no US-listed line of market
  relevance and no confirmed release hour, so nothing from them is published.
- **The band table is the useful part of today's file:** the ten largest US-listed common shares
  the $50B floor keeps out, each with its cap. None of them reports today.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**No rows.** No S&P 500 constituent and no US-listed name at or above the $50B floor has an
earnings release on 2026-12-28. Calendar coverage behind this line: 46 distinct US issuer rows
scanned on the fire date - 30 distinct symbols across the Yahoo Finance day page (two renders
disagreed by four symbols, so the union is published) and 16 further US names that only the
TradingView release-stamp sweep carried (OTLK, DMGGF, MYRUF, CVM, SEAC, ASPU, CNVIF, NCPL,
EUMNF, YCBD, CRMTQ, TGIFF, PNSTQ, BIGGQ, ONCSQ, PRHAF) - plus 32 issuers from 15 non-US market
sweeps; 0 S&P 500 hits and 0 hits at or above the $50B floor. Every name on the calendar was
checked against the live S&P 500 constituent list (503 symbols, parsed from the Wikipedia
wikitext with all three symbol templates - control symbols BRK.B, GOOGL, GOOG, FOX and CBOE all
present) and against the scanner's cap. The two empty tables below are a result, not a failed
search.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** 48 standing candidates were checked against their own market's release stamps
(TradingView date sweeps across taiwan, japan, korea, hongkong, australia, canada, brazil,
singapore, india, uk, germany, switzerland, france, spain and netherlands, over a 26-31 Dec
window so a stamp on an adjacent local day could not be missed). **No standing issuer carries a
2026-12-28 stamp on any of the 15 markets.** The 32 issuers that do carry one are all sub-$4B
names outside the standing list, and eight of them are Japanese issuers whose stamp carries no
release hour - a date without an hour is an undetermined ET day, so none of them is published
either. Nothing from this table appears in the US roster.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $49.32B | no |
| CVE | Cenovus Energy Inc | $48.36B | no |
| ZS | Zscaler, Inc. | $47.50B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $47.21B | no |
| NTRA | Natera, Inc. | $45.52B | no |
| FER | Ferrovial N.V. | $44.37B | no |
| TRI | Thomson Reuters Corp | $44.17B | no |
| WCN | Waste Connections, Inc. | $43.61B | no |
| VIK | Viking Holdings Ltd | $42.89B | no |
| HEI | Heico Corporation | $41.05B | no |

## Notes

- **The roster is empty and that is a publishable result.** Two independent calendars agree on
  it: the Yahoo Finance 2026-12-28 day page carries 26 events whose largest market cap is $2.01B
  (Driven Brands), and the EarningsWhispers day page for the same date states in its own
  metadata that "no confirmed or expected earnings releases are scheduled". A TradingView sweep
  of the entire US universe stamped 21 names for the day, all below $350M, and the completeness
  check - a second sweep restricted to `market_cap_basic > 20B` over the same release-date
  window - returned **0 rows**, so no name at or above $20B can have been missed. Every
  calendar name was checked against the live S&P 500 constituent list (503 symbols, control
  symbols BRK.B, GOOGL, GOOG, FOX and CBOE all present): 0 index members, 0 names at or above
  the floor. No name was published, and no name was dropped for want of a check.
- **Nothing printed before the 03:30 ET fire**, so there is no *Already reported* table. Every
  event on the Yahoo calendar is flagged after the close, before the open, or with no time
  supplied, and the only stamps that fall on the fire date are the 21 US small caps above plus
  the 32 non-US issuers - none of which had released before 03:30 ET on an issuer-owned page.
- **No watchlist section.** `refs/watchlist.yaml` fetched cleanly (AAPL, MSFT, NVDA, GOOGL and
  AMZN flagged for earnings, plus IWM, GLD and TLT), but no watchlist name reports today, so
  the section is omitted rather than shipped empty.
- **Band table:** one row per issuer at the scanner's issuer-level cap, sorted descending; the
  70-name band was filtered mechanically on the description (preferred, notes, bonds,
  subordinated, depositary, perps, warrants, rights, units, ADRs, sponsored, trusts and income
  lines excluded) and restricted to `type = stock`, which leaves 12 candidate rows.
  **HEICO's two share classes carry the same issuer-level cap, so HEI is published once at
  $41.05B and HEI.A is named here instead of taking a second row.** One further candidate,
  **BIP (Brookfield Infrastructure Partners, $40.22B)**, is the 11th issuer in the band and is
  not published only because the table carries ten rows; it is inside the band, not outside it.
- **Three band rows are non-US issuers with US-listed lines** - CVE (Canada), TEVA (Israel) and
  FER (Spain), all on NYSE or NASDAQ, none an OTC ordinary line - so they belong in this table
  rather than in Pass B. The US ADR lines in the band (INFY, NOK, SE, MT) were excluded as
  depositary lines, not as ordinary shares.
- **The band is a lower bound** on the excluded set: a US reporter below $40B market cap is out
  of scope and its absence does not mean it did not report. The per-day count of sub-$40B
  reporters was not enumerated - it would need a market-cap pull for every calendar row, which
  does not fit the discovery cutoff - and it is not estimated.
- **Rule B outcome:** no candidate was published on an aggregator's claim alone, and no name
  was excluded on Rule B. Every date that reached a table was a date two independent calendars
  agreed on, and the standing-list dates came from the issuers' own market release stamps. No
  issuer confirmed a date that contradicts the calendars for this fire, so there is no
  date-confirmed exclusion to record.
- **No consensus figures, reaction columns or prior results are published** - there is no roster
  row to carry them, so `reaction_ranked` is published as `true` over an empty table and no
  `reaction_degraded` count is declared. The reaction helper was fetched at run time and was
  not needed.
- **Source health:** the Yahoo quote API (`v7/finance/quote`) answered `Unauthorized` from this
  egress, so band caps come from the TradingView scanner; the Nasdaq earnings-calendar API did
  not answer at all (a blocked origin, not a 429); and the EarningsWhispers calendar page now
  renders its roster in JavaScript with no server-side rows, so it could not serve a roster and
  was used only as a second opinion on the day's emptiness. None of those three failures
  degraded the output - the roster, the floor and the band were all carried by sources that did
  answer - which is why this artifact reports no degraded sources.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,871 of 5,462 (70 in the band, 418 at or above the floor, 103 with no cap) |
| Yahoo Finance earnings calendar | `https://finance.yahoo.com/calendar/earnings?day=2026-12-28` | ok | 26 events for the fire date across two renders (the page's own headline count reads 21; the union of both renders is published), every one after the close, before the open, or with no time supplied; largest market cap $2.01B (DRVN); 0 index members and 0 names at or above the floor |
| EarningsWhispers calendar | `https://www.earningswhispers.com/calendar/20261228` | degraded | The page renders its roster in JavaScript - the server-side HTML carries no rows - so it could not serve the roster; its own page metadata reads "No confirmed or expected earnings releases are scheduled" and was used only as a second opinion on the day's emptiness |
| TradingView america scanner - release stamps | `scanner.tradingview.com/america/scan`, filter `earnings_release_next_date` on 2026-12-28 over all US names (`exchange match NASDAQ|NYSE|AMEX`, `close > 1`, `type in (stock, dr)`) | ok | 21 US names stamped for the day, all under $350M; a second call restricted to `market_cap_basic > 20B` over the same window returned 0 rows, which is the completeness check for the roster |
| TradingView scanner - 15 non-US markets | `scanner.tradingview.com/<market>/scan` for taiwan, japan, korea, hongkong, australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands | ok | 32 issuers stamped for the fire date across the 15 markets; none is one of the 48 standing candidates, and the eight Japanese stamps carry no release hour. The sweep's stamps can be wrong on a single name, so every published row would still need issuer confirmation - none was published |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three templates (`NyseSymbol`, `NasdaqSymbol`, `BZX link`); control symbols BRK.B, GOOGL, GOOG, FOX and CBOE all present |
| TradingView scanner - band and floor counts | `scanner.tradingview.com/america/scan` with `market_cap_basic` thresholds at $40B and $50B | ok | US population 5,462 (`exchange match NASDAQ|NYSE|AMEX`, `close > 1`, `type in (stock, dr)`); 4,871 below $40B, 70 in the $40B-$50B band, 418 at or above $50B, 103 with no cap - the four counts add up to the population |
| Yahoo quote API | `query1.finance.yahoo.com/v7/finance/quote` | degraded | Answers `Unauthorized` from this egress, so it served no field; the band caps come from the scanner instead |
| Nasdaq earnings-calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-28` | blocked | No response (HTTP 000) - a blocked origin from this egress, not a rate limit; the roster was carried by the working calendars above |
| Scanner call count | - | ok | 43 scanner POSTs this fire: 1 wide US pull, 15 non-US market sweeps, 15 wide-window Pass B sweeps, 11 population/threshold count calls, 1 band pull. The run budget asks for one universe pull; the surplus is published here so the drift is visible |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every name near the inclusion boundary.
- Reaction columns computed from measured bars, past report dates and option chains; a value that
  could not be measured is published as `n/a` and counted in `reaction_degraded`.
- The market-cap floor is published with what it excludes, in the front matter, in the TL;DR and
  in source health; the counts add up and no count was estimated.
- The band table is US-listed, one row per issuer, one source, with the non-common filter applied
  mechanically.
- The non-US table is separate and does not overlap the US roster.
- An empty roster is published as an empty roster; it is not padded with sub-floor names.