# Ledger — what every routine saw on 2026-12-21

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-21/{master,focus,tier-a}.csv`, `earnings/2026-12-21-reactions.md`, `us-eod/2026-12-21.csv`, `us-stocks-in-play/2026-12-21-candidates.csv`, `options-flow/2026-12-21.md` · **Built:** 2026-12-29 · **Covers:** 1412 name(s) any routine mentioned; 1172 seen by two or more · read-only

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
>    - 49 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 992 | 70% |
| `earnings` | 49 | 3% |
| `eod` | 1117 | 79% |
| `in_play` | 703 | 50% |
| `options_flow` | 38 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 49 | 1363 |
| `settled_change_pct` | 1116 | 296 |
| `catalyst` | 49 | 1363 |
| `sector` | 1281 | 131 |
| `rvol` | 703 | 709 |
| `gap_verdict` | 145 | 1267 |
| `options_own_history_ratio` | 32 | 1380 |
| `gap_outcome` | 49 | 1363 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1363 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 49 | the scanner states the lookup was outside its per-run budget |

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
| ONDS | 5 | +7.31 | +10.04 | `extended` | SOFT_A | 1.84 | yes | not_looked_up |
| ANT | 5 | -2.24 | -4.25 | `extended` | SOFT_A | 1.34 | yes | not_looked_up |
| GOOGL | 5 | +3.51 | +2.73 | `held` | SOFT_A | 0.98 | yes | not_looked_up |
| CRWV | 5 | +2.14 | -1.17 | `reversed` | B | 0.61 | yes | not_looked_up |
| ORCL | 5 | +3.60 | +0.41 | `faded` | B | 0.50 | yes | not_looked_up |
| CARS | 4 | +30.71 | +31.96 | `extended` | C | 15.42 | no | not_looked_up |
| VKTX | 4 | -17.64 | -27.72 | `extended` | A | 2.79 | no | not_looked_up |
| LIS | 4 | +8.48 | -21.32 | `reversed` | B | 0.83 | no | not_looked_up |
| AGLT | 4 | +7.26 | +19.87 | `extended` | TECH_WATCH | 1.59 | no | not_looked_up |
| COCO | 4 | -4.73 | -12.32 | `extended` | TECH_WATCH | 1.66 | no | not_looked_up |
| RIVN | 4 | — | +10.26 | — | TECH_WATCH | 1.22 | yes | — |
| SDGR | 4 | +3.56 | +9.37 | `extended` | TECH_WATCH | 1.36 | no | not_looked_up |
| MARA | 4 | -2.35 | -9.32 | `extended` | B | 0.91 | no | not_looked_up |
| XE | 4 | +16.07 | +9.25 | `held` | A | 2.60 | no | not_looked_up |
| U | 4 | +4.37 | +8.39 | `extended` | TECH_WATCH | 1.74 | no | not_looked_up |
| MLYS | 4 | +9.18 | +8.23 | `held` | A | 4.81 | no | not_looked_up |
| WULF | 4 | — | -7.65 | — | B | 0.68 | yes | — |
| TWST | 4 | +9.16 | +6.59 | `held` | TECH_WATCH | 1.24 | no | not_looked_up |
| CIFR | 4 | — | -6.25 | — | B | 0.66 | yes | — |
| RBRK | 4 | +2.80 | +6.17 | `extended` | TECH_WATCH | 1.18 | no | not_looked_up |
| DNA | 4 | +7.98 | +4.95 | `held` | TECH_WATCH | 1.04 | no | not_looked_up |
| SAIL | 4 | +2.12 | +4.89 | `extended` | B | 0.66 | no | not_looked_up |
| WGS | 4 | +3.00 | +4.55 | `extended` | B | 0.96 | no | not_looked_up |
| AMC | 4 | — | -3.81 | — | B | 0.98 | yes | — |
| SMR | 4 | — | -2.90 | — | TECH_WATCH | 1.42 | yes | — |
| GOOG | 4 | +3.51 | +2.62 | `held` | SOFT_A | 0.89 | no | not_looked_up |
| RKLB | 4 | — | +1.99 | — | TECH_WATCH | 1.45 | yes | — |
| IOND | 4 | +3.41 | +1.86 | `held` | B | 0.75 | no | not_looked_up |
| UUUU | 4 | +5.25 | -1.52 | `reversed` | SOFT_A | 1.06 | no | not_looked_up |
| ADAM | 4 | -5.49 | -1.22 | `faded` | B | 0.83 | no | not_looked_up |
| OPEN | 4 | — | -0.86 | — | TECH_WATCH | 1.01 | yes | — |
| LEU | 4 | +2.05 | +0.19 | `flat` | B | 0.75 | no | not_looked_up |
| OKLO | 4 | +2.47 | -0.05 | `faded` | SOFT_A | 1.62 | no | not_looked_up |
| CSBR | 3 | — | +94.07 | — | A | 2366.72 | yes | — |
| XRX | 3 | — | +42.67 | — | TECH_WATCH | 2.95 | yes | — |
| SANA | 3 | — | +31.86 | — | A | 3.73 | no | — |
| ALTI | 3 | — | +18.75 | — | TECH_WATCH | 5.45 | no | — |
| NAVI | 3 | — | +18.13 | — | SOFT_A | 1.19 | no | — |
| ASTS | 3 | — | +16.75 | — | A | 4.23 | no | — |
| CTEV | 3 | — | +15.85 | — | TECH_WATCH | 1.25 | no | — |

*237 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-21/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

