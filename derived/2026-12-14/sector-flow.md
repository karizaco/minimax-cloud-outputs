# Sector flow — the 2026-12-14 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-14/master.csv` and `us-stocks-in-play/2026-12-14.md` (neither source is modified) · **Built:** 2026-12-27 · **Covers:** 799 board rows across 20 sector(s), factset-like vocabulary · read-only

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
>    - 16 sector(s) carry no tape read: Health Technology, Producer Manufacturing, Industrial Services, Retail Trade, (unlabelled), Non-Energy Minerals. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 131 | 16.4% | 14.1% | +2.27 | +1.10 | — | — |
| Technology Services | 128 | 16.0% | 16.1% | -0.13 | -1.15 | -1.74 | — |
| Electronic Technology | 113 | 14.1% | 16.3% | -2.15 | -1.77 | -2.31 | — |
| Finance | 83 | 10.4% | 8.3% | +2.05 | -0.22 | -1.10 | — |
| Producer Manufacturing | 54 | 6.8% | 5.7% | +1.11 | -0.53 | — | — |
| Industrial Services | 33 | 4.1% | 3.6% | +0.50 | -1.13 | — | — |
| Retail Trade | 29 | 3.6% | 2.6% | +1.07 | -0.57 | — | — |
| (unlabelled) | 27 | 3.4% | 6.5% | -3.08 | — | — | — |
| Non-Energy Minerals | 26 | 3.2% | 5.1% | -1.86 | -3.28 | — | — |
| Consumer Non-Durables | 24 | 3.0% | 3.4% | -0.36 | -0.24 | — | — |
| Consumer Services | 22 | 2.8% | 3.6% | -0.88 | -0.86 | — | — |
| Energy Minerals | 20 | 2.5% | 1.9% | +0.62 | -0.97 | -0.76 | — |
| Commercial Services | 19 | 2.4% | 2.0% | +0.36 | +1.66 | — | — |
| Transportation | 18 | 2.2% | 2.4% | -0.17 | -2.79 | — | — |
| Utilities | 18 | 2.2% | 1.5% | +0.77 | +3.49 | — | — |
| Consumer Durables | 14 | 1.8% | 2.0% | -0.27 | -0.58 | — | — |
| Process Industries | 14 | 1.8% | 1.4% | +0.40 | +0.54 | — | — |
| Health Services | 11 | 1.4% | 1.4% | +0.03 | +1.15 | — | — |
| Communications | 10 | 1.2% | 1.4% | -0.10 | +0.68 | — | — |
| Distribution Services | 5 | 0.6% | 0.5% | +0.09 | -1.11 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-10`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 6.5% | 3.4% | -3.08 |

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
| Board | `daily-screens/2026-12-14/master.csv` |
| Tape | `us-stocks-in-play/2026-12-14.md` |
| Sector source | `daily-screens/2026-12-14/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 799 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

