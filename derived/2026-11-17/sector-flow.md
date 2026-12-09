# Sector flow — the 2026-11-17 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-17/master.csv` and `us-stocks-in-play/2026-11-17.md` (neither source is modified) · **Built:** 2026-12-09 · **Covers:** 1150 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 19 sector(s) carry no tape read: Finance, Health Technology, Producer Manufacturing, Utilities, Consumer Services, Consumer Non-Durables. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Finance | 365 | 31.7% | 32.3% | -0.59 | -1.44 | — | — |
| Health Technology | 128 | 11.1% | 11.2% | -0.05 | -0.60 | — | — |
| Technology Services | 118 | 10.3% | 9.9% | +0.37 | -2.25 | -0.89 | — |
| Electronic Technology | 110 | 9.6% | 9.4% | +0.20 | -0.56 | -0.89 | — |
| Producer Manufacturing | 50 | 4.3% | 4.4% | -0.04 | -0.87 | — | — |
| Utilities | 47 | 4.1% | 4.0% | +0.13 | -1.47 | — | — |
| Consumer Services | 40 | 3.5% | 3.3% | +0.21 | -1.20 | — | — |
| Consumer Non-Durables | 39 | 3.4% | 4.0% | -0.57 | -1.32 | — | — |
| Industrial Services | 33 | 2.9% | 2.9% | -0.05 | -0.38 | — | — |
| Non-Energy Minerals | 31 | 2.7% | 2.6% | +0.12 | +0.20 | — | — |
| Retail Trade | 30 | 2.6% | 2.1% | +0.46 | -1.06 | — | — |
| Transportation | 24 | 2.1% | 2.0% | +0.11 | -1.61 | — | — |
| Commercial Services | 22 | 1.9% | 2.4% | -0.50 | -1.40 | — | — |
| Health Services | 21 | 1.8% | 2.2% | -0.41 | -1.96 | — | — |
| Energy Minerals | 19 | 1.6% | 1.3% | +0.36 | -0.74 | — | — |
| Communications | 17 | 1.5% | 1.4% | +0.10 | -0.32 | — | — |
| Consumer Durables | 15 | 1.3% | 1.3% | +0.01 | -1.89 | — | — |
| Process Industries | 14 | 1.2% | 1.0% | +0.19 | -1.12 | — | — |
| Miscellaneous | 11 | 1.0% | 0.9% | +0.01 | -1.78 | — | — |
| Distribution Services | 9 | 0.8% | 0.7% | +0.09 | -1.29 | — | — |
| (unlabelled) | 7 | 0.6% | 0.8% | -0.16 | — | — | — |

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
| Board | `daily-screens/2026-11-17/master.csv` |
| Tape | `us-stocks-in-play/2026-11-17.md` |
| Sector source | `daily-screens/2026-11-17/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1150 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

