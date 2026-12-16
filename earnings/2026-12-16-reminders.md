---
date: 2026-12-16
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 07:17
source: Nasdaq earnings calendar + EarningsWhispers earnings calendar + TradingView america scanner + issuer IR releases and Form 8-K + EDGAR
primary_source: TradingView scanner (market cap, issuer-level USD) | EarningsWhispers (EPS est, revenue est, release timing) | issuer IR releases and Form 8-K (report dates and release times) | Nasdaq earnings calendar (second EPS estimate, cross-checked market caps)
status: ok
degraded_sources: 2
pending_count: 3
already_reported_count: 1
non_us_count: 1
reaction_ranked: true
band_low_usd: 40000000000
reaction_degraded: 0
implied_move_unavailable_rows: 3
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=55 s_and_p_500_hits=3 bigcap_hits=1 us_roster_rows=3 band_rows=4
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5453 below_band_us=4878 band_us=68 at_or_above_floor_us=404 no_cap_us=103 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Wed 2026-12-16

**DEGRADED 2 · Earnings reminder Dec 16 · no implied moves; Cboe stale, Yahoo 429**

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500 constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to $50B** - is published in the *Just below the line* table so the cliff is visible. **A US reporter below $40B market cap is out of scope for this reminder: it is not on this list, and its absence does not mean it did not report.** Of the scanner's **5,453** US names, **4,878** are below the $40B band floor and therefore out of scope, **68** sit in the $40B-$50B band, **404** are at or above the $50B floor, and **103** carry no market cap at all.
- **Three names carry the US roster today, and the biggest one is the quietest.** Jabil (JBL) reports **before the open**, Lennar (LEN) **after the close**, and Progressive (PGR) **before the open** - but Progressive's event is its monthly operating release, not an EPS print, so its reaction potential is the smallest of the three at **2.23** against Lennar's **3.44** and Jabil's **3.33**. The ranking is reaction potential, not size: PGR at **$127.28B** is four times Lennar's **$16.93B** and ranks last.
- **Progressive is the hard case of the day, and it is in scope.** It is an S&P 500 constituent and a $127B issuer, but **neither Nasdaq's nor EarningsWhispers' December 16 calendar carries it, and the scanner's next-release stamp points at January 27, 2027** - the Q4 quarterly. It was found on the issuer's own IR events page ("The Progressive Corporation November Earnings Release, December 16, 2026") and its EDGAR cadence confirms it: the November 18 release reported the **month ended October 31, 2026**, so the December 16 release is the **month ended November 30, 2026**.
- **Nidec already printed before this fire.** Nidec Corporation (6594.T / OTC: NJDCY) released its six months to September 30, 2026 at **03:03 ET** - three hours before the 06:00 ET snapshot - so it is in the *Already reported* table, not in the pending list.
- **Nothing else is in scope.** The six calendars swept carry **55** distinct names between them; every one of the other 52 is far below the $40B band floor, and no standing-list non-US issuer carries a December 16 release.

## Your watchlist

The published watchlist was fetched this run (8 tickers: AAPL, MSFT, NVDA, GOOGL, AMZN with `earnings_flag: true`, plus IWM, GLD, TLT). **None of them reports on Wednesday, December 16, 2026.** The scanner's next-release stamps put MSFT at 2027-01-26, GOOGL at 2027-02-02, AAPL and AMZN at 2027-02-04 and NVDA at 2027-02-24; IWM, GLD and TLT carry no earnings date. The table is not shipped because an empty watchlist table reads as a bug.

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| 6594.T (NJDCY) | Nidec Corporation | Dec 16, 2026, 03:03 ET (09:03 JST) | H1 FY2026 (six months ended Sep 30, 2026), IFRS: net sales JPY1,534,941M, +17.6% YoY; operating profit JPY162,075M, +74.0%; profit attributable to owners of the parent JPY96,181M, +215.1% | not measured - the issuer's release carries no consensus comparison and no comparable consensus figure was found in the sources read | ADR (OTC) |

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LEN | Lennar Corporation Class A | AMC, after the close | 1.44 | $8.61B | $16.93B | -1.95 | -31.43 | 3.44 | n/a | miss | 3.44 | pending | - |
| JBL | Jabil Inc. | BMO, before the open | 4.00 | $11.03B | $24.38B | 1.75 | -1.18 | 3.33 | n/a | beat | 3.33 | pending | - |
| PGR | The Progressive Corporation | BMO, before the open (inferred) | n/a | n/a | $127.28B | 0.10 | 3.87 | 2.23 | n/a | n/a | 2.23 | pending | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|
| 6594.T | Tokyo Stock Exchange | Nidec Corporation | Dec 16, 2026, 09:03 JST (03:03 ET) | NJDCY (OTC ADR) | ADR (OTC) | reported |

No standing-list candidate carries a pending December 16 release. The standing list (48 names across 21 markets - Japan, Korea, Taiwan, Hong Kong, Germany, the UK, France, Switzerland, Spain, Denmark, the Netherlands, Canada, Australia, Brazil, Singapore) was swept for next-release stamps on December 16 and **zero** matched; the next dates run from 2027-01-21 (TSMC) to 2027-05-07 (Macquarie). The only non-US issuer that printed before this fire is Nidec, published above by its primary listing.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| UI | Ubiquiti Inc. | $43.59B | no |
| NTRA | Natera, Inc. | $43.13B | no |
| ZS | Zscaler, Inc. | $42.42B | no |
| HEI | HEICO Corporation | $41.50B | no - reported Dec 15, AMC |

## Notes

- **Ranked by reaction potential, not by market cap.** The scores are measured composites: 0.6 x average absolute move + 0.4 x implied move. No implied move could be measured for any row, so the contract's substitution rule applies and every score is the average move alone.
- **No implied move could be measured, and none was estimated.** The Cboe delayed-quote chain resolves from this egress but the file it serves is stamped **2026-11-23 17:02:43** and its earliest expiry is 261127 (November 27, 2026) - there is no December 16 expiry in it and the underlying quote is a three-week-old snapshot. Pricing a straddle against that stale spot would produce a number, not a measurement, so every implied move is published as `n/a`, the score falls back to the average move, and the gap is flagged as `implied_move_unavailable_rows: 3`. **The implied move was not estimated from any other number.**
- **Progressive's average move is measured on MONTHLY releases, because tomorrow's event is a monthly release.** The four most recent monthly earnings releases (Nov 18, Sep 18, Aug 19, Jun 17, 2026) moved PGR **-2.64%, -1.30%, +4.84%, -0.12%**, an average absolute move of **2.23**. The same four-report window over the QUARTERLY prints (Oct 14, Jul 15, Apr 15, Jan 28, 2026) is **4.56** - roughly double. **The 2.23 is the number published, because a monthly release is what Progressive prints tomorrow; the 4.56 is the number to watch on January 27, 2027**, when the Q4 and full-year print is due. The convention is stated rather than blended, and both figures are published so the reader can see the gap.
- **The monthly cadence is proven from the filings, not inferred.** EDGAR shows Progressive's monthly releases on Form 8-K under **item 7.01** with the exhibit named for the month just ended: the November 18 filing carries `pgr202610ex99earningsrelea.htm` (October results), September 18 carries `pgr202608ex99earningsrelea.htm` (August results) and August 19 carries `pgr202607ex99earningsrelea.htm` (July results). The quarterly prints are a separate **item 2.02** stream (Jan 28, Apr 15, Jul 15, Oct 14, 2026). The August 10 item-7.01 filing (`progressivereinsurancedisc.htm`) is a reinsurance disclosure, not a results release, so it is not counted in the monthly average.
- **Progressive's estimate and prior-result cells are `n/a` because the event has no consensus to compare.** A monthly operating release carries no EPS consensus, so no EPS or revenue estimate is published for it and no "beat/miss" is asserted - the cell would be a comparison against nothing. For the record, the last **quarterly** print (October 14, 2026) was a **beat, +4.36%**, on the quarter ended 2026-09-30 (Yahoo `earningsHistory`). No consensus EPS figure was found for the monthly release in any source read.
- **Progressive's release time is inferred, and is labelled as such.** The issuer's IR events page names the date (December 16, 2026) but publishes no hour. The three most recent monthly prints were furnished on Form 8-K at **09:00 ET** (Nov 18), **07:38 ET** (Sep 18) and **08:08 ET** (Aug 19) - all before the 09:30 open - so "before the open" is the pattern, not a confirmed hour. The row says "BMO, before the open (inferred)" for that reason.
- **Progressive was found where the calendars were not.** It is absent from **Nasdaq's** and **EarningsWhispers'** December 16 calendars and from the scanner's December 16 date sweep, and the scanner's `earnings_release_next_date` for PGR reads **2027-01-27 07:00 ET** - the Q4 quarterly. It is published because the issuer's own IR events page names the December 16 release and the stockevents calendar carried it in this run. **A name that two aggregators and the scanner all miss is still a name, and the issuer is the authority that outranks all three.**
- **Prior-day and YTD are measured through the December 15 session, because that is the last completed session.** The reaction helper's Yahoo bars stop on December 14, so those two columns are computed from venue-sourced closes - Nasdaq's historical table, corroborated by the CNBC/CTA quote service - with December 15 closes of JBL **$237.56**, LEN **$71.46** and PGR **$220.33**. YTD bases are the first 2026 closes: JBL $240.39, LEN $104.22, PGR $212.12.
- **Jabil's EPS estimate has a 13% spread and it is flagged, not averaged.** EarningsWhispers publishes **$4.00** (non-GAAP) while Nasdaq's calendar prints **$3.54** - Nasdaq's figure is GAAP-leaning, and the spread is well outside the 2% Rule C tolerance, so both are published rather than blended. Jabil's own September 30 guidance (**non-GAAP $3.80-$4.20**, revenue **$10.6B-$11.4B**) brackets the $4.00 consensus, and EarningsWhispers' whisper is **$4.20** - above consensus. Revenue estimate **$11.03B** (EarningsWhispers) sits inside the company's own guided range.
- **Lennar's estimates agree.** EPS **$1.44** (EarningsWhispers; Nasdaq prints the same $1.44 from 7 estimates, Bloomberg $1.46 - a 1.4% spread, inside tolerance) and revenue **$8.61B** (EarningsWhispers; Bloomberg $8.69B - 0.9%). The EarningsWhispers whisper is **$1.37**, *below* the $1.44 consensus, so the setup is a whisper-lower, consensus-higher print - the mirror image of Jabil. Lennar missed last quarter by **-4.52%**.
- **Market cap is the scanner's issuer-level figure, and two spreads are worth naming.** JBL **$24.38B** (scanner) against **$25.74B** on Nasdaq's summary endpoint - a **5.6%** spread, just outside the 5% tolerance, flagged here. LEN **$16.93B** against $17.06B (0.8%). PGR **$127.28B** against $127.63B (0.3%). HEICO is the known per-class artifact again: the scanner's issuer-level figure is **$41.50B** while Nasdaq's summary prints **$47.64B**, because Nasdaq multiplies one class's price by total shares. **A broken per-class cap is a reason to say so, never a reason to drop the row.**
- **The band table holds four rows because only four qualify, and the count adds up.** Of the **68** names the scanner places in the $40B-$50B band, **39** are already S&P 500 members, **9** are non-common lines that the mechanical denylist removes (XELLL junior subordinated notes; TFC/PI, TFC/PO, TFC/PR and STT/PG depositary shares; FITB/PA, FITB/PI, FITB/PK, FITB/PM preferred depositary shares), and **15** are foreign issuers' US lines (ONC Switzerland, FNV Canada, TEVA Israel, CVE Canada, HMC Japan, SE Singapore, FER Netherlands, TRI Canada, NOK Finland, MT Luxembourg, WCN Canada, ABEV Brazil, VIK Bermuda, HLN UK, CHT Taiwan) whose home-market domicile puts them in the non-US universe - each one cross-checked on EDGAR's state of incorporation, not on the scanner's country field alone. That leaves **UI, NTRA, ZS and HEI**. HEI and HEI.A are one issuer at one cap and are published as **one row**. The band is a **lower bound** on the excluded set - names below $40B are excluded by the band, not by the floor - and the per-day count of reporters below the band was **not enumerated**.
- **The S&P 500 list was verified against the live constituent list**, not from memory: Wikipedia's `List_of_S&P_500_companies` wikitext parsed for all three symbol templates (`{{NyseSymbol}}`, `{{NasdaqSymbol}}`, `{{BZX link}}`) = **503 symbols**, with the control check passed (BRK.B, GOOGL, GOOG, FOX, CBOE all present). The 503-name scan against December 16 earnings stamps returned **three** hits: JBL, LEN and PGR.
- **Calendar completeness.** `calendar_rows=55` is the union of six calendars: Nasdaq (19 rows), EarningsWhispers (12 names - 7 before the open, 5 after the close), Bloomberg (8), stockevents (30), quarter-results (22) and a TradingView sweep (9). `s_and_p_500_hits=3`, `bigcap_hits=1` (PGR, the only calendar row at or above the $50B floor), `us_roster_rows=3`, `band_rows=4`. The scanner's own December 15-17 date sweep returned 63 names, of which **24** stamp December 16 - and the only S&P 500 members among them are JBL and LEN. Every name at or above $50B in that three-day window (Micron $952.1B, Accenture $134.4B, Cintas $86.0B, Nike $50.2B) reports on **December 17**, not today.
- **Two non-US candidates carried by EarningsWhispers were excluded on Rule B, and both exclusions are recorded.** **METRO AG** (MTTRY) is filed under December 16 as "expected", but its own financial calendar puts the Annual 2026 earnings release and the presentation on **17/12/2026** at 09:00. **TRANSAT A T** (T.TRZ) is filed under December 16 as "expected", but the issuer's own December 10 media advisory says the Q4 results for the quarter ended October 31, 2026 "will be released **on December 17, 2026**", with the call the same morning at 10:00 a.m. ET. Two aggregators said December 16; the issuers said December 17. The issuers win.
- **Two pre-fire candidates the scanner stamped were not published, because no issuer confirmation was obtained.** Top Glove (Malaysia) and Panthera Resources (UK) carry December 16 stamps that fall before the 06:00 ET fire, but neither date was confirmed on an issuer-owned page, and both are far below the $40B band floor. Rule B forbids publishing a date that the issuer does not confirm, so neither is published as a row.
- **Two sources were degraded and are named rather than hidden.** **Yahoo Finance** answered **429 Too Many Requests** on every endpoint tested at the snapshot (`v7/finance/quote`, `v10/finance/quoteSummary`, `v8/finance/chart`); the prior-result fields come from an earlier Yahoo `earningsHistory` read in this run that did answer, and the estimates come from EarningsWhispers and Nasdaq instead. The **Cboe** option chain served the stale 2026-11-23 file described above. Two calendar feeds also failed late in the run: the stockevents host stopped answering on a re-test (its December 16 capture, taken earlier in this run, stands, and the PGR row it carries is independently confirmed on the issuer's own IR page), and MarketBeat, Zacks and Yahoo's own calendar page are blocked from this egress.
- **Scanner call count: roughly 60 TradingView POSTs** - one universe pull, one 68-row band pull, five count-only calls for the floor decomposition, one 63-row three-day date sweep, 37 per-market date sweeps across the global calendar, and the standing-list Pass B sweep. The floor counts were re-measured live at the snapshot and reproduce exactly: 5,453 = 4,878 below the band + 68 in the band + 404 at or above the floor + 103 with no cap.
- **Ticker convention:** primary listing first, US line in parentheses. The roster and the band are US-listed, so plain US symbols are correct here; Nidec is published by its primary listing (6594.T) with its OTC ADR (NJDCY) in parentheses.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,878 of 5,453 (68 in the band, 404 at or above the floor, 103 with no cap) |
| TradingView universe pull | `scanner.tradingview.com/america/scan`, `exchange match ^(NASDAQ|NYSE|AMEX)$`, `type match ^(stock|dr)$`, `close > 1` | ok | one universe pull; `totalCount` 5,453 with the filter; `market_cap_basic` used for every cap and for the band order |
| TradingView population counts | same scanner, `range [0,1]` with one filter added per call | ok | 5,453 with the exchange/type/close filter, 5,350 carrying a cap, 4,878 below $40B, 404 at or above $50B, 68 in the band, 103 with no cap - the four numbers decompose the population exactly |
| TradingView band pull | same scanner, `market_cap_basic in_range [40B, 50B]` | ok | all 68 band rows pulled in one call (`totalCount` 68) and classified in python - the scanner rejects `type in (...)`, so the depositary and preferred lines were filtered locally |
| TradingView date sweeps | `scanner.tradingview.com/<market>/scan`, `earnings_release_next_date` window (epoch) | audit | 37 markets for the global calendar plus the standing-list sweep; the `next_date` column is an epoch, which is what made the sweeps precise. The Dec 15-17 US sweep returned 63 names, 24 of them stamped Dec 16 |
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-16` | ok | 19 rows; the cross-check for the roster, the source of the second EPS estimate (JBL $3.54, LEN $1.44) and the calendar market caps |
| Nasdaq quote summary | `api.nasdaq.com/api/quote/<sym>/summary?assetclass=stocks` | ok | issuer-level cap cross-check: JBL $25.74B, LEN $17.06B, PGR $127.63B, UI $43.85B, NTRA $43.36B, ZS $43.08B, HEI $47.64B (the per-class artifact); previous closes $237.56 / $71.46 / $220.33 match the historical table |
| EarningsWhispers calendar | `earningswhispers.com/calendar/20261216` | ok | server-rendered; 12 companies, 7 before the open and 5 after the close; sections sliced by heading |
| EarningsWhispers ticker pages | `earningswhispers.com/stocks/JBL` and `/stocks/LEN` | ok | release timing (JBL 7:30 AM ET, LEN 4:30 PM ET), consensus EPS ($4.00, $1.44), `Rev est` ($11.03B, $8.61B) and the whisper numbers ($4.20, $1.37) - all USD |
| Jabil investor newsroom | `investors.jabil.com/news/news-details/2026/Jabils-First-Quarter-of-Fiscal-Year-2027-Earnings-Announcement-Set` | ok | issuer-owned, December 2, 2026: Q1 FY2027 financials released Wednesday, December 16, 2026, **before the market opens**; conference call 8:30 a.m. ET |
| Lennar investor newsroom | `investors.lennar.com/press-releases/2026/12-02-2026-213019513` and `investors.lennar.com/earnings` | ok | issuer-owned, December 2, 2026: Q4 2026 earnings released **after the market closes on December 16, 2026**; conference call December 17 at 11:00 a.m. ET |
| Progressive investor relations | `investors.progressive.com/events/events/event-details/2026/The-Progressive-Corporation-November-Earnings-Release-2026` | ok | issuer-owned: "The Progressive Corporation November Earnings Release", **December 16, 2026**; no release hour published. The site 403s a scripted fetch, so the indexed page was read through search |
| EDGAR submissions and 8-K exhibits | `data.sec.gov/submissions/CIK0000080661.json` (Progressive) | ok | the monthly-release cadence: Nov 18 8-K item 7.01 with `pgr202610ex99earningsrelea.htm` (month ended Oct 31), Sep 18 (August), Aug 19 (July); quarterly prints are a separate item 2.02 stream (Oct 14, Jul 15, Apr 15, Jan 28) |
| Yahoo Finance | `query1.finance.yahoo.com` - `v7/finance/quote`, `v10/finance/quoteSummary`, `v8/finance/chart` | degraded | **429 Too Many Requests** on every endpoint at the snapshot; an earlier `earningsHistory` read in this run did answer and supplies the prior result, surprise and quarter (JBL beat +7.96%, LEN miss -4.52%, PGR quarterly beat +4.36%, all quarter-ended figures); market caps come from the scanner, with Nasdaq as the cross-check |
| Cboe delayed-quote chain | `cdn-api.cboe.com/api/global/delayed_quotes/options/JBL.json` (also LEN, PGR) | degraded | the file this egress receives is stamped **2026-11-23 17:02:43** with 261127 as its earliest expiry - a three-week-old snapshot with no December 16 expiry, so the implied move is published as `n/a` and the score falls back to the average move on all three rows |
| Stockevents calendar | `stockevents.com/calendar` (December 16 capture) | audit | the capture taken early in the run carries PGR; the host stopped answering on a re-test late in the run, and the PGR row is independently confirmed on the issuer's own IR page |
| MarketBeat / Zacks / Investing.com / Yahoo calendar page | - | degraded | blocked from this egress (403 / HTML shell); the estimates come from EarningsWhispers and Nasdaq instead |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols from all three templates; control check BRK.B / GOOGL / GOOG / FOX / CBOE all present |
| Watchlist | `api.github.com/repos/karizaco/minimax-cloud-outputs/contents/refs/watchlist.yaml?ref=main` | ok | fetched, 8 tickers, none reporting today - section written in prose instead of an empty table |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name (Jabil's own December 2 release; Lennar's own December 2 release; Progressive's own IR events page plus its Form 8-K cadence; Nidec's own December 16 release). Aggregator-only dates were not published, and the two aggregator dates that the issuers contradicted were excluded and recorded.
- Reaction columns computed from measured bars, past report dates and option chains; a value that could not be measured is published as `n/a` and never estimated from market cap, a peer name or a guess.
- One issuer per row; the tables do not overlap; the ticker is the primary listing with the US line in parentheses.
- The market-cap floor is published in the front matter, in the TL;DR and in Source health, and the counts add up.
