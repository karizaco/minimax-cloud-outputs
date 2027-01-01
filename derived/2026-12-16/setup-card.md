# Setup card — published 2026-12-16

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2027-01-01 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-12-17 · read-only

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
| Screen | `2026-12-15` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-16` | the settled close on the day the card was published |
| Entry | `2026-12-17` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 24.55 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| LMND | tier-a | jeff_sun|peoplewish|stockbee | 37.81 | 40.15 | +6.19 | — | — | no morning row | — | none |
| NUAI | tier-a | peoplewish|qullamaggie|stockbee | 4.74 | 4.67 | -1.48 | +5.06 | reversed | not_looked_up | — | within 2% of sma20 |
| ORCL | tier-a | jeff_sun|peoplewish|stockbee | 108.32 | 112.42 | +3.79 | — | — | no morning row | — | none |
| RLAY | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 22.81 | 23.56 | +3.29 | — | — | no morning row | — | none |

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
| ANNX | -38.59 | -44.48 | extended | no |
| ALKS | +15.45 | +27.10 | extended | no |
| PRAX | -13.82 | -8.54 | held | no |
| GRAL | +7.73 | +13.98 | extended | no |
| LPTH | +5.90 | +8.50 | extended | no |
| MXL | +5.64 | +11.88 | extended | no |
| CBRS | +5.52 | +16.97 | extended | no |
| AMD | +5.45 | +9.26 | extended | no |
| AEHR | +5.38 | +12.08 | extended | no |
| ABSI | +5.34 | +14.51 | extended | no |
| CRDO | +5.33 | +9.76 | extended | no |
| PENG | +5.24 | +7.45 | extended | no |
| WYFI | +5.14 | +5.80 | extended | no |
| CRWV | +4.90 | +14.21 | extended | no |
| KLAC | +4.45 | +6.25 | extended | no |
| MRVL | +4.38 | +6.71 | extended | no |
| MU | +4.38 | +7.66 | extended | no |
| STX | +4.28 | +11.18 | extended | no |
| WDC | +4.27 | +11.08 | extended | no |
| WOLF | +4.22 | +6.19 | extended | no |
| SANM | +4.20 | +7.28 | extended | no |
| AAOI | +4.19 | +4.86 | extended | no |
| LRCX | +4.10 | +7.94 | extended | no |
| AMAT | +3.96 | +5.07 | extended | no |
| INTC | +3.88 | +4.31 | extended | no |

26 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

