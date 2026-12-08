# Sector flow — the 2026-12-03 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-03/master.csv` and `us-stocks-in-play/2026-12-03.md` (neither source is modified) · **Built:** 2026-12-08 · **Covers:** 943 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 18 sector(s) carry no tape read: Health Technology, (unlabelled), Producer Manufacturing, Non-Energy Minerals, Commercial Services, Consumer Non-Durables. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 171 | 18.1% | 18.9% | -0.81 | +0.18 | — | — |
| Technology Services | 149 | 15.8% | 15.1% | +0.71 | +0.49 | +1.84 | — |
| Electronic Technology | 136 | 14.4% | 13.4% | +1.00 | +3.54 | +2.43 | — |
| (unlabelled) | 77 | 8.2% | 5.2% | +2.97 | — | — | — |
| Finance | 75 | 8.0% | 7.1% | +0.87 | -0.41 | -1.08 | — |
| Producer Manufacturing | 50 | 5.3% | 5.3% | -0.01 | +2.51 | — | — |
| Non-Energy Minerals | 44 | 4.7% | 4.7% | -0.01 | +1.94 | — | — |
| Commercial Services | 36 | 3.8% | 4.1% | -0.24 | +0.07 | — | — |
| Consumer Non-Durables | 30 | 3.2% | 3.4% | -0.25 | +0.52 | — | — |
| Retail Trade | 29 | 3.1% | 3.0% | +0.06 | -0.01 | — | — |
| Industrial Services | 28 | 3.0% | 3.9% | -0.88 | +0.18 | — | — |
| Consumer Services | 27 | 2.9% | 3.0% | -0.16 | +0.12 | — | — |
| Energy Minerals | 15 | 1.6% | 3.4% | -1.84 | -0.50 | — | — |
| Transportation | 14 | 1.5% | 2.0% | -0.50 | +0.53 | — | — |
| Utilities | 14 | 1.5% | 1.7% | -0.18 | +1.58 | — | — |
| Health Services | 12 | 1.3% | 1.7% | -0.39 | +1.02 | — | — |
| Communications | 9 | 0.9% | 0.9% | +0.01 | -0.69 | — | — |
| Distribution Services | 9 | 0.9% | 0.7% | +0.22 | +1.75 | — | — |
| Consumer Durables | 8 | 0.8% | 1.2% | -0.40 | -0.68 | — | — |
| Process Industries | 8 | 0.8% | 1.0% | -0.19 | +2.52 | — | — |
| Miscellaneous | 2 | 0.2% | 0.2% | +0.00 | +3.94 | — | — |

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
| Board | `daily-screens/2026-12-03/master.csv` |
| Tape | `us-stocks-in-play/2026-12-03.md` |
| Sector source | `daily-screens/2026-12-03/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 943 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

