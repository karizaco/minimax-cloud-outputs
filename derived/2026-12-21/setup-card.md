# Setup card — published 2026-12-21

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2027-01-01 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-12-22 · read-only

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
| Screen | `2026-12-18` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-21` | the settled close on the day the card was published |
| Entry | `2026-12-22` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 43.74 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ANT | tier-a | peoplewish|qullamaggie|stockbee | 155.07 | 148.50 | -4.24 | -2.24 | extended | not_looked_up | — | none |
| LAES | tier-a | peoplewish|qullamaggie|stockbee | 3.26 | 2.95 | -9.51 | — | — | no morning row | — | none |
| QNT | tier-a | peoplewish|qullamaggie|stockbee | 67.70 | 67.00 | -1.03 | — | — | no morning row | — | none |
| RGTI | tier-a | peoplewish|qullamaggie|stockbee | 13.21 | 12.78 | -3.26 | — | — | no morning row | — | none |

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
| CARS | +30.71 | +31.96 | extended | no |
| VKTX | -17.64 | -27.72 | extended | no |
| XE | +16.07 | +9.25 | held | no |
| MLYS | +9.18 | +8.23 | held | no |
| TWST | +9.16 | +6.59 | held | no |
| DNA | +7.98 | +4.95 | held | no |
| ONDS | +7.31 | +10.04 | extended | no |
| AGLT | +7.26 | +19.87 | extended | no |
| COCO | -4.73 | -12.32 | extended | no |
| U | +4.37 | +8.39 | extended | no |
| SDGR | +3.56 | +9.37 | extended | no |
| GOOG | +3.51 | +2.62 | held | no |
| GOOGL | +3.51 | +2.73 | held | no |
| IOND | +3.41 | +1.86 | held | no |
| GENB | +3.30 | +2.58 | held | no |
| WGS | +3.00 | +4.55 | extended | no |
| RBRK | +2.80 | +6.17 | extended | no |
| RPD | +2.69 | +1.43 | held | no |
| CNXC | -2.47 | -1.75 | held | no |
| MARA | -2.35 | -9.32 | extended | no |
| ANT | -2.24 | -4.25 | extended | yes |
| SAIL | +2.12 | +4.89 | extended | no |
| FIVN | +2.00 | +2.08 | held | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

