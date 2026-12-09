# Sector flow — the 2026-12-01 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-01/master.csv` and `us-stocks-in-play/2026-12-01.md` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 1036 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 19 sector(s) carry no tape read: Health Technology, Finance, Producer Manufacturing, Non-Energy Minerals, (unlabelled), Industrial Services. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 187 | 18.1% | 16.7% | +1.33 | +0.28 | — | — |
| Technology Services | 153 | 14.8% | 15.5% | -0.69 | +2.36 | +2.29 | — |
| Electronic Technology | 141 | 13.6% | 15.3% | -1.74 | +5.47 | +3.14 | +2.33 |
| Finance | 90 | 8.7% | 9.7% | -1.05 | +0.73 | — | — |
| Producer Manufacturing | 63 | 6.1% | 5.7% | +0.35 | +4.51 | — | — |
| Non-Energy Minerals | 49 | 4.7% | 4.5% | +0.26 | +2.34 | — | — |
| (unlabelled) | 39 | 3.8% | 0.1% | +3.65 | — | — | — |
| Industrial Services | 39 | 3.8% | 3.7% | +0.09 | +4.93 | — | — |
| Consumer Services | 37 | 3.6% | 4.2% | -0.67 | +0.17 | — | — |
| Energy Minerals | 35 | 3.4% | 3.9% | -0.51 | +1.77 | — | — |
| Consumer Non-Durables | 32 | 3.1% | 3.2% | -0.12 | -0.56 | — | — |
| Retail Trade | 31 | 3.0% | 3.8% | -0.79 | -0.73 | — | — |
| Commercial Services | 26 | 2.5% | 2.8% | -0.24 | +0.40 | — | — |
| Transportation | 25 | 2.4% | 2.4% | +0.00 | +1.76 | — | — |
| Utilities | 23 | 2.2% | 2.5% | -0.30 | +2.62 | — | — |
| Health Services | 16 | 1.5% | 1.8% | -0.29 | -1.41 | — | — |
| Process Industries | 14 | 1.4% | 1.3% | +0.09 | +2.19 | — | — |
| Consumer Durables | 13 | 1.2% | 0.9% | +0.33 | +2.59 | — | — |
| Distribution Services | 12 | 1.2% | 0.9% | +0.24 | +4.17 | — | — |
| Communications | 10 | 1.0% | 0.9% | +0.05 | +1.35 | — | — |
| Miscellaneous | 1 | 0.1% | 0.1% | -0.01 | +2.78 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-11-30`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 0.1% | 3.8% | +3.65 |

A share can move because a sector gained names or because another sector lost
them — the board is capped, so the shares are not independent. Read a Δ as
"more of the board looked like this today", never as an inflow.

### Board versus tape

Sectors where the board's median name and the mapped ETF disagree by at least
2 pp. This is the column that distinguishes a sector tape from a
stock-picking one.

| Sector | Board median | Tape | Gap | Tape detail |
|---|---|---|---|---|
| Electronic Technology | +5.47 | +3.14 | +2.33 | SMH +3.99%, XLK +2.29% |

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
| Board | `daily-screens/2026-12-01/master.csv` |
| Tape | `us-stocks-in-play/2026-12-01.md` |
| Sector source | `daily-screens/2026-12-01/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1036 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

