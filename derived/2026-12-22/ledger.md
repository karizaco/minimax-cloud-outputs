# Ledger — what every routine saw on 2026-12-22

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-22/{master,focus,tier-a}.csv`, `earnings/2026-12-22-reactions.md`, `us-eod/2026-12-22.csv`, `us-stocks-in-play/2026-12-22-candidates.csv`, `options-flow/2026-12-22.md` · **Built:** 2026-12-27 · **Covers:** 1221 name(s) any routine mentioned; 964 seen by two or more · read-only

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
>    - 108 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 710 | 58% |
| `earnings` | 108 | 9% |
| `eod` | 921 | 75% |
| `in_play` | 740 | 61% |
| `options_flow` | 38 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 108 | 1113 |
| `settled_change_pct` | 920 | 301 |
| `catalyst` | 108 | 1113 |
| `sector` | 1036 | 185 |
| `rvol` | 740 | 481 |
| `gap_verdict` | 740 | 481 |
| `options_own_history_ratio` | 32 | 1189 |
| `gap_outcome` | 108 | 1113 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1113 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 108 | the scanner states the lookup was outside its per-run budget |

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
| UAMY | 5 | +14.68 | +36.24 | `extended` | A | 4.31 | yes | not_looked_up |
| MP | 5 | +5.08 | +13.95 | `extended` | A | 4.46 | yes | not_looked_up |
| ONDS | 5 | -4.07 | -8.54 | `extended` | B | 0.98 | yes | not_looked_up |
| ANT | 5 | -3.03 | -7.14 | `extended` | SOFT_A | 0.82 | yes | not_looked_up |
| SNDK | 5 | -5.82 | -6.00 | `held` | SOFT_A | 0.73 | yes | not_looked_up |
| AMD | 5 | -5.79 | -5.80 | `held` | SOFT_A | 0.91 | yes | not_looked_up |
| NVDA | 5 | -4.96 | -4.60 | `held` | SOFT_A | 0.68 | yes | not_looked_up |
| INTC | 5 | -3.87 | -3.94 | `held` | SOFT_A | 0.87 | yes | not_looked_up |
| MU | 5 | -4.38 | -3.26 | `held` | SOFT_A | 0.61 | yes | not_looked_up |
| KOS | 4 | — | +15.54 | — | SOFT_A | 1.77 | yes | — |
| AXTI | 4 | -8.53 | -15.04 | `extended` | SOFT_A | 1.51 | no | not_looked_up |
| COHR | 4 | -8.03 | -12.62 | `extended` | SOFT_A | 1.74 | no | not_looked_up |
| RGTI | 4 | -3.97 | -10.88 | `extended` | B | 0.77 | no | not_looked_up |
| AEHR | 4 | -8.34 | -9.96 | `extended` | TECH_WATCH | 1.01 | no | not_looked_up |
| CBRS | 4 | -5.96 | -9.55 | `extended` | B | 0.93 | no | not_looked_up |
| CIFR | 4 | -3.67 | -9.52 | `extended` | B | 0.66 | no | not_looked_up |
| SMR | 4 | — | -9.30 | — | B | 0.82 | yes | — |
| TWST | 4 | -2.90 | -9.28 | `extended` | B | 0.49 | no | not_looked_up |
| LUNR | 4 | -4.26 | -9.02 | `extended` | B | 0.70 | no | not_looked_up |
| NVTS | 4 | -6.01 | -8.57 | `extended` | B | 0.91 | no | not_looked_up |
| MXL | 4 | -7.78 | -8.27 | `extended` | B | 0.79 | no | not_looked_up |
| ASTS | 4 | -2.77 | -8.26 | `extended` | TECH_WATCH | 1.09 | no | not_looked_up |
| LITE | 4 | -6.79 | -8.12 | `extended` | SOFT_A | 1.01 | no | not_looked_up |
| GLXY | 4 | -4.32 | -8.07 | `extended` | B | 0.98 | no | not_looked_up |
| SHAZ | 4 | -5.33 | -8.02 | `extended` | B | 0.43 | no | not_looked_up |
| AAOI | 4 | -6.98 | -7.99 | `extended` | TECH_WATCH | 1.04 | no | not_looked_up |
| FORM | 4 | -6.76 | -7.90 | `extended` | TECH_WATCH | 1.12 | no | not_looked_up |
| PL | 4 | -3.25 | -7.78 | `extended` | B | 0.36 | no | not_looked_up |
| PEPG | 4 | +17.58 | +7.76 | `faded` | TECH_WATCH | 1.41 | no | not_looked_up |
| FPS | 4 | -5.68 | -7.75 | `extended` | B | 0.67 | no | not_looked_up |
| FLY | 4 | -3.98 | -7.73 | `extended` | B | 0.65 | no | not_looked_up |
| MRVL | 4 | -6.55 | -7.66 | `extended` | SOFT_A | 1.03 | no | not_looked_up |
| CRDO | 4 | -7.10 | -7.43 | `extended` | B | 0.80 | no | not_looked_up |
| ALAB | 4 | -7.69 | -7.17 | `held` | TECH_WATCH | 1.18 | no | not_looked_up |
| WOLF | 4 | -5.88 | -7.16 | `extended` | B | 0.50 | no | not_looked_up |
| VRT | 4 | -5.98 | -6.87 | `extended` | B | 0.88 | no | not_looked_up |
| AMKR | 4 | -5.55 | -6.67 | `extended` | TECH_WATCH | 1.46 | no | not_looked_up |
| NG | 4 | -2.08 | -6.62 | `extended` | B | 0.56 | no | not_looked_up |
| PENG | 4 | -6.67 | -6.48 | `held` | B | 0.59 | no | not_looked_up |
| CLSK | 4 | -2.70 | -6.46 | `extended` | B | 0.74 | no | not_looked_up |

*214 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-22/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

