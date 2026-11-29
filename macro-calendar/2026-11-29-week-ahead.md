# Macro calendar — week ahead

- **Fire date (US/Eastern):** 2026-11-29 (Sunday, 15:00 ET fire)
- **Week covered:** Monday 2026-11-30 → Friday 2026-12-04 (ISO week 2026-W49; Sat 12-05 / Sun 12-06 carry no US macro releases)
- **as_of_utc:** 2026-11-29T20:05Z
- **source:** web_fallback (FRED MCP not registered in this runtime; `probe_mcp.py` → `catalog_ok total=138 finance_tools=0`)
- **degraded_sources:** 0

## TL;DR

**Jobs week, and the last data run before the December FOMC.** Three Tier 1 events, all in one
release on Friday 08:30 ET: November nonfarm payrolls (consensus **+90K**, prior **+165K**),
the unemployment rate (consensus **4.1%**, prior **4.1%**) and average hourly earnings
(consensus **+0.3% m/m**, prior **+0.4%**). Tuesday carries ISM Manufacturing (consensus
**55.2**, prior **55.5**) plus October JOLTS; Thursday carries ISM Services (consensus
**54.5**, prior **54.5**) and October factory orders. **No FOMC meeting and no FOMC minutes this
week** — the Committee meets **Dec 8–9** (decision Wed Dec 9, 2:00 PM ET, press conference 2:30 PM),
with November CPI landing Thu Dec 10, the day after.

Two structural facts shape the week more than any single print. First, the **Fed communications
blackout runs the entire week** (Sat Nov 28 → Thu Dec 10), so there are **zero Fed speakers** —
no officials can push back on a hot or cold payroll number before the Dec 9 decision. Second,
**no coupon auctions this week**; the Treasury's 3-year, 10-year and 30-year sales happen Dec 7,
Dec 8 and Dec 10, announced Thursday Dec 3. Only bill supply runs.

**Biggest risk day: Friday Dec 4** — the payrolls release at 08:30 ET is the week's only Tier 1
cluster and the last major input to the Dec 9 meeting. Tuesday Dec 1 and Thursday Dec 3 are
secondary `HIGH_IMPACT_DAY`s (ISM + labour data).

## Week at a glance

| Day | Risk tag | Anchors |
|---|---|---|
| Mon 11-30 | QUIET | Chicago PMI, Dallas Fed mfg, 13w/26w bill auctions |
| Tue 12-01 | **HIGH_IMPACT_DAY** | ISM Manufacturing, JOLTS (Oct), Construction Spending |
| Wed 12-02 | MODERATE | ADP employment, 17w bill auction |
| Thu 12-03 | **HIGH_IMPACT_DAY** | ISM Services, Factory Orders, Jobless Claims, Challenger |
| Fri 12-04 | **HIGH_IMPACT_DAY** | **Employment Situation (payrolls, unemployment, AHE)**, Michigan sentiment |

## Calendar (all times US/Eastern)

### Monday, November 30

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 09:45 | Chicago PMI (Nov) | 3 | 54.6 | 55.3 | — |
| 10:30 | Dallas Fed Manufacturing Business Index (Nov) | 3 | 10.2 | 13.4 | — |
| 11:30 | 13-Week Treasury Bill auction — $95B | — | bid 4.111% | 4.180% | AUCTION_DAY |
| 11:30 | 26-Week Treasury Bill auction — $82B | — | — | 4.340% | AUCTION_DAY |
| 15:30 | CFTC net positions (gold / oil / S&P) | 3 | — | — | — |

### Tuesday, December 1 — HIGH_IMPACT_DAY

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 08:55 | Redbook retail sales (YoY) | 3 | — | 11.3 | — |
| 09:45 | S&P Global US Manufacturing PMI (Nov, final) | 3 | 54.5 | 54.5 | — |
| 10:00 | **ISM Manufacturing PMI (Nov)** | 2 | **55.2** | 55.5 | HIGH |
| 10:00 | ISM Manufacturing — Prices Paid | 2 | 71.0 | 75.2 | MEDIUM |
| 10:00 | ISM Manufacturing — Employment | 2 | — | 52.4 | MEDIUM |
| 10:00 | ISM Manufacturing — New Orders | 2 | — | 55.5 | MEDIUM |
| 10:00 | **JOLTS Job Openings (Oct)** | 2 | **7.46M** | 7.52M | MEDIUM |
| 10:00 | Construction Spending (Oct) | 2 | +0.8% | -1.9% | MEDIUM |
| 10:00 | TIPP / IBD Economic Optimism | 3 | 49.3 | 48.5 | — |
| 10:15 | Omdia Total Vehicle Sales | 3 | 15.7M | 15.5M | — |
| 11:30 | 6-Week Treasury Bill auction — $90B | — | — | — | AUCTION_DAY |
| 16:30 | API Weekly Crude Oil Stock | 3 | — | 0.13M | — |

### Wednesday, December 2

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 07:00 | MBA Mortgage Applications | 3 | — | 6.1% | — |
| 08:15 | **ADP Employment Change (Nov)** | 2 | **+80K** | +86K | HIGH |
| 10:30 | EIA crude / distillate / gasoline / heating oil stocks | 3 | — | 1.11M / 0.71M / 1.73M / 0.22M | — |
| 11:30 | 17-Week Treasury Bill auction | — | — | $75B @ 4.250% | AUCTION_DAY |
| 15:30 | Total Vehicle Sales (Census) | 3 | — | 15.50M | — |

### Thursday, December 3 — HIGH_IMPACT_DAY

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 05:30 | Challenger Job Cuts (Nov) | 2 | — | 43,994 | MEDIUM |
| 08:30 | **Initial Jobless Claims** (wk ended Nov 28) | 2 | **195K** | 189K | MEDIUM |
| 08:30 | Continuing Jobless Claims | 2 | — | 1.70M | — |
| 09:45 | S&P Global US Services PMI (Nov, final) | 3 | 54.7 | 54.7 | — |
| 09:45 | S&P Global US Composite PMI (Nov, final) | 3 | — | 54.6 | — |
| 10:00 | **ISM Services PMI (Nov)** | 2 | **54.5** | 54.5 | HIGH |
| 10:00 | ISM Services — Prices Paid | 2 | — | 73.0 | MEDIUM |
| 10:00 | ISM Services — Employment | 2 | — | 51.4 | MEDIUM |
| 10:00 | ISM Services — New Orders | 2 | — | 55.9 | MEDIUM |
| 10:00 | **Factory Orders (Oct)** | 2 | **+0.5%** | +1.8% | MEDIUM |
| 10:30 | EIA Natural Gas Storage | 3 | — | -24.0 Bcf | — |
| 11:30 | 4-Week Treasury Bill auction | — | — | 4.115% | AUCTION_DAY |
| 11:30 | 8-Week Treasury Bill auction | — | — | 4.120% | AUCTION_DAY |

*Also Thursday:* the Treasury announces next week's 3-year, 10-year and 30-year auctions
(auction dates Dec 7, Dec 8 and Dec 10).

### Friday, December 4 — HIGH_IMPACT_DAY

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 08:30 | **Nonfarm Payrolls (Nov)** | **1** | **+90K** | **+165K** | **HIGH** |
| 08:30 | **Unemployment Rate (Nov)** | **1** | **4.1%** | 4.1% | **HIGH** |
| 08:30 | **Average Hourly Earnings (Nov, m/m)** | **1** | **+0.3%** | +0.4% | **HIGH** |
| 08:30 | Average Hourly Earnings (YoY) | 1 | — | 3.1% | HIGH |
| 08:30 | Average Weekly Hours | 2 | — | 34.4 | — |
| 08:30 | Labor Force Participation Rate | 2 | — | 61.9% | MEDIUM |
| 08:30 | U6 Underemployment Rate | 2 | — | 7.9% | MEDIUM |
| 10:00 | **Michigan Consumer Sentiment (Nov, prelim)** | 2 | **52.6** | 51.5 | HIGH |
| 10:00 | Michigan Consumer Expectations | 2 | — | 52.9 | MEDIUM |
| 10:00 | UoM 1-Year Inflation Expectations | 2 | — | 3.7 | MEDIUM |
| 10:00 | UoM 5-Year Inflation Expectations | 2 | — | 3.3 | MEDIUM |
| 13:00 | Baker Hughes US Oil Rig Count | 3 | 469 | 470 | — |

### Saturday 12-05 / Sunday 12-06

No US macro releases scheduled. The OPEC+ ministerial meeting on 2027 output was held Sunday
Nov 29 (prior-week event, carried in the week's energy context, not a US release).

## Fed speakers

**None — the blackout covers the entire week.** The FOMC communications blackout runs from
**Saturday Nov 28, 00:00 ET through Thursday Dec 10**, i.e. from the second Saturday preceding
the Dec 8–9 meeting to the Thursday following it. No Fed officials speak on policy this week,
and none can guide expectations before Friday's payrolls print. Confirmed across four Reserve
Bank blackout calendars (Chicago, Atlanta, Kansas City, Philadelphia).

Blackout exception noted in the record: Governor Bowman gave a **bank-supervision** speech on
Nov 25 (non-policy topic), before the window opened.

**Next FOMC:** meeting **Tue Dec 8 – Wed Dec 9, 2026**, with a Summary of Economic Projections.
Decision and projections Wed **Dec 9, 2:00 PM ET**; press conference 2:30 PM ET. No rate
decision is forecast here — the date only.

## Auction calendar

| Date | Time | Auction | Size | Last result |
|---|---|---|---|---|
| Mon 11-30 | 11:30 | 13-Week Bill | $95B | 4.180% (Nov 23) |
| Mon 11-30 | 11:30 | 26-Week Bill | $82B | 4.340% (Nov 23) |
| Tue 12-01 | 11:30 | 6-Week Bill | $90B | — |
| Wed 12-02 | 11:30 | 17-Week Bill | — | $75B @ 4.250% (Nov 25) |
| Thu 12-03 | 11:30 | 4-Week Bill | — | 4.115% discount (Nov 25) |
| Thu 12-03 | 11:30 | 8-Week Bill | — | 4.120% discount (Nov 25) |

**No coupon auctions this week.** The Treasury's next sales are the 3-year note (Dec 7),
10-year note (Dec 8) and 30-year bond (Dec 10), all announced Thursday Dec 3. Prior coupon
results for context: 2-year $69B @ 4.700%, 5-year $70B @ 4.719%, 7-year $44B @ 4.708%
(auctions of Nov 23–25, settling Nov 30). Sizes for the Dec 2–3 bill sales are not yet
announced; the table shows the last auction's size/result instead.

## Week-ahead context (not macro releases)

- **OPEC+ ministerial meeting**, Sunday Nov 29, on 2027 output quotas — the week's energy
  overhang into Monday's session.
- **Nvidia CEO Jensen Huang** appears before House committees Tuesday and the Senate Banking
  Committee Thursday — a scheduled headline event with index-level sensitivity, outside this
  routine's scope (no earnings calendar here).
- **Next week (Dec 7–11):** Oct trade deficit (Dec 8), FOMC decision + SEP (Dec 9),
  **November CPI (Dec 10)**, Dec 10 ends the blackout.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| helious.io US economic calendar, 2026-W49 | https://helious.io/calendar/2026-w49 | ok | Primary ET-level calendar with impact tags; used for times, consensus, prior, auction sizes |
| Schwab Network — Week Ahead | https://schwabnetwork.com/articles/week-ahead-software-cyber-retail-earnings-plus-jobs-data-to-watch | ok | Independent ET confirmation of Mon–Fri schedule; "Fed speakers: none" |
| FOMC calendar + blackout (Chicago Fed) | https://www.chicagofed.org/utilities/about-us/federal-reserve-calendars | ok | FOMC Dec 8–9; blackout Nov 28–Dec 10 |
| Atlanta / Kansas City / Philadelphia Fed blackout pages | — | ok | Three further confirmations of the same blackout window |
| US Treasury tentative auction schedule (Q4 2026) | https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.xml | ok | Coupon auction dates/announcement dates; no coupon sale inside this week |
| savingsbondcheck / saferate auction calendars | — | ok | Bill auction dates and offering amounts; results through Nov 25 |
| Challenger, Gray & Christmas release calendar | https://www.challengergray.com/blog/2026-challenger-job-cut-report-release-calendar/ | ok | Dec 3, 5:30 AM EST, November reference month |
| Newsquawk / finpip / ThriveInMarkets / admiralmarkets week-aheads | — | ok | Consensus cross-check; ADM year-end and FOMC-date context |
| FRED release calendar (MCP) | — | **unavailable** | `mcp__fred__*` is not registered in this runtime (`probe_mcp.py`: `catalog_ok total=138 finance_tools=0`). Not a source failure — the skill's documented web fallback was used instead. |
| MCP bridge `market-recap` | — | not used | Not required for a calendar artifact (no quote fields published) |

**Consensus spread (flagged, not resolved by fiat).** Third-party feeds disagree slightly on
some consensus values. Where they differ, the table carries the value used by the largest
number of independent feeds and the alternative is noted here:

| Item | Value used | Alternative seen |
|---|---|---|
| Nonfarm Payrolls (Nov) | +90K | +92K (metacap, finpip) |
| ISM Manufacturing (Nov) | 55.2 | 55.0 (helious) |
| ISM Services (Nov) | 54.5 | 54.6 (finpip) |
| JOLTS (Oct) | 7.46M | 7.49M (metacap, finpip) |
| Michigan prelim sentiment | 52.6 | 53.1 (metacap, finpip) |
| Michigan prior | 51.5 | 51.0 (finpip) |

**Dates and times not confirmed by a primary source:** the 17-Week bill auction size (Dec 2) and
the 4-/8-Week bill auction sizes (Dec 3) — Treasury had not announced those amounts as of the
fire. Last auction's size is shown instead, clearly labelled.

## Tier-1 count

`macro-calendar target=macro:2026-W49 tier1=3 fed_speakers=0 source=web_fallback`
