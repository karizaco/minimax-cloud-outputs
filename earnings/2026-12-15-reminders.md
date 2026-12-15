---
date: 2026-12-15
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:32
source: EarningsWhispers earnings calendar + Nasdaq earnings calendar + Yahoo Finance + TradingView scanner
primary_source: Yahoo Finance (EPS est, revenue est, prior result) | TradingView scanner (market cap, issuer-level USD) | EarningsWhispers + Nasdaq (release timing)
status: ok
degraded_sources: 2
pending_count: 1
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
reaction_degraded: 0
implied_move_unavailable_rows: 1
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=24 s_and_p_500_hits=1 bigcap_hits=1 us_roster_rows=1 band_rows=4
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5464 below_band_us=4886 band_us=66 at_or_above_floor_us=407 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Tue 2026-12-15

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500 constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to $50B** - is published in the *Just below the line* table so the cliff is visible. **A US reporter below $40B market cap is out of scope for this reminder: it is not on this list, and its absence does not mean it did not report.** Of the scanner's **5,464** US names, **4,886** are below the $40B band floor and therefore out of scope, **66** sit in the $40B-$50B band, **407** are at or above the $50B floor, and **105** carry no market cap at all.
- **One name matters today: Nordson (NDSN).** It is the only S&P 500 constituent on today's calendar, and its own November 6 release confirms Q4 and fiscal-year 2026 results **after the close on December 15**. Reaction score **3.60** (its own 4-report average move; no usable implied move pre-open, see Notes).
- **HEICO (HEI) also reports today, but it sits below the floor.** Its issuer-level cap is **$42.6B**, inside the $40B-$50B band, so it is published in the *Just below the line* table rather than the roster - the reader who cares about HEICO still sees it.
- **Nothing else is in scope.** The two independent US calendars carried **24** names between them; every one of the other 23 is far below the $40B band floor, one foreign issuer's US line (BHP) was excluded on a date that its own financial calendar contradicts, and no standing-list non-US issuer carries a December 15 stamp.

## Your watchlist

The published watchlist was fetched this run (8 tickers: AAPL, MSFT, NVDA, GOOGL, AMZN with `earnings_flag: true`, plus IWM, GLD, TLT). **None of them reports on Tuesday, December 15, 2026.** The scanner's next-release stamps put MSFT at 2027-01-26, GOOGL at 2027-02-02, AAPL and AMZN at 2027-02-04 and NVDA at 2027-02-24; IWM, GLD and TLT carry no earnings date. The table is not shipped because an empty watchlist table reads as a bug.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NDSN | Nordson Corporation | AMC, after the close | 3.46 | $828.93M | $18.08B | -0.45 | 34.64 | 3.60 | n/a | beat | 3.60 | pending | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

No standing-list candidate carries a December 15 release date. Twenty non-US markets were swept for next-release date stamps (Japan, Korea, Taiwan, Hong Kong, Australia, Canada, Brazil, Singapore, India, UK, Germany, Switzerland, France, Italy, Spain, the Netherlands, Denmark, Sweden, Norway, Mexico) and **zero** standing-list issuers matched. The three foreign issuers that do appear on the US calendar through a US line - EH (EHang Holdings, $205M ADR), OGI (Organigram Global, $81M) and EDSA ($26M) - are micro-caps far below the $40B band floor and are not standing-list candidates, so none is published.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| UI | Ubiquiti Inc. | $44.1B | no |
| HEI | HEICO Corporation | $42.6B | yes - AMC, Dec 15 |
| NTRA | Natera, Inc. | $42.0B | no |
| ZS | Zscaler, Inc. | $41.6B | no |

## Notes

- **Ranked by reaction potential, not by market cap.** The roster has one row, so the ranking is trivial - but the score is the measured composite, not a size proxy.
- **NDSN's implied move could not be measured, and it was not estimated.** The Cboe delayed-quote chain for NDSN resolves, but the file this egress receives is stamped **2026-11-23 01:37 ET** and carries a **$307.22** close, while NDSN's actual December 14 close is **$324.52** - a three-week-old snapshot. Its 2026-12-18 expiry is the right expiry for an AMC event on December 15 and the 320-strike straddle prices at $24.85, but that is a **7.66% move against a stale $307 spot**, not today's implied move, so it is not published. Per the contract's substitution rule the implied move is published as `n/a` and the score uses the average move: `0.6 x 3.60 + 0.4 x 3.60 = 3.60`. No row is missing a score (`reaction_degraded: 0`); the one column that could not be computed is flagged as `implied_move_unavailable_rows: 1`. **The implied move was not estimated from any other number.**
- **NDSN's prior result** is a **beat** - the quarter ended 2026-07-31 (reported 2026-08-19), surprise **+5.03%** versus consensus, source **Yahoo `earningsHistory`** with the latest quarter-end selected, not the first array element. The 3.60% average absolute move is the mean over the **last 4 reports** (2026-08-19, 2026-05-20, 2026-02-18, 2025-12-10) measured from Yahoo daily bars against past report dates; the sample size is published as the contract requires.
- **NDSN's date and timing come from the issuer.** Nordson's own November 6, 2026 release states it "will release fourth quarter and fiscal year 2026 earnings on December 15, 2026, after the close of the market". Nasdaq's calendar carries `time-after-hours`, EarningsWhispers files NDSN under *Reporting After the Close*, and the scanner's next-release stamp is 2026-12-15 16:00 ET. All four agree.
- **One aggregator item contradicts the issuer and was not published.** A squawknews "EARNINGS ARTICLE" carries a **December 14** timestamp with Q4 figures - EPS $3.25 against a $3.09 consensus - which no live consensus for this quarter supports (**$3.46-$3.53**), and it quotes "FY2026 guidance" inside a Q4 FY2026 article, which is internally inconsistent. Yahoo `earningsHistory` still ends at the quarter ended 2026-07-31, EDGAR shows no 8-K after November 4, and the issuer's press feed still carries only the December 3 dividend notice. It was treated as a stale placeholder, not a print.
- **NDSN's estimates agree across sources.** EPS est **$3.46** (Yahoo `earningsTrend`, period 0q ending 2026-10-31, 7 analysts) and **$3.46** on the Nasdaq calendar and on MarketBeat; revenue est **$828.93M** (Yahoo, 7 analysts) against **$828.63M** on MarketBeat. The dissenting cluster is Zacks/consensus-compiler figures at **$3.53** EPS and **$845.5M** revenue (el-fondo $845.7M, chartmill $845.54M) - an EPS spread of **2.0%** and a revenue spread of **2.0%**, at the Rule C tolerance line, so both are noted rather than silently averaged.
- **Market cap is the scanner's issuer-level figure: $18.08B.** Yahoo's `quoteSummary` prints **$18.08B** for the same name (a match to four decimals) and the Nasdaq calendar prints **$18.16B** - a **0.4%** spread, inside the 5% tolerance, not flagged.
- **HEICO is one row, not two, and it is a band row.** HEI and HEI.A are the same issuer; the scanner puts the issuer-level cap at **$42.62B** (HEI) and **$42.31B** (HEI.A). HEI.A is named here and dropped as a second row. HEICO's own December 1, 2026 release confirms Q4 FY2026 results on **December 15 after the NYSE close**.
- **HEICO's market cap is spread across sources and the spread is flagged.** Yahoo prints **$51.01B** for HEI and the Nasdaq calendar **$50.86B** - both computed as total shares times that class's price, which is the known per-class artifact on a two-class issuer. The scanner's issuer-level **$42.62B** is the figure the floor is applied with, so HEICO lands in the band rather than the roster: a **19.7%** spread against the scanner figure. **A broken per-class cap is a reason to say so, never a reason to drop the row.**
- **BHP was excluded on Rule B, and the exclusion is recorded.** The Nasdaq calendar carries BHP (`time-not-supplied`, fiscal quarter ending Sep/2026, $188.7B on its calendar), which would be the only calendar row at or above the $50B floor. BHP's own financial calendar contradicts the date - its next events are the **Operational Review for the quarter ended 31 December 2026 on 21 January 2027** and **FY2027 half-year results on 16 February 2027** - and the scanner's next-release stamp is 2027-01-27. The September fiscal quarter on the calendar row is a carried-forward quarter, not a December 15 release. A date the issuer does not confirm is a date that is not published; BHP is also a non-US issuer whose US line belongs to the non-US table.
- **The band table holds four rows because only four qualify.** Of the **66** names the scanner places in the $40B-$50B band, the ones that are US-domiciled common shares, not already S&P 500 members, and not non-common lines are UI, HEI, NTRA and ZS. The other 62 are foreign issuers' US lines (ONC Switzerland, HLN UK, MT Luxembourg, TEVA Israel, HMC Japan, WCN Canada, CVE Canada, SE Singapore, NOK Finland, VIK Bermuda, TRI Canada, FER Netherlands, FNV Canada, ABEV Brazil, WDS Australia), S&P 500 members who are already in the roster's scope (AZO, TFC, HUM, XEL, OXY, LHX, COHR, ETR, TKO, IQV, VEEV, VST, ROP, MSCI, WAT, ADSK, DVN, FANG, LYV, EBAY, ROK, YUM, KDP, BKR, EXC, WAB, PYPL, XYZ, RKT, ED, CMG, A, F, FERG, BIIB, AMP, VTR, FITB and others), or non-common lines excluded by the mechanical denylist (FITB/PI, FITB/PM, FITB/PK, FITB/PA, STT/PG - depositary and preferred lines). The band is a **lower bound** on the excluded set - names below $40B are excluded by the band, not by the floor - and the per-day count of reporters below the band was **not enumerated**.
- **S&P 500 membership was verified against the live constituent list**, not from memory: Wikipedia's `List_of_S&P_500_companies` wikitext parsed for all three symbol templates (`{{NyseSymbol}}`, `{{NasdaqSymbol}}`, `{{BZX link}}`) = **503 symbols**, with the control check passed (BRK.B, GOOGL, GOOG, FOX, CBOE all present). The 503-name scan against December 15 earnings stamps returned **one** hit: NDSN.
- **Calendar completeness.** `calendar_rows=24` is the union of the two independent US calendars - Nasdaq's 21 rows and EarningsWhispers' 10 names, 7 of them overlapping. A scanner sweep added six further US names (USAU, HUCK, EDSA, HSCS, OCCIN, OCCIM), every one of them a micro-cap below the $40B band floor. `s_and_p_500_hits=1` (NDSN). `bigcap_hits=1` (BHP at $193.6B issuer-level on the scanner) - **not published, on Rule B, for the reason given above**. `us_roster_rows=1`, `band_rows=4`.
- **Scanner call count: roughly 110 TradingView POSTs** - and that is a drift worth naming. The rule says ONE universe pull, and one was made; the bulk was three **overlapping** market sweeps for the Pass B and already-reported checks (28 + 26 + 20 = 74 POSTs over 20 markets, each superseding the last) plus diagnostic probes on the scanner's filter syntax, the S&P 500 lookups in 6 batches, and 4 targeted name pulls. Published so the next fire sees it: the next run should reuse the date-window sweeps and skip the probes.
- **No in-scope name printed before 06:00 ET.** A release-date sweep of the same 26 markets found no name stamped between 00:00 and 06:00 ET on December 15, so the *Already reported* table is omitted rather than shipped empty.
- **Ticker convention:** primary listing first, US line in parentheses. The roster and the band are US-listed, so plain US symbols are correct here.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,886 of 5,464 (66 in the band, 407 at or above the floor, 105 with no cap) |
| EarningsWhispers calendar | `earningswhispers.com/calendar/20261215` | ok | server-rendered; 10 companies, 5 before the open and 5 after the close; sections sliced by heading |
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-15` | ok | 21 rows; the cross-check for the roster, and the source of the NDSN EPS forecast, the BHP row and the per-class HEI market cap |
| TradingView universe pull | `scanner.tradingview.com/america/scan`, `exchange match ^(NASDAQ|NYSE|AMEX)$`, `type match ^(stock|dr)$`, `close > 1` | ok | one universe pull; `totalCount` 5,464 with the filter, 6,054 before the `close > 1` cut; `market_cap_basic` used for every cap and for the band order |
| TradingView population counts | same scanner, `range [0,1]` with one filter added per call | ok | 5,464 with a cap, 4,886 below $40B, 407 at or above $50B, 66 in the band, 105 with no cap - the four numbers decompose the population exactly |
| TradingView date sweeps | `scanner.tradingview.com/<market>/scan`, `earnings_release_next_date` window (epoch) on 26 markets | audit | three overlapping sweeps (28 + 26 + 20 markets) where ~20 would do; the `next_date` column is an epoch, which is what made the sweep precise |
| Yahoo `earningsTrend` / `earningsHistory` | `query1.finance.yahoo.com/v10/finance/quoteSummary/NDSN` (seeded cookie+crumb) | ok | EPS est $3.46 (period 0q, endDate 2026-10-31, 7 analysts), revenue est $828.93M (7 analysts); prior result beat, +5.03%, quarter 2026-07-31, latest quarter-end selected |
| Yahoo chart API | `query1.finance.yahoo.com/v8/finance/chart/NDSN?interval=1d` | ok | daily bars for the prior-day move (-0.45%), YTD (+34.64%) and the 4-report average absolute move (3.60%); last bar 2026-12-14 at $324.52 |
| Yahoo `v7/finance/quote` | `query1.finance.yahoo.com/v7/finance/quote` | degraded | `Unauthorized` from this egress with and without a crumb - market cap taken from the TradingView scanner, with the Nasdaq calendar as the cross-check |
| Cboe delayed-quote chain | `cdn-api.cboe.com/api/global/delayed_quotes/options/NDSN.json` | degraded | 238 contracts parsed and the 2026-12-18 expiry is the right one, but the file's own timestamp is **2026-11-23 01:37 ET** with a $307.22 close against a $324.52 spot - a stale snapshot, so the implied move is published as `n/a` and the score falls back to the average move |
| Nordson investor newsroom | `nordson.com/en/About-Us/Newsroom/Corporate-News/Nordson-Corporation-Announces-Earnings-Release-and-Webcast-for-Fourth-Quarter-Fiscal-Year-2026` and `investors.nordson.com/rss/pressrelease.aspx` | ok | issuer-owned: results released December 15, 2026, after the close of the market; the press feed's latest item is still the December 3 dividend notice |
| EDGAR submissions | `data.sec.gov/submissions/CIK0000072331.json` (Nordson) | ok | no 8-K after 2026-11-04 - the company has not filed its Q4 release, which is the tiebreaker against the squawknews article |
| HEICO release | ACCESS Newswire release of December 1, 2026, syndicated by Globe and Mail | ok | issuer-owned: Q4 FY2026 results released December 15, 2026, after the NYSE closing |
| BHP financial calendar | `bhp.com/investor-centre/financial-calendar` | ok | issuer-owned: next events are the Operational Review on 21 January 2027 and FY2027 half-year results on 16 February 2027 - the December 15 calendar row is not confirmed |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols from all three templates; control check BRK.B / GOOGL / GOOG / FOX / CBOE all present |
| Watchlist | `api.github.com/repos/karizaco/minimax-cloud-outputs/contents/refs/watchlist.yaml?ref=main` | ok | fetched, 8 tickers, none reporting today - section written in prose instead of an empty table |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name (Nordson's own November 6 release; HEICO's own December 1 release); aggregator-only dates were not published, and the one aggregator date that contradicted the issuer was excluded and recorded.
- Reaction columns computed from measured bars, past report dates and option chains; a value that could not be measured is published as `n/a` and never estimated from market cap, a peer name or a guess.
- One issuer per row; the three tables do not overlap; the ticker is the primary listing with the US line in parentheses.
- The market-cap floor is published in the front matter, in the TL;DR and in Source health, and the counts add up.
