# Ledger — what every routine saw on 2026-12-02

**Source:** derived join over 5 artifact(s): `daily-screens/2026-12-02/{master,focus,tier-a}.csv`, `earnings/2026-12-02-reactions.md`, `us-eod/2026-12-02.csv`, `us-stocks-in-play/2026-12-02-candidates.csv`, `options-flow/2026-12-02.md` · **Built:** 2026-12-08 · **Covers:** 1367 name(s) any routine mentioned; 1143 seen by two or more · read-only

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
>    - 101 row(s) carry `catalyst_status: not_looked_up` — the earnings scanner states "no catalyst lookup (outside the per-run budget)" for them. That is a budget decision, not a finding of no catalyst.

## Coverage — what this ledger actually knows

| Routine | Rows it contributed to | Share |
|---|---|---|
| `screen` | 961 | 70% |
| `earnings` | 112 | 8% |
| `eod` | 1073 | 78% |
| `in_play` | 772 | 56% |
| `options_flow` | 41 | 3% |

| Field | Filled | Null |
|---|---|---|
| `pre_mkt_pct` | 112 | 1255 |
| `settled_change_pct` | 1072 | 295 |
| `catalyst` | 112 | 1255 |
| `sector` | 1231 | 136 |
| `rvol` | 772 | 595 |
| `gap_verdict` | 772 | 595 |
| `options_own_history_ratio` | 31 | 1336 |
| `gap_outcome` | 112 | 1255 |

**What the coverage table means.** A low fill rate is not a fault in the
ledger — it is the actual overlap between routines that screen different
universes for different reasons. The daily sweep publishes 200 names, the
in-play digest over a thousand, the earnings scanner only names that reacted to
a print. A name in one and not the others is the normal case, and the point of
this table is that the gap is now measurable instead of being invisible.

### Catalyst coverage

| Status | Rows | Meaning |
|---|---|---|
| `no_earnings_row` | 1255 | the earnings scanner did not cover this name at all |
| `not_looked_up` | 101 | the scanner states the lookup was outside its per-run budget |
| `sourced` | 11 | the scanner published a catalyst with a source |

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
| RKT | 5 | +5.71 | +3.32 | `held` | SOFT_A | 2.94 | yes | not_looked_up |
| CRWV | 5 | -3.78 | +2.12 | `reversed` | B | 0.65 | yes | not_looked_up |
| MRVL | 5 | -5.85 | +0.13 | `faded` | SOFT_A | 1.52 | yes | sourced |
| MDB | 4 | -12.63 | -19.38 | `extended` | A | 5.77 | no | sourced |
| SMMT | 4 | — | +17.93 | — | TECH_WATCH | 1.70 | yes | — |
| NWL | 4 | +6.99 | +17.75 | `extended` | SOFT_A | 4.09 | no | not_looked_up |
| UMAC | 4 | +5.19 | +15.53 | `extended` | SOFT_A | 1.63 | no | not_looked_up |
| M | 4 | — | -15.44 | — | A | 3.81 | yes | — |
| GTLB | 4 | +27.05 | +12.91 | `faded` | A | 6.32 | no | sourced |
| QNT | 4 | -2.63 | +12.19 | `reversed` | SOFT_A | 1.27 | no | not_looked_up |
| USAR | 4 | — | +11.66 | — | TECH_WATCH | 1.49 | yes | — |
| EROC | 4 | -2.54 | +11.60 | `reversed` | TECH_WATCH | 1.17 | no | not_looked_up |
| SHLS | 4 | -2.12 | -9.96 | `extended` | B | 0.89 | no | not_looked_up |
| DNTH | 4 | +8.51 | -9.49 | `reversed` | TECH_WATCH | 4.67 | no | not_looked_up |
| CRNC | 4 | +12.43 | +9.08 | `held` | A | 2.50 | no | sourced |
| INN | 4 | -9.89 | -8.34 | `held` | TECH_WATCH | 13.39 | no | not_looked_up |
| ALAB | 4 | -9.20 | -8.31 | `held` | SOFT_A | 1.70 | no | not_looked_up |
| CLSK | 4 | -2.04 | +7.79 | `reversed` | B | 0.98 | no | not_looked_up |
| LFST | 4 | — | -7.14 | — | TECH_WATCH | 3.74 | yes | — |
| DIOD | 4 | -2.26 | -6.86 | `extended` | TECH_WATCH | 1.21 | no | not_looked_up |
| POWI | 4 | -2.19 | -6.78 | `extended` | B | 0.93 | no | not_looked_up |
| NTAP | 4 | -4.70 | -6.73 | `extended` | TECH_WATCH | 1.75 | no | sourced |
| QBTS | 4 | -2.50 | +6.59 | `reversed` | TECH_WATCH | 1.09 | no | not_looked_up |
| PRIM | 4 | -2.27 | +6.24 | `reversed` | TECH_WATCH | 1.24 | no | not_looked_up |
| VSH | 4 | -3.24 | -5.88 | `extended` | B | 0.53 | no | not_looked_up |
| NIO | 4 | — | -5.79 | — | B | 0.70 | yes | — |
| PLUG | 4 | — | +5.65 | — | B | 0.82 | yes | — |
| ECG | 4 | -3.53 | +5.13 | `reversed` | B | 0.76 | no | not_looked_up |
| BKD | 4 | +4.74 | +5.01 | `extended` | SOFT_A | 1.08 | no | not_looked_up |
| STRL | 4 | -2.20 | +4.87 | `reversed` | TECH_WATCH | 1.24 | no | not_looked_up |
| KEEL | 4 | — | +4.73 | — | TECH_WATCH | 1.04 | yes | — |
| CBRS | 4 | -2.93 | +4.71 | `reversed` | B | 0.88 | no | not_looked_up |
| SEI | 4 | -2.80 | +4.62 | `reversed` | B | 0.99 | no | not_looked_up |
| ANDG | 4 | -2.79 | +4.54 | `reversed` | B | 0.83 | no | not_looked_up |
| RGTI | 4 | -2.97 | +4.43 | `reversed` | B | 0.92 | no | not_looked_up |
| SHAZ | 4 | -3.81 | +4.35 | `reversed` | B | 0.84 | no | not_looked_up |
| AMAT | 4 | -2.34 | -4.17 | `extended` | B | 0.66 | no | not_looked_up |
| WDC | 4 | -3.33 | -4.15 | `extended` | B | 0.54 | no | not_looked_up |
| QUBT | 4 | -2.25 | +4.13 | `reversed` | B | 0.96 | no | not_looked_up |
| WOLF | 4 | -3.32 | -4.09 | `extended` | B | 0.48 | no | not_looked_up |

*338 further row(s) in `ledger.jsonl`.*

## How to read `ledger.jsonl`

The first line is a `_meta` record carrying the sources, the coverage counts
and the deviations. Every line after it is one name.

```python
import json
with open('derived/2026-12-02/ledger.jsonl', encoding='utf-8') as fh:
    meta = json.loads(fh.readline())['_meta']
    rows = [json.loads(line) for line in fh]

# names the flow screen surfaced AND the earnings scanner had a catalyst for
both = [r for r in rows
        if r['unusual_options_flow'] and r['catalyst_status'] == 'sourced']

# where the ledger does not know, rather than knows 'no'
print(meta['coverage']['fields']['catalyst'])
```

