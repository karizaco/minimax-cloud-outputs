# Sector flow — the 2026-11-24 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-24/master.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 1378 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - No ETF tape found for this date in `us-stocks-in-play/`, so the board-versus-tape comparison is empty.
>    - 21 sector(s) carry no tape read: Finance, Health Technology, Technology Services, Electronic Technology, Producer Manufacturing, Consumer Services. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Finance | 310 | 22.5% | 24.2% | -1.67 | +0.54 | — | — |
| Health Technology | 252 | 18.3% | 12.1% | +6.17 | +5.16 | — | — |
| Technology Services | 140 | 10.2% | 10.8% | -0.61 | -0.12 | — | — |
| Electronic Technology | 135 | 9.8% | 10.6% | -0.76 | -6.88 | — | — |
| Producer Manufacturing | 78 | 5.7% | 7.2% | -1.58 | -1.62 | — | — |
| Consumer Services | 56 | 4.1% | 3.7% | +0.40 | +1.54 | — | — |
| Retail Trade | 47 | 3.4% | 2.8% | +0.63 | +3.36 | — | — |
| Consumer Non-Durables | 46 | 3.3% | 3.4% | -0.05 | +1.48 | — | — |
| Industrial Services | 41 | 3.0% | 3.0% | +0.00 | -0.08 | — | — |
| Utilities | 37 | 2.7% | 3.0% | -0.36 | +0.90 | — | — |
| Non-Energy Minerals | 35 | 2.5% | 4.7% | -2.13 | -2.34 | — | — |
| Consumer Durables | 31 | 2.2% | 1.8% | +0.49 | +0.41 | — | — |
| Commercial Services | 29 | 2.1% | 2.5% | -0.41 | +1.13 | — | — |
| Process Industries | 27 | 2.0% | 2.1% | -0.14 | +0.66 | — | — |
| Energy Minerals | 26 | 1.9% | 1.5% | +0.40 | +0.86 | — | — |
| Transportation | 26 | 1.9% | 2.0% | -0.07 | +0.65 | — | — |
| Health Services | 22 | 1.6% | 1.4% | +0.25 | +0.89 | — | — |
| Communications | 16 | 1.2% | 1.2% | -0.06 | +0.52 | — | — |
| Distribution Services | 14 | 1.0% | 1.1% | -0.06 | +0.46 | — | — |
| (unlabelled) | 6 | 0.4% | 0.7% | -0.24 | — | — | — |
| Miscellaneous | 4 | 0.3% | 0.5% | -0.18 | -1.27 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-11-23`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| Health Technology | 12.1% | 18.3% | +6.17 |

A share can move because a sector gained names or because another sector lost
them — the board is capped, so the shares are not independent. Read a Δ as
"more of the board looked like this today", never as an inflow.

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
| Board | `daily-screens/2026-11-24/master.csv` |
| Tape | `— none for this date` |
| Sector source | `daily-screens/2026-11-24/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1378 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

