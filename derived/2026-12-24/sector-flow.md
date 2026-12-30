# Sector flow — the 2026-12-24 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-24/master.csv` (neither source is modified) · **Built:** 2026-12-30 · **Covers:** 707 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 21 sector(s) carry no tape read: (unlabelled), Health Technology, Technology Services, Electronic Technology, Finance, Producer Manufacturing. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| (unlabelled) | 112 | 15.8% | 12.2% | +3.64 | — | — | — |
| Health Technology | 99 | 14.0% | 15.8% | -1.78 | +0.20 | — | — |
| Technology Services | 98 | 13.9% | 13.3% | +0.60 | +1.12 | — | — |
| Electronic Technology | 93 | 13.2% | 14.7% | -1.57 | -0.60 | — | — |
| Finance | 54 | 7.6% | 8.1% | -0.45 | +1.18 | — | — |
| Producer Manufacturing | 33 | 4.7% | 5.2% | -0.50 | +1.17 | — | — |
| Non-Energy Minerals | 28 | 4.0% | 5.0% | -1.08 | +0.25 | — | — |
| Industrial Services | 26 | 3.7% | 3.5% | +0.23 | +0.53 | — | — |
| Energy Minerals | 24 | 3.4% | 2.6% | +0.74 | +0.61 | — | — |
| Consumer Services | 23 | 3.2% | 2.4% | +0.86 | +1.42 | — | — |
| Commercial Services | 20 | 2.8% | 2.8% | +0.04 | +0.59 | — | — |
| Transportation | 16 | 2.3% | 2.2% | +0.01 | +0.59 | — | — |
| Consumer Non-Durables | 15 | 2.1% | 2.1% | +0.00 | +0.62 | — | — |
| Retail Trade | 14 | 2.0% | 2.0% | -0.01 | -0.30 | — | — |
| Communications | 13 | 1.8% | 2.1% | -0.28 | +0.24 | — | — |
| Health Services | 12 | 1.7% | 1.6% | +0.11 | +0.18 | — | — |
| Process Industries | 8 | 1.1% | 0.9% | +0.20 | -0.16 | — | — |
| Utilities | 8 | 1.1% | 1.1% | +0.07 | +0.84 | — | — |
| Consumer Durables | 7 | 1.0% | 1.3% | -0.34 | +0.54 | — | — |
| Distribution Services | 3 | 0.4% | 0.7% | -0.24 | +0.75 | — | — |
| Miscellaneous | 1 | 0.1% | 0.4% | -0.26 | +0.50 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-23`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 12.2% | 15.8% | +3.64 |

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
| Board | `daily-screens/2026-12-24/master.csv` |
| Tape | `— none for this date` |
| Sector source | `daily-screens/2026-12-24/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 707 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

