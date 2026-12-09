# Ledger — what every routine saw on 2026-12-07

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-07/{master,focus,tier-a}.csv`, `earnings/2026-12-07-reactions.md`, `us-eod/2026-12-07.csv`, `us-stocks-in-play/2026-12-07-candidates.csv`, `options-flow/2026-12-07.md` · **Built:** 2026-12-09 · **Covers:** 1486 name(s) any routine mentioned; 1267 seen by two or more · read-only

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
>    - 133 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 841 | 57% |
| `earnings` | 135 | 9% |
| `eod` | 1201 | 81% |
| `in_play` | 992 | 67% |
| `options_flow` | 38 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 135 | 1351 |
| `settled_change_pct` | 1201 | 285 |
| `catalyst` | 135 | 1351 |
| `sector` | 1325 | 161 |
| `rvol` | 979 | 507 |
| `gap_verdict` | 992 | 494 |
| `options_own_history_ratio` | 31 | 1455 |
| `gap_outcome` | 135 | 1351 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1351 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 133 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 2 | the scanner published a catalyst with a source |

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
| SNDK | 5 | -7.12 | -11.35 | `extended` | B | 0.91 | yes | not_looked_up |
| TSLA | 5 | -8.65 | -10.33 | `extended` | A | 2.07 | yes | not_looked_up |
| ANT | 5 | -4.18 | -8.10 | `extended` | SOFT_A | 0.44 | yes | not_looked_up |
| MU | 5 | -5.99 | -6.82 | `extended` | B | 0.73 | yes | not_looked_up |
| SMCI | 5 | -3.63 | -5.99 | `extended` | B | 0.72 | yes | not_looked_up |
| NVDA | 5 | -5.46 | -5.63 | `held` | SOFT_A | 0.86 | yes | not_looked_up |
| INTC | 5 | -3.95 | -4.87 | `extended` | B | 0.62 | yes | not_looked_up |
| WULF | 5 | -3.26 | -3.99 | `extended` | B | 0.90 | yes | not_looked_up |
| QBTS | 5 | +5.04 | +3.58 | `held` | TECH_WATCH | 1.08 | yes | not_looked_up |
| ORCL | 5 | -2.46 | -2.72 | `extended` | TECH_WATCH | 1.04 | yes | not_looked_up |
| MOD | 4 | +47.23 | +32.38 | `held` | C | 4.97 | no | not_looked_up |
| XE | 4 | -2.46 | -13.08 | `extended` | TECH_WATCH | 1.03 | no | not_looked_up |
| USAR | 4 | -3.99 | -10.86 | `extended` | B | 0.75 | no | not_looked_up |
| AEHR | 4 | -5.62 | -10.82 | `extended` | B | 0.64 | no | not_looked_up |
| AMBA | 4 | -2.57 | -10.46 | `extended` | B | 0.61 | no | not_looked_up |
| SAIL | 4 | +3.73 | -10.21 | `reversed` | TECH_WATCH | 1.99 | no | not_looked_up |
| FRHC | 4 | -8.40 | +9.84 | `reversed` | TECH_WATCH | 1.80 | no | not_looked_up |
| AAOI | 4 | -5.43 | -9.63 | `extended` | B | 0.65 | no | not_looked_up |
| BE | 4 | -5.57 | -9.46 | `extended` | B | 0.67 | no | not_looked_up |
| APLD | 4 | -4.76 | -8.91 | `extended` | B | 0.97 | no | not_looked_up |
| NVTS | 4 | -3.96 | -8.89 | `extended` | B | 0.61 | no | not_looked_up |
| SMR | 4 | — | -8.84 | — | B | 0.90 | yes | — |
| VRT | 4 | -4.67 | -8.72 | `extended` | TECH_WATCH | 1.02 | no | not_looked_up |
| AXTI | 4 | -5.15 | -8.17 | `extended` | B | 0.63 | no | not_looked_up |
| MXL | 4 | -4.74 | -8.15 | `extended` | B | 0.77 | no | not_looked_up |
| RBLX | 4 | +6.14 | +8.00 | `extended` | SOFT_A | 2.07 | no | not_looked_up |
| TTMI | 4 | -5.24 | -7.93 | `extended` | B | 0.69 | no | not_looked_up |
| ALAB | 4 | -4.46 | -7.35 | `extended` | B | 0.66 | no | not_looked_up |
| FPS | 4 | -2.92 | -7.26 | `extended` | B | 0.86 | no | not_looked_up |
| WOLF | 4 | -5.02 | -7.23 | `extended` | B | 0.50 | no | not_looked_up |
| PENG | 4 | -4.66 | -6.99 | `extended` | B | 0.55 | no | not_looked_up |
| GEV | 4 | -4.99 | -6.83 | `extended` | SOFT_A | 0.97 | no | not_looked_up |
| CRDO | 4 | -4.45 | -6.79 | `extended` | B | 0.71 | no | sourced |
| CBRS | 4 | -3.59 | -6.54 | `extended` | B | 0.56 | no | not_looked_up |
| SHAZ | 4 | -6.29 | -6.50 | `held` | B | 0.46 | no | not_looked_up |
| MARA | 4 | — | -6.50 | — | TECH_WATCH | 1.11 | yes | — |
| STRL | 4 | -3.33 | -6.33 | `extended` | B | 0.76 | no | not_looked_up |
| VICR | 4 | -4.62 | -6.19 | `extended` | B | 0.63 | no | not_looked_up |
| STX | 4 | -4.63 | -6.10 | `extended` | B | 0.63 | no | not_looked_up |
| TER | 4 | -3.66 | -5.86 | `extended` | B | 0.76 | no | not_looked_up |

*314 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-07/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

