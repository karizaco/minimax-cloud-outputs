---
date: 2026-12-17
cron: 19-earnings-reminder-daily
fire_time_et: 06:00
snapshot_et: 06:31
source: EarningsWhispers earnings calendar + Nasdaq earnings calendar + Yahoo Finance + TradingView scanner
primary_source: Yahoo Finance (market cap, EPS est, revenue est) | EarningsWhispers and Nasdaq (report timing) | TradingView scanner (coverage floor, band caps)
status: ok
pending_count: 6
already_reported_count: 0
non_us_count: 0
reaction_ranked: true
band_low_usd: 40000000000
contract: EARNINGS_REMINDER_V4
coverage_receipt: calendar_rows=35 s_and_p_500_hits=6 bigcap_hits=3 us_roster_rows=6 band_rows=10
coverage_floor: floor_usd=50000000000 band_low_usd=40000000000 us_population=5449 below_band_us=4874 band_us=69 at_or_above_floor_us=403 no_cap_us=103 source=TradingView america scanner (market_cap_basic, issuer-level USD)
---

# Earnings - Thu 2026-12-17

**DEGRADED 1 · US earnings calendar 2026-12-17 · implied move blocked at Cboe**

## TL;DR

- **Coverage floor — a scope limit, not a missing company.** This reminder covers S&P 500
  constituents plus US-listed reporters with a market cap of **$50B or more** (TradingView
  scanner, `market_cap_basic`, issuer-level USD). The band just under the floor — **$40B to
  $50B** — is published in the *Just below the line* table so the cliff is visible. **A US
  reporter below $40B market cap is out of scope for this reminder: it is not on this list, and
  its absence does not mean it did not report.** Of the scanner's **5,449** US names, **4,874**
  are below the $40B band floor and therefore out of scope, **69** sit in the $40B-$50B band,
  **403** are at or above the $50B floor, and **103** carry no market cap at all.
- **Six names on the roster, ranked by reaction potential, not by size:** ACN (9.86) and NKE
  (8.65) lead on typical move size, then MU (8.19), FDS (6.08), GIS (3.98) and CTAS (2.47).
  MU is the size story ($910.0B cap, +154.2% YTD) but ACN and NKE are the move stories.
- **Every roster name is still `pending` at 06:31 ET** — four before the open (ACN, GIS, FDS,
  CTAS), two after the close (NKE, MU). No name on either calendar had printed before the fire,
  so there is no "already reported" table today.
- **One degraded input:** the Cboe delayed-quote CDN is Cloudflare-walled from this egress, so no
  implied move could be computed for any of the six rows. Per the contract the score falls back
  to the typical (average absolute) move, so every score here equals its `Avg abs move %`.

## Big S&P 500 today

| Ticker | Company | Time | EPS est | Rev est | Mkt cap | Prior day % | YTD % | Avg abs move % | Implied move % | Prior result | Reaction score | Status | Flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ACN | Accenture plc | BMO | 3.94 | $19.34B | $130.49B | -3.02 | -15.02 | 9.86 | n/a | beat | 9.86 | pending | - |
| NKE | NIKE, Inc. | AMC | 0.37 | $11.10B | $49.89B | -0.62 | -46.92 | 8.65 | n/a | beat | 8.65 | pending | - |
| MU | Micron Technology, Inc. | AMC | 38.44 | $62.16B | $909.98B | +7.87 | +154.20 | 8.19 | n/a | beat | 8.19 | pending | - |
| FDS | FactSet Research Systems Inc. | BMO | 5.00 | $643.5M | $10.67B | +3.84 | +6.18 | 6.08 | n/a | beat | 6.08 | pending | - |
| GIS | General Mills, Inc. | BMO | 0.94 | $4.71B | $16.20B | -1.27 | -33.75 | 3.98 | n/a | beat | 3.98 | pending | - |
| CTAS | Cintas Corporation | BMO | 1.36 | $3.03B | $86.40B | +0.49 | +17.69 | 2.47 | n/a | beat | 2.47 | pending | - |

## Non-US primary listings

| ticker_primary | venue_primary | Company | Report time (local) | us_peer | us_tradeable | Status |
|---|---|---|---|---|---|---|

No non-US issuer has an issuer-confirmed 2026-12-17 report date (see Notes).

## Just below the line - excluded by the $50B floor

| Ticker | Company | Mkt cap | Reports today |
|---|---|---|---|
| RBLX | Roblox Corporation | $49.71B | no |
| FNV | Franco-Nevada Corporation | $48.18B | no |
| NTRA | Natera, Inc. | $47.28B | no |
| UI | Ubiquiti Inc. | $45.74B | no |
| TEVA | Teva Pharmaceutical Industries Limited | $45.60B | no |
| CVE | Cenovus Energy Inc | $45.48B | no |
| FER | Ferrovial N.V. | $43.97B | no |
| ZS | Zscaler, Inc. | $43.03B | no |
| TRI | Thomson Reuters Corp | $42.89B | no |
| WCN | Waste Connections, Inc. | $42.87B | no |

## Notes

- **Ranked by reaction potential, not by market cap.** ACN (9.86) and NKE (8.65) lead on their
  typical move size; MU is the largest name on the roster by a wide margin ($910.0B) but its
  typical move (8.19) is smaller than ACN's. Scores are `0.6 x avg_abs_move + 0.4 x implied_move`.
- **Implied move is `n/a` on all six rows** — the Cboe delayed-quote CDN (`cdn.cboe.com`) returned
  a Cloudflare interstitial instead of the option chain on every attempt, so the helper recorded
  `implied_move_unavailable` for every name. The contract's substitution applies: each score equals
  its `Avg abs move %` exactly. `reaction_degraded` is deliberately **not** set in the front matter:
  every row carries a computed score, so no row is degraded — only the implied-move input is
  missing, and it is named here rather than hidden.
- **NKE is in the roster on S&P 500 membership, not on size.** At $49.89B it sits $0.11B *below*
  the $50B floor, so it is not a `boundary_case` (that flag marks a name inside the floor by less
  than $0.5B) and it does not appear in the band table — the band excludes S&P 500 members because
  they are already in the roster. It is flagged `-` deliberately.
- **Three names are in the roster only because they are S&P 500 constituents**, below the floor:
  NKE ($49.89B), GIS ($16.20B) and FDS ($10.67B). The roster's scope is every S&P 500 constituent
  regardless of cap, plus US-listed names at or above $50B (ACN, MU, CTAS).
- **Market-cap spread on MU exceeds the 5% tolerance** and is flagged rather than smoothed: Yahoo
  (the primary source) $909.98B, TradingView issuer-level $1,027.04B (+12.9%), Nasdaq
  $841.93B (-7.5%). The other five names agree across Yahoo and TradingView within 0.6%.
- **No watchlist section.** `refs/watchlist.yaml` fetched cleanly (AAPL, MSFT, NVDA, GOOGL, AMZN
  with `earnings_flag: true`, plus IWM, GLD, TLT), but **no watchlist name reports today** on either
  calendar, so the section is omitted rather than shipped empty.
- **Pass B is empty after a full screen, not after a skip.** 48 standing non-US candidates were
  checked via Yahoo calendar events: none carries a 2026-12-17 report date (the next dates cluster
  in 2027-01-26 to 2027-02-24). `ROG.SW` and `SE.SI` returned no calendar-event data at all.
- **KEP (Korea Electric Power) is excluded on Rule B.** Both US calendars carry it for
  2026-12-17, but the issuer's own IR tells a different story: KEPCO announced its 3Q FY26 results
  on **November 12, 2026**, and its Form 6-K ("Business Report for 3Q FY26" / "Earnings Results
  (3Q 2026)") was filed **December 15-16, 2026** — already public before this fire. The aggregator
  date is wrong and no release hour was published, so the ET day could not be fixed.
- **The band publishes 10 of 11 names** in $40B-$50B (US-listed common shares, not S&P 500
  members, non-common lines filtered out in code). The 11th, VIK (Viking Holdings, $42.08B), is
  named here rather than dropped silently. Four band rows are foreign-domiciled issuers whose US
  venue line is the tradeable one (TEVA, CVE, FER, TRI); ADR and depositary lines (ONC, INFY) were
  excluded from the band as non-common lines.
- **The band is a lower bound on the excluded set.** Names below $40B are excluded by the band, not
  by the floor, and the per-day count of reporters below the band was not enumerated.
- **TradingView's `earnings_release_date` column was not usable as a calendar** — it carries the
  last report, not the next one (MU 2026-09-30, ACN 2026-10-01, GIS 2026-09-23), so its
  "reports today" filter returned nothing usable across 11 markets. It was dropped in favour of
  the two US calendars, which agree.

## Source health

| Source | Query | Status | Notes |
|---|---|---|---|
| EarningsWhispers | `earningswhispers.com/calendar/20261217` | ok | 25 companies scheduled for 2026-12-17 (15 BMO, 10 AMC); roster of before-open/after-close names parsed server-side, no JS dependency. Calendar source 1 of 2. |
| Nasdaq earnings calendar | `api.nasdaq.com/api/calendar/earnings?date=2026-12-17` | ok | 30 rows, JSON parsed; independently confirms every roster timing (pre-market / after-hours). Calendar source 2 of 2. Union of both calendars: 35 distinct reporters scanned. |
| Wikipedia S&P 500 wikitext | `en.wikipedia.org/w/api.php?action=parse&page=List_of_S%26P_500_companies&prop=wikitext` | ok | 503 symbols parsed from all three templates (`NyseSymbol`, `NasdaqSymbol`, `BZX link`); control check passed for BRK.B, GOOGL, GOOG, FOX and CBOE. Fetched this run, not from cache. |
| TradingView america scanner | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD) | ok | 11 scanner POSTs this run (4 floor-count queries, 1 band pull, 1 named-cap pull, 1 release-time pull, 4 trial calls on the unusable `earnings_release_date` filter). |
| Coverage floor (scope limit) | `scanner.tradingview.com/america/scan` — `market_cap_basic` (issuer-level USD), constants `MCAP_FLOOR = $50B` and `band_low_usd = $40B` | ok | The roster is bounded by the market-cap band, not by who reported: S&P 500 constituents plus US-listed names at or above $50B, with the $40B-$50B band published below the floor. A US reporter below $40B market cap is out of scope — it is not on this list (a scope limit, not a missing company). US names below the band floor: 4,874 of 5,449 (69 in the band, 403 at or above the floor, 103 with no cap) |
| Yahoo Finance quoteSummary | `query1.finance.yahoo.com/v10/finance/quoteSummary/<SYM>` — `earningsTrend`, `price` | ok | Primary source for market cap, EPS estimate and revenue estimate on all six roster rows; crumb handshake seeded against fc.yahoo.com. |
| Yahoo Finance chart API | `query1.finance.yahoo.com/v8/finance/chart/<SYM>` | ok | Daily bars for prior-day %, YTD % and the four-event average absolute move (last completed session 2026-12-16). |
| Nasdaq earnings-surprise | `api.nasdaq.com/api/company/<SYM>/earnings-surprise` | ok | Prior-quarter EPS surprise and past report dates for ACN, GIS, FDS, MU, NKE; Yahoo `earningsHistory` supplied CTAS. Latest quarter-end selected, not the first array element. |
| Cboe delayed option chain | `cdn.cboe.com/api/global/delayed_quotes/options/<SYM>.json` | failed:307/cloudflare-interstitial | Blocked from this egress for all six roster names. Implied move unavailable; contract substitution applied (score = avg abs move). |
| KEPCO investor relations | `kepco.co.kr/eng/investor-relations/ir-information/u.s.filing` + issuer announcements | ok | 3Q FY26 announced 2026-11-12; Form 6-K filed 2026-12-15/16. Basis for the KEP Rule B exclusion. |
| Watchlist | `minimax-cloud-outputs` — `refs/watchlist.yaml` | ok | Fetched (HTTP 200); no watchlist ticker reports today, so the section is omitted. |

## Rules applied

- Rule A — S&P 500 membership verified against the live Wikipedia constituent list (503 symbols,
  all three symbol templates, control check passed); never from memory.
- Rule B — every report date confirmed against a company source before inclusion. One exclusion
  recorded: KEP, whose aggregator date of 2026-12-17 is contradicted by the issuer's own IR
  (announced 2026-11-12, Form 6-K filed 2026-12-15/16).
- Rule C — one primary source per field, named above: Yahoo for market cap, EPS estimate and
  revenue estimate; EarningsWhispers and Nasdaq for report timing; the TradingView scanner for
  the coverage floor and the band caps. The MU market-cap spread (Yahoo $909.98B vs TradingView
  $1,027.04B vs Nasdaq $841.93B) exceeds the 5% tolerance and is disclosed in Notes.
- Empty-roster fast path not triggered — two independent calendars agree the roster is six names.
- The three tables do not overlap: NKE is published once, in the US roster.
- Reaction score = `0.6 x avg_abs_move + 0.4 x implied_move`; missing implied move substituted by
  the average absolute move; the roster is sorted by score descending.
