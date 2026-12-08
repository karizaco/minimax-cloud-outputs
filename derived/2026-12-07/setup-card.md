# Setup card — published 2026-12-07

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 5 Tier-A name(s); entry session not yet settled · read-only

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
| Screen | `2026-12-04` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-07` | the settled close on the day the card was published |
| Entry | `not yet settled` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 54.61 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 5.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| AKAM | tier-a | peoplewish|qullamaggie|stockbee | 108.82 | 107.22 | -1.47 | — | — | no morning row | — | none |
| ETON | tier-a | peoplewish|qullamaggie|stockbee | 72.16 | 61.54 | -14.72 | — | — | no morning row | — | none |
| PBLS | tier-a | hernandez|peoplewish|stockbee | 41.88 | 36.56 | -12.70 | — | — | no morning row | — | none |
| RBLX | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 59.74 | 64.50 | +7.97 | +6.14 | extended | not_looked_up | — | gap-up ready |
| S | tier-a | peoplewish|qullamaggie|stockbee | 31.89 | 32.22 | +1.03 | — | — | no morning row | — | none |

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
| MOD | +47.23 | +32.38 | held | no |
| BHF | -14.87 | -18.42 | extended | no |
| TSLA | -8.65 | -10.33 | extended | no |
| SNDK | -7.12 | -11.35 | extended | no |
| CRWV | -6.30 | -5.57 | held | no |
| SHAZ | -6.29 | -6.50 | held | no |
| RBLX | +6.14 | +8.00 | extended | yes |
| MU | -5.99 | -6.82 | extended | no |
| AEHR | -5.62 | -10.82 | extended | no |
| BE | -5.57 | -9.46 | extended | no |
| NVDA | -5.46 | -5.63 | held | no |
| AAOI | -5.43 | -9.63 | extended | no |
| AMD | -5.42 | -4.84 | held | no |
| COHU | -5.26 | -4.72 | held | no |
| TTMI | -5.24 | -7.93 | extended | no |
| ADIG | -5.17 | -8.02 | extended | no |
| AXTI | -5.15 | -8.17 | extended | no |
| LITE | -5.14 | -4.36 | held | no |
| QBTS | +5.04 | +3.58 | held | no |
| WOLF | -5.02 | -7.23 | extended | no |
| GEV | -4.99 | -6.83 | extended | no |
| APLD | -4.76 | -8.91 | extended | no |
| MXL | -4.74 | -8.15 | extended | no |
| VRT | -4.67 | -8.72 | extended | no |
| PENG | -4.66 | -6.99 | extended | no |

79 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

