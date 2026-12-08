# Sector flow — the 2026-12-02 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-02/master.csv` and `us-stocks-in-play/2026-12-02.md` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 961 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 19 sector(s) carry no tape read: Health Technology, Finance, Producer Manufacturing, (unlabelled), Non-Energy Minerals, Commercial Services. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 182 | 18.9% | 18.1% | +0.89 | +3.47 | — | — |
| Technology Services | 145 | 15.1% | 14.8% | +0.32 | +1.17 | -0.91 | +2.08 |
| Electronic Technology | 129 | 13.4% | 13.6% | -0.19 | -1.28 | -1.71 | — |
| Finance | 68 | 7.1% | 8.7% | -1.61 | +0.13 | — | — |
| Producer Manufacturing | 51 | 5.3% | 6.1% | -0.77 | -0.26 | — | — |
| (unlabelled) | 50 | 5.2% | 3.8% | +1.44 | — | — | — |
| Non-Energy Minerals | 45 | 4.7% | 4.7% | -0.05 | +1.14 | — | — |
| Commercial Services | 39 | 4.1% | 2.5% | +1.55 | +2.08 | — | — |
| Industrial Services | 37 | 3.9% | 3.8% | +0.09 | +1.75 | — | — |
| Consumer Non-Durables | 33 | 3.4% | 3.1% | +0.34 | +0.64 | — | — |
| Energy Minerals | 33 | 3.4% | 3.4% | +0.05 | +0.96 | — | — |
| Consumer Services | 29 | 3.0% | 3.6% | -0.55 | +0.00 | — | — |
| Retail Trade | 29 | 3.0% | 3.0% | +0.03 | -1.25 | — | — |
| Transportation | 19 | 2.0% | 2.4% | -0.43 | +1.33 | — | — |
| Health Services | 16 | 1.7% | 1.5% | +0.12 | +2.31 | — | — |
| Utilities | 16 | 1.7% | 2.2% | -0.56 | +1.52 | — | — |
| Consumer Durables | 12 | 1.2% | 1.2% | +0.00 | -1.53 | — | — |
| Process Industries | 10 | 1.0% | 1.4% | -0.31 | +1.22 | — | — |
| Communications | 9 | 0.9% | 1.0% | -0.03 | +1.96 | — | — |
| Distribution Services | 7 | 0.7% | 1.2% | -0.43 | +0.19 | — | — |
| Miscellaneous | 2 | 0.2% | 0.1% | +0.11 | +4.74 | — | — |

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
| Technology Services | +1.17 | -0.91 | +2.08 | XLK -0.91% |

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
| Board | `daily-screens/2026-12-02/master.csv` |
| Tape | `us-stocks-in-play/2026-12-02.md` |
| Sector source | `daily-screens/2026-12-02/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 961 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

