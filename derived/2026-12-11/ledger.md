# Ledger — what every routine saw on 2026-12-11

**Source:** derived join over 4 artifact(s): `earnings/2026-12-11-reactions.md`, `us-eod/2026-12-11.csv`, `us-stocks-in-play/2026-12-11-candidates.csv`, `options-flow/2026-12-11.md` · **Built:** 2027-01-02 · **Covers:** 1027 name(s) any routine mentioned; 799 seen by two or more · read-only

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
>    - No readable screen board for this date, so no tier or stylist count is available.
>    - 53 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 0 | 0% |
| `earnings` | 59 | 6% |
| `eod` | 785 | 76% |
| `in_play` | 988 | 96% |
| `options_flow` | 42 | 4% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 59 | 968 |
| `settled_change_pct` | 785 | 242 |
| `catalyst` | 59 | 968 |
| `sector` | 784 | 243 |
| `rvol` | 988 | 39 |
| `gap_verdict` | 988 | 39 |
| `options_own_history_ratio` | 33 | 994 |
| `gap_outcome` | 59 | 968 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 968 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 53 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 6 | the scanner published a catalyst with a source |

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
| GME | 4 | -14.82 | -17.53 | `extended` | A | 5.01 | yes | sourced |
| JBLU | 4 | +5.62 | +15.23 | `extended` | TECH_WATCH | 1.91 | yes | not_looked_up |
| MARA | 4 | +2.36 | -8.48 | `reversed` | TECH_WATCH | 1.04 | yes | not_looked_up |
| MU | 4 | +2.94 | +6.74 | `extended` | TECH_WATCH | 1.15 | yes | not_looked_up |
| PL | 4 | -14.24 | -4.43 | `faded` | TECH_WATCH | 3.22 | yes | sourced |
| SFIX | 3 | +17.12 | +54.71 | `extended` | A | 10.19 | no | sourced |
| RH | 3 | -10.34 | -22.46 | `extended` | A | 5.51 | no | sourced |
| UAL | 3 | +5.13 | +10.76 | `extended` | TECH_WATCH | 2.39 | no | not_looked_up |
| CIFR | 3 | — | -10.36 | — | TECH_WATCH | 1.16 | yes | — |
| AAL | 3 | — | +9.31 | — | TECH_WATCH | 1.42 | yes | — |
| WULF | 3 | — | -9.23 | — | TECH_WATCH | 1.48 | yes | — |
| AVGO | 3 | — | +8.88 | — | TECH_WATCH | 1.83 | yes | — |
| DELL | 3 | -5.40 | -8.79 | `extended` | TECH_WATCH | 1.69 | no | not_looked_up |
| PFG | 3 | -5.97 | -8.63 | `extended` | TECH_WATCH | 4.16 | no | not_looked_up |
| APLD | 3 | +2.15 | -8.26 | `reversed` | TECH_WATCH | 1.08 | no | not_looked_up |
| GLXY | 3 | +2.61 | -8.04 | `reversed` | B | 0.89 | no | not_looked_up |
| CRWV | 3 | — | -7.24 | — | TECH_WATCH | 1.08 | yes | — |
| HBAN | 3 | — | -6.58 | — | TECH_WATCH | 5.63 | yes | — |
| NET | 3 | +4.26 | -6.44 | `reversed` | TECH_WATCH | 1.59 | no | not_looked_up |
| NIO | 3 | — | +6.05 | — | TECH_WATCH | 1.21 | yes | — |
| VKTX | 3 | -2.78 | -5.62 | `extended` | TECH_WATCH | 1.62 | no | not_looked_up |
| CVX | 3 | -2.78 | -5.52 | `extended` | B | 0.99 | no | not_looked_up |
| NOW | 3 | — | -5.48 | — | TECH_WATCH | 1.74 | yes | — |
| EOG | 3 | -2.99 | -5.34 | `extended` | TECH_WATCH | 1.01 | no | not_looked_up |
| XOM | 3 | -2.95 | -5.28 | `extended` | TECH_WATCH | 1.08 | no | not_looked_up |
| IOND | 3 | +6.23 | -5.26 | `reversed` | TECH_WATCH | 1.36 | no | not_looked_up |
| TRLV | 3 | +5.96 | +5.14 | `held` | TECH_WATCH | 2.21 | no | not_looked_up |
| COP | 3 | -3.07 | -5.03 | `extended` | TECH_WATCH | 1.14 | no | not_looked_up |
| ANT | 3 | — | +4.74 | — | B | 0.73 | yes | — |
| KLAC | 3 | +2.26 | +4.49 | `extended` | B | 0.81 | no | not_looked_up |
| PSX | 3 | -2.50 | -3.90 | `extended` | TECH_WATCH | 1.07 | no | not_looked_up |
| VLO | 3 | -3.61 | -3.65 | `held` | TECH_WATCH | 1.18 | no | not_looked_up |
| HYMC | 3 | +3.54 | +3.61 | `held` | TECH_WATCH | 1.68 | no | not_looked_up |
| AAON | 3 | -2.30 | +3.58 | `reversed` | B | 0.74 | no | not_looked_up |
| WMB | 3 | -3.08 | -3.57 | `extended` | B | 0.87 | no | not_looked_up |
| LBRT | 3 | -2.43 | -3.36 | `extended` | B | 0.97 | no | not_looked_up |
| NFLX | 3 | — | +3.15 | — | TECH_WATCH | 1.70 | yes | — |
| MPC | 3 | -3.69 | -2.93 | `held` | TECH_WATCH | 1.61 | no | not_looked_up |
| APP | 3 | +4.71 | +2.30 | `faded` | B | 0.81 | no | not_looked_up |
| PPTA | 3 | +2.99 | +1.63 | `held` | B | 0.87 | no | not_looked_up |

*3 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-11/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

