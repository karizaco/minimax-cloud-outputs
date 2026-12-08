# Setup card — published 2026-11-23

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 4 Tier-A name(s); entry session 2026-11-24 · read-only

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
| Screen | `2026-11-20` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-23` | the settled close on the day the card was published |
| Entry | `2026-11-24` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 50 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 31.50 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 4.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| INTC | tier-a | peoplewish|qullamaggie|stockbee | 51.28 | 59.66 | +16.34 | +5.77 | extended | not_looked_up | — | none |
| IREN | tier-a | peoplewish|qullamaggie|stockbee | 11.82 | 14.64 | +23.86 | +7.87 | no_close | not_looked_up | — | none |
| NVDA | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 125.53 | 165.05 | +31.48 | +8.03 | extended | sourced | — | gap-up ready |
| SNDK | tier-a | peoplewish|qullamaggie|stockbee | 79.24 | 87.71 | +10.69 | +5.38 | extended | not_looked_up | — | gap-up ready |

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
| CAPR | -74.57 | -74.70 | held | no |
| KYMR | +33.30 | +30.44 | held | no |
| ZS | +19.98 | +17.66 | held | no |
| APLD | +14.07 | +20.28 | extended | no |
| ASST | +11.32 | +6.62 | held | no |
| ABTC | +10.00 | +16.29 | extended | no |
| FWDI | +9.76 | +12.20 | extended | no |
| COHU | +9.51 | +12.54 | extended | no |
| BMNR | +9.40 | +11.19 | extended | no |
| SBET | +9.37 | +7.37 | held | no |
| GLXY | +9.27 | +11.85 | extended | no |
| ICHR | +8.72 | +15.84 | extended | no |
| FLY | +8.20 | +8.20 | held | no |
| FORM | +8.19 | +11.71 | extended | no |
| NUAI | +8.18 | +14.81 | extended | no |
| AXTI | +8.08 | +24.37 | extended | no |
| UAMY | +8.07 | +7.43 | held | no |
| NVTS | +8.06 | +20.56 | extended | no |
| PURR | +8.02 | +10.56 | extended | no |
| ACMR | +7.91 | +13.49 | extended | no |
| AEHR | +7.91 | +21.76 | extended | no |
| MSTR | +7.90 | +8.48 | extended | no |
| PENG | +7.88 | +17.17 | extended | no |
| AVR | +7.82 | +17.84 | extended | no |
| RKLB | +7.79 | +9.27 | extended | no |

235 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

