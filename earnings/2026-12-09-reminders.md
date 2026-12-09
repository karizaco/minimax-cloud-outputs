---
date: 2026-12-09
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:55
source: Nasdaq earnings calendar API + EarningsWhispers earnings calendar + Yahoo Finance earnings calendar + TradingView america scanner (US universe, US date sweep, 43 per-market date sweeps) + Wikipedia S&P 500 constituent list + issuer IR pages, PR Newswire/Business Wire and EQS releases
primary_source: TradingView america scanner (issuer-level market cap) | Yahoo Finance quoteSummary earningsTrend (EPS and revenue consensus) | Yahoo Finance earningsHistory (prior result) | issuer IR pages and wire releases (report dates, release times, actuals)
status: ok
pending_count: 2
already_reported_count: 1
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=54 s_and_p_500_hits=2 bigcap_hits=2 us_roster_rows=2 band_rows=7
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5484 below_band_us=4893 band_us=69 at_or_above_floor_us=417 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 4
---

# Earnings - Wed 2026-12-09

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,484** US names,
  **4,893** are below the $40B band floor and therefore out of scope, **69** sit in the
  $40B-$50B band, **417** are at or above the $50B floor, and **105** carry no market cap at
  all.
- **Two names are in scope, and both print after today's close.** Broadcom (**AVGO**,
  **$1,489.6bn**) and Adobe (**ADBE**, **$85.8bn**) are the only S&P 500 constituents and the
  only US-listed names at or above the $50B floor that report on 9 December, and both release
  after the US close - so nothing in the roster is out at the 06:00 ET fire. They are ranked by
  reaction potential, not size: **AVGO (8.97)** leads **ADBE (6.61)** on a four-report average
  absolute move of 7.89% against 4.46%.
- **One print landed before this fire, and it is a European issuer.** TUI AG
  (**TUI1.DE**, US line **TUIFF**) published its FY2026 results on **9 December** at
  **07:00 CET = 01:00 ET** - five hours before this run - with **FY26 revenue EUR23,434m**
  (-3% year on year) and **underlying EBIT EUR1,280m**, at the upper end of its EUR1.2bn-1.3bn
  guidance. It is published under *Already reported* rather than in a roster row: the coverage
  floor bounds the roster and the band table, while the overnight record carries prints that
  landed before the fire.
- **Nothing below $40B is published.** All 54 dated calendar rows scanned for the fire date are
  either below the $40B band floor, not US-listed, or excluded on Rule B; the $40B-$50B band
  table below is published in full so the cliff stays visible.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AVGO | Broadcom Inc. | AMC | 3.83 | $34.89B | $1,489.6B | +0.59 | -10.24 | 7.89 | 10.58 | beat | 8.97 | pending | - |
| ADBE | Adobe Inc. | AMC | 6.33 | $6.83B | $85.8B | +2.64 | -33.82 | 4.46 | 9.84 | beat | 6.61 | pending | - |

**No row is a `boundary_case`.** The narrowest margin above the $50B floor is Adobe at
$85.8bn, $35.8bn clear of it; the narrowest cap in the whole day is Chewy at $8.3bn, which is
below the $40B band floor and therefore out of scope.

**Both rows are pending.** Broadcom releases "after the close of the U.S. trading session"
(issuer release, 9 November 2026; conference call 5:00 p.m. ET, 9 December) and Adobe "after
the market closes on Wednesday, Dec. 9, 2026" (issuer release, 30 November 2026; call
2-3 p.m. PT). Both are reported on the 9 December calendar by the Nasdaq API
(`time-after-hours`), EarningsWhispers ("Reporting After the Close"), Yahoo's calendar and
the TradingView date sweep, and the TradingView release stamps put the prints at 16:15 ET
(AVGO) and 16:05 ET (ADBE).

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 48-name standing Pass B candidate list was checked through per-market
TradingView earnings-date sweeps across 43 market venues (japan, korea, taiwan, hongkong,
australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain,
netherlands, italy, sweden, norway, denmark, poland, turkey, indonesia, philippines,
thailand, vietnam, newzealand, finland, portugal, greece, southafrica, saudi, egypt, chile,
peru, mexico and others) over 2026-12-07 to 2026-12-11, plus a per-candidate next-date check
on every major candidate (ASML 2027-01-27, TSMC 2027-01-21, Samsung 2027-02-04, Toyota
2027-02-10, Sony 2027-02-04, SK hynix 2027-01-28, MUFG 2027-02-04, Alibaba 2027-03-25,
Shell 2027-02-04, HSBC 2027-02-23, TotalEnergies 2027-02-10, Siemens 2027-02-11, Nestle
2027-02-18, and the rest). **No standing candidate carries an issuer-confirmed 9 December
report date**, so no row is published. The non-US names that did print on or around the fire
date are named in the Notes with their reasons.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| RBLX | Roblox Corporation | $48.98B | no |
| ZS | Zscaler, Inc. | $47.16B | no |
| NTRA | Natera, Inc. | $45.51B | no |
| WCN | Waste Connections, Inc. | $45.29B | no |
| UI | Ubiquiti Inc. | $44.66B | no |
| HEI | HEICO Corporation | $41.61B | no |
| RPRX | Royalty Pharma plc | $41.01B | no |

Seven US-listed common shares sit in the $40B-$50B band and are excluded by the floor;
**none of them reports on 9 December** (their next scheduled dates run from 15 December for
HEICO to 4 March 2027 for Zscaler and Natera). Caps and order come from one TradingView
scanner row (issuer-level `market_cap_basic`), with no second cap source available this
fire (see *Source health*). HEICO appears once: its Class A line (HEI.A) carries the same
issuer-level cap in the scanner and is not published as a second row. The band is a lower
bound on the excluded set - names below $40B are excluded by the band, not by the floor.
Foreign issuers' US ordinary lines (Thomson Reuters, Teva, Ferrovial, Viking Holdings,
AngloGold) and non-common lines (Fifth Third and State Street depositary and preferred
shares, Prudential's junior subordinated notes) are excluded mechanically, as are index
members (Autodesk, Devon Energy, Keysight, Ferguson, and the rest).

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| TUI1.DE (TUIFF) | TUI AG | 9 Dec, 01:00 ET (EQS-News release 09.12.2026 / 07:00 CET; issuer newsroom release the same day) | FY2026 (year ended 30 September 2026): revenue EUR23,434m (-3% year on year, EUR23.5bn as rounded by the issuer); underlying EBIT EUR1,280m at constant currency (EUR1,279m at actual rates) vs EUR1,413m in FY2025, at the upper end of the EUR1.2bn-EUR1.3bn adjusted guidance; dividend proposal EUR0.18 (prior year EUR0.10, +80%); FY27 guidance: revenue slightly up, underlying EBIT EUR1.3bn-EUR1.5bn | EPS beat (FY26 EPS EUR1.62 vs EUR1.51 consensus, Yahoo earningsHistory for the quarter ended 30 September 2026); underlying EBIT slightly above analysts' expectations (Reuters, via MarketScreener); no FY2026 revenue consensus was reachable from this egress | ADR (OTC) |

TUI AG's primary listing is XETRA (**TUI1.DE**, EUR); the US line is the OTC ADS **TUIFF**
(USD), which Yahoo resolves on OTC Markets. Note the ratio: the JPMorgan-sponsored ADS
program (Form F-6EF, 2025) registers each ADS as **one-half of one ordinary share**, while the
Citi depositary notice for the same issuer carried a 1:2 ordinary-to-DR ratio - so the US line
quotes at roughly half the XETRA ordinary price (EUR7.49 x 1.087 = about $8.14 per ordinary
vs $7.40 for the ADS on the 8 December close), not at parity. The print sits under *Already reported*
rather than in a roster row: the coverage floor bounds the roster and the band table, while
the overnight record carries prints that landed before the fire. The FY2026 EPS comparison is
like-for-like against the consensus for the quarter ended 30 September 2026; the revenue
consensus could not be sourced, so only the issuer's own revenue figure is published.

## Notes

- **Ranked by reaction potential, not by market cap.** Broadcom (8.97) leads Adobe (6.61)
  because Broadcom's four-report history moves 7.89% on average against Adobe's 4.46%, and
  because the option market prices a 10.58% move into Broadcom's print against 9.84% into
  Adobe's - not because Broadcom is the larger name. The two names are the two quietest in
  the S&P 500 on any other measure, and the composition of the day is a two-name tape.
- **The implied move comes from Nasdaq's option chain, not Cboe's.** The Cboe delayed-quote
  CDN answers **HTTP 403** from this egress for both symbols (a block page, not a data
  error), so the ATM straddle was built from `api.nasdaq.com/api/quote/<SYM>/option-chain`:
  the strike nearest spot on the first expiry that straddles the event (2026-12-11 for both
  names), taking the call and the put at that strike, each leg at the mid of its resting
  bid and ask - the Nasdaq chain carries live quotes, so no last-price substitution was
  needed.
- **EPS and revenue are Yahoo's `earningsTrend` (period 0q) consensus.** For Broadcom the
  quarter being reported ends 2026-10-31 and for Adobe 2026-11-30, both matching the fiscal
  quarters those companies are reporting. **The Nasdaq calendar's own EPS figure is GAAP-leaning
  and differs from the adjusted consensus by more than the 2% tolerance on both names:
  Broadcom $3.45 (11 estimates) vs $3.83 (Yahoo, 40 analysts), Adobe $5.11 (12 estimates) vs
  $6.33 (Yahoo, 30 analysts).** Adobe's revenue estimate is corroborated by a published
  prediction-market consensus of $6.84B (range $6.82B-$6.90B) against Yahoo's $6.83B, a 0.15%
  spread.
- **Market caps are the scanner's issuer-level `market_cap_basic`, and the Nasdaq calendar
  row is the cross-check.** Broadcom $1,489.6bn vs $1,480.9bn (0.6%), Adobe $85.8bn vs $83.6bn
  (2.6%) - neither spread exceeds 5%. Yahoo's `quoteSummary` market cap agrees with the
  scanner to the dollar on both names.
- **Both prior results are Yahoo's `earningsHistory`, taken from the entry with the latest
  quarter-end** (not the oldest): Broadcom's quarter ended 31 July 2026 (EPS +2.53% vs
  consensus, a beat) and Adobe's quarter ended 31 August 2026 (+0.71%, a beat).
- **Rule B exclusions, each named.** **Chewy (CHWY, $8.3bn)** is confirmed by its own 18
  November 2026 release to report fiscal Q3 2026 **before the market open on 9 December** - it
  is below the $40B band floor, so it is not published. **Campbell's (CPB, $6.8bn)** carries a
  9 December stamp on the Nasdaq, EarningsWhispers and TradingView calendars, and its
  SEC-filed 3 September 2026 8-K exhibit is the **fourth-quarter FY2026** release (quarter ended
  2 August 2026) - a different quarter from the one now due, so the December date is not
  contradicted, but the name is out of scope by cap and no issuer confirmation was sought for
  it. **Vail Resorts (MTN, $4.9bn)**, **Driven Brands (DRVN, $1.8bn)**, **Goosehead
  (GSHD, $1.7bn)**, **Photronics (PLAB, $1.5bn)** and the rest of the day's calendar are all
  below the $40B band floor and are not index members, so they are out of scope by cap.
- **Non-US prints on and around the fire date, with their reasons.** TUI AG is published
  above (issuer-confirmed, 07:00 CET) and **ProCook Group (PROC.L)** confirmed interim results
  for the 28 weeks ended 11 October 2026 at 07:00 GMT = **02:00 ET** - a micro-cap with no US
  line, so it is named here rather than published. **thyssenkrupp AG (TKA.DE, US line TKAMY)**
  carries a 9 December stamp in the TradingView sweep, but the issuer's own reporting page and
  press release date its **FY2025/2026 annual report and the 10:00 CET annual press conference
  to 8 December** - a Rule B exclusion, because the issuer's own date wins over the aggregator
  stamp, so thyssenkrupp is not a 9 December print at all (it was already published in the
  8 December reminder). **Carl Zeiss Meditec (AFX.DE)** is stamped 10 December 01:00 ET, a day
  after this fire. **MedinCell (MEDCL.PA, 11:30 ET)**, **Pierre et Vacances (VAC.PA, 07:00
  ET)**, **Berkeley Group (BKG.L, 07:00 ET)**, **Custodian Property Income REIT (CREI.L, 07:00
  ET)**, **SDCL Efficiency Income (SEIT.L, 07:00 ET)**, **D2L (DTOL, 16:00 ET)** and
  **Transcontinental (TCL.A/TCL.B, 16:00 ET)** do fall on 9 December, but every one of them
  is below the $50B floor with no US line of substance.
- **The Japan sweep returns four names with 9 December stamps** (ASAKUMA, TENPOS, pluszero and
  Howtelevision, all micro-caps with no US line) - a Japanese release lands at 01:00-02:00 ET
  on the same ET day, i.e. before this fire, but all four are named here rather than
  published.
- **Ticker convention (primary listing first).** The overnight print is shown on the issuer's
  primary listing with its US line in parentheses - `TUI1.DE (TUIFF)`; an OTC line is never a
  headline. The watchlist file fetched cleanly (AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD,
  TLT) and **no watchlist ticker reports today**, so no watchlist section is published.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Nasdaq earnings calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-09` | ok | 40 rows with EPS consensus, BMO/AMC and market cap; no revenue field, and its EPS is GAAP-leaning (see the Notes) |
| EarningsWhispers earnings calendar | `https://www.earningswhispers.com/calendar/20261209` | ok | server-rendered; 11 names before the open and 17 after the close |
| Yahoo Finance earnings calendar | `finance.yahoo.com/calendar/earnings?day=2026-12-09` | ok | rendered through web_fetch; 25 rows with EPS estimate; curl returns a shell with no rows |
| TradingView america scanner | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD) and `earnings_release_next_date` | ok | one universe sweep per US exchange, one 9 December date sweep (56 rows) and one market-cap-filtered band pull; the caps and the band order come from the same scanner rows. **The scanner now rejects multi-value `in` filters** ("Expected one value, passed 2"), so the population counts are summed over exchange and type instead of one filtered call |
| TradingView per-market date sweeps | `scanner.tradingview.com/global/scan` with per-venue filters over 43 markets | ok | the Pass B candidate universe and the pre-fire print search; no standing candidate carries a 9 December date |
| Wikipedia S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three symbol templates (NyseSymbol, NasdaqSymbol, BZX link); control checks on BRK.B / GOOGL / GOOG / FOX / CBOE all pass |
| Yahoo Finance quoteSummary | `query1.finance.yahoo.com/v10/finance/quoteSummary/<SYM>?modules=earningsTrend,earningsHistory` | ok | cookie+crumb handshake with a seeded jar; period `0q` gives EPS and revenue consensus and `earningsHistory` gives the prior result for both names and for TUI |
| Yahoo Finance chart API | `query1.finance.yahoo.com/v8/finance/chart/<SYM>` | ok | daily bars behind the prior-day, YTD and average-absolute-move columns |
| Nasdaq option chain | `api.nasdaq.com/api/quote/<SYM>/option-chain` | ok | used for the implied move after Cboe failed; **both legs carry a resting bid and ask**, so each leg is a true bid/ask mid rather than a last-traded price |
| Cboe delayed-quote option CDN | `cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json` | **blocked** | HTTP 403 from this egress for both symbols (a block page, not a data error) - the implied move is computed from Nasdaq's chain instead and named as such |
| MarketBeat / Investing.com / TipRanks | `marketbeat.com/earnings/`, `investing.com/earnings-calendar/`, `tipranks.com/stocks/<SYM>/earnings` | **blocked** | all three answer HTTP 403 from this egress, so the second revenue/EPS source the rule asks for is the Nasdaq calendar row and the published prediction-market consensus rather than a sell-side table |
| EarningShark earnings calendar | `earningsshark.com/earnings-calendar/2026-12-09` | **blocked** | the host does not answer from this egress; a fourth dated calendar would have added corroboration, but the roster was confirmed by three other dated calendars and the TradingView date sweep, so the output did not degrade and it is not counted in `degraded_sources` |
| Issuer IR pages and releases | investors.broadcom.com, news.adobe.com/business-wire, tuigroup.com newsroom, live.deutsche-boerse.com (EQS), investor.chewy.com, sec.gov EDGAR | ok | every published row is confirmed on an issuer-owned page: Broadcom's 9 November 2026 release (9 December, after the close), Adobe's 30 November 2026 release (9 December, after the close), Chewy's 18 November 2026 release (9 December, before the open), TUI's newsroom release and the EQS-News filing (9 December, 07:00 CET) |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,893 of 5,484 (69 in the band, 417 at or above the floor, 105 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name, and every
  date-confirmed exclusion is named in the Notes with its reason.
- Reaction columns computed from measured bars, past report dates and a live option chain; a
  value that could not be measured is published as `n/a` and counted in
  `reaction_degraded` - no row is degraded this fire.
- One row per issuer, and the two tables never overlap.
- The coverage floor is published in the front matter, in the TL;DR and in the source-health
  table, with the counts that decompose the scanner's US population.
