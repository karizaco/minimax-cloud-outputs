# Sector flow — the 2026-11-27 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-27/master.csv` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 1265 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 21 sector(s) carry no tape read: Finance, Health Technology, Electronic Technology, Technology Services, Producer Manufacturing, Non-Energy Minerals. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Finance | 325 | 25.7% | 23.7% | +1.97 | +0.50 | — | — |
| Health Technology | 145 | 11.5% | 17.5% | -6.04 | +1.01 | — | — |
| Electronic Technology | 137 | 10.8% | 10.0% | +0.87 | +4.96 | — | — |
| Technology Services | 126 | 10.0% | 9.8% | +0.15 | +2.60 | — | — |
| Producer Manufacturing | 71 | 5.6% | 5.4% | +0.19 | +1.99 | — | — |
| Non-Energy Minerals | 55 | 4.3% | 3.9% | +0.47 | +6.87 | — | — |
| Consumer Services | 51 | 4.0% | 3.8% | +0.22 | +1.02 | — | — |
| Consumer Non-Durables | 44 | 3.5% | 3.2% | +0.26 | +0.35 | — | — |
| Utilities | 44 | 3.5% | 2.9% | +0.55 | +0.12 | — | — |
| Industrial Services | 41 | 3.2% | 2.9% | +0.31 | +2.68 | — | — |
| Retail Trade | 39 | 3.1% | 2.9% | +0.15 | +1.49 | — | — |
| Energy Minerals | 30 | 2.4% | 2.0% | +0.39 | +1.29 | — | — |
| Transportation | 29 | 2.3% | 2.0% | +0.31 | +0.90 | — | — |
| Process Industries | 28 | 2.2% | 2.0% | +0.23 | +1.50 | — | — |
| Consumer Durables | 23 | 1.8% | 1.9% | -0.08 | +0.76 | — | — |
| Commercial Services | 20 | 1.6% | 1.6% | -0.03 | +1.21 | — | — |
| Health Services | 17 | 1.3% | 1.5% | -0.20 | +1.08 | — | — |
| Distribution Services | 15 | 1.2% | 0.9% | +0.24 | +0.77 | — | — |
| Communications | 11 | 0.9% | 1.1% | -0.23 | +0.86 | — | — |
| (unlabelled) | 7 | 0.6% | 0.5% | +0.04 | — | — | — |
| Miscellaneous | 7 | 0.6% | 0.4% | +0.18 | +0.85 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-11-25`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| Health Technology | 17.5% | 11.5% | -6.04 |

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
| Board | `daily-screens/2026-11-27/master.csv` |
| Tape | `— none for this date` |
| Sector source | `daily-screens/2026-11-27/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1265 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

