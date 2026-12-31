# Sector flow — the 2026-12-15 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-15/master.csv` and `us-stocks-in-play/2026-12-15.md` (neither source is modified) · **Built:** 2026-12-31 · **Covers:** 659 board rows across 20 sector(s), factset-like vocabulary · read-only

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
>    - 16 sector(s) carry no tape read: Health Technology, Producer Manufacturing, (unlabelled), Retail Trade, Industrial Services, Consumer Non-Durables. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Health Technology | 113 | 17.1% | 16.4% | +0.75 | +0.99 | — | — |
| Technology Services | 109 | 16.5% | 16.0% | +0.52 | +0.42 | -0.80 | — |
| Electronic Technology | 104 | 15.8% | 14.1% | +1.64 | -0.41 | -1.04 | — |
| Finance | 74 | 11.2% | 10.4% | +0.84 | -1.79 | -1.58 | — |
| Producer Manufacturing | 30 | 4.5% | 6.8% | -2.21 | -0.82 | — | — |
| (unlabelled) | 27 | 4.1% | 3.4% | +0.72 | — | — | — |
| Retail Trade | 26 | 4.0% | 3.6% | +0.32 | -1.96 | — | — |
| Industrial Services | 25 | 3.8% | 4.1% | -0.34 | -0.92 | — | — |
| Consumer Non-Durables | 23 | 3.5% | 3.0% | +0.49 | -0.51 | — | — |
| Non-Energy Minerals | 22 | 3.3% | 3.2% | +0.09 | -0.47 | — | — |
| Consumer Services | 19 | 2.9% | 2.8% | +0.13 | -1.23 | — | — |
| Energy Minerals | 16 | 2.4% | 2.5% | -0.07 | -2.69 | -2.30 | — |
| Utilities | 14 | 2.1% | 2.2% | -0.13 | -0.12 | — | — |
| Communications | 11 | 1.7% | 1.2% | +0.42 | -0.57 | — | — |
| Commercial Services | 10 | 1.5% | 2.4% | -0.86 | -2.22 | — | — |
| Consumer Durables | 9 | 1.4% | 1.8% | -0.38 | -2.78 | — | — |
| Process Industries | 9 | 1.4% | 1.8% | -0.38 | -2.50 | — | — |
| Transportation | 9 | 1.4% | 2.2% | -0.88 | -1.89 | — | — |
| Health Services | 5 | 0.8% | 1.4% | -0.62 | -0.08 | — | — |
| Distribution Services | 4 | 0.6% | 0.6% | -0.02 | +0.65 | — | — |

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
| Board | `daily-screens/2026-12-15/master.csv` |
| Tape | `us-stocks-in-play/2026-12-15.md` |
| Sector source | `daily-screens/2026-12-15/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 659 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

