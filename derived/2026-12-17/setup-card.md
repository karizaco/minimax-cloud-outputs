# Setup card — published 2026-12-17

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2027-01-02 · **Covers:** 0 stalk name(s), 8 Tier-A name(s); entry session 2026-12-18 · read-only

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
| Screen | `2026-12-16` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-17` | the settled close on the day the card was published |
| Entry | `2026-12-18` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 34.17 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 8.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| CBRS | tier-a | jeff_sun|peoplewish|stockbee | 127.61 | 141.50 | +10.88 | — | — | no morning row | — | none |
| EXK | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 7.79 | 8.26 | +6.03 | +2.25 | no_close | not_looked_up | — | none |
| FLNC | tier-a | peoplewish|qullamaggie|stockbee | 6.26 | 6.23 | -0.48 | +3.85 | faded | not_looked_up | — | none |
| FRVO | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 16.55 | 18.08 | +9.24 | +3.63 | extended | not_looked_up | — | gap-up ready |
| ORKA | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 121.75 | 116.51 | -4.30 | — | — | no morning row | — | none |
| SHAZ | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 27.97 | 31.30 | +11.91 | +4.76 | extended | not_looked_up | — | none |
| TXG | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 71.67 | 70.14 | -2.13 | +4.31 | reversed | not_looked_up | — | none |
| XENE | tier-a | hernandez|jeff_sun|qullamaggie|stockbee | 52.86 | 56.17 | +6.26 | +2.72 | no_close | not_looked_up | — | none |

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
| TEM | +9.65 | +12.65 | extended | no |
| SLS | +9.61 | +7.00 | held | no |
| MEI | +8.96 | +37.85 | extended | no |
| BRUN | +8.45 | +30.07 | extended | no |
| ASST | +8.10 | +12.78 | extended | no |
| BMNR | +7.79 | +17.58 | extended | no |
| SSNC | +7.71 | +4.20 | held | no |
| SBET | +7.35 | +11.37 | extended | no |
| NVTS | +7.23 | +11.01 | extended | no |
| APLD | +7.00 | +5.37 | held | no |
| ATEX | +6.99 | +10.37 | extended | no |
| TWST | +6.98 | +5.52 | held | no |
| ICHR | +6.74 | +11.36 | extended | no |
| USAR | +6.72 | +11.44 | extended | no |
| MSTR | +6.68 | +9.54 | extended | no |
| FORM | +6.62 | +8.70 | extended | no |
| DNA | +6.59 | +9.65 | extended | no |
| ONTO | +6.58 | +10.78 | extended | no |
| VICR | +6.55 | +7.01 | extended | no |
| MRVI | +6.52 | +7.46 | extended | no |
| NVAX | +6.48 | +7.91 | extended | no |
| SMTC | +6.43 | +7.01 | extended | no |
| MXL | +6.36 | +13.69 | extended | no |
| ARRY | +6.32 | +7.65 | extended | no |
| RXRX | +6.30 | +12.43 | extended | no |

141 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

