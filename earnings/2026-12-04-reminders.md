---
date: 2026-12-04
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:16
source: Nasdaq earnings calendar API + EarningsWhispers earnings calendar + Yahoo Finance earnings calendar + TradingView america scanner + Wikipedia S&P 500 constituent list
primary_source: TradingView scanner (market cap, issuer-level USD) | Yahoo Finance (EPS and revenue consensus) | issuer IR pages and wire releases (non-US dates)
status: ok
pending_count: 0
already_reported_count: 1
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=33 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=9
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5541 below_band_us=4947 band_us=69 at_or_above_floor_us=420 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 2
---

# Earnings - Fri 2026-12-04

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,541** US names,
  **4,947** are below the $40B band floor and therefore out of scope, **69** sit in the
  $40B-$50B band, **420** are at or above the $50B floor, and **105** carry no market cap at
  all.
- **The US roster is empty, and that is the day's real signal.** No S&P 500 constituent reports
  on Friday 4 December and no US-listed name at or above the $50B floor does either — the
  TradingView `america` sweep for the fire date returns no such row, and the Nasdaq,
  EarningsWhispers and Yahoo calendars agree. The heavy names of the week are queued for
  Tuesday 8 December (Synopsys, AutoZone, lululemon, Casey's) and Wednesday 9 December
  (Broadcom).
- **The one material print of the day landed before this fire.** National Bank of Canada
  (TSX: NA, C$78.3B ≈ US$54.8B issuer-level) posted its Q4 and fiscal 2026 results at
  **approximately 5:30 a.m. ET** — 30 minutes before this 06:00 ET run — so it is published
  under *Already reported*, not in the roster. It is a Canadian issuer whose only US line is
  an OTC line, so it is not a US-roster name either way.
- **Nothing below $40B is published, and the largest US-listed name of the day is $3.6B.**
  All 33 calendar rows scanned on the fire date are either below the $40B band floor or not
  US-listed; National Beverage (FIZZ, $3.57B) and RH ($1.86B) are the largest, and neither
  has a US-market footprint at any meaningful size.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**No rows.** No S&P 500 constituent reports on 2026-12-04 (membership verified against the
live constituent list — 503 symbols parsed from the Wikipedia wikitext with all three symbol
templates, control checks on BRK.B / GOOGL / GOOG / FOX / CBOE passed), and no US-listed
name at or above the $50B floor reports today: the TradingView `america` sweep for
`earnings_release_next_date` and `earnings_release_date` on the fire date returns eight
rows, the largest of them FIZZ at $3.57B. No reaction columns are published because there is
no in-scope row to rank — the score is a measure of an in-scope name's move, and there is
none.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 47-name standing Pass B candidate list was checked with per-market
TradingView date sweeps across 29 markets (japan, korea, taiwan, hongkong, australia,
canada, brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands,
italy, mexico, sweden, norway, denmark, poland, turkey, indonesia, philippines, thailand,
vietnam, newzealand and two more), each swept over 2026-12-03 to 2026-12-05 ET: **no standing
candidate carries an issuer-confirmed 4 December report date.** The one non-US issuer that
did print on the fire date, National Bank of Canada, is published in *Already reported*
below, because its materials were posted at approximately 5:30 a.m. ET — before this
fire's instant.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| ZS | Zscaler, Inc. | $49.69B | no |
| UI | Ubiquiti Inc. | $45.42B | no |
| WCN | Waste Connections, Inc. | $44.54B | no |
| NTRA | Natera, Inc. | $44.19B | no |
| HEI | HEICO Corporation | $43.01B | no |
| RKT | Rocket Companies, Inc. | $42.28B | no |
| RPRX | Royalty Pharma plc | $41.48B | no |
| RBLX | Roblox Corporation | $40.87B | no |
| RVMD | Revolution Medicines, Inc. | $40.32B | no |

Nine US-listed common shares sit in the $40B-$50B band and are excluded by the floor; **none
of them reports on 4 December** (their next scheduled dates run from 15 December for HEICO
to 4 March 2027 for Zscaler and Natera). Caps and order come from one TradingView scanner row
(issuer-level `market_cap_basic`); HEICO's other class (`HEI.A`) carries the same
issuer-level cap and is not published as a second row. The band is a lower bound on the
excluded set: names below $40B are excluded by the band, not by the floor. Foreign-domiciled
issuers whose US line is an ordinary or depositary line (Thomson Reuters, Teva, Viking
Holdings, Ferrovial, AngloGold) and non-common lines (Fifth Third and State Street
depositary shares, Prudential junior subordinated notes) are excluded mechanically.

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| NA.TO (NTIOF) | National Bank of Canada | 4 Dec, ~5:30 AM ET (issuer-stated materials time; CNW wire stamp 10:30 GMT) | Q4 net income C$1,256M (+19% y/y); diluted EPS C$3.13; adjusted diluted EPS C$3.29; total revenues C$3,945M (+7%); FY2026 net income C$5,051M (+26%); dividend raised 11 cents to C$1.43 | EPS beat (adjusted C$3.29 vs C$3.26 consensus); revenue miss (C$3.945B vs C$4.01B consensus) | ADR (OTC) |

National Bank of Canada's primary listing is the Toronto Stock Exchange (`NA.TO`, CAD); the
company's US line is the OTC ordinary line **NTIOF** (USD) carried by Yahoo and TradingView,
which is the line printed in parentheses. It is not a depositary receipt, and there is no
NYSE line — note the ticker trap: **`NA` on Yahoo now resolves to Nano Labs Ltd, a
different and delisted company**, so the NA quote is only reachable as `NA.TO`.

## Notes

- **The empty roster is a measurement, not an omission, and the calendars agree.** The Nasdaq
  API returned 13 rows for 2026-12-04, EarningsWhispers 4 (all before the open), Yahoo's
  rendered calendar 15, and the TradingView date sweep 8 — **33 distinct US calendar rows
  in union**, none of them an S&P 500 constituent and none at or above the $50B floor.
- **National Bank is the only print of the day a US reader can trade, and it happened 30
  minutes before this fire.** Its date and release slot are issuer-confirmed: the Bank's own
  29 October 2026 press release says materials are posted "on December 4, 2026, at
  approximately 5:30 a.m. ET", and the Canada Newswire release carries a 10:30 GMT
  (= 5:30 ET) stamp. The 8:00 a.m. ET call followed at 90 minutes.
- **National Bank's headline figures, with the spread named.** Actuals are from the issuer's
  own Q4 release: net income C$1,256M, diluted EPS C$3.13, **adjusted** diluted EPS C$3.29,
  total revenues C$3,945M. The consensus is Yahoo Finance's NA.TO estimates (adjusted EPS
  C$3.26 from 10 analysts, revenue C$4.01B from 6); a second Yahoo-sourced preview puts it at
  C$3.25 / C$3.99B, and Chartmill carries C$3.35 / C$4.129B — a **3.1% EPS spread and a
  3.5% revenue spread**, both outside the 2% tolerance, so the Yahoo figure is published and
  the spread is named here. All figures are in **Canadian dollars**; the US OTC line is quoted
  in USD and no currency conversion is published.
- **Every calendar row that is not published, with its reason.** Out of scope by market cap
  (below the $40B band floor and not an S&P 500 constituent): AAME, AREC, BZAI, CELU, CMCM,
  CMTL, CNTY, CURR, CYTO, DRCT, DRVN, ENLV, FIZZ, GWH, HUCK, JFIN, KNOP, KPTI, MEI, NORD,
  PVL, RH, SCLX, SIDU, TORO, TOUR, USAU, UXIN, VZLA. Non-US primary listings whose US line is
  an ADR or ordinary line, out of scope on both cap and universe: DOYU, EH, KEN. **T.LB
  (Laurentian Bank) is a stale aggregator row**: its common shares were acquired by
  Fairstone Bank at C$40.50 cash and delisted from the TSX on 3 November 2026, so no
  Laurentian common-share earnings exist — only the Series 13 preferred shares remain
  listed.
- **A US calendar row can carry a foreign issuer's non-US line** (CMCM and JFIN are the
  Chinese ADRs of Cheetah Mobile and Jiayin Group; both are micro-caps below the floor), and
  **the day also carried Canadian bank results that are already in the past**: RY, TD and CM
  all reported on 3 December and are not republished here.
- **The per-day count of reporters the band excluded was NOT enumerated** — it would need a
  market-cap pull for every calendar row. The published counts are the scanner's population
  decomposition, measured on this fire: 5,541 US names, of which 4,947 are below the $40B
  band floor, 69 sit in the band, 420 are at or above the $50B floor, and 105 carry no cap.
- **No watchlist section.** The published watchlist (8 tickers) was fetched successfully, but
  none of its names reports today: AAPL (next 4 Feb 2027), MSFT (26 Jan 2027), NVDA
  (24 Feb 2027), GOOGL (2 Feb 2027) and AMZN (4 Feb 2027) are all in the January-February
  window, and IWM, GLD and TLT are ETFs with no earnings date. The section is omitted rather
  than shipped empty.
- **No reaction columns are published, and none were estimated.** With no in-scope US name
  there is no row to score, so the reaction-stats helper was not run; no implied move, prior
  result or score is asserted for any name.
- **Two degraded sources.** (1) Yahoo's `v7/finance/quote` and `quoteSummary` endpoints
  answer **Unauthorized** from this egress, so the band table's market caps carry no Yahoo
  cross-check — the TradingView scanner serves them alone, and no cap spread is published.
  (2) MarketBeat's 2026-12-04 earnings page returns a stub with no earnings rows, so there is
  no second-aggregator roster cross-check; the Nasdaq, EarningsWhispers, Yahoo and TradingView
  calendars were used instead. The Cboe delayed-quote option chain also answers **403**
  (Cloudflare challenge) from this egress, as it did on the two previous fires; that did not
  degrade this artifact, because the roster is empty and no implied-move column is published.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-04` | ok | 13 rows; EPS consensus, pre-market/after-hours session, fiscal quarter, market cap |
| EarningsWhispers calendar | `https://www.earningswhispers.com/calendar/20261204` | ok | server-rendered; 4 before the open, 0 after the close |
| Yahoo Finance earnings calendar | `finance.yahoo.com/calendar/earnings?day=2026-12-04` | ok | 15 rows rendered server-side; EPS estimate and session |
| TradingView america scanner | `scanner.tradingview.com/america/scan` | ok | issuer-level `market_cap_basic` (USD) for the roster scan, the band table and the earnings-date sweep; `totalCount` measured per filter |
| TradingView per-market sweep | `scanner.tradingview.com/{market}/scan` | ok | 29 market slugs over 2026-12-03 to 2026-12-05 ET; no standing-list Pass B candidate hit |
| Wikipedia S&P 500 constituent list | MediaWiki API wikitext, all three symbol templates | ok | 503 symbols; control checks BRK.B / GOOGL / GOOG / FOX / CBOE passed |
| Issuer IR pages and wire releases | National Bank of Canada (29 Oct 2026 advisory, 4 Dec 2026 results release, call PDF), Laurentian Bank / NBC completion release | ok | the only published date is issuer-confirmed on an issuer-owned page; the excluded stale aggregator row is confirmed by the delisting release |
| Yahoo quote endpoints | `query1.finance.yahoo.com/v7/finance/quote`, `/v10/finance/quoteSummary` | failed: Unauthorized | no market-cap cross-check for the band table; no Yahoo-consensus cross-check |
| MarketBeat earnings calendar | `marketbeat.com/earnings/2026-12-04/` | failed: stub page, no earnings rows | no second-aggregator roster cross-check |
| Cboe delayed-quote option chain | `cdn.cboe.com/api/global/delayed_quotes/options/{SYM}.json` | blocked: 403 (Cloudflare challenge) — not required by this artifact | the roster is empty, so no implied-move column is published; nothing was estimated, and this block did not degrade the artifact, which is why it is not counted in `degraded_sources` |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,947 of 5,541 (69 in the band, 420 at or above the floor, 105 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list — never from memory.
- Report dates confirmed against issuer sources for every published name; the one stale
  aggregator row (Laurentian Bank) is recorded as an exclusion with its reason.
- One issuer per row; the headline ticker is the issuer's primary listing with the US line in
  parentheses, and the US line is the one Yahoo and TradingView actually resolve.
- Consensus taken from one named source per field, with the spread to other providers stated
  where it exceeds tolerance; foreign-currency figures are published in their own currency and
  never converted.
- No reaction column, cap, consensus or date is estimated where it could not be measured.
