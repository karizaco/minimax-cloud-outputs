# Sector flow — the 2026-12-07 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-07/master.csv` and `us-stocks-in-play/2026-12-07.md` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 841 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 16 sector(s) carry no tape read: (unlabelled), Producer Manufacturing, Non-Energy Minerals, Consumer Services, Commercial Services, Retail Trade. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| (unlabelled) | 139 | 16.5% | 10.8% | +5.71 | — | — | — |
| Technology Services | 134 | 15.9% | 16.2% | -0.30 | -1.05 | -2.22 | — |
| Health Technology | 132 | 15.7% | 15.2% | +0.47 | -1.25 | -0.02 | — |
| Electronic Technology | 105 | 12.5% | 14.2% | -1.75 | -4.21 | -3.09 | — |
| Finance | 59 | 7.0% | 8.2% | -1.15 | -0.88 | -0.34 | — |
| Producer Manufacturing | 37 | 4.4% | 5.0% | -0.57 | -3.96 | — | — |
| Non-Energy Minerals | 33 | 3.9% | 4.2% | -0.27 | -2.06 | — | — |
| Consumer Services | 28 | 3.3% | 3.3% | +0.02 | +0.21 | — | — |
| Commercial Services | 26 | 3.1% | 3.1% | +0.00 | +0.77 | — | — |
| Retail Trade | 22 | 2.6% | 2.6% | -0.03 | -0.56 | — | — |
| Industrial Services | 21 | 2.5% | 3.1% | -0.59 | -4.49 | — | — |
| Consumer Non-Durables | 20 | 2.4% | 2.8% | -0.38 | -0.47 | — | — |
| Transportation | 19 | 2.3% | 2.5% | -0.28 | +2.69 | — | — |
| Energy Minerals | 14 | 1.7% | 2.2% | -0.55 | -0.04 | — | — |
| Health Services | 12 | 1.4% | 2.0% | -0.56 | -2.21 | -0.02 | -2.19 |
| Consumer Durables | 11 | 1.3% | 1.1% | +0.21 | -3.86 | — | — |
| Communications | 10 | 1.2% | 0.8% | +0.42 | +0.46 | — | — |
| Utilities | 10 | 1.2% | 1.2% | -0.02 | -0.61 | — | — |
| Process Industries | 5 | 0.6% | 0.7% | -0.07 | -2.00 | — | — |
| Distribution Services | 3 | 0.4% | 0.6% | -0.19 | -2.78 | — | — |
| Miscellaneous | 1 | 0.1% | 0.2% | -0.10 | -2.29 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-04`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 10.8% | 16.5% | +5.71 |

A share can move because a sector gained names or because another sector lost
them — the board is capped, so the shares are not independent. Read a Δ as
"more of the board looked like this today", never as an inflow.

### Board versus tape

Sectors where the board's median name and the mapped ETF disagree by at least
2 pp. This is the column that distinguishes a sector tape from a
stock-picking one.

| Sector | Board median | Tape | Gap | Tape detail |
|---|---|---|---|---|
| Health Services | -2.21 | -0.02 | -2.19 | XLV -0.02% |

A **positive gap** means the board's names outran their sector ETF: the screen
found movers the sector as a whole did not have, which is a stock-picking
read. A **negative gap** means the ETF outran the board's names, so the
sector moved without the screen's candidates leading it. Neither is good or
bad; the gap is a description of where the move lived.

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
| Board | `daily-screens/2026-12-07/master.csv` |
| Tape | `us-stocks-in-play/2026-12-07.md` |
| Sector source | `daily-screens/2026-12-07/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 841 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

