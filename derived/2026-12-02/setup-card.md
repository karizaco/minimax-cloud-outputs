# Setup card — published 2026-12-02

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-09 · **Covers:** 0 stalk name(s), 6 Tier-A name(s); entry session 2026-12-03 · read-only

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
| Screen | `2026-12-01` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-02` | the settled close on the day the card was published |
| Entry | `2026-12-03` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 65.79 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 6.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| BE | tier-a | peoplewish|qullamaggie|stockbee | 227.22 | 225.79 | -0.63 | -4.01 | faded | not_looked_up | — | none |
| CBRS | tier-a | peoplewish|qullamaggie|stockbee | 116.77 | 122.29 | +4.73 | -2.93 | reversed | not_looked_up | — | none |
| DRUG | tier-a | jeff_sun|qullamaggie|stockbee | 31.51 | 33.19 | +5.33 | — | — | no morning row | — | none |
| HUT | tier-a | peoplewish|qullamaggie|stockbee | 64.92 | 67.99 | +4.73 | — | — | no morning row | — | none |
| MTZ | tier-a | jeff_sun|peoplewish|stockbee | 181.93 | 190.38 | +4.64 | — | — | no morning row | — | none |
| SLS | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 16.65 | 16.67 | +0.12 | — | — | no morning row | — | none |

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
| INN | -9.89 | -8.34 | held | no |
| ALAB | -9.20 | -8.31 | held | no |
| IEP | +8.18 | +4.83 | held | no |
| NWL | +6.99 | +17.75 | extended | no |
| NP | -6.25 | -3.71 | held | no |
| RKT | +5.71 | +3.32 | held | no |
| UMAC | +5.19 | +15.53 | extended | no |
| AXTI | -5.10 | -3.87 | held | no |
| BKD | +4.74 | +5.01 | extended | no |
| ICHR | -3.52 | -2.33 | held | no |
| WDC | -3.33 | -4.15 | extended | no |
| WOLF | -3.32 | -4.09 | extended | no |
| VSH | -3.24 | -5.88 | extended | no |
| STX | -3.23 | -2.75 | held | no |
| INTC | -3.17 | -3.26 | held | no |
| GLXY | -3.03 | -1.89 | held | no |
| MXL | -2.97 | -1.92 | held | no |
| GLW | -2.89 | -2.03 | held | no |
| SANM | -2.81 | -1.51 | held | no |
| VIAV | -2.78 | -2.05 | held | no |
| SITM | -2.68 | -2.31 | held | no |
| AMPX | -2.56 | -4.03 | extended | no |
| ON | -2.51 | -3.67 | extended | no |
| MU | -2.48 | -1.65 | held | no |
| TER | -2.48 | -3.10 | extended | no |

12 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

