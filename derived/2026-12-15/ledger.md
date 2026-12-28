# Ledger — what every routine saw on 2026-12-15

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-15/{master,focus,tier-a}.csv`, `earnings/2026-12-15-reactions.md`, `us-eod/2026-12-15.csv`, `us-stocks-in-play/2026-12-15-candidates.csv`, `options-flow/2026-12-15.md` · **Built:** 2026-12-28 · **Covers:** 1219 name(s) any routine mentioned; 989 seen by two or more · read-only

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
>    - 37 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 659 | 54% |
| `earnings` | 40 | 3% |
| `eod` | 946 | 78% |
| `in_play` | 751 | 62% |
| `options_flow` | 36 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 40 | 1179 |
| `settled_change_pct` | 946 | 273 |
| `catalyst` | 40 | 1179 |
| `sector` | 1068 | 151 |
| `rvol` | 751 | 468 |
| `gap_verdict` | 751 | 468 |
| `options_own_history_ratio` | 28 | 1191 |
| `gap_outcome` | 40 | 1179 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1179 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 37 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 3 | the scanner published a catalyst with a source |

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
| ORCL | 5 | +4.38 | +9.91 | `extended` | A | 2.73 | yes | sourced |
| WULF | 5 | +2.02 | +5.58 | `extended` | B | 0.90 | yes | not_looked_up |
| SNDK | 5 | +2.55 | -4.61 | `reversed` | B | 0.72 | yes | not_looked_up |
| TSLA | 5 | +2.35 | +1.05 | `faded` | SOFT_A | 0.76 | yes | not_looked_up |
| ABSI | 4 | -46.16 | -33.25 | `held` | A | 18.99 | no | not_looked_up |
| KMTS | 4 | -17.86 | -14.33 | `held` | A | 10.56 | no | sourced |
| USAR | 4 | — | -13.15 | — | A | 2.07 | yes | — |
| NET | 4 | +6.92 | +10.34 | `extended` | SOFT_A | 1.55 | no | not_looked_up |
| OCUL | 4 | +6.63 | +8.80 | `extended` | SOFT_A | 1.46 | no | not_looked_up |
| RBRK | 4 | +2.26 | +7.36 | `extended` | B | 0.55 | no | not_looked_up |
| NIO | 4 | — | -6.88 | — | TECH_WATCH | 1.02 | yes | — |
| ANT | 4 | — | +4.96 | — | SOFT_A | 1.07 | yes | — |
| PFE | 4 | — | -4.80 | — | A | 2.92 | yes | — |
| CRWV | 4 | — | +4.27 | — | TECH_WATCH | 1.01 | yes | — |
| MSTR | 4 | — | -3.94 | — | B | 0.61 | yes | — |
| AAOI | 4 | +2.27 | -3.79 | `reversed` | TECH_WATCH | 1.39 | no | not_looked_up |
| ROAD | 4 | +3.51 | -3.52 | `reversed` | B | 0.84 | no | not_looked_up |
| KOD | 4 | +13.41 | +3.36 | `faded` | A | 4.75 | no | not_looked_up |
| LSCC | 4 | +2.78 | +2.34 | `held` | B | 0.86 | no | not_looked_up |
| ULCC | 4 | +2.20 | -1.79 | `reversed` | B | 0.52 | no | not_looked_up |
| MU | 4 | +3.13 | +0.65 | `faded` | master | — | yes | not_looked_up |
| AVGO | 4 | +2.44 | +0.52 | `faded` | master | — | yes | sourced |
| BYND | 3 | — | +36.39 | — | TECH_WATCH | 1.48 | no | — |
| SLS | 3 | — | -19.63 | — | A | 2.32 | no | — |
| AGXI | 3 | -8.97 | -16.62 | `extended` | TECH_WATCH | 2.21 | no | not_looked_up |
| RLAY | 3 | — | +16.40 | — | A | 3.74 | no | — |
| MANE | 3 | — | +14.30 | — | A | 2.37 | no | — |
| SMHI | 3 | +13.44 | +14.06 | `extended` | C | 13.71 | no | not_looked_up |
| WOLF | 3 | — | +12.98 | — | TECH_WATCH | 1.45 | no | — |
| KDK | 3 | — | +12.92 | — | TECH_WATCH | 2.01 | no | — |
| IAM | 3 | +2.13 | -12.15 | `reversed` | TECH_WATCH | 1.11 | no | not_looked_up |
| XXI | 3 | — | +11.65 | — | TECH_WATCH | 1.32 | no | — |
| ACI | 3 | — | -11.24 | — | TECH_WATCH | 1.94 | no | — |
| GRAL | 3 | — | -11.21 | — | TECH_WATCH | 6.52 | no | — |
| ELMT | 3 | — | +11.20 | — | TECH_WATCH | 1.24 | no | — |
| BBNX | 3 | — | +10.97 | — | TECH_WATCH | 1.50 | no | — |
| WRBY | 3 | — | -10.80 | — | TECH_WATCH | 2.22 | no | — |
| CD | 3 | — | +10.10 | — | TECH_WATCH | 1.05 | no | — |
| IBRX | 3 | — | -9.98 | — | SOFT_A | 1.62 | no | — |
| MITK | 3 | — | +9.90 | — | TECH_WATCH | 1.66 | no | — |

*158 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-15/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

