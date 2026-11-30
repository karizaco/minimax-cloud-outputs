---
date: 2026-11-30
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:45
source: EarningsWhispers earnings calendar + Nasdaq earnings calendar API + Yahoo Finance earnings calendar + TradingView america scanner + Wikipedia S&P 500 constituent list
primary_source: TradingView america scanner (market cap, issuer-level USD) | Nasdaq/Zacks (EPS consensus) | issuer IR pages, RNS/SENS and NZX/SGX filings (non-US dates)
status: ok
pending_count: 0
already_reported_count: 1
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
degraded_sources: 1
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=48 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=5
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5502 below_band_us=4913 band_us=70 at_or_above_floor_us=413 no_cap_us=106 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Mon 2026-11-30

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,502** US names,
  **4,913** are below the $40B band floor and therefore out of scope, **70** sit in the
  $40B-$50B band, **413** are at or above the $50B floor, and **106** carry no market cap at
  all.
- **No S&P 500 constituent and no US-listed reporter at or above the $50B floor reports on
  Monday 30 November.** The roster table below is therefore empty, and that is the day's
  real signal: a thin session in the US calendar, with the heavy names queued for
  Tuesday 1 December (Marvell, Copart, NetApp, Okta) and Wednesday 2 December (Salesforce).
- **The largest US reporter of the day is out of scope by cap, not missing:** Rubrik
  (RBRK, $23.4B issuer-level cap) reports after the close with a 5:00 p.m. ET call
  (issuer-confirmed), and VinFast (VFS, $6.4B) before the open. Both sit below the $40B
  band floor, so neither appears in the tables — see the Notes for the figures.
- **One non-US print landed before the 06:00 ET fire** and is published in *Already
  reported*: Tharisa plc (JSE: THA) released audited FY2026 results at 07:00 London
  (02:00 ET), headlining revenue of US$730.5m and headline EPS of 27.0 US cents.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

**No rows.** No S&P 500 constituent reports on 2026-11-30 (membership verified against the
live constituent list, 503 symbols, control checks on BRK.B / GOOGL / GOOG / FOX / CBOE
passed), and no US-listed name at or above the $50B floor reports today — the TradingView
`america` sweep for the fire date returns no such row, and the Nasdaq, Yahoo and
EarningsWhispers calendars agree. No reaction columns are published because there is no
in-scope row to rank.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 47-name standing Pass B candidate list was checked against per-market
TradingView date sweeps for 15 markets (japan, korea, taiwan, hongkong, australia,
canada, brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands)
plus two issuer-owned calendars (LSE RNS, TSX issuer newsroom): **no standing candidate
has an issuer-confirmed 30 November report date.** The one non-US issuer that did print on
the fire date — Tharisa — is published in *Already reported* below, because its results were
published at 02:00 ET, before this fire.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| NTRA | Natera Inc | $44.1B | no |
| RKT | Rocket Companies Inc | $42.7B | no |
| RBLX | Roblox Corporation | $41.1B | no |
| RPRX | Royalty Pharma plc | $40.7B | no |
| HEI | HEICO Corporation | $40.2B | no |

Five US-listed common shares sit in the $40B-$50B band and are excluded by the floor; none
of them reports on 30 November. Caps and order come from one TradingView scanner row
(issuer-level `market_cap_basic`); HEICO's other class (HEI.A) carries the same issuer-level
cap and is not published as a second row. Names below $40B are excluded by the band, not by
the floor, and the band is a lower bound on the excluded set. Foreign issuers whose only US
line is an ordinary or depositary line (Cenovus, Thomson Reuters, Teva, Waste Connections,
AngloGold, Vale, Haleon, Honda, ArcelorMittal, Ambev, Ferrovial, Viking Holdings) are not
US names for band purposes and are excluded from this table.

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| THA.JO (TIHRF) | Tharisa plc | 30 Nov, 02:00 ET (07:00 London RNS / 08:00 Johannesburg SENS) | FY26 revenue US$730.5m (+21.2% y/y), EBITDA US$198.8m (+6.1%), PBT US$120.1m, headline EPS 27.0 US cents (-1.8%), final DPS 1.5 US cents (total 4.0 cents, +33%) | not measured (no published FY2026 headline-EPS consensus; MarketScreener shows 1 analyst, HOLD) | ADR (OTC) |

Tharisa's primary listing is the Johannesburg Stock Exchange (THA); the LSE line (THS) is a
secondary listing, and the issuer's Level 1 ADR is THARY. Yahoo and TradingView carry the
company's US line as **TIHRF** (OTC, USD) — that is the US line printed in parentheses
above; THARY is not quoted by either source, so it is named here but not published as the
tradeable line.

## Notes

- **The US roster is empty because of the coverage floor, not because nothing reported.**
  The largest US reporters on the calendar were Rubrik (RBRK, $23.4B, after the close,
  issuer-confirmed 5:00 p.m. ET call; consensus EPS -$0.38, consensus revenue ~$430m),
  VinFast (VFS, $6.4B, before the open), Driven Brands (DRVN, $1.8B), Goosehead
  (GSHD, $1.7B) and Hub Group (HUBG, $1.4B) — every one of them below the $40B band
  floor, so out of scope by cap. The nearest in-scope US names report on Tuesday
  1 December (MRVL $123.4B, NTAP $33.9B, OKTA $36.3B, CPRT $30.8B).
- **Rule B exclusions — aggregator dates that an issuer-owned page contradicts.** Endava
  (DAVA, NYSE ADR) is carried by Yahoo and Nasdaq for 30 November, but Endava's own
  releases say FY2026 results were postponed after the restatement investigation and the
  date is still to be announced — not published. Fisher & Paykel Healthcare (FPH, NZX/ASX)
  is carried by one aggregator for 30 November; the issuer's own IR page and NZX filing
  put the FY2027 half-year release on 26 November — not published. Hua Nan Financial
  (2880.TW, $20.9B) is carried for 30 November; the issuer's 26 November analyst deck and
  filing put Q3 on 26 November — not published. Vienna Insurance Group (VIE.VI, $10.3B)
  published 9M 2026 on 26 November (issuer IR) — not published. Thai Beverage (Y92.SI,
  $8.5B) released FY2026 after the Singapore close on 27 November, with only the 30
  November investor call today (SGX announcement) — not published. Yankuang Energy
  (1083.HK/1171.HK, $15.0B) reported Q3 on 31 October (HKEXnews) — not published.
- **Nidec (6594.T, ~$11.5B) is excluded on a Rule B date conflict:** TradingView carries a
  30 November stamp, but Nidec's own 16 November notice says the Q2 FY2027 disclosure is
  postponed beyond 45 days after quarter-end with the date still to be determined — not
  published, and the TradingView stamp is recorded as wrong.
- **Calian Group (TSX: CGY, C$0.96B) is named but not published:** the issuer's 17 November
  release confirms results for the quarter and year ended 30 September 2026 will be
  released before markets open on 30 November with an 8:30 a.m. ET call, but the issuer
  publishes no release hour (so its pre-fire/post-fire status at 06:00 ET is undetermined)
  and its only US line is an OTC ordinary share (CLNFF) with no ADR or exchange listing.
- **Pass B completeness:** 47 standing candidates were checked against 15 per-market date
  sweeps and two issuer calendars; **0** candidates had an issuer-confirmed 30 November
  report date, so the non-US table is empty. The candidate that did print — Tharisa — is
  published in *Already reported*.
- **Watchlist:** the published watchlist (`refs/watchlist.yaml`) was fetched successfully
  and carries 8 tickers (AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD, TLT). **No watchlist
  ticker reports today** — the five mega-caps carry 2027 dates (GOOGL 2 Feb, AAPL and AMZN
  4 Feb, MSFT 26 Jan, NVDA 24 Feb) — so no `## Your watchlist` section is published rather
  than shipping an empty table.
- **Reaction layer:** no reaction columns are published because the in-scope US roster has
  no rows; the reaction-stats helper was therefore not run. Nothing was estimated from a
  market cap or a peer name.
- **Ticker convention (primary listing first):** a foreign issuer is published on its
  primary listing with its US line in parentheses (`THA.JO (TIHRF)`) — never an OTC
  headline.
- **Market-cap source:** all caps come from the TradingView `america` scanner
  (`market_cap_basic`, issuer-level USD), the same source that defines the band, so the
  band order and the band caps come from one row each. Yahoo's `v7/finance/quote` endpoint
  was not used (it answers `Unauthorized` from this egress); Yahoo chart metadata was used
  only to resolve venues and currencies for the non-US lines.
- **The per-day count of reporters excluded by the band was not enumerated.** A market-cap
  pull for every calendar row (48 calendar rows, most of them sub-$40B US names) does not
  fit the discovery window; the population counts above are measured, and the exclusion of
  a given name is not estimated.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| EarningsWhispers earnings calendar | `https://www.earningswhispers.com/calendar/20261130` | ok | server-rendered; 11 names (5 before the open, 6 after the close) |
| Nasdaq earnings calendar API | `https://api.nasdaq.com/api/calendar/earnings?date=2026-11-30` | ok | 17 rows with EPS consensus and BMO/AMC stamps; no in-scope name |
| Nasdaq earnings calendar API (cross-check) | `.../earnings?date=2026-12-01` | ok | 30 rows incl. MRVL, OKTA, NTAP, CPRT — confirms the heavy names are 1 Dec, not today |
| Yahoo Finance earnings calendar | `https://finance.yahoo.com/calendar/earnings?day=2026-11-30` | ok | 49 companies total, first 25 rows server-rendered; no in-scope name |
| Coverage floor (scope limit) — TradingView america scanner | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), `earnings_release_next_date` / `earnings_release_date`, constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,913 of 5,502 (70 in the band, 413 at or above the floor, 106 with no cap) |
| TradingView per-market scanner | `scanner.tradingview.com/<market>/scan` (15 market slugs) | ok | Pass B completeness evidence; dates cross-checked against issuer pages |
| Wikipedia S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three templates (`NyseSymbol`, `NasdaqSymbol`, `BZX link`); controls BRK.B / GOOGL / GOOG / FOX / CBOE all present |
| Yahoo chart API | `query1.finance.yahoo.com/v8/finance/chart/<SYM>` | ok | venue and currency resolution only (THS.L, THA.JO, TIHRF, CLNFF, CGY.TO) |
| Tharisa FY2026 results (issuer) | LSE RNS 0288F (27 Nov, notification) and SENS/NSX release 30 Nov 08:00 SAST | ok | date, release hour, and full figures taken from the issuer's own announcements |
| Calian issuer release | `calian.com/news-media/` (17 Nov 2026) | ok | confirms the 30 November pre-market release and the 8:30 a.m. ET call |
| Investing.com earnings calendar | `https://www.investing.com/earnings-calendar/?day=2026-11-30` | failed (file load failed) | redundant source — three independent calendars and the scanner agreed, so no field was degraded; recorded as one degraded source for the reply's `errors:` count |

## Rules applied

- S&P 500 membership verified against the live constituent list (503 symbols, control
  checks passed) — never from memory.
- Report dates confirmed against issuer-owned pages (IR, RNS/SENS, NZX, SGX, HKEXnews) for
  every name near the inclusion boundary; each date-confirmed exclusion is named in the
  Notes.
- A name with an issuer-confirmed date but no release hour is not published (Calian).
- Reaction columns computed from measured bars, past report dates and option chains; a
  value that could not be measured is published as `n/a` and counted in
  `reaction_degraded` — no such column was needed, because the in-scope roster has no rows.
- The market-cap floor is published with what it excludes; a roster row inside the floor by
  less than $0.5B would carry `boundary_case` (no roster row exists today).
- The non-US table is a separate table and never overlaps the US roster.
