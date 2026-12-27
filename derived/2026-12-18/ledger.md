# Ledger — what every routine saw on 2026-12-18

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-18/{master,focus,tier-a}.csv`, `earnings/2026-12-18-reactions.md`, `us-eod/2026-12-18.csv`, `us-stocks-in-play/2026-12-18-candidates.csv`, `options-flow/2026-12-18.md` · **Built:** 2026-12-27 · **Covers:** 1647 name(s) any routine mentioned; 1354 seen by two or more · read-only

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
| `screen` | 1236 | 75% |
| `earnings` | 49 | 3% |
| `eod` | 1263 | 77% |
| `in_play` | 925 | 56% |
| `options_flow` | 42 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 49 | 1598 |
| `settled_change_pct` | 1262 | 385 |
| `catalyst` | 49 | 1598 |
| `sector` | 1461 | 186 |
| `rvol` | 925 | 722 |
| `gap_verdict` | 925 | 722 |
| `options_own_history_ratio` | 29 | 1618 |
| `gap_outcome` | 49 | 1598 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1598 | the earnings scanner did not cover this name at all |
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
| MU | 5 | -5.56 | -6.21 | `extended` | SOFT_A | 1.58 | yes | not_looked_up |
| SNDK | 5 | -5.32 | -4.38 | `held` | TECH_WATCH | 1.20 | yes | not_looked_up |
| OPEN | 4 | — | +16.00 | — | TECH_WATCH | 1.02 | yes | — |
| ANT | 4 | — | +12.80 | — | TECH_WATCH | 3.07 | yes | — |
| IONQ | 4 | -2.33 | +11.10 | `reversed` | B | 0.97 | no | not_looked_up |
| ONDS | 4 | — | +10.90 | — | TECH_WATCH | 1.32 | yes | — |
| WULF | 4 | — | +9.02 | — | B | 0.92 | yes | — |
| NEXT | 4 | +7.94 | +8.47 | `extended` | TECH_WATCH | 2.09 | no | not_looked_up |
| CLSK | 4 | -2.07 | +8.37 | `reversed` | B | 0.77 | no | not_looked_up |
| CRWV | 4 | — | +7.56 | — | TECH_WATCH | 1.24 | yes | — |
| LEU | 4 | -2.04 | +7.53 | `reversed` | TECH_WATCH | 1.03 | no | not_looked_up |
| KMX | 4 | +3.22 | +7.17 | `extended` | SOFT_A | 1.47 | no | not_looked_up |
| NKE | 4 | — | -6.78 | — | A | 2.29 | yes | — |
| CCL | 4 | — | +6.51 | — | A | 2.57 | yes | — |
| CRWD | 4 | +2.11 | +5.81 | `extended` | B | 1.81 | no | not_looked_up |
| NVTS | 4 | -2.64 | +5.61 | `reversed` | TECH_WATCH | 1.26 | no | not_looked_up |
| PLUG | 4 | — | +5.61 | — | TECH_WATCH | 1.21 | yes | — |
| CIFR | 4 | — | +5.38 | — | B | 0.86 | yes | — |
| AAOI | 4 | -3.41 | -4.94 | `extended` | TECH_WATCH | 1.03 | no | not_looked_up |
| INFQ | 4 | -2.23 | +4.92 | `reversed` | B | 0.97 | no | not_looked_up |
| PANW | 4 | +2.68 | +4.61 | `extended` | TECH_WATCH | 1.03 | no | not_looked_up |
| TSLA | 4 | — | +4.60 | — | SOFT_A | 1.28 | yes | — |
| CRDO | 4 | -2.24 | -4.39 | `extended` | B | 0.74 | no | not_looked_up |
| CMCSA | 4 | — | +4.23 | — | B | 0.87 | yes | — |
| SOFI | 4 | — | +4.12 | — | B | 0.97 | yes | — |
| MOS | 4 | — | +3.83 | — | TECH_WATCH | 1.44 | yes | — |
| ICHR | 4 | -2.59 | -2.95 | `extended` | TECH_WATCH | 1.04 | no | not_looked_up |
| MSFT | 4 | — | +2.94 | — | B | 0.93 | yes | — |
| MXL | 4 | -2.63 | -2.70 | `held` | B | 0.92 | no | not_looked_up |
| ASST | 4 | -6.75 | +2.40 | `reversed` | B | 0.94 | no | not_looked_up |
| CRCL | 4 | -4.73 | +1.54 | `reversed` | B | 0.74 | no | not_looked_up |
| BMNR | 4 | -4.88 | +1.28 | `reversed` | B | 0.79 | no | not_looked_up |
| COIN | 4 | -3.59 | +0.86 | `reversed` | B | 0.60 | no | not_looked_up |
| MSTR | 4 | -5.27 | +0.60 | `reversed` | B | 0.78 | no | not_looked_up |
| INTC | 4 | -2.72 | +0.36 | `faded` | master | — | yes | not_looked_up |
| YSS | 3 | — | +36.88 | — | TECH_WATCH | 2.05 | no | — |
| IEP | 3 | — | +29.44 | — | TECH_WATCH | 1.14 | no | — |
| INDP | 3 | — | -24.59 | — | TECH_WATCH | 2.19 | no | — |
| PRGS | 3 | -13.31 | -21.74 | `extended` | A | 7.06 | no | not_looked_up |
| BRUN | 3 | — | +20.78 | — | TECH_WATCH | 1.47 | no | — |

*437 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-18/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

