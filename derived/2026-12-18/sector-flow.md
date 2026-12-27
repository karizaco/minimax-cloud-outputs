# Sector flow — the 2026-12-18 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-18/master.csv` and `us-stocks-in-play/2026-12-18.md` (neither source is modified) · **Built:** 2026-12-27 · **Covers:** 1236 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 9 sector(s) carry no tape read: Consumer Services, Retail Trade, Consumer Non-Durables, (unlabelled), Communications, Utilities. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 192 | 15.5% | 17.7% | -2.17 | -0.85 | +0.22 | — |
| Technology Services | 190 | 15.4% | 14.1% | +1.23 | +3.75 | +1.66 | +2.09 |
| Electronic Technology | 162 | 13.1% | 13.5% | -0.39 | +2.46 | +1.03 | — |
| Finance | 120 | 9.7% | 10.8% | -1.06 | +0.90 | +1.23 | — |
| Producer Manufacturing | 63 | 5.1% | 6.0% | -0.92 | +1.86 | +1.48 | — |
| Industrial Services | 62 | 5.0% | 3.9% | +1.10 | +3.17 | +1.48 | — |
| Non-Energy Minerals | 58 | 4.7% | 4.4% | +0.31 | +1.08 | +1.04 | — |
| Energy Minerals | 46 | 3.7% | 2.5% | +1.17 | +2.84 | +2.42 | — |
| Consumer Services | 45 | 3.6% | 2.9% | +0.72 | +3.02 | — | — |
| Retail Trade | 42 | 3.4% | 2.7% | +0.66 | +2.98 | — | — |
| Commercial Services | 40 | 3.2% | 2.9% | +0.32 | +1.10 | +1.48 | — |
| Consumer Non-Durables | 35 | 2.8% | 2.5% | +0.28 | +1.01 | — | — |
| Transportation | 33 | 2.7% | 2.6% | +0.02 | +2.44 | +1.48 | — |
| (unlabelled) | 31 | 2.5% | 4.2% | -1.69 | — | — | — |
| Health Services | 24 | 1.9% | 1.8% | +0.12 | +1.52 | +0.22 | — |
| Process Industries | 24 | 1.9% | 1.6% | +0.39 | +0.79 | +1.04 | — |
| Communications | 20 | 1.6% | 1.2% | +0.43 | +3.72 | — | — |
| Utilities | 20 | 1.6% | 1.6% | +0.07 | +0.43 | — | — |
| Consumer Durables | 13 | 1.1% | 1.7% | -0.68 | +2.15 | — | — |
| Distribution Services | 13 | 1.1% | 1.0% | +0.05 | +1.69 | — | — |
| Miscellaneous | 3 | 0.2% | 0.2% | +0.06 | +3.16 | — | — |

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
| Technology Services | +3.75 | +1.66 | +2.09 | XLK +1.66% |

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
| Board | `daily-screens/2026-12-18/master.csv` |
| Tape | `us-stocks-in-play/2026-12-18.md` |
| Sector source | `daily-screens/2026-12-18/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1236 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

