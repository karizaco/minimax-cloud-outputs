# Setup card — published 2026-12-09

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-27 · **Covers:** 0 stalk name(s), 6 Tier-A name(s); entry session 2026-12-10 · read-only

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
| Screen | `2026-12-08` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-09` | the settled close on the day the card was published |
| Entry | `2026-12-10` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 55.17 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 6.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| APP | tier-a | jeff_sun|peoplewish|stockbee | 433.38 | 437.00 | +0.84 | — | — | no morning row | — | none |
| CHTR | tier-a | peoplewish|qullamaggie|stockbee | 178.39 | 182.07 | +2.06 | — | — | no morning row | — | none |
| FSLY | tier-a | peoplewish|qullamaggie|stockbee | 20.67 | 19.52 | -5.56 | -2.85 | extended | not_looked_up | — | none |
| FTNT | tier-a | peoplewish|qullamaggie|stockbee | 184.56 | 175.81 | -4.74 | -2.47 | extended | not_looked_up | — | none |
| LUMN | tier-a | jeff_sun|peoplewish|stockbee | 4.27 | 4.66 | +9.13 | — | — | no morning row | — | none |
| SAIL | tier-a | peoplewish|qullamaggie|stockbee | 26.19 | 23.94 | -8.59 | -6.01 | extended | sourced | — | none |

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
| MBX | +30.67 | +63.87 | extended | no |
| MOD | +24.00 | +22.72 | held | no |
| DNTH | +20.66 | +20.97 | extended | no |
| ASPN | -13.13 | -9.31 | held | no |
| NRIX | +9.57 | +14.40 | extended | no |
| AGXI | -9.33 | -56.32 | extended | no |
| ATEN | -8.50 | -6.27 | held | no |
| ASST | +6.34 | +7.68 | extended | no |
| ORA | -6.17 | -9.66 | extended | no |
| ANNX | +5.93 | +4.04 | held | no |
| NET | -5.32 | -6.94 | extended | no |
| BHVN | +4.00 | +2.94 | held | no |
| AAON | +3.77 | +4.12 | extended | no |
| CRWD | -2.89 | -4.16 | extended | no |
| FSLY | -2.85 | -5.61 | extended | yes |
| MSFT | -2.66 | -3.96 | extended | no |
| TENB | -2.57 | -3.86 | extended | no |
| ZS | -2.56 | -4.28 | extended | no |
| RPD | -2.53 | -12.96 | extended | no |
| OC | +2.50 | +4.50 | extended | no |
| RBRK | -2.50 | -8.51 | extended | no |
| FTNT | -2.47 | -4.77 | extended | yes |
| PANW | -2.44 | -3.23 | extended | no |
| FROG | -2.42 | -9.26 | extended | no |
| OBX | +2.36 | +2.03 | held | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

