# Sector flow — the 2026-12-28 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-28/master.csv` and `us-stocks-in-play/2026-12-28.md` (neither source is modified) · **Built:** 2026-12-29 · **Covers:** 569 board rows across 20 sector(s), factset-like vocabulary · read-only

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
>    - 20 sector(s) carry no tape read: Electronic Technology, Technology Services, Health Technology, (unlabelled), Finance, Producer Manufacturing. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Electronic Technology | 97 | 17.1% | 13.2% | +3.90 | -0.39 | — | — |
| Technology Services | 95 | 16.7% | 13.9% | +2.84 | -0.30 | — | — |
| Health Technology | 64 | 11.2% | 14.0% | -2.75 | -1.60 | — | — |
| (unlabelled) | 52 | 9.1% | 15.8% | -6.70 | — | — | — |
| Finance | 44 | 7.7% | 7.6% | +0.09 | -0.46 | — | — |
| Producer Manufacturing | 28 | 4.9% | 4.7% | +0.25 | +0.40 | — | — |
| Non-Energy Minerals | 27 | 4.8% | 4.0% | +0.79 | +0.64 | — | — |
| Energy Minerals | 23 | 4.0% | 3.4% | +0.65 | +0.60 | — | — |
| Industrial Services | 19 | 3.3% | 3.7% | -0.34 | +0.46 | — | — |
| Retail Trade | 19 | 3.3% | 2.0% | +1.36 | -0.30 | — | — |
| Consumer Services | 17 | 3.0% | 3.2% | -0.26 | +0.20 | — | — |
| Transportation | 16 | 2.8% | 2.3% | +0.55 | +0.80 | — | — |
| Commercial Services | 13 | 2.3% | 2.8% | -0.55 | -0.30 | — | — |
| Communications | 13 | 2.3% | 1.8% | +0.44 | -0.44 | — | — |
| Consumer Non-Durables | 11 | 1.9% | 2.1% | -0.19 | +0.34 | — | — |
| Health Services | 9 | 1.6% | 1.7% | -0.12 | -0.79 | — | — |
| Utilities | 8 | 1.4% | 1.1% | +0.28 | -0.01 | — | — |
| Consumer Durables | 7 | 1.2% | 1.0% | +0.24 | -3.35 | — | — |
| Distribution Services | 5 | 0.9% | 0.4% | +0.46 | +0.20 | — | — |
| Process Industries | 2 | 0.3% | 1.1% | -0.78 | -1.67 | — | — |

**What this table means.** `Share` is the sector's percentage of the published
board. `Median chg` is the median session change of that sector's names on the
board — a median, not a mean, so one 70% mover does not carry a sector. `Tape` is
the median change of the mapped ETFs as the in-play digest published them.

**What it does not mean.** It is not a performance attribution and not a return.
The board is a screen output, so a sector's median change describes *names that
passed a momentum screen in that sector*, which is a biased sample of the sector
by construction. A reader should not infer sector performance from it — that is
what the `Tape` column is for, and the two measure different things on purpose.

### Where the board moved, versus `2026-12-24`

Sectors whose share of the board moved at least 3 pp.

| Sector | Prev share | Share | Δ |
|---|---|---|---|
| (unlabelled) | 15.8% | 9.1% | -6.70 |
| Electronic Technology | 13.2% | 17.1% | +3.90 |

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
| Board | `daily-screens/2026-12-28/master.csv` |
| Tape | `us-stocks-in-play/2026-12-28.md` |
| Sector source | `daily-screens/2026-12-28/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 569 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

