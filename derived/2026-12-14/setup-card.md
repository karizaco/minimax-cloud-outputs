# Setup card — published 2026-12-14

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-30 · **Covers:** 0 stalk name(s), 2 Tier-A name(s); entry session 2026-12-15 · read-only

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
| Screen | `2026-12-11` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-14` | the settled close on the day the card was published |
| Entry | `2026-12-15` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 28.44 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 2.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| LSCC | tier-a | jeff_sun|peoplewish|stockbee | 149.03 | 153.72 | +3.15 | +2.73 | extended | not_looked_up | — | none |
| SHOP | tier-a | jeff_sun|peoplewish|stockbee | 161.28 | 164.23 | +1.83 | — | — | no morning row | — | none |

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
| FISN | -21.76 | -21.96 | held | no |
| KODK | +13.97 | +11.48 | held | no |
| ORKA | +13.62 | +16.30 | extended | no |
| CRMD | +12.97 | +6.50 | held | no |
| BHF | +9.00 | +9.87 | extended | no |
| BMY | -8.12 | -8.40 | extended | no |
| METC | +6.13 | +4.68 | held | no |
| PRM | +5.88 | +11.47 | extended | no |
| VNDA | -5.00 | -10.65 | extended | no |
| SVV | +4.53 | +3.79 | held | no |
| LNC | +3.89 | +7.36 | extended | no |
| PFG | +3.84 | +5.01 | extended | no |
| BA | -3.83 | -5.44 | extended | no |
| CTY | +3.65 | +9.66 | extended | no |
| AUGO | -3.27 | -6.09 | extended | no |
| ACHC | +2.98 | +2.29 | held | no |
| LSCC | +2.73 | +3.09 | extended | yes |
| GE | -2.68 | -2.22 | held | no |
| SCCO | -2.50 | -5.29 | extended | no |
| GEV | +2.49 | +2.77 | extended | no |
| HBAN | +2.06 | +1.27 | held | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

