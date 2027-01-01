# Sector flow — the 2026-12-29 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-29/master.csv` and `us-stocks-in-play/2026-12-29.md` (neither source is modified) · **Built:** 2027-01-01 · **Covers:** 601 board rows across 21 sector(s), factset-like vocabulary · read-only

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
>    - 21 sector(s) carry no tape read: Technology Services, Electronic Technology, Health Technology, Finance, (unlabelled), Energy Minerals. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Technology Services | 94 | 15.6% | 16.7% | -1.06 | -0.28 | — | — |
| Electronic Technology | 91 | 15.1% | 17.1% | -1.91 | -1.17 | — | — |
| Health Technology | 68 | 11.3% | 11.2% | +0.06 | -0.57 | — | — |
| Finance | 49 | 8.2% | 7.7% | +0.42 | -0.42 | — | — |
| (unlabelled) | 45 | 7.5% | 9.1% | -1.65 | — | — | — |
| Energy Minerals | 33 | 5.5% | 4.0% | +1.45 | +1.21 | — | — |
| Transportation | 31 | 5.2% | 2.8% | +2.35 | +3.51 | — | — |
| Industrial Services | 28 | 4.7% | 3.3% | +1.32 | +0.07 | — | — |
| Producer Manufacturing | 24 | 4.0% | 4.9% | -0.93 | -1.01 | — | — |
| Non-Energy Minerals | 23 | 3.8% | 4.8% | -0.92 | -0.62 | — | — |
| Retail Trade | 23 | 3.8% | 3.3% | +0.49 | -0.02 | — | — |
| Consumer Services | 20 | 3.3% | 3.0% | +0.34 | -0.02 | — | — |
| Consumer Non-Durables | 14 | 2.3% | 1.9% | +0.40 | +0.48 | — | — |
| Commercial Services | 12 | 2.0% | 2.3% | -0.28 | +1.15 | — | — |
| Health Services | 9 | 1.5% | 1.6% | -0.08 | +0.57 | — | — |
| Communications | 8 | 1.3% | 2.3% | -0.95 | +0.12 | — | — |
| Process Industries | 8 | 1.3% | 0.3% | +0.98 | -0.38 | — | — |
| Consumer Durables | 6 | 1.0% | 1.2% | -0.23 | -0.12 | — | — |
| Utilities | 6 | 1.0% | 1.4% | -0.41 | +0.51 | — | — |
| Miscellaneous | 5 | 0.8% | — | — | +0.31 | — | — |
| Distribution Services | 4 | 0.7% | 0.9% | -0.21 | +1.06 | — | — |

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
| Board | `daily-screens/2026-12-29/master.csv` |
| Tape | `us-stocks-in-play/2026-12-29.md` |
| Sector source | `daily-screens/2026-12-29/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 601 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

