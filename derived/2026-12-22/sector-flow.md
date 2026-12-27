# Sector flow — the 2026-12-22 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-22/master.csv` and `us-stocks-in-play/2026-12-22.md` (neither source is modified) · **Built:** 2026-12-27 · **Covers:** 710 board rows across 20 sector(s), factset-like vocabulary · read-only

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
>    - 10 sector(s) carry no tape read: (unlabelled), Non-Energy Minerals, Consumer Services, Consumer Non-Durables, Retail Trade, Communications. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 120 | 16.9% | 13.7% | +3.19 | -0.43 | +0.28 | — |
| Technology Services | 114 | 16.1% | 16.6% | -0.57 | -1.01 | -2.25 | — |
| Electronic Technology | 97 | 13.7% | 13.1% | +0.56 | -4.59 | -3.50 | — |
| (unlabelled) | 62 | 8.7% | 3.2% | +5.50 | — | — | — |
| Finance | 61 | 8.6% | 10.3% | -1.69 | +0.35 | +0.55 | — |
| Energy Minerals | 33 | 4.7% | 3.8% | +0.82 | +1.96 | +1.46 | — |
| Producer Manufacturing | 33 | 4.7% | 4.2% | +0.42 | -1.99 | -0.19 | — |
| Non-Energy Minerals | 29 | 4.1% | 4.3% | -0.25 | +0.23 | — | — |
| Industrial Services | 20 | 2.8% | 4.6% | -1.82 | -0.72 | -0.19 | — |
| Commercial Services | 18 | 2.5% | 3.1% | -0.58 | +0.95 | -0.19 | — |
| Consumer Services | 18 | 2.5% | 4.1% | -1.59 | +0.45 | — | — |
| Consumer Non-Durables | 17 | 2.4% | 2.8% | -0.43 | +0.71 | — | — |
| Transportation | 17 | 2.4% | 2.6% | -0.23 | +1.69 | -0.19 | — |
| Retail Trade | 16 | 2.2% | 3.4% | -1.18 | -0.18 | — | — |
| Communications | 15 | 2.1% | 1.7% | +0.40 | +0.27 | — | — |
| Consumer Durables | 13 | 1.8% | 2.0% | -0.19 | -1.29 | — | — |
| Health Services | 11 | 1.6% | 1.5% | +0.04 | -0.73 | +0.28 | — |
| Utilities | 7 | 1.0% | 1.8% | -0.82 | +0.09 | — | — |
| Process Industries | 6 | 0.8% | 2.1% | -1.27 | -2.00 | — | — |
| Distribution Services | 3 | 0.4% | 0.6% | -0.18 | +0.85 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-21`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 3.2% | 8.7% | +5.50 |
| Health Technology | 13.7% | 16.9% | +3.19 |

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
| Board | `daily-screens/2026-12-22/master.csv` |
| Tape | `us-stocks-in-play/2026-12-22.md` |
| Sector source | `daily-screens/2026-12-22/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 710 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

