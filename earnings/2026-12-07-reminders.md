---
date: 2026-12-07
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 07:35
source: Nasdaq earnings calendar API + EarningsWhispers earnings calendar + EarningShark earnings calendar + TradingView america scanner + TradingView per-market sweeps + Wikipedia S&P 500 constituent list + issuer IR pages and wire releases
primary_source: TradingView america scanner (issuer-level market cap) | Nasdaq (EPS consensus) | TipRanks (revenue consensus) | businessquant (consensus EPS per ADS) | issuer IR pages, PR Newswire and EQS releases (report dates, release times, actuals)
status: ok
pending_count: 0
already_reported_count: 1
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=34 s_and_p_500_hits=0 bigcap_hits=2 us_roster_rows=0 band_rows=8
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5533 below_band_us=4940 band_us=69 at_or_above_floor_us=419 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 5
---

# Earnings - Mon 2026-12-07

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,533** US names,
  **4,940** are below the $40B band floor and therefore out of scope, **69** sit in the
  $40B-$50B band, **419** are at or above the $50B floor, and **105** carry no market cap at
  all.
- **The US roster is empty, and that is the day's real signal.** No S&P 500 constituent and
  no US-listed name at or above the $50B floor reports on Monday 7 December. The four
  dated US calendars and the TradingView date sweep agree: the largest US-listed reporter of
  the day is Toll Brothers (TOL, $13.41B), which is out of scope by cap. The heavy names are
  queued for Tuesday 8 December (Synopsys, AutoZone, Casey's, GameStop) and Wednesday
  9 December (Broadcom, Adobe, Chewy, Campbell's).
- **One print landed before this fire, and it is a US-listed name.** Hello Group
  (MOMO, Nasdaq ADS) released its Q3 2026 results at **03:39 ET** - two hours and twenty-one
  minutes before this 06:00 ET run - with net revenues **RMB2,410.6M (US$359.5M), down
  9.0% year over year**, and a non-GAAP diluted EPS per ADS of **RMB1.84 (US$0.28)** against
  a **US$0.20** consensus. It is published under *Already reported* rather than in the
  roster: the coverage floor bounds the roster and the band table, while the overnight record
  carries prints that landed before the fire. Hello Group's Nasdaq ADS is its only US line
  and its primary listing; there is no Hong Kong line left to name.
- **Nothing below $40B is published.** All 34 dated US calendar rows scanned for the fire
  date are either below the $40B band floor, not US-listed, or excluded on Rule B; the
  $40B-$50B band table below is published in full so the cliff stays visible.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**No rows.** No S&P 500 constituent reports on 2026-12-07 (membership verified against the
live constituent list - 503 symbols parsed from the Wikipedia wikitext with all three symbol
templates, control checks on BRK.B / GOOGL / GOOG / FOX / CBOE passed), and no US-listed name
at or above the $50B floor reports today: the TradingView `america` earnings-date sweep for
2026-12-07 returns ten names, none of them an index constituent and none of them above
$13.5B. No reaction columns are published because there is no in-scope row to rank - the
score is a measure of an in-scope name's move, and there is none.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 47-name standing Pass B candidate list was checked through per-market
TradingView earnings-date sweeps across 48 market venues (japan, korea, taiwan, hongkong,
australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain,
netherlands, italy, mexico, sweden, norway, denmark, poland, turkey, indonesia,
philippines, thailand, vietnam, newzealand, finland, portugal, greece, southafrica, saudi,
nepal and others) over 2026-12-06 12:00 ET to 2026-12-07 23:00 ET, plus a per-candidate
next-date check on every major candidate (ASML 2027-01-27, TSMC 2027-01-21, Samsung
2027-02-04, Toyota 2027-02-10, Sony 2027-02-04, SK hynix 2027-01-28, MUFG 2027-02-04,
Alibaba 2027-03-25, Shell 2027-02-04, HSBC 2027-02-23, Total 2027-02-10, Siemens
2027-02-11, Nestle 2027-02-18, and the rest). **No standing candidate carries an
issuer-confirmed 7 December report date**, so no row is published. The non-US names that did
print on or around the fire date are named in the Notes with their reasons.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| ZS | Zscaler, Inc. | $48.74B | no |
| UI | Ubiquiti Inc. | $45.84B | no |
| WCN | Waste Connections, Inc. | $45.20B | no |
| NTRA | Natera, Inc. | $44.45B | no |
| HEI | HEICO Corporation | $42.76B | no |
| RBLX | Roblox Corporation | $42.76B | no |
| RPRX | Royalty Pharma plc | $41.74B | no |
| RVMD | Revolution Medicines, Inc. | $40.52B | no |

Eight US-listed common shares sit in the $40B-$50B band and are excluded by the floor;
**none of them reports on 7 December** (their next scheduled dates run from 15 December for
HEICO to 4 March 2027 for Zscaler and Natera). Caps and order come from one TradingView
scanner row (issuer-level `market_cap_basic`), with no second cap source available this
fire (see *Source health*). HEICO appears once: its Class A line (HEI.A) carries the same
issuer-level cap in the scanner and is not published as a second row. The band is a lower
bound on the excluded set - names below $40B are excluded by the band, not by the floor.
Foreign issuers' US depositary and ordinary lines (AngloGold, Ferrovial, Teva, Thomson
Reuters, Viking Holdings, Honda, ArcelorMittal, Ambev, Haleon, Woodside, Vale, BeOne, Sea)
and non-common lines (Fifth Third and State Street preferred and depositary shares,
Prudential's junior subordinated notes, Nokia's sponsored line, and State Street's
depositary shares) are excluded mechanically.

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| MOMO (Nasdaq ADS, primary; Frankfurt 1MO.F) | Hello Group Inc. | 7 Dec, 03:39 ET (PR Newswire stamp; results out before the US open; issuer webcast 11:00 UTC = 06:00 ET) | Q3 2026 (quarter ended 30 September 2026): net revenues RMB2,410.6M (US$359.5M), -9.0% y/y (Q3 2025: RMB2,650.1M); net income RMB243.0M (US$36.2M) vs RMB349.6M; non-GAAP net income RMB282.8M (US$42.2M) vs RMB405.2M; diluted net income per ADS RMB1.58 (US$0.24) vs RMB2.06; non-GAAP diluted EPS per ADS RMB1.84 (US$0.28) | EPS beat (non-GAAP diluted EPS per ADS US$0.28 vs US$0.20 consensus); revenue miss (US$359.5M vs US$373.32M consensus, -3.7%) | ADR (US-listed) |

Hello Group Inc. is a Cayman Islands holding company operating in mainland China; its US line
is the Nasdaq ADS (each ADS represents two Class A ordinary shares) and that ADS is its
primary listing, so the headline ticker is the US line itself. There is no Hong Kong line left
to name: Yahoo's chart API reports 2044.HK as delisted and a full TradingView sweep of the
Hong Kong market (3,061 names) carries no Momo or Hello Group line. A Frankfurt line
(1MO.F, EUR) quotes the same issuer. Consensus is businessquant's (Q3 2026 EPS US$0.20 per
ADS, range US$0.18-US$0.22; revenue US$373.32M); the actuals and their USD conversions are
the issuer's own.

## Notes

- **The empty US roster is a measurement, not an omission, and the calendars agree.** The
  Nasdaq calendar API returned 11 rows for 2026-12-07, EarningsWhispers 4, EarningShark 14,
  TradingView's earnings-date sweep 10, and Digrin's dated list 24 - **34 distinct
  US-listed calendar rows in union**, of which none is an S&P 500 constituent and none
  clears the $50B floor.
- **Rule B exclusions - aggregator dates an issuer-owned page contradicts.** Broadcom
  (AVGO, $1.51T, S&P 500) is carried under a Monday heading by Yahoo's
  from/to=2026-12-07/2026-12-13 week-range page, but Broadcom's own 9 November 2026 press
  release announces its Q4 FY2026 results for **Wednesday 9 December** and TradingView's
  date sweep agrees (next 2026-12-09 16:15 ET) - not published. GameStop (GME, $12.71B) is
  carried by Digrin for 7 December, but GameStop's own BusinessWire release date
  announcement puts Q3 FY2026 results on **Tuesday 8 December** - not published. Inditex
  (IDEXF/IDEXY, the US OTC ordinary lines of a Spanish issuer, ~$200B each) is carried by
  EarningShark for 7 December, but Inditex's own 2026 corporate calendar puts interim nine
  months on **2 December 2026** and FY2026 in March 2027 - not published.
- **The largest US-listed reporter of the day is out of scope by cap, and its date is
  issuer-confirmed.** Toll Brothers (TOL, $13.41B) announces its fourth-quarter FY2026
  results **after the market close on Monday 7 December** per the company's own 10 November
  2026 webcast announcement (call Tuesday 8 December, 8:30 a.m. ET); consensus EPS $4.88
  (Nasdaq, 7 estimates; TipRanks carries $4.86, a 0.4% spread inside the 2% tolerance) and
  revenue $3.51B (TipRanks). It sits below the $40B band floor, so it is not published.
  National Beverage (FIZZ, $3.67B, before the open), GameStop ($12.71B) and the rest of the
  day are all out of scope for the same reason.
- **Every other print in the fire-date window, with its reason for not being published.**
  Stabilus SE (STM.DE, US line SIUAF, OTC, ~$0.37B) confirmed preliminary FY2026 figures
  at 07:00 CET (01:00 ET) - revenue EUR1,197.6M, -7.6% y/y, adjusted EBIT EUR124.5M, profit
  EUR26.4M, adjusted FCF EUR99.0M, FY2027 revenue guidance EUR1.1-1.3B, dividend proposal
  EUR0.22 - published in this paragraph, not in a table, because its only US line is an OTC
  line with no US-market footprint. Metcash (MTS.AX, US line MCSHF) printed its H1 FY2027
  result on 7 December Australian time, which is 6 December 16:37 ET - the previous ET day,
  so it belongs to a different fire date. I'LL Inc (3854.T, 01:40 ET) and Kyowakogyosyo
  (5971.T, 01:40 ET) printed pre-market in Japan with no US line. Hagihara Industries
  (7856.T) printed at 6 December 22:40 ET, also the previous ET day. The UK and German names
  carried on the date (Frasers Group, SDI Group, Tungsten West, Datagroup, Conygar, Topps
  Tiles, TKMS AG, MBK) are micro-caps with no US line and are not standing candidates.
- **Same-issuer secondary lines are not separate names.** The LSE and Xetra lines carried
  on the date (0LFS and 871450 for Toll Brothers, 0K50 and 20V for National Beverage, O4D for
  Oil-Dri, 0LHW for US Gold, 0HFR for Anavex, 1ON for Methode Electronics, 0QUL and STM for
  Stabilus) are secondary quotations of issuers already counted on their US lines.
- **No watchlist section.** The published watchlist fetched cleanly (8 names: AAPL, MSFT,
  NVDA, GOOGL, AMZN, IWM, GLD, TLT) and **no watchlist ticker reports today**: AAPL next
  2027-02-04, MSFT 2027-01-26, NVDA 2027-02-24, GOOGL 2027-02-02, AMZN 2027-02-04, and
  IWM, GLD and TLT are ETFs with no earnings date. The section is omitted rather than shipped
  empty.
- **No reaction columns are published, and none were estimated.** With no in-scope US name
  there is no row to score, so the reaction-stats helper was not run; no implied move, prior
  result or score is asserted for any name.
- **The per-day count of reporters the band excluded was NOT enumerated** - it would need a
  market-cap pull for every calendar row. The published counts are the scanner's population
  decomposition, measured on this fire: 5,533 US names, of which 4,940 are below the $40B
  band floor, 69 sit in the band, 419 are at or above the $50B floor, and 105 carry no cap.
- **Five degraded sources.** (1) Yahoo's `v7/finance/quote` and `v10/finance/quoteSummary`
  endpoints answer **Unauthorized** from this egress, so the band table's market caps carry
  no Yahoo cross-check and no Yahoo consensus cross-check is possible; the TradingView
  scanner serves the caps alone and no cap spread is published. (2) Yahoo's earnings
  calendar day page does not render server-side from this egress (a JS error page) and the
  only readable copy is a week-range view whose day headings are not reliable - it is used
  only for corroboration, never as a dated row source. (3) MarketBeat's earnings calendar
  answers **403** (Cloudflare), so there is no second-aggregator roster cross-check;
  the Nasdaq, EarningsWhispers, EarningShark, TradingView and Digrin sources were used
  instead. (4) Investing.com's earnings-calendar API answers **403**, so there is no third
  calendar cross-check. (5) Zacks' release-calendar endpoint returns an HTML shell instead of
  JSON, so Zacks contributes no independent calendar row and no second EPS consensus; the
  EPS consensus figures come from Nasdaq and the MOMO EPS consensus from businessquant.
  stockanalysis.com is Cloudflare-walled from this egress and was not needed: primary
  listings were resolved from the issuer's own SEC filings, the Yahoo chart API and
  TradingView's `exchange` and `type` columns.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-07` | ok | 11 rows; EPS consensus, pre-market/after-hours session, fiscal quarter, market cap |
| EarningsWhispers calendar | `https://www.earningswhispers.com/calendar/20261207` | ok | server-rendered; 1 before the open, 3 after the close |
| EarningShark calendar | `earningshark.com/calendar/2026-12-07` | ok | 14 dated rows, each carrying its own date |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | issuer-level `market_cap_basic` (USD) for the roster scan, the band table and the earnings-date sweep; `totalCount` measured per filter |
| TradingView per-market sweep | `scanner.tradingview.com/{market}/scan` | ok | 48 market venues over 2026-12-06 12:00 ET to 2026-12-07 23:00 ET; no standing-list Pass B candidate hit |
| Wikipedia S&P 500 constituent list | MediaWiki API wikitext, all three symbol templates | ok | 503 symbols; control checks BRK.B / GOOGL / GOOG / FOX / CBOE passed |
| Issuer IR pages and wire releases | Hello Group IR newsroom and PR Newswire release; Toll Brothers webcast announcement; Broadcom Q4 FY2026 announcement; GameStop BusinessWire release date announcement; Inditex FY2025 results deck (2026 corporate calendar); Stabilus SE EQS release | ok | every published date and release time is issuer-confirmed; the excluded aggregators' dates are contradicted on issuer-owned pages |
| Consensus - Nasdaq/Zacks | `api.nasdaq.com/api/calendar/earnings` (EPS estimate field) | ok | TOL EPS $4.88 (7 estimates) |
| Consensus - TipRanks | `tipranks.com/calendars/earnings/2026-12-7` | ok | TOL revenue $3.51B; TOL EPS $4.86 |
| Consensus - businessquant | `businessquant.com/stocks/momo/estimates/` | ok | MOMO Q3 2026 EPS US$0.20 per ADS (range US$0.18-US$0.22) and revenue US$373.32M |
| Yahoo Finance chart API | `query1.finance.yahoo.com/v8/finance/chart/<SYM>` | ok | venue and currency for STM.DE, SIUAF, 1MO.F and MOMO; 2044.HK returns delisted |
| Yahoo quote endpoints | `query1.finance.yahoo.com/v7/finance/quote`, `/v10/finance/quoteSummary` | failed: Unauthorized | no market-cap cross-check for the band table and no Yahoo consensus cross-check; the TradingView scanner serves the caps alone |
| Yahoo Finance earnings calendar | `finance.yahoo.com/calendar/earnings?day=2026-12-07` | failed: JS error page (no server-side render) | the readable copy is a week-range view whose day headings are unreliable; used for corroboration only, and the Broadcom row it carries under a Monday heading is excluded on Rule B |
| MarketBeat earnings calendar | `marketbeat.com/earnings/2026-12-07/` | failed: 403 (Cloudflare) | no second-aggregator roster cross-check |
| Investing.com earnings calendar | `api.investing.com/api/financialdata/earnings/calendar` | failed: 403 | no third calendar cross-check |
| Zacks release calendar | `zacks.com/api/v1/earnings/release-calendar/2026-12-07` | failed: HTML shell, no JSON | no independent calendar row and no second EPS consensus source |
| stockanalysis.com | `stockanalysis.com/api/screener/s/f` | blocked: 403 (Cloudflare) | not required; primary listings resolved from SEC filings, the Yahoo chart API and TradingView instead, so this does not degrade the artifact |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,940 of 5,533 (69 in the band, 419 at or above the floor, 105 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name; every aggregator date
  that an issuer-owned page contradicts is excluded and named above with its reason.
- One issuer per row; the headline ticker is the issuer's primary listing, with the US line in
  parentheses, and the US line is never printed as an OTC headline.
- Consensus taken from one named source per field, with the spread to other providers stated
  where it exceeds tolerance; foreign-currency figures are published in their own currency and
  the issuer's own USD conversion is labelled.
- No reaction column, cap, consensus or date is estimated where it could not be measured.
