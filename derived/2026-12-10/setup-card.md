# Setup card — published 2026-12-10

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-30 · **Covers:** 0 stalk name(s), 6 Tier-A name(s); entry session 2026-12-11 · read-only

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
| Screen | `2026-12-09` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-10` | the settled close on the day the card was published |
| Entry | `2026-12-11` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 30.58 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 6.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| AVAV | tier-a | peoplewish|qullamaggie|stockbee | 140.05 | 139.84 | -0.15 | — | — | no morning row | — | none |
| DNTH | tier-a | peoplewish|qullamaggie|stockbee | 98.09 | 94.45 | -3.71 | — | — | no morning row | — | none |
| MBX | tier-a | hernandez|jeff_sun|peoplewish|qullamaggie|stockbee | 80.38 | 82.95 | +3.20 | — | — | no morning row | — | none |
| MOD | tier-a | peoplewish|qullamaggie|stockbee | 251.00 | 253.00 | +0.80 | — | — | no morning row | — | none |
| NAVN | tier-a | peoplewish|qullamaggie|stockbee | 33.84 | 31.49 | -6.94 | — | — | no morning row | — | none |
| VKTX | tier-a | hernandez|jeff_sun|peoplewish|stockbee | 34.95 | 40.39 | +15.57 | — | — | no morning row | — | none |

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
| VNDA | +39.11 | +31.07 | held | no |
| COTY | -7.37 | -16.94 | extended | no |
| GLUE | +6.93 | +15.23 | extended | no |
| AUGO | -5.62 | -8.00 | extended | no |
| SYM | -5.06 | -10.20 | extended | no |
| ASST | -4.94 | -11.22 | extended | no |
| MSTR | -3.50 | -8.33 | extended | no |
| HYMC | -3.29 | -9.82 | extended | no |
| FIG | -3.23 | -8.90 | extended | no |
| CLSK | -3.19 | -3.94 | extended | no |
| MARA | -3.08 | -7.90 | extended | no |
| CRWV | -2.96 | -6.45 | extended | no |
| AEHR | -2.96 | -5.10 | extended | no |
| CORZ | -2.87 | -6.17 | extended | no |
| AAOI | -2.76 | -6.86 | extended | no |
| CIFR | -2.65 | -2.51 | held | no |
| INTC | -2.58 | -7.44 | extended | no |
| BMNR | -2.54 | -7.19 | extended | no |
| SSRM | -2.48 | -5.63 | extended | no |
| SNDK | -2.45 | -8.65 | extended | no |
| COIN | -2.45 | -6.42 | extended | no |
| WOLF | -2.45 | -5.71 | extended | no |
| AMAT | -2.39 | -8.96 | extended | no |
| PPTA | -2.38 | -10.57 | extended | no |
| AMD | -2.36 | -7.08 | extended | no |

17 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

