# Ledger — what every routine saw on 2026-11-20

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-20/{master,focus,tier-a}.csv`, `earnings/2026-11-20-reactions.md`, `us-eod/2026-11-20.csv`, `us-stocks-in-play/2026-11-20-candidates.csv`, `options-flow/2026-11-20.md` · **Built:** 2026-12-09 · **Covers:** 2125 name(s) any routine mentioned; 1819 seen by two or more · read-only

> **Read this before the table.**
> 
> 1. **This artifact joins; it does not restate.** Every field is copied from
>    one of the sources above. Nothing is computed from scratch, nothing is
>    scored, and no name is recommended.
> 2. **A blank is a blank, and it is counted.** Where a routine did not see a
>    name, the field is null and appears in the coverage table below. A ledger
>    that filled gaps with guesses would look like the authoritative artifact in
>    this repo while being the least trustworthy one.
> 3. **`unusual_options_flow: null` is not `false`.** Null means the flow screen
>    did not run for this date; false means it ran and did not surface the name.
> 4. **Deviations and degraded paths.**
>    - 110 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1120 | 53% |
| `earnings` | 121 | 6% |
| `eod` | 1735 | 82% |
| `in_play` | 1429 | 67% |
| `options_flow` | 40 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 121 | 2004 |
| `settled_change_pct` | 1732 | 393 |
| `catalyst` | 121 | 2004 |
| `sector` | 1880 | 245 |
| `rvol` | 1401 | 724 |
| `gap_verdict` | 1429 | 696 |
| `options_own_history_ratio` | 34 | 2091 |
| `gap_outcome` | 121 | 2004 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 2004 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 110 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 11 | the scanner published a catalyst with a source |

`not_looked_up` is the row that matters. **It is a budget decision, not a
finding** — the scanner did not check, so the absence of a catalyst says
nothing about whether one exists. No other artifact in this repo distinguishes
those two cases, and a reader of a brief would reasonably assume the second.

## Names three or more routines saw

The rows where this artifact earns its place: a name several independent
routines touched on the same session, with each routine's column beside the
others.

| Ticker | Seen by | Pre-mkt % | Settled chg % | Path | Tier | RVol | Flow | Catalyst |
|---|---|---|---|---|---|---|---|---|
| MARA | 5 | -3.28 | -18.57 | `extended` | SOFT_A | 1.10 | yes | not_looked_up |
| WULF | 5 | -5.34 | -14.94 | `extended` | SOFT_A | 1.25 | yes | not_looked_up |
| MU | 5 | -4.78 | -13.89 | `extended` | SOFT_A | 1.81 | yes | not_looked_up |
| AMD | 5 | -6.49 | -13.25 | `extended` | SOFT_A | 1.45 | yes | not_looked_up |
| NVDA | 5 | -3.08 | -12.26 | `extended` | SOFT_A | 1.55 | yes | sourced |
| AVGO | 5 | -3.07 | -12.20 | `extended` | SOFT_A | 1.85 | yes | not_looked_up |
| SNAP | 5 | -2.38 | -10.96 | `extended` | TECH_WATCH | 1.31 | yes | not_looked_up |
| ORCL | 5 | -3.36 | -8.42 | `extended` | TECH_WATCH | 1.60 | yes | not_looked_up |
| SPCX | 5 | -6.07 | -7.66 | `extended` | TECH_WATCH | 1.23 | yes | not_looked_up |
| TSLA | 5 | -2.10 | -7.64 | `extended` | TECH_WATCH | 1.52 | yes | not_looked_up |
| PLTR | 5 | -3.86 | -6.64 | `extended` | TECH_WATCH | 1.96 | yes | not_looked_up |
| AMZN | 5 | -2.34 | -4.12 | `extended` | SOFT_A | 1.72 | yes | not_looked_up |
| SNDK | 4 | — | -89.51 | — | SOFT_A | 1.09 | yes | — |
| APLD | 4 | — | -17.81 | — | SOFT_A | 1.69 | yes | — |
| AEHR | 4 | -6.13 | -16.90 | `extended` | TECH_WATCH | 1.55 | no | not_looked_up |
| AAOI | 4 | -8.01 | -16.55 | `extended` | C | 1.25 | no | not_looked_up |
| CLSK | 4 | -3.42 | -16.27 | `extended` | SOFT_A | 1.34 | no | not_looked_up |
| CIFR | 4 | -5.25 | -16.13 | `extended` | TECH_WATCH | 1.12 | no | not_looked_up |
| OUST | 4 | -5.18 | -15.48 | `extended` | TECH_WATCH | 1.72 | no | not_looked_up |
| BE | 4 | -7.14 | -15.29 | `extended` | SOFT_A | 1.66 | no | not_looked_up |
| CRDO | 4 | -5.01 | -15.23 | `extended` | SOFT_A | 1.87 | no | not_looked_up |
| NVTS | 4 | -6.14 | -15.20 | `extended` | SOFT_A | 1.38 | no | not_looked_up |
| PENG | 4 | -6.37 | -15.20 | `extended` | TECH_WATCH | 1.64 | no | not_looked_up |
| CORZ | 4 | -3.05 | -15.19 | `extended` | SOFT_A | 1.21 | no | not_looked_up |
| LITE | 4 | -5.87 | -13.96 | `extended` | SOFT_A | 1.19 | no | not_looked_up |
| MXL | 4 | -6.86 | -13.88 | `extended` | TECH_WATCH | 1.14 | no | not_looked_up |
| BMNR | 4 | — | -13.83 | — | TECH_WATCH | 1.61 | yes | — |
| COHR | 4 | -5.85 | -12.89 | `extended` | SOFT_A | 1.23 | no | not_looked_up |
| INTU | 4 | -8.07 | -12.77 | `extended` | TECH_WATCH | 3.67 | no | sourced |
| P | 4 | -4.27 | -12.69 | `extended` | TECH_WATCH | 1.18 | no | sourced |
| ACMR | 4 | -6.53 | -12.53 | `extended` | TECH_WATCH | 1.44 | no | not_looked_up |
| STX | 4 | -5.29 | -12.35 | `extended` | TECH_WATCH | 1.13 | no | not_looked_up |
| AXTI | 4 | -9.21 | -12.26 | `extended` | SOFT_A | 1.11 | no | not_looked_up |
| WDC | 4 | -4.85 | -12.03 | `extended` | SOFT_A | 1.53 | no | not_looked_up |
| CRWV | 4 | -5.54 | -12.02 | `extended` | SOFT_A | 0.93 | no | not_looked_up |
| MRVL | 4 | -5.36 | -11.70 | `extended` | SOFT_A | 1.46 | no | not_looked_up |
| NUAI | 4 | -7.46 | -11.68 | `extended` | TECH_WATCH | 1.33 | no | not_looked_up |
| ANET | 4 | -4.00 | -11.60 | `extended` | TECH_WATCH | 1.37 | no | not_looked_up |
| FSLY | 4 | -3.32 | -11.57 | `extended` | TECH_WATCH | 1.27 | no | not_looked_up |
| DELL | 4 | -5.67 | -11.07 | `extended` | SOFT_A | 1.42 | no | not_looked_up |

*363 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-20/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

