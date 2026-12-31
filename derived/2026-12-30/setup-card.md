# Setup card — published 2026-12-30

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-31 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session not yet settled · read-only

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
| Screen | `2026-12-29` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-30` | the settled close on the day the card was published |
| Entry | `not yet settled` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 47.84 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| IONQ | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 32.05 | 33.92 | +5.83 | +2.81 | extended | not_looked_up | — | none |
| OKTA | tier-a | jeff_sun|peoplewish|stockbee | 242.50 | 254.05 | +4.76 | +3.76 | extended | not_looked_up | — | none |
| S | tier-a | jeff_sun|qullamaggie|stockbee | 36.58 | 39.41 | +7.74 | +3.77 | extended | not_looked_up | — | none |
| USAR | tier-a | peoplewish|qullamaggie|stockbee | 7.24 | 6.63 | -8.43 | — | — | no morning row | — | none |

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
| CYPH | +11.09 | +24.30 | extended | no |
| RPD | +4.66 | +5.01 | extended | no |
| AKAM | +3.89 | +2.71 | held | no |
| S | +3.77 | +7.74 | extended | yes |
| OKTA | +3.76 | +4.78 | extended | yes |
| RBRK | +3.43 | +10.17 | extended | no |
| CRWD | +3.32 | +3.42 | held | no |
| PANW | +3.07 | +2.99 | held | no |
| FTNT | +2.88 | +3.27 | extended | no |
| IONQ | +2.81 | +5.83 | extended | yes |
| NET | +2.48 | +4.91 | extended | no |
| FROG | +2.42 | +3.32 | extended | no |
| ANT | +2.20 | +2.06 | held | no |
| CSCO | +2.13 | +1.78 | held | no |
| BOOT | -2.00 | -2.01 | held | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

