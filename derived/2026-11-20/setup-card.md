# Setup card — published 2026-11-20

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-09 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-11-23 · read-only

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
| Screen | `2026-11-19` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-20` | the settled close on the day the card was published |
| Entry | `2026-11-23` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 14.94 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| INSM | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 144.46 | 141.33 | -2.17 | — | — | no morning row | — | none |
| NTSK | tier-a | peoplewish|qullamaggie|stockbee | 24.80 | 23.93 | -3.51 | -2.91 | extended | not_looked_up | — | none |
| OKTA | tier-a | peoplewish|qullamaggie|stockbee | 206.85 | 191.46 | -7.44 | -4.25 | extended | not_looked_up | — | within 2% of sma20 |
| VRDN | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 31.44 | 29.96 | -4.71 | — | — | no morning row | — | none |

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
| AXTI | -9.21 | -12.26 | extended | no |
| AAOI | -8.01 | -16.55 | extended | no |
| NUAI | -7.46 | -11.68 | extended | no |
| BE | -7.14 | -15.29 | extended | no |
| PURR | -6.90 | -10.95 | extended | no |
| MXL | -6.86 | -13.88 | extended | no |
| ACMR | -6.53 | -12.53 | extended | no |
| AMD | -6.49 | -13.25 | extended | no |
| PENG | -6.37 | -15.20 | extended | no |
| NVTS | -6.14 | -15.20 | extended | no |
| AEHR | -6.13 | -16.90 | extended | no |
| SPCX | -6.07 | -7.66 | extended | no |
| LITE | -5.87 | -13.96 | extended | no |
| COHR | -5.85 | -12.89 | extended | no |
| SEZL | -5.69 | -6.08 | extended | no |
| DELL | -5.67 | -11.07 | extended | no |
| CRWV | -5.54 | -12.02 | extended | no |
| ICHR | -5.53 | -15.15 | extended | no |
| CEVA | -5.47 | -12.46 | extended | no |
| MRVL | -5.36 | -11.70 | extended | no |
| AGLT | -5.36 | -9.86 | extended | no |
| WULF | -5.34 | -14.94 | extended | no |
| STX | -5.29 | -12.35 | extended | no |
| CIFR | -5.25 | -16.13 | extended | no |
| OUST | -5.18 | -15.48 | extended | no |

64 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

