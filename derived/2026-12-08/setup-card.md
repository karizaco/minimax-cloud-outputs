# Setup card — published 2026-12-08

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-09 · **Covers:** 0 stalk name(s), 6 Tier-A name(s); entry session not yet settled · read-only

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
| Screen | `2026-12-07` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-08` | the settled close on the day the card was published |
| Entry | `not yet settled` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 48.66 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 6.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| CELH | tier-a | hernandez|peoplewish|stockbee | 35.69 | 35.10 | -1.65 | — | — | no morning row | — | none |
| CHTR | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 160.02 | 178.39 | +11.48 | — | — | no morning row | — | gap-up ready |
| LAES | tier-a | peoplewish|qullamaggie|stockbee | 3.72 | 2.93 | -21.24 | — | — | no morning row | — | none |
| MOD | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 189.06 | 204.57 | +8.20 | +4.70 | extended | not_looked_up | — | none |
| NUAI | tier-a | peoplewish|qullamaggie|stockbee | 5.73 | 5.63 | -1.66 | — | — | no morning row | — | none |
| RBLX | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 64.50 | 68.43 | +6.09 | — | — | no morning row | — | none |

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
| COGT | -30.86 | -31.93 | extended | no |
| USNA | +20.92 | +13.73 | held | no |
| ZBIO | +5.33 | +4.76 | held | no |
| MOD | +4.70 | +8.36 | extended | yes |
| LIME | -4.28 | -7.77 | extended | no |
| SITM | +3.19 | +2.77 | held | no |
| VICR | +3.15 | +1.67 | held | no |
| AAON | +2.55 | +6.10 | extended | no |
| ACCV | +2.47 | +4.43 | extended | no |
| META | +2.43 | +1.48 | held | no |
| KRMN | +2.38 | +2.59 | held | no |
| VRT | +2.23 | +2.29 | held | no |
| XE | +2.16 | +1.08 | held | no |
| LUNR | +2.13 | +1.32 | held | no |
| LEU | +2.12 | +3.29 | extended | no |
| RBRK | +2.07 | +8.51 | extended | no |
| INOD | +2.07 | +2.37 | extended | no |
| BAH | +2.06 | +3.31 | extended | no |
| FTNT | +2.00 | +9.62 | extended | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

