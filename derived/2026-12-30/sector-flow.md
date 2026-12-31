# Sector flow — the 2026-12-30 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-30/master.csv` and `us-stocks-in-play/2026-12-30.md` (neither source is modified) · **Built:** 2026-12-31 · **Covers:** 578 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 15 sector(s) carry no tape read: (unlabelled), Producer Manufacturing, Transportation, Industrial Services, Non-Energy Minerals, Consumer Services. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Technology Services | 103 | 17.8% | 15.6% | +2.18 | +0.07 | -0.66 | — |
| Electronic Technology | 80 | 13.8% | 15.1% | -1.30 | -1.07 | -1.10 | — |
| (unlabelled) | 79 | 13.7% | 7.5% | +6.18 | — | — | — |
| Health Technology | 72 | 12.5% | 11.3% | +1.15 | -1.19 | -0.56 | — |
| Finance | 38 | 6.6% | 8.2% | -1.58 | -1.48 | -0.96 | — |
| Producer Manufacturing | 25 | 4.3% | 4.0% | +0.34 | -2.57 | — | — |
| Transportation | 24 | 4.2% | 5.2% | -1.01 | -0.33 | — | — |
| Industrial Services | 22 | 3.8% | 4.7% | -0.85 | -1.21 | — | — |
| Non-Energy Minerals | 22 | 3.8% | 3.8% | -0.02 | -2.34 | — | — |
| Consumer Services | 19 | 3.3% | 3.3% | -0.04 | -0.51 | — | — |
| Retail Trade | 15 | 2.6% | 3.8% | -1.23 | -2.07 | — | — |
| Commercial Services | 14 | 2.4% | 2.0% | +0.42 | -0.90 | — | — |
| Consumer Non-Durables | 13 | 2.2% | 2.3% | -0.08 | -0.62 | — | — |
| Energy Minerals | 13 | 2.2% | 5.5% | -3.24 | -1.97 | -0.70 | — |
| Communications | 9 | 1.6% | 1.3% | +0.23 | -2.27 | — | — |
| Distribution Services | 9 | 1.6% | 0.7% | +0.89 | +0.42 | — | — |
| Consumer Durables | 7 | 1.2% | 1.0% | +0.21 | -0.72 | — | — |
| Utilities | 6 | 1.0% | 1.0% | +0.04 | -1.22 | — | — |
| Health Services | 5 | 0.9% | 1.5% | -0.63 | -1.23 | -0.56 | — |
| Process Industries | 2 | 0.3% | 1.3% | -0.98 | +0.07 | — | — |
| Miscellaneous | 1 | 0.2% | 0.8% | -0.66 | +6.53 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-29`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 7.5% | 13.7% | +6.18 |
| Energy Minerals | 5.5% | 2.2% | -3.24 |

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
| Board | `daily-screens/2026-12-30/master.csv` |
| Tape | `us-stocks-in-play/2026-12-30.md` |
| Sector source | `daily-screens/2026-12-30/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 578 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

