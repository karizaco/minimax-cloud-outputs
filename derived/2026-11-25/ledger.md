# Ledger — what every routine saw on 2026-11-25

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-25/{master,focus,tier-a}.csv`, `earnings/2026-11-25-reactions.md`, `us-eod/2026-11-25.csv`, `us-stocks-in-play/2026-11-25-candidates.csv`, `options-flow/2026-11-25.md` · **Built:** 2026-12-08 · **Covers:** 2154 name(s) any routine mentioned; 1683 seen by two or more · read-only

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
>    - 207 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1366 | 63% |
| `earnings` | 229 | 11% |
| `eod` | 1582 | 73% |
| `in_play` | 1296 | 60% |
| `options_flow` | 41 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 229 | 1925 |
| `settled_change_pct` | 1574 | 580 |
| `catalyst` | 229 | 1925 |
| `sector` | 1780 | 374 |
| `rvol` | 1295 | 859 |
| `gap_verdict` | 1296 | 858 |
| `options_own_history_ratio` | 31 | 2123 |
| `gap_outcome` | 229 | 1925 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1925 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 207 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 22 | the scanner published a catalyst with a source |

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
| ORCL | 5 | -5.07 | -5.03 | `held` | TECH_WATCH | 1.19 | yes | not_looked_up |
| MU | 5 | -6.25 | -4.37 | `held` | TECH_WATCH | 1.42 | yes | not_looked_up |
| NVDA | 5 | -5.44 | -3.91 | `held` | B | 0.71 | yes | not_looked_up |
| AMZN | 5 | -2.73 | -3.13 | `extended` | TECH_WATCH | 1.33 | yes | not_looked_up |
| MSTR | 5 | -3.42 | +3.11 | `reversed` | TECH_WATCH | 1.18 | yes | not_looked_up |
| GOOGL | 5 | -3.63 | -2.29 | `held` | B | 0.91 | yes | not_looked_up |
| BMNR | 5 | -2.58 | +1.97 | `reversed` | TECH_WATCH | 1.35 | yes | not_looked_up |
| AMD | 5 | -5.50 | -1.79 | `faded` | B | 0.97 | yes | not_looked_up |
| SPCX | 5 | -3.45 | +1.26 | `reversed` | SOFT_A | 1.41 | yes | not_looked_up |
| TSLA | 5 | -2.73 | -1.07 | `faded` | SOFT_A | 0.96 | yes | not_looked_up |
| CLSK | 5 | -4.20 | +0.97 | `reversed` | TECH_WATCH | 1.74 | yes | sourced |
| INTC | 5 | -4.74 | -0.64 | `faded` | B | 0.92 | yes | not_looked_up |
| APLD | 5 | -5.32 | +0.57 | `reversed` | B | 0.97 | yes | not_looked_up |
| WULF | 5 | -5.09 | +0.50 | `reversed` | B | 0.98 | yes | not_looked_up |
| AVGO | 5 | -4.01 | -0.06 | `flat` | B | 0.73 | yes | not_looked_up |
| AGLT | 4 | -2.41 | +20.19 | `reversed` | SOFT_A | 1.25 | no | not_looked_up |
| AMBA | 4 | -34.09 | -19.77 | `held` | A | 6.79 | no | sourced |
| NTNX | 4 | -10.24 | -15.19 | `extended` | A | 5.12 | no | sourced |
| FLNC | 4 | -5.12 | +15.12 | `reversed` | SOFT_A | 1.92 | no | sourced |
| HPQ | 4 | — | +11.14 | — | A | 2.71 | yes | — |
| ASTS | 4 | -3.03 | +10.25 | `reversed` | SOFT_A | 1.26 | no | not_looked_up |
| COGT | 4 | -3.03 | +9.30 | `reversed` | A | 2.18 | no | not_looked_up |
| NUAI | 4 | -5.84 | +8.72 | `reversed` | B | 0.51 | no | not_looked_up |
| SMTC | 4 | -5.27 | +7.56 | `reversed` | TECH_WATCH | 1.25 | no | sourced |
| VKTX | 4 | -4.02 | +6.66 | `reversed` | TECH_WATCH | 1.14 | no | not_looked_up |
| BHVN | 4 | -2.00 | +6.53 | `reversed` | B | 0.64 | no | not_looked_up |
| ADI | 4 | -3.04 | +6.42 | `reversed` | TECH_WATCH | 1.37 | no | sourced |
| LRCX | 4 | -6.03 | -6.00 | `held` | TECH_WATCH | 1.50 | no | not_looked_up |
| FIGR | 4 | -4.03 | +5.57 | `reversed` | B | 0.64 | no | not_looked_up |
| ASST | 4 | -4.30 | +5.36 | `reversed` | TECH_WATCH | 1.33 | no | not_looked_up |
| SNDK | 4 | — | -5.07 | — | TECH_WATCH | 1.07 | yes | — |
| CDE | 4 | — | +4.92 | — | TECH_WATCH | 1.01 | yes | — |
| NXT | 4 | -3.03 | +4.91 | `reversed` | TECH_WATCH | 1.36 | no | not_looked_up |
| LASR | 4 | -3.55 | +4.90 | `reversed` | TECH_WATCH | 1.15 | no | not_looked_up |
| FCEL | 4 | -5.54 | +4.79 | `reversed` | TECH_WATCH | 1.17 | no | not_looked_up |
| XE | 4 | -3.25 | -4.75 | `extended` | TECH_WATCH | 1.71 | no | not_looked_up |
| BETA | 4 | -3.29 | +4.66 | `reversed` | B | 0.88 | no | not_looked_up |
| NVTS | 4 | -5.35 | +4.62 | `reversed` | TECH_WATCH | 1.22 | no | not_looked_up |
| TXN | 4 | -2.56 | +4.55 | `reversed` | B | 0.97 | no | not_looked_up |
| DE | 4 | -2.24 | +4.54 | `reversed` | SOFT_A | 1.50 | no | sourced |

*466 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-25/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

