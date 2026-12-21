---
date: 2026-12-21
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:05
source: EarningsWhispers earnings calendar + TradingView scanner (earnings-date board)
primary_source: TradingView scanner (market cap, earnings dates) | EarningsWhispers (release timing)
status: ok
pending_count: 0
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=24 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5479 below_band_us=4894 band_us=69 at_or_above_floor_us=412 no_cap_us=104 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 2
---

# Earnings - Mon 2026-12-21

**DEGRADED 2 · Earnings reminder 2026-12-21 · empty roster, two calendar sources blocked**

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list, and
  its absence does not mean it did not report.** Of the scanner's **5,479** US names, **4,894**
  are below the $40B band floor and therefore out of scope, **69** sit in the $40B-$50B band,
  **412** are at or above the $50B floor, and **104** carry no market cap at all.
- **The roster is empty by measurement, not by omission.** No S&P 500 constituent and no
  US-listed name at or above the $50B floor is scheduled to report on Monday 2026-12-21. The
  largest name anywhere on that day's global calendar is ~$1.1B. Two independent calendars agree
  (EarningsWhispers and the TradingView earnings-date board), and neither carries an in-scope
  name, so there is nothing to rank and no reaction columns to publish.
- **The only US row on the calendar is RFIL** (RF Industries, after the close) — a sub-$100M name
  far below the floor, published here only so the reader knows the day is not a data gap.
  The nearest large print in the week ahead is Paychex (~$39.1B) on 2026-12-22, and it is below
  the band floor as well.
- **Two calendar cross-checks were blocked from this egress** (Yahoo Finance's calendar page and
  Nasdaq's calendar API) and are counted as degraded sources in `## Source health`. Neither was
  needed: the roster was settled by the two working sources above.

## Your watchlist

The published watchlist (`refs/watchlist.yaml`, updated 2026-11-06) fetched cleanly — 8 names.
**None of them reports on 2026-12-21.** The five `earnings_flag` names are listed so the reader
can see the flag was honoured, not because anything is scheduled.

| Ticker | Company | Earnings flag | Reports today |
|---|---|---|---|
| AAPL | Apple Inc. | yes | no |
| MSFT | Microsoft Corporation | yes | no |
| NVDA | NVIDIA Corporation | yes | no |
| GOOGL | Alphabet Inc. Class A | yes | no |
| AMZN | Amazon.com, Inc. | yes | no |
| IWM | iShares Russell 2000 ETF | no | no |
| GLD | SPDR Gold Shares | no | no |
| TLT | iShares 20+ Year Treasury Bond ETF | no | no |

## Big S&P 500 today

**No rows.** Not one name on the 2026-12-21 US calendar is an S&P 500 constituent or a US-listed
reporter at or above the $50B floor, so there is nothing to rank by reaction potential. The
table is published with its header so the reader can see the columns that would have been
filled, and the roster is verified empty rather than skipped.

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

## Non-US primary listings

**No rows.** The standing Pass B candidate list (50 large non-US issuers with US-market
relevance — ASML, TSMC, Samsung, SK hynix, Toyota, Sony, MUFG, Nintendo, Novartis, Novo Nordisk,
SAP, Shell, HSBC, Alibaba, Tencent, BHP, Petrobras and the rest) was checked against the global
earnings-date board for 2026-12-21: **none of the 50 has a release scheduled on the fire date**,
and the largest name on the whole global board that day is ~$1.1B. No candidate was published
without an issuer-confirmed date, so nothing is published here.

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

## Just below the line - excluded by the $50B floor

US-listed common shares in the **$40B-$50B** band that the floor excluded, one row per issuer at
the issuer-level market cap, sorted by cap descending. The scanner's band holds **69** US names;
the 10 largest are published. None of them reports on 2026-12-21 (next scheduled prints run from
2027-01-27 to 2027-03-16), which is the point of the column: it separates "too small to be on
this list" from "did not report".

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| UI | Ubiquiti Inc. | $48.7B | no |
| FNV | Franco-Nevada Corporation | $48.3B | no |
| CVE | Cenovus Energy Inc. | $47.6B | no |
| ZS | Zscaler, Inc. | $46.7B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $46.5B | no |
| NTRA | Natera, Inc. | $45.4B | no |
| TRI | Thomson Reuters Corporation | $43.5B | no |
| VIK | Viking Holdings Ltd | $43.3B | no |
| FER | Ferrovial N.V. | $43.3B | no |
| WCN | Waste Connections, Inc. | $42.4B | no |

## Notes

- **The empty roster is a result, not a gap.** Two independent calendars agree that the
  in-scope US roster is empty, so the run stopped there instead of pulling a third, fourth and
  fifth source. Calendar-source fetches: **4 attempts** — 2 worked (EarningsWhispers
  server-rendered calendar, TradingView scanner earnings-date board) and 2 were blocked (Yahoo
  Finance, Nasdaq). TradingView scanner POSTs: **24** — 7 productive pulls (4 population-count
  queries, 1 US earnings-date pull, 1 global earnings-date pull, 1 band pull) plus 17
  filter-shape diagnostics spent establishing the request shape this endpoint accepts.
- **Calendar row counts differ by design.** The TradingView US board carries **24** rows for
  2026-12-21 (scheduled dates for micro-caps and OTC shells included); EarningsWhispers counts
  **1** company (RFIL, after the close). Both agree on the thing that matters: no S&P 500
  constituent and no name at or above the $50B floor.
- **S&P 500 membership was verified against the live constituent list**, not from memory: the
  MediaWiki wikitext of `List_of_S&P_500_companies` parsed to **503** symbols (all three symbol
  templates — `NyseSymbol`, `NasdaqSymbol` and `BZX link`), and the control set (BRK.B, GOOGL,
  GOOG, FOX, CBOE) is complete. Zero of the 24 calendar rows is a constituent, so
  `s_and_p_500_hits=0`.
- **Pass B: 50 standing candidates checked, 0 issuer-confirmed for the fire date.** No
  non-US issuer is published, so no issuer IR page had to be fetched — the date could not be
  fixed for any of them.
- **The band is US-listed only, one row per issuer, one source.** Foreign ordinary lines on
  other venues belong to Pass B, and non-common lines were filtered mechanically on the
  description (`Preferred|Pref|Pfd|Notes|Bond|Subordinated|Depositary|Deposit Shs|Perp|Warrant|
  Right|Unit|ADR|Sponsored|Unsponsored|LP|Trust|Income`). HEICO (HEI + HEI.A, both $40.9B at
  the issuer level) is a multi-class issuer and is not in the published top 10; the band beyond
  row 10 continues with ALAB ($42.1B), HEICO ($40.9B) and RKLB ($40.4B).
- **The band is a lower bound on the excluded set.** Names below $40B are excluded by the band,
  not by the floor, and the per-day count of reporters below the band was not enumerated.
- **Yahoo cross-check was not possible.** Yahoo Finance's earnings calendar page returned no
  server-rendered rows and its quote endpoints answered HTTP 429 (rate limit) from this egress,
  so the band caps are the scanner's issuer-level figures without a Yahoo cross-check; any
  spread beyond 5% between the two would have been flagged here.
- **No reaction columns are published** because the roster is empty: nothing to sort, nothing to
  score, and `reaction_degraded` is absent rather than 0.
- **No "Already reported" table.** No in-scope name printed before the 06:00 ET fire on
  2026-12-21 — the overnight wave carried no S&P 500 constituent, no name at or above the $50B
  floor and no Pass B issuer.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| EarningsWhispers earnings calendar | `https://www.earningswhispers.com/calendar/20261221` | ok | server-rendered; page metadata states 1 company on 2026-12-21 (0 before the open, 1 after the close, including RFIL) |
| TradingView scanner - earnings-date board | `scanner.tradingview.com/america/scan` (`earnings_release_next_date` = 2026-12-21) and `.../global/scan` | ok | 24 US rows for the fire date, 81 rows globally, largest global name ~$1.1B; the global board is what clears the Pass B standing list. 24 scanner POSTs this run (7 productive pulls + 17 filter-shape diagnostics) |
| S&P 500 constituent list | MediaWiki API, `List_of_S&P_500_companies` wikitext | ok | 503 symbols from all three symbol templates; control set BRK.B / GOOGL / GOOG / FOX / CBOE complete |
| Yahoo Finance earnings calendar | `finance.yahoo.com/calendar/earnings?day=2026-12-21`, `query1/query2.finance.yahoo.com` | degraded | page carries no server-rendered rows and the quote/crumb endpoints answered HTTP 429 from this egress; not needed for the roster, no cross-check possible |
| Nasdaq earnings calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-21` | degraded | HTTP/2 stream error, then a 45s timeout with no bytes received; not needed for the roster |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,894 of 5,479 (69 in the band, 412 at or above the floor, 104 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list — never from memory.
- Report dates confirmed against issuer sources for every name near the inclusion boundary; no
  name was published without one, and the empty roster rests on two independent calendars that
  agree.
- Reaction columns are computed from measured bars, past report dates and option chains; a value
  that could not be measured is published as `n/a` and counted in `reaction_degraded`. With an
  empty roster there was nothing to measure.
- The roster is ranked by reaction potential, not by market cap — vacuously satisfied on an
  empty roster.
- The non-US table is a separate table and never overlaps the US roster.
- The market-cap floor is published with what it excludes; the band table names the names the
  floor kept out, and no roster row is inside the floor by less than $0.5B.
- The floor itself is published in the front matter, in the `## TL;DR` and in
  `## Source health`, and the three counts add up:
  5,479 = 4,894 + 69 + 412 + 104.
- The artifact states its own completeness basis in `coverage_receipt` and `coverage_floor`.
