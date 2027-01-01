# Source health - which data source is failing, and for how long

**Source:** a read of every narrative artifact in the last 30 sessions · **Built:** 2027-01-01 · **Covers:** the failure mentions published in the artifacts' own Source-health sections · a mention is a mention, not a probe: the source may work now

**8 source(s) were named as failing in at least one session.**

| source | days failed | streak | mode | verdict | last seen |
|---|---|---|---|---|---|
| Cboe delayed-quote CDN | 23/30 | 4 | 403 | **RETIRE** | 2026-12-31 |
| Nasdaq | 23/30 | 4 | error | **RETIRE** | 2026-12-31 |
| Yahoo | 12/30 | 0 | 429 | **WATCH** | 2026-12-29 |
| TradingView scanner | 4/30 | 1 | 404 | **WATCH** | 2026-12-31 |
| BLS / DOL release | 3/30 | 1 | blocked | **WATCH** | 2026-12-31 |
| shibui | 2/30 | 0 | error | **WATCH** | 2026-12-03 |
| FRED | 1/30 | 0 | unreachable | **WATCH** | 2026-12-27 |
| SEC / EDGAR | 1/30 | 0 | fails | **WATCH** | 2026-12-04 |

**How to read it.** `days failed` counts the SESSIONS whose artifacts name the source as
failing - a routine that tries it twice in a day still counts once. `streak` counts the
consecutive sessions, counting back from the newest. **RETIRE** means the source failed in
at least 75% of the sessions looked at: every routine that calls it pays a permanent
degraded-source tax, and the honest fix is to stop calling it and publish the fallback
alone. **FIX** means it failed on five consecutive sessions - it still carries data nobody
else has, so the egress path is worth repairing rather than removing.

**This view mines PROSE.** A failure published only in a table, or only in a routine's
private notes, is not counted - so these are lower bounds, and a source with no row here
is not a source that worked.

## Where each one failed

### Cboe delayed-quote CDN - RETIRE

- sessions: 23 of the last 30 (streak 4, last on 2026-12-31, first on 2026-12-01)
- the failure named most often: **403** (79 mention(s))
- artifacts that named it: daily-briefs/2026-12-02-pre-market.md (1); daily-briefs/2026-12-28-post-market.md (1); daily-briefs/2026-12-29-post-market.md (1)

### Nasdaq - RETIRE

- sessions: 23 of the last 30 (streak 4, last on 2026-12-31, first on 2026-12-01)
- the failure named most often: **error** (42 mention(s))
- artifacts that named it: daily-briefs/2026-12-21-pre-market.md (1); daily-screens/2026-12-17/reversal-bullish-3_55.md (1); daily-screens/2026-12-18/pre-market-gapper.md (1)

### Yahoo - WATCH

- sessions: 12 of the last 30 (streak 0, last on 2026-12-29, first on 2026-12-02)
- the failure named most often: **429** (18 mention(s))
- artifacts that named it: asia-pre-market/2026-12-02.md (1); asia-pre-market/2026-12-04.md (1); daily-briefs/2026-12-16-post-market.md (1)

### TradingView scanner - WATCH

- sessions: 4 of the last 30 (streak 1, last on 2026-12-31, first on 2026-12-14)
- the failure named most often: **404** (4 mention(s))
- artifacts that named it: daily-screens/2026-12-14/focus-rvol-snapshot.md (1); earnings/2026-12-16-reminders.md (1); earnings/2026-12-17-reminders.md (1)

### BLS / DOL release - WATCH

- sessions: 3 of the last 30 (streak 1, last on 2026-12-31, first on 2026-12-06)
- the failure named most often: **blocked** (3 mention(s))
- artifacts that named it: daily-briefs/2026-12-31-pre-market.md (1); macro-calendar/2026-12-06-week-ahead.md (1); macro-calendar/2026-12-20-week-ahead.md (1)

### shibui - WATCH

- sessions: 2 of the last 30 (streak 0, last on 2026-12-03, first on 2026-12-02)
- the failure named most often: **error** (2 mention(s))
- artifacts that named it: cross-asset/2026-12-02.md (1); cross-asset/2026-12-03.md (1)

### FRED - WATCH

- sessions: 1 of the last 30 (streak 0, last on 2026-12-27, first on 2026-12-27)
- the failure named most often: **unreachable** (1 mention(s))
- artifacts that named it: macro-calendar/2026-12-27-week-ahead.md (1)

### SEC / EDGAR - WATCH

- sessions: 1 of the last 30 (streak 0, last on 2026-12-04, first on 2026-12-04)
- the failure named most often: **fails** (1 mention(s))
- artifacts that named it: ntrt/2026-12-04.md (1)

## Full mention list

| date | source | mode | artifact |
|---|---|---|---|
| 2026-12-31 | BLS / DOL release | not reachable | `daily-briefs/2026-12-31-pre-market.md` |
| 2026-12-31 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-31/breadth-snapshot.md` |
| 2026-12-31 | Cboe delayed-quote CDN | 503 | `daily-screens/2026-12-31/breadth-snapshot.md` |
| 2026-12-31 | Cboe delayed-quote CDN | failed | `daily-screens/2026-12-31/breadth-snapshot.md` |
| 2026-12-31 | Nasdaq | 403 | `daily-screens/2026-12-31/pre-market-gapper.md` |
| 2026-12-31 | Nasdaq | error | `daily-screens/2026-12-31/pre-market-gapper.md` |
| 2026-12-31 | Nasdaq | timeout | `daily-screens/2026-12-31/pre-market-gapper.md` |
| 2026-12-31 | TradingView scanner | 404 | `earnings/2026-12-31-reminders.md` |
| 2026-12-30 | Cboe delayed-quote CDN | 403 | `daily-briefs/2026-12-30-post-market.md` |
| 2026-12-30 | Cboe delayed-quote CDN | blocked | `daily-briefs/2026-12-30-post-market.md` |
| 2026-12-30 | Nasdaq | 403 | `daily-screens/2026-12-30/pre-market-gapper.md` |
| 2026-12-30 | Nasdaq | error | `daily-screens/2026-12-30/pre-market-gapper.md` |
| 2026-12-30 | Nasdaq | rejected | `daily-screens/2026-12-30/pre-market-gapper.md` |
| 2026-12-29 | Cboe delayed-quote CDN | 403 | `daily-briefs/2026-12-29-post-market.md` |
| 2026-12-29 | Cboe delayed-quote CDN | blocked | `daily-briefs/2026-12-29-post-market.md` |
| 2026-12-29 | Nasdaq | error | `daily-screens/2026-12-29/reversal-bullish-3_55.md` |
| 2026-12-29 | Nasdaq | timed out | `daily-screens/2026-12-29/reversal-bullish-3_55.md` |
| 2026-12-29 | Yahoo | error | `earnings/2026-12-29-reminders.md` |
| 2026-12-28 | Cboe delayed-quote CDN | 403 | `daily-briefs/2026-12-28-post-market.md` |
| 2026-12-28 | Cboe delayed-quote CDN | blocked | `daily-briefs/2026-12-28-post-market.md` |
| 2026-12-28 | Nasdaq | 403 | `daily-screens/2026-12-28/breadth-snapshot.md` |
| 2026-12-28 | Nasdaq | error | `daily-screens/2026-12-28/breadth-snapshot.md` |
| 2026-12-28 | Nasdaq | unreachable | `daily-screens/2026-12-28/breadth-snapshot.md` |
| 2026-12-28 | Yahoo | 429 | `us-stocks-in-play/2026-12-28.md` |
| 2026-12-27 | FRED | unreachable | `macro-calendar/2026-12-27-week-ahead.md` |
| 2026-12-24 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-24/breadth-snapshot.md` |
| 2026-12-24 | Nasdaq | did not answer | `daily-screens/2026-12-24/breadth-snapshot.md` |
| 2026-12-24 | Nasdaq | error | `daily-screens/2026-12-24/breadth-snapshot.md` |
| 2026-12-24 | Nasdaq | unreachable | `daily-screens/2026-12-24/breadth-snapshot.md` |
| 2026-12-24 | Yahoo | unavailable | `earnings/2026-12-24-reactions.md` |
| 2026-12-23 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-23/breadth-snapshot.md` |
| 2026-12-23 | Nasdaq | error | `daily-screens/2026-12-23/pre-market-gapper.md` |
| 2026-12-23 | Nasdaq | timed out | `daily-screens/2026-12-23/pre-market-gapper.md` |
| 2026-12-23 | Nasdaq | unreachable | `daily-screens/2026-12-23/pre-market-gapper.md` |
| 2026-12-23 | Yahoo | 429 | `us-stocks-in-play/2026-12-23-open.md` |
| 2026-12-22 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-22/breadth-snapshot.md` |
| 2026-12-22 | Nasdaq | error | `earnings/2026-12-22-reactions.md` |
| 2026-12-21 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-21/breadth-snapshot.md` |
| 2026-12-21 | Nasdaq | blocked | `daily-briefs/2026-12-21-pre-market.md` |
| 2026-12-21 | Nasdaq | error | `daily-briefs/2026-12-21-pre-market.md` |
| 2026-12-21 | Nasdaq | unreachable | `daily-briefs/2026-12-21-pre-market.md` |
| 2026-12-21 | Yahoo | blocked | `earnings/2026-12-21-reminders.md` |
| 2026-12-20 | BLS / DOL release | blocked | `macro-calendar/2026-12-20-week-ahead.md` |
| 2026-12-20 | Nasdaq | blocked | `weekly/2026-12-20-preview-tldr.md` |
| 2026-12-20 | Yahoo | unavailable | `weekly/2026-12-20-preview-tldr.md` |
| 2026-12-20 | Yahoo | unreachable | `weekly/2026-12-20-preview-tldr.md` |
| 2026-12-18 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-18/breadth-snapshot.md` |
| 2026-12-18 | Nasdaq | error | `daily-screens/2026-12-18/pre-market-gapper.md` |
| 2026-12-18 | Nasdaq | failed | `daily-screens/2026-12-18/pre-market-gapper.md` |
| 2026-12-18 | Nasdaq | timed out | `daily-screens/2026-12-18/pre-market-gapper.md` |
| 2026-12-18 | Nasdaq | unreachable | `daily-screens/2026-12-18/pre-market-gapper.md` |
| 2026-12-18 | Yahoo | rate-limit | `daily-briefs/2026-12-18-pre-market.md` |
| 2026-12-17 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-17/breadth-snapshot.md` |
| 2026-12-17 | Cboe delayed-quote CDN | blocked | `daily-screens/2026-12-17/breadth-snapshot.md` |
| 2026-12-17 | Nasdaq | error | `daily-screens/2026-12-17/reversal-bullish-3_55.md` |
| 2026-12-17 | Nasdaq | timed out | `daily-screens/2026-12-17/reversal-bullish-3_55.md` |
| 2026-12-17 | TradingView scanner | 403 | `earnings/2026-12-17-reminders.md` |
| 2026-12-16 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-16/breadth-snapshot.md` |
| 2026-12-16 | Cboe delayed-quote CDN | 429 | `daily-screens/2026-12-16/breadth-snapshot.md` |
| 2026-12-16 | Cboe delayed-quote CDN | blocked | `daily-screens/2026-12-16/breadth-snapshot.md` |
| 2026-12-16 | Nasdaq | error | `earnings/2026-12-16-reactions.md` |
| 2026-12-16 | TradingView scanner | 404 | `earnings/2026-12-16-reminders.md` |
| 2026-12-16 | Yahoo | 429 | `daily-briefs/2026-12-16-post-market.md` |
| 2026-12-15 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-15/breadth-snapshot.md` |
| 2026-12-15 | Cboe delayed-quote CDN | 503 | `daily-screens/2026-12-15/breadth-snapshot.md` |
| 2026-12-15 | Cboe delayed-quote CDN | blocked | `daily-screens/2026-12-15/breadth-snapshot.md` |
| 2026-12-15 | Nasdaq | error | `earnings/2026-12-15-reactions.md` |
| 2026-12-14 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-14/breadth-snapshot.md` |
| 2026-12-14 | Cboe delayed-quote CDN | 503 | `daily-screens/2026-12-14/breadth-snapshot.md` |
| 2026-12-14 | Cboe delayed-quote CDN | blocked | `daily-screens/2026-12-14/breadth-snapshot.md` |
| 2026-12-14 | Nasdaq | error | `earnings/2026-12-14-reactions.md` |
| 2026-12-14 | TradingView scanner | unavailable | `daily-screens/2026-12-14/focus-rvol-snapshot.md` |
| 2026-12-13 | Yahoo | 429 | `weekly/2026-12-13-preview.md` |
| 2026-12-11 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-11/breadth-snapshot.md` |
| 2026-12-11 | Nasdaq | error | `earnings/2026-12-11-reactions.md` |
| 2026-12-11 | Yahoo | fails | `us-stocks-in-play/2026-12-11.md` |
| 2026-12-10 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-10/breadth-snapshot.md` |
| 2026-12-10 | Nasdaq | error | `earnings/2026-12-10-reactions.md` |
| 2026-12-09 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-09/breadth-snapshot.md` |
| 2026-12-09 | Nasdaq | error | `earnings/2026-12-09-reactions.md` |
| 2026-12-08 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-08/breadth-snapshot.md` |
| 2026-12-08 | Nasdaq | error | `earnings/2026-12-08-reactions.md` |
| 2026-12-07 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-07/breadth-snapshot.md` |
| 2026-12-07 | Nasdaq | error | `earnings/2026-12-07-reactions.md` |
| 2026-12-06 | BLS / DOL release | blocked | `macro-calendar/2026-12-06-week-ahead.md` |
| 2026-12-06 | Cboe delayed-quote CDN | 403 | `weekly/2026-12-06-preview-tldr.md` |
| 2026-12-06 | Cboe delayed-quote CDN | 429 | `weekly/2026-12-06-preview-tldr.md` |
| 2026-12-04 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-04/breadth-snapshot.md` |
| 2026-12-04 | Nasdaq | error | `earnings/2026-12-04-reactions.md` |
| 2026-12-04 | SEC / EDGAR | fails | `ntrt/2026-12-04.md` |
| 2026-12-04 | Yahoo | 429 | `asia-pre-market/2026-12-04.md` |
| 2026-12-04 | Yahoo | rate-limit | `asia-pre-market/2026-12-04.md` |
| 2026-12-03 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-03/breadth-snapshot.md` |
| 2026-12-03 | Nasdaq | error | `earnings/2026-12-03-reactions.md` |
| 2026-12-03 | shibui | error | `cross-asset/2026-12-03.md` |
| 2026-12-02 | Cboe delayed-quote CDN | 403 | `daily-briefs/2026-12-02-pre-market.md` |
| 2026-12-02 | Nasdaq | error | `earnings/2026-12-02-reactions.md` |
| 2026-12-02 | Yahoo | blocked | `asia-pre-market/2026-12-02.md` |
| 2026-12-02 | Yahoo | rate-limit | `asia-pre-market/2026-12-02.md` |
| 2026-12-02 | Yahoo | unreachable | `asia-pre-market/2026-12-02.md` |
| 2026-12-02 | shibui | error | `cross-asset/2026-12-02.md` |
| 2026-12-01 | Cboe delayed-quote CDN | 403 | `daily-screens/2026-12-01/breadth-snapshot.md` |
| 2026-12-01 | Nasdaq | error | `earnings/2026-12-01-reactions.md` |

