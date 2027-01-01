# Sector flow — the 2026-12-31 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-31/master.csv` and `us-stocks-in-play/2026-12-31.md` (neither source is modified) · **Built:** 2027-01-01 · **Covers:** 506 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 15 sector(s) carry no tape read: (unlabelled), Non-Energy Minerals, Industrial Services, Transportation, Consumer Services, Producer Manufacturing. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Technology Services | 96 | 19.0% | 17.8% | +1.15 | -0.91 | -1.36 | — |
| Electronic Technology | 65 | 12.8% | 13.8% | -0.99 | -1.99 | -1.38 | — |
| Health Technology | 56 | 11.1% | 12.5% | -1.39 | -0.79 | -0.55 | — |
| (unlabelled) | 55 | 10.9% | 13.7% | -2.80 | — | — | — |
| Finance | 40 | 7.9% | 6.6% | +1.34 | -0.29 | -0.92 | — |
| Non-Energy Minerals | 37 | 7.3% | 3.8% | +3.50 | +2.89 | — | — |
| Energy Minerals | 26 | 5.1% | 2.2% | +2.89 | +0.72 | +0.16 | — |
| Industrial Services | 19 | 3.8% | 3.8% | -0.06 | -0.89 | — | — |
| Transportation | 18 | 3.6% | 4.2% | -0.59 | +0.37 | — | — |
| Consumer Services | 17 | 3.4% | 3.3% | +0.07 | -0.86 | — | — |
| Producer Manufacturing | 17 | 3.4% | 4.3% | -0.97 | -1.48 | — | — |
| Retail Trade | 14 | 2.8% | 2.6% | +0.17 | +0.38 | — | — |
| Consumer Non-Durables | 10 | 2.0% | 2.2% | -0.27 | -0.35 | — | — |
| Commercial Services | 7 | 1.4% | 2.4% | -1.04 | -0.22 | — | — |
| Communications | 7 | 1.4% | 1.6% | -0.18 | -0.81 | — | — |
| Consumer Durables | 5 | 1.0% | 1.2% | -0.22 | -0.16 | — | — |
| Health Services | 5 | 1.0% | 0.9% | +0.12 | -0.89 | -0.55 | — |
| Process Industries | 5 | 1.0% | 0.3% | +0.64 | +5.98 | — | — |
| Utilities | 4 | 0.8% | 1.0% | -0.25 | -0.77 | — | — |
| Miscellaneous | 2 | 0.4% | 0.2% | +0.23 | +0.94 | — | — |
| Distribution Services | 1 | 0.2% | 1.6% | -1.36 | -2.15 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-30`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| Non-Energy Minerals | 3.8% | 7.3% | +3.50 |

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
| Board | `daily-screens/2026-12-31/master.csv` |
| Tape | `us-stocks-in-play/2026-12-31.md` |
| Sector source | `daily-screens/2026-12-31/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 506 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

