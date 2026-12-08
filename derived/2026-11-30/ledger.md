# Ledger — what every routine saw on 2026-11-30

**Source:** derived join over 5 artifact(s): `daily-screens/2026-11-30/{master,focus,tier-a}.csv`, `earnings/2026-11-30-reactions.md`, `us-eod/2026-11-30.csv`, `us-stocks-in-play/2026-11-30-candidates.csv`, `options-flow/2026-11-30.md` · **Built:** 2026-12-08 · **Covers:** 1365 name(s) any routine mentioned; 1092 seen by two or more · read-only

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
>    - 97 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 873 | 64% |
| `earnings` | 99 | 7% |
| `eod` | 1026 | 75% |
| `in_play` | 842 | 62% |
| `options_flow` | 37 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 99 | 1266 |
| `settled_change_pct` | 1026 | 339 |
| `catalyst` | 99 | 1266 |
| `sector` | 1173 | 192 |
| `rvol` | 842 | 523 |
| `gap_verdict` | 842 | 523 |
| `options_own_history_ratio` | 31 | 1334 |
| `gap_outcome` | 99 | 1266 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1266 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 97 | the scanner states the lookup was outside its per-run budget |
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
| ANT | 5 | +5.51 | +15.91 | `extended` | B | 0.89 | yes | not_looked_up |
| MU | 5 | +4.83 | +6.72 | `extended` | B | 0.98 | yes | not_looked_up |
| MRNA | 5 | +2.46 | +6.65 | `extended` | TECH_WATCH | 3.74 | yes | not_looked_up |
| AVGO | 5 | +2.66 | +3.84 | `extended` | B | 0.92 | yes | not_looked_up |
| TSLA | 5 | +3.53 | +3.42 | `held` | TECH_WATCH | 1.31 | yes | not_looked_up |
| SMMT | 4 | +75.92 | +92.00 | `extended` | A | 6.84 | no | not_looked_up |
| CBIO | 4 | +45.69 | +45.25 | `held` | TECH_WATCH | 14.62 | no | not_looked_up |
| SHAZ | 4 | +14.29 | +25.12 | `extended` | TECH_WATCH | 2.13 | no | not_looked_up |
| LIND | 4 | +23.82 | +24.84 | `extended` | C | 16.79 | no | not_looked_up |
| AGLT | 4 | +6.79 | +22.11 | `extended` | TECH_WATCH | 2.08 | no | not_looked_up |
| BE | 4 | +3.94 | +18.77 | `extended` | TECH_WATCH | 1.11 | no | not_looked_up |
| ATEX | 4 | +2.45 | +14.71 | `extended` | TECH_WATCH | 1.80 | no | not_looked_up |
| VSAT | 4 | +4.57 | +14.27 | `extended` | TECH_WATCH | 1.59 | no | not_looked_up |
| NET | 4 | +2.43 | +11.49 | `extended` | TECH_WATCH | 1.51 | no | not_looked_up |
| STX | 4 | +8.39 | +10.57 | `extended` | TECH_WATCH | 1.33 | no | not_looked_up |
| LSCC | 4 | +2.83 | +10.42 | `extended` | TECH_WATCH | 1.71 | no | not_looked_up |
| ACCV | 4 | +4.68 | +10.33 | `extended` | TECH_WATCH | 1.06 | no | not_looked_up |
| WDC | 4 | +6.80 | +10.10 | `extended` | TECH_WATCH | 1.79 | no | not_looked_up |
| CRWV | 4 | — | +8.63 | — | B | 0.92 | yes | — |
| CORZ | 4 | +3.22 | +8.36 | `extended` | TECH_WATCH | 1.07 | no | not_looked_up |
| COHR | 4 | +4.80 | +8.35 | `extended` | TECH_WATCH | 1.02 | no | not_looked_up |
| KEEL | 4 | — | +7.80 | — | TECH_WATCH | 1.65 | yes | — |
| ENTG | 4 | +2.58 | +7.57 | `extended` | B | 0.89 | no | not_looked_up |
| CIEN | 4 | +3.68 | +7.47 | `extended` | B | 0.67 | no | not_looked_up |
| HUT | 4 | +2.94 | +7.42 | `extended` | B | 0.86 | no | not_looked_up |
| GOOGL | 4 | — | +7.34 | — | TECH_WATCH | 1.51 | yes | — |
| QBTS | 4 | +2.24 | +7.12 | `extended` | TECH_WATCH | 1.20 | no | not_looked_up |
| GOOG | 4 | — | +7.12 | — | TECH_WATCH | 1.40 | yes | — |
| LITE | 4 | +4.79 | +7.01 | `extended` | TECH_WATCH | 1.07 | no | not_looked_up |
| SITM | 4 | +4.43 | +6.70 | `extended` | TECH_WATCH | 1.48 | no | not_looked_up |
| RKLB | 4 | +2.06 | +6.66 | `extended` | TECH_WATCH | 1.04 | no | not_looked_up |
| SLS | 4 | +4.20 | +6.59 | `extended` | B | 0.30 | no | not_looked_up |
| PENG | 4 | +4.60 | +6.58 | `extended` | TECH_WATCH | 1.20 | no | not_looked_up |
| KOPN | 4 | +5.51 | +6.57 | `extended` | TECH_WATCH | 1.75 | no | not_looked_up |
| AEHR | 4 | +4.59 | +6.31 | `extended` | B | 0.99 | no | not_looked_up |
| TTMI | 4 | +3.29 | +6.13 | `extended` | B | 0.81 | no | not_looked_up |
| TER | 4 | +3.59 | +6.10 | `extended` | TECH_WATCH | 1.00 | no | not_looked_up |
| ALAB | 4 | +3.60 | +6.04 | `extended` | B | 0.77 | no | not_looked_up |
| KNTK | 4 | -7.46 | -5.67 | `held` | C | 7.03 | no | not_looked_up |
| PLUG | 4 | — | -5.63 | — | B | 0.97 | yes | — |

*299 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-11-30/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

