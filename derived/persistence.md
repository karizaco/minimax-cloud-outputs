# Persistence — how long a name stays on the board

**Source:** derived join over daily-screens/<date>/{tier-a,focus}.csv (no source file is modified) · **Built:** 2026-12-29 · **Covers:** boards dated 2026-10-22 → 2026-12-28 (44 dates) · read-only

> **Deviations, stated up front.**
> 
> 1. **This file is not written by a cron.** It is derived from artifacts that are.
>    It is as current as the newest dated directory when it was built, and it will not
>    update itself when the next screen lands. Regenerate with
>    `python3 scripts/build_persistence.py`.
> 2. **It does not modify `daily-sweep.md`.** The streak column a reader wants in the
>    sweep lives here instead, because that file is a cron product and this builder
>    must not become a second writer on it.
> 3. **29 date(s) published no readable Tier-A board** and are not counted
>    as boards — see *Coverage* below. A streak spanning one of them is not broken
>    by a run that produced nothing.

## What this says

Across 44 Tier-A boards the names that recur are:

| Ticker | Days on Tier-A | First seen | Last seen | Current streak | Longest streak |
|---|---|---|---|---|---|
| LAES | 5 | 2026-12-03 | 2026-12-21 | 0 | 2 |
| MRNA | 4 | 2026-10-30 | 2026-11-06 | 0 | 2 |
| NTSK | 4 | 2026-10-28 | 2026-12-04 | 0 | 2 |
| QNT | 4 | 2026-11-11 | 2026-12-21 | 0 | 2 |
| NUAI | 4 | 2026-11-19 | 2026-12-24 | 0 | 1 |
| SHAZ | 4 | 2026-11-12 | 2026-12-24 | 0 | 1 |
| CDNA | 3 | 2026-10-30 | 2026-11-04 | 0 | 2 |
| CHTR | 3 | 2026-11-27 | 2026-12-09 | 0 | 2 |
| FIGS | 3 | 2026-10-29 | 2026-11-03 | 0 | 2 |
| FTAI | 3 | 2026-10-30 | 2026-11-04 | 0 | 2 |

The table above is a **count of appearances**, not a judgement about the names.
A name on a long streak has been converging across several screens; a name with
`days 1` appeared once and may not be back. The two are different signals and a
single-day sweep cannot tell them apart.

### New to the 2026-12-28 board

| Ticker | Board |
|---|---|
| AGLT | tier-a |
| ONDS | tier-a |
| SNDK | tier-a |
| USAR | tier-a |
| AGLT | focus |
| ANT | focus |
| CMRC | focus |
| GLXY | focus |
| IREN | focus |
| MSTR | focus |
| NVDA | focus |
| ONDS | focus |
| QMCO | focus |
| SNDK | focus |
| USAR | focus |
| XIFR | focus |

### Off the board as of 2026-12-28

The mirror of the arrivals table: what left, and after how long.

| Ticker | Board | Last seen | Streak at exit | Days on board |
|---|---|---|---|---|
| ALM | tier-a | 2026-12-24 | 1 | 1 |
| ERAS | tier-a | 2026-12-24 | 1 | 1 |
| NUAI | tier-a | 2026-12-24 | 1 | 4 |
| SHAZ | tier-a | 2026-12-24 | 1 | 4 |
| UUUU | tier-a | 2026-12-24 | 2 | 2 |
| ABVX | focus | 2026-12-24 | 1 | 2 |
| ALM | focus | 2026-12-24 | 1 | 2 |
| ALOY | focus | 2026-12-24 | 1 | 1 |
| BHF | focus | 2026-12-24 | 1 | 1 |
| BRUN | focus | 2026-12-24 | 1 | 2 |
| CRWV | focus | 2026-12-24 | 1 | 4 |
| ERAS | focus | 2026-12-24 | 1 | 1 |
| HYMC | focus | 2026-12-24 | 1 | 1 |
| MDXG | focus | 2026-12-24 | 1 | 1 |
| NUAI | focus | 2026-12-24 | 1 | 5 |
| SHAZ | focus | 2026-12-24 | 1 | 5 |
| UUUU | focus | 2026-12-24 | 2 | 3 |

## The latest board, with streaks

Tier-A on 2026-12-28, with the persistence column a sweep table does not carry.

| Ticker | Days on Tier-A | Current streak | Longest streak | Focus days |
|---|---|---|---|---|
| AGLT | 2 | 1 | 1 | 3 |
| ONDS | 2 | 1 | 1 | 2 |
| SNDK | 2 | 1 | 1 | 4 |
| USAR | 2 | 1 | 1 | 3 |

## Coverage

| Board | Dated directories | Readable boards |
|---|---|---|
| tier-a | 73 | 44 |
| focus | 73 | 44 |

Dates that published no readable Tier-A board:

| Date | Why it is not counted |
|---|---|
| 2026-09-28 | no tier-a.csv |
| 2026-09-29 | no tier-a.csv |
| 2026-09-30 | no tier-a.csv |
| 2026-10-01 | no tier-a.csv |
| 2026-10-02 | no tier-a.csv |
| 2026-10-03 | no tier-a.csv |
| 2026-10-05 | no tier-a.csv |
| 2026-10-06 | no tier-a.csv |
| 2026-10-07 | no tier-a.csv |
| 2026-10-08 | no tier-a.csv |
| 2026-10-09 | no tier-a.csv |
| 2026-10-12 | no tier-a.csv |
| 2026-10-16 | no tier-a.csv |
| 2026-10-19 | no tier-a.csv (tier-a.md exists - the run published no rows) |
| 2026-10-20 | no tier-a.csv |
| 2026-10-21 | no tier-a.csv |
| 2026-10-24 | no tier-a.csv |
| 2026-10-31 | no tier-a.csv |
| 2026-11-07 | no tier-a.csv |
| 2026-11-09 | no tier-a.csv (tier-a.md exists - the run published no rows) |
| 2026-11-14 | no tier-a.csv |
| 2026-11-21 | no tier-a.csv |
| 2026-11-28 | no tier-a.csv |
| 2026-12-05 | no tier-a.csv |
| 2026-12-11 | no tier-a.csv |
| 2026-12-12 | no tier-a.csv |
| 2026-12-19 | no tier-a.csv |
| 2026-12-26 | no tier-a.csv |
| 2026-12-29 | no tier-a.csv |

## How to read it

`persistence.json` beside this file carries the same join with every date a
name appeared.
The rule for this artifact is the one the decision-record contract states:
**it joins, it does not restate.** Every value here is a count or a date copied
from a dated CSV. No name is scored, ranked or interpreted.

Column drift the builder tolerates, and reports rather than hides: the ticker is
`symbol` on 2026-10-22/23 and 2026-11-04 onward, `ticker` on 2026-10-28 through
2026-11-03, and `name` on 2026-10-26/27 where that column holds symbols.

