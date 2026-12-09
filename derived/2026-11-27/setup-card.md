# Setup card — published 2026-11-27

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-09 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-11-30 · read-only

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
| Screen | `2026-11-25` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-27` | the settled close on the day the card was published |
| Entry | `2026-11-30` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 50.64 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| CAR | tier-a | peoplewish|qullamaggie|stockbee | 141.82 | 144.54 | +1.92 | — | — | no morning row | — | none |
| CHTR | tier-a | peoplewish|qullamaggie|stockbee | 147.27 | 153.87 | +4.48 | — | — | no morning row | — | none |
| INIO | tier-a | jeff_sun|peoplewish|stockbee | 12.98 | 13.02 | +0.27 | +4.43 | no_close | not_looked_up | — | none |
| SHLS | tier-a | jeff_sun|peoplewish|stockbee | 7.10 | 7.48 | +5.35 | +4.73 | extended | not_looked_up | — | none |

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
| VERA | +14.00 | +16.14 | extended | no |
| AXTI | +9.47 | +13.73 | extended | no |
| AAOI | +9.24 | +10.48 | extended | no |
| HYMC | +8.60 | +14.94 | extended | no |
| SERV | +8.49 | +6.99 | held | no |
| UUUU | +8.25 | +9.99 | extended | no |
| COHR | +8.06 | +14.12 | extended | no |
| LITE | +8.05 | +7.97 | held | no |
| DC | +7.76 | +11.37 | extended | no |
| LPTH | +7.72 | +10.77 | extended | no |
| PURR | +7.69 | +5.26 | held | no |
| VRTX | -7.64 | -5.23 | held | no |
| AUGO | +7.53 | +8.18 | extended | no |
| ACMR | +7.50 | +7.79 | extended | no |
| TTMI | +7.44 | +8.58 | extended | no |
| BE | +7.26 | +6.61 | held | no |
| AEHR | +7.17 | +5.21 | held | no |
| MXL | +7.06 | +6.61 | held | no |
| LUNR | +7.05 | +9.41 | extended | no |
| ALAB | +7.03 | +8.67 | extended | no |
| DNA | +6.95 | +3.98 | held | no |
| AMPX | +6.82 | +8.34 | extended | no |
| APLD | +6.66 | +5.70 | held | no |
| NVTS | +6.62 | +6.76 | held | no |
| MRVL | +6.60 | +7.33 | extended | no |

112 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

