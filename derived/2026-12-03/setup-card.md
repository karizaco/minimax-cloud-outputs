# Setup card — published 2026-12-03

**Source:** derived join over `daily-screens/<date>/{stalk,tier-a}.csv`, `earnings/<date>-reactions.md` and `us-eod/<date>.csv` (no routine artifact is modified) · **Built:** 2026-12-08 · **Covers:** 0 stalk name(s), 6 Tier-A name(s); entry session 2026-12-04 · read-only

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
| Screen | `2026-12-02` | the metrics the 18:30 sweep computed (`_results.json`) |
| Observation | `2026-12-03` | the settled close on the day the card was published |
| Entry | `2026-12-04` | the next settled session. A setup cannot be entered on the observation close. |

A figure in the table below is stamped with the clock it belongs to.
Do not read an observation-session change as an entry.

## Regime the sweep recorded

| Flag | Value |
|---|---|
| `size_cut_pct` | 0 |
| `uncertainty` | False |
| `late_cycle` | False |
| breadth % (screen input) | 63.09 |

Copied from the sweep's own regime file. A true `uncertainty` flag is a
header on this card because the skill treats it as a condition on every
name below, not as a footnote.

## Published setups

Stalk first — that is the skill's setup tier — then Tier-A names that
were not also on Stalk. On this date Stalk has 0 name(s) and Tier-A has 6.

| Ticker | Boards | Stylists | Screen close | Observation close | Observation chg | Morning gap | Gap path | Catalyst | Tags published | Tags recomputed |
|---|---|---|---|---|---|---|---|---|---|---|
| ARGX | tier-a | hernandez|qullamaggie|stockbee | 1145.67 | 1195.23 | +4.33 | — | — | no morning row | — | none |
| GTLB | tier-a | peoplewish|qullamaggie|stockbee | 53.71 | 54.14 | +0.80 | — | — | no morning row | — | none |
| LAES | tier-a | jeff_sun|qullamaggie|stockbee | 3.01 | 3.53 | +17.28 | +44.19 | no_close | not_looked_up | — | none |
| LYCA | tier-a | hernandez|jeff_sun|stockbee | 37.81 | 42.96 | +13.62 | -4.79 | reversed | sourced | — | none |
| QNT | tier-a | jeff_sun|peoplewish|qullamaggie|stockbee | 43.99 | 56.15 | +27.64 | +13.00 | extended | not_looked_up | — | gap-up ready |
| SMMT | tier-a | hernandez|peoplewish|qullamaggie|stockbee | 27.69 | 28.32 | +2.28 | -2.04 | reversed | not_looked_up | — | none |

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
| ASST | -19.13 | -19.88 | extended | no |
| MSTR | -18.66 | -15.49 | held | no |
| COIN | -15.09 | -9.92 | held | no |
| CRCL | -14.45 | -9.47 | held | no |
| XXI | -13.04 | -14.45 | extended | no |
| SBET | -13.03 | -6.71 | held | no |
| QNT | +13.00 | +27.64 | extended | yes |
| RMBS | +12.09 | +7.36 | held | no |
| NET | +11.37 | +13.28 | extended | no |
| QBTS | +11.19 | +13.43 | extended | no |
| PANW | +10.85 | +14.16 | extended | no |
| MARA | -10.64 | -8.92 | held | no |
| LSCC | +9.91 | +18.13 | extended | no |
| CRWD | +8.82 | +13.50 | extended | no |
| ABTC | -8.77 | -15.51 | extended | no |
| IONQ | +8.57 | +20.36 | extended | no |
| ZS | +8.44 | +14.31 | extended | no |
| RGTI | +8.30 | +16.12 | extended | no |
| DJT | -8.23 | -7.57 | held | no |
| FIGR | -7.96 | -5.24 | held | no |
| FTNT | +7.54 | +11.37 | extended | no |
| ADTN | +7.00 | +13.42 | extended | no |
| SECZ | -6.77 | -8.87 | extended | no |
| FFIV | +6.72 | +18.15 | extended | no |
| FSLY | +6.50 | +8.65 | extended | no |

41 further unchecked held-or-extended gap(s) are in the CSV.

A name in this table and not on the published board is a coverage hole,
not a setup the screen rejected. The scanner's budget stopped at the lookup.

