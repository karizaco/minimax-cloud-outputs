# Setup card — published 2026-11-25

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 7 Tier-A name(s); entry session 2026-11-27 · read-only

> **Read this before the table.**
>
> 1. **This is not a routine output.** The MiniMax agent keeps writing
>    `daily-screens/`, `earnings/` and `us-eod/`. This card only joins them.
> 2. **No direction and no size.** `held`, `faded` and `reversed` describe
>    a session path. They are not an instruction.
> 3. **The tradeable moment is the next open after this card's date,**
>    not the close the screen describes. See the session clock.
> 4. **Degraded paths.**
>    - Morning-gap join for this date is unverified (prior-close match 34%). Gap paths below are provisional.

## Session clock

| Clock | Session | What the numbers on that clock describe |
|---|---|---|
| Screen | `2026-11-24` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-11-25` | the settled close on the day the card was published |
| Entry | `2026-11-27` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | True |
| `late_cycle` | False |
| breadth % (screen input) | 41.07 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 7.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ANF | tier-a | peoplewish|qullamaggie|stockbee | 168.10 | 176.96 | +5.27 | — | — | no morning row | — | none |
| COGT | tier-a | jeff_sun|peoplewish|stockbee | 33.01 | 36.08 | +9.30 | -3.03 | reversed | not_looked_up | — | none |
| INSM | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 170.15 | 170.31 | +0.09 | — | — | no morning row | — | none |
| IRON | tier-a | hernandez|peoplewish|stockbee | 88.34 | 89.32 | +1.11 | — | — | no morning row | — | none |
| KSS | tier-a | jeff_sun|peoplewish|stockbee | 25.33 | 26.70 | +5.41 | — | — | no morning row | — | none |
| NAMS | tier-a | hernandez|qullamaggie|stockbee | 24.45 | 24.18 | -1.10 | — | — | no morning row | — | none |
| STOK | tier-a | hernandez|jeff_sun|qullamaggie|stockbee | 32.84 | 35.41 | +7.83 | — | — | no morning row | — | none |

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
| AAOI | -6.77 | -3.44 | held | no |
| MU | -6.25 | -4.37 | held | no |
| AMAT | -6.09 | -3.89 | held | no |
| LRCX | -6.03 | -6.00 | held | no |
| EROC | -5.47 | -4.70 | held | no |
| NVDA | -5.44 | -3.91 | held | no |
| ORCL | -5.07 | -5.03 | held | no |
| DOCN | -4.96 | -3.07 | held | no |
| ANET | -4.81 | -2.78 | held | no |
| PURR | -4.72 | -4.19 | held | no |
| UCTT | -4.38 | -2.41 | held | no |
| GOOG | -3.66 | -2.17 | held | no |
| GOOGL | -3.63 | -2.29 | held | no |
| SNPS | -3.57 | -2.15 | held | no |
| PWR | -3.50 | -4.30 | extended | no |
| LQDA | -3.41 | -3.94 | extended | no |
| XE | -3.25 | -4.75 | extended | no |
| MRNA | -3.15 | -2.89 | held | no |
| CEG | -2.79 | -3.96 | extended | no |
| AMZN | -2.73 | -3.13 | extended | no |
| IOVA | -2.46 | -2.33 | held | no |
| REPL | -2.38 | -2.56 | held | no |
| PTCT | -2.16 | -1.29 | held | no |
| FRHC | +2.16 | +2.51 | extended | no |

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

