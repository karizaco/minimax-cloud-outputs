# Sector flow — the 2026-12-10 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-10/master.csv` (neither source is modified) · **Built:** 2027-01-02 · **Covers:** 743 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 21 sector(s) carry no tape read: Electronic Technology, Technology Services, Health Technology, Finance, (unlabelled), Producer Manufacturing. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Electronic Technology | 121 | 16.3% | 12.8% | +3.46 | -4.95 | — | — |
| Technology Services | 120 | 16.1% | 15.3% | +0.86 | -3.96 | — | — |
| Health Technology | 105 | 14.1% | 13.9% | +0.18 | -2.68 | — | — |
| Finance | 62 | 8.3% | 8.2% | +0.19 | -3.58 | — | — |
| (unlabelled) | 48 | 6.5% | 12.1% | -5.59 | — | — | — |
| Producer Manufacturing | 42 | 5.7% | 5.0% | +0.63 | -5.23 | — | — |
| Non-Energy Minerals | 38 | 5.1% | 4.9% | +0.20 | -7.19 | — | — |
| Consumer Services | 27 | 3.6% | 2.9% | +0.73 | -1.73 | — | — |
| Industrial Services | 27 | 3.6% | 3.5% | +0.17 | -5.24 | — | — |
| Consumer Non-Durables | 25 | 3.4% | 2.5% | +0.90 | -2.90 | — | — |
| Retail Trade | 19 | 2.6% | 2.8% | -0.23 | -2.00 | — | — |
| Transportation | 18 | 2.4% | 2.6% | -0.15 | -3.26 | — | — |
| Commercial Services | 15 | 2.0% | 3.1% | -1.10 | -2.32 | — | — |
| Consumer Durables | 15 | 2.0% | 1.8% | +0.23 | -0.95 | — | — |
| Energy Minerals | 14 | 1.9% | 3.1% | -1.24 | -1.56 | — | — |
| Utilities | 11 | 1.5% | 1.3% | +0.14 | -2.30 | — | — |
| Communications | 10 | 1.4% | 1.1% | +0.23 | -2.51 | — | — |
| Health Services | 10 | 1.4% | 1.2% | +0.12 | -3.87 | — | — |
| Process Industries | 10 | 1.4% | 1.1% | +0.23 | -3.55 | — | — |
| Distribution Services | 4 | 0.5% | 0.8% | -0.24 | -0.05 | — | — |
| Miscellaneous | 2 | 0.3% | — | — | -0.40 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-09`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 12.1% | 6.5% | -5.59 |
| Electronic Technology | 12.8% | 16.3% | +3.46 |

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
| Board | `daily-screens/2026-12-10/master.csv` |
| Tape | `— none for this date` |
| Sector source | `daily-screens/2026-12-10/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 743 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

