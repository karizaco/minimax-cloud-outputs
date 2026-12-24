---
date: 2026-12-24
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:08
source: Yahoo Finance earnings calendar (day page) + TradingView scanner date sweeps
primary_source: Yahoo Finance (calendar roster) | TradingView scanner (market cap, release-date stamps)
status: ok
pending_count: 0
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=38 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5446 below_band_us=4865 band_us=62 at_or_above_floor_us=417 no_cap_us=102 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Thu 2026-12-24

**OK · 19-earnings-reminder-daily · empty roster, Christmas Eve**

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list, and
  its absence does not mean it did not report.** Of the scanner's **5,446** US names, **4,865**
  are below the $40B band floor and therefore out of scope, **62** sit in the $40B-$50B band,
  **417** are at or above the $50B floor, and **102** carry no market cap at all.
- **Nothing at the top of the market reports today.** 2026-12-24 is Christmas Eve: no S&P 500
  constituent and no US-listed name at or above the $50B floor has an earnings release on the
  calendar. Two independent calendars agree - the Yahoo Finance day page (17 events, largest
  cap $2.01B) and a TradingView stamp sweep of the whole US universe (4 names, all under
  $400M; **zero** names at or above $40B stamped for the day). The US roster is therefore empty,
  and that is the finding, not a gap in the search.
- **No non-US issuer on the standing list reports today either.** Fifteen market sweeps found 19
  issuers carrying a release stamp on the fire date; none of them is one of the 48 standing
  candidates.
- **The band table is the useful part of today's file:** the ten largest US-listed common shares
  the $50B floor keeps out, each with its cap. None of them reports today.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**No rows.** No S&P 500 constituent and no US-listed name at or above the $50B floor has an
earnings release on 2026-12-24. Calendar coverage behind this line: 38 issuer rows scanned on the
fire date - 17 from the Yahoo Finance day page, 2 further US names from the TradingView stamp
sweep (ENGN, JOB), and 19 issuers from 15 non-US market sweeps; 0 S&P 500 hits and 0 hits at or
above the $50B floor. The two empty tables below are a result, not a failed search.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** 48 standing candidates were checked against their own market's release stamps
(TradingView date sweeps across taiwan, japan, korea, hongkong, australia, canada, brazil,
singapore, india, uk, germany, switzerland, france, spain and netherlands). The 19 issuers found
with a 2026-12-24 stamp are all sub-$100M micro caps outside the standing list (Okaya, Token,
REVOLUTION, Euro Manganese, DMG Blockchain, Myriad Uranium, Azimut, Camino, Conavi, TGIF,
ROAD, Conygar, BL Stores, DATAGROUP, Outlook Therapeutics, CEL-SCI, and the Canadian and
German listings of the names already in the US calendar). No standing issuer reported, so nothing
is published here; no name from this table appears in the US roster.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $49.07B | no |
| CVE | Cenovus Energy Inc. | $48.30B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $48.21B | no |
| ZS | Zscaler, Inc. | $47.14B | no |
| NTRA | Natera, Inc. | $45.46B | no |
| FER | Ferrovial N.V. | $44.15B | no |
| TRI | Thomson Reuters Corporation | $43.70B | no |
| WCN | Waste Connections, Inc. | $43.15B | no |
| VIK | Viking Holdings Ltd | $42.61B | no |
| HEI | HEICO Corporation | $40.76B | no |

## Notes

- **The roster is empty and that is a publishable result.** Two independent calendars agree on
  it: Yahoo Finance's 2026-12-24 day page lists 17 events whose largest market cap is $2.01B
  (Driven Brands), and a TradingView sweep of the entire US universe found 4 names stamped for
  the day, all below $400M, with **zero** names at or above $40B. Every name on the day page was
  checked against the live S&P 500 constituent list (503 symbols, parsed from the Wikipedia
  wikitext with all three symbol templates - control symbols BRK.B, GOOGL, GOOG, FOX and CBOE
  all present) and against the scanner's cap: 0 index members, 0 names at or above the floor.
  No name was published, and no name was dropped for want of a check.
- **Nothing printed before the 06:00 ET fire**, so there is no *Already reported* table: every
  event on both calendars is flagged after the close or with no time supplied, and the pre-fire
  check found no issuer-owned release on or before the fire instant.
- **No watchlist section.** `refs/watchlist.yaml` fetched cleanly (AAPL, MSFT, NVDA, GOOGL,
  AMZN flagged for earnings, plus IWM, GLD, TLT), but no watchlist name reports today, so the
  section is omitted rather than shipped empty.
- **Band table:** one row per issuer at the scanner's issuer-level cap, sorted descending; the
  62-name band was filtered mechanically on the description (preferred, notes, bonds,
  depositary, perps, warrants, units, trusts and income lines excluded) and 11 candidates
  narrowed to 10 rows, because HEICO's two share classes carry the same issuer-level cap.
  **HEI is published at the issuer-level $40.76B and HEI.A is named here instead of taking a
  second row** - Yahoo's per-class figure for HEI reads $48.43B, an 18.8% spread against the
  scanner's issuer-level number, which is the known multi-class trap: Yahoo computes each
  class's total shares at that class's price and neither figure is the company cap. The other
  nine band caps were cross-checked against Yahoo quote pages and agree within 1.9% (FNV 0.07%,
  CVE 0.14%, TEVA 1.89%, ZS 0.01%, NTRA 0.01%, FER 1.27%, TRI 0.04%, WCN 0.11%, VIK 0.01%).
- **Three band rows are non-US issuers with US-listed lines** - CVE (Canada), TEVA (Israel) and
  FER (Spain), all on NYSE or NASDAQ, none an OTC ordinary line, so they belong in this table
  rather than in Pass B.
- **The band is a lower bound** on the excluded set: a US reporter below $40B market cap is out
  of scope and its absence does not mean it did not report. The per-day count of sub-$40B
  reporters was not enumerated - it would need a market-cap pull for every calendar row, which
  does not fit the discovery cutoff - and it is not estimated.
- **Rule B outcome:** no candidate was published on an aggregator's claim alone, and no name was
  excluded on Rule B. Every date that reached a table was a date that two independent calendars
  agreed on, and the standing-list dates were taken from the issuers' own market release stamps.
  No issuer confirmed a date that contradicted the calendars for this fire, so there is no
  date-confirmed exclusion to record.
- **No consensus figures, reaction columns or prior results are published** - there is no roster
  row to carry them, so `reaction_ranked` is published as `true` over an empty table and no
  `reaction_degraded` count is declared. The reaction helper was fetched at run time and was
  not needed.
- **Source health:** the Yahoo quote API (`v7/finance/quote`) answered `Unauthorized` from
  this egress, so band caps come from the TradingView scanner and Yahoo's quote PAGES carry the
  cross-check; the Nasdaq earnings-calendar API did not answer at all (a blocked origin, not a
  429); and the EarningsWhispers calendar page now renders its roster in JavaScript with no
  server-side rows, so it was not used. None of those three failures degraded the output, because
  the roster, the floor and the band were all carried by sources that did answer - which is why
  this artifact reports no degraded sources.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,865 of 5,446 (62 in the band, 417 at or above the floor, 102 with no cap) |
| Yahoo Finance earnings calendar | `https://finance.yahoo.com/calendar/earnings?day=2026-12-24` | ok | 17 events for the fire date, every one after the close or with no time supplied; largest market cap $2.01B (DRVN); 0 index members and 0 names at or above the floor |
| TradingView america scanner - release stamps | `scanner.tradingview.com/america/scan`, filter `earnings_release_next_date` on 2026-12-24 over all US names (`type`, `exchange match NASDAQ|NYSE|AMEX`, `close > 1`) | ok | 4 US names stamped for the day (DRUG, LMNR, ENGN, JOB), all under $400M; a second call restricted to `market_cap_basic > 40B` returned 0 rows, which is the completeness check for the roster |
| TradingView scanner - 15 non-US markets | `scanner.tradingview.com/<market>/scan` for taiwan, japan, korea, hongkong, australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands | ok | 19 issuers stamped for the fire date; none is one of the 48 standing candidates. Note: the sweep's stamps can be wrong on a single name, so every published row would still need issuer confirmation - none was published |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three templates (`NyseSymbol`, `NasdaqSymbol`, `BZX link`); control symbols BRK.B, GOOGL, GOOG, FOX and CBOE all present |
| Yahoo quote pages - cap cross-check | `https://finance.yahoo.com/quote/<SYM>/` for the 10 band names | ok | 9 of 10 agree with the scanner within 1.9%; HEI spread of 18.8% is the multi-class trap and is flagged in the notes |
| Yahoo quote API | `query1.finance.yahoo.com/v7/finance/quote` | degraded | Answers `Unauthorized` from this egress, so it served no field; the band caps come from the scanner instead |
| Nasdaq earnings-calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-24` | blocked | No response (curl exit 92 / HTTP 000) - a blocked origin from this egress, not a rate limit; the roster was carried by the two working calendars above |
| EarningsWhispers calendar | `https://www.earningswhispers.com/calendar/20261224` | degraded | The page now renders its roster in JavaScript - the server-side HTML carries no rows - so it could not serve the roster; it was replaced by the Yahoo day page and the TradingView sweeps |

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
