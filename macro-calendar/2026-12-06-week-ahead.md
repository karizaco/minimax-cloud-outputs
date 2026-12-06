# Macro calendar — week ahead

- **Fire date (US/Eastern):** 2026-12-06 (Sunday, 15:00 ET fire)
- **Week covered:** Monday 2026-12-07 → Friday 2026-12-11 (ISO week 2026-W50; Sat 12-12 / Sun 12-13 carry no US macro releases)
- **as_of_utc:** 2026-12-06T20:10Z
- **source:** web_fallback (FRED MCP not registered in this runtime; `probe_mcp.py` → `catalog_ok total=138 finance_tools=0`, bridge packs ok)
- **degraded_sources:** 2 (BLS release-schedule page blocked; NAR release-schedule page not parseable — both dates confirmed from other feeds)

## TL;DR

**The FOMC decision and the CPI print, one day apart.** Two Tier 1 clusters dominate a
deliberately thin week: the **December FOMC decision on Wednesday Dec 9 at 2:00 PM ET** with a
Summary of Economic Projections and Chair Kevin Warsh's press conference at 2:30 PM, and
**November CPI on Thursday Dec 10 at 8:30 AM ET** (headline m/m consensus **-0.1%**, prior
**+0.4%**; core m/m **+0.2%**, prior **+0.3%**; headline y/y **3.7%**, core y/y **2.9%**).
Everything else on the board is second-tier: October trade balance (Tue 8:30), revised Q3
productivity and unit labor costs (Tue 8:30), November NFIB (Tue 6:00), October consumer credit
(Mon 3:00 PM), November existing home sales and final wholesale inventories (Wed 10:00) and
Thursday's weekly claims and the monthly budget statement.

**The structure is the story: the blackout covers Monday through Thursday.** The FOMC
communications blackout runs **Sat Nov 28 → Thu Dec 10**, so there are **zero Fed speakers for
the first four sessions of the week** — no official can guide expectations into the decision.
The first post-blackout voices arrive **Friday Dec 11**: **Austan Goolsbee** (Chicago Fed
President, 09:40 ET fireside Q&A at the Chicago Fed's Economic Outlook Symposium), **Tom Barkin**
(Richmond Fed President, 09:40 ET), **Christopher Waller** (Governor, 2:00 PM ET, a "Payments"
discussion in Miami) and **Lisa Cook** (Governor, 2:15 PM ET, NYABE). That is a full speaker
card on the same day the week ends — and it lands 20 hours after CPI, so Friday's commentary
should be read as reaction to the decision *and* the inflation print together.

**Coupon supply is heavy this week:** 3-year note **$58B** (Mon), 10-year note **$39B** (Tue),
30-year bond **$22B** (Thu), plus bill sales each day — and the 30-year is priced into the same
session as CPI. Wednesday's FOMC is the biggest single risk day; Thursday's CPI-on-a-30y-auction
combo is the second.

**Biggest risk day: Wednesday Dec 9** (FOMC decision + SEP + press conference). Secondary
`HIGH_IMPACT_DAY`: Thursday Dec 10 (CPI). No rate decision is forecast here — the date only.

## Week at a glance

| Day | Risk tag | Anchors |
|---|---|---|
| Mon 12-07 | MODERATE | Consumer credit (Oct), 13w/26w bill + **3-year note $58B** auctions |
| Tue 12-08 | MODERATE | NFIB (Nov), Trade balance (Oct), Q3 productivity & ULC revised, **10-year note $39B** auction; FOMC meeting day 1 |
| Wed 12-09 | **HIGH_IMPACT_DAY** | **FOMC decision + SEP (2:00 PM)**, press conference (2:30 PM), Existing home sales (Nov), Wholesale inventories (Oct) |
| Thu 12-10 | **HIGH_IMPACT_DAY** | **CPI + core CPI (Nov)**, Jobless claims, WASDE, **30-year bond $22B** auction, Monthly Treasury balance |
| Fri 12-11 | MODERATE | Fed speakers ×4 (Goolsbee, Barkin, Waller, Cook), Baker Hughes rig count, CFTC positions |

## Calendar (all times US/Eastern)

### Monday, December 7

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 11:30 | 13-Week Treasury Bill auction — $95B | — | — | 4.299% (last) | AUCTION_DAY |
| 11:30 | 26-Week Treasury Bill auction — $82B | — | — | 4.370% (last) | AUCTION_DAY |
| 13:00 | **3-Year Note auction — $58B** | 2 | — | 4.627% (last) | AUCTION_DAY |
| 15:00 | Consumer Credit (Oct, net change) | 2 | **+14.2B** | +27.8B | MEDIUM |

*Also Monday:* the FOMC's two-day meeting begins (no times published for day 1).

### Tuesday, December 8

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 06:00 | NFIB Small Business Optimism Index (Nov) | 3 | 98.3 | 97.8 | — |
| 08:15 | ADP weekly employment change | 3 | — | +21.0K | — |
| 08:30 | **Trade balance (Oct)** | 2 | **-$119.3B** | -$105.0B | MEDIUM |
| 08:30 | Nonfarm productivity (Q3, revised) | 3 | +4.3% | +3.6% | — |
| 08:30 | Unit labor costs (Q3, revised) | 3 | -1.4% | -0.7% | — |
| 08:55 | Redbook retail sales (YoY) | 3 | — | 13.0 | — |
| 11:30 | 6-Week Treasury Bill auction — $90B | — | — | — | AUCTION_DAY |
| 13:00 | **10-Year Note auction — $39B** | 2 | — | 5.02% (last) | AUCTION_DAY |
| 16:30 | API weekly crude oil stocks | 3 | — | -0.41M | — |

### Wednesday, December 9 — HIGH_IMPACT_DAY

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 07:00 | MBA mortgage applications | 3 | — | -3.6% | — |
| 10:00 | Existing home sales (Nov) | 2 | 3.67M | 3.75M | MEDIUM |
| 10:00 | Wholesale inventories (Oct, final) | 3 | +0.9% | +0.9% | — |
| 10:30 | EIA crude / distillate / gasoline / heating oil stocks | 3 | — | +3.29M / +1.19M / +1.14M / +0.21M | — |
| 11:30 | 17-Week Treasury Bill auction | — | — | — | AUCTION_DAY |
| **14:00** | **FOMC rate decision + Summary of Economic Projections (SEP / dot plot)** | **1** | — | target range 3.75–4.00% | **HIGH** |
| **14:30** | **FOMC press conference (Chair Kevin Warsh)** | **1** | — | — | **HIGH** |

*Also Wednesday:* the SEP median fed funds rate projection for 2026 (prior **4.1%**) and the
2027/2028/2029/longer-run dots are published with the 2:00 PM release. **No decision is
forecast in this artifact.** Market pricing, as reported by third-party week-ahead notes, is for
a 25 bp move; the calendar feeds carry the decision line as 4.25% against a 4.00% prior, while
the current target range is 3.75–4.00% — the two conventions differ, so read the feeds' number
as the post-meeting upper bound, not as the current setting.

### Thursday, December 10 — HIGH_IMPACT_DAY

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 08:30 | **CPI (Nov, m/m)** | **1** | **-0.1%** | +0.4% | **HIGH** |
| 08:30 | **CPI (Nov, y/y)** | **1** | **3.7%** | — | **HIGH** |
| 08:30 | **Core CPI (Nov, m/m)** | **1** | **+0.2%** | +0.3% | **HIGH** |
| 08:30 | **Core CPI (Nov, y/y)** | **1** | **2.9%** | +2.6% | **HIGH** |
| 08:30 | Initial jobless claims (wk ended Dec 5) | 2 | 190K | 181K | MEDIUM |
| 08:30 | Continuing jobless claims | 3 | — | 1.73M | — |
| 10:30 | EIA natural gas storage | 3 | — | -24.0 Bcf | — |
| 11:30 | 4-Week Treasury Bill auction | — | — | 4.10% (last) | AUCTION_DAY |
| 11:30 | 8-Week Treasury Bill auction | — | — | — | AUCTION_DAY |
| 12:00 | USDA WASDE report | 3 | — | — | — |
| 13:00 | **30-Year Bond auction — $22B** | 2 | — | 5.441% (last) | AUCTION_DAY |
| 14:00 | Monthly Treasury balance (Nov) | 3 | — | -$404.1B | — |

**Prior 12-month CPI is not published.** BLS could not publish 12-month percent changes for
October 2026 because October 2025 data is unavailable (prior-year government shutdown), so the
y/y prior for both headline and core is shown as "—" rather than a number.

### Friday, December 11

| Time | Event | Tier | Consensus | Prior | Tag |
|---|---|---|---|---|---|
| 09:40 | **Fed speaker — Austan Goolsbee** (Chicago Fed President, 2027 voter) | 3 | — | — | MEDIUM |
| 09:40 | **Fed speaker — Tom Barkin** (Richmond Fed President) | 3 | — | — | MEDIUM |
| 13:00 | Baker Hughes US oil rig count | 3 | — | 470 | — |
| 14:00 | **Fed speaker — Christopher Waller** (Governor; "Payments" discussion, Miami) | 3 | — | — | MEDIUM |
| 14:15 | **Fed speaker — Lisa Cook** (Governor, NYABE) | 3 | — | — | MEDIUM |
| 15:30 | CFTC net positions (gold / oil / S&P) | 3 | — | +151K / +42K / -41K | — |

### Saturday 12-12 / Sunday 12-13

No US macro releases scheduled.

## Fed speakers

**Monday Dec 7 – Thursday Dec 10: none.** The FOMC communications blackout runs from
**Saturday Nov 28 through Thursday Dec 10** (Chicago Fed calendar; Atlanta, Kansas City and
Philadelphia Fed calendars agree). Four speakers on **Friday Dec 11**, all after the blackout:

| Time | Speaker | Role | Topic / venue |
|---|---|---|---|
| 09:40 | Austan Goolsbee | Chicago Fed President, 2027 voter | Moderated Q&A with Marketplace's Kai Ryssdal, Chicago Fed 40th Annual Economic Outlook Symposium (fireside chat begins 8:40 am CT) |
| 09:40 | Tom Barkin | Richmond Fed President | Listed by calendar feeds; topic not published |
| 14:00 | Christopher Waller | Governor (2026 voter) | Discussion: "Payments" — Atlantic Council 2026 Transatlantic Forum on GeoEconomics, Miami FL (payments topic, not a policy path) |
| 14:15 | Lisa Cook | Governor (2026 voter) | Speech: "Continuous Improvement in Financial Stability Analysis" — NYABE, New York NY |

The Federal Reserve Board's own December calendar lists **no speeches, discussions or testimony
from Dec 7 through Dec 10**, and confirms the Dec 9 FOMC meeting (2:00 PM) and press conference
(2:30 PM). **FOMC minutes for this meeting are not released this week** — they are scheduled for
**Wednesday Dec 30, 2:00 PM ET**.

## Auction calendar

| Date | Time | Auction | Size | Last result |
|---|---|---|---|---|
| Mon 12-07 | 11:30 | 13-Week Bill | $95B | 4.299% |
| Mon 12-07 | 11:30 | 26-Week Bill | $82B | 4.370% |
| Mon 12-07 | 13:00 | 3-Year Note | $58B | 4.627% |
| Tue 12-08 | 11:30 | 6-Week Bill | $90B | — |
| Tue 12-08 | 13:00 | 10-Year Note | $39B | 5.02% |
| Wed 12-09 | 11:30 | 17-Week Bill | — | — |
| Thu 12-10 | 11:30 | 4-Week Bill | — | 4.10% |
| Thu 12-10 | 11:30 | 8-Week Bill | — | — |
| Thu 12-10 | 13:00 | 30-Year Bond | $22B | 5.441% |

Auction **dates** are confirmed against Treasury's official tentative auction calendar XML
(`TentativeAuctionScheduleQ42026.xml`): 13w/26w bill, 3-year note on Dec 7; 6-week bill and
10-year note on Dec 8; 17-week bill on Dec 9; 4-week bill, 8-week bill and 30-year bond on
Dec 10. **Sizes** are the offering amounts carried by the calendar feeds and were not
re-confirmed against the November quarterly refunding statement.

## Week-ahead context (not macro releases)

- **Government funding deadline Friday Dec 11** — flagged by a weekly market note; treat as
  context, not a scheduled release.
- **Broadcom (AVGO) Q4 earnings Wednesday Dec 9 after the close** (call ~6:00 AM ET Thursday) —
  index-level event, outside this routine's scope (no earnings calendar here).
- **Next week (Dec 14–18):** White House Committee of Inquiry into Governor Cook meets Dec 14;
  **PPI (Nov) + Empire State manufacturing** Dec 15; **Retail sales + Industrial production +
  flash PMIs** Dec 16; **Housing starts + Philly Fed + Kansas City Fed** Dec 17; **Michigan final
  sentiment + LEI** Dec 18.
- **Governor Cook is in the news flow this week** — her NYABE speech Friday is a scheduled
  appearance, but the White House Committee of Inquiry sitting the following Monday is a political
  headline risk into the weekend.

## Source health

| Source | URL / query | Status | Notes |
|---|---|---|---|
| helious.io US economic calendar, 2026-W50 | https://helious.io/calendar/2026-w50 | ok | Times, consensus, prior, auction sizes; used for the event backbone |
| ForexFactory calendar JSON (this week) | https://nfs.faireconomy.media/ff_calendar_thisweek.json | ok | Independent confirmation of dates/times; high-impact flags; Goolsbee + Barkin speaker entries |
| MarketWatch US economic calendar | https://www.marketwatch.com/economy-politics/calendar | ok | Consensus + prior per release; Fed speaker card; target-range note; shutdown note on missing 12-month CPI |
| Federal Reserve Board calendar, December 2026 | https://www.federalreserve.gov/newsevents/2026-december.htm?view=calendar | ok | Confirms FOMC Dec 8–9, press conference 2:30 PM, Waller 2:00 PM & Cook 2:15 PM Dec 11, no speeches Dec 7–10, minutes Dec 30 |
| Chicago Fed calendars + speakers bureau | https://www.chicagofed.org/utilities/about-us/federal-reserve-calendars | ok | FOMC Dec 8–9; blackout Nov 28 – Dec 10; Goolsbee symposium 8:40 am CT Dec 11 |
| US Treasury tentative auction schedule XML | https://home.treasury.gov/system/files/221/TentativeAuctionScheduleQ42026.xml | ok | Primary confirmation of every auction date Dec 7–11 |
| ThriveInMarkets week-ahead | https://thriveinmarkets.com/calendar/ | ok | Blackout framing; market pricing of a 25 bp move; speaker list |
| Topstep weekly kickoff | https://www.topstep.com/blog/weekly-market-kickoff | ok | FOMC 25 bp vs 50 bp pricing; funding-deadline context |
| FOMC meeting calendar (federalreserve.gov) | https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm | ok | Dec 8–9 is a SEP meeting |
| FRED release calendar (MCP) | — | **unavailable** | `mcp__fred__*` is not registered in this runtime (`probe_mcp.py`: `catalog_ok total=138 finance_tools=0`). Not a source failure — the skill's documented web fallback was used instead. |
| BLS release schedule page | https://www.bls.gov/schedule/news_release/ | failed (blocked) | Primary BLS calendar could not be retrieved (1.3 KB block page); CPI, productivity and claims dates were confirmed from three independent calendars instead |
| NAR release schedule | https://www.nar.realtor/…/housing-statistics-release-schedule | failed (not parsed) | Page returned JS-rendered content; existing-home-sales date confirmed from ForexFactory + MarketWatch + helious |

**Consensus spread (flagged, not resolved by fiat).** Third-party feeds disagree slightly on
some consensus values. The table carries the value carried by the largest number of independent
feeds; the alternatives are noted here:

| Item | Value used | Alternatives seen |
|---|---|---|
| CPI m/m (Nov) | -0.1% | 0.00% (helious) |
| Core CPI m/m (Nov) | +0.2% | +0.3% (MarketWatch) |
| Initial jobless claims (Dec 10) | 190K | 193K (ForexFactory), 189K (helious) |
| Trade balance (Oct) | -$119.3B | -$119.4B (ForexFactory), -$120.0B (helious) |
| Consumer credit (Oct) | +14.2B | +14.5B (MarketWatch) |
| NFIB (Nov) | 98.3 | 98.5 (helious) |
| Existing home sales (Nov) | 3.67M | 3.68M (helious), 3.6M (MarketWatch) |
| FOMC decision line | — | 4.25% (helious, ForexFactory) vs 4.00% prior; current target range 3.75–4.00% (MarketWatch) |

**Not confirmed by a primary source:** the auction **sizes** (13w/26w/3y/10y/30y and the 6-week
bill) and the **17-week, 4-week and 8-week bill sizes**, which the Treasury had not published as
offering amounts as of this fire. Last-auction results are shown instead, clearly labelled. The
Nov 11 **Barkin** speaking slot appears on calendar feeds only — the Federal Reserve Board's
calendar does not list Reserve Bank speeches.

## Tier-1 count

Tier-1 rows published in the calendar above: FOMC decision + SEP (2) and CPI headline/core,
m/m and y/y (4) → **6**.

`macro-calendar target=macro:2026-W50 tier1=6 fed_speakers=4 source=web_fallback`
