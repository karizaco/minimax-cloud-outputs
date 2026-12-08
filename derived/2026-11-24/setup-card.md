# Setup card — published 2026-11-24

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 8 Tier-A name(s); entry session 2026-11-25 · read-only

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
| Screen | `2026-11-23` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-24` | the settled close on the day the card was published |
| Entry | `2026-11-25` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 34.94 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 8.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ALAB | tier-a | peoplewish|qullamaggie|stockbee | 222.12 | 191.30 | -13.88 | -4.61 | extended | not_looked_up | — | none |
| CRWV | tier-a | peoplewish|qullamaggie|stockbee | 48.33 | 42.60 | -11.85 | -4.57 | extended | not_looked_up | — | none |
| DELL | tier-a | peoplewish|qullamaggie|stockbee | 334.91 | 295.28 | -11.83 | -5.89 | extended | sourced | — | none |
| KYMR | tier-a | hernandez|jeff_sun|peoplewish|qullamaggie|stockbee | 150.37 | 173.92 | +15.66 | +5.41 | extended | not_looked_up | — | none |
| LITE | tier-a | peoplewish|qullamaggie|stockbee | 544.38 | 487.12 | -10.52 | -4.83 | extended | not_looked_up | — | none |
| NVDA | tier-a | peoplewish|qullamaggie|stockbee | 165.05 | 155.38 | -5.86 | -4.57 | extended | sourced | — | none |
| SITM | tier-a | peoplewish|qullamaggie|stockbee | 438.82 | 378.29 | -13.79 | -4.98 | extended | not_looked_up | — | none |
| SMTC | tier-a | peoplewish|qullamaggie|stockbee | 104.13 | 86.46 | -16.97 | -11.84 | extended | sourced | — | none |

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
| SHOE | -23.47 | -17.34 | held | no |
| INSM | +14.59 | +14.08 | held | no |
| FORM | -6.77 | -10.08 | extended | no |
| ACMR | -6.63 | -10.34 | extended | no |
| VICR | -6.36 | -10.56 | extended | no |
| MXL | -6.24 | -16.26 | extended | no |
| ALGM | -6.14 | -7.85 | extended | no |
| MU | -5.92 | -11.15 | extended | no |
| INTC | -5.90 | -8.11 | extended | no |
| AXTI | -5.60 | -17.15 | extended | no |
| AMKR | -5.49 | -8.65 | extended | no |
| RMBS | -5.46 | -10.25 | extended | no |
| AEHR | -5.44 | -12.68 | extended | no |
| KYMR | +5.41 | +15.63 | extended | yes |
| TER | -5.36 | -9.04 | extended | no |
| ONTO | -5.23 | -9.16 | extended | no |
| NVTS | -5.18 | -11.32 | extended | no |
| ICHR | -5.09 | -17.28 | extended | no |
| WOLF | -5.03 | -11.83 | extended | no |
| OUST | -5.02 | -10.25 | extended | no |
| SITM | -4.98 | -12.97 | extended | yes |
| MKSI | -4.98 | -6.87 | extended | no |
| VSH | -4.96 | -9.95 | extended | no |
| BE | -4.94 | -6.96 | extended | no |
| DIOD | -4.92 | -12.17 | extended | no |

88 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

