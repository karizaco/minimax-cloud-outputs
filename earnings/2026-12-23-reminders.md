---
date: 2026-12-23
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:30
source: EarningsWhispers earnings calendar + EarningShark earnings calendar + Yahoo Finance earnings calendar (day and week views) + TradingView america scanner earnings-date screen + askthedate calendar + Midgard batch results calendar + TradingView per-market sweeps + SEC EDGAR issuer filings + Wikipedia S&P 500 constituent list
primary_source: TradingView america scanner (issuer-level market cap, earnings-release dates) | SEC EDGAR 8-K/10-Q filings (report-date confirmation for excluded names) | Yahoo Finance (market-cap cross-check)
status: ok
pending_count: 0
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=53 s_and_p_500_hits=1 bigcap_hits=1 us_roster_rows=0 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5473 below_band_us=4893 band_us=64 at_or_above_floor_us=414 no_cap_us=102 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 6
---

# Earnings - Wed 2026-12-23

**OK · Earnings reminder · no in-scope name reports today**

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, market_cap_basic, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,473** US names,
  **4,893** are below the $40B band floor and therefore out of scope, **64** sit in the
  $40B-$50B band, **414** are at or above the $50B floor, and **102** carry no market cap at
  all.
- **The US roster is empty, and that is the day's signal.** No S&P 500 constituent and no
  US-listed name at or above the $50B floor reports on Wednesday 23 December. Six
  independent calendar views agree: the largest US-listed reporter of the day is Driven
  Brands (DRVN, $1.91B) on Yahoo's calendar, and the TradingView date screen returns 30
  US lines stamped for the date whose largest cap is $179M. Every one of them is below the
  $40B band floor.
- **The one S&P 500 name any calendar carried for today was excluded on the issuer's own
  filing.** Micron Technology (MU, $875.03B) appears on one aggregator's 23 December page
  with an actual EPS of $39.93 - which is the actual from Micron's **17 December** release:
  its own SEC Form 8-K (item 2.02) was filed 2026-12-17, its earnings press release is dated
  17 December 2026, and its Form 10-Q for the quarter ended 3 December 2026 was filed
  2026-12-18. Micron has not reported on 23 December and is not published.
- **Nothing published overnight.** No in-scope name printed before the 06:00 ET fire on any
  of the 34 market venues swept, so *Already reported* is empty, and the standing
  non-US candidate list has no candidate with a 23 December release date.

## Your watchlist

The published watchlist fetched cleanly (refs/watchlist.yaml, 8 tickers). **No watchlist
name reports today** - the five earnings-flagged mega-caps report in late January or
later, and the three ETF legs do not report at all.

| Ticker | Company | Earnings flag | Reports today | Next earnings date |
|---|---|---|---|---|
| AAPL | Apple Inc. | yes | no | 2027-02-04 |
| MSFT | Microsoft Corporation | yes | no | 2027-01-26 |
| NVDA | NVIDIA Corporation | yes | no | 2027-02-24 |
| GOOGL | Alphabet Inc. Class A | yes | no | 2027-02-02 |
| AMZN | Amazon.com, Inc. | yes | no | 2027-02-04 |
| IWM | iShares Russell 2000 ETF | no | no (ETF) | n/a |
| GLD | SPDR Gold Shares | no | no (ETF) | n/a |
| TLT | iShares 20+ Year Treasury Bond ETF | no | no (ETF) | n/a |

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**No rows.** No S&P 500 constituent reports on 2026-12-23 (membership verified against the
live constituent list - 503 symbols parsed from the Wikipedia wikitext with all three symbol
templates, control checks on BRK.B / GOOGL / GOOG / FOX / CBOE passed), and no US-listed name
at or above the $50B floor reports today. The TradingView `america` earnings-date screen
for the date returns 30 lines, the largest cap among them $179M (Millennial Potash, OTC);
Yahoo's day view lists 25 rows topping out at Driven Brands at $1.91B; the union of every
calendar source scanned is **53 distinct dated rows**. No reaction columns are published
because there is no in-scope row to rank - a score measures an in-scope name's move, and
there is none. The reaction-stats helper was fetched but not run: it has no ticker to
score.

## Non-US primary listings

No standing non-US candidate reports on the fire date, so this table is published empty
rather than padded.

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 47-issuer standing Pass B list (ASML, TSMC, Samsung, Toyota, Sony,
Novartis, Novo Nordisk, Shell, HSBC, SAP, Alibaba, Tencent, BHP, Petrobras and the rest) was
checked through per-market TradingView earnings-date sweeps across 19 venues - japan,
korea, hongkong, taiwan, singapore, australia, india, china, germany, uk, france,
switzerland, italy, spain, netherlands, sweden, norway, denmark, canada, brazil, poland,
turkey - plus a next-date check on every resolved candidate. **Every candidate's next
release date falls in January 2027 or later**: ASML 2027-01-27, TSMC 2027-01-21, Samsung
2027-02-04, Toyota 2027-02-10, Sony 2027-02-04, SK hynix 2027-01-28, MUFG 2027-02-04,
Alibaba 2027-03-25, Tencent 2027-03-17, HKEX 2027-02-25, Shell 2027-02-04, HSBC
2027-02-23, Total 2027-02-10, Siemens 2027-02-11, Nestle 2027-02-18, Novo Nordisk
2027-02-17, BP 2027-02-09, Roche 2027-01-28, Sea Limited 2027-03-02. Six of the 47 did not
resolve on a bare ticker in the scanner and are named in the Notes below. No standing
candidate carries an issuer-confirmed 23 December report date, so no row is published.

## Just below the line - excluded by the $50B floor

The $40B-$50B band that the $50B floor excluded, US-listed common shares only, one row per
issuer at the scanner's issuer-level market cap. **None of them reports today** - their
next scheduled dates run from 27 January 2027 (Teva) to 16 March 2027 (Viking Holdings).

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| CVE | Cenovus Energy Inc | $48.59B | no |
| FNV | Franco-Nevada Corporation | $48.52B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $46.95B | no |
| ZS | Zscaler, Inc. | $46.41B | no |
| NTRA | Natera, Inc. | $45.73B | no |
| FER | Ferrovial N.V. | $43.76B | no |
| TRI | Thomson Reuters Corp | $43.60B | no |
| WCN | Waste Connections, Inc. | $42.95B | no |
| VIK | Viking Holdings Ltd | $42.70B | no |
| HEI | Heico Corporation | $40.70B | no |

Sixty-four US names sit in the $40B-$50B band and are excluded by the floor; the ten
largest are published. Caps and order come from one TradingView scanner row
(issuer-level `market_cap_basic`); Yahoo is the cross-check and agrees within 1.6% on
nine of the ten rows - the exception is **Heico (HEI), where the scanner's issuer-level cap
is $40.70B and Yahoo's per-class figure for the HEI line reads $48.38B**. That is the
documented multi-class case: Heico computes a single company cap across both classes, so
the per-symbol Yahoo number is not the company cap. The issuer-level cap is published and
the second class (HEI.A) carries the same $40.70B in the scanner and is not published as a
separate row. The remaining band names are S&P 500 constituents - Ford ($49.99B), Entergy
($49.87B), Ventas ($48.99B), Coherent ($48.97B), Devon Energy ($48.71B), Nike ($48.45B),
Diamondback ($48.31B), Westinghouse Air Brake ($47.84B), Baker Hughes ($47.42B), Waters
($47.33B), AutoZone ($47.16B), Chipotle ($46.56B), Keurig Dr Pepper ($46.55B), PayPal
($46.20B), MSCI ($45.94B), Live Nation ($45.80B), Autodesk ($45.78B), Exelon ($45.14B),
Block ($44.90B), Roper ($44.85B), IQVIA ($44.80B), Veeva ($44.71B), eBay ($44.40B),
Biogen ($44.08B), Yum! Brands ($44.07B), Rockwell Automation ($43.61B), Skydance
($43.58B), Consolidated Edison ($42.98B), State Street ($42.53B), TKO ($42.27B), Fifth
Third ($42.09B), Ameriprise ($41.33B), Comfort Systems ($41.04B), Carrier ($40.80B) and
Carnival ($40.77B) - and they belong to the roster scope by membership, whatever their cap.
They do not report today either. The band is a **lower bound** on the excluded set: names
below $40B are excluded by the band, not by the floor, and the per-day count of reporters
below the band was not enumerated.

## Notes

- **Rule B exclusions - two aggregator rows an issuer's own filing contradicts.** Micron
  Technology (MU, $875.03B, S&P 500) is carried on one aggregator's 23 December page as
  reporting before the open with an actual EPS of $39.93 and a +3.68% surprise. Those
  figures are Micron's **17 December** fiscal-Q1 2027 result (revenue $63.61B, non-GAAP
  diluted EPS $39.93 per share) - its Form 8-K with item 2.02 was filed 2026-12-17, its
  earnings press release is dated 17 December 2026, and its Form 10-Q for the quarter ended
  3 December 2026 was filed 2026-12-18. TradingView's own date field agrees (last release
  2026-12-17, next 2027-03-30). The calendar row is a stale date on a page carrying the
  17 December actual - **not published**, and it is the only S&P 500 hit in the day's
  calendar union. ABM Industries (ABM, $3.09B) is carried by a second aggregator as
  reporting before the open on 23 December with a $1.25 EPS estimate, on a page whose own
  earnings history lists the **same** Q4 2026 quarter as already reported on 16 December
  (EPS $1.34 vs $1.25 expected) and again as pending on 23 December. ABM's Form 8-K
  (item 2.02) was filed 2026-12-16 and its Form 10-K 2026-12-17 - **not published** (and it
  is below the band floor in any case).
- **Every other calendar row on the fire date, with its reason for not being published.**
  Driven Brands (DRVN, $1.91B) and Goosehead Insurance (GSHD, $1.42B) are the two largest
  US-listed names on Yahoo's 23 December calendar, both after the close; both are below
  the $40B band floor, so neither is a roster row. The TradingView date screen disagrees on
  their next date (DRVN 2027-02-25, GSHD 2027-02-24) but both readings leave them far out
  of scope, so the conflict does not touch a published row. The remaining 48 rows are
  micro-caps and OTC lines: Microwave Filter (MFCO, $3.0M, the only name EarningsWhispers
  carries for the date, flagged by that source as *expected* rather than confirmed),
  Limoneira (LMNR, $169M), enGene Therapeutics (ENGN, $126M), Sidus Space (SIDU, $100M),
  Outlook Therapeutics (OTLK, $93M), ZenaTech (ZENA, $70M), Citius Oncology (CTOR, $59M),
  Anavex Life Sciences (AVXL, $57M), Scandium Canada (SCDCF, $57M), Currenc Group (CURR,
  $55M), Uxin (UXIN, $178M, a depositary line), Yiren Digital (YRD, $26M, a depositary
  line), Century Casinos (CNTY, $12M), GEE Group (JOB, $26M), Cel-Sci (CVM, $18M),
  Millennial Potash (MLPNF, $179M, OTC), Bridgeline Digital (BLIN, $7M), and a tail of
  sub-$10M shell lines (ASPU, AVXL, BIGGQ, BRLS, CAMZF, CLRMD, CYTOD, DMGGF, EUMNF, FRGGF,
  GWH, KVLQF, KNXFF, ISGIF, MYRUF, NCPL, OREAF, OTLK, PNSTQ, PRHAF, RIBT, RMETF, SCDCF,
  SEAC, SLMLF, SNNAF, TGIFF, UXIN). Every one of them is below the $40B band floor and none
  is an S&P 500 constituent.
- **No already-reported rows.** Overnight sweeps across 34 venues - the 19 Pass B markets
  plus brazil, poland, turkey, finland, portugal - over 2026-12-22 20:00 ET to 2026-12-23
  06:00 ET found **no in-scope print**: the only release stamps in the window above $2B
  are Paychex on German and UK venues (2026-12-22 08:32 ET and 16:10 ET, both on the
  previous ET day and both already covered by the 22 December artifact), KB Home on German
  venues (2026-12-22 16:10 ET, also the previous ET day), and three Japanese small caps -
  YE Digital (2354.T, ~$94M), Naito & Co (7624.T, ~$60M) and Sekichu (9976.T, ~$38M) -
  stamped 2026-12-23 07:00 ET, which is **after** this fire. None of the three is on the
  standing Pass B list and none carries a US line, so they are named here and not
  published.
- **Six Pass B candidates did not resolve on a bare ticker.** Roche (`ROG.SW`), Novo
  Nordisk (`NOVO-B.CO`), BP (`BP.L`), Tencent (`0700.HK`), HKEX (`0388.HK`) and Sea
  Limited (`SE.SI`) are written with exchange suffixes in the standing list and do not
  match the scanner's bare-ticker filter; all six were re-resolved by their bare codes
  (RO 2027-01-28, BP. 2027-02-09, 700 2027-03-17, 388 2027-02-25) or, for Novo Nordisk and
  Sea Limited, are covered by the per-market sweeps' next-date windows showing no
  23 December release. No standing candidate carries a 23 December date, so no row is
  published either way.
- **Two names crossed above the floor since the 22 December fire.** Ubiquiti (UI) now
  carries a $50.53B cap and Coca-Cola Europacific Partners (CCEP) $50.47B, both above the
  $50B floor where yesterday's artifact published them in the band. Neither reports today
  (next dates 2027-01-29 and 2027-02-18), so neither enters the roster; they leave the
  band table because the band is $40B-$50B.
- **Reaction columns.** No reaction column is published and none was estimated: with no
  in-scope row there is no prior-day move, YTD move, four-quarter average reaction, implied
  move, prior result or score to measure, and the reaction-stats helper
  (`tools/earnings_reaction_stats.py`, marker `REACTION_STATS_NASDAQ_PRIOR_RESULT`) was
  fetched but not run. The Cboe delayed-quote chain was not needed for the same reason.
- **Market-cap source.** The whole band table uses one source: the TradingView scanner's
  issuer-level `market_cap_basic`. Yahoo is the cross-check, agreeing within 1.6% on nine
  of ten rows; the Heico per-class exception is described above. Yahoo's
  `v7/finance/quote` needs its cookie-plus-crumb handshake from this egress - the
  un-authenticated call answers *Unauthorized* - and the handshake was used for the
  cross-check.
- **Scanner calls: about 150.** That is well above the "one universe pull" discipline in
  the skill, and it is published here so the drift is visible: the 19-venue Pass B sweep,
  the overnight sweep, the large-cap threshold sweeps and the per-venue Dec-22/Dec-23
  date windows were each run per market rather than as one pull. Calendar sources
  consulted: 6 returned usable dated rows (EarningsWhispers, EarningShark, Yahoo Finance
  day and week views, the TradingView earnings-date screen, askthedate, and the Midgard
  batch results calendar, which itself lists no company for 23 December in either Europe or
  the US); 6 failed and are named in *Source health*.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| EarningsWhispers earnings calendar | https://www.earningswhispers.com/calendar/20261223 | ok | server-rendered; 1 company on the day (MFCO before the open), flagged *expected* - not confirmed |
| EarningShark earnings calendar | earningshark.com/calendar/2026-12-23 | ok | 0 before the open, 1 after the close (JOB, time not confirmed); its dated list carries 21 names, all micro-caps |
| Yahoo Finance earnings calendar (day view) | finance.yahoo.com/calendar/earnings?day=2026-12-23 | ok | 25 dated rows rendered server-side; largest DRVN $1.91B |
| Yahoo Finance earnings calendar (week view) | finance.yahoo.com/calendar/earnings?from=2026-12-21&to=2026-12-31&day=2026-12-23 | ok | same 25 Dec-23 rows with explicit dates; confirms no mega-cap in the week's early days |
| TradingView america scanner (earnings-date screen) | POST scanner.tradingview.com/america/scan - earnings_release_next_date on 2026-12-23 | ok | 30 US lines stamped for the date across NASDAQ/NYSE/AMEX/OTC; largest cap $179M |
| TradingView america scanner (S&P 500 sweep) | same endpoint, name in_range over 503 constituent symbols | ok | no constituent carries a 23 December release stamp; nearest is STZ on 2027-01-06 |
| askthedate calendar | askthedate.com/.../earnings-calendar/2026-12-23 | ok | 21 before-open names, TradingView-sourced; the direct page fetch failed and the list was read from the indexed copy |
| Midgard batch results calendar | midgardfinance.com/calendar/ (as of 23 Dec 2026) | ok | its week figure names 0 companies for Wednesday 23 December in both Europe and the US; its dated data starts 2027-01-05 |
| SEC EDGAR submissions (issuer filings) | data.sec.gov/submissions/CIK0000723125.json (MU), CIK0000771497.json (ABM), plus CIK0001804745 (DRVN), CIK0001726978 (GSHD), CIK0000911147 (CNTY) | ok | MU 8-K item 2.02 filed 2026-12-17 and 10-Q filed 2026-12-18; ABM 8-K item 2.02 filed 2026-12-16 and 10-K filed 2026-12-17; the other three show no December release filing |
| Micron earnings press release | sec.gov/Archives/edgar/data/723125/000072312526000042/a2027q1ex991-press-release.htm | ok | dated 17 December 2026; revenue $63.61B, non-GAAP diluted EPS $39.93 - the actual carried by the stale 23 December calendar row |
| Yahoo Finance quote API | query1.finance.yahoo.com/v7/finance/quote (cookie + crumb handshake) | ok | band-table cross-check; without the handshake the endpoint answers Unauthorized |
| Wikipedia S&P 500 constituent list | MediaWiki API wikitext for List of S&P 500 companies, all three symbol templates | ok | 503 symbols; control checks BRK.B / GOOGL / GOOG / FOX / CBOE passed; cached list stamped 2026-12-22, inside its 7-day TTL |
| Nasdaq earnings calendar API | api.nasdaq.com/api/calendar/earnings?date=2026-12-23 | failed: connection error / timeout | no Nasdaq roster cross-check and no Nasdaq consensus; the date screen, four calendar views and the scanner carry the roster |
| MarketBeat earnings calendar | marketbeat.com/earnings/2026-12-23/ | failed: 403 (Cloudflare) | no second-aggregator roster cross-check and no consensus cross-check |
| Investing.com earnings calendar | investing.com/earnings-calendar/earnings-for-december-23-2026 | failed: 403 (empty body) | no third calendar cross-check |
| TipRanks earnings calendar | tipranks.com/calendar/earnings?date=2026-12-23 | failed: HTML shell, no rows | no TipRanks roster or consensus cross-check |
| businessquant earnings calendar | businessquant.com/earnings-calendar/2026-12-23 | failed: page shell, no dated rows | no businessquant roster or consensus cross-check |
| Digrin dated calendar | digrin.com/stocks/earnings-calendar/2026-12-23 | failed: 404 (constructed URL pattern) | no Digrin cross-check; counted as degraded because it was a planned roster source, and no Digrin data was used |
| Coverage floor (scope limit) | scanner.tradingview.com/america/scan - market_cap_basic (issuer-level USD), constants MCAP_FLOOR = $50B and band_low_usd = $40B | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,893 of 5,473 (64 in the band, 414 at or above the floor, 102 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list (503 symbols, control check
  passed) - never from memory. An S&P 500 member is on the list whatever its market cap.
- Report dates confirmed against issuer-owned sources for every published name; every
  aggregator date an issuer's own filing contradicts is excluded and named above with its
  reason - here Micron and ABM.
- The reaction columns are measured, never estimated; with no in-scope row none is
  published and no score is asserted.
- The roster is ranked by reaction potential, not by market cap; the table is sorted by
  Reaction score descending.
- The non-US table is a separate table and never overlaps the US roster; no row is
  published without an issuer-confirmed date.
- The market-cap floor is published in three places - the front matter, the TL;DR and
  Source health - and the counts add up (5,473 = 4,893 + 64 + 414 + 102).
- One issuer per row; the headline ticker is the issuer's primary listing, with the US line
  in parentheses, and a US line is never printed as an OTC headline.
- Read-only reminder: nothing here is a trade instruction.
