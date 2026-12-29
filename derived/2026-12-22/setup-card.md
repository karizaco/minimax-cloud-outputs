# Setup card — published 2026-12-22

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-29 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-12-23 · read-only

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
| Screen | `2026-12-21` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-22` | the settled close on the day the card was published |
| Entry | `2026-12-23` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 44.76 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ASTS | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 32.83 | 30.12 | -8.25 | -2.77 | extended | not_looked_up | — | none |
| ONDS | tier-a | peoplewish|qullamaggie|stockbee | 5.15 | 4.71 | -8.54 | -4.07 | extended | not_looked_up | — | none |
| RBLX | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 78.08 | 75.43 | -3.39 | — | — | no morning row | — | none |
| XE | tier-a | peoplewish|qullamaggie|stockbee | 10.39 | 9.84 | -5.29 | -3.85 | extended | not_looked_up | — | none |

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
| UAMY | +14.68 | +36.24 | extended | no |
| CGEM | -10.61 | -15.69 | extended | no |
| AXTI | -8.53 | -15.04 | extended | no |
| AEHR | -8.34 | -9.96 | extended | no |
| COHR | -8.03 | -12.62 | extended | no |
| ICHR | -7.98 | -5.84 | held | no |
| MXL | -7.78 | -8.27 | extended | no |
| ALAB | -7.69 | -7.17 | held | no |
| CRDO | -7.10 | -7.43 | extended | no |
| AAOI | -6.98 | -7.99 | extended | no |
| LRCX | -6.92 | -5.76 | held | no |
| LITE | -6.79 | -8.12 | extended | no |
| FORM | -6.76 | -7.90 | extended | no |
| PENG | -6.67 | -6.48 | held | no |
| UCTT | -6.56 | -5.34 | held | no |
| MRVL | -6.55 | -7.66 | extended | no |
| AMAT | -6.15 | -5.63 | held | no |
| ACMR | -6.15 | -7.06 | extended | no |
| AMRZ | +6.07 | +4.34 | held | no |
| NVTS | -6.01 | -8.57 | extended | no |
| VRT | -5.98 | -6.87 | extended | no |
| CBRS | -5.96 | -9.55 | extended | no |
| OUST | -5.95 | -3.61 | held | no |
| WOLF | -5.88 | -7.16 | extended | no |
| KLAC | -5.83 | -5.85 | held | no |

50 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

