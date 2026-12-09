# Sector flow — the 2026-11-19 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-19/master.csv` and `us-stocks-in-play/2026-11-19.md` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 1129 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 7 sector(s) carry no tape read: Producer Manufacturing, Industrial Services, Transportation, Commercial Services, Communications, (unlabelled). Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Finance | 292 | 25.9% | 26.6% | -0.77 | -1.14 | -1.45 | — |
| Health Technology | 148 | 13.1% | 12.6% | +0.56 | -1.11 | -2.06 | — |
| Technology Services | 118 | 10.4% | 10.2% | +0.27 | -2.93 | -1.41 | — |
| Electronic Technology | 116 | 10.3% | 9.8% | +0.52 | -2.08 | -2.27 | — |
| Producer Manufacturing | 56 | 5.0% | 5.1% | -0.13 | -1.96 | — | — |
| Consumer Non-Durables | 50 | 4.4% | 3.9% | +0.53 | -2.11 | -1.41 | — |
| Consumer Services | 44 | 3.9% | 4.4% | -0.51 | -2.86 | -2.81 | — |
| Retail Trade | 41 | 3.6% | 3.8% | -0.19 | -2.79 | -2.81 | — |
| Utilities | 40 | 3.5% | 3.7% | -0.19 | -1.15 | -1.22 | — |
| Industrial Services | 35 | 3.1% | 3.0% | +0.05 | -1.13 | — | — |
| Non-Energy Minerals | 27 | 2.4% | 2.4% | +0.02 | -3.33 | -2.03 | — |
| Transportation | 26 | 2.3% | 1.8% | +0.52 | -2.15 | — | — |
| Consumer Durables | 23 | 2.0% | 1.5% | +0.51 | -3.31 | -2.81 | — |
| Energy Minerals | 22 | 1.9% | 1.9% | +0.00 | -0.19 | -0.64 | — |
| Commercial Services | 21 | 1.9% | 2.5% | -0.60 | -2.63 | — | — |
| Health Services | 17 | 1.5% | 1.9% | -0.36 | -1.96 | -2.06 | — |
| Process Industries | 16 | 1.4% | 1.3% | +0.15 | -1.03 | -2.03 | — |
| Communications | 14 | 1.2% | 1.4% | -0.12 | -0.79 | — | — |
| (unlabelled) | 8 | 0.7% | 0.5% | +0.20 | — | — | — |
| Miscellaneous | 8 | 0.7% | 0.8% | -0.14 | -0.98 | — | — |
| Distribution Services | 7 | 0.6% | 0.9% | -0.31 | -1.67 | -2.81 | — |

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
| Board | `daily-screens/2026-11-19/master.csv` |
| Tape | `us-stocks-in-play/2026-11-19.md` |
| Sector source | `daily-screens/2026-11-19/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1129 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

