---
date: 2026-12-10
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:38
source: Nasdaq earnings calendar API + EarningsWhispers earnings calendar + TradingView america scanner (US universe sweep, US date sweep, market-cap band pull, population counts) + TradingView global scanner (all-market date sweep) + Wikipedia S&P 500 constituent list + issuer IR pages and press releases
primary_source: TradingView america scanner (issuer-level USD market cap) | Yahoo Finance quoteSummary earningsTrend (EPS and revenue consensus) | Yahoo Finance earningsHistory (prior result) | issuer IR pages, EQS-News and issuer press releases (report dates, release times, actuals)
status: ok
pending_count: 2
already_reported_count: 2
non_us_count: 1
reaction_ranked: true
band_low_usd: 40000000000
reaction_degraded: 0
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=65 s_and_p_500_hits=2 bigcap_hits=1 us_roster_rows=2 band_rows=7
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5495 below_band_us=4902 band_us=70 at_or_above_floor_us=418 no_cap_us=105 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 4
---

# Earnings - Thu 2026-12-10

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, market_cap_basic, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,495** US names,
  **4,902** are below the $40B band floor and therefore out of scope, **70** sit in the
  $40B-$50B band, **418** are at or above the $50B floor, and **105** carry no market cap at
  all.
- **Two names are in scope, and they print on opposite sides of the open.** Ciena (**CIEN**,
  **$37.5bn**) is an S&P 500 constituent and publishes fiscal Q4 2026 **before the US open**;
  Costco (**COST**, **$479.1bn**) publishes fiscal Q1 2027 **after the close** (results 4:15
  p.m. ET, call 5:00 p.m. ET). Neither row is a boundary case: Costco clears the $50B floor
  by $429.1bn, and Ciena's $37.47bn clears it on S&P 500 membership rather than on market cap.
- **Ranked by reaction potential, not by size: Ciena first.** Ciena scores **12.14** against
  Costco's **2.58** - a four-report average absolute move of **11.54%** against Costco's
  **2.11%**, and an options-implied move of **13.04%** into Ciena's print against **3.29%** into
  Costco's. The name thirteen times the size is the one that barely moves on its own print.
- **Two European issuers printed before this fire, and one Canadian name prints after it.**
  Carl Zeiss Meditec (**AFX.DE**, US line **CZMWY**) and SCHOTT Pharma (**1SXP.DE**, US ADR
  line **SHTPY**) both released FY2026 results at **07:00 CET = 01:00 ET** - five hours before
  this run - and are published under *Already reported*. **Dollarama (DOL, TSX)**, a ~$42bn
  issuer with a US OTC line (**DLMAF**), publishes Q3 fiscal 2027 at **07:00 ET**, one hour
  after this fire, and is the one row in the non-US table.
- **Nothing below $40B is published.** All 65 dated calendar rows scanned for the fire date are
  either below the $40B band floor, not US-listed, or already published in the non-US or
  already-reported tables; the $40B-$50B band table below is published in full so the cliff
  stays visible.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CIEN | Ciena Corporation | BMO | 1.63 | $1.76B | $37.47B | +0.19 | +7.39 | 11.54 | 13.04 | beat | 12.14 | pending | - |
| COST | Costco Wholesale Corporation | AMC | 4.94 | $75.02B | $479.13B | -0.42 | +26.54 | 2.11 | 3.29 | beat | 2.58 | pending | - |

**No row is a boundary_case.** Costco clears the $50B floor by $429.1bn; Ciena, at $37.47bn,
is published because it is an S&P 500 constituent, not because of its market cap.

**Both rows are pending.** Ciena confirms on its own 12 November 2026 release that it will
announce fiscal fourth-quarter and year-end 2026 results on **Thursday, December 10, 2026
before the open of the U.S. financial markets**, with the management call at **8:30 a.m. ET**.
Costco's investor events page lists **Q1 2027 Earnings Results on 12/10/2026 at 01:15 PM PT**
(4:15 p.m. ET) and the **Q1 2027 Earnings Call at 02:00 PM PT** (5:00 p.m. ET). Both dates are
carried independently by the Nasdaq calendar (time-pre-market for CIEN, time-after-hours for
COST), EarningsWhispers and the TradingView date sweep, whose release stamps put the prints at
12:00 UTC (CIEN) and 21:15 UTC (COST).

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|
| DOL | Toronto Stock Exchange | Dollarama Inc. | Dec 10, 2026, 07:00 ET (issuer release; call 10:30 ET) | DLMAF (OTC) | ADR (OTC) | pending |

**One row.** Dollarama's own 9 November 2026 news release states that it will issue its
third-quarter fiscal 2027 results (period 3 August - 1 November 2026) on **Thursday, December
10, 2026 at 7:00 a.m. ET**, with the analyst call at 10:30 a.m. ET; the issuer's Events &
Presentations page carries the same date and call time. The release lands one hour after this
fire, so the row is pending. The primary listing is the TSX (**DOL**, CAD) and the US line is
the OTC quotation **DLMAF** (USD). DLMAF is an ordinary-share OTC line, not a depositary
receipt - the contract's us_tradeable vocabulary has no "OTC ordinary" value, so the closest
in-vocabulary label is used and the distinction is stated here.

**The standing 48-name Pass B candidate list carries no 12 December date.** A global
TradingView date sweep over 2026-12-10 across every market the scanner covers (japan, korea,
taiwan, hongkong, australia, canada, brazil, singapore, india, uk, germany, switzerland,
france, spain, netherlands, italy, sweden, norway, denmark, poland, turkey, indonesia,
philippines, thailand, vietnam, newzealand, finland, portugal, greece, southafrica, saudi,
egypt, chile, peru, mexico, malaysia and others) returned no standing candidate: ASML, TSMC,
Samsung, Toyota, Sony, SK hynix, MUFG, Alibaba, Shell, HSBC, TotalEnergies, Siemens, Nestle
and the rest report in January and February 2027. **The non-US names that did print on or
around the fire date are named in the Notes with their reasons.**

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| UI | Ubiquiti Inc. | $45.38B | no |
| ZS | Zscaler, Inc. | $45.15B | no |
| WCN | Waste Connections, Inc. | $45.10B | no |
| NTRA | Natera, Inc. | $43.22B | no |
| HEI | HEICO Corporation | $41.76B | no |
| RPRX | Royalty Pharma plc | $41.13B | no |
| RVMD | Revolution Medicines, Inc. | $40.09B | no |

Seven US-listed common shares sit in the $40B-$50B band and are excluded by the floor;
**none of them reports on 10 December** (their next scheduled dates run from 15 December for
HEICO to 1 March 2027 for Revolution Medicines). Caps and order come from one TradingView
scanner row (issuer-level market_cap_basic), with Yahoo as the cross-check: Ubiquiti $45.38bn
vs $45.38bn, Zscaler $45.15bn vs $45.15bn, Waste Connections $45.10bn vs $45.01bn, Natera
$43.22bn vs $43.22bn, Royalty Pharma $41.13bn vs $41.22bn and Revolution Medicines $40.09bn
vs $40.09bn - no spread beyond 5%. **HEICO appears once**: its Class A line (HEI.A) carries the
same issuer-level cap in the scanner and is not published as a second row; Yahoo's per-class
figure for HEI ($50.25bn) is a broken per-symbol cap rather than the company cap, so the
scanner's issuer-level $41.76bn is published. The band is a lower bound on the excluded set -
names below $40B are excluded by the band, not by the floor. Foreign issuers' US ordinary lines
(Thomson Reuters, Teva, Ferrovial, Viking Holdings, AngloGold) and non-common lines (Fifth
Third and State Street depositary and preferred shares, Prudential's bonds) are excluded
mechanically, as are index members (Autodesk, Devon Energy, Keysight, Ferguson, Vylor and the
rest) and the names that have crossed above the floor since yesterday (Roblox at $50.13bn).
Dollarama's US OTC line (DLMAF, $41.85bn) is a foreign issuer's ordinary line and belongs to
Pass B, not to this table.

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| AFX.DE (CZMWY) | Carl Zeiss Meditec AG | 10 Dec, 01:00 ET (EQS-News release 10.12.2026 07:00:03 CET; issuer financial calendar: annual report for FY2025/26 published 10 December 2026) | FY2025/26 (year ended 30 September 2026): revenue EUR2,174.8m (-2.4% y/y, -0.7% currency-adjusted); adjusted EBITA EUR177.0m (8.1% margin, prior year EUR259.3m / 11.6%); reported EBITA **-EUR72.1m** (prior year EUR257.7m) after a goodwill impairment in the Ophthalmology SBU; EBIT -EUR108.2m (prior year EUR223.3m); net loss EUR124.4m (prior year profit EUR142.3m); basic EPS **-EUR1.42** (prior year EUR1.61); free cash flow EUR237.8m; FY2026/27 guidance: revenue growth of at least 3%, EBIT margin 11.0-11.5%, EBITA margin 12.5-14% | miss on both headline measures - revenue EUR2,174.8m against the issuer's own FY2025/26 forecast of revenue growth to approximately EUR2.3bn, and reported EBITA of -EUR72.1m against the issuer's forecast EBITA margin of 12.5-14%; adjusted EBITA margin of 8.1% likewise sits well below that forecast | ADR (OTC) |
| 1SXP.DE (SHTPY) | SCHOTT Pharma AG & Co. KGaA | 10 Dec, 01:00 ET (EQS-News release 10.12.2026 07:00 CET; issuer IR: annual report FY2026 published 10 December 2026; analyst call 11:00 CET) | FY2026 (year ended 30 September 2026): revenue EUR1,054.4m (+6.9% reported, +6.2% constant currency); EBITDA EUR288.8m (+3.1%, margin 27.4% vs 28.4%); profit for the period EUR149.2m (+1.5%); EPS EUR0.99 (prior year EUR0.97); free cash flow EUR107.7m (nearly tripled); high-value solutions share of revenue up to 58% from 57%; dividend proposal EUR0.20 (prior year EUR0.18); FY2027 guidance: organic revenue growth 2-5%, EBITDA margin 27-28%, FY2028-29 reaffirmed at 6-8% organic growth | revenue beat - EUR1,054.4m vs the MarketScreener FY2026 consensus of EUR1,041m (+1.3%); EBITDA beat - EUR288.8m vs consensus EUR285m (+1.3%); the FY2026 EPS line of that consensus table could not be read unambiguously from the reachable page, so no EPS comparison is published | ADR (OTC) |

Both prints landed at **07:00 CET = 01:00 ET**, five hours before the fire, and both are
European issuers whose primary listing is XETRA: **AFX.DE** (Carl Zeiss Meditec, EUR) with the
US OTC line **CZMWY** (an unsponsored ADR, which TradingView types as dr), and **1SXP.DE**
(SCHOTT Pharma, EUR) with the US OTC line **SHTPY**, the ADR registered on Form F-6EF on
22 October 2026 (an ordinary line, STTPF, also trades on OTC Markets). Neither has a US-listed
line, so a US trader can only reach these through the OTC quotation. They are published here
rather than in a roster row because the coverage floor bounds the roster and the band table,
while the overnight record carries prints that landed before the fire.

## Notes

- **Ranked by reaction potential, not by market cap.** Ciena (12.14) leads Costco (2.58)
  because Ciena's four-report history moves 11.54% on average against Costco's 2.11%, and
  because the option market prices a 13.04% move into Ciena's print against 3.29% into
  Costco's. Costco is roughly thirteen times the size and moves roughly a fifth as much on a
  print - a legitimate part of the tape, but not the event.
- **The implied move comes from Nasdaq's option chain, not Cboe's.** The Cboe delayed-quote CDN
  answers **HTTP 403** from this egress for both symbols (a block page, not a data error), so
  the ATM straddle was built from api.nasdaq.com/api/quote/<SYM>/option-chain: the strike
  nearest spot on the first expiry that straddles the event - **2026-12-11 for both names** -
  taking the call and the put at that strike, each leg at the mid of its resting bid and ask.
  Costco's leg is the 1080 strike (call 16.60/21.20, put 15.60/17.80, straddle 35.60 on a
  1,081.25 spot); Ciena's is the 265 strike (call 15.10/18.20, put 16.40/19.20, straddle 34.45 on
  a 264.25 spot). Every leg carries a resting bid and ask, so no last-price substitution was
  needed.
- **Ciena's EPS estimate is spread across providers, and the spread is published rather than
  averaged away.** Yahoo's earningsTrend (period 0q, quarter ending 2026-10-31) gives **$1.63**
  from 5 analysts and revenue **$1.76bn**; the Nasdaq analyst forecast gives **$1.76** EPS
  from 8 estimates; Zacks carries **$2.05** and Investing.com and Barchart **$2.08** on revenue
  of **$1.76bn**. The EPS gap (1.63 against 2.05-2.09, about 25%) is well beyond the 2%
  tolerance, and the figures sit on different bases (GAAP-leaning against adjusted); Yahoo is
  the published primary source and the others are named here. Revenue agrees at $1.76bn across
  Yahoo, Zacks and Investing.com, and management guided Q4 revenue to $1.75bn +/- $50m.
- **Costco's EPS and revenue estimates agree across providers.** Yahoo's earningsTrend (period
  0q, quarter ending 2026-11-30) gives **$4.94** EPS from 27 analysts and revenue **$75.02bn**
  from 28; the Nasdaq calendar row and the Nasdaq analyst forecast both give **$4.90** from 11
  estimates (0.8% from Yahoo); the published sell-side revenue range is $74.80bn-$75.98bn
  (0.3% between Yahoo and The Street). Costco's own monthly sales release had already put Q1
  net revenue at $74.36bn, +12.7% y/y, before the print.
- **Market caps are the scanner's issuer-level market_cap_basic, with Yahoo as the cross-check.**
  Costco $479.13bn on both (the Nasdaq calendar row reads $481.18bn, 0.4% apart); Ciena $37.47bn
  on both (Nasdaq calendar row $37.40bn, 0.2% apart). No spread exceeds 5%.
- **Both prior results are Yahoo's earningsHistory, taken from the entry with the latest
  quarter-end** (not the oldest): Ciena's quarter ended 2026-07-31 (EPS $2.11 vs $1.73
  consensus, a beat of +22.14%) and Costco's quarter ended 2026-08-31 ($6.75 vs $6.53, a beat
  of +3.41%).
- **Rule B exclusions, each named.** **Carl Zeiss Meditec (AFX.DE)** and **SCHOTT Pharma
  (1SXP.DE)** carried 10 December stamps on the calendars and are published under *Already
  reported* after confirmation on each issuer's own IR page and EQS release. **Dollarama
  (DOL.TO)** is confirmed by the issuer's own 9 November 2026 news release and is published in
  the non-US table. **Birkenstock (BIRK, $5.78bn)** is a US-listed foreign issuer below the
  $40B band floor, so it is neither a roster row nor a band name. **Empire Company (EMP.A,
  $7.29bn)** and **Gamuda (MYX, $6.49bn)** are below the floor. **Frasers Group (FRAS.L,
  $5.11bn)** has no US line of substance. **YI (111 Inc, $0.02bn)**, **T.EMP (Empire
  Company)** and **T.URC (Uranium Royalty)** are micro-caps. The remaining rows of the day's
  calendar - Planet Labs, National Beverage, Uranium Energy, RH, Hub Group, Mitek, Quanex,
  Stitch Fix, Imperial Petroleum, Lovesac, Lee Enterprises, Hooker, Duluth, Vera Bradley,
  Lakeland, J.W. Mays, Rent the Runway, LightInTheBox, Comtech, Live Ventures and the rest -
  are all below the $40B band floor and are not index members.
- **Ticker convention (primary listing first).** The two overnight prints are shown on their
  XETRA primary listings with the US line in parentheses - AFX.DE (CZMWY), 1SXP.DE (SHTPY); an
  OTC line is never a headline, and the Pass B row is shown on the TSX line (DOL) with the OTC
  peer named. The watchlist file fetched cleanly (AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD,
  TLT) and **no watchlist ticker reports today**, so no watchlist section is published.
- **Two scanner quirks cost calls and are recorded so the next run does not repeat them.** The
  scanner rejects multi-value in filters (Expected one value, passed 2), so the population
  counts are summed over exchange and type; and an ISO-date equality filter on
  earnings_release_next_date returns zero rows, so the date sweep filters on the release
  timestamp with greater/less instead.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Nasdaq earnings calendar API | api.nasdaq.com/api/calendar/earnings?date=2026-12-10 | ok | 38 rows with EPS consensus, BMO/AMC and market cap; no revenue field, and its EPS is GAAP-leaning (see the Notes) |
| EarningsWhispers earnings calendar | earningswhispers.com/calendar/20261210 | ok | server-rendered; 27 companies scheduled, 17 before the open and 10 after the close |
| TradingView america scanner | scanner.tradingview.com/america/scan - market_cap_basic (issuer-level USD), earnings_release_next_date | ok | one universe sweep per US exchange and type, one 2026-12-10 date sweep (50 rows), one market-cap-filtered band pull, and the population counts; the caps and the band order come from the same scanner rows |
| TradingView global scanner | scanner.tradingview.com/global/scan - earnings_release_next_date | ok | one 2026-12-10 sweep across every market the scanner covers (250 rows), which resolves the Pass B universe and the pre-fire print search in one request |
| Wikipedia S&P 500 constituent list | en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext | ok | 503 symbols parsed from all three symbol templates (NyseSymbol, NasdaqSymbol, BZX link); control checks on BRK.B / GOOGL / GOOG / FOX / CBOE all pass |
| Yahoo Finance quoteSummary | query1.finance.yahoo.com/v10/finance/quoteSummary/<SYM>?modules=earningsTrend,earningsHistory,price | ok | cookie+crumb handshake with a seeded jar; period 0q gives EPS and revenue consensus and earningsHistory gives the prior result for both names |
| Yahoo Finance quote API | query1.finance.yahoo.com/v7/finance/quote?symbols=... | ok | the cross-check market cap for COST, CIEN and every band name, plus the venue and currency resolution for DLMAF, CZMWY, SHTPY, AFX.DE, 1SXP.DE and DOL.TO |
| Yahoo Finance chart API | query1.finance.yahoo.com/v8/finance/chart/<SYM> | ok | daily bars behind the prior-day, YTD and average-absolute-move columns |
| Nasdaq option chain | api.nasdaq.com/api/quote/<SYM>/option-chain | ok | used for the implied move after Cboe failed; **both legs carry a resting bid and ask**, so each leg is a true bid/ask mid rather than a last-traded price |
| Cboe delayed-quote option CDN | cdn.cboe.com/api/global/delayed_quotes/options/COST.json | **blocked** | HTTP 403 from this egress (a block page, not a data error) - the implied move is computed from Nasdaq's chain instead and named as such |
| Yahoo Finance earnings calendar | finance.yahoo.com/calendar/earnings?day=2026-12-10 | **blocked** | curl returns a JavaScript shell with no rows; the dated calendar role is filled by the Nasdaq API, EarningsWhispers and the TradingView date sweeps, which agree on the roster |
| PR Newswire and StreetInsider releases | prnewswire.com, streetinsider.com | **blocked** | HTTP 403 from this egress; the issuers' own IR pages, the EQS-News filing and SEC EDGAR carry the same releases and were used instead |
| Yahoo quoteSummary for the German lines | quoteSummary/AFX.DE, quoteSummary/1SXP.DE | **blocked** | the response body comes back empty from this egress; the comparison used for those two prints is the issuer's own forecast and the MarketScreener consensus table |
| Issuer IR pages and releases | investor.costco.com (events), investor.ciena.com (news, events), stg.dollarama.com and dollarama.com (news release, events), zeiss.com/meditec-ag (financial calendar, IR), ir.schott-pharma.com, live.deutsche-boerse.com (EQS-News), sec.gov EDGAR | ok | every published row is confirmed on an issuer-owned page: Costco's 12/10/2026 events entries (results 01:15 PM PT, call 02:00 PM PT), Ciena's 12 November 2026 reporting-date release, Dollarama's 9 November 2026 news release and events page, Carl Zeiss Meditec's financial calendar and EQS release, SCHOTT Pharma's IR events and EQS release |
| Coverage floor (scope limit) | scanner.tradingview.com/america/scan - market_cap_basic (issuer-level USD), constants MCAP_FLOOR = $50B and band_low_usd = $40B | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,902 of 5,495 (70 in the band, 418 at or above the floor, 105 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name, and every
  date-confirmed exclusion is named in the Notes with its reason.
- Reaction columns computed from measured bars, past report dates and a live option chain; a
  value that could not be measured is published as n/a and counted in reaction_degraded - no row
  is degraded this fire.
- One row per issuer, and the two tables never overlap.
- The coverage floor is published in the front matter, in the TL;DR and in the source-health
  table, with the counts that decompose the scanner's US population.
