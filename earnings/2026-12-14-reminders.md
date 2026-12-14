---
date: 2026-12-14
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:14
source: EarningsWhispers earnings calendar + Nasdaq earnings calendar + Yahoo Finance + TradingView scanner
primary_source: Yahoo Finance (EPS est, prior result) | TradingView scanner (market cap, issuer-level USD) | EarningsWhispers (release time, revenue est)
status: ok
pending_count: 2
already_reported_count: 0
non_us_count: 1
reaction_ranked: true
band_low_usd: 40000000000
reaction_degraded: 0
implied_move_unavailable_rows: 1
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=17 s_and_p_500_hits=1 bigcap_hits=1 us_roster_rows=1 band_rows=4
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5469 below_band_us=4890 band_us=62 at_or_above_floor_us=412 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Mon 2026-12-14

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500 constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to $50B** - is published in the *Just below the line* table so the cliff is visible. **A US reporter below $40B market cap is out of scope for this reminder: it is not on this list, and its absence does not mean it did not report.** Of the scanner's **5,469** US names, **4,890** are below the $40B band floor and therefore out of scope, **62** sit in the $40B-$50B band, **412** are at or above the $50B floor, and **105** carry no market cap at all.
- **One name matters today: Oracle.** ORCL is the only S&P 500 constituent and the only US name at or above the $50B floor on Monday's calendar, and its own December 7 release confirms results **after the close** on December 14. Reaction score **7.57** (its own 4-report average move, no implied move available pre-open).
- **One non-US issuer with a US line: Abivax.** Its own IR financial calendar confirms Q3 2026 results on December 14; the US ADR (ABVX, Nasdaq) trades tonight.
- **Nothing else is in scope.** The US calendar carried 17 names; 16 of them are far below the floor and 1 is a preferred line of Oracle itself.

## Your watchlist

The published watchlist was fetched this run (8 tickers: AAPL, MSFT, NVDA, GOOGL, AMZN with `earnings_flag: true`, plus IWM, GLD, TLT). **None of them reports on Monday, December 14, 2026.** TradingView's next-release stamps put MSFT at 2027-01-26, GOOGL at 2027-02-02, AAPL and AMZN at 2027-02-04 and NVDA at 2027-02-24; IWM, GLD and TLT carry no earnings date. The table is not shipped because an empty watchlist table reads as a bug.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ORCL | Oracle Corporation | AMC 4:10 PM ET | 1.89 | $21.32B | $302.2B | 0.43 | -50.34 | 7.57 | n/a | beat | 7.57 | pending | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|
| ABVX.PA | Euronext Paris | Abivax SA | Dec 14, 2026, after the Euronext close (~22:05 CET / 4:05 PM ET) | ABVX (Nasdaq ADR) | ADR (US-listed) | pending |

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| UI | Ubiquiti Inc. | $44.1B | no |
| HEI | HEICO Corporation | $42.5B | no |
| ZS | Zscaler, Inc. | $42.3B | no |
| NTRA | Natera, Inc. | $41.2B | no |

## Notes

- **Ranked by reaction potential, not by market cap.** The roster has one row, so the ranking is trivial - but the score is the measured composite, not a size proxy.
- **ORCL's implied move could not be measured.** The Cboe delayed-quote chain for ORCL came back with 2,150 contracts and **zero bid/ask quotes** on every line (the file was pulled at 06:0x ET, before the US session opens), so an ATM straddle cannot be priced. Per the contract's substitution rule the implied move is published as `n/a` and the score uses the average move: `0.6 x 7.57 + 0.4 x 7.57 = 7.57`. **The implied move was not estimated from any other number.** No row is missing a score (`reaction_degraded: 0`); the one column that could not be computed is flagged as `implied_move_unavailable_rows: 1`.
- **ORCL's prior result** is a **beat** - EPS $1.92 vs $1.74 estimated, +10.45% surprise, quarter ended 2026-08-31 (reported 2026-09-10), source **Yahoo `earningsHistory`** (latest quarter-end selected, not the first array element). The 7.57% average absolute move is the mean over the **last 4 reports** (2025-12-10, 2026-03-10, 2026-06-10, 2026-09-10) measured from Yahoo daily bars against Nasdaq report dates; sample size published as the contract requires.
- **ORCL estimate sources disagree on basis, not on direction.** EPS est is **$1.89** (Yahoo `earningsTrend`, period 0q ending 2026-11-30, 34 analysts) and **$1.88** on EarningsWhispers (non-GAAP); the Nasdaq calendar prints **$1.56** for the same name - a **17% spread**, consistent with Nasdaq carrying a GAAP figure while Yahoo and EarningsWhispers carry an adjusted one. Revenue est **$21.32B** (Yahoo) against **$21.31B** on EarningsWhispers - no material spread.
- **Market cap is the scanner's issuer-level figure: $302.2B.** The Nasdaq calendar prints **$292.6B** for ORCL - a **3.3% spread**, inside the 5% tolerance, not flagged. Yahoo's `v7/finance/quote` endpoint answered `Unauthorized` from this egress, so market cap comes from the TradingView scanner (the same source as the band table, so caps and band order come from one row).
- **Oracle's own release confirms the date and the timing.** "Oracle Sets the Date for its Second Quarter Fiscal Year 2027 Earnings Announcement" (Oracle investor news, 7 December 2026): results released **Monday, December 14, after the close of the market**, conference call 4:00 p.m. Central (5:00 p.m. ET). EarningsWhispers carries the slot as 4:10 PM ET and Nasdaq as `time-after-hours`.
- **ORCL/PD (Oracle depositary preferred, $300.9B) was not published** - it is a non-common line of an issuer already in the roster, so it would be a duplicate row, not a second company.
- **Pass B - Abivax.** Its own IR financial calendar (`ir.abivax.com/financial-information/financial-calendar/`) and its January 2026 corporate-outlook release both carry **December 14, 2026 - Q3 2026 Financial Results**. The local slot is after the Euronext close: the issuer's own H1 2026 6-K was timestamped 22:05 CEST, and EarningsWhispers carries the US ADR slot at 4:05 PM ET - either way the print lands on **December 14 in US Eastern**. Abivax is not on the standing Pass B list, but it is on the US calendar through its Nasdaq ADR (ABVX, $6.3B), its date is confirmed on an issuer-owned page, and the reader has a US-tradeable line - so it is published rather than dropped.
- **Scanner call count: 56 TradingView POSTs** (1 universe pull, 3 targeted name pulls, 1 probe, 51 per-market sweeps). The Pass B sweep was repeated three times with widening windows - the first was rejected by the hour-boundary validator and the second was widened for robustness, but a third sweep was still issued. That is the drift the scanner-call rule exists to expose; the rule that matters (one universe pull) was honoured.
- **Pass B completeness** was checked with **17 per-market date sweeps** (taiwan, japan, korea, hongkong, australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands, denmark, italy), not 47 per-issuer fetches. **No standing-list candidate carries a December 14 stamp.** The sweeps also surfaced RWS Holdings, Ceconomy AG, Chesterfield Special Cylinders and 18 small Japanese issuers - none is a standing-list candidate, none clears the floor, and none has a US line, so none is published.
- **No in-scope name printed before 06:00 ET**, so the *Already reported* table is omitted rather than shipped empty.
- **The 16 other calendar names are out of scope, not missing:** ABVX ($6.3B, published in Pass B), KMTS, HTT, PLAY, AIV, ELVA, GDEV, LOT, CBAT, CURR, CSBR, ZDGE, HYFT, ARKR, GDC, IPST - every one of them below the $40B band floor. ZDGE is the only pre-market print (06:30 ET) and it is a $37M microcap.
- **Band table - 4 rows, not 5-10.** Only **four** US-domiciled common shares sit in the $40B-$50B band and are not S&P 500 members: UI, HEI, ZS, NTRA. The other 58 names in the band are foreign issuers' lines and are deliberately excluded (the 2026-11-12 measurement: PICC Property & Casualty Class H, DSV, Holcim, Swiss Re, Commerzbank, Danone, ArcelorMittal, Reckitt, Nokia, Jiangsu Hengrui - "none of them a US name"). Their domiciles were cross-checked against EDGAR, not against the scanner's country column alone: FNV, CVE, TRI, WCN (Canada), VIK (Bermuda), TEVA (Israel), FER (Netherlands), plus the ADR lines ONC, MT, HMC, SE, ABEV, WDS, HLN. The band is a **lower bound** on the excluded set - names below $40B are excluded by the band, not by the floor - and the per-day count of reporters below the band was **not enumerated**.
- **HEICO is one row, not two.** HEI and HEI.A are the same issuer; the scanner puts the issuer-level cap at $42.50B (HEI) and $42.46B (HEI.A). HEI.A is named here and dropped as a second row.
- **S&P 500 membership was verified against the live constituent list**, not from memory: Wikipedia's `List_of_S&P_500_companies` wikitext parsed for all three symbol templates (`{{NyseSymbol}}`, `{{NasdaqSymbol}}`, `{{BZX link}}`) = **503 symbols**, with the control check passed (BRK.B, GOOGL, GOOG, FOX, CBOE all present). The 503-name scan against December 14 earnings stamps returned **one** hit: ORCL.
- **Ticker convention:** primary listing first, US line in parentheses - `ABVX.PA (ABVX)`.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,890 of 5,469 (62 in the band, 412 at or above the floor, 105 with no cap) |
| EarningsWhispers calendar | `earningswhispers.com/calendar/20261214` | ok | server-rendered; 8 companies, 1 before the open and 7 after the close; sections sliced by heading |
| EarningsWhispers company pages | `earningswhispers.com/stocks/ORCL`, `/stocks/ABVX` (static `ewc` cookie) | ok | ORCL consensus $1.88 (non-GAAP), Rev est $21.31B, Dec 14 after the close; ABVX consensus -$1.27, Rev est $1.6M, Dec 14 after the close |
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-14` | ok | 17 rows; cross-check of the roster; carries ORCL EPS forecast $1.56 and market cap $292,576,690,000 (both noted as spread sources) |
| Yahoo `earningsTrend` / `earningsHistory` | `query1.finance.yahoo.com/v10/finance/quoteSummary/ORCL` (seeded cookie+crumb) | ok | EPS est $1.89 (period 0q, endDate 2026-11-30, 34 analysts), revenue est $21.32B (30 analysts); prior result beat (+10.45%, quarter 2026-08-31) |
| Yahoo chart API | `query1.finance.yahoo.com/v8/finance/chart/ORCL?interval=1d` | ok | daily bars for prior-day move (+0.43%), YTD (-50.34%) and the 4-report average absolute move (7.57%) |
| Yahoo `v7/finance/quote` | `query1.finance.yahoo.com/v7/finance/quote` | degraded | `Unauthorized` from this egress, with and without a crumb - market cap taken from the TradingView scanner instead and the Nasdaq calendar used as the cross-check |
| Cboe delayed-quote chain | `cdn.cboe.com/api/global/delayed_quotes/options/ORCL.json` | degraded | 2,150 contracts parsed (first expiry after the report date: 2026-12-18) but **zero bid/ask quotes** pre-open, so the ATM straddle cannot be priced - implied move published as `n/a`, score falls back to the average move per the contract's substitution rule |
| TradingView date sweeps | `scanner.tradingview.com/<market>/scan`, `earnings_release_next_date` window | ok | 17 markets swept; US hits: ORCL, ORCL/PD, ABVX, KMTS, PLAY, ELVA, CSBR, ZDGE. Scanner stamps are discovery only - every published name was confirmed on an issuer or a second calendar |
| TradingView universe pull | `scanner.tradingview.com/america/scan`, `exchange match NASDAQ|NYSE|AMEX`, `close > 1` | ok | 10,241 rows, `totalCount` 10,241; 5,469 after the `type in (stock, dr)` filter; issuer-level `market_cap_basic` for every cap and for the band order |
| Scanner call budget (unaudited rule) | 56 TradingView POSTs this fire: 1 universe pull + 3 targeted name pulls (S&P 500, band, watchlist) + 1 probe + **51 per-market Pass B sweeps** (15 + 15 + 17 markets + 4 spot markets) | degraded | The rule says ONE universe pull, and that part held. The Pass B completeness sweep was run **three times** with widening date windows (15 markets, then 15 again, then 17) plus 4 spot markets - 51 POSTs where ~17 would do, because the first sweep's window was rejected by the hour-boundary validator and the second was widened for robustness. Measured and published so the next fire sees it. |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols from all three templates; control check BRK.B / GOOGL / GOOG / FOX / CBOE all present |
| Oracle investor news | `investor.oracle.com/investor-news/news-details/2026/Oracle-Sets-the-Date-for-its-Second-Quarter-Fiscal-Year-2027-Earnings-Announcement` | ok | issuer-owned: results released Monday, December 14, after the close of the market |
| Abivax IR financial calendar | `ir.abivax.com/financial-information/financial-calendar/` + the issuer's 2026 corporate-outlook release | ok | issuer-owned: Q3 2026 Financial Results, December 14, 2026 |
| EDGAR submissions | `data.sec.gov/submissions/CIK<cik>.json` | ok | state of incorporation cross-check for the band names (UI/DE, HEI/FL, ZS/DE, NTRA/DE vs FNV, CVE, TRI, WCN, VIK, TEVA, FER foreign) |
| Watchlist | `api.github.com/repos/karizaco/minimax-cloud-outputs/contents/refs/watchlist.yaml?ref=main` | ok | fetched, 8 tickers, none reporting today - section written in prose instead of an empty table |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name (Oracle's own December 7 release; Abivax's own IR financial calendar); aggregator-only dates were not published.
- Reaction columns computed from measured bars, past report dates and option chains; a value that could not be measured is published as `n/a` and never estimated from market cap, a peer name or a guess.
- One issuer per row; the three tables do not overlap; the ticker is the primary listing with the US line in parentheses.
- The market-cap floor is published in the front matter, in the TL;DR and in Source health, and the counts add up.
