# Sector flow — the 2026-12-23 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-23/master.csv` and `us-stocks-in-play/2026-12-23.md` (neither source is modified) · **Built:** 2026-12-30 · **Covers:** 754 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 11 sector(s) carry no tape read: (unlabelled), Non-Energy Minerals, Consumer Services, Communications, Consumer Non-Durables, Retail Trade. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 119 | 15.8% | 16.9% | -1.12 | +0.75 | +0.68 | — |
| Electronic Technology | 111 | 14.7% | 13.7% | +1.06 | +0.95 | +1.51 | — |
| Technology Services | 100 | 13.3% | 16.1% | -2.80 | +0.30 | +1.26 | — |
| (unlabelled) | 92 | 12.2% | 8.7% | +3.47 | — | — | — |
| Finance | 61 | 8.1% | 8.6% | -0.50 | +0.91 | +0.47 | — |
| Producer Manufacturing | 39 | 5.2% | 4.7% | +0.52 | +1.38 | +1.28 | — |
| Non-Energy Minerals | 38 | 5.0% | 4.1% | +0.96 | +1.83 | — | — |
| Industrial Services | 26 | 3.5% | 2.8% | +0.63 | +1.54 | +1.28 | — |
| Commercial Services | 21 | 2.8% | 2.5% | +0.25 | +0.62 | +1.28 | — |
| Energy Minerals | 20 | 2.6% | 4.7% | -2.00 | +0.14 | +0.13 | — |
| Consumer Services | 18 | 2.4% | 2.5% | -0.15 | +0.53 | — | — |
| Transportation | 17 | 2.2% | 2.4% | -0.14 | +0.60 | +1.28 | — |
| Communications | 16 | 2.1% | 2.1% | +0.01 | +0.79 | — | — |
| Consumer Non-Durables | 16 | 2.1% | 2.4% | -0.27 | +0.94 | — | — |
| Retail Trade | 15 | 2.0% | 2.2% | -0.26 | +0.58 | — | — |
| Health Services | 12 | 1.6% | 1.6% | +0.04 | +0.86 | +0.68 | — |
| Consumer Durables | 10 | 1.3% | 1.8% | -0.50 | +0.00 | — | — |
| Utilities | 8 | 1.1% | 1.0% | +0.07 | +0.69 | — | — |
| Process Industries | 7 | 0.9% | 0.8% | +0.08 | +0.79 | — | — |
| Distribution Services | 5 | 0.7% | 0.4% | +0.24 | +1.76 | — | — |
| Miscellaneous | 3 | 0.4% | — | — | +1.81 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-22`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 8.7% | 12.2% | +3.47 |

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
| Board | `daily-screens/2026-12-23/master.csv` |
| Tape | `us-stocks-in-play/2026-12-23.md` |
| Sector source | `daily-screens/2026-12-23/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 754 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

