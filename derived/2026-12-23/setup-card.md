# Setup card — published 2026-12-23

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-29 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-12-24 · read-only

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
| Screen | `2026-12-22` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-23` | the settled close on the day the card was published |
| Entry | `2026-12-24` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 50.23 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ASST | tier-a | peoplewish|qullamaggie|stockbee | 10.80 | 11.32 | +4.81 | — | — | no morning row | — | none |
| FLO | tier-a | peoplewish|qullamaggie|stockbee | 5.33 | 4.99 | -6.38 | — | — | no morning row | — | none |
| USAR | tier-a | jeff_sun|peoplewish|stockbee | 5.58 | 5.82 | +4.30 | +7.88 | held | not_looked_up | — | gap-up ready |
| UUUU | tier-a | jeff_sun|peoplewish|stockbee | 6.09 | 6.55 | +7.55 | +5.58 | extended | not_looked_up | — | gap-up ready |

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
| NUAI | +20.96 | +11.94 | held | no |
| HUBG | -12.37 | -11.59 | held | no |
| ALOY | +10.40 | +18.48 | extended | no |
| GLSI | +8.13 | +5.66 | held | no |
| USAR | +7.88 | +4.30 | held | yes |
| UUUU | +5.58 | +7.55 | extended | yes |
| MDXG | +5.48 | +19.86 | extended | no |
| GENB | +4.24 | +4.57 | extended | no |
| KOD | +3.44 | +3.63 | held | no |
| VIR | +2.83 | +2.04 | held | no |
| VERA | +2.47 | +7.63 | extended | no |
| ANT | +2.33 | +10.88 | extended | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

