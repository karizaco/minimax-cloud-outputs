# Setup card — published 2026-11-17

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 2 Tier-A name(s); entry session 2026-11-18 · read-only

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
| Screen | `2026-11-16` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-17` | the settled close on the day the card was published |
| Entry | `2026-11-18` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 34.16 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 2.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| CGON | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 84.78 | 78.94 | -6.89 | — | — | no morning row | — | none |
| SEZL | tier-a | peoplewish|qullamaggie|stockbee | 161.92 | 154.25 | -4.74 | — | — | no morning row | — | none |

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
| LUCK | +14.16 | +25.90 | extended | no |
| ALAB | +4.99 | +4.60 | held | no |
| CRDO | +4.90 | +2.73 | held | no |
| CIEN | +4.83 | +2.76 | held | no |
| PRG | -3.94 | -2.35 | held | no |
| FORM | +3.36 | +2.33 | held | no |
| GLW | +3.12 | +2.17 | held | no |
| SMTC | +2.84 | +1.43 | held | no |
| VIAV | +2.68 | +3.62 | extended | no |
| UNH | -2.60 | -5.41 | extended | no |
| CVS | -2.46 | -3.16 | extended | no |
| QNT | +2.36 | +4.03 | extended | no |
| WOLF | +2.33 | +2.29 | held | no |
| BELFB | +2.29 | +4.80 | extended | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

