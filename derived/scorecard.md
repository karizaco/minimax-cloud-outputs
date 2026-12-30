# Scorecard — are the routines' calls holding up?

**Source:** derived re-read of `derived/{run-ledger,thesis-score,setup-journal,settle-drift}.csv` and the narrative artifacts' word counts; no source file is modified · **Built:** 2026-12-30 · **Covers:** 11 ISO week(s), 2026-W43 → 2026-W53 · read-only

> **Read this before the tables.**
>
> 1. **Every rate carries its sample and its 95% interval** (Wilson). Two weeks whose
>    intervals overlap are not shown to differ - do not read a change between them.
> 2. **A week under 20 rows is marked `thin`.** It is printed, never compared.
> 3. **These count outcomes of published calls; they do not grade the routines.** A HELD
>    rate is the share of published invalidation levels the next session did not breach -
>    a fact about the level, not advice, and not comparable across contracts.
> 4. **The selection biases of the source views carry through unchanged** - above all,
>    settle-drift only compares rows present in BOTH passes (see `derived/settle-drift.md`).

## Fleet reliability — scheduled routine-days published on schedule

| Week | Expected | Published | Rate | 95% interval |
|---|---|---|---|---|
| 2026-W43 | 56 | 48 | 86% | 74%-93% |
| 2026-W44 | 90 | 76 | 84% | 76%-91% |
| 2026-W45 | 95 | 92 | 97% | 91%-99% |
| 2026-W46 | 108 | 108 | 100% | 97%-100% |
| 2026-W47 | 110 | 110 | 100% | 97%-100% |
| 2026-W48 | 89 | 88 | 99% | 94%-100% |
| 2026-W49 | 112 | 112 | 100% | 97%-100% |
| 2026-W50 | 116 | 110 | 95% | 89%-98% |
| 2026-W51 | 120 | 120 | 100% | 97%-100% |
| 2026-W52 | 98 | 93 | 95% | 89%-98% |
| 2026-W53 | 48 | 48 | 100% | 93%-100% |

**Step change:** 2026-W44 (84%) → 2026-W45 (97%). The intervals do not overlap, so the published rate really moved there. Before reading it as performance, check whether the routine's own rule or wording changed that week - a definition change moves a rate as much as a market does.

**What this shows.** Of the routine-days the schedule expected (holidays excluded, a routine
counted only after its first publication), the share this repo holds. It does **not** say
whether a run was on time - that is the run records' job, from 2026-12-28 - and a missing
artifact may be a run that fired and failed to push.

## Thesis verdicts — the invalidation contract's HELD rate

| Week | Briefs | Judged | HELD | HELD rate | 95% interval |  |
|---|---|---|---|---|---|---|
| 2026-W45 | 1 | 110 | 67 | 61% | 52%-70% |  |
| 2026-W46 | 5 | 244 | 143 | 59% | 52%-65% |  |
| 2026-W47 | 5 | 109 | 3 | 3% | 1%-8% |  |
| 2026-W48 | 4 | 120 | 2 | 2% | 0%-6% |  |
| 2026-W49 | 5 | 71 | 10 | 14% | 8%-24% |  |
| 2026-W50 | 5 | 107 | 4 | 4% | 1%-9% |  |
| 2026-W51 | 5 | 75 | 1 | 1% | 0%-7% |  |
| 2026-W52 | 4 | 107 | 15 | 14% | 9%-22% |  |
| 2026-W53 | 2 | 53 | 8 | 15% | 8%-27% |  |

**Step changes:** 2026-W46 (59%) → 2026-W47 (3%); 2026-W48 (2%) → 2026-W49 (14%); 2026-W51 (1%) → 2026-W52 (14%). The intervals do not overlap, so the HELD rate really moved there. Before reading it as performance, check whether the routine's own rule or wording changed that week - a definition change moves a rate as much as a market does.

**What this shows.** For each week's pre-market briefs, the share of judged names whose
published invalidation level held through the next session (UNJUDGED names are excluded,
not counted as breaks). It does **not** show whether holding was the brief's prediction -
an invalidation level is a risk line, so a low rate is not a 'wrong' brief. Read the trend
only where the intervals separate; the brief-count column says how many briefs scored at
all (`derived/thesis-score.md` lists the many that published no verdict table).

## Setup journal — did the next session close up?

| Week | Scored setups | Next close up | Share up | 95% interval | Median next change % |  |
|---|---|---|---|---|---|---|
| 2026-W43 | 96 | 40 | 42% | 32%-52% | -0.43 |  |
| 2026-W44 | 149 | 57 | 38% | 31%-46% | -0.79 |  |
| 2026-W45 | 149 | 81 | 54% | 46%-62% | +0.34 |  |
| 2026-W46 | 14 | 7 | 50% | 27%-73% | -0.30 | thin |
| 2026-W47 | 18 | 8 | 44% | 25%-66% | -1.27 | thin |
| 2026-W48 | 20 | 8 | 40% | 22%-61% | -0.37 |  |
| 2026-W49 | 23 | 10 | 43% | 26%-63% | -0.66 |  |
| 2026-W50 | 22 | 12 | 55% | 35%-73% | +0.12 |  |
| 2026-W51 | 16 | 10 | 62% | 39%-82% | +1.83 | thin |
| 2026-W52 | 15 | 7 | 47% | 25%-70% | -0.21 | thin |
| 2026-W53 | 4 | 2 | 50% | 15%-85% | -0.27 | thin |

**Step change:** 2026-W44 (38%) → 2026-W45 (54%). The intervals do not overlap, so the share up really moved there. Before reading it as performance, check whether the routine's own rule or wording changed that week - a definition change moves a rate as much as a market does.

**What this shows.** Of the Tier-A and Stalk setups the sweep published, the share whose
next session closed above the observation close. A coin would land near 50%; an interval
that contains 50% is a week with no evidence either way. It is a path count, not a result
to copy - see `derived/setup-journal.md` for the per-stylist split.

## Settle drift — EU/UK rows that moved more than 1 pp after the 08:00 ET scan

| Week | Compared rows | Moved > 1 pp | Share | 95% interval | Faded or reversed |  |
|---|---|---|---|---|---|---|
| 2026-W46 | 58 | 26 | 45% | 33%-58% | 4 |  |
| 2026-W47 | 84 | 46 | 55% | 44%-65% | 7 |  |
| 2026-W48 | 67 | 49 | 73% | 61%-82% | 9 |  |
| 2026-W49 | 93 | 44 | 47% | 37%-57% | 13 |  |
| 2026-W50 | 81 | 48 | 59% | 48%-69% | 11 |  |
| 2026-W51 | 86 | 44 | 51% | 41%-61% | 12 |  |
| 2026-W52 | 86 | 27 | 31% | 23%-42% | 9 |  |
| 2026-W53 | 19 | 8 | 42% | 23%-64% | 1 | thin |

**Step change:** 2026-W48 (73%) → 2026-W49 (47%). The intervals do not overlap, so the drift share really moved there. Before reading it as performance, check whether the routine's own rule or wording changed that week - a definition change moves a rate as much as a market does.

**What this shows.** How often the morning EU/UK move a reader saw at 08:00 ET was more
than a point away by the 12:15 ET settle. It does **not** count the rows that faded out of
the settled table entirely (about 39% of morning rows over the archive), so it understates
fading - the share is a floor on how much the morning print can move, not an estimate.

## Reading load — how much the fleet asks a reader to read per session

| Week | Sessions | Median words / session | ≈ minutes at 250 wpm |
|---|---|---|---|
| 2026-W43 | 5 | 28,818 | 115 |
| 2026-W44 | 5 | 74,319 | 297 |
| 2026-W45 | 5 | 87,813 | 351 |
| 2026-W46 | 5 | 149,365 | 597 |
| 2026-W47 | 5 | 171,573 | 686 |
| 2026-W48 | 4 | 182,654 | 731 |
| 2026-W49 | 5 | 164,661 | 659 |
| 2026-W50 | 5 | 170,166 | 681 |
| 2026-W51 | 5 | 184,768 | 739 |
| 2026-W52 | 4 | 155,127 | 621 |
| 2026-W53 | 2 | 141,471 | 566 |

**What this shows.** The words of narrative markdown the routines published per trading
session (skip markers, `_`-prefixed scratch files and `derived/` excluded). It is the
measure for the ARTIFACT LAYOUT rule added to the fleet's shared instructions on
2026-12-27 - an at-a-glance block, eight-column tables, a sentence said once. If that rule
works, this number falls from the week of 2026-12-28; if it does not, it is the evidence.
It says nothing about whether the words are useful - only how many there are.

## Method and caveats

| Field | Value |
|---|---|
| Interval | Wilson score, z = 1.96 |
| Thin week | fewer than 20 rows |
| Week | ISO week of the session the row belongs to (brief date, publication date, settle date) |
| Reading load | `str.split()` word count of every dated `.md` in the narrative families |

