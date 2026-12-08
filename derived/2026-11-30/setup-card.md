# Setup card — published 2026-11-30

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 1 Tier-A name(s); entry session 2026-12-01 · read-only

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
| Screen | `2026-11-27` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-30` | the settled close on the day the card was published |
| Entry | `2026-12-01` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 52.93 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 1.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| VERA | tier-a | hernandez|qullamaggie|stockbee | 34.26 | 34.92 | +1.93 | — | — | no morning row | — | none |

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
| SMMT | +75.92 | +92.00 | extended | no |
| CBIO | +45.69 | +45.25 | held | no |
| CADL | -43.68 | -60.17 | extended | no |
| LIND | +23.82 | +24.84 | extended | no |
| SHAZ | +14.29 | +25.12 | extended | no |
| STX | +8.39 | +10.57 | extended | no |
| KNTK | -7.46 | -5.67 | held | no |
| WDC | +6.80 | +10.10 | extended | no |
| AGLT | +6.79 | +22.11 | extended | no |
| IPGP | +6.63 | +3.94 | held | no |
| AXTI | +6.57 | +4.37 | held | no |
| LFTO | -5.81 | -5.16 | held | no |
| CRSR | +5.80 | +3.34 | held | no |
| ANT | +5.51 | +15.91 | extended | no |
| KOPN | +5.51 | +6.57 | extended | no |
| OCUL | +5.45 | +4.77 | held | no |
| MU | +4.83 | +6.72 | extended | no |
| COHR | +4.80 | +8.35 | extended | no |
| LITE | +4.79 | +7.01 | extended | no |
| ACCV | +4.68 | +10.33 | extended | no |
| PENG | +4.60 | +6.58 | extended | no |
| AAOI | +4.60 | +2.88 | held | no |
| AEHR | +4.59 | +6.31 | extended | no |
| VSAT | +4.57 | +14.27 | extended | no |
| SITM | +4.43 | +6.70 | extended | no |

52 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

