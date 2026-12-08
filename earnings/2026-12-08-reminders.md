---
date: 2026-12-08
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:24
source: Nasdaq earnings calendar API + EarningsWhispers earnings calendar + TradingView america scanner (US sweep plus 15 per-market date sweeps) + Wikipedia S&P 500 constituent list + issuer IR pages, press releases and wire releases
primary_source: TradingView america scanner (issuer-level market cap) | Yahoo Finance quoteSummary earningsTrend (EPS and revenue consensus) | issuer IR pages (report dates and release times)
status: ok
pending_count: 4
already_reported_count: 1
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=58 s_and_p_500_hits=4 bigcap_hits=3 us_roster_rows=4 band_rows=7
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5507 below_band_us=4916 band_us=69 at_or_above_floor_us=416 no_cap_us=106 source=TradingView america scanner (market_cap_basic, issuer-level USD)
degraded_sources: 2
---

# Earnings - Tue 2026-12-08

## TL;DR

- **Coverage floor - a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor - **$40B to
  $50B** - is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list,
  and its absence does not mean it did not report.** Of the scanner's **5,507** US names,
  **4,916** are below the $40B band floor and therefore out of scope, **69** sit in the
  $40B-$50B band, **416** are at or above the $50B floor, and **106** carry no market cap at
  all.
- **Four S&P 500 names report today, ranked by how much they can move.** The roster is
  lululemon (reaction score 10.41), Casey's General Stores (10.25), Synopsys (7.99) and
  AutoZone (6.40). The two names with the largest historical reactions - Casey's and
  lululemon - are also the two smallest on the list, and the two biggest names on the
  roster are the two quietest.
- **One print landed before this fire, and it is a European issuer.** thyssenkrupp AG
  published its FY 2025/2026 annual report on **8 December** with the annual press
  conference at **10:00 CET = 04:00 ET** - two hours before the 06:00 ET fire. Sales of
  **EUR32.8bn** beat the issuer's own sell-side median of **EUR32,346m**, and adjusted EBIT
  of **EUR804m** beat the **EUR766m** median. It is a German issuer, so it is not a
  US-roster row; it is published under *Already reported* with its US OTC line.
- **Nothing below $40B is published.** All 58 dated calendar rows scanned for the fire date
  are either below the $40B band floor, not US-listed, or excluded on Rule B; the
  $40B-$50B band table below is published in full so the cliff stays visible.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LULU | lululemon athletica inc. | AMC 4:30 PM | 1.05 | $2.31B | $11.2B | -5.53 | -54.04 | 9.85 | 11.25 | beat | 10.41 | pending | - |
| CASY | Casey's General Stores, Inc. | AMC | 5.73 | $5.55B | $26.6B | -0.55 | +29.18 | 10.92 | 9.24 | beat | 10.25 | pending | - |
| SNPS | Synopsys, Inc. | AMC | 4.13 | $2.56B | $76.6B | -1.61 | -16.76 | 6.86 | 9.68 | beat | 7.99 | pending | - |
| AZO | AutoZone, Inc. | BMO | 35.14 | $4.94B | $52.1B | +2.89 | -2.02 | 6.44 | 6.35 | beat | 6.40 | pending | - |

**No row is a `boundary_case`.** The narrowest margin above the $50B floor is AutoZone at
$52.1bn, $2.1bn clear of it.

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

**No rows.** The 47-name standing Pass B candidate list was checked through per-market
TradingView earnings-date sweeps across 15 market venues (japan, korea, taiwan, hongkong,
australia, canada, brazil, singapore, india, uk, germany, switzerland, france, spain,
netherlands) over 2026-12-07 to 2026-12-09, and no standing candidate carried an 8
December date in any of them - the December calendar is quiet for this universe, whose next
scheduled prints sit in January and February 2027. **No standing candidate carries an
issuer-confirmed 8 December report date**, so no row is published. The non-US names that did
print on or around the fire date are named in the Notes with their reasons.

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| RBLX | Roblox Corp. Class A | $46.16B | no |
| WCN | Waste Connections, Inc. | $45.16B | no |
| ZS | Zscaler, Inc. | $44.95B | no |
| UI | Ubiquiti Inc. | $44.61B | no |
| NTRA | Natera, Inc. | $44.03B | no |
| RPRX | Royalty Pharma plc Class A | $41.12B | no |
| HEI | HEICO Corporation | $41.00B | no |

Seven US-listed common shares sit in the $40B-$50B band and are excluded by the floor;
**none of them reports on 8 December** (their next scheduled dates run into 2027). Caps and
order come from one TradingView scanner row (issuer-level `market_cap_basic`). HEICO
appears once: its Class A line (HEI.A) carries the same issuer-level cap in the scanner and
is not published as a second row. The band is a lower bound on the excluded set - names
below $40B are excluded by the band, not by the floor. Foreign issuers' US depositary and
ordinary lines (AngloGold, Thomson Reuters, Teva, Ferrovial, Viking Holdings, Honda,
ArcelorMittal, Ambev, Haleon, Woodside, Vale, BeOne, Sea) and non-common lines (Fifth Third
and State Street preferred and depositary shares, Prudential's junior subordinated notes,
Nokia's sponsored line) are excluded mechanically.

## Already reported (before 06:00 ET)

| Ticker | Company | Released | Actual | vs consensus | us_tradeable |
|---|---|---|---|---|---|
| TKA.DE (TKAMY) | thyssenkrupp AG | 8 Dec, 04:00 ET (annual press conference 10:00 CET; Annual Report 2025/2026 published the same day) | FY 2025/2026: sales EUR32.8bn (prior year flat); adjusted EBIT EUR804m (+26% vs EUR640m); order intake EUR38.9bn (+3%) | beat on both measures - sales EUR32.8bn vs EUR32,346m sell-side median, adjusted EBIT EUR804m vs EUR766m median (issuer analyst-coverage page, consensus as of 25 November 2026) | ADR (OTC) |

thyssenkrupp AG's primary listing is XETRA (TKA.DE, EUR); the US line is the OTC sponsored
ADR **TKAMY** (USD), and Yahoo also serves **TYEKF** for the same issuer - the sponsored
line is the one published here. The print sits under *Already reported* rather than in a
roster row: the coverage floor bounds the roster and the band table, while the overnight
record carries prints that landed before the fire. Consensus is the issuer's own published
sell-side median, so the comparison is like-for-like on the same fiscal year.

## Notes

- **Ranked by reaction potential, not by market cap.** lululemon (10.41) and Casey's (10.25)
  lead because their four-report history moves 9.9% and 10.9% on average and their option
  market prices an 11.3% and a 9.2% move - not because they are large names. The two
  biggest names on the roster (Synopsys $76.6bn, AutoZone $52.1bn) are the two least
  volatile on this measure.
- **Implied move comes from Yahoo's option chain, not Cboe.** The Cboe delayed-quote CDN
  answers **HTTP 403** from this egress for all four symbols, so the ATM straddle was built
  from Yahoo's `v7/finance/options` chain instead: the strike nearest spot on the first
  expiry that straddles the event (2026-12-11 for lululemon and Synopsys, 2026-12-18 for
  Casey's and AutoZone - AutoZone has no 8 December expiry listed), taking the call and the
  put at that strike. **Caveat:** those strikes carry no resting bid/ask in this chain, so
  each leg is a last-traded mid, and the legs are thin on AutoZone (3 contracts) and the
  Casey's put (3 contracts) - treat those two implied moves as indicative only.
- **EPS and revenue are Yahoo's `earningsTrend` (period 0q) consensus**, with the Nasdaq/Zacks
  figure carried alongside because the two bases differ beyond the 2% tolerance on two
  names: Synopsys **4.13** (Yahoo, adjusted-leaning) vs **3.09** (Nasdaq, GAAP-leaning);
  lululemon **1.05** vs **0.99**; AutoZone **35.14** vs **36.06**; Casey's **5.73** vs
  **5.78**. Revenue is Yahoo's: Synopsys $2.563bn (consensus $2.56bn), AutoZone $4.943bn,
  Casey's $5.551bn (consensus $5.53bn-$5.59bn), lululemon $2.313bn vs businessquant's $2.22bn
  for Q3 26, a 4% spread.
- **Market caps are the scanner's issuer-level `market_cap_basic`**; the Nasdaq calendar's own
  cap is the cross-check and none of the four spreads more than 5%: Synopsys $76.64bn vs
  $77.89bn (1.6%), AutoZone $52.10bn vs $50.63bn (2.9%), Casey's $26.56bn vs $26.70bn,
  lululemon $11.22bn vs $10.83bn (3.6%).
- **Rule B exclusions, each named.** **BHP Group** carries a $193.1bn cap on the Nasdaq
  calendar row for 8 December with no release time, but BHP's own financial calendar puts
  the September-quarter Operational Review at 20 October 2026 and the next one at
  **21 January 2027** - an aggregator date with no issuer confirmation, so it is not
  published (and a US ADR of a non-US issuer belongs to the non-US universe, not this
  roster). **Adobe ($83.6bn) and Broadcom ($148.1bn)** carry 9 December stamps in the
  TradingView date sweep and are a day out. **SailPoint ($13.5bn), Sunbelt Rentals
  ($33.7bn), GameStop ($13.0bn), Navan ($7.7bn), Core & Main ($7.2bn)** and the rest of the
  day's calendar are below the $50B floor and not index members, so they are out of scope by
  cap. **Groupe Dynamite (TSX: GRGD, C$6.45bn)** and **North West Company (TSX: NWC,
  C$2.75bn)** carry 8 December dates in the Canada sweep but are sub-floor with no US line;
  **Laurentian Bank (TSX: LB.PR.H)** is a delisted issuer's preferred line and is excluded.
  The **Japan sweep** returns six names with 8 December stamps (Miraial, MBK, Justplanning,
  CellSource, Asukanet, Stream); a Japanese 15:00-16:00 JST release lands at 01:00-02:00 ET
  on 8 December, i.e. before the fire, but all six are micro-cap issuers with no US line, so
  they are named here rather than published.
- **Ticker convention (primary listing first).** The non-US print is shown on the issuer's
  primary listing with its US line in parentheses - `TKA.DE (TKAMY)`; an OTC line is never a
  headline ticker.
- **No watchlist section.** `refs/watchlist.yaml` fetched cleanly (HTTP 200) and carries
  AAPL, MSFT, NVDA, GOOGL, AMZN, IWM, GLD and TLT - none of them reports on 8 December, so
  the section is omitted rather than shipped empty.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| Nasdaq earnings calendar API | `api.nasdaq.com/api/calendar/earnings?date=2026-12-08` | ok | 45 rows with EPS consensus, BMO/AMC and market cap; no revenue field, and its EPS is GAAP-leaning |
| EarningsWhispers earnings calendar | `https://www.earningswhispers.com/calendar/20261208` | ok | server-rendered; 15 names before the open and 14 after the close |
| TradingView america scanner | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD) and `earnings_release_next_date` | ok | one universe sweep, one 8 December date sweep (73 rows) and one market-cap-filtered band pull; the caps and the band order come from the same scanner rows |
| Wikipedia S&P 500 constituent list | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three symbol templates (NyseSymbol, NasdaqSymbol, BZX link); control checks on BRK.B, GOOGL, GOOG, FOX and CBOE all pass |
| Yahoo Finance chart API | `query1.finance.yahoo.com/v8/finance/chart/<SYM>` | ok | daily bars behind the prior-day and YTD columns and behind the average absolute move |
| Yahoo Finance quoteSummary | `query1.finance.yahoo.com/v10/finance/quoteSummary/<SYM>?modules=earningsTrend` | ok | cookie+crumb handshake with a seeded jar; period `0q` gives EPS and revenue consensus and `earningsHistory` gives the prior result for all four names |
| Yahoo Finance option chain | `query1.finance.yahoo.com/v7/finance/options/<SYM>` | ok | used for the implied move after Cboe failed; **bid/ask are empty on these strikes, so each leg is a last-traded mid** and AutoZone's and Casey's legs are thin |
| Cboe delayed-quote option CDN | `cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json` | **blocked** | HTTP 403 from this egress for all four symbols (a block page, not a data error) - the implied move is computed from Yahoo's chain instead and named as such |
| EarningsWhispers per-stock pages | `earningswhispers.com/stocks/<SYM>` | **blocked** | the cookie wall returns a 2 KB page for every ticker even with the documented `ewc` token, so the per-name EPS and revenue consensus comes from Yahoo's `earningsTrend` and is cross-checked against the Nasdaq calendar |
| Issuer IR pages and releases | investors.autozone.com, news.synopsys.com, investor.caseys.com, corporate.lululemon.com, thyssenkrupp.com | ok | every published row is confirmed on an issuer-owned page: AutoZone 11 Nov release (8 December, before market open), Synopsys 5 Nov release (8 December, after market close), Casey's 17 Nov release (8 December, after market close), lululemon 24 Nov release (8 December, call 4:30 p.m. ET), thyssenkrupp annual report and 10:00 CET press conference |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` - `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope - it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,916 of 5,507 (69 in the band, 416 at or above the floor, 106 with no cap) |

## Rules applied

- S&P 500 membership verified against the live constituent list - never from memory.
- Report dates confirmed against issuer sources for every published name, and every
  date-confirmed exclusion is named in the Notes with its reason.
- Reaction columns computed from measured bars, past report dates and option chains; a value
  that could not be measured is published as `n/a` and counted in `reaction_degraded`.
