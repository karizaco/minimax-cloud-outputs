# Ledger — what every routine saw on 2026-12-29

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-29/{master,focus,tier-a}.csv`, `earnings/2026-12-29-reactions.md`, `us-eod/2026-12-29.csv`, `us-stocks-in-play/2026-12-29-candidates.csv`, `options-flow/2026-12-29.md` · **Built:** 2026-12-30 · **Covers:** 847 name(s) any routine mentioned; 710 seen by two or more · read-only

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
>    - 8 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 601 | 71% |
| `earnings` | 9 | 1% |
| `eod` | 670 | 79% |
| `in_play` | 361 | 43% |
| `options_flow` | 41 | 5% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 9 | 838 |
| `settled_change_pct` | 670 | 177 |
| `catalyst` | 9 | 838 |
| `sector` | 772 | 75 |
| `rvol` | 353 | 494 |
| `gap_verdict` | 361 | 486 |
| `options_own_history_ratio` | 31 | 816 |
| `gap_outcome` | 9 | 838 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 838 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 8 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 1 | the scanner published a catalyst with a source |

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
| IONQ | 4 | +5.78 | +8.39 | `extended` | A | 2.60 | no | not_looked_up |
| AGLT | 4 | +2.27 | -7.25 | `reversed` | B | 0.81 | no | not_looked_up |
| UUUU | 4 | — | -6.30 | — | TECH_WATCH | 1.13 | yes | — |
| RXRX | 4 | — | +5.94 | — | TECH_WATCH | 1.52 | yes | — |
| USAR | 4 | — | +5.00 | — | TECH_WATCH | 2.38 | yes | — |
| MU | 4 | — | -4.54 | — | B | 0.75 | yes | — |
| MARA | 4 | — | -4.24 | — | B | 0.75 | yes | — |
| YOU | 4 | +3.41 | +2.82 | `held` | C | 1.53 | no | not_looked_up |
| ABUS | 3 | — | -18.21 | — | A | 6.40 | no | — |
| XRX | 3 | — | -13.56 | — | TECH_WATCH | 2.77 | yes | — |
| NGL | 3 | — | +12.35 | — | SOFT_A | 1.84 | no | — |
| WHR | 3 | — | -9.46 | — | B | 0.66 | no | — |
| QMCO | 3 | — | +9.19 | — | SOFT_A | 1.24 | no | — |
| BUR | 3 | — | +8.54 | — | TECH_WATCH | 1.29 | no | — |
| FUBO | 3 | — | -8.50 | — | B | 0.91 | no | — |
| PURR | 3 | — | -8.46 | — | TECH_WATCH | 1.14 | no | — |
| QVCG | 3 | — | -7.97 | — | B | 0.55 | no | — |
| PRME | 3 | — | +7.89 | — | TECH_WATCH | 1.10 | no | — |
| FIP | 3 | — | -7.55 | — | B | 0.54 | no | — |
| DNA | 3 | — | +7.31 | — | B | 0.97 | no | — |
| BEP | 3 | — | +6.92 | — | TECH_WATCH | 1.06 | no | — |
| MRNA | 3 | — | +6.90 | — | SOFT_A | 0.72 | no | — |
| UTI | 3 | — | +6.63 | — | TECH_WATCH | 1.38 | no | — |
| AEHR | 3 | — | -6.47 | — | B | 0.82 | no | — |
| PANL | 3 | — | +6.42 | — | TECH_WATCH | 1.47 | no | — |
| GLXY | 3 | — | -6.29 | — | B | 0.67 | no | — |
| INSW | 3 | — | +6.01 | — | B | 0.95 | no | — |
| ZIP | 3 | — | +5.97 | — | TECH_WATCH | 1.06 | no | — |
| CIFR | 3 | — | -5.91 | — | B | 0.90 | no | — |
| PBF | 3 | — | +5.78 | — | B | 0.52 | no | — |
| ALOY | 3 | — | +5.74 | — | SOFT_A | 1.66 | no | — |
| RPD | 3 | — | +5.71 | — | B | 0.73 | no | — |
| FEIM | 3 | — | +5.55 | — | B | 0.99 | no | — |
| ALAB | 3 | — | -5.31 | — | B | 0.71 | no | — |
| SITM | 3 | — | -5.25 | — | B | 0.90 | no | — |
| BCO | 3 | — | +5.03 | — | B | 0.89 | no | — |
| S | 3 | — | +5.02 | — | TECH_WATCH | 1.01 | no | — |
| OKTA | 3 | — | +4.98 | — | TECH_WATCH | 1.07 | no | — |
| BRBR | 3 | — | +4.88 | — | B | 0.50 | no | — |
| SAFE | 3 | — | -4.84 | — | B | 0.62 | no | — |

*77 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-29/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

