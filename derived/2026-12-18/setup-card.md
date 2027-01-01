# Setup card — published 2026-12-18

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2027-01-01 · **Covers:** 0 stalk name(s), 2 Tier-A name(s); entry session 2026-12-21 · read-only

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
| Screen | `2026-12-17` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-18` | the settled close on the day the card was published |
| Entry | `2026-12-21` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 41.31 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 2.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ALAB | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 237.81 | 240.62 | +1.18 | — | — | no morning row | — | none |
| WOLF | tier-a | peoplewish|qullamaggie|stockbee | 29.58 | 30.40 | +2.77 | — | — | no morning row | — | none |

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
| PRGS | -13.31 | -21.74 | extended | no |
| NEXT | +7.94 | +8.47 | extended | no |
| LIS | +6.53 | +54.82 | extended | no |
| MU | -5.56 | -6.21 | extended | no |
| WGO | -5.52 | -6.00 | extended | no |
| SNDK | -5.32 | -4.38 | held | no |
| AAOI | -3.41 | -4.94 | extended | no |
| KMX | +3.22 | +7.17 | extended | no |
| PANW | +2.68 | +4.61 | extended | no |
| MXL | -2.63 | -2.70 | held | no |
| ICHR | -2.59 | -2.95 | extended | no |
| AMKR | -2.43 | -1.22 | held | no |
| VIAV | -2.41 | -2.06 | held | no |
| LITE | -2.29 | -1.17 | held | no |
| CRDO | -2.24 | -4.39 | extended | no |
| STDN | +2.21 | +3.94 | extended | no |
| CRWD | +2.11 | +5.81 | extended | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

