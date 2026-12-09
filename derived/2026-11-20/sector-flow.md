# Sector flow — the 2026-11-20 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-20/master.csv` and `us-stocks-in-play/2026-11-20.md` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 1120 board rows across 21 sector(s), factset-like vocabulary · read-only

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
| Finance | 306 | 27.3% | 25.9% | +1.46 | -0.70 | -1.73 | — |
| Health Technology | 130 | 11.6% | 13.1% | -1.50 | -2.10 | -0.08 | -2.02 |
| Technology Services | 118 | 10.5% | 10.4% | +0.09 | -4.35 | -6.00 | — |
| Electronic Technology | 117 | 10.4% | 10.3% | +0.18 | -10.28 | -8.91 | — |
| Producer Manufacturing | 57 | 5.1% | 5.0% | +0.13 | -5.09 | — | — |
| Consumer Non-Durables | 46 | 4.1% | 4.4% | -0.32 | +0.24 | +0.71 | — |
| Consumer Services | 43 | 3.8% | 3.9% | -0.06 | -2.09 | -2.90 | — |
| Utilities | 40 | 3.6% | 3.5% | +0.03 | +0.16 | -0.67 | — |
| Industrial Services | 39 | 3.5% | 3.1% | +0.38 | -3.99 | — | — |
| Non-Energy Minerals | 35 | 3.1% | 2.4% | +0.73 | -6.28 | -2.15 | -4.13 |
| Retail Trade | 30 | 2.7% | 3.6% | -0.95 | -1.16 | -2.90 | — |
| Energy Minerals | 22 | 2.0% | 1.9% | +0.01 | -0.90 | -0.51 | — |
| Transportation | 22 | 2.0% | 2.3% | -0.34 | -2.34 | — | — |
| Commercial Services | 20 | 1.8% | 1.9% | -0.07 | -0.89 | — | — |
| Consumer Durables | 19 | 1.7% | 2.0% | -0.34 | -2.33 | -2.90 | — |
| Health Services | 19 | 1.7% | 1.5% | +0.19 | -0.31 | -0.08 | — |
| Process Industries | 19 | 1.7% | 1.4% | +0.28 | -1.04 | -2.15 | — |
| Communications | 12 | 1.1% | 1.2% | -0.17 | -0.34 | — | — |
| (unlabelled) | 11 | 1.0% | 0.7% | +0.27 | — | — | — |
| Distribution Services | 10 | 0.9% | 0.6% | +0.27 | -0.90 | -2.90 | +2.00 |
| Miscellaneous | 5 | 0.5% | 0.7% | -0.26 | -1.42 | — | — |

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

Sectors where the board's median name and the mapped ETF disagree by at least
2 pp. This is the column that distinguishes a sector tape from a
stock-picking one.

| Sector | Board median | Tape | Gap | Tape detail |
|---|---|---|---|---|
| Non-Energy Minerals | -6.28 | -2.15 | -4.13 | XLB -2.15% |
| Health Technology | -2.10 | -0.08 | -2.02 | XLV -0.08% |
| Distribution Services | -0.90 | -2.90 | +2.00 | XLY -2.90% |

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
| Board | `daily-screens/2026-11-20/master.csv` |
| Tape | `us-stocks-in-play/2026-11-20.md` |
| Sector source | `daily-screens/2026-11-20/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1120 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

