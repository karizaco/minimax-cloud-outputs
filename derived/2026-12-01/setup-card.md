# Setup card — published 2026-12-01

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-09 · **Covers:** 0 stalk name(s), 7 Tier-A name(s); entry session 2026-12-02 · read-only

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
| Screen | `2026-11-30` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-01` | the settled close on the day the card was published |
| Entry | `2026-12-02` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 58.54 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 7.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| AGLT | tier-a | jeff_sun|qullamaggie|stockbee | 8.12 | 8.77 | +8.00 | +5.70 | extended | not_looked_up | — | none |
| BE | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 192.42 | 227.22 | +18.09 | +9.32 | extended | not_looked_up | — | gap-up ready |
| LIND | tier-a | peoplewish|qullamaggie|stockbee | 40.56 | 40.36 | -0.49 | — | — | no morning row | — | none |
| SHAZ | tier-a | peoplewish|qullamaggie|stockbee | 21.62 | 25.99 | +20.21 | +5.50 | extended | not_looked_up | — | none |
| SLGL | tier-a | jeff_sun|qullamaggie|stockbee | 193.84 | 265.00 | +36.71 | — | — | no morning row | — | none |
| SMMT | tier-a | hernandez|jeff_sun|peoplewish|qullamaggie|stockbee | 20.41 | 23.48 | +15.04 | -2.86 | reversed | not_looked_up | — | none |
| VSAT | tier-a | peoplewish|qullamaggie|stockbee | 73.82 | 76.67 | +3.86 | +2.41 | extended | not_looked_up | — | none |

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
| CBRS | +21.56 | +17.32 | held | no |
| INFQ | +15.80 | +10.71 | held | no |
| AEHR | +11.31 | +16.55 | extended | no |
| BRUN | +10.28 | +5.37 | held | no |
| HUT | +9.41 | +15.21 | extended | no |
| MSTR | +9.37 | +7.34 | held | no |
| BE | +9.32 | +18.08 | extended | yes |
| SBET | +9.07 | +6.91 | held | no |
| GLXY | +9.06 | +6.64 | held | no |
| ABTC | +8.93 | +44.67 | extended | no |
| FWDI | +8.61 | +4.72 | held | no |
| PURR | +8.40 | +7.24 | held | no |
| EROC | +7.82 | +17.14 | extended | no |
| FCEL | +7.78 | +24.04 | extended | no |
| COIN | +7.72 | +5.49 | held | no |
| BMNR | +7.58 | +5.65 | held | no |
| PCVX | -7.36 | -23.12 | extended | no |
| RCAT | +6.90 | +8.62 | extended | no |
| HOOD | +6.85 | +6.52 | held | no |
| WYFI | +6.77 | +12.63 | extended | no |
| CIFR | +6.33 | +8.70 | extended | no |
| MARA | +6.07 | +6.93 | extended | no |
| FPS | +5.82 | +11.63 | extended | no |
| UCTT | +5.76 | +4.51 | held | no |
| AGLT | +5.70 | +8.01 | extended | yes |

90 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

