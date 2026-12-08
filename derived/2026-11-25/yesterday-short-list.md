# Yesterday's short list — did it show up this morning?

**Source:** derived join of daily-screens/<prior>/tier-a.csv to the morning feed (no source file is modified) · **Built:** 2026-12-08 · **Covers:** 2026-11-25 morning, prior board 2026-11-24, 8 name(s) · read-only

> **Read this before the table.**
>
> This is a follow-up, not a demand that the two lists match. The evening
> list and the morning feed are different jobs. The question is whether
> yesterday's lead names were in this morning's feed at all, and whether
> any that were there were past the 3% line the morning brief treats as a gap.
>
> `gapping` means the morning print was at least 3% either way. `under the line`
> means the name was in a feed but the print was smaller than that.
> `not in the feed` means none of the morning feeds quoted the name. It does
> not mean the name was flat. It means nobody quoted it.

Prior board: `2026-11-24`.
Ticker column: symbol.
Feeds consulted: the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)); the gap brief's 3% band (`ntrt/2026-11-25.csv`); the brief's own screen (`daily-briefs/2026-11-25-pre-market.csv`).

| Status | Names |
|---|---|
| gapping | 7 |
| under the line | 0 |
| not in the feed | 1 |

| Ticker | Yesterday's move | This morning | Status | Feed |
|---|---|---|---|---|
| ALAB | -13.88% | -7.54% | gapping | the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)) |
| CRWV | -11.85% | -8.16% | gapping | the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)) |
| DELL | -11.83% | -9.20% | gapping | the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)) |
| LITE | -10.52% | -7.75% | gapping | the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)) |
| NVDA | -5.86% | -7.32% | gapping | the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)) |
| SITM | -13.79% | -5.98% | gapping | the gap brief's 3% band (`ntrt/2026-11-25.csv`) |
| SMTC | -16.97% | -6.32% | gapping | the pre-open tape (`preopen-feed/2026-11-25-0950.jsonl` and 1 earlier checkpoint(s)) |
| KYMR | +15.66% | — | not in the feed | no feed quoted it |

A blank yesterday move means that board did not publish one. A blank morning
print means the name was not in the feed, which is the status, not a zero.
The feed column names where each print came from; a name quoted by more than
one feed is shown from the LATEST feed that quoted it, because "was it
gapping?" is answered by the most recent print.

