# Run ledger — which routine published what, and when

**Source:** derived read of the published artifacts, against the schedule in the migration repo's roster.json (as of 2026-12-12, re-read 2026-12-27), and the run records in `runs/`; no source file is modified · **Built:** 2027-01-01 · **Covers:** 1336 artifact-date rows across 29 routines and 51 trading sessions · read-only

> **Read this before the table.**
>
> 1. **A `missing` row is a fact about THIS REPO, not about the routine.**
>    A routine can fire and fail to push, and a repo cannot tell those
>    apart. The row says the artifact is not here; it does not say the
>    routine did not run.
> 2. **The schedule is the roster's, copied here.** A derived view should not
>    depend on a file in another repo being present. When the roster
>    changes, this constant changes with it.
> 3. **A routine's first publication sets its onset.** A day before a
>    routine had published anything here is not a miss - the fleet was still
>    starting up. Those rows are counted apart.
> 4. **A weekday routine is expected on a TRADING day.** The trading-day
>    calendar is the one `us-eod/` itself records, so a holiday is not a miss.

## Coverage

| State | Rows |
|---|---|
| published, on schedule | 1052 |
| published, off schedule | 3 |
| published, before the calendar this repo records | 57 |
| published, after the calendar this repo records | 0 |
| expected but not present in this repo | 39 |
| expected, before the routine had started publishing here | 185 |
| **total** | **1336** |

## By routine

| Routine | Fire | Schedule | Published | Missing | Off schedule | Last published here |
|---|---|---|---|---|---|---|
| 01-weekly-mcp-health-check | 02:00 | Sun | 9 | 0 | 0 | 2026-12-27 |
| 19-earnings-reminder-daily | 03:30 | Mon-Fri | 50 | 1 | 0 | 2026-12-31 |
| 02-asia-pre-market-reactions | 06:30 | Mon-Fri | 51 | 0 | 0 | 2026-12-31 |
| 15-earnings-reaction-scanner | 08:00 | Mon-Fri | 44 | 3 | 1 | 2026-12-31 |
| 26-agentic-pre-market-brief | 08:30 | Mon-Fri | 50 | 1 | 1 | 2026-12-31 |
| 92a-preopen-catalyst-capture-0830 | 08:30 | Mon-Fri | 38 | 0 | 0 | 2026-12-31 |
| 08-stock-screener-pre-market-gapper | 08:34 | Mon-Fri | 48 | 3 | 0 | 2026-12-31 |
| 25-ntrt-gap-brief-daily | 08:45 | Mon-Fri | 50 | 2 | 0 | 2026-12-31 |
| 26b-agentic-pre-market-brief-refresh-0920 | 09:20 | Mon-Fri | 40 | 0 | 0 | 2026-12-31 |
| 07-stock-screener-focus-rvol-09:45 | 09:45 | Mon-Fri | 49 | 2 | 0 | 2026-12-31 |
| 17-us-stocks-in-play-open | 09:50 | Mon-Fri | 40 | 11 | 0 | 2026-12-31 |
| 92b-preopen-catalyst-capture-0950 | 09:50 | Mon-Fri | 35 | 3 | 0 | 2026-12-31 |
| 12-cross-asset-correlation-snapshot | 10:00 | Mon-Fri | 45 | 2 | 1 | 2026-12-31 |
| 15b-earnings-reaction-settlement | 12:15 | Mon-Fri | 35 | 0 | 0 | 2026-12-31 |
| 10-stock-screener-breadth-snapshot | 14:00 | Mon-Fri | 47 | 0 | 0 | 2026-12-31 |
| 13-macro-calendar-midweek | 14:00 | Wed | 11 | 0 | 0 | 2026-12-30 |
| 06-stock-screener-pattern-study-backlog | 15:00 | Sat | 10 | 0 | 0 | 2026-12-26 |
| 14-macro-calendar-week-ahead | 15:00 | Sun | 9 | 1 | 0 | 2026-12-27 |
| 04-reversal-bullish-3:55 | 15:40 | Mon-Fri | 51 | 0 | 0 | 2026-12-31 |
| 17-us-stocks-in-play | 15:50 | Mon-Fri | 49 | 2 | 0 | 2026-12-31 |
| 20-eod-watchlist-csv-snapshot | 16:00 | Mon-Fri | 51 | 0 | 0 | 2026-12-31 |
| 15c-earnings-reaction-bell | 16:05 | Mon-Fri | 5 | 0 | 0 | 2026-12-31 |
| 04b-reversal-bullish-settled | 16:25 | Mon-Fri | 14 | 0 | 0 | 2026-12-31 |
| 05-eod-international-daily | 16:30 | Mon-Fri | 46 | 1 | 0 | 2026-12-31 |
| 16-unusual-options-flow-daily | 16:35 | Mon-Fri | 51 | 0 | 0 | 2026-12-31 |
| 17b-us-stocks-in-play-settlement | 17:10 | Mon-Fri | 17 | 3 | 0 | 2026-12-31 |
| 22-weekly-market-recap-preview | 17:47 | Sun | 9 | 0 | 0 | 2026-12-27 |
| 09-stock-screener-daily-sweep-18:30 | 18:30 | Mon-Fri | 48 | 3 | 0 | 2026-12-31 |
| 23-agentic-post-market-brief | 22:30 | Mon-Fri | 50 | 1 | 0 | 2026-12-30 |

**What this table means.** `Published` counts the artifact-date pairs this
repo holds for that routine on a day its schedule covers. `Missing` counts the
days it should have published and this repo does not hold. The gap between
the two columns and the roster's own `Last delivered` column is the thing
this artifact exists to show.

## Delivery timing (from the run records)

| Routine | Records | Late | Median lag (min) | Worst lag (min) | Status disagreements |
|---|---|---|---|---|---|
| 19-earnings-reminder-daily | 4 | 0 | 25 | 28 | 0 |
| 02-asia-pre-market-reactions | 4 | 0 | 24 | 228 | 0 |
| 15-earnings-reaction-scanner | 3 | 1 | 13 | 136 | 0 |
| 26-agentic-pre-market-brief | 4 | 1 | 24 | 24 | 0 |
| 92a-preopen-catalyst-capture-0830 | 4 | 1 | 4 | 109 | 0 |
| 08-stock-screener-pre-market-gapper | 4 | 1 | 209 | 209 | 0 |
| 25-ntrt-gap-brief-daily | 4 | 2 | 21 | 157 | 0 |
| 26b-agentic-pre-market-brief-refresh-0920 | 4 | 1 | 9 | 68 | 0 |
| 17-us-stocks-in-play-open | 3 | 0 | 12 | 12 | 0 |
| 92b-preopen-catalyst-capture-0950 | 4 | 0 | 5 | 18 | 0 |
| 12-cross-asset-correlation-snapshot | 4 | 0 | 4 | 4 | 0 |
| 15b-earnings-reaction-settlement | 4 | 0 | 7 | 8 | 0 |
| 10-stock-screener-breadth-snapshot | 4 | 0 | 22 | 31 | 0 |
| 13-macro-calendar-midweek | 1 | 0 | 15 | 15 | 0 |
| 14-macro-calendar-week-ahead | 1 | 0 | 11 | 11 | 0 |
| 04-reversal-bullish-3:55 | 3 | 0 | 5 | 6 | 0 |
| 17-us-stocks-in-play | 3 | 0 | 22 | 23 | 0 |
| 15c-earnings-reaction-bell | 4 | 0 | 5 | 12 | 0 |
| 04b-reversal-bullish-settled | 3 | 0 | 7 | 8 | 0 |
| 16-unusual-options-flow-daily | 4 | 0 | 9 | 48 | 0 |
| 17b-us-stocks-in-play-settlement | 4 | 0 | 10 | 18 | 0 |
| 22-weekly-market-recap-preview | 1 | 0 | 33 | 33 | 0 |
| 09-stock-screener-daily-sweep-18:30 | 4 | 0 | 6 | 10 | 0 |
| 23-agentic-post-market-brief | 2 | 0 | 14 | 14 | 0 |

**What this table means.** `Late` counts runs the window check labelled late
(the platform stalled the fire past the slot's `late_after_min`). The lag is
the time from the scheduled fire to the push. A `Status disagreement` is a
run whose scan line and front matter claimed different states - a defect
of that run's artifact, not of this ledger. It does not mean the data was
wrong, only that the artifact described itself two ways.

## Published off schedule

| Date | Routine | Artifact |
|---|---|---|
| 2026-10-24 | 15-earnings-reaction-scanner | `earnings/2026-10-24-reactions.md` |
| 2026-10-25 | 12-cross-asset-correlation-snapshot | `cross-asset/2026-10-25.md` |
| 2026-10-25 | 26-agentic-pre-market-brief | `daily-briefs/2026-10-25-pre-market.md` |

An artifact on a day the schedule does not cover is not an error - a
routine can be re-run manually, and a holiday can shift a fire. It is
counted apart from the scheduled runs so the two are not confused.

## Expected but not present here

| Date | Routine | Fire |
|---|---|---|
| 2026-10-20 | 09-stock-screener-daily-sweep-18:30 | 18:30 |
| 2026-10-20 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-20 | 25-ntrt-gap-brief-daily | 08:45 |
| 2026-10-21 | 09-stock-screener-daily-sweep-18:30 | 18:30 |
| 2026-10-21 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-22 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-23 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-25 | 14-macro-calendar-week-ahead | 15:00 |
| 2026-10-26 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-27 | 15-earnings-reaction-scanner | 08:00 |
| 2026-10-27 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-28 | 15-earnings-reaction-scanner | 08:00 |
| 2026-10-28 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-29 | 07-stock-screener-focus-rvol-09:45 | 09:45 |
| 2026-10-29 | 08-stock-screener-pre-market-gapper | 08:34 |
| 2026-10-29 | 12-cross-asset-correlation-snapshot | 10:00 |
| 2026-10-30 | 07-stock-screener-focus-rvol-09:45 | 09:45 |
| 2026-10-30 | 08-stock-screener-pre-market-gapper | 08:34 |
| 2026-10-30 | 12-cross-asset-correlation-snapshot | 10:00 |
| 2026-10-30 | 15-earnings-reaction-scanner | 08:00 |
| 2026-10-30 | 17-us-stocks-in-play-open | 09:50 |
| 2026-10-30 | 26-agentic-pre-market-brief | 08:30 |
| 2026-11-02 | 17-us-stocks-in-play-open | 09:50 |
| 2026-11-03 | 17-us-stocks-in-play-open | 09:50 |
| 2026-11-04 | 17-us-stocks-in-play-open | 09:50 |
| 2026-11-27 | 92b-preopen-catalyst-capture-0950 | 09:50 |
| 2026-12-10 | 17-us-stocks-in-play | 15:50 |
| 2026-12-10 | 17b-us-stocks-in-play-settlement | 17:10 |
| 2026-12-11 | 09-stock-screener-daily-sweep-18:30 | 18:30 |
| 2026-12-11 | 17b-us-stocks-in-play-settlement | 17:10 |
| 2026-12-11 | 19-earnings-reminder-daily | 03:30 |
| 2026-12-11 | 25-ntrt-gap-brief-daily | 08:45 |
| 2026-12-22 | 08-stock-screener-pre-market-gapper | 08:34 |
| 2026-12-23 | 92b-preopen-catalyst-capture-0950 | 09:50 |
| 2026-12-24 | 17-us-stocks-in-play | 15:50 |
| 2026-12-24 | 17b-us-stocks-in-play-settlement | 17:10 |
| 2026-12-24 | 92b-preopen-catalyst-capture-0950 | 09:50 |
| 2026-12-30 | 05-eod-international-daily | 16:30 |
| 2026-12-31 | 23-agentic-post-market-brief | 22:30 |

## Every published artifact

| Date | Routine | State | Artifact | Names |
|---|---|---|---|---|
| 2026-09-28 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-09-28.md` | — |
| 2026-09-28 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-09-28/reversal-bullish-3_55.md` | — |
| 2026-09-28 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-09-28/focus-rvol-snapshot.md` | — |
| 2026-09-28 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-09-28/pre-market-gapper.md` | — |
| 2026-09-29 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-09-29.md` | — |
| 2026-09-29 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-09-29/reversal-bullish-3_55.md` | — |
| 2026-09-29 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-09-29/focus-rvol-snapshot.md` | — |
| 2026-09-29 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-09-29/pre-market-gapper.md` | — |
| 2026-09-30 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-09-30.md` | — |
| 2026-09-30 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-09-30/reversal-bullish-3_55.md` | — |
| 2026-09-30 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-09-30/focus-rvol-snapshot.md` | — |
| 2026-09-30 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-09-30/pre-market-gapper.md` | — |
| 2026-10-01 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-10-01.md` | — |
| 2026-10-01 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-01/reversal-bullish-3_55.md` | — |
| 2026-10-01 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-01/focus-rvol-snapshot.md` | — |
| 2026-10-01 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-10-01/pre-market-gapper.md` | — |
| 2026-10-02 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-10-02.md` | — |
| 2026-10-02 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-02/reversal-bullish-3_55.md` | — |
| 2026-10-02 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-02/focus-rvol-snapshot.md` | — |
| 2026-10-02 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-10-02/pre-market-gapper.md` | — |
| 2026-10-03 | 06-stock-screener-pattern-study-backlog | published_before_calendar | `daily-screens/2026-10-03/weekly-ipo.md` | — |
| 2026-10-05 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-05/reversal-bullish-3_55.md` | — |
| 2026-10-05 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-05/focus-rvol-snapshot.md` | — |
| 2026-10-05 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-10-05/pre-market-gapper.md` | — |
| 2026-10-06 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-10-06.md` | — |
| 2026-10-06 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-06/reversal-bullish-3_55.md` | — |
| 2026-10-06 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-06/focus-rvol-snapshot.md` | — |
| 2026-10-06 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-10-06/pre-market-gapper.md` | — |
| 2026-10-07 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-07/reversal-bullish-3_55.md` | — |
| 2026-10-07 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-07/focus-rvol-snapshot.md` | — |
| 2026-10-08 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-08/reversal-bullish-3_55.md` | — |
| 2026-10-08 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-08/focus-rvol-snapshot.md` | — |
| 2026-10-08 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-10-08/pre-market-gapper.md` | — |
| 2026-10-09 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-09/reversal-bullish-3_55.md` | — |
| 2026-10-12 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-12/reversal-bullish-3_55.md` | — |
| 2026-10-12 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-12/focus-rvol-snapshot.md` | — |
| 2026-10-13 | 17-us-stocks-in-play-open | published_before_calendar | `us-stocks-in-play/2026-10-13-open.md` | — |
| 2026-10-13 | 25-ntrt-gap-brief-daily | published_before_calendar | `ntrt/2026-10-13.md` | — |
| 2026-10-14 | 17-us-stocks-in-play | published_before_calendar | `us-stocks-in-play/2026-10-14.md` | — |
| 2026-10-14 | 19-earnings-reminder-daily | published_before_calendar | `earnings/2026-10-14-reminders.md` | — |
| 2026-10-15 | 17-us-stocks-in-play | published_before_calendar | `us-stocks-in-play/2026-10-15.md` | — |
| 2026-10-15 | 25-ntrt-gap-brief-daily | published_before_calendar | `ntrt/2026-10-15.md` | — |
| 2026-10-16 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-16/reversal-bullish-3_55.md` | — |
| 2026-10-16 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-16/focus-rvol-snapshot.md` | — |
| 2026-10-16 | 16-unusual-options-flow-daily | published_before_calendar | `options-flow/2026-10-16.md` | — |
| 2026-10-16 | 17-us-stocks-in-play | published_before_calendar | `us-stocks-in-play/2026-10-16.md` | — |
| 2026-10-18 | 14-macro-calendar-week-ahead | published_before_calendar | `macro-calendar/2026-10-18-week-ahead.md` | — |
| 2026-10-19 | 02-asia-pre-market-reactions | published_before_calendar | `asia-pre-market/2026-10-19.md` | — |
| 2026-10-19 | 04-reversal-bullish-3:55 | published_before_calendar | `daily-screens/2026-10-19/reversal-bullish-3_55.md` | — |
| 2026-10-19 | 07-stock-screener-focus-rvol-09:45 | published_before_calendar | `daily-screens/2026-10-19/focus-rvol-snapshot.md` | — |
| 2026-10-19 | 08-stock-screener-pre-market-gapper | published_before_calendar | `daily-screens/2026-10-19/pre-market-gapper.md` | — |
| 2026-10-19 | 09-stock-screener-daily-sweep-18:30 | published_before_calendar | `daily-screens/2026-10-19/daily-sweep.md` | — |
| 2026-10-19 | 16-unusual-options-flow-daily | published_before_calendar | `options-flow/2026-10-19.md` | — |
| 2026-10-19 | 17-us-stocks-in-play | published_before_calendar | `us-stocks-in-play/2026-10-19.md` | — |
| 2026-10-19 | 19-earnings-reminder-daily | published_before_calendar | `earnings/2026-10-19-reminders.md` | — |
| 2026-10-19 | 25-ntrt-gap-brief-daily | published_before_calendar | `ntrt/2026-10-19.md` | — |
| 2026-10-19 | 26-agentic-pre-market-brief | published_before_calendar | `daily-briefs/2026-10-19-pre-market.md` | — |
| 2026-10-20 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-20.md` | — |
| 2026-10-20 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-20/reversal-bullish-3_55.md` | — |
| 2026-10-20 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-20 | 05-eod-international-daily | before_onset | `None` | — |
| 2026-10-20 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-20/focus-rvol-snapshot.md` | — |
| 2026-10-20 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-20/pre-market-gapper.md` | — |
| 2026-10-20 | 10-stock-screener-breadth-snapshot | before_onset | `None` | — |
| 2026-10-20 | 12-cross-asset-correlation-snapshot | before_onset | `None` | — |
| 2026-10-20 | 15-earnings-reaction-scanner | before_onset | `None` | — |
| 2026-10-20 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-20 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-20 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-20.md` | — |
| 2026-10-20 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-20.md` | — |
| 2026-10-20 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-20 | 19-earnings-reminder-daily | published | `earnings/2026-10-20-reminders.md` | — |
| 2026-10-20 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-20.csv` | 5714 |
| 2026-10-20 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-20-post-market.md` | — |
| 2026-10-20 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-20-pre-market.md` | — |
| 2026-10-20 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-20 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-20 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-21 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-21.md` | — |
| 2026-10-21 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-21/reversal-bullish-3_55.md` | — |
| 2026-10-21 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-21 | 05-eod-international-daily | before_onset | `None` | — |
| 2026-10-21 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-21/focus-rvol-snapshot.md` | — |
| 2026-10-21 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-21/pre-market-gapper.md` | — |
| 2026-10-21 | 10-stock-screener-breadth-snapshot | before_onset | `None` | — |
| 2026-10-21 | 12-cross-asset-correlation-snapshot | before_onset | `None` | — |
| 2026-10-21 | 13-macro-calendar-midweek | published | `macro-calendar/2026-10-21-midweek.md` | — |
| 2026-10-21 | 15-earnings-reaction-scanner | before_onset | `None` | — |
| 2026-10-21 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-21 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-21 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-21.md` | — |
| 2026-10-21 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-21.md` | — |
| 2026-10-21 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-21 | 19-earnings-reminder-daily | published | `earnings/2026-10-21-reminders.md` | — |
| 2026-10-21 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-21.csv` | 5714 |
| 2026-10-21 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-21-post-market.md` | — |
| 2026-10-21 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-21.md` | — |
| 2026-10-21 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-21-pre-market.md` | — |
| 2026-10-21 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-21 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-21 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-22 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-22.md` | — |
| 2026-10-22 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-22/reversal-bullish-3_55.md` | — |
| 2026-10-22 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-22 | 05-eod-international-daily | before_onset | `None` | — |
| 2026-10-22 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-22/focus-rvol-snapshot.md` | — |
| 2026-10-22 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-22/pre-market-gapper.md` | — |
| 2026-10-22 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-22/daily-sweep.md` | — |
| 2026-10-22 | 10-stock-screener-breadth-snapshot | before_onset | `None` | — |
| 2026-10-22 | 12-cross-asset-correlation-snapshot | before_onset | `None` | — |
| 2026-10-22 | 15-earnings-reaction-scanner | before_onset | `None` | — |
| 2026-10-22 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-22 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-22 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-22.md` | — |
| 2026-10-22 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-22.md` | — |
| 2026-10-22 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-22 | 19-earnings-reminder-daily | published | `earnings/2026-10-22-reminders.md` | — |
| 2026-10-22 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-22.csv` | 5718 |
| 2026-10-22 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-22-post-market.md` | — |
| 2026-10-22 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-22.md` | — |
| 2026-10-22 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-22-pre-market.md` | — |
| 2026-10-22 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-22 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-22 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-23 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-23.md` | — |
| 2026-10-23 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-23/reversal-bullish-3_55.md` | — |
| 2026-10-23 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-23 | 05-eod-international-daily | before_onset | `None` | — |
| 2026-10-23 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-23/focus-rvol-snapshot.md` | — |
| 2026-10-23 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-23/pre-market-gapper.md` | — |
| 2026-10-23 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-23/daily-sweep.md` | — |
| 2026-10-23 | 10-stock-screener-breadth-snapshot | before_onset | `None` | — |
| 2026-10-23 | 12-cross-asset-correlation-snapshot | before_onset | `None` | — |
| 2026-10-23 | 15-earnings-reaction-scanner | before_onset | `None` | — |
| 2026-10-23 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-23 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-23 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-23.md` | — |
| 2026-10-23 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-23.md` | — |
| 2026-10-23 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-23 | 19-earnings-reminder-daily | published | `earnings/2026-10-23-reminders.md` | — |
| 2026-10-23 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-23.csv` | 5718 |
| 2026-10-23 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-23-post-market.md` | — |
| 2026-10-23 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-23-session.md` | — |
| 2026-10-23 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-23.md` | — |
| 2026-10-23 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-23-pre-market.md` | — |
| 2026-10-23 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-23 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-23 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-24 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-10-24/weekly-ipo.md` | — |
| 2026-10-24 | 15-earnings-reaction-scanner | published_off_schedule | `earnings/2026-10-24-reactions.md` | — |
| 2026-10-25 | 01-weekly-mcp-health-check | before_onset | `None` | — |
| 2026-10-25 | 12-cross-asset-correlation-snapshot | published_off_schedule | `cross-asset/2026-10-25.md` | — |
| 2026-10-25 | 22-weekly-market-recap-preview | before_onset | `None` | — |
| 2026-10-25 | 26-agentic-pre-market-brief | published_off_schedule | `daily-briefs/2026-10-25-pre-market.md` | — |
| 2026-10-26 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-26.md` | — |
| 2026-10-26 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-26/reversal-bullish-3_55.md` | — |
| 2026-10-26 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-26 | 05-eod-international-daily | published | `international-eod/2026-10-26/summary.md` | — |
| 2026-10-26 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-26/focus-rvol-snapshot.md` | — |
| 2026-10-26 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-26/pre-market-gapper.md` | — |
| 2026-10-26 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-26/daily-sweep.md` | — |
| 2026-10-26 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-10-26/breadth-snapshot.md` | — |
| 2026-10-26 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-10-26.md` | — |
| 2026-10-26 | 15-earnings-reaction-scanner | published | `earnings/2026-10-26-reactions.md` | — |
| 2026-10-26 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-26 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-26 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-26.md` | — |
| 2026-10-26 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-26.md` | — |
| 2026-10-26 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-26 | 19-earnings-reminder-daily | published | `earnings/2026-10-26-reminders.md` | — |
| 2026-10-26 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-26.csv` | 5716 |
| 2026-10-26 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-26-post-market.md` | — |
| 2026-10-26 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-26.md` | — |
| 2026-10-26 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-26-pre-market.md` | — |
| 2026-10-26 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-26 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-26 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-27 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-27.md` | — |
| 2026-10-27 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-27/reversal-bullish-3_55.md` | — |
| 2026-10-27 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-27 | 05-eod-international-daily | published | `international-eod/2026-10-27/summary.md` | — |
| 2026-10-27 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-27/focus-rvol-snapshot.md` | — |
| 2026-10-27 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-27/pre-market-gapper.md` | — |
| 2026-10-27 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-27/daily-sweep.md` | — |
| 2026-10-27 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-10-27/breadth-snapshot.md` | — |
| 2026-10-27 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-10-27.md` | — |
| 2026-10-27 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-27 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-27 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-27.md` | — |
| 2026-10-27 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-27.md` | — |
| 2026-10-27 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-27 | 19-earnings-reminder-daily | published | `earnings/2026-10-27-reminders.md` | — |
| 2026-10-27 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-27.csv` | 5716 |
| 2026-10-27 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-27-post-market.md` | — |
| 2026-10-27 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-27.md` | — |
| 2026-10-27 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-27-pre-market.md` | — |
| 2026-10-27 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-27 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-27 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-28 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-28.md` | — |
| 2026-10-28 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-28/reversal-bullish-3_55.md` | — |
| 2026-10-28 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-28 | 05-eod-international-daily | published | `international-eod/2026-10-28/summary.md` | — |
| 2026-10-28 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-10-28/focus-rvol-snapshot.md` | — |
| 2026-10-28 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-10-28/pre-market-gapper.md` | — |
| 2026-10-28 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-28/daily-sweep.md` | — |
| 2026-10-28 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-10-28/breadth-snapshot.md` | — |
| 2026-10-28 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-10-28.md` | — |
| 2026-10-28 | 13-macro-calendar-midweek | published | `macro-calendar/2026-10-28-midweek.md` | — |
| 2026-10-28 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-28 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-28 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-28.md` | — |
| 2026-10-28 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-28.md` | — |
| 2026-10-28 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-28 | 19-earnings-reminder-daily | published | `earnings/2026-10-28-reminders.md` | — |
| 2026-10-28 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-28.csv` | 4899 |
| 2026-10-28 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-28-post-market.md` | — |
| 2026-10-28 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-28.md` | — |
| 2026-10-28 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-28-pre-market.md` | — |
| 2026-10-28 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-28 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-28 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-29 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-29.md` | — |
| 2026-10-29 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-29/reversal-bullish-3_55.md` | — |
| 2026-10-29 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-29 | 05-eod-international-daily | published | `international-eod/2026-10-29/summary.md` | — |
| 2026-10-29 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-29/daily-sweep.md` | — |
| 2026-10-29 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-10-29/breadth-snapshot.md` | — |
| 2026-10-29 | 15-earnings-reaction-scanner | published | `earnings/2026-10-29-reactions.md` | — |
| 2026-10-29 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-29 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-29 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-29.md` | — |
| 2026-10-29 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-29.md` | — |
| 2026-10-29 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-10-29-pre-open.md` | — |
| 2026-10-29 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-29 | 19-earnings-reminder-daily | published | `earnings/2026-10-29-reminders.md` | — |
| 2026-10-29 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-29.csv` | 4899 |
| 2026-10-29 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-29-post-market.md` | — |
| 2026-10-29 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-29.md` | — |
| 2026-10-29 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-10-29-pre-market.md` | — |
| 2026-10-29 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-29 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-29 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-30 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-10-30.md` | — |
| 2026-10-30 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-10-30/reversal-bullish-3_55.md` | — |
| 2026-10-30 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-10-30 | 05-eod-international-daily | published | `international-eod/2026-10-30/summary.md` | — |
| 2026-10-30 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-10-30/daily-sweep.md` | — |
| 2026-10-30 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-10-30/breadth-snapshot.md` | — |
| 2026-10-30 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-10-30 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-10-30 | 16-unusual-options-flow-daily | published | `options-flow/2026-10-30.md` | — |
| 2026-10-30 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-10-30.md` | — |
| 2026-10-30 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-10-30 | 19-earnings-reminder-daily | published | `earnings/2026-10-30-reminders.md` | — |
| 2026-10-30 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-10-30.csv` | 4898 |
| 2026-10-30 | 23-agentic-post-market-brief | published | `daily-briefs/2026-10-30-post-market.md` | — |
| 2026-10-30 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-10-30.md` | — |
| 2026-10-30 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-10-30 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-10-30 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-10-31 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-10-31/weekly-ipo.md` | — |
| 2026-11-01 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W44.md` | — |
| 2026-11-01 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-11-01-week-ahead.md` | — |
| 2026-11-01 | 22-weekly-market-recap-preview | published | `weekly/2026-11-01-preview.md` | — |
| 2026-11-02 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-02.md` | — |
| 2026-11-02 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-02/reversal-bullish-3_55.md` | — |
| 2026-11-02 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-02 | 05-eod-international-daily | published | `international-eod/2026-11-02/summary.md` | — |
| 2026-11-02 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-02/focus-rvol-snapshot.md` | — |
| 2026-11-02 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-02/pre-market-gapper.md` | — |
| 2026-11-02 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-02/daily-sweep.md` | — |
| 2026-11-02 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-02/breadth-snapshot.md` | — |
| 2026-11-02 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-02.md` | — |
| 2026-11-02 | 15-earnings-reaction-scanner | published | `earnings/2026-11-02-reactions.md` | — |
| 2026-11-02 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-02 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-02 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-02.md` | — |
| 2026-11-02 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-02.md` | — |
| 2026-11-02 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-02 | 19-earnings-reminder-daily | published | `earnings/2026-11-02-reminders.md` | — |
| 2026-11-02 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-02.csv` | 4899 |
| 2026-11-02 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-02-post-market.md` | — |
| 2026-11-02 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-02.md` | — |
| 2026-11-02 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-02-pre-market.md` | — |
| 2026-11-02 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-11-02 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-11-02 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-11-03 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-03.md` | — |
| 2026-11-03 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-03/reversal-bullish-3_55.md` | — |
| 2026-11-03 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-03 | 05-eod-international-daily | published | `international-eod/2026-11-03/summary.md` | — |
| 2026-11-03 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-03/focus-rvol-snapshot.md` | — |
| 2026-11-03 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-03/pre-market-gapper.md` | — |
| 2026-11-03 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-03/daily-sweep.md` | — |
| 2026-11-03 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-03/breadth-snapshot.md` | — |
| 2026-11-03 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-03.md` | — |
| 2026-11-03 | 15-earnings-reaction-scanner | published | `earnings/2026-11-03-reactions.md` | — |
| 2026-11-03 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-03 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-03 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-03.md` | — |
| 2026-11-03 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-03.md` | — |
| 2026-11-03 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-03 | 19-earnings-reminder-daily | published | `earnings/2026-11-03-reminders.md` | — |
| 2026-11-03 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-03.csv` | 4896 |
| 2026-11-03 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-03-post-market.md` | — |
| 2026-11-03 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-03.md` | — |
| 2026-11-03 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-03-pre-market.md` | — |
| 2026-11-03 | 26b-agentic-pre-market-brief-refresh-0920 | before_onset | `None` | — |
| 2026-11-03 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-11-03 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-11-04 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-04.md` | — |
| 2026-11-04 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-04/reversal-bullish-3_55.md` | — |
| 2026-11-04 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-04 | 05-eod-international-daily | published | `international-eod/2026-11-04/summary.md` | — |
| 2026-11-04 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-04/focus-rvol-snapshot.md` | — |
| 2026-11-04 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-04/pre-market-gapper.md` | — |
| 2026-11-04 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-04/daily-sweep.md` | — |
| 2026-11-04 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-04/breadth-snapshot.md` | — |
| 2026-11-04 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-04.md` | — |
| 2026-11-04 | 13-macro-calendar-midweek | published | `macro-calendar/2026-11-04-midweek.md` | — |
| 2026-11-04 | 15-earnings-reaction-scanner | published | `earnings/2026-11-04-reactions.md` | — |
| 2026-11-04 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-04 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-04 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-04.md` | — |
| 2026-11-04 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-04.md` | — |
| 2026-11-04 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-04 | 19-earnings-reminder-daily | published | `earnings/2026-11-04-reminders.md` | — |
| 2026-11-04 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-04.csv` | 4895 |
| 2026-11-04 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-04-post-market.md` | — |
| 2026-11-04 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-04.md` | — |
| 2026-11-04 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-04-pre-market.md` | — |
| 2026-11-04 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-04-pre-market-refresh.md` | — |
| 2026-11-04 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-11-04 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-11-05 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-05.md` | — |
| 2026-11-05 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-05/reversal-bullish-3_55.md` | — |
| 2026-11-05 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-05 | 05-eod-international-daily | published | `international-eod/2026-11-05/summary.md` | — |
| 2026-11-05 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-05/focus-rvol-snapshot.md` | — |
| 2026-11-05 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-05/pre-market-gapper.md` | — |
| 2026-11-05 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-05/daily-sweep.md` | — |
| 2026-11-05 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-05/breadth-snapshot.md` | — |
| 2026-11-05 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-05.md` | — |
| 2026-11-05 | 15-earnings-reaction-scanner | published | `earnings/2026-11-05-reactions.md` | — |
| 2026-11-05 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-05 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-05 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-05.md` | — |
| 2026-11-05 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-05.md` | — |
| 2026-11-05 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-05-open.md` | — |
| 2026-11-05 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-05 | 19-earnings-reminder-daily | published | `earnings/2026-11-05-reminders.md` | — |
| 2026-11-05 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-05.csv` | 4896 |
| 2026-11-05 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-05-post-market.md` | — |
| 2026-11-05 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-05.md` | — |
| 2026-11-05 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-05-pre-market.md` | — |
| 2026-11-05 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-05-pre-market-refresh.md` | — |
| 2026-11-05 | 92a-preopen-catalyst-capture-0830 | before_onset | `None` | — |
| 2026-11-05 | 92b-preopen-catalyst-capture-0950 | before_onset | `None` | — |
| 2026-11-06 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-06.md` | — |
| 2026-11-06 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-06/reversal-bullish-3_55.md` | — |
| 2026-11-06 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-06 | 05-eod-international-daily | published | `international-eod/2026-11-06/summary.md` | — |
| 2026-11-06 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-06/focus-rvol-snapshot.md` | — |
| 2026-11-06 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-06/pre-market-gapper.md` | — |
| 2026-11-06 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-06/daily-sweep.md` | — |
| 2026-11-06 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-06/breadth-snapshot.md` | — |
| 2026-11-06 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-06.md` | — |
| 2026-11-06 | 15-earnings-reaction-scanner | published | `earnings/2026-11-06-reactions.md` | — |
| 2026-11-06 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-06 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-06 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-06.md` | — |
| 2026-11-06 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-06.md` | — |
| 2026-11-06 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-06-open.md` | — |
| 2026-11-06 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-06 | 19-earnings-reminder-daily | published | `earnings/2026-11-06-reminders.md` | — |
| 2026-11-06 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-06.csv` | 4892 |
| 2026-11-06 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-06-post-market.md` | — |
| 2026-11-06 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-06.md` | — |
| 2026-11-06 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-06-pre-market.md` | — |
| 2026-11-06 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-06-pre-market-refresh.md` | — |
| 2026-11-06 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-06-0830.md` | — |
| 2026-11-06 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-06-0950.md` | — |
| 2026-11-07 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-11-07/weekly-ipo.md` | — |
| 2026-11-08 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W45.md` | — |
| 2026-11-08 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-11-08-week-ahead.md` | — |
| 2026-11-08 | 22-weekly-market-recap-preview | published | `weekly/2026-11-08-preview.md` | — |
| 2026-11-09 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-09.md` | — |
| 2026-11-09 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-09/reversal-bullish-3_55.md` | — |
| 2026-11-09 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-09 | 05-eod-international-daily | published | `international-eod/2026-11-09/summary.md` | — |
| 2026-11-09 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-09/focus-rvol-snapshot.md` | — |
| 2026-11-09 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-09/pre-market-gapper.md` | — |
| 2026-11-09 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-09/daily-sweep.md` | — |
| 2026-11-09 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-09/breadth-snapshot.md` | — |
| 2026-11-09 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-09.md` | — |
| 2026-11-09 | 15-earnings-reaction-scanner | published | `earnings/2026-11-09-reactions.md` | — |
| 2026-11-09 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-09 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-09 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-09.md` | — |
| 2026-11-09 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-09.md` | — |
| 2026-11-09 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-09-open.md` | — |
| 2026-11-09 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-09 | 19-earnings-reminder-daily | published | `earnings/2026-11-09-reminders.md` | — |
| 2026-11-09 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-09.csv` | 4895 |
| 2026-11-09 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-09-post-market.md` | — |
| 2026-11-09 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-09.md` | — |
| 2026-11-09 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-09-pre-market.md` | — |
| 2026-11-09 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-09-pre-market-refresh.md` | — |
| 2026-11-09 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-09-0830.md` | — |
| 2026-11-09 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-09-0950.md` | — |
| 2026-11-10 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-10.md` | — |
| 2026-11-10 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-10/reversal-bullish-3_55.md` | — |
| 2026-11-10 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-10 | 05-eod-international-daily | published | `international-eod/2026-11-10/summary.md` | — |
| 2026-11-10 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-10/focus-rvol-snapshot.md` | — |
| 2026-11-10 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-10/pre-market-gapper.md` | — |
| 2026-11-10 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-10/daily-sweep.md` | — |
| 2026-11-10 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-10/breadth-snapshot.md` | — |
| 2026-11-10 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-10.md` | — |
| 2026-11-10 | 15-earnings-reaction-scanner | published | `earnings/2026-11-10-reactions.md` | — |
| 2026-11-10 | 15b-earnings-reaction-settlement | before_onset | `None` | — |
| 2026-11-10 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-10 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-10.md` | — |
| 2026-11-10 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-10.md` | — |
| 2026-11-10 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-10-open.md` | — |
| 2026-11-10 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-10 | 19-earnings-reminder-daily | published | `earnings/2026-11-10-reminders.md` | — |
| 2026-11-10 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-10.csv` | 4893 |
| 2026-11-10 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-10-post-market.md` | — |
| 2026-11-10 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-10.md` | — |
| 2026-11-10 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-10-pre-market.md` | — |
| 2026-11-10 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-10-pre-market-refresh.md` | — |
| 2026-11-10 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-10-0830.md` | — |
| 2026-11-10 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-10-0950.md` | — |
| 2026-11-11 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-11.md` | — |
| 2026-11-11 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-11/reversal-bullish-3_55.md` | — |
| 2026-11-11 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-11 | 05-eod-international-daily | published | `international-eod/2026-11-11/summary.md` | — |
| 2026-11-11 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-11/focus-rvol-snapshot.md` | — |
| 2026-11-11 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-11/pre-market-gapper.md` | — |
| 2026-11-11 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-11/daily-sweep.md` | — |
| 2026-11-11 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-11/breadth-snapshot.md` | — |
| 2026-11-11 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-11.md` | — |
| 2026-11-11 | 13-macro-calendar-midweek | published | `macro-calendar/2026-11-11-midweek.md` | — |
| 2026-11-11 | 15-earnings-reaction-scanner | published | `earnings/2026-11-11-reactions.md` | — |
| 2026-11-11 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-11-reactions-settled.md` | — |
| 2026-11-11 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-11 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-11.md` | — |
| 2026-11-11 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-11.md` | — |
| 2026-11-11 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-11-open.md` | — |
| 2026-11-11 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-11 | 19-earnings-reminder-daily | published | `earnings/2026-11-11-reminders.md` | — |
| 2026-11-11 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-11.csv` | 4891 |
| 2026-11-11 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-11-post-market.md` | — |
| 2026-11-11 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-11.md` | — |
| 2026-11-11 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-11-pre-market.md` | — |
| 2026-11-11 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-11-pre-market-refresh.md` | — |
| 2026-11-11 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-11-0830.md` | — |
| 2026-11-11 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-11-0950.md` | — |
| 2026-11-12 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-12.md` | — |
| 2026-11-12 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-12/reversal-bullish-3_55.md` | — |
| 2026-11-12 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-12 | 05-eod-international-daily | published | `international-eod/2026-11-12/summary.md` | — |
| 2026-11-12 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-12/focus-rvol-snapshot.md` | — |
| 2026-11-12 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-12/pre-market-gapper.md` | — |
| 2026-11-12 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-12/daily-sweep.md` | — |
| 2026-11-12 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-12/breadth-snapshot.md` | — |
| 2026-11-12 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-12.md` | — |
| 2026-11-12 | 15-earnings-reaction-scanner | published | `earnings/2026-11-12-reactions.md` | — |
| 2026-11-12 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-12-reactions-settled.md` | — |
| 2026-11-12 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-12 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-12.md` | — |
| 2026-11-12 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-12.md` | — |
| 2026-11-12 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-12-open.md` | — |
| 2026-11-12 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-12 | 19-earnings-reminder-daily | published | `earnings/2026-11-12-reminders.md` | — |
| 2026-11-12 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-12.csv` | 4893 |
| 2026-11-12 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-12-post-market.md` | — |
| 2026-11-12 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-12.md` | — |
| 2026-11-12 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-12-pre-market.md` | — |
| 2026-11-12 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-12-pre-market-refresh.md` | — |
| 2026-11-12 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-12-0830.md` | — |
| 2026-11-12 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-12-0950.md` | — |
| 2026-11-13 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-13.md` | — |
| 2026-11-13 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-13/reversal-bullish-3_55.md` | — |
| 2026-11-13 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-13 | 05-eod-international-daily | published | `international-eod/2026-11-13/summary.md` | — |
| 2026-11-13 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-13/focus-rvol-snapshot.md` | — |
| 2026-11-13 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-13/pre-market-gapper.md` | — |
| 2026-11-13 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-13/daily-sweep.md` | — |
| 2026-11-13 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-13/breadth-snapshot.md` | — |
| 2026-11-13 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-13.md` | — |
| 2026-11-13 | 15-earnings-reaction-scanner | published | `earnings/2026-11-13-reactions.md` | — |
| 2026-11-13 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-13-reactions-settled.md` | — |
| 2026-11-13 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-13 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-13.md` | — |
| 2026-11-13 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-13.md` | — |
| 2026-11-13 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-13-open.md` | — |
| 2026-11-13 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-13 | 19-earnings-reminder-daily | published | `earnings/2026-11-13-reminders.md` | — |
| 2026-11-13 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-13.csv` | 4890 |
| 2026-11-13 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-13-post-market.md` | — |
| 2026-11-13 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-13.md` | — |
| 2026-11-13 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-13-pre-market.md` | — |
| 2026-11-13 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-13-pre-market-refresh.md` | — |
| 2026-11-13 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-13-0830.md` | — |
| 2026-11-13 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-13-0950.md` | — |
| 2026-11-14 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-11-14/weekly-ipo.md` | — |
| 2026-11-15 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W46.md` | — |
| 2026-11-15 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-11-15-week-ahead.md` | — |
| 2026-11-15 | 22-weekly-market-recap-preview | published | `weekly/2026-11-15-preview.md` | — |
| 2026-11-16 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-16.md` | — |
| 2026-11-16 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-16/reversal-bullish-3_55.md` | — |
| 2026-11-16 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-16 | 05-eod-international-daily | published | `international-eod/2026-11-16/summary.md` | — |
| 2026-11-16 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-16/focus-rvol-snapshot.md` | — |
| 2026-11-16 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-16/pre-market-gapper.md` | — |
| 2026-11-16 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-16/daily-sweep.md` | — |
| 2026-11-16 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-16/breadth-snapshot.md` | — |
| 2026-11-16 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-16.md` | — |
| 2026-11-16 | 15-earnings-reaction-scanner | published | `earnings/2026-11-16-reactions.md` | — |
| 2026-11-16 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-16-reactions-settled.md` | — |
| 2026-11-16 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-16 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-16.md` | — |
| 2026-11-16 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-16.md` | — |
| 2026-11-16 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-16-open.md` | — |
| 2026-11-16 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-16 | 19-earnings-reminder-daily | published | `earnings/2026-11-16-reminders.md` | — |
| 2026-11-16 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-16.csv` | 4890 |
| 2026-11-16 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-16-post-market.md` | — |
| 2026-11-16 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-16.md` | — |
| 2026-11-16 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-16-pre-market.md` | — |
| 2026-11-16 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-16-pre-market-refresh.md` | — |
| 2026-11-16 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-16-0830.md` | — |
| 2026-11-16 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-16-0950.md` | — |
| 2026-11-17 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-17.md` | — |
| 2026-11-17 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-17/reversal-bullish-3_55.md` | — |
| 2026-11-17 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-17 | 05-eod-international-daily | published | `international-eod/2026-11-17/summary.md` | — |
| 2026-11-17 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-17/focus-rvol-snapshot.md` | — |
| 2026-11-17 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-17/pre-market-gapper.md` | — |
| 2026-11-17 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-17/daily-sweep.md` | — |
| 2026-11-17 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-17/breadth-snapshot.md` | — |
| 2026-11-17 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-17.md` | — |
| 2026-11-17 | 15-earnings-reaction-scanner | published | `earnings/2026-11-17-reactions.md` | — |
| 2026-11-17 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-17-reactions-settled.md` | — |
| 2026-11-17 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-17 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-17.md` | — |
| 2026-11-17 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-17.md` | — |
| 2026-11-17 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-17-open.md` | — |
| 2026-11-17 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-17 | 19-earnings-reminder-daily | published | `earnings/2026-11-17-reminders.md` | — |
| 2026-11-17 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-17.csv` | 4887 |
| 2026-11-17 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-17-post-market.md` | — |
| 2026-11-17 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-17.md` | — |
| 2026-11-17 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-17-pre-market.md` | — |
| 2026-11-17 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-17-pre-market-refresh.md` | — |
| 2026-11-17 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-17-0830.md` | — |
| 2026-11-17 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-17-0950.md` | — |
| 2026-11-18 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-18.md` | — |
| 2026-11-18 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-18/reversal-bullish-3_55.md` | — |
| 2026-11-18 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-18 | 05-eod-international-daily | published | `international-eod/2026-11-18/summary.md` | — |
| 2026-11-18 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-18/focus-rvol-snapshot.md` | — |
| 2026-11-18 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-18/pre-market-gapper.md` | — |
| 2026-11-18 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-18/daily-sweep.md` | — |
| 2026-11-18 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-18/breadth-snapshot.md` | — |
| 2026-11-18 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-18.md` | — |
| 2026-11-18 | 13-macro-calendar-midweek | published | `macro-calendar/2026-11-18-midweek.md` | — |
| 2026-11-18 | 15-earnings-reaction-scanner | published | `earnings/2026-11-18-reactions.md` | — |
| 2026-11-18 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-18-reactions-settled.md` | — |
| 2026-11-18 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-18 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-18.md` | — |
| 2026-11-18 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-18.md` | — |
| 2026-11-18 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-18-open.md` | — |
| 2026-11-18 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-18 | 19-earnings-reminder-daily | published | `earnings/2026-11-18-reminders.md` | — |
| 2026-11-18 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-18.csv` | 4887 |
| 2026-11-18 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-18-post-market.md` | — |
| 2026-11-18 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-18.md` | — |
| 2026-11-18 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-18-pre-market.md` | — |
| 2026-11-18 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-18-pre-market-refresh.md` | — |
| 2026-11-18 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-18-0830.md` | — |
| 2026-11-18 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-18-0950.md` | — |
| 2026-11-19 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-19.md` | — |
| 2026-11-19 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-19/reversal-bullish-3_55.md` | — |
| 2026-11-19 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-19 | 05-eod-international-daily | published | `international-eod/2026-11-19/summary.md` | — |
| 2026-11-19 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-19/focus-rvol-snapshot.md` | — |
| 2026-11-19 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-19/pre-market-gapper.md` | — |
| 2026-11-19 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-19/daily-sweep.md` | — |
| 2026-11-19 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-19/breadth-snapshot.md` | — |
| 2026-11-19 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-19.md` | — |
| 2026-11-19 | 15-earnings-reaction-scanner | published | `earnings/2026-11-19-reactions.md` | — |
| 2026-11-19 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-19-reactions-settled.md` | — |
| 2026-11-19 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-19 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-19.md` | — |
| 2026-11-19 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-19.md` | — |
| 2026-11-19 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-19-open.md` | — |
| 2026-11-19 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-19 | 19-earnings-reminder-daily | published | `earnings/2026-11-19-reminders.md` | — |
| 2026-11-19 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-19.csv` | 4884 |
| 2026-11-19 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-19-post-market.md` | — |
| 2026-11-19 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-19.md` | — |
| 2026-11-19 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-19-pre-market.md` | — |
| 2026-11-19 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-19-pre-market-refresh.md` | — |
| 2026-11-19 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-19-0830.md` | — |
| 2026-11-19 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-19-0950.md` | — |
| 2026-11-20 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-20.md` | — |
| 2026-11-20 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-20/reversal-bullish-3_55.md` | — |
| 2026-11-20 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-20 | 05-eod-international-daily | published | `international-eod/2026-11-20/summary.md` | — |
| 2026-11-20 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-20/focus-rvol-snapshot.md` | — |
| 2026-11-20 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-20/pre-market-gapper.md` | — |
| 2026-11-20 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-20/daily-sweep.md` | — |
| 2026-11-20 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-20/breadth-snapshot.md` | — |
| 2026-11-20 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-20.md` | — |
| 2026-11-20 | 15-earnings-reaction-scanner | published | `earnings/2026-11-20-reactions.md` | — |
| 2026-11-20 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-20-reactions-settled.md` | — |
| 2026-11-20 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-20 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-20.md` | — |
| 2026-11-20 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-20.md` | — |
| 2026-11-20 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-20-open.md` | — |
| 2026-11-20 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-20 | 19-earnings-reminder-daily | published | `earnings/2026-11-20-reminders.md` | — |
| 2026-11-20 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-20.csv` | 4881 |
| 2026-11-20 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-20-post-market.md` | — |
| 2026-11-20 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-20.md` | — |
| 2026-11-20 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-20-pre-market.md` | — |
| 2026-11-20 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-20-pre-market-refresh.md` | — |
| 2026-11-20 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-20-0830.md` | — |
| 2026-11-20 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-20-0950.md` | — |
| 2026-11-21 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-11-21/weekly-ipo.md` | — |
| 2026-11-22 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W47.md` | — |
| 2026-11-22 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-11-22-week-ahead.md` | — |
| 2026-11-22 | 22-weekly-market-recap-preview | published | `weekly/2026-11-22-preview.md` | — |
| 2026-11-23 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-23.md` | — |
| 2026-11-23 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-23/reversal-bullish-3_55.md` | — |
| 2026-11-23 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-23 | 05-eod-international-daily | published | `international-eod/2026-11-23/summary.md` | — |
| 2026-11-23 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-23/focus-rvol-snapshot.md` | — |
| 2026-11-23 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-23/pre-market-gapper.md` | — |
| 2026-11-23 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-23/daily-sweep.md` | — |
| 2026-11-23 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-23/breadth-snapshot.md` | — |
| 2026-11-23 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-23.md` | — |
| 2026-11-23 | 15-earnings-reaction-scanner | published | `earnings/2026-11-23-reactions.md` | — |
| 2026-11-23 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-23-reactions-settled.md` | — |
| 2026-11-23 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-23 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-23.md` | — |
| 2026-11-23 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-23.md` | — |
| 2026-11-23 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-23-open.md` | — |
| 2026-11-23 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-23 | 19-earnings-reminder-daily | published | `earnings/2026-11-23-reminders.md` | — |
| 2026-11-23 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-23.csv` | 4882 |
| 2026-11-23 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-23-post-market.md` | — |
| 2026-11-23 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-23.md` | — |
| 2026-11-23 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-23-pre-market.md` | — |
| 2026-11-23 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-23-pre-market-refresh.md` | — |
| 2026-11-23 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-23-0830.md` | — |
| 2026-11-23 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-23-0950.md` | — |
| 2026-11-24 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-24.md` | — |
| 2026-11-24 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-24/reversal-bullish-3_55.md` | — |
| 2026-11-24 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-24 | 05-eod-international-daily | published | `international-eod/2026-11-24/summary.md` | — |
| 2026-11-24 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-24/focus-rvol-snapshot.md` | — |
| 2026-11-24 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-24/pre-market-gapper.md` | — |
| 2026-11-24 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-24/daily-sweep.md` | — |
| 2026-11-24 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-24/breadth-snapshot.md` | — |
| 2026-11-24 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-24.md` | — |
| 2026-11-24 | 15-earnings-reaction-scanner | published | `earnings/2026-11-24-reactions.md` | — |
| 2026-11-24 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-24-reactions-settled.md` | — |
| 2026-11-24 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-24 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-24.md` | — |
| 2026-11-24 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-24.md` | — |
| 2026-11-24 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-24-open.md` | — |
| 2026-11-24 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-24 | 19-earnings-reminder-daily | published | `earnings/2026-11-24-reminders.md` | — |
| 2026-11-24 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-24.csv` | 4878 |
| 2026-11-24 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-24-post-market.md` | — |
| 2026-11-24 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-24.md` | — |
| 2026-11-24 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-24-pre-market.md` | — |
| 2026-11-24 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-24-pre-market-refresh.md` | — |
| 2026-11-24 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-24-0830.md` | — |
| 2026-11-24 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-24-0950.md` | — |
| 2026-11-25 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-25.md` | — |
| 2026-11-25 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-25/reversal-bullish-3_55.md` | — |
| 2026-11-25 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-25 | 05-eod-international-daily | published | `international-eod/2026-11-25/summary.md` | — |
| 2026-11-25 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-25/focus-rvol-snapshot.md` | — |
| 2026-11-25 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-25/pre-market-gapper.md` | — |
| 2026-11-25 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-25/daily-sweep.md` | — |
| 2026-11-25 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-25/breadth-snapshot.md` | — |
| 2026-11-25 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-25.md` | — |
| 2026-11-25 | 13-macro-calendar-midweek | published | `macro-calendar/2026-11-25-midweek.md` | — |
| 2026-11-25 | 15-earnings-reaction-scanner | published | `earnings/2026-11-25-reactions.md` | — |
| 2026-11-25 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-25-reactions-settled.md` | — |
| 2026-11-25 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-25 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-25.md` | — |
| 2026-11-25 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-25.md` | — |
| 2026-11-25 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-25-open.md` | — |
| 2026-11-25 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-25 | 19-earnings-reminder-daily | published | `earnings/2026-11-25-reminders.md` | — |
| 2026-11-25 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-25.csv` | 4902 |
| 2026-11-25 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-25-post-market.md` | — |
| 2026-11-25 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-25.md` | — |
| 2026-11-25 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-25-pre-market.md` | — |
| 2026-11-25 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-25-pre-market-refresh.md` | — |
| 2026-11-25 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-25-0830.md` | — |
| 2026-11-25 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-25-0950.md` | — |
| 2026-11-27 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-27.md` | — |
| 2026-11-27 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-27/reversal-bullish-3_55.md` | — |
| 2026-11-27 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-27 | 05-eod-international-daily | published | `international-eod/2026-11-27/summary.md` | — |
| 2026-11-27 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-27/focus-rvol-snapshot.md` | — |
| 2026-11-27 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-27/pre-market-gapper.md` | — |
| 2026-11-27 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-27/daily-sweep.md` | — |
| 2026-11-27 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-27/breadth-snapshot.md` | — |
| 2026-11-27 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-27.md` | — |
| 2026-11-27 | 15-earnings-reaction-scanner | published | `earnings/2026-11-27-reactions.md` | — |
| 2026-11-27 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-27-reactions-settled.md` | — |
| 2026-11-27 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-27 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-27.md` | — |
| 2026-11-27 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-27.md` | — |
| 2026-11-27 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-27-open.md` | — |
| 2026-11-27 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-27 | 19-earnings-reminder-daily | published | `earnings/2026-11-27-reminders.md` | — |
| 2026-11-27 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-27.csv` | 4902 |
| 2026-11-27 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-27-post-market.md` | — |
| 2026-11-27 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-27.md` | — |
| 2026-11-27 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-27-pre-market.md` | — |
| 2026-11-27 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-27-pre-market-refresh.md` | — |
| 2026-11-27 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-27-0830.md` | — |
| 2026-11-28 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-11-28/weekly-ipo.md` | — |
| 2026-11-29 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W48.md` | — |
| 2026-11-29 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-11-29-week-ahead.md` | — |
| 2026-11-29 | 22-weekly-market-recap-preview | published | `weekly/2026-11-29-preview.md` | — |
| 2026-11-30 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-11-30.md` | — |
| 2026-11-30 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-11-30/reversal-bullish-3_55.md` | — |
| 2026-11-30 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-11-30 | 05-eod-international-daily | published | `international-eod/2026-11-30/summary.md` | — |
| 2026-11-30 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-11-30/focus-rvol-snapshot.md` | — |
| 2026-11-30 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-11-30/pre-market-gapper.md` | — |
| 2026-11-30 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-11-30/daily-sweep.md` | — |
| 2026-11-30 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-11-30/breadth-snapshot.md` | — |
| 2026-11-30 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-11-30.md` | — |
| 2026-11-30 | 15-earnings-reaction-scanner | published | `earnings/2026-11-30-reactions.md` | — |
| 2026-11-30 | 15b-earnings-reaction-settlement | published | `earnings/2026-11-30-reactions-settled.md` | — |
| 2026-11-30 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-11-30 | 16-unusual-options-flow-daily | published | `options-flow/2026-11-30.md` | — |
| 2026-11-30 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-11-30.md` | — |
| 2026-11-30 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-11-30-open.md` | — |
| 2026-11-30 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-11-30 | 19-earnings-reminder-daily | published | `earnings/2026-11-30-reminders.md` | — |
| 2026-11-30 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-11-30.csv` | 4898 |
| 2026-11-30 | 23-agentic-post-market-brief | published | `daily-briefs/2026-11-30-post-market.md` | — |
| 2026-11-30 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-11-30.md` | — |
| 2026-11-30 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-11-30-pre-market.md` | — |
| 2026-11-30 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-11-30-pre-market-refresh.md` | — |
| 2026-11-30 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-11-30-0830.md` | — |
| 2026-11-30 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-11-30-0950.md` | — |
| 2026-12-01 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-01.md` | — |
| 2026-12-01 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-01/reversal-bullish-3_55.md` | — |
| 2026-12-01 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-01 | 05-eod-international-daily | published | `international-eod/2026-12-01/summary.md` | — |
| 2026-12-01 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-01/focus-rvol-snapshot.md` | — |
| 2026-12-01 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-01/pre-market-gapper.md` | — |
| 2026-12-01 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-01/daily-sweep.md` | — |
| 2026-12-01 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-01/breadth-snapshot.md` | — |
| 2026-12-01 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-01.md` | — |
| 2026-12-01 | 15-earnings-reaction-scanner | published | `earnings/2026-12-01-reactions.md` | — |
| 2026-12-01 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-01-reactions-settled.md` | — |
| 2026-12-01 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-01 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-01.md` | — |
| 2026-12-01 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-01.md` | — |
| 2026-12-01 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-01-open.md` | — |
| 2026-12-01 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-12-01 | 19-earnings-reminder-daily | published | `earnings/2026-12-01-reminders.md` | — |
| 2026-12-01 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-01.csv` | 4898 |
| 2026-12-01 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-01-post-market.md` | — |
| 2026-12-01 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-01.md` | — |
| 2026-12-01 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-01-pre-market.md` | — |
| 2026-12-01 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-01-pre-market-refresh.md` | — |
| 2026-12-01 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-01-0830.md` | — |
| 2026-12-01 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-01-0950.md` | — |
| 2026-12-02 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-02.md` | — |
| 2026-12-02 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-02/reversal-bullish-3_55.md` | — |
| 2026-12-02 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-02 | 05-eod-international-daily | published | `international-eod/2026-12-02/summary.md` | — |
| 2026-12-02 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-02/focus-rvol-snapshot.md` | — |
| 2026-12-02 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-02/pre-market-gapper.md` | — |
| 2026-12-02 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-02/daily-sweep.md` | — |
| 2026-12-02 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-02/breadth-snapshot.md` | — |
| 2026-12-02 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-02.md` | — |
| 2026-12-02 | 13-macro-calendar-midweek | published | `macro-calendar/2026-12-02-midweek.md` | — |
| 2026-12-02 | 15-earnings-reaction-scanner | published | `earnings/2026-12-02-reactions.md` | — |
| 2026-12-02 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-02-reactions-settled.md` | — |
| 2026-12-02 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-02 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-02.md` | — |
| 2026-12-02 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-02.md` | — |
| 2026-12-02 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-02-open.md` | — |
| 2026-12-02 | 17b-us-stocks-in-play-settlement | before_onset | `None` | — |
| 2026-12-02 | 19-earnings-reminder-daily | published | `earnings/2026-12-02-reminders.md` | — |
| 2026-12-02 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-02.csv` | 4895 |
| 2026-12-02 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-02-post-market.md` | — |
| 2026-12-02 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-02.md` | — |
| 2026-12-02 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-02-pre-market.md` | — |
| 2026-12-02 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-02-pre-market-refresh.md` | — |
| 2026-12-02 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-02-0830.md` | — |
| 2026-12-02 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-02-0950.md` | — |
| 2026-12-03 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-03.md` | — |
| 2026-12-03 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-03/reversal-bullish-3_55.md` | — |
| 2026-12-03 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-03 | 05-eod-international-daily | published | `international-eod/2026-12-03/summary.md` | — |
| 2026-12-03 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-03/focus-rvol-snapshot.md` | — |
| 2026-12-03 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-03/pre-market-gapper.md` | — |
| 2026-12-03 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-03/daily-sweep.md` | — |
| 2026-12-03 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-03/breadth-snapshot.md` | — |
| 2026-12-03 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-03.md` | — |
| 2026-12-03 | 15-earnings-reaction-scanner | published | `earnings/2026-12-03-reactions.md` | — |
| 2026-12-03 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-03-reactions-settled.md` | — |
| 2026-12-03 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-03 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-03.md` | — |
| 2026-12-03 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-03.md` | — |
| 2026-12-03 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-03-open.md` | — |
| 2026-12-03 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-03-settled.md` | — |
| 2026-12-03 | 19-earnings-reminder-daily | published | `earnings/2026-12-03-reminders.md` | — |
| 2026-12-03 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-03.csv` | 4869 |
| 2026-12-03 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-03-post-market.md` | — |
| 2026-12-03 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-03.md` | — |
| 2026-12-03 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-03-pre-market.md` | — |
| 2026-12-03 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-03-pre-market-refresh.md` | — |
| 2026-12-03 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-03-0830.md` | — |
| 2026-12-03 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-03-0950.md` | — |
| 2026-12-04 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-04.md` | — |
| 2026-12-04 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-04/reversal-bullish-3_55.md` | — |
| 2026-12-04 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-04 | 05-eod-international-daily | published | `international-eod/2026-12-04/summary.md` | — |
| 2026-12-04 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-04/focus-rvol-snapshot.md` | — |
| 2026-12-04 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-04/pre-market-gapper.md` | — |
| 2026-12-04 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-04/daily-sweep.md` | — |
| 2026-12-04 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-04/breadth-snapshot.md` | — |
| 2026-12-04 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-04.md` | — |
| 2026-12-04 | 15-earnings-reaction-scanner | published | `earnings/2026-12-04-reactions.md` | — |
| 2026-12-04 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-04-reactions-settled.md` | — |
| 2026-12-04 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-04 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-04.md` | — |
| 2026-12-04 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-04.md` | — |
| 2026-12-04 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-04-open.md` | — |
| 2026-12-04 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-04-settled.md` | — |
| 2026-12-04 | 19-earnings-reminder-daily | published | `earnings/2026-12-04-reminders.md` | — |
| 2026-12-04 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-04.csv` | 4869 |
| 2026-12-04 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-04-post-market.md` | — |
| 2026-12-04 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-04.md` | — |
| 2026-12-04 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-04-pre-market.md` | — |
| 2026-12-04 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-04-pre-market-refresh.md` | — |
| 2026-12-04 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-04-0830.md` | — |
| 2026-12-04 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-04-0950.md` | — |
| 2026-12-05 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-12-05/weekly-ipo.md` | — |
| 2026-12-06 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W49.md` | — |
| 2026-12-06 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-12-06-week-ahead.md` | — |
| 2026-12-06 | 22-weekly-market-recap-preview | published | `weekly/2026-12-06-preview.md` | — |
| 2026-12-07 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-07.md` | — |
| 2026-12-07 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-07/reversal-bullish-3_55.md` | — |
| 2026-12-07 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-07 | 05-eod-international-daily | published | `international-eod/2026-12-07/summary.md` | — |
| 2026-12-07 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-07/focus-rvol-snapshot.md` | — |
| 2026-12-07 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-07/pre-market-gapper.md` | — |
| 2026-12-07 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-07/daily-sweep.md` | — |
| 2026-12-07 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-07/breadth-snapshot.md` | — |
| 2026-12-07 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-07.md` | — |
| 2026-12-07 | 15-earnings-reaction-scanner | published | `earnings/2026-12-07-reactions.md` | — |
| 2026-12-07 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-07-reactions-settled.md` | — |
| 2026-12-07 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-07 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-07.md` | — |
| 2026-12-07 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-07.md` | — |
| 2026-12-07 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-07-open.md` | — |
| 2026-12-07 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-07-settled.md` | — |
| 2026-12-07 | 19-earnings-reminder-daily | published | `earnings/2026-12-07-reminders.md` | — |
| 2026-12-07 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-07.csv` | 4859 |
| 2026-12-07 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-07-post-market.md` | — |
| 2026-12-07 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-07.md` | — |
| 2026-12-07 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-07-pre-market.md` | — |
| 2026-12-07 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-07-pre-market-refresh.md` | — |
| 2026-12-07 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-07-0830.md` | — |
| 2026-12-07 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-07-0950.md` | — |
| 2026-12-08 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-08.md` | — |
| 2026-12-08 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-08/reversal-bullish-3_55.md` | — |
| 2026-12-08 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-08 | 05-eod-international-daily | published | `international-eod/2026-12-08/summary.md` | — |
| 2026-12-08 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-08/focus-rvol-snapshot.md` | — |
| 2026-12-08 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-08/pre-market-gapper.md` | — |
| 2026-12-08 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-08/daily-sweep.md` | — |
| 2026-12-08 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-08/breadth-snapshot.md` | — |
| 2026-12-08 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-08.md` | — |
| 2026-12-08 | 15-earnings-reaction-scanner | published | `earnings/2026-12-08-reactions.md` | — |
| 2026-12-08 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-08-reactions-settled.md` | — |
| 2026-12-08 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-08 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-08.md` | — |
| 2026-12-08 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-08.md` | — |
| 2026-12-08 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-08-open.md` | — |
| 2026-12-08 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-08-settled.md` | — |
| 2026-12-08 | 19-earnings-reminder-daily | published | `earnings/2026-12-08-reminders.md` | — |
| 2026-12-08 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-08.csv` | 4858 |
| 2026-12-08 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-08-post-market.md` | — |
| 2026-12-08 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-08.md` | — |
| 2026-12-08 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-08-pre-market.md` | — |
| 2026-12-08 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-08-pre-market-refresh.md` | — |
| 2026-12-08 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-08-0830.md` | — |
| 2026-12-08 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-08-0950.md` | — |
| 2026-12-09 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-09.md` | — |
| 2026-12-09 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-09/reversal-bullish-3_55.md` | — |
| 2026-12-09 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-09 | 05-eod-international-daily | published | `international-eod/2026-12-09/summary.md` | — |
| 2026-12-09 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-09/focus-rvol-snapshot.md` | — |
| 2026-12-09 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-09/pre-market-gapper.md` | — |
| 2026-12-09 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-09/daily-sweep.md` | — |
| 2026-12-09 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-09/breadth-snapshot.md` | — |
| 2026-12-09 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-09.md` | — |
| 2026-12-09 | 13-macro-calendar-midweek | published | `macro-calendar/2026-12-09-midweek.md` | — |
| 2026-12-09 | 15-earnings-reaction-scanner | published | `earnings/2026-12-09-reactions.md` | — |
| 2026-12-09 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-09-reactions-settled.md` | — |
| 2026-12-09 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-09 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-09.md` | — |
| 2026-12-09 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-09.md` | — |
| 2026-12-09 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-09-open.md` | — |
| 2026-12-09 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-09-settled.md` | — |
| 2026-12-09 | 19-earnings-reminder-daily | published | `earnings/2026-12-09-reminders.md` | — |
| 2026-12-09 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-09.csv` | 4856 |
| 2026-12-09 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-09-post-market.md` | — |
| 2026-12-09 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-09.md` | — |
| 2026-12-09 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-09-pre-market.md` | — |
| 2026-12-09 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-09-pre-market-refresh.md` | — |
| 2026-12-09 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-09-0830.md` | — |
| 2026-12-09 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-09-0950.md` | — |
| 2026-12-10 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-10.md` | — |
| 2026-12-10 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-10/reversal-bullish-3_55.md` | — |
| 2026-12-10 | 04b-reversal-bullish-settled | before_onset | `None` | — |
| 2026-12-10 | 05-eod-international-daily | published | `international-eod/2026-12-10/summary.md` | — |
| 2026-12-10 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-10/focus-rvol-snapshot.md` | — |
| 2026-12-10 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-10/pre-market-gapper.md` | — |
| 2026-12-10 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-10/daily-sweep.md` | — |
| 2026-12-10 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-10/breadth-snapshot.md` | — |
| 2026-12-10 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-10.md` | — |
| 2026-12-10 | 15-earnings-reaction-scanner | published | `earnings/2026-12-10-reactions.md` | — |
| 2026-12-10 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-10-reactions-settled.md` | — |
| 2026-12-10 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-10 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-10.md` | — |
| 2026-12-10 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-10-open.md` | — |
| 2026-12-10 | 19-earnings-reminder-daily | published | `earnings/2026-12-10-reminders.md` | — |
| 2026-12-10 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-10.csv` | 4858 |
| 2026-12-10 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-10-post-market.md` | — |
| 2026-12-10 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-10.md` | — |
| 2026-12-10 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-10-pre-market.md` | — |
| 2026-12-10 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-10-pre-market-refresh.md` | — |
| 2026-12-10 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-10-0830.md` | — |
| 2026-12-10 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-10-0950.md` | — |
| 2026-12-11 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-11.md` | — |
| 2026-12-11 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-11/reversal-bullish-3_55.md` | — |
| 2026-12-11 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-11/reversal-bullish-settled.md` | — |
| 2026-12-11 | 05-eod-international-daily | published | `international-eod/2026-12-11/summary.md` | — |
| 2026-12-11 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-11/focus-rvol-snapshot.md` | — |
| 2026-12-11 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-11/pre-market-gapper.md` | — |
| 2026-12-11 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-11/breadth-snapshot.md` | — |
| 2026-12-11 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-11.md` | — |
| 2026-12-11 | 15-earnings-reaction-scanner | published | `earnings/2026-12-11-reactions.md` | — |
| 2026-12-11 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-11-reactions-settled.md` | — |
| 2026-12-11 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-11 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-11.md` | — |
| 2026-12-11 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-11.md` | — |
| 2026-12-11 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-11-open.md` | — |
| 2026-12-11 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-11.csv` | 4854 |
| 2026-12-11 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-11-post-market.md` | — |
| 2026-12-11 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-11-pre-market.md` | — |
| 2026-12-11 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-11-pre-market-refresh.md` | — |
| 2026-12-11 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-11-0830.md` | — |
| 2026-12-11 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-11-0950.md` | — |
| 2026-12-12 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-12-12/weekly-ipo.md` | — |
| 2026-12-13 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W50.md` | — |
| 2026-12-13 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-12-13-week-ahead.md` | — |
| 2026-12-13 | 22-weekly-market-recap-preview | published | `weekly/2026-12-13-preview.md` | — |
| 2026-12-14 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-14.md` | — |
| 2026-12-14 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-14/reversal-bullish-3_55.md` | — |
| 2026-12-14 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-14/reversal-bullish-settled.md` | — |
| 2026-12-14 | 05-eod-international-daily | published | `international-eod/2026-12-14/summary.md` | — |
| 2026-12-14 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-14/focus-rvol-snapshot.md` | — |
| 2026-12-14 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-14/pre-market-gapper.md` | — |
| 2026-12-14 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-14/daily-sweep.md` | — |
| 2026-12-14 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-14/breadth-snapshot.md` | — |
| 2026-12-14 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-14.md` | — |
| 2026-12-14 | 15-earnings-reaction-scanner | published | `earnings/2026-12-14-reactions.md` | — |
| 2026-12-14 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-14-reactions-settled.md` | — |
| 2026-12-14 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-14 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-14.md` | — |
| 2026-12-14 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-14.md` | — |
| 2026-12-14 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-14-open.md` | — |
| 2026-12-14 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-14-settled.md` | — |
| 2026-12-14 | 19-earnings-reminder-daily | published | `earnings/2026-12-14-reminders.md` | — |
| 2026-12-14 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-14.csv` | 4852 |
| 2026-12-14 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-14-post-market.md` | — |
| 2026-12-14 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-14.md` | — |
| 2026-12-14 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-14-pre-market.md` | — |
| 2026-12-14 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-14-pre-market-refresh.md` | — |
| 2026-12-14 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-14-0830.md` | — |
| 2026-12-14 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-14-0950.md` | — |
| 2026-12-15 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-15.md` | — |
| 2026-12-15 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-15/reversal-bullish-3_55.md` | — |
| 2026-12-15 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-15/reversal-bullish-settled.md` | — |
| 2026-12-15 | 05-eod-international-daily | published | `international-eod/2026-12-15/summary.md` | — |
| 2026-12-15 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-15/focus-rvol-snapshot.md` | — |
| 2026-12-15 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-15/pre-market-gapper.md` | — |
| 2026-12-15 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-15/daily-sweep.md` | — |
| 2026-12-15 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-15/breadth-snapshot.md` | — |
| 2026-12-15 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-15.md` | — |
| 2026-12-15 | 15-earnings-reaction-scanner | published | `earnings/2026-12-15-reactions.md` | — |
| 2026-12-15 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-15-reactions-settled.md` | — |
| 2026-12-15 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-15 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-15.md` | — |
| 2026-12-15 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-15.md` | — |
| 2026-12-15 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-15-open.md` | — |
| 2026-12-15 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-15-settled.md` | — |
| 2026-12-15 | 19-earnings-reminder-daily | published | `earnings/2026-12-15-reminders.md` | — |
| 2026-12-15 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-15.csv` | 4846 |
| 2026-12-15 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-15-post-market.md` | — |
| 2026-12-15 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-15.md` | — |
| 2026-12-15 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-15-pre-market.md` | — |
| 2026-12-15 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-15-pre-market-refresh.md` | — |
| 2026-12-15 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-15-0830.md` | — |
| 2026-12-15 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-15-0950.md` | — |
| 2026-12-16 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-16.md` | — |
| 2026-12-16 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-16/reversal-bullish-3_55.md` | — |
| 2026-12-16 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-16/reversal-bullish-settled.md` | — |
| 2026-12-16 | 05-eod-international-daily | published | `international-eod/2026-12-16/summary.md` | — |
| 2026-12-16 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-16/focus-rvol-snapshot.md` | — |
| 2026-12-16 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-16/pre-market-gapper.md` | — |
| 2026-12-16 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-16/daily-sweep.md` | — |
| 2026-12-16 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-16/breadth-snapshot.md` | — |
| 2026-12-16 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-16.md` | — |
| 2026-12-16 | 13-macro-calendar-midweek | published | `macro-calendar/2026-12-16-midweek.md` | — |
| 2026-12-16 | 15-earnings-reaction-scanner | published | `earnings/2026-12-16-reactions.md` | — |
| 2026-12-16 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-16-reactions-settled.md` | — |
| 2026-12-16 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-16 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-16.md` | — |
| 2026-12-16 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-16.md` | — |
| 2026-12-16 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-16-open.md` | — |
| 2026-12-16 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-16-settled.md` | — |
| 2026-12-16 | 19-earnings-reminder-daily | published | `earnings/2026-12-16-reminders.md` | — |
| 2026-12-16 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-16.csv` | 4847 |
| 2026-12-16 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-16-post-market.md` | — |
| 2026-12-16 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-16.md` | — |
| 2026-12-16 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-16-pre-market.md` | — |
| 2026-12-16 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-16-pre-market-refresh.md` | — |
| 2026-12-16 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-16-0830.md` | — |
| 2026-12-16 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-16-0950.md` | — |
| 2026-12-17 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-17.md` | — |
| 2026-12-17 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-17/reversal-bullish-3_55.md` | — |
| 2026-12-17 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-17/reversal-bullish-settled.md` | — |
| 2026-12-17 | 05-eod-international-daily | published | `international-eod/2026-12-17/summary.md` | — |
| 2026-12-17 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-17/focus-rvol-snapshot.md` | — |
| 2026-12-17 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-17/pre-market-gapper.md` | — |
| 2026-12-17 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-17/daily-sweep.md` | — |
| 2026-12-17 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-17/breadth-snapshot.md` | — |
| 2026-12-17 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-17.md` | — |
| 2026-12-17 | 15-earnings-reaction-scanner | published | `earnings/2026-12-17-reactions.md` | — |
| 2026-12-17 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-17-reactions-settled.md` | — |
| 2026-12-17 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-17 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-17.md` | — |
| 2026-12-17 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-17.md` | — |
| 2026-12-17 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-17-open.md` | — |
| 2026-12-17 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-17-settled.md` | — |
| 2026-12-17 | 19-earnings-reminder-daily | published | `earnings/2026-12-17-reminders.md` | — |
| 2026-12-17 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-17.csv` | 4871 |
| 2026-12-17 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-17-post-market.md` | — |
| 2026-12-17 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-17.md` | — |
| 2026-12-17 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-17-pre-market.md` | — |
| 2026-12-17 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-17-pre-market-refresh.md` | — |
| 2026-12-17 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-17-0830.md` | — |
| 2026-12-17 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-17-0950.md` | — |
| 2026-12-18 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-18.md` | — |
| 2026-12-18 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-18/reversal-bullish-3_55.md` | — |
| 2026-12-18 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-18/reversal-bullish-settled.md` | — |
| 2026-12-18 | 05-eod-international-daily | published | `international-eod/2026-12-18/summary.md` | — |
| 2026-12-18 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-18/focus-rvol-snapshot.md` | — |
| 2026-12-18 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-18/pre-market-gapper.md` | — |
| 2026-12-18 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-18/daily-sweep.md` | — |
| 2026-12-18 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-18/breadth-snapshot.md` | — |
| 2026-12-18 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-18.md` | — |
| 2026-12-18 | 15-earnings-reaction-scanner | published | `earnings/2026-12-18-reactions.md` | — |
| 2026-12-18 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-18-reactions-settled.md` | — |
| 2026-12-18 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-18 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-18.md` | — |
| 2026-12-18 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-18.md` | — |
| 2026-12-18 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-18-open.md` | — |
| 2026-12-18 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-18-settled.md` | — |
| 2026-12-18 | 19-earnings-reminder-daily | published | `earnings/2026-12-18-reminders.md` | — |
| 2026-12-18 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-18.csv` | 4869 |
| 2026-12-18 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-18-post-market.md` | — |
| 2026-12-18 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-18.md` | — |
| 2026-12-18 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-18-pre-market.md` | — |
| 2026-12-18 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-18-pre-market-refresh.md` | — |
| 2026-12-18 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-18-0830.md` | — |
| 2026-12-18 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-18-0950.md` | — |
| 2026-12-19 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-12-19/weekly-ipo.md` | — |
| 2026-12-20 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W51.md` | — |
| 2026-12-20 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-12-20-week-ahead.md` | — |
| 2026-12-20 | 22-weekly-market-recap-preview | published | `weekly/2026-12-20-preview.md` | — |
| 2026-12-21 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-21.md` | — |
| 2026-12-21 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-21/reversal-bullish-3_55.md` | — |
| 2026-12-21 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-21/reversal-bullish-settled.md` | — |
| 2026-12-21 | 05-eod-international-daily | published | `international-eod/2026-12-21/summary.md` | — |
| 2026-12-21 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-21/focus-rvol-snapshot.md` | — |
| 2026-12-21 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-21/pre-market-gapper.md` | — |
| 2026-12-21 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-21/daily-sweep.md` | — |
| 2026-12-21 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-21/breadth-snapshot.md` | — |
| 2026-12-21 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-21.md` | — |
| 2026-12-21 | 15-earnings-reaction-scanner | published | `earnings/2026-12-21-reactions.md` | — |
| 2026-12-21 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-21-reactions-settled.md` | — |
| 2026-12-21 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-21 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-21.md` | — |
| 2026-12-21 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-21.md` | — |
| 2026-12-21 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-21-open.md` | — |
| 2026-12-21 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-21-settled.md` | — |
| 2026-12-21 | 19-earnings-reminder-daily | published | `earnings/2026-12-21-reminders.md` | — |
| 2026-12-21 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-21.csv` | 4865 |
| 2026-12-21 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-21-post-market.md` | — |
| 2026-12-21 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-21.md` | — |
| 2026-12-21 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-21-pre-market.md` | — |
| 2026-12-21 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-21-pre-market-refresh.md` | — |
| 2026-12-21 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-21-0830.md` | — |
| 2026-12-21 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-21-0950.md` | — |
| 2026-12-22 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-22.md` | — |
| 2026-12-22 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-22/reversal-bullish-3_55.md` | — |
| 2026-12-22 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-22/reversal-bullish-settled.md` | — |
| 2026-12-22 | 05-eod-international-daily | published | `international-eod/2026-12-22/summary.md` | — |
| 2026-12-22 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-22/focus-rvol-snapshot.md` | — |
| 2026-12-22 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-22/daily-sweep.md` | — |
| 2026-12-22 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-22/breadth-snapshot.md` | — |
| 2026-12-22 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-22.md` | — |
| 2026-12-22 | 15-earnings-reaction-scanner | published | `earnings/2026-12-22-reactions.md` | — |
| 2026-12-22 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-22-reactions-settled.md` | — |
| 2026-12-22 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-22 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-22.md` | — |
| 2026-12-22 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-22.md` | — |
| 2026-12-22 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-22-open.md` | — |
| 2026-12-22 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-22-settled.md` | — |
| 2026-12-22 | 19-earnings-reminder-daily | published | `earnings/2026-12-22-reminders.md` | — |
| 2026-12-22 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-22.csv` | 4862 |
| 2026-12-22 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-22-post-market.md` | — |
| 2026-12-22 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-22.md` | — |
| 2026-12-22 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-22-pre-market.md` | — |
| 2026-12-22 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-22-pre-market-refresh.md` | — |
| 2026-12-22 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-22-0830.md` | — |
| 2026-12-22 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-22-0950.md` | — |
| 2026-12-23 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-23.md` | — |
| 2026-12-23 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-23/reversal-bullish-3_55.md` | — |
| 2026-12-23 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-23/reversal-bullish-settled.md` | — |
| 2026-12-23 | 05-eod-international-daily | published | `international-eod/2026-12-23/summary.md` | — |
| 2026-12-23 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-23/focus-rvol-snapshot.md` | — |
| 2026-12-23 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-23/pre-market-gapper.md` | — |
| 2026-12-23 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-23/daily-sweep.md` | — |
| 2026-12-23 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-23/breadth-snapshot.md` | — |
| 2026-12-23 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-23.md` | — |
| 2026-12-23 | 13-macro-calendar-midweek | published | `macro-calendar/2026-12-23-midweek.md` | — |
| 2026-12-23 | 15-earnings-reaction-scanner | published | `earnings/2026-12-23-reactions.md` | — |
| 2026-12-23 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-23-reactions-settled.md` | — |
| 2026-12-23 | 15c-earnings-reaction-bell | before_onset | `None` | — |
| 2026-12-23 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-23.md` | — |
| 2026-12-23 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-23.md` | — |
| 2026-12-23 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-23-open.md` | — |
| 2026-12-23 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-23-settled.md` | — |
| 2026-12-23 | 19-earnings-reminder-daily | published | `earnings/2026-12-23-reminders.md` | — |
| 2026-12-23 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-23.csv` | 4862 |
| 2026-12-23 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-23-post-market.md` | — |
| 2026-12-23 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-23.md` | — |
| 2026-12-23 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-23-pre-market.md` | — |
| 2026-12-23 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-23-pre-market-refresh.md` | — |
| 2026-12-23 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-23-0830.md` | — |
| 2026-12-24 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-24.md` | — |
| 2026-12-24 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-24/reversal-bullish-3_55.md` | — |
| 2026-12-24 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-24/reversal-bullish-settled.md` | — |
| 2026-12-24 | 05-eod-international-daily | published | `international-eod/2026-12-24/summary.md` | — |
| 2026-12-24 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-24/focus-rvol-snapshot.md` | — |
| 2026-12-24 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-24/pre-market-gapper.md` | — |
| 2026-12-24 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-24/daily-sweep.md` | — |
| 2026-12-24 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-24/breadth-snapshot.md` | — |
| 2026-12-24 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-24.md` | — |
| 2026-12-24 | 15-earnings-reaction-scanner | published | `earnings/2026-12-24-reactions.md` | — |
| 2026-12-24 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-24-reactions-settled.md` | — |
| 2026-12-24 | 15c-earnings-reaction-bell | published | `earnings/2026-12-24-reactions-bell.md` | — |
| 2026-12-24 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-24.md` | — |
| 2026-12-24 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-24-open.md` | — |
| 2026-12-24 | 19-earnings-reminder-daily | published | `earnings/2026-12-24-reminders.md` | — |
| 2026-12-24 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-24.csv` | 4857 |
| 2026-12-24 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-24-post-market.md` | — |
| 2026-12-24 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-24.md` | — |
| 2026-12-24 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-24-pre-market.md` | — |
| 2026-12-24 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-24-pre-market-refresh.md` | — |
| 2026-12-24 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-24-0830.md` | — |
| 2026-12-26 | 06-stock-screener-pattern-study-backlog | published | `daily-screens/2026-12-26/weekly-ipo.md` | — |
| 2026-12-27 | 01-weekly-mcp-health-check | published | `mcp-health/2026-W52.md` | — |
| 2026-12-27 | 14-macro-calendar-week-ahead | published | `macro-calendar/2026-12-27-week-ahead.md` | — |
| 2026-12-27 | 22-weekly-market-recap-preview | published | `weekly/2026-12-27-preview.md` | — |
| 2026-12-28 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-28.md` | — |
| 2026-12-28 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-28/reversal-bullish-3_55.md` | — |
| 2026-12-28 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-28/reversal-bullish-settled.md` | — |
| 2026-12-28 | 05-eod-international-daily | published | `international-eod/2026-12-28/summary.md` | — |
| 2026-12-28 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-28/focus-rvol-snapshot.md` | — |
| 2026-12-28 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-28/pre-market-gapper.md` | — |
| 2026-12-28 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-28/daily-sweep.md` | — |
| 2026-12-28 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-28/breadth-snapshot.md` | — |
| 2026-12-28 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-28.md` | — |
| 2026-12-28 | 15-earnings-reaction-scanner | published | `earnings/2026-12-28-reactions.md` | — |
| 2026-12-28 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-28-reactions-settled.md` | — |
| 2026-12-28 | 15c-earnings-reaction-bell | published | `earnings/2026-12-28-reactions-bell.md` | — |
| 2026-12-28 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-28.md` | — |
| 2026-12-28 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-28.md` | — |
| 2026-12-28 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-28-open.md` | — |
| 2026-12-28 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-28-settled.md` | — |
| 2026-12-28 | 19-earnings-reminder-daily | published | `earnings/2026-12-28-reminders.md` | — |
| 2026-12-28 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-28.csv` | 4862 |
| 2026-12-28 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-28-post-market.md` | — |
| 2026-12-28 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-28.md` | — |
| 2026-12-28 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-28-pre-market.md` | — |
| 2026-12-28 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-28-pre-market-refresh.md` | — |
| 2026-12-28 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-28-0830.md` | — |
| 2026-12-28 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-28-0950.md` | — |
| 2026-12-29 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-29.md` | — |
| 2026-12-29 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-29/reversal-bullish-3_55.md` | — |
| 2026-12-29 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-29/reversal-bullish-settled.md` | — |
| 2026-12-29 | 05-eod-international-daily | published | `international-eod/2026-12-29/summary.md` | — |
| 2026-12-29 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-29/focus-rvol-snapshot.md` | — |
| 2026-12-29 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-29/pre-market-gapper.md` | — |
| 2026-12-29 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-29/daily-sweep.md` | — |
| 2026-12-29 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-29/breadth-snapshot.md` | — |
| 2026-12-29 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-29.md` | — |
| 2026-12-29 | 15-earnings-reaction-scanner | published | `earnings/2026-12-29-reactions.md` | — |
| 2026-12-29 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-29-reactions-settled.md` | — |
| 2026-12-29 | 15c-earnings-reaction-bell | published | `earnings/2026-12-29-reactions-bell.md` | — |
| 2026-12-29 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-29.md` | — |
| 2026-12-29 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-29.md` | — |
| 2026-12-29 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-29-open.md` | — |
| 2026-12-29 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-29-settled.md` | — |
| 2026-12-29 | 19-earnings-reminder-daily | published | `earnings/2026-12-29-reminders.md` | — |
| 2026-12-29 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-29.csv` | 4864 |
| 2026-12-29 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-29-post-market.md` | — |
| 2026-12-29 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-29.md` | — |
| 2026-12-29 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-29-pre-market.md` | — |
| 2026-12-29 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-29-pre-market-refresh.md` | — |
| 2026-12-29 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-29-0830.md` | — |
| 2026-12-29 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-29-0950.md` | — |
| 2026-12-30 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-30.md` | — |
| 2026-12-30 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-30/reversal-bullish-3_55.md` | — |
| 2026-12-30 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-30/reversal-bullish-settled.md` | — |
| 2026-12-30 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-30/focus-rvol-snapshot.md` | — |
| 2026-12-30 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-30/pre-market-gapper.md` | — |
| 2026-12-30 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-30/daily-sweep.md` | — |
| 2026-12-30 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-30/breadth-snapshot.md` | — |
| 2026-12-30 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-30.md` | — |
| 2026-12-30 | 13-macro-calendar-midweek | published | `macro-calendar/2026-12-30-midweek.md` | — |
| 2026-12-30 | 15-earnings-reaction-scanner | published | `earnings/2026-12-30-reactions.md` | — |
| 2026-12-30 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-30-reactions-settled.md` | — |
| 2026-12-30 | 15c-earnings-reaction-bell | published | `earnings/2026-12-30-reactions-bell.md` | — |
| 2026-12-30 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-30.md` | — |
| 2026-12-30 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-30.md` | — |
| 2026-12-30 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-30-open.md` | — |
| 2026-12-30 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-30-settled.md` | — |
| 2026-12-30 | 19-earnings-reminder-daily | published | `earnings/2026-12-30-reminders.md` | — |
| 2026-12-30 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-30.csv` | 4863 |
| 2026-12-30 | 23-agentic-post-market-brief | published | `daily-briefs/2026-12-30-post-market.md` | — |
| 2026-12-30 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-30.md` | — |
| 2026-12-30 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-30-pre-market.md` | — |
| 2026-12-30 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-30-pre-market-refresh.md` | — |
| 2026-12-30 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-30-0830.md` | — |
| 2026-12-30 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-30-0950.md` | — |
| 2026-12-31 | 02-asia-pre-market-reactions | published | `asia-pre-market/2026-12-31.md` | — |
| 2026-12-31 | 04-reversal-bullish-3:55 | published | `daily-screens/2026-12-31/reversal-bullish-3_55.md` | — |
| 2026-12-31 | 04b-reversal-bullish-settled | published | `daily-screens/2026-12-31/reversal-bullish-settled.md` | — |
| 2026-12-31 | 05-eod-international-daily | published | `international-eod/2026-12-31/summary.md` | — |
| 2026-12-31 | 07-stock-screener-focus-rvol-09:45 | published | `daily-screens/2026-12-31/focus-rvol-snapshot.md` | — |
| 2026-12-31 | 08-stock-screener-pre-market-gapper | published | `daily-screens/2026-12-31/pre-market-gapper.md` | — |
| 2026-12-31 | 09-stock-screener-daily-sweep-18:30 | published | `daily-screens/2026-12-31/daily-sweep.md` | — |
| 2026-12-31 | 10-stock-screener-breadth-snapshot | published | `daily-screens/2026-12-31/breadth-snapshot.md` | — |
| 2026-12-31 | 12-cross-asset-correlation-snapshot | published | `cross-asset/2026-12-31.md` | — |
| 2026-12-31 | 15-earnings-reaction-scanner | published | `earnings/2026-12-31-reactions.md` | — |
| 2026-12-31 | 15b-earnings-reaction-settlement | published | `earnings/2026-12-31-reactions-settled.md` | — |
| 2026-12-31 | 15c-earnings-reaction-bell | published | `earnings/2026-12-31-reactions-bell.md` | — |
| 2026-12-31 | 16-unusual-options-flow-daily | published | `options-flow/2026-12-31.md` | — |
| 2026-12-31 | 17-us-stocks-in-play | published | `us-stocks-in-play/2026-12-31.md` | — |
| 2026-12-31 | 17-us-stocks-in-play-open | published | `us-stocks-in-play/2026-12-31-open.md` | — |
| 2026-12-31 | 17b-us-stocks-in-play-settlement | published | `us-stocks-in-play/2026-12-31-settled.md` | — |
| 2026-12-31 | 19-earnings-reminder-daily | published | `earnings/2026-12-31-reminders.md` | — |
| 2026-12-31 | 20-eod-watchlist-csv-snapshot | published | `us-eod/2026-12-31.csv` | 4866 |
| 2026-12-31 | 25-ntrt-gap-brief-daily | published | `ntrt/2026-12-31.md` | — |
| 2026-12-31 | 26-agentic-pre-market-brief | published | `daily-briefs/2026-12-31-pre-market.md` | — |
| 2026-12-31 | 26b-agentic-pre-market-brief-refresh-0920 | published | `daily-briefs/2026-12-31-pre-market-refresh.md` | — |
| 2026-12-31 | 92a-preopen-catalyst-capture-0830 | published | `preopen-feed/2026-12-31-0830.md` | — |
| 2026-12-31 | 92b-preopen-catalyst-capture-0950 | published | `preopen-feed/2026-12-31-0950.md` | — |

## Method and caveats

| Field | Value |
|---|---|
| Trading-day calendar | the `us-eod/*.csv` file set |
| Schedule | the migration repo's roster.json (2026-12-12), copied into this script |
| Timing | the `runs/` records committed by push_artifact.sh, where present |
| Date of an artifact | the date in its path |
| Names published | the row count of a CSV, or the count the artifact states |

