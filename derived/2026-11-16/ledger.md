# Ledger — what every routine saw on 2026-11-16

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-16/{master,focus,tier-a}.csv`, `earnings/2026-11-16-reactions.md`, `us-eod/2026-11-16.csv`, `us-stocks-in-play/2026-11-16-candidates.csv`, `options-flow/2026-11-16.md` · **Built:** 2026-12-08 · **Covers:** 2276 name(s) any routine mentioned; 1723 seen by two or more · read-only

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
>    - 127 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 1163 | 51% |
| `earnings` | 165 | 7% |
| `eod` | 1652 | 73% |
| `in_play` | 1483 | 65% |
| `options_flow` | 37 | 2% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 165 | 2111 |
| `settled_change_pct` | 1645 | 631 |
| `catalyst` | 165 | 2111 |
| `sector` | 1813 | 463 |
| `rvol` | 1483 | 793 |
| `gap_verdict` | 1483 | 793 |
| `options_own_history_ratio` | 30 | 2246 |
| `gap_outcome` | 165 | 2111 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 2111 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 127 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 38 | the scanner published a catalyst with a source |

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
| MU | 5 | -5.56 | -7.62 | `extended` | SOFT_A | 0.72 | yes | not_looked_up |
| HOOD | 5 | -5.94 | -7.45 | `extended` | SOFT_A | 1.54 | yes | not_looked_up |
| BMNR | 5 | -7.74 | -7.23 | `held` | B | 0.80 | yes | sourced |
| CRWV | 5 | -6.00 | -6.12 | `held` | SOFT_A | 0.65 | yes | sourced |
| AMD | 5 | -5.21 | -5.58 | `extended` | SOFT_A | 0.73 | yes | not_looked_up |
| MARA | 5 | -7.01 | -5.01 | `held` | B | 0.94 | yes | sourced |
| CIFR | 5 | -6.63 | -4.67 | `held` | B | 0.70 | yes | not_looked_up |
| NVDA | 5 | -2.87 | -4.17 | `extended` | SOFT_A | 0.97 | yes | not_looked_up |
| SMMT | 4 | -13.00 | -16.47 | `extended` | A | 4.79 | no | not_looked_up |
| ACCV | 4 | -2.79 | -12.93 | `extended` | B | 0.98 | no | sourced |
| USAR | 4 | -6.00 | -12.62 | `extended` | B | 0.94 | no | sourced |
| ASTS | 4 | -3.90 | -12.33 | `extended` | TECH_WATCH | 1.06 | no | sourced |
| NVTS | 4 | -5.36 | -11.96 | `extended` | B | 0.79 | no | not_looked_up |
| ASST | 4 | -9.41 | -11.94 | `extended` | TECH_WATCH | 1.09 | no | not_looked_up |
| AEHR | 4 | -6.23 | -10.53 | `extended` | B | 0.65 | no | not_looked_up |
| QNT | 4 | -3.08 | -10.31 | `extended` | TECH_WATCH | 1.20 | no | not_looked_up |
| TEM | 4 | -4.37 | -9.55 | `extended` | B | 0.66 | no | not_looked_up |
| AAOI | 4 | -6.67 | -9.48 | `extended` | B | 0.62 | no | not_looked_up |
| RDW | 4 | -3.49 | -8.86 | `extended` | B | 0.56 | no | not_looked_up |
| ALAB | 4 | -5.86 | -8.79 | `extended` | B | 0.73 | no | not_looked_up |
| WOLF | 4 | -6.97 | -8.74 | `extended` | B | 0.87 | no | not_looked_up |
| ONDS | 4 | -5.04 | -8.72 | `extended` | B | 0.91 | no | sourced |
| APLD | 4 | -5.93 | -8.70 | `extended` | B | 0.68 | no | not_looked_up |
| GLXY | 4 | -8.21 | -8.62 | `extended` | B | 0.93 | no | not_looked_up |
| DOCN | 4 | -3.27 | -8.60 | `extended` | B | 0.46 | no | not_looked_up |
| SNDK | 4 | -6.07 | -8.58 | `extended` | SOFT_A | 0.81 | no | not_looked_up |
| LITE | 4 | -6.47 | -8.48 | `extended` | SOFT_A | 0.62 | no | not_looked_up |
| IONQ | 4 | -3.15 | -8.25 | `extended` | B | 0.77 | no | not_looked_up |
| ACMR | 4 | -6.15 | -8.24 | `extended` | B | 0.77 | no | not_looked_up |
| CRDO | 4 | -5.82 | -8.21 | `extended` | B | 0.77 | no | not_looked_up |
| CIEN | 4 | -4.83 | -8.20 | `extended` | B | 0.84 | no | not_looked_up |
| SMTC | 4 | -5.75 | -8.12 | `extended` | B | 0.82 | no | not_looked_up |
| AXTI | 4 | -7.31 | -8.08 | `extended` | TECH_WATCH | 1.01 | no | not_looked_up |
| ACRS | 4 | -7.92 | -8.04 | `held` | A | 4.99 | no | not_looked_up |
| COHU | 4 | -6.65 | -7.98 | `extended` | B | 0.81 | no | not_looked_up |
| VICR | 4 | -7.51 | -7.92 | `extended` | B | 0.67 | no | not_looked_up |
| NMAX | 4 | -2.51 | -7.83 | `extended` | TECH_WATCH | 1.19 | no | sourced |
| MSTR | 4 | -8.39 | -7.71 | `held` | SOFT_A | 1.21 | no | not_looked_up |
| AUGO | 4 | -5.68 | -7.67 | `extended` | B | 0.88 | no | not_looked_up |
| BE | 4 | -5.38 | -7.66 | `extended` | SOFT_A | 0.62 | no | not_looked_up |

*341 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-16/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

