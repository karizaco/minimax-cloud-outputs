# Sector flow — the 2026-11-30 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-30/master.csv` and `us-stocks-in-play/2026-11-30.md` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 873 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 19 sector(s) carry no tape read: Health Technology, Finance, Producer Manufacturing, Non-Energy Minerals, Consumer Services, Energy Minerals. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 146 | 16.7% | 11.5% | +5.26 | +1.92 | — | — |
| Technology Services | 135 | 15.5% | 10.0% | +5.50 | +2.01 | +1.00 | — |
| Electronic Technology | 134 | 15.3% | 10.8% | +4.52 | +4.36 | +1.54 | +2.82 |
| Finance | 85 | 9.7% | 25.7% | -15.95 | -0.66 | — | — |
| Producer Manufacturing | 50 | 5.7% | 5.6% | +0.12 | +3.49 | — | — |
| Non-Energy Minerals | 39 | 4.5% | 4.3% | +0.12 | +0.58 | — | — |
| Consumer Services | 37 | 4.2% | 4.0% | +0.21 | +1.79 | — | — |
| Energy Minerals | 34 | 3.9% | 2.4% | +1.52 | +1.51 | — | — |
| Retail Trade | 33 | 3.8% | 3.1% | +0.70 | -1.76 | — | — |
| Industrial Services | 32 | 3.7% | 3.2% | +0.43 | +1.58 | — | — |
| Consumer Non-Durables | 28 | 3.2% | 3.5% | -0.27 | -1.35 | — | — |
| Commercial Services | 24 | 2.8% | 1.6% | +1.17 | -0.53 | — | — |
| Utilities | 22 | 2.5% | 3.5% | -0.96 | +1.47 | — | — |
| Transportation | 21 | 2.4% | 2.3% | +0.12 | +0.79 | — | — |
| Health Services | 16 | 1.8% | 1.3% | +0.49 | +1.94 | — | — |
| Process Industries | 11 | 1.3% | 2.2% | -0.95 | +1.01 | — | — |
| Communications | 8 | 0.9% | 0.9% | +0.05 | +4.23 | — | — |
| Consumer Durables | 8 | 0.9% | 1.8% | -0.90 | +0.24 | — | — |
| Distribution Services | 8 | 0.9% | 1.2% | -0.27 | +1.73 | — | — |
| (unlabelled) | 1 | 0.1% | 0.6% | -0.44 | — | — | — |
| Miscellaneous | 1 | 0.1% | 0.6% | -0.44 | +1.52 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-11-27`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| Finance | 25.7% | 9.7% | -15.95 |
| Technology Services | 10.0% | 15.5% | +5.50 |
| Health Technology | 11.5% | 16.7% | +5.26 |
| Electronic Technology | 10.8% | 15.3% | +4.52 |

A share can move because a sector gained names or because another sector lost
them — the board is capped, so the shares are not independent. Read a Δ as
"more of the board looked like this today", never as an inflow.

### Board versus tape

Sectors where the board's median name and the mapped ETF disagree by at least
2 pp. This is the column that distinguishes a sector tape from a
stock-picking one.

| Sector | Board median | Tape | Gap | Tape detail |
|---|---|---|---|---|
| Electronic Technology | +4.36 | +1.54 | +2.82 | SMH +2.08%, XLK +1.00% |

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
| Board | `daily-screens/2026-11-30/master.csv` |
| Tape | `us-stocks-in-play/2026-11-30.md` |
| Sector source | `daily-screens/2026-11-30/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 873 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

