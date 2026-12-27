# Ledger — what every routine saw on 2026-12-14

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-14/{master,focus,tier-a}.csv`, `earnings/2026-12-14-reactions.md`, `us-eod/2026-12-14.csv`, `us-stocks-in-play/2026-12-14-candidates.csv`, `options-flow/2026-12-14.md` · **Built:** 2026-12-27 · **Covers:** 1340 name(s) any routine mentioned; 1097 seen by two or more · read-only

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
>    - 38 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 799 | 60% |
| `earnings` | 38 | 3% |
| `eod` | 1045 | 78% |
| `in_play` | 799 | 60% |
| `options_flow` | 43 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 38 | 1302 |
| `settled_change_pct` | 1045 | 295 |
| `catalyst` | 38 | 1302 |
| `sector` | 1180 | 160 |
| `rvol` | 799 | 541 |
| `gap_verdict` | 799 | 541 |
| `options_own_history_ratio` | 34 | 1306 |
| `gap_outcome` | 38 | 1302 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1302 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 38 | the scanner states the lookup was outside its per-run budget |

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
| BMY | 5 | -8.12 | -8.40 | `extended` | A | 3.25 | yes | not_looked_up |
| ANT | 5 | -3.54 | +1.23 | `reversed` | B | 0.95 | yes | not_looked_up |
| FISN | 4 | -21.76 | -21.96 | `held` | B | 0.93 | no | not_looked_up |
| ORKA | 4 | +13.62 | +16.30 | `extended` | A | 4.32 | no | not_looked_up |
| USAR | 4 | — | -15.36 | — | A | 2.86 | yes | — |
| KODK | 4 | +13.97 | +11.48 | `held` | A | 7.59 | no | not_looked_up |
| PRM | 4 | +5.88 | +11.47 | `extended` | A | 7.87 | no | not_looked_up |
| BHF | 4 | +9.00 | +9.87 | `extended` | TECH_WATCH | 1.25 | no | not_looked_up |
| SKYD | 4 | — | +9.49 | — | A | 2.21 | yes | — |
| LNC | 4 | +3.89 | +7.36 | `extended` | SOFT_A | 1.89 | no | not_looked_up |
| ACHR | 4 | — | -6.76 | — | TECH_WATCH | 1.18 | yes | — |
| CRMD | 4 | +12.97 | +6.50 | `held` | TECH_WATCH | 1.65 | no | not_looked_up |
| PCG | 4 | — | +6.11 | — | TECH_WATCH | 1.17 | yes | — |
| ARHS | 4 | +3.24 | -6.10 | `reversed` | TECH_WATCH | 1.16 | no | not_looked_up |
| AUGO | 4 | -3.27 | -6.09 | `extended` | B | 0.63 | no | not_looked_up |
| CMG | 4 | — | -5.77 | — | A | 2.40 | yes | — |
| MARA | 4 | — | -5.50 | — | B | 0.96 | yes | — |
| BA | 4 | -3.83 | -5.44 | `extended` | A | 2.48 | no | not_looked_up |
| PFG | 4 | +3.84 | +5.01 | `extended` | A | 2.78 | no | not_looked_up |
| NFLX | 4 | — | -4.06 | — | TECH_WATCH | 1.22 | yes | — |
| SVV | 4 | +4.53 | +3.79 | `held` | B | 0.71 | no | not_looked_up |
| TSLA | 4 | — | +3.78 | — | TECH_WATCH | 1.06 | yes | — |
| LSCC | 4 | +2.73 | +3.09 | `extended` | TECH_WATCH | 1.38 | no | not_looked_up |
| GEV | 4 | +2.49 | +2.77 | `extended` | B | 0.94 | no | not_looked_up |
| SMR | 4 | — | +1.68 | — | B | 0.85 | yes | — |
| HBAN | 4 | +2.06 | +1.27 | `held` | master | — | yes | not_looked_up |
| TMCI | 3 | — | +28.94 | — | TECH_WATCH | 1.18 | no | — |
| BRVE | 3 | — | +24.81 | — | A | 2.29 | no | — |
| DMRA | 3 | — | +22.93 | — | TECH_WATCH | 2.18 | no | — |
| IRLA | 3 | — | +21.15 | — | TECH_WATCH | 1.23 | no | — |
| INDP | 3 | — | +20.45 | — | TECH_WATCH | 2.07 | no | — |
| IAM | 3 | — | +17.63 | — | TECH_WATCH | 1.06 | no | — |
| STDN | 3 | — | +17.08 | — | TECH_WATCH | 1.35 | no | — |
| AVLN | 3 | — | +15.24 | — | B | 0.96 | no | — |
| FBYD | 3 | — | +14.89 | — | TECH_WATCH | 1.13 | no | — |
| IMNM | 3 | +2.93 | -14.75 | `reversed` | TECH_WATCH | 2.43 | no | not_looked_up |
| SLS | 3 | — | -14.49 | — | SOFT_A | 1.72 | no | — |
| XTND | 3 | — | -13.59 | — | TECH_WATCH | 1.72 | no | — |
| IRD | 3 | — | +13.41 | — | TECH_WATCH | 3.08 | no | — |
| UTI | 3 | — | +13.35 | — | TECH_WATCH | 1.54 | no | — |

*219 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-14/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

