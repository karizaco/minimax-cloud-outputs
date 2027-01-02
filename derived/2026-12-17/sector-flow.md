# Sector flow — the 2026-12-17 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-17/master.csv` and `us-stocks-in-play/2026-12-17.md` (neither source is modified) · **Built:** 2027-01-02 · **Covers:** 1096 board rows across 21 sector(s), factset-like vocabulary · read-only

> **Read this before the table.**
> 
> 1. **This counts the board, it does not weight the market.** A sector's share
>    is its share of the names the screen published, not of any index. A sector
>    with 40% of the board is where the screen found candidates — that is a
>    statement about the screen's output, not about market capitalisation.
> 2. **The vocabulary on this date is `factset-like`.** The boards use a FactSet-style
>    taxonomy on most dates, and GICS wherever the board carries a `gics_sector`
>    column or the sector had to be recovered from `us-eod/`. The two are never
>    blended and a delta across them is never computed.
> 3. **The ETF column is a mapping, not a fact.** Which ETF reads a sector is a
>    judgement, published in full under *The sector-to-ETF mapping* below.
> 4. **Deviations and degraded paths.**
>    - 17 sector(s) carry no tape read: Health Technology, Producer Manufacturing, Non-Energy Minerals, (unlabelled), Industrial Services, Commercial Services. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 194 | 17.7% | 15.7% | +2.00 | +4.29 | — | — |
| Technology Services | 155 | 14.1% | 14.7% | -0.57 | +4.11 | +5.71 | — |
| Electronic Technology | 148 | 13.5% | 16.2% | -2.69 | +7.07 | +7.02 | — |
| Finance | 118 | 10.8% | 9.8% | +1.00 | +4.00 | +2.03 | — |
| Producer Manufacturing | 66 | 6.0% | 5.6% | +0.46 | +5.88 | — | — |
| Non-Energy Minerals | 48 | 4.4% | 3.5% | +0.92 | +4.31 | — | — |
| (unlabelled) | 46 | 4.2% | 4.8% | -0.62 | +0.22 | — | — |
| Industrial Services | 43 | 3.9% | 4.0% | -0.04 | +4.94 | — | — |
| Commercial Services | 32 | 2.9% | 3.1% | -0.17 | +3.42 | — | — |
| Consumer Services | 32 | 2.9% | 2.5% | +0.45 | +3.66 | — | — |
| Retail Trade | 30 | 2.7% | 4.0% | -1.22 | +0.81 | — | — |
| Transportation | 29 | 2.6% | 2.6% | +0.05 | +3.27 | — | — |
| Consumer Non-Durables | 28 | 2.5% | 3.5% | -0.91 | +1.19 | — | — |
| Energy Minerals | 28 | 2.5% | 2.5% | +0.08 | +3.67 | +2.62 | — |
| Health Services | 20 | 1.8% | 1.4% | +0.46 | +3.96 | — | — |
| Consumer Durables | 19 | 1.7% | 1.5% | +0.25 | +1.46 | — | — |
| Process Industries | 17 | 1.6% | 1.2% | +0.31 | +4.38 | — | — |
| Utilities | 17 | 1.6% | 1.7% | -0.18 | +2.63 | — | — |
| Communications | 13 | 1.2% | 1.0% | +0.20 | +5.50 | — | — |
| Distribution Services | 11 | 1.0% | 1.0% | +0.01 | +3.75 | — | — |
| Miscellaneous | 2 | 0.2% | — | — | +9.85 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Board versus tape

No sector's board median and mapped ETF disagree by 2 pp or more on this
date, or no tape was available to compare against.

## The sector-to-ETF mapping

Published in full because it is a judgement this artifact makes, not a fact it
reads. A sector mapped to two ETFs takes their median.

| Sector | ETF(s) |
|---|---|
| Commercial Services | XLI |
| Communications | XLC |
| Consumer Durables | XLY |
| Consumer Non-Durables | XLP |
| Consumer Services | XLY |
| Distribution Services | XLY |
| Electronic Technology | SMH, XLK |
| Energy Minerals | XLE |
| Finance | XLF |
| Health Services | XLV |
| Health Technology | XBI, XLV |
| Industrial Services | XLI |
| Miscellaneous | — *(no single proxy)* |
| Non-Energy Minerals | XLB |
| Process Industries | XLB |
| Producer Manufacturing | XLI |
| Retail Trade | XLY |
| Technology Services | IGV, XLK |
| Transportation | XLI |
| Utilities | XLU |

## Method and caveats

| Field | Value |
|---|---|
| Board | `daily-screens/2026-12-17/master.csv` |
| Tape | `us-stocks-in-play/2026-12-17.md` |
| Sector source | `daily-screens/2026-12-17/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1096 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

