# Setup card — published 2026-11-19

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 5 Tier-A name(s); entry session 2026-11-20 · read-only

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
| Screen | `2026-11-18` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-19` | the settled close on the day the card was published |
| Entry | `2026-11-20` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 21.20 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 5.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| BRBR | tier-a | jeff_sun|qullamaggie|stockbee | 13.66 | 15.11 | +10.61 | — | — | no morning row | — | none |
| NTSK | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 23.50 | 24.80 | +5.51 | +4.66 | extended | not_looked_up | — | gap-up ready |
| NUAI | tier-a | jeff_sun|qullamaggie|stockbee | 3.99 | 4.28 | +7.27 | — | — | no morning row | — | none |
| OKTA | tier-a | jeff_sun|peoplewish|stockbee | 195.61 | 206.85 | +5.75 | +4.63 | extended | not_looked_up | — | none |
| PANW | tier-a | jeff_sun|peoplewish|stockbee | 339.92 | 361.73 | +6.42 | +9.64 | held | sourced | — | gap-up ready |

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
| UMAC | +7.28 | +5.84 | held | no |
| WDC | +5.67 | +2.98 | held | no |
| RBRK | +5.45 | +4.18 | held | no |
| NTSK | +4.66 | +5.49 | extended | yes |
| OKTA | +4.63 | +5.78 | extended | yes |
| ZS | +4.33 | +3.99 | held | no |
| S | +3.68 | +2.92 | held | no |
| CAKE | -3.37 | -6.50 | extended | no |
| GRAL | +2.82 | +2.64 | held | no |
| MCK | -2.66 | -2.03 | held | no |
| QCOM | +2.35 | +1.38 | held | no |
| TTWO | -2.28 | -3.65 | extended | no |
| LIME | +2.05 | +5.88 | extended | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

