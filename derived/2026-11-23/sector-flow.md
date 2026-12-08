# Sector flow — the 2026-11-23 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-23/master.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 1477 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 21 sector(s) carry no tape read: Finance, Health Technology, Technology Services, Electronic Technology, Producer Manufacturing, Non-Energy Minerals. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Finance | 357 | 24.2% | 27.3% | -3.15 | +1.67 | — | — |
| Health Technology | 179 | 12.1% | 11.6% | +0.51 | +4.47 | — | — |
| Technology Services | 159 | 10.8% | 10.5% | +0.23 | +5.95 | — | — |
| Electronic Technology | 156 | 10.6% | 10.4% | +0.11 | +10.35 | — | — |
| Producer Manufacturing | 107 | 7.2% | 5.1% | +2.15 | +5.89 | — | — |
| Non-Energy Minerals | 69 | 4.7% | 3.1% | +1.55 | +6.57 | — | — |
| Consumer Services | 54 | 3.7% | 3.8% | -0.18 | +2.65 | — | — |
| Consumer Non-Durables | 50 | 3.4% | 4.1% | -0.72 | +0.24 | — | — |
| Utilities | 45 | 3.0% | 3.6% | -0.52 | +0.90 | — | — |
| Industrial Services | 44 | 3.0% | 3.5% | -0.50 | +4.88 | — | — |
| Retail Trade | 41 | 2.8% | 2.7% | +0.10 | +2.80 | — | — |
| Commercial Services | 37 | 2.5% | 1.8% | +0.72 | +4.68 | — | — |
| Process Industries | 31 | 2.1% | 1.7% | +0.40 | +4.04 | — | — |
| Transportation | 29 | 2.0% | 2.0% | +0.00 | +3.32 | — | — |
| Consumer Durables | 26 | 1.8% | 1.7% | +0.06 | +4.46 | — | — |
| Energy Minerals | 22 | 1.5% | 2.0% | -0.47 | -1.33 | — | — |
| Health Services | 20 | 1.4% | 1.7% | -0.35 | +3.17 | — | — |
| Communications | 18 | 1.2% | 1.1% | +0.15 | +3.87 | — | — |
| Distribution Services | 16 | 1.1% | 0.9% | +0.19 | +3.60 | — | — |
| (unlabelled) | 10 | 0.7% | 1.0% | -0.30 | — | — | — |
| Miscellaneous | 7 | 0.5% | 0.5% | +0.02 | +1.79 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-11-20`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| Finance | 27.3% | 24.2% | -3.15 |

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
| Board | `daily-screens/2026-11-23/master.csv` |
| Tape | `— none for this date` |
| Sector source | `daily-screens/2026-11-23/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1477 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

