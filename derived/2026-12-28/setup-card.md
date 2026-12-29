# Setup card — published 2026-12-28

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-29 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session not yet settled · read-only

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
| Screen | `2026-12-24` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-28` | the settled close on the day the card was published |
| Entry | `not yet settled` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 61.26 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| AGLT | tier-a | peoplewish|qullamaggie|stockbee | 17.86 | 15.86 | -11.20 | -4.12 | extended | not_looked_up | — | none |
| ONDS | tier-a | peoplewish|qullamaggie|stockbee | 5.17 | 4.94 | -4.45 | — | — | no morning row | — | none |
| SNDK | tier-a | jeff_sun|peoplewish|stockbee | 87.46 | 87.70 | +0.27 | -4.36 | faded | not_looked_up | — | none |
| USAR | tier-a | jeff_sun|peoplewish|stockbee | 6.09 | 6.89 | +13.13 | +9.11 | extended | not_looked_up | — | gap-up ready |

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
| USAR | +9.11 | +13.13 | extended | yes |
| UAMY | +6.93 | +13.87 | extended | no |
| UUUU | +6.52 | +5.78 | held | no |
| SMCI | -6.29 | -3.43 | held | no |
| ABTC | -5.72 | -4.87 | held | no |
| AXTI | -5.48 | -3.72 | held | no |
| CBRS | -5.41 | -5.10 | held | no |
| ATER | -5.24 | -41.27 | extended | no |
| EROC | -5.10 | -4.11 | held | no |
| RGTI | -5.01 | -5.10 | held | no |
| MSTR | -4.37 | -3.49 | held | no |
| COIN | -4.21 | -3.56 | held | no |
| AGLT | -4.12 | -11.20 | extended | yes |
| BMNR | -4.09 | -2.99 | held | no |
| DELL | -4.01 | -3.27 | held | no |
| SMTC | -3.94 | -2.23 | held | no |
| ORCL | -3.17 | -1.92 | held | no |
| RCL | -3.14 | -2.29 | held | no |
| MRNA | -2.72 | -6.42 | extended | no |
| VSAT | -2.56 | -2.03 | held | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

