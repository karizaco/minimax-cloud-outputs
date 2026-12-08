# Sector flow — the 2026-11-25 board by sector

**Source:** derived aggregation over `daily-screens/2026-11-25/master.csv` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 1366 board rows across 21 sector(s), factset-like vocabulary · read-only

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
| Finance | 324 | 23.7% | 22.5% | +1.22 | +0.30 | — | — |
| Health Technology | 239 | 17.5% | 18.3% | -0.79 | -0.06 | — | — |
| Electronic Technology | 136 | 10.0% | 9.8% | +0.16 | +1.01 | — | — |
| Technology Services | 134 | 9.8% | 10.2% | -0.35 | +1.10 | — | — |
| Producer Manufacturing | 74 | 5.4% | 5.7% | -0.24 | +1.54 | — | — |
| Non-Energy Minerals | 53 | 3.9% | 2.5% | +1.34 | +3.72 | — | — |
| Consumer Services | 52 | 3.8% | 4.1% | -0.25 | +1.08 | — | — |
| Consumer Non-Durables | 44 | 3.2% | 3.3% | -0.12 | +1.04 | — | — |
| Industrial Services | 40 | 2.9% | 3.0% | -0.05 | +1.73 | — | — |
| Retail Trade | 40 | 2.9% | 3.4% | -0.48 | +1.90 | — | — |
| Utilities | 40 | 2.9% | 2.7% | +0.24 | +0.70 | — | — |
| Energy Minerals | 27 | 2.0% | 1.9% | +0.09 | +1.82 | — | — |
| Process Industries | 27 | 2.0% | 2.0% | +0.02 | +2.40 | — | — |
| Transportation | 27 | 2.0% | 1.9% | +0.09 | +1.21 | — | — |
| Consumer Durables | 26 | 1.9% | 2.2% | -0.35 | +1.83 | — | — |
| Commercial Services | 22 | 1.6% | 2.1% | -0.49 | +1.34 | — | — |
| Health Services | 21 | 1.5% | 1.6% | -0.06 | -0.42 | — | — |
| Communications | 15 | 1.1% | 1.2% | -0.06 | +0.25 | — | — |
| Distribution Services | 13 | 0.9% | 1.0% | -0.07 | +1.36 | — | — |
| (unlabelled) | 7 | 0.5% | 0.4% | +0.07 | — | — | — |
| Miscellaneous | 5 | 0.4% | 0.3% | +0.08 | +1.41 | — | — |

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
| Board | `daily-screens/2026-11-25/master.csv` |
| Tape | `— none for this date` |
| Sector source | `daily-screens/2026-11-25/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 1366 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

