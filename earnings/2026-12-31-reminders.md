---
date: 2026-12-31
cron: 19-earnings-reminder-daily
fire_time_et: 03:30
snapshot_et: 03:52
source: TradingView america scanner earnings stamps, Seeking Alpha earnings calendar, Yahoo Finance earnings calendar (day page)
primary_source: TradingView america scanner (market cap, report-date stamp) | Yahoo Finance quote pages (cap cross-check)
status: ok
pending_count: 0
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=37 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5456 below_band_us=4867 band_us=69 at_or_above_floor_us=416 no_cap_us=104 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 0
---

# Earnings - Thu 2026-12-31

**OK · earnings reminder 2026-12-31 · year-end session, no S&P 500 or $50B reporter**

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,456** US names,
  **4,867** are below the $40B band floor and therefore out of scope, **69** sit in the
  $40B-$50B band, **416** are at or above the $50B floor, and **104** carry no market cap at
  all.
- **No S&P 500 constituent and no US-listed name at or above the $50B floor reports today.**
  The TradingView scanner stamped **16** US/OTC names for the fire date across all its
  exchanges and the largest is Taylor Devices (TAYD) at **$195M**; a separate scan of all
  **503** live S&P 500 constituents for a fire-day stamp returned **zero** hits, and a
  date-window scan restricted to names at or above $40B returned **zero** rows.
- **Three independent calendars agree the day is thin.** The TradingView scanner, Seeking
  Alpha (**19** events, largest published cap **$1.48B**) and the Yahoo Finance day page
  (**4** events, largest **$218M**) name **37** distinct reporters between them, every one a
  micro-cap far below the band floor. None of the three lists contains an S&P 500 member or
  a name above $50B.
- **No reaction scores are published.** The US roster is empty, so there is no row to score;
  the reaction helper was not run. The band table is sorted by market cap, not by reaction.
- **No non-US issuer on the standing list publishes today either**, so the non-US table is
  empty: the nearest confirmed prints are TSMC (14 January 2027), KDDI (22 January 2027),
  ASML (27 January 2027), SK hynix (28 January 2027), Samsung Electronics (4 February 2027)
  and Toyota (10 February 2027).

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - | - | - | - | - | - |

**No rows.** No S&P 500 constituent and no US-listed reporter at or above the $50B market-cap
floor is scheduled to report on 2026-12-31. Every US name carried by today's calendars is a
sub-$40B micro-cap and is therefore out of scope for this reminder; the names the scanner
stamped are listed in the notes with their caps.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - |

**No rows.** All **47** standing Pass B candidates were checked against their own calendars
and the per-market scanner stamps: **none** publishes results on the fire date. Two
non-US issuers carry a fire-date stamp and neither is published — Token Corporation
(1766.T, Tokyo, ~$1.2B) is stamped for 31 December but the Tokyo Stock Exchange is **closed
all day** that date, so the stamp cannot be a print, and Token is far below the floor and
outside the standing list; the German stamps (DATAGROUP, CEL-SCI, Conavi Medical) fall on
a date on which **Xetra is closed**, and the London stamps (Roadside Real Estate, Conygar,
Former BL Stores) are on a half-day LSE session for issuers below $150M that are outside the
standing list.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $48.75B | no |
| CVE | Cenovus Energy Inc. | $48.69B | no |
| ZS | Zscaler, Inc. | $48.21B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $45.92B | no |
| NTRA | Natera, Inc. | $44.71B | no |
| TRI | Thomson Reuters Corporation | $44.21B | no |
| FER | Ferrovial N.V. | $43.96B | no |
| WCN | Waste Connections, Inc. | $43.91B | no |
| VIK | Viking Holdings Ltd | $42.18B | no |
| HEI | HEICO Corporation | $40.54B | no |

## Notes

- **Every calendar hit on the fire date, and why it is not in the tables.** The **37** distinct
  names carried by the day's calendars were all checked. Sixteen came from the TradingView
  scanner's fire-day stamp across its US and OTC exchanges: TAYD (Taylor Devices, $195M),
  ENGN (enGene Therapeutics, $124M), CVM (Cel-Sci, $21M), NCPL (Netcapital, $3.7M), YCBD
  (cbdMD, $2.7M) and the OTC lines CAMZF, SEAC, CNVIF, ASPU, REGRF, CRMTQ, DTGI, BIGGQ,
  PNSTQ, ONCSQ and PRHAF — every one is below the $40B band floor and therefore out of
  scope. Nineteen more came from the Seeking Alpha calendar (FOIL, TLSA, NRT, BRID, SFWL,
  SPHL, MLGO, CCM, EPSM, HUHU, TDTH, GFAI, NAMI, IMTE, ENLV, PMAX, INLF, VWAV, plus TAYD)
  and four from the Yahoo Finance day page (UXIN, ENGN, SIDU, AXG): the largest market cap
  published for any of them anywhere today is **$1.48B** (FOIL, Londian Wason New Energy),
  and all are out of scope.
- **Scanner calls are published so drift is visible.** This fire issued **85** scanner
  POSTs against a rule that says one universe pull: **27** for the floor counts, the band and
  the roster sweeps (two of which were malformed-URL attempts), and **58** for the per-market
  sweeps — 15 Pass B, 15 already-reported, 15 recent-print-window and 13 standing-list. The
  count is well above the ~22-call benchmark measured on 2026-12-11, and it is published here
  because the rule is unaudited and an unaudited rule drifts.
- **S&P 500 membership was verified against the live constituent list**, not from memory: the
  Wikipedia wikitext parse returned **503** symbols and the control check passed for BRK.B,
  GOOGL, GOOG, FOX and CBOE. A scan of all 503 for a fire-day earnings stamp returned
  **zero** hits, and a date-window scan of every US name at or above a $40B cap returned
  **zero** rows, so no S&P 500 member and no large-cap name reports on the fire date.
- **CBOE's TradingView line sits on the `CBOE` exchange**, not on NASDAQ/NYSE/AMEX, so it
  is outside the scanner filter used for the floor counts. A separate scan of that exchange
  for a fire-date stamp returned **zero** rows and the ticker itself carries a $39.6B cap
  (below the band floor), so the roster conclusion is unaffected.
- **No reaction columns are published.** The US roster is empty, so there is no row to score
  and the reaction helper was not run; `reaction_degraded` is therefore absent rather than
  zero-by-omission, and the band table carries market cap only.
- **Band table:** ten rows, all US-listed common shares that are not S&P 500 constituents, at
  the scanner's issuer-level cap. HEICO appears once at the issuer-level $40.54B — the
  scanner prices both HEI and HEI.A at that figure, and Yahoo's per-class caps ($48.54B and
  $35.53B) are class-level figures, not the company cap; the other class is named here rather
  than published as a second row. Yahoo is the cross-check only, and every published row
  agrees with the scanner within 4% (FNV 0.7%, CVE 0.4%, ZS 3.6%, TEVA 0.1%, NTRA 0.6%, TRI
  0.2%, FER 0.3%, WCN 1.2%, VIK 0.5%). **Brookfield Infrastructure Partners (BIP) was dropped
  from the table:** Yahoo prices it at $57.33B against the scanner's $40.25B, a 42%
  disagreement on a partnership-interest line, so its band placement cannot be asserted. The
  band is a **lower bound** on the excluded set: names below $40B are excluded by the band,
  not by the floor, and the per-day count of reporters below the band was not enumerated.
- **Watchlist:** `refs/watchlist.yaml` fetched successfully (AAPL, MSFT, NVDA, GOOGL, AMZN,
  IWM, GLD, TLT) and none of those names reports today — AAPL and AMZN on 4 February 2027,
  MSFT on 26 January 2027, NVDA on 24 February 2027, GOOGL on 2 February 2027, and the three
  ETFs do not report — so the *Your watchlist* section is omitted rather than shipped empty.
- **Ticker convention:** the non-US table would carry each issuer's primary listing with its
  exchange suffix and the US line in parentheses. It is empty on this fire, so no row is
  published in either form.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Coverage floor (scope limit) — TradingView america scanner | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,867 of 5,456 (69 in the band, 416 at or above the floor, 104 with no cap) |
| TradingView america scanner | `scanner.tradingview.com/america/scan` — `earnings_release_next_date`, `market_cap_basic`, `exchange`, `type` | ok | The roster source: 16 US/OTC names stamped for 2026-12-31, the largest $195M; all 503 S&P 500 constituents scanned for a fire-day stamp, zero hits; a date-window scan restricted to caps at or above $40B returned zero rows; the coverage floor's four population counts measured from the same scanner. The scanner's per-name stamp is refreshed asynchronously, which is why the roster conclusion is cross-checked against two independent calendars below |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three symbol templates; control check passed for BRK.B, GOOGL, GOOG, FOX and CBOE |
| Seeking Alpha earnings calendar | `seekingalpha.com/earnings/earnings-calendar/2026-12-31` | ok | 19 events for 31 December 2026, every published market cap under $1.5B — independent confirmation that no large-cap name reports |
| Yahoo Finance earnings calendar (day page) | `finance.yahoo.com/calendar/earnings?day=2026-12-31` | ok | 4 events (UXIN, ENGN, SIDU, AXG), largest published cap $218M; the page rendered server-side on this fire |
| Yahoo Finance quote pages (cap cross-check) | `finance.yahoo.com/quote/<SYM>/` | ok | Read the published market cap for all ten band rows and for BIP; every published row agrees with the scanner within 4%, HEICO at 19% (multi-class) and BIP at 42% (partnership line) are the exceptions and are handled in the notes |
| Non-US market sweeps | `scanner.tradingview.com/<market>/scan` over 15 markets (taiwan, japan, korea, hongkong, australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain, netherlands) | ok | No standing Pass B candidate carries a fire-date stamp; the nearest stamps are TSMC 14 January 2027, KDDI 22 January, ASML 27 January, SK hynix 28 January, Samsung 4 February and Toyota 10 February 2027 |
| Market holiday calendar | `stockswipenews.com/articles/new-years-market-hours-2026-2027/` | ok | NYSE and Nasdaq trade a full session on 31 December; **Xetra and the Tokyo Stock Exchange are closed all day**, London and Euronext close early — which is why the fire-date stamps on TSE and Xetra names cannot be prints |
| AskTheDate earnings calendar | `asktheterminal.com/America/New_York/en/earnings-calendar/2026-12-31/` | degraded | Not served from this egress (404 / load failure); replaced by the TradingView scanner plus the Seeking Alpha and Yahoo calendars above |
| Nasdaq earnings calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-31` | degraded | Unreachable from this egress (HTTP 000 — a blocked origin, not a rate limit); the roster conclusion does not depend on it |
| EarningsWhispers calendar | `earningswhispers.com/calendar/20261231` | degraded | The page is served but the roster loads in JavaScript — zero roster rows in the returned HTML; replaced by the scanner and the two calendars above |
| Yahoo Finance quote API | `query1.finance.yahoo.com/v7/finance/quote` | degraded | `Unauthorized` from this egress (HTTP 401); the band cap cross-check was completed with Yahoo's quote **pages** instead, which serve fine |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every name near the inclusion boundary;
  no name came near the boundary on this fire, and the two fire-date non-US stamps were
  excluded on their own exchanges' published holiday calendars.
- The empty US roster was treated as the result, not a failure to disprove: three independent
  calendar sources agree it is empty, and no further re-confirmation was attempted.
- Reaction columns are computed from measured bars, past report dates and option chains; with
  an empty roster there is no row to measure, and nothing was estimated from market cap or
  from a similar name.
- One number per field, one source per field: the scanner owns the market cap and the report
  date, Yahoo's quote pages are the cross-check, and the spreads above 5% are published
  rather than averaged.
- **Four source paths failed from this egress, and none of them degraded the artifact** — each
  was replaced by a working equivalent, so `degraded_sources` is 0 and the run is clean: the
  AskTheDate calendar page (404) by the TradingView scanner plus the Seeking Alpha and Yahoo
  calendars; the Nasdaq earnings calendar API (HTTP 000) by the same; the EarningsWhispers
  calendar page (roster now loads in JavaScript) by its day-level content read through the two
  working calendars; and the Yahoo quote API (`Unauthorized`) by Yahoo's quote pages, which
  served every band cap the cross-check needed. The failures are recorded in `## Source
  health` as degraded rows.
