---
date: 2026-12-22
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:05
source: EarningsWhispers earnings calendar + TradingView earnings-date scanner + Midgard batch results calendar + Yahoo Finance
primary_source: Yahoo Finance (market cap, EPS est, revenue est) | EarningsWhispers (release timing) | Paychex IR (report date)
status: ok
pending_count: 1
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
degraded_sources: 1
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=6 s_and_p_500_hits=1 bigcap_hits=0 us_roster_rows=1 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5482 below_band_us=4898 band_us=68 at_or_above_floor_us=413 no_cap_us=103 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Tue 2026-12-22

**OK · Earnings reminder · one in-scope US name reports today**

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, market_cap_basic, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,482** US names,
  **4,898** are below the $40B band floor and therefore out of scope, **68** sit in the
  $40B-$50B band, **413** are at or above the $50B floor, and **103** carry no market cap at
  all.
- **One in-scope name reports today: Paychex (PAYX), before the open.** It is an S&P 500
  constituent, so it is on the list even though its $38.25B market cap is below the $50B
  floor. Consensus is $1.28 EPS on $1.62B revenue, and the prior quarter was a beat
  (+1.6% vs estimate).
- **It is a thin day, not a broken pull.** Three independent calendars (EarningsWhispers,
  the TradingView earnings-date screen and a batch European/US results calendar) agree that
  only KB Home and Paychex report among large US names on Tuesday 22 December, and no
  standing non-US candidate reports on the fire date.

## Your watchlist

The published watchlist was fetched successfully (refs/watchlist.yaml, 8 tickers). **No
watchlist name reports earnings today** — the five earnings-flagged mega-caps all report in
late January or later, and the three ETF legs do not report.

| Ticker | Company | Earnings flag | Reports today |
|---|---|---|---|
| AAPL | Apple Inc. | yes | no |
| MSFT | Microsoft Corporation | yes | no |
| NVDA | NVIDIA Corporation | yes | no |
| GOOGL | Alphabet Inc. Class A | yes | no |
| AMZN | Amazon.com, Inc. | yes | no |
| IWM | iShares Russell 2000 ETF | no | no (ETF) |
| GLD | SPDR Gold Shares | no | no (ETF) |
| TLT | iShares 20+ Year Treasury Bond ETF | no | no (ETF) |

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PAYX | Paychex, Inc. | BMO (before the open; call 9:30 AM ET) | 1.28 | $1.62B | $38.25B | -2.14 | -1.05 | 3.81 | n/a | beat (+1.6% vs est) | 3.81 | pending | - |

## Non-US primary listings

No standing non-US candidate reports on the fire date, so this table is published empty
rather than padded.

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

- The 50-issuer standing Pass B list (ASML, TSMC, Samsung, Toyota, Sony, Novartis, Novo
  Nordisk, Shell, HSBC, SAP, Alibaba, Tencent, BHP, Petrobras, Sea Limited and the rest) was
  checked against a batch European/US/Nordic results calendar that carries the next 28 days
  of reporting dates. **Zero** of them carry 22 December 2026, and **zero** were published —
  no row is issuer-confirmed for this date, and an aggregator date alone would not be
  publishable.
- One non-US name did print overnight and is out of scope: Hornbach Holding AG (German
  issuer, OTC line HBBHF, about $1.6B cap) is carried by the aggregator with a 01:00 ET
  release on 22 December. It is not an S&P 500 member, not a US-listed ordinary line, and
  not on the standing Pass B list, and its date was not confirmed on an issuer-owned page —
  so it is recorded here and not published as a row.

## Just below the line

The $40B-$50B band that the $50B floor excluded, US-listed common shares only, one row per
issuer at the scanner's issuer-level market cap. **None of them reports today** — this
table is the cliff, made visible.

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| CCEP | Coca-Cola Europacific Partners plc | $49.9B | no |
| UI | Ubiquiti Inc. | $48.9B | no |
| FNV | Franco-Nevada Corporation | $48.6B | no |
| CVE | Cenovus Energy Inc | $47.9B | no |
| NTRA | Natera, Inc. | $47.1B | no |
| ZS | Zscaler, Inc. | $47.0B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $46.3B | no |
| FER | Ferrovial N.V. | $43.5B | no |
| TRI | Thomson Reuters Corp | $43.0B | no |
| VIK | Viking Holdings Ltd | $42.7B | no |

## Notes

- **PAYX is the only roster row.** It qualifies on S&P 500 membership, not on size: its
  $38.25B market cap is below the $50B floor, so it carries no boundary_case flag (that
  flag is reserved for names inside the floor by less than $0.5B).
- **Every other calendar name on the fire date is out of scope, with the reason.** KB Home
  (KBH, $2.29B) — below the floor and not an S&P 500 constituent. Bright Minds Biosciences
  (DRUG, $370M) — below the $40B band floor. Limoneira (LMNR, $171M) — same. GEE Group (JOB,
  $26.7M) — same. SRX Global (SRXH, $10.9M) — same; EarningsWhispers carries SRXH as "SRx
  Health Solutions", a different issuer on the same ticker, and neither is in scope.
- **Report date confirmed against the issuer, not an aggregator.** Paychex's own press
  release of 8 December 2026 states that fiscal 2027 second-quarter results (quarter ended
  30 November 2026) will be released on Tuesday 22 December 2026 **before the financial
  markets open**, with the conference call at 9:30 a.m. ET. Yahoo's earnings calendar carries
  the same date with isEarningsDateEstimate: false, and EarningsWhispers lists it before
  the open. The release hour itself is not published by the issuer, so the row says "before
  the open" rather than a clock time.
- **Reaction columns.** Prior day (-2.14%) and YTD (-1.05%) are measured from Yahoo daily
  bars through the 21 December close. Avg abs move (3.81%) is the mean absolute reaction over
  the last four reported quarters (19 Dec 2025: 1.72%, 25 Mar 2026: 3.03%, 24 Jun 2026:
  1.72%, 23 Sep 2026: 8.77%), each measured as close(D-1) to close(D) because Paychex has
  released before the open in all four cases. Prior result is the latest quarter (period
  ended 31 Aug 2026, reported 23 Sep 2026): EPS $1.34 vs $1.32 estimated — a beat, +1.6%.
- **Implied move is n/a, and the score is therefore the avg abs move.** The contract asks
  for the straddle at the expiry ON the report date; Paychex has no 22 December 2026 expiry
  in the chain, the next one being 14 January 2027 — 23 days out, whose premium is mostly
  time value rather than the earnings event. The Cboe delayed-quote CDN is serving this
  egress a snapshot stamped 2026-11-23 (underlying $112.62 against a live $107.46), so its
  chain cannot be used either. Rather than publish a contaminated number, the column is left
  n/a, the score falls back to the avg abs move per the substitution rule (3.81), and the
  cause is recorded here. This is the one degraded source in the run.
- **Band selection.** 68 US names sit in the $40B-$50B band; the ten largest are published.
  39 band names are S&P 500 constituents and are therefore not repeated here (they belong to
  the roster, whatever their cap), and non-common lines were filtered out in code (NOK's
  sponsored ADR, State Street and Fifth Third depositary lines). HEICO (HEI and HEI.A both
  carry the $41.4B issuer-level cap; Yahoo's per-class figures read $49.2B for HEI) falls
  below the published cut. Names under $40B are excluded by the band, not by the floor, and
  the per-day count of reporters below the band was not enumerated.
- **Market-cap source.** The whole band table uses one source: the TradingView scanner's
  issuer-level market_cap_basic. Yahoo was the cross-check and agrees within 0.5% on
  every published row (the HEICO per-class exception above is the documented case).
- **Scanner calls: 9.** One targeted pull for the calendar names, one for the watchlist
  names, four population-count scans, one band scan, one US earnings-date scan and one
  multi-market sweep. Calendar sources consulted: 3 (EarningsWhispers, TradingView
  earnings-date screen, Midgard batch results calendar), plus Yahoo's earningsDate as a
  fourth confirmation on PAYX.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| EarningsWhispers calendar | https://www.earningswhispers.com/calendar/20261222 | ok | server-rendered; 3 companies on the day (PAYX before the open, KBH and SRXH after the close) |
| TradingView scanner (earnings-date screen) | POST https://scanner.tradingview.com/america/scan — earnings_release_next_date on 2026-12-22 | ok | 5 US names on the day; 1 of them (PAYX) is in scope |
| TradingView scanner (multi-market sweep) | same endpoint, 40 markets, 21-24 Dec | ok | returns US and OTC lines only; no non-US primary listing carries a 22 December release date |
| Batch results calendar | https://www.midgardfinance.com/calendar/ (as of 22 Dec 2026) | ok | 22 Dec carries KB Home and Paychex only; no non-US name on 21-23 Dec |
| Paychex investor relations | https://investor.paychex.com/news-events/press-releases/detail/862/ (8 Dec 2026) and the IR calendar entry | ok | issuer confirms the date and "before the financial markets open"; call 9:30 a.m. ET |
| Yahoo Finance | query1.finance.yahoo.com chart, quote and quoteSummary (earnings, earningsTrend, earningsHistory) | ok | market cap $38.2537B, EPS estimate $1.28 (19 analysts), revenue estimate $1.62B (17 analysts), prior quarter a beat |
| Wikipedia (S&P 500 constituent list) | MediaWiki API wikitext for List of S&P 500 companies | ok | 503 symbols parsed from all three templates; control check passed on BRK.B, GOOGL, GOOG, FOX and CBOE |
| Cboe delayed-quote option chain | cdn.cboe.com/api/global/delayed_quotes/options/PAYX.json | degraded | this egress is served a snapshot stamped 2026-11-23 (underlying $112.62 vs a live $107.46) and no expiry exists on the report date; the implied-move column is n/a |
| Nasdaq API (earnings-surprise / earnings-forecast) | api.nasdaq.com | blocked | connection failed from this egress (not a rate limit); past report dates were read from Yahoo earningsChart instead, so no published value is degraded |
| Yahoo earnings calendar page | finance.yahoo.com/calendar/earnings?day=2026-12-22 | unusable | JS error page ("Oops, something went wrong"); the calendar was covered by the three sources above |
| Coverage floor (scope limit) | scanner.tradingview.com/america/scan — market_cap_basic (issuer-level USD), constants MCAP_FLOOR = $50B and band_low_usd = $40B | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,898 of 5,482 (68 in the band, 413 at or above the floor, 103 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list (503 symbols, control check
  passed) — never from memory. An S&P 500 member is on the list whatever its market cap.
- Report dates confirmed against an issuer-owned source for every published name (Paychex's
  own press release and IR calendar). Aggregator dates alone are not published.
- The reaction columns are measured, never estimated: Yahoo daily bars for prior day and
  YTD, four measured past reactions for the average, Yahoo earningsHistory for the prior
  result. A column that could not be measured is n/a and the cause is named.
- The roster is ranked by reaction potential, not by market cap; the table is sorted by
  Reaction score descending.
- The non-US table is a separate table and never overlaps the US roster; no row is published
  without an issuer-confirmed date.
- The market-cap floor is published in three places — the front matter, the TL;DR and
  Source health — and the counts add up (5,482 = 4,898 + 68 + 413 + 103).
- Read-only reminder: nothing here is a trade instruction.
