# Sector flow — the 2026-12-16 board by sector

**Source:** derived aggregation over `daily-screens/2026-12-16/master.csv` and `us-stocks-in-play/2026-12-16.md` (neither source is modified) · **Built:** 2026-12-30 · **Covers:** 809 board rows across 20 sector(s), factset-like vocabulary · read-only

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
>    - 16 sector(s) carry no tape read: Health Technology, Producer Manufacturing, (unlabelled), Industrial Services, Retail Trade, Consumer Non-Durables. Each is left blank rather than attached to a loose proxy.

## The board's sector mix

| Sector | Names | Share | Prev share | Δ share | Median chg | Tape | Board − tape |
|---|---|---|---|---|---|---|---|
| Electronic Technology | 131 | 16.2% | 15.8% | +0.41 | +5.33 | +4.26 | — |
| Health Technology | 127 | 15.7% | 17.1% | -1.45 | +1.40 | — | — |
| Technology Services | 119 | 14.7% | 16.5% | -1.83 | +1.45 | +2.98 | — |
| Finance | 79 | 9.8% | 11.2% | -1.46 | +0.51 | +0.64 | — |
| Producer Manufacturing | 45 | 5.6% | 4.5% | +1.01 | +5.49 | — | — |
| (unlabelled) | 39 | 4.8% | 4.1% | +0.72 | — | — | — |
| Industrial Services | 32 | 4.0% | 3.8% | +0.17 | +4.11 | — | — |
| Retail Trade | 32 | 4.0% | 4.0% | +0.01 | +1.20 | — | — |
| Consumer Non-Durables | 28 | 3.5% | 3.5% | -0.03 | +0.04 | — | — |
| Non-Energy Minerals | 28 | 3.5% | 3.3% | +0.12 | +0.15 | — | — |
| Commercial Services | 25 | 3.1% | 1.5% | +1.57 | +3.92 | — | — |
| Transportation | 21 | 2.6% | 1.4% | +1.23 | +3.20 | — | — |
| Consumer Services | 20 | 2.5% | 2.9% | -0.41 | -1.17 | — | — |
| Energy Minerals | 20 | 2.5% | 2.4% | +0.04 | +0.37 | +0.40 | — |
| Utilities | 14 | 1.7% | 2.1% | -0.39 | +0.40 | — | — |
| Consumer Durables | 12 | 1.5% | 1.4% | +0.11 | -0.19 | — | — |
| Health Services | 11 | 1.4% | 0.8% | +0.60 | +5.19 | — | — |
| Process Industries | 10 | 1.2% | 1.4% | -0.13 | +0.26 | — | — |
| Communications | 8 | 1.0% | 1.7% | -0.68 | +0.38 | — | — |
| Distribution Services | 8 | 1.0% | 0.6% | +0.38 | +3.73 | — | — |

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
| Board | `daily-screens/2026-12-16/master.csv` |
| Tape | `us-stocks-in-play/2026-12-16.md` |
| Sector source | `daily-screens/2026-12-16/master.csv` |
| Sector column | `sector` (factset-like vocabulary) |
| Session-change column | `today_change` (current schema) |
| Board rows counted | 809 |
| Share-shift threshold | 3.0 pp |
| Board-versus-tape threshold | 2.0 pp |

The column names above are not stable across dates — that is why they are
printed. `sector-flow.csv` beside this file carries the same rows.

