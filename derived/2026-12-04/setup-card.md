# Setup card — published 2026-12-04

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-09 · **Covers:** 0 stalk name(s), 8 Tier-A name(s); entry session 2026-12-07 · read-only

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
| Screen | `2026-12-03` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-04` | the settled close on the day the card was published |
| Entry | `2026-12-07` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 63.15 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 8.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| IONQ | tier-a | peoplewish|qullamaggie|stockbee | 34.64 | 30.99 | -10.54 | -5.14 | extended | not_looked_up | — | none |
| LAES | tier-a | peoplewish|qullamaggie|stockbee | 3.53 | 3.37 | -4.53 | -5.95 | no_close | not_looked_up | — | none |
| LSCC | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 143.97 | 144.03 | +0.04 | -3.81 | flat | not_looked_up | — | none |
| NTSK | tier-a | peoplewish|qullamaggie|stockbee | 37.03 | 36.91 | -0.32 | — | — | no morning row | — | none |
| QNT | tier-a | peoplewish|qullamaggie|stockbee | 56.15 | 51.52 | -8.25 | -4.72 | extended | not_looked_up | — | none |
| RGTI | tier-a | peoplewish|qullamaggie|stockbee | 12.03 | 10.68 | -11.26 | -4.90 | extended | not_looked_up | — | none |
| SAIL | tier-a | peoplewish|qullamaggie|stockbee | 27.46 | 26.27 | -4.33 | -2.40 | extended | not_looked_up | — | none |
| ZS | tier-a | peoplewish|qullamaggie|stockbee | 302.75 | 296.94 | -1.92 | — | — | no morning row | — | none |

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
| AXTI | -7.78 | -11.24 | extended | no |
| CBRS | -7.74 | -17.81 | extended | no |
| CRWV | -7.62 | -12.30 | extended | no |
| COHU | -7.47 | -5.55 | held | no |
| COHR | -7.00 | -9.52 | extended | no |
| UCTT | -6.41 | -8.61 | extended | no |
| AEHR | -6.33 | -10.00 | extended | no |
| SHAZ | -6.14 | -13.63 | extended | no |
| ALAB | -6.14 | -7.40 | extended | no |
| SMTC | -6.06 | -7.05 | extended | no |
| ORCL | -5.97 | -9.51 | extended | no |
| FORM | -5.93 | -7.91 | extended | no |
| SITM | -5.82 | -10.20 | extended | no |
| LITE | -5.82 | -5.68 | held | no |
| OUST | -5.69 | -7.68 | extended | no |
| WOLF | -5.67 | -7.46 | extended | no |
| TER | -5.64 | -7.57 | extended | no |
| AAOI | -5.63 | -10.22 | extended | no |
| APLD | -5.59 | -10.45 | extended | no |
| INFQ | -5.54 | -9.11 | extended | no |
| NVTS | -5.47 | -7.32 | extended | no |
| MTSI | -5.47 | -8.71 | extended | no |
| PENG | -5.36 | -5.58 | held | no |
| ENTG | -5.14 | -6.62 | extended | no |
| IONQ | -5.14 | -10.62 | extended | yes |

64 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

