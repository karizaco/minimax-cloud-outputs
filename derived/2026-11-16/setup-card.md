# Setup card — published 2026-11-16

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 3 Tier-A name(s); entry session 2026-11-17 · read-only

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
| Screen | `2026-11-13` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-16` | the settled close on the day the card was published |
| Entry | `2026-11-17` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 43.93 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 3.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | tier-a | peoplewish|qullamaggie|stockbee | 108.72 | 100.99 | -7.11 | -4.25 | extended | sourced | — | none |
| CGON | tier-a | hernandez|jeff_sun|peoplewish|qullamaggie|stockbee | 74.40 | 84.78 | +13.95 | — | — | no morning row | — | gap-up ready |
| MOD | tier-a | peoplewish|qullamaggie|stockbee | 135.66 | 130.55 | -3.77 | -2.11 | extended | not_looked_up | — | none |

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
| SMMT | -13.00 | -16.47 | extended | no |
| BNC | -11.11 | -14.49 | extended | no |
| ASST | -9.41 | -11.94 | extended | no |
| FWDI | -9.31 | -13.66 | extended | no |
| MSTR | -8.39 | -7.71 | held | no |
| GLXY | -8.21 | -8.62 | extended | no |
| CRCL | -8.17 | -7.30 | held | no |
| ACRS | -7.92 | -8.04 | held | no |
| VICR | -7.51 | -7.92 | extended | no |
| SBET | -7.49 | -5.53 | held | no |
| COIN | -7.48 | -6.11 | held | no |
| AXTI | -7.31 | -8.08 | extended | no |
| MXL | -7.23 | -6.83 | held | no |
| SITM | -7.09 | -5.24 | held | no |
| WOLF | -6.97 | -8.74 | extended | no |
| ABTC | -6.90 | -7.10 | held | no |
| PENG | -6.88 | -6.63 | held | no |
| AAOI | -6.67 | -9.48 | extended | no |
| COHU | -6.65 | -7.98 | extended | no |
| CIFR | -6.63 | -4.67 | held | no |
| UCTT | -6.58 | -7.51 | extended | no |
| WULF | -6.50 | -5.86 | held | no |
| LITE | -6.47 | -8.48 | extended | no |
| COHR | -6.41 | -6.78 | extended | no |
| MTSI | -6.40 | -5.04 | held | no |

82 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

