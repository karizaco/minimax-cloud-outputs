---
date: 2026-12-30
cron: 19-earnings-reminder-daily
fire_time_et: 03:30
snapshot_et: 03:48
source: EarningsWhispers earnings calendar + TradingView america scanner + AskTheDate earnings calendar + ATLAS earnings calendar + Wikipedia S&P 500 constituent list + issuer IR pages and SEC filings
primary_source: TradingView america scanner (market cap, report-date stamp) | Yahoo Finance quote pages (cap cross-check) | issuer-owned IR pages, press releases and SEC filings (report date, local release hour)
status: degraded
pending_count: 0
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=20 s_and_p_500_hits=0 bigcap_hits=0 us_roster_rows=0 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5459 below_band_us=4869 band_us=68 at_or_above_floor_us=417 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD, filter type stock or dr, exchange match NASDAQ NYSE AMEX, close greater than 1)
degraded_sources: 3
run_status: on_time
---

# Earnings - Wed 2026-12-30

**DEGRADED 3 · earnings reminder 2026-12-30 · no in-scope reporter; three source paths blocked**

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,459** US names,
  **4,869** are below the $40B band floor and therefore out of scope, **68** sit in the
  $40B-$50B band, **417** are at or above the $50B floor, and **105** carry no market cap at
  all.
- **No S&P 500 constituent and no US-listed name at or above the $50B floor reports today.**
  The TradingView scanner stamped **five** US names for the fire date and the largest is
  ChronoScale Holdings (CHRN) at **$1.14B**; a scan of all **503** live S&P 500 constituents
  returned **zero** names with a fire-day stamp, and none within three days either. Three
  independent calendars agree the day is a holiday-week tail.
- **The Nasdaq calendar API was rejected, not read.** It answered once with a 45-name list
  that was not scoped to the requested date — Synopsys and AutoZone were on it, and both had
  already reported on 8 December 2026 (SEC 8-K filings) — and every retry answered HTTP 000.
  It is a degraded source, not a roster source.
- **One large-cap name on an aggregator was wrong and is excluded (Rule B).** Token
  Corporation (1766.T) carries a 2026-12-30 stamp, but the issuer's own disclosure says its
  second-quarter results announcement was **postponed after a cyberattack** and the date is
  still to be determined. It is not in the tables below.
- **No reaction scores are published.** The US roster is empty, so there is no row to score;
  the reaction helper was not run. The band table is sorted by market cap, not by reaction.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - | - | - | - | - | - | - | - |

**No rows.** No S&P 500 constituent and no US-listed reporter at or above the $50B market-cap
floor is scheduled to report on 2026-12-30. Every US name on today's calendar is a micro-cap
and is out of scope for this reminder; the twenty distinct names the day's calendars carry
are named in the notes with their caps.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|
| - | - | - | - | - | - | - |

**No rows.** All **47** standing Pass B candidates were checked and none of them publishes
results on the fire date. The nearest confirmed prints are ASML (27 January 2027), KDDI
(22 January 2027), Roche (28 January 2027), SK hynix (28 January 2027), Samsung Electronics
(4 February 2027), Toyota (10 February 2027), BP (9 February 2027) and HKEX (25 February
2027); Tencent last published on 18 November 2026 and Novo Nordisk on 4 November 2026, and
neither has announced a December date. One Japanese issuer printed on the previous ET day —
Mitsubishi Shokai (2935.T) at roughly 01:50 ET on 29 December — and is far below the floor
and outside the standing list.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| FNV | Franco-Nevada Corporation | $49.1B | no |
| CVE | Cenovus Energy Inc | $48.2B | no |
| ZS | Zscaler, Inc. | $47.6B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $47.2B | no |
| NTRA | Natera, Inc. | $44.7B | no |
| FER | Ferrovial N.V. | $44.5B | no |
| TRI | Thomson Reuters Corporation | $44.0B | no |
| WCN | Waste Connections, Inc. | $43.5B | no |
| VIK | Viking Holdings Ltd | $42.7B | no |
| HEI | HEICO Corporation | $40.8B | no |

## Notes

- **Every calendar hit on the fire date, and why it is not in the tables.** Twenty distinct
  names were carried by the day's calendars and every one of them was checked. From the
  TradingView scanner's fire-day stamp: CHRN (ChronoScale Holdings, $1.14B), DRUG (Bright
  Minds Biosciences, $0.35B), TAYD (Taylor Devices, $0.19B), ENGN (enGene Therapeutics,
  $0.12B) and CNXU (Conexeu Sciences, $0.04B). From the aggregator calendars only: CAAS
  (China Automotive Systems, $0.13B), NRT (North European Oil Royalty Trust, $0.06B), JOB
  (GEE Group, $0.03B), plus BRLS, BRTX, DOGZ, FLWBF, FOMI, KAVL, MSS, PROCF, RCON, SJ, UCFI
  and YRD, whose largest published market cap is $31M. Every one is below the $40B band floor
  and therefore out of scope.
- **The Nasdaq earnings calendar API was rejected on its own contents (Rule B).** Its single
  successful response carried Synopsys (SNPS, $77.9B), AutoZone (AZO, $50.6B) and BHP
  ($193.1B) as reporting on 30 December; the issuer's own filings say Synopsys and AutoZone
  both published on **8 December 2026** (8-K filings and the AutoZone release page), and BHP's
  investor-centre calendar puts its next events in January and February 2027. A list that
  carries already-reported quarters is not a 30 December roster, so it was not used. Every
  later request answered HTTP 000, so the endpoint could not be re-queried for the same
  reason.
- **Token Corporation is excluded on the issuer's own disclosure (Rule B).** The scanner
  stamps 1766 (TSE) for 2026-12-30, but Token's 15 December 2026 exchange disclosure records
  that the second-quarter results announcement was postponed because of a cyberattack, with
  the announcement date still to be determined and the semiannual filing deadline extended
  to 29 January 2027. The stamp is void; no Token print lands on the fire date.
- **S&P 500 membership was verified against the live constituent list**, not from memory:
  the Wikipedia wikitext parse returned **503** symbols and the control check passed for
  BRK.B, GOOGL, GOOG, FOX and CBOE. A scan of all of them for a fire-day earnings stamp
  returned **zero** hits, and none carried a stamp within three days of the fire date.
- **CBOE sits on the `CBOE` exchange**, outside the scanner filter used for the floor
  counts, so it was queried directly: its next stamp is 5 February 2027 and it does not
  report today. The roster conclusion is unaffected.
- **The empty US roster was treated as the result, not a failure to disprove.** Two
  independent calendars agree it is empty — EarningsWhispers lists three companies for the
  day and AskTheDate seven, none above the floor — and the scanner's fire-day stamp adds
  five more micro-caps. No further re-confirmation was attempted.
- **No reaction columns are published.** The US roster is empty, so there is no row to score
  and the reaction helper was not run; `reaction_degraded` is therefore absent rather than
  zero-by-omission, and the band table carries market cap only.
- **Band table:** ten rows, all US-listed common shares that are not S&P 500 constituents,
  at the scanner's issuer-level cap. HEICO appears once at the issuer-level $40.84B — the
  scanner prices both HEI and HEI.A at that figure, and Yahoo's class-level figure (HEI
  $48.32B) is a class figure, not the company cap; the other class is named here rather
  than published as a second row. Yahoo's quote pages are the cross-check and every published
  row agrees with the scanner within 2% (FNV 0.7%, CVE 1.1%, ZS 1.3%, TEVA 1.7%, NTRA 0.1%,
  FER 0.2%, TRI 0.6%, WCN 1.0%, VIK 1.3%), HEICO excepted at 18.3% for the multi-class
  reason above. **Brookfield Infrastructure Partners (BIP) was dropped from the table:**
  Yahoo prices it at $57.41B against the scanner's $40.34B, a 42.3% disagreement on a
  partnership-interest line, so its band placement cannot be asserted. The band is a **lower
  bound** on the excluded set: names below $40B are excluded by the band, not by the floor.
- **Watchlist:** `refs/watchlist.yaml` fetched successfully (AAPL, MSFT, NVDA, GOOGL, AMZN,
  IWM, GLD, TLT) and none of those names reports today — MSFT on 26 January 2027, GOOGL on
  2 February 2027, AAPL and AMZN on 4 February 2027, NVDA on 24 February 2027, and the three
  ETFs do not report — so the *Your watchlist* section is omitted rather than shipped empty.
- **Ticker convention:** the non-US table would carry each issuer's primary listing with its
  exchange suffix and the US line in parentheses. It is empty on this fire, so no row is
  published in either form.
- **Run discipline — measured and disclosed.** This fire issued roughly **73** TradingView
  scanner POSTs and about **62** tool-call batches against a rule that says one universe
  pull; the excess went to resolving the Nasdaq date defect and to the per-market Pass B
  sweeps. The scan count is published here because the rule is unaudited and an unaudited
  rule drifts.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| TradingView america scanner | `scanner.tradingview.com/america/scan` — `earnings_release_next_date`, `market_cap_basic`, `exchange`, `type` | ok | The roster source: 5 US names stamped for 2026-12-30, the largest $1.14B; 503 S&P 500 constituents scanned for a fire-day stamp, zero hits; the coverage floor's four population counts measured from the same scanner. The scanner's per-name stamp is refreshed asynchronously, which is why the roster conclusion is cross-checked against three independent calendars below |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,869 of 5,459 (68 in the band, 417 at or above the floor, 105 with no cap) |
| S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three symbol templates; control check passed for BRK.B, GOOGL, GOOG, FOX and CBOE |
| EarningsWhispers calendar | `earningswhispers.com/calendar/20261230` | ok | Server-rendered: 3 companies for 30 December 2026 (TAYD before the open, YRD before the open, NRT after the close) — independent confirmation that no large-cap name reports |
| AskTheDate earnings calendar | `askthedate.com/America/New_York/en/earnings-calendar/2026-12-30/` | ok | 7 companies (CNXU, FLWBF, FOMI, KAVL, MSS, PROCF, TAYD); the page 403s to a direct fetch, so its content was read through the indexed page |
| ATLAS earnings calendar | `atlas-stocks.com/calendar/earnings/tomorrow` | ok | 10 US companies for 30 December (UCFI, TAYD, CAAS, NRT, SJ, JOB, RCON, BRLS, DOGZ, BRTX), each with an EPS estimate — no name near the floor |
| TheRightTrader earnings calendar | `therighttrader.com/earnings-calendar/tomorrow` | ok | 15 companies for 30 December; read through the indexed page after a 403 on a direct fetch |
| Yahoo Finance quote pages (cap cross-check) | `finance.yahoo.com/quote/<SYM>/` | ok | Market cap read for all eleven band candidates; ten agree with the scanner within 2%, HEICO at 18.3% (multi-class) and BIP at 42.3% (partnership line) are the exceptions and are handled in the notes |
| Token Corporation exchange disclosure | `stockweather.co.jp` filing of 15 December 2026 | ok | Rule B: the second-quarter results announcement was postponed because of a cyberattack, the date is still to be determined and the filing deadline moved to 29 January 2027 — the scanner's 30 December stamp is void |
| Synopsys and AutoZone SEC filings | `sec.gov` 8-K filings, 8 December 2026 | ok | Rule B: both had already reported on 8 December 2026, which is what disqualifies the Nasdaq list from being a 30 December roster |
| BHP investor-centre financial calendar | `bhp.com/investor-centre/financial-calendar` | ok | Rule B: the next BHP events are in January and February 2027, not 30 December |
| BP, Roche, HKEX, Tencent and Novo Nordisk issuer pages | `bp.com`, `roche.com/investors`, `hkexgroup.com`, `tencent.com`, SEC 6-K | ok | Rule B for the standing Pass B list: 9 February 2027 (BP), 28 January 2027 (Roche), 25 February 2027 (HKEX), last results 18 November 2026 (Tencent) and 4 November 2026 (Novo Nordisk) |
| Yahoo Finance earnings calendar (day page) | `finance.yahoo.com/calendar/earnings?day=2026-12-30` | degraded | The page returns a JavaScript shell from this egress (202KB, zero symbol rows); replaced by the scanner plus three independent calendars |
| Nasdaq earnings calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-30` | degraded | The one response carried already-reported quarters (Synopsys and AutoZone, both 8 December 2026) and every retry answered HTTP 000; the roster conclusion does not depend on it |
| Yahoo Finance quote API | `query1.finance.yahoo.com/v7/finance/quote` | degraded | `Unauthorized` from this egress even with a seeded jar and a valid crumb; the band cap cross-check was completed with Yahoo's quote pages instead, which serve fine |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every name near the inclusion boundary;
  the two large-cap names an aggregator carried (Token Corporation, and the Nasdaq list's
  Synopsys, AutoZone and BHP) were excluded on the issuers' own pages and filings.
- The empty US roster was treated as the result, not a failure to disprove: two independent
  calendar sources agree it is empty, and no further re-confirmation was attempted.
- Reaction columns are computed from measured bars, past report dates and option chains; with
  an empty roster there is no row to measure, and nothing was estimated from market cap or
  from a similar name.
- One number per field, one source per field: the scanner owns the market cap and the report
  date, Yahoo's quote pages are the cross-check, and the spreads above 5% are published rather
  than averaged.
- **Three source paths failed from this egress and each is named above as a degraded row**:
  the Yahoo earnings day page (JavaScript error shell), the Nasdaq earnings calendar API
  (a list that is not date-scoped, then HTTP 000) and the Yahoo quote API (`Unauthorized`).
  Each was replaced by a working equivalent, so no published number is missing or
  estimated - but the run is reported as degraded because three source paths failed, and
  `degraded_sources` carries that count.
