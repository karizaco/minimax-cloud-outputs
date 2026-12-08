# Setup card — published 2026-11-18

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-11-19 · read-only

> **Read this before the table.**
>
> 1. **This is not a routine output.** The MiniMax agent keeps writing
>    `daily-screens/`, `earnings/` and `us-eod/`. This card only joins them.
> 2. **No direction and no size.** `held`, `faded` and `reversed` describe
>    a session path. They are not an instruction.
> 3. **The tradeable moment is the next open after this card's date,**
>    not the close the screen describes. See the session clock.

## Session clock

| Clock | Session | What the numbers on that clock describe |
|---|---|---|
| Screen | `2026-11-17` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-18` | the settled close on the day the card was published |
| Entry | `2026-11-19` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 32.01 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ALAB | tier-a | jeff_sun|peoplewish|stockbee | 211.60 | 216.75 | +2.43 | +2.41 | held | not_looked_up | — | none |
| BRBR | tier-a | jeff_sun|qullamaggie|stockbee | 11.01 | 13.66 | +24.07 | +8.99 | extended | sourced | — | gap-up ready |
| RYTM | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 116.61 | 119.04 | +2.08 | — | — | no morning row | — | none |
| SLS | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 19.15 | 17.95 | -6.27 | — | — | no morning row | — | none |

**What the tag columns mean.** `Tags published` is copied from the screen CSV
when that file has a `setup_tags` column — only some dates do. `Tags recomputed`
is calculated here from `us-eod/` bars. `none` there does not mean the routine
found no tag. Compression needs 50 sessions and MACD is not in `us-eod/` at all,
so those two are never recomputed. The blocked list is in `setup-card.csv`.

## Unchecked gaps that held

Morning `PRE_GAP` names the scanner marked as not looked up, whose gap
then held or extended into the observation close. Sorted by the size of
the morning gap. **Not checked is not the same as no catalyst.**

| Ticker | Morning gap | Observation chg | Path | Also on Stalk or Tier-A |
|---|---|---|---|---|
| AAOI | -9.95 | -9.80 | held | no |
| TTWO | +6.05 | +6.23 | held | no |
| SVRA | +5.79 | +5.36 | held | no |
| PRMB | -5.36 | -5.40 | held | no |
| NEM | -3.74 | -6.11 | extended | no |
| SCCO | -3.36 | -5.92 | extended | no |
| BELFB | +3.35 | +3.39 | held | no |
| FCX | -3.24 | -7.03 | extended | no |
| IE | -3.17 | -5.24 | extended | no |
| SMMT | -3.09 | -1.59 | held | no |
| FIX | +2.45 | +3.54 | extended | no |
| ALAB | +2.41 | +2.46 | held | yes |
| STX | +2.38 | +2.28 | held | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

