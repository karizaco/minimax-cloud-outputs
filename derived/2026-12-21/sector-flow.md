# Sector flow — the 2026-12-21 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-21/master.csv` and `us-stocks-in-play/2026-12-21.md` (neither source is modified) · **Built:** 2026-12-31 · **Covers:** 992 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 9 sector(s) carry no tape read: Consumer Services, Retail Trade, (unlabelled), Consumer Non-Durables, Consumer Durables, Utilities. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Technology Services | 165 | 16.6% | 15.4% | +1.26 | +0.94 | +0.18 | — |
| Health Technology | 136 | 13.7% | 15.5% | -1.82 | +0.43 | +0.02 | — |
| Electronic Technology | 130 | 13.1% | 13.1% | -0.01 | +0.21 | -0.41 | — |
| Finance | 102 | 10.3% | 9.7% | +0.57 | +0.44 | +0.05 | — |
| Industrial Services | 46 | 4.6% | 5.0% | -0.38 | +1.50 | +0.49 | — |
| Non-Energy Minerals | 43 | 4.3% | 4.7% | -0.36 | +1.05 | -0.27 | — |
| Producer Manufacturing | 42 | 4.2% | 5.1% | -0.87 | +0.93 | +0.49 | — |
| Consumer Services | 41 | 4.1% | 3.6% | +0.49 | +0.34 | — | — |
| Energy Minerals | 38 | 3.8% | 3.7% | +0.11 | +1.29 | +0.82 | — |
| Retail Trade | 34 | 3.4% | 3.4% | +0.03 | -0.77 | — | — |
| (unlabelled) | 32 | 3.2% | 2.5% | +0.72 | — | — | — |
| Commercial Services | 31 | 3.1% | 3.2% | -0.12 | +1.40 | +0.49 | — |
| Consumer Non-Durables | 28 | 2.8% | 2.8% | -0.01 | -0.70 | — | — |
| Transportation | 26 | 2.6% | 2.7% | -0.05 | +0.87 | +0.49 | — |
| Process Industries | 21 | 2.1% | 1.9% | +0.18 | +1.91 | -0.27 | +2.18 |
| Consumer Durables | 20 | 2.0% | 1.1% | +0.97 | +4.55 | — | — |
| Utilities | 18 | 1.8% | 1.6% | +0.19 | +0.24 | — | — |
| Communications | 17 | 1.7% | 1.6% | +0.09 | +1.12 | — | — |
| Health Services | 15 | 1.5% | 1.9% | -0.43 | +2.04 | +0.02 | +2.02 |
| Distribution Services | 6 | 0.6% | 1.1% | -0.45 | +0.21 | — | — |
| Miscellaneous | 1 | 0.1% | 0.2% | -0.14 | +3.37 | — | — |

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
| Process Industries | +1.91 | -0.27 | +2.18 | XLB -0.27% |
| Health Services | +2.04 | +0.02 | +2.02 | XLV +0.02% |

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
| Board | `daily-screens/2026-12-21/master.csv` |
| Tape | `us-stocks-in-play/2026-12-21.md` |
| Sector source | `daily-screens/2026-12-21/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 992 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

