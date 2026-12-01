---
date: 2026-12-01
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:12
source: EarningsWhispers earnings calendar + Nasdaq earnings calendar API + Yahoo Finance earnings calendar + TradingView america scanner + Wikipedia S&P 500 constituent list
primary_source: TradingView america scanner (market cap, issuer-level USD) | Nasdaq/Zacks (EPS consensus) | EarningsWhispers (revenue estimate, release timing) | issuer IR pages and issuer press releases (report date, local release hour)
status: ok
pending_count: 4
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
degraded_sources: 2
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=34 s_and_p_500_hits=4 bigcap_hits=2 us_roster_rows=4 band_rows=7
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5521 below_band_us=4931 band_us=69 at_or_above_floor_us=414 no_cap_us=107 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Tue 2026-12-01

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,521** US names,
  **4,931** are below the $40B band floor and therefore out of scope, **69** sit in the
  $40B-$50B band, **414** are at or above the $50B floor, and **107** carry no market cap at
  all.
- **Four names are in scope today, and one of them is the only heavyweight.** Marvell
  (MRVL, $127.2B) is the sole calendar row at or above the $50B floor; Okta (OKTA,
  $37.8B), NetApp (NTAP, $33.2B) and Copart (CPRT, $29.6B) are published because they are
  S&P 500 constituents, whatever their cap. **All four report after the 06:00 ET fire**, so
  every row is `pending`.
- **The reaction ranking is led by Okta, not by Marvell.** Okta's mean absolute move over
  its last four reports is **18.82%** — the largest in the roster by a wide margin — with
  Marvell at 9.90%, NetApp at 6.76% and Copart at 2.31%. The roster is ranked by that
  reaction potential, not by market cap.
- **The implied-move column could not be measured on any row.** Cboe's delayed-quote option
  chain is Cloudflare-blocked from this egress, so `Implied move %` reads `n/a` for all four
  names; per the contract the score substitutes the average absolute move, which is why every
  reaction score equals its `Avg abs move %`.
- **No non-US issuer is published.** None of the 47 standing Pass B candidates has an
  issuer-confirmed 1 December report date, and no name printed before the 06:00 ET fire, so
  the *Already reported* table is omitted rather than shipped empty.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OKTA | Okta, Inc. | AMC 5:00 PM | 0.43 | $815.52M | $37.8B | +4.21 | +158.49 | 18.82 | n/a | beat | 18.82 | pending | - |
| MRVL | Marvell Technology, Inc. | AMC 4:30 PM | 0.79 | $3.16B | $127.2B | +3.12 | +62.13 | 9.90 | n/a | beat | 9.90 | pending | - |
| NTAP | NetApp, Inc. | AMC 5:30 PM | 2.14 | $2.12B | $33.2B | -2.01 | +58.92 | 6.76 | n/a | beat | 6.76 | pending | - |
| CPRT | Copart, Inc. | BMO 8:00 AM | 0.40 | $1.18B | $29.6B | -3.77 | -15.41 | 2.31 | n/a | miss | 2.31 | pending | - |

Report dates and local release times are issuer-confirmed: Marvell's IR calendar carries
"Dec 1, 2026 1:30 pm PST — Q3 2027 Marvell Technology, Inc. Earnings Conference Call";
Okta's own release says third-quarter fiscal 2027 results (quarter ended October 31, 2026)
come after the US close on Tuesday December 1, 2026, with the webcast at 5:00 p.m. ET;
NetApp's 10 November press release says results for the second quarter of fiscal 2027
(quarter ended October 30, 2026) are announced after market close on December 1, 2026, with
a 2:30 p.m. PT (5:30 p.m. ET) call; Copart's IR page and its 17 November release say first-
quarter fiscal 2027 results are released before the market opens on Tuesday December 1,
2026, with the call at 8:00 a.m. ET — after this 06:00 ET fire, so the row is `pending`.

`Prior result` is the most recent reported quarter: MRVL, OKTA and NTAP beat (Yahoo
`earningsHistory`, surprise +0.99%, +8.93% and +21.54% respectively); CPRT **missed**
(-8.52%). `Avg abs move %` is the mean absolute reaction over each name's last four reports
(report dates from Nasdaq `earnings-surprise`, bars from the Yahoo chart API), so the
sample size is four events for every row.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 47-name standing Pass B candidate list was checked against per-market
TradingView date sweeps for 15 markets (japan, korea, taiwan, hongkong, australia, canada,
brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands): **no
standing candidate has an issuer-confirmed 1 December report date.** The one standing
candidate a US calendar carried — BHP — is excluded on Rule B and is named in the Notes.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $49.9B | no |
| NTRA | Natera, Inc. | $46.4B | no |
| ZS | Zscaler, Inc. | $42.7B | no |
| RKT | Rocket Companies, Inc. | $41.5B | no |
| UI | Ubiquiti Inc. | $40.7B | no |
| RBLX | Roblox Corporation | $40.6B | no |
| HEI | HEICO Corporation | $40.2B | no |

Seven US-listed common shares sit in the $40B-$50B band and are excluded by the floor;
**none of them reports on 1 December**. Caps and order come from one TradingView scanner row
(issuer-level `market_cap_basic`). HEICO's second class (HEI.A) carries the same
issuer-level cap and is not published as a second row. Foreign issuers whose only US line
is an ordinary or depositary line (Teva, Thomson Reuters, Waste Connections, ArcelorMittal,
Ambev, Honda, Viking Holdings, Ferrovial, Vale, Haleon, AngloGold, Sea) are not US names
for band purposes and are excluded from this table, as is BeOne Medicines (ONC, $49.0B),
whose Nasdaq line is an ADS on a Swiss-domiciled issuer whose primary listing is HKEx.
Names below $40B are excluded by the band, not by the floor, and the band is a lower bound
on the excluded set.

## Notes

- **Ranked by reaction potential, not by market cap:** Okta (18.82) leads Marvell (9.90),
  NetApp (6.76) and Copart (2.31) on the mean absolute reaction over their last four
  reports. Marvell is the largest name in the roster and the third-largest mover.
- **Okta carries the widest reaction history in the roster** — three post-earnings jumps of
  11% to 30% over its last four reports against a +158.49% YTD move, with the 1 December
  print landing after the close at 5:00 p.m. ET.
- **Copart is the only miss in the roster** (prior quarter -8.52% versus consensus) and the
  only one down on both windows measured: -3.77% on the prior session and -15.41% YTD. It
  also publishes before the open, so its print lands before the 08:30 ET pre-market brief
  is written.
- **Rule B exclusion — an aggregator date an issuer-owned calendar contradicts.** The Nasdaq
  calendar carries **BHP Group Limited** ($187.1B, the largest cap on the calendar) for
  1 December with no EPS forecast, no estimate count and no release time. BHP's own
  financial calendar (`bhp.com/investor-centre/financial-calendar`) shows **no 1 December
  2026 event**: its past events are the AGM on 22 October 2026 and the Operational Review
  for the quarter ended 30 September 2026 on 20 October 2026, and its next events are the
  Operational Review for the quarter ended 31 December 2026 on 21 January 2027 and the
  half-year results on 16 February 2027. Not published, and the Nasdaq stamp is recorded
  as wrong.
- **The rest of the calendar is out of scope by cap, not missing.** NIO, MongoDB (MDB),
  Trip.com (TCOM), Credo (CRDO), GitLab (GTLB), Box, nCino (NCNO), Asana, Cerence (CRNC),
  Ooma (OOMA), HealthEquity (HQY), Citi Trends (CTRN), Vestis (VSTS), Amber Road (AMBR),
  Driven Brands (DRVN), Goosehead (GSHD), Verge (VLGEA), and the remaining small-cap rows
  all report today below the $40B band floor. **Endava (DAVA)** is carried by Yahoo and
  Nasdaq for 1 December but Endava's own release says FY2026 results are postponed after
  the restatement investigation with the date still to be announced — not published. The
  **per-day count of reporters excluded by the band was not enumerated**; a market-cap pull
  for every calendar row does not fit the discovery window, and no figure here is estimated.
- **Completeness basis.** 34 distinct companies were scanned on the fire date across three
  calendars (EarningsWhispers 18 rows — 5 before the open, 13 after the close; Nasdaq 30
  rows; Yahoo Finance 25 server-rendered rows); 4 of them are S&P 500 constituents and 2
  are at or above the $50B floor (MRVL, BHP). The TradingView `america` date sweep for the
  fire date returns 19 US names with a 1 December stamp, which agrees with the calendars
  except for USAU, AVXL and YJ (stamp only, not on any calendar) and NIO and AMBR (on the
  calendars, no US stamp) — every published name was confirmed on a second source.
- **The implied-move column is `n/a` on every row.** Cboe's delayed-quote chain
  (`cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json`) answers a Cloudflare
  challenge from this egress, so no straddle could be priced. Per the contract a missing
  implied move is substituted by the average absolute move, so each reaction score equals
  its `Avg abs move %`; no reaction value was estimated from a market cap or a peer name.
- **EPS basis.** Consensus EPS is Nasdaq/Zacks (adjusted): MRVL $0.79, OKTA $0.43, NTAP
  $2.14, CPRT $0.40. EarningsWhispers publishes a different adjusted figure for three of
  the four (MRVL $1.10, OKTA $0.93, NTAP $2.60; CPRT $0.40 agrees) — spreads beyond the 2%
  tolerance are noted here rather than averaged. Revenue estimates are EarningsWhispers
  (USD, and the cleanest figure for every name here).
- **Pass B completeness:** 47 standing candidates checked against 15 per-market date sweeps
  and issuer-owned calendars; **0** candidates had an issuer-confirmed 1 December report
  date, so the non-US table is empty and BHP is the one name a US calendar carried.
- **No pre-fire print, so no *Already reported* table.** None of the in-scope names and
  none of the standing Pass B candidates published a timestamped release before 06:00 ET, so
  the section is omitted rather than shipped empty.
- **No watchlist section.** The published watchlist (`refs/watchlist.yaml`) was fetched
  successfully and carries 8 tickers (AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD, TLT);
  **no watchlist ticker reports today**, so the section is omitted rather than shipped
  empty.
- **Market-cap source:** all caps come from the TradingView `america` scanner
  (`market_cap_basic`, issuer-level USD) — the same source that defines the band, so the
  band order and the band caps come from one row each. Yahoo's `v7/finance/quote` endpoint
  answers `Unauthorized` from this egress and was not used.
- **Ticker convention (primary listing first):** a foreign issuer is published on its
  primary listing with its US line in parentheses — never an OTC headline.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| EarningsWhispers earnings calendar | `https://www.earningswhispers.com/calendar/20261201` | ok | server-rendered; 18 names (5 before the open, 13 after the close), matching the page's own headline |
| EarningsWhispers company pages | `https://www.earningswhispers.com/stocks/{MRVL,OKTA,NTAP,CPRT}` | ok | 165-168 KB pages with the `ewc` cookie; revenue estimates and the before/after-close flag |
| Nasdaq earnings calendar API | `https://api.nasdaq.com/api/calendar/earnings?date=2026-12-01` | ok | 30 rows with EPS consensus, estimate counts, fiscal quarter and BMO/AMC stamps; no revenue field |
| Yahoo Finance earnings calendar | `https://finance.yahoo.com/calendar/earnings?day=2026-12-01` | ok | 25 rows server-rendered; cross-check only |
| Marvell IR calendar | `investor.marvell.com/news-events/ir-calendar` | ok | issuer-confirmed: Dec 1, 2026, 1:30 pm PST — Q3 FY2027 earnings call |
| Okta IR news release | `investor.okta.com/news-and-events/news-releases/` | ok | issuer-confirmed: Q3 FY2027 results after the US close on Dec 1, 2026; webcast 5:00 p.m. ET |
| NetApp issuer press release | `netapp.com/newsroom/press-releases/news-rel-20261110-705988/` | ok | issuer-confirmed: Q2 FY2027 results after market close on Dec 1, 2026; call 2:30 p.m. PT |
| Copart IR page and release | `copart.com/investorrelation` and the 17 Nov 2026 release | ok | issuer-confirmed: Q1 FY2027 results before the open on Dec 1, 2026; call 8:00 a.m. ET |
| BHP financial calendar | `bhp.com/investor-centre/financial-calendar` | ok | no 1 December 2026 event — the Nasdaq stamp is wrong (Rule B exclusion) |
| Coverage floor (scope limit) — TradingView america scanner | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), `earnings_release_next_date` / `earnings_release_date`, constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,931 of 5,521 (69 in the band, 414 at or above the floor, 107 with no cap) |
| TradingView per-market scanner | `scanner.tradingview.com/<market>/scan` (15 market slugs) | ok | Pass B completeness evidence; no standing candidate carries a 1 December stamp |
| Wikipedia S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three templates (`NyseSymbol`, `NasdaqSymbol`, `BZX link`); controls BRK.B / GOOGL / GOOG / FOX / CBOE all present |
| Yahoo chart API | `query1.finance.yahoo.com/v8/finance/chart/<SYM>` | ok | daily bars for the reaction columns (prior-day move, YTD move, average absolute move) |
| Nasdaq `earnings-surprise` | `api.nasdaq.com/api/company/<SYM>/earnings-surprise` | ok | past report dates (M/D/YYYY) for the four-event reaction average |
| Cboe delayed-quote option chain | `cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json` | failed (Cloudflare challenge) | the implied-move column is `n/a` on all four roster rows and the score substitutes the average absolute move; recorded as one degraded source for the reply's `errors:` count |
| Investing.com earnings calendar | `https://www.investing.com/earnings-calendar/?day=2026-12-01` | failed (HTTP 403) | redundant source — four independent sources agreed on the roster, so no published field was degraded; recorded as one degraded source for the reply's `errors:` count |

## Rules applied

- S&P 500 membership verified against the live constituent list (503 symbols, control
  checks passed) — never from memory.
- Report dates confirmed against issuer-owned pages for every published name and for the
  one calendar hit excluded on Rule B; the exclusion is named in the Notes.
- A name with an issuer-confirmed date but no release hour is not published, and an
  aggregator-only date is not published.
- Reaction columns computed from measured bars, past report dates and option chains; a
  value that could not be measured is published as `n/a` and named in the source health.
- The roster is ranked by reaction potential, not by market cap.
- The non-US table is a separate table, and it never overlaps the US roster.
- The market-cap floor is published with what it excludes — in the front matter, in the
  `## TL;DR` and in the `## Source health` — and the counts add up.
- The artifact states its own completeness basis in the `coverage_receipt`; every hit that
  is not published is named in the Notes with its reason.
