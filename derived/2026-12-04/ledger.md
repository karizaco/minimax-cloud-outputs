# Ledger — what every routine saw on 2026-12-04

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-04/{master,focus,tier-a}.csv`, `earnings/2026-12-04-reactions.md`, `us-eod/2026-12-04.csv`, `us-stocks-in-play/2026-12-04-candidates.csv`, `options-flow/2026-12-04.md` · **Built:** 2026-12-08 · **Covers:** 1473 name(s) any routine mentioned; 1121 seen by two or more · read-only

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
>    - 124 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 906 | 62% |
| `earnings` | 139 | 9% |
| `eod` | 1057 | 72% |
| `in_play` | 928 | 63% |
| `options_flow` | 40 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 139 | 1334 |
| `settled_change_pct` | 1056 | 417 |
| `catalyst` | 139 | 1334 |
| `sector` | 1189 | 284 |
| `rvol` | 928 | 545 |
| `gap_verdict` | 928 | 545 |
| `options_own_history_ratio` | 34 | 1439 |
| `gap_outcome` | 139 | 1334 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1334 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 124 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 15 | the scanner published a catalyst with a source |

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
| S | 5 | +9.82 | +19.98 | `extended` | A | 3.38 | yes | sourced |
| MARA | 5 | -2.23 | -12.80 | `extended` | B | 0.82 | yes | not_looked_up |
| RGTI | 5 | -4.90 | -11.22 | `extended` | TECH_WATCH | 1.86 | yes | not_looked_up |
| IONQ | 5 | -5.14 | -10.62 | `extended` | TECH_WATCH | 2.32 | yes | not_looked_up |
| QBTS | 5 | -3.85 | -10.62 | `extended` | TECH_WATCH | 1.52 | yes | not_looked_up |
| ORCL | 5 | -5.97 | -9.51 | `extended` | TECH_WATCH | 1.71 | yes | not_looked_up |
| PATH | 5 | -10.96 | -8.50 | `held` | A | 2.40 | yes | sourced |
| AMD | 5 | -4.44 | -8.12 | `extended` | B | 0.79 | yes | not_looked_up |
| NVDA | 5 | -4.80 | -7.97 | `extended` | SOFT_A | 0.88 | yes | not_looked_up |
| AVGO | 5 | -4.07 | -7.91 | `extended` | B | 0.84 | yes | not_looked_up |
| MRVL | 5 | -5.30 | -6.01 | `extended` | B | 0.76 | yes | sourced |
| CIFR | 5 | -4.87 | -5.34 | `extended` | TECH_WATCH | 1.05 | yes | not_looked_up |
| MU | 5 | -3.96 | -4.47 | `extended` | B | 0.84 | yes | not_looked_up |
| MSFT | 5 | -2.37 | -3.66 | `extended` | B | 0.90 | yes | not_looked_up |
| SNDK | 5 | -4.13 | +1.39 | `reversed` | TECH_WATCH | 1.22 | yes | not_looked_up |
| CBRS | 4 | -7.74 | -17.81 | `extended` | TECH_WATCH | 1.01 | no | not_looked_up |
| DOCU | 4 | +7.39 | +15.05 | `extended` | A | 3.58 | no | sourced |
| WULF | 4 | — | -14.42 | — | TECH_WATCH | 1.27 | yes | — |
| SHAZ | 4 | -6.14 | -13.63 | `extended` | B | 0.84 | no | not_looked_up |
| CRWV | 4 | -7.62 | -12.30 | `extended` | B | 0.81 | no | not_looked_up |
| GLXY | 4 | -2.97 | -12.05 | `extended` | TECH_WATCH | 1.18 | no | not_looked_up |
| CLSK | 4 | -3.74 | -11.50 | `extended` | B | 0.78 | no | not_looked_up |
| AXTI | 4 | -7.78 | -11.24 | `extended` | B | 0.85 | no | not_looked_up |
| APLD | 4 | -5.59 | -10.45 | `extended` | B | 0.81 | no | not_looked_up |
| CRDO | 4 | -6.21 | -10.30 | `extended` | B | 0.78 | no | sourced |
| AAOI | 4 | -5.63 | -10.22 | `extended` | B | 0.87 | no | not_looked_up |
| SITM | 4 | -5.82 | -10.20 | `extended` | TECH_WATCH | 1.02 | no | not_looked_up |
| AEHR | 4 | -6.33 | -10.00 | `extended` | B | 0.66 | no | not_looked_up |
| VSXY | 4 | +4.39 | +9.62 | `extended` | SOFT_A | 1.39 | no | sourced |
| MXL | 4 | -4.58 | -9.56 | `extended` | B | 0.72 | no | not_looked_up |
| COHR | 4 | -7.00 | -9.52 | `extended` | B | 0.89 | no | not_looked_up |
| QUBT | 4 | -4.35 | -9.42 | `extended` | TECH_WATCH | 1.61 | no | not_looked_up |
| MSTR | 4 | — | -9.27 | — | TECH_WATCH | 1.79 | yes | — |
| INFQ | 4 | -5.54 | -9.11 | `extended` | TECH_WATCH | 1.34 | no | not_looked_up |
| SMR | 4 | — | -8.82 | — | TECH_WATCH | 1.30 | yes | — |
| PDFS | 4 | -4.65 | -8.80 | `extended` | B | 0.96 | no | not_looked_up |
| FPS | 4 | -4.50 | -8.75 | `extended` | B | 0.97 | no | not_looked_up |
| MTSI | 4 | -5.47 | -8.71 | `extended` | B | 0.80 | no | not_looked_up |
| ALGM | 4 | -3.77 | -8.70 | `extended` | B | 0.90 | no | not_looked_up |
| UCTT | 4 | -6.41 | -8.61 | `extended` | B | 0.61 | no | not_looked_up |

*318 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-04/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

