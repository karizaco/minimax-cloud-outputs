# Setup card — published 2026-12-31

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2027-01-02 · **Covers:** 0 stalk name(s), 7 Tier-A name(s); entry session not yet settled · read-only

> **Read this before the table.**
>
> 1. **This is not a routine output.** The MiniMax agent keeps writing
>    `daily-screens/`, `earnings/` and `us-eod/`. This card only joins them.
> 2. **No direction and no size.** `held`, `faded` and `reversed` describe
>    a session path. They are not an instruction.
> 3. **The tradeable moment is the next open after this card's date,**
>    not the close the screen describes. See the session clock.
> 4. **Degraded paths.**
>    - Morning-gap join for this date is unverified (prior-close match 2%). Gap paths below are provisional.

## Session clock

| Clock | Session | What the numbers on that clock describe |
|---|---|---|
| Screen | `2026-12-30` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-31` | the settled close on the day the card was published |
| Entry | `not yet settled` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 39.91 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 7.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| BB | tier-a | peoplewish|qullamaggie|stockbee | 14.46 | 14.34 | -0.83 | — | — | no morning row | — | none |
| JLHL | tier-a | jeff_sun|qullamaggie|stockbee | 19.12 | 19.79 | +3.50 | +15.06 | no_close | sourced | — | none |
| NET | tier-a | peoplewish|qullamaggie|stockbee | 417.01 | 410.41 | -1.58 | — | — | no morning row | — | none |
| NTSK | tier-a | peoplewish|qullamaggie|stockbee | 44.88 | 43.72 | -2.58 | — | — | no morning row | — | none |
| RBRK | tier-a | peoplewish|qullamaggie|stockbee | 164.62 | 167.97 | +2.03 | +3.18 | held | not_looked_up | — | none |
| S | tier-a | peoplewish|qullamaggie|stockbee | 39.41 | 39.29 | -0.30 | — | — | no morning row | — | none |
| WOLF | tier-a | peoplewish|qullamaggie|stockbee | 27.55 | 25.80 | -6.35 | -2.36 | extended | not_looked_up | — | none |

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
| FCX | +11.73 | +12.53 | extended | no |
| SCCO | +6.99 | +4.51 | held | no |
| PURR | +6.80 | +4.05 | held | no |
| GSBD | -6.71 | -3.70 | held | no |
| XXI | +6.10 | +8.78 | extended | no |
| HYMC | +5.03 | +3.95 | held | no |
| IIPR | -4.77 | -7.42 | extended | no |
| NLY | -4.67 | -3.77 | held | no |
| BXSL | -4.24 | -3.78 | held | no |
| OTF | -4.22 | -3.04 | held | no |
| HL | +4.08 | +2.90 | held | no |
| BXMT | -3.85 | -3.10 | held | no |
| STWD | -3.81 | -3.72 | held | no |
| CDE | +3.66 | +3.30 | held | no |
| ULCC | -3.58 | -10.29 | extended | no |
| MSDL | -3.45 | -3.05 | held | no |
| ARE | -3.31 | -4.91 | extended | no |
| UAL | -3.31 | -4.19 | extended | no |
| RITM | -3.31 | -2.24 | held | no |
| RBRK | +3.18 | +2.07 | held | yes |
| ALK | -3.08 | -6.65 | extended | no |
| NCLH | -2.45 | -5.06 | extended | no |
| CCL | -2.45 | -4.00 | extended | no |
| AAL | -2.43 | -3.72 | extended | no |
| WOLF | -2.36 | -6.35 | extended | yes |

5 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

